# `nationsiegeoptionstaticstatus.bss` Format

## Purpose

The options of the nation siege: its hours, the added HP, how the reward tax
is split and the rules for revivals. The file holds one record with no count,
and the same bytes on every client that ships it. Client 2560 and later do
not ship it.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | -------------- | --------- |
| 1      | 1246 and later | `nationsiegeoptionstaticstatus.bss` | 68    | 1 String Table | 4         |

| Layout | File                                | Known         | Unknown    |
| ------ | ----------------------------------- | ------------- | ---------- |
| 1      | `nationsiegeoptionstaticstatus.bss` | 68 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `798fcc9f4609`  |
| 3561   | No file  | `798fcc9f4609`  |
| 3537   | No file  | `798fcc9f4609`  |
| 3483   | No file  | `798fcc9f4609`  |
| 3482   | No file  | `798fcc9f4609`  |
| 3474   | No file  | `798fcc9f4609`  |
| 3473   | No file  | `798fcc9f4609`  |
| 3464   | No file  | `798fcc9f4609`  |
| 3458   | No file  | `798fcc9f4609`  |
| 3454   | No file  | `798fcc9f4609`  |
| 3444   | No file  | `798fcc9f4609`  |
| 3435   | No file  | `798fcc9f4609`  |
| 3426   | No file  | `798fcc9f4609`  |
| 3418   | No file  | `798fcc9f4609`  |
| 3412   | No file  | `798fcc9f4609`  |
| 3402   | No file  | `798fcc9f4609`  |
| 3396   | No file  | `798fcc9f4609`  |
| 3387   | No file  | `798fcc9f4609`  |
| 3381   | No file  | `798fcc9f4609`  |
| 3373   | No file  | `798fcc9f4609`  |
| 3364   | No file  | `798fcc9f4609`  |
| 3356   | No file  | `798fcc9f4609`  |
| 3349   | No file  | `798fcc9f4609`  |
| 3342   | No file  | `798fcc9f4609`  |
| 3335   | No file  | `798fcc9f4609`  |
| 3326   | No file  | `798fcc9f4609`  |
| 3321   | No file  | `798fcc9f4609`  |
| 3314   | No file  | `798fcc9f4609`  |
| 3303   | No file  | `798fcc9f4609`  |
| 3302   | No file  | `798fcc9f4609`  |
| 3293   | No file  | `798fcc9f4609`  |
| 3283   | No file  | `798fcc9f4609`  |
| 3275   | No file  | `798fcc9f4609`  |
| 3267   | No file  | `798fcc9f4609`  |
| 3258   | No file  | `798fcc9f4609`  |
| 3251   | No file  | `798fcc9f4609`  |
| 3242   | No file  | `798fcc9f4609`  |
| 3235   | No file  | `798fcc9f4609`  |
| 3229   | No file  | `798fcc9f4609`  |
| 3212   | No file  | `798fcc9f4609`  |
| 3203   | No file  | `798fcc9f4609`  |
| 3193   | No file  | `798fcc9f4609`  |
| 3186   | No file  | `798fcc9f4609`  |
| 3177   | No file  | `798fcc9f4609`  |
| 3169   | No file  | `798fcc9f4609`  |
| 3158   | No file  | `798fcc9f4609`  |
| 3151   | No file  | `798fcc9f4609`  |
| 3144   | No file  | `798fcc9f4609`  |
| 3133   | No file  | `798fcc9f4609`  |
| 3125   | No file  | `798fcc9f4609`  |
| 3118   | No file  | `798fcc9f4609`  |
| 3111   | No file  | `798fcc9f4609`  |
| 3103   | No file  | `798fcc9f4609`  |
| 3095   | No file  | `798fcc9f4609`  |
| 3086   | No file  | `798fcc9f4609`  |
| 3072   | No file  | `798fcc9f4609`  |
| 3062   | No file  | `798fcc9f4609`  |
| 3052   | No file  | `798fcc9f4609`  |
| 3045   | No file  | `798fcc9f4609`  |
| 3037   | No file  | `798fcc9f4609`  |
| 3030   | No file  | `798fcc9f4609`  |
| 3021   | No file  | `798fcc9f4609`  |
| 3012   | No file  | `798fcc9f4609`  |
| 3002   | No file  | `798fcc9f4609`  |
| 2995   | No file  | `798fcc9f4609`  |
| 2987   | No file  | `798fcc9f4609`  |
| 2978   | No file  | `798fcc9f4609`  |
| 2970   | No file  | `798fcc9f4609`  |
| 2959   | No file  | `798fcc9f4609`  |
| 2951   | No file  | `798fcc9f4609`  |
| 2942   | No file  | `798fcc9f4609`  |
| 2935   | No file  | `798fcc9f4609`  |
| 2932   | No file  | `798fcc9f4609`  |
| 2923   | No file  | `798fcc9f4609`  |
| 2919   | No file  | `798fcc9f4609`  |
| 2907   | No file  | `798fcc9f4609`  |
| 2900   | No file  | `798fcc9f4609`  |
| 2891   | No file  | `798fcc9f4609`  |
| 2882   | No file  | `798fcc9f4609`  |
| 2872   | No file  | `798fcc9f4609`  |
| 2863   | No file  | `798fcc9f4609`  |
| 2855   | No file  | `798fcc9f4609`  |
| 2849   | No file  | `798fcc9f4609`  |
| 2844   | No file  | `798fcc9f4609`  |
| 2834   | No file  | `798fcc9f4609`  |
| 2825   | No file  | `798fcc9f4609`  |
| 2819   | No file  | `798fcc9f4609`  |
| 2811   | No file  | `798fcc9f4609`  |
| 2803   | No file  | `798fcc9f4609`  |
| 2794   | No file  | `798fcc9f4609`  |
| 2783   | No file  | `798fcc9f4609`  |
| 2774   | No file  | `798fcc9f4609`  |
| 2765   | No file  | `798fcc9f4609`  |
| 2756   | No file  | `798fcc9f4609`  |
| 2750   | No file  | `798fcc9f4609`  |
| 2743   | No file  | `798fcc9f4609`  |
| 2736   | No file  | `798fcc9f4609`  |
| 2726   | No file  | `798fcc9f4609`  |
| 2717   | No file  | `798fcc9f4609`  |
| 2709   | No file  | `798fcc9f4609`  |
| 2703   | No file  | `798fcc9f4609`  |
| 2695   | No file  | `798fcc9f4609`  |
| 2684   | No file  | `798fcc9f4609`  |
| 2672   | No file  | `798fcc9f4609`  |
| 2665   | No file  | `798fcc9f4609`  |
| 2657   | No file  | `798fcc9f4609`  |
| 2649   | No file  | `798fcc9f4609`  |
| 2644   | No file  | `798fcc9f4609`  |
| 2637   | No file  | `798fcc9f4609`  |
| 2629   | No file  | `798fcc9f4609`  |
| 2619   | No file  | `798fcc9f4609`  |
| 2612   | No file  | `798fcc9f4609`  |
| 2606   | No file  | `798fcc9f4609`  |
| 2602   | No file  | `798fcc9f4609`  |
| 2601   | No file  | `798fcc9f4609`  |
| 2592   | No file  | `798fcc9f4609`  |
| 2583   | No file  | `798fcc9f4609`  |
| 2575   | No file  | `798fcc9f4609`  |
| 2567   | No file  | `798fcc9f4609`  |
| 2560   | No file  | `798fcc9f4609`  |
| 2553   | Layout 1 | `798fcc9f4609`  |
| 2545   | Layout 1 | `798fcc9f4609`  |
| 2538   | Layout 1 | `798fcc9f4609`  |
| 2529   | Layout 1 | `798fcc9f4609`  |
| 2519   | Layout 1 | `798fcc9f4609`  |
| 2513   | Layout 1 | `798fcc9f4609`  |
| 2510   | Layout 1 | `798fcc9f4609`  |
| 2507   | Layout 1 | `798fcc9f4609`  |
| 2503   | Layout 1 | `798fcc9f4609`  |
| 2498   | Layout 1 | `798fcc9f4609`  |
| 2492   | Layout 1 | `798fcc9f4609`  |
| 2487   | Layout 1 | `798fcc9f4609`  |
| 2480   | Layout 1 | `798fcc9f4609`  |
| 2474   | Layout 1 | `798fcc9f4609`  |
| 2468   | Layout 1 | `798fcc9f4609`  |
| 2460   | Layout 1 | `798fcc9f4609`  |
| 2453   | Layout 1 | `798fcc9f4609`  |
| 2444   | Layout 1 | `798fcc9f4609`  |
| 2438   | Layout 1 | `798fcc9f4609`  |
| 2434   | Layout 1 | `798fcc9f4609`  |
| 2429   | Layout 1 | `798fcc9f4609`  |
| 2421   | Layout 1 | `798fcc9f4609`  |
| 2414   | Layout 1 | `798fcc9f4609`  |
| 2407   | Layout 1 | `798fcc9f4609`  |
| 2401   | Layout 1 | `798fcc9f4609`  |
| 2397   | Layout 1 | `798fcc9f4609`  |
| 2393   | Layout 1 | `798fcc9f4609`  |
| 2384   | Layout 1 | `798fcc9f4609`  |
| 2378   | Layout 1 | `798fcc9f4609`  |
| 2372   | Layout 1 | `798fcc9f4609`  |
| 2358   | Layout 1 | `798fcc9f4609`  |
| 2352   | Layout 1 | `798fcc9f4609`  |
| 2347   | Layout 1 | `798fcc9f4609`  |
| 2343   | Layout 1 | `798fcc9f4609`  |
| 2335   | Layout 1 | `798fcc9f4609`  |
| 2327   | Layout 1 | `798fcc9f4609`  |
| 2324   | Layout 1 | `798fcc9f4609`  |
| 2319   | Layout 1 | `798fcc9f4609`  |
| 2313   | Layout 1 | `798fcc9f4609`  |
| 2308   | Layout 1 | `798fcc9f4609`  |
| 2302   | Layout 1 | `798fcc9f4609`  |
| 2295   | Layout 1 | `798fcc9f4609`  |
| 2290   | Layout 1 | `798fcc9f4609`  |
| 2284   | Layout 1 | `798fcc9f4609`  |
| 2276   | Layout 1 | `798fcc9f4609`  |
| 2269   | Layout 1 | `798fcc9f4609`  |
| 2259   | Layout 1 | `798fcc9f4609`  |
| 2250   | Layout 1 | `798fcc9f4609`  |
| 2243   | Layout 1 | `798fcc9f4609`  |
| 2235   | Layout 1 | `798fcc9f4609`  |
| 2229   | Layout 1 | `798fcc9f4609`  |
| 2224   | Layout 1 | `798fcc9f4609`  |
| 2218   | Layout 1 | `798fcc9f4609`  |
| 2215   | Layout 1 | `798fcc9f4609`  |
| 2207   | Layout 1 | `798fcc9f4609`  |
| 2203   | Layout 1 | `798fcc9f4609`  |
| 2196   | Layout 1 | `798fcc9f4609`  |
| 2192   | Layout 1 | `798fcc9f4609`  |
| 2189   | Layout 1 | `798fcc9f4609`  |
| 2183   | Layout 1 | `798fcc9f4609`  |
| 2179   | Layout 1 | `798fcc9f4609`  |
| 2171   | Layout 1 | `798fcc9f4609`  |
| 2163   | Layout 1 | `798fcc9f4609`  |
| 2156   | Layout 1 | `798fcc9f4609`  |
| 2151   | Layout 1 | `798fcc9f4609`  |
| 2147   | Layout 1 | `798fcc9f4609`  |
| 2142   | Layout 1 | `798fcc9f4609`  |
| 2138   | Layout 1 | `798fcc9f4609`  |
| 2134   | Layout 1 | `798fcc9f4609`  |
| 2130   | Layout 1 | `798fcc9f4609`  |
| 2122   | Layout 1 | `798fcc9f4609`  |
| 2107   | Layout 1 | `798fcc9f4609`  |
| 2098   | Layout 1 | `798fcc9f4609`  |
| 2089   | Layout 1 | `798fcc9f4609`  |
| 2081   | Layout 1 | `798fcc9f4609`  |
| 2073   | Layout 1 | `798fcc9f4609`  |
| 2067   | Layout 1 | `798fcc9f4609`  |
| 2063   | Layout 1 | `798fcc9f4609`  |
| 2059   | Layout 1 | `798fcc9f4609`  |
| 2052   | Layout 1 | `798fcc9f4609`  |
| 2044   | Layout 1 | `798fcc9f4609`  |
| 2039   | Layout 1 | `798fcc9f4609`  |
| 2032   | Layout 1 | `798fcc9f4609`  |
| 2025   | Layout 1 | `798fcc9f4609`  |
| 2011   | Layout 1 | `798fcc9f4609`  |
| 2005   | Layout 1 | `798fcc9f4609`  |
| 2000   | Layout 1 | `798fcc9f4609`  |
| 1996   | Layout 1 | `798fcc9f4609`  |
| 1991   | Layout 1 | `798fcc9f4609`  |
| 1985   | Layout 1 | `798fcc9f4609`  |
| 1980   | Layout 1 | `798fcc9f4609`  |
| 1969   | Layout 1 | `798fcc9f4609`  |
| 1964   | Layout 1 | `798fcc9f4609`  |
| 1958   | Layout 1 | `798fcc9f4609`  |
| 1950   | Layout 1 | `798fcc9f4609`  |
| 1945   | Layout 1 | `798fcc9f4609`  |
| 1937   | Layout 1 | `798fcc9f4609`  |
| 1933   | Layout 1 | `798fcc9f4609`  |
| 1927   | Layout 1 | `798fcc9f4609`  |
| 1921   | Layout 1 | `798fcc9f4609`  |
| 1914   | Layout 1 | `798fcc9f4609`  |
| 1908   | Layout 1 | `798fcc9f4609`  |
| 1897   | Layout 1 | `798fcc9f4609`  |
| 1892   | Layout 1 | `798fcc9f4609`  |
| 1886   | Layout 1 | `798fcc9f4609`  |
| 1881   | Layout 1 | `798fcc9f4609`  |
| 1871   | Layout 1 | `798fcc9f4609`  |
| 1866   | Layout 1 | `798fcc9f4609`  |
| 1862   | Layout 1 | `798fcc9f4609`  |
| 1854   | Layout 1 | `798fcc9f4609`  |
| 1846   | Layout 1 | `798fcc9f4609`  |
| 1838   | Layout 1 | `798fcc9f4609`  |
| 1832   | Layout 1 | `798fcc9f4609`  |
| 1826   | Layout 1 | `798fcc9f4609`  |
| 1822   | Layout 1 | `798fcc9f4609`  |
| 1818   | Layout 1 | `798fcc9f4609`  |
| 1804   | Layout 1 | `798fcc9f4609`  |
| 1794   | Layout 1 | `798fcc9f4609`  |
| 1790   | Layout 1 | `798fcc9f4609`  |
| 1784   | Layout 1 | `798fcc9f4609`  |
| 1774   | Layout 1 | `798fcc9f4609`  |
| 1771   | Layout 1 | `798fcc9f4609`  |
| 1762   | Layout 1 | `798fcc9f4609`  |
| 1759   | Layout 1 | `798fcc9f4609`  |
| 1754   | Layout 1 | `798fcc9f4609`  |
| 1749   | Layout 1 | `798fcc9f4609`  |
| 1743   | Layout 1 | `798fcc9f4609`  |
| 1737   | Layout 1 | `798fcc9f4609`  |
| 1731   | Layout 1 | `798fcc9f4609`  |
| 1725   | Layout 1 | `798fcc9f4609`  |
| 1717   | Layout 1 | `798fcc9f4609`  |
| 1710   | Layout 1 | `798fcc9f4609`  |
| 1704   | Layout 1 | `798fcc9f4609`  |
| 1698   | Layout 1 | `798fcc9f4609`  |
| 1690   | Layout 1 | `798fcc9f4609`  |
| 1685   | Layout 1 | `798fcc9f4609`  |
| 1680   | Layout 1 | `798fcc9f4609`  |
| 1674   | Layout 1 | `798fcc9f4609`  |
| 1668   | Layout 1 | `798fcc9f4609`  |
| 1659   | Layout 1 | `798fcc9f4609`  |
| 1649   | Layout 1 | `798fcc9f4609`  |
| 1642   | Layout 1 | `798fcc9f4609`  |
| 1636   | Layout 1 | `798fcc9f4609`  |
| 1628   | Layout 1 | `798fcc9f4609`  |
| 1622   | Layout 1 | `798fcc9f4609`  |
| 1614   | Layout 1 | `798fcc9f4609`  |
| 1608   | Layout 1 | `798fcc9f4609`  |
| 1602   | Layout 1 | `798fcc9f4609`  |
| 1598   | Layout 1 | `798fcc9f4609`  |
| 1594   | Layout 1 | `798fcc9f4609`  |
| 1590   | Layout 1 | `798fcc9f4609`  |
| 1587   | Layout 1 | `798fcc9f4609`  |
| 1584   | Layout 1 | `798fcc9f4609`  |
| 1579   | Layout 1 | `798fcc9f4609`  |
| 1572   | Layout 1 | `798fcc9f4609`  |
| 1565   | Layout 1 | `798fcc9f4609`  |
| 1559   | Layout 1 | `798fcc9f4609`  |
| 1554   | Layout 1 | `798fcc9f4609`  |
| 1547   | Layout 1 | `798fcc9f4609`  |
| 1537   | Layout 1 | `798fcc9f4609`  |
| 1529   | Layout 1 | `798fcc9f4609`  |
| 1524   | Layout 1 | `798fcc9f4609`  |
| 1519   | Layout 1 | `798fcc9f4609`  |
| 1509   | Layout 1 | `798fcc9f4609`  |
| 1506   | Layout 1 | `798fcc9f4609`  |
| 1504   | Layout 1 | `798fcc9f4609`  |
| 1500   | Layout 1 | `798fcc9f4609`  |
| 1493   | Layout 1 | `798fcc9f4609`  |
| 1489   | Layout 1 | `798fcc9f4609`  |
| 1485   | Layout 1 | `798fcc9f4609`  |
| 1481   | Layout 1 | `798fcc9f4609`  |
| 1474   | Layout 1 | `798fcc9f4609`  |
| 1466   | Layout 1 | `798fcc9f4609`  |
| 1462   | Layout 1 | `798fcc9f4609`  |
| 1459   | Layout 1 | `798fcc9f4609`  |
| 1453   | Layout 1 | `798fcc9f4609`  |
| 1450   | Layout 1 | `798fcc9f4609`  |
| 1445   | Layout 1 | `798fcc9f4609`  |
| 1439   | Layout 1 | `798fcc9f4609`  |
| 1433   | Layout 1 | `798fcc9f4609`  |
| 1430   | Layout 1 | `798fcc9f4609`  |
| 1426   | Layout 1 | `798fcc9f4609`  |
| 1421   | Layout 1 | `798fcc9f4609`  |
| 1417   | Layout 1 | `798fcc9f4609`  |
| 1416   | Layout 1 | `798fcc9f4609`  |
| 1409   | Layout 1 | `798fcc9f4609`  |
| 1405   | Layout 1 | `798fcc9f4609`  |
| 1401   | Layout 1 | `798fcc9f4609`  |
| 1396   | Layout 1 | `798fcc9f4609`  |
| 1391   | Layout 1 | `798fcc9f4609`  |
| 1390   | Layout 1 | `798fcc9f4609`  |
| 1386   | Layout 1 | `798fcc9f4609`  |
| 1381   | Layout 1 | `798fcc9f4609`  |
| 1379   | Layout 1 | `798fcc9f4609`  |
| 1372   | Layout 1 | `798fcc9f4609`  |
| 1366   | Layout 1 | `798fcc9f4609`  |
| 1364   | Layout 1 | `798fcc9f4609`  |
| 1363   | Layout 1 | `798fcc9f4609`  |
| 1360   | Layout 1 | `798fcc9f4609`  |
| 1358   | Layout 1 | `798fcc9f4609`  |
| 1355   | Layout 1 | `798fcc9f4609`  |
| 1351   | Layout 1 | `798fcc9f4609`  |
| 1348   | Layout 1 | `798fcc9f4609`  |
| 1346   | Layout 1 | `798fcc9f4609`  |
| 1341   | Layout 1 | `798fcc9f4609`  |
| 1340   | Layout 1 | `798fcc9f4609`  |
| 1338   | Layout 1 | `798fcc9f4609`  |
| 1335   | Layout 1 | `798fcc9f4609`  |
| 1333   | Layout 1 | `798fcc9f4609`  |
| 1329   | Layout 1 | `798fcc9f4609`  |
| 1327   | Layout 1 | `798fcc9f4609`  |
| 1324   | Layout 1 | `798fcc9f4609`  |
| 1321   | Layout 1 | `798fcc9f4609`  |
| 1319   | Layout 1 | `798fcc9f4609`  |
| 1318   | Layout 1 | `798fcc9f4609`  |
| 1316   | Layout 1 | `798fcc9f4609`  |
| 1313   | Layout 1 | `798fcc9f4609`  |
| 1311   | Layout 1 | `798fcc9f4609`  |
| 1309   | Layout 1 | `798fcc9f4609`  |
| 1304   | Layout 1 | `798fcc9f4609`  |
| 1292   | Layout 1 | `798fcc9f4609`  |
| 1286   | Layout 1 | `798fcc9f4609`  |
| 1280   | Layout 1 | `798fcc9f4609`  |
| 1276   | Layout 1 | `798fcc9f4609`  |
| 1267   | Layout 1 | `798fcc9f4609`  |
| 1261   | Layout 1 | `798fcc9f4609`  |
| 1256   | Layout 1 | `798fcc9f4609`  |
| 1250   | Layout 1 | `798fcc9f4609`  |
| 1246   | Layout 1 | `798fcc9f4609`  |
| 1239   | No file  | `798fcc9f4609`  |
| 1230   | No file  | `798fcc9f4609`  |
| 1226   | No file  | `798fcc9f4609`  |
| 1220   | No file  | `798fcc9f4609`  |
| 1217   | No file  | `798fcc9f4609`  |
| 1211   | No file  | `798fcc9f4609`  |
| 1210   | No file  | `798fcc9f4609`  |
| 1208   | No file  | `798fcc9f4609`  |
| 1203   | No file  | `798fcc9f4609`  |
| 1197   | No file  | `798fcc9f4609`  |
| 1194   | No file  | `798fcc9f4609`  |
| 1192   | No file  | `798fcc9f4609`  |
| 1187   | No file  | `798fcc9f4609`  |
| 1183   | No file  | `798fcc9f4609`  |
| 1177   | No file  | `798fcc9f4609`  |
| 1173   | No file  | `798fcc9f4609`  |
| 1167   | No file  | `798fcc9f4609`  |
| 1164   | No file  | `798fcc9f4609`  |
| 1156   | No file  | `798fcc9f4609`  |
| 1149   | No file  | `798fcc9f4609`  |
| 1144   | No file  | `798fcc9f4609`  |
| 1137   | No file  | `798fcc9f4609`  |
| 1132   | No file  | `798fcc9f4609`  |
| 1127   | No file  | `798fcc9f4609`  |
| 1122   | No file  | `798fcc9f4609`  |
| 1118   | No file  | `798fcc9f4609`  |
| 1114   | No file  | `798fcc9f4609`  |
| 1109   | No file  | `798fcc9f4609`  |
| 1102   | No file  | `798fcc9f4609`  |
| 1096   | No file  | `798fcc9f4609`  |
| 1088   | No file  | `798fcc9f4609`  |
| 1081   | No file  | `798fcc9f4609`  |
| 1076   | No file  | `798fcc9f4609`  |
| 1069   | No file  | `798fcc9f4609`  |
| 1064   | No file  | `798fcc9f4609`  |
| 1058   | No file  | `798fcc9f4609`  |
| 1051   | No file  | `798fcc9f4609`  |
| 1044   | No file  | `798fcc9f4609`  |
| 1036   | No file  | `798fcc9f4609`  |
| 1026   | No file  | `798fcc9f4609`  |
| 1016   | No file  | `798fcc9f4609`  |
| 1009   | No file  | `798fcc9f4609`  |
| 1005   | No file  | `798fcc9f4609`  |
| 1000   | No file  | `798fcc9f4609`  |
| 998    | No file  | `798fcc9f4609`  |
| 990    | No file  | `798fcc9f4609`  |
| 979    | No file  | `798fcc9f4609`  |
| 972    | No file  | `798fcc9f4609`  |
| 963    | No file  | `798fcc9f4609`  |
| 955    | No file  | `798fcc9f4609`  |
| 946    | No file  | `798fcc9f4609`  |
| 938    | No file  | `798fcc9f4609`  |
| 927    | No file  | `798fcc9f4609`  |
| 911    | No file  | `798fcc9f4609`  |
| 904    | No file  | `798fcc9f4609`  |
| 899    | No file  | `798fcc9f4609`  |
| 894    | No file  | `798fcc9f4609`  |
| 885    | No file  | `798fcc9f4609`  |
| 879    | No file  | `798fcc9f4609`  |
| 872    | No file  | `798fcc9f4609`  |
| 864    | No file  | `798fcc9f4609`  |
| 855    | No file  | `798fcc9f4609`  |
| 853    | No file  | `798fcc9f4609`  |
| 845    | No file  | `798fcc9f4609`  |
| 837    | No file  | `798fcc9f4609`  |
| 829    | No file  | `798fcc9f4609`  |
| 822    | No file  | `798fcc9f4609`  |
| 814    | No file  | `798fcc9f4609`  |
| 805    | No file  | `798fcc9f4609`  |
| 794    | No file  | `798fcc9f4609`  |
| 787    | No file  | `798fcc9f4609`  |
| 780    | No file  | `798fcc9f4609`  |
| 771    | No file  | `798fcc9f4609`  |
| 760    | No file  | `798fcc9f4609`  |
| 748    | No file  | `798fcc9f4609`  |
| 741    | No file  | `798fcc9f4609`  |
| 736    | No file  | `798fcc9f4609`  |
| 731    | No file  | `798fcc9f4609`  |
| 723    | No file  | `798fcc9f4609`  |
| 711    | No file  | `798fcc9f4609`  |
| 707    | No file  | `798fcc9f4609`  |
| 697    | No file  | `798fcc9f4609`  |
| 689    | No file  | `798fcc9f4609`  |
| 683    | No file  | `798fcc9f4609`  |
| 678    | No file  | `798fcc9f4609`  |
| 670    | No file  | `798fcc9f4609`  |
| 661    | No file  | `798fcc9f4609`  |
| 656    | No file  | `798fcc9f4609`  |
| 652    | No file  | `798fcc9f4609`  |
| 643    | No file  | `798fcc9f4609`  |
| 637    | No file  | `798fcc9f4609`  |
| 630    | No file  | `798fcc9f4609`  |
| 627    | No file  | `798fcc9f4609`  |
| 621    | No file  | `798fcc9f4609`  |
| 617    | No file  | `798fcc9f4609`  |
| 615    | No file  | `798fcc9f4609`  |
| 606    | No file  | `798fcc9f4609`  |
| 599    | No file  | `798fcc9f4609`  |
| 592    | No file  | `798fcc9f4609`  |
| 586    | No file  | `798fcc9f4609`  |
| 577    | No file  | `798fcc9f4609`  |
| 569    | No file  | `798fcc9f4609`  |
| 561    | No file  | `798fcc9f4609`  |
| 554    | No file  | `798fcc9f4609`  |
| 542    | No file  | `798fcc9f4609`  |
| 532    | No file  | `798fcc9f4609`  |
| 531    | No file  | `798fcc9f4609`  |
| 526    | No file  | `798fcc9f4609`  |
| 521    | No file  | `798fcc9f4609`  |
| 517    | No file  | `798fcc9f4609`  |
| 510    | No file  | `798fcc9f4609`  |
| 508    | No file  | `798fcc9f4609`  |
| 504    | No file  | `798fcc9f4609`  |
| 497    | No file  | `798fcc9f4609`  |
| 491    | No file  | `798fcc9f4609`  |
| 485    | No file  | `798fcc9f4609`  |
| 478    | No file  | `798fcc9f4609`  |
| 472    | No file  | `798fcc9f4609`  |
| 466    | No file  | `798fcc9f4609`  |
| 457    | No file  | `798fcc9f4609`  |
| 452    | No file  | `798fcc9f4609`  |
| 449    | No file  | `798fcc9f4609`  |
| 435    | No file  | `798fcc9f4609`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field                      | Notes                                                       |
| ------------------- | ------------ | -------------------------- | ----------------------------------------------------------- |
| `+0x00`             | char[4]      | magic                      | ASCII `PABR`                                                |
| `+0x04`             | i32          | start_hour                 | Start hour plus 24 per start day, `1`                       |
| `+0x08`             | i32          | end_hour                   | End hour plus 24 per end day, `5`                           |
| `+0x0C`             | i32          | start_hour_minus_1         | `start_hour` - 1, `0`                                       |
| `+0x10`             | i32          | start_hour_minus_2         | `start_hour` - 2, `-1`                                      |
| `+0x14`             | u16          | start_day                  | `0`                                                         |
| `+0x16`             | f32          | nation_siege_add_hp        | `10000`                                                     |
| `+0x1A`             | u32          | reward_tax_rate_0          | `700000`, 70%                                               |
| `+0x1E`             | u32          | reward_tax_rate_1          | `300000`, 30%                                               |
| `+0x22`             | u32          | revival_point_on_dead      | `1`                                                         |
| `+0x26`             | i64          | revival_cool_time_on_start | `1`                                                         |
| `+0x2E`             | u32          | need_point_for_revival     | `10`                                                        |
| `+0x32`             | u32          | max_revival_count          | `20`                                                        |
| `+0x36`             | u16          | revival_item_drop_key      | `10891`                                                     |
| `+0x38`             | String Table | string_table               | See String Table                                            |
| `string_table+0x00` | u32          | table_start                | Offset of the string table                                  |
| `string_table+0x04` | u32          | zero                       | Always `0`                                                  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Field Names

The `NationSiegeOption` sheet of the version 1784 server datasheets has one
row per service type and nation. The file equals the rows whose
`NationSiegeTime` is `0,1,0,5` (start day, start hour, end day, end hour) in
every field. The first five fields all come from that one cell. The other
names are the columns `NationSiegeAddHP`, `RewardTaxRate_0`,
`RewardTaxRate_1`, `RevivalPointOnDead`, `RevivalCoolTimeOnStart`,
`NeedPointForRevival`, `MaxRevivalCount` and `RevivalItemDropKey`. The
columns `UpgradePerOneMinute` and `UpgradeOffsetByPlayerRatio` are not in the
file.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/siegeoption_tables.py`.

## Open Questions

### The Two Earlier Hours

`start_hour_minus_1` and `start_hour_minus_2` are one and two hours before the
start. The game code that reads them would say what happens then.
