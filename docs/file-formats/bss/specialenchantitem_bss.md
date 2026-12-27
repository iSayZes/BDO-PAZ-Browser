# `specialenchantitem.bss` Format

## Purpose

The items whose name or icon changes with their enhancement level, one fixed-size
row per item key (`enchant_level << 24 | item_id`) with the level the
client shows, the icon path and the Korean name of that level. It is a compact
copy of the per-level blocks of [`itemenchant.dbss`](../dbss/itemenchant_dbss.md) for
these 551 items, so the per-level icon of a Sovereign weapon or a Fallen God
armor is reachable without walking the 194 MB file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes   | Records              | Row bytes |
| ------ | -------------- | ------------------------ | ------- | -------------------- | --------- |
| 2      | 1731 and later | `specialenchantitem.bss` | 177,031 | 3,117 Item Level Row | 19        |
| 1      | 1348 to 1921   | `specialenchantitem.bss` | 46,058  | 690 Item Level Row   | 18        |

| Layout | File                     | Known             | Unknown         |
| ------ | ------------------------ | ----------------- | --------------- |
| 2      | `specialenchantitem.bss` | 161,446 B (91.2%) | 15,585 B (8.8%) |
| 1      | `specialenchantitem.bss` | 43,298 B (94.0%)  | 2,760 B (6.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `2d99a6dc9007`  |
| 3537   | Layout 2             | `2d99a6dc9007`  |
| 3483   | Layout 2             | `2d99a6dc9007`  |
| 3482   | Layout 2             | `2d99a6dc9007`  |
| 3474   | Layout 2             | `2d99a6dc9007`  |
| 3473   | Layout 2             | `2d99a6dc9007`  |
| 3464   | Layout 2             | `2d99a6dc9007`  |
| 3458   | Layout 2             | `2d99a6dc9007`  |
| 3454   | Layout 2             | `2d99a6dc9007`  |
| 3444   | Layout 2             | `2d99a6dc9007`  |
| 3435   | Layout 2             | `2d99a6dc9007`  |
| 3426   | Layout 2             | `2d99a6dc9007`  |
| 3418   | Layout 2             | `2d99a6dc9007`  |
| 3412   | Layout 2             | `2d99a6dc9007`  |
| 3402   | Layout 2             | `2d99a6dc9007`  |
| 3396   | Layout 2             | `2d99a6dc9007`  |
| 3387   | Layout 2             | `2d99a6dc9007`  |
| 3381   | Layout 2             | `2d99a6dc9007`  |
| 3373   | Layout 2             | `2d99a6dc9007`  |
| 3364   | Layout 2             | `2d99a6dc9007`  |
| 3356   | Layout 2             | `2d99a6dc9007`  |
| 3349   | Layout 2             | `2d99a6dc9007`  |
| 3342   | Layout 2             | `2d99a6dc9007`  |
| 3335   | Layout 2             | `2d99a6dc9007`  |
| 3326   | Layout 2             | `2d99a6dc9007`  |
| 3321   | Layout 2             | `2d99a6dc9007`  |
| 3314   | Layout 2             | `2d99a6dc9007`  |
| 3303   | Layout 2             | `2d99a6dc9007`  |
| 3302   | Layout 2             | `2d99a6dc9007`  |
| 3293   | Layout 2             | `2d99a6dc9007`  |
| 3283   | Layout 2             | `2d99a6dc9007`  |
| 3275   | Layout 2             | `2d99a6dc9007`  |
| 3267   | Layout 2             | `2d99a6dc9007`  |
| 3258   | Layout 2             | `2d99a6dc9007`  |
| 3251   | Layout 2             | `2d99a6dc9007`  |
| 3242   | Layout 2             | `2d99a6dc9007`  |
| 3235   | Layout 2             | `2d99a6dc9007`  |
| 3229   | Layout 2             | `2d99a6dc9007`  |
| 3212   | Layout 2             | `2d99a6dc9007`  |
| 3203   | Layout 2             | `2d99a6dc9007`  |
| 3193   | Layout 2             | `2d99a6dc9007`  |
| 3186   | Layout 2             | `2d99a6dc9007`  |
| 3177   | Layout 2             | `2d99a6dc9007`  |
| 3169   | Layout 2             | `2d99a6dc9007`  |
| 3158   | Layout 2             | `2d99a6dc9007`  |
| 3151   | Layout 2             | `2d99a6dc9007`  |
| 3144   | Layout 2             | `2d99a6dc9007`  |
| 3133   | Layout 2             | `2d99a6dc9007`  |
| 3125   | Layout 2             | `2d99a6dc9007`  |
| 3118   | Layout 2             | `2d99a6dc9007`  |
| 3111   | Layout 2             | `2d99a6dc9007`  |
| 3103   | Layout 2             | `2d99a6dc9007`  |
| 3095   | Layout 2             | `2d99a6dc9007`  |
| 3086   | Layout 2             | `2d99a6dc9007`  |
| 3072   | Layout 2             | `2d99a6dc9007`  |
| 3062   | Layout 2             | `2d99a6dc9007`  |
| 3052   | Layout 2             | `2d99a6dc9007`  |
| 3045   | Layout 2             | `2d99a6dc9007`  |
| 3037   | Layout 2             | `2d99a6dc9007`  |
| 3030   | Layout 2             | `2d99a6dc9007`  |
| 3021   | Layout 2             | `2d99a6dc9007`  |
| 3012   | Layout 2             | `2d99a6dc9007`  |
| 3002   | Layout 2             | `2d99a6dc9007`  |
| 2995   | Layout 2             | `2d99a6dc9007`  |
| 2987   | Layout 2             | `2d99a6dc9007`  |
| 2978   | Layout 2             | `2d99a6dc9007`  |
| 2970   | Layout 2             | `2d99a6dc9007`  |
| 2959   | Layout 2             | `2d99a6dc9007`  |
| 2951   | Layout 2             | `2d99a6dc9007`  |
| 2942   | Layout 2             | `2d99a6dc9007`  |
| 2935   | Layout 2             | `2d99a6dc9007`  |
| 2932   | Layout 2             | `2d99a6dc9007`  |
| 2923   | Layout 2             | `2d99a6dc9007`  |
| 2919   | Layout 2             | `2d99a6dc9007`  |
| 2907   | Layout 2             | `2d99a6dc9007`  |
| 2900   | Layout 2             | `2d99a6dc9007`  |
| 2891   | Layout 2             | `2d99a6dc9007`  |
| 2882   | Layout 2             | `2d99a6dc9007`  |
| 2872   | Layout 2             | `2d99a6dc9007`  |
| 2863   | Layout 2             | `2d99a6dc9007`  |
| 2855   | Layout 2             | `2d99a6dc9007`  |
| 2849   | Layout 2             | `2d99a6dc9007`  |
| 2844   | Layout 2             | `2d99a6dc9007`  |
| 2834   | Layout 2             | `2d99a6dc9007`  |
| 2825   | Layout 2             | `2d99a6dc9007`  |
| 2819   | Layout 2             | `2d99a6dc9007`  |
| 2811   | Layout 2             | `2d99a6dc9007`  |
| 2803   | Layout 2             | `2d99a6dc9007`  |
| 2794   | Layout 2             | `2d99a6dc9007`  |
| 2783   | Layout 2             | `2d99a6dc9007`  |
| 2774   | Layout 2             | `2d99a6dc9007`  |
| 2765   | Layout 2             | `2d99a6dc9007`  |
| 2756   | Layout 2             | `2d99a6dc9007`  |
| 2750   | Layout 2             | `2d99a6dc9007`  |
| 2743   | Layout 2             | `2d99a6dc9007`  |
| 2736   | Layout 2             | `2d99a6dc9007`  |
| 2726   | Layout 2             | `2d99a6dc9007`  |
| 2717   | Layout 2             | `2d99a6dc9007`  |
| 2709   | Layout 2             | `2d99a6dc9007`  |
| 2703   | Layout 2             | `2d99a6dc9007`  |
| 2695   | Layout 2             | `2d99a6dc9007`  |
| 2684   | Layout 2             | `2d99a6dc9007`  |
| 2672   | Layout 2             | `2d99a6dc9007`  |
| 2665   | Layout 2             | `2d99a6dc9007`  |
| 2657   | Layout 2             | `2d99a6dc9007`  |
| 2649   | Layout 2             | `2d99a6dc9007`  |
| 2644   | Layout 2             | `2d99a6dc9007`  |
| 2637   | Layout 2             | `2d99a6dc9007`  |
| 2629   | Layout 2             | `2d99a6dc9007`  |
| 2619   | Layout 2             | `2d99a6dc9007`  |
| 2612   | Layout 2             | `2d99a6dc9007`  |
| 2606   | Layout 2             | `2d99a6dc9007`  |
| 2602   | Layout 2             | `2d99a6dc9007`  |
| 2601   | Layout 2             | `2d99a6dc9007`  |
| 2592   | Layout 2             | `2d99a6dc9007`  |
| 2583   | Layout 2             | `2d99a6dc9007`  |
| 2575   | Layout 2             | `2d99a6dc9007`  |
| 2567   | Layout 2             | `2d99a6dc9007`  |
| 2560   | Layout 2             | `2d99a6dc9007`  |
| 2553   | Layout 2             | `2d99a6dc9007`  |
| 2545   | Layout 2             | `2d99a6dc9007`  |
| 2538   | Layout 2             | `2d99a6dc9007`  |
| 2529   | Layout 2             | `2d99a6dc9007`  |
| 2519   | Layout 2             | `2d99a6dc9007`  |
| 2513   | Layout 2             | `2d99a6dc9007`  |
| 2510   | Layout 2             | `2d99a6dc9007`  |
| 2507   | Layout 2             | `2d99a6dc9007`  |
| 2503   | Layout 2             | `2d99a6dc9007`  |
| 2498   | Layout 2             | `2d99a6dc9007`  |
| 2492   | Layout 2             | `2d99a6dc9007`  |
| 2487   | Layout 2             | `2d99a6dc9007`  |
| 2480   | Layout 2             | `2d99a6dc9007`  |
| 2474   | Layout 2             | `2d99a6dc9007`  |
| 2468   | Layout 2             | `2d99a6dc9007`  |
| 2460   | Layout 2             | `2d99a6dc9007`  |
| 2453   | Layout 2             | `2d99a6dc9007`  |
| 2444   | Layout 2             | `2d99a6dc9007`  |
| 2438   | Layout 2             | `2d99a6dc9007`  |
| 2434   | Layout 2             | `2d99a6dc9007`  |
| 2429   | Layout 2             | `2d99a6dc9007`  |
| 2421   | Layout 2             | `2d99a6dc9007`  |
| 2414   | Layout 2             | `2d99a6dc9007`  |
| 2407   | Layout 2             | `2d99a6dc9007`  |
| 2401   | Layout 2             | `2d99a6dc9007`  |
| 2397   | Layout 2             | `2d99a6dc9007`  |
| 2393   | Layout 2             | `2d99a6dc9007`  |
| 2384   | Layout 2             | `2d99a6dc9007`  |
| 2378   | Layout 2             | `2d99a6dc9007`  |
| 2372   | Layout 2             | `2d99a6dc9007`  |
| 2358   | Layout 2             | `2d99a6dc9007`  |
| 2352   | Layout 2             | `2d99a6dc9007`  |
| 2347   | Layout 2             | `2d99a6dc9007`  |
| 2343   | Layout 2             | `2d99a6dc9007`  |
| 2335   | Layout 2             | `2d99a6dc9007`  |
| 2327   | Layout 2             | `2d99a6dc9007`  |
| 2324   | Layout 2             | `2d99a6dc9007`  |
| 2319   | Layout 2             | `2d99a6dc9007`  |
| 2313   | Layout 2             | `2d99a6dc9007`  |
| 2308   | Layout 2             | `2d99a6dc9007`  |
| 2302   | Layout 2             | `2d99a6dc9007`  |
| 2295   | Layout 2             | `2d99a6dc9007`  |
| 2290   | Layout 2             | `2d99a6dc9007`  |
| 2284   | Layout 2             | `2d99a6dc9007`  |
| 2276   | Layout 2             | `2d99a6dc9007`  |
| 2269   | Layout 2             | `2d99a6dc9007`  |
| 2259   | Layout 2             | `2d99a6dc9007`  |
| 2250   | Layout 2             | `2d99a6dc9007`  |
| 2243   | Layout 2             | `2d99a6dc9007`  |
| 2235   | Layout 2             | `2d99a6dc9007`  |
| 2229   | Layout 2             | `2d99a6dc9007`  |
| 2224   | Layout 2             | `2d99a6dc9007`  |
| 2218   | Layout 2             | `2d99a6dc9007`  |
| 2215   | Layout 2             | `2d99a6dc9007`  |
| 2207   | Layout 2             | `2d99a6dc9007`  |
| 2203   | Layout 2             | `2d99a6dc9007`  |
| 2196   | Layout 2             | `2d99a6dc9007`  |
| 2192   | Layout 2             | `2d99a6dc9007`  |
| 2189   | Layout 2             | `2d99a6dc9007`  |
| 2183   | Layout 2             | `2d99a6dc9007`  |
| 2179   | Layout 2             | `2d99a6dc9007`  |
| 2171   | Layout 2             | `2d99a6dc9007`  |
| 2163   | Layout 2             | `2d99a6dc9007`  |
| 2156   | Layout 2             | `2d99a6dc9007`  |
| 2151   | Layout 2             | `2d99a6dc9007`  |
| 2147   | Layout 2             | `2d99a6dc9007`  |
| 2142   | Layout 2             | `2d99a6dc9007`  |
| 2138   | Layout 2             | `2d99a6dc9007`  |
| 2134   | Layout 2             | `2d99a6dc9007`  |
| 2130   | Layout 2             | `2d99a6dc9007`  |
| 2122   | Layout 2             | `2d99a6dc9007`  |
| 2107   | Layout 2             | `2d99a6dc9007`  |
| 2098   | Layout 2             | `2d99a6dc9007`  |
| 2089   | Layout 2             | `2d99a6dc9007`  |
| 2081   | Layout 2             | `2d99a6dc9007`  |
| 2073   | Layout 2             | `2d99a6dc9007`  |
| 2067   | Layout 2             | `2d99a6dc9007`  |
| 2063   | Layout 2             | `2d99a6dc9007`  |
| 2059   | Layout 2             | `2d99a6dc9007`  |
| 2052   | Layout 2             | `2d99a6dc9007`  |
| 2044   | Layout 2             | `2d99a6dc9007`  |
| 2039   | Layout 2             | `2d99a6dc9007`  |
| 2032   | Layout 2             | `2d99a6dc9007`  |
| 2025   | Layout 2             | `2d99a6dc9007`  |
| 2011   | Layout 2             | `2d99a6dc9007`  |
| 2005   | Layout 2             | `2d99a6dc9007`  |
| 2000   | Layout 2             | `2d99a6dc9007`  |
| 1996   | Layout 2             | `2d99a6dc9007`  |
| 1991   | Layout 2             | `2d99a6dc9007`  |
| 1985   | Layout 2             | `2d99a6dc9007`  |
| 1980   | Layout 2             | `2d99a6dc9007`  |
| 1969   | Layout 2             | `2d99a6dc9007`  |
| 1964   | Layout 2             | `2d99a6dc9007`  |
| 1958   | Layout 2             | `2d99a6dc9007`  |
| 1950   | Layout 2             | `2d99a6dc9007`  |
| 1945   | Layout 2             | `2d99a6dc9007`  |
| 1937   | Layout 2             | `2d99a6dc9007`  |
| 1933   | Layout 2             | `2d99a6dc9007`  |
| 1927   | Layout 2             | `2d99a6dc9007`  |
| 1921   | Layout 1             | `2d99a6dc9007`  |
| 1914   | No documented layout | `2d99a6dc9007`  |
| 1908   | Layout 2             | `2d99a6dc9007`  |
| 1897   | Layout 2             | `2d99a6dc9007`  |
| 1892   | Layout 2             | `2d99a6dc9007`  |
| 1886   | Layout 2             | `2d99a6dc9007`  |
| 1881   | Layout 2             | `2d99a6dc9007`  |
| 1871   | Layout 2             | `2d99a6dc9007`  |
| 1866   | Layout 2             | `2d99a6dc9007`  |
| 1862   | Layout 2             | `2d99a6dc9007`  |
| 1854   | Layout 2             | `2d99a6dc9007`  |
| 1846   | Layout 2             | `2d99a6dc9007`  |
| 1838   | Layout 2             | `2d99a6dc9007`  |
| 1832   | Layout 2             | `2d99a6dc9007`  |
| 1826   | Layout 2             | `2d99a6dc9007`  |
| 1822   | Layout 2             | `2d99a6dc9007`  |
| 1818   | Layout 2             | `2d99a6dc9007`  |
| 1804   | Layout 2             | `2d99a6dc9007`  |
| 1794   | Layout 2             | `2d99a6dc9007`  |
| 1790   | Layout 2             | `2d99a6dc9007`  |
| 1784   | Layout 2             | `2d99a6dc9007`  |
| 1774   | Layout 2             | `2d99a6dc9007`  |
| 1771   | Layout 2             | `2d99a6dc9007`  |
| 1762   | Layout 2             | `2d99a6dc9007`  |
| 1759   | Layout 2             | `2d99a6dc9007`  |
| 1754   | Layout 2             | `2d99a6dc9007`  |
| 1749   | Layout 2             | `2d99a6dc9007`  |
| 1743   | Layout 2             | `2d99a6dc9007`  |
| 1737   | Layout 2             | `2d99a6dc9007`  |
| 1731   | Layout 2             | `2d99a6dc9007`  |
| 1725   | Layout 1             | `2d99a6dc9007`  |
| 1717   | Layout 1             | `2d99a6dc9007`  |
| 1710   | Layout 1             | `2d99a6dc9007`  |
| 1704   | Layout 1             | `2d99a6dc9007`  |
| 1698   | Layout 1             | `2d99a6dc9007`  |
| 1690   | Layout 1             | `2d99a6dc9007`  |
| 1685   | Layout 1             | `2d99a6dc9007`  |
| 1680   | Layout 1             | `2d99a6dc9007`  |
| 1674   | Layout 1             | `2d99a6dc9007`  |
| 1668   | Layout 1             | `2d99a6dc9007`  |
| 1659   | Layout 1             | `2d99a6dc9007`  |
| 1649   | Layout 1             | `2d99a6dc9007`  |
| 1642   | Layout 1             | `2d99a6dc9007`  |
| 1636   | Layout 1             | `2d99a6dc9007`  |
| 1628   | Layout 1             | `2d99a6dc9007`  |
| 1622   | Layout 1             | `2d99a6dc9007`  |
| 1614   | Layout 1             | `2d99a6dc9007`  |
| 1608   | Layout 1             | `2d99a6dc9007`  |
| 1602   | Layout 1             | `2d99a6dc9007`  |
| 1598   | Layout 1             | `2d99a6dc9007`  |
| 1594   | Layout 1             | `2d99a6dc9007`  |
| 1590   | Layout 1             | `2d99a6dc9007`  |
| 1587   | Layout 1             | `2d99a6dc9007`  |
| 1584   | Layout 1             | `2d99a6dc9007`  |
| 1579   | Layout 1             | `2d99a6dc9007`  |
| 1572   | Layout 1             | `2d99a6dc9007`  |
| 1565   | Layout 1             | `2d99a6dc9007`  |
| 1559   | Layout 1             | `2d99a6dc9007`  |
| 1554   | Layout 1             | `2d99a6dc9007`  |
| 1547   | Layout 1             | `2d99a6dc9007`  |
| 1537   | Layout 1             | `2d99a6dc9007`  |
| 1529   | Layout 1             | `2d99a6dc9007`  |
| 1524   | Layout 1             | `2d99a6dc9007`  |
| 1519   | Layout 1             | `2d99a6dc9007`  |
| 1509   | Layout 1             | `2d99a6dc9007`  |
| 1506   | Layout 1             | `2d99a6dc9007`  |
| 1504   | Layout 1             | `2d99a6dc9007`  |
| 1500   | Layout 1             | `2d99a6dc9007`  |
| 1493   | Layout 1             | `2d99a6dc9007`  |
| 1489   | Layout 1             | `2d99a6dc9007`  |
| 1485   | Layout 1             | `2d99a6dc9007`  |
| 1481   | Layout 1             | `2d99a6dc9007`  |
| 1474   | Layout 1             | `2d99a6dc9007`  |
| 1466   | Layout 1             | `2d99a6dc9007`  |
| 1462   | Layout 1             | `2d99a6dc9007`  |
| 1459   | Layout 1             | `2d99a6dc9007`  |
| 1453   | Layout 1             | `2d99a6dc9007`  |
| 1450   | Layout 1             | `2d99a6dc9007`  |
| 1445   | Layout 1             | `2d99a6dc9007`  |
| 1439   | Layout 1             | `2d99a6dc9007`  |
| 1433   | Layout 1             | `2d99a6dc9007`  |
| 1430   | Layout 1             | `2d99a6dc9007`  |
| 1426   | Layout 1             | `2d99a6dc9007`  |
| 1421   | Layout 1             | `2d99a6dc9007`  |
| 1417   | Layout 1             | `2d99a6dc9007`  |
| 1416   | Layout 1             | `2d99a6dc9007`  |
| 1409   | Layout 1             | `2d99a6dc9007`  |
| 1405   | Layout 1             | `2d99a6dc9007`  |
| 1401   | Layout 1             | `2d99a6dc9007`  |
| 1396   | Layout 1             | `2d99a6dc9007`  |
| 1391   | Layout 1             | `2d99a6dc9007`  |
| 1390   | Layout 1             | `2d99a6dc9007`  |
| 1386   | Layout 1             | `2d99a6dc9007`  |
| 1381   | Layout 1             | `2d99a6dc9007`  |
| 1379   | Layout 1             | `2d99a6dc9007`  |
| 1372   | Layout 1             | `2d99a6dc9007`  |
| 1366   | Layout 1             | `2d99a6dc9007`  |
| 1364   | Layout 1             | `2d99a6dc9007`  |
| 1363   | Layout 1             | `2d99a6dc9007`  |
| 1360   | Layout 1             | `2d99a6dc9007`  |
| 1358   | Layout 1             | `2d99a6dc9007`  |
| 1355   | Layout 1             | `2d99a6dc9007`  |
| 1351   | Layout 1             | `2d99a6dc9007`  |
| 1348   | Layout 1             | `2d99a6dc9007`  |
| 1346   | No file              | `2d99a6dc9007`  |
| 1341   | No file              | `2d99a6dc9007`  |
| 1340   | No file              | `2d99a6dc9007`  |
| 1338   | No file              | `2d99a6dc9007`  |
| 1335   | No file              | `2d99a6dc9007`  |
| 1333   | No file              | `2d99a6dc9007`  |
| 1329   | No file              | `2d99a6dc9007`  |
| 1327   | No file              | `2d99a6dc9007`  |
| 1324   | No file              | `2d99a6dc9007`  |
| 1321   | No file              | `2d99a6dc9007`  |
| 1319   | No file              | `2d99a6dc9007`  |
| 1318   | No file              | `2d99a6dc9007`  |
| 1316   | No file              | `2d99a6dc9007`  |
| 1313   | No file              | `2d99a6dc9007`  |
| 1311   | No file              | `2d99a6dc9007`  |
| 1309   | No file              | `2d99a6dc9007`  |
| 1304   | No file              | `2d99a6dc9007`  |
| 1292   | No file              | `2d99a6dc9007`  |
| 1286   | No file              | `2d99a6dc9007`  |
| 1280   | No file              | `2d99a6dc9007`  |
| 1276   | No file              | `2d99a6dc9007`  |
| 1267   | No file              | `2d99a6dc9007`  |
| 1261   | No file              | `2d99a6dc9007`  |
| 1256   | No file              | `2d99a6dc9007`  |
| 1250   | No file              | `2d99a6dc9007`  |
| 1246   | No file              | `2d99a6dc9007`  |
| 1239   | No file              | `2d99a6dc9007`  |
| 1230   | No file              | `2d99a6dc9007`  |
| 1226   | No file              | `2d99a6dc9007`  |
| 1220   | No file              | `2d99a6dc9007`  |
| 1217   | No file              | `2d99a6dc9007`  |
| 1211   | No file              | `2d99a6dc9007`  |
| 1210   | No file              | `2d99a6dc9007`  |
| 1208   | No file              | `2d99a6dc9007`  |
| 1203   | No file              | `2d99a6dc9007`  |
| 1197   | No file              | `2d99a6dc9007`  |
| 1194   | No file              | `2d99a6dc9007`  |
| 1192   | No file              | `2d99a6dc9007`  |
| 1187   | No file              | `2d99a6dc9007`  |
| 1183   | No file              | `2d99a6dc9007`  |
| 1177   | No file              | `2d99a6dc9007`  |
| 1173   | No file              | `2d99a6dc9007`  |
| 1167   | No file              | `2d99a6dc9007`  |
| 1164   | No file              | `2d99a6dc9007`  |
| 1156   | No file              | `2d99a6dc9007`  |
| 1149   | No file              | `2d99a6dc9007`  |
| 1144   | No file              | `2d99a6dc9007`  |
| 1137   | No file              | `2d99a6dc9007`  |
| 1132   | No file              | `2d99a6dc9007`  |
| 1127   | No file              | `2d99a6dc9007`  |
| 1122   | No file              | `2d99a6dc9007`  |
| 1118   | No file              | `2d99a6dc9007`  |
| 1114   | No file              | `2d99a6dc9007`  |
| 1109   | No file              | `2d99a6dc9007`  |
| 1102   | No file              | `2d99a6dc9007`  |
| 1096   | No file              | `2d99a6dc9007`  |
| 1088   | No file              | `2d99a6dc9007`  |
| 1081   | No file              | `2d99a6dc9007`  |
| 1076   | No file              | `2d99a6dc9007`  |
| 1069   | No file              | `2d99a6dc9007`  |
| 1064   | No file              | `2d99a6dc9007`  |
| 1058   | No file              | `2d99a6dc9007`  |
| 1051   | No file              | `2d99a6dc9007`  |
| 1044   | No file              | `2d99a6dc9007`  |
| 1036   | No file              | `2d99a6dc9007`  |
| 1026   | No file              | `2d99a6dc9007`  |
| 1016   | No file              | `2d99a6dc9007`  |
| 1009   | No file              | `2d99a6dc9007`  |
| 1005   | No file              | `2d99a6dc9007`  |
| 1000   | No file              | `2d99a6dc9007`  |
| 998    | No file              | `2d99a6dc9007`  |
| 990    | No file              | `2d99a6dc9007`  |
| 979    | No file              | `2d99a6dc9007`  |
| 972    | No file              | `2d99a6dc9007`  |
| 963    | No file              | `2d99a6dc9007`  |
| 955    | No file              | `2d99a6dc9007`  |
| 946    | No file              | `2d99a6dc9007`  |
| 938    | No file              | `2d99a6dc9007`  |
| 927    | No file              | `2d99a6dc9007`  |
| 911    | No file              | `2d99a6dc9007`  |
| 904    | No file              | `2d99a6dc9007`  |
| 899    | No file              | `2d99a6dc9007`  |
| 894    | No file              | `2d99a6dc9007`  |
| 885    | No file              | `2d99a6dc9007`  |
| 879    | No file              | `2d99a6dc9007`  |
| 872    | No file              | `2d99a6dc9007`  |
| 864    | No file              | `2d99a6dc9007`  |
| 855    | No file              | `2d99a6dc9007`  |
| 853    | No file              | `2d99a6dc9007`  |
| 845    | No file              | `2d99a6dc9007`  |
| 837    | No file              | `2d99a6dc9007`  |
| 829    | No file              | `2d99a6dc9007`  |
| 822    | No file              | `2d99a6dc9007`  |
| 814    | No file              | `2d99a6dc9007`  |
| 805    | No file              | `2d99a6dc9007`  |
| 794    | No file              | `2d99a6dc9007`  |
| 787    | No file              | `2d99a6dc9007`  |
| 780    | No file              | `2d99a6dc9007`  |
| 771    | No file              | `2d99a6dc9007`  |
| 760    | No file              | `2d99a6dc9007`  |
| 748    | No file              | `2d99a6dc9007`  |
| 741    | No file              | `2d99a6dc9007`  |
| 736    | No file              | `2d99a6dc9007`  |
| 731    | No file              | `2d99a6dc9007`  |
| 723    | No file              | `2d99a6dc9007`  |
| 711    | No file              | `2d99a6dc9007`  |
| 707    | No file              | `2d99a6dc9007`  |
| 697    | No file              | `2d99a6dc9007`  |
| 689    | No file              | `2d99a6dc9007`  |
| 683    | No file              | `2d99a6dc9007`  |
| 678    | No file              | `2d99a6dc9007`  |
| 670    | No file              | `2d99a6dc9007`  |
| 661    | No file              | `2d99a6dc9007`  |
| 656    | No file              | `2d99a6dc9007`  |
| 652    | No file              | `2d99a6dc9007`  |
| 643    | No file              | `2d99a6dc9007`  |
| 637    | No file              | `2d99a6dc9007`  |
| 630    | No file              | `2d99a6dc9007`  |
| 627    | No file              | `2d99a6dc9007`  |
| 621    | No file              | `2d99a6dc9007`  |
| 617    | No file              | `2d99a6dc9007`  |
| 615    | No file              | `2d99a6dc9007`  |
| 606    | No file              | `2d99a6dc9007`  |
| 599    | No file              | `2d99a6dc9007`  |
| 592    | No file              | `2d99a6dc9007`  |
| 586    | No file              | `2d99a6dc9007`  |
| 577    | No file              | `2d99a6dc9007`  |
| 569    | No file              | `2d99a6dc9007`  |
| 561    | No file              | `2d99a6dc9007`  |
| 554    | No file              | `2d99a6dc9007`  |
| 542    | No file              | `2d99a6dc9007`  |
| 532    | No file              | `2d99a6dc9007`  |
| 531    | No file              | `2d99a6dc9007`  |
| 526    | No file              | `2d99a6dc9007`  |
| 521    | No file              | `2d99a6dc9007`  |
| 517    | No file              | `2d99a6dc9007`  |
| 510    | No file              | `2d99a6dc9007`  |
| 508    | No file              | `2d99a6dc9007`  |
| 504    | No file              | `2d99a6dc9007`  |
| 497    | No file              | `2d99a6dc9007`  |
| 491    | No file              | `2d99a6dc9007`  |
| 485    | No file              | `2d99a6dc9007`  |
| 478    | No file              | `2d99a6dc9007`  |
| 472    | No file              | `2d99a6dc9007`  |
| 466    | No file              | `2d99a6dc9007`  |
| 457    | No file              | `2d99a6dc9007`  |
| 452    | No file              | `2d99a6dc9007`  |
| 449    | No file              | `2d99a6dc9007`  |
| 435    | No file              | `2d99a6dc9007`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                  |
| --------------------- | -------- | --------------------------------------------------------------------- |
| `itemenchant.dbss`    | Optional | Full item records; every row here has a level block there             |
| `languagedata_en.loc` | Optional | English names, LOC type 79, `str_id1` = item ID, `str_id2` = level    |

All multi-byte values are little-endian.

## Layout 2

### File Layout

The shared PABR string table layout of `buffsimply.bss`, `npcsimply.bss` and
`plantexchangegroup.bss` (`_common/pabr_strings.py`).

| Offset              | Type                  | Field        | Notes                                          |
| ------------------- | --------------------- | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]               | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32                   | count        | Number of rows; 3,081 on client 3458           |
| `+0x08`             | Item Level Row[count] | rows         | See Item Level Row                             |
| `rows+0x00`         | String Table          | string_table | See String Table                               |
| `string_table+0x00` | u32                   | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32                   | zero         | Always 0                                       |

The rows follow `itemenchantoffset.dbss` key order exactly, which is neither
ascending nor descending (the first row is item 736815 at level 20).

### Item Level Row (19 bytes)

Fields are unaligned. The table is the order of client 1927 and later. Clients
1731 to 1908 have rows of the same size with `family_name_exception` at `+0x12`
and no `unknown_12`, see Flag Order. The row counts are from client 3458.

| Offset  | Type     | Field         | Notes                                                                    |
| ------- | -------- | ------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32      | item_key      | `enchant_level << 24 \| item_id` (`_common/item_key.py`); unique          |
| `+0x04` | u8       | display_level | The level the client shows, on the weapon scale; see Display Level below |
| `+0x05` | u32      | icon_ref      | String table index of the icon path; never empty                         |
| `+0x09` | u32      | name_ref      | String table index of the Korean name; never empty                       |
| `+0x0D` | u32      | unknown_0d    | Always `0`; see Field Names                                              |
| `+0x11` | u8       | family_name_exception | `1` in 2,481 rows. The same in every row of one item, see Field Names |
| `+0x12` | u8       | unknown_12    | `1` in 2,409 rows. The same in every row of one item, see Open Questions |

### String Table (variable: 4 bytes + strings)

3,253 strings on client 3458, all referenced. `icon_ref` and `name_ref` index
the same table but never share an entry: 500 are icon paths, the other 2,753
names. Unlike `buffsimply.bss` there is no `"0"` or empty entry. Repeated
values are stored once, so levels that keep an icon point at the same entry.

| Offset  | Type               | Field        | Notes                |
| ------- | ------------------ | ------------ | -------------------- |
| `+0x00` | u32                | string_count | 3,253 on client 3458 |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries  |

## Layout 1

The row has no `unknown_12`. Only the Item Level Row differs from Layout 2.

### Item Level Row (18 bytes)

| Offset  | Type | Field                 | Notes                                        |
| ------- | ---- | --------------------- | -------------------------------------------- |
| `+0x00` | u32  | item_key              |                                              |
| `+0x04` | u8   | display_level         |                                              |
| `+0x05` | u32  | icon_ref              |                                              |
| `+0x09` | u32  | name_ref              |                                              |
| `+0x0D` | u32  | unknown_0d            |                                              |
| `+0x11` | u8   | family_name_exception | `0` up to client 1725, see Flag Order        |

## Field Names

The rows are the `Enchant_Special` sheet (`ItemKey`, `Enchant`,
`EnchantImage`, `ItemName`, `ItemIcon`, `FamilyNameException`) of the
version 1784 server datasheets. `display_level` is `EnchantImage`.

`family_name_exception` is `FamilyNameException`. In a private server's file on
client 1784 the byte at `+0x12` equals the column on all 1,020 rows (852 `1`,
168 `0`). The official file of client 1784 has 174 rows, and only the 6 rows of
Fallen God's Armor (719898) hold `1`. The game code of client 1784 reads
`+0x12` as this column too. The column's Korean comment says that enhancing gear
to V (PEN) engraves the crafter's family name when the item is not bound
(`VestedType` `0`), and that `1` turns the engraving off even on success. It
was added so Fallen God's Armor, which reaches V at +5 like an accessory, does
not take the buyer's name after a sale.

`unknown_0d` has no column and is `0` on every row of every client.

## Flag Order

The bytes after `name_ref` changed four times. The Fallen God's Armor items
(719897 and 719898), the reason for the sheet column, show where
`family_name_exception` went: their `1` is at `+0x12` on client 1908 and at
`+0x11` on clients 1921 and 1927.

| Clients        | Row bytes | From `+0x0D` on                                              |
| -------------- | --------- | ------------------------------------------------------------ |
| 1348 to 1725   | 18        | a u8 and a u32, both `0`. The sheet has no `FamilyNameException` yet |
| 1731 to 1908   | 19        | a u8 and a u32, both `0`, then `family_name_exception`       |
| 1914           | 17        | u32 `unknown_0d`, no flag. No layout reads it                |
| 1921           | 18        | u32 `unknown_0d`, `family_name_exception`                    |
| 1927 and later | 19        | u32 `unknown_0d`, `family_name_exception`, `unknown_12`      |

The file does not show which order a 19-byte row has, and the doc check reads
only the file, so both orders are Layout 2. The parser picks the order by the
client. Without a known client it reads the newer one, which puts the flag of a
client 1731 to 1908 file in `unknown_12`.

## Display Level

The client reads this byte through `ToClient_getSpecialEnchantDisplayLevel`
(`include/global_util_ui_slot.luac`, the item tooltips, the enhancement window) and
passes it to `HighRomaEnchantLevel_ReplaceString`, so it is the level drawn on
the item slot, which can differ from the stored `enchant_level`. It uses the
weapon scale: `1` to `15` are `+1` to `+15`, `16` to `25` are the grades
below. The grade names are confirmed by LOC type 79, whose name of every row
at display level 16 to 25 starts with that grade (`PRI: Fiery Sovereign
Mareca`), 219 rows each on client 3458.

| Value | Grade |
| ----- | ----- |
| 16    | PRI   |
| 17    | DUO   |
| 18    | TRI   |
| 19    | TET   |
| 20    | PEN   |
| 21    | HEX   |
| 22    | SEP   |
| 23    | OCT   |
| 24    | NOV   |
| 25    | DEC   |

## Notes

- Checked against `itemenchant.dbss` on client 3458: every row's key has a
  block there, and the first string of that block is the same icon path in all
  3,081 rows. 1,356 rows store an icon that differs from the item's level-0
  icon, over 189 paths that no base item uses (`00747201_02.dds`). The
  `ITEM_ICON` index, read from level-0 blocks only, cannot reach them.
- The app builds its per-level item icon lookup index
  (`IndexKind.ITEM_KEY_ICON`, read through `IconKind.ITEM_KEY` and
  `item_key_icon_path()`) from this file.
- LOC type 79 names all 3,081 rows. In 2,250 the name differs from the item's
  LOC type 0 name: a grade prefix (`DEC: Fiery Sovereign Mareca`) or a new
  word for the stage (`Desperate Dahn's Gloves` at level 1, `Wailing Dahn's
  Gloves` at level 4).
- LOC type 79 reaches past this file: 5,298 rows over 925 items on client
  3458, among them accessories such as `Preonne Belt` whose every level
  repeats the item name. Level 0 always matches the LOC type 0 name, and a
  name that differs never repeats across the levels of one item, so
  `item_key_text()` (`_common/item_key.py`) shows it without the level
  suffix in every item list. Five more rows key Fallen God's Armor (719898)
  by its packed item key with `str_id2` 0; they repeat the item ID rows.
- All 500 icon paths exist on client 3458 once resolved under
  `ui_texture/icon/` and lowercased, as for `itemenchant.dbss`.
- The 551 items fall into four shapes on client 3458:

  | Rows per item | Items | `enchant_level` | `display_level`             | `family_name_exception`, `unknown_12` | Example             |
  | ------------- | ----- | --------------- | --------------------------- | -------------------------- | ------------------------------ |
  | 1             | 292   | 20              | 20                          | 0, 0                       | Earthshaking Nouver Shuriken   |
  | 6             | 12    | 0 to 5          | 20 at every level           | 1, 0                       | Dahn's Gloves (930905)         |
  | 11            | 28    | 0 to 10         | same as the level           | 0, 0                       | Preonne Ring                   |
  | 11            | 219   | 0 to 10         | 0, then 16 to 25 (PRI to DEC) | 1, 1                     | Fiery Sovereign Mareca         |

  An item with rows here has a row for every level from 0 to its
  `itemenchant.dbss` maximum, except the 292 single-row items, which list only
  level 20.

## Open Questions

### What `unknown_12` Marks

It is a flag per item. On client 3458 it is `1` on exactly the items whose
display level jumps to the grade scale (0, then 16 to 25). The sheet of client
1784 has no column for it, since the byte is new on client 1927. The client Lua
names `isSpecialEnchantItem` and `isSpecialAccessory` next to the display level
call, but neither is shown to read this file.

### Why More Items Set `family_name_exception`

On client 3458 it is `1` on exactly the items whose name changes between their
levels (231 items). The 28 Preonne-style items keep one name and store `0`, and
the 292 single-row items cannot vary. On client 1908 only Fallen God's Armor
(719897 and 719898, 12 rows) sets it, on client 1921 it is `1` on 516 of 690
rows. Why the other items joined is open.
