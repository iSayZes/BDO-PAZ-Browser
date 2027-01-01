# `yachtnpcdiceinfo.bss` Format

## Purpose

The NPC opponents of Yar!, a dice minigame (`panel_window_minigame_yachtdice` in the client Lua) that a client 3474 quest text describes as "inspired by Poker and Yacht". Each row is one game setup for one NPC: the dice preset the NPC plays, the hand ranks (scoring combinations) the game offers, the NPC's knowledge entry, the deck limit and how many rolls a turn allows. An NPC can have more than one row. The plain PABR file holds the rows, then an empty string table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records | Row bytes               |
| ------ | -------------- | ---------------------- | ----- | ------- | ----------------------- |
| 2      | 3561 and later | `yachtnpcdiceinfo.bss` | 582   | 11 Row  | 46 to 62, 51 on average |
| 1      | 1790 to 3537   | `yachtnpcdiceinfo.bss` | 560   | 11 Row  | 44 to 60, 49 on average |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 2      | `yachtnpcdiceinfo.bss` | 582 B (100.0%) | 0 B (0.0%) |
| 1      | `yachtnpcdiceinfo.bss` | 560 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `8072d7c49402`  |
| 3561   | Layout 2 | `8072d7c49402`  |
| 3537   | Layout 1 | `8072d7c49402`  |
| 3483   | Layout 1 | `8072d7c49402`  |
| 3482   | Layout 1 | `8072d7c49402`  |
| 3474   | Layout 1 | `8072d7c49402`  |
| 3473   | Layout 1 | `8072d7c49402`  |
| 3464   | Layout 1 | `8072d7c49402`  |
| 3458   | Layout 1 | `8072d7c49402`  |
| 3454   | Layout 1 | `8072d7c49402`  |
| 3444   | Layout 1 | `8072d7c49402`  |
| 3435   | Layout 1 | `8072d7c49402`  |
| 3426   | Layout 1 | `8072d7c49402`  |
| 3418   | Layout 1 | `8072d7c49402`  |
| 3412   | Layout 1 | `8072d7c49402`  |
| 3402   | Layout 1 | `8072d7c49402`  |
| 3396   | Layout 1 | `8072d7c49402`  |
| 3387   | Layout 1 | `8072d7c49402`  |
| 3381   | Layout 1 | `8072d7c49402`  |
| 3373   | Layout 1 | `8072d7c49402`  |
| 3364   | Layout 1 | `8072d7c49402`  |
| 3356   | Layout 1 | `8072d7c49402`  |
| 3349   | Layout 1 | `8072d7c49402`  |
| 3342   | Layout 1 | `8072d7c49402`  |
| 3335   | Layout 1 | `8072d7c49402`  |
| 3326   | Layout 1 | `8072d7c49402`  |
| 3321   | Layout 1 | `8072d7c49402`  |
| 3314   | Layout 1 | `8072d7c49402`  |
| 3303   | Layout 1 | `8072d7c49402`  |
| 3302   | Layout 1 | `8072d7c49402`  |
| 3293   | Layout 1 | `8072d7c49402`  |
| 3283   | Layout 1 | `8072d7c49402`  |
| 3275   | Layout 1 | `8072d7c49402`  |
| 3267   | Layout 1 | `8072d7c49402`  |
| 3258   | Layout 1 | `8072d7c49402`  |
| 3251   | Layout 1 | `8072d7c49402`  |
| 3242   | Layout 1 | `8072d7c49402`  |
| 3235   | Layout 1 | `8072d7c49402`  |
| 3229   | Layout 1 | `8072d7c49402`  |
| 3212   | Layout 1 | `8072d7c49402`  |
| 3203   | Layout 1 | `8072d7c49402`  |
| 3193   | Layout 1 | `8072d7c49402`  |
| 3186   | Layout 1 | `8072d7c49402`  |
| 3177   | Layout 1 | `8072d7c49402`  |
| 3169   | Layout 1 | `8072d7c49402`  |
| 3158   | Layout 1 | `8072d7c49402`  |
| 3151   | Layout 1 | `8072d7c49402`  |
| 3144   | Layout 1 | `8072d7c49402`  |
| 3133   | Layout 1 | `8072d7c49402`  |
| 3125   | Layout 1 | `8072d7c49402`  |
| 3118   | Layout 1 | `8072d7c49402`  |
| 3111   | Layout 1 | `8072d7c49402`  |
| 3103   | Layout 1 | `8072d7c49402`  |
| 3095   | Layout 1 | `8072d7c49402`  |
| 3086   | Layout 1 | `8072d7c49402`  |
| 3072   | Layout 1 | `8072d7c49402`  |
| 3062   | Layout 1 | `8072d7c49402`  |
| 3052   | Layout 1 | `8072d7c49402`  |
| 3045   | Layout 1 | `8072d7c49402`  |
| 3037   | Layout 1 | `8072d7c49402`  |
| 3030   | Layout 1 | `8072d7c49402`  |
| 3021   | Layout 1 | `8072d7c49402`  |
| 3012   | Layout 1 | `8072d7c49402`  |
| 3002   | Layout 1 | `8072d7c49402`  |
| 2995   | Layout 1 | `8072d7c49402`  |
| 2987   | Layout 1 | `8072d7c49402`  |
| 2978   | Layout 1 | `8072d7c49402`  |
| 2970   | Layout 1 | `8072d7c49402`  |
| 2959   | Layout 1 | `8072d7c49402`  |
| 2951   | Layout 1 | `8072d7c49402`  |
| 2942   | Layout 1 | `8072d7c49402`  |
| 2935   | Layout 1 | `8072d7c49402`  |
| 2932   | Layout 1 | `8072d7c49402`  |
| 2923   | Layout 1 | `8072d7c49402`  |
| 2919   | Layout 1 | `8072d7c49402`  |
| 2907   | Layout 1 | `8072d7c49402`  |
| 2900   | Layout 1 | `8072d7c49402`  |
| 2891   | Layout 1 | `8072d7c49402`  |
| 2882   | Layout 1 | `8072d7c49402`  |
| 2872   | Layout 1 | `8072d7c49402`  |
| 2863   | Layout 1 | `8072d7c49402`  |
| 2855   | Layout 1 | `8072d7c49402`  |
| 2849   | Layout 1 | `8072d7c49402`  |
| 2844   | Layout 1 | `8072d7c49402`  |
| 2834   | Layout 1 | `8072d7c49402`  |
| 2825   | Layout 1 | `8072d7c49402`  |
| 2819   | Layout 1 | `8072d7c49402`  |
| 2811   | Layout 1 | `8072d7c49402`  |
| 2803   | Layout 1 | `8072d7c49402`  |
| 2794   | Layout 1 | `8072d7c49402`  |
| 2783   | Layout 1 | `8072d7c49402`  |
| 2774   | Layout 1 | `8072d7c49402`  |
| 2765   | Layout 1 | `8072d7c49402`  |
| 2756   | Layout 1 | `8072d7c49402`  |
| 2750   | Layout 1 | `8072d7c49402`  |
| 2743   | Layout 1 | `8072d7c49402`  |
| 2736   | Layout 1 | `8072d7c49402`  |
| 2726   | Layout 1 | `8072d7c49402`  |
| 2717   | Layout 1 | `8072d7c49402`  |
| 2709   | Layout 1 | `8072d7c49402`  |
| 2703   | Layout 1 | `8072d7c49402`  |
| 2695   | Layout 1 | `8072d7c49402`  |
| 2684   | Layout 1 | `8072d7c49402`  |
| 2672   | Layout 1 | `8072d7c49402`  |
| 2665   | Layout 1 | `8072d7c49402`  |
| 2657   | Layout 1 | `8072d7c49402`  |
| 2649   | Layout 1 | `8072d7c49402`  |
| 2644   | Layout 1 | `8072d7c49402`  |
| 2637   | Layout 1 | `8072d7c49402`  |
| 2629   | Layout 1 | `8072d7c49402`  |
| 2619   | Layout 1 | `8072d7c49402`  |
| 2612   | Layout 1 | `8072d7c49402`  |
| 2606   | Layout 1 | `8072d7c49402`  |
| 2602   | Layout 1 | `8072d7c49402`  |
| 2601   | Layout 1 | `8072d7c49402`  |
| 2592   | Layout 1 | `8072d7c49402`  |
| 2583   | Layout 1 | `8072d7c49402`  |
| 2575   | Layout 1 | `8072d7c49402`  |
| 2567   | Layout 1 | `8072d7c49402`  |
| 2560   | Layout 1 | `8072d7c49402`  |
| 2553   | Layout 1 | `8072d7c49402`  |
| 2545   | Layout 1 | `8072d7c49402`  |
| 2538   | Layout 1 | `8072d7c49402`  |
| 2529   | Layout 1 | `8072d7c49402`  |
| 2519   | Layout 1 | `8072d7c49402`  |
| 2513   | Layout 1 | `8072d7c49402`  |
| 2510   | Layout 1 | `8072d7c49402`  |
| 2507   | Layout 1 | `8072d7c49402`  |
| 2503   | Layout 1 | `8072d7c49402`  |
| 2498   | Layout 1 | `8072d7c49402`  |
| 2492   | Layout 1 | `8072d7c49402`  |
| 2487   | Layout 1 | `8072d7c49402`  |
| 2480   | Layout 1 | `8072d7c49402`  |
| 2474   | Layout 1 | `8072d7c49402`  |
| 2468   | Layout 1 | `8072d7c49402`  |
| 2460   | Layout 1 | `8072d7c49402`  |
| 2453   | Layout 1 | `8072d7c49402`  |
| 2444   | Layout 1 | `8072d7c49402`  |
| 2438   | Layout 1 | `8072d7c49402`  |
| 2434   | Layout 1 | `8072d7c49402`  |
| 2429   | Layout 1 | `8072d7c49402`  |
| 2421   | Layout 1 | `8072d7c49402`  |
| 2414   | Layout 1 | `8072d7c49402`  |
| 2407   | Layout 1 | `8072d7c49402`  |
| 2401   | Layout 1 | `8072d7c49402`  |
| 2397   | Layout 1 | `8072d7c49402`  |
| 2393   | Layout 1 | `8072d7c49402`  |
| 2384   | Layout 1 | `8072d7c49402`  |
| 2378   | Layout 1 | `8072d7c49402`  |
| 2372   | Layout 1 | `8072d7c49402`  |
| 2358   | Layout 1 | `8072d7c49402`  |
| 2352   | Layout 1 | `8072d7c49402`  |
| 2347   | Layout 1 | `8072d7c49402`  |
| 2343   | Layout 1 | `8072d7c49402`  |
| 2335   | Layout 1 | `8072d7c49402`  |
| 2327   | Layout 1 | `8072d7c49402`  |
| 2324   | Layout 1 | `8072d7c49402`  |
| 2319   | Layout 1 | `8072d7c49402`  |
| 2313   | Layout 1 | `8072d7c49402`  |
| 2308   | Layout 1 | `8072d7c49402`  |
| 2302   | Layout 1 | `8072d7c49402`  |
| 2295   | Layout 1 | `8072d7c49402`  |
| 2290   | Layout 1 | `8072d7c49402`  |
| 2284   | Layout 1 | `8072d7c49402`  |
| 2276   | Layout 1 | `8072d7c49402`  |
| 2269   | Layout 1 | `8072d7c49402`  |
| 2259   | Layout 1 | `8072d7c49402`  |
| 2250   | Layout 1 | `8072d7c49402`  |
| 2243   | Layout 1 | `8072d7c49402`  |
| 2235   | Layout 1 | `8072d7c49402`  |
| 2229   | Layout 1 | `8072d7c49402`  |
| 2224   | Layout 1 | `8072d7c49402`  |
| 2218   | Layout 1 | `8072d7c49402`  |
| 2215   | Layout 1 | `8072d7c49402`  |
| 2207   | Layout 1 | `8072d7c49402`  |
| 2203   | Layout 1 | `8072d7c49402`  |
| 2196   | Layout 1 | `8072d7c49402`  |
| 2192   | Layout 1 | `8072d7c49402`  |
| 2189   | Layout 1 | `8072d7c49402`  |
| 2183   | Layout 1 | `8072d7c49402`  |
| 2179   | Layout 1 | `8072d7c49402`  |
| 2171   | Layout 1 | `8072d7c49402`  |
| 2163   | Layout 1 | `8072d7c49402`  |
| 2156   | Layout 1 | `8072d7c49402`  |
| 2151   | Layout 1 | `8072d7c49402`  |
| 2147   | Layout 1 | `8072d7c49402`  |
| 2142   | Layout 1 | `8072d7c49402`  |
| 2138   | Layout 1 | `8072d7c49402`  |
| 2134   | Layout 1 | `8072d7c49402`  |
| 2130   | Layout 1 | `8072d7c49402`  |
| 2122   | Layout 1 | `8072d7c49402`  |
| 2107   | Layout 1 | `8072d7c49402`  |
| 2098   | Layout 1 | `8072d7c49402`  |
| 2089   | Layout 1 | `8072d7c49402`  |
| 2081   | Layout 1 | `8072d7c49402`  |
| 2073   | Layout 1 | `8072d7c49402`  |
| 2067   | Layout 1 | `8072d7c49402`  |
| 2063   | Layout 1 | `8072d7c49402`  |
| 2059   | Layout 1 | `8072d7c49402`  |
| 2052   | Layout 1 | `8072d7c49402`  |
| 2044   | Layout 1 | `8072d7c49402`  |
| 2039   | Layout 1 | `8072d7c49402`  |
| 2032   | Layout 1 | `8072d7c49402`  |
| 2025   | Layout 1 | `8072d7c49402`  |
| 2011   | Layout 1 | `8072d7c49402`  |
| 2005   | Layout 1 | `8072d7c49402`  |
| 2000   | Layout 1 | `8072d7c49402`  |
| 1996   | Layout 1 | `8072d7c49402`  |
| 1991   | Layout 1 | `8072d7c49402`  |
| 1985   | Layout 1 | `8072d7c49402`  |
| 1980   | Layout 1 | `8072d7c49402`  |
| 1969   | Layout 1 | `8072d7c49402`  |
| 1964   | Layout 1 | `8072d7c49402`  |
| 1958   | Layout 1 | `8072d7c49402`  |
| 1950   | Layout 1 | `8072d7c49402`  |
| 1945   | Layout 1 | `8072d7c49402`  |
| 1937   | Layout 1 | `8072d7c49402`  |
| 1933   | Layout 1 | `8072d7c49402`  |
| 1927   | Layout 1 | `8072d7c49402`  |
| 1921   | Layout 1 | `8072d7c49402`  |
| 1914   | Layout 1 | `8072d7c49402`  |
| 1908   | Layout 1 | `8072d7c49402`  |
| 1897   | Layout 1 | `8072d7c49402`  |
| 1892   | Layout 1 | `8072d7c49402`  |
| 1886   | Layout 1 | `8072d7c49402`  |
| 1881   | Layout 1 | `8072d7c49402`  |
| 1871   | Layout 1 | `8072d7c49402`  |
| 1866   | Layout 1 | `8072d7c49402`  |
| 1862   | Layout 1 | `8072d7c49402`  |
| 1854   | Layout 1 | `8072d7c49402`  |
| 1846   | Layout 1 | `8072d7c49402`  |
| 1838   | Layout 1 | `8072d7c49402`  |
| 1832   | Layout 1 | `8072d7c49402`  |
| 1826   | Layout 1 | `8072d7c49402`  |
| 1822   | Layout 1 | `8072d7c49402`  |
| 1818   | Layout 1 | `8072d7c49402`  |
| 1804   | Layout 1 | `8072d7c49402`  |
| 1794   | Layout 1 | `8072d7c49402`  |
| 1790   | Layout 1 | `8072d7c49402`  |
| 1784   | No file  | `8072d7c49402`  |
| 1774   | No file  | `8072d7c49402`  |
| 1771   | No file  | `8072d7c49402`  |
| 1762   | No file  | `8072d7c49402`  |
| 1759   | No file  | `8072d7c49402`  |
| 1754   | No file  | `8072d7c49402`  |
| 1749   | No file  | `8072d7c49402`  |
| 1743   | No file  | `8072d7c49402`  |
| 1737   | No file  | `8072d7c49402`  |
| 1731   | No file  | `8072d7c49402`  |
| 1725   | No file  | `8072d7c49402`  |
| 1717   | No file  | `8072d7c49402`  |
| 1710   | No file  | `8072d7c49402`  |
| 1704   | No file  | `8072d7c49402`  |
| 1698   | No file  | `8072d7c49402`  |
| 1690   | No file  | `8072d7c49402`  |
| 1685   | No file  | `8072d7c49402`  |
| 1680   | No file  | `8072d7c49402`  |
| 1674   | No file  | `8072d7c49402`  |
| 1668   | No file  | `8072d7c49402`  |
| 1659   | No file  | `8072d7c49402`  |
| 1649   | No file  | `8072d7c49402`  |
| 1642   | No file  | `8072d7c49402`  |
| 1636   | No file  | `8072d7c49402`  |
| 1628   | No file  | `8072d7c49402`  |
| 1622   | No file  | `8072d7c49402`  |
| 1614   | No file  | `8072d7c49402`  |
| 1608   | No file  | `8072d7c49402`  |
| 1602   | No file  | `8072d7c49402`  |
| 1598   | No file  | `8072d7c49402`  |
| 1594   | No file  | `8072d7c49402`  |
| 1590   | No file  | `8072d7c49402`  |
| 1587   | No file  | `8072d7c49402`  |
| 1584   | No file  | `8072d7c49402`  |
| 1579   | No file  | `8072d7c49402`  |
| 1572   | No file  | `8072d7c49402`  |
| 1565   | No file  | `8072d7c49402`  |
| 1559   | No file  | `8072d7c49402`  |
| 1554   | No file  | `8072d7c49402`  |
| 1547   | No file  | `8072d7c49402`  |
| 1537   | No file  | `8072d7c49402`  |
| 1529   | No file  | `8072d7c49402`  |
| 1524   | No file  | `8072d7c49402`  |
| 1519   | No file  | `8072d7c49402`  |
| 1509   | No file  | `8072d7c49402`  |
| 1506   | No file  | `8072d7c49402`  |
| 1504   | No file  | `8072d7c49402`  |
| 1500   | No file  | `8072d7c49402`  |
| 1493   | No file  | `8072d7c49402`  |
| 1489   | No file  | `8072d7c49402`  |
| 1485   | No file  | `8072d7c49402`  |
| 1481   | No file  | `8072d7c49402`  |
| 1474   | No file  | `8072d7c49402`  |
| 1466   | No file  | `8072d7c49402`  |
| 1462   | No file  | `8072d7c49402`  |
| 1459   | No file  | `8072d7c49402`  |
| 1453   | No file  | `8072d7c49402`  |
| 1450   | No file  | `8072d7c49402`  |
| 1445   | No file  | `8072d7c49402`  |
| 1439   | No file  | `8072d7c49402`  |
| 1433   | No file  | `8072d7c49402`  |
| 1430   | No file  | `8072d7c49402`  |
| 1426   | No file  | `8072d7c49402`  |
| 1421   | No file  | `8072d7c49402`  |
| 1417   | No file  | `8072d7c49402`  |
| 1416   | No file  | `8072d7c49402`  |
| 1409   | No file  | `8072d7c49402`  |
| 1405   | No file  | `8072d7c49402`  |
| 1401   | No file  | `8072d7c49402`  |
| 1396   | No file  | `8072d7c49402`  |
| 1391   | No file  | `8072d7c49402`  |
| 1390   | No file  | `8072d7c49402`  |
| 1386   | No file  | `8072d7c49402`  |
| 1381   | No file  | `8072d7c49402`  |
| 1379   | No file  | `8072d7c49402`  |
| 1372   | No file  | `8072d7c49402`  |
| 1366   | No file  | `8072d7c49402`  |
| 1364   | No file  | `8072d7c49402`  |
| 1363   | No file  | `8072d7c49402`  |
| 1360   | No file  | `8072d7c49402`  |
| 1358   | No file  | `8072d7c49402`  |
| 1355   | No file  | `8072d7c49402`  |
| 1351   | No file  | `8072d7c49402`  |
| 1348   | No file  | `8072d7c49402`  |
| 1346   | No file  | `8072d7c49402`  |
| 1341   | No file  | `8072d7c49402`  |
| 1340   | No file  | `8072d7c49402`  |
| 1338   | No file  | `8072d7c49402`  |
| 1335   | No file  | `8072d7c49402`  |
| 1333   | No file  | `8072d7c49402`  |
| 1329   | No file  | `8072d7c49402`  |
| 1327   | No file  | `8072d7c49402`  |
| 1324   | No file  | `8072d7c49402`  |
| 1321   | No file  | `8072d7c49402`  |
| 1319   | No file  | `8072d7c49402`  |
| 1318   | No file  | `8072d7c49402`  |
| 1316   | No file  | `8072d7c49402`  |
| 1313   | No file  | `8072d7c49402`  |
| 1311   | No file  | `8072d7c49402`  |
| 1309   | No file  | `8072d7c49402`  |
| 1304   | No file  | `8072d7c49402`  |
| 1292   | No file  | `8072d7c49402`  |
| 1286   | No file  | `8072d7c49402`  |
| 1280   | No file  | `8072d7c49402`  |
| 1276   | No file  | `8072d7c49402`  |
| 1267   | No file  | `8072d7c49402`  |
| 1261   | No file  | `8072d7c49402`  |
| 1256   | No file  | `8072d7c49402`  |
| 1250   | No file  | `8072d7c49402`  |
| 1246   | No file  | `8072d7c49402`  |
| 1239   | No file  | `8072d7c49402`  |
| 1230   | No file  | `8072d7c49402`  |
| 1226   | No file  | `8072d7c49402`  |
| 1220   | No file  | `8072d7c49402`  |
| 1217   | No file  | `8072d7c49402`  |
| 1211   | No file  | `8072d7c49402`  |
| 1210   | No file  | `8072d7c49402`  |
| 1208   | No file  | `8072d7c49402`  |
| 1203   | No file  | `8072d7c49402`  |
| 1197   | No file  | `8072d7c49402`  |
| 1194   | No file  | `8072d7c49402`  |
| 1192   | No file  | `8072d7c49402`  |
| 1187   | No file  | `8072d7c49402`  |
| 1183   | No file  | `8072d7c49402`  |
| 1177   | No file  | `8072d7c49402`  |
| 1173   | No file  | `8072d7c49402`  |
| 1167   | No file  | `8072d7c49402`  |
| 1164   | No file  | `8072d7c49402`  |
| 1156   | No file  | `8072d7c49402`  |
| 1149   | No file  | `8072d7c49402`  |
| 1144   | No file  | `8072d7c49402`  |
| 1137   | No file  | `8072d7c49402`  |
| 1132   | No file  | `8072d7c49402`  |
| 1127   | No file  | `8072d7c49402`  |
| 1122   | No file  | `8072d7c49402`  |
| 1118   | No file  | `8072d7c49402`  |
| 1114   | No file  | `8072d7c49402`  |
| 1109   | No file  | `8072d7c49402`  |
| 1102   | No file  | `8072d7c49402`  |
| 1096   | No file  | `8072d7c49402`  |
| 1088   | No file  | `8072d7c49402`  |
| 1081   | No file  | `8072d7c49402`  |
| 1076   | No file  | `8072d7c49402`  |
| 1069   | No file  | `8072d7c49402`  |
| 1064   | No file  | `8072d7c49402`  |
| 1058   | No file  | `8072d7c49402`  |
| 1051   | No file  | `8072d7c49402`  |
| 1044   | No file  | `8072d7c49402`  |
| 1036   | No file  | `8072d7c49402`  |
| 1026   | No file  | `8072d7c49402`  |
| 1016   | No file  | `8072d7c49402`  |
| 1009   | No file  | `8072d7c49402`  |
| 1005   | No file  | `8072d7c49402`  |
| 1000   | No file  | `8072d7c49402`  |
| 998    | No file  | `8072d7c49402`  |
| 990    | No file  | `8072d7c49402`  |
| 979    | No file  | `8072d7c49402`  |
| 972    | No file  | `8072d7c49402`  |
| 963    | No file  | `8072d7c49402`  |
| 955    | No file  | `8072d7c49402`  |
| 946    | No file  | `8072d7c49402`  |
| 938    | No file  | `8072d7c49402`  |
| 927    | No file  | `8072d7c49402`  |
| 911    | No file  | `8072d7c49402`  |
| 904    | No file  | `8072d7c49402`  |
| 899    | No file  | `8072d7c49402`  |
| 894    | No file  | `8072d7c49402`  |
| 885    | No file  | `8072d7c49402`  |
| 879    | No file  | `8072d7c49402`  |
| 872    | No file  | `8072d7c49402`  |
| 864    | No file  | `8072d7c49402`  |
| 855    | No file  | `8072d7c49402`  |
| 853    | No file  | `8072d7c49402`  |
| 845    | No file  | `8072d7c49402`  |
| 837    | No file  | `8072d7c49402`  |
| 829    | No file  | `8072d7c49402`  |
| 822    | No file  | `8072d7c49402`  |
| 814    | No file  | `8072d7c49402`  |
| 805    | No file  | `8072d7c49402`  |
| 794    | No file  | `8072d7c49402`  |
| 787    | No file  | `8072d7c49402`  |
| 780    | No file  | `8072d7c49402`  |
| 771    | No file  | `8072d7c49402`  |
| 760    | No file  | `8072d7c49402`  |
| 748    | No file  | `8072d7c49402`  |
| 741    | No file  | `8072d7c49402`  |
| 736    | No file  | `8072d7c49402`  |
| 731    | No file  | `8072d7c49402`  |
| 723    | No file  | `8072d7c49402`  |
| 711    | No file  | `8072d7c49402`  |
| 707    | No file  | `8072d7c49402`  |
| 697    | No file  | `8072d7c49402`  |
| 689    | No file  | `8072d7c49402`  |
| 683    | No file  | `8072d7c49402`  |
| 678    | No file  | `8072d7c49402`  |
| 670    | No file  | `8072d7c49402`  |
| 661    | No file  | `8072d7c49402`  |
| 656    | No file  | `8072d7c49402`  |
| 652    | No file  | `8072d7c49402`  |
| 643    | No file  | `8072d7c49402`  |
| 637    | No file  | `8072d7c49402`  |
| 630    | No file  | `8072d7c49402`  |
| 627    | No file  | `8072d7c49402`  |
| 621    | No file  | `8072d7c49402`  |
| 617    | No file  | `8072d7c49402`  |
| 615    | No file  | `8072d7c49402`  |
| 606    | No file  | `8072d7c49402`  |
| 599    | No file  | `8072d7c49402`  |
| 592    | No file  | `8072d7c49402`  |
| 586    | No file  | `8072d7c49402`  |
| 577    | No file  | `8072d7c49402`  |
| 569    | No file  | `8072d7c49402`  |
| 561    | No file  | `8072d7c49402`  |
| 554    | No file  | `8072d7c49402`  |
| 542    | No file  | `8072d7c49402`  |
| 532    | No file  | `8072d7c49402`  |
| 531    | No file  | `8072d7c49402`  |
| 526    | No file  | `8072d7c49402`  |
| 521    | No file  | `8072d7c49402`  |
| 517    | No file  | `8072d7c49402`  |
| 510    | No file  | `8072d7c49402`  |
| 508    | No file  | `8072d7c49402`  |
| 504    | No file  | `8072d7c49402`  |
| 497    | No file  | `8072d7c49402`  |
| 491    | No file  | `8072d7c49402`  |
| 485    | No file  | `8072d7c49402`  |
| 478    | No file  | `8072d7c49402`  |
| 472    | No file  | `8072d7c49402`  |
| 466    | No file  | `8072d7c49402`  |
| 457    | No file  | `8072d7c49402`  |
| 452    | No file  | `8072d7c49402`  |
| 449    | No file  | `8072d7c49402`  |
| 435    | No file  | `8072d7c49402`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                                                 |
| ---------------------- | -------- | ------------------------------------------------------------------------------------ |
| `yachthandrank.bss`    | Optional | Korean hand rank names, where LOC has none ([`yachthandrank.bss`](yachthandrank_bss.md)) |
| `yachtdicepreset.dbss` | Optional | The five dice of each `dice_preset_key` ([`yachtdicepreset.dbss`](../dbss/yachtdicepreset_dbss.md)) |
| `languagedata_en.loc`  | Optional | NPC names (LOC type 6 at `str_id1=npc_key`), knowledge names (LOC type 34 at `str_id1=knowledge_key`), hand rank names (LOC type 105 at `str_id1=hand_rank_key`) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `npc_key`, a character key, to a u32.

### File Layout

| Offset              | Type         | Field              | Notes                                         |
| ------------------- | ------------ | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                  |
| `+0x04`             | u32          | count              | Number of rows                                |
| `+0x08`             | Row[count]   | rows               | Variable-size rows, back to back; see Row     |
| `rows+0x00`         | String Table | string_table       | See String Table                              |
| `string_table+0x00` | u32          | string_table_start | Offset of `string_count`, where the rows end  |
| `string_table+0x04` | u32          | zero               | Always `0`                                    |

The string table has the shape `exploration.bss` and `npcsimply.bss` use (`_common/pabr_strings.py`). Walking `count` rows ends exactly at `string_table_start`.

### Row (variable: 26 bytes + hand ranks)

| Offset            | Type                 | Field             | Notes                                                                   |
| ----------------- | -------------------- | ----------------- | ----------------------------------------------------------------------- |
| `+0x00`           | u32                  | npc_dice_info_key | Unique row key                                                          |
| `+0x04`           | u32                  | npc_key           | Character key of the NPC, LOC type 6 `str_id1`                          |
| `+0x08`           | u32                  | dice_preset_key   | A key of `yachtdicepreset.dbss` (keys 1 to 31 on client 3474)           |
| `+0x0C`           | u64                  | hand_rank_count   | Number of hand ranks                                                    |
| `+0x14`           | u32[hand_rank_count] | hand_rank_keys    | Keys of `yachthandrank.bss` (15 hand ranks on client 3474); ascending on every row (client 3474) |
| `hand_rank_keys+0x00` | u32              | knowledge_key     | The NPC's knowledge entry, LOC type 34 `str_id1`                        |
| `hand_rank_keys+0x04` | u8               | deck_limit        | `150` on every row (client 3474)                                        |
| `hand_rank_keys+0x05` | u8               | roll_count_max    | Rolls per turn; `3` or `4` (client 3474)                                |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on client 3474          |
| `+0x04` | pstr[string_count] | strings      | No row reads a string                          |

## Layout 1

`npc_key` is a u16 with no padding after it, so `dice_preset_key` and the hand
rank list are not 4-byte aligned.

### Row (variable: 24 bytes + hand ranks)

| Offset            | Type                 | Field             | Notes                                                                   |
| ----------------- | -------------------- | ----------------- | ----------------------------------------------------------------------- |
| `+0x00`           | u32                  | npc_dice_info_key | |
| `+0x04`           | u16                  | npc_key | |
| `+0x06`           | u32                  | dice_preset_key | |
| `+0x0A`           | u64                  | hand_rank_count | |
| `+0x12`           | u32[hand_rank_count] | hand_rank_keys | |
| `hand_rank_keys+0x00` | u32              | knowledge_key | |
| `hand_rank_keys+0x04` | u8               | deck_limit | |
| `hand_rank_keys+0x05` | u8               | roll_count_max | |

## Rows

On client 3474 the file holds 11 rows for 8 NPCs:

| Key | NPC (`npc_key`)       | Dice preset | Hand ranks | Knowledge (`knowledge_key`) | Rolls |
| --- | --------------------- | ----------- | ---------- | --------------------------- | ----- |
| 1   | Eileen (40063)        | 26          | 1 to 6     | Eileen (45)                 | 3     |
| 2   | Eileen (40063)        | 25          | 1 to 4, 7  | Eileen (45)                 | 3     |
| 3   | Islin Bartali (40001) | 26          | 2, 3, 5, 6, 7 | Islin Bartali (1)        | 3     |
| 4   | Islin Bartali (40001) | 26          | 1, 3, 4, 5, 8 | Islin Bartali (1)        | 3     |
| 5   | Crio (40012)          | 1           | 2 to 5, 7  | Crio (12)                   | 3     |
| 6   | Crio (40012)          | 26          | 1 to 7     | Crio (12)                   | 4     |
| 7   | Igor Bartali (40017)  | 31          | 1 to 6     | Igor Bartali (18)           | 3     |
| 8   | Narangerel (50857)    | 31          | 1 to 4, 6, 7 | Narangerel (1678)         | 3     |
| 9   | Kakuo (59739)         | 31          | 1 to 6     | Kakuo (11155)               | 4     |
| 10  | Shakatu (45120)       | 26          | 1 to 9     | Shakatu (894)               | 4     |
| 11  | Nolbu (47240)         | 26          | 1 to 9     | Nolbu (2003)                | 4     |

On every row the knowledge entry's English name (LOC type 34) is the NPC's English name (LOC type 6).

## Field Names

The `NPC_DiceList` sheet of the version 1784 server workbook `datasheet_minigame.xlsm` has the columns `NpcDiceInfoKey` (`npc_dice_info_key`), `NPCKey` (`npc_key`), `PresetList` (`dice_preset_key`), `HandRankKeyList` (`hand_rank_keys`, one comma-separated list), `DeckLimit` (`deck_limit`), `MentalCardKey` (`knowledge_key`) and `RollCountMax` (`roll_count_max`). Its 7 compiled rows (keys 1 to 7) match rows 1 to 7 of the client 3474 file in every column; the file writes `MentalCardKey` before `DeckLimit`. `PresetList` holds one value per row, the `PresetIndex` of the same workbook's `DicePreset` sheet, and the file stores it as one u32. `HandRankKeyList` names the `HandRankKey` of the `HandRanking` sheet (Ones, Twos, ..., Two of a kind, Full House). The sheet has 10 more rows, commented out with `<주석>`, for NPCs that are not in either client's file.

## Notes

- The client Lua reads the hand ranks through `ToClient_getYachtHandRankKeyList` and the roll limit through `ToClient_getMiniGameYachtCurrentGameRollCountMax` (`panel_window_minigame_yachtdice_1.luac`).
- Every `dice_preset_key` on client 3474 is a key of `yachtdicepresetoffset.dbss`; `test_handler.py` checks it.
- The quote in Purpose is LOC type 37 text from a Narangerel quest: "Yar! is a minigame inspired by Poker and Yacht, and you can challenge various NPCs in the world of Black Desert."
- Client 1790 is the first test client with the file. Clients 1614 to 1784 ship the table as [`yachtnpcdiceinfo.dbss`](../dbss/yachtnpcdiceinfo_dbss.md) with an index file. The 7 rows of client 1784 hold the same values as rows 1 to 7 of the client 3474 file.
