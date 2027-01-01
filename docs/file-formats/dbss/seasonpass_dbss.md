# `seasonpass.dbss` Format

## Purpose

The rows of the Black Spirit Pass (season pass) window: per row its number,
the free and the premium (Black Spirit Pass) quest, a season type, and a
replacement title and text that the window shows while a condition quest
is not done. Since client 2519 the rows are followed by the quest chain
range of each pass season. Clients up to 2059 also have
`seasonpassoffset.dbss`, which lists where every row sits. `panel_window_blackspiritpass_1.luac` reads a
row by its number through `ToClient_GetSeasonPassQuestAt(listIdx,
__eSeasonPassQuest_Normal)` and `__eSeasonPassQuest_SeasonPass`, and the
replacement texts through `ToClient_CanShowChangedSeasonPass(listIdx)`,
`ToClient_GetSeasonPassChangedTitle(listIdx)` and
`ToClient_GetSeasonPassChangedDesc(listIdx)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records                 | Row bytes                |
| ------ | -------------- | ----------------------- | ----- | ----------------------- | ------------------------ |
| 3      | 2319 and later | `seasonpass.dbss`       | 7,737 | 205 Row, 5 Season Range | 37 to 149, 38 on average |
| 2      | 1628 to 2313   | `seasonpass.dbss`       | 2,262 | 58 Row                  | 37 to 149, 39 on average |
| 2      | 1628 to 2059   | `seasonpassoffset.dbss` | 604   | 50 Offset Row           | 12                       |
| 1      | 1329 to 1622   | `seasonpass.dbss`       | 693   | 53 Row                  | 13                       |
| 1      | 1329 to 1622   | `seasonpassoffset.dbss` | 640   | 53 Offset Row           | 12                       |

| Layout | File                    | Known           | Unknown       |
| ------ | ----------------------- | --------------- | ------------- |
| 3      | `seasonpass.dbss`       | 6,905 B (89.2%) | 832 B (10.8%) |
| 2      | `seasonpass.dbss`       | 2,030 B (89.7%) | 232 B (10.3%) |
| 2      | `seasonpassoffset.dbss` | 604 B (100.0%)  | 0 B (0.0%)    |
| 1      | `seasonpass.dbss`       | 693 B (100.0%)  | 0 B (0.0%)    |
| 1      | `seasonpassoffset.dbss` | 640 B (100.0%)  | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `219f722699f0`  |
| 3561   | Layout 3 | `219f722699f0`  |
| 3537   | Layout 3 | `219f722699f0`  |
| 3483   | Layout 3 | `219f722699f0`  |
| 3482   | Layout 3 | `219f722699f0`  |
| 3474   | Layout 3 | `219f722699f0`  |
| 3473   | Layout 3 | `219f722699f0`  |
| 3464   | Layout 3 | `219f722699f0`  |
| 3458   | Layout 3 | `219f722699f0`  |
| 3454   | Layout 3 | `219f722699f0`  |
| 3444   | Layout 3 | `219f722699f0`  |
| 3435   | Layout 3 | `219f722699f0`  |
| 3426   | Layout 3 | `219f722699f0`  |
| 3418   | Layout 3 | `219f722699f0`  |
| 3412   | Layout 3 | `219f722699f0`  |
| 3402   | Layout 3 | `219f722699f0`  |
| 3396   | Layout 3 | `219f722699f0`  |
| 3387   | Layout 3 | `219f722699f0`  |
| 3381   | Layout 3 | `219f722699f0`  |
| 3373   | Layout 3 | `219f722699f0`  |
| 3364   | Layout 3 | `219f722699f0`  |
| 3356   | Layout 3 | `219f722699f0`  |
| 3349   | Layout 3 | `219f722699f0`  |
| 3342   | Layout 3 | `219f722699f0`  |
| 3335   | Layout 3 | `219f722699f0`  |
| 3326   | Layout 3 | `219f722699f0`  |
| 3321   | Layout 3 | `219f722699f0`  |
| 3314   | Layout 3 | `219f722699f0`  |
| 3303   | Layout 3 | `219f722699f0`  |
| 3302   | Layout 3 | `219f722699f0`  |
| 3293   | Layout 3 | `219f722699f0`  |
| 3283   | Layout 3 | `219f722699f0`  |
| 3275   | Layout 3 | `219f722699f0`  |
| 3267   | Layout 3 | `219f722699f0`  |
| 3258   | Layout 3 | `219f722699f0`  |
| 3251   | Layout 3 | `219f722699f0`  |
| 3242   | Layout 3 | `219f722699f0`  |
| 3235   | Layout 3 | `219f722699f0`  |
| 3229   | Layout 3 | `219f722699f0`  |
| 3212   | Layout 3 | `219f722699f0`  |
| 3203   | Layout 3 | `219f722699f0`  |
| 3193   | Layout 3 | `219f722699f0`  |
| 3186   | Layout 3 | `219f722699f0`  |
| 3177   | Layout 3 | `219f722699f0`  |
| 3169   | Layout 3 | `219f722699f0`  |
| 3158   | Layout 3 | `219f722699f0`  |
| 3151   | Layout 3 | `219f722699f0`  |
| 3144   | Layout 3 | `219f722699f0`  |
| 3133   | Layout 3 | `219f722699f0`  |
| 3125   | Layout 3 | `219f722699f0`  |
| 3118   | Layout 3 | `219f722699f0`  |
| 3111   | Layout 3 | `219f722699f0`  |
| 3103   | Layout 3 | `219f722699f0`  |
| 3095   | Layout 3 | `219f722699f0`  |
| 3086   | Layout 3 | `219f722699f0`  |
| 3072   | Layout 3 | `219f722699f0`  |
| 3062   | Layout 3 | `219f722699f0`  |
| 3052   | Layout 3 | `219f722699f0`  |
| 3045   | Layout 3 | `219f722699f0`  |
| 3037   | Layout 3 | `219f722699f0`  |
| 3030   | Layout 3 | `219f722699f0`  |
| 3021   | Layout 3 | `219f722699f0`  |
| 3012   | Layout 3 | `219f722699f0`  |
| 3002   | Layout 3 | `219f722699f0`  |
| 2995   | Layout 3 | `219f722699f0`  |
| 2987   | Layout 3 | `219f722699f0`  |
| 2978   | Layout 3 | `219f722699f0`  |
| 2970   | Layout 3 | `219f722699f0`  |
| 2959   | Layout 3 | `219f722699f0`  |
| 2951   | Layout 3 | `219f722699f0`  |
| 2942   | Layout 3 | `219f722699f0`  |
| 2935   | Layout 3 | `219f722699f0`  |
| 2932   | Layout 3 | `219f722699f0`  |
| 2923   | Layout 3 | `219f722699f0`  |
| 2919   | Layout 3 | `219f722699f0`  |
| 2907   | Layout 3 | `219f722699f0`  |
| 2900   | Layout 3 | `219f722699f0`  |
| 2891   | Layout 3 | `219f722699f0`  |
| 2882   | Layout 3 | `219f722699f0`  |
| 2872   | Layout 3 | `219f722699f0`  |
| 2863   | Layout 3 | `219f722699f0`  |
| 2855   | Layout 3 | `219f722699f0`  |
| 2849   | Layout 3 | `219f722699f0`  |
| 2844   | Layout 3 | `219f722699f0`  |
| 2834   | Layout 3 | `219f722699f0`  |
| 2825   | Layout 3 | `219f722699f0`  |
| 2819   | Layout 3 | `219f722699f0`  |
| 2811   | Layout 3 | `219f722699f0`  |
| 2803   | Layout 3 | `219f722699f0`  |
| 2794   | Layout 3 | `219f722699f0`  |
| 2783   | Layout 3 | `219f722699f0`  |
| 2774   | Layout 3 | `219f722699f0`  |
| 2765   | Layout 3 | `219f722699f0`  |
| 2756   | Layout 3 | `219f722699f0`  |
| 2750   | Layout 3 | `219f722699f0`  |
| 2743   | Layout 3 | `219f722699f0`  |
| 2736   | Layout 3 | `219f722699f0`  |
| 2726   | Layout 3 | `219f722699f0`  |
| 2717   | Layout 3 | `219f722699f0`  |
| 2709   | Layout 3 | `219f722699f0`  |
| 2703   | Layout 3 | `219f722699f0`  |
| 2695   | Layout 3 | `219f722699f0`  |
| 2684   | Layout 3 | `219f722699f0`  |
| 2672   | Layout 3 | `219f722699f0`  |
| 2665   | Layout 3 | `219f722699f0`  |
| 2657   | Layout 3 | `219f722699f0`  |
| 2649   | Layout 3 | `219f722699f0`  |
| 2644   | Layout 3 | `219f722699f0`  |
| 2637   | Layout 3 | `219f722699f0`  |
| 2629   | Layout 3 | `219f722699f0`  |
| 2619   | Layout 3 | `219f722699f0`  |
| 2612   | Layout 3 | `219f722699f0`  |
| 2606   | Layout 3 | `219f722699f0`  |
| 2602   | Layout 3 | `219f722699f0`  |
| 2601   | Layout 3 | `219f722699f0`  |
| 2592   | Layout 3 | `219f722699f0`  |
| 2583   | Layout 3 | `219f722699f0`  |
| 2575   | Layout 3 | `219f722699f0`  |
| 2567   | Layout 3 | `219f722699f0`  |
| 2560   | Layout 3 | `219f722699f0`  |
| 2553   | Layout 3 | `219f722699f0`  |
| 2545   | Layout 3 | `219f722699f0`  |
| 2538   | Layout 3 | `219f722699f0`  |
| 2529   | Layout 3 | `219f722699f0`  |
| 2519   | Layout 3 | `219f722699f0`  |
| 2513   | Layout 3 | `219f722699f0`  |
| 2510   | Layout 3 | `219f722699f0`  |
| 2507   | Layout 3 | `219f722699f0`  |
| 2503   | Layout 3 | `219f722699f0`  |
| 2498   | Layout 3 | `219f722699f0`  |
| 2492   | Layout 3 | `219f722699f0`  |
| 2487   | Layout 3 | `219f722699f0`  |
| 2480   | Layout 3 | `219f722699f0`  |
| 2474   | Layout 3 | `219f722699f0`  |
| 2468   | Layout 3 | `219f722699f0`  |
| 2460   | Layout 3 | `219f722699f0`  |
| 2453   | Layout 3 | `219f722699f0`  |
| 2444   | Layout 3 | `219f722699f0`  |
| 2438   | Layout 3 | `219f722699f0`  |
| 2434   | Layout 3 | `219f722699f0`  |
| 2429   | Layout 3 | `219f722699f0`  |
| 2421   | Layout 3 | `219f722699f0`  |
| 2414   | Layout 3 | `219f722699f0`  |
| 2407   | Layout 3 | `219f722699f0`  |
| 2401   | Layout 3 | `219f722699f0`  |
| 2397   | Layout 3 | `219f722699f0`  |
| 2393   | Layout 3 | `219f722699f0`  |
| 2384   | Layout 3 | `219f722699f0`  |
| 2378   | Layout 3 | `219f722699f0`  |
| 2372   | Layout 3 | `219f722699f0`  |
| 2358   | Layout 3 | `219f722699f0`  |
| 2352   | Layout 3 | `219f722699f0`  |
| 2347   | Layout 3 | `219f722699f0`  |
| 2343   | Layout 3 | `219f722699f0`  |
| 2335   | Layout 3 | `219f722699f0`  |
| 2327   | Layout 3 | `219f722699f0`  |
| 2324   | Layout 3 | `219f722699f0`  |
| 2319   | Layout 3 | `219f722699f0`  |
| 2313   | Layout 2 | `219f722699f0`  |
| 2308   | Layout 2 | `219f722699f0`  |
| 2302   | Layout 2 | `219f722699f0`  |
| 2295   | Layout 2 | `219f722699f0`  |
| 2290   | Layout 2 | `219f722699f0`  |
| 2284   | Layout 2 | `219f722699f0`  |
| 2276   | Layout 2 | `219f722699f0`  |
| 2269   | Layout 2 | `219f722699f0`  |
| 2259   | Layout 2 | `219f722699f0`  |
| 2250   | Layout 2 | `219f722699f0`  |
| 2243   | Layout 2 | `219f722699f0`  |
| 2235   | Layout 2 | `219f722699f0`  |
| 2229   | Layout 2 | `219f722699f0`  |
| 2224   | Layout 2 | `219f722699f0`  |
| 2218   | Layout 2 | `219f722699f0`  |
| 2215   | Layout 2 | `219f722699f0`  |
| 2207   | Layout 2 | `219f722699f0`  |
| 2203   | Layout 2 | `219f722699f0`  |
| 2196   | Layout 2 | `219f722699f0`  |
| 2192   | Layout 2 | `219f722699f0`  |
| 2189   | Layout 2 | `219f722699f0`  |
| 2183   | Layout 2 | `219f722699f0`  |
| 2179   | Layout 2 | `219f722699f0`  |
| 2171   | Layout 2 | `219f722699f0`  |
| 2163   | Layout 2 | `219f722699f0`  |
| 2156   | Layout 2 | `219f722699f0`  |
| 2151   | Layout 2 | `219f722699f0`  |
| 2147   | Layout 2 | `219f722699f0`  |
| 2142   | Layout 2 | `219f722699f0`  |
| 2138   | Layout 2 | `219f722699f0`  |
| 2134   | Layout 2 | `219f722699f0`  |
| 2130   | Layout 2 | `219f722699f0`  |
| 2122   | Layout 2 | `219f722699f0`  |
| 2107   | Layout 2 | `219f722699f0`  |
| 2098   | Layout 2 | `219f722699f0`  |
| 2089   | Layout 2 | `219f722699f0`  |
| 2081   | Layout 2 | `219f722699f0`  |
| 2073   | Layout 2 | `219f722699f0`  |
| 2067   | Layout 2 | `219f722699f0`  |
| 2063   | Layout 2 | `219f722699f0`  |
| 2059   | Layout 2 | `219f722699f0`  |
| 2052   | Layout 2 | `219f722699f0`  |
| 2044   | Layout 2 | `219f722699f0`  |
| 2039   | Layout 2 | `219f722699f0`  |
| 2032   | Layout 2 | `219f722699f0`  |
| 2025   | Layout 2 | `219f722699f0`  |
| 2011   | Layout 2 | `219f722699f0`  |
| 2005   | Layout 2 | `219f722699f0`  |
| 2000   | Layout 2 | `219f722699f0`  |
| 1996   | Layout 2 | `219f722699f0`  |
| 1991   | Layout 2 | `219f722699f0`  |
| 1985   | Layout 2 | `219f722699f0`  |
| 1980   | Layout 2 | `219f722699f0`  |
| 1969   | Layout 2 | `219f722699f0`  |
| 1964   | Layout 2 | `219f722699f0`  |
| 1958   | Layout 2 | `219f722699f0`  |
| 1950   | Layout 2 | `219f722699f0`  |
| 1945   | Layout 2 | `219f722699f0`  |
| 1937   | Layout 2 | `219f722699f0`  |
| 1933   | Layout 2 | `219f722699f0`  |
| 1927   | Layout 2 | `219f722699f0`  |
| 1921   | Layout 2 | `219f722699f0`  |
| 1914   | Layout 2 | `219f722699f0`  |
| 1908   | Layout 2 | `219f722699f0`  |
| 1897   | Layout 2 | `219f722699f0`  |
| 1892   | Layout 2 | `219f722699f0`  |
| 1886   | Layout 2 | `219f722699f0`  |
| 1881   | Layout 2 | `219f722699f0`  |
| 1871   | Layout 2 | `219f722699f0`  |
| 1866   | Layout 2 | `219f722699f0`  |
| 1862   | Layout 2 | `219f722699f0`  |
| 1854   | Layout 2 | `219f722699f0`  |
| 1846   | Layout 2 | `219f722699f0`  |
| 1838   | Layout 2 | `219f722699f0`  |
| 1832   | Layout 2 | `219f722699f0`  |
| 1826   | Layout 2 | `219f722699f0`  |
| 1822   | Layout 2 | `219f722699f0`  |
| 1818   | Layout 2 | `219f722699f0`  |
| 1804   | Layout 2 | `219f722699f0`  |
| 1794   | Layout 2 | `219f722699f0`  |
| 1790   | Layout 2 | `219f722699f0`  |
| 1784   | Layout 2 | `219f722699f0`  |
| 1774   | Layout 2 | `219f722699f0`  |
| 1771   | Layout 2 | `219f722699f0`  |
| 1762   | Layout 2 | `219f722699f0`  |
| 1759   | Layout 2 | `219f722699f0`  |
| 1754   | Layout 2 | `219f722699f0`  |
| 1749   | Layout 2 | `219f722699f0`  |
| 1743   | Layout 2 | `219f722699f0`  |
| 1737   | Layout 2 | `219f722699f0`  |
| 1731   | Layout 2 | `219f722699f0`  |
| 1725   | Layout 2 | `219f722699f0`  |
| 1717   | Layout 2 | `219f722699f0`  |
| 1710   | Layout 2 | `219f722699f0`  |
| 1704   | Layout 2 | `219f722699f0`  |
| 1698   | Layout 2 | `219f722699f0`  |
| 1690   | Layout 2 | `219f722699f0`  |
| 1685   | Layout 2 | `219f722699f0`  |
| 1680   | Layout 2 | `219f722699f0`  |
| 1674   | Layout 2 | `219f722699f0`  |
| 1668   | Layout 2 | `219f722699f0`  |
| 1659   | Layout 2 | `219f722699f0`  |
| 1649   | Layout 2 | `219f722699f0`  |
| 1642   | Layout 2 | `219f722699f0`  |
| 1636   | Layout 2 | `219f722699f0`  |
| 1628   | Layout 2 | `219f722699f0`  |
| 1622   | Layout 1 | `219f722699f0`  |
| 1614   | Layout 1 | `219f722699f0`  |
| 1608   | Layout 1 | `219f722699f0`  |
| 1602   | Layout 1 | `219f722699f0`  |
| 1598   | Layout 1 | `219f722699f0`  |
| 1594   | Layout 1 | `219f722699f0`  |
| 1590   | Layout 1 | `219f722699f0`  |
| 1587   | Layout 1 | `219f722699f0`  |
| 1584   | Layout 1 | `219f722699f0`  |
| 1579   | Layout 1 | `219f722699f0`  |
| 1572   | Layout 1 | `219f722699f0`  |
| 1565   | Layout 1 | `219f722699f0`  |
| 1559   | Layout 1 | `219f722699f0`  |
| 1554   | Layout 1 | `219f722699f0`  |
| 1547   | Layout 1 | `219f722699f0`  |
| 1537   | Layout 1 | `219f722699f0`  |
| 1529   | Layout 1 | `219f722699f0`  |
| 1524   | Layout 1 | `219f722699f0`  |
| 1519   | Layout 1 | `219f722699f0`  |
| 1509   | Layout 1 | `219f722699f0`  |
| 1506   | Layout 1 | `219f722699f0`  |
| 1504   | Layout 1 | `219f722699f0`  |
| 1500   | Layout 1 | `219f722699f0`  |
| 1493   | Layout 1 | `219f722699f0`  |
| 1489   | Layout 1 | `219f722699f0`  |
| 1485   | Layout 1 | `219f722699f0`  |
| 1481   | Layout 1 | `219f722699f0`  |
| 1474   | Layout 1 | `219f722699f0`  |
| 1466   | Layout 1 | `219f722699f0`  |
| 1462   | Layout 1 | `219f722699f0`  |
| 1459   | Layout 1 | `219f722699f0`  |
| 1453   | Layout 1 | `219f722699f0`  |
| 1450   | Layout 1 | `219f722699f0`  |
| 1445   | Layout 1 | `219f722699f0`  |
| 1439   | Layout 1 | `219f722699f0`  |
| 1433   | Layout 1 | `219f722699f0`  |
| 1430   | Layout 1 | `219f722699f0`  |
| 1426   | Layout 1 | `219f722699f0`  |
| 1421   | Layout 1 | `219f722699f0`  |
| 1417   | Layout 1 | `219f722699f0`  |
| 1416   | Layout 1 | `219f722699f0`  |
| 1409   | Layout 1 | `219f722699f0`  |
| 1405   | Layout 1 | `219f722699f0`  |
| 1401   | Layout 1 | `219f722699f0`  |
| 1396   | Layout 1 | `219f722699f0`  |
| 1391   | Layout 1 | `219f722699f0`  |
| 1390   | Layout 1 | `219f722699f0`  |
| 1386   | Layout 1 | `219f722699f0`  |
| 1381   | Layout 1 | `219f722699f0`  |
| 1379   | Layout 1 | `219f722699f0`  |
| 1372   | Layout 1 | `219f722699f0`  |
| 1366   | Layout 1 | `219f722699f0`  |
| 1364   | Layout 1 | `219f722699f0`  |
| 1363   | Layout 1 | `219f722699f0`  |
| 1360   | Layout 1 | `219f722699f0`  |
| 1358   | Layout 1 | `219f722699f0`  |
| 1355   | Layout 1 | `219f722699f0`  |
| 1351   | Layout 1 | `219f722699f0`  |
| 1348   | Layout 1 | `219f722699f0`  |
| 1346   | Layout 1 | `219f722699f0`  |
| 1341   | Layout 1 | `219f722699f0`  |
| 1340   | Layout 1 | `219f722699f0`  |
| 1338   | Layout 1 | `219f722699f0`  |
| 1335   | Layout 1 | `219f722699f0`  |
| 1333   | Layout 1 | `219f722699f0`  |
| 1329   | Layout 1 | `219f722699f0`  |
| 1327   | No file  | `219f722699f0`  |
| 1324   | No file  | `219f722699f0`  |
| 1321   | No file  | `219f722699f0`  |
| 1319   | No file  | `219f722699f0`  |
| 1318   | No file  | `219f722699f0`  |
| 1316   | No file  | `219f722699f0`  |
| 1313   | No file  | `219f722699f0`  |
| 1311   | No file  | `219f722699f0`  |
| 1309   | No file  | `219f722699f0`  |
| 1304   | No file  | `219f722699f0`  |
| 1292   | No file  | `219f722699f0`  |
| 1286   | No file  | `219f722699f0`  |
| 1280   | No file  | `219f722699f0`  |
| 1276   | No file  | `219f722699f0`  |
| 1267   | No file  | `219f722699f0`  |
| 1261   | No file  | `219f722699f0`  |
| 1256   | No file  | `219f722699f0`  |
| 1250   | No file  | `219f722699f0`  |
| 1246   | No file  | `219f722699f0`  |
| 1239   | No file  | `219f722699f0`  |
| 1230   | No file  | `219f722699f0`  |
| 1226   | No file  | `219f722699f0`  |
| 1220   | No file  | `219f722699f0`  |
| 1217   | No file  | `219f722699f0`  |
| 1211   | No file  | `219f722699f0`  |
| 1210   | No file  | `219f722699f0`  |
| 1208   | No file  | `219f722699f0`  |
| 1203   | No file  | `219f722699f0`  |
| 1197   | No file  | `219f722699f0`  |
| 1194   | No file  | `219f722699f0`  |
| 1192   | No file  | `219f722699f0`  |
| 1187   | No file  | `219f722699f0`  |
| 1183   | No file  | `219f722699f0`  |
| 1177   | No file  | `219f722699f0`  |
| 1173   | No file  | `219f722699f0`  |
| 1167   | No file  | `219f722699f0`  |
| 1164   | No file  | `219f722699f0`  |
| 1156   | No file  | `219f722699f0`  |
| 1149   | No file  | `219f722699f0`  |
| 1144   | No file  | `219f722699f0`  |
| 1137   | No file  | `219f722699f0`  |
| 1132   | No file  | `219f722699f0`  |
| 1127   | No file  | `219f722699f0`  |
| 1122   | No file  | `219f722699f0`  |
| 1118   | No file  | `219f722699f0`  |
| 1114   | No file  | `219f722699f0`  |
| 1109   | No file  | `219f722699f0`  |
| 1102   | No file  | `219f722699f0`  |
| 1096   | No file  | `219f722699f0`  |
| 1088   | No file  | `219f722699f0`  |
| 1081   | No file  | `219f722699f0`  |
| 1076   | No file  | `219f722699f0`  |
| 1069   | No file  | `219f722699f0`  |
| 1064   | No file  | `219f722699f0`  |
| 1058   | No file  | `219f722699f0`  |
| 1051   | No file  | `219f722699f0`  |
| 1044   | No file  | `219f722699f0`  |
| 1036   | No file  | `219f722699f0`  |
| 1026   | No file  | `219f722699f0`  |
| 1016   | No file  | `219f722699f0`  |
| 1009   | No file  | `219f722699f0`  |
| 1005   | No file  | `219f722699f0`  |
| 1000   | No file  | `219f722699f0`  |
| 998    | No file  | `219f722699f0`  |
| 990    | No file  | `219f722699f0`  |
| 979    | No file  | `219f722699f0`  |
| 972    | No file  | `219f722699f0`  |
| 963    | No file  | `219f722699f0`  |
| 955    | No file  | `219f722699f0`  |
| 946    | No file  | `219f722699f0`  |
| 938    | No file  | `219f722699f0`  |
| 927    | No file  | `219f722699f0`  |
| 911    | No file  | `219f722699f0`  |
| 904    | No file  | `219f722699f0`  |
| 899    | No file  | `219f722699f0`  |
| 894    | No file  | `219f722699f0`  |
| 885    | No file  | `219f722699f0`  |
| 879    | No file  | `219f722699f0`  |
| 872    | No file  | `219f722699f0`  |
| 864    | No file  | `219f722699f0`  |
| 855    | No file  | `219f722699f0`  |
| 853    | No file  | `219f722699f0`  |
| 845    | No file  | `219f722699f0`  |
| 837    | No file  | `219f722699f0`  |
| 829    | No file  | `219f722699f0`  |
| 822    | No file  | `219f722699f0`  |
| 814    | No file  | `219f722699f0`  |
| 805    | No file  | `219f722699f0`  |
| 794    | No file  | `219f722699f0`  |
| 787    | No file  | `219f722699f0`  |
| 780    | No file  | `219f722699f0`  |
| 771    | No file  | `219f722699f0`  |
| 760    | No file  | `219f722699f0`  |
| 748    | No file  | `219f722699f0`  |
| 741    | No file  | `219f722699f0`  |
| 736    | No file  | `219f722699f0`  |
| 731    | No file  | `219f722699f0`  |
| 723    | No file  | `219f722699f0`  |
| 711    | No file  | `219f722699f0`  |
| 707    | No file  | `219f722699f0`  |
| 697    | No file  | `219f722699f0`  |
| 689    | No file  | `219f722699f0`  |
| 683    | No file  | `219f722699f0`  |
| 678    | No file  | `219f722699f0`  |
| 670    | No file  | `219f722699f0`  |
| 661    | No file  | `219f722699f0`  |
| 656    | No file  | `219f722699f0`  |
| 652    | No file  | `219f722699f0`  |
| 643    | No file  | `219f722699f0`  |
| 637    | No file  | `219f722699f0`  |
| 630    | No file  | `219f722699f0`  |
| 627    | No file  | `219f722699f0`  |
| 621    | No file  | `219f722699f0`  |
| 617    | No file  | `219f722699f0`  |
| 615    | No file  | `219f722699f0`  |
| 606    | No file  | `219f722699f0`  |
| 599    | No file  | `219f722699f0`  |
| 592    | No file  | `219f722699f0`  |
| 586    | No file  | `219f722699f0`  |
| 577    | No file  | `219f722699f0`  |
| 569    | No file  | `219f722699f0`  |
| 561    | No file  | `219f722699f0`  |
| 554    | No file  | `219f722699f0`  |
| 542    | No file  | `219f722699f0`  |
| 532    | No file  | `219f722699f0`  |
| 531    | No file  | `219f722699f0`  |
| 526    | No file  | `219f722699f0`  |
| 521    | No file  | `219f722699f0`  |
| 517    | No file  | `219f722699f0`  |
| 510    | No file  | `219f722699f0`  |
| 508    | No file  | `219f722699f0`  |
| 504    | No file  | `219f722699f0`  |
| 497    | No file  | `219f722699f0`  |
| 491    | No file  | `219f722699f0`  |
| 485    | No file  | `219f722699f0`  |
| 478    | No file  | `219f722699f0`  |
| 472    | No file  | `219f722699f0`  |
| 466    | No file  | `219f722699f0`  |
| 457    | No file  | `219f722699f0`  |
| 452    | No file  | `219f722699f0`  |
| 449    | No file  | `219f722699f0`  |
| 435    | No file  | `219f722699f0`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Quest titles (LOC type 18)  |
| `seasonpassoffset.dbss` | Optional | `pass_no -> (data_offset, data_size)` of every row, on clients up to 2059. The parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset             | Type                             | Field              | Notes                                                    |
| ------------------ | -------------------------------- | ------------------ | -------------------------------------------------------- |
| `+0x00`            | u32                              | count              | Number of rows                                           |
| `+0x04`            | Row[count]                       | rows               | See Row                                                  |
| `rows+0x00`        | u16                              | unknown_rows_00    | Equals `season_range_count` on every client checked; see Open Questions |
| `rows+0x02`        | u32                              | season_range_count | Number of `season_ranges`                                |
| `rows+0x06`        | Season Range[season_range_count] | season_ranges      | See Season Range                                         |

### Row (variable: 37 bytes + changed texts)

| Offset                  | Type  | Field                      | Notes                                                                                 |
| ----------------------- | ----- | -------------------------- | ------------------------------------------------------------------------------------- |
| `+0x00`                 | u32   | pass_no                    | Row key, the window's `listIdx`; `0` to `count - 1`                                    |
| `+0x04`                 | u32   | base_reward_quest          | Free quest, a packed quest ID (low u16 chain, high u16 quest); `__eSeasonPassQuest_Normal` |
| `+0x08`                 | u32   | premium_reward_quest       | Black Spirit Pass quest, same chain as `base_reward_quest`; `__eSeasonPassQuest_SeasonPass` |
| `+0x0C`                 | u8    | season_type                | `1` on every row (clients 1784 and 3482)                                               |
| `+0x0D`                 | str16 | changed_title_kr           | Korean title the window shows while `condition_quest` is open; empty on most rows     |
| `changed_title_kr+0x00` | str16 | changed_desc_kr            | Korean text shown with it                                                              |
| `changed_desc_kr+0x00`  | u32   | condition_quest            | Packed quest ID; `0` for none                                                          |
| `changed_desc_kr+0x04`  | u32   | unknown_changed_desc_kr_04 | `0` on every row (clients 1784 and 3482)                                               |

### Season Range (6 bytes)

| Offset  | Type | Field             | Notes                                               |
| ------- | ---- | ----------------- | --------------------------------------------------- |
| `+0x00` | u16  | unknown_00        | `1` to `season_range_count`, descending in the file  |
| `+0x02` | u16  | first_quest_chain | First quest chain of the range                       |
| `+0x04` | u16  | last_quest_chain  | Last quest chain of the range                        |

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes                           |
| ------- | ---------- | ----- | ------------------------------- |
| `+0x00` | u32        | count | Number of rows                  |
| `+0x04` | Row[count] | rows  | The rows end at the end of file |

### `seasonpassoffset.dbss`

Bare offset table into `seasonpass.dbss` (no PABR magic, no trailer), on clients
up to 2059.

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Equals the `seasonpass.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                     |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                      |
| ------- | ---- | ----------- | ---------------------------------------------------------- |
| `+0x00` | u32  | pass_no | Key of the row it points at |
| `+0x04` | u32  | data_offset | Absolute offset of the record in `seasonpass.dbss`, at its `pass_no` |
| `+0x08` | u32  | data_size   | The whole record |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`. On clients
1360 to 2059 every index row points at the row of its `pass_no`, and the
rows cover the main file from `+0x04` to its end. The clients whose
`seasonpass.dbss` has no rows have an empty offset file too.

## Layout 1

### Row (13 bytes)

| Offset  | Type | Field                | Notes                                         |
| ------- | ---- | -------------------- | --------------------------------------------- |
| `+0x00` | u32  | pass_no              |                                               |
| `+0x04` | u32  | base_reward_quest    |                                               |
| `+0x08` | u32  | premium_reward_quest |                                               |
| `+0x0C` | u8   | season_type          | No changed texts and no condition quest after it |

## Season Ranges

Client 3482; every row's quest chain falls in one range.

| `unknown_00` | Chains         | Rows |
| ------------ | -------------- | ---- |
| 1            | 50000 to 50057 | 58   |
| 2            | 50100 to 50146 | 47   |
| 3            | 50150          | 37   |
| 4            | 50151          | 37   |
| 5            | 50152          | 26   |

Client 2107 (Layout 2) has the 58 rows of range 1; client 2519 adds range
2 and its rows and ranges 1 and 2 after them, client 3251 has four ranges.

## Field Names

The `Seasonpass_UI` sheet of the version 1784 server datasheets matches the
file of that client on all 50 of 50 rows and every column:

| Field                | Column                                                        |
| -------------------- | ------------------------------------------------------------- |
| pass_no              | `No`                                                          |
| base_reward_quest    | `Sp_BaseReward_QuestGroup`, `Sp_BaseReward_QuestID`           |
| premium_reward_quest | `Sp_PremiumReward_QuestGroup`, `Sp_PremiumReward_QuestID`     |
| season_type          | `Season_Type`                                                 |
| condition_quest      | `Condition` (`40022,1`, group and quest)                      |
| changed_title_kr     | `Changed_Tilte`                                               |
| changed_desc_kr      | `Changed_CompletedText`                                       |

The Lua names (`ChangedTitle`, `ChangedDesc`, `Normal` and `SeasonPass`
quest types) come from `panel_window_blackspiritpass_1.luac` of client
3482. The range fields are newer than client 1784 and have no column.

## Notes

- On client 3482 the free quests of the 205 rows are the quest set of
  `seasonpassquestlistfornormal.bss` and the premium quests the set of
  `seasonpassquestlistforcash.bss` ([`seasonpassquestlist.bss`](../bss/seasonpassquestlist_bss.md)).
  Each row pairs quest `n` (free) and `n + 1` (premium) of one chain.
- Clients 1329 to 1358, 1396, 1459 to 1466 and 1554 to 1614 ship an empty file
  (a count of `0`), which fits Layout 1 as well as Layout 2. The first client
  with Layout 2 rows is 1628.
- Client 1485 (Layout 1) has 50 rows of 13 bytes, without the changed
  texts and the condition quest; clients 1636 to 2313 (Layout 2) add them,
  and client 2519 (Layout 3) the season ranges.
- One row of client 3482 (`pass_no` 6, chain 50006) has a changed title
  (스스로 성장하는 즐거움) and condition quest `40022/1`; client 1784 has two
  such rows with the same condition.
- The handler (`_dbss/seasonpass/`) shows one row per pass row with the
  chain, quest and LOC title of its three quests.

## Open Questions

### What the Season Range Number and the u16 Before It Are

`unknown_00` counts the ranges from `1`, the oldest chains first, and the
u16 before the count equals the count on clients 2519 to 3482. A pass
season number and the current season fit, but no Lua getter reads either
value and client 1784's sheets have no column for them.
