# `shadowarenaproficiency.dbss` Format

## Purpose

The proficiency levels of a Shadow Arena hero: the experience each needs and
the enchant points it gives. Clients 1774 to 2538 ship both files with a count
of `0`, and they are gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records       | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | ------------- | --------- |
| 2      | 1316 and later | `shadowarenaproficiency.dbss`       | 4     | -             | -         |
| 2      | 1316 and later | `shadowarenaproficiencyoffset.dbss` | 4     | -             | -         |
| 1      | 1292 to 1313   | `shadowarenaproficiency.dbss`       | 124   | 10 Row        | 12        |
| 1      | 1292 to 1313   | `shadowarenaproficiencyoffset.dbss` | 124   | 10 Offset Row | 12        |

| Layout | File                                | Known          | Unknown    |
| ------ | ----------------------------------- | -------------- | ---------- |
| 2      | `shadowarenaproficiency.dbss`       | 4 B (100.0%)   | 0 B (0.0%) |
| 2      | `shadowarenaproficiencyoffset.dbss` | 4 B (100.0%)   | 0 B (0.0%) |
| 1      | `shadowarenaproficiency.dbss`       | 124 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenaproficiencyoffset.dbss` | 124 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `420f482c49f9`  |
| 3561   | No file  | `420f482c49f9`  |
| 3537   | No file  | `420f482c49f9`  |
| 3483   | No file  | `420f482c49f9`  |
| 3482   | No file  | `420f482c49f9`  |
| 3474   | No file  | `420f482c49f9`  |
| 3473   | No file  | `420f482c49f9`  |
| 3464   | No file  | `420f482c49f9`  |
| 3458   | No file  | `420f482c49f9`  |
| 3454   | No file  | `420f482c49f9`  |
| 3444   | No file  | `420f482c49f9`  |
| 3435   | No file  | `420f482c49f9`  |
| 3426   | No file  | `420f482c49f9`  |
| 3418   | No file  | `420f482c49f9`  |
| 3412   | No file  | `420f482c49f9`  |
| 3402   | No file  | `420f482c49f9`  |
| 3396   | No file  | `420f482c49f9`  |
| 3387   | No file  | `420f482c49f9`  |
| 3381   | No file  | `420f482c49f9`  |
| 3373   | No file  | `420f482c49f9`  |
| 3364   | No file  | `420f482c49f9`  |
| 3356   | No file  | `420f482c49f9`  |
| 3349   | No file  | `420f482c49f9`  |
| 3342   | No file  | `420f482c49f9`  |
| 3335   | No file  | `420f482c49f9`  |
| 3326   | No file  | `420f482c49f9`  |
| 3321   | No file  | `420f482c49f9`  |
| 3314   | No file  | `420f482c49f9`  |
| 3303   | No file  | `420f482c49f9`  |
| 3302   | No file  | `420f482c49f9`  |
| 3293   | No file  | `420f482c49f9`  |
| 3283   | No file  | `420f482c49f9`  |
| 3275   | No file  | `420f482c49f9`  |
| 3267   | No file  | `420f482c49f9`  |
| 3258   | No file  | `420f482c49f9`  |
| 3251   | No file  | `420f482c49f9`  |
| 3242   | No file  | `420f482c49f9`  |
| 3235   | No file  | `420f482c49f9`  |
| 3229   | No file  | `420f482c49f9`  |
| 3212   | No file  | `420f482c49f9`  |
| 3203   | No file  | `420f482c49f9`  |
| 3193   | No file  | `420f482c49f9`  |
| 3186   | No file  | `420f482c49f9`  |
| 3177   | No file  | `420f482c49f9`  |
| 3169   | No file  | `420f482c49f9`  |
| 3158   | No file  | `420f482c49f9`  |
| 3151   | No file  | `420f482c49f9`  |
| 3144   | No file  | `420f482c49f9`  |
| 3133   | No file  | `420f482c49f9`  |
| 3125   | No file  | `420f482c49f9`  |
| 3118   | No file  | `420f482c49f9`  |
| 3111   | No file  | `420f482c49f9`  |
| 3103   | No file  | `420f482c49f9`  |
| 3095   | No file  | `420f482c49f9`  |
| 3086   | No file  | `420f482c49f9`  |
| 3072   | No file  | `420f482c49f9`  |
| 3062   | No file  | `420f482c49f9`  |
| 3052   | No file  | `420f482c49f9`  |
| 3045   | No file  | `420f482c49f9`  |
| 3037   | No file  | `420f482c49f9`  |
| 3030   | No file  | `420f482c49f9`  |
| 3021   | No file  | `420f482c49f9`  |
| 3012   | No file  | `420f482c49f9`  |
| 3002   | No file  | `420f482c49f9`  |
| 2995   | No file  | `420f482c49f9`  |
| 2987   | No file  | `420f482c49f9`  |
| 2978   | No file  | `420f482c49f9`  |
| 2970   | No file  | `420f482c49f9`  |
| 2959   | No file  | `420f482c49f9`  |
| 2951   | No file  | `420f482c49f9`  |
| 2942   | No file  | `420f482c49f9`  |
| 2935   | No file  | `420f482c49f9`  |
| 2932   | No file  | `420f482c49f9`  |
| 2923   | No file  | `420f482c49f9`  |
| 2919   | No file  | `420f482c49f9`  |
| 2907   | No file  | `420f482c49f9`  |
| 2900   | No file  | `420f482c49f9`  |
| 2891   | No file  | `420f482c49f9`  |
| 2882   | No file  | `420f482c49f9`  |
| 2872   | No file  | `420f482c49f9`  |
| 2863   | No file  | `420f482c49f9`  |
| 2855   | No file  | `420f482c49f9`  |
| 2849   | No file  | `420f482c49f9`  |
| 2844   | No file  | `420f482c49f9`  |
| 2834   | No file  | `420f482c49f9`  |
| 2825   | No file  | `420f482c49f9`  |
| 2819   | No file  | `420f482c49f9`  |
| 2811   | No file  | `420f482c49f9`  |
| 2803   | No file  | `420f482c49f9`  |
| 2794   | No file  | `420f482c49f9`  |
| 2783   | No file  | `420f482c49f9`  |
| 2774   | No file  | `420f482c49f9`  |
| 2765   | No file  | `420f482c49f9`  |
| 2756   | No file  | `420f482c49f9`  |
| 2750   | No file  | `420f482c49f9`  |
| 2743   | No file  | `420f482c49f9`  |
| 2736   | No file  | `420f482c49f9`  |
| 2726   | No file  | `420f482c49f9`  |
| 2717   | No file  | `420f482c49f9`  |
| 2709   | No file  | `420f482c49f9`  |
| 2703   | No file  | `420f482c49f9`  |
| 2695   | No file  | `420f482c49f9`  |
| 2684   | No file  | `420f482c49f9`  |
| 2672   | No file  | `420f482c49f9`  |
| 2665   | No file  | `420f482c49f9`  |
| 2657   | No file  | `420f482c49f9`  |
| 2649   | No file  | `420f482c49f9`  |
| 2644   | No file  | `420f482c49f9`  |
| 2637   | No file  | `420f482c49f9`  |
| 2629   | No file  | `420f482c49f9`  |
| 2619   | No file  | `420f482c49f9`  |
| 2612   | No file  | `420f482c49f9`  |
| 2606   | No file  | `420f482c49f9`  |
| 2602   | No file  | `420f482c49f9`  |
| 2601   | No file  | `420f482c49f9`  |
| 2592   | No file  | `420f482c49f9`  |
| 2583   | No file  | `420f482c49f9`  |
| 2575   | No file  | `420f482c49f9`  |
| 2567   | No file  | `420f482c49f9`  |
| 2560   | No file  | `420f482c49f9`  |
| 2553   | No file  | `420f482c49f9`  |
| 2545   | No file  | `420f482c49f9`  |
| 2538   | Layout 2 | `420f482c49f9`  |
| 2529   | Layout 2 | `420f482c49f9`  |
| 2519   | Layout 2 | `420f482c49f9`  |
| 2513   | Layout 2 | `420f482c49f9`  |
| 2510   | Layout 2 | `420f482c49f9`  |
| 2507   | Layout 2 | `420f482c49f9`  |
| 2503   | Layout 2 | `420f482c49f9`  |
| 2498   | Layout 2 | `420f482c49f9`  |
| 2492   | Layout 2 | `420f482c49f9`  |
| 2487   | Layout 2 | `420f482c49f9`  |
| 2480   | Layout 2 | `420f482c49f9`  |
| 2474   | Layout 2 | `420f482c49f9`  |
| 2468   | Layout 2 | `420f482c49f9`  |
| 2460   | Layout 2 | `420f482c49f9`  |
| 2453   | Layout 2 | `420f482c49f9`  |
| 2444   | Layout 2 | `420f482c49f9`  |
| 2438   | Layout 2 | `420f482c49f9`  |
| 2434   | Layout 2 | `420f482c49f9`  |
| 2429   | Layout 2 | `420f482c49f9`  |
| 2421   | Layout 2 | `420f482c49f9`  |
| 2414   | Layout 2 | `420f482c49f9`  |
| 2407   | Layout 2 | `420f482c49f9`  |
| 2401   | Layout 2 | `420f482c49f9`  |
| 2397   | Layout 2 | `420f482c49f9`  |
| 2393   | Layout 2 | `420f482c49f9`  |
| 2384   | Layout 2 | `420f482c49f9`  |
| 2378   | Layout 2 | `420f482c49f9`  |
| 2372   | Layout 2 | `420f482c49f9`  |
| 2358   | Layout 2 | `420f482c49f9`  |
| 2352   | Layout 2 | `420f482c49f9`  |
| 2347   | Layout 2 | `420f482c49f9`  |
| 2343   | Layout 2 | `420f482c49f9`  |
| 2335   | Layout 2 | `420f482c49f9`  |
| 2327   | Layout 2 | `420f482c49f9`  |
| 2324   | Layout 2 | `420f482c49f9`  |
| 2319   | Layout 2 | `420f482c49f9`  |
| 2313   | Layout 2 | `420f482c49f9`  |
| 2308   | Layout 2 | `420f482c49f9`  |
| 2302   | Layout 2 | `420f482c49f9`  |
| 2295   | Layout 2 | `420f482c49f9`  |
| 2290   | Layout 2 | `420f482c49f9`  |
| 2284   | Layout 2 | `420f482c49f9`  |
| 2276   | Layout 2 | `420f482c49f9`  |
| 2269   | Layout 2 | `420f482c49f9`  |
| 2259   | Layout 2 | `420f482c49f9`  |
| 2250   | Layout 2 | `420f482c49f9`  |
| 2243   | Layout 2 | `420f482c49f9`  |
| 2235   | Layout 2 | `420f482c49f9`  |
| 2229   | Layout 2 | `420f482c49f9`  |
| 2224   | Layout 2 | `420f482c49f9`  |
| 2218   | Layout 2 | `420f482c49f9`  |
| 2215   | Layout 2 | `420f482c49f9`  |
| 2207   | Layout 2 | `420f482c49f9`  |
| 2203   | Layout 2 | `420f482c49f9`  |
| 2196   | Layout 2 | `420f482c49f9`  |
| 2192   | Layout 2 | `420f482c49f9`  |
| 2189   | Layout 2 | `420f482c49f9`  |
| 2183   | Layout 2 | `420f482c49f9`  |
| 2179   | Layout 2 | `420f482c49f9`  |
| 2171   | Layout 2 | `420f482c49f9`  |
| 2163   | Layout 2 | `420f482c49f9`  |
| 2156   | Layout 2 | `420f482c49f9`  |
| 2151   | Layout 2 | `420f482c49f9`  |
| 2147   | Layout 2 | `420f482c49f9`  |
| 2142   | Layout 2 | `420f482c49f9`  |
| 2138   | Layout 2 | `420f482c49f9`  |
| 2134   | Layout 2 | `420f482c49f9`  |
| 2130   | Layout 2 | `420f482c49f9`  |
| 2122   | Layout 2 | `420f482c49f9`  |
| 2107   | Layout 2 | `420f482c49f9`  |
| 2098   | Layout 2 | `420f482c49f9`  |
| 2089   | Layout 2 | `420f482c49f9`  |
| 2081   | Layout 2 | `420f482c49f9`  |
| 2073   | Layout 2 | `420f482c49f9`  |
| 2067   | Layout 2 | `420f482c49f9`  |
| 2063   | Layout 2 | `420f482c49f9`  |
| 2059   | Layout 2 | `420f482c49f9`  |
| 2052   | Layout 2 | `420f482c49f9`  |
| 2044   | Layout 2 | `420f482c49f9`  |
| 2039   | Layout 2 | `420f482c49f9`  |
| 2032   | Layout 2 | `420f482c49f9`  |
| 2025   | Layout 2 | `420f482c49f9`  |
| 2011   | Layout 2 | `420f482c49f9`  |
| 2005   | Layout 2 | `420f482c49f9`  |
| 2000   | Layout 2 | `420f482c49f9`  |
| 1996   | Layout 2 | `420f482c49f9`  |
| 1991   | Layout 2 | `420f482c49f9`  |
| 1985   | Layout 2 | `420f482c49f9`  |
| 1980   | Layout 2 | `420f482c49f9`  |
| 1969   | Layout 2 | `420f482c49f9`  |
| 1964   | Layout 2 | `420f482c49f9`  |
| 1958   | Layout 2 | `420f482c49f9`  |
| 1950   | Layout 2 | `420f482c49f9`  |
| 1945   | Layout 2 | `420f482c49f9`  |
| 1937   | Layout 2 | `420f482c49f9`  |
| 1933   | Layout 2 | `420f482c49f9`  |
| 1927   | Layout 2 | `420f482c49f9`  |
| 1921   | Layout 2 | `420f482c49f9`  |
| 1914   | Layout 2 | `420f482c49f9`  |
| 1908   | Layout 2 | `420f482c49f9`  |
| 1897   | Layout 2 | `420f482c49f9`  |
| 1892   | Layout 2 | `420f482c49f9`  |
| 1886   | Layout 2 | `420f482c49f9`  |
| 1881   | Layout 2 | `420f482c49f9`  |
| 1871   | Layout 2 | `420f482c49f9`  |
| 1866   | Layout 2 | `420f482c49f9`  |
| 1862   | Layout 2 | `420f482c49f9`  |
| 1854   | Layout 2 | `420f482c49f9`  |
| 1846   | Layout 2 | `420f482c49f9`  |
| 1838   | Layout 2 | `420f482c49f9`  |
| 1832   | Layout 2 | `420f482c49f9`  |
| 1826   | Layout 2 | `420f482c49f9`  |
| 1822   | Layout 2 | `420f482c49f9`  |
| 1818   | Layout 2 | `420f482c49f9`  |
| 1804   | Layout 2 | `420f482c49f9`  |
| 1794   | Layout 2 | `420f482c49f9`  |
| 1790   | Layout 2 | `420f482c49f9`  |
| 1784   | Layout 2 | `420f482c49f9`  |
| 1774   | Layout 2 | `420f482c49f9`  |
| 1771   | Layout 2 | `420f482c49f9`  |
| 1762   | Layout 2 | `420f482c49f9`  |
| 1759   | Layout 2 | `420f482c49f9`  |
| 1754   | Layout 2 | `420f482c49f9`  |
| 1749   | Layout 2 | `420f482c49f9`  |
| 1743   | Layout 2 | `420f482c49f9`  |
| 1737   | Layout 2 | `420f482c49f9`  |
| 1731   | Layout 2 | `420f482c49f9`  |
| 1725   | Layout 2 | `420f482c49f9`  |
| 1717   | Layout 2 | `420f482c49f9`  |
| 1710   | Layout 2 | `420f482c49f9`  |
| 1704   | Layout 2 | `420f482c49f9`  |
| 1698   | Layout 2 | `420f482c49f9`  |
| 1690   | Layout 2 | `420f482c49f9`  |
| 1685   | Layout 2 | `420f482c49f9`  |
| 1680   | Layout 2 | `420f482c49f9`  |
| 1674   | Layout 2 | `420f482c49f9`  |
| 1668   | Layout 2 | `420f482c49f9`  |
| 1659   | Layout 2 | `420f482c49f9`  |
| 1649   | Layout 2 | `420f482c49f9`  |
| 1642   | Layout 2 | `420f482c49f9`  |
| 1636   | Layout 2 | `420f482c49f9`  |
| 1628   | Layout 2 | `420f482c49f9`  |
| 1622   | Layout 2 | `420f482c49f9`  |
| 1614   | Layout 2 | `420f482c49f9`  |
| 1608   | Layout 2 | `420f482c49f9`  |
| 1602   | Layout 2 | `420f482c49f9`  |
| 1598   | Layout 2 | `420f482c49f9`  |
| 1594   | Layout 2 | `420f482c49f9`  |
| 1590   | Layout 2 | `420f482c49f9`  |
| 1587   | Layout 2 | `420f482c49f9`  |
| 1584   | Layout 2 | `420f482c49f9`  |
| 1579   | Layout 2 | `420f482c49f9`  |
| 1572   | Layout 2 | `420f482c49f9`  |
| 1565   | Layout 2 | `420f482c49f9`  |
| 1559   | Layout 2 | `420f482c49f9`  |
| 1554   | Layout 2 | `420f482c49f9`  |
| 1547   | Layout 2 | `420f482c49f9`  |
| 1537   | Layout 2 | `420f482c49f9`  |
| 1529   | Layout 2 | `420f482c49f9`  |
| 1524   | Layout 2 | `420f482c49f9`  |
| 1519   | Layout 2 | `420f482c49f9`  |
| 1509   | Layout 2 | `420f482c49f9`  |
| 1506   | Layout 2 | `420f482c49f9`  |
| 1504   | Layout 2 | `420f482c49f9`  |
| 1500   | Layout 2 | `420f482c49f9`  |
| 1493   | Layout 2 | `420f482c49f9`  |
| 1489   | Layout 2 | `420f482c49f9`  |
| 1485   | Layout 2 | `420f482c49f9`  |
| 1481   | Layout 2 | `420f482c49f9`  |
| 1474   | Layout 2 | `420f482c49f9`  |
| 1466   | Layout 2 | `420f482c49f9`  |
| 1462   | Layout 2 | `420f482c49f9`  |
| 1459   | Layout 2 | `420f482c49f9`  |
| 1453   | Layout 2 | `420f482c49f9`  |
| 1450   | Layout 2 | `420f482c49f9`  |
| 1445   | Layout 2 | `420f482c49f9`  |
| 1439   | Layout 2 | `420f482c49f9`  |
| 1433   | Layout 2 | `420f482c49f9`  |
| 1430   | Layout 2 | `420f482c49f9`  |
| 1426   | Layout 2 | `420f482c49f9`  |
| 1421   | Layout 2 | `420f482c49f9`  |
| 1417   | Layout 2 | `420f482c49f9`  |
| 1416   | Layout 2 | `420f482c49f9`  |
| 1409   | Layout 2 | `420f482c49f9`  |
| 1405   | Layout 2 | `420f482c49f9`  |
| 1401   | Layout 2 | `420f482c49f9`  |
| 1396   | Layout 2 | `420f482c49f9`  |
| 1391   | Layout 2 | `420f482c49f9`  |
| 1390   | Layout 2 | `420f482c49f9`  |
| 1386   | Layout 2 | `420f482c49f9`  |
| 1381   | Layout 2 | `420f482c49f9`  |
| 1379   | Layout 2 | `420f482c49f9`  |
| 1372   | Layout 2 | `420f482c49f9`  |
| 1366   | Layout 2 | `420f482c49f9`  |
| 1364   | Layout 2 | `420f482c49f9`  |
| 1363   | Layout 2 | `420f482c49f9`  |
| 1360   | Layout 2 | `420f482c49f9`  |
| 1358   | Layout 2 | `420f482c49f9`  |
| 1355   | Layout 2 | `420f482c49f9`  |
| 1351   | Layout 2 | `420f482c49f9`  |
| 1348   | Layout 2 | `420f482c49f9`  |
| 1346   | Layout 2 | `420f482c49f9`  |
| 1341   | Layout 2 | `420f482c49f9`  |
| 1340   | Layout 2 | `420f482c49f9`  |
| 1338   | Layout 2 | `420f482c49f9`  |
| 1335   | Layout 2 | `420f482c49f9`  |
| 1333   | Layout 2 | `420f482c49f9`  |
| 1329   | Layout 2 | `420f482c49f9`  |
| 1327   | Layout 2 | `420f482c49f9`  |
| 1324   | Layout 2 | `420f482c49f9`  |
| 1321   | Layout 2 | `420f482c49f9`  |
| 1319   | Layout 2 | `420f482c49f9`  |
| 1318   | Layout 2 | `420f482c49f9`  |
| 1316   | Layout 2 | `420f482c49f9`  |
| 1313   | Layout 1 | `420f482c49f9`  |
| 1311   | Layout 1 | `420f482c49f9`  |
| 1309   | Layout 1 | `420f482c49f9`  |
| 1304   | Layout 1 | `420f482c49f9`  |
| 1292   | Layout 1 | `420f482c49f9`  |
| 1286   | No file  | `420f482c49f9`  |
| 1280   | No file  | `420f482c49f9`  |
| 1276   | No file  | `420f482c49f9`  |
| 1267   | No file  | `420f482c49f9`  |
| 1261   | No file  | `420f482c49f9`  |
| 1256   | No file  | `420f482c49f9`  |
| 1250   | No file  | `420f482c49f9`  |
| 1246   | No file  | `420f482c49f9`  |
| 1239   | No file  | `420f482c49f9`  |
| 1230   | No file  | `420f482c49f9`  |
| 1226   | No file  | `420f482c49f9`  |
| 1220   | No file  | `420f482c49f9`  |
| 1217   | No file  | `420f482c49f9`  |
| 1211   | No file  | `420f482c49f9`  |
| 1210   | No file  | `420f482c49f9`  |
| 1208   | No file  | `420f482c49f9`  |
| 1203   | No file  | `420f482c49f9`  |
| 1197   | No file  | `420f482c49f9`  |
| 1194   | No file  | `420f482c49f9`  |
| 1192   | No file  | `420f482c49f9`  |
| 1187   | No file  | `420f482c49f9`  |
| 1183   | No file  | `420f482c49f9`  |
| 1177   | No file  | `420f482c49f9`  |
| 1173   | No file  | `420f482c49f9`  |
| 1167   | No file  | `420f482c49f9`  |
| 1164   | No file  | `420f482c49f9`  |
| 1156   | No file  | `420f482c49f9`  |
| 1149   | No file  | `420f482c49f9`  |
| 1144   | No file  | `420f482c49f9`  |
| 1137   | No file  | `420f482c49f9`  |
| 1132   | No file  | `420f482c49f9`  |
| 1127   | No file  | `420f482c49f9`  |
| 1122   | No file  | `420f482c49f9`  |
| 1118   | No file  | `420f482c49f9`  |
| 1114   | No file  | `420f482c49f9`  |
| 1109   | No file  | `420f482c49f9`  |
| 1102   | No file  | `420f482c49f9`  |
| 1096   | No file  | `420f482c49f9`  |
| 1088   | No file  | `420f482c49f9`  |
| 1081   | No file  | `420f482c49f9`  |
| 1076   | No file  | `420f482c49f9`  |
| 1069   | No file  | `420f482c49f9`  |
| 1064   | No file  | `420f482c49f9`  |
| 1058   | No file  | `420f482c49f9`  |
| 1051   | No file  | `420f482c49f9`  |
| 1044   | No file  | `420f482c49f9`  |
| 1036   | No file  | `420f482c49f9`  |
| 1026   | No file  | `420f482c49f9`  |
| 1016   | No file  | `420f482c49f9`  |
| 1009   | No file  | `420f482c49f9`  |
| 1005   | No file  | `420f482c49f9`  |
| 1000   | No file  | `420f482c49f9`  |
| 998    | No file  | `420f482c49f9`  |
| 990    | No file  | `420f482c49f9`  |
| 979    | No file  | `420f482c49f9`  |
| 972    | No file  | `420f482c49f9`  |
| 963    | No file  | `420f482c49f9`  |
| 955    | No file  | `420f482c49f9`  |
| 946    | No file  | `420f482c49f9`  |
| 938    | No file  | `420f482c49f9`  |
| 927    | No file  | `420f482c49f9`  |
| 911    | No file  | `420f482c49f9`  |
| 904    | No file  | `420f482c49f9`  |
| 899    | No file  | `420f482c49f9`  |
| 894    | No file  | `420f482c49f9`  |
| 885    | No file  | `420f482c49f9`  |
| 879    | No file  | `420f482c49f9`  |
| 872    | No file  | `420f482c49f9`  |
| 864    | No file  | `420f482c49f9`  |
| 855    | No file  | `420f482c49f9`  |
| 853    | No file  | `420f482c49f9`  |
| 845    | No file  | `420f482c49f9`  |
| 837    | No file  | `420f482c49f9`  |
| 829    | No file  | `420f482c49f9`  |
| 822    | No file  | `420f482c49f9`  |
| 814    | No file  | `420f482c49f9`  |
| 805    | No file  | `420f482c49f9`  |
| 794    | No file  | `420f482c49f9`  |
| 787    | No file  | `420f482c49f9`  |
| 780    | No file  | `420f482c49f9`  |
| 771    | No file  | `420f482c49f9`  |
| 760    | No file  | `420f482c49f9`  |
| 748    | No file  | `420f482c49f9`  |
| 741    | No file  | `420f482c49f9`  |
| 736    | No file  | `420f482c49f9`  |
| 731    | No file  | `420f482c49f9`  |
| 723    | No file  | `420f482c49f9`  |
| 711    | No file  | `420f482c49f9`  |
| 707    | No file  | `420f482c49f9`  |
| 697    | No file  | `420f482c49f9`  |
| 689    | No file  | `420f482c49f9`  |
| 683    | No file  | `420f482c49f9`  |
| 678    | No file  | `420f482c49f9`  |
| 670    | No file  | `420f482c49f9`  |
| 661    | No file  | `420f482c49f9`  |
| 656    | No file  | `420f482c49f9`  |
| 652    | No file  | `420f482c49f9`  |
| 643    | No file  | `420f482c49f9`  |
| 637    | No file  | `420f482c49f9`  |
| 630    | No file  | `420f482c49f9`  |
| 627    | No file  | `420f482c49f9`  |
| 621    | No file  | `420f482c49f9`  |
| 617    | No file  | `420f482c49f9`  |
| 615    | No file  | `420f482c49f9`  |
| 606    | No file  | `420f482c49f9`  |
| 599    | No file  | `420f482c49f9`  |
| 592    | No file  | `420f482c49f9`  |
| 586    | No file  | `420f482c49f9`  |
| 577    | No file  | `420f482c49f9`  |
| 569    | No file  | `420f482c49f9`  |
| 561    | No file  | `420f482c49f9`  |
| 554    | No file  | `420f482c49f9`  |
| 542    | No file  | `420f482c49f9`  |
| 532    | No file  | `420f482c49f9`  |
| 531    | No file  | `420f482c49f9`  |
| 526    | No file  | `420f482c49f9`  |
| 521    | No file  | `420f482c49f9`  |
| 517    | No file  | `420f482c49f9`  |
| 510    | No file  | `420f482c49f9`  |
| 508    | No file  | `420f482c49f9`  |
| 504    | No file  | `420f482c49f9`  |
| 497    | No file  | `420f482c49f9`  |
| 491    | No file  | `420f482c49f9`  |
| 485    | No file  | `420f482c49f9`  |
| 478    | No file  | `420f482c49f9`  |
| 472    | No file  | `420f482c49f9`  |
| 466    | No file  | `420f482c49f9`  |
| 457    | No file  | `420f482c49f9`  |
| 452    | No file  | `420f482c49f9`  |
| 449    | No file  | `420f482c49f9`  |
| 435    | No file  | `420f482c49f9`  |

<!-- versions:end -->

## Companion Files

| File                                | Required | Role                                                                                            |
| ----------------------------------- | -------- | ----------------------------------------------------------------------------------------------- |
| `shadowarenaproficiencyoffset.dbss` | Optional | Where each row of `shadowarenaproficiency.dbss` sits. The parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes                                                        |
| ------- | ---------- | ----- | ------------------------------------------------------------ |
| `+0x00` | u32        | count | Number of rows: `10` up to client 1771, `0` from client 1774 |
| `+0x04` | Row[count] | rows  | See Row                                                      |

### Row (14 bytes)

| Offset  | Type | Field                | Notes                                                        |
| ------- | ---- | -------------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | level                | `Level`: `1` to `10`, unique                                 |
| `+0x04` | i64  | need_experience      | `NeedExperience`: `40` for level `2`, `1640` for level `10`  |
| `+0x0C` | u16  | reward_enchant_point | `RewardEnchantPoint`: `1` for level `2`, `17` for level `10` |

### `shadowarenaproficiencyoffset.dbss`

Bare offset table into `shadowarenaproficiency.dbss` (no PABR magic, no
trailer).

| Offset  | Type              | Field | Notes                                          |
| ------- | ----------------- | ----- | ---------------------------------------------- |
| `+0x00` | u32               | count | Equals the `shadowarenaproficiency.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                                 |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                         |
| ------- | ---- | ----------- | ----------------------------- |
| `+0x00` | u32  | level       | Level of the row it points at |
| `+0x04` | u32  | data_offset | Absolute offset of the row    |
| `+0x08` | u32  | data_size   | `14` on every row             |

## Layout 1

No `reward_enchant_point`. `data_size` is `12`.

### Row (12 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | level           |       |
| `+0x04` | i64  | need_experience |       |

## Field Names

The names are the columns of the `SA_ProficiencyLevel_Table` sheet of the
version 1784 server datasheets. All 10 rows of client 1771 equal the sheet
in these columns. Its `RewardItemKey` and `RewardEffectFileName` are not in
the file.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 2.
-
  [`shadowarenaproficiencyoption.bss`](../bss/shadowarenaproficiencyoption_bss.md)
  holds the other proficiency settings.
- The handler for the small option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_dbss/value_tables/tables.py`.
