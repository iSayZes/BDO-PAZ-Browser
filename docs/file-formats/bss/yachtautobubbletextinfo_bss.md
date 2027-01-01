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
| 3      | 3561 and later | `yachtautobubbletextinfo.bss` | 10,651 | 61 Row  | 38        |
| 2      | 1762 to 3537   | `yachtautobubbletextinfo.bss` | 10,529 | 61 Row  | 36        |
| 1      | 1759           | `yachtautobubbletextinfo.bss` | 10,051 | 67 Row  | 24        |

| Layout | File                          | Known             | Unknown    |
| ------ | ----------------------------- | ----------------- | ---------- |
| 3      | `yachtautobubbletextinfo.bss` | 10,651 B (100.0%) | 0 B (0.0%) |
| 2      | `yachtautobubbletextinfo.bss` | 10,529 B (100.0%) | 0 B (0.0%) |
| 1      | `yachtautobubbletextinfo.bss` | 10,051 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `546bc6dad24d`  |
| 3561   | Layout 3 | `546bc6dad24d`  |
| 3537   | Layout 2 | `546bc6dad24d`  |
| 3483   | Layout 2 | `546bc6dad24d`  |
| 3482   | Layout 2 | `546bc6dad24d`  |
| 3474   | Layout 2 | `546bc6dad24d`  |
| 3473   | Layout 2 | `546bc6dad24d`  |
| 3464   | Layout 2 | `546bc6dad24d`  |
| 3458   | Layout 2 | `546bc6dad24d`  |
| 3454   | Layout 2 | `546bc6dad24d`  |
| 3444   | Layout 2 | `546bc6dad24d`  |
| 3435   | Layout 2 | `546bc6dad24d`  |
| 3426   | Layout 2 | `546bc6dad24d`  |
| 3418   | Layout 2 | `546bc6dad24d`  |
| 3412   | Layout 2 | `546bc6dad24d`  |
| 3402   | Layout 2 | `546bc6dad24d`  |
| 3396   | Layout 2 | `546bc6dad24d`  |
| 3387   | Layout 2 | `546bc6dad24d`  |
| 3381   | Layout 2 | `546bc6dad24d`  |
| 3373   | Layout 2 | `546bc6dad24d`  |
| 3364   | Layout 2 | `546bc6dad24d`  |
| 3356   | Layout 2 | `546bc6dad24d`  |
| 3349   | Layout 2 | `546bc6dad24d`  |
| 3342   | Layout 2 | `546bc6dad24d`  |
| 3335   | Layout 2 | `546bc6dad24d`  |
| 3326   | Layout 2 | `546bc6dad24d`  |
| 3321   | Layout 2 | `546bc6dad24d`  |
| 3314   | Layout 2 | `546bc6dad24d`  |
| 3303   | Layout 2 | `546bc6dad24d`  |
| 3302   | Layout 2 | `546bc6dad24d`  |
| 3293   | Layout 2 | `546bc6dad24d`  |
| 3283   | Layout 2 | `546bc6dad24d`  |
| 3275   | Layout 2 | `546bc6dad24d`  |
| 3267   | Layout 2 | `546bc6dad24d`  |
| 3258   | Layout 2 | `546bc6dad24d`  |
| 3251   | Layout 2 | `546bc6dad24d`  |
| 3242   | Layout 2 | `546bc6dad24d`  |
| 3235   | Layout 2 | `546bc6dad24d`  |
| 3229   | Layout 2 | `546bc6dad24d`  |
| 3212   | Layout 2 | `546bc6dad24d`  |
| 3203   | Layout 2 | `546bc6dad24d`  |
| 3193   | Layout 2 | `546bc6dad24d`  |
| 3186   | Layout 2 | `546bc6dad24d`  |
| 3177   | Layout 2 | `546bc6dad24d`  |
| 3169   | Layout 2 | `546bc6dad24d`  |
| 3158   | Layout 2 | `546bc6dad24d`  |
| 3151   | Layout 2 | `546bc6dad24d`  |
| 3144   | Layout 2 | `546bc6dad24d`  |
| 3133   | Layout 2 | `546bc6dad24d`  |
| 3125   | Layout 2 | `546bc6dad24d`  |
| 3118   | Layout 2 | `546bc6dad24d`  |
| 3111   | Layout 2 | `546bc6dad24d`  |
| 3103   | Layout 2 | `546bc6dad24d`  |
| 3095   | Layout 2 | `546bc6dad24d`  |
| 3086   | Layout 2 | `546bc6dad24d`  |
| 3072   | Layout 2 | `546bc6dad24d`  |
| 3062   | Layout 2 | `546bc6dad24d`  |
| 3052   | Layout 2 | `546bc6dad24d`  |
| 3045   | Layout 2 | `546bc6dad24d`  |
| 3037   | Layout 2 | `546bc6dad24d`  |
| 3030   | Layout 2 | `546bc6dad24d`  |
| 3021   | Layout 2 | `546bc6dad24d`  |
| 3012   | Layout 2 | `546bc6dad24d`  |
| 3002   | Layout 2 | `546bc6dad24d`  |
| 2995   | Layout 2 | `546bc6dad24d`  |
| 2987   | Layout 2 | `546bc6dad24d`  |
| 2978   | Layout 2 | `546bc6dad24d`  |
| 2970   | Layout 2 | `546bc6dad24d`  |
| 2959   | Layout 2 | `546bc6dad24d`  |
| 2951   | Layout 2 | `546bc6dad24d`  |
| 2942   | Layout 2 | `546bc6dad24d`  |
| 2935   | Layout 2 | `546bc6dad24d`  |
| 2932   | Layout 2 | `546bc6dad24d`  |
| 2923   | Layout 2 | `546bc6dad24d`  |
| 2919   | Layout 2 | `546bc6dad24d`  |
| 2907   | Layout 2 | `546bc6dad24d`  |
| 2900   | Layout 2 | `546bc6dad24d`  |
| 2891   | Layout 2 | `546bc6dad24d`  |
| 2882   | Layout 2 | `546bc6dad24d`  |
| 2872   | Layout 2 | `546bc6dad24d`  |
| 2863   | Layout 2 | `546bc6dad24d`  |
| 2855   | Layout 2 | `546bc6dad24d`  |
| 2849   | Layout 2 | `546bc6dad24d`  |
| 2844   | Layout 2 | `546bc6dad24d`  |
| 2834   | Layout 2 | `546bc6dad24d`  |
| 2825   | Layout 2 | `546bc6dad24d`  |
| 2819   | Layout 2 | `546bc6dad24d`  |
| 2811   | Layout 2 | `546bc6dad24d`  |
| 2803   | Layout 2 | `546bc6dad24d`  |
| 2794   | Layout 2 | `546bc6dad24d`  |
| 2783   | Layout 2 | `546bc6dad24d`  |
| 2774   | Layout 2 | `546bc6dad24d`  |
| 2765   | Layout 2 | `546bc6dad24d`  |
| 2756   | Layout 2 | `546bc6dad24d`  |
| 2750   | Layout 2 | `546bc6dad24d`  |
| 2743   | Layout 2 | `546bc6dad24d`  |
| 2736   | Layout 2 | `546bc6dad24d`  |
| 2726   | Layout 2 | `546bc6dad24d`  |
| 2717   | Layout 2 | `546bc6dad24d`  |
| 2709   | Layout 2 | `546bc6dad24d`  |
| 2703   | Layout 2 | `546bc6dad24d`  |
| 2695   | Layout 2 | `546bc6dad24d`  |
| 2684   | Layout 2 | `546bc6dad24d`  |
| 2672   | Layout 2 | `546bc6dad24d`  |
| 2665   | Layout 2 | `546bc6dad24d`  |
| 2657   | Layout 2 | `546bc6dad24d`  |
| 2649   | Layout 2 | `546bc6dad24d`  |
| 2644   | Layout 2 | `546bc6dad24d`  |
| 2637   | Layout 2 | `546bc6dad24d`  |
| 2629   | Layout 2 | `546bc6dad24d`  |
| 2619   | Layout 2 | `546bc6dad24d`  |
| 2612   | Layout 2 | `546bc6dad24d`  |
| 2606   | Layout 2 | `546bc6dad24d`  |
| 2602   | Layout 2 | `546bc6dad24d`  |
| 2601   | Layout 2 | `546bc6dad24d`  |
| 2592   | Layout 2 | `546bc6dad24d`  |
| 2583   | Layout 2 | `546bc6dad24d`  |
| 2575   | Layout 2 | `546bc6dad24d`  |
| 2567   | Layout 2 | `546bc6dad24d`  |
| 2560   | Layout 2 | `546bc6dad24d`  |
| 2553   | Layout 2 | `546bc6dad24d`  |
| 2545   | Layout 2 | `546bc6dad24d`  |
| 2538   | Layout 2 | `546bc6dad24d`  |
| 2529   | Layout 2 | `546bc6dad24d`  |
| 2519   | Layout 2 | `546bc6dad24d`  |
| 2513   | Layout 2 | `546bc6dad24d`  |
| 2510   | Layout 2 | `546bc6dad24d`  |
| 2507   | Layout 2 | `546bc6dad24d`  |
| 2503   | Layout 2 | `546bc6dad24d`  |
| 2498   | Layout 2 | `546bc6dad24d`  |
| 2492   | Layout 2 | `546bc6dad24d`  |
| 2487   | Layout 2 | `546bc6dad24d`  |
| 2480   | Layout 2 | `546bc6dad24d`  |
| 2474   | Layout 2 | `546bc6dad24d`  |
| 2468   | Layout 2 | `546bc6dad24d`  |
| 2460   | Layout 2 | `546bc6dad24d`  |
| 2453   | Layout 2 | `546bc6dad24d`  |
| 2444   | Layout 2 | `546bc6dad24d`  |
| 2438   | Layout 2 | `546bc6dad24d`  |
| 2434   | Layout 2 | `546bc6dad24d`  |
| 2429   | Layout 2 | `546bc6dad24d`  |
| 2421   | Layout 2 | `546bc6dad24d`  |
| 2414   | Layout 2 | `546bc6dad24d`  |
| 2407   | Layout 2 | `546bc6dad24d`  |
| 2401   | Layout 2 | `546bc6dad24d`  |
| 2397   | Layout 2 | `546bc6dad24d`  |
| 2393   | Layout 2 | `546bc6dad24d`  |
| 2384   | Layout 2 | `546bc6dad24d`  |
| 2378   | Layout 2 | `546bc6dad24d`  |
| 2372   | Layout 2 | `546bc6dad24d`  |
| 2358   | Layout 2 | `546bc6dad24d`  |
| 2352   | Layout 2 | `546bc6dad24d`  |
| 2347   | Layout 2 | `546bc6dad24d`  |
| 2343   | Layout 2 | `546bc6dad24d`  |
| 2335   | Layout 2 | `546bc6dad24d`  |
| 2327   | Layout 2 | `546bc6dad24d`  |
| 2324   | Layout 2 | `546bc6dad24d`  |
| 2319   | Layout 2 | `546bc6dad24d`  |
| 2313   | Layout 2 | `546bc6dad24d`  |
| 2308   | Layout 2 | `546bc6dad24d`  |
| 2302   | Layout 2 | `546bc6dad24d`  |
| 2295   | Layout 2 | `546bc6dad24d`  |
| 2290   | Layout 2 | `546bc6dad24d`  |
| 2284   | Layout 2 | `546bc6dad24d`  |
| 2276   | Layout 2 | `546bc6dad24d`  |
| 2269   | Layout 2 | `546bc6dad24d`  |
| 2259   | Layout 2 | `546bc6dad24d`  |
| 2250   | Layout 2 | `546bc6dad24d`  |
| 2243   | Layout 2 | `546bc6dad24d`  |
| 2235   | Layout 2 | `546bc6dad24d`  |
| 2229   | Layout 2 | `546bc6dad24d`  |
| 2224   | Layout 2 | `546bc6dad24d`  |
| 2218   | Layout 2 | `546bc6dad24d`  |
| 2215   | Layout 2 | `546bc6dad24d`  |
| 2207   | Layout 2 | `546bc6dad24d`  |
| 2203   | Layout 2 | `546bc6dad24d`  |
| 2196   | Layout 2 | `546bc6dad24d`  |
| 2192   | Layout 2 | `546bc6dad24d`  |
| 2189   | Layout 2 | `546bc6dad24d`  |
| 2183   | Layout 2 | `546bc6dad24d`  |
| 2179   | Layout 2 | `546bc6dad24d`  |
| 2171   | Layout 2 | `546bc6dad24d`  |
| 2163   | Layout 2 | `546bc6dad24d`  |
| 2156   | Layout 2 | `546bc6dad24d`  |
| 2151   | Layout 2 | `546bc6dad24d`  |
| 2147   | Layout 2 | `546bc6dad24d`  |
| 2142   | Layout 2 | `546bc6dad24d`  |
| 2138   | Layout 2 | `546bc6dad24d`  |
| 2134   | Layout 2 | `546bc6dad24d`  |
| 2130   | Layout 2 | `546bc6dad24d`  |
| 2122   | Layout 2 | `546bc6dad24d`  |
| 2107   | Layout 2 | `546bc6dad24d`  |
| 2098   | Layout 2 | `546bc6dad24d`  |
| 2089   | Layout 2 | `546bc6dad24d`  |
| 2081   | Layout 2 | `546bc6dad24d`  |
| 2073   | Layout 2 | `546bc6dad24d`  |
| 2067   | Layout 2 | `546bc6dad24d`  |
| 2063   | Layout 2 | `546bc6dad24d`  |
| 2059   | Layout 2 | `546bc6dad24d`  |
| 2052   | Layout 2 | `546bc6dad24d`  |
| 2044   | Layout 2 | `546bc6dad24d`  |
| 2039   | Layout 2 | `546bc6dad24d`  |
| 2032   | Layout 2 | `546bc6dad24d`  |
| 2025   | Layout 2 | `546bc6dad24d`  |
| 2011   | Layout 2 | `546bc6dad24d`  |
| 2005   | Layout 2 | `546bc6dad24d`  |
| 2000   | Layout 2 | `546bc6dad24d`  |
| 1996   | Layout 2 | `546bc6dad24d`  |
| 1991   | Layout 2 | `546bc6dad24d`  |
| 1985   | Layout 2 | `546bc6dad24d`  |
| 1980   | Layout 2 | `546bc6dad24d`  |
| 1969   | Layout 2 | `546bc6dad24d`  |
| 1964   | Layout 2 | `546bc6dad24d`  |
| 1958   | Layout 2 | `546bc6dad24d`  |
| 1950   | Layout 2 | `546bc6dad24d`  |
| 1945   | Layout 2 | `546bc6dad24d`  |
| 1937   | Layout 2 | `546bc6dad24d`  |
| 1933   | Layout 2 | `546bc6dad24d`  |
| 1927   | Layout 2 | `546bc6dad24d`  |
| 1921   | Layout 2 | `546bc6dad24d`  |
| 1914   | Layout 2 | `546bc6dad24d`  |
| 1908   | Layout 2 | `546bc6dad24d`  |
| 1897   | Layout 2 | `546bc6dad24d`  |
| 1892   | Layout 2 | `546bc6dad24d`  |
| 1886   | Layout 2 | `546bc6dad24d`  |
| 1881   | Layout 2 | `546bc6dad24d`  |
| 1871   | Layout 2 | `546bc6dad24d`  |
| 1866   | Layout 2 | `546bc6dad24d`  |
| 1862   | Layout 2 | `546bc6dad24d`  |
| 1854   | Layout 2 | `546bc6dad24d`  |
| 1846   | Layout 2 | `546bc6dad24d`  |
| 1838   | Layout 2 | `546bc6dad24d`  |
| 1832   | Layout 2 | `546bc6dad24d`  |
| 1826   | Layout 2 | `546bc6dad24d`  |
| 1822   | Layout 2 | `546bc6dad24d`  |
| 1818   | Layout 2 | `546bc6dad24d`  |
| 1804   | Layout 2 | `546bc6dad24d`  |
| 1794   | Layout 2 | `546bc6dad24d`  |
| 1790   | Layout 2 | `546bc6dad24d`  |
| 1784   | Layout 2 | `546bc6dad24d`  |
| 1774   | Layout 2 | `546bc6dad24d`  |
| 1771   | Layout 2 | `546bc6dad24d`  |
| 1762   | Layout 2 | `546bc6dad24d`  |
| 1759   | Layout 1 | `546bc6dad24d`  |
| 1754   | No file  | `546bc6dad24d`  |
| 1749   | No file  | `546bc6dad24d`  |
| 1743   | No file  | `546bc6dad24d`  |
| 1737   | No file  | `546bc6dad24d`  |
| 1731   | No file  | `546bc6dad24d`  |
| 1725   | No file  | `546bc6dad24d`  |
| 1717   | No file  | `546bc6dad24d`  |
| 1710   | No file  | `546bc6dad24d`  |
| 1704   | No file  | `546bc6dad24d`  |
| 1698   | No file  | `546bc6dad24d`  |
| 1690   | No file  | `546bc6dad24d`  |
| 1685   | No file  | `546bc6dad24d`  |
| 1680   | No file  | `546bc6dad24d`  |
| 1674   | No file  | `546bc6dad24d`  |
| 1668   | No file  | `546bc6dad24d`  |
| 1659   | No file  | `546bc6dad24d`  |
| 1649   | No file  | `546bc6dad24d`  |
| 1642   | No file  | `546bc6dad24d`  |
| 1636   | No file  | `546bc6dad24d`  |
| 1628   | No file  | `546bc6dad24d`  |
| 1622   | No file  | `546bc6dad24d`  |
| 1614   | No file  | `546bc6dad24d`  |
| 1608   | No file  | `546bc6dad24d`  |
| 1602   | No file  | `546bc6dad24d`  |
| 1598   | No file  | `546bc6dad24d`  |
| 1594   | No file  | `546bc6dad24d`  |
| 1590   | No file  | `546bc6dad24d`  |
| 1587   | No file  | `546bc6dad24d`  |
| 1584   | No file  | `546bc6dad24d`  |
| 1579   | No file  | `546bc6dad24d`  |
| 1572   | No file  | `546bc6dad24d`  |
| 1565   | No file  | `546bc6dad24d`  |
| 1559   | No file  | `546bc6dad24d`  |
| 1554   | No file  | `546bc6dad24d`  |
| 1547   | No file  | `546bc6dad24d`  |
| 1537   | No file  | `546bc6dad24d`  |
| 1529   | No file  | `546bc6dad24d`  |
| 1524   | No file  | `546bc6dad24d`  |
| 1519   | No file  | `546bc6dad24d`  |
| 1509   | No file  | `546bc6dad24d`  |
| 1506   | No file  | `546bc6dad24d`  |
| 1504   | No file  | `546bc6dad24d`  |
| 1500   | No file  | `546bc6dad24d`  |
| 1493   | No file  | `546bc6dad24d`  |
| 1489   | No file  | `546bc6dad24d`  |
| 1485   | No file  | `546bc6dad24d`  |
| 1481   | No file  | `546bc6dad24d`  |
| 1474   | No file  | `546bc6dad24d`  |
| 1466   | No file  | `546bc6dad24d`  |
| 1462   | No file  | `546bc6dad24d`  |
| 1459   | No file  | `546bc6dad24d`  |
| 1453   | No file  | `546bc6dad24d`  |
| 1450   | No file  | `546bc6dad24d`  |
| 1445   | No file  | `546bc6dad24d`  |
| 1439   | No file  | `546bc6dad24d`  |
| 1433   | No file  | `546bc6dad24d`  |
| 1430   | No file  | `546bc6dad24d`  |
| 1426   | No file  | `546bc6dad24d`  |
| 1421   | No file  | `546bc6dad24d`  |
| 1417   | No file  | `546bc6dad24d`  |
| 1416   | No file  | `546bc6dad24d`  |
| 1409   | No file  | `546bc6dad24d`  |
| 1405   | No file  | `546bc6dad24d`  |
| 1401   | No file  | `546bc6dad24d`  |
| 1396   | No file  | `546bc6dad24d`  |
| 1391   | No file  | `546bc6dad24d`  |
| 1390   | No file  | `546bc6dad24d`  |
| 1386   | No file  | `546bc6dad24d`  |
| 1381   | No file  | `546bc6dad24d`  |
| 1379   | No file  | `546bc6dad24d`  |
| 1372   | No file  | `546bc6dad24d`  |
| 1366   | No file  | `546bc6dad24d`  |
| 1364   | No file  | `546bc6dad24d`  |
| 1363   | No file  | `546bc6dad24d`  |
| 1360   | No file  | `546bc6dad24d`  |
| 1358   | No file  | `546bc6dad24d`  |
| 1355   | No file  | `546bc6dad24d`  |
| 1351   | No file  | `546bc6dad24d`  |
| 1348   | No file  | `546bc6dad24d`  |
| 1346   | No file  | `546bc6dad24d`  |
| 1341   | No file  | `546bc6dad24d`  |
| 1340   | No file  | `546bc6dad24d`  |
| 1338   | No file  | `546bc6dad24d`  |
| 1335   | No file  | `546bc6dad24d`  |
| 1333   | No file  | `546bc6dad24d`  |
| 1329   | No file  | `546bc6dad24d`  |
| 1327   | No file  | `546bc6dad24d`  |
| 1324   | No file  | `546bc6dad24d`  |
| 1321   | No file  | `546bc6dad24d`  |
| 1319   | No file  | `546bc6dad24d`  |
| 1318   | No file  | `546bc6dad24d`  |
| 1316   | No file  | `546bc6dad24d`  |
| 1313   | No file  | `546bc6dad24d`  |
| 1311   | No file  | `546bc6dad24d`  |
| 1309   | No file  | `546bc6dad24d`  |
| 1304   | No file  | `546bc6dad24d`  |
| 1292   | No file  | `546bc6dad24d`  |
| 1286   | No file  | `546bc6dad24d`  |
| 1280   | No file  | `546bc6dad24d`  |
| 1276   | No file  | `546bc6dad24d`  |
| 1267   | No file  | `546bc6dad24d`  |
| 1261   | No file  | `546bc6dad24d`  |
| 1256   | No file  | `546bc6dad24d`  |
| 1250   | No file  | `546bc6dad24d`  |
| 1246   | No file  | `546bc6dad24d`  |
| 1239   | No file  | `546bc6dad24d`  |
| 1230   | No file  | `546bc6dad24d`  |
| 1226   | No file  | `546bc6dad24d`  |
| 1220   | No file  | `546bc6dad24d`  |
| 1217   | No file  | `546bc6dad24d`  |
| 1211   | No file  | `546bc6dad24d`  |
| 1210   | No file  | `546bc6dad24d`  |
| 1208   | No file  | `546bc6dad24d`  |
| 1203   | No file  | `546bc6dad24d`  |
| 1197   | No file  | `546bc6dad24d`  |
| 1194   | No file  | `546bc6dad24d`  |
| 1192   | No file  | `546bc6dad24d`  |
| 1187   | No file  | `546bc6dad24d`  |
| 1183   | No file  | `546bc6dad24d`  |
| 1177   | No file  | `546bc6dad24d`  |
| 1173   | No file  | `546bc6dad24d`  |
| 1167   | No file  | `546bc6dad24d`  |
| 1164   | No file  | `546bc6dad24d`  |
| 1156   | No file  | `546bc6dad24d`  |
| 1149   | No file  | `546bc6dad24d`  |
| 1144   | No file  | `546bc6dad24d`  |
| 1137   | No file  | `546bc6dad24d`  |
| 1132   | No file  | `546bc6dad24d`  |
| 1127   | No file  | `546bc6dad24d`  |
| 1122   | No file  | `546bc6dad24d`  |
| 1118   | No file  | `546bc6dad24d`  |
| 1114   | No file  | `546bc6dad24d`  |
| 1109   | No file  | `546bc6dad24d`  |
| 1102   | No file  | `546bc6dad24d`  |
| 1096   | No file  | `546bc6dad24d`  |
| 1088   | No file  | `546bc6dad24d`  |
| 1081   | No file  | `546bc6dad24d`  |
| 1076   | No file  | `546bc6dad24d`  |
| 1069   | No file  | `546bc6dad24d`  |
| 1064   | No file  | `546bc6dad24d`  |
| 1058   | No file  | `546bc6dad24d`  |
| 1051   | No file  | `546bc6dad24d`  |
| 1044   | No file  | `546bc6dad24d`  |
| 1036   | No file  | `546bc6dad24d`  |
| 1026   | No file  | `546bc6dad24d`  |
| 1016   | No file  | `546bc6dad24d`  |
| 1009   | No file  | `546bc6dad24d`  |
| 1005   | No file  | `546bc6dad24d`  |
| 1000   | No file  | `546bc6dad24d`  |
| 998    | No file  | `546bc6dad24d`  |
| 990    | No file  | `546bc6dad24d`  |
| 979    | No file  | `546bc6dad24d`  |
| 972    | No file  | `546bc6dad24d`  |
| 963    | No file  | `546bc6dad24d`  |
| 955    | No file  | `546bc6dad24d`  |
| 946    | No file  | `546bc6dad24d`  |
| 938    | No file  | `546bc6dad24d`  |
| 927    | No file  | `546bc6dad24d`  |
| 911    | No file  | `546bc6dad24d`  |
| 904    | No file  | `546bc6dad24d`  |
| 899    | No file  | `546bc6dad24d`  |
| 894    | No file  | `546bc6dad24d`  |
| 885    | No file  | `546bc6dad24d`  |
| 879    | No file  | `546bc6dad24d`  |
| 872    | No file  | `546bc6dad24d`  |
| 864    | No file  | `546bc6dad24d`  |
| 855    | No file  | `546bc6dad24d`  |
| 853    | No file  | `546bc6dad24d`  |
| 845    | No file  | `546bc6dad24d`  |
| 837    | No file  | `546bc6dad24d`  |
| 829    | No file  | `546bc6dad24d`  |
| 822    | No file  | `546bc6dad24d`  |
| 814    | No file  | `546bc6dad24d`  |
| 805    | No file  | `546bc6dad24d`  |
| 794    | No file  | `546bc6dad24d`  |
| 787    | No file  | `546bc6dad24d`  |
| 780    | No file  | `546bc6dad24d`  |
| 771    | No file  | `546bc6dad24d`  |
| 760    | No file  | `546bc6dad24d`  |
| 748    | No file  | `546bc6dad24d`  |
| 741    | No file  | `546bc6dad24d`  |
| 736    | No file  | `546bc6dad24d`  |
| 731    | No file  | `546bc6dad24d`  |
| 723    | No file  | `546bc6dad24d`  |
| 711    | No file  | `546bc6dad24d`  |
| 707    | No file  | `546bc6dad24d`  |
| 697    | No file  | `546bc6dad24d`  |
| 689    | No file  | `546bc6dad24d`  |
| 683    | No file  | `546bc6dad24d`  |
| 678    | No file  | `546bc6dad24d`  |
| 670    | No file  | `546bc6dad24d`  |
| 661    | No file  | `546bc6dad24d`  |
| 656    | No file  | `546bc6dad24d`  |
| 652    | No file  | `546bc6dad24d`  |
| 643    | No file  | `546bc6dad24d`  |
| 637    | No file  | `546bc6dad24d`  |
| 630    | No file  | `546bc6dad24d`  |
| 627    | No file  | `546bc6dad24d`  |
| 621    | No file  | `546bc6dad24d`  |
| 617    | No file  | `546bc6dad24d`  |
| 615    | No file  | `546bc6dad24d`  |
| 606    | No file  | `546bc6dad24d`  |
| 599    | No file  | `546bc6dad24d`  |
| 592    | No file  | `546bc6dad24d`  |
| 586    | No file  | `546bc6dad24d`  |
| 577    | No file  | `546bc6dad24d`  |
| 569    | No file  | `546bc6dad24d`  |
| 561    | No file  | `546bc6dad24d`  |
| 554    | No file  | `546bc6dad24d`  |
| 542    | No file  | `546bc6dad24d`  |
| 532    | No file  | `546bc6dad24d`  |
| 531    | No file  | `546bc6dad24d`  |
| 526    | No file  | `546bc6dad24d`  |
| 521    | No file  | `546bc6dad24d`  |
| 517    | No file  | `546bc6dad24d`  |
| 510    | No file  | `546bc6dad24d`  |
| 508    | No file  | `546bc6dad24d`  |
| 504    | No file  | `546bc6dad24d`  |
| 497    | No file  | `546bc6dad24d`  |
| 491    | No file  | `546bc6dad24d`  |
| 485    | No file  | `546bc6dad24d`  |
| 478    | No file  | `546bc6dad24d`  |
| 472    | No file  | `546bc6dad24d`  |
| 466    | No file  | `546bc6dad24d`  |
| 457    | No file  | `546bc6dad24d`  |
| 452    | No file  | `546bc6dad24d`  |
| 449    | No file  | `546bc6dad24d`  |
| 435    | No file  | `546bc6dad24d`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                                                 |
| --------------------- | -------- | ---------------------------------------------------------------------------------------------------- |
| `yachthandrank.bss`   | Optional | Korean hand rank names, where LOC has none                                                           |
| `languagedata_en.loc` | Optional | Lines (LOC type 112, `str_id1=bubble_text_key`, `str_id4` = line slot `0` to `5`), NPC names (LOC type 6), hand rank names (LOC type 105) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32.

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
| `+0x25` | u8     | is_player        | `1` where `character_key` is `0`, else `0`                                  |

The two groups share the key range: on client 3474 the player rows hold
keys 1 to 5 and the NPC rows 6 to 61.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                        |
| ------- | ------------------ | ------------ | ------------------------------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings (185 on client 3474)                       |
| `+0x04` | pstr[string_count] | strings      | UTF-16 lines, each once: rows with the same line share its index |

## Layout 2

`character_key` is a u16.

### Row (36 bytes)

| Offset  | Type   | Field            | Notes                                                                       |
| ------- | ------ | ---------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32    | bubble_text_key | |
| `+0x04` | u16    | character_key | |
| `+0x06` | u32    | hand_rank_key | |
| `+0x0A` | u32[6] | text_kr_indexes | |
| `+0x22` | u8     | condition | |
| `+0x23` | u8     | is_player        |                                                                             |

## Layout 1

Client 1759 has three lines per row.

### Row (24 bytes)

| Offset  | Type   | Field            | Notes                                                                       |
| ------- | ------ | ---------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32    | bubble_text_key | |
| `+0x04` | u16    | character_key | |
| `+0x06` | u32    | hand_rank_key | |
| `+0x0A` | u32[3] | text_kr_indexes  |                                                                             |
| `+0x16` | u8     | condition        |                                                                             |
| `+0x17` | u8     | is_player        |                                                                             |

## Conditions

The names come from the developer note on the `Condition` column in the
`#참조` sheet of the version 1784 server workbook `datasheet_minigame.xlsm`;
the speaker is the row's NPC, or the player in a player row.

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

The `YachtBubbleText` sheet of the version 1784 server workbook
`datasheet_minigame.xlsm` has the columns `Index` (`bubble_text_key`),
`CharacterKey` (`character_key`), `Condition` (`condition`), `HandRankKey`
(`hand_rank_key`) and `~Desc_1` to `~Desc_6` (`text_kr_indexes`, in slot
order). Its 33 rows match the 33 rows of client 1784 and rows 1 to 33 of
client 3474 in every column and line. The sheet has no column for
`is_player` and no grouping: the file puts the rows without an NPC first,
which the `#참조` sheet marks as the player (`<null> = PC`). `is_player` is my
name: the client sets it from `character_key`, checked in the game code of
client 1784, and it follows that rule on every row of every client.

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
