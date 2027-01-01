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

| Layout | File                    | Known            | Unknown    |
| ------ | ----------------------- | ---------------- | ---------- |
| 1      | `familyskillcommon.bss` | 2,871 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `8e7946837caa`  |
| 3561   | No file  | `8e7946837caa`  |
| 3537   | No file  | `8e7946837caa`  |
| 3483   | No file  | `8e7946837caa`  |
| 3482   | No file  | `8e7946837caa`  |
| 3474   | No file  | `8e7946837caa`  |
| 3473   | No file  | `8e7946837caa`  |
| 3464   | No file  | `8e7946837caa`  |
| 3458   | No file  | `8e7946837caa`  |
| 3454   | No file  | `8e7946837caa`  |
| 3444   | No file  | `8e7946837caa`  |
| 3435   | No file  | `8e7946837caa`  |
| 3426   | No file  | `8e7946837caa`  |
| 3418   | No file  | `8e7946837caa`  |
| 3412   | No file  | `8e7946837caa`  |
| 3402   | No file  | `8e7946837caa`  |
| 3396   | No file  | `8e7946837caa`  |
| 3387   | No file  | `8e7946837caa`  |
| 3381   | No file  | `8e7946837caa`  |
| 3373   | No file  | `8e7946837caa`  |
| 3364   | No file  | `8e7946837caa`  |
| 3356   | No file  | `8e7946837caa`  |
| 3349   | No file  | `8e7946837caa`  |
| 3342   | No file  | `8e7946837caa`  |
| 3335   | No file  | `8e7946837caa`  |
| 3326   | No file  | `8e7946837caa`  |
| 3321   | No file  | `8e7946837caa`  |
| 3314   | No file  | `8e7946837caa`  |
| 3303   | No file  | `8e7946837caa`  |
| 3302   | No file  | `8e7946837caa`  |
| 3293   | No file  | `8e7946837caa`  |
| 3283   | No file  | `8e7946837caa`  |
| 3275   | No file  | `8e7946837caa`  |
| 3267   | No file  | `8e7946837caa`  |
| 3258   | No file  | `8e7946837caa`  |
| 3251   | No file  | `8e7946837caa`  |
| 3242   | No file  | `8e7946837caa`  |
| 3235   | No file  | `8e7946837caa`  |
| 3229   | No file  | `8e7946837caa`  |
| 3212   | No file  | `8e7946837caa`  |
| 3203   | No file  | `8e7946837caa`  |
| 3193   | No file  | `8e7946837caa`  |
| 3186   | No file  | `8e7946837caa`  |
| 3177   | No file  | `8e7946837caa`  |
| 3169   | No file  | `8e7946837caa`  |
| 3158   | No file  | `8e7946837caa`  |
| 3151   | No file  | `8e7946837caa`  |
| 3144   | No file  | `8e7946837caa`  |
| 3133   | No file  | `8e7946837caa`  |
| 3125   | No file  | `8e7946837caa`  |
| 3118   | No file  | `8e7946837caa`  |
| 3111   | No file  | `8e7946837caa`  |
| 3103   | No file  | `8e7946837caa`  |
| 3095   | No file  | `8e7946837caa`  |
| 3086   | No file  | `8e7946837caa`  |
| 3072   | No file  | `8e7946837caa`  |
| 3062   | No file  | `8e7946837caa`  |
| 3052   | No file  | `8e7946837caa`  |
| 3045   | No file  | `8e7946837caa`  |
| 3037   | No file  | `8e7946837caa`  |
| 3030   | No file  | `8e7946837caa`  |
| 3021   | No file  | `8e7946837caa`  |
| 3012   | No file  | `8e7946837caa`  |
| 3002   | No file  | `8e7946837caa`  |
| 2995   | No file  | `8e7946837caa`  |
| 2987   | No file  | `8e7946837caa`  |
| 2978   | No file  | `8e7946837caa`  |
| 2970   | No file  | `8e7946837caa`  |
| 2959   | No file  | `8e7946837caa`  |
| 2951   | No file  | `8e7946837caa`  |
| 2942   | No file  | `8e7946837caa`  |
| 2935   | No file  | `8e7946837caa`  |
| 2932   | No file  | `8e7946837caa`  |
| 2923   | No file  | `8e7946837caa`  |
| 2919   | No file  | `8e7946837caa`  |
| 2907   | No file  | `8e7946837caa`  |
| 2900   | No file  | `8e7946837caa`  |
| 2891   | No file  | `8e7946837caa`  |
| 2882   | No file  | `8e7946837caa`  |
| 2872   | No file  | `8e7946837caa`  |
| 2863   | No file  | `8e7946837caa`  |
| 2855   | No file  | `8e7946837caa`  |
| 2849   | No file  | `8e7946837caa`  |
| 2844   | No file  | `8e7946837caa`  |
| 2834   | No file  | `8e7946837caa`  |
| 2825   | No file  | `8e7946837caa`  |
| 2819   | No file  | `8e7946837caa`  |
| 2811   | No file  | `8e7946837caa`  |
| 2803   | No file  | `8e7946837caa`  |
| 2794   | No file  | `8e7946837caa`  |
| 2783   | No file  | `8e7946837caa`  |
| 2774   | No file  | `8e7946837caa`  |
| 2765   | No file  | `8e7946837caa`  |
| 2756   | No file  | `8e7946837caa`  |
| 2750   | No file  | `8e7946837caa`  |
| 2743   | No file  | `8e7946837caa`  |
| 2736   | No file  | `8e7946837caa`  |
| 2726   | No file  | `8e7946837caa`  |
| 2717   | No file  | `8e7946837caa`  |
| 2709   | No file  | `8e7946837caa`  |
| 2703   | No file  | `8e7946837caa`  |
| 2695   | No file  | `8e7946837caa`  |
| 2684   | No file  | `8e7946837caa`  |
| 2672   | No file  | `8e7946837caa`  |
| 2665   | No file  | `8e7946837caa`  |
| 2657   | No file  | `8e7946837caa`  |
| 2649   | No file  | `8e7946837caa`  |
| 2644   | No file  | `8e7946837caa`  |
| 2637   | No file  | `8e7946837caa`  |
| 2629   | No file  | `8e7946837caa`  |
| 2619   | No file  | `8e7946837caa`  |
| 2612   | No file  | `8e7946837caa`  |
| 2606   | No file  | `8e7946837caa`  |
| 2602   | No file  | `8e7946837caa`  |
| 2601   | No file  | `8e7946837caa`  |
| 2592   | No file  | `8e7946837caa`  |
| 2583   | No file  | `8e7946837caa`  |
| 2575   | Layout 1 | `8e7946837caa`  |
| 2567   | Layout 1 | `8e7946837caa`  |
| 2560   | Layout 1 | `8e7946837caa`  |
| 2553   | Layout 1 | `8e7946837caa`  |
| 2545   | Layout 1 | `8e7946837caa`  |
| 2538   | Layout 1 | `8e7946837caa`  |
| 2529   | Layout 1 | `8e7946837caa`  |
| 2519   | Layout 1 | `8e7946837caa`  |
| 2513   | Layout 1 | `8e7946837caa`  |
| 2510   | Layout 1 | `8e7946837caa`  |
| 2507   | Layout 1 | `8e7946837caa`  |
| 2503   | Layout 1 | `8e7946837caa`  |
| 2498   | Layout 1 | `8e7946837caa`  |
| 2492   | Layout 1 | `8e7946837caa`  |
| 2487   | Layout 1 | `8e7946837caa`  |
| 2480   | Layout 1 | `8e7946837caa`  |
| 2474   | Layout 1 | `8e7946837caa`  |
| 2468   | Layout 1 | `8e7946837caa`  |
| 2460   | Layout 1 | `8e7946837caa`  |
| 2453   | Layout 1 | `8e7946837caa`  |
| 2444   | Layout 1 | `8e7946837caa`  |
| 2438   | Layout 1 | `8e7946837caa`  |
| 2434   | Layout 1 | `8e7946837caa`  |
| 2429   | Layout 1 | `8e7946837caa`  |
| 2421   | Layout 1 | `8e7946837caa`  |
| 2414   | Layout 1 | `8e7946837caa`  |
| 2407   | Layout 1 | `8e7946837caa`  |
| 2401   | Layout 1 | `8e7946837caa`  |
| 2397   | Layout 1 | `8e7946837caa`  |
| 2393   | Layout 1 | `8e7946837caa`  |
| 2384   | Layout 1 | `8e7946837caa`  |
| 2378   | Layout 1 | `8e7946837caa`  |
| 2372   | Layout 1 | `8e7946837caa`  |
| 2358   | Layout 1 | `8e7946837caa`  |
| 2352   | Layout 1 | `8e7946837caa`  |
| 2347   | Layout 1 | `8e7946837caa`  |
| 2343   | Layout 1 | `8e7946837caa`  |
| 2335   | Layout 1 | `8e7946837caa`  |
| 2327   | Layout 1 | `8e7946837caa`  |
| 2324   | Layout 1 | `8e7946837caa`  |
| 2319   | Layout 1 | `8e7946837caa`  |
| 2313   | Layout 1 | `8e7946837caa`  |
| 2308   | Layout 1 | `8e7946837caa`  |
| 2302   | Layout 1 | `8e7946837caa`  |
| 2295   | Layout 1 | `8e7946837caa`  |
| 2290   | Layout 1 | `8e7946837caa`  |
| 2284   | Layout 1 | `8e7946837caa`  |
| 2276   | Layout 1 | `8e7946837caa`  |
| 2269   | Layout 1 | `8e7946837caa`  |
| 2259   | Layout 1 | `8e7946837caa`  |
| 2250   | Layout 1 | `8e7946837caa`  |
| 2243   | Layout 1 | `8e7946837caa`  |
| 2235   | Layout 1 | `8e7946837caa`  |
| 2229   | Layout 1 | `8e7946837caa`  |
| 2224   | Layout 1 | `8e7946837caa`  |
| 2218   | Layout 1 | `8e7946837caa`  |
| 2215   | Layout 1 | `8e7946837caa`  |
| 2207   | Layout 1 | `8e7946837caa`  |
| 2203   | Layout 1 | `8e7946837caa`  |
| 2196   | Layout 1 | `8e7946837caa`  |
| 2192   | Layout 1 | `8e7946837caa`  |
| 2189   | Layout 1 | `8e7946837caa`  |
| 2183   | Layout 1 | `8e7946837caa`  |
| 2179   | Layout 1 | `8e7946837caa`  |
| 2171   | Layout 1 | `8e7946837caa`  |
| 2163   | Layout 1 | `8e7946837caa`  |
| 2156   | Layout 1 | `8e7946837caa`  |
| 2151   | Layout 1 | `8e7946837caa`  |
| 2147   | Layout 1 | `8e7946837caa`  |
| 2142   | Layout 1 | `8e7946837caa`  |
| 2138   | Layout 1 | `8e7946837caa`  |
| 2134   | Layout 1 | `8e7946837caa`  |
| 2130   | Layout 1 | `8e7946837caa`  |
| 2122   | Layout 1 | `8e7946837caa`  |
| 2107   | Layout 1 | `8e7946837caa`  |
| 2098   | Layout 1 | `8e7946837caa`  |
| 2089   | Layout 1 | `8e7946837caa`  |
| 2081   | Layout 1 | `8e7946837caa`  |
| 2073   | Layout 1 | `8e7946837caa`  |
| 2067   | Layout 1 | `8e7946837caa`  |
| 2063   | Layout 1 | `8e7946837caa`  |
| 2059   | Layout 1 | `8e7946837caa`  |
| 2052   | Layout 1 | `8e7946837caa`  |
| 2044   | Layout 1 | `8e7946837caa`  |
| 2039   | Layout 1 | `8e7946837caa`  |
| 2032   | Layout 1 | `8e7946837caa`  |
| 2025   | Layout 1 | `8e7946837caa`  |
| 2011   | Layout 1 | `8e7946837caa`  |
| 2005   | Layout 1 | `8e7946837caa`  |
| 2000   | Layout 1 | `8e7946837caa`  |
| 1996   | Layout 1 | `8e7946837caa`  |
| 1991   | Layout 1 | `8e7946837caa`  |
| 1985   | Layout 1 | `8e7946837caa`  |
| 1980   | Layout 1 | `8e7946837caa`  |
| 1969   | Layout 1 | `8e7946837caa`  |
| 1964   | Layout 1 | `8e7946837caa`  |
| 1958   | Layout 1 | `8e7946837caa`  |
| 1950   | Layout 1 | `8e7946837caa`  |
| 1945   | Layout 1 | `8e7946837caa`  |
| 1937   | Layout 1 | `8e7946837caa`  |
| 1933   | Layout 1 | `8e7946837caa`  |
| 1927   | Layout 1 | `8e7946837caa`  |
| 1921   | Layout 1 | `8e7946837caa`  |
| 1914   | Layout 1 | `8e7946837caa`  |
| 1908   | Layout 1 | `8e7946837caa`  |
| 1897   | Layout 1 | `8e7946837caa`  |
| 1892   | Layout 1 | `8e7946837caa`  |
| 1886   | Layout 1 | `8e7946837caa`  |
| 1881   | Layout 1 | `8e7946837caa`  |
| 1871   | Layout 1 | `8e7946837caa`  |
| 1866   | Layout 1 | `8e7946837caa`  |
| 1862   | Layout 1 | `8e7946837caa`  |
| 1854   | Layout 1 | `8e7946837caa`  |
| 1846   | Layout 1 | `8e7946837caa`  |
| 1838   | Layout 1 | `8e7946837caa`  |
| 1832   | Layout 1 | `8e7946837caa`  |
| 1826   | Layout 1 | `8e7946837caa`  |
| 1822   | Layout 1 | `8e7946837caa`  |
| 1818   | Layout 1 | `8e7946837caa`  |
| 1804   | Layout 1 | `8e7946837caa`  |
| 1794   | Layout 1 | `8e7946837caa`  |
| 1790   | Layout 1 | `8e7946837caa`  |
| 1784   | Layout 1 | `8e7946837caa`  |
| 1774   | Layout 1 | `8e7946837caa`  |
| 1771   | Layout 1 | `8e7946837caa`  |
| 1762   | Layout 1 | `8e7946837caa`  |
| 1759   | Layout 1 | `8e7946837caa`  |
| 1754   | Layout 1 | `8e7946837caa`  |
| 1749   | Layout 1 | `8e7946837caa`  |
| 1743   | Layout 1 | `8e7946837caa`  |
| 1737   | Layout 1 | `8e7946837caa`  |
| 1731   | Layout 1 | `8e7946837caa`  |
| 1725   | Layout 1 | `8e7946837caa`  |
| 1717   | Layout 1 | `8e7946837caa`  |
| 1710   | Layout 1 | `8e7946837caa`  |
| 1704   | Layout 1 | `8e7946837caa`  |
| 1698   | Layout 1 | `8e7946837caa`  |
| 1690   | Layout 1 | `8e7946837caa`  |
| 1685   | Layout 1 | `8e7946837caa`  |
| 1680   | Layout 1 | `8e7946837caa`  |
| 1674   | Layout 1 | `8e7946837caa`  |
| 1668   | Layout 1 | `8e7946837caa`  |
| 1659   | Layout 1 | `8e7946837caa`  |
| 1649   | Layout 1 | `8e7946837caa`  |
| 1642   | Layout 1 | `8e7946837caa`  |
| 1636   | Layout 1 | `8e7946837caa`  |
| 1628   | Layout 1 | `8e7946837caa`  |
| 1622   | Layout 1 | `8e7946837caa`  |
| 1614   | Layout 1 | `8e7946837caa`  |
| 1608   | Layout 1 | `8e7946837caa`  |
| 1602   | Layout 1 | `8e7946837caa`  |
| 1598   | Layout 1 | `8e7946837caa`  |
| 1594   | Layout 1 | `8e7946837caa`  |
| 1590   | Layout 1 | `8e7946837caa`  |
| 1587   | Layout 1 | `8e7946837caa`  |
| 1584   | Layout 1 | `8e7946837caa`  |
| 1579   | Layout 1 | `8e7946837caa`  |
| 1572   | Layout 1 | `8e7946837caa`  |
| 1565   | Layout 1 | `8e7946837caa`  |
| 1559   | Layout 1 | `8e7946837caa`  |
| 1554   | Layout 1 | `8e7946837caa`  |
| 1547   | Layout 1 | `8e7946837caa`  |
| 1537   | Layout 1 | `8e7946837caa`  |
| 1529   | Layout 1 | `8e7946837caa`  |
| 1524   | Layout 1 | `8e7946837caa`  |
| 1519   | Layout 1 | `8e7946837caa`  |
| 1509   | Layout 1 | `8e7946837caa`  |
| 1506   | Layout 1 | `8e7946837caa`  |
| 1504   | Layout 1 | `8e7946837caa`  |
| 1500   | Layout 1 | `8e7946837caa`  |
| 1493   | Layout 1 | `8e7946837caa`  |
| 1489   | Layout 1 | `8e7946837caa`  |
| 1485   | Layout 1 | `8e7946837caa`  |
| 1481   | Layout 1 | `8e7946837caa`  |
| 1474   | Layout 1 | `8e7946837caa`  |
| 1466   | Layout 1 | `8e7946837caa`  |
| 1462   | Layout 1 | `8e7946837caa`  |
| 1459   | Layout 1 | `8e7946837caa`  |
| 1453   | Layout 1 | `8e7946837caa`  |
| 1450   | Layout 1 | `8e7946837caa`  |
| 1445   | Layout 1 | `8e7946837caa`  |
| 1439   | Layout 1 | `8e7946837caa`  |
| 1433   | Layout 1 | `8e7946837caa`  |
| 1430   | Layout 1 | `8e7946837caa`  |
| 1426   | Layout 1 | `8e7946837caa`  |
| 1421   | Layout 1 | `8e7946837caa`  |
| 1417   | Layout 1 | `8e7946837caa`  |
| 1416   | Layout 1 | `8e7946837caa`  |
| 1409   | Layout 1 | `8e7946837caa`  |
| 1405   | Layout 1 | `8e7946837caa`  |
| 1401   | Layout 1 | `8e7946837caa`  |
| 1396   | Layout 1 | `8e7946837caa`  |
| 1391   | Layout 1 | `8e7946837caa`  |
| 1390   | Layout 1 | `8e7946837caa`  |
| 1386   | Layout 1 | `8e7946837caa`  |
| 1381   | Layout 1 | `8e7946837caa`  |
| 1379   | Layout 1 | `8e7946837caa`  |
| 1372   | Layout 1 | `8e7946837caa`  |
| 1366   | Layout 1 | `8e7946837caa`  |
| 1364   | Layout 1 | `8e7946837caa`  |
| 1363   | Layout 1 | `8e7946837caa`  |
| 1360   | Layout 1 | `8e7946837caa`  |
| 1358   | Layout 1 | `8e7946837caa`  |
| 1355   | Layout 1 | `8e7946837caa`  |
| 1351   | Layout 1 | `8e7946837caa`  |
| 1348   | Layout 1 | `8e7946837caa`  |
| 1346   | Layout 1 | `8e7946837caa`  |
| 1341   | Layout 1 | `8e7946837caa`  |
| 1340   | Layout 1 | `8e7946837caa`  |
| 1338   | Layout 1 | `8e7946837caa`  |
| 1335   | Layout 1 | `8e7946837caa`  |
| 1333   | Layout 1 | `8e7946837caa`  |
| 1329   | Layout 1 | `8e7946837caa`  |
| 1327   | Layout 1 | `8e7946837caa`  |
| 1324   | Layout 1 | `8e7946837caa`  |
| 1321   | Layout 1 | `8e7946837caa`  |
| 1319   | Layout 1 | `8e7946837caa`  |
| 1318   | Layout 1 | `8e7946837caa`  |
| 1316   | Layout 1 | `8e7946837caa`  |
| 1313   | Layout 1 | `8e7946837caa`  |
| 1311   | Layout 1 | `8e7946837caa`  |
| 1309   | Layout 1 | `8e7946837caa`  |
| 1304   | Layout 1 | `8e7946837caa`  |
| 1292   | Layout 1 | `8e7946837caa`  |
| 1286   | Layout 1 | `8e7946837caa`  |
| 1280   | Layout 1 | `8e7946837caa`  |
| 1276   | Layout 1 | `8e7946837caa`  |
| 1267   | Layout 1 | `8e7946837caa`  |
| 1261   | Layout 1 | `8e7946837caa`  |
| 1256   | Layout 1 | `8e7946837caa`  |
| 1250   | Layout 1 | `8e7946837caa`  |
| 1246   | Layout 1 | `8e7946837caa`  |
| 1239   | Layout 1 | `8e7946837caa`  |
| 1230   | Layout 1 | `8e7946837caa`  |
| 1226   | Layout 1 | `8e7946837caa`  |
| 1220   | No file  | `8e7946837caa`  |
| 1217   | No file  | `8e7946837caa`  |
| 1211   | No file  | `8e7946837caa`  |
| 1210   | No file  | `8e7946837caa`  |
| 1208   | No file  | `8e7946837caa`  |
| 1203   | No file  | `8e7946837caa`  |
| 1197   | No file  | `8e7946837caa`  |
| 1194   | No file  | `8e7946837caa`  |
| 1192   | No file  | `8e7946837caa`  |
| 1187   | No file  | `8e7946837caa`  |
| 1183   | No file  | `8e7946837caa`  |
| 1177   | No file  | `8e7946837caa`  |
| 1173   | No file  | `8e7946837caa`  |
| 1167   | No file  | `8e7946837caa`  |
| 1164   | No file  | `8e7946837caa`  |
| 1156   | No file  | `8e7946837caa`  |
| 1149   | No file  | `8e7946837caa`  |
| 1144   | No file  | `8e7946837caa`  |
| 1137   | No file  | `8e7946837caa`  |
| 1132   | No file  | `8e7946837caa`  |
| 1127   | No file  | `8e7946837caa`  |
| 1122   | No file  | `8e7946837caa`  |
| 1118   | No file  | `8e7946837caa`  |
| 1114   | No file  | `8e7946837caa`  |
| 1109   | No file  | `8e7946837caa`  |
| 1102   | No file  | `8e7946837caa`  |
| 1096   | No file  | `8e7946837caa`  |
| 1088   | No file  | `8e7946837caa`  |
| 1081   | No file  | `8e7946837caa`  |
| 1076   | No file  | `8e7946837caa`  |
| 1069   | No file  | `8e7946837caa`  |
| 1064   | No file  | `8e7946837caa`  |
| 1058   | No file  | `8e7946837caa`  |
| 1051   | No file  | `8e7946837caa`  |
| 1044   | No file  | `8e7946837caa`  |
| 1036   | No file  | `8e7946837caa`  |
| 1026   | No file  | `8e7946837caa`  |
| 1016   | No file  | `8e7946837caa`  |
| 1009   | No file  | `8e7946837caa`  |
| 1005   | No file  | `8e7946837caa`  |
| 1000   | No file  | `8e7946837caa`  |
| 998    | No file  | `8e7946837caa`  |
| 990    | No file  | `8e7946837caa`  |
| 979    | No file  | `8e7946837caa`  |
| 972    | No file  | `8e7946837caa`  |
| 963    | No file  | `8e7946837caa`  |
| 955    | No file  | `8e7946837caa`  |
| 946    | No file  | `8e7946837caa`  |
| 938    | No file  | `8e7946837caa`  |
| 927    | No file  | `8e7946837caa`  |
| 911    | No file  | `8e7946837caa`  |
| 904    | No file  | `8e7946837caa`  |
| 899    | No file  | `8e7946837caa`  |
| 894    | No file  | `8e7946837caa`  |
| 885    | No file  | `8e7946837caa`  |
| 879    | No file  | `8e7946837caa`  |
| 872    | No file  | `8e7946837caa`  |
| 864    | No file  | `8e7946837caa`  |
| 855    | No file  | `8e7946837caa`  |
| 853    | No file  | `8e7946837caa`  |
| 845    | No file  | `8e7946837caa`  |
| 837    | No file  | `8e7946837caa`  |
| 829    | No file  | `8e7946837caa`  |
| 822    | No file  | `8e7946837caa`  |
| 814    | No file  | `8e7946837caa`  |
| 805    | No file  | `8e7946837caa`  |
| 794    | No file  | `8e7946837caa`  |
| 787    | No file  | `8e7946837caa`  |
| 780    | No file  | `8e7946837caa`  |
| 771    | No file  | `8e7946837caa`  |
| 760    | No file  | `8e7946837caa`  |
| 748    | No file  | `8e7946837caa`  |
| 741    | No file  | `8e7946837caa`  |
| 736    | No file  | `8e7946837caa`  |
| 731    | No file  | `8e7946837caa`  |
| 723    | No file  | `8e7946837caa`  |
| 711    | No file  | `8e7946837caa`  |
| 707    | No file  | `8e7946837caa`  |
| 697    | No file  | `8e7946837caa`  |
| 689    | No file  | `8e7946837caa`  |
| 683    | No file  | `8e7946837caa`  |
| 678    | No file  | `8e7946837caa`  |
| 670    | No file  | `8e7946837caa`  |
| 661    | No file  | `8e7946837caa`  |
| 656    | No file  | `8e7946837caa`  |
| 652    | No file  | `8e7946837caa`  |
| 643    | No file  | `8e7946837caa`  |
| 637    | No file  | `8e7946837caa`  |
| 630    | No file  | `8e7946837caa`  |
| 627    | No file  | `8e7946837caa`  |
| 621    | No file  | `8e7946837caa`  |
| 617    | No file  | `8e7946837caa`  |
| 615    | No file  | `8e7946837caa`  |
| 606    | No file  | `8e7946837caa`  |
| 599    | No file  | `8e7946837caa`  |
| 592    | No file  | `8e7946837caa`  |
| 586    | No file  | `8e7946837caa`  |
| 577    | No file  | `8e7946837caa`  |
| 569    | No file  | `8e7946837caa`  |
| 561    | No file  | `8e7946837caa`  |
| 554    | No file  | `8e7946837caa`  |
| 542    | No file  | `8e7946837caa`  |
| 532    | No file  | `8e7946837caa`  |
| 531    | No file  | `8e7946837caa`  |
| 526    | No file  | `8e7946837caa`  |
| 521    | No file  | `8e7946837caa`  |
| 517    | No file  | `8e7946837caa`  |
| 510    | No file  | `8e7946837caa`  |
| 508    | No file  | `8e7946837caa`  |
| 504    | No file  | `8e7946837caa`  |
| 497    | No file  | `8e7946837caa`  |
| 491    | No file  | `8e7946837caa`  |
| 485    | No file  | `8e7946837caa`  |
| 478    | No file  | `8e7946837caa`  |
| 472    | No file  | `8e7946837caa`  |
| 466    | No file  | `8e7946837caa`  |
| 457    | No file  | `8e7946837caa`  |
| 452    | No file  | `8e7946837caa`  |
| 449    | No file  | `8e7946837caa`  |
| 435    | No file  | `8e7946837caa`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                            |
| --------------------- | -------- | ----------------------------------------------- |
| `languagedata_en.loc` | Optional | The description and the skill names (type `69`) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type                         | Field              | Notes                                                        |
| ------------------- | ---------------------------- | ------------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]                      | magic              | ASCII `PABR`                                                 |
| `+0x04`             | u32                          | max_skill_point    | `200` (client 1784)                                          |
| `+0x08`             | u32                          | description_ref    | String table index of the Korean text in the skill window, LOC type 69 under `str_id1` `99` |
| `+0x0C`             | u32                          | max_skill_level    | Highest level of a family skill, counted from `0`: `4` (clients 1226 to 2575) |
| `+0x10`             | u32                          | level_count        | `7` on client 1784, `6` on client 1226 and `0` on client 1256 |
| `+0x14`             | Level Grade[level_count]     | level_grades       | See Level Grade                                              |
| `level_grades+0x00` | u32                          | experience_count   | `201`, one for each point total from `0` to `max_skill_point` (client 1784) |
| `level_grades+0x04` | Experience[experience_count] | experiences        | See Experience                                               |
| `experiences+0x00`  | Skill Line[4]                | skill_lines        | See Skill Line                                               |
| `skill_lines+0x00`  | String Table                 | string_table       | See String Table                                             |
| `string_table+0x00` | u32                          | string_table_start | Absolute offset of `string_count`                            |
| `string_table+0x04` | u32                          | zero               | Always `0`                                                   |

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

`max_skill_level` has no column. The name follows the Lua function
`ToClient_GetFamilySkillMaxLevel`, which returns it (game code of client 1784).
