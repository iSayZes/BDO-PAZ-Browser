# `playercharacterstatic.bss` Format

## Purpose

The player characters: a u32 count after the PABR magic, then one
`characterstatic.dbss` key per character. On client 3482 the 106 keys are
the classes `1` to `47` (Warrior `1`), `201` to `214` (`Warrior_TEST`,
Tamer, Musa, Valkyrie, Guardian and others), the mercenaries `521`, `523`
to `528` and `536`, and the 37 keys `39831` to `39867` named `집사 PC-<class>`. Client
1784 lists 104 keys, with `65001` to `65050` where client 3482 has the
`398xx` keys.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------- | ----- | -------------- | --------- |
| 2      | 3561 and later | `playercharacterstatic.bss` | 592   | 1 String Table | 4         |
| 1      | 1319 to 3537   | `playercharacterstatic.bss` | 306   | 1 String Table | 4         |

| Layout | File                        | Known          | Unknown    |
| ------ | --------------------------- | -------------- | ---------- |
| 2      | `playercharacterstatic.bss` | 592 B (100.0%) | 0 B (0.0%) |
| 1      | `playercharacterstatic.bss` | 306 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `7894949a590a`  |
| 3561   | Layout 2 | `7894949a590a`  |
| 3537   | Layout 1 | `7894949a590a`  |
| 3483   | Layout 1 | `7894949a590a`  |
| 3482   | Layout 1 | `7894949a590a`  |
| 3474   | Layout 1 | `7894949a590a`  |
| 3473   | Layout 1 | `7894949a590a`  |
| 3464   | Layout 1 | `7894949a590a`  |
| 3458   | Layout 1 | `7894949a590a`  |
| 3454   | Layout 1 | `7894949a590a`  |
| 3444   | Layout 1 | `7894949a590a`  |
| 3435   | Layout 1 | `7894949a590a`  |
| 3426   | Layout 1 | `7894949a590a`  |
| 3418   | Layout 1 | `7894949a590a`  |
| 3412   | Layout 1 | `7894949a590a`  |
| 3402   | Layout 1 | `7894949a590a`  |
| 3396   | Layout 1 | `7894949a590a`  |
| 3387   | Layout 1 | `7894949a590a`  |
| 3381   | Layout 1 | `7894949a590a`  |
| 3373   | Layout 1 | `7894949a590a`  |
| 3364   | Layout 1 | `7894949a590a`  |
| 3356   | Layout 1 | `7894949a590a`  |
| 3349   | Layout 1 | `7894949a590a`  |
| 3342   | Layout 1 | `7894949a590a`  |
| 3335   | Layout 1 | `7894949a590a`  |
| 3326   | Layout 1 | `7894949a590a`  |
| 3321   | Layout 1 | `7894949a590a`  |
| 3314   | Layout 1 | `7894949a590a`  |
| 3303   | Layout 1 | `7894949a590a`  |
| 3302   | Layout 1 | `7894949a590a`  |
| 3293   | Layout 1 | `7894949a590a`  |
| 3283   | Layout 1 | `7894949a590a`  |
| 3275   | Layout 1 | `7894949a590a`  |
| 3267   | Layout 1 | `7894949a590a`  |
| 3258   | Layout 1 | `7894949a590a`  |
| 3251   | Layout 1 | `7894949a590a`  |
| 3242   | Layout 1 | `7894949a590a`  |
| 3235   | Layout 1 | `7894949a590a`  |
| 3229   | Layout 1 | `7894949a590a`  |
| 3212   | Layout 1 | `7894949a590a`  |
| 3203   | Layout 1 | `7894949a590a`  |
| 3193   | Layout 1 | `7894949a590a`  |
| 3186   | Layout 1 | `7894949a590a`  |
| 3177   | Layout 1 | `7894949a590a`  |
| 3169   | Layout 1 | `7894949a590a`  |
| 3158   | Layout 1 | `7894949a590a`  |
| 3151   | Layout 1 | `7894949a590a`  |
| 3144   | Layout 1 | `7894949a590a`  |
| 3133   | Layout 1 | `7894949a590a`  |
| 3125   | Layout 1 | `7894949a590a`  |
| 3118   | Layout 1 | `7894949a590a`  |
| 3111   | Layout 1 | `7894949a590a`  |
| 3103   | Layout 1 | `7894949a590a`  |
| 3095   | Layout 1 | `7894949a590a`  |
| 3086   | Layout 1 | `7894949a590a`  |
| 3072   | Layout 1 | `7894949a590a`  |
| 3062   | Layout 1 | `7894949a590a`  |
| 3052   | Layout 1 | `7894949a590a`  |
| 3045   | Layout 1 | `7894949a590a`  |
| 3037   | Layout 1 | `7894949a590a`  |
| 3030   | Layout 1 | `7894949a590a`  |
| 3021   | Layout 1 | `7894949a590a`  |
| 3012   | Layout 1 | `7894949a590a`  |
| 3002   | Layout 1 | `7894949a590a`  |
| 2995   | Layout 1 | `7894949a590a`  |
| 2987   | Layout 1 | `7894949a590a`  |
| 2978   | Layout 1 | `7894949a590a`  |
| 2970   | Layout 1 | `7894949a590a`  |
| 2959   | Layout 1 | `7894949a590a`  |
| 2951   | Layout 1 | `7894949a590a`  |
| 2942   | Layout 1 | `7894949a590a`  |
| 2935   | Layout 1 | `7894949a590a`  |
| 2932   | Layout 1 | `7894949a590a`  |
| 2923   | Layout 1 | `7894949a590a`  |
| 2919   | Layout 1 | `7894949a590a`  |
| 2907   | Layout 1 | `7894949a590a`  |
| 2900   | Layout 1 | `7894949a590a`  |
| 2891   | Layout 1 | `7894949a590a`  |
| 2882   | Layout 1 | `7894949a590a`  |
| 2872   | Layout 1 | `7894949a590a`  |
| 2863   | Layout 1 | `7894949a590a`  |
| 2855   | Layout 1 | `7894949a590a`  |
| 2849   | Layout 1 | `7894949a590a`  |
| 2844   | Layout 1 | `7894949a590a`  |
| 2834   | Layout 1 | `7894949a590a`  |
| 2825   | Layout 1 | `7894949a590a`  |
| 2819   | Layout 1 | `7894949a590a`  |
| 2811   | Layout 1 | `7894949a590a`  |
| 2803   | Layout 1 | `7894949a590a`  |
| 2794   | Layout 1 | `7894949a590a`  |
| 2783   | Layout 1 | `7894949a590a`  |
| 2774   | Layout 1 | `7894949a590a`  |
| 2765   | Layout 1 | `7894949a590a`  |
| 2756   | Layout 1 | `7894949a590a`  |
| 2750   | Layout 1 | `7894949a590a`  |
| 2743   | Layout 1 | `7894949a590a`  |
| 2736   | Layout 1 | `7894949a590a`  |
| 2726   | Layout 1 | `7894949a590a`  |
| 2717   | Layout 1 | `7894949a590a`  |
| 2709   | Layout 1 | `7894949a590a`  |
| 2703   | Layout 1 | `7894949a590a`  |
| 2695   | Layout 1 | `7894949a590a`  |
| 2684   | Layout 1 | `7894949a590a`  |
| 2672   | Layout 1 | `7894949a590a`  |
| 2665   | Layout 1 | `7894949a590a`  |
| 2657   | Layout 1 | `7894949a590a`  |
| 2649   | Layout 1 | `7894949a590a`  |
| 2644   | Layout 1 | `7894949a590a`  |
| 2637   | Layout 1 | `7894949a590a`  |
| 2629   | Layout 1 | `7894949a590a`  |
| 2619   | Layout 1 | `7894949a590a`  |
| 2612   | Layout 1 | `7894949a590a`  |
| 2606   | Layout 1 | `7894949a590a`  |
| 2602   | Layout 1 | `7894949a590a`  |
| 2601   | Layout 1 | `7894949a590a`  |
| 2592   | Layout 1 | `7894949a590a`  |
| 2583   | Layout 1 | `7894949a590a`  |
| 2575   | Layout 1 | `7894949a590a`  |
| 2567   | Layout 1 | `7894949a590a`  |
| 2560   | Layout 1 | `7894949a590a`  |
| 2553   | Layout 1 | `7894949a590a`  |
| 2545   | Layout 1 | `7894949a590a`  |
| 2538   | Layout 1 | `7894949a590a`  |
| 2529   | Layout 1 | `7894949a590a`  |
| 2519   | Layout 1 | `7894949a590a`  |
| 2513   | Layout 1 | `7894949a590a`  |
| 2510   | Layout 1 | `7894949a590a`  |
| 2507   | Layout 1 | `7894949a590a`  |
| 2503   | Layout 1 | `7894949a590a`  |
| 2498   | Layout 1 | `7894949a590a`  |
| 2492   | Layout 1 | `7894949a590a`  |
| 2487   | Layout 1 | `7894949a590a`  |
| 2480   | Layout 1 | `7894949a590a`  |
| 2474   | Layout 1 | `7894949a590a`  |
| 2468   | Layout 1 | `7894949a590a`  |
| 2460   | Layout 1 | `7894949a590a`  |
| 2453   | Layout 1 | `7894949a590a`  |
| 2444   | Layout 1 | `7894949a590a`  |
| 2438   | Layout 1 | `7894949a590a`  |
| 2434   | Layout 1 | `7894949a590a`  |
| 2429   | Layout 1 | `7894949a590a`  |
| 2421   | Layout 1 | `7894949a590a`  |
| 2414   | Layout 1 | `7894949a590a`  |
| 2407   | Layout 1 | `7894949a590a`  |
| 2401   | Layout 1 | `7894949a590a`  |
| 2397   | Layout 1 | `7894949a590a`  |
| 2393   | Layout 1 | `7894949a590a`  |
| 2384   | Layout 1 | `7894949a590a`  |
| 2378   | Layout 1 | `7894949a590a`  |
| 2372   | Layout 1 | `7894949a590a`  |
| 2358   | Layout 1 | `7894949a590a`  |
| 2352   | Layout 1 | `7894949a590a`  |
| 2347   | Layout 1 | `7894949a590a`  |
| 2343   | Layout 1 | `7894949a590a`  |
| 2335   | Layout 1 | `7894949a590a`  |
| 2327   | Layout 1 | `7894949a590a`  |
| 2324   | Layout 1 | `7894949a590a`  |
| 2319   | Layout 1 | `7894949a590a`  |
| 2313   | Layout 1 | `7894949a590a`  |
| 2308   | Layout 1 | `7894949a590a`  |
| 2302   | Layout 1 | `7894949a590a`  |
| 2295   | Layout 1 | `7894949a590a`  |
| 2290   | Layout 1 | `7894949a590a`  |
| 2284   | Layout 1 | `7894949a590a`  |
| 2276   | Layout 1 | `7894949a590a`  |
| 2269   | Layout 1 | `7894949a590a`  |
| 2259   | Layout 1 | `7894949a590a`  |
| 2250   | Layout 1 | `7894949a590a`  |
| 2243   | Layout 1 | `7894949a590a`  |
| 2235   | Layout 1 | `7894949a590a`  |
| 2229   | Layout 1 | `7894949a590a`  |
| 2224   | Layout 1 | `7894949a590a`  |
| 2218   | Layout 1 | `7894949a590a`  |
| 2215   | Layout 1 | `7894949a590a`  |
| 2207   | Layout 1 | `7894949a590a`  |
| 2203   | Layout 1 | `7894949a590a`  |
| 2196   | Layout 1 | `7894949a590a`  |
| 2192   | Layout 1 | `7894949a590a`  |
| 2189   | Layout 1 | `7894949a590a`  |
| 2183   | Layout 1 | `7894949a590a`  |
| 2179   | Layout 1 | `7894949a590a`  |
| 2171   | Layout 1 | `7894949a590a`  |
| 2163   | Layout 1 | `7894949a590a`  |
| 2156   | Layout 1 | `7894949a590a`  |
| 2151   | Layout 1 | `7894949a590a`  |
| 2147   | Layout 1 | `7894949a590a`  |
| 2142   | Layout 1 | `7894949a590a`  |
| 2138   | Layout 1 | `7894949a590a`  |
| 2134   | Layout 1 | `7894949a590a`  |
| 2130   | Layout 1 | `7894949a590a`  |
| 2122   | Layout 1 | `7894949a590a`  |
| 2107   | Layout 1 | `7894949a590a`  |
| 2098   | Layout 1 | `7894949a590a`  |
| 2089   | Layout 1 | `7894949a590a`  |
| 2081   | Layout 1 | `7894949a590a`  |
| 2073   | Layout 1 | `7894949a590a`  |
| 2067   | Layout 1 | `7894949a590a`  |
| 2063   | Layout 1 | `7894949a590a`  |
| 2059   | Layout 1 | `7894949a590a`  |
| 2052   | Layout 1 | `7894949a590a`  |
| 2044   | Layout 1 | `7894949a590a`  |
| 2039   | Layout 1 | `7894949a590a`  |
| 2032   | Layout 1 | `7894949a590a`  |
| 2025   | Layout 1 | `7894949a590a`  |
| 2011   | Layout 1 | `7894949a590a`  |
| 2005   | Layout 1 | `7894949a590a`  |
| 2000   | Layout 1 | `7894949a590a`  |
| 1996   | Layout 1 | `7894949a590a`  |
| 1991   | Layout 1 | `7894949a590a`  |
| 1985   | Layout 1 | `7894949a590a`  |
| 1980   | Layout 1 | `7894949a590a`  |
| 1969   | Layout 1 | `7894949a590a`  |
| 1964   | Layout 1 | `7894949a590a`  |
| 1958   | Layout 1 | `7894949a590a`  |
| 1950   | Layout 1 | `7894949a590a`  |
| 1945   | Layout 1 | `7894949a590a`  |
| 1937   | Layout 1 | `7894949a590a`  |
| 1933   | Layout 1 | `7894949a590a`  |
| 1927   | Layout 1 | `7894949a590a`  |
| 1921   | Layout 1 | `7894949a590a`  |
| 1914   | Layout 1 | `7894949a590a`  |
| 1908   | Layout 1 | `7894949a590a`  |
| 1897   | Layout 1 | `7894949a590a`  |
| 1892   | Layout 1 | `7894949a590a`  |
| 1886   | Layout 1 | `7894949a590a`  |
| 1881   | Layout 1 | `7894949a590a`  |
| 1871   | Layout 1 | `7894949a590a`  |
| 1866   | Layout 1 | `7894949a590a`  |
| 1862   | Layout 1 | `7894949a590a`  |
| 1854   | Layout 1 | `7894949a590a`  |
| 1846   | Layout 1 | `7894949a590a`  |
| 1838   | Layout 1 | `7894949a590a`  |
| 1832   | Layout 1 | `7894949a590a`  |
| 1826   | Layout 1 | `7894949a590a`  |
| 1822   | Layout 1 | `7894949a590a`  |
| 1818   | Layout 1 | `7894949a590a`  |
| 1804   | Layout 1 | `7894949a590a`  |
| 1794   | Layout 1 | `7894949a590a`  |
| 1790   | Layout 1 | `7894949a590a`  |
| 1784   | Layout 1 | `7894949a590a`  |
| 1774   | Layout 1 | `7894949a590a`  |
| 1771   | Layout 1 | `7894949a590a`  |
| 1762   | Layout 1 | `7894949a590a`  |
| 1759   | Layout 1 | `7894949a590a`  |
| 1754   | Layout 1 | `7894949a590a`  |
| 1749   | Layout 1 | `7894949a590a`  |
| 1743   | Layout 1 | `7894949a590a`  |
| 1737   | Layout 1 | `7894949a590a`  |
| 1731   | Layout 1 | `7894949a590a`  |
| 1725   | Layout 1 | `7894949a590a`  |
| 1717   | Layout 1 | `7894949a590a`  |
| 1710   | Layout 1 | `7894949a590a`  |
| 1704   | Layout 1 | `7894949a590a`  |
| 1698   | Layout 1 | `7894949a590a`  |
| 1690   | Layout 1 | `7894949a590a`  |
| 1685   | Layout 1 | `7894949a590a`  |
| 1680   | Layout 1 | `7894949a590a`  |
| 1674   | Layout 1 | `7894949a590a`  |
| 1668   | Layout 1 | `7894949a590a`  |
| 1659   | Layout 1 | `7894949a590a`  |
| 1649   | Layout 1 | `7894949a590a`  |
| 1642   | Layout 1 | `7894949a590a`  |
| 1636   | Layout 1 | `7894949a590a`  |
| 1628   | Layout 1 | `7894949a590a`  |
| 1622   | Layout 1 | `7894949a590a`  |
| 1614   | Layout 1 | `7894949a590a`  |
| 1608   | Layout 1 | `7894949a590a`  |
| 1602   | Layout 1 | `7894949a590a`  |
| 1598   | Layout 1 | `7894949a590a`  |
| 1594   | Layout 1 | `7894949a590a`  |
| 1590   | Layout 1 | `7894949a590a`  |
| 1587   | Layout 1 | `7894949a590a`  |
| 1584   | Layout 1 | `7894949a590a`  |
| 1579   | Layout 1 | `7894949a590a`  |
| 1572   | Layout 1 | `7894949a590a`  |
| 1565   | Layout 1 | `7894949a590a`  |
| 1559   | Layout 1 | `7894949a590a`  |
| 1554   | Layout 1 | `7894949a590a`  |
| 1547   | Layout 1 | `7894949a590a`  |
| 1537   | Layout 1 | `7894949a590a`  |
| 1529   | Layout 1 | `7894949a590a`  |
| 1524   | Layout 1 | `7894949a590a`  |
| 1519   | Layout 1 | `7894949a590a`  |
| 1509   | Layout 1 | `7894949a590a`  |
| 1506   | Layout 1 | `7894949a590a`  |
| 1504   | Layout 1 | `7894949a590a`  |
| 1500   | Layout 1 | `7894949a590a`  |
| 1493   | Layout 1 | `7894949a590a`  |
| 1489   | Layout 1 | `7894949a590a`  |
| 1485   | Layout 1 | `7894949a590a`  |
| 1481   | Layout 1 | `7894949a590a`  |
| 1474   | Layout 1 | `7894949a590a`  |
| 1466   | Layout 1 | `7894949a590a`  |
| 1462   | Layout 1 | `7894949a590a`  |
| 1459   | Layout 1 | `7894949a590a`  |
| 1453   | Layout 1 | `7894949a590a`  |
| 1450   | Layout 1 | `7894949a590a`  |
| 1445   | Layout 1 | `7894949a590a`  |
| 1439   | Layout 1 | `7894949a590a`  |
| 1433   | Layout 1 | `7894949a590a`  |
| 1430   | Layout 1 | `7894949a590a`  |
| 1426   | Layout 1 | `7894949a590a`  |
| 1421   | Layout 1 | `7894949a590a`  |
| 1417   | Layout 1 | `7894949a590a`  |
| 1416   | Layout 1 | `7894949a590a`  |
| 1409   | Layout 1 | `7894949a590a`  |
| 1405   | Layout 1 | `7894949a590a`  |
| 1401   | Layout 1 | `7894949a590a`  |
| 1396   | Layout 1 | `7894949a590a`  |
| 1391   | Layout 1 | `7894949a590a`  |
| 1390   | Layout 1 | `7894949a590a`  |
| 1386   | Layout 1 | `7894949a590a`  |
| 1381   | Layout 1 | `7894949a590a`  |
| 1379   | Layout 1 | `7894949a590a`  |
| 1372   | Layout 1 | `7894949a590a`  |
| 1366   | Layout 1 | `7894949a590a`  |
| 1364   | Layout 1 | `7894949a590a`  |
| 1363   | Layout 1 | `7894949a590a`  |
| 1360   | Layout 1 | `7894949a590a`  |
| 1358   | Layout 1 | `7894949a590a`  |
| 1355   | Layout 1 | `7894949a590a`  |
| 1351   | Layout 1 | `7894949a590a`  |
| 1348   | Layout 1 | `7894949a590a`  |
| 1346   | Layout 1 | `7894949a590a`  |
| 1341   | Layout 1 | `7894949a590a`  |
| 1340   | Layout 1 | `7894949a590a`  |
| 1338   | Layout 1 | `7894949a590a`  |
| 1335   | Layout 1 | `7894949a590a`  |
| 1333   | Layout 1 | `7894949a590a`  |
| 1329   | Layout 1 | `7894949a590a`  |
| 1327   | Layout 1 | `7894949a590a`  |
| 1324   | Layout 1 | `7894949a590a`  |
| 1321   | Layout 1 | `7894949a590a`  |
| 1319   | Layout 1 | `7894949a590a`  |
| 1318   | No file  | `7894949a590a`  |
| 1316   | No file  | `7894949a590a`  |
| 1313   | No file  | `7894949a590a`  |
| 1311   | No file  | `7894949a590a`  |
| 1309   | No file  | `7894949a590a`  |
| 1304   | No file  | `7894949a590a`  |
| 1292   | No file  | `7894949a590a`  |
| 1286   | No file  | `7894949a590a`  |
| 1280   | No file  | `7894949a590a`  |
| 1276   | No file  | `7894949a590a`  |
| 1267   | No file  | `7894949a590a`  |
| 1261   | No file  | `7894949a590a`  |
| 1256   | No file  | `7894949a590a`  |
| 1250   | No file  | `7894949a590a`  |
| 1246   | No file  | `7894949a590a`  |
| 1239   | No file  | `7894949a590a`  |
| 1230   | No file  | `7894949a590a`  |
| 1226   | No file  | `7894949a590a`  |
| 1220   | No file  | `7894949a590a`  |
| 1217   | No file  | `7894949a590a`  |
| 1211   | No file  | `7894949a590a`  |
| 1210   | No file  | `7894949a590a`  |
| 1208   | No file  | `7894949a590a`  |
| 1203   | No file  | `7894949a590a`  |
| 1197   | No file  | `7894949a590a`  |
| 1194   | No file  | `7894949a590a`  |
| 1192   | No file  | `7894949a590a`  |
| 1187   | No file  | `7894949a590a`  |
| 1183   | No file  | `7894949a590a`  |
| 1177   | No file  | `7894949a590a`  |
| 1173   | No file  | `7894949a590a`  |
| 1167   | No file  | `7894949a590a`  |
| 1164   | No file  | `7894949a590a`  |
| 1156   | No file  | `7894949a590a`  |
| 1149   | No file  | `7894949a590a`  |
| 1144   | No file  | `7894949a590a`  |
| 1137   | No file  | `7894949a590a`  |
| 1132   | No file  | `7894949a590a`  |
| 1127   | No file  | `7894949a590a`  |
| 1122   | No file  | `7894949a590a`  |
| 1118   | No file  | `7894949a590a`  |
| 1114   | No file  | `7894949a590a`  |
| 1109   | No file  | `7894949a590a`  |
| 1102   | No file  | `7894949a590a`  |
| 1096   | No file  | `7894949a590a`  |
| 1088   | No file  | `7894949a590a`  |
| 1081   | No file  | `7894949a590a`  |
| 1076   | No file  | `7894949a590a`  |
| 1069   | No file  | `7894949a590a`  |
| 1064   | No file  | `7894949a590a`  |
| 1058   | No file  | `7894949a590a`  |
| 1051   | No file  | `7894949a590a`  |
| 1044   | No file  | `7894949a590a`  |
| 1036   | No file  | `7894949a590a`  |
| 1026   | No file  | `7894949a590a`  |
| 1016   | No file  | `7894949a590a`  |
| 1009   | No file  | `7894949a590a`  |
| 1005   | No file  | `7894949a590a`  |
| 1000   | No file  | `7894949a590a`  |
| 998    | No file  | `7894949a590a`  |
| 990    | No file  | `7894949a590a`  |
| 979    | No file  | `7894949a590a`  |
| 972    | No file  | `7894949a590a`  |
| 963    | No file  | `7894949a590a`  |
| 955    | No file  | `7894949a590a`  |
| 946    | No file  | `7894949a590a`  |
| 938    | No file  | `7894949a590a`  |
| 927    | No file  | `7894949a590a`  |
| 911    | No file  | `7894949a590a`  |
| 904    | No file  | `7894949a590a`  |
| 899    | No file  | `7894949a590a`  |
| 894    | No file  | `7894949a590a`  |
| 885    | No file  | `7894949a590a`  |
| 879    | No file  | `7894949a590a`  |
| 872    | No file  | `7894949a590a`  |
| 864    | No file  | `7894949a590a`  |
| 855    | No file  | `7894949a590a`  |
| 853    | No file  | `7894949a590a`  |
| 845    | No file  | `7894949a590a`  |
| 837    | No file  | `7894949a590a`  |
| 829    | No file  | `7894949a590a`  |
| 822    | No file  | `7894949a590a`  |
| 814    | No file  | `7894949a590a`  |
| 805    | No file  | `7894949a590a`  |
| 794    | No file  | `7894949a590a`  |
| 787    | No file  | `7894949a590a`  |
| 780    | No file  | `7894949a590a`  |
| 771    | No file  | `7894949a590a`  |
| 760    | No file  | `7894949a590a`  |
| 748    | No file  | `7894949a590a`  |
| 741    | No file  | `7894949a590a`  |
| 736    | No file  | `7894949a590a`  |
| 731    | No file  | `7894949a590a`  |
| 723    | No file  | `7894949a590a`  |
| 711    | No file  | `7894949a590a`  |
| 707    | No file  | `7894949a590a`  |
| 697    | No file  | `7894949a590a`  |
| 689    | No file  | `7894949a590a`  |
| 683    | No file  | `7894949a590a`  |
| 678    | No file  | `7894949a590a`  |
| 670    | No file  | `7894949a590a`  |
| 661    | No file  | `7894949a590a`  |
| 656    | No file  | `7894949a590a`  |
| 652    | No file  | `7894949a590a`  |
| 643    | No file  | `7894949a590a`  |
| 637    | No file  | `7894949a590a`  |
| 630    | No file  | `7894949a590a`  |
| 627    | No file  | `7894949a590a`  |
| 621    | No file  | `7894949a590a`  |
| 617    | No file  | `7894949a590a`  |
| 615    | No file  | `7894949a590a`  |
| 606    | No file  | `7894949a590a`  |
| 599    | No file  | `7894949a590a`  |
| 592    | No file  | `7894949a590a`  |
| 586    | No file  | `7894949a590a`  |
| 577    | No file  | `7894949a590a`  |
| 569    | No file  | `7894949a590a`  |
| 561    | No file  | `7894949a590a`  |
| 554    | No file  | `7894949a590a`  |
| 542    | No file  | `7894949a590a`  |
| 532    | No file  | `7894949a590a`  |
| 531    | No file  | `7894949a590a`  |
| 526    | No file  | `7894949a590a`  |
| 521    | No file  | `7894949a590a`  |
| 517    | No file  | `7894949a590a`  |
| 510    | No file  | `7894949a590a`  |
| 508    | No file  | `7894949a590a`  |
| 504    | No file  | `7894949a590a`  |
| 497    | No file  | `7894949a590a`  |
| 491    | No file  | `7894949a590a`  |
| 485    | No file  | `7894949a590a`  |
| 478    | No file  | `7894949a590a`  |
| 472    | No file  | `7894949a590a`  |
| 466    | No file  | `7894949a590a`  |
| 457    | No file  | `7894949a590a`  |
| 452    | No file  | `7894949a590a`  |
| 449    | No file  | `7894949a590a`  |
| 435    | No file  | `7894949a590a`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                        |
| ---------------------------- | -------- | --------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a key without a row shows as plain text |
| `languagedata_en.loc`        | Optional | Character names, LOC type 6                                                 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys to u32.

### File Layout

| Offset               | Type                 | Field              | Notes                                                    |
| -------------------- | -------------------- | ------------------ | -------------------------------------------------------- |
| `+0x00`              | char[4]              | magic              | ASCII `PABR`                                             |
| `+0x04`              | u32                  | character_count    | Number of keys; 106 on client 3482                       |
| `+0x08`              | u32[character_count] | character_key      | A `characterstatic.dbss` character; each key once         |
| `character_key+0x00` | String Table         | string_table       | See String Table                                         |
| `string_table+0x00`  | u32                  | string_table_start | Offset of the string table, where `character_key` ends   |
| `string_table+0x04`  | u32                  | zero               | Always `0`                                               |

The file is 8 + 4 x `character_count` + 4 + 8 bytes.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                          |
| ------- | ------------------ | ------------ | ------------------------------ |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3482   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string        |

## Layout 1

The character keys are u16.

### File Layout

| Offset               | Type                 | Field              | Notes                                                    |
| -------------------- | -------------------- | ------------------ | -------------------------------------------------------- |
| `+0x00`              | char[4]              | magic | |
| `+0x04`              | u32                  | character_count | |
| `+0x08`              | u16[character_count] | character_key | |
| `character_key+0x00` | String Table         | string_table | |
| `string_table+0x00`  | u32                  | string_table_start | |
| `string_table+0x04`  | u32                  | zero | |

## Field Names

No sheet of the version 1784 server datasheets is named after the file; its
`Pc_Table` holds stats per class and level (`Class`, `Level`, `RequireEXP`,
...), not this list. The decompiled version 1784 server code logs
`readFromBinarybyDynamic() Failed. (playerCharacterStatic)` from
`CharacterStaticStatusManager`. Every key has a `characterstatic.dbss` row on
client 3482, so `character_key` names the meaning.

## Notes

- The keys run in descending blocks: `39855` down to `39840`, `39867` down
  to `39856`, `39839` down to `39831`, then `527` to `523`, `521`, `536`,
  `528`, `207` to `201`,
  `214` to `208`, `47` to `32`, `15` to `1` and `31` to `16` (client 3482).
- `201` to `204` are named `Warrior_TEST` to `Giant_TEST` in LOC type 6,
  `521` to `526` Combat Mercenary and `527`, `528` and `536` PC Mercenary.
