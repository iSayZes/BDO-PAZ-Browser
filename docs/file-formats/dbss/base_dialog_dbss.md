# `base_dialog.dbss` Format

## Purpose

Stores a short base record for every NPC dialog in `detail_dialog.dbss`: the Korean display name the dialog shows for the character, and a list of short Korean lines. The lines are ambient chatter that the client shows in a speech bubble over the NPC's head (a pilgrim saying `아이고. 배야.` ("Ouch, my stomach.")).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes     | Records            | Row bytes                |
| ------ | -------------- | ------------------------ | --------- | ------------------ | ------------------------ |
| 3      | 3561 and later | `base_dialog.dbss`       | 2,326,310 | 60,028 Base Record | 25 to 523, 39 on average |
| 3      | 3561 and later | `base_dialogoffset.dbss` | 960,468   | 60,028 Index Row   | 16                       |
| 2      | 1504 to 3537   | `base_dialog.dbss`       | 2,085,871 | 60,017 Base Record | 21 to 519, 35 on average |
| 2      | 1504 to 3537   | `base_dialogoffset.dbss` | 720,224   | 60,017 Index Row   | 12                       |
| 1      | 1230 to 1500   | `base_dialog.dbss`       | 1,273,370 | 33,180 Base Record | 20 to 518, 38 on average |
| 1      | 1230 to 1500   | `base_dialogoffset.dbss` | 398,180   | 33,180 Index Row   | 12                       |

| Layout | File                     | Known                | Unknown    |
| ------ | ------------------------ | -------------------- | ---------- |
| 3      | `base_dialog.dbss`       | 2,326,310 B (100.0%) | 0 B (0.0%) |
| 3      | `base_dialogoffset.dbss` | 960,468 B (100.0%)   | 0 B (0.0%) |
| 2      | `base_dialog.dbss`       | 2,085,871 B (100.0%) | 0 B (0.0%) |
| 2      | `base_dialogoffset.dbss` | 720,224 B (100.0%)   | 0 B (0.0%) |
| 1      | `base_dialog.dbss`       | 1,273,370 B (100.0%) | 0 B (0.0%) |
| 1      | `base_dialogoffset.dbss` | 398,180 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `0478f2b2a635`  |
| 3561   | Layout 3 | `0478f2b2a635`  |
| 3537   | Layout 2 | `0478f2b2a635`  |
| 3483   | Layout 2 | `0478f2b2a635`  |
| 3482   | Layout 2 | `0478f2b2a635`  |
| 3474   | Layout 2 | `0478f2b2a635`  |
| 3473   | Layout 2 | `0478f2b2a635`  |
| 3464   | Layout 2 | `0478f2b2a635`  |
| 3458   | Layout 2 | `0478f2b2a635`  |
| 3454   | Layout 2 | `0478f2b2a635`  |
| 3444   | Layout 2 | `0478f2b2a635`  |
| 3435   | Layout 2 | `0478f2b2a635`  |
| 3426   | Layout 2 | `0478f2b2a635`  |
| 3418   | Layout 2 | `0478f2b2a635`  |
| 3412   | Layout 2 | `0478f2b2a635`  |
| 3402   | Layout 2 | `0478f2b2a635`  |
| 3396   | Layout 2 | `0478f2b2a635`  |
| 3387   | Layout 2 | `0478f2b2a635`  |
| 3381   | Layout 2 | `0478f2b2a635`  |
| 3373   | Layout 2 | `0478f2b2a635`  |
| 3364   | Layout 2 | `0478f2b2a635`  |
| 3356   | Layout 2 | `0478f2b2a635`  |
| 3349   | Layout 2 | `0478f2b2a635`  |
| 3342   | Layout 2 | `0478f2b2a635`  |
| 3335   | Layout 2 | `0478f2b2a635`  |
| 3326   | Layout 2 | `0478f2b2a635`  |
| 3321   | Layout 2 | `0478f2b2a635`  |
| 3314   | Layout 2 | `0478f2b2a635`  |
| 3303   | Layout 2 | `0478f2b2a635`  |
| 3302   | Layout 2 | `0478f2b2a635`  |
| 3293   | Layout 2 | `0478f2b2a635`  |
| 3283   | Layout 2 | `0478f2b2a635`  |
| 3275   | Layout 2 | `0478f2b2a635`  |
| 3267   | Layout 2 | `0478f2b2a635`  |
| 3258   | Layout 2 | `0478f2b2a635`  |
| 3251   | Layout 2 | `0478f2b2a635`  |
| 3242   | Layout 2 | `0478f2b2a635`  |
| 3235   | Layout 2 | `0478f2b2a635`  |
| 3229   | Layout 2 | `0478f2b2a635`  |
| 3212   | Layout 2 | `0478f2b2a635`  |
| 3203   | Layout 2 | `0478f2b2a635`  |
| 3193   | Layout 2 | `0478f2b2a635`  |
| 3186   | Layout 2 | `0478f2b2a635`  |
| 3177   | Layout 2 | `0478f2b2a635`  |
| 3169   | Layout 2 | `0478f2b2a635`  |
| 3158   | Layout 2 | `0478f2b2a635`  |
| 3151   | Layout 2 | `0478f2b2a635`  |
| 3144   | Layout 2 | `0478f2b2a635`  |
| 3133   | Layout 2 | `0478f2b2a635`  |
| 3125   | Layout 2 | `0478f2b2a635`  |
| 3118   | Layout 2 | `0478f2b2a635`  |
| 3111   | Layout 2 | `0478f2b2a635`  |
| 3103   | Layout 2 | `0478f2b2a635`  |
| 3095   | Layout 2 | `0478f2b2a635`  |
| 3086   | Layout 2 | `0478f2b2a635`  |
| 3072   | Layout 2 | `0478f2b2a635`  |
| 3062   | Layout 2 | `0478f2b2a635`  |
| 3052   | Layout 2 | `0478f2b2a635`  |
| 3045   | Layout 2 | `0478f2b2a635`  |
| 3037   | Layout 2 | `0478f2b2a635`  |
| 3030   | Layout 2 | `0478f2b2a635`  |
| 3021   | Layout 2 | `0478f2b2a635`  |
| 3012   | Layout 2 | `0478f2b2a635`  |
| 3002   | Layout 2 | `0478f2b2a635`  |
| 2995   | Layout 2 | `0478f2b2a635`  |
| 2987   | Layout 2 | `0478f2b2a635`  |
| 2978   | Layout 2 | `0478f2b2a635`  |
| 2970   | Layout 2 | `0478f2b2a635`  |
| 2959   | Layout 2 | `0478f2b2a635`  |
| 2951   | Layout 2 | `0478f2b2a635`  |
| 2942   | Layout 2 | `0478f2b2a635`  |
| 2935   | Layout 2 | `0478f2b2a635`  |
| 2932   | Layout 2 | `0478f2b2a635`  |
| 2923   | Layout 2 | `0478f2b2a635`  |
| 2919   | Layout 2 | `0478f2b2a635`  |
| 2907   | Layout 2 | `0478f2b2a635`  |
| 2900   | Layout 2 | `0478f2b2a635`  |
| 2891   | Layout 2 | `0478f2b2a635`  |
| 2882   | Layout 2 | `0478f2b2a635`  |
| 2872   | Layout 2 | `0478f2b2a635`  |
| 2863   | Layout 2 | `0478f2b2a635`  |
| 2855   | Layout 2 | `0478f2b2a635`  |
| 2849   | Layout 2 | `0478f2b2a635`  |
| 2844   | Layout 2 | `0478f2b2a635`  |
| 2834   | Layout 2 | `0478f2b2a635`  |
| 2825   | Layout 2 | `0478f2b2a635`  |
| 2819   | Layout 2 | `0478f2b2a635`  |
| 2811   | Layout 2 | `0478f2b2a635`  |
| 2803   | Layout 2 | `0478f2b2a635`  |
| 2794   | Layout 2 | `0478f2b2a635`  |
| 2783   | Layout 2 | `0478f2b2a635`  |
| 2774   | Layout 2 | `0478f2b2a635`  |
| 2765   | Layout 2 | `0478f2b2a635`  |
| 2756   | Layout 2 | `0478f2b2a635`  |
| 2750   | Layout 2 | `0478f2b2a635`  |
| 2743   | Layout 2 | `0478f2b2a635`  |
| 2736   | Layout 2 | `0478f2b2a635`  |
| 2726   | Layout 2 | `0478f2b2a635`  |
| 2717   | Layout 2 | `0478f2b2a635`  |
| 2709   | Layout 2 | `0478f2b2a635`  |
| 2703   | Layout 2 | `0478f2b2a635`  |
| 2695   | Layout 2 | `0478f2b2a635`  |
| 2684   | Layout 2 | `0478f2b2a635`  |
| 2672   | Layout 2 | `0478f2b2a635`  |
| 2665   | Layout 2 | `0478f2b2a635`  |
| 2657   | Layout 2 | `0478f2b2a635`  |
| 2649   | Layout 2 | `0478f2b2a635`  |
| 2644   | Layout 2 | `0478f2b2a635`  |
| 2637   | Layout 2 | `0478f2b2a635`  |
| 2629   | Layout 2 | `0478f2b2a635`  |
| 2619   | Layout 2 | `0478f2b2a635`  |
| 2612   | Layout 2 | `0478f2b2a635`  |
| 2606   | Layout 2 | `0478f2b2a635`  |
| 2602   | Layout 2 | `0478f2b2a635`  |
| 2601   | Layout 2 | `0478f2b2a635`  |
| 2592   | Layout 2 | `0478f2b2a635`  |
| 2583   | Layout 2 | `0478f2b2a635`  |
| 2575   | Layout 2 | `0478f2b2a635`  |
| 2567   | Layout 2 | `0478f2b2a635`  |
| 2560   | Layout 2 | `0478f2b2a635`  |
| 2553   | Layout 2 | `0478f2b2a635`  |
| 2545   | Layout 2 | `0478f2b2a635`  |
| 2538   | Layout 2 | `0478f2b2a635`  |
| 2529   | Layout 2 | `0478f2b2a635`  |
| 2519   | Layout 2 | `0478f2b2a635`  |
| 2513   | Layout 2 | `0478f2b2a635`  |
| 2510   | Layout 2 | `0478f2b2a635`  |
| 2507   | Layout 2 | `0478f2b2a635`  |
| 2503   | Layout 2 | `0478f2b2a635`  |
| 2498   | Layout 2 | `0478f2b2a635`  |
| 2492   | Layout 2 | `0478f2b2a635`  |
| 2487   | Layout 2 | `0478f2b2a635`  |
| 2480   | Layout 2 | `0478f2b2a635`  |
| 2474   | Layout 2 | `0478f2b2a635`  |
| 2468   | Layout 2 | `0478f2b2a635`  |
| 2460   | Layout 2 | `0478f2b2a635`  |
| 2453   | Layout 2 | `0478f2b2a635`  |
| 2444   | Layout 2 | `0478f2b2a635`  |
| 2438   | Layout 2 | `0478f2b2a635`  |
| 2434   | Layout 2 | `0478f2b2a635`  |
| 2429   | Layout 2 | `0478f2b2a635`  |
| 2421   | Layout 2 | `0478f2b2a635`  |
| 2414   | Layout 2 | `0478f2b2a635`  |
| 2407   | Layout 2 | `0478f2b2a635`  |
| 2401   | Layout 2 | `0478f2b2a635`  |
| 2397   | Layout 2 | `0478f2b2a635`  |
| 2393   | Layout 2 | `0478f2b2a635`  |
| 2384   | Layout 2 | `0478f2b2a635`  |
| 2378   | Layout 2 | `0478f2b2a635`  |
| 2372   | Layout 2 | `0478f2b2a635`  |
| 2358   | Layout 2 | `0478f2b2a635`  |
| 2352   | Layout 2 | `0478f2b2a635`  |
| 2347   | Layout 2 | `0478f2b2a635`  |
| 2343   | Layout 2 | `0478f2b2a635`  |
| 2335   | Layout 2 | `0478f2b2a635`  |
| 2327   | Layout 2 | `0478f2b2a635`  |
| 2324   | Layout 2 | `0478f2b2a635`  |
| 2319   | Layout 2 | `0478f2b2a635`  |
| 2313   | Layout 2 | `0478f2b2a635`  |
| 2308   | Layout 2 | `0478f2b2a635`  |
| 2302   | Layout 2 | `0478f2b2a635`  |
| 2295   | Layout 2 | `0478f2b2a635`  |
| 2290   | Layout 2 | `0478f2b2a635`  |
| 2284   | Layout 2 | `0478f2b2a635`  |
| 2276   | Layout 2 | `0478f2b2a635`  |
| 2269   | Layout 2 | `0478f2b2a635`  |
| 2259   | Layout 2 | `0478f2b2a635`  |
| 2250   | Layout 2 | `0478f2b2a635`  |
| 2243   | Layout 2 | `0478f2b2a635`  |
| 2235   | Layout 2 | `0478f2b2a635`  |
| 2229   | Layout 2 | `0478f2b2a635`  |
| 2224   | Layout 2 | `0478f2b2a635`  |
| 2218   | Layout 2 | `0478f2b2a635`  |
| 2215   | Layout 2 | `0478f2b2a635`  |
| 2207   | Layout 2 | `0478f2b2a635`  |
| 2203   | Layout 2 | `0478f2b2a635`  |
| 2196   | Layout 2 | `0478f2b2a635`  |
| 2192   | Layout 2 | `0478f2b2a635`  |
| 2189   | Layout 2 | `0478f2b2a635`  |
| 2183   | Layout 2 | `0478f2b2a635`  |
| 2179   | Layout 2 | `0478f2b2a635`  |
| 2171   | Layout 2 | `0478f2b2a635`  |
| 2163   | Layout 2 | `0478f2b2a635`  |
| 2156   | Layout 2 | `0478f2b2a635`  |
| 2151   | Layout 2 | `0478f2b2a635`  |
| 2147   | Layout 2 | `0478f2b2a635`  |
| 2142   | Layout 2 | `0478f2b2a635`  |
| 2138   | Layout 2 | `0478f2b2a635`  |
| 2134   | Layout 2 | `0478f2b2a635`  |
| 2130   | Layout 2 | `0478f2b2a635`  |
| 2122   | Layout 2 | `0478f2b2a635`  |
| 2107   | Layout 2 | `0478f2b2a635`  |
| 2098   | Layout 2 | `0478f2b2a635`  |
| 2089   | Layout 2 | `0478f2b2a635`  |
| 2081   | Layout 2 | `0478f2b2a635`  |
| 2073   | Layout 2 | `0478f2b2a635`  |
| 2067   | Layout 2 | `0478f2b2a635`  |
| 2063   | Layout 2 | `0478f2b2a635`  |
| 2059   | Layout 2 | `0478f2b2a635`  |
| 2052   | Layout 2 | `0478f2b2a635`  |
| 2044   | Layout 2 | `0478f2b2a635`  |
| 2039   | Layout 2 | `0478f2b2a635`  |
| 2032   | Layout 2 | `0478f2b2a635`  |
| 2025   | Layout 2 | `0478f2b2a635`  |
| 2011   | Layout 2 | `0478f2b2a635`  |
| 2005   | Layout 2 | `0478f2b2a635`  |
| 2000   | Layout 2 | `0478f2b2a635`  |
| 1996   | Layout 2 | `0478f2b2a635`  |
| 1991   | Layout 2 | `0478f2b2a635`  |
| 1985   | Layout 2 | `0478f2b2a635`  |
| 1980   | Layout 2 | `0478f2b2a635`  |
| 1969   | Layout 2 | `0478f2b2a635`  |
| 1964   | Layout 2 | `0478f2b2a635`  |
| 1958   | Layout 2 | `0478f2b2a635`  |
| 1950   | Layout 2 | `0478f2b2a635`  |
| 1945   | Layout 2 | `0478f2b2a635`  |
| 1937   | Layout 2 | `0478f2b2a635`  |
| 1933   | Layout 2 | `0478f2b2a635`  |
| 1927   | Layout 2 | `0478f2b2a635`  |
| 1921   | Layout 2 | `0478f2b2a635`  |
| 1914   | Layout 2 | `0478f2b2a635`  |
| 1908   | Layout 2 | `0478f2b2a635`  |
| 1897   | Layout 2 | `0478f2b2a635`  |
| 1892   | Layout 2 | `0478f2b2a635`  |
| 1886   | Layout 2 | `0478f2b2a635`  |
| 1881   | Layout 2 | `0478f2b2a635`  |
| 1871   | Layout 2 | `0478f2b2a635`  |
| 1866   | Layout 2 | `0478f2b2a635`  |
| 1862   | Layout 2 | `0478f2b2a635`  |
| 1854   | Layout 2 | `0478f2b2a635`  |
| 1846   | Layout 2 | `0478f2b2a635`  |
| 1838   | Layout 2 | `0478f2b2a635`  |
| 1832   | Layout 2 | `0478f2b2a635`  |
| 1826   | Layout 2 | `0478f2b2a635`  |
| 1822   | Layout 2 | `0478f2b2a635`  |
| 1818   | Layout 2 | `0478f2b2a635`  |
| 1804   | Layout 2 | `0478f2b2a635`  |
| 1794   | Layout 2 | `0478f2b2a635`  |
| 1790   | Layout 2 | `0478f2b2a635`  |
| 1784   | Layout 2 | `0478f2b2a635`  |
| 1774   | Layout 2 | `0478f2b2a635`  |
| 1771   | Layout 2 | `0478f2b2a635`  |
| 1762   | Layout 2 | `0478f2b2a635`  |
| 1759   | Layout 2 | `0478f2b2a635`  |
| 1754   | Layout 2 | `0478f2b2a635`  |
| 1749   | Layout 2 | `0478f2b2a635`  |
| 1743   | Layout 2 | `0478f2b2a635`  |
| 1737   | Layout 2 | `0478f2b2a635`  |
| 1731   | Layout 2 | `0478f2b2a635`  |
| 1725   | Layout 2 | `0478f2b2a635`  |
| 1717   | Layout 2 | `0478f2b2a635`  |
| 1710   | Layout 2 | `0478f2b2a635`  |
| 1704   | Layout 2 | `0478f2b2a635`  |
| 1698   | Layout 2 | `0478f2b2a635`  |
| 1690   | Layout 2 | `0478f2b2a635`  |
| 1685   | Layout 2 | `0478f2b2a635`  |
| 1680   | Layout 2 | `0478f2b2a635`  |
| 1674   | Layout 2 | `0478f2b2a635`  |
| 1668   | Layout 2 | `0478f2b2a635`  |
| 1659   | Layout 2 | `0478f2b2a635`  |
| 1649   | Layout 2 | `0478f2b2a635`  |
| 1642   | Layout 2 | `0478f2b2a635`  |
| 1636   | Layout 2 | `0478f2b2a635`  |
| 1628   | Layout 2 | `0478f2b2a635`  |
| 1622   | Layout 2 | `0478f2b2a635`  |
| 1614   | Layout 2 | `0478f2b2a635`  |
| 1608   | Layout 2 | `0478f2b2a635`  |
| 1602   | Layout 2 | `0478f2b2a635`  |
| 1598   | Layout 2 | `0478f2b2a635`  |
| 1594   | Layout 2 | `0478f2b2a635`  |
| 1590   | Layout 2 | `0478f2b2a635`  |
| 1587   | Layout 2 | `0478f2b2a635`  |
| 1584   | Layout 2 | `0478f2b2a635`  |
| 1579   | Layout 2 | `0478f2b2a635`  |
| 1572   | Layout 2 | `0478f2b2a635`  |
| 1565   | Layout 2 | `0478f2b2a635`  |
| 1559   | Layout 2 | `0478f2b2a635`  |
| 1554   | Layout 2 | `0478f2b2a635`  |
| 1547   | Layout 2 | `0478f2b2a635`  |
| 1537   | Layout 2 | `0478f2b2a635`  |
| 1529   | Layout 2 | `0478f2b2a635`  |
| 1524   | Layout 2 | `0478f2b2a635`  |
| 1519   | Layout 2 | `0478f2b2a635`  |
| 1509   | Layout 2 | `0478f2b2a635`  |
| 1506   | Layout 2 | `0478f2b2a635`  |
| 1504   | Layout 2 | `0478f2b2a635`  |
| 1500   | Layout 1 | `0478f2b2a635`  |
| 1493   | Layout 1 | `0478f2b2a635`  |
| 1489   | Layout 1 | `0478f2b2a635`  |
| 1485   | Layout 1 | `0478f2b2a635`  |
| 1481   | Layout 1 | `0478f2b2a635`  |
| 1474   | Layout 1 | `0478f2b2a635`  |
| 1466   | Layout 1 | `0478f2b2a635`  |
| 1462   | Layout 1 | `0478f2b2a635`  |
| 1459   | Layout 1 | `0478f2b2a635`  |
| 1453   | Layout 1 | `0478f2b2a635`  |
| 1450   | Layout 1 | `0478f2b2a635`  |
| 1445   | Layout 1 | `0478f2b2a635`  |
| 1439   | Layout 1 | `0478f2b2a635`  |
| 1433   | Layout 1 | `0478f2b2a635`  |
| 1430   | Layout 1 | `0478f2b2a635`  |
| 1426   | Layout 1 | `0478f2b2a635`  |
| 1421   | Layout 1 | `0478f2b2a635`  |
| 1417   | Layout 1 | `0478f2b2a635`  |
| 1416   | Layout 1 | `0478f2b2a635`  |
| 1409   | Layout 1 | `0478f2b2a635`  |
| 1405   | Layout 1 | `0478f2b2a635`  |
| 1401   | Layout 1 | `0478f2b2a635`  |
| 1396   | Layout 1 | `0478f2b2a635`  |
| 1391   | Layout 1 | `0478f2b2a635`  |
| 1390   | Layout 1 | `0478f2b2a635`  |
| 1386   | Layout 1 | `0478f2b2a635`  |
| 1381   | Layout 1 | `0478f2b2a635`  |
| 1379   | Layout 1 | `0478f2b2a635`  |
| 1372   | Layout 1 | `0478f2b2a635`  |
| 1366   | Layout 1 | `0478f2b2a635`  |
| 1364   | Layout 1 | `0478f2b2a635`  |
| 1363   | Layout 1 | `0478f2b2a635`  |
| 1360   | Layout 1 | `0478f2b2a635`  |
| 1358   | Layout 1 | `0478f2b2a635`  |
| 1355   | Layout 1 | `0478f2b2a635`  |
| 1351   | Layout 1 | `0478f2b2a635`  |
| 1348   | Layout 1 | `0478f2b2a635`  |
| 1346   | Layout 1 | `0478f2b2a635`  |
| 1341   | Layout 1 | `0478f2b2a635`  |
| 1340   | Layout 1 | `0478f2b2a635`  |
| 1338   | Layout 1 | `0478f2b2a635`  |
| 1335   | Layout 1 | `0478f2b2a635`  |
| 1333   | Layout 1 | `0478f2b2a635`  |
| 1329   | Layout 1 | `0478f2b2a635`  |
| 1327   | Layout 1 | `0478f2b2a635`  |
| 1324   | Layout 1 | `0478f2b2a635`  |
| 1321   | Layout 1 | `0478f2b2a635`  |
| 1319   | Layout 1 | `0478f2b2a635`  |
| 1318   | Layout 1 | `0478f2b2a635`  |
| 1316   | Layout 1 | `0478f2b2a635`  |
| 1313   | Layout 1 | `0478f2b2a635`  |
| 1311   | Layout 1 | `0478f2b2a635`  |
| 1309   | Layout 1 | `0478f2b2a635`  |
| 1304   | Layout 1 | `0478f2b2a635`  |
| 1292   | Layout 1 | `0478f2b2a635`  |
| 1286   | Layout 1 | `0478f2b2a635`  |
| 1280   | Layout 1 | `0478f2b2a635`  |
| 1276   | Layout 1 | `0478f2b2a635`  |
| 1267   | Layout 1 | `0478f2b2a635`  |
| 1261   | Layout 1 | `0478f2b2a635`  |
| 1256   | Layout 1 | `0478f2b2a635`  |
| 1250   | Layout 1 | `0478f2b2a635`  |
| 1246   | Layout 1 | `0478f2b2a635`  |
| 1239   | Layout 1 | `0478f2b2a635`  |
| 1230   | Layout 1 | `0478f2b2a635`  |
| 1226   | No file  | `0478f2b2a635`  |
| 1220   | No file  | `0478f2b2a635`  |
| 1217   | No file  | `0478f2b2a635`  |
| 1211   | No file  | `0478f2b2a635`  |
| 1210   | No file  | `0478f2b2a635`  |
| 1208   | No file  | `0478f2b2a635`  |
| 1203   | No file  | `0478f2b2a635`  |
| 1197   | No file  | `0478f2b2a635`  |
| 1194   | No file  | `0478f2b2a635`  |
| 1192   | No file  | `0478f2b2a635`  |
| 1187   | No file  | `0478f2b2a635`  |
| 1183   | No file  | `0478f2b2a635`  |
| 1177   | No file  | `0478f2b2a635`  |
| 1173   | No file  | `0478f2b2a635`  |
| 1167   | No file  | `0478f2b2a635`  |
| 1164   | No file  | `0478f2b2a635`  |
| 1156   | No file  | `0478f2b2a635`  |
| 1149   | No file  | `0478f2b2a635`  |
| 1144   | No file  | `0478f2b2a635`  |
| 1137   | No file  | `0478f2b2a635`  |
| 1132   | No file  | `0478f2b2a635`  |
| 1127   | No file  | `0478f2b2a635`  |
| 1122   | No file  | `0478f2b2a635`  |
| 1118   | No file  | `0478f2b2a635`  |
| 1114   | No file  | `0478f2b2a635`  |
| 1109   | No file  | `0478f2b2a635`  |
| 1102   | No file  | `0478f2b2a635`  |
| 1096   | No file  | `0478f2b2a635`  |
| 1088   | No file  | `0478f2b2a635`  |
| 1081   | No file  | `0478f2b2a635`  |
| 1076   | No file  | `0478f2b2a635`  |
| 1069   | No file  | `0478f2b2a635`  |
| 1064   | No file  | `0478f2b2a635`  |
| 1058   | No file  | `0478f2b2a635`  |
| 1051   | No file  | `0478f2b2a635`  |
| 1044   | No file  | `0478f2b2a635`  |
| 1036   | No file  | `0478f2b2a635`  |
| 1026   | No file  | `0478f2b2a635`  |
| 1016   | No file  | `0478f2b2a635`  |
| 1009   | No file  | `0478f2b2a635`  |
| 1005   | No file  | `0478f2b2a635`  |
| 1000   | No file  | `0478f2b2a635`  |
| 998    | No file  | `0478f2b2a635`  |
| 990    | No file  | `0478f2b2a635`  |
| 979    | No file  | `0478f2b2a635`  |
| 972    | No file  | `0478f2b2a635`  |
| 963    | No file  | `0478f2b2a635`  |
| 955    | No file  | `0478f2b2a635`  |
| 946    | No file  | `0478f2b2a635`  |
| 938    | No file  | `0478f2b2a635`  |
| 927    | No file  | `0478f2b2a635`  |
| 911    | No file  | `0478f2b2a635`  |
| 904    | No file  | `0478f2b2a635`  |
| 899    | No file  | `0478f2b2a635`  |
| 894    | No file  | `0478f2b2a635`  |
| 885    | No file  | `0478f2b2a635`  |
| 879    | No file  | `0478f2b2a635`  |
| 872    | No file  | `0478f2b2a635`  |
| 864    | No file  | `0478f2b2a635`  |
| 855    | No file  | `0478f2b2a635`  |
| 853    | No file  | `0478f2b2a635`  |
| 845    | No file  | `0478f2b2a635`  |
| 837    | No file  | `0478f2b2a635`  |
| 829    | No file  | `0478f2b2a635`  |
| 822    | No file  | `0478f2b2a635`  |
| 814    | No file  | `0478f2b2a635`  |
| 805    | No file  | `0478f2b2a635`  |
| 794    | No file  | `0478f2b2a635`  |
| 787    | No file  | `0478f2b2a635`  |
| 780    | No file  | `0478f2b2a635`  |
| 771    | No file  | `0478f2b2a635`  |
| 760    | No file  | `0478f2b2a635`  |
| 748    | No file  | `0478f2b2a635`  |
| 741    | No file  | `0478f2b2a635`  |
| 736    | No file  | `0478f2b2a635`  |
| 731    | No file  | `0478f2b2a635`  |
| 723    | No file  | `0478f2b2a635`  |
| 711    | No file  | `0478f2b2a635`  |
| 707    | No file  | `0478f2b2a635`  |
| 697    | No file  | `0478f2b2a635`  |
| 689    | No file  | `0478f2b2a635`  |
| 683    | No file  | `0478f2b2a635`  |
| 678    | No file  | `0478f2b2a635`  |
| 670    | No file  | `0478f2b2a635`  |
| 661    | No file  | `0478f2b2a635`  |
| 656    | No file  | `0478f2b2a635`  |
| 652    | No file  | `0478f2b2a635`  |
| 643    | No file  | `0478f2b2a635`  |
| 637    | No file  | `0478f2b2a635`  |
| 630    | No file  | `0478f2b2a635`  |
| 627    | No file  | `0478f2b2a635`  |
| 621    | No file  | `0478f2b2a635`  |
| 617    | No file  | `0478f2b2a635`  |
| 615    | No file  | `0478f2b2a635`  |
| 606    | No file  | `0478f2b2a635`  |
| 599    | No file  | `0478f2b2a635`  |
| 592    | No file  | `0478f2b2a635`  |
| 586    | No file  | `0478f2b2a635`  |
| 577    | No file  | `0478f2b2a635`  |
| 569    | No file  | `0478f2b2a635`  |
| 561    | No file  | `0478f2b2a635`  |
| 554    | No file  | `0478f2b2a635`  |
| 542    | No file  | `0478f2b2a635`  |
| 532    | No file  | `0478f2b2a635`  |
| 531    | No file  | `0478f2b2a635`  |
| 526    | No file  | `0478f2b2a635`  |
| 521    | No file  | `0478f2b2a635`  |
| 517    | No file  | `0478f2b2a635`  |
| 510    | No file  | `0478f2b2a635`  |
| 508    | No file  | `0478f2b2a635`  |
| 504    | No file  | `0478f2b2a635`  |
| 497    | No file  | `0478f2b2a635`  |
| 491    | No file  | `0478f2b2a635`  |
| 485    | No file  | `0478f2b2a635`  |
| 478    | No file  | `0478f2b2a635`  |
| 472    | No file  | `0478f2b2a635`  |
| 466    | No file  | `0478f2b2a635`  |
| 457    | No file  | `0478f2b2a635`  |
| 452    | No file  | `0478f2b2a635`  |
| 449    | No file  | `0478f2b2a635`  |
| 435    | No file  | `0478f2b2a635`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                               |
| ------------------------ | -------- | -------------------------------------------------- |
| `base_dialogoffset.dbss` | Required | Maps each dialog key to its record offset and size |
| `languagedata_*.loc`     | Optional | The name and lines in the user's language (type `38`), character names (type `6`) |

All multi-byte values are little-endian. The keys are the same 59,776 keys as `detail_dialog.dbss`, in the same order (`dialog_index << 16 | character_id`, see [detail_dialog.dbss](detail_dialog_dbss.md)).

## Layout 3

A dialog key is a u32 character ID and a u32 dialog index in the offset file and
in the record. The parser packs the two into `dialog_index << 16 |
character_id`, which LOC type 38 of client 3561 still uses.

### File Layout

| Offset  | Type               | Field   | Notes                                      |
| ------- | ------------------ | ------- | ------------------------------------------ |
| `+0x00` | u32                | count   | Number of records; matches the offset file |
| `+0x04` | Base Record[count] | records | Back to back; the first starts at `4`      |

Unlike `detail_dialog.dbss`, records are not preceded by a copy of their key: they tile the file from byte `4` to its end with no gap.

### Base Record (variable: 25 bytes + name and line text)

Each record sits at `offset` and is `size` bytes long, from its index row.

| Offset           | Type               | Field       | Notes                                                        |
| ---------------- | ------------------ | ----------- | ------------------------------------------------------------ |
| `+0x00`          | u32                | character_id | Same as in the index row |
| `+0x04` | u32 | dialog_index | Same as in the index row |
| `+0x08`          | str16              | name_kr     | Korean display name, e.g. `마티나 핀토`, `순례자` (pilgrim) |
| `name_kr+0x00`   | u32                | line_count  | `0` on 55,850 of 59,776 records, up to `10`                  |
| `name_kr+0x04`   | str16[line_count]  | lines       | Short Korean lines                                           |
| `lines+0x00`     | u32                | text_no     | Row of the record's texts in the client's split translation file `Head_LanguageData_*.dbss` (LOC type 38), `0` = no row. Always `0` |
| `lines+0x04`     | u8                 | is_chatting_text | `IsChattingText` of the `Dialog_Table` sheet. Always `0`. See Open Questions |

Every record of client 3561 walks with this layout and ends exactly at its index size.

### `base_dialogoffset.dbss`

The same layout as `detail_dialogoffset.dbss`: `PABR`, a u32 count, 16-byte rows and a 12-byte trailer (an empty PABR string table, the end offset of the rows, `u32 0`).

| Offset              | Type             | Field        | Notes                                    |
| ------------------- | ---------------- | ------------ | ---------------------------------------- |
| `+0x00`             | char[4]          | magic        | `PABR`                                   |
| `+0x04`             | u32              | count        | Number of index rows                     |
| `+0x08`             | Index Row[count] | rows         | See Index Row                            |
| `rows+0x00`         | String Table     | string_table | See String Table                         |
| `string_table+0x00` | u32              | rows_end     | End offset of the rows (`8 + 16 * count`) |
| `string_table+0x04` | u32              | zero         | Always `0`                               |

### Index Row (16 bytes)

| Offset  | Type | Field  | Notes                                            |
| ------- | ---- | ------ | ------------------------------------------------ |
| `+0x00` | u32  | character_id | Character ID, a `characterstatic.dbss` key |
| `+0x04` | u32 | dialog_index | The dialog of that character |
| `+0x08` | u32  | offset | Byte offset of the record in `base_dialog.dbss`  |
| `+0x0C` | u32  | size   | Record size in bytes                             |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes       |
| ------- | ------------------ | ------------ | ----------- |
| `+0x00` | u32                | string_count | Always `0`  |
| `+0x04` | pstr[string_count] | strings      | Empty       |

## Layout 2

The key is one u32, `dialog_index << 16 | character_id`, in both files. Every
record of client 3458 ends exactly at its index size.

### Base Record (variable: 21 bytes + name and line text)

| Offset           | Type               | Field       | Notes                                                        |
| ---------------- | ------------------ | ----------- | ------------------------------------------------------------ |
| `+0x00`          | u32                | key | |
| `+0x04`          | str16              | name_kr | |
| `name_kr+0x00`   | u32                | line_count | |
| `name_kr+0x04`   | str16[line_count]  | lines | |
| `lines+0x00`     | u32                | text_no | |
| `lines+0x04`     | u8                 | is_chatting_text | |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes                                            |
| ------- | ---- | ------ | ------------------------------------------------ |
| `+0x00` | u32  | key | |
| `+0x04` | u32  | offset | |
| `+0x08` | u32  | size | |

## Layout 1

The record ends with `text_no`: `is_chatting_text` came with Layout 2. The Index
Row is the one of Layout 2.

### Base Record (variable: 20 bytes + name and line text)

| Offset           | Type               | Field       | Notes                                                        |
| ---------------- | ------------------ | ----------- | ------------------------------------------------------------ |
| `+0x00`          | u32                | key | |
| `+0x04`          | str16              | name_kr | |
| `name_kr+0x00`   | u32                | line_count | |
| `name_kr+0x04`   | str16[line_count]  | lines | |
| `lines+0x00`     | u32                | text_no | |

## Field Names

`text_no` and `is_chatting_text` were one 5-byte `unknown_end` in earlier
versions of this doc. I checked both in the game code of client 1784.
`IsChattingText` is a column of the `Dialog_Table` sheet of the version 1784
server datasheets, which holds `0` for all 34,396 dialogs of the official client
1784 file. The match rests on the position of the byte in the code, as every
value is `0`.

## Notes

- `is_chatting_text` lets a line into the chat window (game code of client 1784). The client makes a chat line of chat type 8 from the text over the NPC's head, and a chat panel drops it when the flag is `0`. The flag is `0` on every record from client 1504 on, so no NPC line reaches the chat window.
- The name and lines are localized in LOC type `38`: `str_id1 = character_id`, `str_id2 = dialog_index`, `str_id3 = 0`, and `str_id4` `0` for the name and `1`, `2`, ... for the lines in order. In client 3458 all 10,165 lines and 59,686 of the 59,776 names have a row; Martina Finto's first line reads "Oh David... Maybe I should open up a restaurant here at the farm...".
- `name_kr` is the dialog's own name: copies of a generic NPC such as `순례자` (pilgrim) share it, and it may differ from the LOC type `6` name of the character ID.
- The lines are the speech bubbles over the NPC's head, checked in game 2026-09-29: Martina Finto showed "Oh David... Maybe I should open up a restaurant here at the farm..." in a bubble, and a villager beside her "The commander said I was the best!" (character `506`, dialog `210`, line `2`). The bubble is `UI_Data/Actor/UI_Actor_BubbleBox.XML` (`OverheadUIType_BubbleBox`, a `bubble.dds` frame around a 120 px auto-wrapping text box), which is why the lines carry hand-placed `\n` breaks. The Lua only creates the bubble panel pool (`ToClient_InitializeBubbleBoxPanelPool`); the client code picks and sets the text.
- The lines never show in the dialog window: that opens with the `detail_dialog.dbss` greeting (Martina: "It's so lonely here, all by myself... David doesn't seem to know.").
