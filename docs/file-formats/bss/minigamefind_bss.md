# `minigamefind.bss` Format

## Purpose

The Lakiaro digging minigame (`Panel_MiniGame_Find_All`): one row per game
type with its grid size, the hoes it takes, its rates, its six reward items
and the [`minigamefindpattern.dbss`](../dbss/minigamefindpattern_dbss.md) slot groups
it draws from, then a second table with one row per Lakiaro character and
dig depth. On client 3482 the file holds 18 game types in four chains (1 to
5, 6 to 10, 11 to 15, 16 to 18) and 19 Lakiaro rows.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes | Records                          | Row bytes |
| ------ | -------------- | ------------------ | ----- | -------------------------------- | --------- |
| 2      | 3561 and later | `minigamefind.bss` | 2,334 | 18 Type Row, 19 Collect Rate Row | 28        |
| 1      | 805 to 3537    | `minigamefind.bss` | 2,296 | 18 Type Row, 19 Collect Rate Row | 26        |

| Layout | File               | Known           | Unknown     |
| ------ | ------------------ | --------------- | ----------- |
| 2      | `minigamefind.bss` | 2,258 B (96.7%) | 76 B (3.3%) |
| 1      | `minigamefind.bss` | 2,220 B (96.7%) | 76 B (3.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `2e4667dc81bf`  |
| 3537   | Layout 1             | `2e4667dc81bf`  |
| 3483   | Layout 1             | `426bf7b32ef4`  |
| 3482   | Layout 1             | `2e4667dc81bf`  |
| 3474   | Layout 1             | `2e4667dc81bf`  |
| 3473   | Layout 1             | `2e4667dc81bf`  |
| 3464   | Layout 1             | `2e4667dc81bf`  |
| 3458   | Layout 1             | `2e4667dc81bf`  |
| 3454   | Layout 1             | `2e4667dc81bf`  |
| 3444   | Layout 1             | `2e4667dc81bf`  |
| 3435   | Layout 1             | `2e4667dc81bf`  |
| 3426   | Layout 1             | `2e4667dc81bf`  |
| 3418   | Layout 1             | `2e4667dc81bf`  |
| 3412   | Layout 1             | `2e4667dc81bf`  |
| 3402   | Layout 1             | `2e4667dc81bf`  |
| 3396   | Layout 1             | `2e4667dc81bf`  |
| 3387   | Layout 1             | `2e4667dc81bf`  |
| 3381   | Layout 1             | `2e4667dc81bf`  |
| 3373   | Layout 1             | `2e4667dc81bf`  |
| 3364   | Layout 1             | `2e4667dc81bf`  |
| 3356   | Layout 1             | `2e4667dc81bf`  |
| 3349   | Layout 1             | `2e4667dc81bf`  |
| 3342   | Layout 1             | `2e4667dc81bf`  |
| 3335   | Layout 1             | `2e4667dc81bf`  |
| 3326   | Layout 1             | `2e4667dc81bf`  |
| 3321   | Layout 1             | `2e4667dc81bf`  |
| 3314   | Layout 1             | `2e4667dc81bf`  |
| 3303   | Layout 1             | `2e4667dc81bf`  |
| 3302   | Layout 1             | `2e4667dc81bf`  |
| 3293   | Layout 1             | `2e4667dc81bf`  |
| 3283   | Layout 1             | `2e4667dc81bf`  |
| 3275   | Layout 1             | `2e4667dc81bf`  |
| 3267   | Layout 1             | `2e4667dc81bf`  |
| 3258   | Layout 1             | `2e4667dc81bf`  |
| 3251   | Layout 1             | `2e4667dc81bf`  |
| 3242   | Layout 1             | `2e4667dc81bf`  |
| 3235   | Layout 1             | `2e4667dc81bf`  |
| 3229   | Layout 1             | `2e4667dc81bf`  |
| 3212   | Layout 1             | `2e4667dc81bf`  |
| 3203   | Layout 1             | `2e4667dc81bf`  |
| 3193   | Layout 1             | `2e4667dc81bf`  |
| 3186   | Layout 1             | `2e4667dc81bf`  |
| 3177   | Layout 1             | `2e4667dc81bf`  |
| 3169   | Layout 1             | `2e4667dc81bf`  |
| 3158   | Layout 1             | `2e4667dc81bf`  |
| 3151   | Layout 1             | `2e4667dc81bf`  |
| 3144   | Layout 1             | `2e4667dc81bf`  |
| 3133   | Layout 1             | `2e4667dc81bf`  |
| 3125   | Layout 1             | `2e4667dc81bf`  |
| 3118   | Layout 1             | `2e4667dc81bf`  |
| 3111   | Layout 1             | `2e4667dc81bf`  |
| 3103   | Layout 1             | `2e4667dc81bf`  |
| 3095   | Layout 1             | `2e4667dc81bf`  |
| 3086   | Layout 1             | `2e4667dc81bf`  |
| 3072   | Layout 1             | `2e4667dc81bf`  |
| 3062   | Layout 1             | `2e4667dc81bf`  |
| 3052   | Layout 1             | `2e4667dc81bf`  |
| 3045   | Layout 1             | `2e4667dc81bf`  |
| 3037   | Layout 1             | `2e4667dc81bf`  |
| 3030   | Layout 1             | `2e4667dc81bf`  |
| 3021   | Layout 1             | `2e4667dc81bf`  |
| 3012   | Layout 1             | `2e4667dc81bf`  |
| 3002   | Layout 1             | `2e4667dc81bf`  |
| 2995   | Layout 1             | `2e4667dc81bf`  |
| 2987   | Layout 1             | `2e4667dc81bf`  |
| 2978   | Layout 1             | `2e4667dc81bf`  |
| 2970   | Layout 1             | `2e4667dc81bf`  |
| 2959   | Layout 1             | `2e4667dc81bf`  |
| 2951   | Layout 1             | `2e4667dc81bf`  |
| 2942   | Layout 1             | `2e4667dc81bf`  |
| 2935   | Layout 1             | `2e4667dc81bf`  |
| 2932   | Layout 1             | `2e4667dc81bf`  |
| 2923   | Layout 1             | `2e4667dc81bf`  |
| 2919   | Layout 1             | `2e4667dc81bf`  |
| 2907   | Layout 1             | `2e4667dc81bf`  |
| 2900   | Layout 1             | `2e4667dc81bf`  |
| 2891   | Layout 1             | `2e4667dc81bf`  |
| 2882   | Layout 1             | `2e4667dc81bf`  |
| 2872   | Layout 1             | `2e4667dc81bf`  |
| 2863   | Layout 1             | `2e4667dc81bf`  |
| 2855   | Layout 1             | `2e4667dc81bf`  |
| 2849   | Layout 1             | `2e4667dc81bf`  |
| 2844   | Layout 1             | `2e4667dc81bf`  |
| 2834   | Layout 1             | `2e4667dc81bf`  |
| 2825   | Layout 1             | `2e4667dc81bf`  |
| 2819   | Layout 1             | `2e4667dc81bf`  |
| 2811   | Layout 1             | `2e4667dc81bf`  |
| 2803   | Layout 1             | `2e4667dc81bf`  |
| 2794   | Layout 1             | `2e4667dc81bf`  |
| 2783   | Layout 1             | `2e4667dc81bf`  |
| 2774   | Layout 1             | `2e4667dc81bf`  |
| 2765   | Layout 1             | `2e4667dc81bf`  |
| 2756   | Layout 1             | `2e4667dc81bf`  |
| 2750   | Layout 1             | `2e4667dc81bf`  |
| 2743   | Layout 1             | `2e4667dc81bf`  |
| 2736   | Layout 1             | `2e4667dc81bf`  |
| 2726   | Layout 1             | `2e4667dc81bf`  |
| 2717   | Layout 1             | `2e4667dc81bf`  |
| 2709   | Layout 1             | `2e4667dc81bf`  |
| 2703   | Layout 1             | `2e4667dc81bf`  |
| 2695   | Layout 1             | `2e4667dc81bf`  |
| 2684   | Layout 1             | `2e4667dc81bf`  |
| 2672   | Layout 1             | `2e4667dc81bf`  |
| 2665   | Layout 1             | `2e4667dc81bf`  |
| 2657   | Layout 1             | `2e4667dc81bf`  |
| 2649   | Layout 1             | `2e4667dc81bf`  |
| 2644   | Layout 1             | `2e4667dc81bf`  |
| 2637   | Layout 1             | `2e4667dc81bf`  |
| 2629   | Layout 1             | `2e4667dc81bf`  |
| 2619   | Layout 1             | `2e4667dc81bf`  |
| 2612   | Layout 1             | `2e4667dc81bf`  |
| 2606   | Layout 1             | `2e4667dc81bf`  |
| 2602   | Layout 1             | `2e4667dc81bf`  |
| 2601   | Layout 1             | `2e4667dc81bf`  |
| 2592   | Layout 1             | `2e4667dc81bf`  |
| 2583   | Layout 1             | `2e4667dc81bf`  |
| 2575   | Layout 1             | `2e4667dc81bf`  |
| 2567   | Layout 1             | `2e4667dc81bf`  |
| 2560   | Layout 1             | `2e4667dc81bf`  |
| 2553   | Layout 1             | `2e4667dc81bf`  |
| 2545   | Layout 1             | `2e4667dc81bf`  |
| 2538   | Layout 1             | `2e4667dc81bf`  |
| 2529   | Layout 1             | `2e4667dc81bf`  |
| 2519   | Layout 1             | `2e4667dc81bf`  |
| 2513   | Layout 1             | `2e4667dc81bf`  |
| 2510   | Layout 1             | `2e4667dc81bf`  |
| 2507   | Layout 1             | `2e4667dc81bf`  |
| 2503   | Layout 1             | `2e4667dc81bf`  |
| 2498   | Layout 1             | `2e4667dc81bf`  |
| 2492   | Layout 1             | `2e4667dc81bf`  |
| 2487   | Layout 1             | `2e4667dc81bf`  |
| 2480   | Layout 1             | `2e4667dc81bf`  |
| 2474   | Layout 1             | `2e4667dc81bf`  |
| 2468   | Layout 1             | `2e4667dc81bf`  |
| 2460   | Layout 1             | `2e4667dc81bf`  |
| 2453   | Layout 1             | `2e4667dc81bf`  |
| 2444   | Layout 1             | `2e4667dc81bf`  |
| 2438   | Layout 1             | `2e4667dc81bf`  |
| 2434   | Layout 1             | `2e4667dc81bf`  |
| 2429   | Layout 1             | `2e4667dc81bf`  |
| 2421   | Layout 1             | `2e4667dc81bf`  |
| 2414   | Layout 1             | `2e4667dc81bf`  |
| 2407   | Layout 1             | `2e4667dc81bf`  |
| 2401   | Layout 1             | `2e4667dc81bf`  |
| 2397   | Layout 1             | `2e4667dc81bf`  |
| 2393   | Layout 1             | `2e4667dc81bf`  |
| 2384   | Layout 1             | `2e4667dc81bf`  |
| 2378   | Layout 1             | `2e4667dc81bf`  |
| 2372   | Layout 1             | `2e4667dc81bf`  |
| 2358   | Layout 1             | `2e4667dc81bf`  |
| 2352   | Layout 1             | `2e4667dc81bf`  |
| 2347   | Layout 1             | `2e4667dc81bf`  |
| 2343   | Layout 1             | `2e4667dc81bf`  |
| 2335   | Layout 1             | `2e4667dc81bf`  |
| 2327   | Layout 1             | `2e4667dc81bf`  |
| 2324   | Layout 1             | `2e4667dc81bf`  |
| 2319   | Layout 1             | `2e4667dc81bf`  |
| 2313   | Layout 1             | `2e4667dc81bf`  |
| 2308   | Layout 1             | `2e4667dc81bf`  |
| 2302   | Layout 1             | `2e4667dc81bf`  |
| 2295   | Layout 1             | `2e4667dc81bf`  |
| 2290   | Layout 1             | `2e4667dc81bf`  |
| 2284   | Layout 1             | `2e4667dc81bf`  |
| 2276   | Layout 1             | `2e4667dc81bf`  |
| 2269   | Layout 1             | `2e4667dc81bf`  |
| 2259   | Layout 1             | `2e4667dc81bf`  |
| 2250   | Layout 1             | `2e4667dc81bf`  |
| 2243   | Layout 1             | `2e4667dc81bf`  |
| 2235   | Layout 1             | `2e4667dc81bf`  |
| 2229   | Layout 1             | `2e4667dc81bf`  |
| 2224   | Layout 1             | `2e4667dc81bf`  |
| 2218   | Layout 1             | `2e4667dc81bf`  |
| 2215   | Layout 1             | `2e4667dc81bf`  |
| 2207   | Layout 1             | `2e4667dc81bf`  |
| 2203   | Layout 1             | `2e4667dc81bf`  |
| 2196   | Layout 1             | `2e4667dc81bf`  |
| 2192   | Layout 1             | `2e4667dc81bf`  |
| 2189   | Layout 1             | `2e4667dc81bf`  |
| 2183   | Layout 1             | `2e4667dc81bf`  |
| 2179   | Layout 1             | `2e4667dc81bf`  |
| 2171   | Layout 1             | `2e4667dc81bf`  |
| 2163   | Layout 1             | `2e4667dc81bf`  |
| 2156   | Layout 1             | `2e4667dc81bf`  |
| 2151   | Layout 1             | `2e4667dc81bf`  |
| 2147   | Layout 1             | `2e4667dc81bf`  |
| 2142   | Layout 1             | `2e4667dc81bf`  |
| 2138   | Layout 1             | `2e4667dc81bf`  |
| 2134   | Layout 1             | `2e4667dc81bf`  |
| 2130   | Layout 1             | `2e4667dc81bf`  |
| 2122   | Layout 1             | `2e4667dc81bf`  |
| 2107   | Layout 1             | `2e4667dc81bf`  |
| 2098   | Layout 1             | `2e4667dc81bf`  |
| 2089   | Layout 1             | `2e4667dc81bf`  |
| 2081   | Layout 1             | `2e4667dc81bf`  |
| 2073   | Layout 1             | `2e4667dc81bf`  |
| 2067   | Layout 1             | `2e4667dc81bf`  |
| 2063   | Layout 1             | `2e4667dc81bf`  |
| 2059   | Layout 1             | `2e4667dc81bf`  |
| 2052   | Layout 1             | `2e4667dc81bf`  |
| 2044   | Layout 1             | `2e4667dc81bf`  |
| 2039   | Layout 1             | `2e4667dc81bf`  |
| 2032   | Layout 1             | `2e4667dc81bf`  |
| 2025   | Layout 1             | `2e4667dc81bf`  |
| 2011   | Layout 1             | `2e4667dc81bf`  |
| 2005   | Layout 1             | `2e4667dc81bf`  |
| 2000   | Layout 1             | `2e4667dc81bf`  |
| 1996   | Layout 1             | `2e4667dc81bf`  |
| 1991   | Layout 1             | `2e4667dc81bf`  |
| 1985   | Layout 1             | `2e4667dc81bf`  |
| 1980   | Layout 1             | `2e4667dc81bf`  |
| 1969   | Layout 1             | `2e4667dc81bf`  |
| 1964   | Layout 1             | `2e4667dc81bf`  |
| 1958   | Layout 1             | `2e4667dc81bf`  |
| 1950   | Layout 1             | `2e4667dc81bf`  |
| 1945   | Layout 1             | `2e4667dc81bf`  |
| 1937   | Layout 1             | `2e4667dc81bf`  |
| 1933   | Layout 1             | `2e4667dc81bf`  |
| 1927   | Layout 1             | `2e4667dc81bf`  |
| 1921   | Layout 1             | `2e4667dc81bf`  |
| 1914   | Layout 1             | `2e4667dc81bf`  |
| 1908   | Layout 1             | `2e4667dc81bf`  |
| 1897   | Layout 1             | `2e4667dc81bf`  |
| 1892   | Layout 1             | `2e4667dc81bf`  |
| 1886   | Layout 1             | `2e4667dc81bf`  |
| 1881   | Layout 1             | `2e4667dc81bf`  |
| 1871   | Layout 1             | `2e4667dc81bf`  |
| 1866   | Layout 1             | `2e4667dc81bf`  |
| 1862   | Layout 1             | `2e4667dc81bf`  |
| 1854   | Layout 1             | `2e4667dc81bf`  |
| 1846   | Layout 1             | `2e4667dc81bf`  |
| 1838   | Layout 1             | `2e4667dc81bf`  |
| 1832   | Layout 1             | `2e4667dc81bf`  |
| 1826   | Layout 1             | `2e4667dc81bf`  |
| 1822   | Layout 1             | `2e4667dc81bf`  |
| 1818   | Layout 1             | `2e4667dc81bf`  |
| 1804   | Layout 1             | `2e4667dc81bf`  |
| 1794   | Layout 1             | `2e4667dc81bf`  |
| 1790   | Layout 1             | `2e4667dc81bf`  |
| 1784   | Layout 1             | `2e4667dc81bf`  |
| 1774   | Layout 1             | `2e4667dc81bf`  |
| 1771   | Layout 1             | `2e4667dc81bf`  |
| 1762   | Layout 1             | `2e4667dc81bf`  |
| 1759   | Layout 1             | `2e4667dc81bf`  |
| 1754   | Layout 1             | `2e4667dc81bf`  |
| 1749   | Layout 1             | `2e4667dc81bf`  |
| 1743   | Layout 1             | `2e4667dc81bf`  |
| 1737   | Layout 1             | `2e4667dc81bf`  |
| 1731   | Layout 1             | `2e4667dc81bf`  |
| 1725   | Layout 1             | `2e4667dc81bf`  |
| 1717   | Layout 1             | `2e4667dc81bf`  |
| 1710   | Layout 1             | `2e4667dc81bf`  |
| 1704   | Layout 1             | `2e4667dc81bf`  |
| 1698   | Layout 1             | `2e4667dc81bf`  |
| 1690   | Layout 1             | `2e4667dc81bf`  |
| 1685   | Layout 1             | `2e4667dc81bf`  |
| 1680   | Layout 1             | `2e4667dc81bf`  |
| 1674   | Layout 1             | `2e4667dc81bf`  |
| 1668   | Layout 1             | `2e4667dc81bf`  |
| 1659   | Layout 1             | `2e4667dc81bf`  |
| 1649   | Layout 1             | `2e4667dc81bf`  |
| 1642   | Layout 1             | `2e4667dc81bf`  |
| 1636   | Layout 1             | `2e4667dc81bf`  |
| 1628   | Layout 1             | `2e4667dc81bf`  |
| 1622   | Layout 1             | `2e4667dc81bf`  |
| 1614   | Layout 1             | `2e4667dc81bf`  |
| 1608   | Layout 1             | `2e4667dc81bf`  |
| 1602   | Layout 1             | `2e4667dc81bf`  |
| 1598   | Layout 1             | `2e4667dc81bf`  |
| 1594   | Layout 1             | `2e4667dc81bf`  |
| 1590   | Layout 1             | `2e4667dc81bf`  |
| 1587   | Layout 1             | `2e4667dc81bf`  |
| 1584   | Layout 1             | `2e4667dc81bf`  |
| 1579   | Layout 1             | `2e4667dc81bf`  |
| 1572   | Layout 1             | `2e4667dc81bf`  |
| 1565   | Layout 1             | `2e4667dc81bf`  |
| 1559   | Layout 1             | `2e4667dc81bf`  |
| 1554   | Layout 1             | `2e4667dc81bf`  |
| 1547   | Layout 1             | `2e4667dc81bf`  |
| 1537   | Layout 1             | `2e4667dc81bf`  |
| 1529   | Layout 1             | `2e4667dc81bf`  |
| 1524   | Layout 1             | `2e4667dc81bf`  |
| 1519   | Layout 1             | `2e4667dc81bf`  |
| 1509   | Layout 1             | `2e4667dc81bf`  |
| 1506   | Layout 1             | `2e4667dc81bf`  |
| 1504   | Layout 1             | `2e4667dc81bf`  |
| 1500   | Layout 1             | `2e4667dc81bf`  |
| 1493   | Layout 1             | `2e4667dc81bf`  |
| 1489   | Layout 1             | `2e4667dc81bf`  |
| 1485   | Layout 1             | `2e4667dc81bf`  |
| 1481   | Layout 1             | `2e4667dc81bf`  |
| 1474   | Layout 1             | `2e4667dc81bf`  |
| 1466   | Layout 1             | `2e4667dc81bf`  |
| 1462   | Layout 1             | `2e4667dc81bf`  |
| 1459   | Layout 1             | `2e4667dc81bf`  |
| 1453   | Layout 1             | `2e4667dc81bf`  |
| 1450   | Layout 1             | `2e4667dc81bf`  |
| 1445   | Layout 1             | `2e4667dc81bf`  |
| 1439   | Layout 1             | `2e4667dc81bf`  |
| 1433   | Layout 1             | `2e4667dc81bf`  |
| 1430   | Layout 1             | `2e4667dc81bf`  |
| 1426   | Layout 1             | `2e4667dc81bf`  |
| 1421   | Layout 1             | `2e4667dc81bf`  |
| 1417   | Layout 1             | `2e4667dc81bf`  |
| 1416   | Layout 1             | `2e4667dc81bf`  |
| 1409   | Layout 1             | `2e4667dc81bf`  |
| 1405   | Layout 1             | `2e4667dc81bf`  |
| 1401   | Layout 1             | `2e4667dc81bf`  |
| 1396   | Layout 1             | `2e4667dc81bf`  |
| 1391   | Layout 1             | `2e4667dc81bf`  |
| 1390   | Layout 1             | `2e4667dc81bf`  |
| 1386   | Layout 1             | `2e4667dc81bf`  |
| 1381   | Layout 1             | `2e4667dc81bf`  |
| 1379   | Layout 1             | `2e4667dc81bf`  |
| 1372   | Layout 1             | `2e4667dc81bf`  |
| 1366   | Layout 1             | `2e4667dc81bf`  |
| 1364   | Layout 1             | `2e4667dc81bf`  |
| 1363   | Layout 1             | `2e4667dc81bf`  |
| 1360   | Layout 1             | `2e4667dc81bf`  |
| 1358   | Layout 1             | `2e4667dc81bf`  |
| 1355   | Layout 1             | `2e4667dc81bf`  |
| 1351   | Layout 1             | `2e4667dc81bf`  |
| 1348   | Layout 1             | `2e4667dc81bf`  |
| 1346   | Layout 1             | `2e4667dc81bf`  |
| 1341   | Layout 1             | `2e4667dc81bf`  |
| 1340   | Layout 1             | `2e4667dc81bf`  |
| 1338   | Layout 1             | `2e4667dc81bf`  |
| 1335   | Layout 1             | `2e4667dc81bf`  |
| 1333   | Layout 1             | `2e4667dc81bf`  |
| 1329   | Layout 1             | `2e4667dc81bf`  |
| 1327   | Layout 1             | `2e4667dc81bf`  |
| 1324   | Layout 1             | `2e4667dc81bf`  |
| 1321   | Layout 1             | `2e4667dc81bf`  |
| 1319   | Layout 1             | `2e4667dc81bf`  |
| 1318   | Layout 1             | `2e4667dc81bf`  |
| 1316   | Layout 1             | `2e4667dc81bf`  |
| 1313   | Layout 1             | `2e4667dc81bf`  |
| 1311   | Layout 1             | `2e4667dc81bf`  |
| 1309   | Layout 1             | `2e4667dc81bf`  |
| 1304   | Layout 1             | `2e4667dc81bf`  |
| 1292   | Layout 1             | `2e4667dc81bf`  |
| 1286   | Layout 1             | `2e4667dc81bf`  |
| 1280   | Layout 1             | `2e4667dc81bf`  |
| 1276   | Layout 1             | `2e4667dc81bf`  |
| 1267   | Layout 1             | `2e4667dc81bf`  |
| 1261   | Layout 1             | `2e4667dc81bf`  |
| 1256   | Layout 1             | `2e4667dc81bf`  |
| 1250   | Layout 1             | `2e4667dc81bf`  |
| 1246   | Layout 1             | `2e4667dc81bf`  |
| 1239   | Layout 1             | `2e4667dc81bf`  |
| 1230   | Layout 1             | `2e4667dc81bf`  |
| 1226   | Layout 1             | `2e4667dc81bf`  |
| 1220   | Layout 1             | `2e4667dc81bf`  |
| 1217   | Layout 1             | `2e4667dc81bf`  |
| 1211   | Layout 1             | `2e4667dc81bf`  |
| 1210   | Layout 1             | `2e4667dc81bf`  |
| 1208   | Layout 1             | `2e4667dc81bf`  |
| 1203   | Layout 1             | `2e4667dc81bf`  |
| 1197   | Layout 1             | `2e4667dc81bf`  |
| 1194   | Layout 1             | `2e4667dc81bf`  |
| 1192   | Layout 1             | `2e4667dc81bf`  |
| 1187   | Layout 1             | `2e4667dc81bf`  |
| 1183   | Layout 1             | `2e4667dc81bf`  |
| 1177   | Layout 1             | `2e4667dc81bf`  |
| 1173   | Layout 1             | `2e4667dc81bf`  |
| 1167   | Layout 1             | `2e4667dc81bf`  |
| 1164   | Layout 1             | `2e4667dc81bf`  |
| 1156   | Layout 1             | `2e4667dc81bf`  |
| 1149   | Layout 1             | `2e4667dc81bf`  |
| 1144   | Layout 1             | `2e4667dc81bf`  |
| 1137   | Layout 1             | `2e4667dc81bf`  |
| 1132   | Layout 1             | `2e4667dc81bf`  |
| 1127   | Layout 1             | `2e4667dc81bf`  |
| 1122   | Layout 1             | `2e4667dc81bf`  |
| 1118   | Layout 1             | `2e4667dc81bf`  |
| 1114   | Layout 1             | `2e4667dc81bf`  |
| 1109   | Layout 1             | `2e4667dc81bf`  |
| 1102   | Layout 1             | `2e4667dc81bf`  |
| 1096   | Layout 1             | `2e4667dc81bf`  |
| 1088   | Layout 1             | `2e4667dc81bf`  |
| 1081   | Layout 1             | `2e4667dc81bf`  |
| 1076   | Layout 1             | `2e4667dc81bf`  |
| 1069   | Layout 1             | `2e4667dc81bf`  |
| 1064   | Layout 1             | `2e4667dc81bf`  |
| 1058   | Layout 1             | `2e4667dc81bf`  |
| 1051   | Layout 1             | `2e4667dc81bf`  |
| 1044   | Layout 1             | `2e4667dc81bf`  |
| 1036   | Layout 1             | `2e4667dc81bf`  |
| 1026   | Layout 1             | `2e4667dc81bf`  |
| 1016   | Layout 1             | `2e4667dc81bf`  |
| 1009   | Layout 1             | `2e4667dc81bf`  |
| 1005   | Layout 1             | `2e4667dc81bf`  |
| 1000   | Layout 1             | `2e4667dc81bf`  |
| 998    | Layout 1             | `2e4667dc81bf`  |
| 990    | Layout 1             | `2e4667dc81bf`  |
| 979    | Layout 1             | `2e4667dc81bf`  |
| 972    | Layout 1             | `2e4667dc81bf`  |
| 963    | Layout 1             | `2e4667dc81bf`  |
| 955    | Layout 1             | `2e4667dc81bf`  |
| 946    | Layout 1             | `2e4667dc81bf`  |
| 938    | Layout 1             | `2e4667dc81bf`  |
| 927    | Layout 1             | `2e4667dc81bf`  |
| 911    | Layout 1             | `2e4667dc81bf`  |
| 904    | Layout 1             | `2e4667dc81bf`  |
| 899    | Layout 1             | `2e4667dc81bf`  |
| 894    | Layout 1             | `2e4667dc81bf`  |
| 885    | Layout 1             | `2e4667dc81bf`  |
| 879    | Layout 1             | `2e4667dc81bf`  |
| 872    | Layout 1             | `2e4667dc81bf`  |
| 864    | Layout 1             | `2e4667dc81bf`  |
| 855    | Layout 1             | `2e4667dc81bf`  |
| 853    | Layout 1             | `2e4667dc81bf`  |
| 845    | Layout 1             | `2e4667dc81bf`  |
| 837    | Layout 1             | `2e4667dc81bf`  |
| 829    | Layout 1             | `2e4667dc81bf`  |
| 822    | Layout 1             | `2e4667dc81bf`  |
| 814    | Layout 1             | `2e4667dc81bf`  |
| 805    | Layout 1             | `2e4667dc81bf`  |
| 794    | No documented layout | `2e4667dc81bf`  |
| 787    | No documented layout | `2e4667dc81bf`  |
| 780    | No documented layout | `2e4667dc81bf`  |
| 771    | No documented layout | `2e4667dc81bf`  |
| 760    | No documented layout | `2e4667dc81bf`  |
| 748    | No documented layout | `2e4667dc81bf`  |
| 741    | No documented layout | `2e4667dc81bf`  |
| 736    | No documented layout | `2e4667dc81bf`  |
| 731    | No documented layout | `2e4667dc81bf`  |
| 723    | No documented layout | `2e4667dc81bf`  |
| 711    | No documented layout | `2e4667dc81bf`  |
| 707    | No documented layout | `2e4667dc81bf`  |
| 697    | No documented layout | `2e4667dc81bf`  |
| 689    | No documented layout | `2e4667dc81bf`  |
| 683    | No documented layout | `2e4667dc81bf`  |
| 678    | No documented layout | `2e4667dc81bf`  |
| 670    | No documented layout | `2e4667dc81bf`  |
| 661    | No documented layout | `2e4667dc81bf`  |
| 656    | No documented layout | `2e4667dc81bf`  |
| 652    | No documented layout | `2e4667dc81bf`  |
| 643    | No documented layout | `2e4667dc81bf`  |
| 637    | No documented layout | `2e4667dc81bf`  |
| 630    | No documented layout | `2e4667dc81bf`  |
| 627    | No documented layout | `2e4667dc81bf`  |
| 621    | No documented layout | `2e4667dc81bf`  |
| 617    | No documented layout | `2e4667dc81bf`  |
| 615    | No documented layout | `2e4667dc81bf`  |
| 606    | No file              | `2e4667dc81bf`  |
| 599    | No file              | `2e4667dc81bf`  |
| 592    | No file              | `2e4667dc81bf`  |
| 586    | No file              | `2e4667dc81bf`  |
| 577    | No file              | `2e4667dc81bf`  |
| 569    | No file              | `2e4667dc81bf`  |
| 561    | No file              | `2e4667dc81bf`  |
| 554    | No file              | `2e4667dc81bf`  |
| 542    | No file              | `2e4667dc81bf`  |
| 532    | No file              | `2e4667dc81bf`  |
| 531    | No file              | `2e4667dc81bf`  |
| 526    | No file              | `2e4667dc81bf`  |
| 521    | No file              | `2e4667dc81bf`  |
| 517    | No file              | `2e4667dc81bf`  |
| 510    | No file              | `2e4667dc81bf`  |
| 508    | No file              | `2e4667dc81bf`  |
| 504    | No file              | `2e4667dc81bf`  |
| 497    | No file              | `2e4667dc81bf`  |
| 491    | No file              | `2e4667dc81bf`  |
| 485    | No file              | `2e4667dc81bf`  |
| 478    | No file              | `2e4667dc81bf`  |
| 472    | No file              | `2e4667dc81bf`  |
| 466    | No file              | `2e4667dc81bf`  |
| 457    | No file              | `2e4667dc81bf`  |
| 452    | No file              | `2e4667dc81bf`  |
| 449    | No file              | `2e4667dc81bf`  |
| 435    | No file              | `2e4667dc81bf`  |

<!-- versions:end -->

## Companion Files

None. Item names come from LOC type 0 and character names from LOC type 6.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

PABR with two counted tables back to back, then the counted string table and
8-byte trailer of [`npcsimply.bss`](npcsimply_bss.md#string-table-variable-4-bytes--strings)
(`_common/pabr_strings.py`). The string table holds the two image paths the
Lakiaro rows name.

| Offset                   | Type                                 | Field              | Notes                                         |
| ------------------------ | ------------------------------------ | ------------------ | --------------------------------------------- |
| `+0x00`                  | char[4]                              | magic              | ASCII `PABR`                                  |
| `+0x04`                  | u32                                  | type_count         | Number of game types; 18 on client 3482       |
| `+0x08`                  | Type Row[type_count]                 | type_rows          | See Type Row                                  |
| `type_rows+0x00`         | u32                                  | collect_rate_count | Number of Lakiaro rows; 19 on client 3482     |
| `type_rows+0x04`         | Collect Rate Row[collect_rate_count] | collect_rate_rows  | See Collect Rate Row                          |
| `collect_rate_rows+0x00` | String Table                         | string_table       | See String Table                              |
| `string_table+0x00`      | u32                                  | string_table_start | Offset of the string table, where the rows end |
| `string_table+0x04`      | u32                                  | zero               | Always `0`                                    |

On client 3561 the file is 8 + 18 x 92 + 4 + 19 x 28 + 126 + 8 = 2,334
bytes.

### Type Row (92 bytes)

| Offset  | Type   | Field               | Notes                                                                    |
| ------- | ------ | ------------------- | ------------------------------------------------------------------------ |
| `+0x00` | u8     | game_type           | Row key, `1` to `18`                                                     |
| `+0x01` | u8     | game_type_dup       | Equal to `game_type` on every row                                        |
| `+0x02` | u8     | next_game           | `game_type` of the next game in the chain; `255` on the last one         |
| `+0x03` | u32    | min_damage_rate     | `1000000` on every row with a next game, `0` on the last ones            |
| `+0x07` | u32    | next_rate           | `1000000` on every row with a next game, `0` on the last ones            |
| `+0x0B` | u8     | life_type           | `0` on every row (clients 1784 and 3482)                                 |
| `+0x0C` | u32    | life_rate           | `5000` on every row (clients 1784 and 3482)                              |
| `+0x10` | u32[5] | tool_item_keys      | Hoes the game takes; `0` in a free slot                                  |
| `+0x24` | u32    | tool_rate           | `10000` on every row (clients 1784 and 3482)                             |
| `+0x28` | u32    | stone_rate          | `50000` to `300000` on client 3482, rising along each chain              |
| `+0x2C` | u32    | stone_drop_item_key | `4006` Rough Stone on every row (clients 1784 and 3482)                  |
| `+0x30` | u8     | col                 | Grid width: `12` or `14`; equal to `row` on every row                    |
| `+0x31` | u8     | row                 | Grid height: `12` or `14`                                                |
| `+0x32` | u8[4]  | start_pos           | `0, 0, 4, 4` on every row (clients 1784 and 3482)                        |
| `+0x36` | u8[6]  | min_root_count      | `7, 7, 4, 3, 3, 0` on the 12 x 12 games, `9, 9, 6, 5, 5, 0` on the 14 x 14 ones |
| `+0x3C` | u8[4]  | begin_root_count    | One count per side in Left, Right, Top, Bottom order (see Directions)    |
| `+0x40` | u8[4]  | use_slot_indexes    | `slot_index` groups of `minigamefindpattern.dbss`; `0` in a free slot    |
| `+0x44` | u32[6] | reward_item_keys    | Reward items, slot 0 first (see Rewards)                                 |

The rows are stored in key order 15 down to 1, then 18, 17, 16 (clients
1784 and 3482).

### Collect Rate Row (28 bytes)

| Offset  | Type   | Field           | Notes                                                                    |
| ------- | ------ | --------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32    | character_key   | Row key: a Lakiaro character (LOC type 6), unique                        |
| `+0x04` | u32    | unknown_02      | `1` on every row (clients 1784 and 3482); see Open Questions             |
| `+0x08` | u16[4] | slot_coordinate | Pixel rectangle (x1, y1, x2, y2) in `image_ref`'s image                  |
| `+0x10` | u32    | image_ref       | String table index of the image path                                     |
| `+0x14` | u8     | main_game_type  | `game_type` that opens the chain: `1`, `6` or `11` on client 3482        |
| `+0x15` | u32    | collect_rate    | `1000000` on every row (clients 1784 and 3482)                           |
| `+0x19` | u8     | depth           | `1` to `5`                                                               |
| `+0x1A` | u16    | vary_wp         | `0`, `20`, `30`, `40` or `50` on client 3482                             |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                          |
| ------- | ------------------ | ------------ | ------------------------------ |
| `+0x00` | u32                | string_count | `2` on clients 1784 and 3482   |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries            |

The two strings are `New_UI_Common_forLua\Window\MiniGame\MiniGameFind_03.dds`
(index 0) and `MiniGameFind_01.dds` (index 1) in the same folder, which is
`ui_texture/new_ui_common_forlua/window/minigame/` in the PAZ index.

## Layout 1

`character_key` is a u16.

### Collect Rate Row (26 bytes)

| Offset  | Type   | Field           | Notes                                                                    |
| ------- | ------ | --------------- | ------------------------------------------------------------------------ |
| `+0x00` | u16    | character_key | |
| `+0x02` | u32    | unknown_02 | |
| `+0x06` | u16[4] | slot_coordinate | |
| `+0x0E` | u32    | image_ref | |
| `+0x12` | u8     | main_game_type | |
| `+0x13` | u32    | collect_rate | |
| `+0x17` | u8     | depth | |
| `+0x18` | u16    | vary_wp | |

## Directions

`begin_root_count` holds one count per side in the order of the
`minigamefindpattern.dbss` direction values: Left, Right, Top, Bottom. The
order comes from the sheet (see Field Names): its `BeginRootCount_Left`,
`_Top`, `_Right` and `_Bottom` columns match bytes 0, 2, 1 and 3 on 18 of 18
rows (client 1784).

## Rewards

The minigame window Lua (`panel_minigame_find_all_1`, `getRewardIndex`)
highlights one of the six reward slots by the share it shows: slot 0 at
100%, otherwise slot 5 up to 20%, slot 4 up to 40%, slot 3 up to 60%, slot 2
up to 80% and slot 1 above. `FromClient_MiniGameFindSetReward` fills the
slots from a list of item keys.

On client 3482 chains 1 to 5 and 16 to 18 give Lakiaro sacks (`761251`
Young Lakiaro Sack to `761260` Primitive Lakiaro Sack) and chain 6 to 10 the
Lush ones (`761261` to `761270`); game type 16 also gives `720112` Wild
Grass Sack and `5439` Wild Grass. Chain 11 to 15 gives `720111` Wild Grass
Sack, `5439` Wild Grass and `5600` Weeds, as on client 1784.

## Field Names

The type rows are the `MiniGameFindType` sheet and the Lakiaro rows the
`MiniGameFindCollectRate` sheet of a private server's `DataSheets.bexcel` on
client 1784. Matched by key on the client 1784 file:

| Field                                 | Column                         | Same value (client 1784) |
| ------------------------------------- | ------------------------------ | ------------------------ |
| `game_type`                           | `GameType`                     | 18 of 18                 |
| `next_game` (`<null>` as `255`)       | `NextGame`                     | 18 of 18                 |
| `min_damage_rate`, `next_rate`        | `MinDamageRate`, `NextRate`    | 18 of 18                 |
| `life_type`, `life_rate`              | `LifeType`, `LifeRate`         | 18 of 18                 |
| `tool_item_keys`                      | `ToolIndex`                    | 18 of 18                 |
| `tool_rate`                           | `ToolRate`                     | 18 of 18                 |
| `stone_rate`, `stone_drop_item_key`   | `StoneRate`, `StoneDropKey`    | 18 of 18                 |
| `col`, `row`                          | `Col`, `Row`                   | 18 of 18                 |
| `start_pos`                           | `StartPos`                     | 18 of 18                 |
| `min_root_count`                      | `MinRootCount`                 | 18 of 18                 |
| `begin_root_count`                    | `BeginRootCount_*`             | 18 of 18                 |
| `use_slot_indexes`                    | `UseSlotIndexList`             | 18 of 18                 |
| `reward_item_keys`                    | `Reward_0` to `Reward_5`       | 18 of 18                 |
| `character_key`                       | `CharacterKey`                 | 12 of 14                 |
| `slot_coordinate`, `image_ref`        | `SlotCoordinate`, `ImageFile`  | 12 of 12                 |
| `main_game_type`, `collect_rate`      | `MainGameType`, `CollectRate`  | 12 of 12                 |
| `depth`, `vary_wp` (`<null>` as `0`)  | `Depth`, `VaryWp`              | 12 of 12                 |

The two sheet rows the client 1784 file lacks are `27635` and `27636`, the
only ones with `MainGameType` `16`. On client 3482 the same columns match 18
of 18 type keys except `begin_root_count` (17, game type 8 now ends in `1`)
and `reward_item_keys` (5, the new sack items), and 12 of 12 Lakiaro keys.
The sheet has no column for `unknown_02`. `col` and `row` are equal on every
row, so their order follows the sheet, not the data.

## Notes

- The tools on client 3482 are `16479` Manos Hoe, `16480` Dostter Hoe,
  `16540` Dostter Steel Hoe and `65496` QA Lakiaro Hoe on game types 1 to
  15, and `16652` [Event] Ahr Hoe and `65496` on 16 to 18.
- The Lakiaro characters are `27621` to `27630` and `27637`, `27638` (as on
  client 1784), and `24885` to `24889`, `25197` and `25198` (client 3482
  only); LOC type 6 names them all Lakiaro, `27626` to `27630` "... Lakiaro
  for Research".
- `slot_coordinate` and the image are the Lakiaro's picture: the Lua
  receives a texture path and a UV rectangle for the grid
  (`FromClient_Minigame_Find_All_DefaultImage`). The rectangles are 221 x
  221 pixels on every row of client 3482.
- The window Lua reads the damage share as `damageRate / 10000`, so rates
  in this minigame count `1000000` as 100%.

## Open Questions

### What `unknown_02` Holds

The u32 after `character_key` is `1` on every Lakiaro row of clients 1784
and 3482, and the `MiniGameFindCollectRate` sheet has no column left for
it.
