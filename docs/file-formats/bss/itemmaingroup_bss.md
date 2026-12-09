# `itemmaingroup.bss` Format

## Purpose

Item main groups: each group lists one or more [`itemsubgroup.dbss`](../dbss/itemsubgroup_dbss.md) subgroups, each with an optional condition script. [`characterfunction.dbss`](../dbss/characterfunction_dbss.md) points its shop, sell, guild shop and trade fields here, so a group is the item list an NPC window shows. The plain PABR file holds the groups, then a string table of the condition scripts.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes   | Records                    | Row bytes |
| ------ | -------------- | ------------------- | ------- | -------------------------- | --------- |
| 3      | 3537 and later | `itemmaingroup.bss` | 729,730 | 19,232 Entry, 16,827 Group | 12        |
| 2      | 2726 to 3483   | `itemmaingroup.bss` | 684,909 | 19,069 Entry, 16,664 Group | 10        |
| 1      | 805 to 2717    | `itemmaingroup.bss` | 537,650 | 15,679 Entry, 13,671 Group | 10        |

| Layout | File                | Known             | Unknown           |
| ------ | ------------------- | ----------------- | ----------------- |
| 3      | `itemmaingroup.bss` | 383,570 B (52.6%) | 346,160 B (47.4%) |
| 2      | `itemmaingroup.bss` | 342,009 B (49.9%) | 342,900 B (50.1%) |
| 1      | `itemmaingroup.bss` | 269,869 B (50.2%) | 267,781 B (49.8%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3537   | Layout 3             | `484839dd5813`  |
| 3483   | Layout 2             | `563c608b0a75`  |
| 3482   | Layout 2             | `484839dd5813`  |
| 3474   | Layout 2             | `484839dd5813`  |
| 3473   | Layout 2             | `484839dd5813`  |
| 3464   | Layout 2             | `484839dd5813`  |
| 3458   | Layout 2             | `484839dd5813`  |
| 3454   | Layout 2             | `484839dd5813`  |
| 3444   | Layout 2             | `484839dd5813`  |
| 3435   | Layout 2             | `484839dd5813`  |
| 3426   | Layout 2             | `484839dd5813`  |
| 3418   | Layout 2             | `484839dd5813`  |
| 3412   | Layout 2             | `484839dd5813`  |
| 3402   | Layout 2             | `484839dd5813`  |
| 3396   | Layout 2             | `484839dd5813`  |
| 3387   | Layout 2             | `484839dd5813`  |
| 3381   | Layout 2             | `484839dd5813`  |
| 3373   | Layout 2             | `484839dd5813`  |
| 3364   | Layout 2             | `484839dd5813`  |
| 3356   | Layout 2             | `484839dd5813`  |
| 3349   | Layout 2             | `484839dd5813`  |
| 3342   | Layout 2             | `484839dd5813`  |
| 3335   | Layout 2             | `484839dd5813`  |
| 3326   | Layout 2             | `484839dd5813`  |
| 3321   | Layout 2             | `484839dd5813`  |
| 3314   | Layout 2             | `484839dd5813`  |
| 3303   | Layout 2             | `484839dd5813`  |
| 3302   | Layout 2             | `484839dd5813`  |
| 3293   | Layout 2             | `484839dd5813`  |
| 3283   | Layout 2             | `484839dd5813`  |
| 3275   | Layout 2             | `484839dd5813`  |
| 3267   | Layout 2             | `484839dd5813`  |
| 3258   | Layout 2             | `484839dd5813`  |
| 3251   | Layout 2             | `484839dd5813`  |
| 3242   | Layout 2             | `484839dd5813`  |
| 3235   | Layout 2             | `484839dd5813`  |
| 3229   | Layout 2             | `484839dd5813`  |
| 3212   | Layout 2             | `484839dd5813`  |
| 3203   | Layout 2             | `484839dd5813`  |
| 3193   | Layout 2             | `484839dd5813`  |
| 3186   | Layout 2             | `484839dd5813`  |
| 3177   | Layout 2             | `484839dd5813`  |
| 3169   | Layout 2             | `484839dd5813`  |
| 3158   | Layout 2             | `484839dd5813`  |
| 3151   | Layout 2             | `484839dd5813`  |
| 3144   | Layout 2             | `484839dd5813`  |
| 3133   | Layout 2             | `484839dd5813`  |
| 3125   | Layout 2             | `484839dd5813`  |
| 3118   | Layout 2             | `484839dd5813`  |
| 3111   | Layout 2             | `484839dd5813`  |
| 3103   | Layout 2             | `484839dd5813`  |
| 3095   | Layout 2             | `484839dd5813`  |
| 3086   | Layout 2             | `484839dd5813`  |
| 3072   | Layout 2             | `484839dd5813`  |
| 3062   | Layout 2             | `484839dd5813`  |
| 3052   | Layout 2             | `484839dd5813`  |
| 3045   | Layout 2             | `484839dd5813`  |
| 3037   | Layout 2             | `484839dd5813`  |
| 3030   | Layout 2             | `484839dd5813`  |
| 3021   | Layout 2             | `484839dd5813`  |
| 3012   | Layout 2             | `484839dd5813`  |
| 3002   | Layout 2             | `484839dd5813`  |
| 2995   | Layout 2             | `484839dd5813`  |
| 2987   | Layout 2             | `484839dd5813`  |
| 2978   | Layout 2             | `484839dd5813`  |
| 2970   | Layout 2             | `484839dd5813`  |
| 2959   | Layout 2             | `484839dd5813`  |
| 2951   | Layout 2             | `484839dd5813`  |
| 2942   | Layout 2             | `484839dd5813`  |
| 2935   | Layout 2             | `484839dd5813`  |
| 2932   | Layout 2             | `484839dd5813`  |
| 2923   | Layout 2             | `484839dd5813`  |
| 2919   | Layout 2             | `484839dd5813`  |
| 2907   | Layout 2             | `484839dd5813`  |
| 2900   | Layout 2             | `484839dd5813`  |
| 2891   | Layout 2             | `484839dd5813`  |
| 2882   | Layout 2             | `484839dd5813`  |
| 2872   | Layout 2             | `484839dd5813`  |
| 2863   | Layout 2             | `484839dd5813`  |
| 2855   | Layout 2             | `484839dd5813`  |
| 2849   | Layout 2             | `484839dd5813`  |
| 2844   | Layout 2             | `484839dd5813`  |
| 2834   | Layout 2             | `484839dd5813`  |
| 2825   | Layout 2             | `484839dd5813`  |
| 2819   | Layout 2             | `484839dd5813`  |
| 2811   | Layout 2             | `484839dd5813`  |
| 2803   | Layout 2             | `484839dd5813`  |
| 2794   | Layout 2             | `484839dd5813`  |
| 2783   | Layout 2             | `484839dd5813`  |
| 2774   | Layout 2             | `484839dd5813`  |
| 2765   | Layout 2             | `484839dd5813`  |
| 2756   | Layout 2             | `484839dd5813`  |
| 2750   | Layout 2             | `484839dd5813`  |
| 2743   | Layout 2             | `484839dd5813`  |
| 2736   | Layout 2             | `484839dd5813`  |
| 2726   | Layout 2             | `484839dd5813`  |
| 2717   | Layout 1             | `484839dd5813`  |
| 2709   | Layout 1             | `484839dd5813`  |
| 2703   | Layout 1             | `484839dd5813`  |
| 2695   | Layout 1             | `484839dd5813`  |
| 2684   | Layout 1             | `484839dd5813`  |
| 2672   | Layout 1             | `484839dd5813`  |
| 2665   | Layout 1             | `484839dd5813`  |
| 2657   | Layout 1             | `484839dd5813`  |
| 2649   | Layout 1             | `484839dd5813`  |
| 2644   | Layout 1             | `484839dd5813`  |
| 2637   | Layout 1             | `484839dd5813`  |
| 2629   | Layout 1             | `484839dd5813`  |
| 2619   | Layout 1             | `484839dd5813`  |
| 2612   | Layout 1             | `484839dd5813`  |
| 2606   | Layout 1             | `484839dd5813`  |
| 2602   | Layout 1             | `484839dd5813`  |
| 2601   | Layout 1             | `484839dd5813`  |
| 2592   | Layout 1             | `484839dd5813`  |
| 2583   | Layout 1             | `484839dd5813`  |
| 2575   | Layout 1             | `484839dd5813`  |
| 2567   | Layout 1             | `484839dd5813`  |
| 2560   | Layout 1             | `484839dd5813`  |
| 2553   | Layout 1             | `484839dd5813`  |
| 2545   | Layout 1             | `484839dd5813`  |
| 2538   | Layout 1             | `484839dd5813`  |
| 2529   | Layout 1             | `484839dd5813`  |
| 2519   | Layout 1             | `484839dd5813`  |
| 2513   | Layout 1             | `484839dd5813`  |
| 2510   | Layout 1             | `484839dd5813`  |
| 2507   | Layout 1             | `484839dd5813`  |
| 2503   | Layout 1             | `484839dd5813`  |
| 2498   | Layout 1             | `484839dd5813`  |
| 2492   | Layout 1             | `484839dd5813`  |
| 2487   | Layout 1             | `484839dd5813`  |
| 2480   | Layout 1             | `484839dd5813`  |
| 2474   | Layout 1             | `484839dd5813`  |
| 2468   | Layout 1             | `484839dd5813`  |
| 2460   | Layout 1             | `484839dd5813`  |
| 2453   | Layout 1             | `484839dd5813`  |
| 2444   | Layout 1             | `484839dd5813`  |
| 2438   | Layout 1             | `484839dd5813`  |
| 2434   | Layout 1             | `484839dd5813`  |
| 2429   | Layout 1             | `484839dd5813`  |
| 2421   | Layout 1             | `484839dd5813`  |
| 2414   | Layout 1             | `484839dd5813`  |
| 2407   | Layout 1             | `484839dd5813`  |
| 2401   | Layout 1             | `484839dd5813`  |
| 2397   | Layout 1             | `484839dd5813`  |
| 2393   | Layout 1             | `484839dd5813`  |
| 2384   | Layout 1             | `484839dd5813`  |
| 2378   | Layout 1             | `484839dd5813`  |
| 2372   | Layout 1             | `484839dd5813`  |
| 2358   | Layout 1             | `484839dd5813`  |
| 2352   | Layout 1             | `484839dd5813`  |
| 2347   | Layout 1             | `484839dd5813`  |
| 2343   | Layout 1             | `484839dd5813`  |
| 2335   | Layout 1             | `484839dd5813`  |
| 2327   | Layout 1             | `484839dd5813`  |
| 2324   | Layout 1             | `484839dd5813`  |
| 2319   | Layout 1             | `484839dd5813`  |
| 2313   | Layout 1             | `484839dd5813`  |
| 2308   | Layout 1             | `484839dd5813`  |
| 2302   | Layout 1             | `484839dd5813`  |
| 2295   | Layout 1             | `484839dd5813`  |
| 2290   | Layout 1             | `484839dd5813`  |
| 2284   | Layout 1             | `484839dd5813`  |
| 2276   | Layout 1             | `484839dd5813`  |
| 2269   | Layout 1             | `484839dd5813`  |
| 2259   | Layout 1             | `484839dd5813`  |
| 2250   | Layout 1             | `484839dd5813`  |
| 2243   | Layout 1             | `484839dd5813`  |
| 2235   | Layout 1             | `484839dd5813`  |
| 2229   | Layout 1             | `484839dd5813`  |
| 2224   | Layout 1             | `484839dd5813`  |
| 2218   | Layout 1             | `484839dd5813`  |
| 2215   | Layout 1             | `484839dd5813`  |
| 2207   | Layout 1             | `484839dd5813`  |
| 2203   | Layout 1             | `484839dd5813`  |
| 2196   | Layout 1             | `484839dd5813`  |
| 2192   | Layout 1             | `484839dd5813`  |
| 2189   | Layout 1             | `484839dd5813`  |
| 2183   | Layout 1             | `484839dd5813`  |
| 2179   | Layout 1             | `484839dd5813`  |
| 2171   | Layout 1             | `484839dd5813`  |
| 2163   | Layout 1             | `484839dd5813`  |
| 2156   | Layout 1             | `484839dd5813`  |
| 2151   | Layout 1             | `484839dd5813`  |
| 2147   | Layout 1             | `484839dd5813`  |
| 2142   | Layout 1             | `484839dd5813`  |
| 2138   | Layout 1             | `484839dd5813`  |
| 2134   | Layout 1             | `484839dd5813`  |
| 2130   | Layout 1             | `484839dd5813`  |
| 2122   | Layout 1             | `484839dd5813`  |
| 2107   | Layout 1             | `484839dd5813`  |
| 2098   | Layout 1             | `484839dd5813`  |
| 2089   | Layout 1             | `484839dd5813`  |
| 2081   | Layout 1             | `484839dd5813`  |
| 2073   | Layout 1             | `484839dd5813`  |
| 2067   | Layout 1             | `484839dd5813`  |
| 2063   | Layout 1             | `484839dd5813`  |
| 2059   | Layout 1             | `484839dd5813`  |
| 2052   | Layout 1             | `484839dd5813`  |
| 2044   | Layout 1             | `484839dd5813`  |
| 2039   | Layout 1             | `484839dd5813`  |
| 2032   | Layout 1             | `484839dd5813`  |
| 2025   | Layout 1             | `484839dd5813`  |
| 2011   | Layout 1             | `484839dd5813`  |
| 2005   | Layout 1             | `484839dd5813`  |
| 2000   | Layout 1             | `484839dd5813`  |
| 1996   | Layout 1             | `484839dd5813`  |
| 1991   | Layout 1             | `484839dd5813`  |
| 1985   | Layout 1             | `484839dd5813`  |
| 1980   | Layout 1             | `484839dd5813`  |
| 1969   | Layout 1             | `484839dd5813`  |
| 1964   | Layout 1             | `484839dd5813`  |
| 1958   | Layout 1             | `484839dd5813`  |
| 1950   | Layout 1             | `484839dd5813`  |
| 1945   | Layout 1             | `484839dd5813`  |
| 1937   | Layout 1             | `484839dd5813`  |
| 1933   | Layout 1             | `484839dd5813`  |
| 1927   | Layout 1             | `484839dd5813`  |
| 1921   | Layout 1             | `484839dd5813`  |
| 1914   | Layout 1             | `484839dd5813`  |
| 1908   | Layout 1             | `484839dd5813`  |
| 1897   | Layout 1             | `484839dd5813`  |
| 1892   | Layout 1             | `484839dd5813`  |
| 1886   | Layout 1             | `484839dd5813`  |
| 1881   | Layout 1             | `484839dd5813`  |
| 1871   | Layout 1             | `484839dd5813`  |
| 1866   | Layout 1             | `484839dd5813`  |
| 1862   | Layout 1             | `484839dd5813`  |
| 1854   | Layout 1             | `484839dd5813`  |
| 1846   | Layout 1             | `484839dd5813`  |
| 1838   | Layout 1             | `484839dd5813`  |
| 1832   | Layout 1             | `484839dd5813`  |
| 1826   | Layout 1             | `484839dd5813`  |
| 1822   | Layout 1             | `484839dd5813`  |
| 1818   | Layout 1             | `484839dd5813`  |
| 1804   | Layout 1             | `484839dd5813`  |
| 1794   | Layout 1             | `484839dd5813`  |
| 1790   | Layout 1             | `484839dd5813`  |
| 1784   | Layout 1             | `484839dd5813`  |
| 1774   | Layout 1             | `484839dd5813`  |
| 1771   | Layout 1             | `484839dd5813`  |
| 1762   | Layout 1             | `484839dd5813`  |
| 1759   | Layout 1             | `484839dd5813`  |
| 1754   | Layout 1             | `484839dd5813`  |
| 1749   | Layout 1             | `484839dd5813`  |
| 1743   | Layout 1             | `484839dd5813`  |
| 1737   | Layout 1             | `484839dd5813`  |
| 1731   | Layout 1             | `484839dd5813`  |
| 1725   | Layout 1             | `484839dd5813`  |
| 1717   | Layout 1             | `484839dd5813`  |
| 1710   | Layout 1             | `484839dd5813`  |
| 1704   | Layout 1             | `484839dd5813`  |
| 1698   | Layout 1             | `484839dd5813`  |
| 1690   | Layout 1             | `484839dd5813`  |
| 1685   | Layout 1             | `484839dd5813`  |
| 1680   | Layout 1             | `484839dd5813`  |
| 1674   | Layout 1             | `484839dd5813`  |
| 1668   | Layout 1             | `484839dd5813`  |
| 1659   | Layout 1             | `484839dd5813`  |
| 1649   | Layout 1             | `484839dd5813`  |
| 1642   | Layout 1             | `484839dd5813`  |
| 1636   | Layout 1             | `484839dd5813`  |
| 1628   | Layout 1             | `484839dd5813`  |
| 1622   | Layout 1             | `484839dd5813`  |
| 1614   | Layout 1             | `484839dd5813`  |
| 1608   | Layout 1             | `484839dd5813`  |
| 1602   | Layout 1             | `484839dd5813`  |
| 1598   | Layout 1             | `484839dd5813`  |
| 1594   | Layout 1             | `484839dd5813`  |
| 1590   | Layout 1             | `484839dd5813`  |
| 1587   | Layout 1             | `484839dd5813`  |
| 1584   | Layout 1             | `484839dd5813`  |
| 1579   | Layout 1             | `484839dd5813`  |
| 1572   | Layout 1             | `484839dd5813`  |
| 1565   | Layout 1             | `484839dd5813`  |
| 1559   | Layout 1             | `484839dd5813`  |
| 1554   | Layout 1             | `484839dd5813`  |
| 1547   | Layout 1             | `484839dd5813`  |
| 1537   | Layout 1             | `484839dd5813`  |
| 1529   | Layout 1             | `484839dd5813`  |
| 1524   | Layout 1             | `484839dd5813`  |
| 1519   | Layout 1             | `484839dd5813`  |
| 1509   | Layout 1             | `484839dd5813`  |
| 1506   | Layout 1             | `484839dd5813`  |
| 1504   | Layout 1             | `484839dd5813`  |
| 1500   | Layout 1             | `484839dd5813`  |
| 1493   | Layout 1             | `484839dd5813`  |
| 1489   | Layout 1             | `484839dd5813`  |
| 1485   | Layout 1             | `484839dd5813`  |
| 1481   | Layout 1             | `484839dd5813`  |
| 1474   | Layout 1             | `484839dd5813`  |
| 1466   | Layout 1             | `484839dd5813`  |
| 1462   | Layout 1             | `484839dd5813`  |
| 1459   | Layout 1             | `484839dd5813`  |
| 1453   | Layout 1             | `484839dd5813`  |
| 1450   | Layout 1             | `484839dd5813`  |
| 1445   | Layout 1             | `484839dd5813`  |
| 1439   | Layout 1             | `484839dd5813`  |
| 1433   | Layout 1             | `484839dd5813`  |
| 1430   | Layout 1             | `484839dd5813`  |
| 1426   | Layout 1             | `484839dd5813`  |
| 1421   | Layout 1             | `484839dd5813`  |
| 1417   | Layout 1             | `484839dd5813`  |
| 1416   | Layout 1             | `484839dd5813`  |
| 1409   | Layout 1             | `484839dd5813`  |
| 1405   | Layout 1             | `484839dd5813`  |
| 1401   | Layout 1             | `484839dd5813`  |
| 1396   | Layout 1             | `484839dd5813`  |
| 1391   | Layout 1             | `484839dd5813`  |
| 1390   | Layout 1             | `484839dd5813`  |
| 1386   | Layout 1             | `484839dd5813`  |
| 1381   | Layout 1             | `484839dd5813`  |
| 1379   | Layout 1             | `484839dd5813`  |
| 1372   | Layout 1             | `484839dd5813`  |
| 1366   | Layout 1             | `484839dd5813`  |
| 1364   | Layout 1             | `484839dd5813`  |
| 1363   | Layout 1             | `484839dd5813`  |
| 1360   | Layout 1             | `484839dd5813`  |
| 1358   | Layout 1             | `484839dd5813`  |
| 1355   | Layout 1             | `484839dd5813`  |
| 1351   | Layout 1             | `484839dd5813`  |
| 1348   | Layout 1             | `484839dd5813`  |
| 1346   | Layout 1             | `484839dd5813`  |
| 1341   | Layout 1             | `484839dd5813`  |
| 1340   | Layout 1             | `484839dd5813`  |
| 1338   | Layout 1             | `484839dd5813`  |
| 1335   | Layout 1             | `484839dd5813`  |
| 1333   | Layout 1             | `484839dd5813`  |
| 1329   | Layout 1             | `484839dd5813`  |
| 1327   | Layout 1             | `484839dd5813`  |
| 1324   | Layout 1             | `484839dd5813`  |
| 1321   | Layout 1             | `484839dd5813`  |
| 1319   | Layout 1             | `484839dd5813`  |
| 1318   | Layout 1             | `484839dd5813`  |
| 1316   | Layout 1             | `484839dd5813`  |
| 1313   | Layout 1             | `484839dd5813`  |
| 1311   | Layout 1             | `484839dd5813`  |
| 1309   | Layout 1             | `484839dd5813`  |
| 1304   | Layout 1             | `484839dd5813`  |
| 1292   | Layout 1             | `484839dd5813`  |
| 1286   | Layout 1             | `484839dd5813`  |
| 1280   | Layout 1             | `484839dd5813`  |
| 1276   | Layout 1             | `484839dd5813`  |
| 1267   | Layout 1             | `484839dd5813`  |
| 1261   | Layout 1             | `484839dd5813`  |
| 1256   | Layout 1             | `484839dd5813`  |
| 1250   | Layout 1             | `484839dd5813`  |
| 1246   | Layout 1             | `484839dd5813`  |
| 1239   | Layout 1             | `484839dd5813`  |
| 1230   | Layout 1             | `484839dd5813`  |
| 1226   | Layout 1             | `484839dd5813`  |
| 1220   | Layout 1             | `484839dd5813`  |
| 1217   | Layout 1             | `484839dd5813`  |
| 1211   | Layout 1             | `484839dd5813`  |
| 1210   | Layout 1             | `484839dd5813`  |
| 1208   | Layout 1             | `484839dd5813`  |
| 1203   | Layout 1             | `484839dd5813`  |
| 1197   | Layout 1             | `484839dd5813`  |
| 1194   | Layout 1             | `484839dd5813`  |
| 1192   | Layout 1             | `484839dd5813`  |
| 1187   | Layout 1             | `484839dd5813`  |
| 1183   | Layout 1             | `484839dd5813`  |
| 1177   | Layout 1             | `484839dd5813`  |
| 1173   | Layout 1             | `484839dd5813`  |
| 1167   | Layout 1             | `484839dd5813`  |
| 1164   | Layout 1             | `484839dd5813`  |
| 1156   | Layout 1             | `484839dd5813`  |
| 1149   | Layout 1             | `484839dd5813`  |
| 1144   | Layout 1             | `484839dd5813`  |
| 1137   | Layout 1             | `484839dd5813`  |
| 1132   | Layout 1             | `484839dd5813`  |
| 1127   | Layout 1             | `484839dd5813`  |
| 1122   | Layout 1             | `484839dd5813`  |
| 1118   | Layout 1             | `484839dd5813`  |
| 1114   | Layout 1             | `484839dd5813`  |
| 1109   | Layout 1             | `484839dd5813`  |
| 1102   | Layout 1             | `484839dd5813`  |
| 1096   | Layout 1             | `484839dd5813`  |
| 1088   | Layout 1             | `484839dd5813`  |
| 1081   | Layout 1             | `484839dd5813`  |
| 1076   | Layout 1             | `484839dd5813`  |
| 1069   | Layout 1             | `484839dd5813`  |
| 1064   | Layout 1             | `484839dd5813`  |
| 1058   | Layout 1             | `484839dd5813`  |
| 1051   | Layout 1             | `484839dd5813`  |
| 1044   | Layout 1             | `484839dd5813`  |
| 1036   | Layout 1             | `484839dd5813`  |
| 1026   | Layout 1             | `484839dd5813`  |
| 1016   | Layout 1             | `484839dd5813`  |
| 1009   | Layout 1             | `484839dd5813`  |
| 1005   | Layout 1             | `484839dd5813`  |
| 1000   | Layout 1             | `484839dd5813`  |
| 998    | Layout 1             | `484839dd5813`  |
| 990    | Layout 1             | `484839dd5813`  |
| 979    | Layout 1             | `484839dd5813`  |
| 972    | Layout 1             | `484839dd5813`  |
| 963    | Layout 1             | `484839dd5813`  |
| 955    | Layout 1             | `484839dd5813`  |
| 946    | Layout 1             | `484839dd5813`  |
| 938    | Layout 1             | `484839dd5813`  |
| 927    | Layout 1             | `484839dd5813`  |
| 911    | Layout 1             | `484839dd5813`  |
| 904    | Layout 1             | `484839dd5813`  |
| 899    | Layout 1             | `484839dd5813`  |
| 894    | Layout 1             | `484839dd5813`  |
| 885    | Layout 1             | `484839dd5813`  |
| 879    | Layout 1             | `484839dd5813`  |
| 872    | Layout 1             | `484839dd5813`  |
| 864    | Layout 1             | `484839dd5813`  |
| 855    | Layout 1             | `484839dd5813`  |
| 853    | Layout 1             | `484839dd5813`  |
| 845    | Layout 1             | `484839dd5813`  |
| 837    | Layout 1             | `484839dd5813`  |
| 829    | Layout 1             | `484839dd5813`  |
| 822    | Layout 1             | `484839dd5813`  |
| 814    | Layout 1             | `484839dd5813`  |
| 805    | Layout 1             | `484839dd5813`  |
| 794    | No documented layout | `484839dd5813`  |
| 787    | No documented layout | `484839dd5813`  |
| 780    | No documented layout | `484839dd5813`  |
| 771    | No documented layout | `484839dd5813`  |
| 760    | No documented layout | `484839dd5813`  |
| 748    | No documented layout | `484839dd5813`  |
| 741    | No documented layout | `484839dd5813`  |
| 736    | No documented layout | `484839dd5813`  |
| 731    | No documented layout | `484839dd5813`  |
| 723    | No documented layout | `484839dd5813`  |
| 711    | No documented layout | `484839dd5813`  |
| 707    | No documented layout | `484839dd5813`  |
| 697    | No documented layout | `484839dd5813`  |
| 689    | No documented layout | `484839dd5813`  |
| 683    | No documented layout | `484839dd5813`  |
| 678    | No documented layout | `484839dd5813`  |
| 670    | No documented layout | `484839dd5813`  |
| 661    | No documented layout | `484839dd5813`  |
| 656    | No documented layout | `484839dd5813`  |
| 652    | No documented layout | `484839dd5813`  |
| 643    | No documented layout | `484839dd5813`  |
| 637    | No documented layout | `484839dd5813`  |
| 630    | No documented layout | `484839dd5813`  |
| 627    | No documented layout | `484839dd5813`  |
| 621    | No documented layout | `484839dd5813`  |
| 617    | No documented layout | `484839dd5813`  |
| 615    | No documented layout | `484839dd5813`  |
| 606    | No documented layout | `484839dd5813`  |
| 599    | No documented layout | `484839dd5813`  |
| 592    | No documented layout | `484839dd5813`  |
| 586    | No documented layout | `484839dd5813`  |
| 577    | No documented layout | `484839dd5813`  |
| 569    | No documented layout | `484839dd5813`  |
| 561    | No documented layout | `484839dd5813`  |
| 554    | No documented layout | `484839dd5813`  |
| 542    | No documented layout | `484839dd5813`  |
| 532    | No documented layout | `484839dd5813`  |
| 531    | No documented layout | `484839dd5813`  |
| 526    | No documented layout | `484839dd5813`  |
| 521    | No documented layout | `484839dd5813`  |
| 517    | No documented layout | `484839dd5813`  |
| 510    | No documented layout | `484839dd5813`  |
| 508    | No documented layout | `484839dd5813`  |
| 504    | No documented layout | `484839dd5813`  |
| 497    | No documented layout | `484839dd5813`  |
| 491    | No documented layout | `484839dd5813`  |
| 485    | No documented layout | `484839dd5813`  |
| 478    | No documented layout | `484839dd5813`  |
| 472    | No documented layout | `484839dd5813`  |
| 466    | No documented layout | `484839dd5813`  |
| 457    | No documented layout | `484839dd5813`  |
| 452    | No documented layout | `484839dd5813`  |
| 449    | No documented layout | `484839dd5813`  |
| 435    | No documented layout | `484839dd5813`  |

<!-- versions:end -->

## Companion Files

| File                      | Required | Role                                                      |
| ------------------------- | -------- | --------------------------------------------------------- |
| `itemsubgroup.dbss`       | Required | The items of each subgroup                                |
| `itemsubgroupoffset.dbss` | Required | Index into `itemsubgroup.dbss`                            |
| `languagedata_en.loc`     | Optional | Item names, LOC type 0 at `str_id1=item_id`               |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type          | Field              | Notes                                                        |
| ------------------- | ------------- | ------------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]       | magic              | ASCII `PABR`                                                 |
| `+0x04`             | u32           | count              | Number of groups; `16,501` on client 3464                    |
| `+0x08`             | Group[count]  | groups             | Variable-size groups, back to back; see Group                |
| `groups+0x00`       | String Table  | string_table       | See String Table                                             |
| `string_table+0x00` | u32           | string_table_start | Offset of `string_count`, where the groups end               |
| `string_table+0x04` | u32           | zero               | Always `0`                                                   |

The string table has the shape `exploration.bss` and `npcsimply.bss` use (`_common/pabr_strings.py`). Every string here is wide (UTF-16LE). Walking `count` groups ends exactly at `string_table_start`, and the string table ends exactly at the trailer.

### Group (variable: 29 bytes + entries)

| Offset  | Type               | Field              | Notes                                                                      |
| ------- | ------------------ | ------------------ | -------------------------------------------------------------------------- |
| `+0x00` | u32                | group_id           | Unique; not in key order; `1,309` to `65,535` on client 3482, four groups above that on client 3537 (see Notes) |
| `+0x04` | u8                 | do_select_only_one | `1` when the group hands out one of its subgroups; `0` on 11,926 groups, `1` on 4,575 (client 3464) |
| `+0x05` | bytes[8]           | unknown_05         | Always zero; the 2016 `_pickCount` (i64) slot, see Field Names             |
| `+0x0D` | i32                | refresh_start_hour | `-1`, or `0` on group 50452 only (client 3464)                             |
| `+0x11` | bytes[8]           | unknown_11         | Always zero; the 2016 `_refreshInterval` (u64) slot, see Field Names       |
| `+0x19` | u32                | entry_count        | `1` to `4`; never `0` on client 3464                                       |
| `+0x1D` | Entry[entry_count] | entries            | See Entry                                                                  |

### Entry (12 bytes)

| Offset  | Type | Field         | Notes                                                               |
| ------- | ---- | ------------- | ------------------------------------------------------------------- |
| `+0x00` | u32  | unknown_00    | Always `0`; the 2016 `_selectRate` slot, see Field Names            |
| `+0x04` | u32  | condition_ref | Index into the string table; string `0` is empty (no condition)     |
| `+0x08` | u32  | subgroup_key  | `itemsubgroup.dbss` subgroup key; every key is in its offset index  |

On client 3464 the 16,501 groups hold 18,906 entries: 15,608 groups have one entry, 121 two, 32 three and 740 four. 15,072 of the one-entry groups list the subgroup with their own key (group 50503 lists subgroup 50503).

The conditions use the script calls of `characterfunction.dbss` conditions (`getIntimacy`, `getLevel`, `clearQuest`, `checkexplore`, `isContentsGroupOpen`), joined with `;` and alternatives split by `<or>`. On client 3464, 16,422 entries have no condition, 2,140 have the text `0`, and 118 have `checkexplore(103, 1)`, node 103 being Bahar Investment Bank.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                   |
| ------- | ------------------ | ------------ | --------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `197` on client 3464 |
| `+0x04` | pstr[string_count] | strings      | Every string here is wide (UTF-16LE)    |

## Layout 2

`subgroup_key` is a u16, so an entry is 10 bytes. Only the Entry differs
from Layout 3.

### Entry (10 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u32  | unknown_00    |       |
| `+0x04` | u32  | condition_ref |       |
| `+0x08` | u16  | subgroup_key  |       |

## Layout 1

Client 1784 groups have 7 bytes between `group_id` and `refresh_start_hour`,
where client 3473 has `do_select_only_one` and the 8-byte `unknown_05`. All 7
are zero in every group of client 1784, so which two bytes the newer layout
added is open. Only the Group differs from Layout 2.

### Group (variable: 27 bytes + entries)

| Offset  | Type               | Field              | Notes                                                     |
| ------- | ------------------ | ------------------ | --------------------------------------------------------- |
| `+0x00` | u32                | group_id           |                                                           |
| `+0x04` | bytes[7]           | unknown_04         | Zero in all 14,305 groups (client 1784)                   |
| `+0x0B` | i32                | refresh_start_hour |                                                           |
| `+0x0F` | bytes[8]           | unknown_11         | Always zero                                               |
| `+0x17` | u32                | entry_count        |                                                           |
| `+0x1B` | Entry[entry_count] | entries            |                                                           |

## Notes

- `characterfunction.dbss` stores five group IDs per NPC: `shop_buy_group`, `shop_sell_group`, `guild_shop_buy_group`, `guild_shop_sell_group` and `trade_group`. All 884, 743, 63, 61 and 125 non-zero values on client 3464 are group IDs here; that doc names the fields.
- The trade groups are the 62 IDs from 54002 to 54146 (client 3464). Each has one entry: subgroup 54001 (item 55151, the only subgroup besides 55000 that sets the trade price fields in `itemsubgroup.dbss`) under `checkexplore(103, 1)`. Subgroup 55000 (the trade crates) is in no group.
- A group can list one subgroup more than once: group 57996 lists 57771, then 57357 three times with the condition `0`.
- Worker production reaches groups through item exchanges: in the 2016 client a `plantexchangegroup.bss` row lists item exchange keys, and each `gc::ItemExchangeSourceStaticStatus` points at two groups here, `_productItemDropKey` (the product) and `_npcWorkerDropKeyForLuck` (the luck drop). `plantexchangegroup.bss` keeps the exchange key where earlier docs read a subgroup key; see [its Field Names](plantexchangegroup_bss.md#field-names). Group IDs 44059 and 44060 (Tungrad Ruins excavation) point at subgroups 42339 and 42340 (Trace of Nature with a Rough Translucent or Rough Blue Crystal), which is why those two zones resolve here and not in `itemsubgroup.dbss`.
- Client 3537 adds four groups with keys above 65,535: 1300001, 10000000, 100000000 and 4100000000. Each lists the subgroup with its own key, which `itemsubgroup.dbss` gains in the same patch: 1300001 holds Blessing of Agris Scroll (890109), the other three the same seven items (Gold Bar of the Glorious Battlefield 10,000G, Blazing Loot Box, Item Collection Increase Scroll, Chilling Fragment, Trace of Thunderbolt, Medal of Glory, Caphras Stone). Those subgroup keys need the u32 `subgroup_key` of Layout 3.
- On client 3464, 4 of the 893 groups with more than one entry set `do_select_only_one`; the other 4,571 are one-entry groups.

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::ItemMainGroupStaticStatus` holds `_key`, the entry list, `_doSelectOnlyOne` (bool), `_pickCount` (i64), `_refreshStartHour` (i32) and `_refreshInterval` (u64); each entry (`value_type`) holds `_selectRate` (i32), `_conditionString`, a parsed condition list and `_itemSubGroupKey` (u16). The file stores the scalars in that order between `group_id` and `entry_count`, with the list moved to the end, and the entry stores `_selectRate`, the condition string index and `_itemSubGroupKey` in that order. The server-side `ItemMainGroup_Table` of a private server on client 519 shares 6,168 group IDs with client 3464:

| Field              | `ItemMainGroup_Table` column | Matching groups                                    |
| ------------------ | ---------------------------- | -------------------------------------------------- |
| do_select_only_one | `DoSelectOnlyOne`            | 5,703 of 6,168; see below                          |
| refresh_start_hour | `RefreshStartHour`           | `-1` on both sides for every shared group but 50452, the one group set on both (server `12`, client `0`) |
| subgroup_key       | `ItemSubGroupKey0` to `3`    | 6,296 of 7,802 entries                             |

The 465 `do_select_only_one` mismatches sit in key bands: 357 groups the server has at `0` and the client at `1` (1347 to 64037), and 108 the other way, all from 46001 up (46001 to 46015 and on, 65021, 65213 to 65219). 455 of them list the same subgroups on both sides; I read them as flags changed by patches since the server data.

`unknown_05`, `unknown_11` and the entry `unknown_00` sit where the 2016 struct has `_pickCount`, `_refreshInterval` and `_selectRate`, but they keep their offsets: the client stores `0` on every group and entry, while the server sets `SelectRate0` to `1,000,000` on 10,745 of its 11,098 groups and `RefreshInterval` to `-1` on 9,274. The selection weights of a `do_select_only_one` group are not in the client file.

## Open Questions

### Condition `0`

2,140 entries carry the condition text `0` (client 3464), often on the second to fourth entry of a group that repeats one subgroup. It may be a script that never passes, which would turn the entry off, but no client code that evaluates these conditions has been found.

### `refresh_start_hour` on Group 50452

`refresh_start_hour` is `-1` on every group but 50452, a furniture list (Four-legged Dining Table and five more) where it is `0`. The server sets `RefreshStartHour` and `RefreshInterval` to `12` on the same group, so it is a list that refreshes on a timer, but the client keeps no interval (`unknown_11` is zero). What the client does with the start hour alone is open.
