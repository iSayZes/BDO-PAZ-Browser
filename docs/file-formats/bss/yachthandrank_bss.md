# `yachthandrank.bss` Format

## Purpose

The hand ranks (scoring combinations) of Yar!, the card and dice minigame
of [`yachtnpcdiceinfo.bss`](yachtnpcdiceinfo_bss.md). Each row is one hand
rank: which cards it checks (an eye value, a count of equal cards, a
straight length, two pair or full house), whether it scores a fixed number
of points or the sum of the matching cards, and its icon texture, Korean
name and Korean description. `yachtnpcdiceinfo.bss` and
[`yachtgameboardinfo.bss`](yachtgameboardinfo_bss.md) list hand ranks by
key, and [`yachtautobubbletextinfo.bss`](yachtautobubbletextinfo_bss.md)
keys some lines to one. The plain PABR file holds the rows, then the string
table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------- | ----- | ------- | --------- |
| 1      | 1754 and later | `yachthandrank.bss` | 2,951 | 15 Row  | 49        |

| Layout | File                | Known            | Unknown    |
| ------ | ------------------- | ---------------- | ---------- |
| 1      | `yachthandrank.bss` | 2,951 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `42e1652da7d2`  |
| 3561   | Layout 1 | `42e1652da7d2`  |
| 3537   | Layout 1 | `42e1652da7d2`  |
| 3483   | Layout 1 | `42e1652da7d2`  |
| 3482   | Layout 1 | `42e1652da7d2`  |
| 3474   | Layout 1 | `42e1652da7d2`  |
| 3473   | Layout 1 | `42e1652da7d2`  |
| 3464   | Layout 1 | `42e1652da7d2`  |
| 3458   | Layout 1 | `42e1652da7d2`  |
| 3454   | Layout 1 | `42e1652da7d2`  |
| 3444   | Layout 1 | `42e1652da7d2`  |
| 3435   | Layout 1 | `42e1652da7d2`  |
| 3426   | Layout 1 | `42e1652da7d2`  |
| 3418   | Layout 1 | `42e1652da7d2`  |
| 3412   | Layout 1 | `42e1652da7d2`  |
| 3402   | Layout 1 | `42e1652da7d2`  |
| 3396   | Layout 1 | `42e1652da7d2`  |
| 3387   | Layout 1 | `42e1652da7d2`  |
| 3381   | Layout 1 | `42e1652da7d2`  |
| 3373   | Layout 1 | `42e1652da7d2`  |
| 3364   | Layout 1 | `42e1652da7d2`  |
| 3356   | Layout 1 | `42e1652da7d2`  |
| 3349   | Layout 1 | `42e1652da7d2`  |
| 3342   | Layout 1 | `42e1652da7d2`  |
| 3335   | Layout 1 | `42e1652da7d2`  |
| 3326   | Layout 1 | `42e1652da7d2`  |
| 3321   | Layout 1 | `42e1652da7d2`  |
| 3314   | Layout 1 | `42e1652da7d2`  |
| 3303   | Layout 1 | `42e1652da7d2`  |
| 3302   | Layout 1 | `42e1652da7d2`  |
| 3293   | Layout 1 | `42e1652da7d2`  |
| 3283   | Layout 1 | `42e1652da7d2`  |
| 3275   | Layout 1 | `42e1652da7d2`  |
| 3267   | Layout 1 | `42e1652da7d2`  |
| 3258   | Layout 1 | `42e1652da7d2`  |
| 3251   | Layout 1 | `42e1652da7d2`  |
| 3242   | Layout 1 | `42e1652da7d2`  |
| 3235   | Layout 1 | `42e1652da7d2`  |
| 3229   | Layout 1 | `42e1652da7d2`  |
| 3212   | Layout 1 | `42e1652da7d2`  |
| 3203   | Layout 1 | `42e1652da7d2`  |
| 3193   | Layout 1 | `42e1652da7d2`  |
| 3186   | Layout 1 | `42e1652da7d2`  |
| 3177   | Layout 1 | `42e1652da7d2`  |
| 3169   | Layout 1 | `42e1652da7d2`  |
| 3158   | Layout 1 | `42e1652da7d2`  |
| 3151   | Layout 1 | `42e1652da7d2`  |
| 3144   | Layout 1 | `42e1652da7d2`  |
| 3133   | Layout 1 | `42e1652da7d2`  |
| 3125   | Layout 1 | `42e1652da7d2`  |
| 3118   | Layout 1 | `42e1652da7d2`  |
| 3111   | Layout 1 | `42e1652da7d2`  |
| 3103   | Layout 1 | `42e1652da7d2`  |
| 3095   | Layout 1 | `42e1652da7d2`  |
| 3086   | Layout 1 | `42e1652da7d2`  |
| 3072   | Layout 1 | `42e1652da7d2`  |
| 3062   | Layout 1 | `42e1652da7d2`  |
| 3052   | Layout 1 | `42e1652da7d2`  |
| 3045   | Layout 1 | `42e1652da7d2`  |
| 3037   | Layout 1 | `42e1652da7d2`  |
| 3030   | Layout 1 | `42e1652da7d2`  |
| 3021   | Layout 1 | `42e1652da7d2`  |
| 3012   | Layout 1 | `42e1652da7d2`  |
| 3002   | Layout 1 | `42e1652da7d2`  |
| 2995   | Layout 1 | `42e1652da7d2`  |
| 2987   | Layout 1 | `42e1652da7d2`  |
| 2978   | Layout 1 | `42e1652da7d2`  |
| 2970   | Layout 1 | `42e1652da7d2`  |
| 2959   | Layout 1 | `42e1652da7d2`  |
| 2951   | Layout 1 | `42e1652da7d2`  |
| 2942   | Layout 1 | `42e1652da7d2`  |
| 2935   | Layout 1 | `42e1652da7d2`  |
| 2932   | Layout 1 | `42e1652da7d2`  |
| 2923   | Layout 1 | `42e1652da7d2`  |
| 2919   | Layout 1 | `42e1652da7d2`  |
| 2907   | Layout 1 | `42e1652da7d2`  |
| 2900   | Layout 1 | `42e1652da7d2`  |
| 2891   | Layout 1 | `42e1652da7d2`  |
| 2882   | Layout 1 | `42e1652da7d2`  |
| 2872   | Layout 1 | `42e1652da7d2`  |
| 2863   | Layout 1 | `42e1652da7d2`  |
| 2855   | Layout 1 | `42e1652da7d2`  |
| 2849   | Layout 1 | `42e1652da7d2`  |
| 2844   | Layout 1 | `42e1652da7d2`  |
| 2834   | Layout 1 | `42e1652da7d2`  |
| 2825   | Layout 1 | `42e1652da7d2`  |
| 2819   | Layout 1 | `42e1652da7d2`  |
| 2811   | Layout 1 | `42e1652da7d2`  |
| 2803   | Layout 1 | `42e1652da7d2`  |
| 2794   | Layout 1 | `42e1652da7d2`  |
| 2783   | Layout 1 | `42e1652da7d2`  |
| 2774   | Layout 1 | `42e1652da7d2`  |
| 2765   | Layout 1 | `42e1652da7d2`  |
| 2756   | Layout 1 | `42e1652da7d2`  |
| 2750   | Layout 1 | `42e1652da7d2`  |
| 2743   | Layout 1 | `42e1652da7d2`  |
| 2736   | Layout 1 | `42e1652da7d2`  |
| 2726   | Layout 1 | `42e1652da7d2`  |
| 2717   | Layout 1 | `42e1652da7d2`  |
| 2709   | Layout 1 | `42e1652da7d2`  |
| 2703   | Layout 1 | `42e1652da7d2`  |
| 2695   | Layout 1 | `42e1652da7d2`  |
| 2684   | Layout 1 | `42e1652da7d2`  |
| 2672   | Layout 1 | `42e1652da7d2`  |
| 2665   | Layout 1 | `42e1652da7d2`  |
| 2657   | Layout 1 | `42e1652da7d2`  |
| 2649   | Layout 1 | `42e1652da7d2`  |
| 2644   | Layout 1 | `42e1652da7d2`  |
| 2637   | Layout 1 | `42e1652da7d2`  |
| 2629   | Layout 1 | `42e1652da7d2`  |
| 2619   | Layout 1 | `42e1652da7d2`  |
| 2612   | Layout 1 | `42e1652da7d2`  |
| 2606   | Layout 1 | `42e1652da7d2`  |
| 2602   | Layout 1 | `42e1652da7d2`  |
| 2601   | Layout 1 | `42e1652da7d2`  |
| 2592   | Layout 1 | `42e1652da7d2`  |
| 2583   | Layout 1 | `42e1652da7d2`  |
| 2575   | Layout 1 | `42e1652da7d2`  |
| 2567   | Layout 1 | `42e1652da7d2`  |
| 2560   | Layout 1 | `42e1652da7d2`  |
| 2553   | Layout 1 | `42e1652da7d2`  |
| 2545   | Layout 1 | `42e1652da7d2`  |
| 2538   | Layout 1 | `42e1652da7d2`  |
| 2529   | Layout 1 | `42e1652da7d2`  |
| 2519   | Layout 1 | `42e1652da7d2`  |
| 2513   | Layout 1 | `42e1652da7d2`  |
| 2510   | Layout 1 | `42e1652da7d2`  |
| 2507   | Layout 1 | `42e1652da7d2`  |
| 2503   | Layout 1 | `42e1652da7d2`  |
| 2498   | Layout 1 | `42e1652da7d2`  |
| 2492   | Layout 1 | `42e1652da7d2`  |
| 2487   | Layout 1 | `42e1652da7d2`  |
| 2480   | Layout 1 | `42e1652da7d2`  |
| 2474   | Layout 1 | `42e1652da7d2`  |
| 2468   | Layout 1 | `42e1652da7d2`  |
| 2460   | Layout 1 | `42e1652da7d2`  |
| 2453   | Layout 1 | `42e1652da7d2`  |
| 2444   | Layout 1 | `42e1652da7d2`  |
| 2438   | Layout 1 | `42e1652da7d2`  |
| 2434   | Layout 1 | `42e1652da7d2`  |
| 2429   | Layout 1 | `42e1652da7d2`  |
| 2421   | Layout 1 | `42e1652da7d2`  |
| 2414   | Layout 1 | `42e1652da7d2`  |
| 2407   | Layout 1 | `42e1652da7d2`  |
| 2401   | Layout 1 | `42e1652da7d2`  |
| 2397   | Layout 1 | `42e1652da7d2`  |
| 2393   | Layout 1 | `42e1652da7d2`  |
| 2384   | Layout 1 | `42e1652da7d2`  |
| 2378   | Layout 1 | `42e1652da7d2`  |
| 2372   | Layout 1 | `42e1652da7d2`  |
| 2358   | Layout 1 | `42e1652da7d2`  |
| 2352   | Layout 1 | `42e1652da7d2`  |
| 2347   | Layout 1 | `42e1652da7d2`  |
| 2343   | Layout 1 | `42e1652da7d2`  |
| 2335   | Layout 1 | `42e1652da7d2`  |
| 2327   | Layout 1 | `42e1652da7d2`  |
| 2324   | Layout 1 | `42e1652da7d2`  |
| 2319   | Layout 1 | `42e1652da7d2`  |
| 2313   | Layout 1 | `42e1652da7d2`  |
| 2308   | Layout 1 | `42e1652da7d2`  |
| 2302   | Layout 1 | `42e1652da7d2`  |
| 2295   | Layout 1 | `42e1652da7d2`  |
| 2290   | Layout 1 | `42e1652da7d2`  |
| 2284   | Layout 1 | `42e1652da7d2`  |
| 2276   | Layout 1 | `42e1652da7d2`  |
| 2269   | Layout 1 | `42e1652da7d2`  |
| 2259   | Layout 1 | `42e1652da7d2`  |
| 2250   | Layout 1 | `42e1652da7d2`  |
| 2243   | Layout 1 | `42e1652da7d2`  |
| 2235   | Layout 1 | `42e1652da7d2`  |
| 2229   | Layout 1 | `42e1652da7d2`  |
| 2224   | Layout 1 | `42e1652da7d2`  |
| 2218   | Layout 1 | `42e1652da7d2`  |
| 2215   | Layout 1 | `42e1652da7d2`  |
| 2207   | Layout 1 | `42e1652da7d2`  |
| 2203   | Layout 1 | `42e1652da7d2`  |
| 2196   | Layout 1 | `42e1652da7d2`  |
| 2192   | Layout 1 | `42e1652da7d2`  |
| 2189   | Layout 1 | `42e1652da7d2`  |
| 2183   | Layout 1 | `42e1652da7d2`  |
| 2179   | Layout 1 | `42e1652da7d2`  |
| 2171   | Layout 1 | `42e1652da7d2`  |
| 2163   | Layout 1 | `42e1652da7d2`  |
| 2156   | Layout 1 | `42e1652da7d2`  |
| 2151   | Layout 1 | `42e1652da7d2`  |
| 2147   | Layout 1 | `42e1652da7d2`  |
| 2142   | Layout 1 | `42e1652da7d2`  |
| 2138   | Layout 1 | `42e1652da7d2`  |
| 2134   | Layout 1 | `42e1652da7d2`  |
| 2130   | Layout 1 | `42e1652da7d2`  |
| 2122   | Layout 1 | `42e1652da7d2`  |
| 2107   | Layout 1 | `42e1652da7d2`  |
| 2098   | Layout 1 | `42e1652da7d2`  |
| 2089   | Layout 1 | `42e1652da7d2`  |
| 2081   | Layout 1 | `42e1652da7d2`  |
| 2073   | Layout 1 | `42e1652da7d2`  |
| 2067   | Layout 1 | `42e1652da7d2`  |
| 2063   | Layout 1 | `42e1652da7d2`  |
| 2059   | Layout 1 | `42e1652da7d2`  |
| 2052   | Layout 1 | `42e1652da7d2`  |
| 2044   | Layout 1 | `42e1652da7d2`  |
| 2039   | Layout 1 | `42e1652da7d2`  |
| 2032   | Layout 1 | `42e1652da7d2`  |
| 2025   | Layout 1 | `42e1652da7d2`  |
| 2011   | Layout 1 | `42e1652da7d2`  |
| 2005   | Layout 1 | `42e1652da7d2`  |
| 2000   | Layout 1 | `42e1652da7d2`  |
| 1996   | Layout 1 | `42e1652da7d2`  |
| 1991   | Layout 1 | `42e1652da7d2`  |
| 1985   | Layout 1 | `42e1652da7d2`  |
| 1980   | Layout 1 | `42e1652da7d2`  |
| 1969   | Layout 1 | `42e1652da7d2`  |
| 1964   | Layout 1 | `42e1652da7d2`  |
| 1958   | Layout 1 | `42e1652da7d2`  |
| 1950   | Layout 1 | `42e1652da7d2`  |
| 1945   | Layout 1 | `42e1652da7d2`  |
| 1937   | Layout 1 | `42e1652da7d2`  |
| 1933   | Layout 1 | `42e1652da7d2`  |
| 1927   | Layout 1 | `42e1652da7d2`  |
| 1921   | Layout 1 | `42e1652da7d2`  |
| 1914   | Layout 1 | `42e1652da7d2`  |
| 1908   | Layout 1 | `42e1652da7d2`  |
| 1897   | Layout 1 | `42e1652da7d2`  |
| 1892   | Layout 1 | `42e1652da7d2`  |
| 1886   | Layout 1 | `42e1652da7d2`  |
| 1881   | Layout 1 | `42e1652da7d2`  |
| 1871   | Layout 1 | `42e1652da7d2`  |
| 1866   | Layout 1 | `42e1652da7d2`  |
| 1862   | Layout 1 | `42e1652da7d2`  |
| 1854   | Layout 1 | `42e1652da7d2`  |
| 1846   | Layout 1 | `42e1652da7d2`  |
| 1838   | Layout 1 | `42e1652da7d2`  |
| 1832   | Layout 1 | `42e1652da7d2`  |
| 1826   | Layout 1 | `42e1652da7d2`  |
| 1822   | Layout 1 | `42e1652da7d2`  |
| 1818   | Layout 1 | `42e1652da7d2`  |
| 1804   | Layout 1 | `42e1652da7d2`  |
| 1794   | Layout 1 | `42e1652da7d2`  |
| 1790   | Layout 1 | `42e1652da7d2`  |
| 1784   | Layout 1 | `42e1652da7d2`  |
| 1774   | Layout 1 | `42e1652da7d2`  |
| 1771   | Layout 1 | `42e1652da7d2`  |
| 1762   | Layout 1 | `42e1652da7d2`  |
| 1759   | Layout 1 | `42e1652da7d2`  |
| 1754   | Layout 1 | `42e1652da7d2`  |
| 1749   | No file  | `42e1652da7d2`  |
| 1743   | No file  | `42e1652da7d2`  |
| 1737   | No file  | `42e1652da7d2`  |
| 1731   | No file  | `42e1652da7d2`  |
| 1725   | No file  | `42e1652da7d2`  |
| 1717   | No file  | `42e1652da7d2`  |
| 1710   | No file  | `42e1652da7d2`  |
| 1704   | No file  | `42e1652da7d2`  |
| 1698   | No file  | `42e1652da7d2`  |
| 1690   | No file  | `42e1652da7d2`  |
| 1685   | No file  | `42e1652da7d2`  |
| 1680   | No file  | `42e1652da7d2`  |
| 1674   | No file  | `42e1652da7d2`  |
| 1668   | No file  | `42e1652da7d2`  |
| 1659   | No file  | `42e1652da7d2`  |
| 1649   | No file  | `42e1652da7d2`  |
| 1642   | No file  | `42e1652da7d2`  |
| 1636   | No file  | `42e1652da7d2`  |
| 1628   | No file  | `42e1652da7d2`  |
| 1622   | No file  | `42e1652da7d2`  |
| 1614   | No file  | `42e1652da7d2`  |
| 1608   | No file  | `42e1652da7d2`  |
| 1602   | No file  | `42e1652da7d2`  |
| 1598   | No file  | `42e1652da7d2`  |
| 1594   | No file  | `42e1652da7d2`  |
| 1590   | No file  | `42e1652da7d2`  |
| 1587   | No file  | `42e1652da7d2`  |
| 1584   | No file  | `42e1652da7d2`  |
| 1579   | No file  | `42e1652da7d2`  |
| 1572   | No file  | `42e1652da7d2`  |
| 1565   | No file  | `42e1652da7d2`  |
| 1559   | No file  | `42e1652da7d2`  |
| 1554   | No file  | `42e1652da7d2`  |
| 1547   | No file  | `42e1652da7d2`  |
| 1537   | No file  | `42e1652da7d2`  |
| 1529   | No file  | `42e1652da7d2`  |
| 1524   | No file  | `42e1652da7d2`  |
| 1519   | No file  | `42e1652da7d2`  |
| 1509   | No file  | `42e1652da7d2`  |
| 1506   | No file  | `42e1652da7d2`  |
| 1504   | No file  | `42e1652da7d2`  |
| 1500   | No file  | `42e1652da7d2`  |
| 1493   | No file  | `42e1652da7d2`  |
| 1489   | No file  | `42e1652da7d2`  |
| 1485   | No file  | `42e1652da7d2`  |
| 1481   | No file  | `42e1652da7d2`  |
| 1474   | No file  | `42e1652da7d2`  |
| 1466   | No file  | `42e1652da7d2`  |
| 1462   | No file  | `42e1652da7d2`  |
| 1459   | No file  | `42e1652da7d2`  |
| 1453   | No file  | `42e1652da7d2`  |
| 1450   | No file  | `42e1652da7d2`  |
| 1445   | No file  | `42e1652da7d2`  |
| 1439   | No file  | `42e1652da7d2`  |
| 1433   | No file  | `42e1652da7d2`  |
| 1430   | No file  | `42e1652da7d2`  |
| 1426   | No file  | `42e1652da7d2`  |
| 1421   | No file  | `42e1652da7d2`  |
| 1417   | No file  | `42e1652da7d2`  |
| 1416   | No file  | `42e1652da7d2`  |
| 1409   | No file  | `42e1652da7d2`  |
| 1405   | No file  | `42e1652da7d2`  |
| 1401   | No file  | `42e1652da7d2`  |
| 1396   | No file  | `42e1652da7d2`  |
| 1391   | No file  | `42e1652da7d2`  |
| 1390   | No file  | `42e1652da7d2`  |
| 1386   | No file  | `42e1652da7d2`  |
| 1381   | No file  | `42e1652da7d2`  |
| 1379   | No file  | `42e1652da7d2`  |
| 1372   | No file  | `42e1652da7d2`  |
| 1366   | No file  | `42e1652da7d2`  |
| 1364   | No file  | `42e1652da7d2`  |
| 1363   | No file  | `42e1652da7d2`  |
| 1360   | No file  | `42e1652da7d2`  |
| 1358   | No file  | `42e1652da7d2`  |
| 1355   | No file  | `42e1652da7d2`  |
| 1351   | No file  | `42e1652da7d2`  |
| 1348   | No file  | `42e1652da7d2`  |
| 1346   | No file  | `42e1652da7d2`  |
| 1341   | No file  | `42e1652da7d2`  |
| 1340   | No file  | `42e1652da7d2`  |
| 1338   | No file  | `42e1652da7d2`  |
| 1335   | No file  | `42e1652da7d2`  |
| 1333   | No file  | `42e1652da7d2`  |
| 1329   | No file  | `42e1652da7d2`  |
| 1327   | No file  | `42e1652da7d2`  |
| 1324   | No file  | `42e1652da7d2`  |
| 1321   | No file  | `42e1652da7d2`  |
| 1319   | No file  | `42e1652da7d2`  |
| 1318   | No file  | `42e1652da7d2`  |
| 1316   | No file  | `42e1652da7d2`  |
| 1313   | No file  | `42e1652da7d2`  |
| 1311   | No file  | `42e1652da7d2`  |
| 1309   | No file  | `42e1652da7d2`  |
| 1304   | No file  | `42e1652da7d2`  |
| 1292   | No file  | `42e1652da7d2`  |
| 1286   | No file  | `42e1652da7d2`  |
| 1280   | No file  | `42e1652da7d2`  |
| 1276   | No file  | `42e1652da7d2`  |
| 1267   | No file  | `42e1652da7d2`  |
| 1261   | No file  | `42e1652da7d2`  |
| 1256   | No file  | `42e1652da7d2`  |
| 1250   | No file  | `42e1652da7d2`  |
| 1246   | No file  | `42e1652da7d2`  |
| 1239   | No file  | `42e1652da7d2`  |
| 1230   | No file  | `42e1652da7d2`  |
| 1226   | No file  | `42e1652da7d2`  |
| 1220   | No file  | `42e1652da7d2`  |
| 1217   | No file  | `42e1652da7d2`  |
| 1211   | No file  | `42e1652da7d2`  |
| 1210   | No file  | `42e1652da7d2`  |
| 1208   | No file  | `42e1652da7d2`  |
| 1203   | No file  | `42e1652da7d2`  |
| 1197   | No file  | `42e1652da7d2`  |
| 1194   | No file  | `42e1652da7d2`  |
| 1192   | No file  | `42e1652da7d2`  |
| 1187   | No file  | `42e1652da7d2`  |
| 1183   | No file  | `42e1652da7d2`  |
| 1177   | No file  | `42e1652da7d2`  |
| 1173   | No file  | `42e1652da7d2`  |
| 1167   | No file  | `42e1652da7d2`  |
| 1164   | No file  | `42e1652da7d2`  |
| 1156   | No file  | `42e1652da7d2`  |
| 1149   | No file  | `42e1652da7d2`  |
| 1144   | No file  | `42e1652da7d2`  |
| 1137   | No file  | `42e1652da7d2`  |
| 1132   | No file  | `42e1652da7d2`  |
| 1127   | No file  | `42e1652da7d2`  |
| 1122   | No file  | `42e1652da7d2`  |
| 1118   | No file  | `42e1652da7d2`  |
| 1114   | No file  | `42e1652da7d2`  |
| 1109   | No file  | `42e1652da7d2`  |
| 1102   | No file  | `42e1652da7d2`  |
| 1096   | No file  | `42e1652da7d2`  |
| 1088   | No file  | `42e1652da7d2`  |
| 1081   | No file  | `42e1652da7d2`  |
| 1076   | No file  | `42e1652da7d2`  |
| 1069   | No file  | `42e1652da7d2`  |
| 1064   | No file  | `42e1652da7d2`  |
| 1058   | No file  | `42e1652da7d2`  |
| 1051   | No file  | `42e1652da7d2`  |
| 1044   | No file  | `42e1652da7d2`  |
| 1036   | No file  | `42e1652da7d2`  |
| 1026   | No file  | `42e1652da7d2`  |
| 1016   | No file  | `42e1652da7d2`  |
| 1009   | No file  | `42e1652da7d2`  |
| 1005   | No file  | `42e1652da7d2`  |
| 1000   | No file  | `42e1652da7d2`  |
| 998    | No file  | `42e1652da7d2`  |
| 990    | No file  | `42e1652da7d2`  |
| 979    | No file  | `42e1652da7d2`  |
| 972    | No file  | `42e1652da7d2`  |
| 963    | No file  | `42e1652da7d2`  |
| 955    | No file  | `42e1652da7d2`  |
| 946    | No file  | `42e1652da7d2`  |
| 938    | No file  | `42e1652da7d2`  |
| 927    | No file  | `42e1652da7d2`  |
| 911    | No file  | `42e1652da7d2`  |
| 904    | No file  | `42e1652da7d2`  |
| 899    | No file  | `42e1652da7d2`  |
| 894    | No file  | `42e1652da7d2`  |
| 885    | No file  | `42e1652da7d2`  |
| 879    | No file  | `42e1652da7d2`  |
| 872    | No file  | `42e1652da7d2`  |
| 864    | No file  | `42e1652da7d2`  |
| 855    | No file  | `42e1652da7d2`  |
| 853    | No file  | `42e1652da7d2`  |
| 845    | No file  | `42e1652da7d2`  |
| 837    | No file  | `42e1652da7d2`  |
| 829    | No file  | `42e1652da7d2`  |
| 822    | No file  | `42e1652da7d2`  |
| 814    | No file  | `42e1652da7d2`  |
| 805    | No file  | `42e1652da7d2`  |
| 794    | No file  | `42e1652da7d2`  |
| 787    | No file  | `42e1652da7d2`  |
| 780    | No file  | `42e1652da7d2`  |
| 771    | No file  | `42e1652da7d2`  |
| 760    | No file  | `42e1652da7d2`  |
| 748    | No file  | `42e1652da7d2`  |
| 741    | No file  | `42e1652da7d2`  |
| 736    | No file  | `42e1652da7d2`  |
| 731    | No file  | `42e1652da7d2`  |
| 723    | No file  | `42e1652da7d2`  |
| 711    | No file  | `42e1652da7d2`  |
| 707    | No file  | `42e1652da7d2`  |
| 697    | No file  | `42e1652da7d2`  |
| 689    | No file  | `42e1652da7d2`  |
| 683    | No file  | `42e1652da7d2`  |
| 678    | No file  | `42e1652da7d2`  |
| 670    | No file  | `42e1652da7d2`  |
| 661    | No file  | `42e1652da7d2`  |
| 656    | No file  | `42e1652da7d2`  |
| 652    | No file  | `42e1652da7d2`  |
| 643    | No file  | `42e1652da7d2`  |
| 637    | No file  | `42e1652da7d2`  |
| 630    | No file  | `42e1652da7d2`  |
| 627    | No file  | `42e1652da7d2`  |
| 621    | No file  | `42e1652da7d2`  |
| 617    | No file  | `42e1652da7d2`  |
| 615    | No file  | `42e1652da7d2`  |
| 606    | No file  | `42e1652da7d2`  |
| 599    | No file  | `42e1652da7d2`  |
| 592    | No file  | `42e1652da7d2`  |
| 586    | No file  | `42e1652da7d2`  |
| 577    | No file  | `42e1652da7d2`  |
| 569    | No file  | `42e1652da7d2`  |
| 561    | No file  | `42e1652da7d2`  |
| 554    | No file  | `42e1652da7d2`  |
| 542    | No file  | `42e1652da7d2`  |
| 532    | No file  | `42e1652da7d2`  |
| 531    | No file  | `42e1652da7d2`  |
| 526    | No file  | `42e1652da7d2`  |
| 521    | No file  | `42e1652da7d2`  |
| 517    | No file  | `42e1652da7d2`  |
| 510    | No file  | `42e1652da7d2`  |
| 508    | No file  | `42e1652da7d2`  |
| 504    | No file  | `42e1652da7d2`  |
| 497    | No file  | `42e1652da7d2`  |
| 491    | No file  | `42e1652da7d2`  |
| 485    | No file  | `42e1652da7d2`  |
| 478    | No file  | `42e1652da7d2`  |
| 472    | No file  | `42e1652da7d2`  |
| 466    | No file  | `42e1652da7d2`  |
| 457    | No file  | `42e1652da7d2`  |
| 452    | No file  | `42e1652da7d2`  |
| 449    | No file  | `42e1652da7d2`  |
| 435    | No file  | `42e1652da7d2`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                               |
| --------------------- | -------- | -------------------------------------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Hand rank names (LOC type 105, `str_id1=hand_rank_key`, `str_id4=0`) and descriptions (`str_id4=1`) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field              | Notes                                        |
| ------------------- | ------------ | ------------------ | -------------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                 |
| `+0x04`             | u32          | count              | Number of rows                               |
| `+0x08`             | Row[count]   | rows               | Rows, back to back. See Row                  |
| `rows+0x00`         | String Table | string_table       | See String Table                             |
| `string_table+0x00` | u32          | string_table_start | Offset of `string_count`, where the rows end |
| `string_table+0x04` | u32          | zero               | Always `0`                                   |

The string table has the shape `exploration.bss` and `npcsimply.bss` use
(`_common/pabr_strings.py`). The rows end exactly at `string_table_start`.

### Row (variable: 48 bytes + lists)

| Offset                | Type                    | Field               | Notes                                                                                                |
| --------------------- | ----------------------- | ------------------- | ---------------------------------------------------------------------------------------------------- |
| `+0x00`               | u32                     | hand_rank_key       | Unique row key, LOC type 105 `str_id1`                                                               |
| `+0x04`               | u8                      | hand_type           | What the hand checks: `0` the eye, `1` the symbol, `2` both. `0` on every row of every client        |
| `+0x05`               | u64                     | target_symbol_count | `0` on every row of every client                                                                     |
| `+0x0D`               | u8[target_symbol_count] | target_symbols      | Card symbols the hand counts (`1` to `4`, see [`yachtbasecard.dbss`](../dbss/yachtbasecard_dbss.md)) |
| `target_symbols+0x00` | u64                     | target_eye_count    | `1` on every row of every client                                                                     |
| `target_symbols+0x08` | u8[target_eye_count]    | target_eyes         | Eye values the hand counts (`1` to `6`), `0` checks no eye                                           |
| `target_eyes+0x00`    | u32                     | target_count        | Number of equal cards the hand needs (`2` to `5`). `0` for none                                      |
| `target_eyes+0x04`    | u32                     | straight_count      | Length of the straight the hand needs (`4` or `5`). `0` for none                                     |
| `target_eyes+0x08`    | u8                      | is_full_house       | `1` on the full house hand (key 11)                                                                  |
| `target_eyes+0x09`    | u8                      | is_two_pair         | `1` on the two pair hand (key 10)                                                                    |
| `target_eyes+0x0A`    | u32                     | made_point          | Fixed points the hand scores. `0` when it scores the card sum                                        |
| `target_eyes+0x0E`    | u8                      | is_sum_point        | `1` when the hand scores the sum of its cards                                                        |
| `target_eyes+0x0F`    | u32                     | icon_texture_index  | String table index of the icon's texture ID (`Combine_Etc_Minigame_Yatzee_Icon_Ones`)                |
| `target_eyes+0x13`    | u32                     | name_kr_index       | String table index of the Korean name                                                                |
| `target_eyes+0x17`    | u32                     | desc_kr_index       | String table index of the Korean description                                                         |

A row is 49 bytes with one eye and no symbol, which is every row of clients
1754 to 3561. No field is padded.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                    |
| ------- | ------------------ | ------------ | -------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; three per row (45 on client 3474)     |
| `+0x04` | pstr[string_count] | strings      | Per row its icon texture ID (UTF-8), name and description (UTF-16) |

## Hand Ranks

On client 3474 the file holds 15 rows. Names are the LOC type 105 English text.

| Key | Name           | Checks                         | Points       |
| --- | -------------- | ------------------------------ | ------------ |
| 1   | Bit o' Ones    | Eye 1                          | Sum          |
| 2   | Bunch o' Twos  | Eye 2                          | Sum          |
| 3   | Lump o' Threes | Eye 3                          | Sum          |
| 4   | Nest o' Fours  | Eye 4                          | Sum          |
| 5   | Clump o' Fives | Eye 5                          | Sum          |
| 6   | Stack o' Sixes | Eye 6                          | Sum          |
| 7   | Mates          | 2 equal cards                  | Sum          |
| 8   | Peak           | 3 equal cards                  | Sum          |
| 9   | Dragon Claw    | 4 equal cards                  | Sum          |
| 10  | Double Trouble | Two pair                       | 15           |
| 11  | Den of Wolves  | Full house                     | 25           |
| 12  | Yar!           | 5 equal cards                  | 50           |
| 13  | Broken Arrow   | Straight of 4                  | 30           |
| 14  | Straight Shot  | Straight of 5                  | 40           |
| 15  | Chance         | None                           | Sum          |

On every row exactly one of `made_point` and `is_sum_point` is set.

## Field Names

The `HandRanking` sheet of the version 1784 server workbook
`datasheet_minigame.xlsm` has the columns `HandRankKey` (`hand_rank_key`),
`HandType` (`hand_type`), `TargetSymbol` (`target_symbols`), `TargetEye`
(`target_eyes`), `IsTwoPair` (`is_two_pair`), `IsFullHouse`
(`is_full_house`), `TargetCount` (`target_count`), `StraightCount`
(`straight_count`), `MadePoint` (`made_point`), `SumPoint` (`is_sum_point`),
`UI_Texture`, `~Name` and `~Desc`. Its 15 rows match the 15 rows of clients
1784 and 3474 in every named column and string, with `<null>` stored as `0`;
the file writes `IsFullHouse` before `IsTwoPair`. The two files are byte for
byte the same. The client Lua reads the strings through
`getIconTextureName()`, `getName()` and `getDesc()` on
`ToClient_getHandRankStaticStatusWrapper(key)`
(`panel_window_minigame_yachtdice_invite_1.luac`).

The `#참조` sheet of the same workbook notes the values: `HandType` `0`
checks the eye only, `1` the symbol only, `2` both; `TargetSymbol` is a
card symbol. Both are `0` or `<null>` on every sheet row. I took their place
and the two counted lists from the game code of client 1784, which accepts up
to 10 eyes.

## Notes

- The LOC type 105 descriptions (`str_id4=1`) follow the Korean ones:
  "Gain the sum of all 1s in points.", "Two pairs. Gain 15 points."
