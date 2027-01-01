# `yachtnpcdiceinfo.dbss` Format

## Purpose

The NPC opponents of the dice minigame Yar!. Each row is one game setup for
one NPC: the dice preset the NPC plays, the hand ranks the game offers, the
NPC's knowledge entry, the deck limit and how many rolls a turn allows. From
client 1790 on the table ships as
[`yachtnpcdiceinfo.bss`](../bss/yachtnpcdiceinfo_bss.md), with the key stored
once and no index file. `yachtnpcdiceinfooffset.dbss` is the index into this
one.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records       | Row bytes               |
| ------ | -------------- | ----------------------------- | ----- | ------------- | ----------------------- |
| 2      | 1685 and later | `yachtnpcdiceinfo.dbss`       | 356   | 7 Row         | 48 to 56, 50 on average |
| 2      | 1685 and later | `yachtnpcdiceinfooffset.dbss` | 88    | 7 Offset Row  | 12                      |
| 1      | 1614 to 1680   | `yachtnpcdiceinfo.dbss`       | 598   | 18 Row        | 31 to 35, 33 on average |
| 1      | 1614 to 1680   | `yachtnpcdiceinfooffset.dbss` | 220   | 18 Offset Row | 12                      |

| Layout | File                          | Known          | Unknown       |
| ------ | ----------------------------- | -------------- | ------------- |
| 2      | `yachtnpcdiceinfo.dbss`       | 356 B (100.0%) | 0 B (0.0%)    |
| 2      | `yachtnpcdiceinfooffset.dbss` | 88 B (100.0%)  | 0 B (0.0%)    |
| 1      | `yachtnpcdiceinfo.dbss`       | 274 B (45.8%)  | 324 B (54.2%) |
| 1      | `yachtnpcdiceinfooffset.dbss` | 220 B (100.0%) | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `6cdb1c294573`  |
| 3561   | No file  | `6cdb1c294573`  |
| 3537   | No file  | `6cdb1c294573`  |
| 3483   | No file  | `6cdb1c294573`  |
| 3482   | No file  | `6cdb1c294573`  |
| 3474   | No file  | `6cdb1c294573`  |
| 3473   | No file  | `6cdb1c294573`  |
| 3464   | No file  | `6cdb1c294573`  |
| 3458   | No file  | `6cdb1c294573`  |
| 3454   | No file  | `6cdb1c294573`  |
| 3444   | No file  | `6cdb1c294573`  |
| 3435   | No file  | `6cdb1c294573`  |
| 3426   | No file  | `6cdb1c294573`  |
| 3418   | No file  | `6cdb1c294573`  |
| 3412   | No file  | `6cdb1c294573`  |
| 3402   | No file  | `6cdb1c294573`  |
| 3396   | No file  | `6cdb1c294573`  |
| 3387   | No file  | `6cdb1c294573`  |
| 3381   | No file  | `6cdb1c294573`  |
| 3373   | No file  | `6cdb1c294573`  |
| 3364   | No file  | `6cdb1c294573`  |
| 3356   | No file  | `6cdb1c294573`  |
| 3349   | No file  | `6cdb1c294573`  |
| 3342   | No file  | `6cdb1c294573`  |
| 3335   | No file  | `6cdb1c294573`  |
| 3326   | No file  | `6cdb1c294573`  |
| 3321   | No file  | `6cdb1c294573`  |
| 3314   | No file  | `6cdb1c294573`  |
| 3303   | No file  | `6cdb1c294573`  |
| 3302   | No file  | `6cdb1c294573`  |
| 3293   | No file  | `6cdb1c294573`  |
| 3283   | No file  | `6cdb1c294573`  |
| 3275   | No file  | `6cdb1c294573`  |
| 3267   | No file  | `6cdb1c294573`  |
| 3258   | No file  | `6cdb1c294573`  |
| 3251   | No file  | `6cdb1c294573`  |
| 3242   | No file  | `6cdb1c294573`  |
| 3235   | No file  | `6cdb1c294573`  |
| 3229   | No file  | `6cdb1c294573`  |
| 3212   | No file  | `6cdb1c294573`  |
| 3203   | No file  | `6cdb1c294573`  |
| 3193   | No file  | `6cdb1c294573`  |
| 3186   | No file  | `6cdb1c294573`  |
| 3177   | No file  | `6cdb1c294573`  |
| 3169   | No file  | `6cdb1c294573`  |
| 3158   | No file  | `6cdb1c294573`  |
| 3151   | No file  | `6cdb1c294573`  |
| 3144   | No file  | `6cdb1c294573`  |
| 3133   | No file  | `6cdb1c294573`  |
| 3125   | No file  | `6cdb1c294573`  |
| 3118   | No file  | `6cdb1c294573`  |
| 3111   | No file  | `6cdb1c294573`  |
| 3103   | No file  | `6cdb1c294573`  |
| 3095   | No file  | `6cdb1c294573`  |
| 3086   | No file  | `6cdb1c294573`  |
| 3072   | No file  | `6cdb1c294573`  |
| 3062   | No file  | `6cdb1c294573`  |
| 3052   | No file  | `6cdb1c294573`  |
| 3045   | No file  | `6cdb1c294573`  |
| 3037   | No file  | `6cdb1c294573`  |
| 3030   | No file  | `6cdb1c294573`  |
| 3021   | No file  | `6cdb1c294573`  |
| 3012   | No file  | `6cdb1c294573`  |
| 3002   | No file  | `6cdb1c294573`  |
| 2995   | No file  | `6cdb1c294573`  |
| 2987   | No file  | `6cdb1c294573`  |
| 2978   | No file  | `6cdb1c294573`  |
| 2970   | No file  | `6cdb1c294573`  |
| 2959   | No file  | `6cdb1c294573`  |
| 2951   | No file  | `6cdb1c294573`  |
| 2942   | No file  | `6cdb1c294573`  |
| 2935   | No file  | `6cdb1c294573`  |
| 2932   | No file  | `6cdb1c294573`  |
| 2923   | No file  | `6cdb1c294573`  |
| 2919   | No file  | `6cdb1c294573`  |
| 2907   | No file  | `6cdb1c294573`  |
| 2900   | No file  | `6cdb1c294573`  |
| 2891   | No file  | `6cdb1c294573`  |
| 2882   | No file  | `6cdb1c294573`  |
| 2872   | No file  | `6cdb1c294573`  |
| 2863   | No file  | `6cdb1c294573`  |
| 2855   | No file  | `6cdb1c294573`  |
| 2849   | No file  | `6cdb1c294573`  |
| 2844   | No file  | `6cdb1c294573`  |
| 2834   | No file  | `6cdb1c294573`  |
| 2825   | No file  | `6cdb1c294573`  |
| 2819   | No file  | `6cdb1c294573`  |
| 2811   | No file  | `6cdb1c294573`  |
| 2803   | No file  | `6cdb1c294573`  |
| 2794   | No file  | `6cdb1c294573`  |
| 2783   | No file  | `6cdb1c294573`  |
| 2774   | No file  | `6cdb1c294573`  |
| 2765   | No file  | `6cdb1c294573`  |
| 2756   | No file  | `6cdb1c294573`  |
| 2750   | No file  | `6cdb1c294573`  |
| 2743   | No file  | `6cdb1c294573`  |
| 2736   | No file  | `6cdb1c294573`  |
| 2726   | No file  | `6cdb1c294573`  |
| 2717   | No file  | `6cdb1c294573`  |
| 2709   | No file  | `6cdb1c294573`  |
| 2703   | No file  | `6cdb1c294573`  |
| 2695   | No file  | `6cdb1c294573`  |
| 2684   | No file  | `6cdb1c294573`  |
| 2672   | No file  | `6cdb1c294573`  |
| 2665   | No file  | `6cdb1c294573`  |
| 2657   | No file  | `6cdb1c294573`  |
| 2649   | No file  | `6cdb1c294573`  |
| 2644   | No file  | `6cdb1c294573`  |
| 2637   | No file  | `6cdb1c294573`  |
| 2629   | No file  | `6cdb1c294573`  |
| 2619   | No file  | `6cdb1c294573`  |
| 2612   | No file  | `6cdb1c294573`  |
| 2606   | No file  | `6cdb1c294573`  |
| 2602   | No file  | `6cdb1c294573`  |
| 2601   | No file  | `6cdb1c294573`  |
| 2592   | No file  | `6cdb1c294573`  |
| 2583   | No file  | `6cdb1c294573`  |
| 2575   | No file  | `6cdb1c294573`  |
| 2567   | No file  | `6cdb1c294573`  |
| 2560   | No file  | `6cdb1c294573`  |
| 2553   | No file  | `6cdb1c294573`  |
| 2545   | No file  | `6cdb1c294573`  |
| 2538   | No file  | `6cdb1c294573`  |
| 2529   | No file  | `6cdb1c294573`  |
| 2519   | No file  | `6cdb1c294573`  |
| 2513   | No file  | `6cdb1c294573`  |
| 2510   | No file  | `6cdb1c294573`  |
| 2507   | No file  | `6cdb1c294573`  |
| 2503   | No file  | `6cdb1c294573`  |
| 2498   | No file  | `6cdb1c294573`  |
| 2492   | No file  | `6cdb1c294573`  |
| 2487   | No file  | `6cdb1c294573`  |
| 2480   | No file  | `6cdb1c294573`  |
| 2474   | No file  | `6cdb1c294573`  |
| 2468   | No file  | `6cdb1c294573`  |
| 2460   | No file  | `6cdb1c294573`  |
| 2453   | No file  | `6cdb1c294573`  |
| 2444   | No file  | `6cdb1c294573`  |
| 2438   | No file  | `6cdb1c294573`  |
| 2434   | No file  | `6cdb1c294573`  |
| 2429   | No file  | `6cdb1c294573`  |
| 2421   | No file  | `6cdb1c294573`  |
| 2414   | No file  | `6cdb1c294573`  |
| 2407   | No file  | `6cdb1c294573`  |
| 2401   | No file  | `6cdb1c294573`  |
| 2397   | No file  | `6cdb1c294573`  |
| 2393   | No file  | `6cdb1c294573`  |
| 2384   | No file  | `6cdb1c294573`  |
| 2378   | No file  | `6cdb1c294573`  |
| 2372   | No file  | `6cdb1c294573`  |
| 2358   | No file  | `6cdb1c294573`  |
| 2352   | No file  | `6cdb1c294573`  |
| 2347   | No file  | `6cdb1c294573`  |
| 2343   | No file  | `6cdb1c294573`  |
| 2335   | No file  | `6cdb1c294573`  |
| 2327   | No file  | `6cdb1c294573`  |
| 2324   | No file  | `6cdb1c294573`  |
| 2319   | No file  | `6cdb1c294573`  |
| 2313   | No file  | `6cdb1c294573`  |
| 2308   | No file  | `6cdb1c294573`  |
| 2302   | No file  | `6cdb1c294573`  |
| 2295   | No file  | `6cdb1c294573`  |
| 2290   | No file  | `6cdb1c294573`  |
| 2284   | No file  | `6cdb1c294573`  |
| 2276   | No file  | `6cdb1c294573`  |
| 2269   | No file  | `6cdb1c294573`  |
| 2259   | No file  | `6cdb1c294573`  |
| 2250   | No file  | `6cdb1c294573`  |
| 2243   | No file  | `6cdb1c294573`  |
| 2235   | No file  | `6cdb1c294573`  |
| 2229   | No file  | `6cdb1c294573`  |
| 2224   | No file  | `6cdb1c294573`  |
| 2218   | No file  | `6cdb1c294573`  |
| 2215   | No file  | `6cdb1c294573`  |
| 2207   | No file  | `6cdb1c294573`  |
| 2203   | No file  | `6cdb1c294573`  |
| 2196   | No file  | `6cdb1c294573`  |
| 2192   | No file  | `6cdb1c294573`  |
| 2189   | No file  | `6cdb1c294573`  |
| 2183   | No file  | `6cdb1c294573`  |
| 2179   | No file  | `6cdb1c294573`  |
| 2171   | No file  | `6cdb1c294573`  |
| 2163   | No file  | `6cdb1c294573`  |
| 2156   | No file  | `6cdb1c294573`  |
| 2151   | No file  | `6cdb1c294573`  |
| 2147   | No file  | `6cdb1c294573`  |
| 2142   | No file  | `6cdb1c294573`  |
| 2138   | No file  | `6cdb1c294573`  |
| 2134   | No file  | `6cdb1c294573`  |
| 2130   | No file  | `6cdb1c294573`  |
| 2122   | No file  | `6cdb1c294573`  |
| 2107   | No file  | `6cdb1c294573`  |
| 2098   | No file  | `6cdb1c294573`  |
| 2089   | No file  | `6cdb1c294573`  |
| 2081   | No file  | `6cdb1c294573`  |
| 2073   | No file  | `6cdb1c294573`  |
| 2067   | No file  | `6cdb1c294573`  |
| 2063   | No file  | `6cdb1c294573`  |
| 2059   | No file  | `6cdb1c294573`  |
| 2052   | No file  | `6cdb1c294573`  |
| 2044   | No file  | `6cdb1c294573`  |
| 2039   | No file  | `6cdb1c294573`  |
| 2032   | No file  | `6cdb1c294573`  |
| 2025   | No file  | `6cdb1c294573`  |
| 2011   | No file  | `6cdb1c294573`  |
| 2005   | No file  | `6cdb1c294573`  |
| 2000   | No file  | `6cdb1c294573`  |
| 1996   | No file  | `6cdb1c294573`  |
| 1991   | No file  | `6cdb1c294573`  |
| 1985   | No file  | `6cdb1c294573`  |
| 1980   | No file  | `6cdb1c294573`  |
| 1969   | No file  | `6cdb1c294573`  |
| 1964   | No file  | `6cdb1c294573`  |
| 1958   | No file  | `6cdb1c294573`  |
| 1950   | No file  | `6cdb1c294573`  |
| 1945   | No file  | `6cdb1c294573`  |
| 1937   | No file  | `6cdb1c294573`  |
| 1933   | No file  | `6cdb1c294573`  |
| 1927   | No file  | `6cdb1c294573`  |
| 1921   | No file  | `6cdb1c294573`  |
| 1914   | No file  | `6cdb1c294573`  |
| 1908   | No file  | `6cdb1c294573`  |
| 1897   | No file  | `6cdb1c294573`  |
| 1892   | No file  | `6cdb1c294573`  |
| 1886   | No file  | `6cdb1c294573`  |
| 1881   | No file  | `6cdb1c294573`  |
| 1871   | No file  | `6cdb1c294573`  |
| 1866   | No file  | `6cdb1c294573`  |
| 1862   | No file  | `6cdb1c294573`  |
| 1854   | No file  | `6cdb1c294573`  |
| 1846   | No file  | `6cdb1c294573`  |
| 1838   | No file  | `6cdb1c294573`  |
| 1832   | No file  | `6cdb1c294573`  |
| 1826   | No file  | `6cdb1c294573`  |
| 1822   | No file  | `6cdb1c294573`  |
| 1818   | No file  | `6cdb1c294573`  |
| 1804   | No file  | `6cdb1c294573`  |
| 1794   | No file  | `6cdb1c294573`  |
| 1790   | No file  | `6cdb1c294573`  |
| 1784   | Layout 2 | `6cdb1c294573`  |
| 1774   | Layout 2 | `6cdb1c294573`  |
| 1771   | Layout 2 | `6cdb1c294573`  |
| 1762   | Layout 2 | `6cdb1c294573`  |
| 1759   | Layout 2 | `6cdb1c294573`  |
| 1754   | Layout 2 | `6cdb1c294573`  |
| 1749   | Layout 2 | `6cdb1c294573`  |
| 1743   | Layout 2 | `6cdb1c294573`  |
| 1737   | Layout 2 | `6cdb1c294573`  |
| 1731   | Layout 2 | `6cdb1c294573`  |
| 1725   | Layout 2 | `6cdb1c294573`  |
| 1717   | Layout 2 | `6cdb1c294573`  |
| 1710   | Layout 2 | `6cdb1c294573`  |
| 1704   | Layout 2 | `6cdb1c294573`  |
| 1698   | Layout 2 | `6cdb1c294573`  |
| 1690   | Layout 2 | `6cdb1c294573`  |
| 1685   | Layout 2 | `6cdb1c294573`  |
| 1680   | Layout 1 | `6cdb1c294573`  |
| 1674   | Layout 1 | `6cdb1c294573`  |
| 1668   | Layout 1 | `6cdb1c294573`  |
| 1659   | Layout 1 | `6cdb1c294573`  |
| 1649   | Layout 1 | `6cdb1c294573`  |
| 1642   | Layout 1 | `6cdb1c294573`  |
| 1636   | Layout 1 | `6cdb1c294573`  |
| 1628   | Layout 1 | `6cdb1c294573`  |
| 1622   | Layout 1 | `6cdb1c294573`  |
| 1614   | Layout 1 | `6cdb1c294573`  |
| 1608   | No file  | `6cdb1c294573`  |
| 1602   | No file  | `6cdb1c294573`  |
| 1598   | No file  | `6cdb1c294573`  |
| 1594   | No file  | `6cdb1c294573`  |
| 1590   | No file  | `6cdb1c294573`  |
| 1587   | No file  | `6cdb1c294573`  |
| 1584   | No file  | `6cdb1c294573`  |
| 1579   | No file  | `6cdb1c294573`  |
| 1572   | No file  | `6cdb1c294573`  |
| 1565   | No file  | `6cdb1c294573`  |
| 1559   | No file  | `6cdb1c294573`  |
| 1554   | No file  | `6cdb1c294573`  |
| 1547   | No file  | `6cdb1c294573`  |
| 1537   | No file  | `6cdb1c294573`  |
| 1529   | No file  | `6cdb1c294573`  |
| 1524   | No file  | `6cdb1c294573`  |
| 1519   | No file  | `6cdb1c294573`  |
| 1509   | No file  | `6cdb1c294573`  |
| 1506   | No file  | `6cdb1c294573`  |
| 1504   | No file  | `6cdb1c294573`  |
| 1500   | No file  | `6cdb1c294573`  |
| 1493   | No file  | `6cdb1c294573`  |
| 1489   | No file  | `6cdb1c294573`  |
| 1485   | No file  | `6cdb1c294573`  |
| 1481   | No file  | `6cdb1c294573`  |
| 1474   | No file  | `6cdb1c294573`  |
| 1466   | No file  | `6cdb1c294573`  |
| 1462   | No file  | `6cdb1c294573`  |
| 1459   | No file  | `6cdb1c294573`  |
| 1453   | No file  | `6cdb1c294573`  |
| 1450   | No file  | `6cdb1c294573`  |
| 1445   | No file  | `6cdb1c294573`  |
| 1439   | No file  | `6cdb1c294573`  |
| 1433   | No file  | `6cdb1c294573`  |
| 1430   | No file  | `6cdb1c294573`  |
| 1426   | No file  | `6cdb1c294573`  |
| 1421   | No file  | `6cdb1c294573`  |
| 1417   | No file  | `6cdb1c294573`  |
| 1416   | No file  | `6cdb1c294573`  |
| 1409   | No file  | `6cdb1c294573`  |
| 1405   | No file  | `6cdb1c294573`  |
| 1401   | No file  | `6cdb1c294573`  |
| 1396   | No file  | `6cdb1c294573`  |
| 1391   | No file  | `6cdb1c294573`  |
| 1390   | No file  | `6cdb1c294573`  |
| 1386   | No file  | `6cdb1c294573`  |
| 1381   | No file  | `6cdb1c294573`  |
| 1379   | No file  | `6cdb1c294573`  |
| 1372   | No file  | `6cdb1c294573`  |
| 1366   | No file  | `6cdb1c294573`  |
| 1364   | No file  | `6cdb1c294573`  |
| 1363   | No file  | `6cdb1c294573`  |
| 1360   | No file  | `6cdb1c294573`  |
| 1358   | No file  | `6cdb1c294573`  |
| 1355   | No file  | `6cdb1c294573`  |
| 1351   | No file  | `6cdb1c294573`  |
| 1348   | No file  | `6cdb1c294573`  |
| 1346   | No file  | `6cdb1c294573`  |
| 1341   | No file  | `6cdb1c294573`  |
| 1340   | No file  | `6cdb1c294573`  |
| 1338   | No file  | `6cdb1c294573`  |
| 1335   | No file  | `6cdb1c294573`  |
| 1333   | No file  | `6cdb1c294573`  |
| 1329   | No file  | `6cdb1c294573`  |
| 1327   | No file  | `6cdb1c294573`  |
| 1324   | No file  | `6cdb1c294573`  |
| 1321   | No file  | `6cdb1c294573`  |
| 1319   | No file  | `6cdb1c294573`  |
| 1318   | No file  | `6cdb1c294573`  |
| 1316   | No file  | `6cdb1c294573`  |
| 1313   | No file  | `6cdb1c294573`  |
| 1311   | No file  | `6cdb1c294573`  |
| 1309   | No file  | `6cdb1c294573`  |
| 1304   | No file  | `6cdb1c294573`  |
| 1292   | No file  | `6cdb1c294573`  |
| 1286   | No file  | `6cdb1c294573`  |
| 1280   | No file  | `6cdb1c294573`  |
| 1276   | No file  | `6cdb1c294573`  |
| 1267   | No file  | `6cdb1c294573`  |
| 1261   | No file  | `6cdb1c294573`  |
| 1256   | No file  | `6cdb1c294573`  |
| 1250   | No file  | `6cdb1c294573`  |
| 1246   | No file  | `6cdb1c294573`  |
| 1239   | No file  | `6cdb1c294573`  |
| 1230   | No file  | `6cdb1c294573`  |
| 1226   | No file  | `6cdb1c294573`  |
| 1220   | No file  | `6cdb1c294573`  |
| 1217   | No file  | `6cdb1c294573`  |
| 1211   | No file  | `6cdb1c294573`  |
| 1210   | No file  | `6cdb1c294573`  |
| 1208   | No file  | `6cdb1c294573`  |
| 1203   | No file  | `6cdb1c294573`  |
| 1197   | No file  | `6cdb1c294573`  |
| 1194   | No file  | `6cdb1c294573`  |
| 1192   | No file  | `6cdb1c294573`  |
| 1187   | No file  | `6cdb1c294573`  |
| 1183   | No file  | `6cdb1c294573`  |
| 1177   | No file  | `6cdb1c294573`  |
| 1173   | No file  | `6cdb1c294573`  |
| 1167   | No file  | `6cdb1c294573`  |
| 1164   | No file  | `6cdb1c294573`  |
| 1156   | No file  | `6cdb1c294573`  |
| 1149   | No file  | `6cdb1c294573`  |
| 1144   | No file  | `6cdb1c294573`  |
| 1137   | No file  | `6cdb1c294573`  |
| 1132   | No file  | `6cdb1c294573`  |
| 1127   | No file  | `6cdb1c294573`  |
| 1122   | No file  | `6cdb1c294573`  |
| 1118   | No file  | `6cdb1c294573`  |
| 1114   | No file  | `6cdb1c294573`  |
| 1109   | No file  | `6cdb1c294573`  |
| 1102   | No file  | `6cdb1c294573`  |
| 1096   | No file  | `6cdb1c294573`  |
| 1088   | No file  | `6cdb1c294573`  |
| 1081   | No file  | `6cdb1c294573`  |
| 1076   | No file  | `6cdb1c294573`  |
| 1069   | No file  | `6cdb1c294573`  |
| 1064   | No file  | `6cdb1c294573`  |
| 1058   | No file  | `6cdb1c294573`  |
| 1051   | No file  | `6cdb1c294573`  |
| 1044   | No file  | `6cdb1c294573`  |
| 1036   | No file  | `6cdb1c294573`  |
| 1026   | No file  | `6cdb1c294573`  |
| 1016   | No file  | `6cdb1c294573`  |
| 1009   | No file  | `6cdb1c294573`  |
| 1005   | No file  | `6cdb1c294573`  |
| 1000   | No file  | `6cdb1c294573`  |
| 998    | No file  | `6cdb1c294573`  |
| 990    | No file  | `6cdb1c294573`  |
| 979    | No file  | `6cdb1c294573`  |
| 972    | No file  | `6cdb1c294573`  |
| 963    | No file  | `6cdb1c294573`  |
| 955    | No file  | `6cdb1c294573`  |
| 946    | No file  | `6cdb1c294573`  |
| 938    | No file  | `6cdb1c294573`  |
| 927    | No file  | `6cdb1c294573`  |
| 911    | No file  | `6cdb1c294573`  |
| 904    | No file  | `6cdb1c294573`  |
| 899    | No file  | `6cdb1c294573`  |
| 894    | No file  | `6cdb1c294573`  |
| 885    | No file  | `6cdb1c294573`  |
| 879    | No file  | `6cdb1c294573`  |
| 872    | No file  | `6cdb1c294573`  |
| 864    | No file  | `6cdb1c294573`  |
| 855    | No file  | `6cdb1c294573`  |
| 853    | No file  | `6cdb1c294573`  |
| 845    | No file  | `6cdb1c294573`  |
| 837    | No file  | `6cdb1c294573`  |
| 829    | No file  | `6cdb1c294573`  |
| 822    | No file  | `6cdb1c294573`  |
| 814    | No file  | `6cdb1c294573`  |
| 805    | No file  | `6cdb1c294573`  |
| 794    | No file  | `6cdb1c294573`  |
| 787    | No file  | `6cdb1c294573`  |
| 780    | No file  | `6cdb1c294573`  |
| 771    | No file  | `6cdb1c294573`  |
| 760    | No file  | `6cdb1c294573`  |
| 748    | No file  | `6cdb1c294573`  |
| 741    | No file  | `6cdb1c294573`  |
| 736    | No file  | `6cdb1c294573`  |
| 731    | No file  | `6cdb1c294573`  |
| 723    | No file  | `6cdb1c294573`  |
| 711    | No file  | `6cdb1c294573`  |
| 707    | No file  | `6cdb1c294573`  |
| 697    | No file  | `6cdb1c294573`  |
| 689    | No file  | `6cdb1c294573`  |
| 683    | No file  | `6cdb1c294573`  |
| 678    | No file  | `6cdb1c294573`  |
| 670    | No file  | `6cdb1c294573`  |
| 661    | No file  | `6cdb1c294573`  |
| 656    | No file  | `6cdb1c294573`  |
| 652    | No file  | `6cdb1c294573`  |
| 643    | No file  | `6cdb1c294573`  |
| 637    | No file  | `6cdb1c294573`  |
| 630    | No file  | `6cdb1c294573`  |
| 627    | No file  | `6cdb1c294573`  |
| 621    | No file  | `6cdb1c294573`  |
| 617    | No file  | `6cdb1c294573`  |
| 615    | No file  | `6cdb1c294573`  |
| 606    | No file  | `6cdb1c294573`  |
| 599    | No file  | `6cdb1c294573`  |
| 592    | No file  | `6cdb1c294573`  |
| 586    | No file  | `6cdb1c294573`  |
| 577    | No file  | `6cdb1c294573`  |
| 569    | No file  | `6cdb1c294573`  |
| 561    | No file  | `6cdb1c294573`  |
| 554    | No file  | `6cdb1c294573`  |
| 542    | No file  | `6cdb1c294573`  |
| 532    | No file  | `6cdb1c294573`  |
| 531    | No file  | `6cdb1c294573`  |
| 526    | No file  | `6cdb1c294573`  |
| 521    | No file  | `6cdb1c294573`  |
| 517    | No file  | `6cdb1c294573`  |
| 510    | No file  | `6cdb1c294573`  |
| 508    | No file  | `6cdb1c294573`  |
| 504    | No file  | `6cdb1c294573`  |
| 497    | No file  | `6cdb1c294573`  |
| 491    | No file  | `6cdb1c294573`  |
| 485    | No file  | `6cdb1c294573`  |
| 478    | No file  | `6cdb1c294573`  |
| 472    | No file  | `6cdb1c294573`  |
| 466    | No file  | `6cdb1c294573`  |
| 457    | No file  | `6cdb1c294573`  |
| 452    | No file  | `6cdb1c294573`  |
| 449    | No file  | `6cdb1c294573`  |
| 435    | No file  | `6cdb1c294573`  |

<!-- versions:end -->

## Companion Files

| File                          | Required | Role                                                                                 |
| ----------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `yachtnpcdiceinfooffset.dbss` | Optional | `key -> (data_offset, data_size)` of every row. The rows can be walked without it     |
| `yachthandrank.bss`           | Optional | Korean hand rank names, where LOC has none ([`yachthandrank.bss`](../bss/yachthandrank_bss.md)) |
| `yachtdicepreset.dbss`        | Optional | The five dice of each `dice_preset_key` ([`yachtdicepreset.dbss`](yachtdicepreset_dbss.md)) |
| `languagedata_en.loc`         | Optional | NPC names (LOC type 6), knowledge names (LOC type 34) and hand rank names (LOC type 105) |

All multi-byte values are little-endian.

## Layout 2

### File Layout

No `PABR` magic and no string table: a row count, then the rows back to
back to the end of the file.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 28 bytes + hand ranks)

| Offset                | Type                 | Field                 | Notes                                                                     |
| --------------------- | -------------------- | --------------------- | ------------------------------------------------------------------------- |
| `+0x00`               | u32                  | npc_dice_info_key     | Row key, each key once                                                    |
| `+0x04`               | u32                  | npc_dice_info_key_dup | Equals `npc_dice_info_key` on every row. The index file points here       |
| `+0x08`               | u16                  | npc_key               | Character key of the NPC, LOC type 6                                      |
| `+0x0A`               | u32                  | dice_preset_key       | A key of `yachtdicepreset.dbss`                                           |
| `+0x0E`               | u64                  | hand_rank_count       | Number of hand ranks                                                      |
| `+0x16`               | u32[hand_rank_count] | hand_rank_keys        | Keys of `yachthandrank.bss`                                               |
| `hand_rank_keys+0x00` | u32                  | knowledge_key         | The NPC's knowledge entry, LOC type 34                                    |
| `hand_rank_keys+0x04` | u8                   | deck_limit            | `150` on every row (client 1784)                                          |
| `hand_rank_keys+0x05` | u8                   | roll_count_max        | Rolls per turn, `3` or `4` (client 1784)                                  |

### `yachtnpcdiceinfooffset.dbss`

| Offset  | Type              | Field | Notes                                |
| ------- | ----------------- | ----- | ------------------------------------ |
| `+0x00` | u32               | count | Equals the `yachtnpcdiceinfo.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer, see Offset Row |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes |
| ------- | ---- | ----------- | ----- |
| `+0x00` | u32  | key         | `npc_dice_info_key` of the row it points at |
| `+0x04` | u32  | data_offset | Row start + 4, at `npc_dice_info_key_dup` |
| `+0x08` | u32  | data_size   | The row without its leading key |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in file order, and each one points at the row with its key.

## Layout 1

The row ends at `deck_limit`, with no knowledge entry and no roll limit, and
its list does not hold hand ranks (see Open Questions). Only the Row differs
from Layout 2.

### Row (variable: 23 bytes + list)

| Offset            | Type            | Field                 | Notes                                                                                |
| ----------------- | --------------- | --------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`           | u32             | npc_dice_info_key     |                                                                                      |
| `+0x04`           | u32             | npc_dice_info_key_dup |                                                                                      |
| `+0x08`           | u16             | npc_key               |                                                                                      |
| `+0x0A`           | u32             | dice_preset_key       |                                                                                      |
| `+0x0E`           | u64             | unknown_0e            | Number of `unknown_16` entries                                                       |
| `+0x16`           | u32[unknown_0e] | unknown_16            | Keys of an unknown table, `1` to `38` over all clients of this layout                |
| `unknown_16+0x00` | u8              | deck_limit            | `125`, `130`, `140` or `150`                                                         |

## Field Names

The names are those of the `.bss` form. The `NPC_DiceList` sheet of the
version 1784 server workbook `datasheet_minigame.xlsm` has the columns
`NpcDiceInfoKey`, `NPCKey`, `PresetList` (`dice_preset_key`),
`HandRankKeyList`, `DeckLimit`, `MentalCardKey` (`knowledge_key`) and
`RollCountMax`. All seven rows of the client 1784 file equal it in every
column.

`deck_limit` of Layout 1 is read from its place and values: it is one byte
after the list, and most rows from client 1674 on hold the `150` that every
later row holds.

## Open Questions

### The List of Layout 1

`unknown_16` holds keys from `1` to `38`. They are not hand ranks, because
the clients of Layout 1 have no `yachthandrank.bss` and the keys run past its
15 ranks. They are not cards of `yachtdicecard.dbss` either: on client 1680
that table has the keys `31` to `70` and the list holds `3` to `27`. A table
of clients 1614 to 1680 with matching keys, or the game code of one of them,
would name the field.
