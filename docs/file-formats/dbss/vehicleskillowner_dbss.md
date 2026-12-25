# `vehicleskillowner.dbss` Format

## Purpose

Which [vehicleskill.dbss](vehicleskill_dbss.md) skills each servant can
learn: one record per servant character with a list of skill keys, each
with a learn value, an EXP value and a learn flag. On client 3474 the file
has 366 records, every one a `servant.bss` character, with 0 to 37 skills
each (5,620 in all).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes  | Records                 | Row bytes |
| ------ | -------------- | ------------------------------ | ------ | ----------------------- | --------- |
| 3      | 3561 and later | `vehicleskillowner.dbss`       | 98,404 | 5,776 Skill, 374 Record | 16        |
| 3      | 3561 and later | `vehicleskillowneroffset.dbss` | 4,508  | 374 Offset Row          | 12        |
| 2      | 2474 to 3537   | `vehicleskillowner.dbss`       | 94,316 | 5,620 Skill, 366 Record | 16        |
| 2      | 2474 to 3537   | `vehicleskillowneroffset.dbss` | 3,680  | 366 Offset Row          | 10        |
| 1      | 1346 to 2468   | `vehicleskillowner.dbss`       | 62,907 | 4,643 Skill, 318 Record | 13        |
| 1      | 1346 to 2468   | `vehicleskillowneroffset.dbss` | 3,200  | 318 Offset Row          | 10        |

| Layout | File                           | Known            | Unknown          |
| ------ | ------------------------------ | ---------------- | ---------------- |
| 3      | `vehicleskillowner.dbss`       | 81,076 B (82.4%) | 17,328 B (17.6%) |
| 3      | `vehicleskillowneroffset.dbss` | 4,508 B (100.0%) | 0 B (0.0%)       |
| 2      | `vehicleskillowner.dbss`       | 77,456 B (82.1%) | 16,860 B (17.9%) |
| 2      | `vehicleskillowneroffset.dbss` | 3,680 B (100.0%) | 0 B (0.0%)       |
| 1      | `vehicleskillowner.dbss`       | 48,978 B (77.9%) | 13,929 B (22.1%) |
| 1      | `vehicleskillowneroffset.dbss` | 3,200 B (100.0%) | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `b1624fe05a75`  |
| 3537   | Layout 2             | `b1624fe05a75`  |
| 3483   | Layout 2             | `92d18e73062e`  |
| 3482   | Layout 2             | `b1624fe05a75`  |
| 3474   | Layout 2             | `b1624fe05a75`  |
| 3473   | Layout 2             | `b1624fe05a75`  |
| 3464   | Layout 2             | `b1624fe05a75`  |
| 3458   | Layout 2             | `b1624fe05a75`  |
| 3454   | Layout 2             | `b1624fe05a75`  |
| 3444   | Layout 2             | `b1624fe05a75`  |
| 3435   | Layout 2             | `b1624fe05a75`  |
| 3426   | Layout 2             | `b1624fe05a75`  |
| 3418   | Layout 2             | `b1624fe05a75`  |
| 3412   | Layout 2             | `b1624fe05a75`  |
| 3402   | Layout 2             | `b1624fe05a75`  |
| 3396   | Layout 2             | `b1624fe05a75`  |
| 3387   | Layout 2             | `b1624fe05a75`  |
| 3381   | Layout 2             | `b1624fe05a75`  |
| 3373   | Layout 2             | `b1624fe05a75`  |
| 3364   | Layout 2             | `b1624fe05a75`  |
| 3356   | Layout 2             | `b1624fe05a75`  |
| 3349   | Layout 2             | `b1624fe05a75`  |
| 3342   | Layout 2             | `b1624fe05a75`  |
| 3335   | Layout 2             | `b1624fe05a75`  |
| 3326   | Layout 2             | `b1624fe05a75`  |
| 3321   | Layout 2             | `b1624fe05a75`  |
| 3314   | Layout 2             | `b1624fe05a75`  |
| 3303   | Layout 2             | `b1624fe05a75`  |
| 3302   | Layout 2             | `b1624fe05a75`  |
| 3293   | Layout 2             | `b1624fe05a75`  |
| 3283   | Layout 2             | `b1624fe05a75`  |
| 3275   | Layout 2             | `b1624fe05a75`  |
| 3267   | Layout 2             | `b1624fe05a75`  |
| 3258   | Layout 2             | `b1624fe05a75`  |
| 3251   | Layout 2             | `b1624fe05a75`  |
| 3242   | Layout 2             | `b1624fe05a75`  |
| 3235   | Layout 2             | `b1624fe05a75`  |
| 3229   | Layout 2             | `b1624fe05a75`  |
| 3212   | Layout 2             | `b1624fe05a75`  |
| 3203   | Layout 2             | `b1624fe05a75`  |
| 3193   | Layout 2             | `b1624fe05a75`  |
| 3186   | Layout 2             | `b1624fe05a75`  |
| 3177   | Layout 2             | `b1624fe05a75`  |
| 3169   | Layout 2             | `b1624fe05a75`  |
| 3158   | Layout 2             | `b1624fe05a75`  |
| 3151   | Layout 2             | `b1624fe05a75`  |
| 3144   | Layout 2             | `b1624fe05a75`  |
| 3133   | Layout 2             | `b1624fe05a75`  |
| 3125   | Layout 2             | `b1624fe05a75`  |
| 3118   | Layout 2             | `b1624fe05a75`  |
| 3111   | Layout 2             | `b1624fe05a75`  |
| 3103   | Layout 2             | `b1624fe05a75`  |
| 3095   | Layout 2             | `b1624fe05a75`  |
| 3086   | Layout 2             | `b1624fe05a75`  |
| 3072   | Layout 2             | `b1624fe05a75`  |
| 3062   | Layout 2             | `b1624fe05a75`  |
| 3052   | Layout 2             | `b1624fe05a75`  |
| 3045   | Layout 2             | `b1624fe05a75`  |
| 3037   | Layout 2             | `b1624fe05a75`  |
| 3030   | Layout 2             | `b1624fe05a75`  |
| 3021   | Layout 2             | `b1624fe05a75`  |
| 3012   | Layout 2             | `b1624fe05a75`  |
| 3002   | Layout 2             | `b1624fe05a75`  |
| 2995   | Layout 2             | `b1624fe05a75`  |
| 2987   | Layout 2             | `b1624fe05a75`  |
| 2978   | Layout 2             | `b1624fe05a75`  |
| 2970   | Layout 2             | `b1624fe05a75`  |
| 2959   | Layout 2             | `b1624fe05a75`  |
| 2951   | Layout 2             | `b1624fe05a75`  |
| 2942   | Layout 2             | `b1624fe05a75`  |
| 2935   | Layout 2             | `b1624fe05a75`  |
| 2932   | Layout 2             | `b1624fe05a75`  |
| 2923   | Layout 2             | `b1624fe05a75`  |
| 2919   | Layout 2             | `b1624fe05a75`  |
| 2907   | Layout 2             | `b1624fe05a75`  |
| 2900   | Layout 2             | `b1624fe05a75`  |
| 2891   | Layout 2             | `b1624fe05a75`  |
| 2882   | Layout 2             | `b1624fe05a75`  |
| 2872   | Layout 2             | `b1624fe05a75`  |
| 2863   | Layout 2             | `b1624fe05a75`  |
| 2855   | Layout 2             | `b1624fe05a75`  |
| 2849   | Layout 2             | `b1624fe05a75`  |
| 2844   | Layout 2             | `b1624fe05a75`  |
| 2834   | Layout 2             | `b1624fe05a75`  |
| 2825   | Layout 2             | `b1624fe05a75`  |
| 2819   | Layout 2             | `b1624fe05a75`  |
| 2811   | Layout 2             | `b1624fe05a75`  |
| 2803   | Layout 2             | `b1624fe05a75`  |
| 2794   | Layout 2             | `b1624fe05a75`  |
| 2783   | Layout 2             | `b1624fe05a75`  |
| 2774   | Layout 2             | `b1624fe05a75`  |
| 2765   | Layout 2             | `b1624fe05a75`  |
| 2756   | Layout 2             | `b1624fe05a75`  |
| 2750   | Layout 2             | `b1624fe05a75`  |
| 2743   | Layout 2             | `b1624fe05a75`  |
| 2736   | Layout 2             | `b1624fe05a75`  |
| 2726   | Layout 2             | `b1624fe05a75`  |
| 2717   | Layout 2             | `b1624fe05a75`  |
| 2709   | Layout 2             | `b1624fe05a75`  |
| 2703   | Layout 2             | `b1624fe05a75`  |
| 2695   | Layout 2             | `b1624fe05a75`  |
| 2684   | Layout 2             | `b1624fe05a75`  |
| 2672   | Layout 2             | `b1624fe05a75`  |
| 2665   | Layout 2             | `b1624fe05a75`  |
| 2657   | Layout 2             | `b1624fe05a75`  |
| 2649   | Layout 2             | `b1624fe05a75`  |
| 2644   | Layout 2             | `b1624fe05a75`  |
| 2637   | Layout 2             | `b1624fe05a75`  |
| 2629   | Layout 2             | `b1624fe05a75`  |
| 2619   | Layout 2             | `b1624fe05a75`  |
| 2612   | Layout 2             | `b1624fe05a75`  |
| 2606   | Layout 2             | `b1624fe05a75`  |
| 2602   | Layout 2             | `b1624fe05a75`  |
| 2601   | Layout 2             | `b1624fe05a75`  |
| 2592   | Layout 2             | `b1624fe05a75`  |
| 2583   | Layout 2             | `b1624fe05a75`  |
| 2575   | Layout 2             | `b1624fe05a75`  |
| 2567   | Layout 2             | `b1624fe05a75`  |
| 2560   | Layout 2             | `b1624fe05a75`  |
| 2553   | Layout 2             | `b1624fe05a75`  |
| 2545   | Layout 2             | `b1624fe05a75`  |
| 2538   | Layout 2             | `b1624fe05a75`  |
| 2529   | Layout 2             | `b1624fe05a75`  |
| 2519   | Layout 2             | `b1624fe05a75`  |
| 2513   | Layout 2             | `b1624fe05a75`  |
| 2510   | Layout 2             | `b1624fe05a75`  |
| 2507   | Layout 2             | `b1624fe05a75`  |
| 2503   | Layout 2             | `b1624fe05a75`  |
| 2498   | Layout 2             | `b1624fe05a75`  |
| 2492   | Layout 2             | `b1624fe05a75`  |
| 2487   | Layout 2             | `b1624fe05a75`  |
| 2480   | Layout 2             | `b1624fe05a75`  |
| 2474   | Layout 2             | `b1624fe05a75`  |
| 2468   | Layout 1             | `b1624fe05a75`  |
| 2460   | Layout 1             | `b1624fe05a75`  |
| 2453   | Layout 1             | `b1624fe05a75`  |
| 2444   | Layout 1             | `b1624fe05a75`  |
| 2438   | Layout 1             | `b1624fe05a75`  |
| 2434   | Layout 1             | `b1624fe05a75`  |
| 2429   | Layout 1             | `b1624fe05a75`  |
| 2421   | Layout 1             | `b1624fe05a75`  |
| 2414   | Layout 1             | `b1624fe05a75`  |
| 2407   | Layout 1             | `b1624fe05a75`  |
| 2401   | Layout 1             | `b1624fe05a75`  |
| 2397   | Layout 1             | `b1624fe05a75`  |
| 2393   | Layout 1             | `b1624fe05a75`  |
| 2384   | Layout 1             | `b1624fe05a75`  |
| 2378   | Layout 1             | `b1624fe05a75`  |
| 2372   | Layout 1             | `b1624fe05a75`  |
| 2358   | Layout 1             | `b1624fe05a75`  |
| 2352   | Layout 1             | `b1624fe05a75`  |
| 2347   | Layout 1             | `b1624fe05a75`  |
| 2343   | Layout 1             | `b1624fe05a75`  |
| 2335   | Layout 1             | `b1624fe05a75`  |
| 2327   | Layout 1             | `b1624fe05a75`  |
| 2324   | Layout 1             | `b1624fe05a75`  |
| 2319   | Layout 1             | `b1624fe05a75`  |
| 2313   | Layout 1             | `b1624fe05a75`  |
| 2308   | Layout 1             | `b1624fe05a75`  |
| 2302   | Layout 1             | `b1624fe05a75`  |
| 2295   | Layout 1             | `b1624fe05a75`  |
| 2290   | Layout 1             | `b1624fe05a75`  |
| 2284   | Layout 1             | `b1624fe05a75`  |
| 2276   | Layout 1             | `b1624fe05a75`  |
| 2269   | Layout 1             | `b1624fe05a75`  |
| 2259   | Layout 1             | `b1624fe05a75`  |
| 2250   | Layout 1             | `b1624fe05a75`  |
| 2243   | Layout 1             | `b1624fe05a75`  |
| 2235   | Layout 1             | `b1624fe05a75`  |
| 2229   | Layout 1             | `b1624fe05a75`  |
| 2224   | Layout 1             | `b1624fe05a75`  |
| 2218   | Layout 1             | `b1624fe05a75`  |
| 2215   | Layout 1             | `b1624fe05a75`  |
| 2207   | Layout 1             | `b1624fe05a75`  |
| 2203   | Layout 1             | `b1624fe05a75`  |
| 2196   | Layout 1             | `b1624fe05a75`  |
| 2192   | Layout 1             | `b1624fe05a75`  |
| 2189   | Layout 1             | `b1624fe05a75`  |
| 2183   | Layout 1             | `b1624fe05a75`  |
| 2179   | Layout 1             | `b1624fe05a75`  |
| 2171   | Layout 1             | `b1624fe05a75`  |
| 2163   | Layout 1             | `b1624fe05a75`  |
| 2156   | Layout 1             | `b1624fe05a75`  |
| 2151   | Layout 1             | `b1624fe05a75`  |
| 2147   | Layout 1             | `b1624fe05a75`  |
| 2142   | Layout 1             | `b1624fe05a75`  |
| 2138   | Layout 1             | `b1624fe05a75`  |
| 2134   | Layout 1             | `b1624fe05a75`  |
| 2130   | Layout 1             | `b1624fe05a75`  |
| 2122   | Layout 1             | `b1624fe05a75`  |
| 2107   | Layout 1             | `b1624fe05a75`  |
| 2098   | Layout 1             | `b1624fe05a75`  |
| 2089   | Layout 1             | `b1624fe05a75`  |
| 2081   | Layout 1             | `b1624fe05a75`  |
| 2073   | Layout 1             | `b1624fe05a75`  |
| 2067   | Layout 1             | `b1624fe05a75`  |
| 2063   | Layout 1             | `b1624fe05a75`  |
| 2059   | Layout 1             | `b1624fe05a75`  |
| 2052   | Layout 1             | `b1624fe05a75`  |
| 2044   | Layout 1             | `b1624fe05a75`  |
| 2039   | Layout 1             | `b1624fe05a75`  |
| 2032   | Layout 1             | `b1624fe05a75`  |
| 2025   | Layout 1             | `b1624fe05a75`  |
| 2011   | Layout 1             | `b1624fe05a75`  |
| 2005   | Layout 1             | `b1624fe05a75`  |
| 2000   | Layout 1             | `b1624fe05a75`  |
| 1996   | Layout 1             | `b1624fe05a75`  |
| 1991   | Layout 1             | `b1624fe05a75`  |
| 1985   | Layout 1             | `b1624fe05a75`  |
| 1980   | Layout 1             | `b1624fe05a75`  |
| 1969   | Layout 1             | `b1624fe05a75`  |
| 1964   | Layout 1             | `b1624fe05a75`  |
| 1958   | Layout 1             | `b1624fe05a75`  |
| 1950   | Layout 1             | `b1624fe05a75`  |
| 1945   | Layout 1             | `b1624fe05a75`  |
| 1937   | Layout 1             | `b1624fe05a75`  |
| 1933   | Layout 1             | `b1624fe05a75`  |
| 1927   | Layout 1             | `b1624fe05a75`  |
| 1921   | Layout 1             | `b1624fe05a75`  |
| 1914   | Layout 1             | `b1624fe05a75`  |
| 1908   | Layout 1             | `b1624fe05a75`  |
| 1897   | Layout 1             | `b1624fe05a75`  |
| 1892   | Layout 1             | `b1624fe05a75`  |
| 1886   | Layout 1             | `b1624fe05a75`  |
| 1881   | Layout 1             | `b1624fe05a75`  |
| 1871   | Layout 1             | `b1624fe05a75`  |
| 1866   | Layout 1             | `b1624fe05a75`  |
| 1862   | Layout 1             | `b1624fe05a75`  |
| 1854   | Layout 1             | `b1624fe05a75`  |
| 1846   | Layout 1             | `b1624fe05a75`  |
| 1838   | Layout 1             | `b1624fe05a75`  |
| 1832   | Layout 1             | `b1624fe05a75`  |
| 1826   | Layout 1             | `b1624fe05a75`  |
| 1822   | Layout 1             | `b1624fe05a75`  |
| 1818   | Layout 1             | `b1624fe05a75`  |
| 1804   | Layout 1             | `b1624fe05a75`  |
| 1794   | Layout 1             | `b1624fe05a75`  |
| 1790   | Layout 1             | `b1624fe05a75`  |
| 1784   | Layout 1             | `b1624fe05a75`  |
| 1774   | Layout 1             | `b1624fe05a75`  |
| 1771   | Layout 1             | `b1624fe05a75`  |
| 1762   | Layout 1             | `b1624fe05a75`  |
| 1759   | Layout 1             | `b1624fe05a75`  |
| 1754   | Layout 1             | `b1624fe05a75`  |
| 1749   | Layout 1             | `b1624fe05a75`  |
| 1743   | Layout 1             | `b1624fe05a75`  |
| 1737   | Layout 1             | `b1624fe05a75`  |
| 1731   | Layout 1             | `b1624fe05a75`  |
| 1725   | Layout 1             | `b1624fe05a75`  |
| 1717   | Layout 1             | `b1624fe05a75`  |
| 1710   | Layout 1             | `b1624fe05a75`  |
| 1704   | Layout 1             | `b1624fe05a75`  |
| 1698   | Layout 1             | `b1624fe05a75`  |
| 1690   | Layout 1             | `b1624fe05a75`  |
| 1685   | Layout 1             | `b1624fe05a75`  |
| 1680   | Layout 1             | `b1624fe05a75`  |
| 1674   | Layout 1             | `b1624fe05a75`  |
| 1668   | Layout 1             | `b1624fe05a75`  |
| 1659   | Layout 1             | `b1624fe05a75`  |
| 1649   | Layout 1             | `b1624fe05a75`  |
| 1642   | Layout 1             | `b1624fe05a75`  |
| 1636   | Layout 1             | `b1624fe05a75`  |
| 1628   | Layout 1             | `b1624fe05a75`  |
| 1622   | Layout 1             | `b1624fe05a75`  |
| 1614   | Layout 1             | `b1624fe05a75`  |
| 1608   | Layout 1             | `b1624fe05a75`  |
| 1602   | Layout 1             | `b1624fe05a75`  |
| 1598   | Layout 1             | `b1624fe05a75`  |
| 1594   | Layout 1             | `b1624fe05a75`  |
| 1590   | Layout 1             | `b1624fe05a75`  |
| 1587   | Layout 1             | `b1624fe05a75`  |
| 1584   | Layout 1             | `b1624fe05a75`  |
| 1579   | Layout 1             | `b1624fe05a75`  |
| 1572   | Layout 1             | `b1624fe05a75`  |
| 1565   | Layout 1             | `b1624fe05a75`  |
| 1559   | Layout 1             | `b1624fe05a75`  |
| 1554   | Layout 1             | `b1624fe05a75`  |
| 1547   | Layout 1             | `b1624fe05a75`  |
| 1537   | Layout 1             | `b1624fe05a75`  |
| 1529   | Layout 1             | `b1624fe05a75`  |
| 1524   | Layout 1             | `b1624fe05a75`  |
| 1519   | Layout 1             | `b1624fe05a75`  |
| 1509   | Layout 1             | `b1624fe05a75`  |
| 1506   | Layout 1             | `b1624fe05a75`  |
| 1504   | Layout 1             | `b1624fe05a75`  |
| 1500   | Layout 1             | `b1624fe05a75`  |
| 1493   | Layout 1             | `b1624fe05a75`  |
| 1489   | Layout 1             | `b1624fe05a75`  |
| 1485   | Layout 1             | `b1624fe05a75`  |
| 1481   | Layout 1             | `b1624fe05a75`  |
| 1474   | Layout 1             | `b1624fe05a75`  |
| 1466   | Layout 1             | `b1624fe05a75`  |
| 1462   | Layout 1             | `b1624fe05a75`  |
| 1459   | Layout 1             | `b1624fe05a75`  |
| 1453   | Layout 1             | `b1624fe05a75`  |
| 1450   | Layout 1             | `b1624fe05a75`  |
| 1445   | Layout 1             | `b1624fe05a75`  |
| 1439   | Layout 1             | `b1624fe05a75`  |
| 1433   | Layout 1             | `b1624fe05a75`  |
| 1430   | Layout 1             | `b1624fe05a75`  |
| 1426   | Layout 1             | `b1624fe05a75`  |
| 1421   | Layout 1             | `b1624fe05a75`  |
| 1417   | Layout 1             | `b1624fe05a75`  |
| 1416   | Layout 1             | `b1624fe05a75`  |
| 1409   | Layout 1             | `b1624fe05a75`  |
| 1405   | Layout 1             | `b1624fe05a75`  |
| 1401   | Layout 1             | `b1624fe05a75`  |
| 1396   | Layout 1             | `b1624fe05a75`  |
| 1391   | Layout 1             | `b1624fe05a75`  |
| 1390   | Layout 1             | `b1624fe05a75`  |
| 1386   | Layout 1             | `b1624fe05a75`  |
| 1381   | Layout 1             | `b1624fe05a75`  |
| 1379   | Layout 1             | `b1624fe05a75`  |
| 1372   | Layout 1             | `b1624fe05a75`  |
| 1366   | Layout 1             | `b1624fe05a75`  |
| 1364   | Layout 1             | `b1624fe05a75`  |
| 1363   | Layout 1             | `b1624fe05a75`  |
| 1360   | Layout 1             | `b1624fe05a75`  |
| 1358   | Layout 1             | `b1624fe05a75`  |
| 1355   | Layout 1             | `b1624fe05a75`  |
| 1351   | Layout 1             | `b1624fe05a75`  |
| 1348   | Layout 1             | `b1624fe05a75`  |
| 1346   | Layout 1             | `b1624fe05a75`  |
| 1341   | No documented layout | `b1624fe05a75`  |
| 1340   | No documented layout | `b1624fe05a75`  |
| 1338   | No documented layout | `b1624fe05a75`  |
| 1335   | No documented layout | `b1624fe05a75`  |
| 1333   | No documented layout | `b1624fe05a75`  |
| 1329   | No documented layout | `b1624fe05a75`  |
| 1327   | No documented layout | `b1624fe05a75`  |
| 1324   | No documented layout | `b1624fe05a75`  |
| 1321   | No documented layout | `b1624fe05a75`  |
| 1319   | No documented layout | `b1624fe05a75`  |
| 1318   | No documented layout | `b1624fe05a75`  |
| 1316   | No documented layout | `b1624fe05a75`  |
| 1313   | No documented layout | `b1624fe05a75`  |
| 1311   | No documented layout | `b1624fe05a75`  |
| 1309   | No documented layout | `b1624fe05a75`  |
| 1304   | No documented layout | `b1624fe05a75`  |
| 1292   | No documented layout | `b1624fe05a75`  |
| 1286   | No documented layout | `b1624fe05a75`  |
| 1280   | No file              | `b1624fe05a75`  |
| 1276   | No documented layout | `b1624fe05a75`  |
| 1267   | No documented layout | `b1624fe05a75`  |
| 1261   | No documented layout | `b1624fe05a75`  |
| 1256   | No file              | `b1624fe05a75`  |
| 1250   | No file              | `b1624fe05a75`  |
| 1246   | No file              | `b1624fe05a75`  |
| 1239   | No file              | `b1624fe05a75`  |
| 1230   | No file              | `b1624fe05a75`  |
| 1226   | No file              | `b1624fe05a75`  |
| 1220   | No file              | `b1624fe05a75`  |
| 1217   | No file              | `b1624fe05a75`  |
| 1211   | No file              | `b1624fe05a75`  |
| 1210   | No file              | `b1624fe05a75`  |
| 1208   | No file              | `b1624fe05a75`  |
| 1203   | No file              | `b1624fe05a75`  |
| 1197   | No file              | `b1624fe05a75`  |
| 1194   | No file              | `b1624fe05a75`  |
| 1192   | No file              | `b1624fe05a75`  |
| 1187   | No file              | `b1624fe05a75`  |
| 1183   | No file              | `b1624fe05a75`  |
| 1177   | No file              | `b1624fe05a75`  |
| 1173   | No file              | `b1624fe05a75`  |
| 1167   | No file              | `b1624fe05a75`  |
| 1164   | No file              | `b1624fe05a75`  |
| 1156   | No file              | `b1624fe05a75`  |
| 1149   | No file              | `b1624fe05a75`  |
| 1144   | No file              | `b1624fe05a75`  |
| 1137   | No file              | `b1624fe05a75`  |
| 1132   | No file              | `b1624fe05a75`  |
| 1127   | No file              | `b1624fe05a75`  |
| 1122   | No file              | `b1624fe05a75`  |
| 1118   | No file              | `b1624fe05a75`  |
| 1114   | No file              | `b1624fe05a75`  |
| 1109   | No file              | `b1624fe05a75`  |
| 1102   | No file              | `b1624fe05a75`  |
| 1096   | No file              | `b1624fe05a75`  |
| 1088   | No file              | `b1624fe05a75`  |
| 1081   | No file              | `b1624fe05a75`  |
| 1076   | No file              | `b1624fe05a75`  |
| 1069   | No file              | `b1624fe05a75`  |
| 1064   | No file              | `b1624fe05a75`  |
| 1058   | No file              | `b1624fe05a75`  |
| 1051   | No file              | `b1624fe05a75`  |
| 1044   | No file              | `b1624fe05a75`  |
| 1036   | No file              | `b1624fe05a75`  |
| 1026   | No file              | `b1624fe05a75`  |
| 1016   | No file              | `b1624fe05a75`  |
| 1009   | No file              | `b1624fe05a75`  |
| 1005   | No file              | `b1624fe05a75`  |
| 1000   | No file              | `b1624fe05a75`  |
| 998    | No file              | `b1624fe05a75`  |
| 990    | No file              | `b1624fe05a75`  |
| 979    | No file              | `b1624fe05a75`  |
| 972    | No file              | `b1624fe05a75`  |
| 963    | No file              | `b1624fe05a75`  |
| 955    | No file              | `b1624fe05a75`  |
| 946    | No file              | `b1624fe05a75`  |
| 938    | No file              | `b1624fe05a75`  |
| 927    | No file              | `b1624fe05a75`  |
| 911    | No file              | `b1624fe05a75`  |
| 904    | No file              | `b1624fe05a75`  |
| 899    | No file              | `b1624fe05a75`  |
| 894    | No file              | `b1624fe05a75`  |
| 885    | No file              | `b1624fe05a75`  |
| 879    | No file              | `b1624fe05a75`  |
| 872    | No file              | `b1624fe05a75`  |
| 864    | No file              | `b1624fe05a75`  |
| 855    | No file              | `b1624fe05a75`  |
| 853    | No file              | `b1624fe05a75`  |
| 845    | No file              | `b1624fe05a75`  |
| 837    | No file              | `b1624fe05a75`  |
| 829    | No file              | `b1624fe05a75`  |
| 822    | No file              | `b1624fe05a75`  |
| 814    | No file              | `b1624fe05a75`  |
| 805    | No file              | `b1624fe05a75`  |
| 794    | No file              | `b1624fe05a75`  |
| 787    | No file              | `b1624fe05a75`  |
| 780    | No file              | `b1624fe05a75`  |
| 771    | No file              | `b1624fe05a75`  |
| 760    | No file              | `b1624fe05a75`  |
| 748    | No file              | `b1624fe05a75`  |
| 741    | No file              | `b1624fe05a75`  |
| 736    | No file              | `b1624fe05a75`  |
| 731    | No file              | `b1624fe05a75`  |
| 723    | No file              | `b1624fe05a75`  |
| 711    | No file              | `b1624fe05a75`  |
| 707    | No file              | `b1624fe05a75`  |
| 697    | No file              | `b1624fe05a75`  |
| 689    | No file              | `b1624fe05a75`  |
| 683    | No file              | `b1624fe05a75`  |
| 678    | No file              | `b1624fe05a75`  |
| 670    | No file              | `b1624fe05a75`  |
| 661    | No file              | `b1624fe05a75`  |
| 656    | No file              | `b1624fe05a75`  |
| 652    | No file              | `b1624fe05a75`  |
| 643    | No file              | `b1624fe05a75`  |
| 637    | No file              | `b1624fe05a75`  |
| 630    | No file              | `b1624fe05a75`  |
| 627    | No file              | `b1624fe05a75`  |
| 621    | No file              | `b1624fe05a75`  |
| 617    | No file              | `b1624fe05a75`  |
| 615    | No file              | `b1624fe05a75`  |
| 606    | No file              | `b1624fe05a75`  |
| 599    | No file              | `b1624fe05a75`  |
| 592    | No file              | `b1624fe05a75`  |
| 586    | No file              | `b1624fe05a75`  |
| 577    | No file              | `b1624fe05a75`  |
| 569    | No file              | `b1624fe05a75`  |
| 561    | No file              | `b1624fe05a75`  |
| 554    | No file              | `b1624fe05a75`  |
| 542    | No file              | `b1624fe05a75`  |
| 532    | No file              | `b1624fe05a75`  |
| 531    | No file              | `b1624fe05a75`  |
| 526    | No file              | `b1624fe05a75`  |
| 521    | No file              | `b1624fe05a75`  |
| 517    | No file              | `b1624fe05a75`  |
| 510    | No file              | `b1624fe05a75`  |
| 508    | No file              | `b1624fe05a75`  |
| 504    | No file              | `b1624fe05a75`  |
| 497    | No file              | `b1624fe05a75`  |
| 491    | No file              | `b1624fe05a75`  |
| 485    | No file              | `b1624fe05a75`  |
| 478    | No file              | `b1624fe05a75`  |
| 472    | No file              | `b1624fe05a75`  |
| 466    | No file              | `b1624fe05a75`  |
| 457    | No file              | `b1624fe05a75`  |
| 452    | No file              | `b1624fe05a75`  |
| 449    | No file              | `b1624fe05a75`  |
| 435    | No file              | `b1624fe05a75`  |

<!-- versions:end -->

## Companion Files

| File                           | Required | Role                                                    |
| ------------------------------ | -------- | ------------------------------------------------------- |
| `vehicleskillowneroffset.dbss` | Optional | PABR index: character ID to the record's offset and size |
| `vehicleskill.dbss`            | Optional | The skills `skill_key` points at; their Korean names when LOC has none |
| `characterstaticoffset.dbss`   | Optional | Every `characterstatic.dbss` key, so a `character_id` without a row shows as plain text instead of a link |
| `languagedata_en.loc`          | Optional | Servant names (LOC type 6) and skill names (LOC type 8) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id` and `character_id_dup`, which are character
keys, to u32.

### File Layout

| Offset  | Type          | Field   | Notes                                  |
| ------- | ------------- | ------- | -------------------------------------- |
| `+0x00` | u32           | count   | 366 on client 3474                     |
| `+0x04` | Record[count] | records | Back to back, variable size, up to EOF |

### Record (variable: 16 bytes + skills)

| Offset  | Type                | Field            | Notes |
| ------- | ------------------- | ---------------- | ----- |
| `+0x00` | u32                 | character_id     | Servant character, as in `servant.bss` |
| `+0x04` | u32                 | character_id_dup | Equals `character_id` on every record |
| `+0x08` | u32                 | cant_learnable_rate | Weight of "Does not learn" ([Learn Chance](#learn-chance)); 0 on 218 records, up to 1,000,000 on 148 (client 3474) |
| `+0x0C` | u32                 | skill_count      | 0 to 37 on client 3474 |
| `+0x10` | Skill[skill_count]  | skills           | In `skill_key` order |

### Skill (16 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | skill_key  | `vehicleskill.dbss` key, 1 to 106 on client 3474 |
| `+0x04` | u32  | able       | 1,000,000 on 996 of 5,620 entries (client 3474) |
| `+0x08` | u32  | add_exp    | |
| `+0x0C` | u8   | is_learn   | 0 on 153 entries (client 3474) |
| `+0x0D` | u8   | unknown_0d | 1 on every entry of client 3561, 2 on clients 3474 and 3537 |
| `+0x0E` | u16  | unknown_0e | `0` on every entry (clients 1784 and 3474) |

### `vehicleskillowneroffset.dbss`

| Offset              | Type              | Field              | Notes                              |
| ------------------- | ----------------- | ------------------ | ---------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR`                             |
| `+0x04`             | u32               | count              | Equals the main file's `count`     |
| `+0x08`             | Offset Row[count] | entries            | Not in file order                  |
| `entries+0x00`      | String Table      | string_table       | Present but empty                  |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`  |
| `string_table+0x04` | u32               | zero               | `0`                                |

### Offset Row (12 bytes)

| Offset  | Type | Field        | Notes                                                       |
| ------- | ---- | ------------ | ----------------------------------------------------------- |
| `+0x00` | u32  | character_id | The record's `character_id`                                 |
| `+0x04` | u32  | offset       | Where the record's `character_id_dup` starts, 4 bytes into the record |
| `+0x08` | u32  | size         | Record size minus 4 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 2

`character_id` and `character_id_dup` are u16. `offset` points 2 bytes into the
record and `size` is the record size minus 2.

### Record (variable: 12 bytes + skills)

| Offset  | Type                | Field            | Notes |
| ------- | ------------------- | ---------------- | ----- |
| `+0x00` | u16                 | character_id | |
| `+0x02` | u16                 | character_id_dup | |
| `+0x04` | u32                 | cant_learnable_rate | |
| `+0x08` | u32                 | skill_count | |
| `+0x0C` | Skill[skill_count]  | skills | |

### Offset Row (10 bytes)

| Offset  | Type | Field        | Notes                                                       |
| ------- | ---- | ------------ | ----------------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 1

Client 1784 has no `cant_learnable_rate` and stores `skill_key` as a u8; it has 288
records and 4,134 skills, keys 1 to 76.

### Record (variable: 8 bytes + skills)

| Offset  | Type                | Field            | Notes |
| ------- | ------------------- | ---------------- | ----- |
| `+0x00` | u16                 | character_id     | |
| `+0x02` | u16                 | character_id_dup | |
| `+0x04` | u32                 | skill_count      | 0 to 27 |
| `+0x08` | Skill[skill_count]  | skills           | In `skill_key` order on 286 of 288 records |

### Skill (13 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u8   | skill_key  | |
| `+0x01` | u32  | able       | |
| `+0x05` | u32  | add_exp    | |
| `+0x09` | u8   | is_learn   | |
| `+0x0A` | u8   | unknown_0d | `0` on every entry |
| `+0x0B` | u16  | unknown_0e | `0` on every entry |

## Learn Chance

The horse growth window (Horse Growth Info, My Horse Info tab) lists a
chance per skill and a "Does not learn" row. The client Lua
(`panel_dialog_servantsimulator_5`) fills that row from
`ToClient_GetHorseSimulateDetailInformationCantLearnableRate()`. With the
window's Total Gain Chance `g`:

```text
chance(skill)   = able × (1 + g) / (cant_learnable_rate + sum of able of the skills not learned yet)
chance(nothing) = 100% - sum of chance(skill)
```

Learned and inherent skills drop out of the sum. On 103 of the 148 records
with a non-zero `cant_learnable_rate` (client 3474), it plus the `able` of
every entry below 1,000,000 is exactly 1,000,000; the formula does not need
that, and holds on a record where the total is 1,061,581 too (9890 below).

Checked on 2026-10-20 (client 3474) with Training Artisan 7, on two tier 6
stallions of the 9915 group (9915, 9952, 9953, 9973, 9978:
`cant_learnable_rate` 536,040, Hind Kick 75,000) at Total Gain Chance
21.7%, and on the tier 8 mare 9890 (`cant_learnable_rate` 379,906, Caution
37,000, Two-seater 9,000) at 31.7%:

| Horse | Learned | Sum | Chance | Does not learn |
| ----- | ------- | --- | ------ | -------------- |
| 9953 (Breed 11), level 8 | Fore Chop, Sprint (inherent) | 924,405 | Hind Kick 9.8739% (shown 9.8739%) | 48.8715% (shown 48.8715%) |
| 9915 (Breed 2), level 4 | Sprint (inherent), Start Accel, Streak Leap | 906,912 | Hind Kick 10.0644% (shown 10.0644%) | 50.2327% (shown 50.2327%) |
| 9890 (Breed 13), level 30 | 18 of 20, S: Instant Accel and Sprint inherent | 425,906 | Caution 11.4413%, Two-seater 2.7830% (shown 11.4413%, 2.783%) | 85.7757% (shown 85.7757%) |

The window's Base Coat line (`bdoservanttitless.bss`) names the breed,
which picks one character of the group. The level 4 horse's window lists
three learned skills; only Streak Leap
(38,064) as the third one gives its shown chances, and Drift, Fore Chop,
High Jump, Quick Stop and Instant Accel then match to the last digit too.

## Field Names

The names follow the `VehicleSkillOwner_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784: one row per `CharacterKey` with
`Able_N`, `AddExp_N` and `IsLearn_N` for skill keys 1 to 76. On client 1784
(288 records, every one in the sheet) the entries match by value:

| Column | Field | Equal (client 1784, 4,134 entries) | Equal (client 3474, 3,899 entries of 279 shared records) |
| ------ | ----- | ---------------------------------- | -------------------------------------------------------- |
| `Able_N` | `able` of the entry with `skill_key` N | 4,112 | 2,529 |
| `AddExp_N` | `add_exp` | 4,134 | 3,197 |
| `IsLearn_N` | `is_learn` | 4,134 | 3,899 |

The 22 client 1784 `able` misses are sheet values with a fraction stored
truncated (`4666.666667` as 4,666). Every record lists each skill whose
`Able_N` is not 0; 23 records also list skills whose `Able_N` is 0. The
client 3474 misses come from changed values: `able` 1,000,000 and `add_exp`
0 where client 1784 has 200,000 and 2,500 (camel 9081, Fore Chop 20 and
Hind Kick 21), and the client Lua gates the
skill-rate display of the breeding simulator behind
`_ContentsGroup_VehicleLearnSkill_Renewal`.

## Open Questions

### Records With No Does-Not-Learn Weight

`cant_learnable_rate` is new on client 3474: 0 on all tier 1 to 5 horses
and on 218 records in all, non-zero on 148, mostly tier 6 to 9 horses. 51
of the 218 start with every skill they list (31619, checked in game, shows
Skill List (27) with all 27 at 100%), but the other 167, among them every
tier 1 to 5 horse, still have skills to learn. With a weight of 0 the
formula gives "Does not learn" 0% and the skills more than 100% in sum, so
the window either shows those horses another way or uses another formula
for them.

### The Constant Byte

`unknown_0d` is 1 on every entry of client 3561, 2 on clients 3474 and 3537,
and 0 on client 1784.
