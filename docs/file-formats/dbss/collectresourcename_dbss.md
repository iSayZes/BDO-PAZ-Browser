# `collectresourcename.dbss` Format

## Purpose

Gathering models: each record names one world model (a rock, ore vein, tree,
herb or other plant) and the gathering character it stands for, a
`characterstatic.dbss` character with `npc_kind` Collect. Several models map
to one character: on client 3473, 30 models map to Red Coral (`10931`), 23
of them `01_nature/sea/nature_sea_coralreefs_*` and 7 SpeedTree corals
(`bush_seacoral_01`, `weed_seacoral_01` and their variants). The record key is the hash of
the model name.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes  | Records         | Row bytes               |
| ------ | -------------- | -------------------------------- | ------ | --------------- | ----------------------- |
| 2      | 3561 and later | `collectresourcename.dbss`       | 54,402 | 1,113 Record    | 32 to 86, 49 on average |
| 2      | 3561 and later | `collectresourcenameoffset.dbss` | 13,360 | 1,113 Index Row | 12                      |
| 1      | 1346 to 3537   | `collectresourcename.dbss`       | 52,176 | 1,113 Record    | 30 to 84, 47 on average |
| 1      | 1346 to 3537   | `collectresourcenameoffset.dbss` | 13,360 | 1,113 Index Row | 12                      |

| Layout | File                             | Known             | Unknown    |
| ------ | -------------------------------- | ----------------- | ---------- |
| 2      | `collectresourcename.dbss`       | 54,402 B (100.0%) | 0 B (0.0%) |
| 2      | `collectresourcenameoffset.dbss` | 13,360 B (100.0%) | 0 B (0.0%) |
| 1      | `collectresourcename.dbss`       | 52,176 B (100.0%) | 0 B (0.0%) |
| 1      | `collectresourcenameoffset.dbss` | 13,360 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `1dfe966e8171`  |
| 3561   | Layout 2             | `1dfe966e8171`  |
| 3537   | Layout 1             | `1dfe966e8171`  |
| 3483   | Layout 1             | `1dfe966e8171`  |
| 3482   | Layout 1             | `1dfe966e8171`  |
| 3474   | Layout 1             | `1dfe966e8171`  |
| 3473   | Layout 1             | `1dfe966e8171`  |
| 3464   | Layout 1             | `1dfe966e8171`  |
| 3458   | Layout 1             | `1dfe966e8171`  |
| 3454   | Layout 1             | `1dfe966e8171`  |
| 3444   | Layout 1             | `1dfe966e8171`  |
| 3435   | Layout 1             | `1dfe966e8171`  |
| 3426   | Layout 1             | `1dfe966e8171`  |
| 3418   | Layout 1             | `1dfe966e8171`  |
| 3412   | Layout 1             | `1dfe966e8171`  |
| 3402   | Layout 1             | `1dfe966e8171`  |
| 3396   | Layout 1             | `1dfe966e8171`  |
| 3387   | Layout 1             | `1dfe966e8171`  |
| 3381   | Layout 1             | `1dfe966e8171`  |
| 3373   | Layout 1             | `1dfe966e8171`  |
| 3364   | Layout 1             | `1dfe966e8171`  |
| 3356   | Layout 1             | `1dfe966e8171`  |
| 3349   | Layout 1             | `1dfe966e8171`  |
| 3342   | Layout 1             | `1dfe966e8171`  |
| 3335   | Layout 1             | `1dfe966e8171`  |
| 3326   | Layout 1             | `1dfe966e8171`  |
| 3321   | Layout 1             | `1dfe966e8171`  |
| 3314   | Layout 1             | `1dfe966e8171`  |
| 3303   | Layout 1             | `1dfe966e8171`  |
| 3302   | Layout 1             | `1dfe966e8171`  |
| 3293   | Layout 1             | `1dfe966e8171`  |
| 3283   | Layout 1             | `1dfe966e8171`  |
| 3275   | Layout 1             | `1dfe966e8171`  |
| 3267   | Layout 1             | `1dfe966e8171`  |
| 3258   | Layout 1             | `1dfe966e8171`  |
| 3251   | Layout 1             | `1dfe966e8171`  |
| 3242   | Layout 1             | `1dfe966e8171`  |
| 3235   | Layout 1             | `1dfe966e8171`  |
| 3229   | Layout 1             | `1dfe966e8171`  |
| 3212   | Layout 1             | `1dfe966e8171`  |
| 3203   | Layout 1             | `1dfe966e8171`  |
| 3193   | Layout 1             | `1dfe966e8171`  |
| 3186   | Layout 1             | `1dfe966e8171`  |
| 3177   | Layout 1             | `1dfe966e8171`  |
| 3169   | Layout 1             | `1dfe966e8171`  |
| 3158   | Layout 1             | `1dfe966e8171`  |
| 3151   | Layout 1             | `1dfe966e8171`  |
| 3144   | Layout 1             | `1dfe966e8171`  |
| 3133   | Layout 1             | `1dfe966e8171`  |
| 3125   | Layout 1             | `1dfe966e8171`  |
| 3118   | Layout 1             | `1dfe966e8171`  |
| 3111   | Layout 1             | `1dfe966e8171`  |
| 3103   | Layout 1             | `1dfe966e8171`  |
| 3095   | Layout 1             | `1dfe966e8171`  |
| 3086   | Layout 1             | `1dfe966e8171`  |
| 3072   | Layout 1             | `1dfe966e8171`  |
| 3062   | Layout 1             | `1dfe966e8171`  |
| 3052   | Layout 1             | `1dfe966e8171`  |
| 3045   | Layout 1             | `1dfe966e8171`  |
| 3037   | Layout 1             | `1dfe966e8171`  |
| 3030   | Layout 1             | `1dfe966e8171`  |
| 3021   | Layout 1             | `1dfe966e8171`  |
| 3012   | Layout 1             | `1dfe966e8171`  |
| 3002   | Layout 1             | `1dfe966e8171`  |
| 2995   | Layout 1             | `1dfe966e8171`  |
| 2987   | Layout 1             | `1dfe966e8171`  |
| 2978   | Layout 1             | `1dfe966e8171`  |
| 2970   | Layout 1             | `1dfe966e8171`  |
| 2959   | Layout 1             | `1dfe966e8171`  |
| 2951   | Layout 1             | `1dfe966e8171`  |
| 2942   | Layout 1             | `1dfe966e8171`  |
| 2935   | Layout 1             | `1dfe966e8171`  |
| 2932   | Layout 1             | `1dfe966e8171`  |
| 2923   | Layout 1             | `1dfe966e8171`  |
| 2919   | Layout 1             | `1dfe966e8171`  |
| 2907   | Layout 1             | `1dfe966e8171`  |
| 2900   | Layout 1             | `1dfe966e8171`  |
| 2891   | Layout 1             | `1dfe966e8171`  |
| 2882   | Layout 1             | `1dfe966e8171`  |
| 2872   | Layout 1             | `1dfe966e8171`  |
| 2863   | Layout 1             | `1dfe966e8171`  |
| 2855   | Layout 1             | `1dfe966e8171`  |
| 2849   | Layout 1             | `1dfe966e8171`  |
| 2844   | Layout 1             | `1dfe966e8171`  |
| 2834   | Layout 1             | `1dfe966e8171`  |
| 2825   | Layout 1             | `1dfe966e8171`  |
| 2819   | Layout 1             | `1dfe966e8171`  |
| 2811   | Layout 1             | `1dfe966e8171`  |
| 2803   | Layout 1             | `1dfe966e8171`  |
| 2794   | Layout 1             | `1dfe966e8171`  |
| 2783   | Layout 1             | `1dfe966e8171`  |
| 2774   | Layout 1             | `1dfe966e8171`  |
| 2765   | Layout 1             | `1dfe966e8171`  |
| 2756   | Layout 1             | `1dfe966e8171`  |
| 2750   | Layout 1             | `1dfe966e8171`  |
| 2743   | Layout 1             | `1dfe966e8171`  |
| 2736   | Layout 1             | `1dfe966e8171`  |
| 2726   | Layout 1             | `1dfe966e8171`  |
| 2717   | Layout 1             | `1dfe966e8171`  |
| 2709   | Layout 1             | `1dfe966e8171`  |
| 2703   | Layout 1             | `1dfe966e8171`  |
| 2695   | Layout 1             | `1dfe966e8171`  |
| 2684   | Layout 1             | `1dfe966e8171`  |
| 2672   | Layout 1             | `1dfe966e8171`  |
| 2665   | Layout 1             | `1dfe966e8171`  |
| 2657   | Layout 1             | `1dfe966e8171`  |
| 2649   | Layout 1             | `1dfe966e8171`  |
| 2644   | Layout 1             | `1dfe966e8171`  |
| 2637   | Layout 1             | `1dfe966e8171`  |
| 2629   | Layout 1             | `1dfe966e8171`  |
| 2619   | Layout 1             | `1dfe966e8171`  |
| 2612   | Layout 1             | `1dfe966e8171`  |
| 2606   | Layout 1             | `1dfe966e8171`  |
| 2602   | Layout 1             | `1dfe966e8171`  |
| 2601   | Layout 1             | `1dfe966e8171`  |
| 2592   | Layout 1             | `1dfe966e8171`  |
| 2583   | Layout 1             | `1dfe966e8171`  |
| 2575   | Layout 1             | `1dfe966e8171`  |
| 2567   | Layout 1             | `1dfe966e8171`  |
| 2560   | Layout 1             | `1dfe966e8171`  |
| 2553   | Layout 1             | `1dfe966e8171`  |
| 2545   | Layout 1             | `1dfe966e8171`  |
| 2538   | Layout 1             | `1dfe966e8171`  |
| 2529   | Layout 1             | `1dfe966e8171`  |
| 2519   | Layout 1             | `1dfe966e8171`  |
| 2513   | Layout 1             | `1dfe966e8171`  |
| 2510   | Layout 1             | `1dfe966e8171`  |
| 2507   | Layout 1             | `1dfe966e8171`  |
| 2503   | Layout 1             | `1dfe966e8171`  |
| 2498   | Layout 1             | `1dfe966e8171`  |
| 2492   | Layout 1             | `1dfe966e8171`  |
| 2487   | Layout 1             | `1dfe966e8171`  |
| 2480   | Layout 1             | `1dfe966e8171`  |
| 2474   | Layout 1             | `1dfe966e8171`  |
| 2468   | Layout 1             | `1dfe966e8171`  |
| 2460   | Layout 1             | `1dfe966e8171`  |
| 2453   | Layout 1             | `1dfe966e8171`  |
| 2444   | Layout 1             | `1dfe966e8171`  |
| 2438   | Layout 1             | `1dfe966e8171`  |
| 2434   | Layout 1             | `1dfe966e8171`  |
| 2429   | Layout 1             | `1dfe966e8171`  |
| 2421   | Layout 1             | `1dfe966e8171`  |
| 2414   | Layout 1             | `1dfe966e8171`  |
| 2407   | Layout 1             | `1dfe966e8171`  |
| 2401   | Layout 1             | `1dfe966e8171`  |
| 2397   | Layout 1             | `1dfe966e8171`  |
| 2393   | Layout 1             | `1dfe966e8171`  |
| 2384   | Layout 1             | `1dfe966e8171`  |
| 2378   | Layout 1             | `1dfe966e8171`  |
| 2372   | Layout 1             | `1dfe966e8171`  |
| 2358   | Layout 1             | `1dfe966e8171`  |
| 2352   | Layout 1             | `1dfe966e8171`  |
| 2347   | Layout 1             | `1dfe966e8171`  |
| 2343   | Layout 1             | `1dfe966e8171`  |
| 2335   | Layout 1             | `1dfe966e8171`  |
| 2327   | Layout 1             | `1dfe966e8171`  |
| 2324   | Layout 1             | `1dfe966e8171`  |
| 2319   | Layout 1             | `1dfe966e8171`  |
| 2313   | Layout 1             | `1dfe966e8171`  |
| 2308   | Layout 1             | `1dfe966e8171`  |
| 2302   | Layout 1             | `1dfe966e8171`  |
| 2295   | Layout 1             | `1dfe966e8171`  |
| 2290   | Layout 1             | `1dfe966e8171`  |
| 2284   | Layout 1             | `1dfe966e8171`  |
| 2276   | Layout 1             | `1dfe966e8171`  |
| 2269   | Layout 1             | `1dfe966e8171`  |
| 2259   | Layout 1             | `1dfe966e8171`  |
| 2250   | Layout 1             | `1dfe966e8171`  |
| 2243   | Layout 1             | `1dfe966e8171`  |
| 2235   | Layout 1             | `1dfe966e8171`  |
| 2229   | Layout 1             | `1dfe966e8171`  |
| 2224   | Layout 1             | `1dfe966e8171`  |
| 2218   | Layout 1             | `1dfe966e8171`  |
| 2215   | Layout 1             | `1dfe966e8171`  |
| 2207   | Layout 1             | `1dfe966e8171`  |
| 2203   | Layout 1             | `1dfe966e8171`  |
| 2196   | Layout 1             | `1dfe966e8171`  |
| 2192   | Layout 1             | `1dfe966e8171`  |
| 2189   | Layout 1             | `1dfe966e8171`  |
| 2183   | Layout 1             | `1dfe966e8171`  |
| 2179   | Layout 1             | `1dfe966e8171`  |
| 2171   | Layout 1             | `1dfe966e8171`  |
| 2163   | Layout 1             | `1dfe966e8171`  |
| 2156   | Layout 1             | `1dfe966e8171`  |
| 2151   | Layout 1             | `1dfe966e8171`  |
| 2147   | Layout 1             | `1dfe966e8171`  |
| 2142   | Layout 1             | `1dfe966e8171`  |
| 2138   | Layout 1             | `1dfe966e8171`  |
| 2134   | Layout 1             | `1dfe966e8171`  |
| 2130   | Layout 1             | `1dfe966e8171`  |
| 2122   | Layout 1             | `1dfe966e8171`  |
| 2107   | Layout 1             | `1dfe966e8171`  |
| 2098   | Layout 1             | `1dfe966e8171`  |
| 2089   | Layout 1             | `1dfe966e8171`  |
| 2081   | Layout 1             | `1dfe966e8171`  |
| 2073   | Layout 1             | `1dfe966e8171`  |
| 2067   | Layout 1             | `1dfe966e8171`  |
| 2063   | Layout 1             | `1dfe966e8171`  |
| 2059   | Layout 1             | `1dfe966e8171`  |
| 2052   | Layout 1             | `1dfe966e8171`  |
| 2044   | Layout 1             | `1dfe966e8171`  |
| 2039   | Layout 1             | `1dfe966e8171`  |
| 2032   | Layout 1             | `1dfe966e8171`  |
| 2025   | Layout 1             | `1dfe966e8171`  |
| 2011   | Layout 1             | `1dfe966e8171`  |
| 2005   | Layout 1             | `1dfe966e8171`  |
| 2000   | Layout 1             | `1dfe966e8171`  |
| 1996   | Layout 1             | `1dfe966e8171`  |
| 1991   | Layout 1             | `1dfe966e8171`  |
| 1985   | Layout 1             | `1dfe966e8171`  |
| 1980   | Layout 1             | `1dfe966e8171`  |
| 1969   | Layout 1             | `1dfe966e8171`  |
| 1964   | Layout 1             | `1dfe966e8171`  |
| 1958   | Layout 1             | `1dfe966e8171`  |
| 1950   | Layout 1             | `1dfe966e8171`  |
| 1945   | Layout 1             | `1dfe966e8171`  |
| 1937   | Layout 1             | `1dfe966e8171`  |
| 1933   | Layout 1             | `1dfe966e8171`  |
| 1927   | Layout 1             | `1dfe966e8171`  |
| 1921   | Layout 1             | `1dfe966e8171`  |
| 1914   | Layout 1             | `1dfe966e8171`  |
| 1908   | Layout 1             | `1dfe966e8171`  |
| 1897   | Layout 1             | `1dfe966e8171`  |
| 1892   | Layout 1             | `1dfe966e8171`  |
| 1886   | Layout 1             | `1dfe966e8171`  |
| 1881   | Layout 1             | `1dfe966e8171`  |
| 1871   | Layout 1             | `1dfe966e8171`  |
| 1866   | Layout 1             | `1dfe966e8171`  |
| 1862   | Layout 1             | `1dfe966e8171`  |
| 1854   | Layout 1             | `1dfe966e8171`  |
| 1846   | Layout 1             | `1dfe966e8171`  |
| 1838   | Layout 1             | `1dfe966e8171`  |
| 1832   | Layout 1             | `1dfe966e8171`  |
| 1826   | Layout 1             | `1dfe966e8171`  |
| 1822   | Layout 1             | `1dfe966e8171`  |
| 1818   | Layout 1             | `1dfe966e8171`  |
| 1804   | Layout 1             | `1dfe966e8171`  |
| 1794   | Layout 1             | `1dfe966e8171`  |
| 1790   | Layout 1             | `1dfe966e8171`  |
| 1784   | Layout 1             | `1dfe966e8171`  |
| 1774   | Layout 1             | `1dfe966e8171`  |
| 1771   | Layout 1             | `1dfe966e8171`  |
| 1762   | Layout 1             | `1dfe966e8171`  |
| 1759   | Layout 1             | `1dfe966e8171`  |
| 1754   | Layout 1             | `1dfe966e8171`  |
| 1749   | Layout 1             | `1dfe966e8171`  |
| 1743   | Layout 1             | `1dfe966e8171`  |
| 1737   | Layout 1             | `1dfe966e8171`  |
| 1731   | Layout 1             | `1dfe966e8171`  |
| 1725   | Layout 1             | `1dfe966e8171`  |
| 1717   | Layout 1             | `1dfe966e8171`  |
| 1710   | Layout 1             | `1dfe966e8171`  |
| 1704   | Layout 1             | `1dfe966e8171`  |
| 1698   | Layout 1             | `1dfe966e8171`  |
| 1690   | Layout 1             | `1dfe966e8171`  |
| 1685   | Layout 1             | `1dfe966e8171`  |
| 1680   | Layout 1             | `1dfe966e8171`  |
| 1674   | Layout 1             | `1dfe966e8171`  |
| 1668   | Layout 1             | `1dfe966e8171`  |
| 1659   | Layout 1             | `1dfe966e8171`  |
| 1649   | Layout 1             | `1dfe966e8171`  |
| 1642   | Layout 1             | `1dfe966e8171`  |
| 1636   | Layout 1             | `1dfe966e8171`  |
| 1628   | Layout 1             | `1dfe966e8171`  |
| 1622   | Layout 1             | `1dfe966e8171`  |
| 1614   | Layout 1             | `1dfe966e8171`  |
| 1608   | Layout 1             | `1dfe966e8171`  |
| 1602   | Layout 1             | `1dfe966e8171`  |
| 1598   | Layout 1             | `1dfe966e8171`  |
| 1594   | Layout 1             | `1dfe966e8171`  |
| 1590   | Layout 1             | `1dfe966e8171`  |
| 1587   | Layout 1             | `1dfe966e8171`  |
| 1584   | Layout 1             | `1dfe966e8171`  |
| 1579   | Layout 1             | `1dfe966e8171`  |
| 1572   | Layout 1             | `1dfe966e8171`  |
| 1565   | Layout 1             | `1dfe966e8171`  |
| 1559   | Layout 1             | `1dfe966e8171`  |
| 1554   | Layout 1             | `1dfe966e8171`  |
| 1547   | Layout 1             | `1dfe966e8171`  |
| 1537   | Layout 1             | `1dfe966e8171`  |
| 1529   | Layout 1             | `1dfe966e8171`  |
| 1524   | Layout 1             | `1dfe966e8171`  |
| 1519   | Layout 1             | `1dfe966e8171`  |
| 1509   | Layout 1             | `1dfe966e8171`  |
| 1506   | Layout 1             | `1dfe966e8171`  |
| 1504   | Layout 1             | `1dfe966e8171`  |
| 1500   | Layout 1             | `1dfe966e8171`  |
| 1493   | Layout 1             | `1dfe966e8171`  |
| 1489   | Layout 1             | `1dfe966e8171`  |
| 1485   | Layout 1             | `1dfe966e8171`  |
| 1481   | Layout 1             | `1dfe966e8171`  |
| 1474   | Layout 1             | `1dfe966e8171`  |
| 1466   | Layout 1             | `1dfe966e8171`  |
| 1462   | Layout 1             | `1dfe966e8171`  |
| 1459   | Layout 1             | `1dfe966e8171`  |
| 1453   | Layout 1             | `1dfe966e8171`  |
| 1450   | Layout 1             | `1dfe966e8171`  |
| 1445   | Layout 1             | `1dfe966e8171`  |
| 1439   | Layout 1             | `1dfe966e8171`  |
| 1433   | Layout 1             | `1dfe966e8171`  |
| 1430   | Layout 1             | `1dfe966e8171`  |
| 1426   | Layout 1             | `1dfe966e8171`  |
| 1421   | Layout 1             | `1dfe966e8171`  |
| 1417   | Layout 1             | `1dfe966e8171`  |
| 1416   | Layout 1             | `1dfe966e8171`  |
| 1409   | Layout 1             | `1dfe966e8171`  |
| 1405   | Layout 1             | `1dfe966e8171`  |
| 1401   | Layout 1             | `1dfe966e8171`  |
| 1396   | Layout 1             | `1dfe966e8171`  |
| 1391   | Layout 1             | `1dfe966e8171`  |
| 1390   | Layout 1             | `1dfe966e8171`  |
| 1386   | Layout 1             | `1dfe966e8171`  |
| 1381   | Layout 1             | `1dfe966e8171`  |
| 1379   | Layout 1             | `1dfe966e8171`  |
| 1372   | Layout 1             | `1dfe966e8171`  |
| 1366   | Layout 1             | `1dfe966e8171`  |
| 1364   | Layout 1             | `1dfe966e8171`  |
| 1363   | Layout 1             | `1dfe966e8171`  |
| 1360   | Layout 1             | `1dfe966e8171`  |
| 1358   | Layout 1             | `1dfe966e8171`  |
| 1355   | Layout 1             | `1dfe966e8171`  |
| 1351   | Layout 1             | `1dfe966e8171`  |
| 1348   | Layout 1             | `1dfe966e8171`  |
| 1346   | Layout 1             | `1dfe966e8171`  |
| 1341   | No documented layout | `1dfe966e8171`  |
| 1340   | No documented layout | `1dfe966e8171`  |
| 1338   | No documented layout | `1dfe966e8171`  |
| 1335   | No documented layout | `1dfe966e8171`  |
| 1333   | No documented layout | `1dfe966e8171`  |
| 1329   | No documented layout | `1dfe966e8171`  |
| 1327   | No documented layout | `1dfe966e8171`  |
| 1324   | No documented layout | `1dfe966e8171`  |
| 1321   | No documented layout | `1dfe966e8171`  |
| 1319   | No documented layout | `1dfe966e8171`  |
| 1318   | No documented layout | `1dfe966e8171`  |
| 1316   | No documented layout | `1dfe966e8171`  |
| 1313   | No documented layout | `1dfe966e8171`  |
| 1311   | No documented layout | `1dfe966e8171`  |
| 1309   | No documented layout | `1dfe966e8171`  |
| 1304   | No documented layout | `1dfe966e8171`  |
| 1292   | No documented layout | `1dfe966e8171`  |
| 1286   | No documented layout | `1dfe966e8171`  |
| 1280   | No documented layout | `1dfe966e8171`  |
| 1276   | No documented layout | `1dfe966e8171`  |
| 1267   | No documented layout | `1dfe966e8171`  |
| 1261   | No documented layout | `1dfe966e8171`  |
| 1256   | No documented layout | `1dfe966e8171`  |
| 1250   | No file              | `1dfe966e8171`  |
| 1246   | No file              | `1dfe966e8171`  |
| 1239   | No file              | `1dfe966e8171`  |
| 1230   | No file              | `1dfe966e8171`  |
| 1226   | No file              | `1dfe966e8171`  |
| 1220   | No file              | `1dfe966e8171`  |
| 1217   | No file              | `1dfe966e8171`  |
| 1211   | No file              | `1dfe966e8171`  |
| 1210   | No file              | `1dfe966e8171`  |
| 1208   | No file              | `1dfe966e8171`  |
| 1203   | No file              | `1dfe966e8171`  |
| 1197   | No file              | `1dfe966e8171`  |
| 1194   | No file              | `1dfe966e8171`  |
| 1192   | No file              | `1dfe966e8171`  |
| 1187   | No file              | `1dfe966e8171`  |
| 1183   | No file              | `1dfe966e8171`  |
| 1177   | No file              | `1dfe966e8171`  |
| 1173   | No file              | `1dfe966e8171`  |
| 1167   | No file              | `1dfe966e8171`  |
| 1164   | No file              | `1dfe966e8171`  |
| 1156   | No file              | `1dfe966e8171`  |
| 1149   | No file              | `1dfe966e8171`  |
| 1144   | No file              | `1dfe966e8171`  |
| 1137   | No file              | `1dfe966e8171`  |
| 1132   | No file              | `1dfe966e8171`  |
| 1127   | No file              | `1dfe966e8171`  |
| 1122   | No file              | `1dfe966e8171`  |
| 1118   | No file              | `1dfe966e8171`  |
| 1114   | No file              | `1dfe966e8171`  |
| 1109   | No file              | `1dfe966e8171`  |
| 1102   | No file              | `1dfe966e8171`  |
| 1096   | No file              | `1dfe966e8171`  |
| 1088   | No file              | `1dfe966e8171`  |
| 1081   | No file              | `1dfe966e8171`  |
| 1076   | No file              | `1dfe966e8171`  |
| 1069   | No file              | `1dfe966e8171`  |
| 1064   | No file              | `1dfe966e8171`  |
| 1058   | No file              | `1dfe966e8171`  |
| 1051   | No file              | `1dfe966e8171`  |
| 1044   | No file              | `1dfe966e8171`  |
| 1036   | No file              | `1dfe966e8171`  |
| 1026   | No file              | `1dfe966e8171`  |
| 1016   | No file              | `1dfe966e8171`  |
| 1009   | No file              | `1dfe966e8171`  |
| 1005   | No file              | `1dfe966e8171`  |
| 1000   | No file              | `1dfe966e8171`  |
| 998    | No file              | `1dfe966e8171`  |
| 990    | No file              | `1dfe966e8171`  |
| 979    | No file              | `1dfe966e8171`  |
| 972    | No file              | `1dfe966e8171`  |
| 963    | No file              | `1dfe966e8171`  |
| 955    | No file              | `1dfe966e8171`  |
| 946    | No file              | `1dfe966e8171`  |
| 938    | No file              | `1dfe966e8171`  |
| 927    | No file              | `1dfe966e8171`  |
| 911    | No file              | `1dfe966e8171`  |
| 904    | No file              | `1dfe966e8171`  |
| 899    | No file              | `1dfe966e8171`  |
| 894    | No file              | `1dfe966e8171`  |
| 885    | No file              | `1dfe966e8171`  |
| 879    | No file              | `1dfe966e8171`  |
| 872    | No file              | `1dfe966e8171`  |
| 864    | No file              | `1dfe966e8171`  |
| 855    | No file              | `1dfe966e8171`  |
| 853    | No file              | `1dfe966e8171`  |
| 845    | No file              | `1dfe966e8171`  |
| 837    | No file              | `1dfe966e8171`  |
| 829    | No file              | `1dfe966e8171`  |
| 822    | No file              | `1dfe966e8171`  |
| 814    | No file              | `1dfe966e8171`  |
| 805    | No file              | `1dfe966e8171`  |
| 794    | No file              | `1dfe966e8171`  |
| 787    | No file              | `1dfe966e8171`  |
| 780    | No file              | `1dfe966e8171`  |
| 771    | No file              | `1dfe966e8171`  |
| 760    | No file              | `1dfe966e8171`  |
| 748    | No file              | `1dfe966e8171`  |
| 741    | No file              | `1dfe966e8171`  |
| 736    | No file              | `1dfe966e8171`  |
| 731    | No file              | `1dfe966e8171`  |
| 723    | No file              | `1dfe966e8171`  |
| 711    | No file              | `1dfe966e8171`  |
| 707    | No file              | `1dfe966e8171`  |
| 697    | No file              | `1dfe966e8171`  |
| 689    | No file              | `1dfe966e8171`  |
| 683    | No file              | `1dfe966e8171`  |
| 678    | No file              | `1dfe966e8171`  |
| 670    | No file              | `1dfe966e8171`  |
| 661    | No file              | `1dfe966e8171`  |
| 656    | No file              | `1dfe966e8171`  |
| 652    | No file              | `1dfe966e8171`  |
| 643    | No file              | `1dfe966e8171`  |
| 637    | No file              | `1dfe966e8171`  |
| 630    | No file              | `1dfe966e8171`  |
| 627    | No file              | `1dfe966e8171`  |
| 621    | No file              | `1dfe966e8171`  |
| 617    | No file              | `1dfe966e8171`  |
| 615    | No file              | `1dfe966e8171`  |
| 606    | No file              | `1dfe966e8171`  |
| 599    | No file              | `1dfe966e8171`  |
| 592    | No file              | `1dfe966e8171`  |
| 586    | No file              | `1dfe966e8171`  |
| 577    | No file              | `1dfe966e8171`  |
| 569    | No file              | `1dfe966e8171`  |
| 561    | No file              | `1dfe966e8171`  |
| 554    | No file              | `1dfe966e8171`  |
| 542    | No file              | `1dfe966e8171`  |
| 532    | No file              | `1dfe966e8171`  |
| 531    | No file              | `1dfe966e8171`  |
| 526    | No file              | `1dfe966e8171`  |
| 521    | No file              | `1dfe966e8171`  |
| 517    | No file              | `1dfe966e8171`  |
| 510    | No file              | `1dfe966e8171`  |
| 508    | No file              | `1dfe966e8171`  |
| 504    | No file              | `1dfe966e8171`  |
| 497    | No file              | `1dfe966e8171`  |
| 491    | No file              | `1dfe966e8171`  |
| 485    | No file              | `1dfe966e8171`  |
| 478    | No file              | `1dfe966e8171`  |
| 472    | No file              | `1dfe966e8171`  |
| 466    | No file              | `1dfe966e8171`  |
| 457    | No file              | `1dfe966e8171`  |
| 452    | No file              | `1dfe966e8171`  |
| 449    | No file              | `1dfe966e8171`  |
| 435    | No file              | `1dfe966e8171`  |

<!-- versions:end -->

## Companion Files

| File                                 | Required | Role                                                                 |
| ------------------------------------ | -------- | -------------------------------------------------------------------- |
| `collectresourcenameoffset.dbss`     | Optional | `name_hash -> (data_offset, data_size)` index, see below; the records can be walked without it |
| [`characterstatic.dbss`](characterstatic_dbss.md) | Optional | The character a `character_key` names; the handler links each key to its row |

Character names come from LOC type 6.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type          | Field   | Notes                                                |
| ------- | ------------- | ------- | ---------------------------------------------------- |
| `+0x00` | u32           | count   | Number of records; `1,112` on client 3473            |
| `+0x04` | Record[count] | records | Back to back to the end of the file; see Record      |

### Record (variable: 20 bytes + name text)

| Offset                    | Type | Field              | Notes                                                                  |
| ------------------------- | ---- | ------------------ | ---------------------------------------------------------------------- |
| `+0x00`                   | u32  | name_hash          | lookup3 `hashlittle` of the `resource_file_name` bytes with seed `0xC5EDE`; unique per record, the index key |
| `+0x04`                   | u32  | name_hash_dup      | Equal to `name_hash` in every record; the index's `data_offset` points here |
| `+0x08`                   | str8 | resource_file_name | Model name, lower case, no file extension; unique per record           |
| `resource_file_name+0x00` | u32  | character_key      | Gathering character, a `characterstatic.dbss` `character_id`           |

`name_hash` is the same hash `_common/string_hash.py` computes for
`stringtable.bss` keys, run over the ASCII name bytes instead of UTF-16LE:
`weed_seasphere_b_01` hashes to `0xDEA23636`. It matches all 1,112 records
on client 3473 and all 1,017 on client 1784. The records are not sorted by
hash, name or character.

### `collectresourcenameoffset.dbss`

| Offset  | Type             | Field | Notes                                      |
| ------- | ---------------- | ----- | ------------------------------------------ |
| `+0x00` | u32              | count | Equals the `collectresourcename.dbss` count |
| `+0x04` | Index Row[count] | rows  | No magic, no trailer; see Index Row        |

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                      |
| ------- | ---- | ----------- | ------------------------------------------ |
| `+0x00` | u32  | name_hash   | Record key                                 |
| `+0x04` | u32  | data_offset | Record start + 4, at `name_hash_dup`       |
| `+0x08` | u32  | data_size   | Record size - 4: `16` + the name length    |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. The rows
are not in file order; on client 3473 every row matches the record walked
from the start of the file.

## Layout 1

`character_key` is a u16, and the index `data_size` is `14` plus the name
length.

### Record (variable: 18 bytes + name text)

| Offset                    | Type | Field              | Notes                                                                  |
| ------------------------- | ---- | ------------------ | ---------------------------------------------------------------------- |
| `+0x00`                   | u32  | name_hash | |
| `+0x04`                   | u32  | name_hash_dup | |
| `+0x08`                   | str8 | resource_file_name | |
| `resource_file_name+0x00` | u16  | character_key | |

## Field Names

The record is the `CollectResourceName_Table` sheet of the version 1784
server datasheets, with the columns `ResourceFileName` and
`CharacterObjectIndex`. The compiled name is the sheet's `ResourceFileName`
in lower case, trimmed, with its last extension (`.pam`, `.srt`) cut off:
`00_Common/Lamp/Lamp_Stand_FirePot_01.On.pam` is stored as
`00_common/lamp/lamp_stand_firepot_01.on`, and the sheet's
`tree_alaskacedar_short_b_01.srt ` (with a trailing space) as
`tree_alaskacedar_short_b_01`.

| Field              | Column                 | Shared names, same value |
| ------------------ | ---------------------- | ------------------------ |
| resource_file_name | `ResourceFileName`     | 1,017 of 1,017 (client 1784), 1,011 of 1,011 (client 3473) |
| character_key      | `CharacterObjectIndex` | 1,017 of 1,017 (client 1784), 1,011 of 1,011 (client 3473) |

Client 3473 has 101 names the sheet lacks, and 6 of the sheet's names
(`collecting_mushroom_14_c` to `_17`, `08_dri_stone_set01_04`,
`drigan_yeti_jade_04`) are gone.

## Notes

- On client 3473 the 1,112 records name 561 distinct characters. Every one
  is a `characterstatic.dbss` character with `npc_kind` Collect, and every
  one is also the key that starts a row of [`collect.dbss`](collect_dbss.md) (713 rows on
  client 3474). The character's `label_kr` is often one of its
  model names in another case (`Weed_Seasphere_01` for Agar `10369`, whose
  four models are `weed_seasphere_01`, `_02`, `_b_01` and `_c_01`).
- The name has two forms (client 3473). 423 names hold a folder and are a
  model path below `object/` without `.pam`: 394 of them exist as
  `object/<name>.pam`, the other 29 have no file. The 689 names without a
  folder are SpeedTree basenames: 662 exist as `speedtreedata/**/<name>.srt`,
  15 only as a `.pam` basename (`07_dri_stone_set*`, `collecting_oldtree_*`),
  12 have no file.
- [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor)
  lists this file with `collect.dbss` as "gatherable identity and internal
  mesh names; no yields or rates", which fits: the record holds no item,
  rate or position.
