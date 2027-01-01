# `timeattackranking.bss` Format

## Purpose

The characters of the time attack rankings: a u32 count after the PABR
magic, then one character key per entry. On client 3474 the list is
the Advanced Altar of Training (`27284`), five Kzarka variants (`24385` to
`24381`) and the two Mirumok Offin characters (`23751`, `23767`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------- | ----- | -------------- | --------- |
| 2      | 3561 and later | `timeattackranking.bss` | 52    | 1 String Table | 4         |
| 1      | 1220 to 3537   | `timeattackranking.bss` | 36    | 1 String Table | 4         |

| Layout | File                    | Known         | Unknown    |
| ------ | ----------------------- | ------------- | ---------- |
| 2      | `timeattackranking.bss` | 52 B (100.0%) | 0 B (0.0%) |
| 1      | `timeattackranking.bss` | 36 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `a17581cd8dfe`  |
| 3561   | Layout 2 | `a17581cd8dfe`  |
| 3537   | Layout 1 | `a17581cd8dfe`  |
| 3483   | Layout 1 | `a17581cd8dfe`  |
| 3482   | Layout 1 | `a17581cd8dfe`  |
| 3474   | Layout 1 | `a17581cd8dfe`  |
| 3473   | Layout 1 | `a17581cd8dfe`  |
| 3464   | Layout 1 | `a17581cd8dfe`  |
| 3458   | Layout 1 | `a17581cd8dfe`  |
| 3454   | Layout 1 | `a17581cd8dfe`  |
| 3444   | Layout 1 | `a17581cd8dfe`  |
| 3435   | Layout 1 | `a17581cd8dfe`  |
| 3426   | Layout 1 | `a17581cd8dfe`  |
| 3418   | Layout 1 | `a17581cd8dfe`  |
| 3412   | Layout 1 | `a17581cd8dfe`  |
| 3402   | Layout 1 | `a17581cd8dfe`  |
| 3396   | Layout 1 | `a17581cd8dfe`  |
| 3387   | Layout 1 | `a17581cd8dfe`  |
| 3381   | Layout 1 | `a17581cd8dfe`  |
| 3373   | Layout 1 | `a17581cd8dfe`  |
| 3364   | Layout 1 | `a17581cd8dfe`  |
| 3356   | Layout 1 | `a17581cd8dfe`  |
| 3349   | Layout 1 | `a17581cd8dfe`  |
| 3342   | Layout 1 | `a17581cd8dfe`  |
| 3335   | Layout 1 | `a17581cd8dfe`  |
| 3326   | Layout 1 | `a17581cd8dfe`  |
| 3321   | Layout 1 | `a17581cd8dfe`  |
| 3314   | Layout 1 | `a17581cd8dfe`  |
| 3303   | Layout 1 | `a17581cd8dfe`  |
| 3302   | Layout 1 | `a17581cd8dfe`  |
| 3293   | Layout 1 | `a17581cd8dfe`  |
| 3283   | Layout 1 | `a17581cd8dfe`  |
| 3275   | Layout 1 | `a17581cd8dfe`  |
| 3267   | Layout 1 | `a17581cd8dfe`  |
| 3258   | Layout 1 | `a17581cd8dfe`  |
| 3251   | Layout 1 | `a17581cd8dfe`  |
| 3242   | Layout 1 | `a17581cd8dfe`  |
| 3235   | Layout 1 | `a17581cd8dfe`  |
| 3229   | Layout 1 | `a17581cd8dfe`  |
| 3212   | Layout 1 | `a17581cd8dfe`  |
| 3203   | Layout 1 | `a17581cd8dfe`  |
| 3193   | Layout 1 | `a17581cd8dfe`  |
| 3186   | Layout 1 | `a17581cd8dfe`  |
| 3177   | Layout 1 | `a17581cd8dfe`  |
| 3169   | Layout 1 | `a17581cd8dfe`  |
| 3158   | Layout 1 | `a17581cd8dfe`  |
| 3151   | Layout 1 | `a17581cd8dfe`  |
| 3144   | Layout 1 | `a17581cd8dfe`  |
| 3133   | Layout 1 | `a17581cd8dfe`  |
| 3125   | Layout 1 | `a17581cd8dfe`  |
| 3118   | Layout 1 | `a17581cd8dfe`  |
| 3111   | Layout 1 | `a17581cd8dfe`  |
| 3103   | Layout 1 | `a17581cd8dfe`  |
| 3095   | Layout 1 | `a17581cd8dfe`  |
| 3086   | Layout 1 | `a17581cd8dfe`  |
| 3072   | Layout 1 | `a17581cd8dfe`  |
| 3062   | Layout 1 | `a17581cd8dfe`  |
| 3052   | Layout 1 | `a17581cd8dfe`  |
| 3045   | Layout 1 | `a17581cd8dfe`  |
| 3037   | Layout 1 | `a17581cd8dfe`  |
| 3030   | Layout 1 | `a17581cd8dfe`  |
| 3021   | Layout 1 | `a17581cd8dfe`  |
| 3012   | Layout 1 | `a17581cd8dfe`  |
| 3002   | Layout 1 | `a17581cd8dfe`  |
| 2995   | Layout 1 | `a17581cd8dfe`  |
| 2987   | Layout 1 | `a17581cd8dfe`  |
| 2978   | Layout 1 | `a17581cd8dfe`  |
| 2970   | Layout 1 | `a17581cd8dfe`  |
| 2959   | Layout 1 | `a17581cd8dfe`  |
| 2951   | Layout 1 | `a17581cd8dfe`  |
| 2942   | Layout 1 | `a17581cd8dfe`  |
| 2935   | Layout 1 | `a17581cd8dfe`  |
| 2932   | Layout 1 | `a17581cd8dfe`  |
| 2923   | Layout 1 | `a17581cd8dfe`  |
| 2919   | Layout 1 | `a17581cd8dfe`  |
| 2907   | Layout 1 | `a17581cd8dfe`  |
| 2900   | Layout 1 | `a17581cd8dfe`  |
| 2891   | Layout 1 | `a17581cd8dfe`  |
| 2882   | Layout 1 | `a17581cd8dfe`  |
| 2872   | Layout 1 | `a17581cd8dfe`  |
| 2863   | Layout 1 | `a17581cd8dfe`  |
| 2855   | Layout 1 | `a17581cd8dfe`  |
| 2849   | Layout 1 | `a17581cd8dfe`  |
| 2844   | Layout 1 | `a17581cd8dfe`  |
| 2834   | Layout 1 | `a17581cd8dfe`  |
| 2825   | Layout 1 | `a17581cd8dfe`  |
| 2819   | Layout 1 | `a17581cd8dfe`  |
| 2811   | Layout 1 | `a17581cd8dfe`  |
| 2803   | Layout 1 | `a17581cd8dfe`  |
| 2794   | Layout 1 | `a17581cd8dfe`  |
| 2783   | Layout 1 | `a17581cd8dfe`  |
| 2774   | Layout 1 | `a17581cd8dfe`  |
| 2765   | Layout 1 | `a17581cd8dfe`  |
| 2756   | Layout 1 | `a17581cd8dfe`  |
| 2750   | Layout 1 | `a17581cd8dfe`  |
| 2743   | Layout 1 | `a17581cd8dfe`  |
| 2736   | Layout 1 | `a17581cd8dfe`  |
| 2726   | Layout 1 | `a17581cd8dfe`  |
| 2717   | Layout 1 | `a17581cd8dfe`  |
| 2709   | Layout 1 | `a17581cd8dfe`  |
| 2703   | Layout 1 | `a17581cd8dfe`  |
| 2695   | Layout 1 | `a17581cd8dfe`  |
| 2684   | Layout 1 | `a17581cd8dfe`  |
| 2672   | Layout 1 | `a17581cd8dfe`  |
| 2665   | Layout 1 | `a17581cd8dfe`  |
| 2657   | Layout 1 | `a17581cd8dfe`  |
| 2649   | Layout 1 | `a17581cd8dfe`  |
| 2644   | Layout 1 | `a17581cd8dfe`  |
| 2637   | Layout 1 | `a17581cd8dfe`  |
| 2629   | Layout 1 | `a17581cd8dfe`  |
| 2619   | Layout 1 | `a17581cd8dfe`  |
| 2612   | Layout 1 | `a17581cd8dfe`  |
| 2606   | Layout 1 | `a17581cd8dfe`  |
| 2602   | Layout 1 | `a17581cd8dfe`  |
| 2601   | Layout 1 | `a17581cd8dfe`  |
| 2592   | Layout 1 | `a17581cd8dfe`  |
| 2583   | Layout 1 | `a17581cd8dfe`  |
| 2575   | Layout 1 | `a17581cd8dfe`  |
| 2567   | Layout 1 | `a17581cd8dfe`  |
| 2560   | Layout 1 | `a17581cd8dfe`  |
| 2553   | Layout 1 | `a17581cd8dfe`  |
| 2545   | Layout 1 | `a17581cd8dfe`  |
| 2538   | Layout 1 | `a17581cd8dfe`  |
| 2529   | Layout 1 | `a17581cd8dfe`  |
| 2519   | Layout 1 | `a17581cd8dfe`  |
| 2513   | Layout 1 | `a17581cd8dfe`  |
| 2510   | Layout 1 | `a17581cd8dfe`  |
| 2507   | Layout 1 | `a17581cd8dfe`  |
| 2503   | Layout 1 | `a17581cd8dfe`  |
| 2498   | Layout 1 | `a17581cd8dfe`  |
| 2492   | Layout 1 | `a17581cd8dfe`  |
| 2487   | Layout 1 | `a17581cd8dfe`  |
| 2480   | Layout 1 | `a17581cd8dfe`  |
| 2474   | Layout 1 | `a17581cd8dfe`  |
| 2468   | Layout 1 | `a17581cd8dfe`  |
| 2460   | Layout 1 | `a17581cd8dfe`  |
| 2453   | Layout 1 | `a17581cd8dfe`  |
| 2444   | Layout 1 | `a17581cd8dfe`  |
| 2438   | Layout 1 | `a17581cd8dfe`  |
| 2434   | Layout 1 | `a17581cd8dfe`  |
| 2429   | Layout 1 | `a17581cd8dfe`  |
| 2421   | Layout 1 | `a17581cd8dfe`  |
| 2414   | Layout 1 | `a17581cd8dfe`  |
| 2407   | Layout 1 | `a17581cd8dfe`  |
| 2401   | Layout 1 | `a17581cd8dfe`  |
| 2397   | Layout 1 | `a17581cd8dfe`  |
| 2393   | Layout 1 | `a17581cd8dfe`  |
| 2384   | Layout 1 | `a17581cd8dfe`  |
| 2378   | Layout 1 | `a17581cd8dfe`  |
| 2372   | Layout 1 | `a17581cd8dfe`  |
| 2358   | Layout 1 | `a17581cd8dfe`  |
| 2352   | Layout 1 | `a17581cd8dfe`  |
| 2347   | Layout 1 | `a17581cd8dfe`  |
| 2343   | Layout 1 | `a17581cd8dfe`  |
| 2335   | Layout 1 | `a17581cd8dfe`  |
| 2327   | Layout 1 | `a17581cd8dfe`  |
| 2324   | Layout 1 | `a17581cd8dfe`  |
| 2319   | Layout 1 | `a17581cd8dfe`  |
| 2313   | Layout 1 | `a17581cd8dfe`  |
| 2308   | Layout 1 | `a17581cd8dfe`  |
| 2302   | Layout 1 | `a17581cd8dfe`  |
| 2295   | Layout 1 | `a17581cd8dfe`  |
| 2290   | Layout 1 | `a17581cd8dfe`  |
| 2284   | Layout 1 | `a17581cd8dfe`  |
| 2276   | Layout 1 | `a17581cd8dfe`  |
| 2269   | Layout 1 | `a17581cd8dfe`  |
| 2259   | Layout 1 | `a17581cd8dfe`  |
| 2250   | Layout 1 | `a17581cd8dfe`  |
| 2243   | Layout 1 | `a17581cd8dfe`  |
| 2235   | Layout 1 | `a17581cd8dfe`  |
| 2229   | Layout 1 | `a17581cd8dfe`  |
| 2224   | Layout 1 | `a17581cd8dfe`  |
| 2218   | Layout 1 | `a17581cd8dfe`  |
| 2215   | Layout 1 | `a17581cd8dfe`  |
| 2207   | Layout 1 | `a17581cd8dfe`  |
| 2203   | Layout 1 | `a17581cd8dfe`  |
| 2196   | Layout 1 | `a17581cd8dfe`  |
| 2192   | Layout 1 | `a17581cd8dfe`  |
| 2189   | Layout 1 | `a17581cd8dfe`  |
| 2183   | Layout 1 | `a17581cd8dfe`  |
| 2179   | Layout 1 | `a17581cd8dfe`  |
| 2171   | Layout 1 | `a17581cd8dfe`  |
| 2163   | Layout 1 | `a17581cd8dfe`  |
| 2156   | Layout 1 | `a17581cd8dfe`  |
| 2151   | Layout 1 | `a17581cd8dfe`  |
| 2147   | Layout 1 | `a17581cd8dfe`  |
| 2142   | Layout 1 | `a17581cd8dfe`  |
| 2138   | Layout 1 | `a17581cd8dfe`  |
| 2134   | Layout 1 | `a17581cd8dfe`  |
| 2130   | Layout 1 | `a17581cd8dfe`  |
| 2122   | Layout 1 | `a17581cd8dfe`  |
| 2107   | Layout 1 | `a17581cd8dfe`  |
| 2098   | Layout 1 | `a17581cd8dfe`  |
| 2089   | Layout 1 | `a17581cd8dfe`  |
| 2081   | Layout 1 | `a17581cd8dfe`  |
| 2073   | Layout 1 | `a17581cd8dfe`  |
| 2067   | Layout 1 | `a17581cd8dfe`  |
| 2063   | Layout 1 | `a17581cd8dfe`  |
| 2059   | Layout 1 | `a17581cd8dfe`  |
| 2052   | Layout 1 | `a17581cd8dfe`  |
| 2044   | Layout 1 | `a17581cd8dfe`  |
| 2039   | Layout 1 | `a17581cd8dfe`  |
| 2032   | Layout 1 | `a17581cd8dfe`  |
| 2025   | Layout 1 | `a17581cd8dfe`  |
| 2011   | Layout 1 | `a17581cd8dfe`  |
| 2005   | Layout 1 | `a17581cd8dfe`  |
| 2000   | Layout 1 | `a17581cd8dfe`  |
| 1996   | Layout 1 | `a17581cd8dfe`  |
| 1991   | Layout 1 | `a17581cd8dfe`  |
| 1985   | Layout 1 | `a17581cd8dfe`  |
| 1980   | Layout 1 | `a17581cd8dfe`  |
| 1969   | Layout 1 | `a17581cd8dfe`  |
| 1964   | Layout 1 | `a17581cd8dfe`  |
| 1958   | Layout 1 | `a17581cd8dfe`  |
| 1950   | Layout 1 | `a17581cd8dfe`  |
| 1945   | Layout 1 | `a17581cd8dfe`  |
| 1937   | Layout 1 | `a17581cd8dfe`  |
| 1933   | Layout 1 | `a17581cd8dfe`  |
| 1927   | Layout 1 | `a17581cd8dfe`  |
| 1921   | Layout 1 | `a17581cd8dfe`  |
| 1914   | Layout 1 | `a17581cd8dfe`  |
| 1908   | Layout 1 | `a17581cd8dfe`  |
| 1897   | Layout 1 | `a17581cd8dfe`  |
| 1892   | Layout 1 | `a17581cd8dfe`  |
| 1886   | Layout 1 | `a17581cd8dfe`  |
| 1881   | Layout 1 | `a17581cd8dfe`  |
| 1871   | Layout 1 | `a17581cd8dfe`  |
| 1866   | Layout 1 | `a17581cd8dfe`  |
| 1862   | Layout 1 | `a17581cd8dfe`  |
| 1854   | Layout 1 | `a17581cd8dfe`  |
| 1846   | Layout 1 | `a17581cd8dfe`  |
| 1838   | Layout 1 | `a17581cd8dfe`  |
| 1832   | Layout 1 | `a17581cd8dfe`  |
| 1826   | Layout 1 | `a17581cd8dfe`  |
| 1822   | Layout 1 | `a17581cd8dfe`  |
| 1818   | Layout 1 | `a17581cd8dfe`  |
| 1804   | Layout 1 | `a17581cd8dfe`  |
| 1794   | Layout 1 | `a17581cd8dfe`  |
| 1790   | Layout 1 | `a17581cd8dfe`  |
| 1784   | Layout 1 | `a17581cd8dfe`  |
| 1774   | Layout 1 | `a17581cd8dfe`  |
| 1771   | Layout 1 | `a17581cd8dfe`  |
| 1762   | Layout 1 | `a17581cd8dfe`  |
| 1759   | Layout 1 | `a17581cd8dfe`  |
| 1754   | Layout 1 | `a17581cd8dfe`  |
| 1749   | Layout 1 | `a17581cd8dfe`  |
| 1743   | Layout 1 | `a17581cd8dfe`  |
| 1737   | Layout 1 | `a17581cd8dfe`  |
| 1731   | Layout 1 | `a17581cd8dfe`  |
| 1725   | Layout 1 | `a17581cd8dfe`  |
| 1717   | Layout 1 | `a17581cd8dfe`  |
| 1710   | Layout 1 | `a17581cd8dfe`  |
| 1704   | Layout 1 | `a17581cd8dfe`  |
| 1698   | Layout 1 | `a17581cd8dfe`  |
| 1690   | Layout 1 | `a17581cd8dfe`  |
| 1685   | Layout 1 | `a17581cd8dfe`  |
| 1680   | Layout 1 | `a17581cd8dfe`  |
| 1674   | Layout 1 | `a17581cd8dfe`  |
| 1668   | Layout 1 | `a17581cd8dfe`  |
| 1659   | Layout 1 | `a17581cd8dfe`  |
| 1649   | Layout 1 | `a17581cd8dfe`  |
| 1642   | Layout 1 | `a17581cd8dfe`  |
| 1636   | Layout 1 | `a17581cd8dfe`  |
| 1628   | Layout 1 | `a17581cd8dfe`  |
| 1622   | Layout 1 | `a17581cd8dfe`  |
| 1614   | Layout 1 | `a17581cd8dfe`  |
| 1608   | Layout 1 | `a17581cd8dfe`  |
| 1602   | Layout 1 | `a17581cd8dfe`  |
| 1598   | Layout 1 | `a17581cd8dfe`  |
| 1594   | Layout 1 | `a17581cd8dfe`  |
| 1590   | Layout 1 | `a17581cd8dfe`  |
| 1587   | Layout 1 | `a17581cd8dfe`  |
| 1584   | Layout 1 | `a17581cd8dfe`  |
| 1579   | Layout 1 | `a17581cd8dfe`  |
| 1572   | Layout 1 | `a17581cd8dfe`  |
| 1565   | Layout 1 | `a17581cd8dfe`  |
| 1559   | Layout 1 | `a17581cd8dfe`  |
| 1554   | Layout 1 | `a17581cd8dfe`  |
| 1547   | Layout 1 | `a17581cd8dfe`  |
| 1537   | Layout 1 | `a17581cd8dfe`  |
| 1529   | Layout 1 | `a17581cd8dfe`  |
| 1524   | Layout 1 | `a17581cd8dfe`  |
| 1519   | Layout 1 | `a17581cd8dfe`  |
| 1509   | Layout 1 | `a17581cd8dfe`  |
| 1506   | Layout 1 | `a17581cd8dfe`  |
| 1504   | Layout 1 | `a17581cd8dfe`  |
| 1500   | Layout 1 | `a17581cd8dfe`  |
| 1493   | Layout 1 | `a17581cd8dfe`  |
| 1489   | Layout 1 | `a17581cd8dfe`  |
| 1485   | Layout 1 | `a17581cd8dfe`  |
| 1481   | Layout 1 | `a17581cd8dfe`  |
| 1474   | Layout 1 | `a17581cd8dfe`  |
| 1466   | Layout 1 | `a17581cd8dfe`  |
| 1462   | Layout 1 | `a17581cd8dfe`  |
| 1459   | Layout 1 | `a17581cd8dfe`  |
| 1453   | Layout 1 | `a17581cd8dfe`  |
| 1450   | Layout 1 | `a17581cd8dfe`  |
| 1445   | Layout 1 | `a17581cd8dfe`  |
| 1439   | Layout 1 | `a17581cd8dfe`  |
| 1433   | Layout 1 | `a17581cd8dfe`  |
| 1430   | Layout 1 | `a17581cd8dfe`  |
| 1426   | Layout 1 | `a17581cd8dfe`  |
| 1421   | Layout 1 | `a17581cd8dfe`  |
| 1417   | Layout 1 | `a17581cd8dfe`  |
| 1416   | Layout 1 | `a17581cd8dfe`  |
| 1409   | Layout 1 | `a17581cd8dfe`  |
| 1405   | Layout 1 | `a17581cd8dfe`  |
| 1401   | Layout 1 | `a17581cd8dfe`  |
| 1396   | Layout 1 | `a17581cd8dfe`  |
| 1391   | Layout 1 | `a17581cd8dfe`  |
| 1390   | Layout 1 | `a17581cd8dfe`  |
| 1386   | Layout 1 | `a17581cd8dfe`  |
| 1381   | Layout 1 | `a17581cd8dfe`  |
| 1379   | Layout 1 | `a17581cd8dfe`  |
| 1372   | Layout 1 | `a17581cd8dfe`  |
| 1366   | Layout 1 | `a17581cd8dfe`  |
| 1364   | Layout 1 | `a17581cd8dfe`  |
| 1363   | Layout 1 | `a17581cd8dfe`  |
| 1360   | Layout 1 | `a17581cd8dfe`  |
| 1358   | Layout 1 | `a17581cd8dfe`  |
| 1355   | Layout 1 | `a17581cd8dfe`  |
| 1351   | Layout 1 | `a17581cd8dfe`  |
| 1348   | Layout 1 | `a17581cd8dfe`  |
| 1346   | Layout 1 | `a17581cd8dfe`  |
| 1341   | Layout 1 | `a17581cd8dfe`  |
| 1340   | Layout 1 | `a17581cd8dfe`  |
| 1338   | Layout 1 | `a17581cd8dfe`  |
| 1335   | Layout 1 | `a17581cd8dfe`  |
| 1333   | Layout 1 | `a17581cd8dfe`  |
| 1329   | Layout 1 | `a17581cd8dfe`  |
| 1327   | Layout 1 | `a17581cd8dfe`  |
| 1324   | Layout 1 | `a17581cd8dfe`  |
| 1321   | Layout 1 | `a17581cd8dfe`  |
| 1319   | Layout 1 | `a17581cd8dfe`  |
| 1318   | Layout 1 | `a17581cd8dfe`  |
| 1316   | Layout 1 | `a17581cd8dfe`  |
| 1313   | Layout 1 | `a17581cd8dfe`  |
| 1311   | Layout 1 | `a17581cd8dfe`  |
| 1309   | Layout 1 | `a17581cd8dfe`  |
| 1304   | Layout 1 | `a17581cd8dfe`  |
| 1292   | Layout 1 | `a17581cd8dfe`  |
| 1286   | Layout 1 | `a17581cd8dfe`  |
| 1280   | Layout 1 | `a17581cd8dfe`  |
| 1276   | Layout 1 | `a17581cd8dfe`  |
| 1267   | Layout 1 | `a17581cd8dfe`  |
| 1261   | Layout 1 | `a17581cd8dfe`  |
| 1256   | Layout 1 | `a17581cd8dfe`  |
| 1250   | Layout 1 | `a17581cd8dfe`  |
| 1246   | Layout 1 | `a17581cd8dfe`  |
| 1239   | Layout 1 | `a17581cd8dfe`  |
| 1230   | Layout 1 | `a17581cd8dfe`  |
| 1226   | Layout 1 | `a17581cd8dfe`  |
| 1220   | Layout 1 | `a17581cd8dfe`  |
| 1217   | No file  | `a17581cd8dfe`  |
| 1211   | No file  | `a17581cd8dfe`  |
| 1210   | No file  | `a17581cd8dfe`  |
| 1208   | No file  | `a17581cd8dfe`  |
| 1203   | No file  | `a17581cd8dfe`  |
| 1197   | No file  | `a17581cd8dfe`  |
| 1194   | No file  | `a17581cd8dfe`  |
| 1192   | No file  | `a17581cd8dfe`  |
| 1187   | No file  | `a17581cd8dfe`  |
| 1183   | No file  | `a17581cd8dfe`  |
| 1177   | No file  | `a17581cd8dfe`  |
| 1173   | No file  | `a17581cd8dfe`  |
| 1167   | No file  | `a17581cd8dfe`  |
| 1164   | No file  | `a17581cd8dfe`  |
| 1156   | No file  | `a17581cd8dfe`  |
| 1149   | No file  | `a17581cd8dfe`  |
| 1144   | No file  | `a17581cd8dfe`  |
| 1137   | No file  | `a17581cd8dfe`  |
| 1132   | No file  | `a17581cd8dfe`  |
| 1127   | No file  | `a17581cd8dfe`  |
| 1122   | No file  | `a17581cd8dfe`  |
| 1118   | No file  | `a17581cd8dfe`  |
| 1114   | No file  | `a17581cd8dfe`  |
| 1109   | No file  | `a17581cd8dfe`  |
| 1102   | No file  | `a17581cd8dfe`  |
| 1096   | No file  | `a17581cd8dfe`  |
| 1088   | No file  | `a17581cd8dfe`  |
| 1081   | No file  | `a17581cd8dfe`  |
| 1076   | No file  | `a17581cd8dfe`  |
| 1069   | No file  | `a17581cd8dfe`  |
| 1064   | No file  | `a17581cd8dfe`  |
| 1058   | No file  | `a17581cd8dfe`  |
| 1051   | No file  | `a17581cd8dfe`  |
| 1044   | No file  | `a17581cd8dfe`  |
| 1036   | No file  | `a17581cd8dfe`  |
| 1026   | No file  | `a17581cd8dfe`  |
| 1016   | No file  | `a17581cd8dfe`  |
| 1009   | No file  | `a17581cd8dfe`  |
| 1005   | No file  | `a17581cd8dfe`  |
| 1000   | No file  | `a17581cd8dfe`  |
| 998    | No file  | `a17581cd8dfe`  |
| 990    | No file  | `a17581cd8dfe`  |
| 979    | No file  | `a17581cd8dfe`  |
| 972    | No file  | `a17581cd8dfe`  |
| 963    | No file  | `a17581cd8dfe`  |
| 955    | No file  | `a17581cd8dfe`  |
| 946    | No file  | `a17581cd8dfe`  |
| 938    | No file  | `a17581cd8dfe`  |
| 927    | No file  | `a17581cd8dfe`  |
| 911    | No file  | `a17581cd8dfe`  |
| 904    | No file  | `a17581cd8dfe`  |
| 899    | No file  | `a17581cd8dfe`  |
| 894    | No file  | `a17581cd8dfe`  |
| 885    | No file  | `a17581cd8dfe`  |
| 879    | No file  | `a17581cd8dfe`  |
| 872    | No file  | `a17581cd8dfe`  |
| 864    | No file  | `a17581cd8dfe`  |
| 855    | No file  | `a17581cd8dfe`  |
| 853    | No file  | `a17581cd8dfe`  |
| 845    | No file  | `a17581cd8dfe`  |
| 837    | No file  | `a17581cd8dfe`  |
| 829    | No file  | `a17581cd8dfe`  |
| 822    | No file  | `a17581cd8dfe`  |
| 814    | No file  | `a17581cd8dfe`  |
| 805    | No file  | `a17581cd8dfe`  |
| 794    | No file  | `a17581cd8dfe`  |
| 787    | No file  | `a17581cd8dfe`  |
| 780    | No file  | `a17581cd8dfe`  |
| 771    | No file  | `a17581cd8dfe`  |
| 760    | No file  | `a17581cd8dfe`  |
| 748    | No file  | `a17581cd8dfe`  |
| 741    | No file  | `a17581cd8dfe`  |
| 736    | No file  | `a17581cd8dfe`  |
| 731    | No file  | `a17581cd8dfe`  |
| 723    | No file  | `a17581cd8dfe`  |
| 711    | No file  | `a17581cd8dfe`  |
| 707    | No file  | `a17581cd8dfe`  |
| 697    | No file  | `a17581cd8dfe`  |
| 689    | No file  | `a17581cd8dfe`  |
| 683    | No file  | `a17581cd8dfe`  |
| 678    | No file  | `a17581cd8dfe`  |
| 670    | No file  | `a17581cd8dfe`  |
| 661    | No file  | `a17581cd8dfe`  |
| 656    | No file  | `a17581cd8dfe`  |
| 652    | No file  | `a17581cd8dfe`  |
| 643    | No file  | `a17581cd8dfe`  |
| 637    | No file  | `a17581cd8dfe`  |
| 630    | No file  | `a17581cd8dfe`  |
| 627    | No file  | `a17581cd8dfe`  |
| 621    | No file  | `a17581cd8dfe`  |
| 617    | No file  | `a17581cd8dfe`  |
| 615    | No file  | `a17581cd8dfe`  |
| 606    | No file  | `a17581cd8dfe`  |
| 599    | No file  | `a17581cd8dfe`  |
| 592    | No file  | `a17581cd8dfe`  |
| 586    | No file  | `a17581cd8dfe`  |
| 577    | No file  | `a17581cd8dfe`  |
| 569    | No file  | `a17581cd8dfe`  |
| 561    | No file  | `a17581cd8dfe`  |
| 554    | No file  | `a17581cd8dfe`  |
| 542    | No file  | `a17581cd8dfe`  |
| 532    | No file  | `a17581cd8dfe`  |
| 531    | No file  | `a17581cd8dfe`  |
| 526    | No file  | `a17581cd8dfe`  |
| 521    | No file  | `a17581cd8dfe`  |
| 517    | No file  | `a17581cd8dfe`  |
| 510    | No file  | `a17581cd8dfe`  |
| 508    | No file  | `a17581cd8dfe`  |
| 504    | No file  | `a17581cd8dfe`  |
| 497    | No file  | `a17581cd8dfe`  |
| 491    | No file  | `a17581cd8dfe`  |
| 485    | No file  | `a17581cd8dfe`  |
| 478    | No file  | `a17581cd8dfe`  |
| 472    | No file  | `a17581cd8dfe`  |
| 466    | No file  | `a17581cd8dfe`  |
| 457    | No file  | `a17581cd8dfe`  |
| 452    | No file  | `a17581cd8dfe`  |
| 449    | No file  | `a17581cd8dfe`  |
| 435    | No file  | `a17581cd8dfe`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                            |
| --------------------- | -------- | ------------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6     |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset               | Type                    | Field           | Notes                                                      |
| -------------------- | ----------------------- | --------------- | ---------------------------------------------------------- |
| `+0x00`              | char[4]                 | magic           | ASCII `PABR`                                               |
| `+0x04`              | u32                     | character_count | Number of character keys                                   |
| `+0x08`              | u32[character_count]    | character_key   | `characterstatic.dbss` key; the handler shows its LOC type 6 name |
| `character_key+0x00` | String Table            | string_table    | See String Table                                           |
| `string_table+0x00`  | u32                     | table_start     | Offset of the string table, where `character_key` ends     |
| `string_table+0x04`  | u32                     | zero            | Always `0`                                                 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### File Layout

| Offset               | Type                    | Field           | Notes                                                      |
| -------------------- | ----------------------- | --------------- | ---------------------------------------------------------- |
| `+0x00`              | char[4]                 | magic | |
| `+0x04`              | u32                     | character_count | |
| `+0x08`              | u16[character_count]    | character_key | |
| `character_key+0x00` | String Table            | string_table | |
| `string_table+0x00`  | u32                     | table_start | |
| `string_table+0x04`  | u32                     | zero | |

## Field Names

No sheet of the version 1784 server datasheets is named after the file. The
decompiled version 1784 server code of that client reads it in
`CharacterStaticStatusManager::readFromBinary()` ("timeattackRanking Open
Failed."), and every key resolves to a character name (LOC type 6), so
`character_key` names the meaning.

The keys line up with the `TimeAttackType` column of the `Character_Table`
sheet on client 1784: all 8 keys of the client 1784 file have a time
attack type, and the client 1784 file is byte for byte a private server's
compiled `binary/timeattackranking.bss`. The sheet sets a type on 9 more
characters that the file leaves out.

| Key (client 1784 and 3474) | Name (LOC type 6, client 3474) | `TimeAttackType` | `TimeAttackLimitMinute` |
| -------------------------- | ------------------------------ | ---------------- | ----------------------- |
| `27284`                    | Advanced Altar of Training     | `2`              | `30`                    |
| `24385` to `24381`         | Transcended, Consumed, Restrained, Transmuting and Deprived Kzarka | `3` | `7` |
| `23751`                    | Mirumok Watcher Offin          | `1`              | `30`                    |
| `23767`                    | Mirumok Destroyer Offin        | `1`              | `30`                    |

The sheet's rows with a type that the file does not list are `23754` and
`23769` (Watcher Offin Tett, type `1`), `27134` to `27138` (the five
Sacraments) and `27337` (Ancient Puturum, type `2`), and `28571` (type `0`,
no LOC type 6 name on client 3474).

## Notes

- Raw bytes on clients 1784 to 3474:
  `50 41 42 52 08 00 00 00 94 6A 41 5F 40 5F 3F 5F 3E 5F 3D 5F C7 5C D7 5C 00 00 00 00 18 00 00 00 00 00 00 00`
  (36 bytes). Clients 1230 and 1485 list 3 keys: `27284`, `23751` and
  `23767`. The file is not in the archives of client 794.
- The boss ranking window (`panel_window_monsterranking.luac`, client 3474)
  lists time attack groups with `ToClient_GetTimeAttackListCount()` and
  `ToClient_GetTimeAttackGroupInfo(index)`, each with a group name and a
  family or guild ranking; no Lua call reads a character key list.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/tables.py`, one row
  per character key.
