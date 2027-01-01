# `employeeloyalismitemetc.bss` Format

## Purpose

Two item counts for the sailor windows, next to
[`employeeloyalismitem.dbss`](../dbss/employeeloyalismitem_dbss.md), which
lists the items themselves: how many item slots the windows show for
restoring a sailor's condition, and how many for curing a sick sailor, which
the client's functions call resurrection.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | -------------- | --------- |
| 1      | 1239 and later | `employeeloyalismitemetc.bss` | 32    | 1 String Table | 4         |

| Layout | File                          | Known         | Unknown    |
| ------ | ----------------------------- | ------------- | ---------- |
| 1      | `employeeloyalismitemetc.bss` | 32 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `632139a8bf83`  |
| 3561   | Layout 1 | `632139a8bf83`  |
| 3537   | Layout 1 | `632139a8bf83`  |
| 3483   | Layout 1 | `632139a8bf83`  |
| 3482   | Layout 1 | `632139a8bf83`  |
| 3474   | Layout 1 | `632139a8bf83`  |
| 3473   | Layout 1 | `632139a8bf83`  |
| 3464   | Layout 1 | `632139a8bf83`  |
| 3458   | Layout 1 | `632139a8bf83`  |
| 3454   | Layout 1 | `632139a8bf83`  |
| 3444   | Layout 1 | `632139a8bf83`  |
| 3435   | Layout 1 | `632139a8bf83`  |
| 3426   | Layout 1 | `632139a8bf83`  |
| 3418   | Layout 1 | `632139a8bf83`  |
| 3412   | Layout 1 | `632139a8bf83`  |
| 3402   | Layout 1 | `632139a8bf83`  |
| 3396   | Layout 1 | `632139a8bf83`  |
| 3387   | Layout 1 | `632139a8bf83`  |
| 3381   | Layout 1 | `632139a8bf83`  |
| 3373   | Layout 1 | `632139a8bf83`  |
| 3364   | Layout 1 | `632139a8bf83`  |
| 3356   | Layout 1 | `632139a8bf83`  |
| 3349   | Layout 1 | `632139a8bf83`  |
| 3342   | Layout 1 | `632139a8bf83`  |
| 3335   | Layout 1 | `632139a8bf83`  |
| 3326   | Layout 1 | `632139a8bf83`  |
| 3321   | Layout 1 | `632139a8bf83`  |
| 3314   | Layout 1 | `632139a8bf83`  |
| 3303   | Layout 1 | `632139a8bf83`  |
| 3302   | Layout 1 | `632139a8bf83`  |
| 3293   | Layout 1 | `632139a8bf83`  |
| 3283   | Layout 1 | `632139a8bf83`  |
| 3275   | Layout 1 | `632139a8bf83`  |
| 3267   | Layout 1 | `632139a8bf83`  |
| 3258   | Layout 1 | `632139a8bf83`  |
| 3251   | Layout 1 | `632139a8bf83`  |
| 3242   | Layout 1 | `632139a8bf83`  |
| 3235   | Layout 1 | `632139a8bf83`  |
| 3229   | Layout 1 | `632139a8bf83`  |
| 3212   | Layout 1 | `632139a8bf83`  |
| 3203   | Layout 1 | `632139a8bf83`  |
| 3193   | Layout 1 | `632139a8bf83`  |
| 3186   | Layout 1 | `632139a8bf83`  |
| 3177   | Layout 1 | `632139a8bf83`  |
| 3169   | Layout 1 | `632139a8bf83`  |
| 3158   | Layout 1 | `632139a8bf83`  |
| 3151   | Layout 1 | `632139a8bf83`  |
| 3144   | Layout 1 | `632139a8bf83`  |
| 3133   | Layout 1 | `632139a8bf83`  |
| 3125   | Layout 1 | `632139a8bf83`  |
| 3118   | Layout 1 | `632139a8bf83`  |
| 3111   | Layout 1 | `632139a8bf83`  |
| 3103   | Layout 1 | `632139a8bf83`  |
| 3095   | Layout 1 | `632139a8bf83`  |
| 3086   | Layout 1 | `632139a8bf83`  |
| 3072   | Layout 1 | `632139a8bf83`  |
| 3062   | Layout 1 | `632139a8bf83`  |
| 3052   | Layout 1 | `632139a8bf83`  |
| 3045   | Layout 1 | `632139a8bf83`  |
| 3037   | Layout 1 | `632139a8bf83`  |
| 3030   | Layout 1 | `632139a8bf83`  |
| 3021   | Layout 1 | `632139a8bf83`  |
| 3012   | Layout 1 | `632139a8bf83`  |
| 3002   | Layout 1 | `632139a8bf83`  |
| 2995   | Layout 1 | `632139a8bf83`  |
| 2987   | Layout 1 | `632139a8bf83`  |
| 2978   | Layout 1 | `632139a8bf83`  |
| 2970   | Layout 1 | `632139a8bf83`  |
| 2959   | Layout 1 | `632139a8bf83`  |
| 2951   | Layout 1 | `632139a8bf83`  |
| 2942   | Layout 1 | `632139a8bf83`  |
| 2935   | Layout 1 | `632139a8bf83`  |
| 2932   | Layout 1 | `632139a8bf83`  |
| 2923   | Layout 1 | `632139a8bf83`  |
| 2919   | Layout 1 | `632139a8bf83`  |
| 2907   | Layout 1 | `632139a8bf83`  |
| 2900   | Layout 1 | `632139a8bf83`  |
| 2891   | Layout 1 | `632139a8bf83`  |
| 2882   | Layout 1 | `632139a8bf83`  |
| 2872   | Layout 1 | `632139a8bf83`  |
| 2863   | Layout 1 | `632139a8bf83`  |
| 2855   | Layout 1 | `632139a8bf83`  |
| 2849   | Layout 1 | `632139a8bf83`  |
| 2844   | Layout 1 | `632139a8bf83`  |
| 2834   | Layout 1 | `632139a8bf83`  |
| 2825   | Layout 1 | `632139a8bf83`  |
| 2819   | Layout 1 | `632139a8bf83`  |
| 2811   | Layout 1 | `632139a8bf83`  |
| 2803   | Layout 1 | `632139a8bf83`  |
| 2794   | Layout 1 | `632139a8bf83`  |
| 2783   | Layout 1 | `632139a8bf83`  |
| 2774   | Layout 1 | `632139a8bf83`  |
| 2765   | Layout 1 | `632139a8bf83`  |
| 2756   | Layout 1 | `632139a8bf83`  |
| 2750   | Layout 1 | `632139a8bf83`  |
| 2743   | Layout 1 | `632139a8bf83`  |
| 2736   | Layout 1 | `632139a8bf83`  |
| 2726   | Layout 1 | `632139a8bf83`  |
| 2717   | Layout 1 | `632139a8bf83`  |
| 2709   | Layout 1 | `632139a8bf83`  |
| 2703   | Layout 1 | `632139a8bf83`  |
| 2695   | Layout 1 | `632139a8bf83`  |
| 2684   | Layout 1 | `632139a8bf83`  |
| 2672   | Layout 1 | `632139a8bf83`  |
| 2665   | Layout 1 | `632139a8bf83`  |
| 2657   | Layout 1 | `632139a8bf83`  |
| 2649   | Layout 1 | `632139a8bf83`  |
| 2644   | Layout 1 | `632139a8bf83`  |
| 2637   | Layout 1 | `632139a8bf83`  |
| 2629   | Layout 1 | `632139a8bf83`  |
| 2619   | Layout 1 | `632139a8bf83`  |
| 2612   | Layout 1 | `632139a8bf83`  |
| 2606   | Layout 1 | `632139a8bf83`  |
| 2602   | Layout 1 | `632139a8bf83`  |
| 2601   | Layout 1 | `632139a8bf83`  |
| 2592   | Layout 1 | `632139a8bf83`  |
| 2583   | Layout 1 | `632139a8bf83`  |
| 2575   | Layout 1 | `632139a8bf83`  |
| 2567   | Layout 1 | `632139a8bf83`  |
| 2560   | Layout 1 | `632139a8bf83`  |
| 2553   | Layout 1 | `632139a8bf83`  |
| 2545   | Layout 1 | `632139a8bf83`  |
| 2538   | Layout 1 | `632139a8bf83`  |
| 2529   | Layout 1 | `632139a8bf83`  |
| 2519   | Layout 1 | `632139a8bf83`  |
| 2513   | Layout 1 | `632139a8bf83`  |
| 2510   | Layout 1 | `632139a8bf83`  |
| 2507   | Layout 1 | `632139a8bf83`  |
| 2503   | Layout 1 | `632139a8bf83`  |
| 2498   | Layout 1 | `632139a8bf83`  |
| 2492   | Layout 1 | `632139a8bf83`  |
| 2487   | Layout 1 | `632139a8bf83`  |
| 2480   | Layout 1 | `632139a8bf83`  |
| 2474   | Layout 1 | `632139a8bf83`  |
| 2468   | Layout 1 | `632139a8bf83`  |
| 2460   | Layout 1 | `632139a8bf83`  |
| 2453   | Layout 1 | `632139a8bf83`  |
| 2444   | Layout 1 | `632139a8bf83`  |
| 2438   | Layout 1 | `632139a8bf83`  |
| 2434   | Layout 1 | `632139a8bf83`  |
| 2429   | Layout 1 | `632139a8bf83`  |
| 2421   | Layout 1 | `632139a8bf83`  |
| 2414   | Layout 1 | `632139a8bf83`  |
| 2407   | Layout 1 | `632139a8bf83`  |
| 2401   | Layout 1 | `632139a8bf83`  |
| 2397   | Layout 1 | `632139a8bf83`  |
| 2393   | Layout 1 | `632139a8bf83`  |
| 2384   | Layout 1 | `632139a8bf83`  |
| 2378   | Layout 1 | `632139a8bf83`  |
| 2372   | Layout 1 | `632139a8bf83`  |
| 2358   | Layout 1 | `632139a8bf83`  |
| 2352   | Layout 1 | `632139a8bf83`  |
| 2347   | Layout 1 | `632139a8bf83`  |
| 2343   | Layout 1 | `632139a8bf83`  |
| 2335   | Layout 1 | `632139a8bf83`  |
| 2327   | Layout 1 | `632139a8bf83`  |
| 2324   | Layout 1 | `632139a8bf83`  |
| 2319   | Layout 1 | `632139a8bf83`  |
| 2313   | Layout 1 | `632139a8bf83`  |
| 2308   | Layout 1 | `632139a8bf83`  |
| 2302   | Layout 1 | `632139a8bf83`  |
| 2295   | Layout 1 | `632139a8bf83`  |
| 2290   | Layout 1 | `632139a8bf83`  |
| 2284   | Layout 1 | `632139a8bf83`  |
| 2276   | Layout 1 | `632139a8bf83`  |
| 2269   | Layout 1 | `632139a8bf83`  |
| 2259   | Layout 1 | `632139a8bf83`  |
| 2250   | Layout 1 | `632139a8bf83`  |
| 2243   | Layout 1 | `632139a8bf83`  |
| 2235   | Layout 1 | `632139a8bf83`  |
| 2229   | Layout 1 | `632139a8bf83`  |
| 2224   | Layout 1 | `632139a8bf83`  |
| 2218   | Layout 1 | `632139a8bf83`  |
| 2215   | Layout 1 | `632139a8bf83`  |
| 2207   | Layout 1 | `632139a8bf83`  |
| 2203   | Layout 1 | `632139a8bf83`  |
| 2196   | Layout 1 | `632139a8bf83`  |
| 2192   | Layout 1 | `632139a8bf83`  |
| 2189   | Layout 1 | `632139a8bf83`  |
| 2183   | Layout 1 | `632139a8bf83`  |
| 2179   | Layout 1 | `632139a8bf83`  |
| 2171   | Layout 1 | `632139a8bf83`  |
| 2163   | Layout 1 | `632139a8bf83`  |
| 2156   | Layout 1 | `632139a8bf83`  |
| 2151   | Layout 1 | `632139a8bf83`  |
| 2147   | Layout 1 | `632139a8bf83`  |
| 2142   | Layout 1 | `632139a8bf83`  |
| 2138   | Layout 1 | `632139a8bf83`  |
| 2134   | Layout 1 | `632139a8bf83`  |
| 2130   | Layout 1 | `632139a8bf83`  |
| 2122   | Layout 1 | `632139a8bf83`  |
| 2107   | Layout 1 | `632139a8bf83`  |
| 2098   | Layout 1 | `632139a8bf83`  |
| 2089   | Layout 1 | `632139a8bf83`  |
| 2081   | Layout 1 | `632139a8bf83`  |
| 2073   | Layout 1 | `632139a8bf83`  |
| 2067   | Layout 1 | `632139a8bf83`  |
| 2063   | Layout 1 | `632139a8bf83`  |
| 2059   | Layout 1 | `632139a8bf83`  |
| 2052   | Layout 1 | `632139a8bf83`  |
| 2044   | Layout 1 | `632139a8bf83`  |
| 2039   | Layout 1 | `632139a8bf83`  |
| 2032   | Layout 1 | `632139a8bf83`  |
| 2025   | Layout 1 | `632139a8bf83`  |
| 2011   | Layout 1 | `632139a8bf83`  |
| 2005   | Layout 1 | `632139a8bf83`  |
| 2000   | Layout 1 | `632139a8bf83`  |
| 1996   | Layout 1 | `632139a8bf83`  |
| 1991   | Layout 1 | `632139a8bf83`  |
| 1985   | Layout 1 | `632139a8bf83`  |
| 1980   | Layout 1 | `632139a8bf83`  |
| 1969   | Layout 1 | `632139a8bf83`  |
| 1964   | Layout 1 | `632139a8bf83`  |
| 1958   | Layout 1 | `632139a8bf83`  |
| 1950   | Layout 1 | `632139a8bf83`  |
| 1945   | Layout 1 | `632139a8bf83`  |
| 1937   | Layout 1 | `632139a8bf83`  |
| 1933   | Layout 1 | `632139a8bf83`  |
| 1927   | Layout 1 | `632139a8bf83`  |
| 1921   | Layout 1 | `632139a8bf83`  |
| 1914   | Layout 1 | `632139a8bf83`  |
| 1908   | Layout 1 | `632139a8bf83`  |
| 1897   | Layout 1 | `632139a8bf83`  |
| 1892   | Layout 1 | `632139a8bf83`  |
| 1886   | Layout 1 | `632139a8bf83`  |
| 1881   | Layout 1 | `632139a8bf83`  |
| 1871   | Layout 1 | `632139a8bf83`  |
| 1866   | Layout 1 | `632139a8bf83`  |
| 1862   | Layout 1 | `632139a8bf83`  |
| 1854   | Layout 1 | `632139a8bf83`  |
| 1846   | Layout 1 | `632139a8bf83`  |
| 1838   | Layout 1 | `632139a8bf83`  |
| 1832   | Layout 1 | `632139a8bf83`  |
| 1826   | Layout 1 | `632139a8bf83`  |
| 1822   | Layout 1 | `632139a8bf83`  |
| 1818   | Layout 1 | `632139a8bf83`  |
| 1804   | Layout 1 | `632139a8bf83`  |
| 1794   | Layout 1 | `632139a8bf83`  |
| 1790   | Layout 1 | `632139a8bf83`  |
| 1784   | Layout 1 | `632139a8bf83`  |
| 1774   | Layout 1 | `632139a8bf83`  |
| 1771   | Layout 1 | `632139a8bf83`  |
| 1762   | Layout 1 | `632139a8bf83`  |
| 1759   | Layout 1 | `632139a8bf83`  |
| 1754   | Layout 1 | `632139a8bf83`  |
| 1749   | Layout 1 | `632139a8bf83`  |
| 1743   | Layout 1 | `632139a8bf83`  |
| 1737   | Layout 1 | `632139a8bf83`  |
| 1731   | Layout 1 | `632139a8bf83`  |
| 1725   | Layout 1 | `632139a8bf83`  |
| 1717   | Layout 1 | `632139a8bf83`  |
| 1710   | Layout 1 | `632139a8bf83`  |
| 1704   | Layout 1 | `632139a8bf83`  |
| 1698   | Layout 1 | `632139a8bf83`  |
| 1690   | Layout 1 | `632139a8bf83`  |
| 1685   | Layout 1 | `632139a8bf83`  |
| 1680   | Layout 1 | `632139a8bf83`  |
| 1674   | Layout 1 | `632139a8bf83`  |
| 1668   | Layout 1 | `632139a8bf83`  |
| 1659   | Layout 1 | `632139a8bf83`  |
| 1649   | Layout 1 | `632139a8bf83`  |
| 1642   | Layout 1 | `632139a8bf83`  |
| 1636   | Layout 1 | `632139a8bf83`  |
| 1628   | Layout 1 | `632139a8bf83`  |
| 1622   | Layout 1 | `632139a8bf83`  |
| 1614   | Layout 1 | `632139a8bf83`  |
| 1608   | Layout 1 | `632139a8bf83`  |
| 1602   | Layout 1 | `632139a8bf83`  |
| 1598   | Layout 1 | `632139a8bf83`  |
| 1594   | Layout 1 | `632139a8bf83`  |
| 1590   | Layout 1 | `632139a8bf83`  |
| 1587   | Layout 1 | `632139a8bf83`  |
| 1584   | Layout 1 | `632139a8bf83`  |
| 1579   | Layout 1 | `632139a8bf83`  |
| 1572   | Layout 1 | `632139a8bf83`  |
| 1565   | Layout 1 | `632139a8bf83`  |
| 1559   | Layout 1 | `632139a8bf83`  |
| 1554   | Layout 1 | `632139a8bf83`  |
| 1547   | Layout 1 | `632139a8bf83`  |
| 1537   | Layout 1 | `632139a8bf83`  |
| 1529   | Layout 1 | `632139a8bf83`  |
| 1524   | Layout 1 | `632139a8bf83`  |
| 1519   | Layout 1 | `632139a8bf83`  |
| 1509   | Layout 1 | `632139a8bf83`  |
| 1506   | Layout 1 | `632139a8bf83`  |
| 1504   | Layout 1 | `632139a8bf83`  |
| 1500   | Layout 1 | `632139a8bf83`  |
| 1493   | Layout 1 | `632139a8bf83`  |
| 1489   | Layout 1 | `632139a8bf83`  |
| 1485   | Layout 1 | `632139a8bf83`  |
| 1481   | Layout 1 | `632139a8bf83`  |
| 1474   | Layout 1 | `632139a8bf83`  |
| 1466   | Layout 1 | `632139a8bf83`  |
| 1462   | Layout 1 | `632139a8bf83`  |
| 1459   | Layout 1 | `632139a8bf83`  |
| 1453   | Layout 1 | `632139a8bf83`  |
| 1450   | Layout 1 | `632139a8bf83`  |
| 1445   | Layout 1 | `632139a8bf83`  |
| 1439   | Layout 1 | `632139a8bf83`  |
| 1433   | Layout 1 | `632139a8bf83`  |
| 1430   | Layout 1 | `632139a8bf83`  |
| 1426   | Layout 1 | `632139a8bf83`  |
| 1421   | Layout 1 | `632139a8bf83`  |
| 1417   | Layout 1 | `632139a8bf83`  |
| 1416   | Layout 1 | `632139a8bf83`  |
| 1409   | Layout 1 | `632139a8bf83`  |
| 1405   | Layout 1 | `632139a8bf83`  |
| 1401   | Layout 1 | `632139a8bf83`  |
| 1396   | Layout 1 | `632139a8bf83`  |
| 1391   | Layout 1 | `632139a8bf83`  |
| 1390   | Layout 1 | `632139a8bf83`  |
| 1386   | Layout 1 | `632139a8bf83`  |
| 1381   | Layout 1 | `632139a8bf83`  |
| 1379   | Layout 1 | `632139a8bf83`  |
| 1372   | Layout 1 | `632139a8bf83`  |
| 1366   | Layout 1 | `632139a8bf83`  |
| 1364   | Layout 1 | `632139a8bf83`  |
| 1363   | Layout 1 | `632139a8bf83`  |
| 1360   | Layout 1 | `632139a8bf83`  |
| 1358   | Layout 1 | `632139a8bf83`  |
| 1355   | Layout 1 | `632139a8bf83`  |
| 1351   | Layout 1 | `632139a8bf83`  |
| 1348   | Layout 1 | `632139a8bf83`  |
| 1346   | Layout 1 | `632139a8bf83`  |
| 1341   | Layout 1 | `632139a8bf83`  |
| 1340   | Layout 1 | `632139a8bf83`  |
| 1338   | Layout 1 | `632139a8bf83`  |
| 1335   | Layout 1 | `632139a8bf83`  |
| 1333   | Layout 1 | `632139a8bf83`  |
| 1329   | Layout 1 | `632139a8bf83`  |
| 1327   | Layout 1 | `632139a8bf83`  |
| 1324   | Layout 1 | `632139a8bf83`  |
| 1321   | Layout 1 | `632139a8bf83`  |
| 1319   | Layout 1 | `632139a8bf83`  |
| 1318   | Layout 1 | `632139a8bf83`  |
| 1316   | Layout 1 | `632139a8bf83`  |
| 1313   | Layout 1 | `632139a8bf83`  |
| 1311   | Layout 1 | `632139a8bf83`  |
| 1309   | Layout 1 | `632139a8bf83`  |
| 1304   | Layout 1 | `632139a8bf83`  |
| 1292   | Layout 1 | `632139a8bf83`  |
| 1286   | Layout 1 | `632139a8bf83`  |
| 1280   | Layout 1 | `632139a8bf83`  |
| 1276   | Layout 1 | `632139a8bf83`  |
| 1267   | Layout 1 | `632139a8bf83`  |
| 1261   | Layout 1 | `632139a8bf83`  |
| 1256   | Layout 1 | `632139a8bf83`  |
| 1250   | Layout 1 | `632139a8bf83`  |
| 1246   | Layout 1 | `632139a8bf83`  |
| 1239   | Layout 1 | `632139a8bf83`  |
| 1230   | No file  | `632139a8bf83`  |
| 1226   | No file  | `632139a8bf83`  |
| 1220   | No file  | `632139a8bf83`  |
| 1217   | No file  | `632139a8bf83`  |
| 1211   | No file  | `632139a8bf83`  |
| 1210   | No file  | `632139a8bf83`  |
| 1208   | No file  | `632139a8bf83`  |
| 1203   | No file  | `632139a8bf83`  |
| 1197   | No file  | `632139a8bf83`  |
| 1194   | No file  | `632139a8bf83`  |
| 1192   | No file  | `632139a8bf83`  |
| 1187   | No file  | `632139a8bf83`  |
| 1183   | No file  | `632139a8bf83`  |
| 1177   | No file  | `632139a8bf83`  |
| 1173   | No file  | `632139a8bf83`  |
| 1167   | No file  | `632139a8bf83`  |
| 1164   | No file  | `632139a8bf83`  |
| 1156   | No file  | `632139a8bf83`  |
| 1149   | No file  | `632139a8bf83`  |
| 1144   | No file  | `632139a8bf83`  |
| 1137   | No file  | `632139a8bf83`  |
| 1132   | No file  | `632139a8bf83`  |
| 1127   | No file  | `632139a8bf83`  |
| 1122   | No file  | `632139a8bf83`  |
| 1118   | No file  | `632139a8bf83`  |
| 1114   | No file  | `632139a8bf83`  |
| 1109   | No file  | `632139a8bf83`  |
| 1102   | No file  | `632139a8bf83`  |
| 1096   | No file  | `632139a8bf83`  |
| 1088   | No file  | `632139a8bf83`  |
| 1081   | No file  | `632139a8bf83`  |
| 1076   | No file  | `632139a8bf83`  |
| 1069   | No file  | `632139a8bf83`  |
| 1064   | No file  | `632139a8bf83`  |
| 1058   | No file  | `632139a8bf83`  |
| 1051   | No file  | `632139a8bf83`  |
| 1044   | No file  | `632139a8bf83`  |
| 1036   | No file  | `632139a8bf83`  |
| 1026   | No file  | `632139a8bf83`  |
| 1016   | No file  | `632139a8bf83`  |
| 1009   | No file  | `632139a8bf83`  |
| 1005   | No file  | `632139a8bf83`  |
| 1000   | No file  | `632139a8bf83`  |
| 998    | No file  | `632139a8bf83`  |
| 990    | No file  | `632139a8bf83`  |
| 979    | No file  | `632139a8bf83`  |
| 972    | No file  | `632139a8bf83`  |
| 963    | No file  | `632139a8bf83`  |
| 955    | No file  | `632139a8bf83`  |
| 946    | No file  | `632139a8bf83`  |
| 938    | No file  | `632139a8bf83`  |
| 927    | No file  | `632139a8bf83`  |
| 911    | No file  | `632139a8bf83`  |
| 904    | No file  | `632139a8bf83`  |
| 899    | No file  | `632139a8bf83`  |
| 894    | No file  | `632139a8bf83`  |
| 885    | No file  | `632139a8bf83`  |
| 879    | No file  | `632139a8bf83`  |
| 872    | No file  | `632139a8bf83`  |
| 864    | No file  | `632139a8bf83`  |
| 855    | No file  | `632139a8bf83`  |
| 853    | No file  | `632139a8bf83`  |
| 845    | No file  | `632139a8bf83`  |
| 837    | No file  | `632139a8bf83`  |
| 829    | No file  | `632139a8bf83`  |
| 822    | No file  | `632139a8bf83`  |
| 814    | No file  | `632139a8bf83`  |
| 805    | No file  | `632139a8bf83`  |
| 794    | No file  | `632139a8bf83`  |
| 787    | No file  | `632139a8bf83`  |
| 780    | No file  | `632139a8bf83`  |
| 771    | No file  | `632139a8bf83`  |
| 760    | No file  | `632139a8bf83`  |
| 748    | No file  | `632139a8bf83`  |
| 741    | No file  | `632139a8bf83`  |
| 736    | No file  | `632139a8bf83`  |
| 731    | No file  | `632139a8bf83`  |
| 723    | No file  | `632139a8bf83`  |
| 711    | No file  | `632139a8bf83`  |
| 707    | No file  | `632139a8bf83`  |
| 697    | No file  | `632139a8bf83`  |
| 689    | No file  | `632139a8bf83`  |
| 683    | No file  | `632139a8bf83`  |
| 678    | No file  | `632139a8bf83`  |
| 670    | No file  | `632139a8bf83`  |
| 661    | No file  | `632139a8bf83`  |
| 656    | No file  | `632139a8bf83`  |
| 652    | No file  | `632139a8bf83`  |
| 643    | No file  | `632139a8bf83`  |
| 637    | No file  | `632139a8bf83`  |
| 630    | No file  | `632139a8bf83`  |
| 627    | No file  | `632139a8bf83`  |
| 621    | No file  | `632139a8bf83`  |
| 617    | No file  | `632139a8bf83`  |
| 615    | No file  | `632139a8bf83`  |
| 606    | No file  | `632139a8bf83`  |
| 599    | No file  | `632139a8bf83`  |
| 592    | No file  | `632139a8bf83`  |
| 586    | No file  | `632139a8bf83`  |
| 577    | No file  | `632139a8bf83`  |
| 569    | No file  | `632139a8bf83`  |
| 561    | No file  | `632139a8bf83`  |
| 554    | No file  | `632139a8bf83`  |
| 542    | No file  | `632139a8bf83`  |
| 532    | No file  | `632139a8bf83`  |
| 531    | No file  | `632139a8bf83`  |
| 526    | No file  | `632139a8bf83`  |
| 521    | No file  | `632139a8bf83`  |
| 517    | No file  | `632139a8bf83`  |
| 510    | No file  | `632139a8bf83`  |
| 508    | No file  | `632139a8bf83`  |
| 504    | No file  | `632139a8bf83`  |
| 497    | No file  | `632139a8bf83`  |
| 491    | No file  | `632139a8bf83`  |
| 485    | No file  | `632139a8bf83`  |
| 478    | No file  | `632139a8bf83`  |
| 472    | No file  | `632139a8bf83`  |
| 466    | No file  | `632139a8bf83`  |
| 457    | No file  | `632139a8bf83`  |
| 452    | No file  | `632139a8bf83`  |
| 449    | No file  | `632139a8bf83`  |
| 435    | No file  | `632139a8bf83`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field        | Notes                                                      |
| ------------------- | ------------ | ------------ | ---------------------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                               |
| `+0x04`             | i64          | recovery_item_count | `2` on every client from 1239 to 3561               |
| `+0x0C`             | i64          | resurrection_item_count | `2` on every client from 1239 to 3561           |
| `+0x14`             | String Table | string_table | See String Table                                           |
| `string_table+0x00` | u32          | table_start  | Offset of the string table; `0x14` on every client checked |
| `string_table+0x04` | u32          | zero         | Always `0`                                                 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The names are those of the two client functions that return the values,
checked in the game code of client 1784: `ToClient_getRecoveryItemCount()`
returns the first and `ToClient_getResurrectionItemCount()` the second. The
client 3474 sailor preset window (`panel_window_sailorpresetmanager_all_2.luac`)
builds one slot per count: `Static_RecoverySlotBg1` to `N` for the first and
`Static_TreatmentSlotBg1` to `N` for the second.

Both counts equal the number of items `employeeloyalismitem.dbss` has of that
type: type `0` holds Chowder and Raisin Bread, type `1` Elixir of Regeneration
and Tears of the Star. The items come from the `Employee_Loyalism` sheet
(`Type`, `RecoveryItemKey`, `RecoveryCount`). No sheet holds the counts.

## Notes

- The file is the same 32 bytes on every client from 1239 to 3561:
  `50 41 42 52 02 00 00 00 00 00 00 00 02 00 00 00 00 00 00 00 00 00 00 00 14 00 00 00 00 00 00 00`.
  It is not in the archives of clients 794 and 1230.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/tables.py`: one row
  with both counts.
