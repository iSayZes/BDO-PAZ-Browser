# `siegemercenarycost.bss` Format

## Purpose

The cost of siege mercenaries in steps: per cost index a list of base values
and the cost from each one on. Client 1784 has two lists, index `39` with 19
steps and index `12` with 12. Client 2503 and later do not ship the file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------ | ----- | -------------- | --------- |
| 2      | 1386 and later | `siegemercenarycost.bss` | 284   | 31 Cost, 2 Row | 8         |
| 1      | 1372 to 1381   | `siegemercenarycost.bss` | 24    | 1 String Table | 4         |

| Layout | File                     | Known          | Unknown     |
| ------ | ------------------------ | -------------- | ----------- |
| 2      | `siegemercenarycost.bss` | 284 B (100.0%) | 0 B (0.0%)  |
| 1      | `siegemercenarycost.bss` | 20 B (83.3%)   | 4 B (16.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `1c3fa482dd79`  |
| 3561   | No file  | `1c3fa482dd79`  |
| 3537   | No file  | `1c3fa482dd79`  |
| 3483   | No file  | `1c3fa482dd79`  |
| 3482   | No file  | `1c3fa482dd79`  |
| 3474   | No file  | `1c3fa482dd79`  |
| 3473   | No file  | `1c3fa482dd79`  |
| 3464   | No file  | `1c3fa482dd79`  |
| 3458   | No file  | `1c3fa482dd79`  |
| 3454   | No file  | `1c3fa482dd79`  |
| 3444   | No file  | `1c3fa482dd79`  |
| 3435   | No file  | `1c3fa482dd79`  |
| 3426   | No file  | `1c3fa482dd79`  |
| 3418   | No file  | `1c3fa482dd79`  |
| 3412   | No file  | `1c3fa482dd79`  |
| 3402   | No file  | `1c3fa482dd79`  |
| 3396   | No file  | `1c3fa482dd79`  |
| 3387   | No file  | `1c3fa482dd79`  |
| 3381   | No file  | `1c3fa482dd79`  |
| 3373   | No file  | `1c3fa482dd79`  |
| 3364   | No file  | `1c3fa482dd79`  |
| 3356   | No file  | `1c3fa482dd79`  |
| 3349   | No file  | `1c3fa482dd79`  |
| 3342   | No file  | `1c3fa482dd79`  |
| 3335   | No file  | `1c3fa482dd79`  |
| 3326   | No file  | `1c3fa482dd79`  |
| 3321   | No file  | `1c3fa482dd79`  |
| 3314   | No file  | `1c3fa482dd79`  |
| 3303   | No file  | `1c3fa482dd79`  |
| 3302   | No file  | `1c3fa482dd79`  |
| 3293   | No file  | `1c3fa482dd79`  |
| 3283   | No file  | `1c3fa482dd79`  |
| 3275   | No file  | `1c3fa482dd79`  |
| 3267   | No file  | `1c3fa482dd79`  |
| 3258   | No file  | `1c3fa482dd79`  |
| 3251   | No file  | `1c3fa482dd79`  |
| 3242   | No file  | `1c3fa482dd79`  |
| 3235   | No file  | `1c3fa482dd79`  |
| 3229   | No file  | `1c3fa482dd79`  |
| 3212   | No file  | `1c3fa482dd79`  |
| 3203   | No file  | `1c3fa482dd79`  |
| 3193   | No file  | `1c3fa482dd79`  |
| 3186   | No file  | `1c3fa482dd79`  |
| 3177   | No file  | `1c3fa482dd79`  |
| 3169   | No file  | `1c3fa482dd79`  |
| 3158   | No file  | `1c3fa482dd79`  |
| 3151   | No file  | `1c3fa482dd79`  |
| 3144   | No file  | `1c3fa482dd79`  |
| 3133   | No file  | `1c3fa482dd79`  |
| 3125   | No file  | `1c3fa482dd79`  |
| 3118   | No file  | `1c3fa482dd79`  |
| 3111   | No file  | `1c3fa482dd79`  |
| 3103   | No file  | `1c3fa482dd79`  |
| 3095   | No file  | `1c3fa482dd79`  |
| 3086   | No file  | `1c3fa482dd79`  |
| 3072   | No file  | `1c3fa482dd79`  |
| 3062   | No file  | `1c3fa482dd79`  |
| 3052   | No file  | `1c3fa482dd79`  |
| 3045   | No file  | `1c3fa482dd79`  |
| 3037   | No file  | `1c3fa482dd79`  |
| 3030   | No file  | `1c3fa482dd79`  |
| 3021   | No file  | `1c3fa482dd79`  |
| 3012   | No file  | `1c3fa482dd79`  |
| 3002   | No file  | `1c3fa482dd79`  |
| 2995   | No file  | `1c3fa482dd79`  |
| 2987   | No file  | `1c3fa482dd79`  |
| 2978   | No file  | `1c3fa482dd79`  |
| 2970   | No file  | `1c3fa482dd79`  |
| 2959   | No file  | `1c3fa482dd79`  |
| 2951   | No file  | `1c3fa482dd79`  |
| 2942   | No file  | `1c3fa482dd79`  |
| 2935   | No file  | `1c3fa482dd79`  |
| 2932   | No file  | `1c3fa482dd79`  |
| 2923   | No file  | `1c3fa482dd79`  |
| 2919   | No file  | `1c3fa482dd79`  |
| 2907   | No file  | `1c3fa482dd79`  |
| 2900   | No file  | `1c3fa482dd79`  |
| 2891   | No file  | `1c3fa482dd79`  |
| 2882   | No file  | `1c3fa482dd79`  |
| 2872   | No file  | `1c3fa482dd79`  |
| 2863   | No file  | `1c3fa482dd79`  |
| 2855   | No file  | `1c3fa482dd79`  |
| 2849   | No file  | `1c3fa482dd79`  |
| 2844   | No file  | `1c3fa482dd79`  |
| 2834   | No file  | `1c3fa482dd79`  |
| 2825   | No file  | `1c3fa482dd79`  |
| 2819   | No file  | `1c3fa482dd79`  |
| 2811   | No file  | `1c3fa482dd79`  |
| 2803   | No file  | `1c3fa482dd79`  |
| 2794   | No file  | `1c3fa482dd79`  |
| 2783   | No file  | `1c3fa482dd79`  |
| 2774   | No file  | `1c3fa482dd79`  |
| 2765   | No file  | `1c3fa482dd79`  |
| 2756   | No file  | `1c3fa482dd79`  |
| 2750   | No file  | `1c3fa482dd79`  |
| 2743   | No file  | `1c3fa482dd79`  |
| 2736   | No file  | `1c3fa482dd79`  |
| 2726   | No file  | `1c3fa482dd79`  |
| 2717   | No file  | `1c3fa482dd79`  |
| 2709   | No file  | `1c3fa482dd79`  |
| 2703   | No file  | `1c3fa482dd79`  |
| 2695   | No file  | `1c3fa482dd79`  |
| 2684   | No file  | `1c3fa482dd79`  |
| 2672   | No file  | `1c3fa482dd79`  |
| 2665   | No file  | `1c3fa482dd79`  |
| 2657   | No file  | `1c3fa482dd79`  |
| 2649   | No file  | `1c3fa482dd79`  |
| 2644   | No file  | `1c3fa482dd79`  |
| 2637   | No file  | `1c3fa482dd79`  |
| 2629   | No file  | `1c3fa482dd79`  |
| 2619   | No file  | `1c3fa482dd79`  |
| 2612   | No file  | `1c3fa482dd79`  |
| 2606   | No file  | `1c3fa482dd79`  |
| 2602   | No file  | `1c3fa482dd79`  |
| 2601   | No file  | `1c3fa482dd79`  |
| 2592   | No file  | `1c3fa482dd79`  |
| 2583   | No file  | `1c3fa482dd79`  |
| 2575   | No file  | `1c3fa482dd79`  |
| 2567   | No file  | `1c3fa482dd79`  |
| 2560   | No file  | `1c3fa482dd79`  |
| 2553   | No file  | `1c3fa482dd79`  |
| 2545   | No file  | `1c3fa482dd79`  |
| 2538   | No file  | `1c3fa482dd79`  |
| 2529   | No file  | `1c3fa482dd79`  |
| 2519   | No file  | `1c3fa482dd79`  |
| 2513   | No file  | `1c3fa482dd79`  |
| 2510   | No file  | `1c3fa482dd79`  |
| 2507   | No file  | `1c3fa482dd79`  |
| 2503   | No file  | `1c3fa482dd79`  |
| 2498   | Layout 2 | `1c3fa482dd79`  |
| 2492   | Layout 2 | `1c3fa482dd79`  |
| 2487   | Layout 2 | `1c3fa482dd79`  |
| 2480   | Layout 2 | `1c3fa482dd79`  |
| 2474   | Layout 2 | `1c3fa482dd79`  |
| 2468   | Layout 2 | `1c3fa482dd79`  |
| 2460   | Layout 2 | `1c3fa482dd79`  |
| 2453   | Layout 2 | `1c3fa482dd79`  |
| 2444   | Layout 2 | `1c3fa482dd79`  |
| 2438   | Layout 2 | `1c3fa482dd79`  |
| 2434   | Layout 2 | `1c3fa482dd79`  |
| 2429   | Layout 2 | `1c3fa482dd79`  |
| 2421   | Layout 2 | `1c3fa482dd79`  |
| 2414   | Layout 2 | `1c3fa482dd79`  |
| 2407   | Layout 2 | `1c3fa482dd79`  |
| 2401   | Layout 2 | `1c3fa482dd79`  |
| 2397   | Layout 2 | `1c3fa482dd79`  |
| 2393   | Layout 2 | `1c3fa482dd79`  |
| 2384   | Layout 2 | `1c3fa482dd79`  |
| 2378   | Layout 2 | `1c3fa482dd79`  |
| 2372   | Layout 2 | `1c3fa482dd79`  |
| 2358   | Layout 2 | `1c3fa482dd79`  |
| 2352   | Layout 2 | `1c3fa482dd79`  |
| 2347   | Layout 2 | `1c3fa482dd79`  |
| 2343   | Layout 2 | `1c3fa482dd79`  |
| 2335   | Layout 2 | `1c3fa482dd79`  |
| 2327   | Layout 2 | `1c3fa482dd79`  |
| 2324   | Layout 2 | `1c3fa482dd79`  |
| 2319   | Layout 2 | `1c3fa482dd79`  |
| 2313   | Layout 2 | `1c3fa482dd79`  |
| 2308   | Layout 2 | `1c3fa482dd79`  |
| 2302   | Layout 2 | `1c3fa482dd79`  |
| 2295   | Layout 2 | `1c3fa482dd79`  |
| 2290   | Layout 2 | `1c3fa482dd79`  |
| 2284   | Layout 2 | `1c3fa482dd79`  |
| 2276   | Layout 2 | `1c3fa482dd79`  |
| 2269   | Layout 2 | `1c3fa482dd79`  |
| 2259   | Layout 2 | `1c3fa482dd79`  |
| 2250   | Layout 2 | `1c3fa482dd79`  |
| 2243   | Layout 2 | `1c3fa482dd79`  |
| 2235   | Layout 2 | `1c3fa482dd79`  |
| 2229   | Layout 2 | `1c3fa482dd79`  |
| 2224   | Layout 2 | `1c3fa482dd79`  |
| 2218   | Layout 2 | `1c3fa482dd79`  |
| 2215   | Layout 2 | `1c3fa482dd79`  |
| 2207   | Layout 2 | `1c3fa482dd79`  |
| 2203   | Layout 2 | `1c3fa482dd79`  |
| 2196   | Layout 2 | `1c3fa482dd79`  |
| 2192   | Layout 2 | `1c3fa482dd79`  |
| 2189   | Layout 2 | `1c3fa482dd79`  |
| 2183   | Layout 2 | `1c3fa482dd79`  |
| 2179   | Layout 2 | `1c3fa482dd79`  |
| 2171   | Layout 2 | `1c3fa482dd79`  |
| 2163   | Layout 2 | `1c3fa482dd79`  |
| 2156   | Layout 2 | `1c3fa482dd79`  |
| 2151   | Layout 2 | `1c3fa482dd79`  |
| 2147   | Layout 2 | `1c3fa482dd79`  |
| 2142   | Layout 2 | `1c3fa482dd79`  |
| 2138   | Layout 2 | `1c3fa482dd79`  |
| 2134   | Layout 2 | `1c3fa482dd79`  |
| 2130   | Layout 2 | `1c3fa482dd79`  |
| 2122   | Layout 2 | `1c3fa482dd79`  |
| 2107   | Layout 2 | `1c3fa482dd79`  |
| 2098   | Layout 2 | `1c3fa482dd79`  |
| 2089   | Layout 2 | `1c3fa482dd79`  |
| 2081   | Layout 2 | `1c3fa482dd79`  |
| 2073   | Layout 2 | `1c3fa482dd79`  |
| 2067   | Layout 2 | `1c3fa482dd79`  |
| 2063   | Layout 2 | `1c3fa482dd79`  |
| 2059   | Layout 2 | `1c3fa482dd79`  |
| 2052   | Layout 2 | `1c3fa482dd79`  |
| 2044   | Layout 2 | `1c3fa482dd79`  |
| 2039   | Layout 2 | `1c3fa482dd79`  |
| 2032   | Layout 2 | `1c3fa482dd79`  |
| 2025   | Layout 2 | `1c3fa482dd79`  |
| 2011   | Layout 2 | `1c3fa482dd79`  |
| 2005   | Layout 2 | `1c3fa482dd79`  |
| 2000   | Layout 2 | `1c3fa482dd79`  |
| 1996   | Layout 2 | `1c3fa482dd79`  |
| 1991   | Layout 2 | `1c3fa482dd79`  |
| 1985   | Layout 2 | `1c3fa482dd79`  |
| 1980   | Layout 2 | `1c3fa482dd79`  |
| 1969   | Layout 2 | `1c3fa482dd79`  |
| 1964   | Layout 2 | `1c3fa482dd79`  |
| 1958   | Layout 2 | `1c3fa482dd79`  |
| 1950   | Layout 2 | `1c3fa482dd79`  |
| 1945   | Layout 2 | `1c3fa482dd79`  |
| 1937   | Layout 2 | `1c3fa482dd79`  |
| 1933   | Layout 2 | `1c3fa482dd79`  |
| 1927   | Layout 2 | `1c3fa482dd79`  |
| 1921   | Layout 2 | `1c3fa482dd79`  |
| 1914   | Layout 2 | `1c3fa482dd79`  |
| 1908   | Layout 2 | `1c3fa482dd79`  |
| 1897   | Layout 2 | `1c3fa482dd79`  |
| 1892   | Layout 2 | `1c3fa482dd79`  |
| 1886   | Layout 2 | `1c3fa482dd79`  |
| 1881   | Layout 2 | `1c3fa482dd79`  |
| 1871   | Layout 2 | `1c3fa482dd79`  |
| 1866   | Layout 2 | `1c3fa482dd79`  |
| 1862   | Layout 2 | `1c3fa482dd79`  |
| 1854   | Layout 2 | `1c3fa482dd79`  |
| 1846   | Layout 2 | `1c3fa482dd79`  |
| 1838   | Layout 2 | `1c3fa482dd79`  |
| 1832   | Layout 2 | `1c3fa482dd79`  |
| 1826   | Layout 2 | `1c3fa482dd79`  |
| 1822   | Layout 2 | `1c3fa482dd79`  |
| 1818   | Layout 2 | `1c3fa482dd79`  |
| 1804   | Layout 2 | `1c3fa482dd79`  |
| 1794   | Layout 2 | `1c3fa482dd79`  |
| 1790   | Layout 2 | `1c3fa482dd79`  |
| 1784   | Layout 2 | `1c3fa482dd79`  |
| 1774   | Layout 2 | `1c3fa482dd79`  |
| 1771   | Layout 2 | `1c3fa482dd79`  |
| 1762   | Layout 2 | `1c3fa482dd79`  |
| 1759   | Layout 2 | `1c3fa482dd79`  |
| 1754   | Layout 2 | `1c3fa482dd79`  |
| 1749   | Layout 2 | `1c3fa482dd79`  |
| 1743   | Layout 2 | `1c3fa482dd79`  |
| 1737   | Layout 2 | `1c3fa482dd79`  |
| 1731   | Layout 2 | `1c3fa482dd79`  |
| 1725   | Layout 2 | `1c3fa482dd79`  |
| 1717   | Layout 2 | `1c3fa482dd79`  |
| 1710   | Layout 2 | `1c3fa482dd79`  |
| 1704   | Layout 2 | `1c3fa482dd79`  |
| 1698   | Layout 2 | `1c3fa482dd79`  |
| 1690   | Layout 2 | `1c3fa482dd79`  |
| 1685   | Layout 2 | `1c3fa482dd79`  |
| 1680   | Layout 2 | `1c3fa482dd79`  |
| 1674   | Layout 2 | `1c3fa482dd79`  |
| 1668   | Layout 2 | `1c3fa482dd79`  |
| 1659   | Layout 2 | `1c3fa482dd79`  |
| 1649   | Layout 2 | `1c3fa482dd79`  |
| 1642   | Layout 2 | `1c3fa482dd79`  |
| 1636   | Layout 2 | `1c3fa482dd79`  |
| 1628   | Layout 2 | `1c3fa482dd79`  |
| 1622   | Layout 2 | `1c3fa482dd79`  |
| 1614   | Layout 2 | `1c3fa482dd79`  |
| 1608   | Layout 2 | `1c3fa482dd79`  |
| 1602   | Layout 2 | `1c3fa482dd79`  |
| 1598   | Layout 2 | `1c3fa482dd79`  |
| 1594   | Layout 2 | `1c3fa482dd79`  |
| 1590   | Layout 2 | `1c3fa482dd79`  |
| 1587   | Layout 2 | `1c3fa482dd79`  |
| 1584   | Layout 2 | `1c3fa482dd79`  |
| 1579   | Layout 2 | `1c3fa482dd79`  |
| 1572   | Layout 2 | `1c3fa482dd79`  |
| 1565   | Layout 2 | `1c3fa482dd79`  |
| 1559   | Layout 2 | `1c3fa482dd79`  |
| 1554   | Layout 2 | `1c3fa482dd79`  |
| 1547   | Layout 2 | `1c3fa482dd79`  |
| 1537   | Layout 2 | `1c3fa482dd79`  |
| 1529   | Layout 2 | `1c3fa482dd79`  |
| 1524   | Layout 2 | `1c3fa482dd79`  |
| 1519   | Layout 2 | `1c3fa482dd79`  |
| 1509   | Layout 2 | `1c3fa482dd79`  |
| 1506   | Layout 2 | `1c3fa482dd79`  |
| 1504   | Layout 2 | `1c3fa482dd79`  |
| 1500   | Layout 2 | `1c3fa482dd79`  |
| 1493   | Layout 2 | `1c3fa482dd79`  |
| 1489   | Layout 2 | `1c3fa482dd79`  |
| 1485   | Layout 2 | `1c3fa482dd79`  |
| 1481   | Layout 2 | `1c3fa482dd79`  |
| 1474   | Layout 2 | `1c3fa482dd79`  |
| 1466   | Layout 2 | `1c3fa482dd79`  |
| 1462   | Layout 2 | `1c3fa482dd79`  |
| 1459   | Layout 2 | `1c3fa482dd79`  |
| 1453   | Layout 2 | `1c3fa482dd79`  |
| 1450   | Layout 2 | `1c3fa482dd79`  |
| 1445   | Layout 2 | `1c3fa482dd79`  |
| 1439   | Layout 2 | `1c3fa482dd79`  |
| 1433   | Layout 2 | `1c3fa482dd79`  |
| 1430   | Layout 2 | `1c3fa482dd79`  |
| 1426   | Layout 2 | `1c3fa482dd79`  |
| 1421   | Layout 2 | `1c3fa482dd79`  |
| 1417   | Layout 2 | `1c3fa482dd79`  |
| 1416   | Layout 2 | `1c3fa482dd79`  |
| 1409   | Layout 2 | `1c3fa482dd79`  |
| 1405   | Layout 2 | `1c3fa482dd79`  |
| 1401   | Layout 2 | `1c3fa482dd79`  |
| 1396   | Layout 2 | `1c3fa482dd79`  |
| 1391   | Layout 2 | `1c3fa482dd79`  |
| 1390   | Layout 2 | `1c3fa482dd79`  |
| 1386   | Layout 2 | `1c3fa482dd79`  |
| 1381   | Layout 1 | `1c3fa482dd79`  |
| 1379   | Layout 1 | `1c3fa482dd79`  |
| 1372   | Layout 1 | `1c3fa482dd79`  |
| 1366   | No file  | `1c3fa482dd79`  |
| 1364   | No file  | `1c3fa482dd79`  |
| 1363   | No file  | `1c3fa482dd79`  |
| 1360   | No file  | `1c3fa482dd79`  |
| 1358   | No file  | `1c3fa482dd79`  |
| 1355   | No file  | `1c3fa482dd79`  |
| 1351   | No file  | `1c3fa482dd79`  |
| 1348   | No file  | `1c3fa482dd79`  |
| 1346   | No file  | `1c3fa482dd79`  |
| 1341   | No file  | `1c3fa482dd79`  |
| 1340   | No file  | `1c3fa482dd79`  |
| 1338   | No file  | `1c3fa482dd79`  |
| 1335   | No file  | `1c3fa482dd79`  |
| 1333   | No file  | `1c3fa482dd79`  |
| 1329   | No file  | `1c3fa482dd79`  |
| 1327   | No file  | `1c3fa482dd79`  |
| 1324   | No file  | `1c3fa482dd79`  |
| 1321   | No file  | `1c3fa482dd79`  |
| 1319   | No file  | `1c3fa482dd79`  |
| 1318   | No file  | `1c3fa482dd79`  |
| 1316   | No file  | `1c3fa482dd79`  |
| 1313   | No file  | `1c3fa482dd79`  |
| 1311   | No file  | `1c3fa482dd79`  |
| 1309   | No file  | `1c3fa482dd79`  |
| 1304   | No file  | `1c3fa482dd79`  |
| 1292   | No file  | `1c3fa482dd79`  |
| 1286   | No file  | `1c3fa482dd79`  |
| 1280   | No file  | `1c3fa482dd79`  |
| 1276   | No file  | `1c3fa482dd79`  |
| 1267   | No file  | `1c3fa482dd79`  |
| 1261   | No file  | `1c3fa482dd79`  |
| 1256   | No file  | `1c3fa482dd79`  |
| 1250   | No file  | `1c3fa482dd79`  |
| 1246   | No file  | `1c3fa482dd79`  |
| 1239   | No file  | `1c3fa482dd79`  |
| 1230   | No file  | `1c3fa482dd79`  |
| 1226   | No file  | `1c3fa482dd79`  |
| 1220   | No file  | `1c3fa482dd79`  |
| 1217   | No file  | `1c3fa482dd79`  |
| 1211   | No file  | `1c3fa482dd79`  |
| 1210   | No file  | `1c3fa482dd79`  |
| 1208   | No file  | `1c3fa482dd79`  |
| 1203   | No file  | `1c3fa482dd79`  |
| 1197   | No file  | `1c3fa482dd79`  |
| 1194   | No file  | `1c3fa482dd79`  |
| 1192   | No file  | `1c3fa482dd79`  |
| 1187   | No file  | `1c3fa482dd79`  |
| 1183   | No file  | `1c3fa482dd79`  |
| 1177   | No file  | `1c3fa482dd79`  |
| 1173   | No file  | `1c3fa482dd79`  |
| 1167   | No file  | `1c3fa482dd79`  |
| 1164   | No file  | `1c3fa482dd79`  |
| 1156   | No file  | `1c3fa482dd79`  |
| 1149   | No file  | `1c3fa482dd79`  |
| 1144   | No file  | `1c3fa482dd79`  |
| 1137   | No file  | `1c3fa482dd79`  |
| 1132   | No file  | `1c3fa482dd79`  |
| 1127   | No file  | `1c3fa482dd79`  |
| 1122   | No file  | `1c3fa482dd79`  |
| 1118   | No file  | `1c3fa482dd79`  |
| 1114   | No file  | `1c3fa482dd79`  |
| 1109   | No file  | `1c3fa482dd79`  |
| 1102   | No file  | `1c3fa482dd79`  |
| 1096   | No file  | `1c3fa482dd79`  |
| 1088   | No file  | `1c3fa482dd79`  |
| 1081   | No file  | `1c3fa482dd79`  |
| 1076   | No file  | `1c3fa482dd79`  |
| 1069   | No file  | `1c3fa482dd79`  |
| 1064   | No file  | `1c3fa482dd79`  |
| 1058   | No file  | `1c3fa482dd79`  |
| 1051   | No file  | `1c3fa482dd79`  |
| 1044   | No file  | `1c3fa482dd79`  |
| 1036   | No file  | `1c3fa482dd79`  |
| 1026   | No file  | `1c3fa482dd79`  |
| 1016   | No file  | `1c3fa482dd79`  |
| 1009   | No file  | `1c3fa482dd79`  |
| 1005   | No file  | `1c3fa482dd79`  |
| 1000   | No file  | `1c3fa482dd79`  |
| 998    | No file  | `1c3fa482dd79`  |
| 990    | No file  | `1c3fa482dd79`  |
| 979    | No file  | `1c3fa482dd79`  |
| 972    | No file  | `1c3fa482dd79`  |
| 963    | No file  | `1c3fa482dd79`  |
| 955    | No file  | `1c3fa482dd79`  |
| 946    | No file  | `1c3fa482dd79`  |
| 938    | No file  | `1c3fa482dd79`  |
| 927    | No file  | `1c3fa482dd79`  |
| 911    | No file  | `1c3fa482dd79`  |
| 904    | No file  | `1c3fa482dd79`  |
| 899    | No file  | `1c3fa482dd79`  |
| 894    | No file  | `1c3fa482dd79`  |
| 885    | No file  | `1c3fa482dd79`  |
| 879    | No file  | `1c3fa482dd79`  |
| 872    | No file  | `1c3fa482dd79`  |
| 864    | No file  | `1c3fa482dd79`  |
| 855    | No file  | `1c3fa482dd79`  |
| 853    | No file  | `1c3fa482dd79`  |
| 845    | No file  | `1c3fa482dd79`  |
| 837    | No file  | `1c3fa482dd79`  |
| 829    | No file  | `1c3fa482dd79`  |
| 822    | No file  | `1c3fa482dd79`  |
| 814    | No file  | `1c3fa482dd79`  |
| 805    | No file  | `1c3fa482dd79`  |
| 794    | No file  | `1c3fa482dd79`  |
| 787    | No file  | `1c3fa482dd79`  |
| 780    | No file  | `1c3fa482dd79`  |
| 771    | No file  | `1c3fa482dd79`  |
| 760    | No file  | `1c3fa482dd79`  |
| 748    | No file  | `1c3fa482dd79`  |
| 741    | No file  | `1c3fa482dd79`  |
| 736    | No file  | `1c3fa482dd79`  |
| 731    | No file  | `1c3fa482dd79`  |
| 723    | No file  | `1c3fa482dd79`  |
| 711    | No file  | `1c3fa482dd79`  |
| 707    | No file  | `1c3fa482dd79`  |
| 697    | No file  | `1c3fa482dd79`  |
| 689    | No file  | `1c3fa482dd79`  |
| 683    | No file  | `1c3fa482dd79`  |
| 678    | No file  | `1c3fa482dd79`  |
| 670    | No file  | `1c3fa482dd79`  |
| 661    | No file  | `1c3fa482dd79`  |
| 656    | No file  | `1c3fa482dd79`  |
| 652    | No file  | `1c3fa482dd79`  |
| 643    | No file  | `1c3fa482dd79`  |
| 637    | No file  | `1c3fa482dd79`  |
| 630    | No file  | `1c3fa482dd79`  |
| 627    | No file  | `1c3fa482dd79`  |
| 621    | No file  | `1c3fa482dd79`  |
| 617    | No file  | `1c3fa482dd79`  |
| 615    | No file  | `1c3fa482dd79`  |
| 606    | No file  | `1c3fa482dd79`  |
| 599    | No file  | `1c3fa482dd79`  |
| 592    | No file  | `1c3fa482dd79`  |
| 586    | No file  | `1c3fa482dd79`  |
| 577    | No file  | `1c3fa482dd79`  |
| 569    | No file  | `1c3fa482dd79`  |
| 561    | No file  | `1c3fa482dd79`  |
| 554    | No file  | `1c3fa482dd79`  |
| 542    | No file  | `1c3fa482dd79`  |
| 532    | No file  | `1c3fa482dd79`  |
| 531    | No file  | `1c3fa482dd79`  |
| 526    | No file  | `1c3fa482dd79`  |
| 521    | No file  | `1c3fa482dd79`  |
| 517    | No file  | `1c3fa482dd79`  |
| 510    | No file  | `1c3fa482dd79`  |
| 508    | No file  | `1c3fa482dd79`  |
| 504    | No file  | `1c3fa482dd79`  |
| 497    | No file  | `1c3fa482dd79`  |
| 491    | No file  | `1c3fa482dd79`  |
| 485    | No file  | `1c3fa482dd79`  |
| 478    | No file  | `1c3fa482dd79`  |
| 472    | No file  | `1c3fa482dd79`  |
| 466    | No file  | `1c3fa482dd79`  |
| 457    | No file  | `1c3fa482dd79`  |
| 452    | No file  | `1c3fa482dd79`  |
| 449    | No file  | `1c3fa482dd79`  |
| 435    | No file  | `1c3fa482dd79`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field        | Notes                                          |
| ------------------- | ------------ | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32          | count        | Number of rows, `2` on every client           |
| `+0x08`             | Row[count]   | rows         | See Row                                        |
| `rows+0x00`         | String Table | string_table | See String Table                               |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32          | zero         | Always `0`                                     |

### Row (variable: 8 bytes + costs)

| Offset  | Type             | Field      | Notes                                                        |
| ------- | ---------------- | ---------- | ------------------------------------------------------------ |
| `+0x00` | u32              | cost_index | The stat, `39` AP or `12` damage reduction. See Cost Indexes |
| `+0x04` | u32              | cost_count | Number of `costs`                                            |
| `+0x08` | Cost[cost_count] | costs      | See Cost, ascending by base value                            |

### Cost (8 bytes)

| Offset  | Type | Field      | Notes                                                             |
| ------- | ---- | ---------- | ----------------------------------------------------------------- |
| `+0x00` | u32  | base_value | `1`, then `240` to `309` for index `39`, `300` to `500` for `12` |
| `+0x04` | f32  | cost_value | Cost from this base value on, `2` to `20` and `1` to `9`          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Layout 1

The file has no rows, and one more u32 follows them.

### File Layout

| Offset              | Type         | Field           | Notes                      |
| ------------------- | ------------ | --------------- | -------------------------- |
| `+0x00`             | char[4]      | magic           | ASCII `PABR`               |
| `+0x04`             | u32          | count           | `0` on every client        |
| `+0x08`             | Row[count]   | rows            |                            |
| `rows+0x00`         | u32          | unknown_rows_00 | `0` on every client        |
| `rows+0x04`         | String Table | string_table    |                            |
| `string_table+0x00` | u32          | table_start     |                            |
| `string_table+0x04` | u32          | zero            |                            |

## Cost Indexes

The decompiled version 1784 server code adds up 42 stats over a player's
equipment, and `cost_index` is a place in that array. `39` is the AP of the
player's attack kind, `ap_display` in
[`enchantstaticstatus.dbss`](../dbss/enchantstaticstatus_dbss.md). `12` is the
damage reduction of the three attack kinds added together. `base_value` is a
value of that stat and `cost_value` the cost per point from there on: AP 240
costs 480, and with 5 points at `2` more, AP 245 costs 490.

## Field Names

The `SetCost` sheet of the version 1784 server datasheets has the columns
`CostIndex`, `BaseValue` and `CostValue`. Its 31 rows equal the 31 costs of
the client 1784 file, in order.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layout in `_bss/pabr_values/siegeoption_tables.py`.

## Open Questions

### Rows of Layout 1

Every file of Layout 1 is empty, so its row and `unknown_rows_00` are not
confirmed. It can be the count of a second list.
