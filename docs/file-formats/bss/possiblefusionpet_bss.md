# `possiblefusionpet.bss` Format

## Purpose

The pets a pet exchange can give, grouped by fusion key: each row is one
fusion key (variant, species and tier, the four bytes `pet.dbss` stores right
after the key of its payload) and one [`pet.dbss`](../dbss/pet_dbss.md) `pet_id` with that key.
The rows are sorted by the fusion key read as a u32, so the pets of one key
sit together. The file has no PABR magic and no trailer.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes  | Records   | Row bytes |
| ------ | -------------- | ----------------------- | ------ | --------- | --------- |
| 2      | 3561 and later | `possiblefusionpet.bss` | 10,300 | 1,287 Row | 8         |
| 1      | 1226 to 3537   | `possiblefusionpet.bss` | 7,726  | 1,287 Row | 6         |

| Layout | File                    | Known           | Unknown         |
| ------ | ----------------------- | --------------- | --------------- |
| 2      | `possiblefusionpet.bss` | 9,013 B (87.5%) | 1,287 B (12.5%) |
| 1      | `possiblefusionpet.bss` | 6,439 B (83.3%) | 1,287 B (16.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `199d53c20deb`  |
| 3537   | Layout 1 | `199d53c20deb`  |
| 3483   | Layout 1 | `199d53c20deb`  |
| 3482   | Layout 1 | `199d53c20deb`  |
| 3474   | Layout 1 | `199d53c20deb`  |
| 3473   | Layout 1 | `199d53c20deb`  |
| 3464   | Layout 1 | `199d53c20deb`  |
| 3458   | Layout 1 | `199d53c20deb`  |
| 3454   | Layout 1 | `199d53c20deb`  |
| 3444   | Layout 1 | `199d53c20deb`  |
| 3435   | Layout 1 | `199d53c20deb`  |
| 3426   | Layout 1 | `199d53c20deb`  |
| 3418   | Layout 1 | `199d53c20deb`  |
| 3412   | Layout 1 | `199d53c20deb`  |
| 3402   | Layout 1 | `199d53c20deb`  |
| 3396   | Layout 1 | `199d53c20deb`  |
| 3387   | Layout 1 | `199d53c20deb`  |
| 3381   | Layout 1 | `199d53c20deb`  |
| 3373   | Layout 1 | `199d53c20deb`  |
| 3364   | Layout 1 | `199d53c20deb`  |
| 3356   | Layout 1 | `199d53c20deb`  |
| 3349   | Layout 1 | `199d53c20deb`  |
| 3342   | Layout 1 | `199d53c20deb`  |
| 3335   | Layout 1 | `199d53c20deb`  |
| 3326   | Layout 1 | `199d53c20deb`  |
| 3321   | Layout 1 | `199d53c20deb`  |
| 3314   | Layout 1 | `199d53c20deb`  |
| 3303   | Layout 1 | `199d53c20deb`  |
| 3302   | Layout 1 | `199d53c20deb`  |
| 3293   | Layout 1 | `199d53c20deb`  |
| 3283   | Layout 1 | `199d53c20deb`  |
| 3275   | Layout 1 | `199d53c20deb`  |
| 3267   | Layout 1 | `199d53c20deb`  |
| 3258   | Layout 1 | `199d53c20deb`  |
| 3251   | Layout 1 | `199d53c20deb`  |
| 3242   | Layout 1 | `199d53c20deb`  |
| 3235   | Layout 1 | `199d53c20deb`  |
| 3229   | Layout 1 | `199d53c20deb`  |
| 3212   | Layout 1 | `199d53c20deb`  |
| 3203   | Layout 1 | `199d53c20deb`  |
| 3193   | Layout 1 | `199d53c20deb`  |
| 3186   | Layout 1 | `199d53c20deb`  |
| 3177   | Layout 1 | `199d53c20deb`  |
| 3169   | Layout 1 | `199d53c20deb`  |
| 3158   | Layout 1 | `199d53c20deb`  |
| 3151   | Layout 1 | `199d53c20deb`  |
| 3144   | Layout 1 | `199d53c20deb`  |
| 3133   | Layout 1 | `199d53c20deb`  |
| 3125   | Layout 1 | `199d53c20deb`  |
| 3118   | Layout 1 | `199d53c20deb`  |
| 3111   | Layout 1 | `199d53c20deb`  |
| 3103   | Layout 1 | `199d53c20deb`  |
| 3095   | Layout 1 | `199d53c20deb`  |
| 3086   | Layout 1 | `199d53c20deb`  |
| 3072   | Layout 1 | `199d53c20deb`  |
| 3062   | Layout 1 | `199d53c20deb`  |
| 3052   | Layout 1 | `199d53c20deb`  |
| 3045   | Layout 1 | `199d53c20deb`  |
| 3037   | Layout 1 | `199d53c20deb`  |
| 3030   | Layout 1 | `199d53c20deb`  |
| 3021   | Layout 1 | `199d53c20deb`  |
| 3012   | Layout 1 | `199d53c20deb`  |
| 3002   | Layout 1 | `199d53c20deb`  |
| 2995   | Layout 1 | `199d53c20deb`  |
| 2987   | Layout 1 | `199d53c20deb`  |
| 2978   | Layout 1 | `199d53c20deb`  |
| 2970   | Layout 1 | `199d53c20deb`  |
| 2959   | Layout 1 | `199d53c20deb`  |
| 2951   | Layout 1 | `199d53c20deb`  |
| 2942   | Layout 1 | `199d53c20deb`  |
| 2935   | Layout 1 | `199d53c20deb`  |
| 2932   | Layout 1 | `199d53c20deb`  |
| 2923   | Layout 1 | `199d53c20deb`  |
| 2919   | Layout 1 | `199d53c20deb`  |
| 2907   | Layout 1 | `199d53c20deb`  |
| 2900   | Layout 1 | `199d53c20deb`  |
| 2891   | Layout 1 | `199d53c20deb`  |
| 2882   | Layout 1 | `199d53c20deb`  |
| 2872   | Layout 1 | `199d53c20deb`  |
| 2863   | Layout 1 | `199d53c20deb`  |
| 2855   | Layout 1 | `199d53c20deb`  |
| 2849   | Layout 1 | `199d53c20deb`  |
| 2844   | Layout 1 | `199d53c20deb`  |
| 2834   | Layout 1 | `199d53c20deb`  |
| 2825   | Layout 1 | `199d53c20deb`  |
| 2819   | Layout 1 | `199d53c20deb`  |
| 2811   | Layout 1 | `199d53c20deb`  |
| 2803   | Layout 1 | `199d53c20deb`  |
| 2794   | Layout 1 | `199d53c20deb`  |
| 2783   | Layout 1 | `199d53c20deb`  |
| 2774   | Layout 1 | `199d53c20deb`  |
| 2765   | Layout 1 | `199d53c20deb`  |
| 2756   | Layout 1 | `199d53c20deb`  |
| 2750   | Layout 1 | `199d53c20deb`  |
| 2743   | Layout 1 | `199d53c20deb`  |
| 2736   | Layout 1 | `199d53c20deb`  |
| 2726   | Layout 1 | `199d53c20deb`  |
| 2717   | Layout 1 | `199d53c20deb`  |
| 2709   | Layout 1 | `199d53c20deb`  |
| 2703   | Layout 1 | `199d53c20deb`  |
| 2695   | Layout 1 | `199d53c20deb`  |
| 2684   | Layout 1 | `199d53c20deb`  |
| 2672   | Layout 1 | `199d53c20deb`  |
| 2665   | Layout 1 | `199d53c20deb`  |
| 2657   | Layout 1 | `199d53c20deb`  |
| 2649   | Layout 1 | `199d53c20deb`  |
| 2644   | Layout 1 | `199d53c20deb`  |
| 2637   | Layout 1 | `199d53c20deb`  |
| 2629   | Layout 1 | `199d53c20deb`  |
| 2619   | Layout 1 | `199d53c20deb`  |
| 2612   | Layout 1 | `199d53c20deb`  |
| 2606   | Layout 1 | `199d53c20deb`  |
| 2602   | Layout 1 | `199d53c20deb`  |
| 2601   | Layout 1 | `199d53c20deb`  |
| 2592   | Layout 1 | `199d53c20deb`  |
| 2583   | Layout 1 | `199d53c20deb`  |
| 2575   | Layout 1 | `199d53c20deb`  |
| 2567   | Layout 1 | `199d53c20deb`  |
| 2560   | Layout 1 | `199d53c20deb`  |
| 2553   | Layout 1 | `199d53c20deb`  |
| 2545   | Layout 1 | `199d53c20deb`  |
| 2538   | Layout 1 | `199d53c20deb`  |
| 2529   | Layout 1 | `199d53c20deb`  |
| 2519   | Layout 1 | `199d53c20deb`  |
| 2513   | Layout 1 | `199d53c20deb`  |
| 2510   | Layout 1 | `199d53c20deb`  |
| 2507   | Layout 1 | `199d53c20deb`  |
| 2503   | Layout 1 | `199d53c20deb`  |
| 2498   | Layout 1 | `199d53c20deb`  |
| 2492   | Layout 1 | `199d53c20deb`  |
| 2487   | Layout 1 | `199d53c20deb`  |
| 2480   | Layout 1 | `199d53c20deb`  |
| 2474   | Layout 1 | `199d53c20deb`  |
| 2468   | Layout 1 | `199d53c20deb`  |
| 2460   | Layout 1 | `199d53c20deb`  |
| 2453   | Layout 1 | `199d53c20deb`  |
| 2444   | Layout 1 | `199d53c20deb`  |
| 2438   | Layout 1 | `199d53c20deb`  |
| 2434   | Layout 1 | `199d53c20deb`  |
| 2429   | Layout 1 | `199d53c20deb`  |
| 2421   | Layout 1 | `199d53c20deb`  |
| 2414   | Layout 1 | `199d53c20deb`  |
| 2407   | Layout 1 | `199d53c20deb`  |
| 2401   | Layout 1 | `199d53c20deb`  |
| 2397   | Layout 1 | `199d53c20deb`  |
| 2393   | Layout 1 | `199d53c20deb`  |
| 2384   | Layout 1 | `199d53c20deb`  |
| 2378   | Layout 1 | `199d53c20deb`  |
| 2372   | Layout 1 | `199d53c20deb`  |
| 2358   | Layout 1 | `199d53c20deb`  |
| 2352   | Layout 1 | `199d53c20deb`  |
| 2347   | Layout 1 | `199d53c20deb`  |
| 2343   | Layout 1 | `199d53c20deb`  |
| 2335   | Layout 1 | `199d53c20deb`  |
| 2327   | Layout 1 | `199d53c20deb`  |
| 2324   | Layout 1 | `199d53c20deb`  |
| 2319   | Layout 1 | `199d53c20deb`  |
| 2313   | Layout 1 | `199d53c20deb`  |
| 2308   | Layout 1 | `199d53c20deb`  |
| 2302   | Layout 1 | `199d53c20deb`  |
| 2295   | Layout 1 | `199d53c20deb`  |
| 2290   | Layout 1 | `199d53c20deb`  |
| 2284   | Layout 1 | `199d53c20deb`  |
| 2276   | Layout 1 | `199d53c20deb`  |
| 2269   | Layout 1 | `199d53c20deb`  |
| 2259   | Layout 1 | `199d53c20deb`  |
| 2250   | Layout 1 | `199d53c20deb`  |
| 2243   | Layout 1 | `199d53c20deb`  |
| 2235   | Layout 1 | `199d53c20deb`  |
| 2229   | Layout 1 | `199d53c20deb`  |
| 2224   | Layout 1 | `199d53c20deb`  |
| 2218   | Layout 1 | `199d53c20deb`  |
| 2215   | Layout 1 | `199d53c20deb`  |
| 2207   | Layout 1 | `199d53c20deb`  |
| 2203   | Layout 1 | `199d53c20deb`  |
| 2196   | Layout 1 | `199d53c20deb`  |
| 2192   | Layout 1 | `199d53c20deb`  |
| 2189   | Layout 1 | `199d53c20deb`  |
| 2183   | Layout 1 | `199d53c20deb`  |
| 2179   | Layout 1 | `199d53c20deb`  |
| 2171   | Layout 1 | `199d53c20deb`  |
| 2163   | Layout 1 | `199d53c20deb`  |
| 2156   | Layout 1 | `199d53c20deb`  |
| 2151   | Layout 1 | `199d53c20deb`  |
| 2147   | Layout 1 | `199d53c20deb`  |
| 2142   | Layout 1 | `199d53c20deb`  |
| 2138   | Layout 1 | `199d53c20deb`  |
| 2134   | Layout 1 | `199d53c20deb`  |
| 2130   | Layout 1 | `199d53c20deb`  |
| 2122   | Layout 1 | `199d53c20deb`  |
| 2107   | Layout 1 | `199d53c20deb`  |
| 2098   | Layout 1 | `199d53c20deb`  |
| 2089   | Layout 1 | `199d53c20deb`  |
| 2081   | Layout 1 | `199d53c20deb`  |
| 2073   | Layout 1 | `199d53c20deb`  |
| 2067   | Layout 1 | `199d53c20deb`  |
| 2063   | Layout 1 | `199d53c20deb`  |
| 2059   | Layout 1 | `199d53c20deb`  |
| 2052   | Layout 1 | `199d53c20deb`  |
| 2044   | Layout 1 | `199d53c20deb`  |
| 2039   | Layout 1 | `199d53c20deb`  |
| 2032   | Layout 1 | `199d53c20deb`  |
| 2025   | Layout 1 | `199d53c20deb`  |
| 2011   | Layout 1 | `199d53c20deb`  |
| 2005   | Layout 1 | `199d53c20deb`  |
| 2000   | Layout 1 | `199d53c20deb`  |
| 1996   | Layout 1 | `199d53c20deb`  |
| 1991   | Layout 1 | `199d53c20deb`  |
| 1985   | Layout 1 | `199d53c20deb`  |
| 1980   | Layout 1 | `199d53c20deb`  |
| 1969   | Layout 1 | `199d53c20deb`  |
| 1964   | Layout 1 | `199d53c20deb`  |
| 1958   | Layout 1 | `199d53c20deb`  |
| 1950   | Layout 1 | `199d53c20deb`  |
| 1945   | Layout 1 | `199d53c20deb`  |
| 1937   | Layout 1 | `199d53c20deb`  |
| 1933   | Layout 1 | `199d53c20deb`  |
| 1927   | Layout 1 | `199d53c20deb`  |
| 1921   | Layout 1 | `199d53c20deb`  |
| 1914   | Layout 1 | `199d53c20deb`  |
| 1908   | Layout 1 | `199d53c20deb`  |
| 1897   | Layout 1 | `199d53c20deb`  |
| 1892   | Layout 1 | `199d53c20deb`  |
| 1886   | Layout 1 | `199d53c20deb`  |
| 1881   | Layout 1 | `199d53c20deb`  |
| 1871   | Layout 1 | `199d53c20deb`  |
| 1866   | Layout 1 | `199d53c20deb`  |
| 1862   | Layout 1 | `199d53c20deb`  |
| 1854   | Layout 1 | `199d53c20deb`  |
| 1846   | Layout 1 | `199d53c20deb`  |
| 1838   | Layout 1 | `199d53c20deb`  |
| 1832   | Layout 1 | `199d53c20deb`  |
| 1826   | Layout 1 | `199d53c20deb`  |
| 1822   | Layout 1 | `199d53c20deb`  |
| 1818   | Layout 1 | `199d53c20deb`  |
| 1804   | Layout 1 | `199d53c20deb`  |
| 1794   | Layout 1 | `199d53c20deb`  |
| 1790   | Layout 1 | `199d53c20deb`  |
| 1784   | Layout 1 | `199d53c20deb`  |
| 1774   | Layout 1 | `199d53c20deb`  |
| 1771   | Layout 1 | `199d53c20deb`  |
| 1762   | Layout 1 | `199d53c20deb`  |
| 1759   | Layout 1 | `199d53c20deb`  |
| 1754   | Layout 1 | `199d53c20deb`  |
| 1749   | Layout 1 | `199d53c20deb`  |
| 1743   | Layout 1 | `199d53c20deb`  |
| 1737   | Layout 1 | `199d53c20deb`  |
| 1731   | Layout 1 | `199d53c20deb`  |
| 1725   | Layout 1 | `199d53c20deb`  |
| 1717   | Layout 1 | `199d53c20deb`  |
| 1710   | Layout 1 | `199d53c20deb`  |
| 1704   | Layout 1 | `199d53c20deb`  |
| 1698   | Layout 1 | `199d53c20deb`  |
| 1690   | Layout 1 | `199d53c20deb`  |
| 1685   | Layout 1 | `199d53c20deb`  |
| 1680   | Layout 1 | `199d53c20deb`  |
| 1674   | Layout 1 | `199d53c20deb`  |
| 1668   | Layout 1 | `199d53c20deb`  |
| 1659   | Layout 1 | `199d53c20deb`  |
| 1649   | Layout 1 | `199d53c20deb`  |
| 1642   | Layout 1 | `199d53c20deb`  |
| 1636   | Layout 1 | `199d53c20deb`  |
| 1628   | Layout 1 | `199d53c20deb`  |
| 1622   | Layout 1 | `199d53c20deb`  |
| 1614   | Layout 1 | `199d53c20deb`  |
| 1608   | Layout 1 | `199d53c20deb`  |
| 1602   | Layout 1 | `199d53c20deb`  |
| 1598   | Layout 1 | `199d53c20deb`  |
| 1594   | Layout 1 | `199d53c20deb`  |
| 1590   | Layout 1 | `199d53c20deb`  |
| 1587   | Layout 1 | `199d53c20deb`  |
| 1584   | Layout 1 | `199d53c20deb`  |
| 1579   | Layout 1 | `199d53c20deb`  |
| 1572   | Layout 1 | `199d53c20deb`  |
| 1565   | Layout 1 | `199d53c20deb`  |
| 1559   | Layout 1 | `199d53c20deb`  |
| 1554   | Layout 1 | `199d53c20deb`  |
| 1547   | Layout 1 | `199d53c20deb`  |
| 1537   | Layout 1 | `199d53c20deb`  |
| 1529   | Layout 1 | `199d53c20deb`  |
| 1524   | Layout 1 | `199d53c20deb`  |
| 1519   | Layout 1 | `199d53c20deb`  |
| 1509   | Layout 1 | `199d53c20deb`  |
| 1506   | Layout 1 | `199d53c20deb`  |
| 1504   | Layout 1 | `199d53c20deb`  |
| 1500   | Layout 1 | `199d53c20deb`  |
| 1493   | Layout 1 | `199d53c20deb`  |
| 1489   | Layout 1 | `199d53c20deb`  |
| 1485   | Layout 1 | `199d53c20deb`  |
| 1481   | Layout 1 | `199d53c20deb`  |
| 1474   | Layout 1 | `199d53c20deb`  |
| 1466   | Layout 1 | `199d53c20deb`  |
| 1462   | Layout 1 | `199d53c20deb`  |
| 1459   | Layout 1 | `199d53c20deb`  |
| 1453   | Layout 1 | `199d53c20deb`  |
| 1450   | Layout 1 | `199d53c20deb`  |
| 1445   | Layout 1 | `199d53c20deb`  |
| 1439   | Layout 1 | `199d53c20deb`  |
| 1433   | Layout 1 | `199d53c20deb`  |
| 1430   | Layout 1 | `199d53c20deb`  |
| 1426   | Layout 1 | `199d53c20deb`  |
| 1421   | Layout 1 | `199d53c20deb`  |
| 1417   | Layout 1 | `199d53c20deb`  |
| 1416   | Layout 1 | `199d53c20deb`  |
| 1409   | Layout 1 | `199d53c20deb`  |
| 1405   | Layout 1 | `199d53c20deb`  |
| 1401   | Layout 1 | `199d53c20deb`  |
| 1396   | Layout 1 | `199d53c20deb`  |
| 1391   | Layout 1 | `199d53c20deb`  |
| 1390   | Layout 1 | `199d53c20deb`  |
| 1386   | Layout 1 | `199d53c20deb`  |
| 1381   | Layout 1 | `199d53c20deb`  |
| 1379   | Layout 1 | `199d53c20deb`  |
| 1372   | Layout 1 | `199d53c20deb`  |
| 1366   | Layout 1 | `199d53c20deb`  |
| 1364   | Layout 1 | `199d53c20deb`  |
| 1363   | Layout 1 | `199d53c20deb`  |
| 1360   | Layout 1 | `199d53c20deb`  |
| 1358   | Layout 1 | `199d53c20deb`  |
| 1355   | Layout 1 | `199d53c20deb`  |
| 1351   | Layout 1 | `199d53c20deb`  |
| 1348   | Layout 1 | `199d53c20deb`  |
| 1346   | Layout 1 | `199d53c20deb`  |
| 1341   | Layout 1 | `199d53c20deb`  |
| 1340   | Layout 1 | `199d53c20deb`  |
| 1338   | Layout 1 | `199d53c20deb`  |
| 1335   | Layout 1 | `199d53c20deb`  |
| 1333   | Layout 1 | `199d53c20deb`  |
| 1329   | Layout 1 | `199d53c20deb`  |
| 1327   | Layout 1 | `199d53c20deb`  |
| 1324   | Layout 1 | `199d53c20deb`  |
| 1321   | Layout 1 | `199d53c20deb`  |
| 1319   | Layout 1 | `199d53c20deb`  |
| 1318   | Layout 1 | `199d53c20deb`  |
| 1316   | Layout 1 | `199d53c20deb`  |
| 1313   | Layout 1 | `199d53c20deb`  |
| 1311   | Layout 1 | `199d53c20deb`  |
| 1309   | Layout 1 | `199d53c20deb`  |
| 1304   | Layout 1 | `199d53c20deb`  |
| 1292   | Layout 1 | `199d53c20deb`  |
| 1286   | Layout 1 | `199d53c20deb`  |
| 1280   | Layout 1 | `199d53c20deb`  |
| 1276   | Layout 1 | `199d53c20deb`  |
| 1267   | Layout 1 | `199d53c20deb`  |
| 1261   | Layout 1 | `199d53c20deb`  |
| 1256   | Layout 1 | `199d53c20deb`  |
| 1250   | Layout 1 | `199d53c20deb`  |
| 1246   | Layout 1 | `199d53c20deb`  |
| 1239   | Layout 1 | `199d53c20deb`  |
| 1230   | Layout 1 | `199d53c20deb`  |
| 1226   | Layout 1 | `199d53c20deb`  |
| 1220   | No file  | `199d53c20deb`  |
| 1217   | No file  | `199d53c20deb`  |
| 1211   | No file  | `199d53c20deb`  |
| 1210   | No file  | `199d53c20deb`  |
| 1208   | No file  | `199d53c20deb`  |
| 1203   | No file  | `199d53c20deb`  |
| 1197   | No file  | `199d53c20deb`  |
| 1194   | No file  | `199d53c20deb`  |
| 1192   | No file  | `199d53c20deb`  |
| 1187   | No file  | `199d53c20deb`  |
| 1183   | No file  | `199d53c20deb`  |
| 1177   | No file  | `199d53c20deb`  |
| 1173   | No file  | `199d53c20deb`  |
| 1167   | No file  | `199d53c20deb`  |
| 1164   | No file  | `199d53c20deb`  |
| 1156   | No file  | `199d53c20deb`  |
| 1149   | No file  | `199d53c20deb`  |
| 1144   | No file  | `199d53c20deb`  |
| 1137   | No file  | `199d53c20deb`  |
| 1132   | No file  | `199d53c20deb`  |
| 1127   | No file  | `199d53c20deb`  |
| 1122   | No file  | `199d53c20deb`  |
| 1118   | No file  | `199d53c20deb`  |
| 1114   | No file  | `199d53c20deb`  |
| 1109   | No file  | `199d53c20deb`  |
| 1102   | No file  | `199d53c20deb`  |
| 1096   | No file  | `199d53c20deb`  |
| 1088   | No file  | `199d53c20deb`  |
| 1081   | No file  | `199d53c20deb`  |
| 1076   | No file  | `199d53c20deb`  |
| 1069   | No file  | `199d53c20deb`  |
| 1064   | No file  | `199d53c20deb`  |
| 1058   | No file  | `199d53c20deb`  |
| 1051   | No file  | `199d53c20deb`  |
| 1044   | No file  | `199d53c20deb`  |
| 1036   | No file  | `199d53c20deb`  |
| 1026   | No file  | `199d53c20deb`  |
| 1016   | No file  | `199d53c20deb`  |
| 1009   | No file  | `199d53c20deb`  |
| 1005   | No file  | `199d53c20deb`  |
| 1000   | No file  | `199d53c20deb`  |
| 998    | No file  | `199d53c20deb`  |
| 990    | No file  | `199d53c20deb`  |
| 979    | No file  | `199d53c20deb`  |
| 972    | No file  | `199d53c20deb`  |
| 963    | No file  | `199d53c20deb`  |
| 955    | No file  | `199d53c20deb`  |
| 946    | No file  | `199d53c20deb`  |
| 938    | No file  | `199d53c20deb`  |
| 927    | No file  | `199d53c20deb`  |
| 911    | No file  | `199d53c20deb`  |
| 904    | No file  | `199d53c20deb`  |
| 899    | No file  | `199d53c20deb`  |
| 894    | No file  | `199d53c20deb`  |
| 885    | No file  | `199d53c20deb`  |
| 879    | No file  | `199d53c20deb`  |
| 872    | No file  | `199d53c20deb`  |
| 864    | No file  | `199d53c20deb`  |
| 855    | No file  | `199d53c20deb`  |
| 853    | No file  | `199d53c20deb`  |
| 845    | No file  | `199d53c20deb`  |
| 837    | No file  | `199d53c20deb`  |
| 829    | No file  | `199d53c20deb`  |
| 822    | No file  | `199d53c20deb`  |
| 814    | No file  | `199d53c20deb`  |
| 805    | No file  | `199d53c20deb`  |
| 794    | No file  | `199d53c20deb`  |
| 787    | No file  | `199d53c20deb`  |
| 780    | No file  | `199d53c20deb`  |
| 771    | No file  | `199d53c20deb`  |
| 760    | No file  | `199d53c20deb`  |
| 748    | No file  | `199d53c20deb`  |
| 741    | No file  | `199d53c20deb`  |
| 736    | No file  | `199d53c20deb`  |
| 731    | No file  | `199d53c20deb`  |
| 723    | No file  | `199d53c20deb`  |
| 711    | No file  | `199d53c20deb`  |
| 707    | No file  | `199d53c20deb`  |
| 697    | No file  | `199d53c20deb`  |
| 689    | No file  | `199d53c20deb`  |
| 683    | No file  | `199d53c20deb`  |
| 678    | No file  | `199d53c20deb`  |
| 670    | No file  | `199d53c20deb`  |
| 661    | No file  | `199d53c20deb`  |
| 656    | No file  | `199d53c20deb`  |
| 652    | No file  | `199d53c20deb`  |
| 643    | No file  | `199d53c20deb`  |
| 637    | No file  | `199d53c20deb`  |
| 630    | No file  | `199d53c20deb`  |
| 627    | No file  | `199d53c20deb`  |
| 621    | No file  | `199d53c20deb`  |
| 617    | No file  | `199d53c20deb`  |
| 615    | No file  | `199d53c20deb`  |
| 606    | No file  | `199d53c20deb`  |
| 599    | No file  | `199d53c20deb`  |
| 592    | No file  | `199d53c20deb`  |
| 586    | No file  | `199d53c20deb`  |
| 577    | No file  | `199d53c20deb`  |
| 569    | No file  | `199d53c20deb`  |
| 561    | No file  | `199d53c20deb`  |
| 554    | No file  | `199d53c20deb`  |
| 542    | No file  | `199d53c20deb`  |
| 532    | No file  | `199d53c20deb`  |
| 531    | No file  | `199d53c20deb`  |
| 526    | No file  | `199d53c20deb`  |
| 521    | No file  | `199d53c20deb`  |
| 517    | No file  | `199d53c20deb`  |
| 510    | No file  | `199d53c20deb`  |
| 508    | No file  | `199d53c20deb`  |
| 504    | No file  | `199d53c20deb`  |
| 497    | No file  | `199d53c20deb`  |
| 491    | No file  | `199d53c20deb`  |
| 485    | No file  | `199d53c20deb`  |
| 478    | No file  | `199d53c20deb`  |
| 472    | No file  | `199d53c20deb`  |
| 466    | No file  | `199d53c20deb`  |
| 457    | No file  | `199d53c20deb`  |
| 452    | No file  | `199d53c20deb`  |
| 449    | No file  | `199d53c20deb`  |
| 435    | No file  | `199d53c20deb`  |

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
| `+0x02` | u8   | unknown_02 | Fusion key byte 2: `0` on every row, as `unknown_04` of `pet.dbss`                  |
| `+0x03` | u8   | tier       | Fusion key byte 3: `tier`, from 0 (Tier 1); `0` to `3` on client 3474              |
| `+0x04` | u32  | pet_id     | A [`pet.dbss`](../dbss/pet_dbss.md) `pet_id` whose four key bytes equal this row's          |

## Layout 1

`pet_id` is a u16.

### Row (6 bytes)

| Offset  | Type | Field      | Notes                                                                              |
| ------- | ---- | ---------- | ---------------------------------------------------------------------------------- |
| `+0x00` | u8   | variant | |
| `+0x01` | u8   | species | |
| `+0x02` | u8   | unknown_02 | |
| `+0x03` | u8   | tier | |
| `+0x04` | u16  | pet_id | |

## Pets per Key

On client 3474 the 1,287 rows hold 903 fusion keys and 1,287 different
pets. 805 keys have one pet. The largest groups are the four keys of
species `23`, variant `1` (one per tier), with 53 pets each of different
LOC names (Boar, Worm, Saurus, Lizard, Iguana); five keys of species `1`
(Cat) hold 6 to 9 pets each.

Which pets have a row (client 3474, against the 2,009 `pet.dbss` records):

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

The fusion key is the 2016 `gc::PetStaticStatus` member `_fusionKey`, a u32
the pet doc splits into `variant`, `species`, a zero byte and `tier`, and
the 2016 client keys `gc::PetFusionStaticStatus` with a `gc::PetFusionKey`
of one u32 `_value`. The four bytes of every row equal the four bytes of
its pet in `pet.dbss` (1,287 of 1,287 rows, client 3474), so the fields
take the `pet.dbss` names; the zero byte keeps an `unknown_` name there
too. The `Pet_Fusion_Table` of a private server on client 519 (4 rows:
`Tier`, `SelectRate_0`, `SelectTier_0`, `SelectRate_1`, `SelectTier_1`) is
the source of
[`petfusionnew.dbss`](../dbss/petfusionnew_dbss.md), not of this file. A private
server's `DataSheets.bexcel` on client 1784 has no sheet with `Possible` in
its name, and its server dump has no `PossibleFusion` text.

## Notes

- Clients 1485, 1784, 2107, 2519, 3002 and 3251 ship the file with the
  same row layout; client 1784 has 986 rows.
- No client Lua reads the file. The exchange window
  (`panel_window_petfusion_all_1.luac`) sends the pets with
  `ToClient_pushFusionPetList(petNo, index)` and lets the player pick the
  look of one of them (`openSelectLook`); the new pet's tier comes from
  [`petfusionnew.dbss`](../dbss/petfusionnew_dbss.md).
- The installed `BlackDesert64.exe` (client 3474) holds no
  `possiblefusionpet` or `PossibleFusion` text as ASCII or UTF-16.

## Open Questions

### How the Exchange Uses the Groups

A fusion key with several pets (the 53 of species `23`) would need a rule
to pick one of them as the exchange result: the first row, a random row,
or a match on another field. The client Lua sends only the pet numbers and
the chosen look, so the pick happens on the server.

### Rows Only for `acquire_type_id` Other Than 0

The split by `acquire_type_id` in Pets per Key holds on all 1,565 pets
below Tier 5 on client 3474. Whether the compiler leaves those pets out on
purpose (the exchange then cannot give them) or the split follows from
another column is not in the client data.
