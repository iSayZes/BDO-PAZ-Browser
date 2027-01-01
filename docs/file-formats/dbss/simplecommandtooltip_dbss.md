# `simplecommandtooltip.dbss` Format

## Purpose

The key combination of a skill as a short text, one row per skill:
`<PAColor0xffd8ff00>{KeyBind:Dash} + {KeyBind:Attack2}<PAOldColor>`. Its rows
name the skill itself, while
[`commandtooltip.dbss`](commandtooltip_dbss.md) keys its longer texts by the
hash of a string. Companion `simplecommandtooltipoffset.dbss` lists where
every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes   | Records          | Row bytes                  |
| ------ | -------------- | --------------------------------- | ------- | ---------------- | -------------------------- |
| 1      | 1230 and later | `simplecommandtooltip.dbss`       | 392,182 | 2,799 Row        | 102 to 406, 140 on average |
| 1      | 1230 and later | `simplecommandtooltipoffset.dbss` | 33,592  | 2,799 Offset Row | 12                         |

| Layout | File                              | Known              | Unknown    |
| ------ | --------------------------------- | ------------------ | ---------- |
| 1      | `simplecommandtooltip.dbss`       | 392,182 B (100.0%) | 0 B (0.0%) |
| 1      | `simplecommandtooltipoffset.dbss` | 33,592 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `2d0d773e3310`  |
| 3561   | No file  | `2d0d773e3310`  |
| 3537   | No file  | `2d0d773e3310`  |
| 3483   | No file  | `2d0d773e3310`  |
| 3482   | No file  | `2d0d773e3310`  |
| 3474   | No file  | `2d0d773e3310`  |
| 3473   | No file  | `2d0d773e3310`  |
| 3464   | No file  | `2d0d773e3310`  |
| 3458   | No file  | `2d0d773e3310`  |
| 3454   | No file  | `2d0d773e3310`  |
| 3444   | No file  | `2d0d773e3310`  |
| 3435   | No file  | `2d0d773e3310`  |
| 3426   | No file  | `2d0d773e3310`  |
| 3418   | No file  | `2d0d773e3310`  |
| 3412   | No file  | `2d0d773e3310`  |
| 3402   | No file  | `2d0d773e3310`  |
| 3396   | No file  | `2d0d773e3310`  |
| 3387   | No file  | `2d0d773e3310`  |
| 3381   | No file  | `2d0d773e3310`  |
| 3373   | No file  | `2d0d773e3310`  |
| 3364   | No file  | `2d0d773e3310`  |
| 3356   | No file  | `2d0d773e3310`  |
| 3349   | No file  | `2d0d773e3310`  |
| 3342   | No file  | `2d0d773e3310`  |
| 3335   | No file  | `2d0d773e3310`  |
| 3326   | No file  | `2d0d773e3310`  |
| 3321   | No file  | `2d0d773e3310`  |
| 3314   | No file  | `2d0d773e3310`  |
| 3303   | No file  | `2d0d773e3310`  |
| 3302   | No file  | `2d0d773e3310`  |
| 3293   | No file  | `2d0d773e3310`  |
| 3283   | No file  | `2d0d773e3310`  |
| 3275   | No file  | `2d0d773e3310`  |
| 3267   | No file  | `2d0d773e3310`  |
| 3258   | No file  | `2d0d773e3310`  |
| 3251   | No file  | `2d0d773e3310`  |
| 3242   | No file  | `2d0d773e3310`  |
| 3235   | No file  | `2d0d773e3310`  |
| 3229   | No file  | `2d0d773e3310`  |
| 3212   | No file  | `2d0d773e3310`  |
| 3203   | No file  | `2d0d773e3310`  |
| 3193   | No file  | `2d0d773e3310`  |
| 3186   | No file  | `2d0d773e3310`  |
| 3177   | No file  | `2d0d773e3310`  |
| 3169   | No file  | `2d0d773e3310`  |
| 3158   | No file  | `2d0d773e3310`  |
| 3151   | No file  | `2d0d773e3310`  |
| 3144   | No file  | `2d0d773e3310`  |
| 3133   | No file  | `2d0d773e3310`  |
| 3125   | No file  | `2d0d773e3310`  |
| 3118   | No file  | `2d0d773e3310`  |
| 3111   | No file  | `2d0d773e3310`  |
| 3103   | No file  | `2d0d773e3310`  |
| 3095   | No file  | `2d0d773e3310`  |
| 3086   | No file  | `2d0d773e3310`  |
| 3072   | No file  | `2d0d773e3310`  |
| 3062   | No file  | `2d0d773e3310`  |
| 3052   | No file  | `2d0d773e3310`  |
| 3045   | No file  | `2d0d773e3310`  |
| 3037   | No file  | `2d0d773e3310`  |
| 3030   | No file  | `2d0d773e3310`  |
| 3021   | No file  | `2d0d773e3310`  |
| 3012   | No file  | `2d0d773e3310`  |
| 3002   | No file  | `2d0d773e3310`  |
| 2995   | No file  | `2d0d773e3310`  |
| 2987   | No file  | `2d0d773e3310`  |
| 2978   | No file  | `2d0d773e3310`  |
| 2970   | No file  | `2d0d773e3310`  |
| 2959   | No file  | `2d0d773e3310`  |
| 2951   | No file  | `2d0d773e3310`  |
| 2942   | No file  | `2d0d773e3310`  |
| 2935   | No file  | `2d0d773e3310`  |
| 2932   | No file  | `2d0d773e3310`  |
| 2923   | No file  | `2d0d773e3310`  |
| 2919   | No file  | `2d0d773e3310`  |
| 2907   | No file  | `2d0d773e3310`  |
| 2900   | No file  | `2d0d773e3310`  |
| 2891   | No file  | `2d0d773e3310`  |
| 2882   | No file  | `2d0d773e3310`  |
| 2872   | No file  | `2d0d773e3310`  |
| 2863   | No file  | `2d0d773e3310`  |
| 2855   | No file  | `2d0d773e3310`  |
| 2849   | No file  | `2d0d773e3310`  |
| 2844   | No file  | `2d0d773e3310`  |
| 2834   | No file  | `2d0d773e3310`  |
| 2825   | No file  | `2d0d773e3310`  |
| 2819   | No file  | `2d0d773e3310`  |
| 2811   | No file  | `2d0d773e3310`  |
| 2803   | No file  | `2d0d773e3310`  |
| 2794   | No file  | `2d0d773e3310`  |
| 2783   | No file  | `2d0d773e3310`  |
| 2774   | No file  | `2d0d773e3310`  |
| 2765   | No file  | `2d0d773e3310`  |
| 2756   | No file  | `2d0d773e3310`  |
| 2750   | No file  | `2d0d773e3310`  |
| 2743   | No file  | `2d0d773e3310`  |
| 2736   | No file  | `2d0d773e3310`  |
| 2726   | No file  | `2d0d773e3310`  |
| 2717   | No file  | `2d0d773e3310`  |
| 2709   | No file  | `2d0d773e3310`  |
| 2703   | No file  | `2d0d773e3310`  |
| 2695   | No file  | `2d0d773e3310`  |
| 2684   | No file  | `2d0d773e3310`  |
| 2672   | No file  | `2d0d773e3310`  |
| 2665   | No file  | `2d0d773e3310`  |
| 2657   | No file  | `2d0d773e3310`  |
| 2649   | No file  | `2d0d773e3310`  |
| 2644   | No file  | `2d0d773e3310`  |
| 2637   | No file  | `2d0d773e3310`  |
| 2629   | No file  | `2d0d773e3310`  |
| 2619   | No file  | `2d0d773e3310`  |
| 2612   | No file  | `2d0d773e3310`  |
| 2606   | No file  | `2d0d773e3310`  |
| 2602   | No file  | `2d0d773e3310`  |
| 2601   | No file  | `2d0d773e3310`  |
| 2592   | No file  | `2d0d773e3310`  |
| 2583   | No file  | `2d0d773e3310`  |
| 2575   | No file  | `2d0d773e3310`  |
| 2567   | No file  | `2d0d773e3310`  |
| 2560   | No file  | `2d0d773e3310`  |
| 2553   | No file  | `2d0d773e3310`  |
| 2545   | No file  | `2d0d773e3310`  |
| 2538   | No file  | `2d0d773e3310`  |
| 2529   | No file  | `2d0d773e3310`  |
| 2519   | No file  | `2d0d773e3310`  |
| 2513   | No file  | `2d0d773e3310`  |
| 2510   | No file  | `2d0d773e3310`  |
| 2507   | No file  | `2d0d773e3310`  |
| 2503   | No file  | `2d0d773e3310`  |
| 2498   | No file  | `2d0d773e3310`  |
| 2492   | No file  | `2d0d773e3310`  |
| 2487   | No file  | `2d0d773e3310`  |
| 2480   | No file  | `2d0d773e3310`  |
| 2474   | No file  | `2d0d773e3310`  |
| 2468   | No file  | `2d0d773e3310`  |
| 2460   | No file  | `2d0d773e3310`  |
| 2453   | No file  | `2d0d773e3310`  |
| 2444   | No file  | `2d0d773e3310`  |
| 2438   | No file  | `2d0d773e3310`  |
| 2434   | No file  | `2d0d773e3310`  |
| 2429   | No file  | `2d0d773e3310`  |
| 2421   | No file  | `2d0d773e3310`  |
| 2414   | No file  | `2d0d773e3310`  |
| 2407   | No file  | `2d0d773e3310`  |
| 2401   | No file  | `2d0d773e3310`  |
| 2397   | No file  | `2d0d773e3310`  |
| 2393   | No file  | `2d0d773e3310`  |
| 2384   | No file  | `2d0d773e3310`  |
| 2378   | No file  | `2d0d773e3310`  |
| 2372   | No file  | `2d0d773e3310`  |
| 2358   | No file  | `2d0d773e3310`  |
| 2352   | No file  | `2d0d773e3310`  |
| 2347   | No file  | `2d0d773e3310`  |
| 2343   | No file  | `2d0d773e3310`  |
| 2335   | No file  | `2d0d773e3310`  |
| 2327   | No file  | `2d0d773e3310`  |
| 2324   | No file  | `2d0d773e3310`  |
| 2319   | No file  | `2d0d773e3310`  |
| 2313   | No file  | `2d0d773e3310`  |
| 2308   | No file  | `2d0d773e3310`  |
| 2302   | No file  | `2d0d773e3310`  |
| 2295   | No file  | `2d0d773e3310`  |
| 2290   | No file  | `2d0d773e3310`  |
| 2284   | No file  | `2d0d773e3310`  |
| 2276   | No file  | `2d0d773e3310`  |
| 2269   | No file  | `2d0d773e3310`  |
| 2259   | No file  | `2d0d773e3310`  |
| 2250   | Layout 1 | `2d0d773e3310`  |
| 2243   | Layout 1 | `2d0d773e3310`  |
| 2235   | Layout 1 | `2d0d773e3310`  |
| 2229   | Layout 1 | `2d0d773e3310`  |
| 2224   | Layout 1 | `2d0d773e3310`  |
| 2218   | Layout 1 | `2d0d773e3310`  |
| 2215   | Layout 1 | `2d0d773e3310`  |
| 2207   | Layout 1 | `2d0d773e3310`  |
| 2203   | Layout 1 | `2d0d773e3310`  |
| 2196   | Layout 1 | `2d0d773e3310`  |
| 2192   | Layout 1 | `2d0d773e3310`  |
| 2189   | Layout 1 | `2d0d773e3310`  |
| 2183   | Layout 1 | `2d0d773e3310`  |
| 2179   | Layout 1 | `2d0d773e3310`  |
| 2171   | Layout 1 | `2d0d773e3310`  |
| 2163   | Layout 1 | `2d0d773e3310`  |
| 2156   | Layout 1 | `2d0d773e3310`  |
| 2151   | Layout 1 | `2d0d773e3310`  |
| 2147   | Layout 1 | `2d0d773e3310`  |
| 2142   | Layout 1 | `2d0d773e3310`  |
| 2138   | Layout 1 | `2d0d773e3310`  |
| 2134   | Layout 1 | `2d0d773e3310`  |
| 2130   | Layout 1 | `2d0d773e3310`  |
| 2122   | Layout 1 | `2d0d773e3310`  |
| 2107   | Layout 1 | `2d0d773e3310`  |
| 2098   | Layout 1 | `2d0d773e3310`  |
| 2089   | Layout 1 | `2d0d773e3310`  |
| 2081   | Layout 1 | `2d0d773e3310`  |
| 2073   | Layout 1 | `2d0d773e3310`  |
| 2067   | Layout 1 | `2d0d773e3310`  |
| 2063   | Layout 1 | `2d0d773e3310`  |
| 2059   | Layout 1 | `2d0d773e3310`  |
| 2052   | Layout 1 | `2d0d773e3310`  |
| 2044   | Layout 1 | `2d0d773e3310`  |
| 2039   | Layout 1 | `2d0d773e3310`  |
| 2032   | Layout 1 | `2d0d773e3310`  |
| 2025   | Layout 1 | `2d0d773e3310`  |
| 2011   | Layout 1 | `2d0d773e3310`  |
| 2005   | Layout 1 | `2d0d773e3310`  |
| 2000   | Layout 1 | `2d0d773e3310`  |
| 1996   | Layout 1 | `2d0d773e3310`  |
| 1991   | Layout 1 | `2d0d773e3310`  |
| 1985   | Layout 1 | `2d0d773e3310`  |
| 1980   | Layout 1 | `2d0d773e3310`  |
| 1969   | Layout 1 | `2d0d773e3310`  |
| 1964   | Layout 1 | `2d0d773e3310`  |
| 1958   | Layout 1 | `2d0d773e3310`  |
| 1950   | Layout 1 | `2d0d773e3310`  |
| 1945   | Layout 1 | `2d0d773e3310`  |
| 1937   | Layout 1 | `2d0d773e3310`  |
| 1933   | Layout 1 | `2d0d773e3310`  |
| 1927   | Layout 1 | `2d0d773e3310`  |
| 1921   | Layout 1 | `2d0d773e3310`  |
| 1914   | Layout 1 | `2d0d773e3310`  |
| 1908   | Layout 1 | `2d0d773e3310`  |
| 1897   | Layout 1 | `2d0d773e3310`  |
| 1892   | Layout 1 | `2d0d773e3310`  |
| 1886   | Layout 1 | `2d0d773e3310`  |
| 1881   | Layout 1 | `2d0d773e3310`  |
| 1871   | Layout 1 | `2d0d773e3310`  |
| 1866   | Layout 1 | `2d0d773e3310`  |
| 1862   | Layout 1 | `2d0d773e3310`  |
| 1854   | Layout 1 | `2d0d773e3310`  |
| 1846   | Layout 1 | `2d0d773e3310`  |
| 1838   | Layout 1 | `2d0d773e3310`  |
| 1832   | Layout 1 | `2d0d773e3310`  |
| 1826   | Layout 1 | `2d0d773e3310`  |
| 1822   | Layout 1 | `2d0d773e3310`  |
| 1818   | Layout 1 | `2d0d773e3310`  |
| 1804   | Layout 1 | `2d0d773e3310`  |
| 1794   | Layout 1 | `2d0d773e3310`  |
| 1790   | Layout 1 | `2d0d773e3310`  |
| 1784   | Layout 1 | `2d0d773e3310`  |
| 1774   | Layout 1 | `2d0d773e3310`  |
| 1771   | Layout 1 | `2d0d773e3310`  |
| 1762   | Layout 1 | `2d0d773e3310`  |
| 1759   | Layout 1 | `2d0d773e3310`  |
| 1754   | Layout 1 | `2d0d773e3310`  |
| 1749   | Layout 1 | `2d0d773e3310`  |
| 1743   | Layout 1 | `2d0d773e3310`  |
| 1737   | Layout 1 | `2d0d773e3310`  |
| 1731   | Layout 1 | `2d0d773e3310`  |
| 1725   | Layout 1 | `2d0d773e3310`  |
| 1717   | Layout 1 | `2d0d773e3310`  |
| 1710   | Layout 1 | `2d0d773e3310`  |
| 1704   | Layout 1 | `2d0d773e3310`  |
| 1698   | Layout 1 | `2d0d773e3310`  |
| 1690   | Layout 1 | `2d0d773e3310`  |
| 1685   | Layout 1 | `2d0d773e3310`  |
| 1680   | Layout 1 | `2d0d773e3310`  |
| 1674   | Layout 1 | `2d0d773e3310`  |
| 1668   | Layout 1 | `2d0d773e3310`  |
| 1659   | Layout 1 | `2d0d773e3310`  |
| 1649   | Layout 1 | `2d0d773e3310`  |
| 1642   | Layout 1 | `2d0d773e3310`  |
| 1636   | Layout 1 | `2d0d773e3310`  |
| 1628   | Layout 1 | `2d0d773e3310`  |
| 1622   | Layout 1 | `2d0d773e3310`  |
| 1614   | Layout 1 | `2d0d773e3310`  |
| 1608   | Layout 1 | `2d0d773e3310`  |
| 1602   | Layout 1 | `2d0d773e3310`  |
| 1598   | Layout 1 | `2d0d773e3310`  |
| 1594   | Layout 1 | `2d0d773e3310`  |
| 1590   | Layout 1 | `2d0d773e3310`  |
| 1587   | Layout 1 | `2d0d773e3310`  |
| 1584   | Layout 1 | `2d0d773e3310`  |
| 1579   | Layout 1 | `2d0d773e3310`  |
| 1572   | Layout 1 | `2d0d773e3310`  |
| 1565   | Layout 1 | `2d0d773e3310`  |
| 1559   | Layout 1 | `2d0d773e3310`  |
| 1554   | Layout 1 | `2d0d773e3310`  |
| 1547   | Layout 1 | `2d0d773e3310`  |
| 1537   | Layout 1 | `2d0d773e3310`  |
| 1529   | Layout 1 | `2d0d773e3310`  |
| 1524   | Layout 1 | `2d0d773e3310`  |
| 1519   | Layout 1 | `2d0d773e3310`  |
| 1509   | Layout 1 | `2d0d773e3310`  |
| 1506   | Layout 1 | `2d0d773e3310`  |
| 1504   | Layout 1 | `2d0d773e3310`  |
| 1500   | Layout 1 | `2d0d773e3310`  |
| 1493   | Layout 1 | `2d0d773e3310`  |
| 1489   | Layout 1 | `2d0d773e3310`  |
| 1485   | Layout 1 | `2d0d773e3310`  |
| 1481   | Layout 1 | `2d0d773e3310`  |
| 1474   | Layout 1 | `2d0d773e3310`  |
| 1466   | Layout 1 | `2d0d773e3310`  |
| 1462   | Layout 1 | `2d0d773e3310`  |
| 1459   | Layout 1 | `2d0d773e3310`  |
| 1453   | Layout 1 | `2d0d773e3310`  |
| 1450   | Layout 1 | `2d0d773e3310`  |
| 1445   | Layout 1 | `2d0d773e3310`  |
| 1439   | Layout 1 | `2d0d773e3310`  |
| 1433   | Layout 1 | `2d0d773e3310`  |
| 1430   | Layout 1 | `2d0d773e3310`  |
| 1426   | Layout 1 | `2d0d773e3310`  |
| 1421   | Layout 1 | `2d0d773e3310`  |
| 1417   | Layout 1 | `2d0d773e3310`  |
| 1416   | Layout 1 | `2d0d773e3310`  |
| 1409   | Layout 1 | `2d0d773e3310`  |
| 1405   | Layout 1 | `2d0d773e3310`  |
| 1401   | Layout 1 | `2d0d773e3310`  |
| 1396   | Layout 1 | `2d0d773e3310`  |
| 1391   | Layout 1 | `2d0d773e3310`  |
| 1390   | Layout 1 | `2d0d773e3310`  |
| 1386   | Layout 1 | `2d0d773e3310`  |
| 1381   | Layout 1 | `2d0d773e3310`  |
| 1379   | Layout 1 | `2d0d773e3310`  |
| 1372   | Layout 1 | `2d0d773e3310`  |
| 1366   | Layout 1 | `2d0d773e3310`  |
| 1364   | Layout 1 | `2d0d773e3310`  |
| 1363   | Layout 1 | `2d0d773e3310`  |
| 1360   | Layout 1 | `2d0d773e3310`  |
| 1358   | Layout 1 | `2d0d773e3310`  |
| 1355   | Layout 1 | `2d0d773e3310`  |
| 1351   | Layout 1 | `2d0d773e3310`  |
| 1348   | Layout 1 | `2d0d773e3310`  |
| 1346   | Layout 1 | `2d0d773e3310`  |
| 1341   | Layout 1 | `2d0d773e3310`  |
| 1340   | Layout 1 | `2d0d773e3310`  |
| 1338   | Layout 1 | `2d0d773e3310`  |
| 1335   | Layout 1 | `2d0d773e3310`  |
| 1333   | Layout 1 | `2d0d773e3310`  |
| 1329   | Layout 1 | `2d0d773e3310`  |
| 1327   | Layout 1 | `2d0d773e3310`  |
| 1324   | Layout 1 | `2d0d773e3310`  |
| 1321   | Layout 1 | `2d0d773e3310`  |
| 1319   | Layout 1 | `2d0d773e3310`  |
| 1318   | Layout 1 | `2d0d773e3310`  |
| 1316   | Layout 1 | `2d0d773e3310`  |
| 1313   | Layout 1 | `2d0d773e3310`  |
| 1311   | Layout 1 | `2d0d773e3310`  |
| 1309   | Layout 1 | `2d0d773e3310`  |
| 1304   | Layout 1 | `2d0d773e3310`  |
| 1292   | Layout 1 | `2d0d773e3310`  |
| 1286   | Layout 1 | `2d0d773e3310`  |
| 1280   | Layout 1 | `2d0d773e3310`  |
| 1276   | Layout 1 | `2d0d773e3310`  |
| 1267   | Layout 1 | `2d0d773e3310`  |
| 1261   | Layout 1 | `2d0d773e3310`  |
| 1256   | Layout 1 | `2d0d773e3310`  |
| 1250   | Layout 1 | `2d0d773e3310`  |
| 1246   | Layout 1 | `2d0d773e3310`  |
| 1239   | Layout 1 | `2d0d773e3310`  |
| 1230   | Layout 1 | `2d0d773e3310`  |
| 1226   | No file  | `2d0d773e3310`  |
| 1220   | No file  | `2d0d773e3310`  |
| 1217   | No file  | `2d0d773e3310`  |
| 1211   | No file  | `2d0d773e3310`  |
| 1210   | No file  | `2d0d773e3310`  |
| 1208   | No file  | `2d0d773e3310`  |
| 1203   | No file  | `2d0d773e3310`  |
| 1197   | No file  | `2d0d773e3310`  |
| 1194   | No file  | `2d0d773e3310`  |
| 1192   | No file  | `2d0d773e3310`  |
| 1187   | No file  | `2d0d773e3310`  |
| 1183   | No file  | `2d0d773e3310`  |
| 1177   | No file  | `2d0d773e3310`  |
| 1173   | No file  | `2d0d773e3310`  |
| 1167   | No file  | `2d0d773e3310`  |
| 1164   | No file  | `2d0d773e3310`  |
| 1156   | No file  | `2d0d773e3310`  |
| 1149   | No file  | `2d0d773e3310`  |
| 1144   | No file  | `2d0d773e3310`  |
| 1137   | No file  | `2d0d773e3310`  |
| 1132   | No file  | `2d0d773e3310`  |
| 1127   | No file  | `2d0d773e3310`  |
| 1122   | No file  | `2d0d773e3310`  |
| 1118   | No file  | `2d0d773e3310`  |
| 1114   | No file  | `2d0d773e3310`  |
| 1109   | No file  | `2d0d773e3310`  |
| 1102   | No file  | `2d0d773e3310`  |
| 1096   | No file  | `2d0d773e3310`  |
| 1088   | No file  | `2d0d773e3310`  |
| 1081   | No file  | `2d0d773e3310`  |
| 1076   | No file  | `2d0d773e3310`  |
| 1069   | No file  | `2d0d773e3310`  |
| 1064   | No file  | `2d0d773e3310`  |
| 1058   | No file  | `2d0d773e3310`  |
| 1051   | No file  | `2d0d773e3310`  |
| 1044   | No file  | `2d0d773e3310`  |
| 1036   | No file  | `2d0d773e3310`  |
| 1026   | No file  | `2d0d773e3310`  |
| 1016   | No file  | `2d0d773e3310`  |
| 1009   | No file  | `2d0d773e3310`  |
| 1005   | No file  | `2d0d773e3310`  |
| 1000   | No file  | `2d0d773e3310`  |
| 998    | No file  | `2d0d773e3310`  |
| 990    | No file  | `2d0d773e3310`  |
| 979    | No file  | `2d0d773e3310`  |
| 972    | No file  | `2d0d773e3310`  |
| 963    | No file  | `2d0d773e3310`  |
| 955    | No file  | `2d0d773e3310`  |
| 946    | No file  | `2d0d773e3310`  |
| 938    | No file  | `2d0d773e3310`  |
| 927    | No file  | `2d0d773e3310`  |
| 911    | No file  | `2d0d773e3310`  |
| 904    | No file  | `2d0d773e3310`  |
| 899    | No file  | `2d0d773e3310`  |
| 894    | No file  | `2d0d773e3310`  |
| 885    | No file  | `2d0d773e3310`  |
| 879    | No file  | `2d0d773e3310`  |
| 872    | No file  | `2d0d773e3310`  |
| 864    | No file  | `2d0d773e3310`  |
| 855    | No file  | `2d0d773e3310`  |
| 853    | No file  | `2d0d773e3310`  |
| 845    | No file  | `2d0d773e3310`  |
| 837    | No file  | `2d0d773e3310`  |
| 829    | No file  | `2d0d773e3310`  |
| 822    | No file  | `2d0d773e3310`  |
| 814    | No file  | `2d0d773e3310`  |
| 805    | No file  | `2d0d773e3310`  |
| 794    | No file  | `2d0d773e3310`  |
| 787    | No file  | `2d0d773e3310`  |
| 780    | No file  | `2d0d773e3310`  |
| 771    | No file  | `2d0d773e3310`  |
| 760    | No file  | `2d0d773e3310`  |
| 748    | No file  | `2d0d773e3310`  |
| 741    | No file  | `2d0d773e3310`  |
| 736    | No file  | `2d0d773e3310`  |
| 731    | No file  | `2d0d773e3310`  |
| 723    | No file  | `2d0d773e3310`  |
| 711    | No file  | `2d0d773e3310`  |
| 707    | No file  | `2d0d773e3310`  |
| 697    | No file  | `2d0d773e3310`  |
| 689    | No file  | `2d0d773e3310`  |
| 683    | No file  | `2d0d773e3310`  |
| 678    | No file  | `2d0d773e3310`  |
| 670    | No file  | `2d0d773e3310`  |
| 661    | No file  | `2d0d773e3310`  |
| 656    | No file  | `2d0d773e3310`  |
| 652    | No file  | `2d0d773e3310`  |
| 643    | No file  | `2d0d773e3310`  |
| 637    | No file  | `2d0d773e3310`  |
| 630    | No file  | `2d0d773e3310`  |
| 627    | No file  | `2d0d773e3310`  |
| 621    | No file  | `2d0d773e3310`  |
| 617    | No file  | `2d0d773e3310`  |
| 615    | No file  | `2d0d773e3310`  |
| 606    | No file  | `2d0d773e3310`  |
| 599    | No file  | `2d0d773e3310`  |
| 592    | No file  | `2d0d773e3310`  |
| 586    | No file  | `2d0d773e3310`  |
| 577    | No file  | `2d0d773e3310`  |
| 569    | No file  | `2d0d773e3310`  |
| 561    | No file  | `2d0d773e3310`  |
| 554    | No file  | `2d0d773e3310`  |
| 542    | No file  | `2d0d773e3310`  |
| 532    | No file  | `2d0d773e3310`  |
| 531    | No file  | `2d0d773e3310`  |
| 526    | No file  | `2d0d773e3310`  |
| 521    | No file  | `2d0d773e3310`  |
| 517    | No file  | `2d0d773e3310`  |
| 510    | No file  | `2d0d773e3310`  |
| 508    | No file  | `2d0d773e3310`  |
| 504    | No file  | `2d0d773e3310`  |
| 497    | No file  | `2d0d773e3310`  |
| 491    | No file  | `2d0d773e3310`  |
| 485    | No file  | `2d0d773e3310`  |
| 478    | No file  | `2d0d773e3310`  |
| 472    | No file  | `2d0d773e3310`  |
| 466    | No file  | `2d0d773e3310`  |
| 457    | No file  | `2d0d773e3310`  |
| 452    | No file  | `2d0d773e3310`  |
| 449    | No file  | `2d0d773e3310`  |
| 435    | No file  | `2d0d773e3310`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                                              |
| --------------------------------- | -------- | --------------------------------------------------------------------------------- |
| `simplecommandtooltipoffset.dbss` | Optional | `skill_key -> (data_offset, data_size)` of every row. The parser works without it |
| `languagedata_en.loc`             | Optional | Skill names                                                                       |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic and no string table. The file ends after the last row.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 12 bytes + text)

| Offset  | Type  | Field      | Notes                                                                                  |
| ------- | ----- | ---------- | -------------------------------------------------------------------------------------- |
| `+0x00` | u32   | skill_key  | `skill_no << 16 \| level`, unique per row. The level is `1` on every row (client 1784) |
| `+0x04` | str16 | command_kr | The key combination with `<PAColor>` and `{KeyBind:...}` tags                          |

### `simplecommandtooltipoffset.dbss`

Bare index into `simplecommandtooltip.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                        |
| ------- | ----------------- | ----- | -------------------------------------------- |
| `+0x00` | u32               | count | Equals the `simplecommandtooltip.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                               |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                                         |
| ------- | ---- | ----------- | ----------------------------------------------------------------------------- |
| `+0x00` | u32  | skill_key   | Key of the row it points at                                                   |
| `+0x04` | u32  | data_offset | Absolute offset of the row in `simplecommandtooltip.dbss`, at its `skill_key` |
| `+0x08` | u32  | data_size   | The whole row                                                                 |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`.

## Field Names

The `SimpleCommandTooltip_Table` sheet of the version 1784 server datasheets
has a `skillKey` column, the skill number, and the tooltip text. All 2,799
rows of client 1784 equal it, with level `1` in the low 16 bits of the key.

## Notes

- No text of client 1784 holds Korean letters, and I found no LOC type with
  these texts, so the handler shows the file's own text.
