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
| 3      | 3561 and later | `guildboss.dbss`       | 25    | 1 Row        | 21        |
| 3      | 3561 and later | `guildbossoffset.dbss` | 16    | 1 Offset Row | 12        |
| 2      | 1346 to 3537   | `guildboss.dbss`       | 21    | 1 Row        | 17        |
| 2      | 1346 to 3537   | `guildbossoffset.dbss` | 14    | 1 Offset Row | 10        |
| 1      | 1276 to 1341   | `guildboss.dbss`       | 19    | 1 Row        | 15        |
| 1      | 1276 to 1341   | `guildbossoffset.dbss` | 14    | 1 Offset Row | 10        |

| Layout | File                   | Known         | Unknown    |
| ------ | ---------------------- | ------------- | ---------- |
| 3      | `guildboss.dbss`       | 25 B (100.0%) | 0 B (0.0%) |
| 3      | `guildbossoffset.dbss` | 16 B (100.0%) | 0 B (0.0%) |
| 2      | `guildboss.dbss`       | 21 B (100.0%) | 0 B (0.0%) |
| 2      | `guildbossoffset.dbss` | 14 B (100.0%) | 0 B (0.0%) |
| 1      | `guildboss.dbss`       | 19 B (100.0%) | 0 B (0.0%) |
| 1      | `guildbossoffset.dbss` | 14 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `a0d789f6c185`  |
| 3561   | Layout 3 | `a0d789f6c185`  |
| 3537   | Layout 2 | `a0d789f6c185`  |
| 3483   | Layout 2 | `a0d789f6c185`  |
| 3482   | Layout 2 | `a0d789f6c185`  |
| 3474   | Layout 2 | `a0d789f6c185`  |
| 3473   | Layout 2 | `a0d789f6c185`  |
| 3464   | Layout 2 | `a0d789f6c185`  |
| 3458   | Layout 2 | `a0d789f6c185`  |
| 3454   | Layout 2 | `a0d789f6c185`  |
| 3444   | Layout 2 | `a0d789f6c185`  |
| 3435   | Layout 2 | `a0d789f6c185`  |
| 3426   | Layout 2 | `a0d789f6c185`  |
| 3418   | Layout 2 | `a0d789f6c185`  |
| 3412   | Layout 2 | `a0d789f6c185`  |
| 3402   | Layout 2 | `a0d789f6c185`  |
| 3396   | Layout 2 | `a0d789f6c185`  |
| 3387   | Layout 2 | `a0d789f6c185`  |
| 3381   | Layout 2 | `a0d789f6c185`  |
| 3373   | Layout 2 | `a0d789f6c185`  |
| 3364   | Layout 2 | `a0d789f6c185`  |
| 3356   | Layout 2 | `a0d789f6c185`  |
| 3349   | Layout 2 | `a0d789f6c185`  |
| 3342   | Layout 2 | `a0d789f6c185`  |
| 3335   | Layout 2 | `a0d789f6c185`  |
| 3326   | Layout 2 | `a0d789f6c185`  |
| 3321   | Layout 2 | `a0d789f6c185`  |
| 3314   | Layout 2 | `a0d789f6c185`  |
| 3303   | Layout 2 | `a0d789f6c185`  |
| 3302   | Layout 2 | `a0d789f6c185`  |
| 3293   | Layout 2 | `a0d789f6c185`  |
| 3283   | Layout 2 | `a0d789f6c185`  |
| 3275   | Layout 2 | `a0d789f6c185`  |
| 3267   | Layout 2 | `a0d789f6c185`  |
| 3258   | Layout 2 | `a0d789f6c185`  |
| 3251   | Layout 2 | `a0d789f6c185`  |
| 3242   | Layout 2 | `a0d789f6c185`  |
| 3235   | Layout 2 | `a0d789f6c185`  |
| 3229   | Layout 2 | `a0d789f6c185`  |
| 3212   | Layout 2 | `a0d789f6c185`  |
| 3203   | Layout 2 | `a0d789f6c185`  |
| 3193   | Layout 2 | `a0d789f6c185`  |
| 3186   | Layout 2 | `a0d789f6c185`  |
| 3177   | Layout 2 | `a0d789f6c185`  |
| 3169   | Layout 2 | `a0d789f6c185`  |
| 3158   | Layout 2 | `a0d789f6c185`  |
| 3151   | Layout 2 | `a0d789f6c185`  |
| 3144   | Layout 2 | `a0d789f6c185`  |
| 3133   | Layout 2 | `a0d789f6c185`  |
| 3125   | Layout 2 | `a0d789f6c185`  |
| 3118   | Layout 2 | `a0d789f6c185`  |
| 3111   | Layout 2 | `a0d789f6c185`  |
| 3103   | Layout 2 | `a0d789f6c185`  |
| 3095   | Layout 2 | `a0d789f6c185`  |
| 3086   | Layout 2 | `a0d789f6c185`  |
| 3072   | Layout 2 | `a0d789f6c185`  |
| 3062   | Layout 2 | `a0d789f6c185`  |
| 3052   | Layout 2 | `a0d789f6c185`  |
| 3045   | Layout 2 | `a0d789f6c185`  |
| 3037   | Layout 2 | `a0d789f6c185`  |
| 3030   | Layout 2 | `a0d789f6c185`  |
| 3021   | Layout 2 | `a0d789f6c185`  |
| 3012   | Layout 2 | `a0d789f6c185`  |
| 3002   | Layout 2 | `a0d789f6c185`  |
| 2995   | Layout 2 | `a0d789f6c185`  |
| 2987   | Layout 2 | `a0d789f6c185`  |
| 2978   | Layout 2 | `a0d789f6c185`  |
| 2970   | Layout 2 | `a0d789f6c185`  |
| 2959   | Layout 2 | `a0d789f6c185`  |
| 2951   | Layout 2 | `a0d789f6c185`  |
| 2942   | Layout 2 | `a0d789f6c185`  |
| 2935   | Layout 2 | `a0d789f6c185`  |
| 2932   | Layout 2 | `a0d789f6c185`  |
| 2923   | Layout 2 | `a0d789f6c185`  |
| 2919   | Layout 2 | `a0d789f6c185`  |
| 2907   | Layout 2 | `a0d789f6c185`  |
| 2900   | Layout 2 | `a0d789f6c185`  |
| 2891   | Layout 2 | `a0d789f6c185`  |
| 2882   | Layout 2 | `a0d789f6c185`  |
| 2872   | Layout 2 | `a0d789f6c185`  |
| 2863   | Layout 2 | `a0d789f6c185`  |
| 2855   | Layout 2 | `a0d789f6c185`  |
| 2849   | Layout 2 | `a0d789f6c185`  |
| 2844   | Layout 2 | `a0d789f6c185`  |
| 2834   | Layout 2 | `a0d789f6c185`  |
| 2825   | Layout 2 | `a0d789f6c185`  |
| 2819   | Layout 2 | `a0d789f6c185`  |
| 2811   | Layout 2 | `a0d789f6c185`  |
| 2803   | Layout 2 | `a0d789f6c185`  |
| 2794   | Layout 2 | `a0d789f6c185`  |
| 2783   | Layout 2 | `a0d789f6c185`  |
| 2774   | Layout 2 | `a0d789f6c185`  |
| 2765   | Layout 2 | `a0d789f6c185`  |
| 2756   | Layout 2 | `a0d789f6c185`  |
| 2750   | Layout 2 | `a0d789f6c185`  |
| 2743   | Layout 2 | `a0d789f6c185`  |
| 2736   | Layout 2 | `a0d789f6c185`  |
| 2726   | Layout 2 | `a0d789f6c185`  |
| 2717   | Layout 2 | `a0d789f6c185`  |
| 2709   | Layout 2 | `a0d789f6c185`  |
| 2703   | Layout 2 | `a0d789f6c185`  |
| 2695   | Layout 2 | `a0d789f6c185`  |
| 2684   | Layout 2 | `a0d789f6c185`  |
| 2672   | Layout 2 | `a0d789f6c185`  |
| 2665   | Layout 2 | `a0d789f6c185`  |
| 2657   | Layout 2 | `a0d789f6c185`  |
| 2649   | Layout 2 | `a0d789f6c185`  |
| 2644   | Layout 2 | `a0d789f6c185`  |
| 2637   | Layout 2 | `a0d789f6c185`  |
| 2629   | Layout 2 | `a0d789f6c185`  |
| 2619   | Layout 2 | `a0d789f6c185`  |
| 2612   | Layout 2 | `a0d789f6c185`  |
| 2606   | Layout 2 | `a0d789f6c185`  |
| 2602   | Layout 2 | `a0d789f6c185`  |
| 2601   | Layout 2 | `a0d789f6c185`  |
| 2592   | Layout 2 | `a0d789f6c185`  |
| 2583   | Layout 2 | `a0d789f6c185`  |
| 2575   | Layout 2 | `a0d789f6c185`  |
| 2567   | Layout 2 | `a0d789f6c185`  |
| 2560   | Layout 2 | `a0d789f6c185`  |
| 2553   | Layout 2 | `a0d789f6c185`  |
| 2545   | Layout 2 | `a0d789f6c185`  |
| 2538   | Layout 2 | `a0d789f6c185`  |
| 2529   | Layout 2 | `a0d789f6c185`  |
| 2519   | Layout 2 | `a0d789f6c185`  |
| 2513   | Layout 2 | `a0d789f6c185`  |
| 2510   | Layout 2 | `a0d789f6c185`  |
| 2507   | Layout 2 | `a0d789f6c185`  |
| 2503   | Layout 2 | `a0d789f6c185`  |
| 2498   | Layout 2 | `a0d789f6c185`  |
| 2492   | Layout 2 | `a0d789f6c185`  |
| 2487   | Layout 2 | `a0d789f6c185`  |
| 2480   | Layout 2 | `a0d789f6c185`  |
| 2474   | Layout 2 | `a0d789f6c185`  |
| 2468   | Layout 2 | `a0d789f6c185`  |
| 2460   | Layout 2 | `a0d789f6c185`  |
| 2453   | Layout 2 | `a0d789f6c185`  |
| 2444   | Layout 2 | `a0d789f6c185`  |
| 2438   | Layout 2 | `a0d789f6c185`  |
| 2434   | Layout 2 | `a0d789f6c185`  |
| 2429   | Layout 2 | `a0d789f6c185`  |
| 2421   | Layout 2 | `a0d789f6c185`  |
| 2414   | Layout 2 | `a0d789f6c185`  |
| 2407   | Layout 2 | `a0d789f6c185`  |
| 2401   | Layout 2 | `a0d789f6c185`  |
| 2397   | Layout 2 | `a0d789f6c185`  |
| 2393   | Layout 2 | `a0d789f6c185`  |
| 2384   | Layout 2 | `a0d789f6c185`  |
| 2378   | Layout 2 | `a0d789f6c185`  |
| 2372   | Layout 2 | `a0d789f6c185`  |
| 2358   | Layout 2 | `a0d789f6c185`  |
| 2352   | Layout 2 | `a0d789f6c185`  |
| 2347   | Layout 2 | `a0d789f6c185`  |
| 2343   | Layout 2 | `a0d789f6c185`  |
| 2335   | Layout 2 | `a0d789f6c185`  |
| 2327   | Layout 2 | `a0d789f6c185`  |
| 2324   | Layout 2 | `a0d789f6c185`  |
| 2319   | Layout 2 | `a0d789f6c185`  |
| 2313   | Layout 2 | `a0d789f6c185`  |
| 2308   | Layout 2 | `a0d789f6c185`  |
| 2302   | Layout 2 | `a0d789f6c185`  |
| 2295   | Layout 2 | `a0d789f6c185`  |
| 2290   | Layout 2 | `a0d789f6c185`  |
| 2284   | Layout 2 | `a0d789f6c185`  |
| 2276   | Layout 2 | `a0d789f6c185`  |
| 2269   | Layout 2 | `a0d789f6c185`  |
| 2259   | Layout 2 | `a0d789f6c185`  |
| 2250   | Layout 2 | `a0d789f6c185`  |
| 2243   | Layout 2 | `a0d789f6c185`  |
| 2235   | Layout 2 | `a0d789f6c185`  |
| 2229   | Layout 2 | `a0d789f6c185`  |
| 2224   | Layout 2 | `a0d789f6c185`  |
| 2218   | Layout 2 | `a0d789f6c185`  |
| 2215   | Layout 2 | `a0d789f6c185`  |
| 2207   | Layout 2 | `a0d789f6c185`  |
| 2203   | Layout 2 | `a0d789f6c185`  |
| 2196   | Layout 2 | `a0d789f6c185`  |
| 2192   | Layout 2 | `a0d789f6c185`  |
| 2189   | Layout 2 | `a0d789f6c185`  |
| 2183   | Layout 2 | `a0d789f6c185`  |
| 2179   | Layout 2 | `a0d789f6c185`  |
| 2171   | Layout 2 | `a0d789f6c185`  |
| 2163   | Layout 2 | `a0d789f6c185`  |
| 2156   | Layout 2 | `a0d789f6c185`  |
| 2151   | Layout 2 | `a0d789f6c185`  |
| 2147   | Layout 2 | `a0d789f6c185`  |
| 2142   | Layout 2 | `a0d789f6c185`  |
| 2138   | Layout 2 | `a0d789f6c185`  |
| 2134   | Layout 2 | `a0d789f6c185`  |
| 2130   | Layout 2 | `a0d789f6c185`  |
| 2122   | Layout 2 | `a0d789f6c185`  |
| 2107   | Layout 2 | `a0d789f6c185`  |
| 2098   | Layout 2 | `a0d789f6c185`  |
| 2089   | Layout 2 | `a0d789f6c185`  |
| 2081   | Layout 2 | `a0d789f6c185`  |
| 2073   | Layout 2 | `a0d789f6c185`  |
| 2067   | Layout 2 | `a0d789f6c185`  |
| 2063   | Layout 2 | `a0d789f6c185`  |
| 2059   | Layout 2 | `a0d789f6c185`  |
| 2052   | Layout 2 | `a0d789f6c185`  |
| 2044   | Layout 2 | `a0d789f6c185`  |
| 2039   | Layout 2 | `a0d789f6c185`  |
| 2032   | Layout 2 | `a0d789f6c185`  |
| 2025   | Layout 2 | `a0d789f6c185`  |
| 2011   | Layout 2 | `a0d789f6c185`  |
| 2005   | Layout 2 | `a0d789f6c185`  |
| 2000   | Layout 2 | `a0d789f6c185`  |
| 1996   | Layout 2 | `a0d789f6c185`  |
| 1991   | Layout 2 | `a0d789f6c185`  |
| 1985   | Layout 2 | `a0d789f6c185`  |
| 1980   | Layout 2 | `a0d789f6c185`  |
| 1969   | Layout 2 | `a0d789f6c185`  |
| 1964   | Layout 2 | `a0d789f6c185`  |
| 1958   | Layout 2 | `a0d789f6c185`  |
| 1950   | Layout 2 | `a0d789f6c185`  |
| 1945   | Layout 2 | `a0d789f6c185`  |
| 1937   | Layout 2 | `a0d789f6c185`  |
| 1933   | Layout 2 | `a0d789f6c185`  |
| 1927   | Layout 2 | `a0d789f6c185`  |
| 1921   | Layout 2 | `a0d789f6c185`  |
| 1914   | Layout 2 | `a0d789f6c185`  |
| 1908   | Layout 2 | `a0d789f6c185`  |
| 1897   | Layout 2 | `a0d789f6c185`  |
| 1892   | Layout 2 | `a0d789f6c185`  |
| 1886   | Layout 2 | `a0d789f6c185`  |
| 1881   | Layout 2 | `a0d789f6c185`  |
| 1871   | Layout 2 | `a0d789f6c185`  |
| 1866   | Layout 2 | `a0d789f6c185`  |
| 1862   | Layout 2 | `a0d789f6c185`  |
| 1854   | Layout 2 | `a0d789f6c185`  |
| 1846   | Layout 2 | `a0d789f6c185`  |
| 1838   | Layout 2 | `a0d789f6c185`  |
| 1832   | Layout 2 | `a0d789f6c185`  |
| 1826   | Layout 2 | `a0d789f6c185`  |
| 1822   | Layout 2 | `a0d789f6c185`  |
| 1818   | Layout 2 | `a0d789f6c185`  |
| 1804   | Layout 2 | `a0d789f6c185`  |
| 1794   | Layout 2 | `a0d789f6c185`  |
| 1790   | Layout 2 | `a0d789f6c185`  |
| 1784   | Layout 2 | `a0d789f6c185`  |
| 1774   | Layout 2 | `a0d789f6c185`  |
| 1771   | Layout 2 | `a0d789f6c185`  |
| 1762   | Layout 2 | `a0d789f6c185`  |
| 1759   | Layout 2 | `a0d789f6c185`  |
| 1754   | Layout 2 | `a0d789f6c185`  |
| 1749   | Layout 2 | `a0d789f6c185`  |
| 1743   | Layout 2 | `a0d789f6c185`  |
| 1737   | Layout 2 | `a0d789f6c185`  |
| 1731   | Layout 2 | `a0d789f6c185`  |
| 1725   | Layout 2 | `a0d789f6c185`  |
| 1717   | Layout 2 | `a0d789f6c185`  |
| 1710   | Layout 2 | `a0d789f6c185`  |
| 1704   | Layout 2 | `a0d789f6c185`  |
| 1698   | Layout 2 | `a0d789f6c185`  |
| 1690   | Layout 2 | `a0d789f6c185`  |
| 1685   | Layout 2 | `a0d789f6c185`  |
| 1680   | Layout 2 | `a0d789f6c185`  |
| 1674   | Layout 2 | `a0d789f6c185`  |
| 1668   | Layout 2 | `a0d789f6c185`  |
| 1659   | Layout 2 | `a0d789f6c185`  |
| 1649   | Layout 2 | `a0d789f6c185`  |
| 1642   | Layout 2 | `a0d789f6c185`  |
| 1636   | Layout 2 | `a0d789f6c185`  |
| 1628   | Layout 2 | `a0d789f6c185`  |
| 1622   | Layout 2 | `a0d789f6c185`  |
| 1614   | Layout 2 | `a0d789f6c185`  |
| 1608   | Layout 2 | `a0d789f6c185`  |
| 1602   | Layout 2 | `a0d789f6c185`  |
| 1598   | Layout 2 | `a0d789f6c185`  |
| 1594   | Layout 2 | `a0d789f6c185`  |
| 1590   | Layout 2 | `a0d789f6c185`  |
| 1587   | Layout 2 | `a0d789f6c185`  |
| 1584   | Layout 2 | `a0d789f6c185`  |
| 1579   | Layout 2 | `a0d789f6c185`  |
| 1572   | Layout 2 | `a0d789f6c185`  |
| 1565   | Layout 2 | `a0d789f6c185`  |
| 1559   | Layout 2 | `a0d789f6c185`  |
| 1554   | Layout 2 | `a0d789f6c185`  |
| 1547   | Layout 2 | `a0d789f6c185`  |
| 1537   | Layout 2 | `a0d789f6c185`  |
| 1529   | Layout 2 | `a0d789f6c185`  |
| 1524   | Layout 2 | `a0d789f6c185`  |
| 1519   | Layout 2 | `a0d789f6c185`  |
| 1509   | Layout 2 | `a0d789f6c185`  |
| 1506   | Layout 2 | `a0d789f6c185`  |
| 1504   | Layout 2 | `a0d789f6c185`  |
| 1500   | Layout 2 | `a0d789f6c185`  |
| 1493   | Layout 2 | `a0d789f6c185`  |
| 1489   | Layout 2 | `a0d789f6c185`  |
| 1485   | Layout 2 | `a0d789f6c185`  |
| 1481   | Layout 2 | `a0d789f6c185`  |
| 1474   | Layout 2 | `a0d789f6c185`  |
| 1466   | Layout 2 | `a0d789f6c185`  |
| 1462   | Layout 2 | `a0d789f6c185`  |
| 1459   | Layout 2 | `a0d789f6c185`  |
| 1453   | Layout 2 | `a0d789f6c185`  |
| 1450   | Layout 2 | `a0d789f6c185`  |
| 1445   | Layout 2 | `a0d789f6c185`  |
| 1439   | Layout 2 | `a0d789f6c185`  |
| 1433   | Layout 2 | `a0d789f6c185`  |
| 1430   | Layout 2 | `a0d789f6c185`  |
| 1426   | Layout 2 | `a0d789f6c185`  |
| 1421   | Layout 2 | `a0d789f6c185`  |
| 1417   | Layout 2 | `a0d789f6c185`  |
| 1416   | Layout 2 | `a0d789f6c185`  |
| 1409   | Layout 2 | `a0d789f6c185`  |
| 1405   | Layout 2 | `a0d789f6c185`  |
| 1401   | Layout 2 | `a0d789f6c185`  |
| 1396   | Layout 2 | `a0d789f6c185`  |
| 1391   | Layout 2 | `a0d789f6c185`  |
| 1390   | Layout 2 | `a0d789f6c185`  |
| 1386   | Layout 2 | `a0d789f6c185`  |
| 1381   | Layout 2 | `a0d789f6c185`  |
| 1379   | Layout 2 | `a0d789f6c185`  |
| 1372   | Layout 2 | `a0d789f6c185`  |
| 1366   | Layout 2 | `a0d789f6c185`  |
| 1364   | Layout 2 | `a0d789f6c185`  |
| 1363   | Layout 2 | `a0d789f6c185`  |
| 1360   | Layout 2 | `a0d789f6c185`  |
| 1358   | Layout 2 | `a0d789f6c185`  |
| 1355   | Layout 2 | `a0d789f6c185`  |
| 1351   | Layout 2 | `a0d789f6c185`  |
| 1348   | Layout 2 | `a0d789f6c185`  |
| 1346   | Layout 2 | `a0d789f6c185`  |
| 1341   | Layout 1 | `a0d789f6c185`  |
| 1340   | Layout 1 | `a0d789f6c185`  |
| 1338   | Layout 1 | `a0d789f6c185`  |
| 1335   | Layout 1 | `a0d789f6c185`  |
| 1333   | Layout 1 | `a0d789f6c185`  |
| 1329   | Layout 1 | `a0d789f6c185`  |
| 1327   | Layout 1 | `a0d789f6c185`  |
| 1324   | Layout 1 | `a0d789f6c185`  |
| 1321   | Layout 1 | `a0d789f6c185`  |
| 1319   | Layout 1 | `a0d789f6c185`  |
| 1318   | Layout 1 | `a0d789f6c185`  |
| 1316   | Layout 1 | `a0d789f6c185`  |
| 1313   | Layout 1 | `a0d789f6c185`  |
| 1311   | Layout 1 | `a0d789f6c185`  |
| 1309   | Layout 1 | `a0d789f6c185`  |
| 1304   | Layout 1 | `a0d789f6c185`  |
| 1292   | Layout 1 | `a0d789f6c185`  |
| 1286   | Layout 1 | `a0d789f6c185`  |
| 1280   | Layout 1 | `a0d789f6c185`  |
| 1276   | Layout 1 | `a0d789f6c185`  |
| 1267   | No file  | `a0d789f6c185`  |
| 1261   | No file  | `a0d789f6c185`  |
| 1256   | No file  | `a0d789f6c185`  |
| 1250   | No file  | `a0d789f6c185`  |
| 1246   | No file  | `a0d789f6c185`  |
| 1239   | No file  | `a0d789f6c185`  |
| 1230   | No file  | `a0d789f6c185`  |
| 1226   | No file  | `a0d789f6c185`  |
| 1220   | No file  | `a0d789f6c185`  |
| 1217   | No file  | `a0d789f6c185`  |
| 1211   | No file  | `a0d789f6c185`  |
| 1210   | No file  | `a0d789f6c185`  |
| 1208   | No file  | `a0d789f6c185`  |
| 1203   | No file  | `a0d789f6c185`  |
| 1197   | No file  | `a0d789f6c185`  |
| 1194   | No file  | `a0d789f6c185`  |
| 1192   | No file  | `a0d789f6c185`  |
| 1187   | No file  | `a0d789f6c185`  |
| 1183   | No file  | `a0d789f6c185`  |
| 1177   | No file  | `a0d789f6c185`  |
| 1173   | No file  | `a0d789f6c185`  |
| 1167   | No file  | `a0d789f6c185`  |
| 1164   | No file  | `a0d789f6c185`  |
| 1156   | No file  | `a0d789f6c185`  |
| 1149   | No file  | `a0d789f6c185`  |
| 1144   | No file  | `a0d789f6c185`  |
| 1137   | No file  | `a0d789f6c185`  |
| 1132   | No file  | `a0d789f6c185`  |
| 1127   | No file  | `a0d789f6c185`  |
| 1122   | No file  | `a0d789f6c185`  |
| 1118   | No file  | `a0d789f6c185`  |
| 1114   | No file  | `a0d789f6c185`  |
| 1109   | No file  | `a0d789f6c185`  |
| 1102   | No file  | `a0d789f6c185`  |
| 1096   | No file  | `a0d789f6c185`  |
| 1088   | No file  | `a0d789f6c185`  |
| 1081   | No file  | `a0d789f6c185`  |
| 1076   | No file  | `a0d789f6c185`  |
| 1069   | No file  | `a0d789f6c185`  |
| 1064   | No file  | `a0d789f6c185`  |
| 1058   | No file  | `a0d789f6c185`  |
| 1051   | No file  | `a0d789f6c185`  |
| 1044   | No file  | `a0d789f6c185`  |
| 1036   | No file  | `a0d789f6c185`  |
| 1026   | No file  | `a0d789f6c185`  |
| 1016   | No file  | `a0d789f6c185`  |
| 1009   | No file  | `a0d789f6c185`  |
| 1005   | No file  | `a0d789f6c185`  |
| 1000   | No file  | `a0d789f6c185`  |
| 998    | No file  | `a0d789f6c185`  |
| 990    | No file  | `a0d789f6c185`  |
| 979    | No file  | `a0d789f6c185`  |
| 972    | No file  | `a0d789f6c185`  |
| 963    | No file  | `a0d789f6c185`  |
| 955    | No file  | `a0d789f6c185`  |
| 946    | No file  | `a0d789f6c185`  |
| 938    | No file  | `a0d789f6c185`  |
| 927    | No file  | `a0d789f6c185`  |
| 911    | No file  | `a0d789f6c185`  |
| 904    | No file  | `a0d789f6c185`  |
| 899    | No file  | `a0d789f6c185`  |
| 894    | No file  | `a0d789f6c185`  |
| 885    | No file  | `a0d789f6c185`  |
| 879    | No file  | `a0d789f6c185`  |
| 872    | No file  | `a0d789f6c185`  |
| 864    | No file  | `a0d789f6c185`  |
| 855    | No file  | `a0d789f6c185`  |
| 853    | No file  | `a0d789f6c185`  |
| 845    | No file  | `a0d789f6c185`  |
| 837    | No file  | `a0d789f6c185`  |
| 829    | No file  | `a0d789f6c185`  |
| 822    | No file  | `a0d789f6c185`  |
| 814    | No file  | `a0d789f6c185`  |
| 805    | No file  | `a0d789f6c185`  |
| 794    | No file  | `a0d789f6c185`  |
| 787    | No file  | `a0d789f6c185`  |
| 780    | No file  | `a0d789f6c185`  |
| 771    | No file  | `a0d789f6c185`  |
| 760    | No file  | `a0d789f6c185`  |
| 748    | No file  | `a0d789f6c185`  |
| 741    | No file  | `a0d789f6c185`  |
| 736    | No file  | `a0d789f6c185`  |
| 731    | No file  | `a0d789f6c185`  |
| 723    | No file  | `a0d789f6c185`  |
| 711    | No file  | `a0d789f6c185`  |
| 707    | No file  | `a0d789f6c185`  |
| 697    | No file  | `a0d789f6c185`  |
| 689    | No file  | `a0d789f6c185`  |
| 683    | No file  | `a0d789f6c185`  |
| 678    | No file  | `a0d789f6c185`  |
| 670    | No file  | `a0d789f6c185`  |
| 661    | No file  | `a0d789f6c185`  |
| 656    | No file  | `a0d789f6c185`  |
| 652    | No file  | `a0d789f6c185`  |
| 643    | No file  | `a0d789f6c185`  |
| 637    | No file  | `a0d789f6c185`  |
| 630    | No file  | `a0d789f6c185`  |
| 627    | No file  | `a0d789f6c185`  |
| 621    | No file  | `a0d789f6c185`  |
| 617    | No file  | `a0d789f6c185`  |
| 615    | No file  | `a0d789f6c185`  |
| 606    | No file  | `a0d789f6c185`  |
| 599    | No file  | `a0d789f6c185`  |
| 592    | No file  | `a0d789f6c185`  |
| 586    | No file  | `a0d789f6c185`  |
| 577    | No file  | `a0d789f6c185`  |
| 569    | No file  | `a0d789f6c185`  |
| 561    | No file  | `a0d789f6c185`  |
| 554    | No file  | `a0d789f6c185`  |
| 542    | No file  | `a0d789f6c185`  |
| 532    | No file  | `a0d789f6c185`  |
| 531    | No file  | `a0d789f6c185`  |
| 526    | No file  | `a0d789f6c185`  |
| 521    | No file  | `a0d789f6c185`  |
| 517    | No file  | `a0d789f6c185`  |
| 510    | No file  | `a0d789f6c185`  |
| 508    | No file  | `a0d789f6c185`  |
| 504    | No file  | `a0d789f6c185`  |
| 497    | No file  | `a0d789f6c185`  |
| 491    | No file  | `a0d789f6c185`  |
| 485    | No file  | `a0d789f6c185`  |
| 478    | No file  | `a0d789f6c185`  |
| 472    | No file  | `a0d789f6c185`  |
| 466    | No file  | `a0d789f6c185`  |
| 457    | No file  | `a0d789f6c185`  |
| 452    | No file  | `a0d789f6c185`  |
| 449    | No file  | `a0d789f6c185`  |
| 435    | No file  | `a0d789f6c185`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                 |
| ---------------------------- | -------- | -------------------------------------------------------------------- |
| `guildbossoffset.dbss`       | Optional | `character_key -> (offset, size)` of every row; the main file can be walked without it |
| `characterstaticoffset.dbss` | Optional | Tells which keys have a [`characterstatic.dbss`](characterstatic_dbss.md) row, for the key link |
| `languagedata_en.loc`        | Optional | Character names (LOC type 6)                                         |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, its copy and the key of the offset file to
u32.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (21 bytes)

| Offset  | Type | Field             | Notes                                                       |
| ------- | ---- | ----------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | character_key     | Boss character; has a `characterstatic.dbss` row (client 3474) |
| `+0x04` | u8   | is_linked         | `1`. The offset file points here. See Field Names           |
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
| `+0x04` | u32  | offset        | Row start + 4, at `is_linked`                           |
| `+0x08` | u32  | size          | The row without its leading `character_key`: always `17` |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`.

## Layout 2

The character keys are u16, so a row is 17 bytes. An offset row's `offset`
points 2 bytes into its row, and its `size` is `15`.

### Row (17 bytes)

| Offset  | Type | Field             | Notes                                                       |
| ------- | ---- | ----------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u8   | is_linked | |
| `+0x03` | u16  | character_key_dup | |
| `+0x05` | i32  | skill_point_exp | |
| `+0x09` | i64  | guild_money | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                   |
| ------- | ---- | ------------- | ------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 1

The row starts at `is_linked` and has one character key. An offset row's
`offset` points at the row start. Only the Row differs from Layout 2.

### Row (15 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u8   | is_linked       |       |
| `+0x01` | u16  | character_key   |       |
| `+0x03` | i32  | skill_point_exp |       |
| `+0x07` | i64  | guild_money     |       |

## Field Names

The names follow the `GuildBoss_Table` sheet of the version 1784 server
datasheets, columns `CharacterKey`, `SkillPointExp` and `GuildMoney`. Its
one row, `23014`, `100000`, `100000000`, matches the file on clients 1784
and 3474 (1 of 1 keys, both values). The `GuildBoss_Table` of the version
519 server emulator holds the same row.

The game code of client 1784 reads `SkillPointExp` as a 32-bit integer and
`GuildMoney` as a 64-bit one, so `skill_point_exp` is an `i32` and
`guild_money` an `i64`. The 2016 client's debug symbols have no guild boss
static status.

`is_linked` is my name, no source has one. The sheet loader leaves the byte `0`, and
a later step sets it to `1` once it has found the character and checked that it
is a monster. The file is written after that step, so it always holds `1`.

## Notes

- Client 1784 has the same 21-byte file, byte for byte.
- The same `key | is_linked | character key` head starts the rows of
  [`fieldboss.dbss`](fieldboss_dbss.md) and
  [`weatheractor.dbss`](weatheractor_dbss.md), and their own link steps set the
  byte the same way.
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
