# `branchquest.bss` Format

## Purpose

Defines the crossroad quests: per branch group the quest whose completion opens the crossroad, the quests the player picks between, and a later quest of the same story. 42 groups and 161 quest references on client 3474, among them the `[Serendia] [Crossroad]`, `[Balenos] [Crossroad]` and Morning Light `[Crossroad]` choices and the nine `[Crossroad] Adonna's Fortune Telling` cards. The file holds no text; the quest titles come from LOC type 18.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records                  | Row bytes |
| ------ | -------------- | ----------------- | ----- | ------------------------ | --------- |
| 1      | 1044 and later | `branchquest.bss` | 1,637 | 42 Group, 161 Branch Row | 9         |

| Layout | File              | Known            | Unknown    |
| ------ | ----------------- | ---------------- | ---------- |
| 1      | `branchquest.bss` | 1,637 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `fea0c98552bf`  |
| 3561   | Layout 1 | `fea0c98552bf`  |
| 3537   | Layout 1 | `fea0c98552bf`  |
| 3483   | Layout 1 | `fea0c98552bf`  |
| 3482   | Layout 1 | `fea0c98552bf`  |
| 3474   | Layout 1 | `fea0c98552bf`  |
| 3473   | Layout 1 | `fea0c98552bf`  |
| 3464   | Layout 1 | `fea0c98552bf`  |
| 3458   | Layout 1 | `fea0c98552bf`  |
| 3454   | Layout 1 | `fea0c98552bf`  |
| 3444   | Layout 1 | `fea0c98552bf`  |
| 3435   | Layout 1 | `fea0c98552bf`  |
| 3426   | Layout 1 | `fea0c98552bf`  |
| 3418   | Layout 1 | `fea0c98552bf`  |
| 3412   | Layout 1 | `fea0c98552bf`  |
| 3402   | Layout 1 | `fea0c98552bf`  |
| 3396   | Layout 1 | `fea0c98552bf`  |
| 3387   | Layout 1 | `fea0c98552bf`  |
| 3381   | Layout 1 | `fea0c98552bf`  |
| 3373   | Layout 1 | `fea0c98552bf`  |
| 3364   | Layout 1 | `fea0c98552bf`  |
| 3356   | Layout 1 | `fea0c98552bf`  |
| 3349   | Layout 1 | `fea0c98552bf`  |
| 3342   | Layout 1 | `fea0c98552bf`  |
| 3335   | Layout 1 | `fea0c98552bf`  |
| 3326   | Layout 1 | `fea0c98552bf`  |
| 3321   | Layout 1 | `fea0c98552bf`  |
| 3314   | Layout 1 | `fea0c98552bf`  |
| 3303   | Layout 1 | `fea0c98552bf`  |
| 3302   | Layout 1 | `fea0c98552bf`  |
| 3293   | Layout 1 | `fea0c98552bf`  |
| 3283   | Layout 1 | `fea0c98552bf`  |
| 3275   | Layout 1 | `fea0c98552bf`  |
| 3267   | Layout 1 | `fea0c98552bf`  |
| 3258   | Layout 1 | `fea0c98552bf`  |
| 3251   | Layout 1 | `fea0c98552bf`  |
| 3242   | Layout 1 | `fea0c98552bf`  |
| 3235   | Layout 1 | `fea0c98552bf`  |
| 3229   | Layout 1 | `fea0c98552bf`  |
| 3212   | Layout 1 | `fea0c98552bf`  |
| 3203   | Layout 1 | `fea0c98552bf`  |
| 3193   | Layout 1 | `fea0c98552bf`  |
| 3186   | Layout 1 | `fea0c98552bf`  |
| 3177   | Layout 1 | `fea0c98552bf`  |
| 3169   | Layout 1 | `fea0c98552bf`  |
| 3158   | Layout 1 | `fea0c98552bf`  |
| 3151   | Layout 1 | `fea0c98552bf`  |
| 3144   | Layout 1 | `fea0c98552bf`  |
| 3133   | Layout 1 | `fea0c98552bf`  |
| 3125   | Layout 1 | `fea0c98552bf`  |
| 3118   | Layout 1 | `fea0c98552bf`  |
| 3111   | Layout 1 | `fea0c98552bf`  |
| 3103   | Layout 1 | `fea0c98552bf`  |
| 3095   | Layout 1 | `fea0c98552bf`  |
| 3086   | Layout 1 | `fea0c98552bf`  |
| 3072   | Layout 1 | `fea0c98552bf`  |
| 3062   | Layout 1 | `fea0c98552bf`  |
| 3052   | Layout 1 | `fea0c98552bf`  |
| 3045   | Layout 1 | `fea0c98552bf`  |
| 3037   | Layout 1 | `fea0c98552bf`  |
| 3030   | Layout 1 | `fea0c98552bf`  |
| 3021   | Layout 1 | `fea0c98552bf`  |
| 3012   | Layout 1 | `fea0c98552bf`  |
| 3002   | Layout 1 | `fea0c98552bf`  |
| 2995   | Layout 1 | `fea0c98552bf`  |
| 2987   | Layout 1 | `fea0c98552bf`  |
| 2978   | Layout 1 | `fea0c98552bf`  |
| 2970   | Layout 1 | `fea0c98552bf`  |
| 2959   | Layout 1 | `fea0c98552bf`  |
| 2951   | Layout 1 | `fea0c98552bf`  |
| 2942   | Layout 1 | `fea0c98552bf`  |
| 2935   | Layout 1 | `fea0c98552bf`  |
| 2932   | Layout 1 | `fea0c98552bf`  |
| 2923   | Layout 1 | `fea0c98552bf`  |
| 2919   | Layout 1 | `fea0c98552bf`  |
| 2907   | Layout 1 | `fea0c98552bf`  |
| 2900   | Layout 1 | `fea0c98552bf`  |
| 2891   | Layout 1 | `fea0c98552bf`  |
| 2882   | Layout 1 | `fea0c98552bf`  |
| 2872   | Layout 1 | `fea0c98552bf`  |
| 2863   | Layout 1 | `fea0c98552bf`  |
| 2855   | Layout 1 | `fea0c98552bf`  |
| 2849   | Layout 1 | `fea0c98552bf`  |
| 2844   | Layout 1 | `fea0c98552bf`  |
| 2834   | Layout 1 | `fea0c98552bf`  |
| 2825   | Layout 1 | `fea0c98552bf`  |
| 2819   | Layout 1 | `fea0c98552bf`  |
| 2811   | Layout 1 | `fea0c98552bf`  |
| 2803   | Layout 1 | `fea0c98552bf`  |
| 2794   | Layout 1 | `fea0c98552bf`  |
| 2783   | Layout 1 | `fea0c98552bf`  |
| 2774   | Layout 1 | `fea0c98552bf`  |
| 2765   | Layout 1 | `fea0c98552bf`  |
| 2756   | Layout 1 | `fea0c98552bf`  |
| 2750   | Layout 1 | `fea0c98552bf`  |
| 2743   | Layout 1 | `fea0c98552bf`  |
| 2736   | Layout 1 | `fea0c98552bf`  |
| 2726   | Layout 1 | `fea0c98552bf`  |
| 2717   | Layout 1 | `fea0c98552bf`  |
| 2709   | Layout 1 | `fea0c98552bf`  |
| 2703   | Layout 1 | `fea0c98552bf`  |
| 2695   | Layout 1 | `fea0c98552bf`  |
| 2684   | Layout 1 | `fea0c98552bf`  |
| 2672   | Layout 1 | `fea0c98552bf`  |
| 2665   | Layout 1 | `fea0c98552bf`  |
| 2657   | Layout 1 | `fea0c98552bf`  |
| 2649   | Layout 1 | `fea0c98552bf`  |
| 2644   | Layout 1 | `fea0c98552bf`  |
| 2637   | Layout 1 | `fea0c98552bf`  |
| 2629   | Layout 1 | `fea0c98552bf`  |
| 2619   | Layout 1 | `fea0c98552bf`  |
| 2612   | Layout 1 | `fea0c98552bf`  |
| 2606   | Layout 1 | `fea0c98552bf`  |
| 2602   | Layout 1 | `fea0c98552bf`  |
| 2601   | Layout 1 | `fea0c98552bf`  |
| 2592   | Layout 1 | `fea0c98552bf`  |
| 2583   | Layout 1 | `fea0c98552bf`  |
| 2575   | Layout 1 | `fea0c98552bf`  |
| 2567   | Layout 1 | `fea0c98552bf`  |
| 2560   | Layout 1 | `fea0c98552bf`  |
| 2553   | Layout 1 | `fea0c98552bf`  |
| 2545   | Layout 1 | `fea0c98552bf`  |
| 2538   | Layout 1 | `fea0c98552bf`  |
| 2529   | Layout 1 | `fea0c98552bf`  |
| 2519   | Layout 1 | `fea0c98552bf`  |
| 2513   | Layout 1 | `fea0c98552bf`  |
| 2510   | Layout 1 | `fea0c98552bf`  |
| 2507   | Layout 1 | `fea0c98552bf`  |
| 2503   | Layout 1 | `fea0c98552bf`  |
| 2498   | Layout 1 | `fea0c98552bf`  |
| 2492   | Layout 1 | `fea0c98552bf`  |
| 2487   | Layout 1 | `fea0c98552bf`  |
| 2480   | Layout 1 | `fea0c98552bf`  |
| 2474   | Layout 1 | `fea0c98552bf`  |
| 2468   | Layout 1 | `fea0c98552bf`  |
| 2460   | Layout 1 | `fea0c98552bf`  |
| 2453   | Layout 1 | `fea0c98552bf`  |
| 2444   | Layout 1 | `fea0c98552bf`  |
| 2438   | Layout 1 | `fea0c98552bf`  |
| 2434   | Layout 1 | `fea0c98552bf`  |
| 2429   | Layout 1 | `fea0c98552bf`  |
| 2421   | Layout 1 | `fea0c98552bf`  |
| 2414   | Layout 1 | `fea0c98552bf`  |
| 2407   | Layout 1 | `fea0c98552bf`  |
| 2401   | Layout 1 | `fea0c98552bf`  |
| 2397   | Layout 1 | `fea0c98552bf`  |
| 2393   | Layout 1 | `fea0c98552bf`  |
| 2384   | Layout 1 | `fea0c98552bf`  |
| 2378   | Layout 1 | `fea0c98552bf`  |
| 2372   | Layout 1 | `fea0c98552bf`  |
| 2358   | Layout 1 | `fea0c98552bf`  |
| 2352   | Layout 1 | `fea0c98552bf`  |
| 2347   | Layout 1 | `fea0c98552bf`  |
| 2343   | Layout 1 | `fea0c98552bf`  |
| 2335   | Layout 1 | `fea0c98552bf`  |
| 2327   | Layout 1 | `fea0c98552bf`  |
| 2324   | Layout 1 | `fea0c98552bf`  |
| 2319   | Layout 1 | `fea0c98552bf`  |
| 2313   | Layout 1 | `fea0c98552bf`  |
| 2308   | Layout 1 | `fea0c98552bf`  |
| 2302   | Layout 1 | `fea0c98552bf`  |
| 2295   | Layout 1 | `fea0c98552bf`  |
| 2290   | Layout 1 | `fea0c98552bf`  |
| 2284   | Layout 1 | `fea0c98552bf`  |
| 2276   | Layout 1 | `fea0c98552bf`  |
| 2269   | Layout 1 | `fea0c98552bf`  |
| 2259   | Layout 1 | `fea0c98552bf`  |
| 2250   | Layout 1 | `fea0c98552bf`  |
| 2243   | Layout 1 | `fea0c98552bf`  |
| 2235   | Layout 1 | `fea0c98552bf`  |
| 2229   | Layout 1 | `fea0c98552bf`  |
| 2224   | Layout 1 | `fea0c98552bf`  |
| 2218   | Layout 1 | `fea0c98552bf`  |
| 2215   | Layout 1 | `fea0c98552bf`  |
| 2207   | Layout 1 | `fea0c98552bf`  |
| 2203   | Layout 1 | `fea0c98552bf`  |
| 2196   | Layout 1 | `fea0c98552bf`  |
| 2192   | Layout 1 | `fea0c98552bf`  |
| 2189   | Layout 1 | `fea0c98552bf`  |
| 2183   | Layout 1 | `fea0c98552bf`  |
| 2179   | Layout 1 | `fea0c98552bf`  |
| 2171   | Layout 1 | `fea0c98552bf`  |
| 2163   | Layout 1 | `fea0c98552bf`  |
| 2156   | Layout 1 | `fea0c98552bf`  |
| 2151   | Layout 1 | `fea0c98552bf`  |
| 2147   | Layout 1 | `fea0c98552bf`  |
| 2142   | Layout 1 | `fea0c98552bf`  |
| 2138   | Layout 1 | `fea0c98552bf`  |
| 2134   | Layout 1 | `fea0c98552bf`  |
| 2130   | Layout 1 | `fea0c98552bf`  |
| 2122   | Layout 1 | `fea0c98552bf`  |
| 2107   | Layout 1 | `fea0c98552bf`  |
| 2098   | Layout 1 | `fea0c98552bf`  |
| 2089   | Layout 1 | `fea0c98552bf`  |
| 2081   | Layout 1 | `fea0c98552bf`  |
| 2073   | Layout 1 | `fea0c98552bf`  |
| 2067   | Layout 1 | `fea0c98552bf`  |
| 2063   | Layout 1 | `fea0c98552bf`  |
| 2059   | Layout 1 | `fea0c98552bf`  |
| 2052   | Layout 1 | `fea0c98552bf`  |
| 2044   | Layout 1 | `fea0c98552bf`  |
| 2039   | Layout 1 | `fea0c98552bf`  |
| 2032   | Layout 1 | `fea0c98552bf`  |
| 2025   | Layout 1 | `fea0c98552bf`  |
| 2011   | Layout 1 | `fea0c98552bf`  |
| 2005   | Layout 1 | `fea0c98552bf`  |
| 2000   | Layout 1 | `fea0c98552bf`  |
| 1996   | Layout 1 | `fea0c98552bf`  |
| 1991   | Layout 1 | `fea0c98552bf`  |
| 1985   | Layout 1 | `fea0c98552bf`  |
| 1980   | Layout 1 | `fea0c98552bf`  |
| 1969   | Layout 1 | `fea0c98552bf`  |
| 1964   | Layout 1 | `fea0c98552bf`  |
| 1958   | Layout 1 | `fea0c98552bf`  |
| 1950   | Layout 1 | `fea0c98552bf`  |
| 1945   | Layout 1 | `fea0c98552bf`  |
| 1937   | Layout 1 | `fea0c98552bf`  |
| 1933   | Layout 1 | `fea0c98552bf`  |
| 1927   | Layout 1 | `fea0c98552bf`  |
| 1921   | Layout 1 | `fea0c98552bf`  |
| 1914   | Layout 1 | `fea0c98552bf`  |
| 1908   | Layout 1 | `fea0c98552bf`  |
| 1897   | Layout 1 | `fea0c98552bf`  |
| 1892   | Layout 1 | `fea0c98552bf`  |
| 1886   | Layout 1 | `fea0c98552bf`  |
| 1881   | Layout 1 | `fea0c98552bf`  |
| 1871   | Layout 1 | `fea0c98552bf`  |
| 1866   | Layout 1 | `fea0c98552bf`  |
| 1862   | Layout 1 | `fea0c98552bf`  |
| 1854   | Layout 1 | `fea0c98552bf`  |
| 1846   | Layout 1 | `fea0c98552bf`  |
| 1838   | Layout 1 | `fea0c98552bf`  |
| 1832   | Layout 1 | `fea0c98552bf`  |
| 1826   | Layout 1 | `fea0c98552bf`  |
| 1822   | Layout 1 | `fea0c98552bf`  |
| 1818   | Layout 1 | `fea0c98552bf`  |
| 1804   | Layout 1 | `fea0c98552bf`  |
| 1794   | Layout 1 | `fea0c98552bf`  |
| 1790   | Layout 1 | `fea0c98552bf`  |
| 1784   | Layout 1 | `fea0c98552bf`  |
| 1774   | Layout 1 | `fea0c98552bf`  |
| 1771   | Layout 1 | `fea0c98552bf`  |
| 1762   | Layout 1 | `fea0c98552bf`  |
| 1759   | Layout 1 | `fea0c98552bf`  |
| 1754   | Layout 1 | `fea0c98552bf`  |
| 1749   | Layout 1 | `fea0c98552bf`  |
| 1743   | Layout 1 | `fea0c98552bf`  |
| 1737   | Layout 1 | `fea0c98552bf`  |
| 1731   | Layout 1 | `fea0c98552bf`  |
| 1725   | Layout 1 | `fea0c98552bf`  |
| 1717   | Layout 1 | `fea0c98552bf`  |
| 1710   | Layout 1 | `fea0c98552bf`  |
| 1704   | Layout 1 | `fea0c98552bf`  |
| 1698   | Layout 1 | `fea0c98552bf`  |
| 1690   | Layout 1 | `fea0c98552bf`  |
| 1685   | Layout 1 | `fea0c98552bf`  |
| 1680   | Layout 1 | `fea0c98552bf`  |
| 1674   | Layout 1 | `fea0c98552bf`  |
| 1668   | Layout 1 | `fea0c98552bf`  |
| 1659   | Layout 1 | `fea0c98552bf`  |
| 1649   | Layout 1 | `fea0c98552bf`  |
| 1642   | Layout 1 | `fea0c98552bf`  |
| 1636   | Layout 1 | `fea0c98552bf`  |
| 1628   | Layout 1 | `fea0c98552bf`  |
| 1622   | Layout 1 | `fea0c98552bf`  |
| 1614   | Layout 1 | `fea0c98552bf`  |
| 1608   | Layout 1 | `fea0c98552bf`  |
| 1602   | Layout 1 | `fea0c98552bf`  |
| 1598   | Layout 1 | `fea0c98552bf`  |
| 1594   | Layout 1 | `fea0c98552bf`  |
| 1590   | Layout 1 | `fea0c98552bf`  |
| 1587   | Layout 1 | `fea0c98552bf`  |
| 1584   | Layout 1 | `fea0c98552bf`  |
| 1579   | Layout 1 | `fea0c98552bf`  |
| 1572   | Layout 1 | `fea0c98552bf`  |
| 1565   | Layout 1 | `fea0c98552bf`  |
| 1559   | Layout 1 | `fea0c98552bf`  |
| 1554   | Layout 1 | `fea0c98552bf`  |
| 1547   | Layout 1 | `fea0c98552bf`  |
| 1537   | Layout 1 | `fea0c98552bf`  |
| 1529   | Layout 1 | `fea0c98552bf`  |
| 1524   | Layout 1 | `fea0c98552bf`  |
| 1519   | Layout 1 | `fea0c98552bf`  |
| 1509   | Layout 1 | `fea0c98552bf`  |
| 1506   | Layout 1 | `fea0c98552bf`  |
| 1504   | Layout 1 | `fea0c98552bf`  |
| 1500   | Layout 1 | `fea0c98552bf`  |
| 1493   | Layout 1 | `fea0c98552bf`  |
| 1489   | Layout 1 | `fea0c98552bf`  |
| 1485   | Layout 1 | `fea0c98552bf`  |
| 1481   | Layout 1 | `fea0c98552bf`  |
| 1474   | Layout 1 | `fea0c98552bf`  |
| 1466   | Layout 1 | `fea0c98552bf`  |
| 1462   | Layout 1 | `fea0c98552bf`  |
| 1459   | Layout 1 | `fea0c98552bf`  |
| 1453   | Layout 1 | `fea0c98552bf`  |
| 1450   | Layout 1 | `fea0c98552bf`  |
| 1445   | Layout 1 | `fea0c98552bf`  |
| 1439   | Layout 1 | `fea0c98552bf`  |
| 1433   | Layout 1 | `fea0c98552bf`  |
| 1430   | Layout 1 | `fea0c98552bf`  |
| 1426   | Layout 1 | `fea0c98552bf`  |
| 1421   | Layout 1 | `fea0c98552bf`  |
| 1417   | Layout 1 | `fea0c98552bf`  |
| 1416   | Layout 1 | `fea0c98552bf`  |
| 1409   | Layout 1 | `fea0c98552bf`  |
| 1405   | Layout 1 | `fea0c98552bf`  |
| 1401   | Layout 1 | `fea0c98552bf`  |
| 1396   | Layout 1 | `fea0c98552bf`  |
| 1391   | Layout 1 | `fea0c98552bf`  |
| 1390   | Layout 1 | `fea0c98552bf`  |
| 1386   | Layout 1 | `fea0c98552bf`  |
| 1381   | Layout 1 | `fea0c98552bf`  |
| 1379   | Layout 1 | `fea0c98552bf`  |
| 1372   | Layout 1 | `fea0c98552bf`  |
| 1366   | Layout 1 | `fea0c98552bf`  |
| 1364   | Layout 1 | `fea0c98552bf`  |
| 1363   | Layout 1 | `fea0c98552bf`  |
| 1360   | Layout 1 | `fea0c98552bf`  |
| 1358   | Layout 1 | `fea0c98552bf`  |
| 1355   | Layout 1 | `fea0c98552bf`  |
| 1351   | Layout 1 | `fea0c98552bf`  |
| 1348   | Layout 1 | `fea0c98552bf`  |
| 1346   | Layout 1 | `fea0c98552bf`  |
| 1341   | Layout 1 | `fea0c98552bf`  |
| 1340   | Layout 1 | `fea0c98552bf`  |
| 1338   | Layout 1 | `fea0c98552bf`  |
| 1335   | Layout 1 | `fea0c98552bf`  |
| 1333   | Layout 1 | `fea0c98552bf`  |
| 1329   | Layout 1 | `fea0c98552bf`  |
| 1327   | Layout 1 | `fea0c98552bf`  |
| 1324   | Layout 1 | `fea0c98552bf`  |
| 1321   | Layout 1 | `fea0c98552bf`  |
| 1319   | Layout 1 | `fea0c98552bf`  |
| 1318   | Layout 1 | `fea0c98552bf`  |
| 1316   | Layout 1 | `fea0c98552bf`  |
| 1313   | Layout 1 | `fea0c98552bf`  |
| 1311   | Layout 1 | `fea0c98552bf`  |
| 1309   | Layout 1 | `fea0c98552bf`  |
| 1304   | Layout 1 | `fea0c98552bf`  |
| 1292   | Layout 1 | `fea0c98552bf`  |
| 1286   | Layout 1 | `fea0c98552bf`  |
| 1280   | Layout 1 | `fea0c98552bf`  |
| 1276   | Layout 1 | `fea0c98552bf`  |
| 1267   | Layout 1 | `fea0c98552bf`  |
| 1261   | Layout 1 | `fea0c98552bf`  |
| 1256   | Layout 1 | `fea0c98552bf`  |
| 1250   | Layout 1 | `fea0c98552bf`  |
| 1246   | Layout 1 | `fea0c98552bf`  |
| 1239   | Layout 1 | `fea0c98552bf`  |
| 1230   | Layout 1 | `fea0c98552bf`  |
| 1226   | Layout 1 | `fea0c98552bf`  |
| 1220   | Layout 1 | `fea0c98552bf`  |
| 1217   | Layout 1 | `fea0c98552bf`  |
| 1211   | Layout 1 | `fea0c98552bf`  |
| 1210   | Layout 1 | `fea0c98552bf`  |
| 1208   | Layout 1 | `fea0c98552bf`  |
| 1203   | Layout 1 | `fea0c98552bf`  |
| 1197   | Layout 1 | `fea0c98552bf`  |
| 1194   | Layout 1 | `fea0c98552bf`  |
| 1192   | Layout 1 | `fea0c98552bf`  |
| 1187   | Layout 1 | `fea0c98552bf`  |
| 1183   | Layout 1 | `fea0c98552bf`  |
| 1177   | Layout 1 | `fea0c98552bf`  |
| 1173   | Layout 1 | `fea0c98552bf`  |
| 1167   | Layout 1 | `fea0c98552bf`  |
| 1164   | Layout 1 | `fea0c98552bf`  |
| 1156   | Layout 1 | `fea0c98552bf`  |
| 1149   | Layout 1 | `fea0c98552bf`  |
| 1144   | Layout 1 | `fea0c98552bf`  |
| 1137   | Layout 1 | `fea0c98552bf`  |
| 1132   | Layout 1 | `fea0c98552bf`  |
| 1127   | Layout 1 | `fea0c98552bf`  |
| 1122   | Layout 1 | `fea0c98552bf`  |
| 1118   | Layout 1 | `fea0c98552bf`  |
| 1114   | Layout 1 | `fea0c98552bf`  |
| 1109   | Layout 1 | `fea0c98552bf`  |
| 1102   | Layout 1 | `fea0c98552bf`  |
| 1096   | Layout 1 | `fea0c98552bf`  |
| 1088   | Layout 1 | `fea0c98552bf`  |
| 1081   | Layout 1 | `fea0c98552bf`  |
| 1076   | Layout 1 | `fea0c98552bf`  |
| 1069   | Layout 1 | `fea0c98552bf`  |
| 1064   | Layout 1 | `fea0c98552bf`  |
| 1058   | Layout 1 | `fea0c98552bf`  |
| 1051   | Layout 1 | `fea0c98552bf`  |
| 1044   | Layout 1 | `fea0c98552bf`  |
| 1036   | No file  | `fea0c98552bf`  |
| 1026   | No file  | `fea0c98552bf`  |
| 1016   | No file  | `fea0c98552bf`  |
| 1009   | No file  | `fea0c98552bf`  |
| 1005   | No file  | `fea0c98552bf`  |
| 1000   | No file  | `fea0c98552bf`  |
| 998    | No file  | `fea0c98552bf`  |
| 990    | No file  | `fea0c98552bf`  |
| 979    | No file  | `fea0c98552bf`  |
| 972    | No file  | `fea0c98552bf`  |
| 963    | No file  | `fea0c98552bf`  |
| 955    | No file  | `fea0c98552bf`  |
| 946    | No file  | `fea0c98552bf`  |
| 938    | No file  | `fea0c98552bf`  |
| 927    | No file  | `fea0c98552bf`  |
| 911    | No file  | `fea0c98552bf`  |
| 904    | No file  | `fea0c98552bf`  |
| 899    | No file  | `fea0c98552bf`  |
| 894    | No file  | `fea0c98552bf`  |
| 885    | No file  | `fea0c98552bf`  |
| 879    | No file  | `fea0c98552bf`  |
| 872    | No file  | `fea0c98552bf`  |
| 864    | No file  | `fea0c98552bf`  |
| 855    | No file  | `fea0c98552bf`  |
| 853    | No file  | `fea0c98552bf`  |
| 845    | No file  | `fea0c98552bf`  |
| 837    | No file  | `fea0c98552bf`  |
| 829    | No file  | `fea0c98552bf`  |
| 822    | No file  | `fea0c98552bf`  |
| 814    | No file  | `fea0c98552bf`  |
| 805    | No file  | `fea0c98552bf`  |
| 794    | No file  | `fea0c98552bf`  |
| 787    | No file  | `fea0c98552bf`  |
| 780    | No file  | `fea0c98552bf`  |
| 771    | No file  | `fea0c98552bf`  |
| 760    | No file  | `fea0c98552bf`  |
| 748    | No file  | `fea0c98552bf`  |
| 741    | No file  | `fea0c98552bf`  |
| 736    | No file  | `fea0c98552bf`  |
| 731    | No file  | `fea0c98552bf`  |
| 723    | No file  | `fea0c98552bf`  |
| 711    | No file  | `fea0c98552bf`  |
| 707    | No file  | `fea0c98552bf`  |
| 697    | No file  | `fea0c98552bf`  |
| 689    | No file  | `fea0c98552bf`  |
| 683    | No file  | `fea0c98552bf`  |
| 678    | No file  | `fea0c98552bf`  |
| 670    | No file  | `fea0c98552bf`  |
| 661    | No file  | `fea0c98552bf`  |
| 656    | No file  | `fea0c98552bf`  |
| 652    | No file  | `fea0c98552bf`  |
| 643    | No file  | `fea0c98552bf`  |
| 637    | No file  | `fea0c98552bf`  |
| 630    | No file  | `fea0c98552bf`  |
| 627    | No file  | `fea0c98552bf`  |
| 621    | No file  | `fea0c98552bf`  |
| 617    | No file  | `fea0c98552bf`  |
| 615    | No file  | `fea0c98552bf`  |
| 606    | No file  | `fea0c98552bf`  |
| 599    | No file  | `fea0c98552bf`  |
| 592    | No file  | `fea0c98552bf`  |
| 586    | No file  | `fea0c98552bf`  |
| 577    | No file  | `fea0c98552bf`  |
| 569    | No file  | `fea0c98552bf`  |
| 561    | No file  | `fea0c98552bf`  |
| 554    | No file  | `fea0c98552bf`  |
| 542    | No file  | `fea0c98552bf`  |
| 532    | No file  | `fea0c98552bf`  |
| 531    | No file  | `fea0c98552bf`  |
| 526    | No file  | `fea0c98552bf`  |
| 521    | No file  | `fea0c98552bf`  |
| 517    | No file  | `fea0c98552bf`  |
| 510    | No file  | `fea0c98552bf`  |
| 508    | No file  | `fea0c98552bf`  |
| 504    | No file  | `fea0c98552bf`  |
| 497    | No file  | `fea0c98552bf`  |
| 491    | No file  | `fea0c98552bf`  |
| 485    | No file  | `fea0c98552bf`  |
| 478    | No file  | `fea0c98552bf`  |
| 472    | No file  | `fea0c98552bf`  |
| 466    | No file  | `fea0c98552bf`  |
| 457    | No file  | `fea0c98552bf`  |
| 452    | No file  | `fea0c98552bf`  |
| 449    | No file  | `fea0c98552bf`  |
| 435    | No file  | `fea0c98552bf`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the quest titles from LOC type 18, keyed by `quest_chain_id` and `quest_id` as in [`quest.dbss`](../dbss/quest_dbss.md).

All multi-byte values are little-endian.

## Layout 1

### File Layout

A header, the groups back to back, an empty PABR string table and the file trailer.

| Offset              | Type               | Field        | Notes                                                       |
| ------------------- | ------------------ | ------------ | ----------------------------------------------------------- |
| `+0x00`             | char[4]            | magic        | `PABR` (ASCII)                                              |
| `+0x04`             | u32                | group_count  | Number of branch groups                                     |
| `+0x08`             | Group[group_count] | groups       | See Group                                                   |
| `groups+0x00`       | String Table       | string_table | See String Table                                            |
| `string_table+0x00` | u32                | table_start  | File offset of the string table's `string_count`, where the groups end |
| `string_table+0x04` | u32                | zero         | Observed `0`                                                |

### Group (variable: 4 bytes + rows)

| Offset  | Type                     | Field     | Notes                                                    |
| ------- | ------------------------ | --------- | -------------------------------------------------------- |
| `+0x00` | u32                      | row_count | Number of following rows; `3` to `5` on client 3474      |
| `+0x04` | Branch Row[row_count]    | rows      | See Branch Row                                           |

### Branch Row (9 bytes)

| Offset  | Type | Field          | Notes                                                                 |
| ------- | ---- | -------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | group_key      | The branch group's key; the same in every row of a group, unique per group |
| `+0x04` | u16  | quest_chain_id | LOC type 18 `str_id1`; combines with `quest_id` to form the quest key |
| `+0x06` | u16  | quest_id       | LOC type 18 `str_id2`                                                 |
| `+0x08` | u8   | is_root_quest  | The quest's place in the branch, `0`, `1` or `2`; see Branch Roles    |

Derived packed quest ID, as in [`quest.dbss`](../dbss/quest_dbss.md):

```text
packed_quest_id = (quest_id << 16) | quest_chain_id
```

### String Table (variable: 4 bytes + strings)

The counted PABR string table of [`newquest.bss`](newquest_bss.md), here with no strings.

| Offset  | Type               | Field        | Notes        |
| ------- | ------------------ | ------------ | ------------ |
| `+0x00` | u32                | string_count | Observed `0` |
| `+0x04` | pstr[string_count] | strings      | Empty        |

## Branch Roles

Every group on client 3474 has one row with `is_root_quest = 0`, one with `2`, and one to three with `1`. The rows are not sorted by role: the `0` row comes first in some groups and after the `1` rows in others.

| Value | Role | Evidence |
| ----- | ---- | -------- |
| `0` | The quest whose completion opens the crossroad | Each `1` quest's accept condition in `quest.dbss` is `clearquest` of this quest. The crossroad window script `panel_window_questbranch` opens its choice after the same quests (`isClearedQuestList`: Mediah 21403 / 6, Blackstar 3408 / 8, the Adonna cards 9022 / 1 to 9) |
| `1` | A crossroad choice | The quest titles carry `[Crossroad]`, and each one's accept condition rules out the other choices of the group (`!progressquest` / `!clearquest`). `panel_window_questbranch` starts the same quests (`startGroupNo`, `startQuestNo`: 21404 / 1 and 21501 / 1 for Mediah) |
| `2` | A later quest of the same story | On 26 of 42 groups its accept condition names the end of the group's branches (`clearQuest(21131,2);<or>clearQuest(21132,2);` for 21130 / 5 `[Serendia] A Friendly Face`); see Open Questions for the rest |

Example, group key 39:

| `is_root_quest` | Quest | Title |
| --------------- | ----- | ----- |
| `0` | 21130 / 4 | `[Serendia] Jarette's Guest` |
| `1` | 21131 / 1 | `[Serendia] [Crossroad] Mine Imp Subjugation` |
| `1` | 21132 / 1 | `[Serendia] [Crossroad] Negotiation with the Imp Boss` |
| `2` | 21130 / 5 | `[Serendia] A Friendly Face` |

## Field Names

The `QuestBranch` sheet of the version 1784 server datasheets names the columns `QuestBranchGroupKey` (`group_key`), `QuestBranchKey` (the quest as `chain,quest`, split into `quest_chain_id` and `quest_id`) and `isRootQuest` (`is_root_quest`). Its developer comment calls `isRootQuest` the parent/child setting of the quests bundled into one branch. On client 3474, 59 of 59 shared rows (17 shared groups) carry the same group key and `isRootQuest`; the sheet's groups 1, 4 and 7 are not in the live file, and groups 24 to 51 are newer than the sheet. The sheet's fourth column, `ContentsGroupKey`, is not compiled into the file.

## Notes

- The file is `1,637` bytes on client 3474 (`717` bytes with 19 groups on client 1784, the same layout).
- The groups are not in key order (10, 2, 11, 3, 5, ...), and keys skip numbers (no 1, 4, 7, 17, 22, 23, 28 to 30).
- Quest 9024 / 1 `Wanderer's Star` is the `2` row of all nine Adonna card groups (keys 10 to 19).
- With the `_ContentsGroup_BranchQuestCountCheck` option on, `panel_window_questbranch` shows a number on each choice from `ToClient_GetBranchQuestProgressAndClearedCount(groupNo, questNo)`, called with the choice's start quest (a `1` row).

## Open Questions

### What Does `is_root_quest` 2 Mark?

On client 3474, on 26 of 42 groups the `2` quest's accept condition names the group's branches: 25 with one quest of each branch joined by `<or>`, and Adonna key 10 with its one choice 9023 / 1. On the other 16 it needs one fixed earlier quest: the six Blackstar groups (`[Blackstar Weapon] Blackstar Weapon Piece` 3408 / 14 needs `clearquest(3408,13);`), the Mediah group (21411 / 14 `[Mediah] Apocalyptic Prophecy` needs 21411 / 13), the Sage group (368 / 28 needs 368 / 27, while the `0` quest 368 / 29 needs 368 / 24), and eight of the nine Adonna groups, whose `2` quest 9024 / 1 needs the `1` quest of key 10 only. What the client or server does with this quest is not confirmed; no Lua reads the rows of this file directly.
