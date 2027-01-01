# `possiblefusionpet.bss` Format

## Purpose

The pets a pet exchange can give, grouped by fusion key: each row is one
[fusion key](../dbss/pet_dbss.md#fusion-key) (variant, species and tier) and one [`pet.dbss`](../dbss/pet_dbss.md) `pet_id` with that key.
The rows are sorted by the fusion key read as a u32, so the pets of one key
sit together. The file has no PABR magic and no trailer.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes  | Records   | Row bytes |
| ------ | -------------- | ----------------------- | ------ | --------- | --------- |
| 2      | 3561 and later | `possiblefusionpet.bss` | 10,300 | 1,287 Row | 8         |
| 1      | 1226 to 3537   | `possiblefusionpet.bss` | 7,726  | 1,287 Row | 6         |

| Layout | File                    | Known             | Unknown    |
| ------ | ----------------------- | ----------------- | ---------- |
| 2      | `possiblefusionpet.bss` | 10,300 B (100.0%) | 0 B (0.0%) |
| 1      | `possiblefusionpet.bss` | 7,726 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `e9929572f1ea`  |
| 3561   | Layout 2 | `e9929572f1ea`  |
| 3537   | Layout 1 | `e9929572f1ea`  |
| 3483   | Layout 1 | `e9929572f1ea`  |
| 3482   | Layout 1 | `e9929572f1ea`  |
| 3474   | Layout 1 | `e9929572f1ea`  |
| 3473   | Layout 1 | `e9929572f1ea`  |
| 3464   | Layout 1 | `e9929572f1ea`  |
| 3458   | Layout 1 | `e9929572f1ea`  |
| 3454   | Layout 1 | `e9929572f1ea`  |
| 3444   | Layout 1 | `e9929572f1ea`  |
| 3435   | Layout 1 | `e9929572f1ea`  |
| 3426   | Layout 1 | `e9929572f1ea`  |
| 3418   | Layout 1 | `e9929572f1ea`  |
| 3412   | Layout 1 | `e9929572f1ea`  |
| 3402   | Layout 1 | `e9929572f1ea`  |
| 3396   | Layout 1 | `e9929572f1ea`  |
| 3387   | Layout 1 | `e9929572f1ea`  |
| 3381   | Layout 1 | `e9929572f1ea`  |
| 3373   | Layout 1 | `e9929572f1ea`  |
| 3364   | Layout 1 | `e9929572f1ea`  |
| 3356   | Layout 1 | `e9929572f1ea`  |
| 3349   | Layout 1 | `e9929572f1ea`  |
| 3342   | Layout 1 | `e9929572f1ea`  |
| 3335   | Layout 1 | `e9929572f1ea`  |
| 3326   | Layout 1 | `e9929572f1ea`  |
| 3321   | Layout 1 | `e9929572f1ea`  |
| 3314   | Layout 1 | `e9929572f1ea`  |
| 3303   | Layout 1 | `e9929572f1ea`  |
| 3302   | Layout 1 | `e9929572f1ea`  |
| 3293   | Layout 1 | `e9929572f1ea`  |
| 3283   | Layout 1 | `e9929572f1ea`  |
| 3275   | Layout 1 | `e9929572f1ea`  |
| 3267   | Layout 1 | `e9929572f1ea`  |
| 3258   | Layout 1 | `e9929572f1ea`  |
| 3251   | Layout 1 | `e9929572f1ea`  |
| 3242   | Layout 1 | `e9929572f1ea`  |
| 3235   | Layout 1 | `e9929572f1ea`  |
| 3229   | Layout 1 | `e9929572f1ea`  |
| 3212   | Layout 1 | `e9929572f1ea`  |
| 3203   | Layout 1 | `e9929572f1ea`  |
| 3193   | Layout 1 | `e9929572f1ea`  |
| 3186   | Layout 1 | `e9929572f1ea`  |
| 3177   | Layout 1 | `e9929572f1ea`  |
| 3169   | Layout 1 | `e9929572f1ea`  |
| 3158   | Layout 1 | `e9929572f1ea`  |
| 3151   | Layout 1 | `e9929572f1ea`  |
| 3144   | Layout 1 | `e9929572f1ea`  |
| 3133   | Layout 1 | `e9929572f1ea`  |
| 3125   | Layout 1 | `e9929572f1ea`  |
| 3118   | Layout 1 | `e9929572f1ea`  |
| 3111   | Layout 1 | `e9929572f1ea`  |
| 3103   | Layout 1 | `e9929572f1ea`  |
| 3095   | Layout 1 | `e9929572f1ea`  |
| 3086   | Layout 1 | `e9929572f1ea`  |
| 3072   | Layout 1 | `e9929572f1ea`  |
| 3062   | Layout 1 | `e9929572f1ea`  |
| 3052   | Layout 1 | `e9929572f1ea`  |
| 3045   | Layout 1 | `e9929572f1ea`  |
| 3037   | Layout 1 | `e9929572f1ea`  |
| 3030   | Layout 1 | `e9929572f1ea`  |
| 3021   | Layout 1 | `e9929572f1ea`  |
| 3012   | Layout 1 | `e9929572f1ea`  |
| 3002   | Layout 1 | `e9929572f1ea`  |
| 2995   | Layout 1 | `e9929572f1ea`  |
| 2987   | Layout 1 | `e9929572f1ea`  |
| 2978   | Layout 1 | `e9929572f1ea`  |
| 2970   | Layout 1 | `e9929572f1ea`  |
| 2959   | Layout 1 | `e9929572f1ea`  |
| 2951   | Layout 1 | `e9929572f1ea`  |
| 2942   | Layout 1 | `e9929572f1ea`  |
| 2935   | Layout 1 | `e9929572f1ea`  |
| 2932   | Layout 1 | `e9929572f1ea`  |
| 2923   | Layout 1 | `e9929572f1ea`  |
| 2919   | Layout 1 | `e9929572f1ea`  |
| 2907   | Layout 1 | `e9929572f1ea`  |
| 2900   | Layout 1 | `e9929572f1ea`  |
| 2891   | Layout 1 | `e9929572f1ea`  |
| 2882   | Layout 1 | `e9929572f1ea`  |
| 2872   | Layout 1 | `e9929572f1ea`  |
| 2863   | Layout 1 | `e9929572f1ea`  |
| 2855   | Layout 1 | `e9929572f1ea`  |
| 2849   | Layout 1 | `e9929572f1ea`  |
| 2844   | Layout 1 | `e9929572f1ea`  |
| 2834   | Layout 1 | `e9929572f1ea`  |
| 2825   | Layout 1 | `e9929572f1ea`  |
| 2819   | Layout 1 | `e9929572f1ea`  |
| 2811   | Layout 1 | `e9929572f1ea`  |
| 2803   | Layout 1 | `e9929572f1ea`  |
| 2794   | Layout 1 | `e9929572f1ea`  |
| 2783   | Layout 1 | `e9929572f1ea`  |
| 2774   | Layout 1 | `e9929572f1ea`  |
| 2765   | Layout 1 | `e9929572f1ea`  |
| 2756   | Layout 1 | `e9929572f1ea`  |
| 2750   | Layout 1 | `e9929572f1ea`  |
| 2743   | Layout 1 | `e9929572f1ea`  |
| 2736   | Layout 1 | `e9929572f1ea`  |
| 2726   | Layout 1 | `e9929572f1ea`  |
| 2717   | Layout 1 | `e9929572f1ea`  |
| 2709   | Layout 1 | `e9929572f1ea`  |
| 2703   | Layout 1 | `e9929572f1ea`  |
| 2695   | Layout 1 | `e9929572f1ea`  |
| 2684   | Layout 1 | `e9929572f1ea`  |
| 2672   | Layout 1 | `e9929572f1ea`  |
| 2665   | Layout 1 | `e9929572f1ea`  |
| 2657   | Layout 1 | `e9929572f1ea`  |
| 2649   | Layout 1 | `e9929572f1ea`  |
| 2644   | Layout 1 | `e9929572f1ea`  |
| 2637   | Layout 1 | `e9929572f1ea`  |
| 2629   | Layout 1 | `e9929572f1ea`  |
| 2619   | Layout 1 | `e9929572f1ea`  |
| 2612   | Layout 1 | `e9929572f1ea`  |
| 2606   | Layout 1 | `e9929572f1ea`  |
| 2602   | Layout 1 | `e9929572f1ea`  |
| 2601   | Layout 1 | `e9929572f1ea`  |
| 2592   | Layout 1 | `e9929572f1ea`  |
| 2583   | Layout 1 | `e9929572f1ea`  |
| 2575   | Layout 1 | `e9929572f1ea`  |
| 2567   | Layout 1 | `e9929572f1ea`  |
| 2560   | Layout 1 | `e9929572f1ea`  |
| 2553   | Layout 1 | `e9929572f1ea`  |
| 2545   | Layout 1 | `e9929572f1ea`  |
| 2538   | Layout 1 | `e9929572f1ea`  |
| 2529   | Layout 1 | `e9929572f1ea`  |
| 2519   | Layout 1 | `e9929572f1ea`  |
| 2513   | Layout 1 | `e9929572f1ea`  |
| 2510   | Layout 1 | `e9929572f1ea`  |
| 2507   | Layout 1 | `e9929572f1ea`  |
| 2503   | Layout 1 | `e9929572f1ea`  |
| 2498   | Layout 1 | `e9929572f1ea`  |
| 2492   | Layout 1 | `e9929572f1ea`  |
| 2487   | Layout 1 | `e9929572f1ea`  |
| 2480   | Layout 1 | `e9929572f1ea`  |
| 2474   | Layout 1 | `e9929572f1ea`  |
| 2468   | Layout 1 | `e9929572f1ea`  |
| 2460   | Layout 1 | `e9929572f1ea`  |
| 2453   | Layout 1 | `e9929572f1ea`  |
| 2444   | Layout 1 | `e9929572f1ea`  |
| 2438   | Layout 1 | `e9929572f1ea`  |
| 2434   | Layout 1 | `e9929572f1ea`  |
| 2429   | Layout 1 | `e9929572f1ea`  |
| 2421   | Layout 1 | `e9929572f1ea`  |
| 2414   | Layout 1 | `e9929572f1ea`  |
| 2407   | Layout 1 | `e9929572f1ea`  |
| 2401   | Layout 1 | `e9929572f1ea`  |
| 2397   | Layout 1 | `e9929572f1ea`  |
| 2393   | Layout 1 | `e9929572f1ea`  |
| 2384   | Layout 1 | `e9929572f1ea`  |
| 2378   | Layout 1 | `e9929572f1ea`  |
| 2372   | Layout 1 | `e9929572f1ea`  |
| 2358   | Layout 1 | `e9929572f1ea`  |
| 2352   | Layout 1 | `e9929572f1ea`  |
| 2347   | Layout 1 | `e9929572f1ea`  |
| 2343   | Layout 1 | `e9929572f1ea`  |
| 2335   | Layout 1 | `e9929572f1ea`  |
| 2327   | Layout 1 | `e9929572f1ea`  |
| 2324   | Layout 1 | `e9929572f1ea`  |
| 2319   | Layout 1 | `e9929572f1ea`  |
| 2313   | Layout 1 | `e9929572f1ea`  |
| 2308   | Layout 1 | `e9929572f1ea`  |
| 2302   | Layout 1 | `e9929572f1ea`  |
| 2295   | Layout 1 | `e9929572f1ea`  |
| 2290   | Layout 1 | `e9929572f1ea`  |
| 2284   | Layout 1 | `e9929572f1ea`  |
| 2276   | Layout 1 | `e9929572f1ea`  |
| 2269   | Layout 1 | `e9929572f1ea`  |
| 2259   | Layout 1 | `e9929572f1ea`  |
| 2250   | Layout 1 | `e9929572f1ea`  |
| 2243   | Layout 1 | `e9929572f1ea`  |
| 2235   | Layout 1 | `e9929572f1ea`  |
| 2229   | Layout 1 | `e9929572f1ea`  |
| 2224   | Layout 1 | `e9929572f1ea`  |
| 2218   | Layout 1 | `e9929572f1ea`  |
| 2215   | Layout 1 | `e9929572f1ea`  |
| 2207   | Layout 1 | `e9929572f1ea`  |
| 2203   | Layout 1 | `e9929572f1ea`  |
| 2196   | Layout 1 | `e9929572f1ea`  |
| 2192   | Layout 1 | `e9929572f1ea`  |
| 2189   | Layout 1 | `e9929572f1ea`  |
| 2183   | Layout 1 | `e9929572f1ea`  |
| 2179   | Layout 1 | `e9929572f1ea`  |
| 2171   | Layout 1 | `e9929572f1ea`  |
| 2163   | Layout 1 | `e9929572f1ea`  |
| 2156   | Layout 1 | `e9929572f1ea`  |
| 2151   | Layout 1 | `e9929572f1ea`  |
| 2147   | Layout 1 | `e9929572f1ea`  |
| 2142   | Layout 1 | `e9929572f1ea`  |
| 2138   | Layout 1 | `e9929572f1ea`  |
| 2134   | Layout 1 | `e9929572f1ea`  |
| 2130   | Layout 1 | `e9929572f1ea`  |
| 2122   | Layout 1 | `e9929572f1ea`  |
| 2107   | Layout 1 | `e9929572f1ea`  |
| 2098   | Layout 1 | `e9929572f1ea`  |
| 2089   | Layout 1 | `e9929572f1ea`  |
| 2081   | Layout 1 | `e9929572f1ea`  |
| 2073   | Layout 1 | `e9929572f1ea`  |
| 2067   | Layout 1 | `e9929572f1ea`  |
| 2063   | Layout 1 | `e9929572f1ea`  |
| 2059   | Layout 1 | `e9929572f1ea`  |
| 2052   | Layout 1 | `e9929572f1ea`  |
| 2044   | Layout 1 | `e9929572f1ea`  |
| 2039   | Layout 1 | `e9929572f1ea`  |
| 2032   | Layout 1 | `e9929572f1ea`  |
| 2025   | Layout 1 | `e9929572f1ea`  |
| 2011   | Layout 1 | `e9929572f1ea`  |
| 2005   | Layout 1 | `e9929572f1ea`  |
| 2000   | Layout 1 | `e9929572f1ea`  |
| 1996   | Layout 1 | `e9929572f1ea`  |
| 1991   | Layout 1 | `e9929572f1ea`  |
| 1985   | Layout 1 | `e9929572f1ea`  |
| 1980   | Layout 1 | `e9929572f1ea`  |
| 1969   | Layout 1 | `e9929572f1ea`  |
| 1964   | Layout 1 | `e9929572f1ea`  |
| 1958   | Layout 1 | `e9929572f1ea`  |
| 1950   | Layout 1 | `e9929572f1ea`  |
| 1945   | Layout 1 | `e9929572f1ea`  |
| 1937   | Layout 1 | `e9929572f1ea`  |
| 1933   | Layout 1 | `e9929572f1ea`  |
| 1927   | Layout 1 | `e9929572f1ea`  |
| 1921   | Layout 1 | `e9929572f1ea`  |
| 1914   | Layout 1 | `e9929572f1ea`  |
| 1908   | Layout 1 | `e9929572f1ea`  |
| 1897   | Layout 1 | `e9929572f1ea`  |
| 1892   | Layout 1 | `e9929572f1ea`  |
| 1886   | Layout 1 | `e9929572f1ea`  |
| 1881   | Layout 1 | `e9929572f1ea`  |
| 1871   | Layout 1 | `e9929572f1ea`  |
| 1866   | Layout 1 | `e9929572f1ea`  |
| 1862   | Layout 1 | `e9929572f1ea`  |
| 1854   | Layout 1 | `e9929572f1ea`  |
| 1846   | Layout 1 | `e9929572f1ea`  |
| 1838   | Layout 1 | `e9929572f1ea`  |
| 1832   | Layout 1 | `e9929572f1ea`  |
| 1826   | Layout 1 | `e9929572f1ea`  |
| 1822   | Layout 1 | `e9929572f1ea`  |
| 1818   | Layout 1 | `e9929572f1ea`  |
| 1804   | Layout 1 | `e9929572f1ea`  |
| 1794   | Layout 1 | `e9929572f1ea`  |
| 1790   | Layout 1 | `e9929572f1ea`  |
| 1784   | Layout 1 | `e9929572f1ea`  |
| 1774   | Layout 1 | `e9929572f1ea`  |
| 1771   | Layout 1 | `e9929572f1ea`  |
| 1762   | Layout 1 | `e9929572f1ea`  |
| 1759   | Layout 1 | `e9929572f1ea`  |
| 1754   | Layout 1 | `e9929572f1ea`  |
| 1749   | Layout 1 | `e9929572f1ea`  |
| 1743   | Layout 1 | `e9929572f1ea`  |
| 1737   | Layout 1 | `e9929572f1ea`  |
| 1731   | Layout 1 | `e9929572f1ea`  |
| 1725   | Layout 1 | `e9929572f1ea`  |
| 1717   | Layout 1 | `e9929572f1ea`  |
| 1710   | Layout 1 | `e9929572f1ea`  |
| 1704   | Layout 1 | `e9929572f1ea`  |
| 1698   | Layout 1 | `e9929572f1ea`  |
| 1690   | Layout 1 | `e9929572f1ea`  |
| 1685   | Layout 1 | `e9929572f1ea`  |
| 1680   | Layout 1 | `e9929572f1ea`  |
| 1674   | Layout 1 | `e9929572f1ea`  |
| 1668   | Layout 1 | `e9929572f1ea`  |
| 1659   | Layout 1 | `e9929572f1ea`  |
| 1649   | Layout 1 | `e9929572f1ea`  |
| 1642   | Layout 1 | `e9929572f1ea`  |
| 1636   | Layout 1 | `e9929572f1ea`  |
| 1628   | Layout 1 | `e9929572f1ea`  |
| 1622   | Layout 1 | `e9929572f1ea`  |
| 1614   | Layout 1 | `e9929572f1ea`  |
| 1608   | Layout 1 | `e9929572f1ea`  |
| 1602   | Layout 1 | `e9929572f1ea`  |
| 1598   | Layout 1 | `e9929572f1ea`  |
| 1594   | Layout 1 | `e9929572f1ea`  |
| 1590   | Layout 1 | `e9929572f1ea`  |
| 1587   | Layout 1 | `e9929572f1ea`  |
| 1584   | Layout 1 | `e9929572f1ea`  |
| 1579   | Layout 1 | `e9929572f1ea`  |
| 1572   | Layout 1 | `e9929572f1ea`  |
| 1565   | Layout 1 | `e9929572f1ea`  |
| 1559   | Layout 1 | `e9929572f1ea`  |
| 1554   | Layout 1 | `e9929572f1ea`  |
| 1547   | Layout 1 | `e9929572f1ea`  |
| 1537   | Layout 1 | `e9929572f1ea`  |
| 1529   | Layout 1 | `e9929572f1ea`  |
| 1524   | Layout 1 | `e9929572f1ea`  |
| 1519   | Layout 1 | `e9929572f1ea`  |
| 1509   | Layout 1 | `e9929572f1ea`  |
| 1506   | Layout 1 | `e9929572f1ea`  |
| 1504   | Layout 1 | `e9929572f1ea`  |
| 1500   | Layout 1 | `e9929572f1ea`  |
| 1493   | Layout 1 | `e9929572f1ea`  |
| 1489   | Layout 1 | `e9929572f1ea`  |
| 1485   | Layout 1 | `e9929572f1ea`  |
| 1481   | Layout 1 | `e9929572f1ea`  |
| 1474   | Layout 1 | `e9929572f1ea`  |
| 1466   | Layout 1 | `e9929572f1ea`  |
| 1462   | Layout 1 | `e9929572f1ea`  |
| 1459   | Layout 1 | `e9929572f1ea`  |
| 1453   | Layout 1 | `e9929572f1ea`  |
| 1450   | Layout 1 | `e9929572f1ea`  |
| 1445   | Layout 1 | `e9929572f1ea`  |
| 1439   | Layout 1 | `e9929572f1ea`  |
| 1433   | Layout 1 | `e9929572f1ea`  |
| 1430   | Layout 1 | `e9929572f1ea`  |
| 1426   | Layout 1 | `e9929572f1ea`  |
| 1421   | Layout 1 | `e9929572f1ea`  |
| 1417   | Layout 1 | `e9929572f1ea`  |
| 1416   | Layout 1 | `e9929572f1ea`  |
| 1409   | Layout 1 | `e9929572f1ea`  |
| 1405   | Layout 1 | `e9929572f1ea`  |
| 1401   | Layout 1 | `e9929572f1ea`  |
| 1396   | Layout 1 | `e9929572f1ea`  |
| 1391   | Layout 1 | `e9929572f1ea`  |
| 1390   | Layout 1 | `e9929572f1ea`  |
| 1386   | Layout 1 | `e9929572f1ea`  |
| 1381   | Layout 1 | `e9929572f1ea`  |
| 1379   | Layout 1 | `e9929572f1ea`  |
| 1372   | Layout 1 | `e9929572f1ea`  |
| 1366   | Layout 1 | `e9929572f1ea`  |
| 1364   | Layout 1 | `e9929572f1ea`  |
| 1363   | Layout 1 | `e9929572f1ea`  |
| 1360   | Layout 1 | `e9929572f1ea`  |
| 1358   | Layout 1 | `e9929572f1ea`  |
| 1355   | Layout 1 | `e9929572f1ea`  |
| 1351   | Layout 1 | `e9929572f1ea`  |
| 1348   | Layout 1 | `e9929572f1ea`  |
| 1346   | Layout 1 | `e9929572f1ea`  |
| 1341   | Layout 1 | `e9929572f1ea`  |
| 1340   | Layout 1 | `e9929572f1ea`  |
| 1338   | Layout 1 | `e9929572f1ea`  |
| 1335   | Layout 1 | `e9929572f1ea`  |
| 1333   | Layout 1 | `e9929572f1ea`  |
| 1329   | Layout 1 | `e9929572f1ea`  |
| 1327   | Layout 1 | `e9929572f1ea`  |
| 1324   | Layout 1 | `e9929572f1ea`  |
| 1321   | Layout 1 | `e9929572f1ea`  |
| 1319   | Layout 1 | `e9929572f1ea`  |
| 1318   | Layout 1 | `e9929572f1ea`  |
| 1316   | Layout 1 | `e9929572f1ea`  |
| 1313   | Layout 1 | `e9929572f1ea`  |
| 1311   | Layout 1 | `e9929572f1ea`  |
| 1309   | Layout 1 | `e9929572f1ea`  |
| 1304   | Layout 1 | `e9929572f1ea`  |
| 1292   | Layout 1 | `e9929572f1ea`  |
| 1286   | Layout 1 | `e9929572f1ea`  |
| 1280   | Layout 1 | `e9929572f1ea`  |
| 1276   | Layout 1 | `e9929572f1ea`  |
| 1267   | Layout 1 | `e9929572f1ea`  |
| 1261   | Layout 1 | `e9929572f1ea`  |
| 1256   | Layout 1 | `e9929572f1ea`  |
| 1250   | Layout 1 | `e9929572f1ea`  |
| 1246   | Layout 1 | `e9929572f1ea`  |
| 1239   | Layout 1 | `e9929572f1ea`  |
| 1230   | Layout 1 | `e9929572f1ea`  |
| 1226   | Layout 1 | `e9929572f1ea`  |
| 1220   | No file  | `e9929572f1ea`  |
| 1217   | No file  | `e9929572f1ea`  |
| 1211   | No file  | `e9929572f1ea`  |
| 1210   | No file  | `e9929572f1ea`  |
| 1208   | No file  | `e9929572f1ea`  |
| 1203   | No file  | `e9929572f1ea`  |
| 1197   | No file  | `e9929572f1ea`  |
| 1194   | No file  | `e9929572f1ea`  |
| 1192   | No file  | `e9929572f1ea`  |
| 1187   | No file  | `e9929572f1ea`  |
| 1183   | No file  | `e9929572f1ea`  |
| 1177   | No file  | `e9929572f1ea`  |
| 1173   | No file  | `e9929572f1ea`  |
| 1167   | No file  | `e9929572f1ea`  |
| 1164   | No file  | `e9929572f1ea`  |
| 1156   | No file  | `e9929572f1ea`  |
| 1149   | No file  | `e9929572f1ea`  |
| 1144   | No file  | `e9929572f1ea`  |
| 1137   | No file  | `e9929572f1ea`  |
| 1132   | No file  | `e9929572f1ea`  |
| 1127   | No file  | `e9929572f1ea`  |
| 1122   | No file  | `e9929572f1ea`  |
| 1118   | No file  | `e9929572f1ea`  |
| 1114   | No file  | `e9929572f1ea`  |
| 1109   | No file  | `e9929572f1ea`  |
| 1102   | No file  | `e9929572f1ea`  |
| 1096   | No file  | `e9929572f1ea`  |
| 1088   | No file  | `e9929572f1ea`  |
| 1081   | No file  | `e9929572f1ea`  |
| 1076   | No file  | `e9929572f1ea`  |
| 1069   | No file  | `e9929572f1ea`  |
| 1064   | No file  | `e9929572f1ea`  |
| 1058   | No file  | `e9929572f1ea`  |
| 1051   | No file  | `e9929572f1ea`  |
| 1044   | No file  | `e9929572f1ea`  |
| 1036   | No file  | `e9929572f1ea`  |
| 1026   | No file  | `e9929572f1ea`  |
| 1016   | No file  | `e9929572f1ea`  |
| 1009   | No file  | `e9929572f1ea`  |
| 1005   | No file  | `e9929572f1ea`  |
| 1000   | No file  | `e9929572f1ea`  |
| 998    | No file  | `e9929572f1ea`  |
| 990    | No file  | `e9929572f1ea`  |
| 979    | No file  | `e9929572f1ea`  |
| 972    | No file  | `e9929572f1ea`  |
| 963    | No file  | `e9929572f1ea`  |
| 955    | No file  | `e9929572f1ea`  |
| 946    | No file  | `e9929572f1ea`  |
| 938    | No file  | `e9929572f1ea`  |
| 927    | No file  | `e9929572f1ea`  |
| 911    | No file  | `e9929572f1ea`  |
| 904    | No file  | `e9929572f1ea`  |
| 899    | No file  | `e9929572f1ea`  |
| 894    | No file  | `e9929572f1ea`  |
| 885    | No file  | `e9929572f1ea`  |
| 879    | No file  | `e9929572f1ea`  |
| 872    | No file  | `e9929572f1ea`  |
| 864    | No file  | `e9929572f1ea`  |
| 855    | No file  | `e9929572f1ea`  |
| 853    | No file  | `e9929572f1ea`  |
| 845    | No file  | `e9929572f1ea`  |
| 837    | No file  | `e9929572f1ea`  |
| 829    | No file  | `e9929572f1ea`  |
| 822    | No file  | `e9929572f1ea`  |
| 814    | No file  | `e9929572f1ea`  |
| 805    | No file  | `e9929572f1ea`  |
| 794    | No file  | `e9929572f1ea`  |
| 787    | No file  | `e9929572f1ea`  |
| 780    | No file  | `e9929572f1ea`  |
| 771    | No file  | `e9929572f1ea`  |
| 760    | No file  | `e9929572f1ea`  |
| 748    | No file  | `e9929572f1ea`  |
| 741    | No file  | `e9929572f1ea`  |
| 736    | No file  | `e9929572f1ea`  |
| 731    | No file  | `e9929572f1ea`  |
| 723    | No file  | `e9929572f1ea`  |
| 711    | No file  | `e9929572f1ea`  |
| 707    | No file  | `e9929572f1ea`  |
| 697    | No file  | `e9929572f1ea`  |
| 689    | No file  | `e9929572f1ea`  |
| 683    | No file  | `e9929572f1ea`  |
| 678    | No file  | `e9929572f1ea`  |
| 670    | No file  | `e9929572f1ea`  |
| 661    | No file  | `e9929572f1ea`  |
| 656    | No file  | `e9929572f1ea`  |
| 652    | No file  | `e9929572f1ea`  |
| 643    | No file  | `e9929572f1ea`  |
| 637    | No file  | `e9929572f1ea`  |
| 630    | No file  | `e9929572f1ea`  |
| 627    | No file  | `e9929572f1ea`  |
| 621    | No file  | `e9929572f1ea`  |
| 617    | No file  | `e9929572f1ea`  |
| 615    | No file  | `e9929572f1ea`  |
| 606    | No file  | `e9929572f1ea`  |
| 599    | No file  | `e9929572f1ea`  |
| 592    | No file  | `e9929572f1ea`  |
| 586    | No file  | `e9929572f1ea`  |
| 577    | No file  | `e9929572f1ea`  |
| 569    | No file  | `e9929572f1ea`  |
| 561    | No file  | `e9929572f1ea`  |
| 554    | No file  | `e9929572f1ea`  |
| 542    | No file  | `e9929572f1ea`  |
| 532    | No file  | `e9929572f1ea`  |
| 531    | No file  | `e9929572f1ea`  |
| 526    | No file  | `e9929572f1ea`  |
| 521    | No file  | `e9929572f1ea`  |
| 517    | No file  | `e9929572f1ea`  |
| 510    | No file  | `e9929572f1ea`  |
| 508    | No file  | `e9929572f1ea`  |
| 504    | No file  | `e9929572f1ea`  |
| 497    | No file  | `e9929572f1ea`  |
| 491    | No file  | `e9929572f1ea`  |
| 485    | No file  | `e9929572f1ea`  |
| 478    | No file  | `e9929572f1ea`  |
| 472    | No file  | `e9929572f1ea`  |
| 466    | No file  | `e9929572f1ea`  |
| 457    | No file  | `e9929572f1ea`  |
| 452    | No file  | `e9929572f1ea`  |
| 449    | No file  | `e9929572f1ea`  |
| 435    | No file  | `e9929572f1ea`  |

<!-- versions:end -->

## Companion Files

None. The handler names each pet with its LOC type 6 name when LOC is
loaded.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `pet_id`, a character key, to a u32.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

On client 3561 the file is 4 + 1,287 x 8 = 10,300 bytes.

### Row (8 bytes)

| Offset  | Type | Field      | Notes                                                                              |
| ------- | ---- | ---------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u8   | variant    | Fusion key byte 0: `variant` (sheet `Kind`) of the pet in `pet.dbss`               |
| `+0x01` | u8   | species    | Fusion key byte 1: `species` (sheet `Race`)                                        |
| `+0x02` | u8   | padding_02 | Unused byte of the u32 fusion key (one u32 in the 2016 PDB). See [Fusion Key](../dbss/pet_dbss.md#fusion-key) |
| `+0x03` | u8   | tier       | Fusion key byte 3: `tier`, from 0 (Tier 1); `0` to `3` on client 3474              |
| `+0x04` | u32  | pet_id     | A [`pet.dbss`](../dbss/pet_dbss.md) `pet_id` whose four key bytes equal this row's          |

## Layout 1

`pet_id` is a u16.

### Row (6 bytes)

| Offset  | Type | Field      | Notes                                                                              |
| ------- | ---- | ---------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u8   | variant | |
| `+0x01` | u8   | species | |
| `+0x02` | u8   | padding_02 | Unused byte of the u32 fusion key (one u32 in the 2016 PDB) |
| `+0x03` | u8   | tier | |
| `+0x04` | u16  | pet_id | |

## Pets per Key

On client 3474 the 1,287 rows hold 903 fusion keys and 1,287 different
pets. 805 keys have one pet. The largest groups are the four keys of
species `23`, variant `1` (one per tier), with 53 pets each of different
LOC names (Boar, Worm, Saurus, Lizard, Iguana); five keys of species `1`
(Cat) hold 6 to 9 pets each.

A pet has a row when its `tier` is below `4` and its `acquire_type_id` is
not `0`. No row is missing and none is extra on clients 1261, 1286, 1341,
1346, 1680, 1784 and 3561. On client 3474, against the 2,009 `pet.dbss`
records:

| `pet.dbss` records                      | Rows  |
| --------------------------------------- | ----- |
| `tier` `0` to `3`, `acquire_type_id` not `0` | 1,287 of 1,287 |
| `tier` `0` to `3`, `acquire_type_id` `0`     | 0 of 278       |
| `tier` `4` (Tier 5)                          | 0 of 444       |

The 278 pets with `acquire_type_id` `0` are 151 named Dog, 117 named Cat,
nine other PC room pets and one Wizard Gosphy; all ten PC room pets below
Tier 5 (`pc_room_type` `1`) are among them. 273 of the 278 share their fusion key
with a pet that has a row.

## Field Names

The fusion key is the 2016 `gc::PetStaticStatus` member `_fusionKey`, a u32 the
pet doc splits into `variant`, `species`, `padding_04` and `tier`, and the 2016
client keys `gc::PetFusionStaticStatus` with a `gc::PetFusionKey` of one u32
`_value`. The four bytes of every row equal the four bytes of its pet in
`pet.dbss` (1,287 of 1,287 rows, client 3474), so the fields take the `pet.dbss`
names. The `Pet_Fusion_Table` of the version 519 server emulator (4 rows:
`Tier`, `SelectRate_0`, `SelectTier_0`, `SelectRate_1`, `SelectTier_1`) is the
source of [`petfusionnew.dbss`](../dbss/petfusionnew_dbss.md), not of this file.
The version 1784 server datasheets have no sheet with `Possible` in its name:
the client's pet manager writes this file together with `pet.dbss` (checked in
the game code of client 1784).

## Notes

- Clients 1485, 1784, 2107, 2519, 3002 and 3251 ship the file with the
  same row layout; client 1784 has 986 rows.
- No client Lua reads the file. The exchange window
  (`panel_window_petfusion_all_1.luac`) sends the pets with
  `ToClient_pushFusionPetList(petNo, index)` and lets the player pick the
  look of one of them (`openSelectLook`); the new pet's tier comes from
  [`petfusionnew.dbss`](../dbss/petfusionnew_dbss.md).
- The client looks the rows up by the species and variant of a pet with each
  tier the exchange can give, and lists every pet it finds as a possible
  result (checked in the game code of client 1784).

## Open Questions

### How the Exchange Uses the Groups

The client lists every pet of a fusion key as a possible result, so a key
with several pets (the 53 of species `23`) needs a rule to pick one: the
first row, a random row, or a match on another field. The client Lua sends
only the pet numbers and the chosen look, so the pick happens on the server.
