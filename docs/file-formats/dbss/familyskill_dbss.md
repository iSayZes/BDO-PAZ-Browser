# `familyskill.dbss` Format

## Purpose

The family skills of older clients, one row per skill level: name,
description, the bonus, the points it takes and the icon. Client 1784 has four
skills with five levels each: AP, damage reduction, Black Spirit's Rage
recovery and the marketplace fee.
[`familyskillcommon.bss`](../bss/familyskillcommon_bss.md) holds the point cap
and the experience steps. Companion `familyskilloffset.dbss` lists where every
row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records       | Row bytes                  |
| ------ | -------------- | ------------------------ | ----- | ------------- | -------------------------- |
| 2      | 1280 and later | `familyskill.dbss`       | 4,614 | 20 Row        | 213 to 253, 230 on average |
| 2      | 1280 and later | `familyskilloffset.dbss` | 260   | 20 Offset Row | 12                         |
| 1      | 1267 to 1276   | `familyskill.dbss`       | 4,534 | 20 Row        | 209 to 249, 226 on average |
| 1      | 1267 to 1276   | `familyskilloffset.dbss` | 260   | 20 Offset Row | 12                         |

| Layout | File                     | Known            | Unknown     |
| ------ | ------------------------ | ---------------- | ----------- |
| 2      | `familyskill.dbss`       | 4,534 B (98.3%)  | 80 B (1.7%) |
| 2      | `familyskilloffset.dbss` | 260 B (100.0%)   | 0 B (0.0%)  |
| 1      | `familyskill.dbss`       | 4,534 B (100.0%) | 0 B (0.0%)  |
| 1      | `familyskilloffset.dbss` | 260 B (100.0%)   | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `7a86caaef067`  |
| 3537   | No file  | `7a86caaef067`  |
| 3483   | No file  | `7a86caaef067`  |
| 3482   | No file  | `7a86caaef067`  |
| 3474   | No file  | `7a86caaef067`  |
| 3473   | No file  | `7a86caaef067`  |
| 3464   | No file  | `7a86caaef067`  |
| 3458   | No file  | `7a86caaef067`  |
| 3454   | No file  | `7a86caaef067`  |
| 3444   | No file  | `7a86caaef067`  |
| 3435   | No file  | `7a86caaef067`  |
| 3426   | No file  | `7a86caaef067`  |
| 3418   | No file  | `7a86caaef067`  |
| 3412   | No file  | `7a86caaef067`  |
| 3402   | No file  | `7a86caaef067`  |
| 3396   | No file  | `7a86caaef067`  |
| 3387   | No file  | `7a86caaef067`  |
| 3381   | No file  | `7a86caaef067`  |
| 3373   | No file  | `7a86caaef067`  |
| 3364   | No file  | `7a86caaef067`  |
| 3356   | No file  | `7a86caaef067`  |
| 3349   | No file  | `7a86caaef067`  |
| 3342   | No file  | `7a86caaef067`  |
| 3335   | No file  | `7a86caaef067`  |
| 3326   | No file  | `7a86caaef067`  |
| 3321   | No file  | `7a86caaef067`  |
| 3314   | No file  | `7a86caaef067`  |
| 3303   | No file  | `7a86caaef067`  |
| 3302   | No file  | `7a86caaef067`  |
| 3293   | No file  | `7a86caaef067`  |
| 3283   | No file  | `7a86caaef067`  |
| 3275   | No file  | `7a86caaef067`  |
| 3267   | No file  | `7a86caaef067`  |
| 3258   | No file  | `7a86caaef067`  |
| 3251   | No file  | `7a86caaef067`  |
| 3242   | No file  | `7a86caaef067`  |
| 3235   | No file  | `7a86caaef067`  |
| 3229   | No file  | `7a86caaef067`  |
| 3212   | No file  | `7a86caaef067`  |
| 3203   | No file  | `7a86caaef067`  |
| 3193   | No file  | `7a86caaef067`  |
| 3186   | No file  | `7a86caaef067`  |
| 3177   | No file  | `7a86caaef067`  |
| 3169   | No file  | `7a86caaef067`  |
| 3158   | No file  | `7a86caaef067`  |
| 3151   | No file  | `7a86caaef067`  |
| 3144   | No file  | `7a86caaef067`  |
| 3133   | No file  | `7a86caaef067`  |
| 3125   | No file  | `7a86caaef067`  |
| 3118   | No file  | `7a86caaef067`  |
| 3111   | No file  | `7a86caaef067`  |
| 3103   | No file  | `7a86caaef067`  |
| 3095   | No file  | `7a86caaef067`  |
| 3086   | No file  | `7a86caaef067`  |
| 3072   | No file  | `7a86caaef067`  |
| 3062   | No file  | `7a86caaef067`  |
| 3052   | No file  | `7a86caaef067`  |
| 3045   | No file  | `7a86caaef067`  |
| 3037   | No file  | `7a86caaef067`  |
| 3030   | No file  | `7a86caaef067`  |
| 3021   | No file  | `7a86caaef067`  |
| 3012   | No file  | `7a86caaef067`  |
| 3002   | No file  | `7a86caaef067`  |
| 2995   | No file  | `7a86caaef067`  |
| 2987   | No file  | `7a86caaef067`  |
| 2978   | No file  | `7a86caaef067`  |
| 2970   | No file  | `7a86caaef067`  |
| 2959   | No file  | `7a86caaef067`  |
| 2951   | No file  | `7a86caaef067`  |
| 2942   | No file  | `7a86caaef067`  |
| 2935   | No file  | `7a86caaef067`  |
| 2932   | No file  | `7a86caaef067`  |
| 2923   | No file  | `7a86caaef067`  |
| 2919   | No file  | `7a86caaef067`  |
| 2907   | No file  | `7a86caaef067`  |
| 2900   | No file  | `7a86caaef067`  |
| 2891   | No file  | `7a86caaef067`  |
| 2882   | No file  | `7a86caaef067`  |
| 2872   | No file  | `7a86caaef067`  |
| 2863   | No file  | `7a86caaef067`  |
| 2855   | No file  | `7a86caaef067`  |
| 2849   | No file  | `7a86caaef067`  |
| 2844   | No file  | `7a86caaef067`  |
| 2834   | No file  | `7a86caaef067`  |
| 2825   | No file  | `7a86caaef067`  |
| 2819   | No file  | `7a86caaef067`  |
| 2811   | No file  | `7a86caaef067`  |
| 2803   | No file  | `7a86caaef067`  |
| 2794   | No file  | `7a86caaef067`  |
| 2783   | No file  | `7a86caaef067`  |
| 2774   | No file  | `7a86caaef067`  |
| 2765   | No file  | `7a86caaef067`  |
| 2756   | No file  | `7a86caaef067`  |
| 2750   | No file  | `7a86caaef067`  |
| 2743   | No file  | `7a86caaef067`  |
| 2736   | No file  | `7a86caaef067`  |
| 2726   | No file  | `7a86caaef067`  |
| 2717   | No file  | `7a86caaef067`  |
| 2709   | No file  | `7a86caaef067`  |
| 2703   | No file  | `7a86caaef067`  |
| 2695   | No file  | `7a86caaef067`  |
| 2684   | No file  | `7a86caaef067`  |
| 2672   | No file  | `7a86caaef067`  |
| 2665   | No file  | `7a86caaef067`  |
| 2657   | No file  | `7a86caaef067`  |
| 2649   | No file  | `7a86caaef067`  |
| 2644   | No file  | `7a86caaef067`  |
| 2637   | No file  | `7a86caaef067`  |
| 2629   | No file  | `7a86caaef067`  |
| 2619   | No file  | `7a86caaef067`  |
| 2612   | No file  | `7a86caaef067`  |
| 2606   | No file  | `7a86caaef067`  |
| 2602   | No file  | `7a86caaef067`  |
| 2601   | No file  | `7a86caaef067`  |
| 2592   | No file  | `7a86caaef067`  |
| 2583   | No file  | `7a86caaef067`  |
| 2575   | Layout 2 | `7a86caaef067`  |
| 2567   | Layout 2 | `7a86caaef067`  |
| 2560   | Layout 2 | `7a86caaef067`  |
| 2553   | Layout 2 | `7a86caaef067`  |
| 2545   | Layout 2 | `7a86caaef067`  |
| 2538   | Layout 2 | `7a86caaef067`  |
| 2529   | Layout 2 | `7a86caaef067`  |
| 2519   | Layout 2 | `7a86caaef067`  |
| 2513   | Layout 2 | `7a86caaef067`  |
| 2510   | Layout 2 | `7a86caaef067`  |
| 2507   | Layout 2 | `7a86caaef067`  |
| 2503   | Layout 2 | `7a86caaef067`  |
| 2498   | Layout 2 | `7a86caaef067`  |
| 2492   | Layout 2 | `7a86caaef067`  |
| 2487   | Layout 2 | `7a86caaef067`  |
| 2480   | Layout 2 | `7a86caaef067`  |
| 2474   | Layout 2 | `7a86caaef067`  |
| 2468   | Layout 2 | `7a86caaef067`  |
| 2460   | Layout 2 | `7a86caaef067`  |
| 2453   | Layout 2 | `7a86caaef067`  |
| 2444   | Layout 2 | `7a86caaef067`  |
| 2438   | Layout 2 | `7a86caaef067`  |
| 2434   | Layout 2 | `7a86caaef067`  |
| 2429   | Layout 2 | `7a86caaef067`  |
| 2421   | Layout 2 | `7a86caaef067`  |
| 2414   | Layout 2 | `7a86caaef067`  |
| 2407   | Layout 2 | `7a86caaef067`  |
| 2401   | Layout 2 | `7a86caaef067`  |
| 2397   | Layout 2 | `7a86caaef067`  |
| 2393   | Layout 2 | `7a86caaef067`  |
| 2384   | Layout 2 | `7a86caaef067`  |
| 2378   | Layout 2 | `7a86caaef067`  |
| 2372   | Layout 2 | `7a86caaef067`  |
| 2358   | Layout 2 | `7a86caaef067`  |
| 2352   | Layout 2 | `7a86caaef067`  |
| 2347   | Layout 2 | `7a86caaef067`  |
| 2343   | Layout 2 | `7a86caaef067`  |
| 2335   | Layout 2 | `7a86caaef067`  |
| 2327   | Layout 2 | `7a86caaef067`  |
| 2324   | Layout 2 | `7a86caaef067`  |
| 2319   | Layout 2 | `7a86caaef067`  |
| 2313   | Layout 2 | `7a86caaef067`  |
| 2308   | Layout 2 | `7a86caaef067`  |
| 2302   | Layout 2 | `7a86caaef067`  |
| 2295   | Layout 2 | `7a86caaef067`  |
| 2290   | Layout 2 | `7a86caaef067`  |
| 2284   | Layout 2 | `7a86caaef067`  |
| 2276   | Layout 2 | `7a86caaef067`  |
| 2269   | Layout 2 | `7a86caaef067`  |
| 2259   | Layout 2 | `7a86caaef067`  |
| 2250   | Layout 2 | `7a86caaef067`  |
| 2243   | Layout 2 | `7a86caaef067`  |
| 2235   | Layout 2 | `7a86caaef067`  |
| 2229   | Layout 2 | `7a86caaef067`  |
| 2224   | Layout 2 | `7a86caaef067`  |
| 2218   | Layout 2 | `7a86caaef067`  |
| 2215   | Layout 2 | `7a86caaef067`  |
| 2207   | Layout 2 | `7a86caaef067`  |
| 2203   | Layout 2 | `7a86caaef067`  |
| 2196   | Layout 2 | `7a86caaef067`  |
| 2192   | Layout 2 | `7a86caaef067`  |
| 2189   | Layout 2 | `7a86caaef067`  |
| 2183   | Layout 2 | `7a86caaef067`  |
| 2179   | Layout 2 | `7a86caaef067`  |
| 2171   | Layout 2 | `7a86caaef067`  |
| 2163   | Layout 2 | `7a86caaef067`  |
| 2156   | Layout 2 | `7a86caaef067`  |
| 2151   | Layout 2 | `7a86caaef067`  |
| 2147   | Layout 2 | `7a86caaef067`  |
| 2142   | Layout 2 | `7a86caaef067`  |
| 2138   | Layout 2 | `7a86caaef067`  |
| 2134   | Layout 2 | `7a86caaef067`  |
| 2130   | Layout 2 | `7a86caaef067`  |
| 2122   | Layout 2 | `7a86caaef067`  |
| 2107   | Layout 2 | `7a86caaef067`  |
| 2098   | Layout 2 | `7a86caaef067`  |
| 2089   | Layout 2 | `7a86caaef067`  |
| 2081   | Layout 2 | `7a86caaef067`  |
| 2073   | Layout 2 | `7a86caaef067`  |
| 2067   | Layout 2 | `7a86caaef067`  |
| 2063   | Layout 2 | `7a86caaef067`  |
| 2059   | Layout 2 | `7a86caaef067`  |
| 2052   | Layout 2 | `7a86caaef067`  |
| 2044   | Layout 2 | `7a86caaef067`  |
| 2039   | Layout 2 | `7a86caaef067`  |
| 2032   | Layout 2 | `7a86caaef067`  |
| 2025   | Layout 2 | `7a86caaef067`  |
| 2011   | Layout 2 | `7a86caaef067`  |
| 2005   | Layout 2 | `7a86caaef067`  |
| 2000   | Layout 2 | `7a86caaef067`  |
| 1996   | Layout 2 | `7a86caaef067`  |
| 1991   | Layout 2 | `7a86caaef067`  |
| 1985   | Layout 2 | `7a86caaef067`  |
| 1980   | Layout 2 | `7a86caaef067`  |
| 1969   | Layout 2 | `7a86caaef067`  |
| 1964   | Layout 2 | `7a86caaef067`  |
| 1958   | Layout 2 | `7a86caaef067`  |
| 1950   | Layout 2 | `7a86caaef067`  |
| 1945   | Layout 2 | `7a86caaef067`  |
| 1937   | Layout 2 | `7a86caaef067`  |
| 1933   | Layout 2 | `7a86caaef067`  |
| 1927   | Layout 2 | `7a86caaef067`  |
| 1921   | Layout 2 | `7a86caaef067`  |
| 1914   | Layout 2 | `7a86caaef067`  |
| 1908   | Layout 2 | `7a86caaef067`  |
| 1897   | Layout 2 | `7a86caaef067`  |
| 1892   | Layout 2 | `7a86caaef067`  |
| 1886   | Layout 2 | `7a86caaef067`  |
| 1881   | Layout 2 | `7a86caaef067`  |
| 1871   | Layout 2 | `7a86caaef067`  |
| 1866   | Layout 2 | `7a86caaef067`  |
| 1862   | Layout 2 | `7a86caaef067`  |
| 1854   | Layout 2 | `7a86caaef067`  |
| 1846   | Layout 2 | `7a86caaef067`  |
| 1838   | Layout 2 | `7a86caaef067`  |
| 1832   | Layout 2 | `7a86caaef067`  |
| 1826   | Layout 2 | `7a86caaef067`  |
| 1822   | Layout 2 | `7a86caaef067`  |
| 1818   | Layout 2 | `7a86caaef067`  |
| 1804   | Layout 2 | `7a86caaef067`  |
| 1794   | Layout 2 | `7a86caaef067`  |
| 1790   | Layout 2 | `7a86caaef067`  |
| 1784   | Layout 2 | `7a86caaef067`  |
| 1774   | Layout 2 | `7a86caaef067`  |
| 1771   | Layout 2 | `7a86caaef067`  |
| 1762   | Layout 2 | `7a86caaef067`  |
| 1759   | Layout 2 | `7a86caaef067`  |
| 1754   | Layout 2 | `7a86caaef067`  |
| 1749   | Layout 2 | `7a86caaef067`  |
| 1743   | Layout 2 | `7a86caaef067`  |
| 1737   | Layout 2 | `7a86caaef067`  |
| 1731   | Layout 2 | `7a86caaef067`  |
| 1725   | Layout 2 | `7a86caaef067`  |
| 1717   | Layout 2 | `7a86caaef067`  |
| 1710   | Layout 2 | `7a86caaef067`  |
| 1704   | Layout 2 | `7a86caaef067`  |
| 1698   | Layout 2 | `7a86caaef067`  |
| 1690   | Layout 2 | `7a86caaef067`  |
| 1685   | Layout 2 | `7a86caaef067`  |
| 1680   | Layout 2 | `7a86caaef067`  |
| 1674   | Layout 2 | `7a86caaef067`  |
| 1668   | Layout 2 | `7a86caaef067`  |
| 1659   | Layout 2 | `7a86caaef067`  |
| 1649   | Layout 2 | `7a86caaef067`  |
| 1642   | Layout 2 | `7a86caaef067`  |
| 1636   | Layout 2 | `7a86caaef067`  |
| 1628   | Layout 2 | `7a86caaef067`  |
| 1622   | Layout 2 | `7a86caaef067`  |
| 1614   | Layout 2 | `7a86caaef067`  |
| 1608   | Layout 2 | `7a86caaef067`  |
| 1602   | Layout 2 | `7a86caaef067`  |
| 1598   | Layout 2 | `7a86caaef067`  |
| 1594   | Layout 2 | `7a86caaef067`  |
| 1590   | Layout 2 | `7a86caaef067`  |
| 1587   | Layout 2 | `7a86caaef067`  |
| 1584   | Layout 2 | `7a86caaef067`  |
| 1579   | Layout 2 | `7a86caaef067`  |
| 1572   | Layout 2 | `7a86caaef067`  |
| 1565   | Layout 2 | `7a86caaef067`  |
| 1559   | Layout 2 | `7a86caaef067`  |
| 1554   | Layout 2 | `7a86caaef067`  |
| 1547   | Layout 2 | `7a86caaef067`  |
| 1537   | Layout 2 | `7a86caaef067`  |
| 1529   | Layout 2 | `7a86caaef067`  |
| 1524   | Layout 2 | `7a86caaef067`  |
| 1519   | Layout 2 | `7a86caaef067`  |
| 1509   | Layout 2 | `7a86caaef067`  |
| 1506   | Layout 2 | `7a86caaef067`  |
| 1504   | Layout 2 | `7a86caaef067`  |
| 1500   | Layout 2 | `7a86caaef067`  |
| 1493   | Layout 2 | `7a86caaef067`  |
| 1489   | Layout 2 | `7a86caaef067`  |
| 1485   | Layout 2 | `7a86caaef067`  |
| 1481   | Layout 2 | `7a86caaef067`  |
| 1474   | Layout 2 | `7a86caaef067`  |
| 1466   | Layout 2 | `7a86caaef067`  |
| 1462   | Layout 2 | `7a86caaef067`  |
| 1459   | Layout 2 | `7a86caaef067`  |
| 1453   | Layout 2 | `7a86caaef067`  |
| 1450   | Layout 2 | `7a86caaef067`  |
| 1445   | Layout 2 | `7a86caaef067`  |
| 1439   | Layout 2 | `7a86caaef067`  |
| 1433   | Layout 2 | `7a86caaef067`  |
| 1430   | Layout 2 | `7a86caaef067`  |
| 1426   | Layout 2 | `7a86caaef067`  |
| 1421   | Layout 2 | `7a86caaef067`  |
| 1417   | Layout 2 | `7a86caaef067`  |
| 1416   | Layout 2 | `7a86caaef067`  |
| 1409   | Layout 2 | `7a86caaef067`  |
| 1405   | Layout 2 | `7a86caaef067`  |
| 1401   | Layout 2 | `7a86caaef067`  |
| 1396   | Layout 2 | `7a86caaef067`  |
| 1391   | Layout 2 | `7a86caaef067`  |
| 1390   | Layout 2 | `7a86caaef067`  |
| 1386   | Layout 2 | `7a86caaef067`  |
| 1381   | Layout 2 | `7a86caaef067`  |
| 1379   | Layout 2 | `7a86caaef067`  |
| 1372   | Layout 2 | `7a86caaef067`  |
| 1366   | Layout 2 | `7a86caaef067`  |
| 1364   | Layout 2 | `7a86caaef067`  |
| 1363   | Layout 2 | `7a86caaef067`  |
| 1360   | Layout 2 | `7a86caaef067`  |
| 1358   | Layout 2 | `7a86caaef067`  |
| 1355   | Layout 2 | `7a86caaef067`  |
| 1351   | Layout 2 | `7a86caaef067`  |
| 1348   | Layout 2 | `7a86caaef067`  |
| 1346   | Layout 2 | `7a86caaef067`  |
| 1341   | Layout 2 | `7a86caaef067`  |
| 1340   | Layout 2 | `7a86caaef067`  |
| 1338   | Layout 2 | `7a86caaef067`  |
| 1335   | Layout 2 | `7a86caaef067`  |
| 1333   | Layout 2 | `7a86caaef067`  |
| 1329   | Layout 2 | `7a86caaef067`  |
| 1327   | Layout 2 | `7a86caaef067`  |
| 1324   | Layout 2 | `7a86caaef067`  |
| 1321   | Layout 2 | `7a86caaef067`  |
| 1319   | Layout 2 | `7a86caaef067`  |
| 1318   | Layout 2 | `7a86caaef067`  |
| 1316   | Layout 2 | `7a86caaef067`  |
| 1313   | Layout 2 | `7a86caaef067`  |
| 1311   | Layout 2 | `7a86caaef067`  |
| 1309   | Layout 2 | `7a86caaef067`  |
| 1304   | Layout 2 | `7a86caaef067`  |
| 1292   | Layout 2 | `7a86caaef067`  |
| 1286   | Layout 2 | `7a86caaef067`  |
| 1280   | Layout 2 | `7a86caaef067`  |
| 1276   | Layout 1 | `7a86caaef067`  |
| 1267   | Layout 1 | `7a86caaef067`  |
| 1261   | No file  | `7a86caaef067`  |
| 1256   | No file  | `7a86caaef067`  |
| 1250   | No file  | `7a86caaef067`  |
| 1246   | No file  | `7a86caaef067`  |
| 1239   | No file  | `7a86caaef067`  |
| 1230   | No file  | `7a86caaef067`  |
| 1226   | No file  | `7a86caaef067`  |
| 1220   | No file  | `7a86caaef067`  |
| 1217   | No file  | `7a86caaef067`  |
| 1211   | No file  | `7a86caaef067`  |
| 1210   | No file  | `7a86caaef067`  |
| 1208   | No file  | `7a86caaef067`  |
| 1203   | No file  | `7a86caaef067`  |
| 1197   | No file  | `7a86caaef067`  |
| 1194   | No file  | `7a86caaef067`  |
| 1192   | No file  | `7a86caaef067`  |
| 1187   | No file  | `7a86caaef067`  |
| 1183   | No file  | `7a86caaef067`  |
| 1177   | No file  | `7a86caaef067`  |
| 1173   | No file  | `7a86caaef067`  |
| 1167   | No file  | `7a86caaef067`  |
| 1164   | No file  | `7a86caaef067`  |
| 1156   | No file  | `7a86caaef067`  |
| 1149   | No file  | `7a86caaef067`  |
| 1144   | No file  | `7a86caaef067`  |
| 1137   | No file  | `7a86caaef067`  |
| 1132   | No file  | `7a86caaef067`  |
| 1127   | No file  | `7a86caaef067`  |
| 1122   | No file  | `7a86caaef067`  |
| 1118   | No file  | `7a86caaef067`  |
| 1114   | No file  | `7a86caaef067`  |
| 1109   | No file  | `7a86caaef067`  |
| 1102   | No file  | `7a86caaef067`  |
| 1096   | No file  | `7a86caaef067`  |
| 1088   | No file  | `7a86caaef067`  |
| 1081   | No file  | `7a86caaef067`  |
| 1076   | No file  | `7a86caaef067`  |
| 1069   | No file  | `7a86caaef067`  |
| 1064   | No file  | `7a86caaef067`  |
| 1058   | No file  | `7a86caaef067`  |
| 1051   | No file  | `7a86caaef067`  |
| 1044   | No file  | `7a86caaef067`  |
| 1036   | No file  | `7a86caaef067`  |
| 1026   | No file  | `7a86caaef067`  |
| 1016   | No file  | `7a86caaef067`  |
| 1009   | No file  | `7a86caaef067`  |
| 1005   | No file  | `7a86caaef067`  |
| 1000   | No file  | `7a86caaef067`  |
| 998    | No file  | `7a86caaef067`  |
| 990    | No file  | `7a86caaef067`  |
| 979    | No file  | `7a86caaef067`  |
| 972    | No file  | `7a86caaef067`  |
| 963    | No file  | `7a86caaef067`  |
| 955    | No file  | `7a86caaef067`  |
| 946    | No file  | `7a86caaef067`  |
| 938    | No file  | `7a86caaef067`  |
| 927    | No file  | `7a86caaef067`  |
| 911    | No file  | `7a86caaef067`  |
| 904    | No file  | `7a86caaef067`  |
| 899    | No file  | `7a86caaef067`  |
| 894    | No file  | `7a86caaef067`  |
| 885    | No file  | `7a86caaef067`  |
| 879    | No file  | `7a86caaef067`  |
| 872    | No file  | `7a86caaef067`  |
| 864    | No file  | `7a86caaef067`  |
| 855    | No file  | `7a86caaef067`  |
| 853    | No file  | `7a86caaef067`  |
| 845    | No file  | `7a86caaef067`  |
| 837    | No file  | `7a86caaef067`  |
| 829    | No file  | `7a86caaef067`  |
| 822    | No file  | `7a86caaef067`  |
| 814    | No file  | `7a86caaef067`  |
| 805    | No file  | `7a86caaef067`  |
| 794    | No file  | `7a86caaef067`  |
| 787    | No file  | `7a86caaef067`  |
| 780    | No file  | `7a86caaef067`  |
| 771    | No file  | `7a86caaef067`  |
| 760    | No file  | `7a86caaef067`  |
| 748    | No file  | `7a86caaef067`  |
| 741    | No file  | `7a86caaef067`  |
| 736    | No file  | `7a86caaef067`  |
| 731    | No file  | `7a86caaef067`  |
| 723    | No file  | `7a86caaef067`  |
| 711    | No file  | `7a86caaef067`  |
| 707    | No file  | `7a86caaef067`  |
| 697    | No file  | `7a86caaef067`  |
| 689    | No file  | `7a86caaef067`  |
| 683    | No file  | `7a86caaef067`  |
| 678    | No file  | `7a86caaef067`  |
| 670    | No file  | `7a86caaef067`  |
| 661    | No file  | `7a86caaef067`  |
| 656    | No file  | `7a86caaef067`  |
| 652    | No file  | `7a86caaef067`  |
| 643    | No file  | `7a86caaef067`  |
| 637    | No file  | `7a86caaef067`  |
| 630    | No file  | `7a86caaef067`  |
| 627    | No file  | `7a86caaef067`  |
| 621    | No file  | `7a86caaef067`  |
| 617    | No file  | `7a86caaef067`  |
| 615    | No file  | `7a86caaef067`  |
| 606    | No file  | `7a86caaef067`  |
| 599    | No file  | `7a86caaef067`  |
| 592    | No file  | `7a86caaef067`  |
| 586    | No file  | `7a86caaef067`  |
| 577    | No file  | `7a86caaef067`  |
| 569    | No file  | `7a86caaef067`  |
| 561    | No file  | `7a86caaef067`  |
| 554    | No file  | `7a86caaef067`  |
| 542    | No file  | `7a86caaef067`  |
| 532    | No file  | `7a86caaef067`  |
| 531    | No file  | `7a86caaef067`  |
| 526    | No file  | `7a86caaef067`  |
| 521    | No file  | `7a86caaef067`  |
| 517    | No file  | `7a86caaef067`  |
| 510    | No file  | `7a86caaef067`  |
| 508    | No file  | `7a86caaef067`  |
| 504    | No file  | `7a86caaef067`  |
| 497    | No file  | `7a86caaef067`  |
| 491    | No file  | `7a86caaef067`  |
| 485    | No file  | `7a86caaef067`  |
| 478    | No file  | `7a86caaef067`  |
| 472    | No file  | `7a86caaef067`  |
| 466    | No file  | `7a86caaef067`  |
| 457    | No file  | `7a86caaef067`  |
| 452    | No file  | `7a86caaef067`  |
| 449    | No file  | `7a86caaef067`  |
| 435    | No file  | `7a86caaef067`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                                                                     |
| ------------------------ | -------- | ---------------------------------------------------------------------------------------- |
| `familyskilloffset.dbss` | Optional | `family_skill_key -> (data_offset, data_size)` of every row. The parser works without it |
| `languagedata_en.loc`    | Optional | Names and descriptions (type `69`)                                                       |

All multi-byte values are little-endian.

## Layout 2

### File Layout

No `PABR` magic and no string table. The file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 89 bytes + texts)

| Offset                      | Type   | Field                           | Notes                                                                               |
| --------------------------- | ------ | ------------------------------- | ----------------------------------------------------------------------------------- |
| `+0x00`                     | u32    | family_skill_key                | `1` to `20` on client 1784, the `str_id1` of LOC type 69                            |
| `+0x04`                     | u32    | level                           | Counts from `0`                                                                     |
| `+0x08`                     | str16  | name_kr                         | Korean name, LOC type 69 with `str_id4` `0`                                         |
| `name_kr+0x00`              | str16  | description_kr                  | Korean description, LOC type 69 with `str_id4` `1`                                  |
| `description_kr+0x00`       | u8     | module_no                       | What the skill raises, see Modules                                                  |
| `description_kr+0x01`       | u32    | module_param                    | By how much, in the unit of the module                                              |
| `description_kr+0x05`       | u32    | need_point                      | Points needed to learn the skill                                                    |
| `description_kr+0x09`       | u32    | limit_grade                     | Points needed to activate the skill, equals `need_point` on every row (client 1784) |
| `description_kr+0x0D`       | str8   | icon_path                       | `renewal/PcRemaster/Remaster_Edana_01.dds` on every row (client 1784)               |
| `icon_path+0x00`            | str8   | icon_background_path            | `renewal/PcRemaster/Remaster_Edana_00.dds` on every row (client 1784)               |
| `icon_background_path+0x00` | u32[4] | background_uv                   | Left, top, right and bottom pixel of the skill's icon in `icon_path`                |
| `icon_background_path+0x10` | u32[4] | default_background_uv           | A second area in the same form, `247, 1, 328, 81` on every row (client 1784)        |
| `icon_background_path+0x20` | u32    | unknown_icon_background_path_20 | `0` on every row (client 1784)                                                      |

### `familyskilloffset.dbss`

`PABR` index with 12-byte rows.

| Offset              | Type              | Field              | Notes                                               |
| ------------------- | ----------------- | ------------------ | --------------------------------------------------- |
| `+0x00`             | char[4]           | magic              | ASCII `PABR`                                        |
| `+0x04`             | u32               | count              | Equals the `familyskill.dbss` count                 |
| `+0x08`             | Offset Row[count] | rows               | See Offset Row                                      |
| `rows+0x00`         | String Table      | string_table       | The PABR string table, present but empty            |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`, `8 + 12 x count` |
| `string_table+0x04` | u32               | zero               | Always `0`                                          |

### Offset Row (12 bytes)

| Offset  | Type | Field            | Notes                                                                       |
| ------- | ---- | ---------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | family_skill_key | Key of the row it points at                                                 |
| `+0x04` | u32  | data_offset      | Absolute offset of the row in `familyskill.dbss`, at its `family_skill_key` |
| `+0x08` | u32  | data_size        | The whole row                                                               |

Read by `parse_pabr_u32_offset_rows()` in `_common/pabr_offset.py`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

The row ends with `default_background_uv`. Only the Row differs from Layout 2.

### Row (variable: 85 bytes + texts)

| Offset                      | Type   | Field                 | Notes |
| --------------------------- | ------ | --------------------- | ----- |
| `+0x00`                     | u32    | family_skill_key      |       |
| `+0x04`                     | u32    | level                 |       |
| `+0x08`                     | str16  | name_kr               |       |
| `name_kr+0x00`              | str16  | description_kr        |       |
| `description_kr+0x00`       | u8     | module_no             |       |
| `description_kr+0x01`       | u32    | module_param          |       |
| `description_kr+0x05`       | u32    | need_point            |       |
| `description_kr+0x09`       | u32    | limit_grade           |       |
| `description_kr+0x0D`       | str8   | icon_path             |       |
| `icon_path+0x00`            | str8   | icon_background_path  |       |
| `icon_background_path+0x00` | u32[4] | background_uv         |       |
| `icon_background_path+0x10` | u32[4] | default_background_uv |       |

## Modules

The meanings are the developer comments on the `ModuleNo` and `ModuleParam`
columns of the source sheet, and the LOC texts of client 1784 say the same
(`AP increases by 1`, `Increases Market Silver Collection by 0.5%`).

| `module_no` | Raises                       | Unit of `module_param` |
| ----------- | ---------------------------- | ---------------------- |
| `0`         | AP                           | `1` = +1               |
| `1`         | Damage reduction             | `1` = +1               |
| `2`         | Black Spirit's Rage recovery | `1` = 0.01%            |
| `3`         | Marketplace fee cut          | `10,000` = 1%          |

## Field Names

The names are the columns of the `FamilySkill_Table` sheet of the version 1784
server datasheets (`Index`, `Level`, `Name`, `Desc`, `ModuleNo`,
`ModuleParam`, `NeedPoint`, `LimitGrade`, `IconImageFile`,
`IconBackgroundImageFile`, `BackgoundUV`, `DefaultBackgoundUV`). All 20 rows
of client 1784 equal the sheet in every column. The developer comments explain
`NeedPoint` and `LimitGrade`.

## Open Questions

### What the Last u32 Holds

`unknown_icon_background_path_20` came with Layout 2 and is `0` on every row
of client 1784. The sheet has no column left for it.
