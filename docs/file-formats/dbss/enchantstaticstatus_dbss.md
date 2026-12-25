# `enchantstaticstatus.dbss` Format

## Purpose

The enhancement table: one variable-length block per (enchant key, level),
keyed through a required offset companion. Block `level` holds the stats of an
item at that level (AP, accuracy, evasion, durability, the effect script) and
what the attempt to reach that level costs (material and count, success
chance, durability lost on failure, perfect enhancement).

The enchant key is not an item ID. It is the u32 that
[itemenchant.dbss](itemenchant_dbss.md) stores just before an item's Korean
name, and many items share one key (Pearl Shop outfits put up to 3,498 items
on one).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes      | Records                         | Row bytes               |
| ------ | -------------- | -------------------------------- | ---------- | ------------------------------- | ----------------------- |
| 3      | 3561 and later | `enchantstaticstatus.dbss`       | 24,142,723 | 100,977 Lane Dice, 33,659 Block | 18 to 28, 22 on average |
| 3      | 3561 and later | `enchantstaticstatusoffset.dbss` | 403,928    | 33,659 Offset Row               | 12                      |
| 2      | 3356 to 3537   | `enchantstaticstatus.dbss`       | 23,793,371 | 100,599 Lane Dice, 33,533 Block | 18 to 28, 22 on average |
| 2      | 3356 to 3537   | `enchantstaticstatusoffset.dbss` | 402,416    | 33,533 Offset Row               | 12                      |
| 1      | 1642 to 2783   | `enchantstaticstatus.dbss`       | 23,346,536 | 99,093 Lane Dice, 33,031 Block  | 18 to 28, 22 on average |
| 1      | 1642 to 2783   | `enchantstaticstatusoffset.dbss` | 396,392    | 33,031 Offset Row               | 12                      |

| Layout | File                             | Known                | Unknown             |
| ------ | -------------------------------- | -------------------- | ------------------- |
| 3      | `enchantstaticstatus.dbss`       | 20,103,643 B (83.3%) | 4,039,080 B (16.7%) |
| 3      | `enchantstaticstatusoffset.dbss` | 403,928 B (100.0%)   | 0 B (0.0%)          |
| 2      | `enchantstaticstatus.dbss`       | 20,037,675 B (84.2%) | 3,755,696 B (15.8%) |
| 2      | `enchantstaticstatusoffset.dbss` | 402,416 B (100.0%)   | 0 B (0.0%)          |
| 1      | `enchantstaticstatus.dbss`       | 19,647,064 B (84.2%) | 3,699,472 B (15.8%) |
| 1      | `enchantstaticstatusoffset.dbss` | 396,392 B (100.0%)   | 0 B (0.0%)          |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `89710899d127`  |
| 3537   | Layout 2             | `89710899d127`  |
| 3483   | Layout 2             | `25da64aa9e9d`  |
| 3482   | Layout 2             | `89710899d127`  |
| 3474   | Layout 2             | `89710899d127`  |
| 3473   | Layout 2             | `89710899d127`  |
| 3464   | Layout 2             | `89710899d127`  |
| 3458   | Layout 2             | `89710899d127`  |
| 3454   | Layout 2             | `89710899d127`  |
| 3444   | Layout 2             | `89710899d127`  |
| 3435   | Layout 2             | `89710899d127`  |
| 3426   | Layout 2             | `89710899d127`  |
| 3418   | Layout 2             | `89710899d127`  |
| 3412   | Layout 2             | `89710899d127`  |
| 3402   | Layout 2             | `89710899d127`  |
| 3396   | Layout 2             | `89710899d127`  |
| 3387   | Layout 2             | `89710899d127`  |
| 3381   | Layout 2             | `89710899d127`  |
| 3373   | Layout 2             | `89710899d127`  |
| 3364   | Layout 2             | `89710899d127`  |
| 3356   | Layout 2             | `89710899d127`  |
| 3349   | No documented layout | `89710899d127`  |
| 3342   | No documented layout | `89710899d127`  |
| 3335   | No documented layout | `89710899d127`  |
| 3326   | No documented layout | `89710899d127`  |
| 3321   | No documented layout | `89710899d127`  |
| 3314   | No documented layout | `89710899d127`  |
| 3303   | No documented layout | `89710899d127`  |
| 3302   | No documented layout | `89710899d127`  |
| 3293   | No documented layout | `89710899d127`  |
| 3283   | No documented layout | `89710899d127`  |
| 3275   | No documented layout | `89710899d127`  |
| 3267   | No documented layout | `89710899d127`  |
| 3258   | No documented layout | `89710899d127`  |
| 3251   | No documented layout | `89710899d127`  |
| 3242   | No documented layout | `89710899d127`  |
| 3235   | No documented layout | `89710899d127`  |
| 3229   | No documented layout | `89710899d127`  |
| 3212   | No documented layout | `89710899d127`  |
| 3203   | No documented layout | `89710899d127`  |
| 3193   | No documented layout | `89710899d127`  |
| 3186   | No documented layout | `89710899d127`  |
| 3177   | No documented layout | `89710899d127`  |
| 3169   | No documented layout | `89710899d127`  |
| 3158   | No documented layout | `89710899d127`  |
| 3151   | No documented layout | `89710899d127`  |
| 3144   | No documented layout | `89710899d127`  |
| 3133   | No documented layout | `89710899d127`  |
| 3125   | No documented layout | `89710899d127`  |
| 3118   | No documented layout | `89710899d127`  |
| 3111   | No documented layout | `89710899d127`  |
| 3103   | No documented layout | `89710899d127`  |
| 3095   | No documented layout | `89710899d127`  |
| 3086   | No documented layout | `89710899d127`  |
| 3072   | No documented layout | `89710899d127`  |
| 3062   | No documented layout | `89710899d127`  |
| 3052   | No documented layout | `89710899d127`  |
| 3045   | No documented layout | `89710899d127`  |
| 3037   | No documented layout | `89710899d127`  |
| 3030   | No documented layout | `89710899d127`  |
| 3021   | No documented layout | `89710899d127`  |
| 3012   | No documented layout | `89710899d127`  |
| 3002   | No documented layout | `89710899d127`  |
| 2995   | No documented layout | `89710899d127`  |
| 2987   | No documented layout | `89710899d127`  |
| 2978   | No documented layout | `89710899d127`  |
| 2970   | No documented layout | `89710899d127`  |
| 2959   | No documented layout | `89710899d127`  |
| 2951   | No documented layout | `89710899d127`  |
| 2942   | No documented layout | `89710899d127`  |
| 2935   | No documented layout | `89710899d127`  |
| 2932   | No documented layout | `89710899d127`  |
| 2923   | No documented layout | `89710899d127`  |
| 2919   | No documented layout | `89710899d127`  |
| 2907   | No documented layout | `89710899d127`  |
| 2900   | No documented layout | `89710899d127`  |
| 2891   | No documented layout | `89710899d127`  |
| 2882   | No documented layout | `89710899d127`  |
| 2872   | No documented layout | `89710899d127`  |
| 2863   | No documented layout | `89710899d127`  |
| 2855   | No documented layout | `89710899d127`  |
| 2849   | No documented layout | `89710899d127`  |
| 2844   | No documented layout | `89710899d127`  |
| 2834   | No documented layout | `89710899d127`  |
| 2825   | No documented layout | `89710899d127`  |
| 2819   | No documented layout | `89710899d127`  |
| 2811   | No documented layout | `89710899d127`  |
| 2803   | No documented layout | `89710899d127`  |
| 2794   | No documented layout | `89710899d127`  |
| 2783   | Layout 1             | `89710899d127`  |
| 2774   | Layout 1             | `89710899d127`  |
| 2765   | Layout 1             | `89710899d127`  |
| 2756   | Layout 1             | `89710899d127`  |
| 2750   | Layout 1             | `89710899d127`  |
| 2743   | Layout 1             | `89710899d127`  |
| 2736   | Layout 1             | `89710899d127`  |
| 2726   | Layout 1             | `89710899d127`  |
| 2717   | Layout 1             | `89710899d127`  |
| 2709   | Layout 1             | `89710899d127`  |
| 2703   | Layout 1             | `89710899d127`  |
| 2695   | Layout 1             | `89710899d127`  |
| 2684   | Layout 1             | `89710899d127`  |
| 2672   | Layout 1             | `89710899d127`  |
| 2665   | Layout 1             | `89710899d127`  |
| 2657   | Layout 1             | `89710899d127`  |
| 2649   | Layout 1             | `89710899d127`  |
| 2644   | Layout 1             | `89710899d127`  |
| 2637   | Layout 1             | `89710899d127`  |
| 2629   | Layout 1             | `89710899d127`  |
| 2619   | Layout 1             | `89710899d127`  |
| 2612   | Layout 1             | `89710899d127`  |
| 2606   | Layout 1             | `89710899d127`  |
| 2602   | Layout 1             | `89710899d127`  |
| 2601   | Layout 1             | `89710899d127`  |
| 2592   | Layout 1             | `89710899d127`  |
| 2583   | Layout 1             | `89710899d127`  |
| 2575   | Layout 1             | `89710899d127`  |
| 2567   | Layout 1             | `89710899d127`  |
| 2560   | Layout 1             | `89710899d127`  |
| 2553   | Layout 1             | `89710899d127`  |
| 2545   | Layout 1             | `89710899d127`  |
| 2538   | Layout 1             | `89710899d127`  |
| 2529   | Layout 1             | `89710899d127`  |
| 2519   | Layout 1             | `89710899d127`  |
| 2513   | Layout 1             | `89710899d127`  |
| 2510   | Layout 1             | `89710899d127`  |
| 2507   | Layout 1             | `89710899d127`  |
| 2503   | Layout 1             | `89710899d127`  |
| 2498   | Layout 1             | `89710899d127`  |
| 2492   | Layout 1             | `89710899d127`  |
| 2487   | Layout 1             | `89710899d127`  |
| 2480   | Layout 1             | `89710899d127`  |
| 2474   | Layout 1             | `89710899d127`  |
| 2468   | Layout 1             | `89710899d127`  |
| 2460   | Layout 1             | `89710899d127`  |
| 2453   | Layout 1             | `89710899d127`  |
| 2444   | Layout 1             | `89710899d127`  |
| 2438   | Layout 1             | `89710899d127`  |
| 2434   | Layout 1             | `89710899d127`  |
| 2429   | Layout 1             | `89710899d127`  |
| 2421   | Layout 1             | `89710899d127`  |
| 2414   | Layout 1             | `89710899d127`  |
| 2407   | Layout 1             | `89710899d127`  |
| 2401   | Layout 1             | `89710899d127`  |
| 2397   | Layout 1             | `89710899d127`  |
| 2393   | Layout 1             | `89710899d127`  |
| 2384   | Layout 1             | `89710899d127`  |
| 2378   | Layout 1             | `89710899d127`  |
| 2372   | Layout 1             | `89710899d127`  |
| 2358   | Layout 1             | `89710899d127`  |
| 2352   | Layout 1             | `89710899d127`  |
| 2347   | Layout 1             | `89710899d127`  |
| 2343   | Layout 1             | `89710899d127`  |
| 2335   | Layout 1             | `89710899d127`  |
| 2327   | Layout 1             | `89710899d127`  |
| 2324   | Layout 1             | `89710899d127`  |
| 2319   | Layout 1             | `89710899d127`  |
| 2313   | Layout 1             | `89710899d127`  |
| 2308   | Layout 1             | `89710899d127`  |
| 2302   | Layout 1             | `89710899d127`  |
| 2295   | Layout 1             | `89710899d127`  |
| 2290   | Layout 1             | `89710899d127`  |
| 2284   | Layout 1             | `89710899d127`  |
| 2276   | Layout 1             | `89710899d127`  |
| 2269   | Layout 1             | `89710899d127`  |
| 2259   | Layout 1             | `89710899d127`  |
| 2250   | Layout 1             | `89710899d127`  |
| 2243   | Layout 1             | `89710899d127`  |
| 2235   | Layout 1             | `89710899d127`  |
| 2229   | Layout 1             | `89710899d127`  |
| 2224   | Layout 1             | `89710899d127`  |
| 2218   | Layout 1             | `89710899d127`  |
| 2215   | Layout 1             | `89710899d127`  |
| 2207   | Layout 1             | `89710899d127`  |
| 2203   | Layout 1             | `89710899d127`  |
| 2196   | Layout 1             | `89710899d127`  |
| 2192   | Layout 1             | `89710899d127`  |
| 2189   | Layout 1             | `89710899d127`  |
| 2183   | Layout 1             | `89710899d127`  |
| 2179   | Layout 1             | `89710899d127`  |
| 2171   | Layout 1             | `89710899d127`  |
| 2163   | Layout 1             | `89710899d127`  |
| 2156   | Layout 1             | `89710899d127`  |
| 2151   | Layout 1             | `89710899d127`  |
| 2147   | Layout 1             | `89710899d127`  |
| 2142   | Layout 1             | `89710899d127`  |
| 2138   | Layout 1             | `89710899d127`  |
| 2134   | Layout 1             | `89710899d127`  |
| 2130   | Layout 1             | `89710899d127`  |
| 2122   | Layout 1             | `89710899d127`  |
| 2107   | Layout 1             | `89710899d127`  |
| 2098   | Layout 1             | `89710899d127`  |
| 2089   | Layout 1             | `89710899d127`  |
| 2081   | Layout 1             | `89710899d127`  |
| 2073   | Layout 1             | `89710899d127`  |
| 2067   | Layout 1             | `89710899d127`  |
| 2063   | Layout 1             | `89710899d127`  |
| 2059   | Layout 1             | `89710899d127`  |
| 2052   | Layout 1             | `89710899d127`  |
| 2044   | Layout 1             | `89710899d127`  |
| 2039   | Layout 1             | `89710899d127`  |
| 2032   | Layout 1             | `89710899d127`  |
| 2025   | Layout 1             | `89710899d127`  |
| 2011   | Layout 1             | `89710899d127`  |
| 2005   | Layout 1             | `89710899d127`  |
| 2000   | Layout 1             | `89710899d127`  |
| 1996   | Layout 1             | `89710899d127`  |
| 1991   | Layout 1             | `89710899d127`  |
| 1985   | Layout 1             | `89710899d127`  |
| 1980   | Layout 1             | `89710899d127`  |
| 1969   | Layout 1             | `89710899d127`  |
| 1964   | Layout 1             | `89710899d127`  |
| 1958   | Layout 1             | `89710899d127`  |
| 1950   | Layout 1             | `89710899d127`  |
| 1945   | Layout 1             | `89710899d127`  |
| 1937   | Layout 1             | `89710899d127`  |
| 1933   | Layout 1             | `89710899d127`  |
| 1927   | Layout 1             | `89710899d127`  |
| 1921   | Layout 1             | `89710899d127`  |
| 1914   | Layout 1             | `89710899d127`  |
| 1908   | Layout 1             | `89710899d127`  |
| 1897   | Layout 1             | `89710899d127`  |
| 1892   | Layout 1             | `89710899d127`  |
| 1886   | Layout 1             | `89710899d127`  |
| 1881   | Layout 1             | `89710899d127`  |
| 1871   | Layout 1             | `89710899d127`  |
| 1866   | Layout 1             | `89710899d127`  |
| 1862   | Layout 1             | `89710899d127`  |
| 1854   | Layout 1             | `89710899d127`  |
| 1846   | Layout 1             | `89710899d127`  |
| 1838   | Layout 1             | `89710899d127`  |
| 1832   | Layout 1             | `89710899d127`  |
| 1826   | Layout 1             | `89710899d127`  |
| 1822   | Layout 1             | `89710899d127`  |
| 1818   | Layout 1             | `89710899d127`  |
| 1804   | Layout 1             | `89710899d127`  |
| 1794   | Layout 1             | `89710899d127`  |
| 1790   | Layout 1             | `89710899d127`  |
| 1784   | Layout 1             | `89710899d127`  |
| 1774   | Layout 1             | `89710899d127`  |
| 1771   | Layout 1             | `89710899d127`  |
| 1762   | Layout 1             | `89710899d127`  |
| 1759   | Layout 1             | `89710899d127`  |
| 1754   | Layout 1             | `89710899d127`  |
| 1749   | Layout 1             | `89710899d127`  |
| 1743   | Layout 1             | `89710899d127`  |
| 1737   | Layout 1             | `89710899d127`  |
| 1731   | Layout 1             | `89710899d127`  |
| 1725   | Layout 1             | `89710899d127`  |
| 1717   | Layout 1             | `89710899d127`  |
| 1710   | Layout 1             | `89710899d127`  |
| 1704   | Layout 1             | `89710899d127`  |
| 1698   | Layout 1             | `89710899d127`  |
| 1690   | Layout 1             | `89710899d127`  |
| 1685   | Layout 1             | `89710899d127`  |
| 1680   | Layout 1             | `89710899d127`  |
| 1674   | Layout 1             | `89710899d127`  |
| 1668   | Layout 1             | `89710899d127`  |
| 1659   | Layout 1             | `89710899d127`  |
| 1649   | Layout 1             | `89710899d127`  |
| 1642   | Layout 1             | `89710899d127`  |
| 1636   | No documented layout | `89710899d127`  |
| 1628   | No documented layout | `89710899d127`  |
| 1622   | No documented layout | `89710899d127`  |
| 1614   | No documented layout | `89710899d127`  |
| 1608   | No documented layout | `89710899d127`  |
| 1602   | No documented layout | `89710899d127`  |
| 1598   | No documented layout | `89710899d127`  |
| 1594   | No documented layout | `89710899d127`  |
| 1590   | No documented layout | `89710899d127`  |
| 1587   | No documented layout | `89710899d127`  |
| 1584   | No documented layout | `89710899d127`  |
| 1579   | No documented layout | `89710899d127`  |
| 1572   | No documented layout | `89710899d127`  |
| 1565   | No documented layout | `89710899d127`  |
| 1559   | No documented layout | `89710899d127`  |
| 1554   | No documented layout | `89710899d127`  |
| 1547   | No documented layout | `89710899d127`  |
| 1537   | No documented layout | `89710899d127`  |
| 1529   | No documented layout | `89710899d127`  |
| 1524   | No documented layout | `89710899d127`  |
| 1519   | No documented layout | `89710899d127`  |
| 1509   | No documented layout | `89710899d127`  |
| 1506   | No documented layout | `89710899d127`  |
| 1504   | No documented layout | `89710899d127`  |
| 1500   | No documented layout | `89710899d127`  |
| 1493   | No documented layout | `89710899d127`  |
| 1489   | No documented layout | `89710899d127`  |
| 1485   | No documented layout | `89710899d127`  |
| 1481   | No documented layout | `89710899d127`  |
| 1474   | No documented layout | `89710899d127`  |
| 1466   | No documented layout | `89710899d127`  |
| 1462   | No documented layout | `89710899d127`  |
| 1459   | No documented layout | `89710899d127`  |
| 1453   | No documented layout | `89710899d127`  |
| 1450   | No documented layout | `89710899d127`  |
| 1445   | No documented layout | `89710899d127`  |
| 1439   | No documented layout | `89710899d127`  |
| 1433   | No documented layout | `89710899d127`  |
| 1430   | No documented layout | `89710899d127`  |
| 1426   | No documented layout | `89710899d127`  |
| 1421   | No documented layout | `89710899d127`  |
| 1417   | No documented layout | `89710899d127`  |
| 1416   | No documented layout | `89710899d127`  |
| 1409   | No documented layout | `89710899d127`  |
| 1405   | No documented layout | `89710899d127`  |
| 1401   | No documented layout | `89710899d127`  |
| 1396   | No documented layout | `89710899d127`  |
| 1391   | No documented layout | `89710899d127`  |
| 1390   | No documented layout | `89710899d127`  |
| 1386   | No documented layout | `89710899d127`  |
| 1381   | No documented layout | `89710899d127`  |
| 1379   | No documented layout | `89710899d127`  |
| 1372   | No documented layout | `89710899d127`  |
| 1366   | No documented layout | `89710899d127`  |
| 1364   | No documented layout | `89710899d127`  |
| 1363   | No documented layout | `89710899d127`  |
| 1360   | No documented layout | `89710899d127`  |
| 1358   | No documented layout | `89710899d127`  |
| 1355   | No documented layout | `89710899d127`  |
| 1351   | No documented layout | `89710899d127`  |
| 1348   | No documented layout | `89710899d127`  |
| 1346   | No documented layout | `89710899d127`  |
| 1341   | No documented layout | `89710899d127`  |
| 1340   | No documented layout | `89710899d127`  |
| 1338   | No documented layout | `89710899d127`  |
| 1335   | No documented layout | `89710899d127`  |
| 1333   | No documented layout | `89710899d127`  |
| 1329   | No documented layout | `89710899d127`  |
| 1327   | No documented layout | `89710899d127`  |
| 1324   | No documented layout | `89710899d127`  |
| 1321   | No documented layout | `89710899d127`  |
| 1319   | No documented layout | `89710899d127`  |
| 1318   | No documented layout | `89710899d127`  |
| 1316   | No documented layout | `89710899d127`  |
| 1313   | No documented layout | `89710899d127`  |
| 1311   | No documented layout | `89710899d127`  |
| 1309   | No documented layout | `89710899d127`  |
| 1304   | No documented layout | `89710899d127`  |
| 1292   | No documented layout | `89710899d127`  |
| 1286   | No documented layout | `89710899d127`  |
| 1280   | No documented layout | `89710899d127`  |
| 1276   | No documented layout | `89710899d127`  |
| 1267   | No documented layout | `89710899d127`  |
| 1261   | No documented layout | `89710899d127`  |
| 1256   | No documented layout | `89710899d127`  |
| 1250   | No documented layout | `89710899d127`  |
| 1246   | No documented layout | `89710899d127`  |
| 1239   | No documented layout | `89710899d127`  |
| 1230   | No documented layout | `89710899d127`  |
| 1226   | No documented layout | `89710899d127`  |
| 1220   | No documented layout | `89710899d127`  |
| 1217   | No documented layout | `89710899d127`  |
| 1211   | No documented layout | `89710899d127`  |
| 1210   | No documented layout | `89710899d127`  |
| 1208   | No documented layout | `89710899d127`  |
| 1203   | No documented layout | `89710899d127`  |
| 1197   | No documented layout | `89710899d127`  |
| 1194   | No documented layout | `89710899d127`  |
| 1192   | No documented layout | `89710899d127`  |
| 1187   | No documented layout | `89710899d127`  |
| 1183   | No documented layout | `89710899d127`  |
| 1177   | No file              | `89710899d127`  |
| 1173   | No file              | `89710899d127`  |
| 1167   | No file              | `89710899d127`  |
| 1164   | No file              | `89710899d127`  |
| 1156   | No file              | `89710899d127`  |
| 1149   | No file              | `89710899d127`  |
| 1144   | No file              | `89710899d127`  |
| 1137   | No file              | `89710899d127`  |
| 1132   | No file              | `89710899d127`  |
| 1127   | No file              | `89710899d127`  |
| 1122   | No file              | `89710899d127`  |
| 1118   | No file              | `89710899d127`  |
| 1114   | No file              | `89710899d127`  |
| 1109   | No file              | `89710899d127`  |
| 1102   | No file              | `89710899d127`  |
| 1096   | No file              | `89710899d127`  |
| 1088   | No file              | `89710899d127`  |
| 1081   | No file              | `89710899d127`  |
| 1076   | No file              | `89710899d127`  |
| 1069   | No file              | `89710899d127`  |
| 1064   | No file              | `89710899d127`  |
| 1058   | No file              | `89710899d127`  |
| 1051   | No file              | `89710899d127`  |
| 1044   | No file              | `89710899d127`  |
| 1036   | No file              | `89710899d127`  |
| 1026   | No file              | `89710899d127`  |
| 1016   | No file              | `89710899d127`  |
| 1009   | No file              | `89710899d127`  |
| 1005   | No file              | `89710899d127`  |
| 1000   | No file              | `89710899d127`  |
| 998    | No file              | `89710899d127`  |
| 990    | No file              | `89710899d127`  |
| 979    | No file              | `89710899d127`  |
| 972    | No file              | `89710899d127`  |
| 963    | No file              | `89710899d127`  |
| 955    | No file              | `89710899d127`  |
| 946    | No file              | `89710899d127`  |
| 938    | No file              | `89710899d127`  |
| 927    | No file              | `89710899d127`  |
| 911    | No file              | `89710899d127`  |
| 904    | No file              | `89710899d127`  |
| 899    | No file              | `89710899d127`  |
| 894    | No file              | `89710899d127`  |
| 885    | No file              | `89710899d127`  |
| 879    | No file              | `89710899d127`  |
| 872    | No file              | `89710899d127`  |
| 864    | No file              | `89710899d127`  |
| 855    | No file              | `89710899d127`  |
| 853    | No file              | `89710899d127`  |
| 845    | No file              | `89710899d127`  |
| 837    | No file              | `89710899d127`  |
| 829    | No file              | `89710899d127`  |
| 822    | No file              | `89710899d127`  |
| 814    | No file              | `89710899d127`  |
| 805    | No file              | `89710899d127`  |
| 794    | No file              | `89710899d127`  |
| 787    | No file              | `89710899d127`  |
| 780    | No file              | `89710899d127`  |
| 771    | No file              | `89710899d127`  |
| 760    | No file              | `89710899d127`  |
| 748    | No file              | `89710899d127`  |
| 741    | No file              | `89710899d127`  |
| 736    | No file              | `89710899d127`  |
| 731    | No file              | `89710899d127`  |
| 723    | No file              | `89710899d127`  |
| 711    | No file              | `89710899d127`  |
| 707    | No file              | `89710899d127`  |
| 697    | No file              | `89710899d127`  |
| 689    | No file              | `89710899d127`  |
| 683    | No file              | `89710899d127`  |
| 678    | No file              | `89710899d127`  |
| 670    | No file              | `89710899d127`  |
| 661    | No file              | `89710899d127`  |
| 656    | No file              | `89710899d127`  |
| 652    | No file              | `89710899d127`  |
| 643    | No file              | `89710899d127`  |
| 637    | No file              | `89710899d127`  |
| 630    | No file              | `89710899d127`  |
| 627    | No file              | `89710899d127`  |
| 621    | No file              | `89710899d127`  |
| 617    | No file              | `89710899d127`  |
| 615    | No file              | `89710899d127`  |
| 606    | No file              | `89710899d127`  |
| 599    | No file              | `89710899d127`  |
| 592    | No file              | `89710899d127`  |
| 586    | No file              | `89710899d127`  |
| 577    | No file              | `89710899d127`  |
| 569    | No file              | `89710899d127`  |
| 561    | No file              | `89710899d127`  |
| 554    | No file              | `89710899d127`  |
| 542    | No file              | `89710899d127`  |
| 532    | No file              | `89710899d127`  |
| 531    | No file              | `89710899d127`  |
| 526    | No file              | `89710899d127`  |
| 521    | No file              | `89710899d127`  |
| 517    | No file              | `89710899d127`  |
| 510    | No file              | `89710899d127`  |
| 508    | No file              | `89710899d127`  |
| 504    | No file              | `89710899d127`  |
| 497    | No file              | `89710899d127`  |
| 491    | No file              | `89710899d127`  |
| 485    | No file              | `89710899d127`  |
| 478    | No file              | `89710899d127`  |
| 472    | No file              | `89710899d127`  |
| 466    | No file              | `89710899d127`  |
| 457    | No file              | `89710899d127`  |
| 452    | No file              | `89710899d127`  |
| 449    | No file              | `89710899d127`  |
| 435    | No file              | `89710899d127`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                  |
| --------------------------------- | -------- | ----------------------------------------------------- |
| `enchantstaticstatusoffset.dbss`  | Required | Maps the packed key to a block offset and size        |
| `languagedata_en.loc`             | Optional | Names of the material and aid items (`str_type=0`)    |

All multi-byte values are little-endian.

## Layout 3

Client 3561 added 8 zero bytes to the zero run `unknown_4e`. On the 33,533
blocks clients 3537 and 3561 share, 33,511 are the same byte for byte without
them, and the other 22 only list one more aid item. The hex in an
`unknown_<hex>` name is the offset in Layout 2.

### File Layout

| Offset  | Type         | Field  | Notes                                                      |
| ------- | ------------ | ------ | ---------------------------------------------------------- |
| `+0x00` | u32          | count  | Block count, matching the companion; 33,503 on client 3458 |
| `+0x04` | Block[count] | blocks | Variable-length blocks, contiguous; see Block              |

The first block starts at byte `4` and the last ends at end of file
(23,775,679 bytes on client 3458), with no gaps. Blocks are not in key order.

### Block (variable: 427 bytes + strings and aid items)

A block is one sequential stream: fixed fields to `+0x107`, two u64-prefixed
UTF-16LE strings, then a variable tail. Every block reads to its exact
end.

| Offset                | Type                  | Field                   | Notes |
| --------------------- | --------------------- | ----------------------- | ----- |
| `+0x00`               | u32                   | enchant_key             | Repeats the key's low 24 bits, in every block |
| `+0x04`               | u8                    | level                   | Repeats the key's level, in every block |
| `+0x05`               | u32                   | material_item_id        | Item consumed by the attempt to reach this level; `0` on every level-0 block |
| `+0x09`               | u64                   | material_count          | How many |
| `+0x11`               | u64                   | perfect_count           | Materials a perfect enhancement (100% chance) takes; `0` when it is not offered |
| `+0x19`               | u64                   | black_count_for_item_market | Grows with the level, see Field Names |
| `+0x21`               | bytes[8]              | unknown_21              | Always `0` |
| `+0x29`               | u32                   | success_rate            | Base chance of the attempt in millionths: 1,000,000 is 100% |
| `+0x2D`               | u32                   | downgrade_rate          | Chance that a failed attempt drops a level, in millionths: 1,000,000 (4,782 blocks on client 3464), 500,000 or 100,000 (22 each), `0` on the rest. Goes with `fail_result` 3, see Failure results |
| `+0x31`               | bytes[4]              | unknown_31              | Always `0` |
| `+0x35`               | u16                   | max_durability          | Durability at this level |
| `+0x37`               | u16                   | fail_durability_loss    | Durability lost when the attempt fails |
| `+0x39`               | u16                   | recover_max_endurance   | `10` (28,823 blocks on client 3473), `0` (4,660) or `1` (21) |
| `+0x3B`               | u8                    | unknown_3b              | `0` in every block |
| `+0x3C`               | u16                   | perfect_durability_loss | Durability a perfect enhancement costs; only meaningful when `perfect_count` is set |
| `+0x3E`               | f32                   | max_hp                  | Max HP the item adds; ships and wagons show it as Max Durability, their HP. See Checked on bdocodex |
| `+0x42`               | i32                   | varied_max_mp           | Max MP the item adds; set on 1,540 blocks |
| `+0x46`               | f32                   | varied_recov_hp         | HP recovery the item adds |
| `+0x4A`               | i32                   | varied_recov_mp         | MP recovery the item adds |
| `+0x4E`               | bytes[80]             | unknown_4e              | Always `0`, see Field Names |
| `+0x9E`               | i64                   | varied_possessable_weight | Weight limit the item adds, LT x 10,000; set on 1,764 blocks |
| `+0xA6`               | bytes[8]              | unknown_9e              | Always `0` |
| `+0xAE`               | u8                    | socket_count            | Crystal sockets: `2` (14,804 blocks), `0` (14,468) or `1` (4,232) |
| `+0xAF`               | f32[7][3]             | lane_stats              | Seven stats, each for the melee, ranged and magic lanes, below |
| `+0x103`               | u32                   | skill_key               | `skill_no << 16 \| level` as in [skill.dbss](skill_dbss.md); `0` when the item has no skill, level `1` on all 23,303 others |
| `+0x107`               | str16                 | description_kr          | Korean text with `<PAColor>` tags; empty in most blocks, set on ship equipment |
| `description_kr+0x00` | str16                 | effects                 | The effect script, one `NAME(args);` per line: `ITEM_EFFECT();`, `PLAYER_DAM_ADD(10);`, `ALL_AP_INCRE();` |
| `effects+0x00`        | u8                    | is_notify_world         | `1` on 4,363 blocks |
| `effects+0x01`        | u8                    | fail_result             | The sheet's `EnchantType`, see Failure Results |
| `effects+0x02`        | u32                   | item_market_added_price | Millionths: 1,000,000, or 1,150,000 on 395 blocks |
| `effects+0x06`        | u32                   | unknown_effects_06      | 700,000 on 32,646 blocks, else 200,000 to 500,000 |
| `effects+0x0A`        | u8                    | market_filter_1         | 22 values |
| `effects+0x0B`        | u8                    | market_filter_2         | `0`, `2`, `3` or `4` |
| `effects+0x0C`        | u8                    | unknown_effects_0c      | Always `0` |
| `effects+0x0D`        | Lane Dice[3]          | dice_accuracy           | Per lane: the AP roll as dice text (`1D5+85` is 86 to 90, `1D1-1` is none), then the accuracy; see Lane Dice |
| `dice_accuracy+0x00`  | f32[3][4]             | defense                 | Per lane: evasion, hidden evasion, damage reduction, hidden damage reduction (the `DDV`, `HDDV`, `DPV` and `HDPV` columns and their `R` and `M` forms) |
| `dice_accuracy+0x30`  | i32                   | reservation_extra_max_rate | The `ReservationExtraMaxRate` column. `-1` (an empty cell) in every block |
| `dice_accuracy+0x34`  | i32                   | reservation_extra_get_rate | The `ReservationExtraGetRate` column. `-1` in every block |
| `dice_accuracy+0x38`  | i32                   | reservation_sell_rate   | The `ReservationSellRate` column. `-1` in every block |
| `dice_accuracy+0x3C`  | u8                    | life_main_type          | `15` on 31,056 blocks |
| `dice_accuracy+0x3D`  | u8                    | life_sub_type           | |
| `dice_accuracy+0x3E`  | f32                   | life_stat               | Set on life skill gear rows of the sheet |
| `dice_accuracy+0x42`  | u8                    | group_level             | 20 values |
| `dice_accuracy+0x43`  | u32                   | new_perfect_enchant_item_id | Item of the newer perfect enhancement; `0` on most blocks |
| `dice_accuracy+0x47`  | i64                   | new_perfect_enchant_item_count | How many |
| `dice_accuracy+0x4F`  | u16                   | new_perfect_enchant_durability_loss | `10`, `20` or `30` |
| `dice_accuracy+0x51`  | i64                   | prevent_cron_count      | Set on 4,620 blocks |
| `dice_accuracy+0x59`  | f32                   | adjust_strength         | Equals `adjust_speed` in every block |
| `dice_accuracy+0x5D`  | f32                   | adjust_speed            | |
| `dice_accuracy+0x61`  | f32                   | adjust_health           | `0` in every block |
| `dice_accuracy+0x65`  | i64                   | varied_max_food         | Set on 548 blocks |
| `dice_accuracy+0x6D`  | i32                   | varied_cannon_cool_time | `10000` (44 blocks) or `20000` (22) |
| `dice_accuracy+0x71`  | i32[3]                | unknown_dice_accuracy_71 | Always `0`; the sheet's `VariedCannonAccuracy`, `VariedCannonMaxLength` and `VariedCannonMaxAngle` by column order |
| `dice_accuracy+0x7D`  | u32                   | aid_item_count          | 0 to 3 |
| `dice_accuracy+0x81`  | u32[aid_item_count]   | aid_item_ids            | Hammers and crystals, see Notes |
| `aid_item_ids+0x00`   | u8                    | is_cronable             | `1` on 610 blocks |
| `aid_item_ids+0x01`   | u8                    | is_guild_rental         | `1` on 1,197 blocks |
| `aid_item_ids+0x02`   | u16                   | need_perfect_enchant_stack | `300` on 7 blocks, else `0` |
| `aid_item_ids+0x04`   | bytes[2]              | unknown_aid_item_ids_04 | Always `0` |

Strings are a u64 UTF-16 code-unit count, then the text with no terminator.
Counts in the rows from `is_notify_world` on are blocks on client 3473.

Earlier versions of this doc called the three reservation rates
`unknown_dice_accuracy_30`, and before that `sentinels`. Lane stat 1 was one
unknown lane triple.

The seven lane stats, in order:

| Index | Field         | Notes |
| ----: | ------------- | ----- |
| 0     | added_damage  | `AddedDDD`, `AddedRDD`, `AddedMDD`, added to the attack roll of that lane |
| 1     | hidden values | Three single values, not one per lane, see below |
| 2     | ap_min        | Lowest AP, computed from the dice, see Attack Lanes. No sheet column |
| 3     | ap_max        | Highest AP, computed from the dice, see Attack Lanes. No sheet column |
| 4     | ap_display    | `(ap_min + ap_max) / 2`, not rounded, in every lane of every block. The item's AP, which the game code adds to the player's AP |
| 5     | damage_reduction | Equals the tail's `DPV` (lane value 2) in every block |
| 6     | evasion       | Equals the tail's `DDV` (lane value 0) in every block. The game code adds lane stats 5 and 6 into the player's DP |

Lane stat 1 holds three f32 values that are not lanes:

| Slot | Field              | Column              | Notes |
| ---: | ------------------ | ------------------- | ----- |
| 0    | hidden_monster_ddd | `HiddenMonsterDDD`  | Extra damage on monsters |
| 1    | hidden_monster_dpv | `HiddenMonsterDPV`  | Extra damage reduction against monsters, for all three attack kinds |
| 2    | hidden_pc_ddd      | `HiddenPcDDD`       | Extra damage on players |

The client file stores `0` in all three in every block (33,533 blocks on
client 3537, 27,757 on client 1784): the hidden values are left out of the
client's copy. The parser reads them and the browser leaves them out of the
table.

A weapon fills the lanes it attacks with (Kzarka Gauntlet melee and magic, a
bow ranged); accessories fill all three alike. The table shows the highest
lane. The per-lane fields are under Attack Lanes and Defense Lanes.

### Lane Dice (variable: 12 bytes + dice text)

| Offset         | Type  | Field    | Notes |
| -------------- | ----- | -------- | ----- |
| `+0x00`        | str16 | dice     | The AP roll as dice text, rolled per hit: the `DDD`, `RDD` and `MDD` columns |
| `dice+0x00`    | f32   | accuracy | The lane's accuracy: the `DHIT`, `RHIT` and `MHIT` columns |

### `enchantstaticstatusoffset.dbss`

The shared PABR layout with u32 keys (`parse_pabr_u32_offset_rows`): `PABR`, a
u32 row count, `count` 12-byte rows, then the 12-byte trailer
`(0, 8 + count × 12, 0)`.

| Offset              | Type              | Field        | Notes |
| ------------------- | ----------------- | ------------ | ----- |
| `+0x00`             | char[4]           | magic        | ASCII `PABR` |
| `+0x04`             | u32               | count        | Number of rows |
| `+0x08`             | Offset Row[count] | rows         | See Offset Row |
| `rows+0x00`         | String Table      | string_table | See String Table |
| `string_table+0x00` | u32               | table_start  | `8 + count × 12`, where the rows end |
| `string_table+0x04` | u32               | zero         | Always `0` |

Levels run 0 to 25 with no gaps per key. There are 4,811 enchant keys
(1 to 62,304) on client 3458.

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                      |
| ------- | ---- | ----------- | ------------------------------------------ |
| `+0x00` | u32  | key         | `level << 24 \| enchant_key`               |
| `+0x04` | u32  | data_offset | Byte offset of the block                   |
| `+0x08` | u32  | data_size   | Block length in bytes                      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 2

`unknown_4e` is 72 bytes, so every later field sits 8 bytes earlier.

### Block (variable: 419 bytes + strings and aid items)

| Offset                | Type                  | Field                   | Notes |
| --------------------- | --------------------- | ----------------------- | ----- |
| `+0x00`               | u32                   | enchant_key | |
| `+0x04`               | u8                    | level | |
| `+0x05`               | u32                   | material_item_id | |
| `+0x09`               | u64                   | material_count | |
| `+0x11`               | u64                   | perfect_count | |
| `+0x19`               | u64                   | black_count_for_item_market | |
| `+0x21`               | bytes[8]              | unknown_21 | |
| `+0x29`               | u32                   | success_rate | |
| `+0x2D`               | u32                   | downgrade_rate | |
| `+0x31`               | bytes[4]              | unknown_31 | |
| `+0x35`               | u16                   | max_durability | |
| `+0x37`               | u16                   | fail_durability_loss | |
| `+0x39`               | u16                   | recover_max_endurance | |
| `+0x3B`               | u8                    | unknown_3b | |
| `+0x3C`               | u16                   | perfect_durability_loss | |
| `+0x3E`               | f32                   | max_hp | |
| `+0x42`               | i32                   | varied_max_mp | |
| `+0x46`               | f32                   | varied_recov_hp | |
| `+0x4A`               | i32                   | varied_recov_mp | |
| `+0x4E`               | bytes[72]             | unknown_4e | |
| `+0x96`               | i64                   | varied_possessable_weight | |
| `+0x9E`               | bytes[8]              | unknown_9e | |
| `+0xA6`               | u8                    | socket_count | |
| `+0xA7`               | f32[7][3]             | lane_stats | |
| `+0xFB`               | u32                   | skill_key | |
| `+0xFF`               | str16                 | description_kr | |
| `description_kr+0x00` | str16                 | effects | |
| `effects+0x00`        | u8                    | is_notify_world | |
| `effects+0x01`        | u8                    | fail_result | |
| `effects+0x02`        | u32                   | item_market_added_price | |
| `effects+0x06`        | u32                   | unknown_effects_06 | |
| `effects+0x0A`        | u8                    | market_filter_1 | |
| `effects+0x0B`        | u8                    | market_filter_2 | |
| `effects+0x0C`        | u8                    | unknown_effects_0c | |
| `effects+0x0D`        | Lane Dice[3]          | dice_accuracy | |
| `dice_accuracy+0x00`  | f32[3][4]             | defense | |
| `dice_accuracy+0x30`  | i32                   | reservation_extra_max_rate | |
| `dice_accuracy+0x34`  | i32                   | reservation_extra_get_rate | |
| `dice_accuracy+0x38`  | i32                   | reservation_sell_rate | |
| `dice_accuracy+0x3C`  | u8                    | life_main_type | |
| `dice_accuracy+0x3D`  | u8                    | life_sub_type | |
| `dice_accuracy+0x3E`  | f32                   | life_stat | |
| `dice_accuracy+0x42`  | u8                    | group_level | |
| `dice_accuracy+0x43`  | u32                   | new_perfect_enchant_item_id | |
| `dice_accuracy+0x47`  | i64                   | new_perfect_enchant_item_count | |
| `dice_accuracy+0x4F`  | u16                   | new_perfect_enchant_durability_loss | |
| `dice_accuracy+0x51`  | i64                   | prevent_cron_count | |
| `dice_accuracy+0x59`  | f32                   | adjust_strength | |
| `dice_accuracy+0x5D`  | f32                   | adjust_speed | |
| `dice_accuracy+0x61`  | f32                   | adjust_health | |
| `dice_accuracy+0x65`  | i64                   | varied_max_food | |
| `dice_accuracy+0x6D`  | i32                   | varied_cannon_cool_time | |
| `dice_accuracy+0x71`  | i32[3]                | unknown_dice_accuracy_71 | |
| `dice_accuracy+0x7D`  | u32                   | aid_item_count | |
| `dice_accuracy+0x81`  | u32[aid_item_count]   | aid_item_ids | |
| `aid_item_ids+0x00`   | u8                    | is_cronable | |
| `aid_item_ids+0x01`   | u8                    | is_guild_rental | |
| `aid_item_ids+0x02`   | u16                   | need_perfect_enchant_stack | |
| `aid_item_ids+0x04`   | bytes[2]              | unknown_aid_item_ids_04 | |

## Layout 1

On client 1784 the block had 4 fewer zero bytes in `unknown_4e`, an
extra u32 after the defense values, and one aid item with no count and no
`is_cronable`. Only the Block differs from Layout 2. Field names keep
Layout 2's offsets, so `skill_key` sits at `+0xF7` here. The parser reads
both layouts and leaves `is_cronable` empty on Layout 1.

### Block (variable: 418 bytes + strings)

| Offset                | Type         | Field                   | Notes |
| --------------------- | ------------ | ----------------------- | ----- |
| `+0x00`               | u32          | enchant_key             |       |
| `+0x04`               | u8           | level                   |       |
| `+0x05`               | u32          | material_item_id        |       |
| `+0x09`               | u64          | material_count          |       |
| `+0x11`               | u64          | perfect_count           |       |
| `+0x19`               | u64          | black_count_for_item_market | |
| `+0x21`               | bytes[8]     | unknown_21              |       |
| `+0x29`               | u32          | success_rate            |       |
| `+0x2D`               | u32          | downgrade_rate          |       |
| `+0x31`               | bytes[4]     | unknown_31              |       |
| `+0x35`               | u16          | max_durability          |       |
| `+0x37`               | u16          | fail_durability_loss    |       |
| `+0x39`               | u16          | recover_max_endurance   |       |
| `+0x3B`               | u8           | unknown_3b              |       |
| `+0x3C`               | u16          | perfect_durability_loss |       |
| `+0x3E`               | f32          | max_hp                  |       |
| `+0x42`               | i32          | varied_max_mp           |       |
| `+0x46`               | f32          | varied_recov_hp         |       |
| `+0x4A`               | i32          | varied_recov_mp         |       |
| `+0x4E`               | bytes[68]    | unknown_4e              | Always `0` on client 1784 |
| `+0x92`               | i64          | varied_possessable_weight | |
| `+0x9A`               | bytes[8]     | unknown_9e              |       |
| `+0xA2`               | u8           | socket_count            |       |
| `+0xA3`               | f32[7][3]    | lane_stats              |       |
| `+0xF7`               | u32          | skill_key               |       |
| `+0xFB`               | str16        | description_kr          |       |
| `description_kr+0x00` | str16        | effects                 |       |
| `effects+0x00`        | u8           | is_notify_world         |       |
| `effects+0x01`        | u8           | fail_result             |       |
| `effects+0x02`        | u32          | item_market_added_price |       |
| `effects+0x06`        | u32          | unknown_effects_06      |       |
| `effects+0x0A`        | u8           | market_filter_1         |       |
| `effects+0x0B`        | u8           | market_filter_2         |       |
| `effects+0x0C`        | u8           | unknown_effects_0c      |       |
| `effects+0x0D`        | Lane Dice[3] | dice_accuracy           |       |
| `dice_accuracy+0x00`  | f32[3][4]    | defense                 |       |
| `dice_accuracy+0x30`  | u32          | unknown_old_30          | 1,000,000 in all 27,757 blocks on client 1784, see Open Questions |
| `dice_accuracy+0x34`  | i32          | reservation_extra_max_rate | `-1` in every block on client 1784 |
| `dice_accuracy+0x38`  | i32          | reservation_extra_get_rate | |
| `dice_accuracy+0x3C`  | i32          | reservation_sell_rate   |       |
| `dice_accuracy+0x40`  | u8           | life_main_type          |       |
| `dice_accuracy+0x41`  | u8           | life_sub_type           |       |
| `dice_accuracy+0x42`  | f32          | life_stat               |       |
| `dice_accuracy+0x46`  | u8           | group_level             |       |
| `dice_accuracy+0x47`  | u32          | new_perfect_enchant_item_id | |
| `dice_accuracy+0x4B`  | i64          | new_perfect_enchant_item_count | |
| `dice_accuracy+0x53`  | u16          | new_perfect_enchant_durability_loss | |
| `dice_accuracy+0x55`  | i64          | prevent_cron_count      |       |
| `dice_accuracy+0x5D`  | f32          | adjust_strength         |       |
| `dice_accuracy+0x61`  | f32          | adjust_speed            |       |
| `dice_accuracy+0x65`  | f32          | adjust_health           |       |
| `dice_accuracy+0x69`  | i64          | varied_max_food         |       |
| `dice_accuracy+0x71`  | i32          | varied_cannon_cool_time |       |
| `dice_accuracy+0x75`  | i32[3]       | unknown_dice_accuracy_71 |      |
| `dice_accuracy+0x81`  | u32[1]       | aid_item_ids            | One item or `0`; `45077` or `45078` on the 349 blocks that set it on client 1784 |
| `dice_accuracy+0x85`  | u8           | is_guild_rental         | Matches Layout 2's `is_guild_rental` on every block both clients share |
| `dice_accuracy+0x86`  | u16          | need_perfect_enchant_stack | |
| `dice_accuracy+0x88`  | bytes[2]     | unknown_aid_item_ids_04 |       |

## Attack Lanes

A hit uses the lane of its attack kind, so the highest lane is wrong for the
other kinds. Blocks where at least one lane is not 0:

| Value | Lanes differ, client 3537 | Lanes differ, client 1784 | Example (both clients), melee / ranged / magic |
| ----- | ------------------------- | ------------------------- | ---------------------------------------------- |
| added damage | 5,629 of 11,357 | 3,744 of 8,132 | enchant key 1001 level 0: 10 / 0 / 0 |
| AP min and AP max | 12,386 of 19,355 | 10,268 of 15,540 | enchant key 3488 level 20: 126 / 0 / 126 and 128 / 0 / 128 |
| accuracy | 7,492 of 12,582 | 6,061 of 9,856 | enchant key 1 level 0: 20 / 0 / 0 |

`ap_min` and `ap_max` follow from the lane's dice text `nDs+m` and its added
damage:

```
ap_min = n + m + added_damage
ap_max = n * s + m + added_damage
```

This holds in every lane of every block on clients 3537 (100,599 lanes) and
1784 (83,271 lanes). An empty lane has the dice `1D1-1`, which gives 0. The
game code of client 1784 rolls `nDs+m` as one whole number from `n` to
`n * s`, plus `m`. It does not add up `n` separate dice.

`ap_display` is the exact middle of the two. It ends in `.5` on 3,825 blocks of
client 3537 and 3,431 of client 1784 (enchant key 1 level 0: 26 and 33, stored
`29.5`). The game code of client 1784 adds up the stored values of the worn
items and cuts the total to a whole number, so rounding each item first gives a
wrong AP.

The parser returns every lane as stored, as `ap_min_melee`, `ap_min_ranged`,
`ap_min_magic` and the same three for `ap_max`, `ap_display`, `accuracy`,
`added_damage` and `dice`. The plain fields `ap_min`, `ap_max`, `accuracy` and
`added_damage` hold the highest lane, rounded. `ap_display` and `dice` have no
plain field.

## Defense Lanes

The game code of client 1784 adds each lane of `defense` to the stat of its
attack kind: lane 0 to melee, lane 1 to ranged, lane 2 to magic. Evasion and
hidden evasion go into the evasion a hit is rolled against, damage reduction
and hidden damage reduction into the defence. The DP is lane stats 5 and 6,
without the hidden values.

Most blocks store the same value in all three lanes, but not all. Blocks where
at least one lane is not 0:

| Value | Lanes differ, client 3537 | Lanes differ, client 1784 | Example (client 3537), melee / ranged / magic |
| ----- | ------------------------- | ------------------------- | --------------------------------------------- |
| evasion | 31 of 11,867 | 31 of 9,629 | enchant key 26506 level 10: 30 / 30 / 25 |
| hidden evasion | 153 of 10,948 | 153 of 8,911 | enchant key 5122 level 14: 55 / 51 / 51 |
| damage reduction | 50 of 14,970 | 46 of 12,163 | enchant key 26306 level 10: 90 / 90 / 70 |
| hidden damage reduction | 10 of 4,214 | 7 of 3,648 | enchant key 6158 level 24: 28 / 30 / 30 |

Damage reduction can be below 0 (37 blocks on client 3537, `-1` to `-15`: enchant keys
8590, 8595, 12175, 12192, 12207 and ten keys from 60020 to 60158) and can end in
`.5` (35 blocks, `33.5` on enchant key 25326 level 9). The other three values
are whole and not negative on both clients.

The parser returns every lane as stored, as `evasion_melee`,
`evasion_ranged`, `evasion_magic` and the same three for `hidden_evasion`,
`damage_reduction` and `hidden_damage_reduction`. The plain fields
(`evasion`, ...) and the table hold the highest lane, rounded, which is the
value of every kind only where the lanes are equal. With negative lanes it is
the least negative one.

## The Link From Items

`itemenchant.dbss` stores the enchant key in the u32 just before the u64
length of the Korean name. Combining an item block's level with that key
always finds a block here: all 130,297 item blocks with a non-zero key hit
one, none miss (client 3458). 3,729 of the 4,811 keys are used by an item;
40,025 base items store `0` and have no enhancement data. Every level of an
item stores the same key, so the base block is enough. The browser shows
the key as the `itemenchant.dbss` Enchant Key column, and the
`ENCHANT_KEY_ITEMS` lookup index turns it around for the Items column here.
On client 3464 the largest key, 21201, holds 3,503 items (Pearl Shop
outfits).

| Item                     | Item ID | Enchant key |
| ------------------------ | ------: | ----------: |
| Kzarka Gauntlet          | 11210   | 662         |
| Sicil's Necklace         | 11625   | 8017        |
| Kharazad Necklace        | 11697   | 12336       |
| Tuvala Helmet            | 695105  | 6130        |

## Failure Results

`fail_result`, byte 1 after the effect script and the sheet's `EnchantType`
column, says what a failed attempt does to the item. The client knows four danger types (`Safe`, `Gradedown`,
`Broken`, `DownAndBroken` in `panel_widget_enchant_main_all_1.luac`); their
numbers are set by the game code, so the values below come from the data.
Counts are blocks above level 0 on client 3464.

| Value | Meaning | Blocks | Evidence |
| ----: | ------- | -----: | -------- |
| 0     | The attempt cannot fail | 8,206 | 8,203 of them have a 100% success rate |
| 1     | Safe: a failure costs durability only | 14,537 | Griffon's Helmet up to DUO, Kharazad Necklace I |
| 2     | Destroyed: a failure deletes the item | 1,143 | Black Distortion Earring (`11853`, enchant key `8590`) and Sicil's Necklace on every level |
| 3     | Downgrade: a failure drops a level | 4,806 | Griffon's Helmet from TRI, Kharazad Necklace from II |

No block stores a fourth value for `DownAndBroken`. The window prints "{percent}%
chance for enhancement level to drop upon failure" for `Gradedown` from
`ToClient_GetTargetEnchantDownRate()`, which is `downgrade_rate`: 4,745 of
the 4,806 downgrade blocks store 1,000,000, so a failure past that level
always drops a level, as it does in game. [Hunting] Gauche Marni Sniper
Rifle (`56520`, enchant key 28303) is the exception with 10% for +8 and 50%
for +9. 61 downgrade blocks store `0` and 4 safe blocks a rate.

## Checked on bdocodex

bdocodex (2026-10-06, client 3458) embeds its per-level enhancement table in
the item page. Every field the browser shows matched on all 38 levels of
Kzarka Gauntlet (`662`, levels 0 to 20), Sicil's Necklace (`8017`, 0 to 5) and
Kharazad Necklace (`12336`, 0 to 10): AP min and max, accuracy, evasion,
hidden evasion, durability, and for the step to each level the material, its
count, the chance, the durability lost on failure, the perfect enhancement
count and its durability cost.

bdocodex lists the cost of level `n + 1` on row `n`; this file stores it in
block `n + 1`. So level 0 is the base item and pays nothing.

- Kzarka Gauntlet: +1 to +15 take a Black Stone (`16001`), PRI to PEN a
  Concentrated Magical Black Stone (`16004`). The chances read 100% for +1 to
  +7, then 90, 20.4081, 14.2857, 10, 6.6666, 4, 2.5 and 2% for +8 to +15, and
  11.7647, 7.6923, 6.25, 2 and 0.3% for PRI to PEN. Failure costs 5
  durability below PRI, 10 from PRI. Perfect enhancement exists for +8 to
  +15, taking 2, 3, 5, 7, 11, 17, 23 and 29 stones and 10 to 100 durability.
- Sicil's Necklace takes a copy of itself, loses 10 durability on failure,
  and its tail stores evasion 3 and hidden evasion 6 at level 0, as bdocodex
  shows.
- Kharazad Necklace has 200 durability, loses 20 on failure, and takes 1 to
  15 Essence of Dawn (`820979`) for I to IX and a Dawn Black Stone (`820984`)
  for X.

A second check (2026-10-11, client 3464) named the defense values and the
max HP:

- Dim Tree Spirit's Armor (`11017`, enchant key `5293`) at TRI: bdocodex
  shows "Evasion: 36 (+108)" and "Damage Reduction: 43 (+14)"; block 18
  stores 36, 108, 43 and 14 in each lane's defense values. bdocodex writes
  the hidden value in brackets.
- `max_hp`: bdocodex shows Max HP +200 on Dim Tree Spirit's Armor, which
  stores `200` on every level, and Max Durability 125,000 at +0 and 200,000
  at +10 on Panokseon: Cheongun's Enhanced Plating (`59472`), 10,000 and
  20,000 on Forest Path Wagon Cover (`53511`), the values blocks 0 and 10
  of their keys store. Item durability is the separate `max_durability`.
- bdocodex shows the chance of the next attempt on each level: Dandelion
  Lancia, Yuria Longsword and Dim Tree Spirit's Armor read 6.25%, 2% and
  0.3% at DUO, TRI and TET, the `success_rate` of blocks 18, 19 and 20.

## Notes

- The aid items are the enhancement hammers and crystals: J's Hammer of
  Loyalty (`45077`, 384 blocks, e.g. Kzarka Gauntlet TRI and TET), J's Hammer
  of Precision (`45078`), [Event] Fiery Crystal of Fate (`767176`), Primordial
  Hammer (`767130`), Causality Hammer (`790876`), Obsidian Hammer (`767291`)
  and Distorted Crystal of Origin (`761802`). What exactly each does at that
  level is not stored here.
- Durability rises with the level on some lines: Obsidian Blackstar armor
  (enchant keys 6146 to 6149) stores 100 up to +15, then 120, 140, 160, 180
  and 200 for PRI to PEN. 145 keys change durability across levels; Kzarka
  Gauntlet stays at 100.
- Cron Stones are not in this file, nor in any other table of
  `gamecommondata/binary`. bdocodex shows 34, 127 and 531 for Kzarka
  Gauntlet TRI, TET and PEN, and 40 / 146 / 611 (Dandelion Lancia), 19 / 37
  / 69 (Yuria Longsword) and 43 / 131 / 493 (Dim Tree Spirit's Armor) at
  DUO, TRI and TET. None of these is stored at a common position in the
  blocks of those levels (as u16, u32, u64 or f32), and a scan of all 772
  tables on client 3464 finds none of the three runs at any row spacing up
  to 200 bytes. The client
  reads them through `ToClient_GetCronStoneStaticStatus`, which suggests a
  table of its own. It is not `cronenchant.bss`: despite the name, that file
  is the Caphras enhancement table ([cronenchant](../bss/cronenchant_bss.md)).
- The client Lua (`window/enchant/panel_widget_enchant_main_all`) names the
  concepts this file feeds: `ToClient_GetNeedMaterialItemStaticStatus`,
  `ToClient_GetPerfectEnchantEndurancePenalty`,
  `ToClient_GetTargetReducedEnduranceWhenFail`,
  `ToClient_GetTargetEnchantDownRate` and the danger types `Safe`,
  `Gradedown`, `Broken` and `DownAndBroken`.
- The layout follows
  [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor/blob/HEAD/FORMATS.md)
  (section 5, and `internal/tables/enchant.go`), checked against these files.
  The stream itself, the success rate at `+0x29`, the lane stats, the two
  strings, the tail and the aid items hold. Some claims do not:
  - It reads `+0x04` to `+0x17` as five u32 values. They are the level (u8),
    the material (u32), the material count (u64), the perfect count (u64) and
    `black_count_for_item_market` (u64).
  - It calls the 25 floats at `+0x42` AP per species. The sheet places max
    MP, HP and MP recovery, weight and the socket count there, and the rest
    is 0 in every block.
  - It says durability goes "base 100 → PRI 120 / DUO 140 / TRI 160 / TET 180
    / PEN 200". That holds only for some lines, see above.
  - It calls `+0x3E` max HP, "0 unless the DSL carries `HP_UP(n)`". Max HP
    holds (Checked on bdocodex), the `HP_UP` rule does not: 832 blocks have
    `HP_UP` in the script and store `0`, 865 store a value with no or a
    different `HP_UP`.
  - It calls the dice strings accuracy dice. The dice are the AP roll (Kzarka
    Gauntlet PRI `1D5+85`, AP 86 to 90); the f32 after each one is the
    accuracy.

## Field Names

The names follow the `Enchant_Weapon`, `Enchant_Armor`, `Enchant_Accessory`, `Enchant_Servant`, `Enchant_Cash`, `Enchant_LifeEquipment` and `Enchant_Equipment` sheets of a private server's `DataSheets.bexcel` on client 1784 (one layout of 105 columns, keyed by `Index` and `Enchant`), which share 27,761 (key, level) blocks with client 3473. Matched value by value at every offset of the fixed part and of the tail regions:

| Column | Field | Equal (non-zero rows) |
| ------ | ----- | --------------------- |
| `BlackCountForItemMarket` | `black_count_for_item_market` | 22,365 of 22,561 |
| `RecoverMaxEndurance` | `recover_max_endurance` | 24,076 of 24,076 |
| `VariedMaxMP` | `varied_max_mp` | 1,224 of 1,257 |
| `VariedRecovHP` | `varied_recov_hp` | 332 of 332 |
| `VariedRecovMP` | `varied_recov_mp` | 61 of 61 |
| `VariedPossessableWeight` | `varied_possessable_weight` | 1,312 of 1,536 |
| `Socket` | `socket_count` | 12,927 of 15,917 |
| `AddedDDD`, `AddedRDD`, `AddedMDD` | lane stat 0, melee, ranged and magic | 6,536 of 6,751 (`AddedDDD`) |
| `SkillNo` | high half of `skill_key` | 16,569 of 16,569 |
| `IsNotifyWorld` | `is_notify_world` | 3,001 of 3,196 |
| `EnchantType` | `fail_result` | 16,373 of 17,132 |
| `ItemMarketAddedPrice` | `item_market_added_price` | 395 of 395 (`1150000`; empty rows store 1,000,000) |
| `MarketFilter1`, `MarketFilter2` | `market_filter_1`, `market_filter_2` | 20,022 of 20,023, 825 of 825 |
| `LifeMainType`, `LifeSubType`, `LifeStat` | the three life fields | 1,451 of 1,451, 1,778 of 1,778, 2,043 of 2,049 |
| `GroupLevel` | `group_level` | 14,345 of 14,362 |
| `NewPerfectEnchantItemKey`, `NewPerfectEnchantItemCount`, `NewPerfectEnchantDecraseMaxEndurance` | the three `new_perfect_enchant_*` fields | 2,005 of 2,005, 2,131 of 2,131, 2,178 of 2,178 |
| `PreventCronCount` | `prevent_cron_count` | 3,103 of 3,153 |
| `AdJustStrenght`, `AdJustSpeed` | `adjust_strength`, `adjust_speed` | 110 of 130 each |
| `VariedMaxFood` | `varied_max_food` | 466 of 513 |
| `VariedCannonCoolTime` | `varied_cannon_cool_time` | 44 of 44 |
| `Cronable`, `GuildRental` | `is_cronable`, `is_guild_rental` | 16 of 16, 991 of 991 |
| `NeedPerfectEnchantStack` | `need_perfect_enchant_stack` | 7 of 7 |

The rest of the gap between columns is later rebalancing; the file sets several flags on more blocks than the sheet (`is_cronable` on 610). `AdJustStrenght` and `AdJustSpeed` hold the same value on every row, so their order, and the all-zero `AdJustHealth` after them, follow the sheet's column order. The sheet's `ItemProtecter` (`45077` J's Hammer of Loyalty, `45078` J's Hammer of Precision and others) is one of the `aid_item_ids` on 401 of its 404 rows; the file lists up to three.

Against the client 1784 file the same sheets agree lane by lane. `DHIT`, `RHIT` and `MHIT` equal the accuracy on all 18,856 non-zero cells, and `AddedDDD`, `AddedRDD` and `AddedMDD` equal lane stat 0 on 17,585 of 17,639. The other 54 are enchant keys 12193 to 12195, levels 0 to 5, where the file is 1 lower. The dice agree everywhere, except that 512 lanes have a plain `0` in the sheet and `1D1` in the file, which gives AP 1.

Checked in the game code of client 1784: the loader of the `Enchant_*` sheets stores each column at a fixed place in the record, and the binary reader fills the same places in the order of Layout 1. That names lane stat 1 (`HiddenMonsterDDD`, `HiddenMonsterDPV`, `HiddenPcDDD`), the three reservation rates, the dice and accuracy columns of Lane Dice and the `defense` columns. Lane stats 2 to 6 have no sheet column and come from the file only. Layout 2 keeps the same fields in the same order, so the names carry over.

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::EnchantStaticStatus` holds `_enchantNeedItemKey`, `_enchantNeedItemCount`, `_perfectEnchantNeedItemCount`, `_enchantNeedCountForItemMarket`, the success, broken and down rates, `_maxEndurance`, `_reduceMaxEnduranceAtFail`, `_recoverMaxEndurance`, `_reduceMaxEnduranceAtPerfectEnchant`, `_variedHp`, `_variedMp`, the regen values, the tribe, critical, luck and speed values, `_variedPossessableWeight`, `_variedSuspension`, `_socketCount`, the dice, the added damage, the min, max and average damage, `_pv`, `_dv`, `_skillKey`, `_description`, `_isNotifyWorld`, `_enchantType` and `_itemMarketAddedPricePercent`, in the order the fixed part and the bytes after the script store them. The sheet's tribe, critical, luck and speed columns are 0 on every row, which fits the 72 zero bytes at `+0x4E`; the data cannot place them one by one.

`black_count_for_item_market` is the `BlackCountForItemMarket` column, the 2016 `_enchantNeedCountForItemMarket`. It is neither the Cron Stone count nor the Ancient Anvil count: Dim Tree Spirit's Armor needs 43, 131 and 493 Cron Stones at DUO, TRI and TET (bdocodex), and Garmoth's Ancient Anvil guide lists 15 for a TET Blackstar main weapon going to PEN, where Blackstar Longsword (enchant key 84) stores 3,670. The anvil counts are in [guaranteeenchantss.dbss](guaranteeenchantss_dbss.md). Kzarka Gauntlet stores 11, 12, 35, 182 and 1,330 for PRI to PEN.

## Open Questions

### What the Unknown u32 After the Script Holds

Bytes 6 to 9 after the effect script hold 700,000 on 32,646 blocks and 200,000, 300,000, 400,000 or 500,000 on the rest. It is not `EnchantAddRateByWorldMarket` (2,000,000 to 3,000,000 on 939 sheet rows, all 700,000 here), and no other sheet column holds these values.

### Remaining Unknown Fields

`unknown_3b` is `0` in every block, as are the 8 bytes at `+0x21` and the 4 at `+0x31`. The 2016 struct has a broken rate between the success and down rates, but the sheet's `EnchantBrokenRate` and `EnchantDownRate` are `0` on every row, so the data cannot say whether `+0x2D` or `+0x31` is the 2016 `_enchantDownRate`. `+0x2D` reads as the down rate from the window Lua (Failure Results). Which of the two sheet columns the game code stores at `+0x2D` is not traced yet.

### What `unknown_old_30` Holds

Layout 1's u32 after the defense values is 1,000,000 in every block on client 1784. In the game code of client 1784 the same record type, filled from another table, keeps the scale of the dice roll (per million) at that place, so this is likely the roll scale. No `Enchant_*` column writes it, so the name stays open.
