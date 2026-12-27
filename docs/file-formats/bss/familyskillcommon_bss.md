# `familyskillcommon.bss` Format

## Purpose

The settings around the family skills of older clients: the highest number of
family skill points, the points each character level adds to the cap, the
experience to each next point, and which
[`familyskill.dbss`](../dbss/familyskill_dbss.md) rows are the levels of one
skill.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records                                     | Row bytes |
| ------ | -------------- | ----------------------- | ----- | ------------------------------------------- | --------- |
| 1      | 1226 and later | `familyskillcommon.bss` | 2,871 | 7 Level Grade, 201 Experience, 4 Skill Line | 12        |

| Layout | File                    | Known           | Unknown    |
| ------ | ----------------------- | --------------- | ---------- |
| 1      | `familyskillcommon.bss` | 2,867 B (99.9%) | 4 B (0.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `c2b97209d41a`  |
| 3537   | No file  | `c2b97209d41a`  |
| 3483   | No file  | `c2b97209d41a`  |
| 3482   | No file  | `c2b97209d41a`  |
| 3474   | No file  | `c2b97209d41a`  |
| 3473   | No file  | `c2b97209d41a`  |
| 3464   | No file  | `c2b97209d41a`  |
| 3458   | No file  | `c2b97209d41a`  |
| 3454   | No file  | `c2b97209d41a`  |
| 3444   | No file  | `c2b97209d41a`  |
| 3435   | No file  | `c2b97209d41a`  |
| 3426   | No file  | `c2b97209d41a`  |
| 3418   | No file  | `c2b97209d41a`  |
| 3412   | No file  | `c2b97209d41a`  |
| 3402   | No file  | `c2b97209d41a`  |
| 3396   | No file  | `c2b97209d41a`  |
| 3387   | No file  | `c2b97209d41a`  |
| 3381   | No file  | `c2b97209d41a`  |
| 3373   | No file  | `c2b97209d41a`  |
| 3364   | No file  | `c2b97209d41a`  |
| 3356   | No file  | `c2b97209d41a`  |
| 3349   | No file  | `c2b97209d41a`  |
| 3342   | No file  | `c2b97209d41a`  |
| 3335   | No file  | `c2b97209d41a`  |
| 3326   | No file  | `c2b97209d41a`  |
| 3321   | No file  | `c2b97209d41a`  |
| 3314   | No file  | `c2b97209d41a`  |
| 3303   | No file  | `c2b97209d41a`  |
| 3302   | No file  | `c2b97209d41a`  |
| 3293   | No file  | `c2b97209d41a`  |
| 3283   | No file  | `c2b97209d41a`  |
| 3275   | No file  | `c2b97209d41a`  |
| 3267   | No file  | `c2b97209d41a`  |
| 3258   | No file  | `c2b97209d41a`  |
| 3251   | No file  | `c2b97209d41a`  |
| 3242   | No file  | `c2b97209d41a`  |
| 3235   | No file  | `c2b97209d41a`  |
| 3229   | No file  | `c2b97209d41a`  |
| 3212   | No file  | `c2b97209d41a`  |
| 3203   | No file  | `c2b97209d41a`  |
| 3193   | No file  | `c2b97209d41a`  |
| 3186   | No file  | `c2b97209d41a`  |
| 3177   | No file  | `c2b97209d41a`  |
| 3169   | No file  | `c2b97209d41a`  |
| 3158   | No file  | `c2b97209d41a`  |
| 3151   | No file  | `c2b97209d41a`  |
| 3144   | No file  | `c2b97209d41a`  |
| 3133   | No file  | `c2b97209d41a`  |
| 3125   | No file  | `c2b97209d41a`  |
| 3118   | No file  | `c2b97209d41a`  |
| 3111   | No file  | `c2b97209d41a`  |
| 3103   | No file  | `c2b97209d41a`  |
| 3095   | No file  | `c2b97209d41a`  |
| 3086   | No file  | `c2b97209d41a`  |
| 3072   | No file  | `c2b97209d41a`  |
| 3062   | No file  | `c2b97209d41a`  |
| 3052   | No file  | `c2b97209d41a`  |
| 3045   | No file  | `c2b97209d41a`  |
| 3037   | No file  | `c2b97209d41a`  |
| 3030   | No file  | `c2b97209d41a`  |
| 3021   | No file  | `c2b97209d41a`  |
| 3012   | No file  | `c2b97209d41a`  |
| 3002   | No file  | `c2b97209d41a`  |
| 2995   | No file  | `c2b97209d41a`  |
| 2987   | No file  | `c2b97209d41a`  |
| 2978   | No file  | `c2b97209d41a`  |
| 2970   | No file  | `c2b97209d41a`  |
| 2959   | No file  | `c2b97209d41a`  |
| 2951   | No file  | `c2b97209d41a`  |
| 2942   | No file  | `c2b97209d41a`  |
| 2935   | No file  | `c2b97209d41a`  |
| 2932   | No file  | `c2b97209d41a`  |
| 2923   | No file  | `c2b97209d41a`  |
| 2919   | No file  | `c2b97209d41a`  |
| 2907   | No file  | `c2b97209d41a`  |
| 2900   | No file  | `c2b97209d41a`  |
| 2891   | No file  | `c2b97209d41a`  |
| 2882   | No file  | `c2b97209d41a`  |
| 2872   | No file  | `c2b97209d41a`  |
| 2863   | No file  | `c2b97209d41a`  |
| 2855   | No file  | `c2b97209d41a`  |
| 2849   | No file  | `c2b97209d41a`  |
| 2844   | No file  | `c2b97209d41a`  |
| 2834   | No file  | `c2b97209d41a`  |
| 2825   | No file  | `c2b97209d41a`  |
| 2819   | No file  | `c2b97209d41a`  |
| 2811   | No file  | `c2b97209d41a`  |
| 2803   | No file  | `c2b97209d41a`  |
| 2794   | No file  | `c2b97209d41a`  |
| 2783   | No file  | `c2b97209d41a`  |
| 2774   | No file  | `c2b97209d41a`  |
| 2765   | No file  | `c2b97209d41a`  |
| 2756   | No file  | `c2b97209d41a`  |
| 2750   | No file  | `c2b97209d41a`  |
| 2743   | No file  | `c2b97209d41a`  |
| 2736   | No file  | `c2b97209d41a`  |
| 2726   | No file  | `c2b97209d41a`  |
| 2717   | No file  | `c2b97209d41a`  |
| 2709   | No file  | `c2b97209d41a`  |
| 2703   | No file  | `c2b97209d41a`  |
| 2695   | No file  | `c2b97209d41a`  |
| 2684   | No file  | `c2b97209d41a`  |
| 2672   | No file  | `c2b97209d41a`  |
| 2665   | No file  | `c2b97209d41a`  |
| 2657   | No file  | `c2b97209d41a`  |
| 2649   | No file  | `c2b97209d41a`  |
| 2644   | No file  | `c2b97209d41a`  |
| 2637   | No file  | `c2b97209d41a`  |
| 2629   | No file  | `c2b97209d41a`  |
| 2619   | No file  | `c2b97209d41a`  |
| 2612   | No file  | `c2b97209d41a`  |
| 2606   | No file  | `c2b97209d41a`  |
| 2602   | No file  | `c2b97209d41a`  |
| 2601   | No file  | `c2b97209d41a`  |
| 2592   | No file  | `c2b97209d41a`  |
| 2583   | No file  | `c2b97209d41a`  |
| 2575   | Layout 1 | `c2b97209d41a`  |
| 2567   | Layout 1 | `c2b97209d41a`  |
| 2560   | Layout 1 | `c2b97209d41a`  |
| 2553   | Layout 1 | `c2b97209d41a`  |
| 2545   | Layout 1 | `c2b97209d41a`  |
| 2538   | Layout 1 | `c2b97209d41a`  |
| 2529   | Layout 1 | `c2b97209d41a`  |
| 2519   | Layout 1 | `c2b97209d41a`  |
| 2513   | Layout 1 | `c2b97209d41a`  |
| 2510   | Layout 1 | `c2b97209d41a`  |
| 2507   | Layout 1 | `c2b97209d41a`  |
| 2503   | Layout 1 | `c2b97209d41a`  |
| 2498   | Layout 1 | `c2b97209d41a`  |
| 2492   | Layout 1 | `c2b97209d41a`  |
| 2487   | Layout 1 | `c2b97209d41a`  |
| 2480   | Layout 1 | `c2b97209d41a`  |
| 2474   | Layout 1 | `c2b97209d41a`  |
| 2468   | Layout 1 | `c2b97209d41a`  |
| 2460   | Layout 1 | `c2b97209d41a`  |
| 2453   | Layout 1 | `c2b97209d41a`  |
| 2444   | Layout 1 | `c2b97209d41a`  |
| 2438   | Layout 1 | `c2b97209d41a`  |
| 2434   | Layout 1 | `c2b97209d41a`  |
| 2429   | Layout 1 | `c2b97209d41a`  |
| 2421   | Layout 1 | `c2b97209d41a`  |
| 2414   | Layout 1 | `c2b97209d41a`  |
| 2407   | Layout 1 | `c2b97209d41a`  |
| 2401   | Layout 1 | `c2b97209d41a`  |
| 2397   | Layout 1 | `c2b97209d41a`  |
| 2393   | Layout 1 | `c2b97209d41a`  |
| 2384   | Layout 1 | `c2b97209d41a`  |
| 2378   | Layout 1 | `c2b97209d41a`  |
| 2372   | Layout 1 | `c2b97209d41a`  |
| 2358   | Layout 1 | `c2b97209d41a`  |
| 2352   | Layout 1 | `c2b97209d41a`  |
| 2347   | Layout 1 | `c2b97209d41a`  |
| 2343   | Layout 1 | `c2b97209d41a`  |
| 2335   | Layout 1 | `c2b97209d41a`  |
| 2327   | Layout 1 | `c2b97209d41a`  |
| 2324   | Layout 1 | `c2b97209d41a`  |
| 2319   | Layout 1 | `c2b97209d41a`  |
| 2313   | Layout 1 | `c2b97209d41a`  |
| 2308   | Layout 1 | `c2b97209d41a`  |
| 2302   | Layout 1 | `c2b97209d41a`  |
| 2295   | Layout 1 | `c2b97209d41a`  |
| 2290   | Layout 1 | `c2b97209d41a`  |
| 2284   | Layout 1 | `c2b97209d41a`  |
| 2276   | Layout 1 | `c2b97209d41a`  |
| 2269   | Layout 1 | `c2b97209d41a`  |
| 2259   | Layout 1 | `c2b97209d41a`  |
| 2250   | Layout 1 | `c2b97209d41a`  |
| 2243   | Layout 1 | `c2b97209d41a`  |
| 2235   | Layout 1 | `c2b97209d41a`  |
| 2229   | Layout 1 | `c2b97209d41a`  |
| 2224   | Layout 1 | `c2b97209d41a`  |
| 2218   | Layout 1 | `c2b97209d41a`  |
| 2215   | Layout 1 | `c2b97209d41a`  |
| 2207   | Layout 1 | `c2b97209d41a`  |
| 2203   | Layout 1 | `c2b97209d41a`  |
| 2196   | Layout 1 | `c2b97209d41a`  |
| 2192   | Layout 1 | `c2b97209d41a`  |
| 2189   | Layout 1 | `c2b97209d41a`  |
| 2183   | Layout 1 | `c2b97209d41a`  |
| 2179   | Layout 1 | `c2b97209d41a`  |
| 2171   | Layout 1 | `c2b97209d41a`  |
| 2163   | Layout 1 | `c2b97209d41a`  |
| 2156   | Layout 1 | `c2b97209d41a`  |
| 2151   | Layout 1 | `c2b97209d41a`  |
| 2147   | Layout 1 | `c2b97209d41a`  |
| 2142   | Layout 1 | `c2b97209d41a`  |
| 2138   | Layout 1 | `c2b97209d41a`  |
| 2134   | Layout 1 | `c2b97209d41a`  |
| 2130   | Layout 1 | `c2b97209d41a`  |
| 2122   | Layout 1 | `c2b97209d41a`  |
| 2107   | Layout 1 | `c2b97209d41a`  |
| 2098   | Layout 1 | `c2b97209d41a`  |
| 2089   | Layout 1 | `c2b97209d41a`  |
| 2081   | Layout 1 | `c2b97209d41a`  |
| 2073   | Layout 1 | `c2b97209d41a`  |
| 2067   | Layout 1 | `c2b97209d41a`  |
| 2063   | Layout 1 | `c2b97209d41a`  |
| 2059   | Layout 1 | `c2b97209d41a`  |
| 2052   | Layout 1 | `c2b97209d41a`  |
| 2044   | Layout 1 | `c2b97209d41a`  |
| 2039   | Layout 1 | `c2b97209d41a`  |
| 2032   | Layout 1 | `c2b97209d41a`  |
| 2025   | Layout 1 | `c2b97209d41a`  |
| 2011   | Layout 1 | `c2b97209d41a`  |
| 2005   | Layout 1 | `c2b97209d41a`  |
| 2000   | Layout 1 | `c2b97209d41a`  |
| 1996   | Layout 1 | `c2b97209d41a`  |
| 1991   | Layout 1 | `c2b97209d41a`  |
| 1985   | Layout 1 | `c2b97209d41a`  |
| 1980   | Layout 1 | `c2b97209d41a`  |
| 1969   | Layout 1 | `c2b97209d41a`  |
| 1964   | Layout 1 | `c2b97209d41a`  |
| 1958   | Layout 1 | `c2b97209d41a`  |
| 1950   | Layout 1 | `c2b97209d41a`  |
| 1945   | Layout 1 | `c2b97209d41a`  |
| 1937   | Layout 1 | `c2b97209d41a`  |
| 1933   | Layout 1 | `c2b97209d41a`  |
| 1927   | Layout 1 | `c2b97209d41a`  |
| 1921   | Layout 1 | `c2b97209d41a`  |
| 1914   | Layout 1 | `c2b97209d41a`  |
| 1908   | Layout 1 | `c2b97209d41a`  |
| 1897   | Layout 1 | `c2b97209d41a`  |
| 1892   | Layout 1 | `c2b97209d41a`  |
| 1886   | Layout 1 | `c2b97209d41a`  |
| 1881   | Layout 1 | `c2b97209d41a`  |
| 1871   | Layout 1 | `c2b97209d41a`  |
| 1866   | Layout 1 | `c2b97209d41a`  |
| 1862   | Layout 1 | `c2b97209d41a`  |
| 1854   | Layout 1 | `c2b97209d41a`  |
| 1846   | Layout 1 | `c2b97209d41a`  |
| 1838   | Layout 1 | `c2b97209d41a`  |
| 1832   | Layout 1 | `c2b97209d41a`  |
| 1826   | Layout 1 | `c2b97209d41a`  |
| 1822   | Layout 1 | `c2b97209d41a`  |
| 1818   | Layout 1 | `c2b97209d41a`  |
| 1804   | Layout 1 | `c2b97209d41a`  |
| 1794   | Layout 1 | `c2b97209d41a`  |
| 1790   | Layout 1 | `c2b97209d41a`  |
| 1784   | Layout 1 | `c2b97209d41a`  |
| 1774   | Layout 1 | `c2b97209d41a`  |
| 1771   | Layout 1 | `c2b97209d41a`  |
| 1762   | Layout 1 | `c2b97209d41a`  |
| 1759   | Layout 1 | `c2b97209d41a`  |
| 1754   | Layout 1 | `c2b97209d41a`  |
| 1749   | Layout 1 | `c2b97209d41a`  |
| 1743   | Layout 1 | `c2b97209d41a`  |
| 1737   | Layout 1 | `c2b97209d41a`  |
| 1731   | Layout 1 | `c2b97209d41a`  |
| 1725   | Layout 1 | `c2b97209d41a`  |
| 1717   | Layout 1 | `c2b97209d41a`  |
| 1710   | Layout 1 | `c2b97209d41a`  |
| 1704   | Layout 1 | `c2b97209d41a`  |
| 1698   | Layout 1 | `c2b97209d41a`  |
| 1690   | Layout 1 | `c2b97209d41a`  |
| 1685   | Layout 1 | `c2b97209d41a`  |
| 1680   | Layout 1 | `c2b97209d41a`  |
| 1674   | Layout 1 | `c2b97209d41a`  |
| 1668   | Layout 1 | `c2b97209d41a`  |
| 1659   | Layout 1 | `c2b97209d41a`  |
| 1649   | Layout 1 | `c2b97209d41a`  |
| 1642   | Layout 1 | `c2b97209d41a`  |
| 1636   | Layout 1 | `c2b97209d41a`  |
| 1628   | Layout 1 | `c2b97209d41a`  |
| 1622   | Layout 1 | `c2b97209d41a`  |
| 1614   | Layout 1 | `c2b97209d41a`  |
| 1608   | Layout 1 | `c2b97209d41a`  |
| 1602   | Layout 1 | `c2b97209d41a`  |
| 1598   | Layout 1 | `c2b97209d41a`  |
| 1594   | Layout 1 | `c2b97209d41a`  |
| 1590   | Layout 1 | `c2b97209d41a`  |
| 1587   | Layout 1 | `c2b97209d41a`  |
| 1584   | Layout 1 | `c2b97209d41a`  |
| 1579   | Layout 1 | `c2b97209d41a`  |
| 1572   | Layout 1 | `c2b97209d41a`  |
| 1565   | Layout 1 | `c2b97209d41a`  |
| 1559   | Layout 1 | `c2b97209d41a`  |
| 1554   | Layout 1 | `c2b97209d41a`  |
| 1547   | Layout 1 | `c2b97209d41a`  |
| 1537   | Layout 1 | `c2b97209d41a`  |
| 1529   | Layout 1 | `c2b97209d41a`  |
| 1524   | Layout 1 | `c2b97209d41a`  |
| 1519   | Layout 1 | `c2b97209d41a`  |
| 1509   | Layout 1 | `c2b97209d41a`  |
| 1506   | Layout 1 | `c2b97209d41a`  |
| 1504   | Layout 1 | `c2b97209d41a`  |
| 1500   | Layout 1 | `c2b97209d41a`  |
| 1493   | Layout 1 | `c2b97209d41a`  |
| 1489   | Layout 1 | `c2b97209d41a`  |
| 1485   | Layout 1 | `c2b97209d41a`  |
| 1481   | Layout 1 | `c2b97209d41a`  |
| 1474   | Layout 1 | `c2b97209d41a`  |
| 1466   | Layout 1 | `c2b97209d41a`  |
| 1462   | Layout 1 | `c2b97209d41a`  |
| 1459   | Layout 1 | `c2b97209d41a`  |
| 1453   | Layout 1 | `c2b97209d41a`  |
| 1450   | Layout 1 | `c2b97209d41a`  |
| 1445   | Layout 1 | `c2b97209d41a`  |
| 1439   | Layout 1 | `c2b97209d41a`  |
| 1433   | Layout 1 | `c2b97209d41a`  |
| 1430   | Layout 1 | `c2b97209d41a`  |
| 1426   | Layout 1 | `c2b97209d41a`  |
| 1421   | Layout 1 | `c2b97209d41a`  |
| 1417   | Layout 1 | `c2b97209d41a`  |
| 1416   | Layout 1 | `c2b97209d41a`  |
| 1409   | Layout 1 | `c2b97209d41a`  |
| 1405   | Layout 1 | `c2b97209d41a`  |
| 1401   | Layout 1 | `c2b97209d41a`  |
| 1396   | Layout 1 | `c2b97209d41a`  |
| 1391   | Layout 1 | `c2b97209d41a`  |
| 1390   | Layout 1 | `c2b97209d41a`  |
| 1386   | Layout 1 | `c2b97209d41a`  |
| 1381   | Layout 1 | `c2b97209d41a`  |
| 1379   | Layout 1 | `c2b97209d41a`  |
| 1372   | Layout 1 | `c2b97209d41a`  |
| 1366   | Layout 1 | `c2b97209d41a`  |
| 1364   | Layout 1 | `c2b97209d41a`  |
| 1363   | Layout 1 | `c2b97209d41a`  |
| 1360   | Layout 1 | `c2b97209d41a`  |
| 1358   | Layout 1 | `c2b97209d41a`  |
| 1355   | Layout 1 | `c2b97209d41a`  |
| 1351   | Layout 1 | `c2b97209d41a`  |
| 1348   | Layout 1 | `c2b97209d41a`  |
| 1346   | Layout 1 | `c2b97209d41a`  |
| 1341   | Layout 1 | `c2b97209d41a`  |
| 1340   | Layout 1 | `c2b97209d41a`  |
| 1338   | Layout 1 | `c2b97209d41a`  |
| 1335   | Layout 1 | `c2b97209d41a`  |
| 1333   | Layout 1 | `c2b97209d41a`  |
| 1329   | Layout 1 | `c2b97209d41a`  |
| 1327   | Layout 1 | `c2b97209d41a`  |
| 1324   | Layout 1 | `c2b97209d41a`  |
| 1321   | Layout 1 | `c2b97209d41a`  |
| 1319   | Layout 1 | `c2b97209d41a`  |
| 1318   | Layout 1 | `c2b97209d41a`  |
| 1316   | Layout 1 | `c2b97209d41a`  |
| 1313   | Layout 1 | `c2b97209d41a`  |
| 1311   | Layout 1 | `c2b97209d41a`  |
| 1309   | Layout 1 | `c2b97209d41a`  |
| 1304   | Layout 1 | `c2b97209d41a`  |
| 1292   | Layout 1 | `c2b97209d41a`  |
| 1286   | Layout 1 | `c2b97209d41a`  |
| 1280   | Layout 1 | `c2b97209d41a`  |
| 1276   | Layout 1 | `c2b97209d41a`  |
| 1267   | Layout 1 | `c2b97209d41a`  |
| 1261   | Layout 1 | `c2b97209d41a`  |
| 1256   | Layout 1 | `c2b97209d41a`  |
| 1250   | Layout 1 | `c2b97209d41a`  |
| 1246   | Layout 1 | `c2b97209d41a`  |
| 1239   | Layout 1 | `c2b97209d41a`  |
| 1230   | Layout 1 | `c2b97209d41a`  |
| 1226   | Layout 1 | `c2b97209d41a`  |
| 1220   | No file  | `c2b97209d41a`  |
| 1217   | No file  | `c2b97209d41a`  |
| 1211   | No file  | `c2b97209d41a`  |
| 1210   | No file  | `c2b97209d41a`  |
| 1208   | No file  | `c2b97209d41a`  |
| 1203   | No file  | `c2b97209d41a`  |
| 1197   | No file  | `c2b97209d41a`  |
| 1194   | No file  | `c2b97209d41a`  |
| 1192   | No file  | `c2b97209d41a`  |
| 1187   | No file  | `c2b97209d41a`  |
| 1183   | No file  | `c2b97209d41a`  |
| 1177   | No file  | `c2b97209d41a`  |
| 1173   | No file  | `c2b97209d41a`  |
| 1167   | No file  | `c2b97209d41a`  |
| 1164   | No file  | `c2b97209d41a`  |
| 1156   | No file  | `c2b97209d41a`  |
| 1149   | No file  | `c2b97209d41a`  |
| 1144   | No file  | `c2b97209d41a`  |
| 1137   | No file  | `c2b97209d41a`  |
| 1132   | No file  | `c2b97209d41a`  |
| 1127   | No file  | `c2b97209d41a`  |
| 1122   | No file  | `c2b97209d41a`  |
| 1118   | No file  | `c2b97209d41a`  |
| 1114   | No file  | `c2b97209d41a`  |
| 1109   | No file  | `c2b97209d41a`  |
| 1102   | No file  | `c2b97209d41a`  |
| 1096   | No file  | `c2b97209d41a`  |
| 1088   | No file  | `c2b97209d41a`  |
| 1081   | No file  | `c2b97209d41a`  |
| 1076   | No file  | `c2b97209d41a`  |
| 1069   | No file  | `c2b97209d41a`  |
| 1064   | No file  | `c2b97209d41a`  |
| 1058   | No file  | `c2b97209d41a`  |
| 1051   | No file  | `c2b97209d41a`  |
| 1044   | No file  | `c2b97209d41a`  |
| 1036   | No file  | `c2b97209d41a`  |
| 1026   | No file  | `c2b97209d41a`  |
| 1016   | No file  | `c2b97209d41a`  |
| 1009   | No file  | `c2b97209d41a`  |
| 1005   | No file  | `c2b97209d41a`  |
| 1000   | No file  | `c2b97209d41a`  |
| 998    | No file  | `c2b97209d41a`  |
| 990    | No file  | `c2b97209d41a`  |
| 979    | No file  | `c2b97209d41a`  |
| 972    | No file  | `c2b97209d41a`  |
| 963    | No file  | `c2b97209d41a`  |
| 955    | No file  | `c2b97209d41a`  |
| 946    | No file  | `c2b97209d41a`  |
| 938    | No file  | `c2b97209d41a`  |
| 927    | No file  | `c2b97209d41a`  |
| 911    | No file  | `c2b97209d41a`  |
| 904    | No file  | `c2b97209d41a`  |
| 899    | No file  | `c2b97209d41a`  |
| 894    | No file  | `c2b97209d41a`  |
| 885    | No file  | `c2b97209d41a`  |
| 879    | No file  | `c2b97209d41a`  |
| 872    | No file  | `c2b97209d41a`  |
| 864    | No file  | `c2b97209d41a`  |
| 855    | No file  | `c2b97209d41a`  |
| 853    | No file  | `c2b97209d41a`  |
| 845    | No file  | `c2b97209d41a`  |
| 837    | No file  | `c2b97209d41a`  |
| 829    | No file  | `c2b97209d41a`  |
| 822    | No file  | `c2b97209d41a`  |
| 814    | No file  | `c2b97209d41a`  |
| 805    | No file  | `c2b97209d41a`  |
| 794    | No file  | `c2b97209d41a`  |
| 787    | No file  | `c2b97209d41a`  |
| 780    | No file  | `c2b97209d41a`  |
| 771    | No file  | `c2b97209d41a`  |
| 760    | No file  | `c2b97209d41a`  |
| 748    | No file  | `c2b97209d41a`  |
| 741    | No file  | `c2b97209d41a`  |
| 736    | No file  | `c2b97209d41a`  |
| 731    | No file  | `c2b97209d41a`  |
| 723    | No file  | `c2b97209d41a`  |
| 711    | No file  | `c2b97209d41a`  |
| 707    | No file  | `c2b97209d41a`  |
| 697    | No file  | `c2b97209d41a`  |
| 689    | No file  | `c2b97209d41a`  |
| 683    | No file  | `c2b97209d41a`  |
| 678    | No file  | `c2b97209d41a`  |
| 670    | No file  | `c2b97209d41a`  |
| 661    | No file  | `c2b97209d41a`  |
| 656    | No file  | `c2b97209d41a`  |
| 652    | No file  | `c2b97209d41a`  |
| 643    | No file  | `c2b97209d41a`  |
| 637    | No file  | `c2b97209d41a`  |
| 630    | No file  | `c2b97209d41a`  |
| 627    | No file  | `c2b97209d41a`  |
| 621    | No file  | `c2b97209d41a`  |
| 617    | No file  | `c2b97209d41a`  |
| 615    | No file  | `c2b97209d41a`  |
| 606    | No file  | `c2b97209d41a`  |
| 599    | No file  | `c2b97209d41a`  |
| 592    | No file  | `c2b97209d41a`  |
| 586    | No file  | `c2b97209d41a`  |
| 577    | No file  | `c2b97209d41a`  |
| 569    | No file  | `c2b97209d41a`  |
| 561    | No file  | `c2b97209d41a`  |
| 554    | No file  | `c2b97209d41a`  |
| 542    | No file  | `c2b97209d41a`  |
| 532    | No file  | `c2b97209d41a`  |
| 531    | No file  | `c2b97209d41a`  |
| 526    | No file  | `c2b97209d41a`  |
| 521    | No file  | `c2b97209d41a`  |
| 517    | No file  | `c2b97209d41a`  |
| 510    | No file  | `c2b97209d41a`  |
| 508    | No file  | `c2b97209d41a`  |
| 504    | No file  | `c2b97209d41a`  |
| 497    | No file  | `c2b97209d41a`  |
| 491    | No file  | `c2b97209d41a`  |
| 485    | No file  | `c2b97209d41a`  |
| 478    | No file  | `c2b97209d41a`  |
| 472    | No file  | `c2b97209d41a`  |
| 466    | No file  | `c2b97209d41a`  |
| 457    | No file  | `c2b97209d41a`  |
| 452    | No file  | `c2b97209d41a`  |
| 449    | No file  | `c2b97209d41a`  |
| 435    | No file  | `c2b97209d41a`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                            |
| --------------------- | -------- | ----------------------------------------------- |
| `languagedata_en.loc` | Optional | The description and the skill names (type `69`) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type                         | Field              | Notes                                                                                       |
| ------------------- | ---------------------------- | ------------------ | ------------------------------------------------------------------------------------------- |
| `+0x00`             | char[4]                      | magic              | ASCII `PABR`                                                                                |
| `+0x04`             | u32                          | max_skill_point    | `200` (client 1784)                                                                         |
| `+0x08`             | u32                          | description_ref    | String table index of the Korean text in the skill window, LOC type 69 under `str_id1` `99` |
| `+0x0C`             | u32                          | unknown_0c         | `4` (clients 1226 to 2575)                                                                  |
| `+0x10`             | u32                          | level_count        | `7` on client 1784, `6` on client 1226 and `0` on client 1256                               |
| `+0x14`             | Level Grade[level_count]     | level_grades       | See Level Grade                                                                             |
| `level_grades+0x00` | u32                          | experience_count   | `201`, one for each point total from `0` to `max_skill_point` (client 1784)                 |
| `level_grades+0x04` | Experience[experience_count] | experiences        | See Experience                                                                              |
| `experiences+0x00`  | Skill Line[4]                | skill_lines        | See Skill Line                                                                              |
| `skill_lines+0x00`  | String Table                 | string_table       | See String Table                                                                            |
| `string_table+0x00` | u32                          | string_table_start | Absolute offset of `string_count`                                                           |
| `string_table+0x04` | u32                          | zero               | Always `0`                                                                                  |

### Level Grade (8 bytes)

| Offset  | Type | Field       | Notes                                                          |
| ------- | ---- | ----------- | -------------------------------------------------------------- |
| `+0x00` | u32  | level       | Character level, `60` to `66` (client 1784)                    |
| `+0x04` | u32  | grade_point | Points a character of that level in the family adds to the cap |

### Experience (12 bytes)

| Offset  | Type | Field              | Notes                                                              |
| ------- | ---- | ------------------ | ------------------------------------------------------------------ |
| `+0x00` | u32  | total_point        | Family skill points so far, from `0`                               |
| `+0x04` | i64  | require_experience | Experience to the next point, `10,000` for the first (client 1784) |

### Skill Line (variable: 4 bytes + family skill keys)

| Offset  | Type             | Field             | Notes                                                                                   |
| ------- | ---------------- | ----------------- | --------------------------------------------------------------------------------------- |
| `+0x00` | u32              | skill_count       | `5` on every line (client 1784)                                                         |
| `+0x04` | u32[skill_count] | family_skill_keys | The `familyskill.dbss` keys of one skill, lowest level first: `1`, `5`, `9`, `13`, `17` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes             |
| ------- | ------------------ | ------------ | ----------------- |
| `+0x00` | u32                | string_count | Number of strings |
| `+0x04` | pstr[string_count] | strings      | The description   |

## Field Names

The names come from three sheets of the version 1784 server datasheets:

| Field                           | Sheet and column                                             | Same value (client 1784) |
| ------------------------------- | ------------------------------------------------------------ | ------------------------ |
| max_skill_point                 | `FamilySkillOption`, `MaxSkillPoint`                         | 1 of 1                   |
| description_ref                 | `FamilySkillOption`, `Description`                           | 1 of 1                   |
| level, grade_point              | `FamilySKillLevelGrade_Table`, `Level` and `GradePoint`      | 7 of 7                   |
| total_point, require_experience | `FamilySKillExp_Table`, `TotalPoint` and `RequireExperience` | 201 of 201               |

`RequireExperience` has decimals in the sheet and the file stores the whole
part. The developer comment on `GradePoint` says a character of that level in
the family raises the cap by it.

## Open Questions

### What `unknown_0c` Holds

It is `4` on every client. `FamilySkillOption` has one more column,
`BaseSkillPoint`, but that is `100` in the sheet. `4` is also the number of
skill lines, which is only a guess at the meaning.
