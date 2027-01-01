# `producttool.dbss` Format

## Purpose

One value per fishing rod or float and enhancement level, named
`AutofishingTimePercents` in the source sheet. On client 3474 the file holds
22 records: Cedar Float at each level from 0 to 10, and eleven fishing rods
at level 0. The value is `1,000,000` for Cedar Float, the Triple-Float
Fishing Rod and four rods that catch several fish at once, and `500,000`
for the Splendid and Lucky Silver and Golden Fishing Rods. What the client
does with it is open (see Open Questions). "Product" is the client's word
for life skills; the item descriptions call a fishing rod "a gathering
tool". Companion `producttooloffset.dbss` lists where every record sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records      | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------------ | --------- |
| 2      | 1346 and later | `producttool.dbss`       | 620   | 22 Record    | 28        |
| 2      | 1346 and later | `producttooloffset.dbss` | 268   | 22 Index Row | 12        |
| 1      | 1267 to 1341   | `producttool.dbss`       | 436   | 18 Record    | 24        |
| 1      | 1267 to 1341   | `producttooloffset.dbss` | 220   | 18 Index Row | 12        |

| Layout | File                     | Known          | Unknown    |
| ------ | ------------------------ | -------------- | ---------- |
| 2      | `producttool.dbss`       | 620 B (100.0%) | 0 B (0.0%) |
| 2      | `producttooloffset.dbss` | 268 B (100.0%) | 0 B (0.0%) |
| 1      | `producttool.dbss`       | 436 B (100.0%) | 0 B (0.0%) |
| 1      | `producttooloffset.dbss` | 220 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `49c1ac6fe085`  |
| 3561   | Layout 2 | `49c1ac6fe085`  |
| 3537   | Layout 2 | `49c1ac6fe085`  |
| 3483   | Layout 2 | `49c1ac6fe085`  |
| 3482   | Layout 2 | `49c1ac6fe085`  |
| 3474   | Layout 2 | `49c1ac6fe085`  |
| 3473   | Layout 2 | `49c1ac6fe085`  |
| 3464   | Layout 2 | `49c1ac6fe085`  |
| 3458   | Layout 2 | `49c1ac6fe085`  |
| 3454   | Layout 2 | `49c1ac6fe085`  |
| 3444   | Layout 2 | `49c1ac6fe085`  |
| 3435   | Layout 2 | `49c1ac6fe085`  |
| 3426   | Layout 2 | `49c1ac6fe085`  |
| 3418   | Layout 2 | `49c1ac6fe085`  |
| 3412   | Layout 2 | `49c1ac6fe085`  |
| 3402   | Layout 2 | `49c1ac6fe085`  |
| 3396   | Layout 2 | `49c1ac6fe085`  |
| 3387   | Layout 2 | `49c1ac6fe085`  |
| 3381   | Layout 2 | `49c1ac6fe085`  |
| 3373   | Layout 2 | `49c1ac6fe085`  |
| 3364   | Layout 2 | `49c1ac6fe085`  |
| 3356   | Layout 2 | `49c1ac6fe085`  |
| 3349   | Layout 2 | `49c1ac6fe085`  |
| 3342   | Layout 2 | `49c1ac6fe085`  |
| 3335   | Layout 2 | `49c1ac6fe085`  |
| 3326   | Layout 2 | `49c1ac6fe085`  |
| 3321   | Layout 2 | `49c1ac6fe085`  |
| 3314   | Layout 2 | `49c1ac6fe085`  |
| 3303   | Layout 2 | `49c1ac6fe085`  |
| 3302   | Layout 2 | `49c1ac6fe085`  |
| 3293   | Layout 2 | `49c1ac6fe085`  |
| 3283   | Layout 2 | `49c1ac6fe085`  |
| 3275   | Layout 2 | `49c1ac6fe085`  |
| 3267   | Layout 2 | `49c1ac6fe085`  |
| 3258   | Layout 2 | `49c1ac6fe085`  |
| 3251   | Layout 2 | `49c1ac6fe085`  |
| 3242   | Layout 2 | `49c1ac6fe085`  |
| 3235   | Layout 2 | `49c1ac6fe085`  |
| 3229   | Layout 2 | `49c1ac6fe085`  |
| 3212   | Layout 2 | `49c1ac6fe085`  |
| 3203   | Layout 2 | `49c1ac6fe085`  |
| 3193   | Layout 2 | `49c1ac6fe085`  |
| 3186   | Layout 2 | `49c1ac6fe085`  |
| 3177   | Layout 2 | `49c1ac6fe085`  |
| 3169   | Layout 2 | `49c1ac6fe085`  |
| 3158   | Layout 2 | `49c1ac6fe085`  |
| 3151   | Layout 2 | `49c1ac6fe085`  |
| 3144   | Layout 2 | `49c1ac6fe085`  |
| 3133   | Layout 2 | `49c1ac6fe085`  |
| 3125   | Layout 2 | `49c1ac6fe085`  |
| 3118   | Layout 2 | `49c1ac6fe085`  |
| 3111   | Layout 2 | `49c1ac6fe085`  |
| 3103   | Layout 2 | `49c1ac6fe085`  |
| 3095   | Layout 2 | `49c1ac6fe085`  |
| 3086   | Layout 2 | `49c1ac6fe085`  |
| 3072   | Layout 2 | `49c1ac6fe085`  |
| 3062   | Layout 2 | `49c1ac6fe085`  |
| 3052   | Layout 2 | `49c1ac6fe085`  |
| 3045   | Layout 2 | `49c1ac6fe085`  |
| 3037   | Layout 2 | `49c1ac6fe085`  |
| 3030   | Layout 2 | `49c1ac6fe085`  |
| 3021   | Layout 2 | `49c1ac6fe085`  |
| 3012   | Layout 2 | `49c1ac6fe085`  |
| 3002   | Layout 2 | `49c1ac6fe085`  |
| 2995   | Layout 2 | `49c1ac6fe085`  |
| 2987   | Layout 2 | `49c1ac6fe085`  |
| 2978   | Layout 2 | `49c1ac6fe085`  |
| 2970   | Layout 2 | `49c1ac6fe085`  |
| 2959   | Layout 2 | `49c1ac6fe085`  |
| 2951   | Layout 2 | `49c1ac6fe085`  |
| 2942   | Layout 2 | `49c1ac6fe085`  |
| 2935   | Layout 2 | `49c1ac6fe085`  |
| 2932   | Layout 2 | `49c1ac6fe085`  |
| 2923   | Layout 2 | `49c1ac6fe085`  |
| 2919   | Layout 2 | `49c1ac6fe085`  |
| 2907   | Layout 2 | `49c1ac6fe085`  |
| 2900   | Layout 2 | `49c1ac6fe085`  |
| 2891   | Layout 2 | `49c1ac6fe085`  |
| 2882   | Layout 2 | `49c1ac6fe085`  |
| 2872   | Layout 2 | `49c1ac6fe085`  |
| 2863   | Layout 2 | `49c1ac6fe085`  |
| 2855   | Layout 2 | `49c1ac6fe085`  |
| 2849   | Layout 2 | `49c1ac6fe085`  |
| 2844   | Layout 2 | `49c1ac6fe085`  |
| 2834   | Layout 2 | `49c1ac6fe085`  |
| 2825   | Layout 2 | `49c1ac6fe085`  |
| 2819   | Layout 2 | `49c1ac6fe085`  |
| 2811   | Layout 2 | `49c1ac6fe085`  |
| 2803   | Layout 2 | `49c1ac6fe085`  |
| 2794   | Layout 2 | `49c1ac6fe085`  |
| 2783   | Layout 2 | `49c1ac6fe085`  |
| 2774   | Layout 2 | `49c1ac6fe085`  |
| 2765   | Layout 2 | `49c1ac6fe085`  |
| 2756   | Layout 2 | `49c1ac6fe085`  |
| 2750   | Layout 2 | `49c1ac6fe085`  |
| 2743   | Layout 2 | `49c1ac6fe085`  |
| 2736   | Layout 2 | `49c1ac6fe085`  |
| 2726   | Layout 2 | `49c1ac6fe085`  |
| 2717   | Layout 2 | `49c1ac6fe085`  |
| 2709   | Layout 2 | `49c1ac6fe085`  |
| 2703   | Layout 2 | `49c1ac6fe085`  |
| 2695   | Layout 2 | `49c1ac6fe085`  |
| 2684   | Layout 2 | `49c1ac6fe085`  |
| 2672   | Layout 2 | `49c1ac6fe085`  |
| 2665   | Layout 2 | `49c1ac6fe085`  |
| 2657   | Layout 2 | `49c1ac6fe085`  |
| 2649   | Layout 2 | `49c1ac6fe085`  |
| 2644   | Layout 2 | `49c1ac6fe085`  |
| 2637   | Layout 2 | `49c1ac6fe085`  |
| 2629   | Layout 2 | `49c1ac6fe085`  |
| 2619   | Layout 2 | `49c1ac6fe085`  |
| 2612   | Layout 2 | `49c1ac6fe085`  |
| 2606   | Layout 2 | `49c1ac6fe085`  |
| 2602   | Layout 2 | `49c1ac6fe085`  |
| 2601   | Layout 2 | `49c1ac6fe085`  |
| 2592   | Layout 2 | `49c1ac6fe085`  |
| 2583   | Layout 2 | `49c1ac6fe085`  |
| 2575   | Layout 2 | `49c1ac6fe085`  |
| 2567   | Layout 2 | `49c1ac6fe085`  |
| 2560   | Layout 2 | `49c1ac6fe085`  |
| 2553   | Layout 2 | `49c1ac6fe085`  |
| 2545   | Layout 2 | `49c1ac6fe085`  |
| 2538   | Layout 2 | `49c1ac6fe085`  |
| 2529   | Layout 2 | `49c1ac6fe085`  |
| 2519   | Layout 2 | `49c1ac6fe085`  |
| 2513   | Layout 2 | `49c1ac6fe085`  |
| 2510   | Layout 2 | `49c1ac6fe085`  |
| 2507   | Layout 2 | `49c1ac6fe085`  |
| 2503   | Layout 2 | `49c1ac6fe085`  |
| 2498   | Layout 2 | `49c1ac6fe085`  |
| 2492   | Layout 2 | `49c1ac6fe085`  |
| 2487   | Layout 2 | `49c1ac6fe085`  |
| 2480   | Layout 2 | `49c1ac6fe085`  |
| 2474   | Layout 2 | `49c1ac6fe085`  |
| 2468   | Layout 2 | `49c1ac6fe085`  |
| 2460   | Layout 2 | `49c1ac6fe085`  |
| 2453   | Layout 2 | `49c1ac6fe085`  |
| 2444   | Layout 2 | `49c1ac6fe085`  |
| 2438   | Layout 2 | `49c1ac6fe085`  |
| 2434   | Layout 2 | `49c1ac6fe085`  |
| 2429   | Layout 2 | `49c1ac6fe085`  |
| 2421   | Layout 2 | `49c1ac6fe085`  |
| 2414   | Layout 2 | `49c1ac6fe085`  |
| 2407   | Layout 2 | `49c1ac6fe085`  |
| 2401   | Layout 2 | `49c1ac6fe085`  |
| 2397   | Layout 2 | `49c1ac6fe085`  |
| 2393   | Layout 2 | `49c1ac6fe085`  |
| 2384   | Layout 2 | `49c1ac6fe085`  |
| 2378   | Layout 2 | `49c1ac6fe085`  |
| 2372   | Layout 2 | `49c1ac6fe085`  |
| 2358   | Layout 2 | `49c1ac6fe085`  |
| 2352   | Layout 2 | `49c1ac6fe085`  |
| 2347   | Layout 2 | `49c1ac6fe085`  |
| 2343   | Layout 2 | `49c1ac6fe085`  |
| 2335   | Layout 2 | `49c1ac6fe085`  |
| 2327   | Layout 2 | `49c1ac6fe085`  |
| 2324   | Layout 2 | `49c1ac6fe085`  |
| 2319   | Layout 2 | `49c1ac6fe085`  |
| 2313   | Layout 2 | `49c1ac6fe085`  |
| 2308   | Layout 2 | `49c1ac6fe085`  |
| 2302   | Layout 2 | `49c1ac6fe085`  |
| 2295   | Layout 2 | `49c1ac6fe085`  |
| 2290   | Layout 2 | `49c1ac6fe085`  |
| 2284   | Layout 2 | `49c1ac6fe085`  |
| 2276   | Layout 2 | `49c1ac6fe085`  |
| 2269   | Layout 2 | `49c1ac6fe085`  |
| 2259   | Layout 2 | `49c1ac6fe085`  |
| 2250   | Layout 2 | `49c1ac6fe085`  |
| 2243   | Layout 2 | `49c1ac6fe085`  |
| 2235   | Layout 2 | `49c1ac6fe085`  |
| 2229   | Layout 2 | `49c1ac6fe085`  |
| 2224   | Layout 2 | `49c1ac6fe085`  |
| 2218   | Layout 2 | `49c1ac6fe085`  |
| 2215   | Layout 2 | `49c1ac6fe085`  |
| 2207   | Layout 2 | `49c1ac6fe085`  |
| 2203   | Layout 2 | `49c1ac6fe085`  |
| 2196   | Layout 2 | `49c1ac6fe085`  |
| 2192   | Layout 2 | `49c1ac6fe085`  |
| 2189   | Layout 2 | `49c1ac6fe085`  |
| 2183   | Layout 2 | `49c1ac6fe085`  |
| 2179   | Layout 2 | `49c1ac6fe085`  |
| 2171   | Layout 2 | `49c1ac6fe085`  |
| 2163   | Layout 2 | `49c1ac6fe085`  |
| 2156   | Layout 2 | `49c1ac6fe085`  |
| 2151   | Layout 2 | `49c1ac6fe085`  |
| 2147   | Layout 2 | `49c1ac6fe085`  |
| 2142   | Layout 2 | `49c1ac6fe085`  |
| 2138   | Layout 2 | `49c1ac6fe085`  |
| 2134   | Layout 2 | `49c1ac6fe085`  |
| 2130   | Layout 2 | `49c1ac6fe085`  |
| 2122   | Layout 2 | `49c1ac6fe085`  |
| 2107   | Layout 2 | `49c1ac6fe085`  |
| 2098   | Layout 2 | `49c1ac6fe085`  |
| 2089   | Layout 2 | `49c1ac6fe085`  |
| 2081   | Layout 2 | `49c1ac6fe085`  |
| 2073   | Layout 2 | `49c1ac6fe085`  |
| 2067   | Layout 2 | `49c1ac6fe085`  |
| 2063   | Layout 2 | `49c1ac6fe085`  |
| 2059   | Layout 2 | `49c1ac6fe085`  |
| 2052   | Layout 2 | `49c1ac6fe085`  |
| 2044   | Layout 2 | `49c1ac6fe085`  |
| 2039   | Layout 2 | `49c1ac6fe085`  |
| 2032   | Layout 2 | `49c1ac6fe085`  |
| 2025   | Layout 2 | `49c1ac6fe085`  |
| 2011   | Layout 2 | `49c1ac6fe085`  |
| 2005   | Layout 2 | `49c1ac6fe085`  |
| 2000   | Layout 2 | `49c1ac6fe085`  |
| 1996   | Layout 2 | `49c1ac6fe085`  |
| 1991   | Layout 2 | `49c1ac6fe085`  |
| 1985   | Layout 2 | `49c1ac6fe085`  |
| 1980   | Layout 2 | `49c1ac6fe085`  |
| 1969   | Layout 2 | `49c1ac6fe085`  |
| 1964   | Layout 2 | `49c1ac6fe085`  |
| 1958   | Layout 2 | `49c1ac6fe085`  |
| 1950   | Layout 2 | `49c1ac6fe085`  |
| 1945   | Layout 2 | `49c1ac6fe085`  |
| 1937   | Layout 2 | `49c1ac6fe085`  |
| 1933   | Layout 2 | `49c1ac6fe085`  |
| 1927   | Layout 2 | `49c1ac6fe085`  |
| 1921   | Layout 2 | `49c1ac6fe085`  |
| 1914   | Layout 2 | `49c1ac6fe085`  |
| 1908   | Layout 2 | `49c1ac6fe085`  |
| 1897   | Layout 2 | `49c1ac6fe085`  |
| 1892   | Layout 2 | `49c1ac6fe085`  |
| 1886   | Layout 2 | `49c1ac6fe085`  |
| 1881   | Layout 2 | `49c1ac6fe085`  |
| 1871   | Layout 2 | `49c1ac6fe085`  |
| 1866   | Layout 2 | `49c1ac6fe085`  |
| 1862   | Layout 2 | `49c1ac6fe085`  |
| 1854   | Layout 2 | `49c1ac6fe085`  |
| 1846   | Layout 2 | `49c1ac6fe085`  |
| 1838   | Layout 2 | `49c1ac6fe085`  |
| 1832   | Layout 2 | `49c1ac6fe085`  |
| 1826   | Layout 2 | `49c1ac6fe085`  |
| 1822   | Layout 2 | `49c1ac6fe085`  |
| 1818   | Layout 2 | `49c1ac6fe085`  |
| 1804   | Layout 2 | `49c1ac6fe085`  |
| 1794   | Layout 2 | `49c1ac6fe085`  |
| 1790   | Layout 2 | `49c1ac6fe085`  |
| 1784   | Layout 2 | `49c1ac6fe085`  |
| 1774   | Layout 2 | `49c1ac6fe085`  |
| 1771   | Layout 2 | `49c1ac6fe085`  |
| 1762   | Layout 2 | `49c1ac6fe085`  |
| 1759   | Layout 2 | `49c1ac6fe085`  |
| 1754   | Layout 2 | `49c1ac6fe085`  |
| 1749   | Layout 2 | `49c1ac6fe085`  |
| 1743   | Layout 2 | `49c1ac6fe085`  |
| 1737   | Layout 2 | `49c1ac6fe085`  |
| 1731   | Layout 2 | `49c1ac6fe085`  |
| 1725   | Layout 2 | `49c1ac6fe085`  |
| 1717   | Layout 2 | `49c1ac6fe085`  |
| 1710   | Layout 2 | `49c1ac6fe085`  |
| 1704   | Layout 2 | `49c1ac6fe085`  |
| 1698   | Layout 2 | `49c1ac6fe085`  |
| 1690   | Layout 2 | `49c1ac6fe085`  |
| 1685   | Layout 2 | `49c1ac6fe085`  |
| 1680   | Layout 2 | `49c1ac6fe085`  |
| 1674   | Layout 2 | `49c1ac6fe085`  |
| 1668   | Layout 2 | `49c1ac6fe085`  |
| 1659   | Layout 2 | `49c1ac6fe085`  |
| 1649   | Layout 2 | `49c1ac6fe085`  |
| 1642   | Layout 2 | `49c1ac6fe085`  |
| 1636   | Layout 2 | `49c1ac6fe085`  |
| 1628   | Layout 2 | `49c1ac6fe085`  |
| 1622   | Layout 2 | `49c1ac6fe085`  |
| 1614   | Layout 2 | `49c1ac6fe085`  |
| 1608   | Layout 2 | `49c1ac6fe085`  |
| 1602   | Layout 2 | `49c1ac6fe085`  |
| 1598   | Layout 2 | `49c1ac6fe085`  |
| 1594   | Layout 2 | `49c1ac6fe085`  |
| 1590   | Layout 2 | `49c1ac6fe085`  |
| 1587   | Layout 2 | `49c1ac6fe085`  |
| 1584   | Layout 2 | `49c1ac6fe085`  |
| 1579   | Layout 2 | `49c1ac6fe085`  |
| 1572   | Layout 2 | `49c1ac6fe085`  |
| 1565   | Layout 2 | `49c1ac6fe085`  |
| 1559   | Layout 2 | `49c1ac6fe085`  |
| 1554   | Layout 2 | `49c1ac6fe085`  |
| 1547   | Layout 2 | `49c1ac6fe085`  |
| 1537   | Layout 2 | `49c1ac6fe085`  |
| 1529   | Layout 2 | `49c1ac6fe085`  |
| 1524   | Layout 2 | `49c1ac6fe085`  |
| 1519   | Layout 2 | `49c1ac6fe085`  |
| 1509   | Layout 2 | `49c1ac6fe085`  |
| 1506   | Layout 2 | `49c1ac6fe085`  |
| 1504   | Layout 2 | `49c1ac6fe085`  |
| 1500   | Layout 2 | `49c1ac6fe085`  |
| 1493   | Layout 2 | `49c1ac6fe085`  |
| 1489   | Layout 2 | `49c1ac6fe085`  |
| 1485   | Layout 2 | `49c1ac6fe085`  |
| 1481   | Layout 2 | `49c1ac6fe085`  |
| 1474   | Layout 2 | `49c1ac6fe085`  |
| 1466   | Layout 2 | `49c1ac6fe085`  |
| 1462   | Layout 2 | `49c1ac6fe085`  |
| 1459   | Layout 2 | `49c1ac6fe085`  |
| 1453   | Layout 2 | `49c1ac6fe085`  |
| 1450   | Layout 2 | `49c1ac6fe085`  |
| 1445   | Layout 2 | `49c1ac6fe085`  |
| 1439   | Layout 2 | `49c1ac6fe085`  |
| 1433   | Layout 2 | `49c1ac6fe085`  |
| 1430   | Layout 2 | `49c1ac6fe085`  |
| 1426   | Layout 2 | `49c1ac6fe085`  |
| 1421   | Layout 2 | `49c1ac6fe085`  |
| 1417   | Layout 2 | `49c1ac6fe085`  |
| 1416   | Layout 2 | `49c1ac6fe085`  |
| 1409   | Layout 2 | `49c1ac6fe085`  |
| 1405   | Layout 2 | `49c1ac6fe085`  |
| 1401   | Layout 2 | `49c1ac6fe085`  |
| 1396   | Layout 2 | `49c1ac6fe085`  |
| 1391   | Layout 2 | `49c1ac6fe085`  |
| 1390   | Layout 2 | `49c1ac6fe085`  |
| 1386   | Layout 2 | `49c1ac6fe085`  |
| 1381   | Layout 2 | `49c1ac6fe085`  |
| 1379   | Layout 2 | `49c1ac6fe085`  |
| 1372   | Layout 2 | `49c1ac6fe085`  |
| 1366   | Layout 2 | `49c1ac6fe085`  |
| 1364   | Layout 2 | `49c1ac6fe085`  |
| 1363   | Layout 2 | `49c1ac6fe085`  |
| 1360   | Layout 2 | `49c1ac6fe085`  |
| 1358   | Layout 2 | `49c1ac6fe085`  |
| 1355   | Layout 2 | `49c1ac6fe085`  |
| 1351   | Layout 2 | `49c1ac6fe085`  |
| 1348   | Layout 2 | `49c1ac6fe085`  |
| 1346   | Layout 2 | `49c1ac6fe085`  |
| 1341   | Layout 1 | `49c1ac6fe085`  |
| 1340   | Layout 1 | `49c1ac6fe085`  |
| 1338   | Layout 1 | `49c1ac6fe085`  |
| 1335   | Layout 1 | `49c1ac6fe085`  |
| 1333   | Layout 1 | `49c1ac6fe085`  |
| 1329   | Layout 1 | `49c1ac6fe085`  |
| 1327   | Layout 1 | `49c1ac6fe085`  |
| 1324   | Layout 1 | `49c1ac6fe085`  |
| 1321   | Layout 1 | `49c1ac6fe085`  |
| 1319   | Layout 1 | `49c1ac6fe085`  |
| 1318   | Layout 1 | `49c1ac6fe085`  |
| 1316   | Layout 1 | `49c1ac6fe085`  |
| 1313   | Layout 1 | `49c1ac6fe085`  |
| 1311   | Layout 1 | `49c1ac6fe085`  |
| 1309   | Layout 1 | `49c1ac6fe085`  |
| 1304   | Layout 1 | `49c1ac6fe085`  |
| 1292   | Layout 1 | `49c1ac6fe085`  |
| 1286   | Layout 1 | `49c1ac6fe085`  |
| 1280   | Layout 1 | `49c1ac6fe085`  |
| 1276   | Layout 1 | `49c1ac6fe085`  |
| 1267   | Layout 1 | `49c1ac6fe085`  |
| 1261   | No file  | `49c1ac6fe085`  |
| 1256   | No file  | `49c1ac6fe085`  |
| 1250   | No file  | `49c1ac6fe085`  |
| 1246   | No file  | `49c1ac6fe085`  |
| 1239   | No file  | `49c1ac6fe085`  |
| 1230   | No file  | `49c1ac6fe085`  |
| 1226   | No file  | `49c1ac6fe085`  |
| 1220   | No file  | `49c1ac6fe085`  |
| 1217   | No file  | `49c1ac6fe085`  |
| 1211   | No file  | `49c1ac6fe085`  |
| 1210   | No file  | `49c1ac6fe085`  |
| 1208   | No file  | `49c1ac6fe085`  |
| 1203   | No file  | `49c1ac6fe085`  |
| 1197   | No file  | `49c1ac6fe085`  |
| 1194   | No file  | `49c1ac6fe085`  |
| 1192   | No file  | `49c1ac6fe085`  |
| 1187   | No file  | `49c1ac6fe085`  |
| 1183   | No file  | `49c1ac6fe085`  |
| 1177   | No file  | `49c1ac6fe085`  |
| 1173   | No file  | `49c1ac6fe085`  |
| 1167   | No file  | `49c1ac6fe085`  |
| 1164   | No file  | `49c1ac6fe085`  |
| 1156   | No file  | `49c1ac6fe085`  |
| 1149   | No file  | `49c1ac6fe085`  |
| 1144   | No file  | `49c1ac6fe085`  |
| 1137   | No file  | `49c1ac6fe085`  |
| 1132   | No file  | `49c1ac6fe085`  |
| 1127   | No file  | `49c1ac6fe085`  |
| 1122   | No file  | `49c1ac6fe085`  |
| 1118   | No file  | `49c1ac6fe085`  |
| 1114   | No file  | `49c1ac6fe085`  |
| 1109   | No file  | `49c1ac6fe085`  |
| 1102   | No file  | `49c1ac6fe085`  |
| 1096   | No file  | `49c1ac6fe085`  |
| 1088   | No file  | `49c1ac6fe085`  |
| 1081   | No file  | `49c1ac6fe085`  |
| 1076   | No file  | `49c1ac6fe085`  |
| 1069   | No file  | `49c1ac6fe085`  |
| 1064   | No file  | `49c1ac6fe085`  |
| 1058   | No file  | `49c1ac6fe085`  |
| 1051   | No file  | `49c1ac6fe085`  |
| 1044   | No file  | `49c1ac6fe085`  |
| 1036   | No file  | `49c1ac6fe085`  |
| 1026   | No file  | `49c1ac6fe085`  |
| 1016   | No file  | `49c1ac6fe085`  |
| 1009   | No file  | `49c1ac6fe085`  |
| 1005   | No file  | `49c1ac6fe085`  |
| 1000   | No file  | `49c1ac6fe085`  |
| 998    | No file  | `49c1ac6fe085`  |
| 990    | No file  | `49c1ac6fe085`  |
| 979    | No file  | `49c1ac6fe085`  |
| 972    | No file  | `49c1ac6fe085`  |
| 963    | No file  | `49c1ac6fe085`  |
| 955    | No file  | `49c1ac6fe085`  |
| 946    | No file  | `49c1ac6fe085`  |
| 938    | No file  | `49c1ac6fe085`  |
| 927    | No file  | `49c1ac6fe085`  |
| 911    | No file  | `49c1ac6fe085`  |
| 904    | No file  | `49c1ac6fe085`  |
| 899    | No file  | `49c1ac6fe085`  |
| 894    | No file  | `49c1ac6fe085`  |
| 885    | No file  | `49c1ac6fe085`  |
| 879    | No file  | `49c1ac6fe085`  |
| 872    | No file  | `49c1ac6fe085`  |
| 864    | No file  | `49c1ac6fe085`  |
| 855    | No file  | `49c1ac6fe085`  |
| 853    | No file  | `49c1ac6fe085`  |
| 845    | No file  | `49c1ac6fe085`  |
| 837    | No file  | `49c1ac6fe085`  |
| 829    | No file  | `49c1ac6fe085`  |
| 822    | No file  | `49c1ac6fe085`  |
| 814    | No file  | `49c1ac6fe085`  |
| 805    | No file  | `49c1ac6fe085`  |
| 794    | No file  | `49c1ac6fe085`  |
| 787    | No file  | `49c1ac6fe085`  |
| 780    | No file  | `49c1ac6fe085`  |
| 771    | No file  | `49c1ac6fe085`  |
| 760    | No file  | `49c1ac6fe085`  |
| 748    | No file  | `49c1ac6fe085`  |
| 741    | No file  | `49c1ac6fe085`  |
| 736    | No file  | `49c1ac6fe085`  |
| 731    | No file  | `49c1ac6fe085`  |
| 723    | No file  | `49c1ac6fe085`  |
| 711    | No file  | `49c1ac6fe085`  |
| 707    | No file  | `49c1ac6fe085`  |
| 697    | No file  | `49c1ac6fe085`  |
| 689    | No file  | `49c1ac6fe085`  |
| 683    | No file  | `49c1ac6fe085`  |
| 678    | No file  | `49c1ac6fe085`  |
| 670    | No file  | `49c1ac6fe085`  |
| 661    | No file  | `49c1ac6fe085`  |
| 656    | No file  | `49c1ac6fe085`  |
| 652    | No file  | `49c1ac6fe085`  |
| 643    | No file  | `49c1ac6fe085`  |
| 637    | No file  | `49c1ac6fe085`  |
| 630    | No file  | `49c1ac6fe085`  |
| 627    | No file  | `49c1ac6fe085`  |
| 621    | No file  | `49c1ac6fe085`  |
| 617    | No file  | `49c1ac6fe085`  |
| 615    | No file  | `49c1ac6fe085`  |
| 606    | No file  | `49c1ac6fe085`  |
| 599    | No file  | `49c1ac6fe085`  |
| 592    | No file  | `49c1ac6fe085`  |
| 586    | No file  | `49c1ac6fe085`  |
| 577    | No file  | `49c1ac6fe085`  |
| 569    | No file  | `49c1ac6fe085`  |
| 561    | No file  | `49c1ac6fe085`  |
| 554    | No file  | `49c1ac6fe085`  |
| 542    | No file  | `49c1ac6fe085`  |
| 532    | No file  | `49c1ac6fe085`  |
| 531    | No file  | `49c1ac6fe085`  |
| 526    | No file  | `49c1ac6fe085`  |
| 521    | No file  | `49c1ac6fe085`  |
| 517    | No file  | `49c1ac6fe085`  |
| 510    | No file  | `49c1ac6fe085`  |
| 508    | No file  | `49c1ac6fe085`  |
| 504    | No file  | `49c1ac6fe085`  |
| 497    | No file  | `49c1ac6fe085`  |
| 491    | No file  | `49c1ac6fe085`  |
| 485    | No file  | `49c1ac6fe085`  |
| 478    | No file  | `49c1ac6fe085`  |
| 472    | No file  | `49c1ac6fe085`  |
| 466    | No file  | `49c1ac6fe085`  |
| 457    | No file  | `49c1ac6fe085`  |
| 452    | No file  | `49c1ac6fe085`  |
| 449    | No file  | `49c1ac6fe085`  |
| 435    | No file  | `49c1ac6fe085`  |

<!-- versions:end -->

## Companion Files

None. `producttooloffset.dbss` is the offset file of this table; the
records fill the main file, so the handler reads them in file order without
it. Item names come from LOC type 0 and icons from the `ITEM_ICON` lookup
index.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type          | Field   | Notes                                    |
| ------- | ------------- | ------- | ---------------------------------------- |
| `+0x00` | u32           | count   | Number of records; `22` on client 3474   |
| `+0x04` | Record[count] | records | See Record; not in item or level order   |

There is no `PABR` magic and no trailer: the file is `4 + count x 28` bytes
(620 on client 3474).

### Record (28 bytes)

| Offset  | Type | Field                     | Notes                                                                                   |
| ------- | ---- | ------------------------- | --------------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key                  | `enchant_level << 24 \| item_id`, as in `itemenchant.dbss`; equals the index row key    |
| `+0x04` | u32  | item_key_dup              | Repeats `item_key` on every record; the index row's `data_offset` points here           |
| `+0x08` | u32  | param_0                   | Sheet column `Param_0`, `0` on every record                                             |
| `+0x0C` | u32  | param_1                   | Sheet column `Param_1`, `0` on every record                                             |
| `+0x10` | u32  | param_2                   | Sheet column `Param_2`, `0` on every record                                             |
| `+0x14` | u32  | param_3                   | Sheet column `Param_3`, `0` on every record                                             |
| `+0x18` | u32  | autofishing_time_percents | Sheet column `AutofishingTimePercents`; `500,000` or `1,000,000` (client 3474)          |

`item_key` is unique. The parser splits it into `item_id` (low 24 bits) and
`enchant_level` (high 8 bits) with `split_item_key()` in
`_common/item_key.py`, and raises an error when `item_key_dup` differs.

### `producttooloffset.dbss`

| Offset  | Type             | Field | Notes                               |
| ------- | ---------------- | ----- | ----------------------------------- |
| `+0x00` | u32              | count | Equals the `producttool.dbss` count |
| `+0x04` | Index Row[count] | rows  | See Index Row                       |

The rows are the `[u32 key][u32 offset][u32 size]` rows of a PABR offset
table with no `PABR` magic and no trailer (268 bytes = 4 + 22 x 12 on
client 3474), read by `parse_bare_u32_offset_rows` in
`_common/pabr_offset.py`. They are not in the order of the main file.

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                                                  |
| ------- | ---- | ----------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | item_key    | The record's `item_key`                                                |
| `+0x04` | u32  | data_offset | Start of the record in the main file plus 4: points at `item_key_dup`  |
| `+0x08` | u32  | data_size   | Record length minus the 4-byte `item_key`: `24`                        |

## Layout 1

The record holds `item_key` once. An index row's `data_offset` points at it.

### Record (24 bytes)

| Offset  | Type | Field                     | Notes |
| ------- | ---- | ------------------------- | ----- |
| `+0x00` | u32  | item_key                  |       |
| `+0x04` | u32  | param_0                   |       |
| `+0x08` | u32  | param_1                   |       |
| `+0x0C` | u32  | param_2                   |       |
| `+0x10` | u32  | param_3                   |       |
| `+0x14` | u32  | autofishing_time_percents |       |

## Records

The records on client 3474, by item.

| Item ID | Item                                   | Levels | `autofishing_time_percents` |
| ------: | -------------------------------------- | ------ | --------------------------: |
| 16153   | Triple-Float Fishing Rod               | 0      | 1,000,000                   |
| 16169   | Cedar Float                            | 0-10   | 1,000,000                   |
| 17591   | Splendid Silver Fishing Rod            | 0      | 500,000                     |
| 17592   | Splendid Golden Fishing Rod            | 0      | 500,000                     |
| 17596   | [Event] Splendid Golden Fishing Rod    | 0      | 500,000                     |
| 17612   | Lucky Silver Fishing Rod               | 0      | 500,000                     |
| 17613   | Lucky Golden Fishing Rod               | 0      | 500,000                     |
| 17669   | [Event] Splendid Golden Fishing Rod    | 0      | 500,000                     |
| 767158  | Grandpa Cron's Fishing Rod             | 0      | 1,000,000                   |
| 767187  | Cool Wind Fishing Rod                  | 0      | 1,000,000                   |
| 767277  | Dreamy Starlight Fishing Rod (30 Days) | 0      | 1,000,000                   |
| 767671  | Crio's Miraculous Fishing Rod          | 0      | 1,000,000                   |

The item descriptions of 767158, 767187 and 767671 say the rod catches
several fish at once "like with the Triple-Float Fishing Rod". Client 1784
has the same 18 records without the four 767xxx rods.

## Field Names

The record is the `ProductTool_Property` sheet of the version 1784 server
datasheets (columns `ItemKey`, `EnchantLevel`, `ItemName`, `Param_0` to
`Param_3`, `AutofishingTimePercents`). Its 18 rows match the live file on all 18
shared keys (client 3474): `ItemKey` and `EnchantLevel` are `item_id` and
`enchant_level`, `AutofishingTimePercents` is `autofishing_time_percents`.
`Param_0` to `Param_3` are `0` in the sheet and in the file, so I checked their
order in the game code of client 1784. The client 1784 file holds exactly these
18 records. The four 767xxx rods are newer than the sheet. The game code keeps
each record as a `gc::ProductToolStaticStatus`, keyed by `gc::ItemEnchantKey`.
The 2016 PDB has no `ProductTool` type.

## Notes

- `1,000,000` is the client's 100% value, `CppDefine.e100Percent` (see
  [guaranteeenchantss](guaranteeenchantss_dbss.md) Notes), and the column
  name ends in `Percents`.
- The value is not the tooltip's auto-fishing line. In my game, the Grandpa
  Cron's Fishing Rod tooltip lists "Auto-fishing Time -80%" under Item
  Effect while its record holds `1,000,000`, the Balenos Fishing Rod
  (16162) lists 25% less auto-fishing time when enhanced and has no record
  here at any level, and the
  Splendid and Lucky Silver and Golden Fishing Rods, which hold `500,000`,
  list no auto-fishing line at all.
- The client calls the stat "Auto-fishing Time": pet items carry
  "(Auto-fishing Time Reduction)" and buff scrolls list "Auto-fishing Time
  -10%" (LOC type 0). `CppEnums.ShowParamBuffType.AutoFishingRate` (`8`) in
  `global_define_cpp_enum.luac` is the buff detail window's auto-fishing
  line; its description list in `panel_characterinfo_buffdetail_all.luac`
  includes `LUA_BUFFDETAIL_DESC_FISHINGROD`.
- Cedar Float is a float, not a rod. Its eleven records store
  `1,000,000` at every level.

## Open Questions

### What `autofishing_time_percents` Does

The sheet names the column `AutofishingTimePercents`, but the tooltips do
not show it (see Notes): a rod with `1,000,000` lists "Auto-fishing Time
-80%", the enhanced Balenos Fishing Rod lists 25% less with no record in this file,
and the rods with `500,000` list no auto-fishing line. It may be a
hidden multiplier on the auto-fishing time that the tooltip leaves out, or
a value the current client no longer uses. No client 3474 `.luac` file
contains the string `ProductTool`.

### What `param_0` to `param_3` Do

The four are `0` on every record of every checked client and on every row of the
sheet, and the column names say nothing about their meaning.
