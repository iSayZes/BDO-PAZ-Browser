# `musiclevel.dbss` Format

## Purpose

The music (instrument play) levels: per level the music EXP it takes, the
bar and note counts the composer allows at that level and the rank letter
the Music Board shows. The Music Board Lua (`panel_window_musicboard_all_1.luac`)
reads the player's state with `ToClient_GetMusicLevel()` and
`ToClient_GetMusicRank()`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records          | Row bytes               |
| ------ | -------------- | ----------------------- | ----- | ---------------- | ----------------------- |
| 1      | 1346 and later | `musiclevel.dbss`       | 572   | 16 Entry, 16 Row | 34 to 36, 35 on average |
| 1      | 1346 and later | `musicleveloffset.dbss` | 196   | 16 Offset Row    | 12                      |

| Layout | File                    | Known          | Unknown    |
| ------ | ----------------------- | -------------- | ---------- |
| 1      | `musiclevel.dbss`       | 572 B (100.0%) | 0 B (0.0%) |
| 1      | `musicleveloffset.dbss` | 196 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `f787708a5572`  |
| 3561   | Layout 1 | `f787708a5572`  |
| 3537   | Layout 1 | `f787708a5572`  |
| 3483   | Layout 1 | `f787708a5572`  |
| 3482   | Layout 1 | `f787708a5572`  |
| 3474   | Layout 1 | `f787708a5572`  |
| 3473   | Layout 1 | `f787708a5572`  |
| 3464   | Layout 1 | `f787708a5572`  |
| 3458   | Layout 1 | `f787708a5572`  |
| 3454   | Layout 1 | `f787708a5572`  |
| 3444   | Layout 1 | `f787708a5572`  |
| 3435   | Layout 1 | `f787708a5572`  |
| 3426   | Layout 1 | `f787708a5572`  |
| 3418   | Layout 1 | `f787708a5572`  |
| 3412   | Layout 1 | `f787708a5572`  |
| 3402   | Layout 1 | `f787708a5572`  |
| 3396   | Layout 1 | `f787708a5572`  |
| 3387   | Layout 1 | `f787708a5572`  |
| 3381   | Layout 1 | `f787708a5572`  |
| 3373   | Layout 1 | `f787708a5572`  |
| 3364   | Layout 1 | `f787708a5572`  |
| 3356   | Layout 1 | `f787708a5572`  |
| 3349   | Layout 1 | `f787708a5572`  |
| 3342   | Layout 1 | `f787708a5572`  |
| 3335   | Layout 1 | `f787708a5572`  |
| 3326   | Layout 1 | `f787708a5572`  |
| 3321   | Layout 1 | `f787708a5572`  |
| 3314   | Layout 1 | `f787708a5572`  |
| 3303   | Layout 1 | `f787708a5572`  |
| 3302   | Layout 1 | `f787708a5572`  |
| 3293   | Layout 1 | `f787708a5572`  |
| 3283   | Layout 1 | `f787708a5572`  |
| 3275   | Layout 1 | `f787708a5572`  |
| 3267   | Layout 1 | `f787708a5572`  |
| 3258   | Layout 1 | `f787708a5572`  |
| 3251   | Layout 1 | `f787708a5572`  |
| 3242   | Layout 1 | `f787708a5572`  |
| 3235   | Layout 1 | `f787708a5572`  |
| 3229   | Layout 1 | `f787708a5572`  |
| 3212   | Layout 1 | `f787708a5572`  |
| 3203   | Layout 1 | `f787708a5572`  |
| 3193   | Layout 1 | `f787708a5572`  |
| 3186   | Layout 1 | `f787708a5572`  |
| 3177   | Layout 1 | `f787708a5572`  |
| 3169   | Layout 1 | `f787708a5572`  |
| 3158   | Layout 1 | `f787708a5572`  |
| 3151   | Layout 1 | `f787708a5572`  |
| 3144   | Layout 1 | `f787708a5572`  |
| 3133   | Layout 1 | `f787708a5572`  |
| 3125   | Layout 1 | `f787708a5572`  |
| 3118   | Layout 1 | `f787708a5572`  |
| 3111   | Layout 1 | `f787708a5572`  |
| 3103   | Layout 1 | `f787708a5572`  |
| 3095   | Layout 1 | `f787708a5572`  |
| 3086   | Layout 1 | `f787708a5572`  |
| 3072   | Layout 1 | `f787708a5572`  |
| 3062   | Layout 1 | `f787708a5572`  |
| 3052   | Layout 1 | `f787708a5572`  |
| 3045   | Layout 1 | `f787708a5572`  |
| 3037   | Layout 1 | `f787708a5572`  |
| 3030   | Layout 1 | `f787708a5572`  |
| 3021   | Layout 1 | `f787708a5572`  |
| 3012   | Layout 1 | `f787708a5572`  |
| 3002   | Layout 1 | `f787708a5572`  |
| 2995   | Layout 1 | `f787708a5572`  |
| 2987   | Layout 1 | `f787708a5572`  |
| 2978   | Layout 1 | `f787708a5572`  |
| 2970   | Layout 1 | `f787708a5572`  |
| 2959   | Layout 1 | `f787708a5572`  |
| 2951   | Layout 1 | `f787708a5572`  |
| 2942   | Layout 1 | `f787708a5572`  |
| 2935   | Layout 1 | `f787708a5572`  |
| 2932   | Layout 1 | `f787708a5572`  |
| 2923   | Layout 1 | `f787708a5572`  |
| 2919   | Layout 1 | `f787708a5572`  |
| 2907   | Layout 1 | `f787708a5572`  |
| 2900   | Layout 1 | `f787708a5572`  |
| 2891   | Layout 1 | `f787708a5572`  |
| 2882   | Layout 1 | `f787708a5572`  |
| 2872   | Layout 1 | `f787708a5572`  |
| 2863   | Layout 1 | `f787708a5572`  |
| 2855   | Layout 1 | `f787708a5572`  |
| 2849   | Layout 1 | `f787708a5572`  |
| 2844   | Layout 1 | `f787708a5572`  |
| 2834   | Layout 1 | `f787708a5572`  |
| 2825   | Layout 1 | `f787708a5572`  |
| 2819   | Layout 1 | `f787708a5572`  |
| 2811   | Layout 1 | `f787708a5572`  |
| 2803   | Layout 1 | `f787708a5572`  |
| 2794   | Layout 1 | `f787708a5572`  |
| 2783   | Layout 1 | `f787708a5572`  |
| 2774   | Layout 1 | `f787708a5572`  |
| 2765   | Layout 1 | `f787708a5572`  |
| 2756   | Layout 1 | `f787708a5572`  |
| 2750   | Layout 1 | `f787708a5572`  |
| 2743   | Layout 1 | `f787708a5572`  |
| 2736   | Layout 1 | `f787708a5572`  |
| 2726   | Layout 1 | `f787708a5572`  |
| 2717   | Layout 1 | `f787708a5572`  |
| 2709   | Layout 1 | `f787708a5572`  |
| 2703   | Layout 1 | `f787708a5572`  |
| 2695   | Layout 1 | `f787708a5572`  |
| 2684   | Layout 1 | `f787708a5572`  |
| 2672   | Layout 1 | `f787708a5572`  |
| 2665   | Layout 1 | `f787708a5572`  |
| 2657   | Layout 1 | `f787708a5572`  |
| 2649   | Layout 1 | `f787708a5572`  |
| 2644   | Layout 1 | `f787708a5572`  |
| 2637   | Layout 1 | `f787708a5572`  |
| 2629   | Layout 1 | `f787708a5572`  |
| 2619   | Layout 1 | `f787708a5572`  |
| 2612   | Layout 1 | `f787708a5572`  |
| 2606   | Layout 1 | `f787708a5572`  |
| 2602   | Layout 1 | `f787708a5572`  |
| 2601   | Layout 1 | `f787708a5572`  |
| 2592   | Layout 1 | `f787708a5572`  |
| 2583   | Layout 1 | `f787708a5572`  |
| 2575   | Layout 1 | `f787708a5572`  |
| 2567   | Layout 1 | `f787708a5572`  |
| 2560   | Layout 1 | `f787708a5572`  |
| 2553   | Layout 1 | `f787708a5572`  |
| 2545   | Layout 1 | `f787708a5572`  |
| 2538   | Layout 1 | `f787708a5572`  |
| 2529   | Layout 1 | `f787708a5572`  |
| 2519   | Layout 1 | `f787708a5572`  |
| 2513   | Layout 1 | `f787708a5572`  |
| 2510   | Layout 1 | `f787708a5572`  |
| 2507   | Layout 1 | `f787708a5572`  |
| 2503   | Layout 1 | `f787708a5572`  |
| 2498   | Layout 1 | `f787708a5572`  |
| 2492   | Layout 1 | `f787708a5572`  |
| 2487   | Layout 1 | `f787708a5572`  |
| 2480   | Layout 1 | `f787708a5572`  |
| 2474   | Layout 1 | `f787708a5572`  |
| 2468   | Layout 1 | `f787708a5572`  |
| 2460   | Layout 1 | `f787708a5572`  |
| 2453   | Layout 1 | `f787708a5572`  |
| 2444   | Layout 1 | `f787708a5572`  |
| 2438   | Layout 1 | `f787708a5572`  |
| 2434   | Layout 1 | `f787708a5572`  |
| 2429   | Layout 1 | `f787708a5572`  |
| 2421   | Layout 1 | `f787708a5572`  |
| 2414   | Layout 1 | `f787708a5572`  |
| 2407   | Layout 1 | `f787708a5572`  |
| 2401   | Layout 1 | `f787708a5572`  |
| 2397   | Layout 1 | `f787708a5572`  |
| 2393   | Layout 1 | `f787708a5572`  |
| 2384   | Layout 1 | `f787708a5572`  |
| 2378   | Layout 1 | `f787708a5572`  |
| 2372   | Layout 1 | `f787708a5572`  |
| 2358   | Layout 1 | `f787708a5572`  |
| 2352   | Layout 1 | `f787708a5572`  |
| 2347   | Layout 1 | `f787708a5572`  |
| 2343   | Layout 1 | `f787708a5572`  |
| 2335   | Layout 1 | `f787708a5572`  |
| 2327   | Layout 1 | `f787708a5572`  |
| 2324   | Layout 1 | `f787708a5572`  |
| 2319   | Layout 1 | `f787708a5572`  |
| 2313   | Layout 1 | `f787708a5572`  |
| 2308   | Layout 1 | `f787708a5572`  |
| 2302   | Layout 1 | `f787708a5572`  |
| 2295   | Layout 1 | `f787708a5572`  |
| 2290   | Layout 1 | `f787708a5572`  |
| 2284   | Layout 1 | `f787708a5572`  |
| 2276   | Layout 1 | `f787708a5572`  |
| 2269   | Layout 1 | `f787708a5572`  |
| 2259   | Layout 1 | `f787708a5572`  |
| 2250   | Layout 1 | `f787708a5572`  |
| 2243   | Layout 1 | `f787708a5572`  |
| 2235   | Layout 1 | `f787708a5572`  |
| 2229   | Layout 1 | `f787708a5572`  |
| 2224   | Layout 1 | `f787708a5572`  |
| 2218   | Layout 1 | `f787708a5572`  |
| 2215   | Layout 1 | `f787708a5572`  |
| 2207   | Layout 1 | `f787708a5572`  |
| 2203   | Layout 1 | `f787708a5572`  |
| 2196   | Layout 1 | `f787708a5572`  |
| 2192   | Layout 1 | `f787708a5572`  |
| 2189   | Layout 1 | `f787708a5572`  |
| 2183   | Layout 1 | `f787708a5572`  |
| 2179   | Layout 1 | `f787708a5572`  |
| 2171   | Layout 1 | `f787708a5572`  |
| 2163   | Layout 1 | `f787708a5572`  |
| 2156   | Layout 1 | `f787708a5572`  |
| 2151   | Layout 1 | `f787708a5572`  |
| 2147   | Layout 1 | `f787708a5572`  |
| 2142   | Layout 1 | `f787708a5572`  |
| 2138   | Layout 1 | `f787708a5572`  |
| 2134   | Layout 1 | `f787708a5572`  |
| 2130   | Layout 1 | `f787708a5572`  |
| 2122   | Layout 1 | `f787708a5572`  |
| 2107   | Layout 1 | `f787708a5572`  |
| 2098   | Layout 1 | `f787708a5572`  |
| 2089   | Layout 1 | `f787708a5572`  |
| 2081   | Layout 1 | `f787708a5572`  |
| 2073   | Layout 1 | `f787708a5572`  |
| 2067   | Layout 1 | `f787708a5572`  |
| 2063   | Layout 1 | `f787708a5572`  |
| 2059   | Layout 1 | `f787708a5572`  |
| 2052   | Layout 1 | `f787708a5572`  |
| 2044   | Layout 1 | `f787708a5572`  |
| 2039   | Layout 1 | `f787708a5572`  |
| 2032   | Layout 1 | `f787708a5572`  |
| 2025   | Layout 1 | `f787708a5572`  |
| 2011   | Layout 1 | `f787708a5572`  |
| 2005   | Layout 1 | `f787708a5572`  |
| 2000   | Layout 1 | `f787708a5572`  |
| 1996   | Layout 1 | `f787708a5572`  |
| 1991   | Layout 1 | `f787708a5572`  |
| 1985   | Layout 1 | `f787708a5572`  |
| 1980   | Layout 1 | `f787708a5572`  |
| 1969   | Layout 1 | `f787708a5572`  |
| 1964   | Layout 1 | `f787708a5572`  |
| 1958   | Layout 1 | `f787708a5572`  |
| 1950   | Layout 1 | `f787708a5572`  |
| 1945   | Layout 1 | `f787708a5572`  |
| 1937   | Layout 1 | `f787708a5572`  |
| 1933   | Layout 1 | `f787708a5572`  |
| 1927   | Layout 1 | `f787708a5572`  |
| 1921   | Layout 1 | `f787708a5572`  |
| 1914   | Layout 1 | `f787708a5572`  |
| 1908   | Layout 1 | `f787708a5572`  |
| 1897   | Layout 1 | `f787708a5572`  |
| 1892   | Layout 1 | `f787708a5572`  |
| 1886   | Layout 1 | `f787708a5572`  |
| 1881   | Layout 1 | `f787708a5572`  |
| 1871   | Layout 1 | `f787708a5572`  |
| 1866   | Layout 1 | `f787708a5572`  |
| 1862   | Layout 1 | `f787708a5572`  |
| 1854   | Layout 1 | `f787708a5572`  |
| 1846   | Layout 1 | `f787708a5572`  |
| 1838   | Layout 1 | `f787708a5572`  |
| 1832   | Layout 1 | `f787708a5572`  |
| 1826   | Layout 1 | `f787708a5572`  |
| 1822   | Layout 1 | `f787708a5572`  |
| 1818   | Layout 1 | `f787708a5572`  |
| 1804   | Layout 1 | `f787708a5572`  |
| 1794   | Layout 1 | `f787708a5572`  |
| 1790   | Layout 1 | `f787708a5572`  |
| 1784   | Layout 1 | `f787708a5572`  |
| 1774   | Layout 1 | `f787708a5572`  |
| 1771   | Layout 1 | `f787708a5572`  |
| 1762   | Layout 1 | `f787708a5572`  |
| 1759   | Layout 1 | `f787708a5572`  |
| 1754   | Layout 1 | `f787708a5572`  |
| 1749   | Layout 1 | `f787708a5572`  |
| 1743   | Layout 1 | `f787708a5572`  |
| 1737   | Layout 1 | `f787708a5572`  |
| 1731   | Layout 1 | `f787708a5572`  |
| 1725   | Layout 1 | `f787708a5572`  |
| 1717   | Layout 1 | `f787708a5572`  |
| 1710   | Layout 1 | `f787708a5572`  |
| 1704   | Layout 1 | `f787708a5572`  |
| 1698   | Layout 1 | `f787708a5572`  |
| 1690   | Layout 1 | `f787708a5572`  |
| 1685   | Layout 1 | `f787708a5572`  |
| 1680   | Layout 1 | `f787708a5572`  |
| 1674   | Layout 1 | `f787708a5572`  |
| 1668   | Layout 1 | `f787708a5572`  |
| 1659   | Layout 1 | `f787708a5572`  |
| 1649   | Layout 1 | `f787708a5572`  |
| 1642   | Layout 1 | `f787708a5572`  |
| 1636   | Layout 1 | `f787708a5572`  |
| 1628   | Layout 1 | `f787708a5572`  |
| 1622   | Layout 1 | `f787708a5572`  |
| 1614   | Layout 1 | `f787708a5572`  |
| 1608   | Layout 1 | `f787708a5572`  |
| 1602   | Layout 1 | `f787708a5572`  |
| 1598   | Layout 1 | `f787708a5572`  |
| 1594   | Layout 1 | `f787708a5572`  |
| 1590   | Layout 1 | `f787708a5572`  |
| 1587   | Layout 1 | `f787708a5572`  |
| 1584   | Layout 1 | `f787708a5572`  |
| 1579   | Layout 1 | `f787708a5572`  |
| 1572   | Layout 1 | `f787708a5572`  |
| 1565   | Layout 1 | `f787708a5572`  |
| 1559   | Layout 1 | `f787708a5572`  |
| 1554   | Layout 1 | `f787708a5572`  |
| 1547   | Layout 1 | `f787708a5572`  |
| 1537   | Layout 1 | `f787708a5572`  |
| 1529   | Layout 1 | `f787708a5572`  |
| 1524   | Layout 1 | `f787708a5572`  |
| 1519   | Layout 1 | `f787708a5572`  |
| 1509   | Layout 1 | `f787708a5572`  |
| 1506   | Layout 1 | `f787708a5572`  |
| 1504   | Layout 1 | `f787708a5572`  |
| 1500   | Layout 1 | `f787708a5572`  |
| 1493   | Layout 1 | `f787708a5572`  |
| 1489   | Layout 1 | `f787708a5572`  |
| 1485   | Layout 1 | `f787708a5572`  |
| 1481   | Layout 1 | `f787708a5572`  |
| 1474   | Layout 1 | `f787708a5572`  |
| 1466   | Layout 1 | `f787708a5572`  |
| 1462   | Layout 1 | `f787708a5572`  |
| 1459   | Layout 1 | `f787708a5572`  |
| 1453   | Layout 1 | `f787708a5572`  |
| 1450   | Layout 1 | `f787708a5572`  |
| 1445   | Layout 1 | `f787708a5572`  |
| 1439   | Layout 1 | `f787708a5572`  |
| 1433   | Layout 1 | `f787708a5572`  |
| 1430   | Layout 1 | `f787708a5572`  |
| 1426   | Layout 1 | `f787708a5572`  |
| 1421   | Layout 1 | `f787708a5572`  |
| 1417   | Layout 1 | `f787708a5572`  |
| 1416   | Layout 1 | `f787708a5572`  |
| 1409   | Layout 1 | `f787708a5572`  |
| 1405   | Layout 1 | `f787708a5572`  |
| 1401   | Layout 1 | `f787708a5572`  |
| 1396   | Layout 1 | `f787708a5572`  |
| 1391   | Layout 1 | `f787708a5572`  |
| 1390   | Layout 1 | `f787708a5572`  |
| 1386   | Layout 1 | `f787708a5572`  |
| 1381   | Layout 1 | `f787708a5572`  |
| 1379   | Layout 1 | `f787708a5572`  |
| 1372   | Layout 1 | `f787708a5572`  |
| 1366   | Layout 1 | `f787708a5572`  |
| 1364   | Layout 1 | `f787708a5572`  |
| 1363   | Layout 1 | `f787708a5572`  |
| 1360   | Layout 1 | `f787708a5572`  |
| 1358   | Layout 1 | `f787708a5572`  |
| 1355   | Layout 1 | `f787708a5572`  |
| 1351   | Layout 1 | `f787708a5572`  |
| 1348   | Layout 1 | `f787708a5572`  |
| 1346   | Layout 1 | `f787708a5572`  |
| 1341   | No file  | `f787708a5572`  |
| 1340   | No file  | `f787708a5572`  |
| 1338   | No file  | `f787708a5572`  |
| 1335   | No file  | `f787708a5572`  |
| 1333   | No file  | `f787708a5572`  |
| 1329   | No file  | `f787708a5572`  |
| 1327   | No file  | `f787708a5572`  |
| 1324   | No file  | `f787708a5572`  |
| 1321   | No file  | `f787708a5572`  |
| 1319   | No file  | `f787708a5572`  |
| 1318   | No file  | `f787708a5572`  |
| 1316   | No file  | `f787708a5572`  |
| 1313   | No file  | `f787708a5572`  |
| 1311   | No file  | `f787708a5572`  |
| 1309   | No file  | `f787708a5572`  |
| 1304   | No file  | `f787708a5572`  |
| 1292   | No file  | `f787708a5572`  |
| 1286   | No file  | `f787708a5572`  |
| 1280   | No file  | `f787708a5572`  |
| 1276   | No file  | `f787708a5572`  |
| 1267   | No file  | `f787708a5572`  |
| 1261   | No file  | `f787708a5572`  |
| 1256   | No file  | `f787708a5572`  |
| 1250   | No file  | `f787708a5572`  |
| 1246   | No file  | `f787708a5572`  |
| 1239   | No file  | `f787708a5572`  |
| 1230   | No file  | `f787708a5572`  |
| 1226   | No file  | `f787708a5572`  |
| 1220   | No file  | `f787708a5572`  |
| 1217   | No file  | `f787708a5572`  |
| 1211   | No file  | `f787708a5572`  |
| 1210   | No file  | `f787708a5572`  |
| 1208   | No file  | `f787708a5572`  |
| 1203   | No file  | `f787708a5572`  |
| 1197   | No file  | `f787708a5572`  |
| 1194   | No file  | `f787708a5572`  |
| 1192   | No file  | `f787708a5572`  |
| 1187   | No file  | `f787708a5572`  |
| 1183   | No file  | `f787708a5572`  |
| 1177   | No file  | `f787708a5572`  |
| 1173   | No file  | `f787708a5572`  |
| 1167   | No file  | `f787708a5572`  |
| 1164   | No file  | `f787708a5572`  |
| 1156   | No file  | `f787708a5572`  |
| 1149   | No file  | `f787708a5572`  |
| 1144   | No file  | `f787708a5572`  |
| 1137   | No file  | `f787708a5572`  |
| 1132   | No file  | `f787708a5572`  |
| 1127   | No file  | `f787708a5572`  |
| 1122   | No file  | `f787708a5572`  |
| 1118   | No file  | `f787708a5572`  |
| 1114   | No file  | `f787708a5572`  |
| 1109   | No file  | `f787708a5572`  |
| 1102   | No file  | `f787708a5572`  |
| 1096   | No file  | `f787708a5572`  |
| 1088   | No file  | `f787708a5572`  |
| 1081   | No file  | `f787708a5572`  |
| 1076   | No file  | `f787708a5572`  |
| 1069   | No file  | `f787708a5572`  |
| 1064   | No file  | `f787708a5572`  |
| 1058   | No file  | `f787708a5572`  |
| 1051   | No file  | `f787708a5572`  |
| 1044   | No file  | `f787708a5572`  |
| 1036   | No file  | `f787708a5572`  |
| 1026   | No file  | `f787708a5572`  |
| 1016   | No file  | `f787708a5572`  |
| 1009   | No file  | `f787708a5572`  |
| 1005   | No file  | `f787708a5572`  |
| 1000   | No file  | `f787708a5572`  |
| 998    | No file  | `f787708a5572`  |
| 990    | No file  | `f787708a5572`  |
| 979    | No file  | `f787708a5572`  |
| 972    | No file  | `f787708a5572`  |
| 963    | No file  | `f787708a5572`  |
| 955    | No file  | `f787708a5572`  |
| 946    | No file  | `f787708a5572`  |
| 938    | No file  | `f787708a5572`  |
| 927    | No file  | `f787708a5572`  |
| 911    | No file  | `f787708a5572`  |
| 904    | No file  | `f787708a5572`  |
| 899    | No file  | `f787708a5572`  |
| 894    | No file  | `f787708a5572`  |
| 885    | No file  | `f787708a5572`  |
| 879    | No file  | `f787708a5572`  |
| 872    | No file  | `f787708a5572`  |
| 864    | No file  | `f787708a5572`  |
| 855    | No file  | `f787708a5572`  |
| 853    | No file  | `f787708a5572`  |
| 845    | No file  | `f787708a5572`  |
| 837    | No file  | `f787708a5572`  |
| 829    | No file  | `f787708a5572`  |
| 822    | No file  | `f787708a5572`  |
| 814    | No file  | `f787708a5572`  |
| 805    | No file  | `f787708a5572`  |
| 794    | No file  | `f787708a5572`  |
| 787    | No file  | `f787708a5572`  |
| 780    | No file  | `f787708a5572`  |
| 771    | No file  | `f787708a5572`  |
| 760    | No file  | `f787708a5572`  |
| 748    | No file  | `f787708a5572`  |
| 741    | No file  | `f787708a5572`  |
| 736    | No file  | `f787708a5572`  |
| 731    | No file  | `f787708a5572`  |
| 723    | No file  | `f787708a5572`  |
| 711    | No file  | `f787708a5572`  |
| 707    | No file  | `f787708a5572`  |
| 697    | No file  | `f787708a5572`  |
| 689    | No file  | `f787708a5572`  |
| 683    | No file  | `f787708a5572`  |
| 678    | No file  | `f787708a5572`  |
| 670    | No file  | `f787708a5572`  |
| 661    | No file  | `f787708a5572`  |
| 656    | No file  | `f787708a5572`  |
| 652    | No file  | `f787708a5572`  |
| 643    | No file  | `f787708a5572`  |
| 637    | No file  | `f787708a5572`  |
| 630    | No file  | `f787708a5572`  |
| 627    | No file  | `f787708a5572`  |
| 621    | No file  | `f787708a5572`  |
| 617    | No file  | `f787708a5572`  |
| 615    | No file  | `f787708a5572`  |
| 606    | No file  | `f787708a5572`  |
| 599    | No file  | `f787708a5572`  |
| 592    | No file  | `f787708a5572`  |
| 586    | No file  | `f787708a5572`  |
| 577    | No file  | `f787708a5572`  |
| 569    | No file  | `f787708a5572`  |
| 561    | No file  | `f787708a5572`  |
| 554    | No file  | `f787708a5572`  |
| 542    | No file  | `f787708a5572`  |
| 532    | No file  | `f787708a5572`  |
| 531    | No file  | `f787708a5572`  |
| 526    | No file  | `f787708a5572`  |
| 521    | No file  | `f787708a5572`  |
| 517    | No file  | `f787708a5572`  |
| 510    | No file  | `f787708a5572`  |
| 508    | No file  | `f787708a5572`  |
| 504    | No file  | `f787708a5572`  |
| 497    | No file  | `f787708a5572`  |
| 491    | No file  | `f787708a5572`  |
| 485    | No file  | `f787708a5572`  |
| 478    | No file  | `f787708a5572`  |
| 472    | No file  | `f787708a5572`  |
| 466    | No file  | `f787708a5572`  |
| 457    | No file  | `f787708a5572`  |
| 452    | No file  | `f787708a5572`  |
| 449    | No file  | `f787708a5572`  |
| 435    | No file  | `f787708a5572`  |

<!-- versions:end -->

## Companion Files

| File                    | Required | Role                                                                                    |
| ----------------------- | -------- | --------------------------------------------------------------------------------------- |
| `musicleveloffset.dbss` | Optional | `music_level -> (data_offset, data_size)` of every row; the parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic. The highest level and the count, then the entries back to back to the end of
the file.

| Offset  | Type         | Field      | Notes                                                              |
| ------- | ------------ | ---------- | ------------------------------------------------------------------ |
| `+0x00` | u32          | max_level  | The highest `music_level`                                          |
| `+0x04` | u32          | count      | Number of entries                                                  |
| `+0x08` | Entry[count] | entries    | See Entry                                                          |

### Entry (variable: 4 bytes + row)

| Offset  | Type | Field       | Notes                                                                      |
| ------- | ---- | ----------- | -------------------------------------------------------------------------- |
| `+0x00` | u32  | key_prefix  | Equals the row's `music_level`; the offset index points past it           |
| `+0x04` | Row  | row         | See Row                                                                    |

### Row (variable: 28 bytes + rank text)

| Offset  | Type  | Field                   | Notes                                                                 |
| ------- | ----- | ----------------------- | --------------------------------------------------------------------- |
| `+0x00` | u32   | music_level             | Row key, `1` to `16` in order on client 3482                          |
| `+0x04` | u64   | music_level_exp         | Music EXP of the level                                                |
| `+0x0C` | u32   | increasing_bar_number   | `30` at level 1 to `100` at level 6 (clients 1784 and 3482)           |
| `+0x10` | u32   | increasing_note_number  | `500` at level 1 to `1200` at level 6 (clients 1784 and 3482)         |
| `+0x14` | str16 | music_rank              | Rank letter (`F`, `D-`, `C`, `S+`)                                    |

### `musicleveloffset.dbss`

No `PABR` magic and no trailer: a count, then one row per level.

| Offset  | Type              | Field | Notes                       |
| ------- | ----------------- | ----- | --------------------------- |
| `+0x00` | u32               | count | Equals `musiclevel.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row              |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                        |
| ------- | ---- | ----------- | ------------------------------------------------------------ |
| `+0x00` | u32  | music_level | Row key                                                      |
| `+0x04` | u32  | data_offset | Where the Row starts in `musiclevel.dbss`, past `key_prefix` |
| `+0x08` | u32  | data_size   | Length of the Row                                            |

## Levels

Client 3482 holds 16 levels, client 1784 the first six with the same
values:

| Level | EXP           | Bars | Notes | Rank |
| ----- | ------------- | ---- | ----- | ---- |
| 1     | 72            | 30   | 500   | F    |
| 2     | 108           | 34   | 555   | D-   |
| 3     | 162           | 42   | 665   | D    |
| 4     | 243           | 54   | 830   | D+   |
| 5     | 364           | 70   | 1050  | C-   |
| 6     | 546           | 100  | 1200  | C    |
| 7     | 546,750       | 101  | 1201  | C+   |
| 8     | 1,366,875     | 102  | 1202  | B-   |
| 9     | 3,417,187     | 103  | 1203  | B    |
| 10    | 8,542,968     | 104  | 1204  | B+   |
| 11    | 17,085,937    | 105  | 1205  | A-   |
| 12    | 34,171,875    | 106  | 1206  | A    |
| 13    | 68,343,750    | 107  | 1207  | A+   |
| 14    | 136,687,500   | 108  | 1208  | S-   |
| 15    | 273,375,000   | 109  | 1209  | S    |
| 16    | 546,750,000   | 110  | 1210  | S+   |

Level 7 holds 1,000 times the sheet value of level 6 (`546.75`); levels 8
to 10 take 2.5 times the level before, levels 11 to 16 twice (rounded
down).

## Field Names

The `MusicLevel` sheet of the version 1784 server datasheets has the columns
`MusicLevel`, `MusicLevelEXPTable`, `IncreasingBarNumber`,
`IncreasingNoteNumber` and `MusicRank`, one row per level. All five match on
6 of 6 levels (client 1784) and on the same six levels of client 3482. The
sheet writes `364.5` and `546.75` for levels 5 and 6; the file holds the
integer part.

`max_level` and `count` are equal on every client that has the file (`5`, `6`
or `16`), as no level is missing. The game code of client 1784 tells them
apart: it writes the highest level first, then the number of entries.
