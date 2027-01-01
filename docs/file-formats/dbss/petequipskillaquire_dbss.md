# `petequipskillaquire.dbss` Format

## Purpose

Defines the skill roll table for pet equip skills, keyed by `acquire_type_id` from [pet.dbss](pet_dbss.md). Each record holds a weight for every skill in [petequipskill.bss](../bss/petequipskill_bss.md), and a weight of `0` means that acquire type cannot roll that skill.

Each acquire type is a themed pool: some favour life skills, others combat and gathering. 21 records cover 5 key groups (`0`–`4`, `101`–`104`, `201`–`204`, `301`–`304`, `401`–`404`), of which key `0` is an empty placeholder.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records          | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | ---------------- | --------- |
| 2      | 1346 and later | `petequipskillaquire.dbss`       | 3,700 | 21 Record        | 176       |
| 2      | 1346 and later | `petequipskillaquireoffset.dbss` | 214   | 21 Offset Record | 10        |
| 1      | 1261 to 1341   | `petequipskillaquire.dbss`       | 3,658 | 21 Record        | 174       |
| 1      | 1261 to 1341   | `petequipskillaquireoffset.dbss` | 214   | 21 Offset Record | 10        |

| Layout | File                             | Known            | Unknown    |
| ------ | -------------------------------- | ---------------- | ---------- |
| 2      | `petequipskillaquire.dbss`       | 3,700 B (100.0%) | 0 B (0.0%) |
| 2      | `petequipskillaquireoffset.dbss` | 214 B (100.0%)   | 0 B (0.0%) |
| 1      | `petequipskillaquire.dbss`       | 3,658 B (100.0%) | 0 B (0.0%) |
| 1      | `petequipskillaquireoffset.dbss` | 214 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `daba52ac4d31`  |
| 3561   | Layout 2 | `daba52ac4d31`  |
| 3537   | Layout 2 | `daba52ac4d31`  |
| 3483   | Layout 2 | `daba52ac4d31`  |
| 3482   | Layout 2 | `daba52ac4d31`  |
| 3474   | Layout 2 | `daba52ac4d31`  |
| 3473   | Layout 2 | `daba52ac4d31`  |
| 3464   | Layout 2 | `daba52ac4d31`  |
| 3458   | Layout 2 | `daba52ac4d31`  |
| 3454   | Layout 2 | `daba52ac4d31`  |
| 3444   | Layout 2 | `daba52ac4d31`  |
| 3435   | Layout 2 | `daba52ac4d31`  |
| 3426   | Layout 2 | `daba52ac4d31`  |
| 3418   | Layout 2 | `daba52ac4d31`  |
| 3412   | Layout 2 | `daba52ac4d31`  |
| 3402   | Layout 2 | `daba52ac4d31`  |
| 3396   | Layout 2 | `daba52ac4d31`  |
| 3387   | Layout 2 | `daba52ac4d31`  |
| 3381   | Layout 2 | `daba52ac4d31`  |
| 3373   | Layout 2 | `daba52ac4d31`  |
| 3364   | Layout 2 | `daba52ac4d31`  |
| 3356   | Layout 2 | `daba52ac4d31`  |
| 3349   | Layout 2 | `daba52ac4d31`  |
| 3342   | Layout 2 | `daba52ac4d31`  |
| 3335   | Layout 2 | `daba52ac4d31`  |
| 3326   | Layout 2 | `daba52ac4d31`  |
| 3321   | Layout 2 | `daba52ac4d31`  |
| 3314   | Layout 2 | `daba52ac4d31`  |
| 3303   | Layout 2 | `daba52ac4d31`  |
| 3302   | Layout 2 | `daba52ac4d31`  |
| 3293   | Layout 2 | `daba52ac4d31`  |
| 3283   | Layout 2 | `daba52ac4d31`  |
| 3275   | Layout 2 | `daba52ac4d31`  |
| 3267   | Layout 2 | `daba52ac4d31`  |
| 3258   | Layout 2 | `daba52ac4d31`  |
| 3251   | Layout 2 | `daba52ac4d31`  |
| 3242   | Layout 2 | `daba52ac4d31`  |
| 3235   | Layout 2 | `daba52ac4d31`  |
| 3229   | Layout 2 | `daba52ac4d31`  |
| 3212   | Layout 2 | `daba52ac4d31`  |
| 3203   | Layout 2 | `daba52ac4d31`  |
| 3193   | Layout 2 | `daba52ac4d31`  |
| 3186   | Layout 2 | `daba52ac4d31`  |
| 3177   | Layout 2 | `daba52ac4d31`  |
| 3169   | Layout 2 | `daba52ac4d31`  |
| 3158   | Layout 2 | `daba52ac4d31`  |
| 3151   | Layout 2 | `daba52ac4d31`  |
| 3144   | Layout 2 | `daba52ac4d31`  |
| 3133   | Layout 2 | `daba52ac4d31`  |
| 3125   | Layout 2 | `daba52ac4d31`  |
| 3118   | Layout 2 | `daba52ac4d31`  |
| 3111   | Layout 2 | `daba52ac4d31`  |
| 3103   | Layout 2 | `daba52ac4d31`  |
| 3095   | Layout 2 | `daba52ac4d31`  |
| 3086   | Layout 2 | `daba52ac4d31`  |
| 3072   | Layout 2 | `daba52ac4d31`  |
| 3062   | Layout 2 | `daba52ac4d31`  |
| 3052   | Layout 2 | `daba52ac4d31`  |
| 3045   | Layout 2 | `daba52ac4d31`  |
| 3037   | Layout 2 | `daba52ac4d31`  |
| 3030   | Layout 2 | `daba52ac4d31`  |
| 3021   | Layout 2 | `daba52ac4d31`  |
| 3012   | Layout 2 | `daba52ac4d31`  |
| 3002   | Layout 2 | `daba52ac4d31`  |
| 2995   | Layout 2 | `daba52ac4d31`  |
| 2987   | Layout 2 | `daba52ac4d31`  |
| 2978   | Layout 2 | `daba52ac4d31`  |
| 2970   | Layout 2 | `daba52ac4d31`  |
| 2959   | Layout 2 | `daba52ac4d31`  |
| 2951   | Layout 2 | `daba52ac4d31`  |
| 2942   | Layout 2 | `daba52ac4d31`  |
| 2935   | Layout 2 | `daba52ac4d31`  |
| 2932   | Layout 2 | `daba52ac4d31`  |
| 2923   | Layout 2 | `daba52ac4d31`  |
| 2919   | Layout 2 | `daba52ac4d31`  |
| 2907   | Layout 2 | `daba52ac4d31`  |
| 2900   | Layout 2 | `daba52ac4d31`  |
| 2891   | Layout 2 | `daba52ac4d31`  |
| 2882   | Layout 2 | `daba52ac4d31`  |
| 2872   | Layout 2 | `daba52ac4d31`  |
| 2863   | Layout 2 | `daba52ac4d31`  |
| 2855   | Layout 2 | `daba52ac4d31`  |
| 2849   | Layout 2 | `daba52ac4d31`  |
| 2844   | Layout 2 | `daba52ac4d31`  |
| 2834   | Layout 2 | `daba52ac4d31`  |
| 2825   | Layout 2 | `daba52ac4d31`  |
| 2819   | Layout 2 | `daba52ac4d31`  |
| 2811   | Layout 2 | `daba52ac4d31`  |
| 2803   | Layout 2 | `daba52ac4d31`  |
| 2794   | Layout 2 | `daba52ac4d31`  |
| 2783   | Layout 2 | `daba52ac4d31`  |
| 2774   | Layout 2 | `daba52ac4d31`  |
| 2765   | Layout 2 | `daba52ac4d31`  |
| 2756   | Layout 2 | `daba52ac4d31`  |
| 2750   | Layout 2 | `daba52ac4d31`  |
| 2743   | Layout 2 | `daba52ac4d31`  |
| 2736   | Layout 2 | `daba52ac4d31`  |
| 2726   | Layout 2 | `daba52ac4d31`  |
| 2717   | Layout 2 | `daba52ac4d31`  |
| 2709   | Layout 2 | `daba52ac4d31`  |
| 2703   | Layout 2 | `daba52ac4d31`  |
| 2695   | Layout 2 | `daba52ac4d31`  |
| 2684   | Layout 2 | `daba52ac4d31`  |
| 2672   | Layout 2 | `daba52ac4d31`  |
| 2665   | Layout 2 | `daba52ac4d31`  |
| 2657   | Layout 2 | `daba52ac4d31`  |
| 2649   | Layout 2 | `daba52ac4d31`  |
| 2644   | Layout 2 | `daba52ac4d31`  |
| 2637   | Layout 2 | `daba52ac4d31`  |
| 2629   | Layout 2 | `daba52ac4d31`  |
| 2619   | Layout 2 | `daba52ac4d31`  |
| 2612   | Layout 2 | `daba52ac4d31`  |
| 2606   | Layout 2 | `daba52ac4d31`  |
| 2602   | Layout 2 | `daba52ac4d31`  |
| 2601   | Layout 2 | `daba52ac4d31`  |
| 2592   | Layout 2 | `daba52ac4d31`  |
| 2583   | Layout 2 | `daba52ac4d31`  |
| 2575   | Layout 2 | `daba52ac4d31`  |
| 2567   | Layout 2 | `daba52ac4d31`  |
| 2560   | Layout 2 | `daba52ac4d31`  |
| 2553   | Layout 2 | `daba52ac4d31`  |
| 2545   | Layout 2 | `daba52ac4d31`  |
| 2538   | Layout 2 | `daba52ac4d31`  |
| 2529   | Layout 2 | `daba52ac4d31`  |
| 2519   | Layout 2 | `daba52ac4d31`  |
| 2513   | Layout 2 | `daba52ac4d31`  |
| 2510   | Layout 2 | `daba52ac4d31`  |
| 2507   | Layout 2 | `daba52ac4d31`  |
| 2503   | Layout 2 | `daba52ac4d31`  |
| 2498   | Layout 2 | `daba52ac4d31`  |
| 2492   | Layout 2 | `daba52ac4d31`  |
| 2487   | Layout 2 | `daba52ac4d31`  |
| 2480   | Layout 2 | `daba52ac4d31`  |
| 2474   | Layout 2 | `daba52ac4d31`  |
| 2468   | Layout 2 | `daba52ac4d31`  |
| 2460   | Layout 2 | `daba52ac4d31`  |
| 2453   | Layout 2 | `daba52ac4d31`  |
| 2444   | Layout 2 | `daba52ac4d31`  |
| 2438   | Layout 2 | `daba52ac4d31`  |
| 2434   | Layout 2 | `daba52ac4d31`  |
| 2429   | Layout 2 | `daba52ac4d31`  |
| 2421   | Layout 2 | `daba52ac4d31`  |
| 2414   | Layout 2 | `daba52ac4d31`  |
| 2407   | Layout 2 | `daba52ac4d31`  |
| 2401   | Layout 2 | `daba52ac4d31`  |
| 2397   | Layout 2 | `daba52ac4d31`  |
| 2393   | Layout 2 | `daba52ac4d31`  |
| 2384   | Layout 2 | `daba52ac4d31`  |
| 2378   | Layout 2 | `daba52ac4d31`  |
| 2372   | Layout 2 | `daba52ac4d31`  |
| 2358   | Layout 2 | `daba52ac4d31`  |
| 2352   | Layout 2 | `daba52ac4d31`  |
| 2347   | Layout 2 | `daba52ac4d31`  |
| 2343   | Layout 2 | `daba52ac4d31`  |
| 2335   | Layout 2 | `daba52ac4d31`  |
| 2327   | Layout 2 | `daba52ac4d31`  |
| 2324   | Layout 2 | `daba52ac4d31`  |
| 2319   | Layout 2 | `daba52ac4d31`  |
| 2313   | Layout 2 | `daba52ac4d31`  |
| 2308   | Layout 2 | `daba52ac4d31`  |
| 2302   | Layout 2 | `daba52ac4d31`  |
| 2295   | Layout 2 | `daba52ac4d31`  |
| 2290   | Layout 2 | `daba52ac4d31`  |
| 2284   | Layout 2 | `daba52ac4d31`  |
| 2276   | Layout 2 | `daba52ac4d31`  |
| 2269   | Layout 2 | `daba52ac4d31`  |
| 2259   | Layout 2 | `daba52ac4d31`  |
| 2250   | Layout 2 | `daba52ac4d31`  |
| 2243   | Layout 2 | `daba52ac4d31`  |
| 2235   | Layout 2 | `daba52ac4d31`  |
| 2229   | Layout 2 | `daba52ac4d31`  |
| 2224   | Layout 2 | `daba52ac4d31`  |
| 2218   | Layout 2 | `daba52ac4d31`  |
| 2215   | Layout 2 | `daba52ac4d31`  |
| 2207   | Layout 2 | `daba52ac4d31`  |
| 2203   | Layout 2 | `daba52ac4d31`  |
| 2196   | Layout 2 | `daba52ac4d31`  |
| 2192   | Layout 2 | `daba52ac4d31`  |
| 2189   | Layout 2 | `daba52ac4d31`  |
| 2183   | Layout 2 | `daba52ac4d31`  |
| 2179   | Layout 2 | `daba52ac4d31`  |
| 2171   | Layout 2 | `daba52ac4d31`  |
| 2163   | Layout 2 | `daba52ac4d31`  |
| 2156   | Layout 2 | `daba52ac4d31`  |
| 2151   | Layout 2 | `daba52ac4d31`  |
| 2147   | Layout 2 | `daba52ac4d31`  |
| 2142   | Layout 2 | `daba52ac4d31`  |
| 2138   | Layout 2 | `daba52ac4d31`  |
| 2134   | Layout 2 | `daba52ac4d31`  |
| 2130   | Layout 2 | `daba52ac4d31`  |
| 2122   | Layout 2 | `daba52ac4d31`  |
| 2107   | Layout 2 | `daba52ac4d31`  |
| 2098   | Layout 2 | `daba52ac4d31`  |
| 2089   | Layout 2 | `daba52ac4d31`  |
| 2081   | Layout 2 | `daba52ac4d31`  |
| 2073   | Layout 2 | `daba52ac4d31`  |
| 2067   | Layout 2 | `daba52ac4d31`  |
| 2063   | Layout 2 | `daba52ac4d31`  |
| 2059   | Layout 2 | `daba52ac4d31`  |
| 2052   | Layout 2 | `daba52ac4d31`  |
| 2044   | Layout 2 | `daba52ac4d31`  |
| 2039   | Layout 2 | `daba52ac4d31`  |
| 2032   | Layout 2 | `daba52ac4d31`  |
| 2025   | Layout 2 | `daba52ac4d31`  |
| 2011   | Layout 2 | `daba52ac4d31`  |
| 2005   | Layout 2 | `daba52ac4d31`  |
| 2000   | Layout 2 | `daba52ac4d31`  |
| 1996   | Layout 2 | `daba52ac4d31`  |
| 1991   | Layout 2 | `daba52ac4d31`  |
| 1985   | Layout 2 | `daba52ac4d31`  |
| 1980   | Layout 2 | `daba52ac4d31`  |
| 1969   | Layout 2 | `daba52ac4d31`  |
| 1964   | Layout 2 | `daba52ac4d31`  |
| 1958   | Layout 2 | `daba52ac4d31`  |
| 1950   | Layout 2 | `daba52ac4d31`  |
| 1945   | Layout 2 | `daba52ac4d31`  |
| 1937   | Layout 2 | `daba52ac4d31`  |
| 1933   | Layout 2 | `daba52ac4d31`  |
| 1927   | Layout 2 | `daba52ac4d31`  |
| 1921   | Layout 2 | `daba52ac4d31`  |
| 1914   | Layout 2 | `daba52ac4d31`  |
| 1908   | Layout 2 | `daba52ac4d31`  |
| 1897   | Layout 2 | `daba52ac4d31`  |
| 1892   | Layout 2 | `daba52ac4d31`  |
| 1886   | Layout 2 | `daba52ac4d31`  |
| 1881   | Layout 2 | `daba52ac4d31`  |
| 1871   | Layout 2 | `daba52ac4d31`  |
| 1866   | Layout 2 | `daba52ac4d31`  |
| 1862   | Layout 2 | `daba52ac4d31`  |
| 1854   | Layout 2 | `daba52ac4d31`  |
| 1846   | Layout 2 | `daba52ac4d31`  |
| 1838   | Layout 2 | `daba52ac4d31`  |
| 1832   | Layout 2 | `daba52ac4d31`  |
| 1826   | Layout 2 | `daba52ac4d31`  |
| 1822   | Layout 2 | `daba52ac4d31`  |
| 1818   | Layout 2 | `daba52ac4d31`  |
| 1804   | Layout 2 | `daba52ac4d31`  |
| 1794   | Layout 2 | `daba52ac4d31`  |
| 1790   | Layout 2 | `daba52ac4d31`  |
| 1784   | Layout 2 | `daba52ac4d31`  |
| 1774   | Layout 2 | `daba52ac4d31`  |
| 1771   | Layout 2 | `daba52ac4d31`  |
| 1762   | Layout 2 | `daba52ac4d31`  |
| 1759   | Layout 2 | `daba52ac4d31`  |
| 1754   | Layout 2 | `daba52ac4d31`  |
| 1749   | Layout 2 | `daba52ac4d31`  |
| 1743   | Layout 2 | `daba52ac4d31`  |
| 1737   | Layout 2 | `daba52ac4d31`  |
| 1731   | Layout 2 | `daba52ac4d31`  |
| 1725   | Layout 2 | `daba52ac4d31`  |
| 1717   | Layout 2 | `daba52ac4d31`  |
| 1710   | Layout 2 | `daba52ac4d31`  |
| 1704   | Layout 2 | `daba52ac4d31`  |
| 1698   | Layout 2 | `daba52ac4d31`  |
| 1690   | Layout 2 | `daba52ac4d31`  |
| 1685   | Layout 2 | `daba52ac4d31`  |
| 1680   | Layout 2 | `daba52ac4d31`  |
| 1674   | Layout 2 | `daba52ac4d31`  |
| 1668   | Layout 2 | `daba52ac4d31`  |
| 1659   | Layout 2 | `daba52ac4d31`  |
| 1649   | Layout 2 | `daba52ac4d31`  |
| 1642   | Layout 2 | `daba52ac4d31`  |
| 1636   | Layout 2 | `daba52ac4d31`  |
| 1628   | Layout 2 | `daba52ac4d31`  |
| 1622   | Layout 2 | `daba52ac4d31`  |
| 1614   | Layout 2 | `daba52ac4d31`  |
| 1608   | Layout 2 | `daba52ac4d31`  |
| 1602   | Layout 2 | `daba52ac4d31`  |
| 1598   | Layout 2 | `daba52ac4d31`  |
| 1594   | Layout 2 | `daba52ac4d31`  |
| 1590   | Layout 2 | `daba52ac4d31`  |
| 1587   | Layout 2 | `daba52ac4d31`  |
| 1584   | Layout 2 | `daba52ac4d31`  |
| 1579   | Layout 2 | `daba52ac4d31`  |
| 1572   | Layout 2 | `daba52ac4d31`  |
| 1565   | Layout 2 | `daba52ac4d31`  |
| 1559   | Layout 2 | `daba52ac4d31`  |
| 1554   | Layout 2 | `daba52ac4d31`  |
| 1547   | Layout 2 | `daba52ac4d31`  |
| 1537   | Layout 2 | `daba52ac4d31`  |
| 1529   | Layout 2 | `daba52ac4d31`  |
| 1524   | Layout 2 | `daba52ac4d31`  |
| 1519   | Layout 2 | `daba52ac4d31`  |
| 1509   | Layout 2 | `daba52ac4d31`  |
| 1506   | Layout 2 | `daba52ac4d31`  |
| 1504   | Layout 2 | `daba52ac4d31`  |
| 1500   | Layout 2 | `daba52ac4d31`  |
| 1493   | Layout 2 | `daba52ac4d31`  |
| 1489   | Layout 2 | `daba52ac4d31`  |
| 1485   | Layout 2 | `daba52ac4d31`  |
| 1481   | Layout 2 | `daba52ac4d31`  |
| 1474   | Layout 2 | `daba52ac4d31`  |
| 1466   | Layout 2 | `daba52ac4d31`  |
| 1462   | Layout 2 | `daba52ac4d31`  |
| 1459   | Layout 2 | `daba52ac4d31`  |
| 1453   | Layout 2 | `daba52ac4d31`  |
| 1450   | Layout 2 | `daba52ac4d31`  |
| 1445   | Layout 2 | `daba52ac4d31`  |
| 1439   | Layout 2 | `daba52ac4d31`  |
| 1433   | Layout 2 | `daba52ac4d31`  |
| 1430   | Layout 2 | `daba52ac4d31`  |
| 1426   | Layout 2 | `daba52ac4d31`  |
| 1421   | Layout 2 | `daba52ac4d31`  |
| 1417   | Layout 2 | `daba52ac4d31`  |
| 1416   | Layout 2 | `daba52ac4d31`  |
| 1409   | Layout 2 | `daba52ac4d31`  |
| 1405   | Layout 2 | `daba52ac4d31`  |
| 1401   | Layout 2 | `daba52ac4d31`  |
| 1396   | Layout 2 | `daba52ac4d31`  |
| 1391   | Layout 2 | `daba52ac4d31`  |
| 1390   | Layout 2 | `daba52ac4d31`  |
| 1386   | Layout 2 | `daba52ac4d31`  |
| 1381   | Layout 2 | `daba52ac4d31`  |
| 1379   | Layout 2 | `daba52ac4d31`  |
| 1372   | Layout 2 | `daba52ac4d31`  |
| 1366   | Layout 2 | `daba52ac4d31`  |
| 1364   | Layout 2 | `daba52ac4d31`  |
| 1363   | Layout 2 | `daba52ac4d31`  |
| 1360   | Layout 2 | `daba52ac4d31`  |
| 1358   | Layout 2 | `daba52ac4d31`  |
| 1355   | Layout 2 | `daba52ac4d31`  |
| 1351   | Layout 2 | `daba52ac4d31`  |
| 1348   | Layout 2 | `daba52ac4d31`  |
| 1346   | Layout 2 | `daba52ac4d31`  |
| 1341   | Layout 1 | `daba52ac4d31`  |
| 1340   | Layout 1 | `daba52ac4d31`  |
| 1338   | Layout 1 | `daba52ac4d31`  |
| 1335   | Layout 1 | `daba52ac4d31`  |
| 1333   | Layout 1 | `daba52ac4d31`  |
| 1329   | Layout 1 | `daba52ac4d31`  |
| 1327   | Layout 1 | `daba52ac4d31`  |
| 1324   | Layout 1 | `daba52ac4d31`  |
| 1321   | Layout 1 | `daba52ac4d31`  |
| 1319   | Layout 1 | `daba52ac4d31`  |
| 1318   | Layout 1 | `daba52ac4d31`  |
| 1316   | Layout 1 | `daba52ac4d31`  |
| 1313   | Layout 1 | `daba52ac4d31`  |
| 1311   | Layout 1 | `daba52ac4d31`  |
| 1309   | Layout 1 | `daba52ac4d31`  |
| 1304   | Layout 1 | `daba52ac4d31`  |
| 1292   | Layout 1 | `daba52ac4d31`  |
| 1286   | Layout 1 | `daba52ac4d31`  |
| 1280   | No file  | `daba52ac4d31`  |
| 1276   | No file  | `daba52ac4d31`  |
| 1267   | Layout 1 | `daba52ac4d31`  |
| 1261   | Layout 1 | `daba52ac4d31`  |
| 1256   | No file  | `daba52ac4d31`  |
| 1250   | No file  | `daba52ac4d31`  |
| 1246   | No file  | `daba52ac4d31`  |
| 1239   | No file  | `daba52ac4d31`  |
| 1230   | No file  | `daba52ac4d31`  |
| 1226   | No file  | `daba52ac4d31`  |
| 1220   | No file  | `daba52ac4d31`  |
| 1217   | No file  | `daba52ac4d31`  |
| 1211   | No file  | `daba52ac4d31`  |
| 1210   | No file  | `daba52ac4d31`  |
| 1208   | No file  | `daba52ac4d31`  |
| 1203   | No file  | `daba52ac4d31`  |
| 1197   | No file  | `daba52ac4d31`  |
| 1194   | No file  | `daba52ac4d31`  |
| 1192   | No file  | `daba52ac4d31`  |
| 1187   | No file  | `daba52ac4d31`  |
| 1183   | No file  | `daba52ac4d31`  |
| 1177   | No file  | `daba52ac4d31`  |
| 1173   | No file  | `daba52ac4d31`  |
| 1167   | No file  | `daba52ac4d31`  |
| 1164   | No file  | `daba52ac4d31`  |
| 1156   | No file  | `daba52ac4d31`  |
| 1149   | No file  | `daba52ac4d31`  |
| 1144   | No file  | `daba52ac4d31`  |
| 1137   | No file  | `daba52ac4d31`  |
| 1132   | No file  | `daba52ac4d31`  |
| 1127   | No file  | `daba52ac4d31`  |
| 1122   | No file  | `daba52ac4d31`  |
| 1118   | No file  | `daba52ac4d31`  |
| 1114   | No file  | `daba52ac4d31`  |
| 1109   | No file  | `daba52ac4d31`  |
| 1102   | No file  | `daba52ac4d31`  |
| 1096   | No file  | `daba52ac4d31`  |
| 1088   | No file  | `daba52ac4d31`  |
| 1081   | No file  | `daba52ac4d31`  |
| 1076   | No file  | `daba52ac4d31`  |
| 1069   | No file  | `daba52ac4d31`  |
| 1064   | No file  | `daba52ac4d31`  |
| 1058   | No file  | `daba52ac4d31`  |
| 1051   | No file  | `daba52ac4d31`  |
| 1044   | No file  | `daba52ac4d31`  |
| 1036   | No file  | `daba52ac4d31`  |
| 1026   | No file  | `daba52ac4d31`  |
| 1016   | No file  | `daba52ac4d31`  |
| 1009   | No file  | `daba52ac4d31`  |
| 1005   | No file  | `daba52ac4d31`  |
| 1000   | No file  | `daba52ac4d31`  |
| 998    | No file  | `daba52ac4d31`  |
| 990    | No file  | `daba52ac4d31`  |
| 979    | No file  | `daba52ac4d31`  |
| 972    | No file  | `daba52ac4d31`  |
| 963    | No file  | `daba52ac4d31`  |
| 955    | No file  | `daba52ac4d31`  |
| 946    | No file  | `daba52ac4d31`  |
| 938    | No file  | `daba52ac4d31`  |
| 927    | No file  | `daba52ac4d31`  |
| 911    | No file  | `daba52ac4d31`  |
| 904    | No file  | `daba52ac4d31`  |
| 899    | No file  | `daba52ac4d31`  |
| 894    | No file  | `daba52ac4d31`  |
| 885    | No file  | `daba52ac4d31`  |
| 879    | No file  | `daba52ac4d31`  |
| 872    | No file  | `daba52ac4d31`  |
| 864    | No file  | `daba52ac4d31`  |
| 855    | No file  | `daba52ac4d31`  |
| 853    | No file  | `daba52ac4d31`  |
| 845    | No file  | `daba52ac4d31`  |
| 837    | No file  | `daba52ac4d31`  |
| 829    | No file  | `daba52ac4d31`  |
| 822    | No file  | `daba52ac4d31`  |
| 814    | No file  | `daba52ac4d31`  |
| 805    | No file  | `daba52ac4d31`  |
| 794    | No file  | `daba52ac4d31`  |
| 787    | No file  | `daba52ac4d31`  |
| 780    | No file  | `daba52ac4d31`  |
| 771    | No file  | `daba52ac4d31`  |
| 760    | No file  | `daba52ac4d31`  |
| 748    | No file  | `daba52ac4d31`  |
| 741    | No file  | `daba52ac4d31`  |
| 736    | No file  | `daba52ac4d31`  |
| 731    | No file  | `daba52ac4d31`  |
| 723    | No file  | `daba52ac4d31`  |
| 711    | No file  | `daba52ac4d31`  |
| 707    | No file  | `daba52ac4d31`  |
| 697    | No file  | `daba52ac4d31`  |
| 689    | No file  | `daba52ac4d31`  |
| 683    | No file  | `daba52ac4d31`  |
| 678    | No file  | `daba52ac4d31`  |
| 670    | No file  | `daba52ac4d31`  |
| 661    | No file  | `daba52ac4d31`  |
| 656    | No file  | `daba52ac4d31`  |
| 652    | No file  | `daba52ac4d31`  |
| 643    | No file  | `daba52ac4d31`  |
| 637    | No file  | `daba52ac4d31`  |
| 630    | No file  | `daba52ac4d31`  |
| 627    | No file  | `daba52ac4d31`  |
| 621    | No file  | `daba52ac4d31`  |
| 617    | No file  | `daba52ac4d31`  |
| 615    | No file  | `daba52ac4d31`  |
| 606    | No file  | `daba52ac4d31`  |
| 599    | No file  | `daba52ac4d31`  |
| 592    | No file  | `daba52ac4d31`  |
| 586    | No file  | `daba52ac4d31`  |
| 577    | No file  | `daba52ac4d31`  |
| 569    | No file  | `daba52ac4d31`  |
| 561    | No file  | `daba52ac4d31`  |
| 554    | No file  | `daba52ac4d31`  |
| 542    | No file  | `daba52ac4d31`  |
| 532    | No file  | `daba52ac4d31`  |
| 531    | No file  | `daba52ac4d31`  |
| 526    | No file  | `daba52ac4d31`  |
| 521    | No file  | `daba52ac4d31`  |
| 517    | No file  | `daba52ac4d31`  |
| 510    | No file  | `daba52ac4d31`  |
| 508    | No file  | `daba52ac4d31`  |
| 504    | No file  | `daba52ac4d31`  |
| 497    | No file  | `daba52ac4d31`  |
| 491    | No file  | `daba52ac4d31`  |
| 485    | No file  | `daba52ac4d31`  |
| 478    | No file  | `daba52ac4d31`  |
| 472    | No file  | `daba52ac4d31`  |
| 466    | No file  | `daba52ac4d31`  |
| 457    | No file  | `daba52ac4d31`  |
| 452    | No file  | `daba52ac4d31`  |
| 449    | No file  | `daba52ac4d31`  |
| 435    | No file  | `daba52ac4d31`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                 |
| -------------------------------- | -------- | ---------------------------------------------------- |
| `petequipskillaquireoffset.dbss` | Required | `acquire_type_id → (data_offset, data_size)` index   |
| `petequipskill.bss`              | Optional | Resolves a weight's `equip_skill_id` to a skill name |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type          | Field   | Notes                            |
| ------- | ------------- | ------- | -------------------------------- |
| `+0x00` | u32           | count   | Number of records; observed `21` |
| `+0x04` | Record[count] | records | See Record                       |

### Record (176 bytes)

| Offset  | Type    | Field           | Notes                                       |
| ------- | ------- | --------------- | ------------------------------------------- |
| `+0x00` | u16     | key_prefix      | Equals `acquire_type_id`                    |
| `+0x02` | u16     | acquire_type_id | Record key, where the offset row points     |
| `+0x04` | u32[43] | weights         | Roll weight per `equip_skill_id` |

`2 + 2 + 43 × 4 = 176` bytes exactly. `weights[i]` is the weight of the skill whose `equip_skill_id` is `i` in Section 1 of the catalog. Index `0` is the first weight.

The offset companion points past the key prefix, so the record starts at `data_offset - 2`.

### `petequipskillaquireoffset.dbss`

| Offset  | Type                 | Field | Notes                                              |
| ------- | -------------------- | ----- | -------------------------------------------------- |
| `+0x00` | u32                  | count | Must equal `petequipskillaquire.dbss` count (`21`) |
| `+0x04` | Offset Record[count] | rows  | See Offset Record                                  |

### Offset Record (10 bytes)

| Offset  | Type | Field       | Notes                                                        |
| ------- | ---- | ----------- | ------------------------------------------------------------ |
| `+0x00` | u16  | key         | `acquire_type_id`                                            |
| `+0x02` | u32  | data_offset | Absolute byte offset in the main file past the 2-byte prefix |
| `+0x06` | u32  | data_size   | Always `174` (`176 - 2-byte key prefix`)                     |

## Layout 1

Clients 1261 to 1341 have no key prefix in front of the records. The offset
rows point at the same field, `acquire_type_id`.

### Record (174 bytes)

| Offset  | Type    | Field           | Notes                                   |
| ------- | ------- | --------------- | --------------------------------------- |
| `+0x00` | u16     | acquire_type_id | Record key, where the offset row points |
| `+0x02` | u32[43] | weights         |                                         |

## Acquire Type IDs

Keys decompose as `group × 100 + tier`, except the low keys `0`–`4` which have group `0`.

| Key group   | Meaning                                              |
| ----------- | ---------------------------------------------------- |
| `0`         | Empty placeholder, all 43 weights are `0`           |
| `1`–`4`     | Life-skill oriented pool                             |
| `101`–`104` | Hunting / Training / Trading / Fishing oriented pool |
| `201`–`204` | Combat, Gathering and Fishing oriented pool          |
| `301`–`304` | Byte-identical to `201`–`204`                        |
| `401`–`404` | Broad, near-even pool across most skills             |

## Rollable Skills

Only 14 of the catalog's 43 Section 1 entries carry a non-zero weight in any record, and the same 14 appear in every populated record. Each is the middle entry of its three-entry skill type group, the `+5%` tier, or the sole entry where the group has only one.

| equip_skill_id | skill_type | Skill               |
| -------------- | ---------- | ------------------- |
| 1              | 1          | Karma Recovery +5%  |
| 4              | 2          | Combat EXP +5%      |
| 7              | 3          | Gathering EXP +5%   |
| 9              | 4          | Luck +1             |
| 10             | 5          | Fishing Speed +1    |
| 11             | 6          | Gathering Speed +1  |
| 15             | 8          | Fishing EXP +5%     |
| 18             | 9          | Hunting EXP +5%     |
| 21             | 10         | Cooking EXP +5%     |
| 24             | 11         | Alchemy EXP +5%     |
| 27             | 12         | Processing EXP +5%  |
| 30             | 13         | Training EXP +5%    |
| 33             | 14         | Trading EXP +5%     |
| 36             | 15         | Farming EXP +5%     |

Skill types 7, 16, 17, 18, 19 and 20 (Death Penalty Resist, Life EXP, Weight Limit, Durability Resistance, Skill EXP, Knowledge Gain) have no weight in any record and are never rolled here.

## Roll Chances

Chance is `weight / total_weight` for that record. Values below are percentages.

| Skill                  | 1    | 2    | 3    | 4    | 101  | 102  | 103  | 104  | 201  | 202  | 203  | 204  | 301  | 302  | 303  | 304  | 401  | 402  | 403  | 404  |
| ---------------------- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
| Karma Recovery +5%     | 12.4 | 12.4 | 15.8 | 15.8 | 14.5 | 14.1 | 18.0 | 18.0 | 16.9 | 16.9 | 21.3 | 21.3 | 16.9 | 16.9 | 21.3 | 21.3 | 1.4  | 1.4  | 1.4  | 1.4  |
| Combat EXP +5%         | 1.0  | 1.0  | 1.0  | 1.0  | 1.2  | 1.2  | 1.1  | 1.1  | 21.1 | 21.1 | 20.0 | 20.0 | 21.1 | 21.1 | 20.0 | 20.0 | 17.1 | 17.1 | 17.1 | 17.1 |
| Gathering EXP +5%      | 1.0  | 1.0  | 1.0  | 1.0  | 1.2  | 1.2  | 1.1  | 1.1  | 21.1 | 21.1 | 20.0 | 20.0 | 21.1 | 21.1 | 20.0 | 20.0 | 17.1 | 17.1 | 17.1 | 17.1 |
| Luck +1                | 3.1  | 3.1  | 3.0  | 3.0  | 3.6  | 3.5  | 3.4  | 3.4  | 4.2  | 4.2  | 4.0  | 4.0  | 4.2  | 4.2  | 4.0  | 4.0  | 7.1  | 7.1  | 7.1  | 7.1  |
| Fishing Speed +1       | 1.0  | 1.0  | 1.0  | 1.0  | 1.2  | 3.5  | 3.4  | 3.4  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 7.1  | 7.1  | 7.1  | 7.1  |
| Gathering Speed +1     | 1.0  | 1.0  | 1.0  | 1.0  | 1.2  | 1.2  | 1.1  | 1.1  | 4.2  | 4.2  | 4.0  | 4.0  | 4.2  | 4.2  | 4.0  | 4.0  | 7.1  | 7.1  | 7.1  | 7.1  |
| Fishing EXP +5%        | 15.5 | 15.5 | 14.9 | 14.9 | 18.1 | 17.6 | 16.9 | 16.9 | 21.1 | 21.1 | 20.0 | 20.0 | 21.1 | 21.1 | 20.0 | 20.0 | 17.1 | 17.1 | 17.1 | 17.1 |
| Hunting EXP +5%        | 1.0  | 1.0  | 1.0  | 1.0  | 18.1 | 17.6 | 16.9 | 16.9 | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 17.1 | 17.1 | 17.1 | 17.1 |
| Cooking EXP +5%        | 15.5 | 15.5 | 14.9 | 14.9 | 1.2  | 1.2  | 1.1  | 1.1  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.4  | 1.4  |
| Alchemy EXP +5%        | 15.5 | 15.5 | 14.9 | 14.9 | 1.2  | 1.2  | 1.1  | 1.1  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.4  | 1.4  |
| Processing EXP +5%     | 15.5 | 15.5 | 14.9 | 14.9 | 1.2  | 1.2  | 1.1  | 1.1  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.4  | 1.4  |
| Training EXP +5%       | 1.0  | 1.0  | 1.0  | 1.0  | 18.1 | 17.6 | 16.9 | 16.9 | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.4  | 1.4  |
| Trading EXP +5%        | 1.0  | 1.0  | 1.0  | 1.0  | 18.1 | 17.6 | 16.9 | 16.9 | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.4  | 1.4  |
| Farming EXP +5%        | 15.5 | 15.5 | 14.9 | 14.9 | 1.2  | 1.2  | 1.1  | 1.1  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.3  | 1.3  | 1.4  | 1.4  | 1.4  | 1.4  |

### Record Totals

Unlike the fairy table, pet weights are **not** normalised to `1,000,000`:

| Total weight | Acquire types                          |
| ------------ | -------------------------------------- |
| `700,000`    | `401`, `402`, `403`, `404`             |
| `710,000`    | `201`, `202`, `301`, `302`             |
| `750,000`    | `203`, `204`, `303`, `304`             |
| `830,000`    | `101`                                  |
| `850,000`    | `102`                                  |
| `890,000`    | `103`, `104`                           |
| `970,000`    | `1`, `2`                               |
| `1,010,000`  | `3`, `4`                               |
| `0`          | `0` (placeholder)                      |

Because `3` and `4` exceed `1,000,000`, these cannot be parts-per-million probabilities the way the fairy weights are. Treat them as relative weights and normalise by the record total.

## Notes

- Weights are roll weights, not costs. Earlier revisions of this document described the record as a cost table with `cost_a`/`cost_b`/`cost_c` triples and a `reserved` field; that reading was wrong. The record is a flat 43-element weight array and the "reserved" u32 is `weights[0]`.
- The layout is shared with [fairyequipskillaquire.dbss](fairyequipskillaquire_dbss.md), where the same structure is confirmed against published per-grade skill availability and every record sums to exactly `1,000,000`.
- Weights index Section 1 of `petequipskill.bss` (`equip_skill_id` `0`–`42`), which is exactly the 43 available slots. The extended Section 2 catalog is not addressable here.
- `301`–`304` are byte-identical to `201`–`204`, and `401`–`404` are identical to each other. Several other keys pair up (`1`=`2`, `3`=`4`, `103`=`104`).
- Only the `+5%` mid-tier of each skill group is rollable; the `+7%` and duplicate `+5%` entries never appear.
- Observed: 21 records and 280 non-zero weights (20 populated records × 14 skills) in the pre-2026-09-27 fixture and in the 2026-09-27 client; both files are byte-identical between the two.

## Open Questions

### Weight normalisation

Fairy records sum to exactly `1,000,000`, but pet totals range from `700,000` to `1,010,000`. Whether the shortfall is a chance of no skill being granted, whether the client normalises by the record total, or whether `3`/`4` exceeding a million is a data error, is unconfirmed.

### Acquire type grouping

The `group × 100 + tier` split fits the key values, and the pools are themed by skill category, but which pet species or grade maps to which group has not been traced through `pet.dbss`. The exact duplication of `201`–`204` by `301`–`304` suggests one group is a reserved or legacy copy.

### Sub-entry semantic mapping

Resolved. The former "14 sub-entries with `cost_a`/`cost_b`/`cost_c`" structure does not exist; the apparent triples were an artifact of grouping a dense 43-element array into 12-byte rows, and the 14 "active" sub-entries were the 14 rollable skills. This entry is retained so the disproven reading is not re-derived.
