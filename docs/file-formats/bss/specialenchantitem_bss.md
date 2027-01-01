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
| 2      | `specialenchantitem.bss` | 164,563 B (93.0%) | 12,468 B (7.0%) |
| 1      | `specialenchantitem.bss` | 43,298 B (94.0%)  | 2,760 B (6.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `b2089fbf9649`  |
| 3561   | Layout 2             | `b2089fbf9649`  |
| 3537   | Layout 2             | `b2089fbf9649`  |
| 3483   | Layout 2             | `b2089fbf9649`  |
| 3482   | Layout 2             | `b2089fbf9649`  |
| 3474   | Layout 2             | `b2089fbf9649`  |
| 3473   | Layout 2             | `b2089fbf9649`  |
| 3464   | Layout 2             | `b2089fbf9649`  |
| 3458   | Layout 2             | `b2089fbf9649`  |
| 3454   | Layout 2             | `b2089fbf9649`  |
| 3444   | Layout 2             | `b2089fbf9649`  |
| 3435   | Layout 2             | `b2089fbf9649`  |
| 3426   | Layout 2             | `b2089fbf9649`  |
| 3418   | Layout 2             | `b2089fbf9649`  |
| 3412   | Layout 2             | `b2089fbf9649`  |
| 3402   | Layout 2             | `b2089fbf9649`  |
| 3396   | Layout 2             | `b2089fbf9649`  |
| 3387   | Layout 2             | `b2089fbf9649`  |
| 3381   | Layout 2             | `b2089fbf9649`  |
| 3373   | Layout 2             | `b2089fbf9649`  |
| 3364   | Layout 2             | `b2089fbf9649`  |
| 3356   | Layout 2             | `b2089fbf9649`  |
| 3349   | Layout 2             | `b2089fbf9649`  |
| 3342   | Layout 2             | `b2089fbf9649`  |
| 3335   | Layout 2             | `b2089fbf9649`  |
| 3326   | Layout 2             | `b2089fbf9649`  |
| 3321   | Layout 2             | `b2089fbf9649`  |
| 3314   | Layout 2             | `b2089fbf9649`  |
| 3303   | Layout 2             | `b2089fbf9649`  |
| 3302   | Layout 2             | `b2089fbf9649`  |
| 3293   | Layout 2             | `b2089fbf9649`  |
| 3283   | Layout 2             | `b2089fbf9649`  |
| 3275   | Layout 2             | `b2089fbf9649`  |
| 3267   | Layout 2             | `b2089fbf9649`  |
| 3258   | Layout 2             | `b2089fbf9649`  |
| 3251   | Layout 2             | `b2089fbf9649`  |
| 3242   | Layout 2             | `b2089fbf9649`  |
| 3235   | Layout 2             | `b2089fbf9649`  |
| 3229   | Layout 2             | `b2089fbf9649`  |
| 3212   | Layout 2             | `b2089fbf9649`  |
| 3203   | Layout 2             | `b2089fbf9649`  |
| 3193   | Layout 2             | `b2089fbf9649`  |
| 3186   | Layout 2             | `b2089fbf9649`  |
| 3177   | Layout 2             | `b2089fbf9649`  |
| 3169   | Layout 2             | `b2089fbf9649`  |
| 3158   | Layout 2             | `b2089fbf9649`  |
| 3151   | Layout 2             | `b2089fbf9649`  |
| 3144   | Layout 2             | `b2089fbf9649`  |
| 3133   | Layout 2             | `b2089fbf9649`  |
| 3125   | Layout 2             | `b2089fbf9649`  |
| 3118   | Layout 2             | `b2089fbf9649`  |
| 3111   | Layout 2             | `b2089fbf9649`  |
| 3103   | Layout 2             | `b2089fbf9649`  |
| 3095   | Layout 2             | `b2089fbf9649`  |
| 3086   | Layout 2             | `b2089fbf9649`  |
| 3072   | Layout 2             | `b2089fbf9649`  |
| 3062   | Layout 2             | `b2089fbf9649`  |
| 3052   | Layout 2             | `b2089fbf9649`  |
| 3045   | Layout 2             | `b2089fbf9649`  |
| 3037   | Layout 2             | `b2089fbf9649`  |
| 3030   | Layout 2             | `b2089fbf9649`  |
| 3021   | Layout 2             | `b2089fbf9649`  |
| 3012   | Layout 2             | `b2089fbf9649`  |
| 3002   | Layout 2             | `b2089fbf9649`  |
| 2995   | Layout 2             | `b2089fbf9649`  |
| 2987   | Layout 2             | `b2089fbf9649`  |
| 2978   | Layout 2             | `b2089fbf9649`  |
| 2970   | Layout 2             | `b2089fbf9649`  |
| 2959   | Layout 2             | `b2089fbf9649`  |
| 2951   | Layout 2             | `b2089fbf9649`  |
| 2942   | Layout 2             | `b2089fbf9649`  |
| 2935   | Layout 2             | `b2089fbf9649`  |
| 2932   | Layout 2             | `b2089fbf9649`  |
| 2923   | Layout 2             | `b2089fbf9649`  |
| 2919   | Layout 2             | `b2089fbf9649`  |
| 2907   | Layout 2             | `b2089fbf9649`  |
| 2900   | Layout 2             | `b2089fbf9649`  |
| 2891   | Layout 2             | `b2089fbf9649`  |
| 2882   | Layout 2             | `b2089fbf9649`  |
| 2872   | Layout 2             | `b2089fbf9649`  |
| 2863   | Layout 2             | `b2089fbf9649`  |
| 2855   | Layout 2             | `b2089fbf9649`  |
| 2849   | Layout 2             | `b2089fbf9649`  |
| 2844   | Layout 2             | `b2089fbf9649`  |
| 2834   | Layout 2             | `b2089fbf9649`  |
| 2825   | Layout 2             | `b2089fbf9649`  |
| 2819   | Layout 2             | `b2089fbf9649`  |
| 2811   | Layout 2             | `b2089fbf9649`  |
| 2803   | Layout 2             | `b2089fbf9649`  |
| 2794   | Layout 2             | `b2089fbf9649`  |
| 2783   | Layout 2             | `b2089fbf9649`  |
| 2774   | Layout 2             | `b2089fbf9649`  |
| 2765   | Layout 2             | `b2089fbf9649`  |
| 2756   | Layout 2             | `b2089fbf9649`  |
| 2750   | Layout 2             | `b2089fbf9649`  |
| 2743   | Layout 2             | `b2089fbf9649`  |
| 2736   | Layout 2             | `b2089fbf9649`  |
| 2726   | Layout 2             | `b2089fbf9649`  |
| 2717   | Layout 2             | `b2089fbf9649`  |
| 2709   | Layout 2             | `b2089fbf9649`  |
| 2703   | Layout 2             | `b2089fbf9649`  |
| 2695   | Layout 2             | `b2089fbf9649`  |
| 2684   | Layout 2             | `b2089fbf9649`  |
| 2672   | Layout 2             | `b2089fbf9649`  |
| 2665   | Layout 2             | `b2089fbf9649`  |
| 2657   | Layout 2             | `b2089fbf9649`  |
| 2649   | Layout 2             | `b2089fbf9649`  |
| 2644   | Layout 2             | `b2089fbf9649`  |
| 2637   | Layout 2             | `b2089fbf9649`  |
| 2629   | Layout 2             | `b2089fbf9649`  |
| 2619   | Layout 2             | `b2089fbf9649`  |
| 2612   | Layout 2             | `b2089fbf9649`  |
| 2606   | Layout 2             | `b2089fbf9649`  |
| 2602   | Layout 2             | `b2089fbf9649`  |
| 2601   | Layout 2             | `b2089fbf9649`  |
| 2592   | Layout 2             | `b2089fbf9649`  |
| 2583   | Layout 2             | `b2089fbf9649`  |
| 2575   | Layout 2             | `b2089fbf9649`  |
| 2567   | Layout 2             | `b2089fbf9649`  |
| 2560   | Layout 2             | `b2089fbf9649`  |
| 2553   | Layout 2             | `b2089fbf9649`  |
| 2545   | Layout 2             | `b2089fbf9649`  |
| 2538   | Layout 2             | `b2089fbf9649`  |
| 2529   | Layout 2             | `b2089fbf9649`  |
| 2519   | Layout 2             | `b2089fbf9649`  |
| 2513   | Layout 2             | `b2089fbf9649`  |
| 2510   | Layout 2             | `b2089fbf9649`  |
| 2507   | Layout 2             | `b2089fbf9649`  |
| 2503   | Layout 2             | `b2089fbf9649`  |
| 2498   | Layout 2             | `b2089fbf9649`  |
| 2492   | Layout 2             | `b2089fbf9649`  |
| 2487   | Layout 2             | `b2089fbf9649`  |
| 2480   | Layout 2             | `b2089fbf9649`  |
| 2474   | Layout 2             | `b2089fbf9649`  |
| 2468   | Layout 2             | `b2089fbf9649`  |
| 2460   | Layout 2             | `b2089fbf9649`  |
| 2453   | Layout 2             | `b2089fbf9649`  |
| 2444   | Layout 2             | `b2089fbf9649`  |
| 2438   | Layout 2             | `b2089fbf9649`  |
| 2434   | Layout 2             | `b2089fbf9649`  |
| 2429   | Layout 2             | `b2089fbf9649`  |
| 2421   | Layout 2             | `b2089fbf9649`  |
| 2414   | Layout 2             | `b2089fbf9649`  |
| 2407   | Layout 2             | `b2089fbf9649`  |
| 2401   | Layout 2             | `b2089fbf9649`  |
| 2397   | Layout 2             | `b2089fbf9649`  |
| 2393   | Layout 2             | `b2089fbf9649`  |
| 2384   | Layout 2             | `b2089fbf9649`  |
| 2378   | Layout 2             | `b2089fbf9649`  |
| 2372   | Layout 2             | `b2089fbf9649`  |
| 2358   | Layout 2             | `b2089fbf9649`  |
| 2352   | Layout 2             | `b2089fbf9649`  |
| 2347   | Layout 2             | `b2089fbf9649`  |
| 2343   | Layout 2             | `b2089fbf9649`  |
| 2335   | Layout 2             | `b2089fbf9649`  |
| 2327   | Layout 2             | `b2089fbf9649`  |
| 2324   | Layout 2             | `b2089fbf9649`  |
| 2319   | Layout 2             | `b2089fbf9649`  |
| 2313   | Layout 2             | `b2089fbf9649`  |
| 2308   | Layout 2             | `b2089fbf9649`  |
| 2302   | Layout 2             | `b2089fbf9649`  |
| 2295   | Layout 2             | `b2089fbf9649`  |
| 2290   | Layout 2             | `b2089fbf9649`  |
| 2284   | Layout 2             | `b2089fbf9649`  |
| 2276   | Layout 2             | `b2089fbf9649`  |
| 2269   | Layout 2             | `b2089fbf9649`  |
| 2259   | Layout 2             | `b2089fbf9649`  |
| 2250   | Layout 2             | `b2089fbf9649`  |
| 2243   | Layout 2             | `b2089fbf9649`  |
| 2235   | Layout 2             | `b2089fbf9649`  |
| 2229   | Layout 2             | `b2089fbf9649`  |
| 2224   | Layout 2             | `b2089fbf9649`  |
| 2218   | Layout 2             | `b2089fbf9649`  |
| 2215   | Layout 2             | `b2089fbf9649`  |
| 2207   | Layout 2             | `b2089fbf9649`  |
| 2203   | Layout 2             | `b2089fbf9649`  |
| 2196   | Layout 2             | `b2089fbf9649`  |
| 2192   | Layout 2             | `b2089fbf9649`  |
| 2189   | Layout 2             | `b2089fbf9649`  |
| 2183   | Layout 2             | `b2089fbf9649`  |
| 2179   | Layout 2             | `b2089fbf9649`  |
| 2171   | Layout 2             | `b2089fbf9649`  |
| 2163   | Layout 2             | `b2089fbf9649`  |
| 2156   | Layout 2             | `b2089fbf9649`  |
| 2151   | Layout 2             | `b2089fbf9649`  |
| 2147   | Layout 2             | `b2089fbf9649`  |
| 2142   | Layout 2             | `b2089fbf9649`  |
| 2138   | Layout 2             | `b2089fbf9649`  |
| 2134   | Layout 2             | `b2089fbf9649`  |
| 2130   | Layout 2             | `b2089fbf9649`  |
| 2122   | Layout 2             | `b2089fbf9649`  |
| 2107   | Layout 2             | `b2089fbf9649`  |
| 2098   | Layout 2             | `b2089fbf9649`  |
| 2089   | Layout 2             | `b2089fbf9649`  |
| 2081   | Layout 2             | `b2089fbf9649`  |
| 2073   | Layout 2             | `b2089fbf9649`  |
| 2067   | Layout 2             | `b2089fbf9649`  |
| 2063   | Layout 2             | `b2089fbf9649`  |
| 2059   | Layout 2             | `b2089fbf9649`  |
| 2052   | Layout 2             | `b2089fbf9649`  |
| 2044   | Layout 2             | `b2089fbf9649`  |
| 2039   | Layout 2             | `b2089fbf9649`  |
| 2032   | Layout 2             | `b2089fbf9649`  |
| 2025   | Layout 2             | `b2089fbf9649`  |
| 2011   | Layout 2             | `b2089fbf9649`  |
| 2005   | Layout 2             | `b2089fbf9649`  |
| 2000   | Layout 2             | `b2089fbf9649`  |
| 1996   | Layout 2             | `b2089fbf9649`  |
| 1991   | Layout 2             | `b2089fbf9649`  |
| 1985   | Layout 2             | `b2089fbf9649`  |
| 1980   | Layout 2             | `b2089fbf9649`  |
| 1969   | Layout 2             | `b2089fbf9649`  |
| 1964   | Layout 2             | `b2089fbf9649`  |
| 1958   | Layout 2             | `b2089fbf9649`  |
| 1950   | Layout 2             | `b2089fbf9649`  |
| 1945   | Layout 2             | `b2089fbf9649`  |
| 1937   | Layout 2             | `b2089fbf9649`  |
| 1933   | Layout 2             | `b2089fbf9649`  |
| 1927   | Layout 2             | `b2089fbf9649`  |
| 1921   | Layout 1             | `b2089fbf9649`  |
| 1914   | No documented layout | `b2089fbf9649`  |
| 1908   | Layout 2             | `b2089fbf9649`  |
| 1897   | Layout 2             | `b2089fbf9649`  |
| 1892   | Layout 2             | `b2089fbf9649`  |
| 1886   | Layout 2             | `b2089fbf9649`  |
| 1881   | Layout 2             | `b2089fbf9649`  |
| 1871   | Layout 2             | `b2089fbf9649`  |
| 1866   | Layout 2             | `b2089fbf9649`  |
| 1862   | Layout 2             | `b2089fbf9649`  |
| 1854   | Layout 2             | `b2089fbf9649`  |
| 1846   | Layout 2             | `b2089fbf9649`  |
| 1838   | Layout 2             | `b2089fbf9649`  |
| 1832   | Layout 2             | `b2089fbf9649`  |
| 1826   | Layout 2             | `b2089fbf9649`  |
| 1822   | Layout 2             | `b2089fbf9649`  |
| 1818   | Layout 2             | `b2089fbf9649`  |
| 1804   | Layout 2             | `b2089fbf9649`  |
| 1794   | Layout 2             | `b2089fbf9649`  |
| 1790   | Layout 2             | `b2089fbf9649`  |
| 1784   | Layout 2             | `b2089fbf9649`  |
| 1774   | Layout 2             | `b2089fbf9649`  |
| 1771   | Layout 2             | `b2089fbf9649`  |
| 1762   | Layout 2             | `b2089fbf9649`  |
| 1759   | Layout 2             | `b2089fbf9649`  |
| 1754   | Layout 2             | `b2089fbf9649`  |
| 1749   | Layout 2             | `b2089fbf9649`  |
| 1743   | Layout 2             | `b2089fbf9649`  |
| 1737   | Layout 2             | `b2089fbf9649`  |
| 1731   | Layout 2             | `b2089fbf9649`  |
| 1725   | Layout 1             | `b2089fbf9649`  |
| 1717   | Layout 1             | `b2089fbf9649`  |
| 1710   | Layout 1             | `b2089fbf9649`  |
| 1704   | Layout 1             | `b2089fbf9649`  |
| 1698   | Layout 1             | `b2089fbf9649`  |
| 1690   | Layout 1             | `b2089fbf9649`  |
| 1685   | Layout 1             | `b2089fbf9649`  |
| 1680   | Layout 1             | `b2089fbf9649`  |
| 1674   | Layout 1             | `b2089fbf9649`  |
| 1668   | Layout 1             | `b2089fbf9649`  |
| 1659   | Layout 1             | `b2089fbf9649`  |
| 1649   | Layout 1             | `b2089fbf9649`  |
| 1642   | Layout 1             | `b2089fbf9649`  |
| 1636   | Layout 1             | `b2089fbf9649`  |
| 1628   | Layout 1             | `b2089fbf9649`  |
| 1622   | Layout 1             | `b2089fbf9649`  |
| 1614   | Layout 1             | `b2089fbf9649`  |
| 1608   | Layout 1             | `b2089fbf9649`  |
| 1602   | Layout 1             | `b2089fbf9649`  |
| 1598   | Layout 1             | `b2089fbf9649`  |
| 1594   | Layout 1             | `b2089fbf9649`  |
| 1590   | Layout 1             | `b2089fbf9649`  |
| 1587   | Layout 1             | `b2089fbf9649`  |
| 1584   | Layout 1             | `b2089fbf9649`  |
| 1579   | Layout 1             | `b2089fbf9649`  |
| 1572   | Layout 1             | `b2089fbf9649`  |
| 1565   | Layout 1             | `b2089fbf9649`  |
| 1559   | Layout 1             | `b2089fbf9649`  |
| 1554   | Layout 1             | `b2089fbf9649`  |
| 1547   | Layout 1             | `b2089fbf9649`  |
| 1537   | Layout 1             | `b2089fbf9649`  |
| 1529   | Layout 1             | `b2089fbf9649`  |
| 1524   | Layout 1             | `b2089fbf9649`  |
| 1519   | Layout 1             | `b2089fbf9649`  |
| 1509   | Layout 1             | `b2089fbf9649`  |
| 1506   | Layout 1             | `b2089fbf9649`  |
| 1504   | Layout 1             | `b2089fbf9649`  |
| 1500   | Layout 1             | `b2089fbf9649`  |
| 1493   | Layout 1             | `b2089fbf9649`  |
| 1489   | Layout 1             | `b2089fbf9649`  |
| 1485   | Layout 1             | `b2089fbf9649`  |
| 1481   | Layout 1             | `b2089fbf9649`  |
| 1474   | Layout 1             | `b2089fbf9649`  |
| 1466   | Layout 1             | `b2089fbf9649`  |
| 1462   | Layout 1             | `b2089fbf9649`  |
| 1459   | Layout 1             | `b2089fbf9649`  |
| 1453   | Layout 1             | `b2089fbf9649`  |
| 1450   | Layout 1             | `b2089fbf9649`  |
| 1445   | Layout 1             | `b2089fbf9649`  |
| 1439   | Layout 1             | `b2089fbf9649`  |
| 1433   | Layout 1             | `b2089fbf9649`  |
| 1430   | Layout 1             | `b2089fbf9649`  |
| 1426   | Layout 1             | `b2089fbf9649`  |
| 1421   | Layout 1             | `b2089fbf9649`  |
| 1417   | Layout 1             | `b2089fbf9649`  |
| 1416   | Layout 1             | `b2089fbf9649`  |
| 1409   | Layout 1             | `b2089fbf9649`  |
| 1405   | Layout 1             | `b2089fbf9649`  |
| 1401   | Layout 1             | `b2089fbf9649`  |
| 1396   | Layout 1             | `b2089fbf9649`  |
| 1391   | Layout 1             | `b2089fbf9649`  |
| 1390   | Layout 1             | `b2089fbf9649`  |
| 1386   | Layout 1             | `b2089fbf9649`  |
| 1381   | Layout 1             | `b2089fbf9649`  |
| 1379   | Layout 1             | `b2089fbf9649`  |
| 1372   | Layout 1             | `b2089fbf9649`  |
| 1366   | Layout 1             | `b2089fbf9649`  |
| 1364   | Layout 1             | `b2089fbf9649`  |
| 1363   | Layout 1             | `b2089fbf9649`  |
| 1360   | Layout 1             | `b2089fbf9649`  |
| 1358   | Layout 1             | `b2089fbf9649`  |
| 1355   | Layout 1             | `b2089fbf9649`  |
| 1351   | Layout 1             | `b2089fbf9649`  |
| 1348   | Layout 1             | `b2089fbf9649`  |
| 1346   | No file              | `b2089fbf9649`  |
| 1341   | No file              | `b2089fbf9649`  |
| 1340   | No file              | `b2089fbf9649`  |
| 1338   | No file              | `b2089fbf9649`  |
| 1335   | No file              | `b2089fbf9649`  |
| 1333   | No file              | `b2089fbf9649`  |
| 1329   | No file              | `b2089fbf9649`  |
| 1327   | No file              | `b2089fbf9649`  |
| 1324   | No file              | `b2089fbf9649`  |
| 1321   | No file              | `b2089fbf9649`  |
| 1319   | No file              | `b2089fbf9649`  |
| 1318   | No file              | `b2089fbf9649`  |
| 1316   | No file              | `b2089fbf9649`  |
| 1313   | No file              | `b2089fbf9649`  |
| 1311   | No file              | `b2089fbf9649`  |
| 1309   | No file              | `b2089fbf9649`  |
| 1304   | No file              | `b2089fbf9649`  |
| 1292   | No file              | `b2089fbf9649`  |
| 1286   | No file              | `b2089fbf9649`  |
| 1280   | No file              | `b2089fbf9649`  |
| 1276   | No file              | `b2089fbf9649`  |
| 1267   | No file              | `b2089fbf9649`  |
| 1261   | No file              | `b2089fbf9649`  |
| 1256   | No file              | `b2089fbf9649`  |
| 1250   | No file              | `b2089fbf9649`  |
| 1246   | No file              | `b2089fbf9649`  |
| 1239   | No file              | `b2089fbf9649`  |
| 1230   | No file              | `b2089fbf9649`  |
| 1226   | No file              | `b2089fbf9649`  |
| 1220   | No file              | `b2089fbf9649`  |
| 1217   | No file              | `b2089fbf9649`  |
| 1211   | No file              | `b2089fbf9649`  |
| 1210   | No file              | `b2089fbf9649`  |
| 1208   | No file              | `b2089fbf9649`  |
| 1203   | No file              | `b2089fbf9649`  |
| 1197   | No file              | `b2089fbf9649`  |
| 1194   | No file              | `b2089fbf9649`  |
| 1192   | No file              | `b2089fbf9649`  |
| 1187   | No file              | `b2089fbf9649`  |
| 1183   | No file              | `b2089fbf9649`  |
| 1177   | No file              | `b2089fbf9649`  |
| 1173   | No file              | `b2089fbf9649`  |
| 1167   | No file              | `b2089fbf9649`  |
| 1164   | No file              | `b2089fbf9649`  |
| 1156   | No file              | `b2089fbf9649`  |
| 1149   | No file              | `b2089fbf9649`  |
| 1144   | No file              | `b2089fbf9649`  |
| 1137   | No file              | `b2089fbf9649`  |
| 1132   | No file              | `b2089fbf9649`  |
| 1127   | No file              | `b2089fbf9649`  |
| 1122   | No file              | `b2089fbf9649`  |
| 1118   | No file              | `b2089fbf9649`  |
| 1114   | No file              | `b2089fbf9649`  |
| 1109   | No file              | `b2089fbf9649`  |
| 1102   | No file              | `b2089fbf9649`  |
| 1096   | No file              | `b2089fbf9649`  |
| 1088   | No file              | `b2089fbf9649`  |
| 1081   | No file              | `b2089fbf9649`  |
| 1076   | No file              | `b2089fbf9649`  |
| 1069   | No file              | `b2089fbf9649`  |
| 1064   | No file              | `b2089fbf9649`  |
| 1058   | No file              | `b2089fbf9649`  |
| 1051   | No file              | `b2089fbf9649`  |
| 1044   | No file              | `b2089fbf9649`  |
| 1036   | No file              | `b2089fbf9649`  |
| 1026   | No file              | `b2089fbf9649`  |
| 1016   | No file              | `b2089fbf9649`  |
| 1009   | No file              | `b2089fbf9649`  |
| 1005   | No file              | `b2089fbf9649`  |
| 1000   | No file              | `b2089fbf9649`  |
| 998    | No file              | `b2089fbf9649`  |
| 990    | No file              | `b2089fbf9649`  |
| 979    | No file              | `b2089fbf9649`  |
| 972    | No file              | `b2089fbf9649`  |
| 963    | No file              | `b2089fbf9649`  |
| 955    | No file              | `b2089fbf9649`  |
| 946    | No file              | `b2089fbf9649`  |
| 938    | No file              | `b2089fbf9649`  |
| 927    | No file              | `b2089fbf9649`  |
| 911    | No file              | `b2089fbf9649`  |
| 904    | No file              | `b2089fbf9649`  |
| 899    | No file              | `b2089fbf9649`  |
| 894    | No file              | `b2089fbf9649`  |
| 885    | No file              | `b2089fbf9649`  |
| 879    | No file              | `b2089fbf9649`  |
| 872    | No file              | `b2089fbf9649`  |
| 864    | No file              | `b2089fbf9649`  |
| 855    | No file              | `b2089fbf9649`  |
| 853    | No file              | `b2089fbf9649`  |
| 845    | No file              | `b2089fbf9649`  |
| 837    | No file              | `b2089fbf9649`  |
| 829    | No file              | `b2089fbf9649`  |
| 822    | No file              | `b2089fbf9649`  |
| 814    | No file              | `b2089fbf9649`  |
| 805    | No file              | `b2089fbf9649`  |
| 794    | No file              | `b2089fbf9649`  |
| 787    | No file              | `b2089fbf9649`  |
| 780    | No file              | `b2089fbf9649`  |
| 771    | No file              | `b2089fbf9649`  |
| 760    | No file              | `b2089fbf9649`  |
| 748    | No file              | `b2089fbf9649`  |
| 741    | No file              | `b2089fbf9649`  |
| 736    | No file              | `b2089fbf9649`  |
| 731    | No file              | `b2089fbf9649`  |
| 723    | No file              | `b2089fbf9649`  |
| 711    | No file              | `b2089fbf9649`  |
| 707    | No file              | `b2089fbf9649`  |
| 697    | No file              | `b2089fbf9649`  |
| 689    | No file              | `b2089fbf9649`  |
| 683    | No file              | `b2089fbf9649`  |
| 678    | No file              | `b2089fbf9649`  |
| 670    | No file              | `b2089fbf9649`  |
| 661    | No file              | `b2089fbf9649`  |
| 656    | No file              | `b2089fbf9649`  |
| 652    | No file              | `b2089fbf9649`  |
| 643    | No file              | `b2089fbf9649`  |
| 637    | No file              | `b2089fbf9649`  |
| 630    | No file              | `b2089fbf9649`  |
| 627    | No file              | `b2089fbf9649`  |
| 621    | No file              | `b2089fbf9649`  |
| 617    | No file              | `b2089fbf9649`  |
| 615    | No file              | `b2089fbf9649`  |
| 606    | No file              | `b2089fbf9649`  |
| 599    | No file              | `b2089fbf9649`  |
| 592    | No file              | `b2089fbf9649`  |
| 586    | No file              | `b2089fbf9649`  |
| 577    | No file              | `b2089fbf9649`  |
| 569    | No file              | `b2089fbf9649`  |
| 561    | No file              | `b2089fbf9649`  |
| 554    | No file              | `b2089fbf9649`  |
| 542    | No file              | `b2089fbf9649`  |
| 532    | No file              | `b2089fbf9649`  |
| 531    | No file              | `b2089fbf9649`  |
| 526    | No file              | `b2089fbf9649`  |
| 521    | No file              | `b2089fbf9649`  |
| 517    | No file              | `b2089fbf9649`  |
| 510    | No file              | `b2089fbf9649`  |
| 508    | No file              | `b2089fbf9649`  |
| 504    | No file              | `b2089fbf9649`  |
| 497    | No file              | `b2089fbf9649`  |
| 491    | No file              | `b2089fbf9649`  |
| 485    | No file              | `b2089fbf9649`  |
| 478    | No file              | `b2089fbf9649`  |
| 472    | No file              | `b2089fbf9649`  |
| 466    | No file              | `b2089fbf9649`  |
| 457    | No file              | `b2089fbf9649`  |
| 452    | No file              | `b2089fbf9649`  |
| 449    | No file              | `b2089fbf9649`  |
| 435    | No file              | `b2089fbf9649`  |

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
and no `is_godr_ayed`, see Flag Order. The row counts are from client 3458.

| Offset  | Type | Field              | Notes                                                        |
| ------- | ---- | ------------------ | ------------------------------------------------------------ |
| `+0x00` | u32  | item_key           | `enchant_level << 24 \| item_id` (`_common/item_key.py`); unique |
| `+0x04` | u8   | display_level      | The level the client shows, on the weapon scale; see Display Level below |
| `+0x05` | u32  | icon_ref           | String table index of the icon path; never empty             |
| `+0x09` | u32  | name_ref           | String table index of the Korean name; never empty           |
| `+0x0D` | u32  | unknown_0d         | Always `0`; see Field Names                                  |
| `+0x11` | u8   | hide_enchant_level | `1` in 2,481 rows. The same in every row of one item, see Field Names |
| `+0x12` | u8   | is_godr_ayed       | `1` in 2,409 rows. The same in every row of one item, see Field Names    |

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

The row has no `is_godr_ayed`. Only the Item Level Row differs from Layout 2.

### Item Level Row (18 bytes)

| Offset  | Type | Field              | Notes                                 |
| ------- | ---- | ------------------ | ------------------------------------- |
| `+0x00` | u32  | item_key           |                                       |
| `+0x04` | u8   | display_level      |                                       |
| `+0x05` | u32  | icon_ref           |                                       |
| `+0x09` | u32  | name_ref           |                                       |
| `+0x0D` | u32  | unknown_0d         |                                       |
| `+0x11` | u8   | hide_enchant_level | `0` up to client 1725, see Flag Order |

## Field Names

The rows are the `Enchant_Special` sheet (`ItemKey`, `Enchant`, `EnchantImage`,
`ItemName`, `ItemIcon`, `FamilyNameException`) of the version 1784 server
datasheets. `display_level` is `EnchantImage`.

`family_name_exception`, on clients 1731 to 1908, is `FamilyNameException`.
In a private server's file on
client 1784 the byte at `+0x12` equals the column on all 1,020 rows (852 `1`,
168 `0`). The official file of client 1784 has 174 rows, and only the 6 rows of
Fallen God's Armor (719898) hold `1`. The game code of client 1784 reads
`+0x12` as this column too. The column's Korean comment says that enhancing gear
to V (PEN) engraves the crafter's family name when the item is not bound
(`VestedType` `0`), and that `1` turns the engraving off even on success. It
was added so Fallen God's Armor, which reaches V at +5 like an accessory, does
not take the buyer's name after a sale.

`hide_enchant_level`, from client 1921 on, is `HideEnchantLevel` of the
`EnchantSpecial` sheet of a set of server sheets from about client 2052, equal on
all 1,031 rows of that client. The sheet still has `FamilyNameException`, which is
`1` on 12 rows only and equals the byte on 221. The name fits client 3458, where
the flag is `1` on exactly the 231 items whose name changes between their levels.

`is_godr_ayed`, from client 1927 on, is `IsGodrAyed`, the last column of the same
sheet, equal on all 1,031 rows. `HideEnchantLevel` is the column before it, as the
bytes are in the file. The flag is `1` exactly on the Godr-Ayed weapons, whose
display level jumps to the grade scale (0, then 16 to 25). The column
`FamilyNameMaintain` holds the same values on every row, but its name does not fit
a byte that only these weapons set.

## Flag Order

The bytes after `name_ref` changed four times. The Fallen God's Armor items
(719897 and 719898) hold `1` in both flags: at `+0x12` in `family_name_exception`
on client 1908, at `+0x11` in `hide_enchant_level` on clients 1921 and 1927.

| Clients        | Row bytes | From `+0x0D` on                                              |
| -------------- | --------- | ------------------------------------------------------------ |
| 1348 to 1725   | 18        | a u8 and a u32, both `0`. The sheet has no `FamilyNameException` yet |
| 1731 to 1908   | 19        | a u8 and a u32, both `0`, then `family_name_exception`       |
| 1914           | 17        | u32 `unknown_0d`, no flag. No layout reads it                |
| 1921           | 18        | u32 `unknown_0d`, `hide_enchant_level`                       |
| 1927 and later | 19        | u32 `unknown_0d`, `hide_enchant_level`, `is_godr_ayed`       |

The file does not show which order a 19-byte row has, and the doc check reads
only the file, so both orders are Layout 2. The parser picks the order by the
client. Without a known client it reads the newer one, which puts the flag of a
client 1731 to 1908 file in `is_godr_ayed`.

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

  | Rows per item | Items | `enchant_level` | `display_level`             | `hide_enchant_level`, `is_godr_ayed` | Example             |
  | ------------- | ----- | --------------- | --------------------------- | -------------------------- | ------------------------------ |
  | 1             | 292   | 20              | 20                          | 0, 0                       | Earthshaking Nouver Shuriken   |
  | 6             | 12    | 0 to 5          | 20 at every level           | 1, 0                       | Dahn's Gloves (930905)         |
  | 11            | 28    | 0 to 10         | same as the level           | 0, 0                       | Preonne Ring                   |
  | 11            | 219   | 0 to 10         | 0, then 16 to 25 (PRI to DEC) | 1, 1                     | Fiery Sovereign Mareca         |

  An item with rows here has a row for every level from 0 to its
  `itemenchant.dbss` maximum, except the 292 single-row items, which list only
  level 20.

## Open Questions

### What `unknown_0d` Holds

It is `0` on every row of every client. The decompiled version 1784 game code keeps
the u32 in its row, and none of the 13 functions there that use this table reads
it. The code that builds the file from the sheet never fills it.
