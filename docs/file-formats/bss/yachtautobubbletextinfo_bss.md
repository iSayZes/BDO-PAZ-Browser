# `yachtautobubbletextinfo.bss` Format

## Purpose

The speech bubbles of a Yar! match: what the player character and each
NPC opponent of [`yachtnpcdiceinfo.bss`](yachtnpcdiceinfo_bss.md) say when
something happens in the game. Each row is one trigger, either a game event
(scoring zero, winning, a turn passing) or a
[`yachthandrank.bss`](yachthandrank_bss.md) hand rank, with up to six
Korean lines. The plain PABR file holds the player's rows, then the NPCs'
rows, then the string table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes  | Records | Row bytes |
| ------ | -------------- | ----------------------------- | ------ | ------- | --------- |
| 2      | 3561 and later | `yachtautobubbletextinfo.bss` | 10,651 | 61 Row  | 38        |
| 1      | 1762 to 3537   | `yachtautobubbletextinfo.bss` | 10,529 | 61 Row  | 36        |

| Layout | File                          | Known            | Unknown     |
| ------ | ----------------------------- | ---------------- | ----------- |
| 2      | `yachtautobubbletextinfo.bss` | 10,590 B (99.4%) | 61 B (0.6%) |
| 1      | `yachtautobubbletextinfo.bss` | 10,468 B (99.4%) | 61 B (0.6%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `0c9356be9492`  |
| 3537   | Layout 1             | `0c9356be9492`  |
| 3483   | Layout 1             | `31d5a6ef2aa8`  |
| 3482   | Layout 1             | `0c9356be9492`  |
| 3474   | Layout 1             | `0c9356be9492`  |
| 3473   | Layout 1             | `0c9356be9492`  |
| 3464   | Layout 1             | `0c9356be9492`  |
| 3458   | Layout 1             | `0c9356be9492`  |
| 3454   | Layout 1             | `0c9356be9492`  |
| 3444   | Layout 1             | `0c9356be9492`  |
| 3435   | Layout 1             | `0c9356be9492`  |
| 3426   | Layout 1             | `0c9356be9492`  |
| 3418   | Layout 1             | `0c9356be9492`  |
| 3412   | Layout 1             | `0c9356be9492`  |
| 3402   | Layout 1             | `0c9356be9492`  |
| 3396   | Layout 1             | `0c9356be9492`  |
| 3387   | Layout 1             | `0c9356be9492`  |
| 3381   | Layout 1             | `0c9356be9492`  |
| 3373   | Layout 1             | `0c9356be9492`  |
| 3364   | Layout 1             | `0c9356be9492`  |
| 3356   | Layout 1             | `0c9356be9492`  |
| 3349   | Layout 1             | `0c9356be9492`  |
| 3342   | Layout 1             | `0c9356be9492`  |
| 3335   | Layout 1             | `0c9356be9492`  |
| 3326   | Layout 1             | `0c9356be9492`  |
| 3321   | Layout 1             | `0c9356be9492`  |
| 3314   | Layout 1             | `0c9356be9492`  |
| 3303   | Layout 1             | `0c9356be9492`  |
| 3302   | Layout 1             | `0c9356be9492`  |
| 3293   | Layout 1             | `0c9356be9492`  |
| 3283   | Layout 1             | `0c9356be9492`  |
| 3275   | Layout 1             | `0c9356be9492`  |
| 3267   | Layout 1             | `0c9356be9492`  |
| 3258   | Layout 1             | `0c9356be9492`  |
| 3251   | Layout 1             | `0c9356be9492`  |
| 3242   | Layout 1             | `0c9356be9492`  |
| 3235   | Layout 1             | `0c9356be9492`  |
| 3229   | Layout 1             | `0c9356be9492`  |
| 3212   | Layout 1             | `0c9356be9492`  |
| 3203   | Layout 1             | `0c9356be9492`  |
| 3193   | Layout 1             | `0c9356be9492`  |
| 3186   | Layout 1             | `0c9356be9492`  |
| 3177   | Layout 1             | `0c9356be9492`  |
| 3169   | Layout 1             | `0c9356be9492`  |
| 3158   | Layout 1             | `0c9356be9492`  |
| 3151   | Layout 1             | `0c9356be9492`  |
| 3144   | Layout 1             | `0c9356be9492`  |
| 3133   | Layout 1             | `0c9356be9492`  |
| 3125   | Layout 1             | `0c9356be9492`  |
| 3118   | Layout 1             | `0c9356be9492`  |
| 3111   | Layout 1             | `0c9356be9492`  |
| 3103   | Layout 1             | `0c9356be9492`  |
| 3095   | Layout 1             | `0c9356be9492`  |
| 3086   | Layout 1             | `0c9356be9492`  |
| 3072   | Layout 1             | `0c9356be9492`  |
| 3062   | Layout 1             | `0c9356be9492`  |
| 3052   | Layout 1             | `0c9356be9492`  |
| 3045   | Layout 1             | `0c9356be9492`  |
| 3037   | Layout 1             | `0c9356be9492`  |
| 3030   | Layout 1             | `0c9356be9492`  |
| 3021   | Layout 1             | `0c9356be9492`  |
| 3012   | Layout 1             | `0c9356be9492`  |
| 3002   | Layout 1             | `0c9356be9492`  |
| 2995   | Layout 1             | `0c9356be9492`  |
| 2987   | Layout 1             | `0c9356be9492`  |
| 2978   | Layout 1             | `0c9356be9492`  |
| 2970   | Layout 1             | `0c9356be9492`  |
| 2959   | Layout 1             | `0c9356be9492`  |
| 2951   | Layout 1             | `0c9356be9492`  |
| 2942   | Layout 1             | `0c9356be9492`  |
| 2935   | Layout 1             | `0c9356be9492`  |
| 2932   | Layout 1             | `0c9356be9492`  |
| 2923   | Layout 1             | `0c9356be9492`  |
| 2919   | Layout 1             | `0c9356be9492`  |
| 2907   | Layout 1             | `0c9356be9492`  |
| 2900   | Layout 1             | `0c9356be9492`  |
| 2891   | Layout 1             | `0c9356be9492`  |
| 2882   | Layout 1             | `0c9356be9492`  |
| 2872   | Layout 1             | `0c9356be9492`  |
| 2863   | Layout 1             | `0c9356be9492`  |
| 2855   | Layout 1             | `0c9356be9492`  |
| 2849   | Layout 1             | `0c9356be9492`  |
| 2844   | Layout 1             | `0c9356be9492`  |
| 2834   | Layout 1             | `0c9356be9492`  |
| 2825   | Layout 1             | `0c9356be9492`  |
| 2819   | Layout 1             | `0c9356be9492`  |
| 2811   | Layout 1             | `0c9356be9492`  |
| 2803   | Layout 1             | `0c9356be9492`  |
| 2794   | Layout 1             | `0c9356be9492`  |
| 2783   | Layout 1             | `0c9356be9492`  |
| 2774   | Layout 1             | `0c9356be9492`  |
| 2765   | Layout 1             | `0c9356be9492`  |
| 2756   | Layout 1             | `0c9356be9492`  |
| 2750   | Layout 1             | `0c9356be9492`  |
| 2743   | Layout 1             | `0c9356be9492`  |
| 2736   | Layout 1             | `0c9356be9492`  |
| 2726   | Layout 1             | `0c9356be9492`  |
| 2717   | Layout 1             | `0c9356be9492`  |
| 2709   | Layout 1             | `0c9356be9492`  |
| 2703   | Layout 1             | `0c9356be9492`  |
| 2695   | Layout 1             | `0c9356be9492`  |
| 2684   | Layout 1             | `0c9356be9492`  |
| 2672   | Layout 1             | `0c9356be9492`  |
| 2665   | Layout 1             | `0c9356be9492`  |
| 2657   | Layout 1             | `0c9356be9492`  |
| 2649   | Layout 1             | `0c9356be9492`  |
| 2644   | Layout 1             | `0c9356be9492`  |
| 2637   | Layout 1             | `0c9356be9492`  |
| 2629   | Layout 1             | `0c9356be9492`  |
| 2619   | Layout 1             | `0c9356be9492`  |
| 2612   | Layout 1             | `0c9356be9492`  |
| 2606   | Layout 1             | `0c9356be9492`  |
| 2602   | Layout 1             | `0c9356be9492`  |
| 2601   | Layout 1             | `0c9356be9492`  |
| 2592   | Layout 1             | `0c9356be9492`  |
| 2583   | Layout 1             | `0c9356be9492`  |
| 2575   | Layout 1             | `0c9356be9492`  |
| 2567   | Layout 1             | `0c9356be9492`  |
| 2560   | Layout 1             | `0c9356be9492`  |
| 2553   | Layout 1             | `0c9356be9492`  |
| 2545   | Layout 1             | `0c9356be9492`  |
| 2538   | Layout 1             | `0c9356be9492`  |
| 2529   | Layout 1             | `0c9356be9492`  |
| 2519   | Layout 1             | `0c9356be9492`  |
| 2513   | Layout 1             | `0c9356be9492`  |
| 2510   | Layout 1             | `0c9356be9492`  |
| 2507   | Layout 1             | `0c9356be9492`  |
| 2503   | Layout 1             | `0c9356be9492`  |
| 2498   | Layout 1             | `0c9356be9492`  |
| 2492   | Layout 1             | `0c9356be9492`  |
| 2487   | Layout 1             | `0c9356be9492`  |
| 2480   | Layout 1             | `0c9356be9492`  |
| 2474   | Layout 1             | `0c9356be9492`  |
| 2468   | Layout 1             | `0c9356be9492`  |
| 2460   | Layout 1             | `0c9356be9492`  |
| 2453   | Layout 1             | `0c9356be9492`  |
| 2444   | Layout 1             | `0c9356be9492`  |
| 2438   | Layout 1             | `0c9356be9492`  |
| 2434   | Layout 1             | `0c9356be9492`  |
| 2429   | Layout 1             | `0c9356be9492`  |
| 2421   | Layout 1             | `0c9356be9492`  |
| 2414   | Layout 1             | `0c9356be9492`  |
| 2407   | Layout 1             | `0c9356be9492`  |
| 2401   | Layout 1             | `0c9356be9492`  |
| 2397   | Layout 1             | `0c9356be9492`  |
| 2393   | Layout 1             | `0c9356be9492`  |
| 2384   | Layout 1             | `0c9356be9492`  |
| 2378   | Layout 1             | `0c9356be9492`  |
| 2372   | Layout 1             | `0c9356be9492`  |
| 2358   | Layout 1             | `0c9356be9492`  |
| 2352   | Layout 1             | `0c9356be9492`  |
| 2347   | Layout 1             | `0c9356be9492`  |
| 2343   | Layout 1             | `0c9356be9492`  |
| 2335   | Layout 1             | `0c9356be9492`  |
| 2327   | Layout 1             | `0c9356be9492`  |
| 2324   | Layout 1             | `0c9356be9492`  |
| 2319   | Layout 1             | `0c9356be9492`  |
| 2313   | Layout 1             | `0c9356be9492`  |
| 2308   | Layout 1             | `0c9356be9492`  |
| 2302   | Layout 1             | `0c9356be9492`  |
| 2295   | Layout 1             | `0c9356be9492`  |
| 2290   | Layout 1             | `0c9356be9492`  |
| 2284   | Layout 1             | `0c9356be9492`  |
| 2276   | Layout 1             | `0c9356be9492`  |
| 2269   | Layout 1             | `0c9356be9492`  |
| 2259   | Layout 1             | `0c9356be9492`  |
| 2250   | Layout 1             | `0c9356be9492`  |
| 2243   | Layout 1             | `0c9356be9492`  |
| 2235   | Layout 1             | `0c9356be9492`  |
| 2229   | Layout 1             | `0c9356be9492`  |
| 2224   | Layout 1             | `0c9356be9492`  |
| 2218   | Layout 1             | `0c9356be9492`  |
| 2215   | Layout 1             | `0c9356be9492`  |
| 2207   | Layout 1             | `0c9356be9492`  |
| 2203   | Layout 1             | `0c9356be9492`  |
| 2196   | Layout 1             | `0c9356be9492`  |
| 2192   | Layout 1             | `0c9356be9492`  |
| 2189   | Layout 1             | `0c9356be9492`  |
| 2183   | Layout 1             | `0c9356be9492`  |
| 2179   | Layout 1             | `0c9356be9492`  |
| 2171   | Layout 1             | `0c9356be9492`  |
| 2163   | Layout 1             | `0c9356be9492`  |
| 2156   | Layout 1             | `0c9356be9492`  |
| 2151   | Layout 1             | `0c9356be9492`  |
| 2147   | Layout 1             | `0c9356be9492`  |
| 2142   | Layout 1             | `0c9356be9492`  |
| 2138   | Layout 1             | `0c9356be9492`  |
| 2134   | Layout 1             | `0c9356be9492`  |
| 2130   | Layout 1             | `0c9356be9492`  |
| 2122   | Layout 1             | `0c9356be9492`  |
| 2107   | Layout 1             | `0c9356be9492`  |
| 2098   | Layout 1             | `0c9356be9492`  |
| 2089   | Layout 1             | `0c9356be9492`  |
| 2081   | Layout 1             | `0c9356be9492`  |
| 2073   | Layout 1             | `0c9356be9492`  |
| 2067   | Layout 1             | `0c9356be9492`  |
| 2063   | Layout 1             | `0c9356be9492`  |
| 2059   | Layout 1             | `0c9356be9492`  |
| 2052   | Layout 1             | `0c9356be9492`  |
| 2044   | Layout 1             | `0c9356be9492`  |
| 2039   | Layout 1             | `0c9356be9492`  |
| 2032   | Layout 1             | `0c9356be9492`  |
| 2025   | Layout 1             | `0c9356be9492`  |
| 2011   | Layout 1             | `0c9356be9492`  |
| 2005   | Layout 1             | `0c9356be9492`  |
| 2000   | Layout 1             | `0c9356be9492`  |
| 1996   | Layout 1             | `0c9356be9492`  |
| 1991   | Layout 1             | `0c9356be9492`  |
| 1985   | Layout 1             | `0c9356be9492`  |
| 1980   | Layout 1             | `0c9356be9492`  |
| 1969   | Layout 1             | `0c9356be9492`  |
| 1964   | Layout 1             | `0c9356be9492`  |
| 1958   | Layout 1             | `0c9356be9492`  |
| 1950   | Layout 1             | `0c9356be9492`  |
| 1945   | Layout 1             | `0c9356be9492`  |
| 1937   | Layout 1             | `0c9356be9492`  |
| 1933   | Layout 1             | `0c9356be9492`  |
| 1927   | Layout 1             | `0c9356be9492`  |
| 1921   | Layout 1             | `0c9356be9492`  |
| 1914   | Layout 1             | `0c9356be9492`  |
| 1908   | Layout 1             | `0c9356be9492`  |
| 1897   | Layout 1             | `0c9356be9492`  |
| 1892   | Layout 1             | `0c9356be9492`  |
| 1886   | Layout 1             | `0c9356be9492`  |
| 1881   | Layout 1             | `0c9356be9492`  |
| 1871   | Layout 1             | `0c9356be9492`  |
| 1866   | Layout 1             | `0c9356be9492`  |
| 1862   | Layout 1             | `0c9356be9492`  |
| 1854   | Layout 1             | `0c9356be9492`  |
| 1846   | Layout 1             | `0c9356be9492`  |
| 1838   | Layout 1             | `0c9356be9492`  |
| 1832   | Layout 1             | `0c9356be9492`  |
| 1826   | Layout 1             | `0c9356be9492`  |
| 1822   | Layout 1             | `0c9356be9492`  |
| 1818   | Layout 1             | `0c9356be9492`  |
| 1804   | Layout 1             | `0c9356be9492`  |
| 1794   | Layout 1             | `0c9356be9492`  |
| 1790   | Layout 1             | `0c9356be9492`  |
| 1784   | Layout 1             | `0c9356be9492`  |
| 1774   | Layout 1             | `0c9356be9492`  |
| 1771   | Layout 1             | `0c9356be9492`  |
| 1762   | Layout 1             | `0c9356be9492`  |
| 1759   | No documented layout | `0c9356be9492`  |
| 1754   | No file              | `0c9356be9492`  |
| 1749   | No file              | `0c9356be9492`  |
| 1743   | No file              | `0c9356be9492`  |
| 1737   | No file              | `0c9356be9492`  |
| 1731   | No file              | `0c9356be9492`  |
| 1725   | No file              | `0c9356be9492`  |
| 1717   | No file              | `0c9356be9492`  |
| 1710   | No file              | `0c9356be9492`  |
| 1704   | No file              | `0c9356be9492`  |
| 1698   | No file              | `0c9356be9492`  |
| 1690   | No file              | `0c9356be9492`  |
| 1685   | No file              | `0c9356be9492`  |
| 1680   | No file              | `0c9356be9492`  |
| 1674   | No file              | `0c9356be9492`  |
| 1668   | No file              | `0c9356be9492`  |
| 1659   | No file              | `0c9356be9492`  |
| 1649   | No file              | `0c9356be9492`  |
| 1642   | No file              | `0c9356be9492`  |
| 1636   | No file              | `0c9356be9492`  |
| 1628   | No file              | `0c9356be9492`  |
| 1622   | No file              | `0c9356be9492`  |
| 1614   | No file              | `0c9356be9492`  |
| 1608   | No file              | `0c9356be9492`  |
| 1602   | No file              | `0c9356be9492`  |
| 1598   | No file              | `0c9356be9492`  |
| 1594   | No file              | `0c9356be9492`  |
| 1590   | No file              | `0c9356be9492`  |
| 1587   | No file              | `0c9356be9492`  |
| 1584   | No file              | `0c9356be9492`  |
| 1579   | No file              | `0c9356be9492`  |
| 1572   | No file              | `0c9356be9492`  |
| 1565   | No file              | `0c9356be9492`  |
| 1559   | No file              | `0c9356be9492`  |
| 1554   | No file              | `0c9356be9492`  |
| 1547   | No file              | `0c9356be9492`  |
| 1537   | No file              | `0c9356be9492`  |
| 1529   | No file              | `0c9356be9492`  |
| 1524   | No file              | `0c9356be9492`  |
| 1519   | No file              | `0c9356be9492`  |
| 1509   | No file              | `0c9356be9492`  |
| 1506   | No file              | `0c9356be9492`  |
| 1504   | No file              | `0c9356be9492`  |
| 1500   | No file              | `0c9356be9492`  |
| 1493   | No file              | `0c9356be9492`  |
| 1489   | No file              | `0c9356be9492`  |
| 1485   | No file              | `0c9356be9492`  |
| 1481   | No file              | `0c9356be9492`  |
| 1474   | No file              | `0c9356be9492`  |
| 1466   | No file              | `0c9356be9492`  |
| 1462   | No file              | `0c9356be9492`  |
| 1459   | No file              | `0c9356be9492`  |
| 1453   | No file              | `0c9356be9492`  |
| 1450   | No file              | `0c9356be9492`  |
| 1445   | No file              | `0c9356be9492`  |
| 1439   | No file              | `0c9356be9492`  |
| 1433   | No file              | `0c9356be9492`  |
| 1430   | No file              | `0c9356be9492`  |
| 1426   | No file              | `0c9356be9492`  |
| 1421   | No file              | `0c9356be9492`  |
| 1417   | No file              | `0c9356be9492`  |
| 1416   | No file              | `0c9356be9492`  |
| 1409   | No file              | `0c9356be9492`  |
| 1405   | No file              | `0c9356be9492`  |
| 1401   | No file              | `0c9356be9492`  |
| 1396   | No file              | `0c9356be9492`  |
| 1391   | No file              | `0c9356be9492`  |
| 1390   | No file              | `0c9356be9492`  |
| 1386   | No file              | `0c9356be9492`  |
| 1381   | No file              | `0c9356be9492`  |
| 1379   | No file              | `0c9356be9492`  |
| 1372   | No file              | `0c9356be9492`  |
| 1366   | No file              | `0c9356be9492`  |
| 1364   | No file              | `0c9356be9492`  |
| 1363   | No file              | `0c9356be9492`  |
| 1360   | No file              | `0c9356be9492`  |
| 1358   | No file              | `0c9356be9492`  |
| 1355   | No file              | `0c9356be9492`  |
| 1351   | No file              | `0c9356be9492`  |
| 1348   | No file              | `0c9356be9492`  |
| 1346   | No file              | `0c9356be9492`  |
| 1341   | No file              | `0c9356be9492`  |
| 1340   | No file              | `0c9356be9492`  |
| 1338   | No file              | `0c9356be9492`  |
| 1335   | No file              | `0c9356be9492`  |
| 1333   | No file              | `0c9356be9492`  |
| 1329   | No file              | `0c9356be9492`  |
| 1327   | No file              | `0c9356be9492`  |
| 1324   | No file              | `0c9356be9492`  |
| 1321   | No file              | `0c9356be9492`  |
| 1319   | No file              | `0c9356be9492`  |
| 1318   | No file              | `0c9356be9492`  |
| 1316   | No file              | `0c9356be9492`  |
| 1313   | No file              | `0c9356be9492`  |
| 1311   | No file              | `0c9356be9492`  |
| 1309   | No file              | `0c9356be9492`  |
| 1304   | No file              | `0c9356be9492`  |
| 1292   | No file              | `0c9356be9492`  |
| 1286   | No file              | `0c9356be9492`  |
| 1280   | No file              | `0c9356be9492`  |
| 1276   | No file              | `0c9356be9492`  |
| 1267   | No file              | `0c9356be9492`  |
| 1261   | No file              | `0c9356be9492`  |
| 1256   | No file              | `0c9356be9492`  |
| 1250   | No file              | `0c9356be9492`  |
| 1246   | No file              | `0c9356be9492`  |
| 1239   | No file              | `0c9356be9492`  |
| 1230   | No file              | `0c9356be9492`  |
| 1226   | No file              | `0c9356be9492`  |
| 1220   | No file              | `0c9356be9492`  |
| 1217   | No file              | `0c9356be9492`  |
| 1211   | No file              | `0c9356be9492`  |
| 1210   | No file              | `0c9356be9492`  |
| 1208   | No file              | `0c9356be9492`  |
| 1203   | No file              | `0c9356be9492`  |
| 1197   | No file              | `0c9356be9492`  |
| 1194   | No file              | `0c9356be9492`  |
| 1192   | No file              | `0c9356be9492`  |
| 1187   | No file              | `0c9356be9492`  |
| 1183   | No file              | `0c9356be9492`  |
| 1177   | No file              | `0c9356be9492`  |
| 1173   | No file              | `0c9356be9492`  |
| 1167   | No file              | `0c9356be9492`  |
| 1164   | No file              | `0c9356be9492`  |
| 1156   | No file              | `0c9356be9492`  |
| 1149   | No file              | `0c9356be9492`  |
| 1144   | No file              | `0c9356be9492`  |
| 1137   | No file              | `0c9356be9492`  |
| 1132   | No file              | `0c9356be9492`  |
| 1127   | No file              | `0c9356be9492`  |
| 1122   | No file              | `0c9356be9492`  |
| 1118   | No file              | `0c9356be9492`  |
| 1114   | No file              | `0c9356be9492`  |
| 1109   | No file              | `0c9356be9492`  |
| 1102   | No file              | `0c9356be9492`  |
| 1096   | No file              | `0c9356be9492`  |
| 1088   | No file              | `0c9356be9492`  |
| 1081   | No file              | `0c9356be9492`  |
| 1076   | No file              | `0c9356be9492`  |
| 1069   | No file              | `0c9356be9492`  |
| 1064   | No file              | `0c9356be9492`  |
| 1058   | No file              | `0c9356be9492`  |
| 1051   | No file              | `0c9356be9492`  |
| 1044   | No file              | `0c9356be9492`  |
| 1036   | No file              | `0c9356be9492`  |
| 1026   | No file              | `0c9356be9492`  |
| 1016   | No file              | `0c9356be9492`  |
| 1009   | No file              | `0c9356be9492`  |
| 1005   | No file              | `0c9356be9492`  |
| 1000   | No file              | `0c9356be9492`  |
| 998    | No file              | `0c9356be9492`  |
| 990    | No file              | `0c9356be9492`  |
| 979    | No file              | `0c9356be9492`  |
| 972    | No file              | `0c9356be9492`  |
| 963    | No file              | `0c9356be9492`  |
| 955    | No file              | `0c9356be9492`  |
| 946    | No file              | `0c9356be9492`  |
| 938    | No file              | `0c9356be9492`  |
| 927    | No file              | `0c9356be9492`  |
| 911    | No file              | `0c9356be9492`  |
| 904    | No file              | `0c9356be9492`  |
| 899    | No file              | `0c9356be9492`  |
| 894    | No file              | `0c9356be9492`  |
| 885    | No file              | `0c9356be9492`  |
| 879    | No file              | `0c9356be9492`  |
| 872    | No file              | `0c9356be9492`  |
| 864    | No file              | `0c9356be9492`  |
| 855    | No file              | `0c9356be9492`  |
| 853    | No file              | `0c9356be9492`  |
| 845    | No file              | `0c9356be9492`  |
| 837    | No file              | `0c9356be9492`  |
| 829    | No file              | `0c9356be9492`  |
| 822    | No file              | `0c9356be9492`  |
| 814    | No file              | `0c9356be9492`  |
| 805    | No file              | `0c9356be9492`  |
| 794    | No file              | `0c9356be9492`  |
| 787    | No file              | `0c9356be9492`  |
| 780    | No file              | `0c9356be9492`  |
| 771    | No file              | `0c9356be9492`  |
| 760    | No file              | `0c9356be9492`  |
| 748    | No file              | `0c9356be9492`  |
| 741    | No file              | `0c9356be9492`  |
| 736    | No file              | `0c9356be9492`  |
| 731    | No file              | `0c9356be9492`  |
| 723    | No file              | `0c9356be9492`  |
| 711    | No file              | `0c9356be9492`  |
| 707    | No file              | `0c9356be9492`  |
| 697    | No file              | `0c9356be9492`  |
| 689    | No file              | `0c9356be9492`  |
| 683    | No file              | `0c9356be9492`  |
| 678    | No file              | `0c9356be9492`  |
| 670    | No file              | `0c9356be9492`  |
| 661    | No file              | `0c9356be9492`  |
| 656    | No file              | `0c9356be9492`  |
| 652    | No file              | `0c9356be9492`  |
| 643    | No file              | `0c9356be9492`  |
| 637    | No file              | `0c9356be9492`  |
| 630    | No file              | `0c9356be9492`  |
| 627    | No file              | `0c9356be9492`  |
| 621    | No file              | `0c9356be9492`  |
| 617    | No file              | `0c9356be9492`  |
| 615    | No file              | `0c9356be9492`  |
| 606    | No file              | `0c9356be9492`  |
| 599    | No file              | `0c9356be9492`  |
| 592    | No file              | `0c9356be9492`  |
| 586    | No file              | `0c9356be9492`  |
| 577    | No file              | `0c9356be9492`  |
| 569    | No file              | `0c9356be9492`  |
| 561    | No file              | `0c9356be9492`  |
| 554    | No file              | `0c9356be9492`  |
| 542    | No file              | `0c9356be9492`  |
| 532    | No file              | `0c9356be9492`  |
| 531    | No file              | `0c9356be9492`  |
| 526    | No file              | `0c9356be9492`  |
| 521    | No file              | `0c9356be9492`  |
| 517    | No file              | `0c9356be9492`  |
| 510    | No file              | `0c9356be9492`  |
| 508    | No file              | `0c9356be9492`  |
| 504    | No file              | `0c9356be9492`  |
| 497    | No file              | `0c9356be9492`  |
| 491    | No file              | `0c9356be9492`  |
| 485    | No file              | `0c9356be9492`  |
| 478    | No file              | `0c9356be9492`  |
| 472    | No file              | `0c9356be9492`  |
| 466    | No file              | `0c9356be9492`  |
| 457    | No file              | `0c9356be9492`  |
| 452    | No file              | `0c9356be9492`  |
| 449    | No file              | `0c9356be9492`  |
| 435    | No file              | `0c9356be9492`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                                 |
| --------------------- | -------- | ---------------------------------------------------------------------------------------------------- |
| `yachthandrank.bss`   | Optional | Korean hand rank names, where LOC has none                                                           |
| `languagedata_en.loc` | Optional | Lines (LOC type 112, `str_id1=bubble_text_key`, `str_id4` = line slot `0` to `5`), NPC names (LOC type 6), hand rank names (LOC type 105) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset              | Type            | Field              | Notes                                         |
| ------------------- | --------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]         | magic              | ASCII `PABR`                                  |
| `+0x04`             | u32             | pc_count           | Number of player rows                         |
| `+0x08`             | Row[pc_count]   | pc_rows            | Rows with `character_key` `0`; see Row        |
| `pc_rows+0x00`      | u32             | npc_count          | Number of NPC rows                            |
| `pc_rows+0x04`      | Row[npc_count]  | npc_rows           | Rows with an NPC's `character_key`; see Row   |
| `npc_rows+0x00`     | String Table    | string_table       | See String Table                              |
| `string_table+0x00` | u32             | string_table_start | Offset of `string_count`, where the rows end  |
| `string_table+0x04` | u32             | zero               | Always `0`                                    |

The string table has the shape `exploration.bss` and `npcsimply.bss` use
(`_common/pabr_strings.py`). The NPC rows end exactly at
`string_table_start`.

### Row (38 bytes)

| Offset  | Type   | Field            | Notes                                                                       |
| ------- | ------ | ---------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32    | bubble_text_key  | Unique key over both groups, LOC type 112 `str_id1`                         |
| `+0x04` | u32    | character_key    | The NPC who speaks; `0` in every player row                                 |
| `+0x08` | u32    | hand_rank_key    | The `yachthandrank.bss` hand that triggers the row; `0` when `condition` does |
| `+0x0C` | u32[6] | text_kr_indexes  | String table index of each Korean line; unused slots point at an empty string |
| `+0x24` | u8     | condition        | The game event that triggers the row, see Conditions; `0` when `hand_rank_key` does |
| `+0x25` | u8     | unknown_23       | `1` in every player row, `0` in every NPC row (clients 1784 and 3474)       |

The two groups share the key range: on client 3474 the player rows hold
keys 1 to 5 and the NPC rows 6 to 61.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                        |
| ------- | ------------------ | ------------ | ------------------------------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings (185 on client 3474)                       |
| `+0x04` | pstr[string_count] | strings      | UTF-16 lines, each once: rows with the same line share its index |

## Layout 1

`character_key` is a u16.

### Row (36 bytes)

| Offset  | Type   | Field            | Notes                                                                       |
| ------- | ------ | ---------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32    | bubble_text_key | |
| `+0x04` | u16    | character_key | |
| `+0x06` | u32    | hand_rank_key | |
| `+0x0A` | u32[6] | text_kr_indexes | |
| `+0x22` | u8     | condition | |
| `+0x23` | u8     | unknown_23 | |

## Conditions

The names come from the developer note on the `Condition` column in the
`#참조` sheet of a private server's `datasheet_minigame.xlsm` on client
1784; the speaker is the row's NPC, or the player in a player row.

| Value | Trigger                                  |
| ----- | ---------------------------------------- |
| `0`   | None; the row has a `hand_rank_key`      |
| `1`   | The speaker scores 0 points              |
| `2`   | The speaker scores more than the opponent |
| `3`   | The game starts                          |
| `4`   | The speaker wins                         |
| `5`   | The speaker loses                        |
| `6`   | 10 seconds are left in the turn          |
| `7`   | The turn passes to the speaker           |

On client 3474 the 5 player rows are conditions `1` and `2` and hand ranks
`11`, `12` and `14`. Each of the 8 NPCs of `yachtnpcdiceinfo.bss` has 7
rows, conditions `1` to `7` in order; condition `7` has six lines, every
other row three.

## Field Names

The `YachtBubbleText` sheet of a private server's `datasheet_minigame.xlsm`
on client 1784 has the columns `Index` (`bubble_text_key`), `CharacterKey`
(`character_key`), `Condition` (`condition`), `HandRankKey`
(`hand_rank_key`) and `~Desc_1` to `~Desc_6` (`text_kr_indexes`, in slot
order). Its 33 rows match the 33 rows of client 1784 and rows 1 to 33 of
client 3474 in every column and line. The sheet has no column for
`unknown_23` and no grouping: the file puts the rows without an NPC first,
which the `#참조` sheet marks as the player (`<null> = PC`).

## Notes

- Client 1784 holds the 5 player rows and 28 NPC rows (keys 6 to 33, the
  first four NPCs). Client 3474 adds keys 34 to 61 for Narangerel, Kakuo,
  Shakatu and Nolbu.
- Kakuo (`59739`) reuses Crio's (`40012`) Korean lines, one line aside, so
  their rows share string indexes. LOC type 112 gives each its own English
  text: slot 2 of Crio's key 20 reads "Were these cards hidden up your
  sleeve? Queek?", slot 2 of Kakuo's key 41 "Were these cards hidden up yer
  sleeve? Queek?".
- The client Lua calls no getter of this table. The match window
  (`panel_window_minigame_yachtdice_2.luac`) gets each bubble through the
  event `FromClient_processYachtGameBubbleText(isPlayer, bubbleText)` and
  shows it only in a game against an NPC
  (`__eMiniGameDBType_YachtDice_PVE`).

## Open Questions

### What `unknown_23` Is

The byte is `1` in the 5 player rows and `0` in the NPC rows on both
clients, so it repeats which group a row is in. No sheet column holds it.
The bubble event passes an `isPlayer` flag, which the byte may feed; a
player row with `0`, or an NPC row with `1`, would tell whether it is a
separate flag.
