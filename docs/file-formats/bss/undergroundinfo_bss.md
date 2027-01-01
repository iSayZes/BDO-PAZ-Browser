# `undergroundinfo.bss` Format

## Purpose

The drop areas of the server's underground bitmap. A PABR list of
colours. Each row is one colour key of the bitmap, a copy of it and a drop
ID. Only clients 435 to 504 fill the copy and the drop ID, later files have
`0` in both. On client 3482 it holds 29 colours. The version 1784 server sheet notes name what each area drops:
gold bars, ores and muddy water pouches by level, quest items, and
treasure maps for harpoon fishing.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records | Row bytes |
| ------ | -------------- | --------------------- | ----- | ------- | --------- |
| 3      | 2726 and later | `undergroundinfo.bss` | 368   | 29 Row  | 12        |
| 2      | 805 to 2717    | `undergroundinfo.bss` | 310   | 29 Row  | 10        |
| 1      | 435 to 794     | `undergroundinfo.bss` | 284   | 28 Row  | 10        |

| Layout | File                  | Known          | Unknown    |
| ------ | --------------------- | -------------- | ---------- |
| 3      | `undergroundinfo.bss` | 368 B (100.0%) | 0 B (0.0%) |
| 2      | `undergroundinfo.bss` | 310 B (100.0%) | 0 B (0.0%) |
| 1      | `undergroundinfo.bss` | 284 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `30277db4ce31`  |
| 3561   | Layout 3 | `30277db4ce31`  |
| 3537   | Layout 3 | `30277db4ce31`  |
| 3483   | Layout 3 | `30277db4ce31`  |
| 3482   | Layout 3 | `30277db4ce31`  |
| 3474   | Layout 3 | `30277db4ce31`  |
| 3473   | Layout 3 | `30277db4ce31`  |
| 3464   | Layout 3 | `30277db4ce31`  |
| 3458   | Layout 3 | `30277db4ce31`  |
| 3454   | Layout 3 | `30277db4ce31`  |
| 3444   | Layout 3 | `30277db4ce31`  |
| 3435   | Layout 3 | `30277db4ce31`  |
| 3426   | Layout 3 | `30277db4ce31`  |
| 3418   | Layout 3 | `30277db4ce31`  |
| 3412   | Layout 3 | `30277db4ce31`  |
| 3402   | Layout 3 | `30277db4ce31`  |
| 3396   | Layout 3 | `30277db4ce31`  |
| 3387   | Layout 3 | `30277db4ce31`  |
| 3381   | Layout 3 | `30277db4ce31`  |
| 3373   | Layout 3 | `30277db4ce31`  |
| 3364   | Layout 3 | `30277db4ce31`  |
| 3356   | Layout 3 | `30277db4ce31`  |
| 3349   | Layout 3 | `30277db4ce31`  |
| 3342   | Layout 3 | `30277db4ce31`  |
| 3335   | Layout 3 | `30277db4ce31`  |
| 3326   | Layout 3 | `30277db4ce31`  |
| 3321   | Layout 3 | `30277db4ce31`  |
| 3314   | Layout 3 | `30277db4ce31`  |
| 3303   | Layout 3 | `30277db4ce31`  |
| 3302   | Layout 3 | `30277db4ce31`  |
| 3293   | Layout 3 | `30277db4ce31`  |
| 3283   | Layout 3 | `30277db4ce31`  |
| 3275   | Layout 3 | `30277db4ce31`  |
| 3267   | Layout 3 | `30277db4ce31`  |
| 3258   | Layout 3 | `30277db4ce31`  |
| 3251   | Layout 3 | `30277db4ce31`  |
| 3242   | Layout 3 | `30277db4ce31`  |
| 3235   | Layout 3 | `30277db4ce31`  |
| 3229   | Layout 3 | `30277db4ce31`  |
| 3212   | Layout 3 | `30277db4ce31`  |
| 3203   | Layout 3 | `30277db4ce31`  |
| 3193   | Layout 3 | `30277db4ce31`  |
| 3186   | Layout 3 | `30277db4ce31`  |
| 3177   | Layout 3 | `30277db4ce31`  |
| 3169   | Layout 3 | `30277db4ce31`  |
| 3158   | Layout 3 | `30277db4ce31`  |
| 3151   | Layout 3 | `30277db4ce31`  |
| 3144   | Layout 3 | `30277db4ce31`  |
| 3133   | Layout 3 | `30277db4ce31`  |
| 3125   | Layout 3 | `30277db4ce31`  |
| 3118   | Layout 3 | `30277db4ce31`  |
| 3111   | Layout 3 | `30277db4ce31`  |
| 3103   | Layout 3 | `30277db4ce31`  |
| 3095   | Layout 3 | `30277db4ce31`  |
| 3086   | Layout 3 | `30277db4ce31`  |
| 3072   | Layout 3 | `30277db4ce31`  |
| 3062   | Layout 3 | `30277db4ce31`  |
| 3052   | Layout 3 | `30277db4ce31`  |
| 3045   | Layout 3 | `30277db4ce31`  |
| 3037   | Layout 3 | `30277db4ce31`  |
| 3030   | Layout 3 | `30277db4ce31`  |
| 3021   | Layout 3 | `30277db4ce31`  |
| 3012   | Layout 3 | `30277db4ce31`  |
| 3002   | Layout 3 | `30277db4ce31`  |
| 2995   | Layout 3 | `30277db4ce31`  |
| 2987   | Layout 3 | `30277db4ce31`  |
| 2978   | Layout 3 | `30277db4ce31`  |
| 2970   | Layout 3 | `30277db4ce31`  |
| 2959   | Layout 3 | `30277db4ce31`  |
| 2951   | Layout 3 | `30277db4ce31`  |
| 2942   | Layout 3 | `30277db4ce31`  |
| 2935   | Layout 3 | `30277db4ce31`  |
| 2932   | Layout 3 | `30277db4ce31`  |
| 2923   | Layout 3 | `30277db4ce31`  |
| 2919   | Layout 3 | `30277db4ce31`  |
| 2907   | Layout 3 | `30277db4ce31`  |
| 2900   | Layout 3 | `30277db4ce31`  |
| 2891   | Layout 3 | `30277db4ce31`  |
| 2882   | Layout 3 | `30277db4ce31`  |
| 2872   | Layout 3 | `30277db4ce31`  |
| 2863   | Layout 3 | `30277db4ce31`  |
| 2855   | Layout 3 | `30277db4ce31`  |
| 2849   | Layout 3 | `30277db4ce31`  |
| 2844   | Layout 3 | `30277db4ce31`  |
| 2834   | Layout 3 | `30277db4ce31`  |
| 2825   | Layout 3 | `30277db4ce31`  |
| 2819   | Layout 3 | `30277db4ce31`  |
| 2811   | Layout 3 | `30277db4ce31`  |
| 2803   | Layout 3 | `30277db4ce31`  |
| 2794   | Layout 3 | `30277db4ce31`  |
| 2783   | Layout 3 | `30277db4ce31`  |
| 2774   | Layout 3 | `30277db4ce31`  |
| 2765   | Layout 3 | `30277db4ce31`  |
| 2756   | Layout 3 | `30277db4ce31`  |
| 2750   | Layout 3 | `30277db4ce31`  |
| 2743   | Layout 3 | `30277db4ce31`  |
| 2736   | Layout 3 | `30277db4ce31`  |
| 2726   | Layout 3 | `30277db4ce31`  |
| 2717   | Layout 2 | `30277db4ce31`  |
| 2709   | Layout 2 | `30277db4ce31`  |
| 2703   | Layout 2 | `30277db4ce31`  |
| 2695   | Layout 2 | `30277db4ce31`  |
| 2684   | Layout 2 | `30277db4ce31`  |
| 2672   | Layout 2 | `30277db4ce31`  |
| 2665   | Layout 2 | `30277db4ce31`  |
| 2657   | Layout 2 | `30277db4ce31`  |
| 2649   | Layout 2 | `30277db4ce31`  |
| 2644   | Layout 2 | `30277db4ce31`  |
| 2637   | Layout 2 | `30277db4ce31`  |
| 2629   | Layout 2 | `30277db4ce31`  |
| 2619   | Layout 2 | `30277db4ce31`  |
| 2612   | Layout 2 | `30277db4ce31`  |
| 2606   | Layout 2 | `30277db4ce31`  |
| 2602   | Layout 2 | `30277db4ce31`  |
| 2601   | Layout 2 | `30277db4ce31`  |
| 2592   | Layout 2 | `30277db4ce31`  |
| 2583   | Layout 2 | `30277db4ce31`  |
| 2575   | Layout 2 | `30277db4ce31`  |
| 2567   | Layout 2 | `30277db4ce31`  |
| 2560   | Layout 2 | `30277db4ce31`  |
| 2553   | Layout 2 | `30277db4ce31`  |
| 2545   | Layout 2 | `30277db4ce31`  |
| 2538   | Layout 2 | `30277db4ce31`  |
| 2529   | Layout 2 | `30277db4ce31`  |
| 2519   | Layout 2 | `30277db4ce31`  |
| 2513   | Layout 2 | `30277db4ce31`  |
| 2510   | Layout 2 | `30277db4ce31`  |
| 2507   | Layout 2 | `30277db4ce31`  |
| 2503   | Layout 2 | `30277db4ce31`  |
| 2498   | Layout 2 | `30277db4ce31`  |
| 2492   | Layout 2 | `30277db4ce31`  |
| 2487   | Layout 2 | `30277db4ce31`  |
| 2480   | Layout 2 | `30277db4ce31`  |
| 2474   | Layout 2 | `30277db4ce31`  |
| 2468   | Layout 2 | `30277db4ce31`  |
| 2460   | Layout 2 | `30277db4ce31`  |
| 2453   | Layout 2 | `30277db4ce31`  |
| 2444   | Layout 2 | `30277db4ce31`  |
| 2438   | Layout 2 | `30277db4ce31`  |
| 2434   | Layout 2 | `30277db4ce31`  |
| 2429   | Layout 2 | `30277db4ce31`  |
| 2421   | Layout 2 | `30277db4ce31`  |
| 2414   | Layout 2 | `30277db4ce31`  |
| 2407   | Layout 2 | `30277db4ce31`  |
| 2401   | Layout 2 | `30277db4ce31`  |
| 2397   | Layout 2 | `30277db4ce31`  |
| 2393   | Layout 2 | `30277db4ce31`  |
| 2384   | Layout 2 | `30277db4ce31`  |
| 2378   | Layout 2 | `30277db4ce31`  |
| 2372   | Layout 2 | `30277db4ce31`  |
| 2358   | Layout 2 | `30277db4ce31`  |
| 2352   | Layout 2 | `30277db4ce31`  |
| 2347   | Layout 2 | `30277db4ce31`  |
| 2343   | Layout 2 | `30277db4ce31`  |
| 2335   | Layout 2 | `30277db4ce31`  |
| 2327   | Layout 2 | `30277db4ce31`  |
| 2324   | Layout 2 | `30277db4ce31`  |
| 2319   | Layout 2 | `30277db4ce31`  |
| 2313   | Layout 2 | `30277db4ce31`  |
| 2308   | Layout 2 | `30277db4ce31`  |
| 2302   | Layout 2 | `30277db4ce31`  |
| 2295   | Layout 2 | `30277db4ce31`  |
| 2290   | Layout 2 | `30277db4ce31`  |
| 2284   | Layout 2 | `30277db4ce31`  |
| 2276   | Layout 2 | `30277db4ce31`  |
| 2269   | Layout 2 | `30277db4ce31`  |
| 2259   | Layout 2 | `30277db4ce31`  |
| 2250   | Layout 2 | `30277db4ce31`  |
| 2243   | Layout 2 | `30277db4ce31`  |
| 2235   | Layout 2 | `30277db4ce31`  |
| 2229   | Layout 2 | `30277db4ce31`  |
| 2224   | Layout 2 | `30277db4ce31`  |
| 2218   | Layout 2 | `30277db4ce31`  |
| 2215   | Layout 2 | `30277db4ce31`  |
| 2207   | Layout 2 | `30277db4ce31`  |
| 2203   | Layout 2 | `30277db4ce31`  |
| 2196   | Layout 2 | `30277db4ce31`  |
| 2192   | Layout 2 | `30277db4ce31`  |
| 2189   | Layout 2 | `30277db4ce31`  |
| 2183   | Layout 2 | `30277db4ce31`  |
| 2179   | Layout 2 | `30277db4ce31`  |
| 2171   | Layout 2 | `30277db4ce31`  |
| 2163   | Layout 2 | `30277db4ce31`  |
| 2156   | Layout 2 | `30277db4ce31`  |
| 2151   | Layout 2 | `30277db4ce31`  |
| 2147   | Layout 2 | `30277db4ce31`  |
| 2142   | Layout 2 | `30277db4ce31`  |
| 2138   | Layout 2 | `30277db4ce31`  |
| 2134   | Layout 2 | `30277db4ce31`  |
| 2130   | Layout 2 | `30277db4ce31`  |
| 2122   | Layout 2 | `30277db4ce31`  |
| 2107   | Layout 2 | `30277db4ce31`  |
| 2098   | Layout 2 | `30277db4ce31`  |
| 2089   | Layout 2 | `30277db4ce31`  |
| 2081   | Layout 2 | `30277db4ce31`  |
| 2073   | Layout 2 | `30277db4ce31`  |
| 2067   | Layout 2 | `30277db4ce31`  |
| 2063   | Layout 2 | `30277db4ce31`  |
| 2059   | Layout 2 | `30277db4ce31`  |
| 2052   | Layout 2 | `30277db4ce31`  |
| 2044   | Layout 2 | `30277db4ce31`  |
| 2039   | Layout 2 | `30277db4ce31`  |
| 2032   | Layout 2 | `30277db4ce31`  |
| 2025   | Layout 2 | `30277db4ce31`  |
| 2011   | Layout 2 | `30277db4ce31`  |
| 2005   | Layout 2 | `30277db4ce31`  |
| 2000   | Layout 2 | `30277db4ce31`  |
| 1996   | Layout 2 | `30277db4ce31`  |
| 1991   | Layout 2 | `30277db4ce31`  |
| 1985   | Layout 2 | `30277db4ce31`  |
| 1980   | Layout 2 | `30277db4ce31`  |
| 1969   | Layout 2 | `30277db4ce31`  |
| 1964   | Layout 2 | `30277db4ce31`  |
| 1958   | Layout 2 | `30277db4ce31`  |
| 1950   | Layout 2 | `30277db4ce31`  |
| 1945   | Layout 2 | `30277db4ce31`  |
| 1937   | Layout 2 | `30277db4ce31`  |
| 1933   | Layout 2 | `30277db4ce31`  |
| 1927   | Layout 2 | `30277db4ce31`  |
| 1921   | Layout 2 | `30277db4ce31`  |
| 1914   | Layout 2 | `30277db4ce31`  |
| 1908   | Layout 2 | `30277db4ce31`  |
| 1897   | Layout 2 | `30277db4ce31`  |
| 1892   | Layout 2 | `30277db4ce31`  |
| 1886   | Layout 2 | `30277db4ce31`  |
| 1881   | Layout 2 | `30277db4ce31`  |
| 1871   | Layout 2 | `30277db4ce31`  |
| 1866   | Layout 2 | `30277db4ce31`  |
| 1862   | Layout 2 | `30277db4ce31`  |
| 1854   | Layout 2 | `30277db4ce31`  |
| 1846   | Layout 2 | `30277db4ce31`  |
| 1838   | Layout 2 | `30277db4ce31`  |
| 1832   | Layout 2 | `30277db4ce31`  |
| 1826   | Layout 2 | `30277db4ce31`  |
| 1822   | Layout 2 | `30277db4ce31`  |
| 1818   | Layout 2 | `30277db4ce31`  |
| 1804   | Layout 2 | `30277db4ce31`  |
| 1794   | Layout 2 | `30277db4ce31`  |
| 1790   | Layout 2 | `30277db4ce31`  |
| 1784   | Layout 2 | `30277db4ce31`  |
| 1774   | Layout 2 | `30277db4ce31`  |
| 1771   | Layout 2 | `30277db4ce31`  |
| 1762   | Layout 2 | `30277db4ce31`  |
| 1759   | Layout 2 | `30277db4ce31`  |
| 1754   | Layout 2 | `30277db4ce31`  |
| 1749   | Layout 2 | `30277db4ce31`  |
| 1743   | Layout 2 | `30277db4ce31`  |
| 1737   | Layout 2 | `30277db4ce31`  |
| 1731   | Layout 2 | `30277db4ce31`  |
| 1725   | Layout 2 | `30277db4ce31`  |
| 1717   | Layout 2 | `30277db4ce31`  |
| 1710   | Layout 2 | `30277db4ce31`  |
| 1704   | Layout 2 | `30277db4ce31`  |
| 1698   | Layout 2 | `30277db4ce31`  |
| 1690   | Layout 2 | `30277db4ce31`  |
| 1685   | Layout 2 | `30277db4ce31`  |
| 1680   | Layout 2 | `30277db4ce31`  |
| 1674   | Layout 2 | `30277db4ce31`  |
| 1668   | Layout 2 | `30277db4ce31`  |
| 1659   | Layout 2 | `30277db4ce31`  |
| 1649   | Layout 2 | `30277db4ce31`  |
| 1642   | Layout 2 | `30277db4ce31`  |
| 1636   | Layout 2 | `30277db4ce31`  |
| 1628   | Layout 2 | `30277db4ce31`  |
| 1622   | Layout 2 | `30277db4ce31`  |
| 1614   | Layout 2 | `30277db4ce31`  |
| 1608   | Layout 2 | `30277db4ce31`  |
| 1602   | Layout 2 | `30277db4ce31`  |
| 1598   | Layout 2 | `30277db4ce31`  |
| 1594   | Layout 2 | `30277db4ce31`  |
| 1590   | Layout 2 | `30277db4ce31`  |
| 1587   | Layout 2 | `30277db4ce31`  |
| 1584   | Layout 2 | `30277db4ce31`  |
| 1579   | Layout 2 | `30277db4ce31`  |
| 1572   | Layout 2 | `30277db4ce31`  |
| 1565   | Layout 2 | `30277db4ce31`  |
| 1559   | Layout 2 | `30277db4ce31`  |
| 1554   | Layout 2 | `30277db4ce31`  |
| 1547   | Layout 2 | `30277db4ce31`  |
| 1537   | Layout 2 | `30277db4ce31`  |
| 1529   | Layout 2 | `30277db4ce31`  |
| 1524   | Layout 2 | `30277db4ce31`  |
| 1519   | Layout 2 | `30277db4ce31`  |
| 1509   | Layout 2 | `30277db4ce31`  |
| 1506   | Layout 2 | `30277db4ce31`  |
| 1504   | Layout 2 | `30277db4ce31`  |
| 1500   | Layout 2 | `30277db4ce31`  |
| 1493   | Layout 2 | `30277db4ce31`  |
| 1489   | Layout 2 | `30277db4ce31`  |
| 1485   | Layout 2 | `30277db4ce31`  |
| 1481   | Layout 2 | `30277db4ce31`  |
| 1474   | Layout 2 | `30277db4ce31`  |
| 1466   | Layout 2 | `30277db4ce31`  |
| 1462   | Layout 2 | `30277db4ce31`  |
| 1459   | Layout 2 | `30277db4ce31`  |
| 1453   | Layout 2 | `30277db4ce31`  |
| 1450   | Layout 2 | `30277db4ce31`  |
| 1445   | Layout 2 | `30277db4ce31`  |
| 1439   | Layout 2 | `30277db4ce31`  |
| 1433   | Layout 2 | `30277db4ce31`  |
| 1430   | Layout 2 | `30277db4ce31`  |
| 1426   | Layout 2 | `30277db4ce31`  |
| 1421   | Layout 2 | `30277db4ce31`  |
| 1417   | Layout 2 | `30277db4ce31`  |
| 1416   | Layout 2 | `30277db4ce31`  |
| 1409   | Layout 2 | `30277db4ce31`  |
| 1405   | Layout 2 | `30277db4ce31`  |
| 1401   | Layout 2 | `30277db4ce31`  |
| 1396   | Layout 2 | `30277db4ce31`  |
| 1391   | Layout 2 | `30277db4ce31`  |
| 1390   | Layout 2 | `30277db4ce31`  |
| 1386   | Layout 2 | `30277db4ce31`  |
| 1381   | Layout 2 | `30277db4ce31`  |
| 1379   | Layout 2 | `30277db4ce31`  |
| 1372   | Layout 2 | `30277db4ce31`  |
| 1366   | Layout 2 | `30277db4ce31`  |
| 1364   | Layout 2 | `30277db4ce31`  |
| 1363   | Layout 2 | `30277db4ce31`  |
| 1360   | Layout 2 | `30277db4ce31`  |
| 1358   | Layout 2 | `30277db4ce31`  |
| 1355   | Layout 2 | `30277db4ce31`  |
| 1351   | Layout 2 | `30277db4ce31`  |
| 1348   | Layout 2 | `30277db4ce31`  |
| 1346   | Layout 2 | `30277db4ce31`  |
| 1341   | Layout 2 | `30277db4ce31`  |
| 1340   | Layout 2 | `30277db4ce31`  |
| 1338   | Layout 2 | `30277db4ce31`  |
| 1335   | Layout 2 | `30277db4ce31`  |
| 1333   | Layout 2 | `30277db4ce31`  |
| 1329   | Layout 2 | `30277db4ce31`  |
| 1327   | Layout 2 | `30277db4ce31`  |
| 1324   | Layout 2 | `30277db4ce31`  |
| 1321   | Layout 2 | `30277db4ce31`  |
| 1319   | Layout 2 | `30277db4ce31`  |
| 1318   | Layout 2 | `30277db4ce31`  |
| 1316   | Layout 2 | `30277db4ce31`  |
| 1313   | Layout 2 | `30277db4ce31`  |
| 1311   | Layout 2 | `30277db4ce31`  |
| 1309   | Layout 2 | `30277db4ce31`  |
| 1304   | Layout 2 | `30277db4ce31`  |
| 1292   | Layout 2 | `30277db4ce31`  |
| 1286   | Layout 2 | `30277db4ce31`  |
| 1280   | Layout 2 | `30277db4ce31`  |
| 1276   | Layout 2 | `30277db4ce31`  |
| 1267   | Layout 2 | `30277db4ce31`  |
| 1261   | Layout 2 | `30277db4ce31`  |
| 1256   | Layout 2 | `30277db4ce31`  |
| 1250   | Layout 2 | `30277db4ce31`  |
| 1246   | Layout 2 | `30277db4ce31`  |
| 1239   | Layout 2 | `30277db4ce31`  |
| 1230   | Layout 2 | `30277db4ce31`  |
| 1226   | Layout 2 | `30277db4ce31`  |
| 1220   | Layout 2 | `30277db4ce31`  |
| 1217   | Layout 2 | `30277db4ce31`  |
| 1211   | Layout 2 | `30277db4ce31`  |
| 1210   | Layout 2 | `30277db4ce31`  |
| 1208   | Layout 2 | `30277db4ce31`  |
| 1203   | Layout 2 | `30277db4ce31`  |
| 1197   | Layout 2 | `30277db4ce31`  |
| 1194   | Layout 2 | `30277db4ce31`  |
| 1192   | Layout 2 | `30277db4ce31`  |
| 1187   | Layout 2 | `30277db4ce31`  |
| 1183   | Layout 2 | `30277db4ce31`  |
| 1177   | Layout 2 | `30277db4ce31`  |
| 1173   | Layout 2 | `30277db4ce31`  |
| 1167   | Layout 2 | `30277db4ce31`  |
| 1164   | Layout 2 | `30277db4ce31`  |
| 1156   | Layout 2 | `30277db4ce31`  |
| 1149   | Layout 2 | `30277db4ce31`  |
| 1144   | Layout 2 | `30277db4ce31`  |
| 1137   | Layout 2 | `30277db4ce31`  |
| 1132   | Layout 2 | `30277db4ce31`  |
| 1127   | Layout 2 | `30277db4ce31`  |
| 1122   | Layout 2 | `30277db4ce31`  |
| 1118   | Layout 2 | `30277db4ce31`  |
| 1114   | Layout 2 | `30277db4ce31`  |
| 1109   | Layout 2 | `30277db4ce31`  |
| 1102   | Layout 2 | `30277db4ce31`  |
| 1096   | Layout 2 | `30277db4ce31`  |
| 1088   | Layout 2 | `30277db4ce31`  |
| 1081   | Layout 2 | `30277db4ce31`  |
| 1076   | Layout 2 | `30277db4ce31`  |
| 1069   | Layout 2 | `30277db4ce31`  |
| 1064   | Layout 2 | `30277db4ce31`  |
| 1058   | Layout 2 | `30277db4ce31`  |
| 1051   | Layout 2 | `30277db4ce31`  |
| 1044   | Layout 2 | `30277db4ce31`  |
| 1036   | Layout 2 | `30277db4ce31`  |
| 1026   | Layout 2 | `30277db4ce31`  |
| 1016   | Layout 2 | `30277db4ce31`  |
| 1009   | Layout 2 | `30277db4ce31`  |
| 1005   | Layout 2 | `30277db4ce31`  |
| 1000   | Layout 2 | `30277db4ce31`  |
| 998    | Layout 2 | `30277db4ce31`  |
| 990    | Layout 2 | `30277db4ce31`  |
| 979    | Layout 2 | `30277db4ce31`  |
| 972    | Layout 2 | `30277db4ce31`  |
| 963    | Layout 2 | `30277db4ce31`  |
| 955    | Layout 2 | `30277db4ce31`  |
| 946    | Layout 2 | `30277db4ce31`  |
| 938    | Layout 2 | `30277db4ce31`  |
| 927    | Layout 2 | `30277db4ce31`  |
| 911    | Layout 2 | `30277db4ce31`  |
| 904    | Layout 2 | `30277db4ce31`  |
| 899    | Layout 2 | `30277db4ce31`  |
| 894    | Layout 2 | `30277db4ce31`  |
| 885    | Layout 2 | `30277db4ce31`  |
| 879    | Layout 2 | `30277db4ce31`  |
| 872    | Layout 2 | `30277db4ce31`  |
| 864    | Layout 2 | `30277db4ce31`  |
| 855    | Layout 2 | `30277db4ce31`  |
| 853    | Layout 2 | `30277db4ce31`  |
| 845    | Layout 2 | `30277db4ce31`  |
| 837    | Layout 2 | `30277db4ce31`  |
| 829    | Layout 2 | `30277db4ce31`  |
| 822    | Layout 2 | `30277db4ce31`  |
| 814    | Layout 2 | `30277db4ce31`  |
| 805    | Layout 2 | `30277db4ce31`  |
| 794    | Layout 1 | `30277db4ce31`  |
| 787    | Layout 1 | `30277db4ce31`  |
| 780    | Layout 1 | `30277db4ce31`  |
| 771    | Layout 1 | `30277db4ce31`  |
| 760    | Layout 1 | `30277db4ce31`  |
| 748    | Layout 1 | `30277db4ce31`  |
| 741    | Layout 1 | `30277db4ce31`  |
| 736    | Layout 1 | `30277db4ce31`  |
| 731    | Layout 1 | `30277db4ce31`  |
| 723    | Layout 1 | `30277db4ce31`  |
| 711    | Layout 1 | `30277db4ce31`  |
| 707    | Layout 1 | `30277db4ce31`  |
| 697    | Layout 1 | `30277db4ce31`  |
| 689    | Layout 1 | `30277db4ce31`  |
| 683    | Layout 1 | `30277db4ce31`  |
| 678    | Layout 1 | `30277db4ce31`  |
| 670    | Layout 1 | `30277db4ce31`  |
| 661    | Layout 1 | `30277db4ce31`  |
| 656    | Layout 1 | `30277db4ce31`  |
| 652    | Layout 1 | `30277db4ce31`  |
| 643    | Layout 1 | `30277db4ce31`  |
| 637    | Layout 1 | `30277db4ce31`  |
| 630    | Layout 1 | `30277db4ce31`  |
| 627    | Layout 1 | `30277db4ce31`  |
| 621    | Layout 1 | `30277db4ce31`  |
| 617    | Layout 1 | `30277db4ce31`  |
| 615    | Layout 1 | `30277db4ce31`  |
| 606    | Layout 1 | `30277db4ce31`  |
| 599    | Layout 1 | `30277db4ce31`  |
| 592    | Layout 1 | `30277db4ce31`  |
| 586    | Layout 1 | `30277db4ce31`  |
| 577    | Layout 1 | `30277db4ce31`  |
| 569    | Layout 1 | `30277db4ce31`  |
| 561    | Layout 1 | `30277db4ce31`  |
| 554    | Layout 1 | `30277db4ce31`  |
| 542    | Layout 1 | `30277db4ce31`  |
| 532    | Layout 1 | `30277db4ce31`  |
| 531    | Layout 1 | `30277db4ce31`  |
| 526    | Layout 1 | `30277db4ce31`  |
| 521    | Layout 1 | `30277db4ce31`  |
| 517    | Layout 1 | `30277db4ce31`  |
| 510    | Layout 1 | `30277db4ce31`  |
| 508    | Layout 1 | `30277db4ce31`  |
| 504    | Layout 1 | `30277db4ce31`  |
| 497    | Layout 1 | `30277db4ce31`  |
| 491    | Layout 1 | `30277db4ce31`  |
| 485    | Layout 1 | `30277db4ce31`  |
| 478    | Layout 1 | `30277db4ce31`  |
| 472    | Layout 1 | `30277db4ce31`  |
| 466    | Layout 1 | `30277db4ce31`  |
| 457    | Layout 1 | `30277db4ce31`  |
| 452    | Layout 1 | `30277db4ce31`  |
| 449    | Layout 1 | `30277db4ce31`  |
| 435    | Layout 1 | `30277db4ce31`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Shared Layout

Same layout as [`waterinfo.bss`](waterinfo_bss.md), read by the same
handler: a PABR u32 count of rows, each a u32 `color_key`, a u32
`color_key_dup` and a u32 `drop_id` (u16 on older layouts), then the string
table and the trailer. Clients up to 794 have no PABR magic, string table or
trailer.

## Colours

The `Underground_Table` sheet of the version 1784 server workbook
`datasheet_regiondatatable.xlsm` has 29 rows with a note each. `color_key`
as `rrggbb`, grouped by the sheet note (client 1784):

| `color_key`                                                          | Sheet note                                                                      |
| -------------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| `649664`, `643c3c`, `5050c8`                                         | `레벨1`, `레벨2 드랍`, `레벨3 드랍` (levels 1 to 3): gold bars, ores, muddy water pouches |
| `fac8c8`                                                             | `발렌시아 전역` (all of Valencia): the same drops                                     |
| `000064`                                                             | `기본` (default): muddy water pouch                                               |
| `c80a0a`, `c80b0b`, `c80c0c`, `c87878`                               | `의뢰용` (for quests): one drop item each                                          |
| `c87896`                                                             | `북미 트레져 헌터용` (NA treasure hunter)                                               |
| `f42c01` to `f42c0a`                                                 | `작살낚시 전용 보물 지도 #1` to `#10` (treasure maps for harpoon fishing only)            |
| `2bffee`, `93fff7`, `65fff3`, `4cfff1`, `16ffec`, `00ffea`, `3affef` | `이벤트 의뢰용 # 1` to `# 7` (for event quests)                                       |
| `003232`                                                             | `히스트리아 의뢰용` (for the Hystria quest)                                             |
| `983535`                                                             | `아르티니 승급 의뢰용` (for the Artini promotion quest)                                  |

## Field Names

The `Underground_Table` sheet of the version 1784 server datasheets has the
columns `R`, `G`, `B` and `DropID`. All 29 of 29 file colours on clients
1784 and 3482 are sheet rows, and the file order is not the sheet order. The
2016 `gc::UndergroundInfoManager` holds the same `gc::BitmapDropInfo` rows
as `gc::WaterInfoManager`, keyed by `_colorKey`; the names follow
[`waterinfo.bss`](waterinfo_bss.md). On clients 435 and 504 the file holds
20 colours, each with the colour copy and a `drop_id` that equals the version
1784 server sheet's `DropID` on 20 of 20 rows. The `Underground_Table` of the
version 519 server emulator has 28 of the 29 colours; `983535` is not there.

## Notes

- On clients 606, 794, 1784 and 3482 every byte after the colour is `0`,
  where the version 1784 server sheet has drop IDs `10060` to `10077` and `10881`
  to `10890`, as in `waterinfo.bss`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/server_tables.py`,
  `color_key` as `rrggbb`. It reads every layout, trying first the one
  whose Versions range holds the client.
