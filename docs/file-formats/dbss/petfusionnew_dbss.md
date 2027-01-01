# `petfusionnew.dbss` Format

## Purpose

The result tiers of a pet exchange, one row per tier of the main pet (the
first pet registered in the exchange window): the tier the new pet gets on
a success with its base chance, and the tier it gets otherwise. The other
pets in the exchange raise the first chance by the add rates of
[`petfusionnewaddrateinfo.dbss`](petfusionnewaddrateinfo_dbss.md).
Companion `petfusionnewoffset.dbss` lists where every row sits. Tiers are
stored from 0, as `tier` of [`pet.dbss`](pet_dbss.md) stores them: `0` is
Tier 1. Rates are on the 1,000,000 = 100% scale.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records      | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------------ | --------- |
| 2      | 1346 and later | `petfusionnew.dbss`       | 68    | 4 Row        | 17        |
| 2      | 1346 and later | `petfusionnewoffset.dbss` | 40    | 4 Offset Row | 9         |
| 1      | 1261 to 1341   | `petfusionnew.dbss`       | 72    | 4 Row        | 17        |
| 1      | 1261 to 1341   | `petfusionnewoffset.dbss` | 40    | 4 Offset Row | 9         |

| Layout | File                      | Known         | Unknown    |
| ------ | ------------------------- | ------------- | ---------- |
| 2      | `petfusionnew.dbss`       | 68 B (100.0%) | 0 B (0.0%) |
| 2      | `petfusionnewoffset.dbss` | 40 B (100.0%) | 0 B (0.0%) |
| 1      | `petfusionnew.dbss`       | 72 B (100.0%) | 0 B (0.0%) |
| 1      | `petfusionnewoffset.dbss` | 40 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `866a336f0754`  |
| 3561   | Layout 2 | `866a336f0754`  |
| 3537   | Layout 2 | `866a336f0754`  |
| 3483   | Layout 2 | `866a336f0754`  |
| 3482   | Layout 2 | `866a336f0754`  |
| 3474   | Layout 2 | `866a336f0754`  |
| 3473   | Layout 2 | `866a336f0754`  |
| 3464   | Layout 2 | `866a336f0754`  |
| 3458   | Layout 2 | `866a336f0754`  |
| 3454   | Layout 2 | `866a336f0754`  |
| 3444   | Layout 2 | `866a336f0754`  |
| 3435   | Layout 2 | `866a336f0754`  |
| 3426   | Layout 2 | `866a336f0754`  |
| 3418   | Layout 2 | `866a336f0754`  |
| 3412   | Layout 2 | `866a336f0754`  |
| 3402   | Layout 2 | `866a336f0754`  |
| 3396   | Layout 2 | `866a336f0754`  |
| 3387   | Layout 2 | `866a336f0754`  |
| 3381   | Layout 2 | `866a336f0754`  |
| 3373   | Layout 2 | `866a336f0754`  |
| 3364   | Layout 2 | `866a336f0754`  |
| 3356   | Layout 2 | `866a336f0754`  |
| 3349   | Layout 2 | `866a336f0754`  |
| 3342   | Layout 2 | `866a336f0754`  |
| 3335   | Layout 2 | `866a336f0754`  |
| 3326   | Layout 2 | `866a336f0754`  |
| 3321   | Layout 2 | `866a336f0754`  |
| 3314   | Layout 2 | `866a336f0754`  |
| 3303   | Layout 2 | `866a336f0754`  |
| 3302   | Layout 2 | `866a336f0754`  |
| 3293   | Layout 2 | `866a336f0754`  |
| 3283   | Layout 2 | `866a336f0754`  |
| 3275   | Layout 2 | `866a336f0754`  |
| 3267   | Layout 2 | `866a336f0754`  |
| 3258   | Layout 2 | `866a336f0754`  |
| 3251   | Layout 2 | `866a336f0754`  |
| 3242   | Layout 2 | `866a336f0754`  |
| 3235   | Layout 2 | `866a336f0754`  |
| 3229   | Layout 2 | `866a336f0754`  |
| 3212   | Layout 2 | `866a336f0754`  |
| 3203   | Layout 2 | `866a336f0754`  |
| 3193   | Layout 2 | `866a336f0754`  |
| 3186   | Layout 2 | `866a336f0754`  |
| 3177   | Layout 2 | `866a336f0754`  |
| 3169   | Layout 2 | `866a336f0754`  |
| 3158   | Layout 2 | `866a336f0754`  |
| 3151   | Layout 2 | `866a336f0754`  |
| 3144   | Layout 2 | `866a336f0754`  |
| 3133   | Layout 2 | `866a336f0754`  |
| 3125   | Layout 2 | `866a336f0754`  |
| 3118   | Layout 2 | `866a336f0754`  |
| 3111   | Layout 2 | `866a336f0754`  |
| 3103   | Layout 2 | `866a336f0754`  |
| 3095   | Layout 2 | `866a336f0754`  |
| 3086   | Layout 2 | `866a336f0754`  |
| 3072   | Layout 2 | `866a336f0754`  |
| 3062   | Layout 2 | `866a336f0754`  |
| 3052   | Layout 2 | `866a336f0754`  |
| 3045   | Layout 2 | `866a336f0754`  |
| 3037   | Layout 2 | `866a336f0754`  |
| 3030   | Layout 2 | `866a336f0754`  |
| 3021   | Layout 2 | `866a336f0754`  |
| 3012   | Layout 2 | `866a336f0754`  |
| 3002   | Layout 2 | `866a336f0754`  |
| 2995   | Layout 2 | `866a336f0754`  |
| 2987   | Layout 2 | `866a336f0754`  |
| 2978   | Layout 2 | `866a336f0754`  |
| 2970   | Layout 2 | `866a336f0754`  |
| 2959   | Layout 2 | `866a336f0754`  |
| 2951   | Layout 2 | `866a336f0754`  |
| 2942   | Layout 2 | `866a336f0754`  |
| 2935   | Layout 2 | `866a336f0754`  |
| 2932   | Layout 2 | `866a336f0754`  |
| 2923   | Layout 2 | `866a336f0754`  |
| 2919   | Layout 2 | `866a336f0754`  |
| 2907   | Layout 2 | `866a336f0754`  |
| 2900   | Layout 2 | `866a336f0754`  |
| 2891   | Layout 2 | `866a336f0754`  |
| 2882   | Layout 2 | `866a336f0754`  |
| 2872   | Layout 2 | `866a336f0754`  |
| 2863   | Layout 2 | `866a336f0754`  |
| 2855   | Layout 2 | `866a336f0754`  |
| 2849   | Layout 2 | `866a336f0754`  |
| 2844   | Layout 2 | `866a336f0754`  |
| 2834   | Layout 2 | `866a336f0754`  |
| 2825   | Layout 2 | `866a336f0754`  |
| 2819   | Layout 2 | `866a336f0754`  |
| 2811   | Layout 2 | `866a336f0754`  |
| 2803   | Layout 2 | `866a336f0754`  |
| 2794   | Layout 2 | `866a336f0754`  |
| 2783   | Layout 2 | `866a336f0754`  |
| 2774   | Layout 2 | `866a336f0754`  |
| 2765   | Layout 2 | `866a336f0754`  |
| 2756   | Layout 2 | `866a336f0754`  |
| 2750   | Layout 2 | `866a336f0754`  |
| 2743   | Layout 2 | `866a336f0754`  |
| 2736   | Layout 2 | `866a336f0754`  |
| 2726   | Layout 2 | `866a336f0754`  |
| 2717   | Layout 2 | `866a336f0754`  |
| 2709   | Layout 2 | `866a336f0754`  |
| 2703   | Layout 2 | `866a336f0754`  |
| 2695   | Layout 2 | `866a336f0754`  |
| 2684   | Layout 2 | `866a336f0754`  |
| 2672   | Layout 2 | `866a336f0754`  |
| 2665   | Layout 2 | `866a336f0754`  |
| 2657   | Layout 2 | `866a336f0754`  |
| 2649   | Layout 2 | `866a336f0754`  |
| 2644   | Layout 2 | `866a336f0754`  |
| 2637   | Layout 2 | `866a336f0754`  |
| 2629   | Layout 2 | `866a336f0754`  |
| 2619   | Layout 2 | `866a336f0754`  |
| 2612   | Layout 2 | `866a336f0754`  |
| 2606   | Layout 2 | `866a336f0754`  |
| 2602   | Layout 2 | `866a336f0754`  |
| 2601   | Layout 2 | `866a336f0754`  |
| 2592   | Layout 2 | `866a336f0754`  |
| 2583   | Layout 2 | `866a336f0754`  |
| 2575   | Layout 2 | `866a336f0754`  |
| 2567   | Layout 2 | `866a336f0754`  |
| 2560   | Layout 2 | `866a336f0754`  |
| 2553   | Layout 2 | `866a336f0754`  |
| 2545   | Layout 2 | `866a336f0754`  |
| 2538   | Layout 2 | `866a336f0754`  |
| 2529   | Layout 2 | `866a336f0754`  |
| 2519   | Layout 2 | `866a336f0754`  |
| 2513   | Layout 2 | `866a336f0754`  |
| 2510   | Layout 2 | `866a336f0754`  |
| 2507   | Layout 2 | `866a336f0754`  |
| 2503   | Layout 2 | `866a336f0754`  |
| 2498   | Layout 2 | `866a336f0754`  |
| 2492   | Layout 2 | `866a336f0754`  |
| 2487   | Layout 2 | `866a336f0754`  |
| 2480   | Layout 2 | `866a336f0754`  |
| 2474   | Layout 2 | `866a336f0754`  |
| 2468   | Layout 2 | `866a336f0754`  |
| 2460   | Layout 2 | `866a336f0754`  |
| 2453   | Layout 2 | `866a336f0754`  |
| 2444   | Layout 2 | `866a336f0754`  |
| 2438   | Layout 2 | `866a336f0754`  |
| 2434   | Layout 2 | `866a336f0754`  |
| 2429   | Layout 2 | `866a336f0754`  |
| 2421   | Layout 2 | `866a336f0754`  |
| 2414   | Layout 2 | `866a336f0754`  |
| 2407   | Layout 2 | `866a336f0754`  |
| 2401   | Layout 2 | `866a336f0754`  |
| 2397   | Layout 2 | `866a336f0754`  |
| 2393   | Layout 2 | `866a336f0754`  |
| 2384   | Layout 2 | `866a336f0754`  |
| 2378   | Layout 2 | `866a336f0754`  |
| 2372   | Layout 2 | `866a336f0754`  |
| 2358   | Layout 2 | `866a336f0754`  |
| 2352   | Layout 2 | `866a336f0754`  |
| 2347   | Layout 2 | `866a336f0754`  |
| 2343   | Layout 2 | `866a336f0754`  |
| 2335   | Layout 2 | `866a336f0754`  |
| 2327   | Layout 2 | `866a336f0754`  |
| 2324   | Layout 2 | `866a336f0754`  |
| 2319   | Layout 2 | `866a336f0754`  |
| 2313   | Layout 2 | `866a336f0754`  |
| 2308   | Layout 2 | `866a336f0754`  |
| 2302   | Layout 2 | `866a336f0754`  |
| 2295   | Layout 2 | `866a336f0754`  |
| 2290   | Layout 2 | `866a336f0754`  |
| 2284   | Layout 2 | `866a336f0754`  |
| 2276   | Layout 2 | `866a336f0754`  |
| 2269   | Layout 2 | `866a336f0754`  |
| 2259   | Layout 2 | `866a336f0754`  |
| 2250   | Layout 2 | `866a336f0754`  |
| 2243   | Layout 2 | `866a336f0754`  |
| 2235   | Layout 2 | `866a336f0754`  |
| 2229   | Layout 2 | `866a336f0754`  |
| 2224   | Layout 2 | `866a336f0754`  |
| 2218   | Layout 2 | `866a336f0754`  |
| 2215   | Layout 2 | `866a336f0754`  |
| 2207   | Layout 2 | `866a336f0754`  |
| 2203   | Layout 2 | `866a336f0754`  |
| 2196   | Layout 2 | `866a336f0754`  |
| 2192   | Layout 2 | `866a336f0754`  |
| 2189   | Layout 2 | `866a336f0754`  |
| 2183   | Layout 2 | `866a336f0754`  |
| 2179   | Layout 2 | `866a336f0754`  |
| 2171   | Layout 2 | `866a336f0754`  |
| 2163   | Layout 2 | `866a336f0754`  |
| 2156   | Layout 2 | `866a336f0754`  |
| 2151   | Layout 2 | `866a336f0754`  |
| 2147   | Layout 2 | `866a336f0754`  |
| 2142   | Layout 2 | `866a336f0754`  |
| 2138   | Layout 2 | `866a336f0754`  |
| 2134   | Layout 2 | `866a336f0754`  |
| 2130   | Layout 2 | `866a336f0754`  |
| 2122   | Layout 2 | `866a336f0754`  |
| 2107   | Layout 2 | `866a336f0754`  |
| 2098   | Layout 2 | `866a336f0754`  |
| 2089   | Layout 2 | `866a336f0754`  |
| 2081   | Layout 2 | `866a336f0754`  |
| 2073   | Layout 2 | `866a336f0754`  |
| 2067   | Layout 2 | `866a336f0754`  |
| 2063   | Layout 2 | `866a336f0754`  |
| 2059   | Layout 2 | `866a336f0754`  |
| 2052   | Layout 2 | `866a336f0754`  |
| 2044   | Layout 2 | `866a336f0754`  |
| 2039   | Layout 2 | `866a336f0754`  |
| 2032   | Layout 2 | `866a336f0754`  |
| 2025   | Layout 2 | `866a336f0754`  |
| 2011   | Layout 2 | `866a336f0754`  |
| 2005   | Layout 2 | `866a336f0754`  |
| 2000   | Layout 2 | `866a336f0754`  |
| 1996   | Layout 2 | `866a336f0754`  |
| 1991   | Layout 2 | `866a336f0754`  |
| 1985   | Layout 2 | `866a336f0754`  |
| 1980   | Layout 2 | `866a336f0754`  |
| 1969   | Layout 2 | `866a336f0754`  |
| 1964   | Layout 2 | `866a336f0754`  |
| 1958   | Layout 2 | `866a336f0754`  |
| 1950   | Layout 2 | `866a336f0754`  |
| 1945   | Layout 2 | `866a336f0754`  |
| 1937   | Layout 2 | `866a336f0754`  |
| 1933   | Layout 2 | `866a336f0754`  |
| 1927   | Layout 2 | `866a336f0754`  |
| 1921   | Layout 2 | `866a336f0754`  |
| 1914   | Layout 2 | `866a336f0754`  |
| 1908   | Layout 2 | `866a336f0754`  |
| 1897   | Layout 2 | `866a336f0754`  |
| 1892   | Layout 2 | `866a336f0754`  |
| 1886   | Layout 2 | `866a336f0754`  |
| 1881   | Layout 2 | `866a336f0754`  |
| 1871   | Layout 2 | `866a336f0754`  |
| 1866   | Layout 2 | `866a336f0754`  |
| 1862   | Layout 2 | `866a336f0754`  |
| 1854   | Layout 2 | `866a336f0754`  |
| 1846   | Layout 2 | `866a336f0754`  |
| 1838   | Layout 2 | `866a336f0754`  |
| 1832   | Layout 2 | `866a336f0754`  |
| 1826   | Layout 2 | `866a336f0754`  |
| 1822   | Layout 2 | `866a336f0754`  |
| 1818   | Layout 2 | `866a336f0754`  |
| 1804   | Layout 2 | `866a336f0754`  |
| 1794   | Layout 2 | `866a336f0754`  |
| 1790   | Layout 2 | `866a336f0754`  |
| 1784   | Layout 2 | `866a336f0754`  |
| 1774   | Layout 2 | `866a336f0754`  |
| 1771   | Layout 2 | `866a336f0754`  |
| 1762   | Layout 2 | `866a336f0754`  |
| 1759   | Layout 2 | `866a336f0754`  |
| 1754   | Layout 2 | `866a336f0754`  |
| 1749   | Layout 2 | `866a336f0754`  |
| 1743   | Layout 2 | `866a336f0754`  |
| 1737   | Layout 2 | `866a336f0754`  |
| 1731   | Layout 2 | `866a336f0754`  |
| 1725   | Layout 2 | `866a336f0754`  |
| 1717   | Layout 2 | `866a336f0754`  |
| 1710   | Layout 2 | `866a336f0754`  |
| 1704   | Layout 2 | `866a336f0754`  |
| 1698   | Layout 2 | `866a336f0754`  |
| 1690   | Layout 2 | `866a336f0754`  |
| 1685   | Layout 2 | `866a336f0754`  |
| 1680   | Layout 2 | `866a336f0754`  |
| 1674   | Layout 2 | `866a336f0754`  |
| 1668   | Layout 2 | `866a336f0754`  |
| 1659   | Layout 2 | `866a336f0754`  |
| 1649   | Layout 2 | `866a336f0754`  |
| 1642   | Layout 2 | `866a336f0754`  |
| 1636   | Layout 2 | `866a336f0754`  |
| 1628   | Layout 2 | `866a336f0754`  |
| 1622   | Layout 2 | `866a336f0754`  |
| 1614   | Layout 2 | `866a336f0754`  |
| 1608   | Layout 2 | `866a336f0754`  |
| 1602   | Layout 2 | `866a336f0754`  |
| 1598   | Layout 2 | `866a336f0754`  |
| 1594   | Layout 2 | `866a336f0754`  |
| 1590   | Layout 2 | `866a336f0754`  |
| 1587   | Layout 2 | `866a336f0754`  |
| 1584   | Layout 2 | `866a336f0754`  |
| 1579   | Layout 2 | `866a336f0754`  |
| 1572   | Layout 2 | `866a336f0754`  |
| 1565   | Layout 2 | `866a336f0754`  |
| 1559   | Layout 2 | `866a336f0754`  |
| 1554   | Layout 2 | `866a336f0754`  |
| 1547   | Layout 2 | `866a336f0754`  |
| 1537   | Layout 2 | `866a336f0754`  |
| 1529   | Layout 2 | `866a336f0754`  |
| 1524   | Layout 2 | `866a336f0754`  |
| 1519   | Layout 2 | `866a336f0754`  |
| 1509   | Layout 2 | `866a336f0754`  |
| 1506   | Layout 2 | `866a336f0754`  |
| 1504   | Layout 2 | `866a336f0754`  |
| 1500   | Layout 2 | `866a336f0754`  |
| 1493   | Layout 2 | `866a336f0754`  |
| 1489   | Layout 2 | `866a336f0754`  |
| 1485   | Layout 2 | `866a336f0754`  |
| 1481   | Layout 2 | `866a336f0754`  |
| 1474   | Layout 2 | `866a336f0754`  |
| 1466   | Layout 2 | `866a336f0754`  |
| 1462   | Layout 2 | `866a336f0754`  |
| 1459   | Layout 2 | `866a336f0754`  |
| 1453   | Layout 2 | `866a336f0754`  |
| 1450   | Layout 2 | `866a336f0754`  |
| 1445   | Layout 2 | `866a336f0754`  |
| 1439   | Layout 2 | `866a336f0754`  |
| 1433   | Layout 2 | `866a336f0754`  |
| 1430   | Layout 2 | `866a336f0754`  |
| 1426   | Layout 2 | `866a336f0754`  |
| 1421   | Layout 2 | `866a336f0754`  |
| 1417   | Layout 2 | `866a336f0754`  |
| 1416   | Layout 2 | `866a336f0754`  |
| 1409   | Layout 2 | `866a336f0754`  |
| 1405   | Layout 2 | `866a336f0754`  |
| 1401   | Layout 2 | `866a336f0754`  |
| 1396   | Layout 2 | `866a336f0754`  |
| 1391   | Layout 2 | `866a336f0754`  |
| 1390   | Layout 2 | `866a336f0754`  |
| 1386   | Layout 2 | `866a336f0754`  |
| 1381   | Layout 2 | `866a336f0754`  |
| 1379   | Layout 2 | `866a336f0754`  |
| 1372   | Layout 2 | `866a336f0754`  |
| 1366   | Layout 2 | `866a336f0754`  |
| 1364   | Layout 2 | `866a336f0754`  |
| 1363   | Layout 2 | `866a336f0754`  |
| 1360   | Layout 2 | `866a336f0754`  |
| 1358   | Layout 2 | `866a336f0754`  |
| 1355   | Layout 2 | `866a336f0754`  |
| 1351   | Layout 2 | `866a336f0754`  |
| 1348   | Layout 2 | `866a336f0754`  |
| 1346   | Layout 2 | `866a336f0754`  |
| 1341   | Layout 1 | `866a336f0754`  |
| 1340   | Layout 1 | `866a336f0754`  |
| 1338   | Layout 1 | `866a336f0754`  |
| 1335   | Layout 1 | `866a336f0754`  |
| 1333   | Layout 1 | `866a336f0754`  |
| 1329   | Layout 1 | `866a336f0754`  |
| 1327   | Layout 1 | `866a336f0754`  |
| 1324   | Layout 1 | `866a336f0754`  |
| 1321   | Layout 1 | `866a336f0754`  |
| 1319   | Layout 1 | `866a336f0754`  |
| 1318   | Layout 1 | `866a336f0754`  |
| 1316   | Layout 1 | `866a336f0754`  |
| 1313   | Layout 1 | `866a336f0754`  |
| 1311   | Layout 1 | `866a336f0754`  |
| 1309   | Layout 1 | `866a336f0754`  |
| 1304   | Layout 1 | `866a336f0754`  |
| 1292   | Layout 1 | `866a336f0754`  |
| 1286   | Layout 1 | `866a336f0754`  |
| 1280   | No file  | `866a336f0754`  |
| 1276   | No file  | `866a336f0754`  |
| 1267   | Layout 1 | `866a336f0754`  |
| 1261   | Layout 1 | `866a336f0754`  |
| 1256   | No file  | `866a336f0754`  |
| 1250   | No file  | `866a336f0754`  |
| 1246   | No file  | `866a336f0754`  |
| 1239   | No file  | `866a336f0754`  |
| 1230   | No file  | `866a336f0754`  |
| 1226   | No file  | `866a336f0754`  |
| 1220   | No file  | `866a336f0754`  |
| 1217   | No file  | `866a336f0754`  |
| 1211   | No file  | `866a336f0754`  |
| 1210   | No file  | `866a336f0754`  |
| 1208   | No file  | `866a336f0754`  |
| 1203   | No file  | `866a336f0754`  |
| 1197   | No file  | `866a336f0754`  |
| 1194   | No file  | `866a336f0754`  |
| 1192   | No file  | `866a336f0754`  |
| 1187   | No file  | `866a336f0754`  |
| 1183   | No file  | `866a336f0754`  |
| 1177   | No file  | `866a336f0754`  |
| 1173   | No file  | `866a336f0754`  |
| 1167   | No file  | `866a336f0754`  |
| 1164   | No file  | `866a336f0754`  |
| 1156   | No file  | `866a336f0754`  |
| 1149   | No file  | `866a336f0754`  |
| 1144   | No file  | `866a336f0754`  |
| 1137   | No file  | `866a336f0754`  |
| 1132   | No file  | `866a336f0754`  |
| 1127   | No file  | `866a336f0754`  |
| 1122   | No file  | `866a336f0754`  |
| 1118   | No file  | `866a336f0754`  |
| 1114   | No file  | `866a336f0754`  |
| 1109   | No file  | `866a336f0754`  |
| 1102   | No file  | `866a336f0754`  |
| 1096   | No file  | `866a336f0754`  |
| 1088   | No file  | `866a336f0754`  |
| 1081   | No file  | `866a336f0754`  |
| 1076   | No file  | `866a336f0754`  |
| 1069   | No file  | `866a336f0754`  |
| 1064   | No file  | `866a336f0754`  |
| 1058   | No file  | `866a336f0754`  |
| 1051   | No file  | `866a336f0754`  |
| 1044   | No file  | `866a336f0754`  |
| 1036   | No file  | `866a336f0754`  |
| 1026   | No file  | `866a336f0754`  |
| 1016   | No file  | `866a336f0754`  |
| 1009   | No file  | `866a336f0754`  |
| 1005   | No file  | `866a336f0754`  |
| 1000   | No file  | `866a336f0754`  |
| 998    | No file  | `866a336f0754`  |
| 990    | No file  | `866a336f0754`  |
| 979    | No file  | `866a336f0754`  |
| 972    | No file  | `866a336f0754`  |
| 963    | No file  | `866a336f0754`  |
| 955    | No file  | `866a336f0754`  |
| 946    | No file  | `866a336f0754`  |
| 938    | No file  | `866a336f0754`  |
| 927    | No file  | `866a336f0754`  |
| 911    | No file  | `866a336f0754`  |
| 904    | No file  | `866a336f0754`  |
| 899    | No file  | `866a336f0754`  |
| 894    | No file  | `866a336f0754`  |
| 885    | No file  | `866a336f0754`  |
| 879    | No file  | `866a336f0754`  |
| 872    | No file  | `866a336f0754`  |
| 864    | No file  | `866a336f0754`  |
| 855    | No file  | `866a336f0754`  |
| 853    | No file  | `866a336f0754`  |
| 845    | No file  | `866a336f0754`  |
| 837    | No file  | `866a336f0754`  |
| 829    | No file  | `866a336f0754`  |
| 822    | No file  | `866a336f0754`  |
| 814    | No file  | `866a336f0754`  |
| 805    | No file  | `866a336f0754`  |
| 794    | No file  | `866a336f0754`  |
| 787    | No file  | `866a336f0754`  |
| 780    | No file  | `866a336f0754`  |
| 771    | No file  | `866a336f0754`  |
| 760    | No file  | `866a336f0754`  |
| 748    | No file  | `866a336f0754`  |
| 741    | No file  | `866a336f0754`  |
| 736    | No file  | `866a336f0754`  |
| 731    | No file  | `866a336f0754`  |
| 723    | No file  | `866a336f0754`  |
| 711    | No file  | `866a336f0754`  |
| 707    | No file  | `866a336f0754`  |
| 697    | No file  | `866a336f0754`  |
| 689    | No file  | `866a336f0754`  |
| 683    | No file  | `866a336f0754`  |
| 678    | No file  | `866a336f0754`  |
| 670    | No file  | `866a336f0754`  |
| 661    | No file  | `866a336f0754`  |
| 656    | No file  | `866a336f0754`  |
| 652    | No file  | `866a336f0754`  |
| 643    | No file  | `866a336f0754`  |
| 637    | No file  | `866a336f0754`  |
| 630    | No file  | `866a336f0754`  |
| 627    | No file  | `866a336f0754`  |
| 621    | No file  | `866a336f0754`  |
| 617    | No file  | `866a336f0754`  |
| 615    | No file  | `866a336f0754`  |
| 606    | No file  | `866a336f0754`  |
| 599    | No file  | `866a336f0754`  |
| 592    | No file  | `866a336f0754`  |
| 586    | No file  | `866a336f0754`  |
| 577    | No file  | `866a336f0754`  |
| 569    | No file  | `866a336f0754`  |
| 561    | No file  | `866a336f0754`  |
| 554    | No file  | `866a336f0754`  |
| 542    | No file  | `866a336f0754`  |
| 532    | No file  | `866a336f0754`  |
| 531    | No file  | `866a336f0754`  |
| 526    | No file  | `866a336f0754`  |
| 521    | No file  | `866a336f0754`  |
| 517    | No file  | `866a336f0754`  |
| 510    | No file  | `866a336f0754`  |
| 508    | No file  | `866a336f0754`  |
| 504    | No file  | `866a336f0754`  |
| 497    | No file  | `866a336f0754`  |
| 491    | No file  | `866a336f0754`  |
| 485    | No file  | `866a336f0754`  |
| 478    | No file  | `866a336f0754`  |
| 472    | No file  | `866a336f0754`  |
| 466    | No file  | `866a336f0754`  |
| 457    | No file  | `866a336f0754`  |
| 452    | No file  | `866a336f0754`  |
| 449    | No file  | `866a336f0754`  |
| 435    | No file  | `866a336f0754`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                                     |
| ------------------------- | -------- | ------------------------------------------------------------------------ |
| `petfusionnewoffset.dbss` | Optional | `tier -> (offset, size)` of every row; the parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type      | Field | Notes                                 |
| ------- | --------- | ----- | ------------------------------------- |
| `+0x00` | Row[..end] | rows | See Row; no count, the rows fill the file |

On client 3474 the file is 4 x 17 = 68 bytes.

### Row (17 bytes)

| Offset  | Type     | Field         | Notes                                                                            |
| ------- | -------- | ------------- | -------------------------------------------------------------------------------- |
| `+0x00` | u8       | tier          | Row key: the main pet's tier, from 0                                             |
| `+0x01` | u8       | select_tier_0 | Tier of the new pet on a success, from 0                                         |
| `+0x02` | bytes[3] | padding_02    | Alignment bytes of the `select_tier_0` entry, see Notes                          |
| `+0x05` | u32      | select_rate_0 | Base chance of `select_tier_0`: `100` (0.01%) for main tiers 0 to 2, `1000000` for tier 3 (client 3474) |
| `+0x09` | u8       | select_tier_1 | Tier of the new pet otherwise, from 0; `0` with `select_rate_1` `0` on tier 3     |
| `+0x0A` | bytes[3] | padding_0a    | Alignment bytes of the `select_tier_1` entry, see Notes                          |
| `+0x0D` | u32      | select_rate_1 | `1000000` on main tiers 0 to 2, `0` on tier 3 (client 3474)                       |

### `petfusionnewoffset.dbss`

Bare offset table into `petfusionnew.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                   |
| ------- | ----------------- | ----- | --------------------------------------- |
| `+0x00` | u32               | count | Number of rows in `petfusionnew.dbss`   |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                          |

### Offset Row (9 bytes)

| Offset  | Type | Field  | Notes                                                                    |
| ------- | ---- | ------ | ------------------------------------------------------------------------ |
| `+0x00` | u8   | tier   | Key of the row it points at                                              |
| `+0x01` | u32  | offset | Absolute byte offset of the row in `petfusionnew.dbss`, at its `tier`    |
| `+0x05` | u32  | size   | The whole row: always `17`                                               |

## Layout 1

Clients 1261 to 1341 put a row count in front of the rows, so the file is
4 + 4 x 17 = 72 bytes and the first offset row points at `+0x04`.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  |                |

## Exchange Results

On client 3474, with tiers as the game numbers them:

| Main pet | Success     | Base chance | Otherwise |
| -------- | ----------- | ----------- | --------- |
| Tier 1   | Tier 3      | 0.01%       | Tier 2    |
| Tier 2   | Tier 3      | 0.01%       | Tier 2    |
| Tier 3   | Tier 4      | 0.01%       | Tier 3    |
| Tier 4   | Tier 4      | 100%        | none      |

The base chance plus the add rates of the other pets is the success chance
the exchange window shows. Garmoth's
[pets guide](https://garmoth.com/guides/post/bdo-basics-pets) lists six
chances that match this sum for one other pet, rounded to a whole percent:
55% for Tier 1 + Tier 1, 65% for Tier 2 + Tier 1, 80% for Tier 2 + Tier 2,
15% for Tier 3 + Tier 1, 25% for Tier 3 + Tier 2 and 35% for Tier 3 +
Tier 3. See [`petfusionnewaddrateinfo.dbss`](petfusionnewaddrateinfo_dbss.md)
for the add rates.

## Field Names

The `Pet_Fusion_Table` sheet of the version 1784 server datasheets has the
columns `Tier`, `SelectRate_0`, `SelectTier_0`, `SelectRate_1` and
`SelectTier_1`, and its 4 rows match the file on all 4 keys and all four
value columns (clients 1784 and 3474). The file stores each tier before its
rate; the sheet lists the rate first. The empty `SelectRate_1` and
`SelectTier_1` cells of tier `3` (`<null>`) are the zeros of the file. The
developer workbook (`datasheet_petdatatable.xlsm`) adds the note columns
`#SelectCharacterName_0` and `#SelectCharacterName_1`, which name each
select tier as a generation (`세대`): `3세대` for `2`, `4세대` for `3`, `2세대` for
`1`, so the stored tier plus 1 is the game's tier. A third note column reads
`#참조 : 합성 세대 정보` ("reference: fusion generation info").

The client Lua of the exchange window (`panel_window_petfusion_all_1.luac`,
`setRate`) reads `ToClient_getMainFusionRate(mainPetTier) / 10000` as the
base chance in percent, which is `select_rate_0` on the 1,000,000 = 100%
scale. It shows the target tier as Tier 3 for a Tier 1 or Tier 2 main pet
and as Tier 4 for a Tier 3 or Tier 4 one (`setTargetTier`), the
`select_tier_0` column plus 1, and the second bar as the tier below it, the
`select_tier_1` column plus 1. For a Tier 4 main pet it hides the second
bar, the row whose `select_rate_1` is `0`.

## Notes

- The success chance in the window is `select_rate_0` plus, for each of
  up to four other pets (`_subPetMaxTableCount = 4`), its add rate by the
  main pet's tier and its own tier, capped at 100% and rounded to a whole
  percent (`math.floor(totalRate + 0.5)`). The other result gets the rest.
  At 100% the window takes no more pets (`LUA_PETFUSION_100PERCENT_TEXT`,
  "You can no longer increase the probability of pet tier increase.").
- The window takes no other pet of a higher tier than the main pet
  (`PANEL_RENEWAL_PETLIST_TEMP_3`) and no Tier 5 pet
  (`LUA_PETFUSION_LEADERPET`), so tier `4` has no row.
- `padding_02` and `padding_0a` are the 3 bytes between a u8 tier and its
  4-byte aligned rate: each select is an 8-byte entry (u8, 3 alignment
  bytes, u32) copied whole. The bytes differ between builds while every
  sheet value stays the same: `01 00 00` or `02 00 00` and `FF FF FF` on
  clients 1261 to 1346, `00 00 00` and `00 00 00` on client 1485,
  `7F 00 00` and `00 00 00` on clients 1784 and 2519, `00 00 00` and
  `02 00 00` on client 3002, `00 00 00` and `01 00 00` on clients 3251 and
  3474, in every row of the file.
- Clients 1261 to 3474 ship `petfusionnew.dbss`, `petfusionnewoffset.dbss`
  and `petfusionnewaddrateinfo.dbss` with the same values. Client 1230 has
  none of the three and ships `petfusionnew.bss` instead: PABR, then these
  68 bytes, the 80 bytes of `petfusionnewaddrateinfo.dbss`, an empty
  string table and the trailer. Client 794 has `en/petfusion.bss`.
- Both files list the tiers in the same order, `0` to `3`. The offset
  points at the row's own `tier`.
- The older pet exchange table [`petoldfusion.dbss`](petoldfusion_dbss.md)
  (sheet `Pet_OldFusion_Table`) keys its result tiers by fusion key
  (variant, species and tier) in place of the tier alone.
