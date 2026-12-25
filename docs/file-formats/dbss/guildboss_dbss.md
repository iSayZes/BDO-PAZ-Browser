# `guildboss.dbss` Format

## Purpose

One row per guild boss character with the skill EXP and guild funds amounts
of the `GuildBoss_Table` sheet. On client 3474 the file has 1 row, character
`23014` Black Shadow `<Boss>` (Korean label `Cal_사우닐 주둔지 보스_미완성`, a
Calpheon Saunil camp boss marked unfinished, model
`monster/m0180_wyvern_f_boss`). Companion `guildbossoffset.dbss` lists where
every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records      | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------------ | --------- |
| 2      | 3561 and later | `guildboss.dbss`       | 25    | 1 Row        | 21        |
| 2      | 3561 and later | `guildbossoffset.dbss` | 16    | 1 Offset Row | 12        |
| 1      | 1346 to 3537   | `guildboss.dbss`       | 21    | 1 Row        | 17        |
| 1      | 1346 to 3537   | `guildbossoffset.dbss` | 14    | 1 Offset Row | 10        |

| Layout | File                   | Known         | Unknown    |
| ------ | ---------------------- | ------------- | ---------- |
| 2      | `guildboss.dbss`       | 24 B (96.0%)  | 1 B (4.0%) |
| 2      | `guildbossoffset.dbss` | 16 B (100.0%) | 0 B (0.0%) |
| 1      | `guildboss.dbss`       | 20 B (95.2%)  | 1 B (4.8%) |
| 1      | `guildbossoffset.dbss` | 14 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `ee6bbe5629f4`  |
| 3537   | Layout 1             | `ee6bbe5629f4`  |
| 3483   | Layout 1             | `ee6bbe5629f4`  |
| 3482   | Layout 1             | `ee6bbe5629f4`  |
| 3474   | Layout 1             | `ee6bbe5629f4`  |
| 3473   | Layout 1             | `ee6bbe5629f4`  |
| 3464   | Layout 1             | `ee6bbe5629f4`  |
| 3458   | Layout 1             | `ee6bbe5629f4`  |
| 3454   | Layout 1             | `ee6bbe5629f4`  |
| 3444   | Layout 1             | `ee6bbe5629f4`  |
| 3435   | Layout 1             | `ee6bbe5629f4`  |
| 3426   | Layout 1             | `ee6bbe5629f4`  |
| 3418   | Layout 1             | `ee6bbe5629f4`  |
| 3412   | Layout 1             | `ee6bbe5629f4`  |
| 3402   | Layout 1             | `ee6bbe5629f4`  |
| 3396   | Layout 1             | `ee6bbe5629f4`  |
| 3387   | Layout 1             | `ee6bbe5629f4`  |
| 3381   | Layout 1             | `ee6bbe5629f4`  |
| 3373   | Layout 1             | `ee6bbe5629f4`  |
| 3364   | Layout 1             | `ee6bbe5629f4`  |
| 3356   | Layout 1             | `ee6bbe5629f4`  |
| 3349   | Layout 1             | `ee6bbe5629f4`  |
| 3342   | Layout 1             | `ee6bbe5629f4`  |
| 3335   | Layout 1             | `ee6bbe5629f4`  |
| 3326   | Layout 1             | `ee6bbe5629f4`  |
| 3321   | Layout 1             | `ee6bbe5629f4`  |
| 3314   | Layout 1             | `ee6bbe5629f4`  |
| 3303   | Layout 1             | `ee6bbe5629f4`  |
| 3302   | Layout 1             | `ee6bbe5629f4`  |
| 3293   | Layout 1             | `ee6bbe5629f4`  |
| 3283   | Layout 1             | `ee6bbe5629f4`  |
| 3275   | Layout 1             | `ee6bbe5629f4`  |
| 3267   | Layout 1             | `ee6bbe5629f4`  |
| 3258   | Layout 1             | `ee6bbe5629f4`  |
| 3251   | Layout 1             | `ee6bbe5629f4`  |
| 3242   | Layout 1             | `ee6bbe5629f4`  |
| 3235   | Layout 1             | `ee6bbe5629f4`  |
| 3229   | Layout 1             | `ee6bbe5629f4`  |
| 3212   | Layout 1             | `ee6bbe5629f4`  |
| 3203   | Layout 1             | `ee6bbe5629f4`  |
| 3193   | Layout 1             | `ee6bbe5629f4`  |
| 3186   | Layout 1             | `ee6bbe5629f4`  |
| 3177   | Layout 1             | `ee6bbe5629f4`  |
| 3169   | Layout 1             | `ee6bbe5629f4`  |
| 3158   | Layout 1             | `ee6bbe5629f4`  |
| 3151   | Layout 1             | `ee6bbe5629f4`  |
| 3144   | Layout 1             | `ee6bbe5629f4`  |
| 3133   | Layout 1             | `ee6bbe5629f4`  |
| 3125   | Layout 1             | `ee6bbe5629f4`  |
| 3118   | Layout 1             | `ee6bbe5629f4`  |
| 3111   | Layout 1             | `ee6bbe5629f4`  |
| 3103   | Layout 1             | `ee6bbe5629f4`  |
| 3095   | Layout 1             | `ee6bbe5629f4`  |
| 3086   | Layout 1             | `ee6bbe5629f4`  |
| 3072   | Layout 1             | `ee6bbe5629f4`  |
| 3062   | Layout 1             | `ee6bbe5629f4`  |
| 3052   | Layout 1             | `ee6bbe5629f4`  |
| 3045   | Layout 1             | `ee6bbe5629f4`  |
| 3037   | Layout 1             | `ee6bbe5629f4`  |
| 3030   | Layout 1             | `ee6bbe5629f4`  |
| 3021   | Layout 1             | `ee6bbe5629f4`  |
| 3012   | Layout 1             | `ee6bbe5629f4`  |
| 3002   | Layout 1             | `ee6bbe5629f4`  |
| 2995   | Layout 1             | `ee6bbe5629f4`  |
| 2987   | Layout 1             | `ee6bbe5629f4`  |
| 2978   | Layout 1             | `ee6bbe5629f4`  |
| 2970   | Layout 1             | `ee6bbe5629f4`  |
| 2959   | Layout 1             | `ee6bbe5629f4`  |
| 2951   | Layout 1             | `ee6bbe5629f4`  |
| 2942   | Layout 1             | `ee6bbe5629f4`  |
| 2935   | Layout 1             | `ee6bbe5629f4`  |
| 2932   | Layout 1             | `ee6bbe5629f4`  |
| 2923   | Layout 1             | `ee6bbe5629f4`  |
| 2919   | Layout 1             | `ee6bbe5629f4`  |
| 2907   | Layout 1             | `ee6bbe5629f4`  |
| 2900   | Layout 1             | `ee6bbe5629f4`  |
| 2891   | Layout 1             | `ee6bbe5629f4`  |
| 2882   | Layout 1             | `ee6bbe5629f4`  |
| 2872   | Layout 1             | `ee6bbe5629f4`  |
| 2863   | Layout 1             | `ee6bbe5629f4`  |
| 2855   | Layout 1             | `ee6bbe5629f4`  |
| 2849   | Layout 1             | `ee6bbe5629f4`  |
| 2844   | Layout 1             | `ee6bbe5629f4`  |
| 2834   | Layout 1             | `ee6bbe5629f4`  |
| 2825   | Layout 1             | `ee6bbe5629f4`  |
| 2819   | Layout 1             | `ee6bbe5629f4`  |
| 2811   | Layout 1             | `ee6bbe5629f4`  |
| 2803   | Layout 1             | `ee6bbe5629f4`  |
| 2794   | Layout 1             | `ee6bbe5629f4`  |
| 2783   | Layout 1             | `ee6bbe5629f4`  |
| 2774   | Layout 1             | `ee6bbe5629f4`  |
| 2765   | Layout 1             | `ee6bbe5629f4`  |
| 2756   | Layout 1             | `ee6bbe5629f4`  |
| 2750   | Layout 1             | `ee6bbe5629f4`  |
| 2743   | Layout 1             | `ee6bbe5629f4`  |
| 2736   | Layout 1             | `ee6bbe5629f4`  |
| 2726   | Layout 1             | `ee6bbe5629f4`  |
| 2717   | Layout 1             | `ee6bbe5629f4`  |
| 2709   | Layout 1             | `ee6bbe5629f4`  |
| 2703   | Layout 1             | `ee6bbe5629f4`  |
| 2695   | Layout 1             | `ee6bbe5629f4`  |
| 2684   | Layout 1             | `ee6bbe5629f4`  |
| 2672   | Layout 1             | `ee6bbe5629f4`  |
| 2665   | Layout 1             | `ee6bbe5629f4`  |
| 2657   | Layout 1             | `ee6bbe5629f4`  |
| 2649   | Layout 1             | `ee6bbe5629f4`  |
| 2644   | Layout 1             | `ee6bbe5629f4`  |
| 2637   | Layout 1             | `ee6bbe5629f4`  |
| 2629   | Layout 1             | `ee6bbe5629f4`  |
| 2619   | Layout 1             | `ee6bbe5629f4`  |
| 2612   | Layout 1             | `ee6bbe5629f4`  |
| 2606   | Layout 1             | `ee6bbe5629f4`  |
| 2602   | Layout 1             | `ee6bbe5629f4`  |
| 2601   | Layout 1             | `ee6bbe5629f4`  |
| 2592   | Layout 1             | `ee6bbe5629f4`  |
| 2583   | Layout 1             | `ee6bbe5629f4`  |
| 2575   | Layout 1             | `ee6bbe5629f4`  |
| 2567   | Layout 1             | `ee6bbe5629f4`  |
| 2560   | Layout 1             | `ee6bbe5629f4`  |
| 2553   | Layout 1             | `ee6bbe5629f4`  |
| 2545   | Layout 1             | `ee6bbe5629f4`  |
| 2538   | Layout 1             | `ee6bbe5629f4`  |
| 2529   | Layout 1             | `ee6bbe5629f4`  |
| 2519   | Layout 1             | `ee6bbe5629f4`  |
| 2513   | Layout 1             | `ee6bbe5629f4`  |
| 2510   | Layout 1             | `ee6bbe5629f4`  |
| 2507   | Layout 1             | `ee6bbe5629f4`  |
| 2503   | Layout 1             | `ee6bbe5629f4`  |
| 2498   | Layout 1             | `ee6bbe5629f4`  |
| 2492   | Layout 1             | `ee6bbe5629f4`  |
| 2487   | Layout 1             | `ee6bbe5629f4`  |
| 2480   | Layout 1             | `ee6bbe5629f4`  |
| 2474   | Layout 1             | `ee6bbe5629f4`  |
| 2468   | Layout 1             | `ee6bbe5629f4`  |
| 2460   | Layout 1             | `ee6bbe5629f4`  |
| 2453   | Layout 1             | `ee6bbe5629f4`  |
| 2444   | Layout 1             | `ee6bbe5629f4`  |
| 2438   | Layout 1             | `ee6bbe5629f4`  |
| 2434   | Layout 1             | `ee6bbe5629f4`  |
| 2429   | Layout 1             | `ee6bbe5629f4`  |
| 2421   | Layout 1             | `ee6bbe5629f4`  |
| 2414   | Layout 1             | `ee6bbe5629f4`  |
| 2407   | Layout 1             | `ee6bbe5629f4`  |
| 2401   | Layout 1             | `ee6bbe5629f4`  |
| 2397   | Layout 1             | `ee6bbe5629f4`  |
| 2393   | Layout 1             | `ee6bbe5629f4`  |
| 2384   | Layout 1             | `ee6bbe5629f4`  |
| 2378   | Layout 1             | `ee6bbe5629f4`  |
| 2372   | Layout 1             | `ee6bbe5629f4`  |
| 2358   | Layout 1             | `ee6bbe5629f4`  |
| 2352   | Layout 1             | `ee6bbe5629f4`  |
| 2347   | Layout 1             | `ee6bbe5629f4`  |
| 2343   | Layout 1             | `ee6bbe5629f4`  |
| 2335   | Layout 1             | `ee6bbe5629f4`  |
| 2327   | Layout 1             | `ee6bbe5629f4`  |
| 2324   | Layout 1             | `ee6bbe5629f4`  |
| 2319   | Layout 1             | `ee6bbe5629f4`  |
| 2313   | Layout 1             | `ee6bbe5629f4`  |
| 2308   | Layout 1             | `ee6bbe5629f4`  |
| 2302   | Layout 1             | `ee6bbe5629f4`  |
| 2295   | Layout 1             | `ee6bbe5629f4`  |
| 2290   | Layout 1             | `ee6bbe5629f4`  |
| 2284   | Layout 1             | `ee6bbe5629f4`  |
| 2276   | Layout 1             | `ee6bbe5629f4`  |
| 2269   | Layout 1             | `ee6bbe5629f4`  |
| 2259   | Layout 1             | `ee6bbe5629f4`  |
| 2250   | Layout 1             | `ee6bbe5629f4`  |
| 2243   | Layout 1             | `ee6bbe5629f4`  |
| 2235   | Layout 1             | `ee6bbe5629f4`  |
| 2229   | Layout 1             | `ee6bbe5629f4`  |
| 2224   | Layout 1             | `ee6bbe5629f4`  |
| 2218   | Layout 1             | `ee6bbe5629f4`  |
| 2215   | Layout 1             | `ee6bbe5629f4`  |
| 2207   | Layout 1             | `ee6bbe5629f4`  |
| 2203   | Layout 1             | `ee6bbe5629f4`  |
| 2196   | Layout 1             | `ee6bbe5629f4`  |
| 2192   | Layout 1             | `ee6bbe5629f4`  |
| 2189   | Layout 1             | `ee6bbe5629f4`  |
| 2183   | Layout 1             | `ee6bbe5629f4`  |
| 2179   | Layout 1             | `ee6bbe5629f4`  |
| 2171   | Layout 1             | `ee6bbe5629f4`  |
| 2163   | Layout 1             | `ee6bbe5629f4`  |
| 2156   | Layout 1             | `ee6bbe5629f4`  |
| 2151   | Layout 1             | `ee6bbe5629f4`  |
| 2147   | Layout 1             | `ee6bbe5629f4`  |
| 2142   | Layout 1             | `ee6bbe5629f4`  |
| 2138   | Layout 1             | `ee6bbe5629f4`  |
| 2134   | Layout 1             | `ee6bbe5629f4`  |
| 2130   | Layout 1             | `ee6bbe5629f4`  |
| 2122   | Layout 1             | `ee6bbe5629f4`  |
| 2107   | Layout 1             | `ee6bbe5629f4`  |
| 2098   | Layout 1             | `ee6bbe5629f4`  |
| 2089   | Layout 1             | `ee6bbe5629f4`  |
| 2081   | Layout 1             | `ee6bbe5629f4`  |
| 2073   | Layout 1             | `ee6bbe5629f4`  |
| 2067   | Layout 1             | `ee6bbe5629f4`  |
| 2063   | Layout 1             | `ee6bbe5629f4`  |
| 2059   | Layout 1             | `ee6bbe5629f4`  |
| 2052   | Layout 1             | `ee6bbe5629f4`  |
| 2044   | Layout 1             | `ee6bbe5629f4`  |
| 2039   | Layout 1             | `ee6bbe5629f4`  |
| 2032   | Layout 1             | `ee6bbe5629f4`  |
| 2025   | Layout 1             | `ee6bbe5629f4`  |
| 2011   | Layout 1             | `ee6bbe5629f4`  |
| 2005   | Layout 1             | `ee6bbe5629f4`  |
| 2000   | Layout 1             | `ee6bbe5629f4`  |
| 1996   | Layout 1             | `ee6bbe5629f4`  |
| 1991   | Layout 1             | `ee6bbe5629f4`  |
| 1985   | Layout 1             | `ee6bbe5629f4`  |
| 1980   | Layout 1             | `ee6bbe5629f4`  |
| 1969   | Layout 1             | `ee6bbe5629f4`  |
| 1964   | Layout 1             | `ee6bbe5629f4`  |
| 1958   | Layout 1             | `ee6bbe5629f4`  |
| 1950   | Layout 1             | `ee6bbe5629f4`  |
| 1945   | Layout 1             | `ee6bbe5629f4`  |
| 1937   | Layout 1             | `ee6bbe5629f4`  |
| 1933   | Layout 1             | `ee6bbe5629f4`  |
| 1927   | Layout 1             | `ee6bbe5629f4`  |
| 1921   | Layout 1             | `ee6bbe5629f4`  |
| 1914   | Layout 1             | `ee6bbe5629f4`  |
| 1908   | Layout 1             | `ee6bbe5629f4`  |
| 1897   | Layout 1             | `ee6bbe5629f4`  |
| 1892   | Layout 1             | `ee6bbe5629f4`  |
| 1886   | Layout 1             | `ee6bbe5629f4`  |
| 1881   | Layout 1             | `ee6bbe5629f4`  |
| 1871   | Layout 1             | `ee6bbe5629f4`  |
| 1866   | Layout 1             | `ee6bbe5629f4`  |
| 1862   | Layout 1             | `ee6bbe5629f4`  |
| 1854   | Layout 1             | `ee6bbe5629f4`  |
| 1846   | Layout 1             | `ee6bbe5629f4`  |
| 1838   | Layout 1             | `ee6bbe5629f4`  |
| 1832   | Layout 1             | `ee6bbe5629f4`  |
| 1826   | Layout 1             | `ee6bbe5629f4`  |
| 1822   | Layout 1             | `ee6bbe5629f4`  |
| 1818   | Layout 1             | `ee6bbe5629f4`  |
| 1804   | Layout 1             | `ee6bbe5629f4`  |
| 1794   | Layout 1             | `ee6bbe5629f4`  |
| 1790   | Layout 1             | `ee6bbe5629f4`  |
| 1784   | Layout 1             | `ee6bbe5629f4`  |
| 1774   | Layout 1             | `ee6bbe5629f4`  |
| 1771   | Layout 1             | `ee6bbe5629f4`  |
| 1762   | Layout 1             | `ee6bbe5629f4`  |
| 1759   | Layout 1             | `ee6bbe5629f4`  |
| 1754   | Layout 1             | `ee6bbe5629f4`  |
| 1749   | Layout 1             | `ee6bbe5629f4`  |
| 1743   | Layout 1             | `ee6bbe5629f4`  |
| 1737   | Layout 1             | `ee6bbe5629f4`  |
| 1731   | Layout 1             | `ee6bbe5629f4`  |
| 1725   | Layout 1             | `ee6bbe5629f4`  |
| 1717   | Layout 1             | `ee6bbe5629f4`  |
| 1710   | Layout 1             | `ee6bbe5629f4`  |
| 1704   | Layout 1             | `ee6bbe5629f4`  |
| 1698   | Layout 1             | `ee6bbe5629f4`  |
| 1690   | Layout 1             | `ee6bbe5629f4`  |
| 1685   | Layout 1             | `ee6bbe5629f4`  |
| 1680   | Layout 1             | `ee6bbe5629f4`  |
| 1674   | Layout 1             | `ee6bbe5629f4`  |
| 1668   | Layout 1             | `ee6bbe5629f4`  |
| 1659   | Layout 1             | `ee6bbe5629f4`  |
| 1649   | Layout 1             | `ee6bbe5629f4`  |
| 1642   | Layout 1             | `ee6bbe5629f4`  |
| 1636   | Layout 1             | `ee6bbe5629f4`  |
| 1628   | Layout 1             | `ee6bbe5629f4`  |
| 1622   | Layout 1             | `ee6bbe5629f4`  |
| 1614   | Layout 1             | `ee6bbe5629f4`  |
| 1608   | Layout 1             | `ee6bbe5629f4`  |
| 1602   | Layout 1             | `ee6bbe5629f4`  |
| 1598   | Layout 1             | `ee6bbe5629f4`  |
| 1594   | Layout 1             | `ee6bbe5629f4`  |
| 1590   | Layout 1             | `ee6bbe5629f4`  |
| 1587   | Layout 1             | `ee6bbe5629f4`  |
| 1584   | Layout 1             | `ee6bbe5629f4`  |
| 1579   | Layout 1             | `ee6bbe5629f4`  |
| 1572   | Layout 1             | `ee6bbe5629f4`  |
| 1565   | Layout 1             | `ee6bbe5629f4`  |
| 1559   | Layout 1             | `ee6bbe5629f4`  |
| 1554   | Layout 1             | `ee6bbe5629f4`  |
| 1547   | Layout 1             | `ee6bbe5629f4`  |
| 1537   | Layout 1             | `ee6bbe5629f4`  |
| 1529   | Layout 1             | `ee6bbe5629f4`  |
| 1524   | Layout 1             | `ee6bbe5629f4`  |
| 1519   | Layout 1             | `ee6bbe5629f4`  |
| 1509   | Layout 1             | `ee6bbe5629f4`  |
| 1506   | Layout 1             | `ee6bbe5629f4`  |
| 1504   | Layout 1             | `ee6bbe5629f4`  |
| 1500   | Layout 1             | `ee6bbe5629f4`  |
| 1493   | Layout 1             | `ee6bbe5629f4`  |
| 1489   | Layout 1             | `ee6bbe5629f4`  |
| 1485   | Layout 1             | `ee6bbe5629f4`  |
| 1481   | Layout 1             | `ee6bbe5629f4`  |
| 1474   | Layout 1             | `ee6bbe5629f4`  |
| 1466   | Layout 1             | `ee6bbe5629f4`  |
| 1462   | Layout 1             | `ee6bbe5629f4`  |
| 1459   | Layout 1             | `ee6bbe5629f4`  |
| 1453   | Layout 1             | `ee6bbe5629f4`  |
| 1450   | Layout 1             | `ee6bbe5629f4`  |
| 1445   | Layout 1             | `ee6bbe5629f4`  |
| 1439   | Layout 1             | `ee6bbe5629f4`  |
| 1433   | Layout 1             | `ee6bbe5629f4`  |
| 1430   | Layout 1             | `ee6bbe5629f4`  |
| 1426   | Layout 1             | `ee6bbe5629f4`  |
| 1421   | Layout 1             | `ee6bbe5629f4`  |
| 1417   | Layout 1             | `ee6bbe5629f4`  |
| 1416   | Layout 1             | `ee6bbe5629f4`  |
| 1409   | Layout 1             | `ee6bbe5629f4`  |
| 1405   | Layout 1             | `ee6bbe5629f4`  |
| 1401   | Layout 1             | `ee6bbe5629f4`  |
| 1396   | Layout 1             | `ee6bbe5629f4`  |
| 1391   | Layout 1             | `ee6bbe5629f4`  |
| 1390   | Layout 1             | `ee6bbe5629f4`  |
| 1386   | Layout 1             | `ee6bbe5629f4`  |
| 1381   | Layout 1             | `ee6bbe5629f4`  |
| 1379   | Layout 1             | `ee6bbe5629f4`  |
| 1372   | Layout 1             | `ee6bbe5629f4`  |
| 1366   | Layout 1             | `ee6bbe5629f4`  |
| 1364   | Layout 1             | `ee6bbe5629f4`  |
| 1363   | Layout 1             | `ee6bbe5629f4`  |
| 1360   | Layout 1             | `ee6bbe5629f4`  |
| 1358   | Layout 1             | `ee6bbe5629f4`  |
| 1355   | Layout 1             | `ee6bbe5629f4`  |
| 1351   | Layout 1             | `ee6bbe5629f4`  |
| 1348   | Layout 1             | `ee6bbe5629f4`  |
| 1346   | Layout 1             | `ee6bbe5629f4`  |
| 1341   | No documented layout | `ee6bbe5629f4`  |
| 1340   | No documented layout | `ee6bbe5629f4`  |
| 1338   | No documented layout | `ee6bbe5629f4`  |
| 1335   | No documented layout | `ee6bbe5629f4`  |
| 1333   | No documented layout | `ee6bbe5629f4`  |
| 1329   | No documented layout | `ee6bbe5629f4`  |
| 1327   | No documented layout | `ee6bbe5629f4`  |
| 1324   | No documented layout | `ee6bbe5629f4`  |
| 1321   | No documented layout | `ee6bbe5629f4`  |
| 1319   | No documented layout | `ee6bbe5629f4`  |
| 1318   | No documented layout | `ee6bbe5629f4`  |
| 1316   | No documented layout | `ee6bbe5629f4`  |
| 1313   | No documented layout | `ee6bbe5629f4`  |
| 1311   | No documented layout | `ee6bbe5629f4`  |
| 1309   | No documented layout | `ee6bbe5629f4`  |
| 1304   | No documented layout | `ee6bbe5629f4`  |
| 1292   | No documented layout | `ee6bbe5629f4`  |
| 1286   | No documented layout | `ee6bbe5629f4`  |
| 1280   | No documented layout | `ee6bbe5629f4`  |
| 1276   | No documented layout | `ee6bbe5629f4`  |
| 1267   | No file              | `ee6bbe5629f4`  |
| 1261   | No file              | `ee6bbe5629f4`  |
| 1256   | No file              | `ee6bbe5629f4`  |
| 1250   | No file              | `ee6bbe5629f4`  |
| 1246   | No file              | `ee6bbe5629f4`  |
| 1239   | No file              | `ee6bbe5629f4`  |
| 1230   | No file              | `ee6bbe5629f4`  |
| 1226   | No file              | `ee6bbe5629f4`  |
| 1220   | No file              | `ee6bbe5629f4`  |
| 1217   | No file              | `ee6bbe5629f4`  |
| 1211   | No file              | `ee6bbe5629f4`  |
| 1210   | No file              | `ee6bbe5629f4`  |
| 1208   | No file              | `ee6bbe5629f4`  |
| 1203   | No file              | `ee6bbe5629f4`  |
| 1197   | No file              | `ee6bbe5629f4`  |
| 1194   | No file              | `ee6bbe5629f4`  |
| 1192   | No file              | `ee6bbe5629f4`  |
| 1187   | No file              | `ee6bbe5629f4`  |
| 1183   | No file              | `ee6bbe5629f4`  |
| 1177   | No file              | `ee6bbe5629f4`  |
| 1173   | No file              | `ee6bbe5629f4`  |
| 1167   | No file              | `ee6bbe5629f4`  |
| 1164   | No file              | `ee6bbe5629f4`  |
| 1156   | No file              | `ee6bbe5629f4`  |
| 1149   | No file              | `ee6bbe5629f4`  |
| 1144   | No file              | `ee6bbe5629f4`  |
| 1137   | No file              | `ee6bbe5629f4`  |
| 1132   | No file              | `ee6bbe5629f4`  |
| 1127   | No file              | `ee6bbe5629f4`  |
| 1122   | No file              | `ee6bbe5629f4`  |
| 1118   | No file              | `ee6bbe5629f4`  |
| 1114   | No file              | `ee6bbe5629f4`  |
| 1109   | No file              | `ee6bbe5629f4`  |
| 1102   | No file              | `ee6bbe5629f4`  |
| 1096   | No file              | `ee6bbe5629f4`  |
| 1088   | No file              | `ee6bbe5629f4`  |
| 1081   | No file              | `ee6bbe5629f4`  |
| 1076   | No file              | `ee6bbe5629f4`  |
| 1069   | No file              | `ee6bbe5629f4`  |
| 1064   | No file              | `ee6bbe5629f4`  |
| 1058   | No file              | `ee6bbe5629f4`  |
| 1051   | No file              | `ee6bbe5629f4`  |
| 1044   | No file              | `ee6bbe5629f4`  |
| 1036   | No file              | `ee6bbe5629f4`  |
| 1026   | No file              | `ee6bbe5629f4`  |
| 1016   | No file              | `ee6bbe5629f4`  |
| 1009   | No file              | `ee6bbe5629f4`  |
| 1005   | No file              | `ee6bbe5629f4`  |
| 1000   | No file              | `ee6bbe5629f4`  |
| 998    | No file              | `ee6bbe5629f4`  |
| 990    | No file              | `ee6bbe5629f4`  |
| 979    | No file              | `ee6bbe5629f4`  |
| 972    | No file              | `ee6bbe5629f4`  |
| 963    | No file              | `ee6bbe5629f4`  |
| 955    | No file              | `ee6bbe5629f4`  |
| 946    | No file              | `ee6bbe5629f4`  |
| 938    | No file              | `ee6bbe5629f4`  |
| 927    | No file              | `ee6bbe5629f4`  |
| 911    | No file              | `ee6bbe5629f4`  |
| 904    | No file              | `ee6bbe5629f4`  |
| 899    | No file              | `ee6bbe5629f4`  |
| 894    | No file              | `ee6bbe5629f4`  |
| 885    | No file              | `ee6bbe5629f4`  |
| 879    | No file              | `ee6bbe5629f4`  |
| 872    | No file              | `ee6bbe5629f4`  |
| 864    | No file              | `ee6bbe5629f4`  |
| 855    | No file              | `ee6bbe5629f4`  |
| 853    | No file              | `ee6bbe5629f4`  |
| 845    | No file              | `ee6bbe5629f4`  |
| 837    | No file              | `ee6bbe5629f4`  |
| 829    | No file              | `ee6bbe5629f4`  |
| 822    | No file              | `ee6bbe5629f4`  |
| 814    | No file              | `ee6bbe5629f4`  |
| 805    | No file              | `ee6bbe5629f4`  |
| 794    | No file              | `ee6bbe5629f4`  |
| 787    | No file              | `ee6bbe5629f4`  |
| 780    | No file              | `ee6bbe5629f4`  |
| 771    | No file              | `ee6bbe5629f4`  |
| 760    | No file              | `ee6bbe5629f4`  |
| 748    | No file              | `ee6bbe5629f4`  |
| 741    | No file              | `ee6bbe5629f4`  |
| 736    | No file              | `ee6bbe5629f4`  |
| 731    | No file              | `ee6bbe5629f4`  |
| 723    | No file              | `ee6bbe5629f4`  |
| 711    | No file              | `ee6bbe5629f4`  |
| 707    | No file              | `ee6bbe5629f4`  |
| 697    | No file              | `ee6bbe5629f4`  |
| 689    | No file              | `ee6bbe5629f4`  |
| 683    | No file              | `ee6bbe5629f4`  |
| 678    | No file              | `ee6bbe5629f4`  |
| 670    | No file              | `ee6bbe5629f4`  |
| 661    | No file              | `ee6bbe5629f4`  |
| 656    | No file              | `ee6bbe5629f4`  |
| 652    | No file              | `ee6bbe5629f4`  |
| 643    | No file              | `ee6bbe5629f4`  |
| 637    | No file              | `ee6bbe5629f4`  |
| 630    | No file              | `ee6bbe5629f4`  |
| 627    | No file              | `ee6bbe5629f4`  |
| 621    | No file              | `ee6bbe5629f4`  |
| 617    | No file              | `ee6bbe5629f4`  |
| 615    | No file              | `ee6bbe5629f4`  |
| 606    | No file              | `ee6bbe5629f4`  |
| 599    | No file              | `ee6bbe5629f4`  |
| 592    | No file              | `ee6bbe5629f4`  |
| 586    | No file              | `ee6bbe5629f4`  |
| 577    | No file              | `ee6bbe5629f4`  |
| 569    | No file              | `ee6bbe5629f4`  |
| 561    | No file              | `ee6bbe5629f4`  |
| 554    | No file              | `ee6bbe5629f4`  |
| 542    | No file              | `ee6bbe5629f4`  |
| 532    | No file              | `ee6bbe5629f4`  |
| 531    | No file              | `ee6bbe5629f4`  |
| 526    | No file              | `ee6bbe5629f4`  |
| 521    | No file              | `ee6bbe5629f4`  |
| 517    | No file              | `ee6bbe5629f4`  |
| 510    | No file              | `ee6bbe5629f4`  |
| 508    | No file              | `ee6bbe5629f4`  |
| 504    | No file              | `ee6bbe5629f4`  |
| 497    | No file              | `ee6bbe5629f4`  |
| 491    | No file              | `ee6bbe5629f4`  |
| 485    | No file              | `ee6bbe5629f4`  |
| 478    | No file              | `ee6bbe5629f4`  |
| 472    | No file              | `ee6bbe5629f4`  |
| 466    | No file              | `ee6bbe5629f4`  |
| 457    | No file              | `ee6bbe5629f4`  |
| 452    | No file              | `ee6bbe5629f4`  |
| 449    | No file              | `ee6bbe5629f4`  |
| 435    | No file              | `ee6bbe5629f4`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                 |
| ---------------------------- | -------- | -------------------------------------------------------------------- |
| `guildbossoffset.dbss`       | Optional | `character_key -> (offset, size)` of every row; the main file can be walked without it |
| `characterstaticoffset.dbss` | Optional | Tells which keys have a [`characterstatic.dbss`](characterstatic_dbss.md) row, for the key link |
| `languagedata_en.loc`        | Optional | Character names (LOC type 6)                                         |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, its copy and the key of the offset file to
u32. The hex in an `unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (21 bytes)

| Offset  | Type | Field             | Notes                                                       |
| ------- | ---- | ----------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | character_key     | Boss character; has a `characterstatic.dbss` row (client 3474) |
| `+0x04` | u8   | unknown_02        | `1`; the offset file points here                            |
| `+0x05` | u32  | character_key_dup | Equal to `character_key`                                    |
| `+0x09` | i32  | skill_point_exp   | `100000` (client 3474)                                      |
| `+0x0D` | i64  | guild_money       | `100000000` (client 3474)                                   |

### `guildbossoffset.dbss`

| Offset  | Type              | Field | Notes                                   |
| ------- | ----------------- | ----- | --------------------------------------- |
| `+0x00` | u32               | count | Equals the `guildboss.dbss` count       |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer; see Offset Row    |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                                   |
| ------- | ---- | ------------- | ------------------------------------------------------- |
| `+0x00` | u32  | character_key | Key of the row it points at                             |
| `+0x04` | u32  | offset        | Row start + 4, at `unknown_02`                          |
| `+0x08` | u32  | size          | The row without its leading `character_key`: always `17` |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`.

## Layout 1

The character keys are u16, so a row is 17 bytes. An offset row's `offset`
points 2 bytes into its row, and its `size` is `15`.

### Row (17 bytes)

| Offset  | Type | Field             | Notes                                                       |
| ------- | ---- | ----------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u8   | unknown_02 | |
| `+0x03` | u16  | character_key_dup | |
| `+0x05` | i32  | skill_point_exp | |
| `+0x09` | i64  | guild_money | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                   |
| ------- | ---- | ------------- | ------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Field Names

The names follow the `GuildBoss_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784, columns `CharacterKey`, `SkillPointExp`
and `GuildMoney`. Its one row, `23014`, `100000`, `100000000`, matches the
file on clients 1784 and 3474 (1 of 1 keys, both values). The
`GuildBoss_Table` of a private server on client 519 holds the same row.

The client 1784 server dump (`Instance_dumpFull.exe`) reads the sheet in the
function at VA `0x140959be0`. It builds a 24-byte row: a byte at `+0x00` that
it sets to `0` and never fills from the sheet, the `CharacterKey` cell
truncated to a u16 at `+0x02`, `SkillPointExp` with `ReadColumnInt` at
`+0x04` and `GuildMoney` with `ReadColumnInt64` at `+0x08`, then 8 zero
bytes. The file holds the same order after its leading key (u8, u16, 4-byte
and 8-byte values), so `skill_point_exp` is an `i32` and `guild_money` an
`i64`. The 2016 client's debug symbols have no guild boss static status.

## Notes

- Client 1784 has the same 21-byte file, byte for byte.
- The same `key | u8 1 | character key` head starts the rows of
  [`fieldboss.dbss`](fieldboss_dbss.md) and
  [`weatheractor.dbss`](weatheractor_dbss.md), where the byte is `1` on every
  row as well.
- The Guild Boss Summon window (`panel_guild_bosssummon_all`) lists its
  bosses through `ToClient_bossSpawnList()` and `BossSpawnKey`, the
  [`boss_spawn.bss`](../bss/boss_spawn_bss.md) records, and never names this file.
  Of the 3,073 `.luac` files of client 3474, only the season character and
  EXP exchange windows hold the text `skillPointExp`, for the player's own
  skill EXP.

## Open Questions

### What the Row Rewards

`23014` Black Shadow is marked unfinished in its Korean label, and the
current guild boss summons come from `boss_spawn.bss`. Whether the server
still pays `skill_point_exp` and `guild_money` for a guild boss kill, and to
whom (each member's skill EXP, the guild's funds), is open; no client Lua or
UI text reads the table.

### unknown_02

The byte is `1` in the one row, and the client 1784 server loader leaves its
copy of it at `0`, so the data cannot tell a flag from a constant. The same
byte is `1` on every row of `fieldboss.dbss` and `weatheractor.dbss`.
