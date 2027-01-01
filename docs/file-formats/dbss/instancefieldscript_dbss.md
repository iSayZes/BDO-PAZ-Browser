# `instancefieldscript.dbss` Format

## Purpose

The stages of an instance that is entered stage by stage, the illusions
`제 1의 환상 - 야만` ("The 1st Illusion - Savage") to the tenth: names, energy
cost, the knowledge that must be known, the coupons for direct entry and
whether the stage is open. Companion `instancefieldscriptoffset.dbss` lists
where each stage sits. The last client with the files is 3203.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records       | Row bytes               |
| ------ | -------------- | -------------------------------- | ----- | ------------- | ----------------------- |
| 3      | 1311 and later | `instancefieldscript.dbss`       | 884   | 10 Stage      | 80 to 92, 88 on average |
| 3      | 1311 and later | `instancefieldscriptoffset.dbss` | 132   | 10 Offset Row | 12                      |
| 2      | 1280 to 1309   | `instancefieldscript.dbss`       | 812   | 10 Stage      | 80 to 84, 80 on average |
| 2      | 1280 to 1309   | `instancefieldscriptoffset.dbss` | 132   | 10 Offset Row | 12                      |
| 1      | 1276           | `instancefieldscript.dbss`       | 772   | 10 Stage      | 76 to 80, 76 on average |
| 1      | 1276           | `instancefieldscriptoffset.dbss` | 132   | 10 Offset Row | 12                      |

| Layout | File                             | Known          | Unknown       |
| ------ | -------------------------------- | -------------- | ------------- |
| 3      | `instancefieldscript.dbss`       | 844 B (95.5%)  | 40 B (4.5%)   |
| 3      | `instancefieldscriptoffset.dbss` | 132 B (100.0%) | 0 B (0.0%)    |
| 2      | `instancefieldscript.dbss`       | 692 B (85.2%)  | 120 B (14.8%) |
| 2      | `instancefieldscriptoffset.dbss` | 132 B (100.0%) | 0 B (0.0%)    |
| 1      | `instancefieldscript.dbss`       | 692 B (89.6%)  | 80 B (10.4%)  |
| 1      | `instancefieldscriptoffset.dbss` | 132 B (100.0%) | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `d286f455f280`  |
| 3561   | No file  | `d286f455f280`  |
| 3537   | No file  | `d286f455f280`  |
| 3483   | No file  | `d286f455f280`  |
| 3482   | No file  | `d286f455f280`  |
| 3474   | No file  | `d286f455f280`  |
| 3473   | No file  | `d286f455f280`  |
| 3464   | No file  | `d286f455f280`  |
| 3458   | No file  | `d286f455f280`  |
| 3454   | No file  | `d286f455f280`  |
| 3444   | No file  | `d286f455f280`  |
| 3435   | No file  | `d286f455f280`  |
| 3426   | No file  | `d286f455f280`  |
| 3418   | No file  | `d286f455f280`  |
| 3412   | No file  | `d286f455f280`  |
| 3402   | No file  | `d286f455f280`  |
| 3396   | No file  | `d286f455f280`  |
| 3387   | No file  | `d286f455f280`  |
| 3381   | No file  | `d286f455f280`  |
| 3373   | No file  | `d286f455f280`  |
| 3364   | No file  | `d286f455f280`  |
| 3356   | No file  | `d286f455f280`  |
| 3349   | No file  | `d286f455f280`  |
| 3342   | No file  | `d286f455f280`  |
| 3335   | No file  | `d286f455f280`  |
| 3326   | No file  | `d286f455f280`  |
| 3321   | No file  | `d286f455f280`  |
| 3314   | No file  | `d286f455f280`  |
| 3303   | No file  | `d286f455f280`  |
| 3302   | No file  | `d286f455f280`  |
| 3293   | No file  | `d286f455f280`  |
| 3283   | No file  | `d286f455f280`  |
| 3275   | No file  | `d286f455f280`  |
| 3267   | No file  | `d286f455f280`  |
| 3258   | No file  | `d286f455f280`  |
| 3251   | No file  | `d286f455f280`  |
| 3242   | No file  | `d286f455f280`  |
| 3235   | No file  | `d286f455f280`  |
| 3229   | No file  | `d286f455f280`  |
| 3212   | No file  | `d286f455f280`  |
| 3203   | Layout 3 | `d286f455f280`  |
| 3193   | Layout 3 | `d286f455f280`  |
| 3186   | Layout 3 | `d286f455f280`  |
| 3177   | Layout 3 | `d286f455f280`  |
| 3169   | Layout 3 | `d286f455f280`  |
| 3158   | Layout 3 | `d286f455f280`  |
| 3151   | Layout 3 | `d286f455f280`  |
| 3144   | Layout 3 | `d286f455f280`  |
| 3133   | Layout 3 | `d286f455f280`  |
| 3125   | Layout 3 | `d286f455f280`  |
| 3118   | Layout 3 | `d286f455f280`  |
| 3111   | Layout 3 | `d286f455f280`  |
| 3103   | Layout 3 | `d286f455f280`  |
| 3095   | Layout 3 | `d286f455f280`  |
| 3086   | Layout 3 | `d286f455f280`  |
| 3072   | Layout 3 | `d286f455f280`  |
| 3062   | Layout 3 | `d286f455f280`  |
| 3052   | Layout 3 | `d286f455f280`  |
| 3045   | Layout 3 | `d286f455f280`  |
| 3037   | Layout 3 | `d286f455f280`  |
| 3030   | Layout 3 | `d286f455f280`  |
| 3021   | Layout 3 | `d286f455f280`  |
| 3012   | Layout 3 | `d286f455f280`  |
| 3002   | Layout 3 | `d286f455f280`  |
| 2995   | Layout 3 | `d286f455f280`  |
| 2987   | Layout 3 | `d286f455f280`  |
| 2978   | Layout 3 | `d286f455f280`  |
| 2970   | Layout 3 | `d286f455f280`  |
| 2959   | Layout 3 | `d286f455f280`  |
| 2951   | Layout 3 | `d286f455f280`  |
| 2942   | Layout 3 | `d286f455f280`  |
| 2935   | Layout 3 | `d286f455f280`  |
| 2932   | Layout 3 | `d286f455f280`  |
| 2923   | Layout 3 | `d286f455f280`  |
| 2919   | Layout 3 | `d286f455f280`  |
| 2907   | Layout 3 | `d286f455f280`  |
| 2900   | Layout 3 | `d286f455f280`  |
| 2891   | Layout 3 | `d286f455f280`  |
| 2882   | Layout 3 | `d286f455f280`  |
| 2872   | Layout 3 | `d286f455f280`  |
| 2863   | Layout 3 | `d286f455f280`  |
| 2855   | Layout 3 | `d286f455f280`  |
| 2849   | Layout 3 | `d286f455f280`  |
| 2844   | Layout 3 | `d286f455f280`  |
| 2834   | Layout 3 | `d286f455f280`  |
| 2825   | Layout 3 | `d286f455f280`  |
| 2819   | Layout 3 | `d286f455f280`  |
| 2811   | Layout 3 | `d286f455f280`  |
| 2803   | Layout 3 | `d286f455f280`  |
| 2794   | Layout 3 | `d286f455f280`  |
| 2783   | Layout 3 | `d286f455f280`  |
| 2774   | Layout 3 | `d286f455f280`  |
| 2765   | Layout 3 | `d286f455f280`  |
| 2756   | Layout 3 | `d286f455f280`  |
| 2750   | Layout 3 | `d286f455f280`  |
| 2743   | Layout 3 | `d286f455f280`  |
| 2736   | Layout 3 | `d286f455f280`  |
| 2726   | Layout 3 | `d286f455f280`  |
| 2717   | Layout 3 | `d286f455f280`  |
| 2709   | Layout 3 | `d286f455f280`  |
| 2703   | Layout 3 | `d286f455f280`  |
| 2695   | Layout 3 | `d286f455f280`  |
| 2684   | Layout 3 | `d286f455f280`  |
| 2672   | Layout 3 | `d286f455f280`  |
| 2665   | Layout 3 | `d286f455f280`  |
| 2657   | Layout 3 | `d286f455f280`  |
| 2649   | Layout 3 | `d286f455f280`  |
| 2644   | Layout 3 | `d286f455f280`  |
| 2637   | Layout 3 | `d286f455f280`  |
| 2629   | Layout 3 | `d286f455f280`  |
| 2619   | Layout 3 | `d286f455f280`  |
| 2612   | Layout 3 | `d286f455f280`  |
| 2606   | Layout 3 | `d286f455f280`  |
| 2602   | Layout 3 | `d286f455f280`  |
| 2601   | Layout 3 | `d286f455f280`  |
| 2592   | Layout 3 | `d286f455f280`  |
| 2583   | Layout 3 | `d286f455f280`  |
| 2575   | Layout 3 | `d286f455f280`  |
| 2567   | Layout 3 | `d286f455f280`  |
| 2560   | Layout 3 | `d286f455f280`  |
| 2553   | Layout 3 | `d286f455f280`  |
| 2545   | Layout 3 | `d286f455f280`  |
| 2538   | Layout 3 | `d286f455f280`  |
| 2529   | Layout 3 | `d286f455f280`  |
| 2519   | Layout 3 | `d286f455f280`  |
| 2513   | Layout 3 | `d286f455f280`  |
| 2510   | Layout 3 | `d286f455f280`  |
| 2507   | Layout 3 | `d286f455f280`  |
| 2503   | Layout 3 | `d286f455f280`  |
| 2498   | Layout 3 | `d286f455f280`  |
| 2492   | Layout 3 | `d286f455f280`  |
| 2487   | Layout 3 | `d286f455f280`  |
| 2480   | Layout 3 | `d286f455f280`  |
| 2474   | Layout 3 | `d286f455f280`  |
| 2468   | Layout 3 | `d286f455f280`  |
| 2460   | Layout 3 | `d286f455f280`  |
| 2453   | Layout 3 | `d286f455f280`  |
| 2444   | Layout 3 | `d286f455f280`  |
| 2438   | Layout 3 | `d286f455f280`  |
| 2434   | Layout 3 | `d286f455f280`  |
| 2429   | Layout 3 | `d286f455f280`  |
| 2421   | Layout 3 | `d286f455f280`  |
| 2414   | Layout 3 | `d286f455f280`  |
| 2407   | Layout 3 | `d286f455f280`  |
| 2401   | Layout 3 | `d286f455f280`  |
| 2397   | Layout 3 | `d286f455f280`  |
| 2393   | Layout 3 | `d286f455f280`  |
| 2384   | Layout 3 | `d286f455f280`  |
| 2378   | Layout 3 | `d286f455f280`  |
| 2372   | Layout 3 | `d286f455f280`  |
| 2358   | Layout 3 | `d286f455f280`  |
| 2352   | Layout 3 | `d286f455f280`  |
| 2347   | Layout 3 | `d286f455f280`  |
| 2343   | Layout 3 | `d286f455f280`  |
| 2335   | Layout 3 | `d286f455f280`  |
| 2327   | Layout 3 | `d286f455f280`  |
| 2324   | Layout 3 | `d286f455f280`  |
| 2319   | Layout 3 | `d286f455f280`  |
| 2313   | Layout 3 | `d286f455f280`  |
| 2308   | Layout 3 | `d286f455f280`  |
| 2302   | Layout 3 | `d286f455f280`  |
| 2295   | Layout 3 | `d286f455f280`  |
| 2290   | Layout 3 | `d286f455f280`  |
| 2284   | Layout 3 | `d286f455f280`  |
| 2276   | Layout 3 | `d286f455f280`  |
| 2269   | Layout 3 | `d286f455f280`  |
| 2259   | Layout 3 | `d286f455f280`  |
| 2250   | Layout 3 | `d286f455f280`  |
| 2243   | Layout 3 | `d286f455f280`  |
| 2235   | Layout 3 | `d286f455f280`  |
| 2229   | Layout 3 | `d286f455f280`  |
| 2224   | Layout 3 | `d286f455f280`  |
| 2218   | Layout 3 | `d286f455f280`  |
| 2215   | Layout 3 | `d286f455f280`  |
| 2207   | Layout 3 | `d286f455f280`  |
| 2203   | Layout 3 | `d286f455f280`  |
| 2196   | Layout 3 | `d286f455f280`  |
| 2192   | Layout 3 | `d286f455f280`  |
| 2189   | Layout 3 | `d286f455f280`  |
| 2183   | Layout 3 | `d286f455f280`  |
| 2179   | Layout 3 | `d286f455f280`  |
| 2171   | Layout 3 | `d286f455f280`  |
| 2163   | Layout 3 | `d286f455f280`  |
| 2156   | Layout 3 | `d286f455f280`  |
| 2151   | Layout 3 | `d286f455f280`  |
| 2147   | Layout 3 | `d286f455f280`  |
| 2142   | Layout 3 | `d286f455f280`  |
| 2138   | Layout 3 | `d286f455f280`  |
| 2134   | Layout 3 | `d286f455f280`  |
| 2130   | Layout 3 | `d286f455f280`  |
| 2122   | Layout 3 | `d286f455f280`  |
| 2107   | Layout 3 | `d286f455f280`  |
| 2098   | Layout 3 | `d286f455f280`  |
| 2089   | Layout 3 | `d286f455f280`  |
| 2081   | Layout 3 | `d286f455f280`  |
| 2073   | Layout 3 | `d286f455f280`  |
| 2067   | Layout 3 | `d286f455f280`  |
| 2063   | Layout 3 | `d286f455f280`  |
| 2059   | Layout 3 | `d286f455f280`  |
| 2052   | Layout 3 | `d286f455f280`  |
| 2044   | Layout 3 | `d286f455f280`  |
| 2039   | Layout 3 | `d286f455f280`  |
| 2032   | Layout 3 | `d286f455f280`  |
| 2025   | Layout 3 | `d286f455f280`  |
| 2011   | Layout 3 | `d286f455f280`  |
| 2005   | Layout 3 | `d286f455f280`  |
| 2000   | Layout 3 | `d286f455f280`  |
| 1996   | Layout 3 | `d286f455f280`  |
| 1991   | Layout 3 | `d286f455f280`  |
| 1985   | Layout 3 | `d286f455f280`  |
| 1980   | Layout 3 | `d286f455f280`  |
| 1969   | Layout 3 | `d286f455f280`  |
| 1964   | Layout 3 | `d286f455f280`  |
| 1958   | Layout 3 | `d286f455f280`  |
| 1950   | Layout 3 | `d286f455f280`  |
| 1945   | Layout 3 | `d286f455f280`  |
| 1937   | Layout 3 | `d286f455f280`  |
| 1933   | Layout 3 | `d286f455f280`  |
| 1927   | Layout 3 | `d286f455f280`  |
| 1921   | Layout 3 | `d286f455f280`  |
| 1914   | Layout 3 | `d286f455f280`  |
| 1908   | Layout 3 | `d286f455f280`  |
| 1897   | Layout 3 | `d286f455f280`  |
| 1892   | Layout 3 | `d286f455f280`  |
| 1886   | Layout 3 | `d286f455f280`  |
| 1881   | Layout 3 | `d286f455f280`  |
| 1871   | Layout 3 | `d286f455f280`  |
| 1866   | Layout 3 | `d286f455f280`  |
| 1862   | Layout 3 | `d286f455f280`  |
| 1854   | Layout 3 | `d286f455f280`  |
| 1846   | Layout 3 | `d286f455f280`  |
| 1838   | Layout 3 | `d286f455f280`  |
| 1832   | Layout 3 | `d286f455f280`  |
| 1826   | Layout 3 | `d286f455f280`  |
| 1822   | Layout 3 | `d286f455f280`  |
| 1818   | Layout 3 | `d286f455f280`  |
| 1804   | Layout 3 | `d286f455f280`  |
| 1794   | Layout 3 | `d286f455f280`  |
| 1790   | Layout 3 | `d286f455f280`  |
| 1784   | Layout 3 | `d286f455f280`  |
| 1774   | Layout 3 | `d286f455f280`  |
| 1771   | Layout 3 | `d286f455f280`  |
| 1762   | Layout 3 | `d286f455f280`  |
| 1759   | Layout 3 | `d286f455f280`  |
| 1754   | Layout 3 | `d286f455f280`  |
| 1749   | Layout 3 | `d286f455f280`  |
| 1743   | Layout 3 | `d286f455f280`  |
| 1737   | Layout 3 | `d286f455f280`  |
| 1731   | Layout 3 | `d286f455f280`  |
| 1725   | Layout 3 | `d286f455f280`  |
| 1717   | Layout 3 | `d286f455f280`  |
| 1710   | Layout 3 | `d286f455f280`  |
| 1704   | Layout 3 | `d286f455f280`  |
| 1698   | Layout 3 | `d286f455f280`  |
| 1690   | Layout 3 | `d286f455f280`  |
| 1685   | Layout 3 | `d286f455f280`  |
| 1680   | Layout 3 | `d286f455f280`  |
| 1674   | Layout 3 | `d286f455f280`  |
| 1668   | Layout 3 | `d286f455f280`  |
| 1659   | Layout 3 | `d286f455f280`  |
| 1649   | Layout 3 | `d286f455f280`  |
| 1642   | Layout 3 | `d286f455f280`  |
| 1636   | Layout 3 | `d286f455f280`  |
| 1628   | Layout 3 | `d286f455f280`  |
| 1622   | Layout 3 | `d286f455f280`  |
| 1614   | Layout 3 | `d286f455f280`  |
| 1608   | Layout 3 | `d286f455f280`  |
| 1602   | Layout 3 | `d286f455f280`  |
| 1598   | Layout 3 | `d286f455f280`  |
| 1594   | Layout 3 | `d286f455f280`  |
| 1590   | Layout 3 | `d286f455f280`  |
| 1587   | Layout 3 | `d286f455f280`  |
| 1584   | Layout 3 | `d286f455f280`  |
| 1579   | Layout 3 | `d286f455f280`  |
| 1572   | Layout 3 | `d286f455f280`  |
| 1565   | Layout 3 | `d286f455f280`  |
| 1559   | Layout 3 | `d286f455f280`  |
| 1554   | Layout 3 | `d286f455f280`  |
| 1547   | Layout 3 | `d286f455f280`  |
| 1537   | Layout 3 | `d286f455f280`  |
| 1529   | Layout 3 | `d286f455f280`  |
| 1524   | Layout 3 | `d286f455f280`  |
| 1519   | Layout 3 | `d286f455f280`  |
| 1509   | Layout 3 | `d286f455f280`  |
| 1506   | Layout 3 | `d286f455f280`  |
| 1504   | Layout 3 | `d286f455f280`  |
| 1500   | Layout 3 | `d286f455f280`  |
| 1493   | Layout 3 | `d286f455f280`  |
| 1489   | Layout 3 | `d286f455f280`  |
| 1485   | Layout 3 | `d286f455f280`  |
| 1481   | Layout 3 | `d286f455f280`  |
| 1474   | Layout 3 | `d286f455f280`  |
| 1466   | Layout 3 | `d286f455f280`  |
| 1462   | Layout 3 | `d286f455f280`  |
| 1459   | Layout 3 | `d286f455f280`  |
| 1453   | Layout 3 | `d286f455f280`  |
| 1450   | Layout 3 | `d286f455f280`  |
| 1445   | Layout 3 | `d286f455f280`  |
| 1439   | Layout 3 | `d286f455f280`  |
| 1433   | Layout 3 | `d286f455f280`  |
| 1430   | Layout 3 | `d286f455f280`  |
| 1426   | Layout 3 | `d286f455f280`  |
| 1421   | Layout 3 | `d286f455f280`  |
| 1417   | Layout 3 | `d286f455f280`  |
| 1416   | Layout 3 | `d286f455f280`  |
| 1409   | Layout 3 | `d286f455f280`  |
| 1405   | Layout 3 | `d286f455f280`  |
| 1401   | Layout 3 | `d286f455f280`  |
| 1396   | Layout 3 | `d286f455f280`  |
| 1391   | Layout 3 | `d286f455f280`  |
| 1390   | Layout 3 | `d286f455f280`  |
| 1386   | Layout 3 | `d286f455f280`  |
| 1381   | Layout 3 | `d286f455f280`  |
| 1379   | Layout 3 | `d286f455f280`  |
| 1372   | Layout 3 | `d286f455f280`  |
| 1366   | Layout 3 | `d286f455f280`  |
| 1364   | Layout 3 | `d286f455f280`  |
| 1363   | Layout 3 | `d286f455f280`  |
| 1360   | Layout 3 | `d286f455f280`  |
| 1358   | Layout 3 | `d286f455f280`  |
| 1355   | Layout 3 | `d286f455f280`  |
| 1351   | Layout 3 | `d286f455f280`  |
| 1348   | Layout 3 | `d286f455f280`  |
| 1346   | Layout 3 | `d286f455f280`  |
| 1341   | Layout 3 | `d286f455f280`  |
| 1340   | Layout 3 | `d286f455f280`  |
| 1338   | Layout 3 | `d286f455f280`  |
| 1335   | Layout 3 | `d286f455f280`  |
| 1333   | Layout 3 | `d286f455f280`  |
| 1329   | Layout 3 | `d286f455f280`  |
| 1327   | Layout 3 | `d286f455f280`  |
| 1324   | Layout 3 | `d286f455f280`  |
| 1321   | Layout 3 | `d286f455f280`  |
| 1319   | Layout 3 | `d286f455f280`  |
| 1318   | Layout 3 | `d286f455f280`  |
| 1316   | Layout 3 | `d286f455f280`  |
| 1313   | Layout 3 | `d286f455f280`  |
| 1311   | Layout 3 | `d286f455f280`  |
| 1309   | Layout 2 | `d286f455f280`  |
| 1304   | Layout 2 | `d286f455f280`  |
| 1292   | Layout 2 | `d286f455f280`  |
| 1286   | Layout 2 | `d286f455f280`  |
| 1280   | Layout 2 | `d286f455f280`  |
| 1276   | Layout 1 | `d286f455f280`  |
| 1267   | No file  | `d286f455f280`  |
| 1261   | No file  | `d286f455f280`  |
| 1256   | No file  | `d286f455f280`  |
| 1250   | No file  | `d286f455f280`  |
| 1246   | No file  | `d286f455f280`  |
| 1239   | No file  | `d286f455f280`  |
| 1230   | No file  | `d286f455f280`  |
| 1226   | No file  | `d286f455f280`  |
| 1220   | No file  | `d286f455f280`  |
| 1217   | No file  | `d286f455f280`  |
| 1211   | No file  | `d286f455f280`  |
| 1210   | No file  | `d286f455f280`  |
| 1208   | No file  | `d286f455f280`  |
| 1203   | No file  | `d286f455f280`  |
| 1197   | No file  | `d286f455f280`  |
| 1194   | No file  | `d286f455f280`  |
| 1192   | No file  | `d286f455f280`  |
| 1187   | No file  | `d286f455f280`  |
| 1183   | No file  | `d286f455f280`  |
| 1177   | No file  | `d286f455f280`  |
| 1173   | No file  | `d286f455f280`  |
| 1167   | No file  | `d286f455f280`  |
| 1164   | No file  | `d286f455f280`  |
| 1156   | No file  | `d286f455f280`  |
| 1149   | No file  | `d286f455f280`  |
| 1144   | No file  | `d286f455f280`  |
| 1137   | No file  | `d286f455f280`  |
| 1132   | No file  | `d286f455f280`  |
| 1127   | No file  | `d286f455f280`  |
| 1122   | No file  | `d286f455f280`  |
| 1118   | No file  | `d286f455f280`  |
| 1114   | No file  | `d286f455f280`  |
| 1109   | No file  | `d286f455f280`  |
| 1102   | No file  | `d286f455f280`  |
| 1096   | No file  | `d286f455f280`  |
| 1088   | No file  | `d286f455f280`  |
| 1081   | No file  | `d286f455f280`  |
| 1076   | No file  | `d286f455f280`  |
| 1069   | No file  | `d286f455f280`  |
| 1064   | No file  | `d286f455f280`  |
| 1058   | No file  | `d286f455f280`  |
| 1051   | No file  | `d286f455f280`  |
| 1044   | No file  | `d286f455f280`  |
| 1036   | No file  | `d286f455f280`  |
| 1026   | No file  | `d286f455f280`  |
| 1016   | No file  | `d286f455f280`  |
| 1009   | No file  | `d286f455f280`  |
| 1005   | No file  | `d286f455f280`  |
| 1000   | No file  | `d286f455f280`  |
| 998    | No file  | `d286f455f280`  |
| 990    | No file  | `d286f455f280`  |
| 979    | No file  | `d286f455f280`  |
| 972    | No file  | `d286f455f280`  |
| 963    | No file  | `d286f455f280`  |
| 955    | No file  | `d286f455f280`  |
| 946    | No file  | `d286f455f280`  |
| 938    | No file  | `d286f455f280`  |
| 927    | No file  | `d286f455f280`  |
| 911    | No file  | `d286f455f280`  |
| 904    | No file  | `d286f455f280`  |
| 899    | No file  | `d286f455f280`  |
| 894    | No file  | `d286f455f280`  |
| 885    | No file  | `d286f455f280`  |
| 879    | No file  | `d286f455f280`  |
| 872    | No file  | `d286f455f280`  |
| 864    | No file  | `d286f455f280`  |
| 855    | No file  | `d286f455f280`  |
| 853    | No file  | `d286f455f280`  |
| 845    | No file  | `d286f455f280`  |
| 837    | No file  | `d286f455f280`  |
| 829    | No file  | `d286f455f280`  |
| 822    | No file  | `d286f455f280`  |
| 814    | No file  | `d286f455f280`  |
| 805    | No file  | `d286f455f280`  |
| 794    | No file  | `d286f455f280`  |
| 787    | No file  | `d286f455f280`  |
| 780    | No file  | `d286f455f280`  |
| 771    | No file  | `d286f455f280`  |
| 760    | No file  | `d286f455f280`  |
| 748    | No file  | `d286f455f280`  |
| 741    | No file  | `d286f455f280`  |
| 736    | No file  | `d286f455f280`  |
| 731    | No file  | `d286f455f280`  |
| 723    | No file  | `d286f455f280`  |
| 711    | No file  | `d286f455f280`  |
| 707    | No file  | `d286f455f280`  |
| 697    | No file  | `d286f455f280`  |
| 689    | No file  | `d286f455f280`  |
| 683    | No file  | `d286f455f280`  |
| 678    | No file  | `d286f455f280`  |
| 670    | No file  | `d286f455f280`  |
| 661    | No file  | `d286f455f280`  |
| 656    | No file  | `d286f455f280`  |
| 652    | No file  | `d286f455f280`  |
| 643    | No file  | `d286f455f280`  |
| 637    | No file  | `d286f455f280`  |
| 630    | No file  | `d286f455f280`  |
| 627    | No file  | `d286f455f280`  |
| 621    | No file  | `d286f455f280`  |
| 617    | No file  | `d286f455f280`  |
| 615    | No file  | `d286f455f280`  |
| 606    | No file  | `d286f455f280`  |
| 599    | No file  | `d286f455f280`  |
| 592    | No file  | `d286f455f280`  |
| 586    | No file  | `d286f455f280`  |
| 577    | No file  | `d286f455f280`  |
| 569    | No file  | `d286f455f280`  |
| 561    | No file  | `d286f455f280`  |
| 554    | No file  | `d286f455f280`  |
| 542    | No file  | `d286f455f280`  |
| 532    | No file  | `d286f455f280`  |
| 531    | No file  | `d286f455f280`  |
| 526    | No file  | `d286f455f280`  |
| 521    | No file  | `d286f455f280`  |
| 517    | No file  | `d286f455f280`  |
| 510    | No file  | `d286f455f280`  |
| 508    | No file  | `d286f455f280`  |
| 504    | No file  | `d286f455f280`  |
| 497    | No file  | `d286f455f280`  |
| 491    | No file  | `d286f455f280`  |
| 485    | No file  | `d286f455f280`  |
| 478    | No file  | `d286f455f280`  |
| 472    | No file  | `d286f455f280`  |
| 466    | No file  | `d286f455f280`  |
| 457    | No file  | `d286f455f280`  |
| 452    | No file  | `d286f455f280`  |
| 449    | No file  | `d286f455f280`  |
| 435    | No file  | `d286f455f280`  |

<!-- versions:end -->

## Companion Files

| File | Required | Role |
| ---- | -------- | ---- |
| `instancefieldscriptoffset.dbss` | Optional | Offset and size of each stage. The parser walks the main file without it |
| `languagedata_en.loc` | Optional | Knowledge names (type 34) |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | field_count | Number of instance fields, `1` |
| `+0x04` | Field[field_count] | fields | See Field |

### Field (variable: 4 bytes + stages)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | stage_count | `10` on client 1784 |
| `+0x04` | Stage[stage_count] | stages | See Stage |

A field has no key of its own, each stage repeats it.

### Stage (variable: 44 bytes + texts + list)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | `0`. Together with `instance_type` the instance field key, as in [`instancefieldcommon.bss`](../bss/instancefieldcommon_bss.md) |
| `+0x02` | u16 | instance_type | `3` |
| `+0x04` | u32 | instance_field_type_index | Stage number from `0` |
| `+0x08` | str16 | ui_name_kr | Korean stage name |
| `ui_name_kr+0x00` | str16 | ui_simple_name_kr | Korean short name, `제1의 환상` |
| `ui_simple_name_kr+0x00` | u16 | need_life_point | Energy the entry costs, `100` |
| `ui_simple_name_kr+0x02` | u64 | need_knowledge_count | Number of `need_knowledge_for_clear`, `0` to `2` |
| `ui_simple_name_kr+0x0A` | u32[need_knowledge_count] | need_knowledge_for_clear | Knowledge keys: the stage before and the stage itself |
| `need_knowledge_for_clear+0x00` | u8 | is_not_open | `0` when the stage is open |
| `need_knowledge_for_clear+0x01` | u8 | is_not_direct_enter | `0` when the stage can be entered directly |
| `need_knowledge_for_clear+0x02` | u32 | need_coupon_for_enter | Entry coupons a direct entry costs |
| `need_knowledge_for_clear+0x06` | u32 | unknown_end | See [unknown_end](#unknown_end) |

### `instancefieldscriptoffset.dbss`

Bare offset table into `instancefieldscript.dbss` (no PABR magic, no
trailer), grouped by field.

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | field_count | |
| `+0x04` | Offset Field[field_count] | fields | See Offset Field |

### Offset Field (variable: 8 bytes + rows)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32 | stage_count | |
| `+0x08` | Offset Row[stage_count] | rows | See Offset Row |

### Offset Row (12 bytes)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | instance_field_type_index | |
| `+0x04` | u32 | data_offset | Absolute offset of the Stage, at `instance_mode` |
| `+0x08` | u32 | data_size | The whole Stage |

On every client with the files each index row points at the stage of its
key, and the stages of a field follow each other without a gap.

## Layout 2

Two u32 stand where Layout 3 has the knowledge list.

### Stage (variable: 44 bytes + texts)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32 | instance_field_type_index | |
| `+0x08` | str16 | ui_name_kr | |
| `ui_name_kr+0x00` | str16 | ui_simple_name_kr | |
| `ui_simple_name_kr+0x00` | u16 | need_life_point | |
| `ui_simple_name_kr+0x02` | u32 | unknown_ui_simple_name_kr_02 | See [The Knowledge of Layouts 1 and 2](#the-knowledge-of-layouts-1-and-2) |
| `ui_simple_name_kr+0x06` | u32 | unknown_ui_simple_name_kr_06 | |
| `ui_simple_name_kr+0x0A` | u8 | is_not_open | |
| `ui_simple_name_kr+0x0B` | u8 | is_not_direct_enter | |
| `ui_simple_name_kr+0x0C` | u32 | need_coupon_for_enter | |
| `ui_simple_name_kr+0x10` | u32 | unknown_end | |

## Layout 1

Only client 1276 has it: a stage ends after `need_coupon_for_enter`.

### Stage (variable: 40 bytes + texts)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | instance_mode | |
| `+0x02` | u16 | instance_type | |
| `+0x04` | u32 | instance_field_type_index | |
| `+0x08` | str16 | ui_name_kr | |
| `ui_name_kr+0x00` | str16 | ui_simple_name_kr | |
| `ui_simple_name_kr+0x00` | u16 | need_life_point | |
| `ui_simple_name_kr+0x02` | u32 | unknown_ui_simple_name_kr_02 | |
| `ui_simple_name_kr+0x06` | u32 | unknown_ui_simple_name_kr_06 | |
| `ui_simple_name_kr+0x0A` | u8 | is_not_open | |
| `ui_simple_name_kr+0x0B` | u8 | is_not_direct_enter | |
| `ui_simple_name_kr+0x0C` | u32 | need_coupon_for_enter | |

## Field Names

The names are columns of the `InstanceDungeonLinkOption` sheet of the
version 1784 server datasheets. `UIName`, `UISimpleName`, `NeedLifePoint`,
`NeedKnowledgeForClear` and `NeedCouponForEnter` equal the file on all ten
stages. The game code calls the energy cost `_useWpPoint` and the coupons
`_useDirectJoinCount`.

`is_not_open` and `is_not_direct_enter` are my names. They come from the
`InstanceDungeonLocalizingOption` sheet: its column `OpenStage_3_0` lists
stages `1` to `10` and `DirectEnterStage_3_0` lists `1, 5`, and the game code
clears the first byte of each stage in the one list and the second byte of
each stage in the other. In the file of client 1784 the first byte is `0` on
all ten stages and the second on stages `0` and `4`.

## Notes

- Clients 1327 and 1519 to 1529 have 12 stages. The two extra ones, named
  `어긋난 환상`, have both flags set and cost no energy. Clients 1396 to 1401
  have 11 stages.

## Open Questions

### unknown_end

`0` on every stage of every client. The sheets have no column for it.

### The Knowledge of Layouts 1 and 2

`unknown_ui_simple_name_kr_02` is the knowledge key of the stage itself,
`9812` plus the stage number. `unknown_ui_simple_name_kr_06` is `0`, except
on stage `4`, where it repeats the first value. Layout 3 lists the key of the
stage before as well, so what the two values require is open.
