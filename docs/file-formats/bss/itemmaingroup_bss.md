# `itemmaingroup.bss` Format

## Purpose

Item main groups: each group lists one or more [`itemsubgroup.dbss`](../dbss/itemsubgroup_dbss.md) subgroups, each with an optional condition script. [`characterfunction.dbss`](../dbss/characterfunction_dbss.md) points its shop, sell, guild shop and trade fields here, so a group is the item list an NPC window shows. The plain PABR file holds the groups, then a string table of the condition scripts.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes   | Records                    | Row bytes |
| ------ | -------------- | ------------------- | ------- | -------------------------- | --------- |
| 3      | 3537 and later | `itemmaingroup.bss` | 733,297 | 16,914 Group, 19,319 Entry | 12        |
| 2      | 2726 to 3483   | `itemmaingroup.bss` | 684,909 | 19,069 Entry, 16,664 Group | 10        |
| 1      | 805 to 2717    | `itemmaingroup.bss` | 537,650 | 15,679 Entry, 13,671 Group | 10        |

| Layout | File                | Known              | Unknown    |
| ------ | ------------------- | ------------------ | ---------- |
| 3      | `itemmaingroup.bss` | 733,297 B (100.0%) | 0 B (0.0%) |
| 2      | `itemmaingroup.bss` | 684,909 B (100.0%) | 0 B (0.0%) |
| 1      | `itemmaingroup.bss` | 537,650 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `df790902b738`  |
| 3561   | Layout 3             | `df790902b738`  |
| 3537   | Layout 3             | `df790902b738`  |
| 3483   | Layout 2             | `df790902b738`  |
| 3482   | Layout 2             | `df790902b738`  |
| 3474   | Layout 2             | `df790902b738`  |
| 3473   | Layout 2             | `df790902b738`  |
| 3464   | Layout 2             | `df790902b738`  |
| 3458   | Layout 2             | `df790902b738`  |
| 3454   | Layout 2             | `df790902b738`  |
| 3444   | Layout 2             | `df790902b738`  |
| 3435   | Layout 2             | `df790902b738`  |
| 3426   | Layout 2             | `df790902b738`  |
| 3418   | Layout 2             | `df790902b738`  |
| 3412   | Layout 2             | `df790902b738`  |
| 3402   | Layout 2             | `df790902b738`  |
| 3396   | Layout 2             | `df790902b738`  |
| 3387   | Layout 2             | `df790902b738`  |
| 3381   | Layout 2             | `df790902b738`  |
| 3373   | Layout 2             | `df790902b738`  |
| 3364   | Layout 2             | `df790902b738`  |
| 3356   | Layout 2             | `df790902b738`  |
| 3349   | Layout 2             | `df790902b738`  |
| 3342   | Layout 2             | `df790902b738`  |
| 3335   | Layout 2             | `df790902b738`  |
| 3326   | Layout 2             | `df790902b738`  |
| 3321   | Layout 2             | `df790902b738`  |
| 3314   | Layout 2             | `df790902b738`  |
| 3303   | Layout 2             | `df790902b738`  |
| 3302   | Layout 2             | `df790902b738`  |
| 3293   | Layout 2             | `df790902b738`  |
| 3283   | Layout 2             | `df790902b738`  |
| 3275   | Layout 2             | `df790902b738`  |
| 3267   | Layout 2             | `df790902b738`  |
| 3258   | Layout 2             | `df790902b738`  |
| 3251   | Layout 2             | `df790902b738`  |
| 3242   | Layout 2             | `df790902b738`  |
| 3235   | Layout 2             | `df790902b738`  |
| 3229   | Layout 2             | `df790902b738`  |
| 3212   | Layout 2             | `df790902b738`  |
| 3203   | Layout 2             | `df790902b738`  |
| 3193   | Layout 2             | `df790902b738`  |
| 3186   | Layout 2             | `df790902b738`  |
| 3177   | Layout 2             | `df790902b738`  |
| 3169   | Layout 2             | `df790902b738`  |
| 3158   | Layout 2             | `df790902b738`  |
| 3151   | Layout 2             | `df790902b738`  |
| 3144   | Layout 2             | `df790902b738`  |
| 3133   | Layout 2             | `df790902b738`  |
| 3125   | Layout 2             | `df790902b738`  |
| 3118   | Layout 2             | `df790902b738`  |
| 3111   | Layout 2             | `df790902b738`  |
| 3103   | Layout 2             | `df790902b738`  |
| 3095   | Layout 2             | `df790902b738`  |
| 3086   | Layout 2             | `df790902b738`  |
| 3072   | Layout 2             | `df790902b738`  |
| 3062   | Layout 2             | `df790902b738`  |
| 3052   | Layout 2             | `df790902b738`  |
| 3045   | Layout 2             | `df790902b738`  |
| 3037   | Layout 2             | `df790902b738`  |
| 3030   | Layout 2             | `df790902b738`  |
| 3021   | Layout 2             | `df790902b738`  |
| 3012   | Layout 2             | `df790902b738`  |
| 3002   | Layout 2             | `df790902b738`  |
| 2995   | Layout 2             | `df790902b738`  |
| 2987   | Layout 2             | `df790902b738`  |
| 2978   | Layout 2             | `df790902b738`  |
| 2970   | Layout 2             | `df790902b738`  |
| 2959   | Layout 2             | `df790902b738`  |
| 2951   | Layout 2             | `df790902b738`  |
| 2942   | Layout 2             | `df790902b738`  |
| 2935   | Layout 2             | `df790902b738`  |
| 2932   | Layout 2             | `df790902b738`  |
| 2923   | Layout 2             | `df790902b738`  |
| 2919   | Layout 2             | `df790902b738`  |
| 2907   | Layout 2             | `df790902b738`  |
| 2900   | Layout 2             | `df790902b738`  |
| 2891   | Layout 2             | `df790902b738`  |
| 2882   | Layout 2             | `df790902b738`  |
| 2872   | Layout 2             | `df790902b738`  |
| 2863   | Layout 2             | `df790902b738`  |
| 2855   | Layout 2             | `df790902b738`  |
| 2849   | Layout 2             | `df790902b738`  |
| 2844   | Layout 2             | `df790902b738`  |
| 2834   | Layout 2             | `df790902b738`  |
| 2825   | Layout 2             | `df790902b738`  |
| 2819   | Layout 2             | `df790902b738`  |
| 2811   | Layout 2             | `df790902b738`  |
| 2803   | Layout 2             | `df790902b738`  |
| 2794   | Layout 2             | `df790902b738`  |
| 2783   | Layout 2             | `df790902b738`  |
| 2774   | Layout 2             | `df790902b738`  |
| 2765   | Layout 2             | `df790902b738`  |
| 2756   | Layout 2             | `df790902b738`  |
| 2750   | Layout 2             | `df790902b738`  |
| 2743   | Layout 2             | `df790902b738`  |
| 2736   | Layout 2             | `df790902b738`  |
| 2726   | Layout 2             | `df790902b738`  |
| 2717   | Layout 1             | `df790902b738`  |
| 2709   | Layout 1             | `df790902b738`  |
| 2703   | Layout 1             | `df790902b738`  |
| 2695   | Layout 1             | `df790902b738`  |
| 2684   | Layout 1             | `df790902b738`  |
| 2672   | Layout 1             | `df790902b738`  |
| 2665   | Layout 1             | `df790902b738`  |
| 2657   | Layout 1             | `df790902b738`  |
| 2649   | Layout 1             | `df790902b738`  |
| 2644   | Layout 1             | `df790902b738`  |
| 2637   | Layout 1             | `df790902b738`  |
| 2629   | Layout 1             | `df790902b738`  |
| 2619   | Layout 1             | `df790902b738`  |
| 2612   | Layout 1             | `df790902b738`  |
| 2606   | Layout 1             | `df790902b738`  |
| 2602   | Layout 1             | `df790902b738`  |
| 2601   | Layout 1             | `df790902b738`  |
| 2592   | Layout 1             | `df790902b738`  |
| 2583   | Layout 1             | `df790902b738`  |
| 2575   | Layout 1             | `df790902b738`  |
| 2567   | Layout 1             | `df790902b738`  |
| 2560   | Layout 1             | `df790902b738`  |
| 2553   | Layout 1             | `df790902b738`  |
| 2545   | Layout 1             | `df790902b738`  |
| 2538   | Layout 1             | `df790902b738`  |
| 2529   | Layout 1             | `df790902b738`  |
| 2519   | Layout 1             | `df790902b738`  |
| 2513   | Layout 1             | `df790902b738`  |
| 2510   | Layout 1             | `df790902b738`  |
| 2507   | Layout 1             | `df790902b738`  |
| 2503   | Layout 1             | `df790902b738`  |
| 2498   | Layout 1             | `df790902b738`  |
| 2492   | Layout 1             | `df790902b738`  |
| 2487   | Layout 1             | `df790902b738`  |
| 2480   | Layout 1             | `df790902b738`  |
| 2474   | Layout 1             | `df790902b738`  |
| 2468   | Layout 1             | `df790902b738`  |
| 2460   | Layout 1             | `df790902b738`  |
| 2453   | Layout 1             | `df790902b738`  |
| 2444   | Layout 1             | `df790902b738`  |
| 2438   | Layout 1             | `df790902b738`  |
| 2434   | Layout 1             | `df790902b738`  |
| 2429   | Layout 1             | `df790902b738`  |
| 2421   | Layout 1             | `df790902b738`  |
| 2414   | Layout 1             | `df790902b738`  |
| 2407   | Layout 1             | `df790902b738`  |
| 2401   | Layout 1             | `df790902b738`  |
| 2397   | Layout 1             | `df790902b738`  |
| 2393   | Layout 1             | `df790902b738`  |
| 2384   | Layout 1             | `df790902b738`  |
| 2378   | Layout 1             | `df790902b738`  |
| 2372   | Layout 1             | `df790902b738`  |
| 2358   | Layout 1             | `df790902b738`  |
| 2352   | Layout 1             | `df790902b738`  |
| 2347   | Layout 1             | `df790902b738`  |
| 2343   | Layout 1             | `df790902b738`  |
| 2335   | Layout 1             | `df790902b738`  |
| 2327   | Layout 1             | `df790902b738`  |
| 2324   | Layout 1             | `df790902b738`  |
| 2319   | Layout 1             | `df790902b738`  |
| 2313   | Layout 1             | `df790902b738`  |
| 2308   | Layout 1             | `df790902b738`  |
| 2302   | Layout 1             | `df790902b738`  |
| 2295   | Layout 1             | `df790902b738`  |
| 2290   | Layout 1             | `df790902b738`  |
| 2284   | Layout 1             | `df790902b738`  |
| 2276   | Layout 1             | `df790902b738`  |
| 2269   | Layout 1             | `df790902b738`  |
| 2259   | Layout 1             | `df790902b738`  |
| 2250   | Layout 1             | `df790902b738`  |
| 2243   | Layout 1             | `df790902b738`  |
| 2235   | Layout 1             | `df790902b738`  |
| 2229   | Layout 1             | `df790902b738`  |
| 2224   | Layout 1             | `df790902b738`  |
| 2218   | Layout 1             | `df790902b738`  |
| 2215   | Layout 1             | `df790902b738`  |
| 2207   | Layout 1             | `df790902b738`  |
| 2203   | Layout 1             | `df790902b738`  |
| 2196   | Layout 1             | `df790902b738`  |
| 2192   | Layout 1             | `df790902b738`  |
| 2189   | Layout 1             | `df790902b738`  |
| 2183   | Layout 1             | `df790902b738`  |
| 2179   | Layout 1             | `df790902b738`  |
| 2171   | Layout 1             | `df790902b738`  |
| 2163   | Layout 1             | `df790902b738`  |
| 2156   | Layout 1             | `df790902b738`  |
| 2151   | Layout 1             | `df790902b738`  |
| 2147   | Layout 1             | `df790902b738`  |
| 2142   | Layout 1             | `df790902b738`  |
| 2138   | Layout 1             | `df790902b738`  |
| 2134   | Layout 1             | `df790902b738`  |
| 2130   | Layout 1             | `df790902b738`  |
| 2122   | Layout 1             | `df790902b738`  |
| 2107   | Layout 1             | `df790902b738`  |
| 2098   | Layout 1             | `df790902b738`  |
| 2089   | Layout 1             | `df790902b738`  |
| 2081   | Layout 1             | `df790902b738`  |
| 2073   | Layout 1             | `df790902b738`  |
| 2067   | Layout 1             | `df790902b738`  |
| 2063   | Layout 1             | `df790902b738`  |
| 2059   | Layout 1             | `df790902b738`  |
| 2052   | Layout 1             | `df790902b738`  |
| 2044   | Layout 1             | `df790902b738`  |
| 2039   | Layout 1             | `df790902b738`  |
| 2032   | Layout 1             | `df790902b738`  |
| 2025   | Layout 1             | `df790902b738`  |
| 2011   | Layout 1             | `df790902b738`  |
| 2005   | Layout 1             | `df790902b738`  |
| 2000   | Layout 1             | `df790902b738`  |
| 1996   | Layout 1             | `df790902b738`  |
| 1991   | Layout 1             | `df790902b738`  |
| 1985   | Layout 1             | `df790902b738`  |
| 1980   | Layout 1             | `df790902b738`  |
| 1969   | Layout 1             | `df790902b738`  |
| 1964   | Layout 1             | `df790902b738`  |
| 1958   | Layout 1             | `df790902b738`  |
| 1950   | Layout 1             | `df790902b738`  |
| 1945   | Layout 1             | `df790902b738`  |
| 1937   | Layout 1             | `df790902b738`  |
| 1933   | Layout 1             | `df790902b738`  |
| 1927   | Layout 1             | `df790902b738`  |
| 1921   | Layout 1             | `df790902b738`  |
| 1914   | Layout 1             | `df790902b738`  |
| 1908   | Layout 1             | `df790902b738`  |
| 1897   | Layout 1             | `df790902b738`  |
| 1892   | Layout 1             | `df790902b738`  |
| 1886   | Layout 1             | `df790902b738`  |
| 1881   | Layout 1             | `df790902b738`  |
| 1871   | Layout 1             | `df790902b738`  |
| 1866   | Layout 1             | `df790902b738`  |
| 1862   | Layout 1             | `df790902b738`  |
| 1854   | Layout 1             | `df790902b738`  |
| 1846   | Layout 1             | `df790902b738`  |
| 1838   | Layout 1             | `df790902b738`  |
| 1832   | Layout 1             | `df790902b738`  |
| 1826   | Layout 1             | `df790902b738`  |
| 1822   | Layout 1             | `df790902b738`  |
| 1818   | Layout 1             | `df790902b738`  |
| 1804   | Layout 1             | `df790902b738`  |
| 1794   | Layout 1             | `df790902b738`  |
| 1790   | Layout 1             | `df790902b738`  |
| 1784   | Layout 1             | `df790902b738`  |
| 1774   | Layout 1             | `df790902b738`  |
| 1771   | Layout 1             | `df790902b738`  |
| 1762   | Layout 1             | `df790902b738`  |
| 1759   | Layout 1             | `df790902b738`  |
| 1754   | Layout 1             | `df790902b738`  |
| 1749   | Layout 1             | `df790902b738`  |
| 1743   | Layout 1             | `df790902b738`  |
| 1737   | Layout 1             | `df790902b738`  |
| 1731   | Layout 1             | `df790902b738`  |
| 1725   | Layout 1             | `df790902b738`  |
| 1717   | Layout 1             | `df790902b738`  |
| 1710   | Layout 1             | `df790902b738`  |
| 1704   | Layout 1             | `df790902b738`  |
| 1698   | Layout 1             | `df790902b738`  |
| 1690   | Layout 1             | `df790902b738`  |
| 1685   | Layout 1             | `df790902b738`  |
| 1680   | Layout 1             | `df790902b738`  |
| 1674   | Layout 1             | `df790902b738`  |
| 1668   | Layout 1             | `df790902b738`  |
| 1659   | Layout 1             | `df790902b738`  |
| 1649   | Layout 1             | `df790902b738`  |
| 1642   | Layout 1             | `df790902b738`  |
| 1636   | Layout 1             | `df790902b738`  |
| 1628   | Layout 1             | `df790902b738`  |
| 1622   | Layout 1             | `df790902b738`  |
| 1614   | Layout 1             | `df790902b738`  |
| 1608   | Layout 1             | `df790902b738`  |
| 1602   | Layout 1             | `df790902b738`  |
| 1598   | Layout 1             | `df790902b738`  |
| 1594   | Layout 1             | `df790902b738`  |
| 1590   | Layout 1             | `df790902b738`  |
| 1587   | Layout 1             | `df790902b738`  |
| 1584   | Layout 1             | `df790902b738`  |
| 1579   | Layout 1             | `df790902b738`  |
| 1572   | Layout 1             | `df790902b738`  |
| 1565   | Layout 1             | `df790902b738`  |
| 1559   | Layout 1             | `df790902b738`  |
| 1554   | Layout 1             | `df790902b738`  |
| 1547   | Layout 1             | `df790902b738`  |
| 1537   | Layout 1             | `df790902b738`  |
| 1529   | Layout 1             | `df790902b738`  |
| 1524   | Layout 1             | `df790902b738`  |
| 1519   | Layout 1             | `df790902b738`  |
| 1509   | Layout 1             | `df790902b738`  |
| 1506   | Layout 1             | `df790902b738`  |
| 1504   | Layout 1             | `df790902b738`  |
| 1500   | Layout 1             | `df790902b738`  |
| 1493   | Layout 1             | `df790902b738`  |
| 1489   | Layout 1             | `df790902b738`  |
| 1485   | Layout 1             | `df790902b738`  |
| 1481   | Layout 1             | `df790902b738`  |
| 1474   | Layout 1             | `df790902b738`  |
| 1466   | Layout 1             | `df790902b738`  |
| 1462   | Layout 1             | `df790902b738`  |
| 1459   | Layout 1             | `df790902b738`  |
| 1453   | Layout 1             | `df790902b738`  |
| 1450   | Layout 1             | `df790902b738`  |
| 1445   | Layout 1             | `df790902b738`  |
| 1439   | Layout 1             | `df790902b738`  |
| 1433   | Layout 1             | `df790902b738`  |
| 1430   | Layout 1             | `df790902b738`  |
| 1426   | Layout 1             | `df790902b738`  |
| 1421   | Layout 1             | `df790902b738`  |
| 1417   | Layout 1             | `df790902b738`  |
| 1416   | Layout 1             | `df790902b738`  |
| 1409   | Layout 1             | `df790902b738`  |
| 1405   | Layout 1             | `df790902b738`  |
| 1401   | Layout 1             | `df790902b738`  |
| 1396   | Layout 1             | `df790902b738`  |
| 1391   | Layout 1             | `df790902b738`  |
| 1390   | Layout 1             | `df790902b738`  |
| 1386   | Layout 1             | `df790902b738`  |
| 1381   | Layout 1             | `df790902b738`  |
| 1379   | Layout 1             | `df790902b738`  |
| 1372   | Layout 1             | `df790902b738`  |
| 1366   | Layout 1             | `df790902b738`  |
| 1364   | Layout 1             | `df790902b738`  |
| 1363   | Layout 1             | `df790902b738`  |
| 1360   | Layout 1             | `df790902b738`  |
| 1358   | Layout 1             | `df790902b738`  |
| 1355   | Layout 1             | `df790902b738`  |
| 1351   | Layout 1             | `df790902b738`  |
| 1348   | Layout 1             | `df790902b738`  |
| 1346   | Layout 1             | `df790902b738`  |
| 1341   | Layout 1             | `df790902b738`  |
| 1340   | Layout 1             | `df790902b738`  |
| 1338   | Layout 1             | `df790902b738`  |
| 1335   | Layout 1             | `df790902b738`  |
| 1333   | Layout 1             | `df790902b738`  |
| 1329   | Layout 1             | `df790902b738`  |
| 1327   | Layout 1             | `df790902b738`  |
| 1324   | Layout 1             | `df790902b738`  |
| 1321   | Layout 1             | `df790902b738`  |
| 1319   | Layout 1             | `df790902b738`  |
| 1318   | Layout 1             | `df790902b738`  |
| 1316   | Layout 1             | `df790902b738`  |
| 1313   | Layout 1             | `df790902b738`  |
| 1311   | Layout 1             | `df790902b738`  |
| 1309   | Layout 1             | `df790902b738`  |
| 1304   | Layout 1             | `df790902b738`  |
| 1292   | Layout 1             | `df790902b738`  |
| 1286   | Layout 1             | `df790902b738`  |
| 1280   | Layout 1             | `df790902b738`  |
| 1276   | Layout 1             | `df790902b738`  |
| 1267   | Layout 1             | `df790902b738`  |
| 1261   | Layout 1             | `df790902b738`  |
| 1256   | Layout 1             | `df790902b738`  |
| 1250   | Layout 1             | `df790902b738`  |
| 1246   | Layout 1             | `df790902b738`  |
| 1239   | Layout 1             | `df790902b738`  |
| 1230   | Layout 1             | `df790902b738`  |
| 1226   | Layout 1             | `df790902b738`  |
| 1220   | Layout 1             | `df790902b738`  |
| 1217   | Layout 1             | `df790902b738`  |
| 1211   | Layout 1             | `df790902b738`  |
| 1210   | Layout 1             | `df790902b738`  |
| 1208   | Layout 1             | `df790902b738`  |
| 1203   | Layout 1             | `df790902b738`  |
| 1197   | Layout 1             | `df790902b738`  |
| 1194   | Layout 1             | `df790902b738`  |
| 1192   | Layout 1             | `df790902b738`  |
| 1187   | Layout 1             | `df790902b738`  |
| 1183   | Layout 1             | `df790902b738`  |
| 1177   | Layout 1             | `df790902b738`  |
| 1173   | Layout 1             | `df790902b738`  |
| 1167   | Layout 1             | `df790902b738`  |
| 1164   | Layout 1             | `df790902b738`  |
| 1156   | Layout 1             | `df790902b738`  |
| 1149   | Layout 1             | `df790902b738`  |
| 1144   | Layout 1             | `df790902b738`  |
| 1137   | Layout 1             | `df790902b738`  |
| 1132   | Layout 1             | `df790902b738`  |
| 1127   | Layout 1             | `df790902b738`  |
| 1122   | Layout 1             | `df790902b738`  |
| 1118   | Layout 1             | `df790902b738`  |
| 1114   | Layout 1             | `df790902b738`  |
| 1109   | Layout 1             | `df790902b738`  |
| 1102   | Layout 1             | `df790902b738`  |
| 1096   | Layout 1             | `df790902b738`  |
| 1088   | Layout 1             | `df790902b738`  |
| 1081   | Layout 1             | `df790902b738`  |
| 1076   | Layout 1             | `df790902b738`  |
| 1069   | Layout 1             | `df790902b738`  |
| 1064   | Layout 1             | `df790902b738`  |
| 1058   | Layout 1             | `df790902b738`  |
| 1051   | Layout 1             | `df790902b738`  |
| 1044   | Layout 1             | `df790902b738`  |
| 1036   | Layout 1             | `df790902b738`  |
| 1026   | Layout 1             | `df790902b738`  |
| 1016   | Layout 1             | `df790902b738`  |
| 1009   | Layout 1             | `df790902b738`  |
| 1005   | Layout 1             | `df790902b738`  |
| 1000   | Layout 1             | `df790902b738`  |
| 998    | Layout 1             | `df790902b738`  |
| 990    | Layout 1             | `df790902b738`  |
| 979    | Layout 1             | `df790902b738`  |
| 972    | Layout 1             | `df790902b738`  |
| 963    | Layout 1             | `df790902b738`  |
| 955    | Layout 1             | `df790902b738`  |
| 946    | Layout 1             | `df790902b738`  |
| 938    | Layout 1             | `df790902b738`  |
| 927    | Layout 1             | `df790902b738`  |
| 911    | Layout 1             | `df790902b738`  |
| 904    | Layout 1             | `df790902b738`  |
| 899    | Layout 1             | `df790902b738`  |
| 894    | Layout 1             | `df790902b738`  |
| 885    | Layout 1             | `df790902b738`  |
| 879    | Layout 1             | `df790902b738`  |
| 872    | Layout 1             | `df790902b738`  |
| 864    | Layout 1             | `df790902b738`  |
| 855    | Layout 1             | `df790902b738`  |
| 853    | Layout 1             | `df790902b738`  |
| 845    | Layout 1             | `df790902b738`  |
| 837    | Layout 1             | `df790902b738`  |
| 829    | Layout 1             | `df790902b738`  |
| 822    | Layout 1             | `df790902b738`  |
| 814    | Layout 1             | `df790902b738`  |
| 805    | Layout 1             | `df790902b738`  |
| 794    | No documented layout | `df790902b738`  |
| 787    | No documented layout | `df790902b738`  |
| 780    | No documented layout | `df790902b738`  |
| 771    | No documented layout | `df790902b738`  |
| 760    | No documented layout | `df790902b738`  |
| 748    | No documented layout | `df790902b738`  |
| 741    | No documented layout | `df790902b738`  |
| 736    | No documented layout | `df790902b738`  |
| 731    | No documented layout | `df790902b738`  |
| 723    | No documented layout | `df790902b738`  |
| 711    | No documented layout | `df790902b738`  |
| 707    | No documented layout | `df790902b738`  |
| 697    | No documented layout | `df790902b738`  |
| 689    | No documented layout | `df790902b738`  |
| 683    | No documented layout | `df790902b738`  |
| 678    | No documented layout | `df790902b738`  |
| 670    | No documented layout | `df790902b738`  |
| 661    | No documented layout | `df790902b738`  |
| 656    | No documented layout | `df790902b738`  |
| 652    | No documented layout | `df790902b738`  |
| 643    | No documented layout | `df790902b738`  |
| 637    | No documented layout | `df790902b738`  |
| 630    | No documented layout | `df790902b738`  |
| 627    | No documented layout | `df790902b738`  |
| 621    | No documented layout | `df790902b738`  |
| 617    | No documented layout | `df790902b738`  |
| 615    | No documented layout | `df790902b738`  |
| 606    | No documented layout | `df790902b738`  |
| 599    | No documented layout | `df790902b738`  |
| 592    | No documented layout | `df790902b738`  |
| 586    | No documented layout | `df790902b738`  |
| 577    | No documented layout | `df790902b738`  |
| 569    | No documented layout | `df790902b738`  |
| 561    | No documented layout | `df790902b738`  |
| 554    | No documented layout | `df790902b738`  |
| 542    | No documented layout | `df790902b738`  |
| 532    | No documented layout | `df790902b738`  |
| 531    | No documented layout | `df790902b738`  |
| 526    | No documented layout | `df790902b738`  |
| 521    | No documented layout | `df790902b738`  |
| 517    | No documented layout | `df790902b738`  |
| 510    | No documented layout | `df790902b738`  |
| 508    | No documented layout | `df790902b738`  |
| 504    | No documented layout | `df790902b738`  |
| 497    | No documented layout | `df790902b738`  |
| 491    | No documented layout | `df790902b738`  |
| 485    | No documented layout | `df790902b738`  |
| 478    | No documented layout | `df790902b738`  |
| 472    | No documented layout | `df790902b738`  |
| 466    | No documented layout | `df790902b738`  |
| 457    | No documented layout | `df790902b738`  |
| 452    | No documented layout | `df790902b738`  |
| 449    | No documented layout | `df790902b738`  |
| 435    | No documented layout | `df790902b738`  |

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
| `+0x05` | i64                | plant_craft_result_count | `0` on every group, see Field Names                                  |
| `+0x0D` | i32                | refresh_start_hour | `-1`, or `0` on group 50452 only (client 3464)                             |
| `+0x11` | i64                | refresh_interval   | `0` on every group, see Field Names                                        |
| `+0x19` | u32                | entry_count        | `1` to `4`; never `0` on client 3464                                       |
| `+0x1D` | Entry[entry_count] | entries            | See Entry                                                                  |

### Entry (12 bytes)

| Offset  | Type | Field         | Notes                                                               |
| ------- | ---- | ------------- | ------------------------------------------------------------------- |
| `+0x00` | u32  | select_rate   | `0` on every entry, see Field Names                                 |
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
| `+0x00` | u32  | select_rate   |       |
| `+0x04` | u32  | condition_ref |       |
| `+0x08` | u16  | subgroup_key  |       |

## Layout 1

`group_id` is a u16, so the group head is 27 bytes. The game code of client
1784 reads it that way, and client 2726 widened the key to a u32. Only the
Group differs from Layout 2.

### Group (variable: 27 bytes + entries)

| Offset  | Type               | Field              | Notes                                                     |
| ------- | ------------------ | ------------------ | --------------------------------------------------------- |
| `+0x00` | u16                | group_id           | `1,309` to `65,535` on client 1784                        |
| `+0x02` | u8                 | do_select_only_one | `1` on 1,712 of the 9,323 groups, `0` on 7,611 (client 1784) |
| `+0x03` | i64                | plant_craft_result_count | `0` in all 9,323 groups (client 1784)                    |
| `+0x0B` | i32                | refresh_start_hour | `-1`, or `0` on group 50452 only (client 1784)            |
| `+0x0F` | i64                | refresh_interval   | `0` in all 9,323 groups (client 1784)                    |
| `+0x17` | u32                | entry_count        | `1` to `4` (client 1784)                                  |
| `+0x1B` | Entry[entry_count] | entries            | See the Layout 2 Entry                                    |

## Notes

- `characterfunction.dbss` stores five group IDs per NPC: `shop_buy_group`, `shop_sell_group`, `guild_shop_buy_group`, `guild_shop_sell_group` and `trade_group`. All 884, 743, 63, 61 and 125 non-zero values on client 3464 are group IDs here; that doc names the fields.
- The trade groups are the 62 IDs from 54002 to 54146 (client 3464). Each has one entry: subgroup 54001 (item 55151, the only subgroup besides 55000 that sets the trade price fields in `itemsubgroup.dbss`) under `checkexplore(103, 1)`. Subgroup 55000 (the trade crates) is in no group.
- A group can list one subgroup more than once: group 57996 lists 57771, then 57357 three times with the condition `0`.
- Worker production reaches groups through item exchanges: in the 2016 client a `plantexchangegroup.bss` row lists item exchange keys, and each `gc::ItemExchangeSourceStaticStatus` points at two groups here, `_productItemDropKey` (the product) and `_npcWorkerDropKeyForLuck` (the luck drop). `plantexchangegroup.bss` keeps the exchange key where earlier docs read a subgroup key; see [its Field Names](plantexchangegroup_bss.md#field-names). Group IDs 44059 and 44060 (Tungrad Ruins excavation) point at subgroups 42339 and 42340 (Trace of Nature with a Rough Translucent or Rough Blue Crystal), which is why those two zones resolve here and not in `itemsubgroup.dbss`.
- Client 3537 adds four groups with keys above 65,535: 1300001, 10000000, 100000000 and 4100000000. Each lists the subgroup with its own key, which `itemsubgroup.dbss` gains in the same patch: 1300001 holds Blessing of Agris Scroll (890109), the other three the same seven items (Gold Bar of the Glorious Battlefield 10,000G, Blazing Loot Box, Item Collection Increase Scroll, Chilling Fragment, Trace of Thunderbolt, Medal of Glory, Caphras Stone). Those subgroup keys need the u32 `subgroup_key` of Layout 3.
- On client 3464, 4 of the 893 groups with more than one entry set `do_select_only_one`; the other 4,571 are one-entry groups.

## Field Names

The 2016 client (build of 2016-01-11) ships with debug symbols. Its `gc::ItemMainGroupStaticStatus` holds `_key`, the entry list, `_doSelectOnlyOne` (bool), `_pickCount` (i64), `_refreshStartHour` (i32) and `_refreshInterval` (u64); each entry (`value_type`) holds `_selectRate` (i32), `_conditionString`, a parsed condition list and `_itemSubGroupKey` (u16). The file stores the scalars in that order between `group_id` and `entry_count`, with the list moved to the end, and the entry stores `_selectRate`, the condition string index and `_itemSubGroupKey` in that order. The server-side `ItemMainGroup_Table` of the version 519 server emulator shares 6,168 group IDs with client 3464:

| Field              | `ItemMainGroup_Table` column | Matching groups                                    |
| ------------------ | ---------------------------- | -------------------------------------------------- |
| do_select_only_one | `DoSelectOnlyOne`            | 5,703 of 6,168; see below                          |
| refresh_start_hour | `RefreshStartHour`           | `-1` on both sides for every shared group but 50452, the one group set on both (server `12`, client `0`) |
| subgroup_key       | `ItemSubGroupKey0` to `3`    | 6,296 of 7,802 entries                             |

The 465 `do_select_only_one` mismatches sit in key bands: 357 groups the server has at `0` and the client at `1` (1347 to 64037), and 108 the other way, all from 46001 up (46001 to 46015 and on, 65021, 65213 to 65219). 455 of them list the same subgroups on both sides; I read them as flags changed by patches since the server data.

The `ItemMainGroup_Table` sheet of the version 1784 server datasheets holds all 9,323 groups of client 1784, and its `DoSelectOnlyOne` column matches `do_select_only_one` on every one of them.

`plant_craft_result_count`, `refresh_interval` and the entry's `select_rate` are the columns `PlantCraftResultCount`, `RefreshInterval` and `SelectRate0` to `SelectRate3`, checked in the game code of client 1784. All three are `0` on every group and entry of clients 805 to 3561, while the server's sheet sets `SelectRate0` to `1,000,000` on 10,745 of its 11,098 groups and `RefreshInterval` to `-1` on 9,274. The selection weights of a `do_select_only_one` group are not in the client file.

## Open Questions

### Condition `0`

2,140 entries carry the condition text `0` (client 3464), often on the second to fourth entry of a group that repeats one subgroup. It may be a script that never passes, which would turn the entry off, but no client code that evaluates these conditions has been found.

### `refresh_start_hour` on Group 50452

`refresh_start_hour` is `-1` on every group but 50452, a furniture list (Four-legged Dining Table and five more) where it is `0`. The server sets `RefreshStartHour` and `RefreshInterval` to `12` on the same group, so it is a list that refreshes on a timer, but the client keeps no interval (`refresh_interval` is `0`). What the client does with the start hour alone is open.
