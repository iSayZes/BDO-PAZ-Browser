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

| Layout | File                     | Known            | Unknown    |
| ------ | ------------------------ | ---------------- | ---------- |
| 2      | `familyskill.dbss`       | 4,614 B (100.0%) | 0 B (0.0%) |
| 2      | `familyskilloffset.dbss` | 260 B (100.0%)   | 0 B (0.0%) |
| 1      | `familyskill.dbss`       | 4,534 B (100.0%) | 0 B (0.0%) |
| 1      | `familyskilloffset.dbss` | 260 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `2b72b51be77b`  |
| 3561   | No file  | `2b72b51be77b`  |
| 3537   | No file  | `2b72b51be77b`  |
| 3483   | No file  | `2b72b51be77b`  |
| 3482   | No file  | `2b72b51be77b`  |
| 3474   | No file  | `2b72b51be77b`  |
| 3473   | No file  | `2b72b51be77b`  |
| 3464   | No file  | `2b72b51be77b`  |
| 3458   | No file  | `2b72b51be77b`  |
| 3454   | No file  | `2b72b51be77b`  |
| 3444   | No file  | `2b72b51be77b`  |
| 3435   | No file  | `2b72b51be77b`  |
| 3426   | No file  | `2b72b51be77b`  |
| 3418   | No file  | `2b72b51be77b`  |
| 3412   | No file  | `2b72b51be77b`  |
| 3402   | No file  | `2b72b51be77b`  |
| 3396   | No file  | `2b72b51be77b`  |
| 3387   | No file  | `2b72b51be77b`  |
| 3381   | No file  | `2b72b51be77b`  |
| 3373   | No file  | `2b72b51be77b`  |
| 3364   | No file  | `2b72b51be77b`  |
| 3356   | No file  | `2b72b51be77b`  |
| 3349   | No file  | `2b72b51be77b`  |
| 3342   | No file  | `2b72b51be77b`  |
| 3335   | No file  | `2b72b51be77b`  |
| 3326   | No file  | `2b72b51be77b`  |
| 3321   | No file  | `2b72b51be77b`  |
| 3314   | No file  | `2b72b51be77b`  |
| 3303   | No file  | `2b72b51be77b`  |
| 3302   | No file  | `2b72b51be77b`  |
| 3293   | No file  | `2b72b51be77b`  |
| 3283   | No file  | `2b72b51be77b`  |
| 3275   | No file  | `2b72b51be77b`  |
| 3267   | No file  | `2b72b51be77b`  |
| 3258   | No file  | `2b72b51be77b`  |
| 3251   | No file  | `2b72b51be77b`  |
| 3242   | No file  | `2b72b51be77b`  |
| 3235   | No file  | `2b72b51be77b`  |
| 3229   | No file  | `2b72b51be77b`  |
| 3212   | No file  | `2b72b51be77b`  |
| 3203   | No file  | `2b72b51be77b`  |
| 3193   | No file  | `2b72b51be77b`  |
| 3186   | No file  | `2b72b51be77b`  |
| 3177   | No file  | `2b72b51be77b`  |
| 3169   | No file  | `2b72b51be77b`  |
| 3158   | No file  | `2b72b51be77b`  |
| 3151   | No file  | `2b72b51be77b`  |
| 3144   | No file  | `2b72b51be77b`  |
| 3133   | No file  | `2b72b51be77b`  |
| 3125   | No file  | `2b72b51be77b`  |
| 3118   | No file  | `2b72b51be77b`  |
| 3111   | No file  | `2b72b51be77b`  |
| 3103   | No file  | `2b72b51be77b`  |
| 3095   | No file  | `2b72b51be77b`  |
| 3086   | No file  | `2b72b51be77b`  |
| 3072   | No file  | `2b72b51be77b`  |
| 3062   | No file  | `2b72b51be77b`  |
| 3052   | No file  | `2b72b51be77b`  |
| 3045   | No file  | `2b72b51be77b`  |
| 3037   | No file  | `2b72b51be77b`  |
| 3030   | No file  | `2b72b51be77b`  |
| 3021   | No file  | `2b72b51be77b`  |
| 3012   | No file  | `2b72b51be77b`  |
| 3002   | No file  | `2b72b51be77b`  |
| 2995   | No file  | `2b72b51be77b`  |
| 2987   | No file  | `2b72b51be77b`  |
| 2978   | No file  | `2b72b51be77b`  |
| 2970   | No file  | `2b72b51be77b`  |
| 2959   | No file  | `2b72b51be77b`  |
| 2951   | No file  | `2b72b51be77b`  |
| 2942   | No file  | `2b72b51be77b`  |
| 2935   | No file  | `2b72b51be77b`  |
| 2932   | No file  | `2b72b51be77b`  |
| 2923   | No file  | `2b72b51be77b`  |
| 2919   | No file  | `2b72b51be77b`  |
| 2907   | No file  | `2b72b51be77b`  |
| 2900   | No file  | `2b72b51be77b`  |
| 2891   | No file  | `2b72b51be77b`  |
| 2882   | No file  | `2b72b51be77b`  |
| 2872   | No file  | `2b72b51be77b`  |
| 2863   | No file  | `2b72b51be77b`  |
| 2855   | No file  | `2b72b51be77b`  |
| 2849   | No file  | `2b72b51be77b`  |
| 2844   | No file  | `2b72b51be77b`  |
| 2834   | No file  | `2b72b51be77b`  |
| 2825   | No file  | `2b72b51be77b`  |
| 2819   | No file  | `2b72b51be77b`  |
| 2811   | No file  | `2b72b51be77b`  |
| 2803   | No file  | `2b72b51be77b`  |
| 2794   | No file  | `2b72b51be77b`  |
| 2783   | No file  | `2b72b51be77b`  |
| 2774   | No file  | `2b72b51be77b`  |
| 2765   | No file  | `2b72b51be77b`  |
| 2756   | No file  | `2b72b51be77b`  |
| 2750   | No file  | `2b72b51be77b`  |
| 2743   | No file  | `2b72b51be77b`  |
| 2736   | No file  | `2b72b51be77b`  |
| 2726   | No file  | `2b72b51be77b`  |
| 2717   | No file  | `2b72b51be77b`  |
| 2709   | No file  | `2b72b51be77b`  |
| 2703   | No file  | `2b72b51be77b`  |
| 2695   | No file  | `2b72b51be77b`  |
| 2684   | No file  | `2b72b51be77b`  |
| 2672   | No file  | `2b72b51be77b`  |
| 2665   | No file  | `2b72b51be77b`  |
| 2657   | No file  | `2b72b51be77b`  |
| 2649   | No file  | `2b72b51be77b`  |
| 2644   | No file  | `2b72b51be77b`  |
| 2637   | No file  | `2b72b51be77b`  |
| 2629   | No file  | `2b72b51be77b`  |
| 2619   | No file  | `2b72b51be77b`  |
| 2612   | No file  | `2b72b51be77b`  |
| 2606   | No file  | `2b72b51be77b`  |
| 2602   | No file  | `2b72b51be77b`  |
| 2601   | No file  | `2b72b51be77b`  |
| 2592   | No file  | `2b72b51be77b`  |
| 2583   | No file  | `2b72b51be77b`  |
| 2575   | Layout 2 | `2b72b51be77b`  |
| 2567   | Layout 2 | `2b72b51be77b`  |
| 2560   | Layout 2 | `2b72b51be77b`  |
| 2553   | Layout 2 | `2b72b51be77b`  |
| 2545   | Layout 2 | `2b72b51be77b`  |
| 2538   | Layout 2 | `2b72b51be77b`  |
| 2529   | Layout 2 | `2b72b51be77b`  |
| 2519   | Layout 2 | `2b72b51be77b`  |
| 2513   | Layout 2 | `2b72b51be77b`  |
| 2510   | Layout 2 | `2b72b51be77b`  |
| 2507   | Layout 2 | `2b72b51be77b`  |
| 2503   | Layout 2 | `2b72b51be77b`  |
| 2498   | Layout 2 | `2b72b51be77b`  |
| 2492   | Layout 2 | `2b72b51be77b`  |
| 2487   | Layout 2 | `2b72b51be77b`  |
| 2480   | Layout 2 | `2b72b51be77b`  |
| 2474   | Layout 2 | `2b72b51be77b`  |
| 2468   | Layout 2 | `2b72b51be77b`  |
| 2460   | Layout 2 | `2b72b51be77b`  |
| 2453   | Layout 2 | `2b72b51be77b`  |
| 2444   | Layout 2 | `2b72b51be77b`  |
| 2438   | Layout 2 | `2b72b51be77b`  |
| 2434   | Layout 2 | `2b72b51be77b`  |
| 2429   | Layout 2 | `2b72b51be77b`  |
| 2421   | Layout 2 | `2b72b51be77b`  |
| 2414   | Layout 2 | `2b72b51be77b`  |
| 2407   | Layout 2 | `2b72b51be77b`  |
| 2401   | Layout 2 | `2b72b51be77b`  |
| 2397   | Layout 2 | `2b72b51be77b`  |
| 2393   | Layout 2 | `2b72b51be77b`  |
| 2384   | Layout 2 | `2b72b51be77b`  |
| 2378   | Layout 2 | `2b72b51be77b`  |
| 2372   | Layout 2 | `2b72b51be77b`  |
| 2358   | Layout 2 | `2b72b51be77b`  |
| 2352   | Layout 2 | `2b72b51be77b`  |
| 2347   | Layout 2 | `2b72b51be77b`  |
| 2343   | Layout 2 | `2b72b51be77b`  |
| 2335   | Layout 2 | `2b72b51be77b`  |
| 2327   | Layout 2 | `2b72b51be77b`  |
| 2324   | Layout 2 | `2b72b51be77b`  |
| 2319   | Layout 2 | `2b72b51be77b`  |
| 2313   | Layout 2 | `2b72b51be77b`  |
| 2308   | Layout 2 | `2b72b51be77b`  |
| 2302   | Layout 2 | `2b72b51be77b`  |
| 2295   | Layout 2 | `2b72b51be77b`  |
| 2290   | Layout 2 | `2b72b51be77b`  |
| 2284   | Layout 2 | `2b72b51be77b`  |
| 2276   | Layout 2 | `2b72b51be77b`  |
| 2269   | Layout 2 | `2b72b51be77b`  |
| 2259   | Layout 2 | `2b72b51be77b`  |
| 2250   | Layout 2 | `2b72b51be77b`  |
| 2243   | Layout 2 | `2b72b51be77b`  |
| 2235   | Layout 2 | `2b72b51be77b`  |
| 2229   | Layout 2 | `2b72b51be77b`  |
| 2224   | Layout 2 | `2b72b51be77b`  |
| 2218   | Layout 2 | `2b72b51be77b`  |
| 2215   | Layout 2 | `2b72b51be77b`  |
| 2207   | Layout 2 | `2b72b51be77b`  |
| 2203   | Layout 2 | `2b72b51be77b`  |
| 2196   | Layout 2 | `2b72b51be77b`  |
| 2192   | Layout 2 | `2b72b51be77b`  |
| 2189   | Layout 2 | `2b72b51be77b`  |
| 2183   | Layout 2 | `2b72b51be77b`  |
| 2179   | Layout 2 | `2b72b51be77b`  |
| 2171   | Layout 2 | `2b72b51be77b`  |
| 2163   | Layout 2 | `2b72b51be77b`  |
| 2156   | Layout 2 | `2b72b51be77b`  |
| 2151   | Layout 2 | `2b72b51be77b`  |
| 2147   | Layout 2 | `2b72b51be77b`  |
| 2142   | Layout 2 | `2b72b51be77b`  |
| 2138   | Layout 2 | `2b72b51be77b`  |
| 2134   | Layout 2 | `2b72b51be77b`  |
| 2130   | Layout 2 | `2b72b51be77b`  |
| 2122   | Layout 2 | `2b72b51be77b`  |
| 2107   | Layout 2 | `2b72b51be77b`  |
| 2098   | Layout 2 | `2b72b51be77b`  |
| 2089   | Layout 2 | `2b72b51be77b`  |
| 2081   | Layout 2 | `2b72b51be77b`  |
| 2073   | Layout 2 | `2b72b51be77b`  |
| 2067   | Layout 2 | `2b72b51be77b`  |
| 2063   | Layout 2 | `2b72b51be77b`  |
| 2059   | Layout 2 | `2b72b51be77b`  |
| 2052   | Layout 2 | `2b72b51be77b`  |
| 2044   | Layout 2 | `2b72b51be77b`  |
| 2039   | Layout 2 | `2b72b51be77b`  |
| 2032   | Layout 2 | `2b72b51be77b`  |
| 2025   | Layout 2 | `2b72b51be77b`  |
| 2011   | Layout 2 | `2b72b51be77b`  |
| 2005   | Layout 2 | `2b72b51be77b`  |
| 2000   | Layout 2 | `2b72b51be77b`  |
| 1996   | Layout 2 | `2b72b51be77b`  |
| 1991   | Layout 2 | `2b72b51be77b`  |
| 1985   | Layout 2 | `2b72b51be77b`  |
| 1980   | Layout 2 | `2b72b51be77b`  |
| 1969   | Layout 2 | `2b72b51be77b`  |
| 1964   | Layout 2 | `2b72b51be77b`  |
| 1958   | Layout 2 | `2b72b51be77b`  |
| 1950   | Layout 2 | `2b72b51be77b`  |
| 1945   | Layout 2 | `2b72b51be77b`  |
| 1937   | Layout 2 | `2b72b51be77b`  |
| 1933   | Layout 2 | `2b72b51be77b`  |
| 1927   | Layout 2 | `2b72b51be77b`  |
| 1921   | Layout 2 | `2b72b51be77b`  |
| 1914   | Layout 2 | `2b72b51be77b`  |
| 1908   | Layout 2 | `2b72b51be77b`  |
| 1897   | Layout 2 | `2b72b51be77b`  |
| 1892   | Layout 2 | `2b72b51be77b`  |
| 1886   | Layout 2 | `2b72b51be77b`  |
| 1881   | Layout 2 | `2b72b51be77b`  |
| 1871   | Layout 2 | `2b72b51be77b`  |
| 1866   | Layout 2 | `2b72b51be77b`  |
| 1862   | Layout 2 | `2b72b51be77b`  |
| 1854   | Layout 2 | `2b72b51be77b`  |
| 1846   | Layout 2 | `2b72b51be77b`  |
| 1838   | Layout 2 | `2b72b51be77b`  |
| 1832   | Layout 2 | `2b72b51be77b`  |
| 1826   | Layout 2 | `2b72b51be77b`  |
| 1822   | Layout 2 | `2b72b51be77b`  |
| 1818   | Layout 2 | `2b72b51be77b`  |
| 1804   | Layout 2 | `2b72b51be77b`  |
| 1794   | Layout 2 | `2b72b51be77b`  |
| 1790   | Layout 2 | `2b72b51be77b`  |
| 1784   | Layout 2 | `2b72b51be77b`  |
| 1774   | Layout 2 | `2b72b51be77b`  |
| 1771   | Layout 2 | `2b72b51be77b`  |
| 1762   | Layout 2 | `2b72b51be77b`  |
| 1759   | Layout 2 | `2b72b51be77b`  |
| 1754   | Layout 2 | `2b72b51be77b`  |
| 1749   | Layout 2 | `2b72b51be77b`  |
| 1743   | Layout 2 | `2b72b51be77b`  |
| 1737   | Layout 2 | `2b72b51be77b`  |
| 1731   | Layout 2 | `2b72b51be77b`  |
| 1725   | Layout 2 | `2b72b51be77b`  |
| 1717   | Layout 2 | `2b72b51be77b`  |
| 1710   | Layout 2 | `2b72b51be77b`  |
| 1704   | Layout 2 | `2b72b51be77b`  |
| 1698   | Layout 2 | `2b72b51be77b`  |
| 1690   | Layout 2 | `2b72b51be77b`  |
| 1685   | Layout 2 | `2b72b51be77b`  |
| 1680   | Layout 2 | `2b72b51be77b`  |
| 1674   | Layout 2 | `2b72b51be77b`  |
| 1668   | Layout 2 | `2b72b51be77b`  |
| 1659   | Layout 2 | `2b72b51be77b`  |
| 1649   | Layout 2 | `2b72b51be77b`  |
| 1642   | Layout 2 | `2b72b51be77b`  |
| 1636   | Layout 2 | `2b72b51be77b`  |
| 1628   | Layout 2 | `2b72b51be77b`  |
| 1622   | Layout 2 | `2b72b51be77b`  |
| 1614   | Layout 2 | `2b72b51be77b`  |
| 1608   | Layout 2 | `2b72b51be77b`  |
| 1602   | Layout 2 | `2b72b51be77b`  |
| 1598   | Layout 2 | `2b72b51be77b`  |
| 1594   | Layout 2 | `2b72b51be77b`  |
| 1590   | Layout 2 | `2b72b51be77b`  |
| 1587   | Layout 2 | `2b72b51be77b`  |
| 1584   | Layout 2 | `2b72b51be77b`  |
| 1579   | Layout 2 | `2b72b51be77b`  |
| 1572   | Layout 2 | `2b72b51be77b`  |
| 1565   | Layout 2 | `2b72b51be77b`  |
| 1559   | Layout 2 | `2b72b51be77b`  |
| 1554   | Layout 2 | `2b72b51be77b`  |
| 1547   | Layout 2 | `2b72b51be77b`  |
| 1537   | Layout 2 | `2b72b51be77b`  |
| 1529   | Layout 2 | `2b72b51be77b`  |
| 1524   | Layout 2 | `2b72b51be77b`  |
| 1519   | Layout 2 | `2b72b51be77b`  |
| 1509   | Layout 2 | `2b72b51be77b`  |
| 1506   | Layout 2 | `2b72b51be77b`  |
| 1504   | Layout 2 | `2b72b51be77b`  |
| 1500   | Layout 2 | `2b72b51be77b`  |
| 1493   | Layout 2 | `2b72b51be77b`  |
| 1489   | Layout 2 | `2b72b51be77b`  |
| 1485   | Layout 2 | `2b72b51be77b`  |
| 1481   | Layout 2 | `2b72b51be77b`  |
| 1474   | Layout 2 | `2b72b51be77b`  |
| 1466   | Layout 2 | `2b72b51be77b`  |
| 1462   | Layout 2 | `2b72b51be77b`  |
| 1459   | Layout 2 | `2b72b51be77b`  |
| 1453   | Layout 2 | `2b72b51be77b`  |
| 1450   | Layout 2 | `2b72b51be77b`  |
| 1445   | Layout 2 | `2b72b51be77b`  |
| 1439   | Layout 2 | `2b72b51be77b`  |
| 1433   | Layout 2 | `2b72b51be77b`  |
| 1430   | Layout 2 | `2b72b51be77b`  |
| 1426   | Layout 2 | `2b72b51be77b`  |
| 1421   | Layout 2 | `2b72b51be77b`  |
| 1417   | Layout 2 | `2b72b51be77b`  |
| 1416   | Layout 2 | `2b72b51be77b`  |
| 1409   | Layout 2 | `2b72b51be77b`  |
| 1405   | Layout 2 | `2b72b51be77b`  |
| 1401   | Layout 2 | `2b72b51be77b`  |
| 1396   | Layout 2 | `2b72b51be77b`  |
| 1391   | Layout 2 | `2b72b51be77b`  |
| 1390   | Layout 2 | `2b72b51be77b`  |
| 1386   | Layout 2 | `2b72b51be77b`  |
| 1381   | Layout 2 | `2b72b51be77b`  |
| 1379   | Layout 2 | `2b72b51be77b`  |
| 1372   | Layout 2 | `2b72b51be77b`  |
| 1366   | Layout 2 | `2b72b51be77b`  |
| 1364   | Layout 2 | `2b72b51be77b`  |
| 1363   | Layout 2 | `2b72b51be77b`  |
| 1360   | Layout 2 | `2b72b51be77b`  |
| 1358   | Layout 2 | `2b72b51be77b`  |
| 1355   | Layout 2 | `2b72b51be77b`  |
| 1351   | Layout 2 | `2b72b51be77b`  |
| 1348   | Layout 2 | `2b72b51be77b`  |
| 1346   | Layout 2 | `2b72b51be77b`  |
| 1341   | Layout 2 | `2b72b51be77b`  |
| 1340   | Layout 2 | `2b72b51be77b`  |
| 1338   | Layout 2 | `2b72b51be77b`  |
| 1335   | Layout 2 | `2b72b51be77b`  |
| 1333   | Layout 2 | `2b72b51be77b`  |
| 1329   | Layout 2 | `2b72b51be77b`  |
| 1327   | Layout 2 | `2b72b51be77b`  |
| 1324   | Layout 2 | `2b72b51be77b`  |
| 1321   | Layout 2 | `2b72b51be77b`  |
| 1319   | Layout 2 | `2b72b51be77b`  |
| 1318   | Layout 2 | `2b72b51be77b`  |
| 1316   | Layout 2 | `2b72b51be77b`  |
| 1313   | Layout 2 | `2b72b51be77b`  |
| 1311   | Layout 2 | `2b72b51be77b`  |
| 1309   | Layout 2 | `2b72b51be77b`  |
| 1304   | Layout 2 | `2b72b51be77b`  |
| 1292   | Layout 2 | `2b72b51be77b`  |
| 1286   | Layout 2 | `2b72b51be77b`  |
| 1280   | Layout 2 | `2b72b51be77b`  |
| 1276   | Layout 1 | `2b72b51be77b`  |
| 1267   | Layout 1 | `2b72b51be77b`  |
| 1261   | No file  | `2b72b51be77b`  |
| 1256   | No file  | `2b72b51be77b`  |
| 1250   | No file  | `2b72b51be77b`  |
| 1246   | No file  | `2b72b51be77b`  |
| 1239   | No file  | `2b72b51be77b`  |
| 1230   | No file  | `2b72b51be77b`  |
| 1226   | No file  | `2b72b51be77b`  |
| 1220   | No file  | `2b72b51be77b`  |
| 1217   | No file  | `2b72b51be77b`  |
| 1211   | No file  | `2b72b51be77b`  |
| 1210   | No file  | `2b72b51be77b`  |
| 1208   | No file  | `2b72b51be77b`  |
| 1203   | No file  | `2b72b51be77b`  |
| 1197   | No file  | `2b72b51be77b`  |
| 1194   | No file  | `2b72b51be77b`  |
| 1192   | No file  | `2b72b51be77b`  |
| 1187   | No file  | `2b72b51be77b`  |
| 1183   | No file  | `2b72b51be77b`  |
| 1177   | No file  | `2b72b51be77b`  |
| 1173   | No file  | `2b72b51be77b`  |
| 1167   | No file  | `2b72b51be77b`  |
| 1164   | No file  | `2b72b51be77b`  |
| 1156   | No file  | `2b72b51be77b`  |
| 1149   | No file  | `2b72b51be77b`  |
| 1144   | No file  | `2b72b51be77b`  |
| 1137   | No file  | `2b72b51be77b`  |
| 1132   | No file  | `2b72b51be77b`  |
| 1127   | No file  | `2b72b51be77b`  |
| 1122   | No file  | `2b72b51be77b`  |
| 1118   | No file  | `2b72b51be77b`  |
| 1114   | No file  | `2b72b51be77b`  |
| 1109   | No file  | `2b72b51be77b`  |
| 1102   | No file  | `2b72b51be77b`  |
| 1096   | No file  | `2b72b51be77b`  |
| 1088   | No file  | `2b72b51be77b`  |
| 1081   | No file  | `2b72b51be77b`  |
| 1076   | No file  | `2b72b51be77b`  |
| 1069   | No file  | `2b72b51be77b`  |
| 1064   | No file  | `2b72b51be77b`  |
| 1058   | No file  | `2b72b51be77b`  |
| 1051   | No file  | `2b72b51be77b`  |
| 1044   | No file  | `2b72b51be77b`  |
| 1036   | No file  | `2b72b51be77b`  |
| 1026   | No file  | `2b72b51be77b`  |
| 1016   | No file  | `2b72b51be77b`  |
| 1009   | No file  | `2b72b51be77b`  |
| 1005   | No file  | `2b72b51be77b`  |
| 1000   | No file  | `2b72b51be77b`  |
| 998    | No file  | `2b72b51be77b`  |
| 990    | No file  | `2b72b51be77b`  |
| 979    | No file  | `2b72b51be77b`  |
| 972    | No file  | `2b72b51be77b`  |
| 963    | No file  | `2b72b51be77b`  |
| 955    | No file  | `2b72b51be77b`  |
| 946    | No file  | `2b72b51be77b`  |
| 938    | No file  | `2b72b51be77b`  |
| 927    | No file  | `2b72b51be77b`  |
| 911    | No file  | `2b72b51be77b`  |
| 904    | No file  | `2b72b51be77b`  |
| 899    | No file  | `2b72b51be77b`  |
| 894    | No file  | `2b72b51be77b`  |
| 885    | No file  | `2b72b51be77b`  |
| 879    | No file  | `2b72b51be77b`  |
| 872    | No file  | `2b72b51be77b`  |
| 864    | No file  | `2b72b51be77b`  |
| 855    | No file  | `2b72b51be77b`  |
| 853    | No file  | `2b72b51be77b`  |
| 845    | No file  | `2b72b51be77b`  |
| 837    | No file  | `2b72b51be77b`  |
| 829    | No file  | `2b72b51be77b`  |
| 822    | No file  | `2b72b51be77b`  |
| 814    | No file  | `2b72b51be77b`  |
| 805    | No file  | `2b72b51be77b`  |
| 794    | No file  | `2b72b51be77b`  |
| 787    | No file  | `2b72b51be77b`  |
| 780    | No file  | `2b72b51be77b`  |
| 771    | No file  | `2b72b51be77b`  |
| 760    | No file  | `2b72b51be77b`  |
| 748    | No file  | `2b72b51be77b`  |
| 741    | No file  | `2b72b51be77b`  |
| 736    | No file  | `2b72b51be77b`  |
| 731    | No file  | `2b72b51be77b`  |
| 723    | No file  | `2b72b51be77b`  |
| 711    | No file  | `2b72b51be77b`  |
| 707    | No file  | `2b72b51be77b`  |
| 697    | No file  | `2b72b51be77b`  |
| 689    | No file  | `2b72b51be77b`  |
| 683    | No file  | `2b72b51be77b`  |
| 678    | No file  | `2b72b51be77b`  |
| 670    | No file  | `2b72b51be77b`  |
| 661    | No file  | `2b72b51be77b`  |
| 656    | No file  | `2b72b51be77b`  |
| 652    | No file  | `2b72b51be77b`  |
| 643    | No file  | `2b72b51be77b`  |
| 637    | No file  | `2b72b51be77b`  |
| 630    | No file  | `2b72b51be77b`  |
| 627    | No file  | `2b72b51be77b`  |
| 621    | No file  | `2b72b51be77b`  |
| 617    | No file  | `2b72b51be77b`  |
| 615    | No file  | `2b72b51be77b`  |
| 606    | No file  | `2b72b51be77b`  |
| 599    | No file  | `2b72b51be77b`  |
| 592    | No file  | `2b72b51be77b`  |
| 586    | No file  | `2b72b51be77b`  |
| 577    | No file  | `2b72b51be77b`  |
| 569    | No file  | `2b72b51be77b`  |
| 561    | No file  | `2b72b51be77b`  |
| 554    | No file  | `2b72b51be77b`  |
| 542    | No file  | `2b72b51be77b`  |
| 532    | No file  | `2b72b51be77b`  |
| 531    | No file  | `2b72b51be77b`  |
| 526    | No file  | `2b72b51be77b`  |
| 521    | No file  | `2b72b51be77b`  |
| 517    | No file  | `2b72b51be77b`  |
| 510    | No file  | `2b72b51be77b`  |
| 508    | No file  | `2b72b51be77b`  |
| 504    | No file  | `2b72b51be77b`  |
| 497    | No file  | `2b72b51be77b`  |
| 491    | No file  | `2b72b51be77b`  |
| 485    | No file  | `2b72b51be77b`  |
| 478    | No file  | `2b72b51be77b`  |
| 472    | No file  | `2b72b51be77b`  |
| 466    | No file  | `2b72b51be77b`  |
| 457    | No file  | `2b72b51be77b`  |
| 452    | No file  | `2b72b51be77b`  |
| 449    | No file  | `2b72b51be77b`  |
| 435    | No file  | `2b72b51be77b`  |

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

| Offset                      | Type   | Field                 | Notes                                                        |
| --------------------------- | ------ | --------------------- | ------------------------------------------------------------ |
| `+0x00`                     | u32    | family_skill_key      | `1` to `20` on client 1784, the `str_id1` of LOC type 69     |
| `+0x04`                     | u32    | level                 | Counts from `0`                                              |
| `+0x08`                     | str16  | name_kr               | Korean name, LOC type 69 with `str_id4` `0`                  |
| `name_kr+0x00`              | str16  | description_kr        | Korean description, LOC type 69 with `str_id4` `1`           |
| `description_kr+0x00`       | u8     | module_no             | What the skill raises, see Modules                           |
| `description_kr+0x01`       | u32    | module_param          | By how much, in the unit of the module                       |
| `description_kr+0x05`       | u32    | need_point            | Points needed to learn the skill                             |
| `description_kr+0x09`       | u32    | limit_grade           | Points needed to activate the skill, equals `need_point` on every row (client 1784) |
| `description_kr+0x0D`       | str8   | icon_path             | `renewal/PcRemaster/Remaster_Edana_01.dds` on every row (client 1784) |
| `icon_path+0x00`            | str8   | icon_background_path  | `renewal/PcRemaster/Remaster_Edana_00.dds` on every row (client 1784) |
| `icon_background_path+0x00` | u32[4] | background_uv         | Left, top, right and bottom pixel of the skill's icon in `icon_path` |
| `icon_background_path+0x10` | u32[4] | default_background_uv | A second area in the same form, `247, 1, 328, 81` on every row (client 1784) |
| `icon_background_path+0x20` | u32    | text_no               | Row of the two texts in the language file `Head_LanguageData_*.dbss`, text type 69. `0` on every row (client 1784) |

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

`text_no` has no column. The name is the one the log texts of client 1784 use.
The client reads the name and description from that row when it runs with split
language files.
