# `uigrowthpasslayout.bss` Format

## Purpose

The quest grid of each Growth Pass category: a column and row count per [`growthpasscategory.dbss`](../dbss/growthpasscategory_dbss.md) key, then one cell per grid position that is blank, a quest, or a piece of the line that links the quests. `panel_window_growthpass_1.luac` builds the window from it through `ToClient_getGrowthPassLayoutWrapper(categoryKey)`, `getColCount()`, `getRowCount()` and `getCellObjectWrapper(row, col)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records            | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------------------ | --------- |
| 1      | 1717 and later | `uigrowthpasslayout.bss` | 3,398 | 5 Layout, 553 Cell | 6         |

| Layout | File                     | Known            | Unknown    |
| ------ | ------------------------ | ---------------- | ---------- |
| 1      | `uigrowthpasslayout.bss` | 3,398 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `8119e8e96a99`  |
| 3561   | Layout 1 | `8119e8e96a99`  |
| 3537   | Layout 1 | `8119e8e96a99`  |
| 3483   | Layout 1 | `8119e8e96a99`  |
| 3482   | Layout 1 | `8119e8e96a99`  |
| 3474   | Layout 1 | `8119e8e96a99`  |
| 3473   | Layout 1 | `8119e8e96a99`  |
| 3464   | Layout 1 | `8119e8e96a99`  |
| 3458   | Layout 1 | `8119e8e96a99`  |
| 3454   | Layout 1 | `8119e8e96a99`  |
| 3444   | Layout 1 | `8119e8e96a99`  |
| 3435   | Layout 1 | `8119e8e96a99`  |
| 3426   | Layout 1 | `8119e8e96a99`  |
| 3418   | Layout 1 | `8119e8e96a99`  |
| 3412   | Layout 1 | `8119e8e96a99`  |
| 3402   | Layout 1 | `8119e8e96a99`  |
| 3396   | Layout 1 | `8119e8e96a99`  |
| 3387   | Layout 1 | `8119e8e96a99`  |
| 3381   | Layout 1 | `8119e8e96a99`  |
| 3373   | Layout 1 | `8119e8e96a99`  |
| 3364   | Layout 1 | `8119e8e96a99`  |
| 3356   | Layout 1 | `8119e8e96a99`  |
| 3349   | Layout 1 | `8119e8e96a99`  |
| 3342   | Layout 1 | `8119e8e96a99`  |
| 3335   | Layout 1 | `8119e8e96a99`  |
| 3326   | Layout 1 | `8119e8e96a99`  |
| 3321   | Layout 1 | `8119e8e96a99`  |
| 3314   | Layout 1 | `8119e8e96a99`  |
| 3303   | Layout 1 | `8119e8e96a99`  |
| 3302   | Layout 1 | `8119e8e96a99`  |
| 3293   | Layout 1 | `8119e8e96a99`  |
| 3283   | Layout 1 | `8119e8e96a99`  |
| 3275   | Layout 1 | `8119e8e96a99`  |
| 3267   | Layout 1 | `8119e8e96a99`  |
| 3258   | Layout 1 | `8119e8e96a99`  |
| 3251   | Layout 1 | `8119e8e96a99`  |
| 3242   | Layout 1 | `8119e8e96a99`  |
| 3235   | Layout 1 | `8119e8e96a99`  |
| 3229   | Layout 1 | `8119e8e96a99`  |
| 3212   | Layout 1 | `8119e8e96a99`  |
| 3203   | Layout 1 | `8119e8e96a99`  |
| 3193   | Layout 1 | `8119e8e96a99`  |
| 3186   | Layout 1 | `8119e8e96a99`  |
| 3177   | Layout 1 | `8119e8e96a99`  |
| 3169   | Layout 1 | `8119e8e96a99`  |
| 3158   | Layout 1 | `8119e8e96a99`  |
| 3151   | Layout 1 | `8119e8e96a99`  |
| 3144   | Layout 1 | `8119e8e96a99`  |
| 3133   | Layout 1 | `8119e8e96a99`  |
| 3125   | Layout 1 | `8119e8e96a99`  |
| 3118   | Layout 1 | `8119e8e96a99`  |
| 3111   | Layout 1 | `8119e8e96a99`  |
| 3103   | Layout 1 | `8119e8e96a99`  |
| 3095   | Layout 1 | `8119e8e96a99`  |
| 3086   | Layout 1 | `8119e8e96a99`  |
| 3072   | Layout 1 | `8119e8e96a99`  |
| 3062   | Layout 1 | `8119e8e96a99`  |
| 3052   | Layout 1 | `8119e8e96a99`  |
| 3045   | Layout 1 | `8119e8e96a99`  |
| 3037   | Layout 1 | `8119e8e96a99`  |
| 3030   | Layout 1 | `8119e8e96a99`  |
| 3021   | Layout 1 | `8119e8e96a99`  |
| 3012   | Layout 1 | `8119e8e96a99`  |
| 3002   | Layout 1 | `8119e8e96a99`  |
| 2995   | Layout 1 | `8119e8e96a99`  |
| 2987   | Layout 1 | `8119e8e96a99`  |
| 2978   | Layout 1 | `8119e8e96a99`  |
| 2970   | Layout 1 | `8119e8e96a99`  |
| 2959   | Layout 1 | `8119e8e96a99`  |
| 2951   | Layout 1 | `8119e8e96a99`  |
| 2942   | Layout 1 | `8119e8e96a99`  |
| 2935   | Layout 1 | `8119e8e96a99`  |
| 2932   | Layout 1 | `8119e8e96a99`  |
| 2923   | Layout 1 | `8119e8e96a99`  |
| 2919   | Layout 1 | `8119e8e96a99`  |
| 2907   | Layout 1 | `8119e8e96a99`  |
| 2900   | Layout 1 | `8119e8e96a99`  |
| 2891   | Layout 1 | `8119e8e96a99`  |
| 2882   | Layout 1 | `8119e8e96a99`  |
| 2872   | Layout 1 | `8119e8e96a99`  |
| 2863   | Layout 1 | `8119e8e96a99`  |
| 2855   | Layout 1 | `8119e8e96a99`  |
| 2849   | Layout 1 | `8119e8e96a99`  |
| 2844   | Layout 1 | `8119e8e96a99`  |
| 2834   | Layout 1 | `8119e8e96a99`  |
| 2825   | Layout 1 | `8119e8e96a99`  |
| 2819   | Layout 1 | `8119e8e96a99`  |
| 2811   | Layout 1 | `8119e8e96a99`  |
| 2803   | Layout 1 | `8119e8e96a99`  |
| 2794   | Layout 1 | `8119e8e96a99`  |
| 2783   | Layout 1 | `8119e8e96a99`  |
| 2774   | Layout 1 | `8119e8e96a99`  |
| 2765   | Layout 1 | `8119e8e96a99`  |
| 2756   | Layout 1 | `8119e8e96a99`  |
| 2750   | Layout 1 | `8119e8e96a99`  |
| 2743   | Layout 1 | `8119e8e96a99`  |
| 2736   | Layout 1 | `8119e8e96a99`  |
| 2726   | Layout 1 | `8119e8e96a99`  |
| 2717   | Layout 1 | `8119e8e96a99`  |
| 2709   | Layout 1 | `8119e8e96a99`  |
| 2703   | Layout 1 | `8119e8e96a99`  |
| 2695   | Layout 1 | `8119e8e96a99`  |
| 2684   | Layout 1 | `8119e8e96a99`  |
| 2672   | Layout 1 | `8119e8e96a99`  |
| 2665   | Layout 1 | `8119e8e96a99`  |
| 2657   | Layout 1 | `8119e8e96a99`  |
| 2649   | Layout 1 | `8119e8e96a99`  |
| 2644   | Layout 1 | `8119e8e96a99`  |
| 2637   | Layout 1 | `8119e8e96a99`  |
| 2629   | Layout 1 | `8119e8e96a99`  |
| 2619   | Layout 1 | `8119e8e96a99`  |
| 2612   | Layout 1 | `8119e8e96a99`  |
| 2606   | Layout 1 | `8119e8e96a99`  |
| 2602   | Layout 1 | `8119e8e96a99`  |
| 2601   | Layout 1 | `8119e8e96a99`  |
| 2592   | Layout 1 | `8119e8e96a99`  |
| 2583   | Layout 1 | `8119e8e96a99`  |
| 2575   | Layout 1 | `8119e8e96a99`  |
| 2567   | Layout 1 | `8119e8e96a99`  |
| 2560   | Layout 1 | `8119e8e96a99`  |
| 2553   | Layout 1 | `8119e8e96a99`  |
| 2545   | Layout 1 | `8119e8e96a99`  |
| 2538   | Layout 1 | `8119e8e96a99`  |
| 2529   | Layout 1 | `8119e8e96a99`  |
| 2519   | Layout 1 | `8119e8e96a99`  |
| 2513   | Layout 1 | `8119e8e96a99`  |
| 2510   | Layout 1 | `8119e8e96a99`  |
| 2507   | Layout 1 | `8119e8e96a99`  |
| 2503   | Layout 1 | `8119e8e96a99`  |
| 2498   | Layout 1 | `8119e8e96a99`  |
| 2492   | Layout 1 | `8119e8e96a99`  |
| 2487   | Layout 1 | `8119e8e96a99`  |
| 2480   | Layout 1 | `8119e8e96a99`  |
| 2474   | Layout 1 | `8119e8e96a99`  |
| 2468   | Layout 1 | `8119e8e96a99`  |
| 2460   | Layout 1 | `8119e8e96a99`  |
| 2453   | Layout 1 | `8119e8e96a99`  |
| 2444   | Layout 1 | `8119e8e96a99`  |
| 2438   | Layout 1 | `8119e8e96a99`  |
| 2434   | Layout 1 | `8119e8e96a99`  |
| 2429   | Layout 1 | `8119e8e96a99`  |
| 2421   | Layout 1 | `8119e8e96a99`  |
| 2414   | Layout 1 | `8119e8e96a99`  |
| 2407   | Layout 1 | `8119e8e96a99`  |
| 2401   | Layout 1 | `8119e8e96a99`  |
| 2397   | Layout 1 | `8119e8e96a99`  |
| 2393   | Layout 1 | `8119e8e96a99`  |
| 2384   | Layout 1 | `8119e8e96a99`  |
| 2378   | Layout 1 | `8119e8e96a99`  |
| 2372   | Layout 1 | `8119e8e96a99`  |
| 2358   | Layout 1 | `8119e8e96a99`  |
| 2352   | Layout 1 | `8119e8e96a99`  |
| 2347   | Layout 1 | `8119e8e96a99`  |
| 2343   | Layout 1 | `8119e8e96a99`  |
| 2335   | Layout 1 | `8119e8e96a99`  |
| 2327   | Layout 1 | `8119e8e96a99`  |
| 2324   | Layout 1 | `8119e8e96a99`  |
| 2319   | Layout 1 | `8119e8e96a99`  |
| 2313   | Layout 1 | `8119e8e96a99`  |
| 2308   | Layout 1 | `8119e8e96a99`  |
| 2302   | Layout 1 | `8119e8e96a99`  |
| 2295   | Layout 1 | `8119e8e96a99`  |
| 2290   | Layout 1 | `8119e8e96a99`  |
| 2284   | Layout 1 | `8119e8e96a99`  |
| 2276   | Layout 1 | `8119e8e96a99`  |
| 2269   | Layout 1 | `8119e8e96a99`  |
| 2259   | Layout 1 | `8119e8e96a99`  |
| 2250   | Layout 1 | `8119e8e96a99`  |
| 2243   | Layout 1 | `8119e8e96a99`  |
| 2235   | Layout 1 | `8119e8e96a99`  |
| 2229   | Layout 1 | `8119e8e96a99`  |
| 2224   | Layout 1 | `8119e8e96a99`  |
| 2218   | Layout 1 | `8119e8e96a99`  |
| 2215   | Layout 1 | `8119e8e96a99`  |
| 2207   | Layout 1 | `8119e8e96a99`  |
| 2203   | Layout 1 | `8119e8e96a99`  |
| 2196   | Layout 1 | `8119e8e96a99`  |
| 2192   | Layout 1 | `8119e8e96a99`  |
| 2189   | Layout 1 | `8119e8e96a99`  |
| 2183   | Layout 1 | `8119e8e96a99`  |
| 2179   | Layout 1 | `8119e8e96a99`  |
| 2171   | Layout 1 | `8119e8e96a99`  |
| 2163   | Layout 1 | `8119e8e96a99`  |
| 2156   | Layout 1 | `8119e8e96a99`  |
| 2151   | Layout 1 | `8119e8e96a99`  |
| 2147   | Layout 1 | `8119e8e96a99`  |
| 2142   | Layout 1 | `8119e8e96a99`  |
| 2138   | Layout 1 | `8119e8e96a99`  |
| 2134   | Layout 1 | `8119e8e96a99`  |
| 2130   | Layout 1 | `8119e8e96a99`  |
| 2122   | Layout 1 | `8119e8e96a99`  |
| 2107   | Layout 1 | `8119e8e96a99`  |
| 2098   | Layout 1 | `8119e8e96a99`  |
| 2089   | Layout 1 | `8119e8e96a99`  |
| 2081   | Layout 1 | `8119e8e96a99`  |
| 2073   | Layout 1 | `8119e8e96a99`  |
| 2067   | Layout 1 | `8119e8e96a99`  |
| 2063   | Layout 1 | `8119e8e96a99`  |
| 2059   | Layout 1 | `8119e8e96a99`  |
| 2052   | Layout 1 | `8119e8e96a99`  |
| 2044   | Layout 1 | `8119e8e96a99`  |
| 2039   | Layout 1 | `8119e8e96a99`  |
| 2032   | Layout 1 | `8119e8e96a99`  |
| 2025   | Layout 1 | `8119e8e96a99`  |
| 2011   | Layout 1 | `8119e8e96a99`  |
| 2005   | Layout 1 | `8119e8e96a99`  |
| 2000   | Layout 1 | `8119e8e96a99`  |
| 1996   | Layout 1 | `8119e8e96a99`  |
| 1991   | Layout 1 | `8119e8e96a99`  |
| 1985   | Layout 1 | `8119e8e96a99`  |
| 1980   | Layout 1 | `8119e8e96a99`  |
| 1969   | Layout 1 | `8119e8e96a99`  |
| 1964   | Layout 1 | `8119e8e96a99`  |
| 1958   | Layout 1 | `8119e8e96a99`  |
| 1950   | Layout 1 | `8119e8e96a99`  |
| 1945   | Layout 1 | `8119e8e96a99`  |
| 1937   | Layout 1 | `8119e8e96a99`  |
| 1933   | Layout 1 | `8119e8e96a99`  |
| 1927   | Layout 1 | `8119e8e96a99`  |
| 1921   | Layout 1 | `8119e8e96a99`  |
| 1914   | Layout 1 | `8119e8e96a99`  |
| 1908   | Layout 1 | `8119e8e96a99`  |
| 1897   | Layout 1 | `8119e8e96a99`  |
| 1892   | Layout 1 | `8119e8e96a99`  |
| 1886   | Layout 1 | `8119e8e96a99`  |
| 1881   | Layout 1 | `8119e8e96a99`  |
| 1871   | Layout 1 | `8119e8e96a99`  |
| 1866   | Layout 1 | `8119e8e96a99`  |
| 1862   | Layout 1 | `8119e8e96a99`  |
| 1854   | Layout 1 | `8119e8e96a99`  |
| 1846   | Layout 1 | `8119e8e96a99`  |
| 1838   | Layout 1 | `8119e8e96a99`  |
| 1832   | Layout 1 | `8119e8e96a99`  |
| 1826   | Layout 1 | `8119e8e96a99`  |
| 1822   | Layout 1 | `8119e8e96a99`  |
| 1818   | Layout 1 | `8119e8e96a99`  |
| 1804   | Layout 1 | `8119e8e96a99`  |
| 1794   | Layout 1 | `8119e8e96a99`  |
| 1790   | Layout 1 | `8119e8e96a99`  |
| 1784   | Layout 1 | `8119e8e96a99`  |
| 1774   | Layout 1 | `8119e8e96a99`  |
| 1771   | Layout 1 | `8119e8e96a99`  |
| 1762   | Layout 1 | `8119e8e96a99`  |
| 1759   | Layout 1 | `8119e8e96a99`  |
| 1754   | Layout 1 | `8119e8e96a99`  |
| 1749   | Layout 1 | `8119e8e96a99`  |
| 1743   | Layout 1 | `8119e8e96a99`  |
| 1737   | Layout 1 | `8119e8e96a99`  |
| 1731   | Layout 1 | `8119e8e96a99`  |
| 1725   | Layout 1 | `8119e8e96a99`  |
| 1717   | Layout 1 | `8119e8e96a99`  |
| 1710   | No file  | `8119e8e96a99`  |
| 1704   | No file  | `8119e8e96a99`  |
| 1698   | No file  | `8119e8e96a99`  |
| 1690   | No file  | `8119e8e96a99`  |
| 1685   | No file  | `8119e8e96a99`  |
| 1680   | No file  | `8119e8e96a99`  |
| 1674   | No file  | `8119e8e96a99`  |
| 1668   | No file  | `8119e8e96a99`  |
| 1659   | No file  | `8119e8e96a99`  |
| 1649   | No file  | `8119e8e96a99`  |
| 1642   | No file  | `8119e8e96a99`  |
| 1636   | No file  | `8119e8e96a99`  |
| 1628   | No file  | `8119e8e96a99`  |
| 1622   | No file  | `8119e8e96a99`  |
| 1614   | No file  | `8119e8e96a99`  |
| 1608   | No file  | `8119e8e96a99`  |
| 1602   | No file  | `8119e8e96a99`  |
| 1598   | No file  | `8119e8e96a99`  |
| 1594   | No file  | `8119e8e96a99`  |
| 1590   | No file  | `8119e8e96a99`  |
| 1587   | No file  | `8119e8e96a99`  |
| 1584   | No file  | `8119e8e96a99`  |
| 1579   | No file  | `8119e8e96a99`  |
| 1572   | No file  | `8119e8e96a99`  |
| 1565   | No file  | `8119e8e96a99`  |
| 1559   | No file  | `8119e8e96a99`  |
| 1554   | No file  | `8119e8e96a99`  |
| 1547   | No file  | `8119e8e96a99`  |
| 1537   | No file  | `8119e8e96a99`  |
| 1529   | No file  | `8119e8e96a99`  |
| 1524   | No file  | `8119e8e96a99`  |
| 1519   | No file  | `8119e8e96a99`  |
| 1509   | No file  | `8119e8e96a99`  |
| 1506   | No file  | `8119e8e96a99`  |
| 1504   | No file  | `8119e8e96a99`  |
| 1500   | No file  | `8119e8e96a99`  |
| 1493   | No file  | `8119e8e96a99`  |
| 1489   | No file  | `8119e8e96a99`  |
| 1485   | No file  | `8119e8e96a99`  |
| 1481   | No file  | `8119e8e96a99`  |
| 1474   | No file  | `8119e8e96a99`  |
| 1466   | No file  | `8119e8e96a99`  |
| 1462   | No file  | `8119e8e96a99`  |
| 1459   | No file  | `8119e8e96a99`  |
| 1453   | No file  | `8119e8e96a99`  |
| 1450   | No file  | `8119e8e96a99`  |
| 1445   | No file  | `8119e8e96a99`  |
| 1439   | No file  | `8119e8e96a99`  |
| 1433   | No file  | `8119e8e96a99`  |
| 1430   | No file  | `8119e8e96a99`  |
| 1426   | No file  | `8119e8e96a99`  |
| 1421   | No file  | `8119e8e96a99`  |
| 1417   | No file  | `8119e8e96a99`  |
| 1416   | No file  | `8119e8e96a99`  |
| 1409   | No file  | `8119e8e96a99`  |
| 1405   | No file  | `8119e8e96a99`  |
| 1401   | No file  | `8119e8e96a99`  |
| 1396   | No file  | `8119e8e96a99`  |
| 1391   | No file  | `8119e8e96a99`  |
| 1390   | No file  | `8119e8e96a99`  |
| 1386   | No file  | `8119e8e96a99`  |
| 1381   | No file  | `8119e8e96a99`  |
| 1379   | No file  | `8119e8e96a99`  |
| 1372   | No file  | `8119e8e96a99`  |
| 1366   | No file  | `8119e8e96a99`  |
| 1364   | No file  | `8119e8e96a99`  |
| 1363   | No file  | `8119e8e96a99`  |
| 1360   | No file  | `8119e8e96a99`  |
| 1358   | No file  | `8119e8e96a99`  |
| 1355   | No file  | `8119e8e96a99`  |
| 1351   | No file  | `8119e8e96a99`  |
| 1348   | No file  | `8119e8e96a99`  |
| 1346   | No file  | `8119e8e96a99`  |
| 1341   | No file  | `8119e8e96a99`  |
| 1340   | No file  | `8119e8e96a99`  |
| 1338   | No file  | `8119e8e96a99`  |
| 1335   | No file  | `8119e8e96a99`  |
| 1333   | No file  | `8119e8e96a99`  |
| 1329   | No file  | `8119e8e96a99`  |
| 1327   | No file  | `8119e8e96a99`  |
| 1324   | No file  | `8119e8e96a99`  |
| 1321   | No file  | `8119e8e96a99`  |
| 1319   | No file  | `8119e8e96a99`  |
| 1318   | No file  | `8119e8e96a99`  |
| 1316   | No file  | `8119e8e96a99`  |
| 1313   | No file  | `8119e8e96a99`  |
| 1311   | No file  | `8119e8e96a99`  |
| 1309   | No file  | `8119e8e96a99`  |
| 1304   | No file  | `8119e8e96a99`  |
| 1292   | No file  | `8119e8e96a99`  |
| 1286   | No file  | `8119e8e96a99`  |
| 1280   | No file  | `8119e8e96a99`  |
| 1276   | No file  | `8119e8e96a99`  |
| 1267   | No file  | `8119e8e96a99`  |
| 1261   | No file  | `8119e8e96a99`  |
| 1256   | No file  | `8119e8e96a99`  |
| 1250   | No file  | `8119e8e96a99`  |
| 1246   | No file  | `8119e8e96a99`  |
| 1239   | No file  | `8119e8e96a99`  |
| 1230   | No file  | `8119e8e96a99`  |
| 1226   | No file  | `8119e8e96a99`  |
| 1220   | No file  | `8119e8e96a99`  |
| 1217   | No file  | `8119e8e96a99`  |
| 1211   | No file  | `8119e8e96a99`  |
| 1210   | No file  | `8119e8e96a99`  |
| 1208   | No file  | `8119e8e96a99`  |
| 1203   | No file  | `8119e8e96a99`  |
| 1197   | No file  | `8119e8e96a99`  |
| 1194   | No file  | `8119e8e96a99`  |
| 1192   | No file  | `8119e8e96a99`  |
| 1187   | No file  | `8119e8e96a99`  |
| 1183   | No file  | `8119e8e96a99`  |
| 1177   | No file  | `8119e8e96a99`  |
| 1173   | No file  | `8119e8e96a99`  |
| 1167   | No file  | `8119e8e96a99`  |
| 1164   | No file  | `8119e8e96a99`  |
| 1156   | No file  | `8119e8e96a99`  |
| 1149   | No file  | `8119e8e96a99`  |
| 1144   | No file  | `8119e8e96a99`  |
| 1137   | No file  | `8119e8e96a99`  |
| 1132   | No file  | `8119e8e96a99`  |
| 1127   | No file  | `8119e8e96a99`  |
| 1122   | No file  | `8119e8e96a99`  |
| 1118   | No file  | `8119e8e96a99`  |
| 1114   | No file  | `8119e8e96a99`  |
| 1109   | No file  | `8119e8e96a99`  |
| 1102   | No file  | `8119e8e96a99`  |
| 1096   | No file  | `8119e8e96a99`  |
| 1088   | No file  | `8119e8e96a99`  |
| 1081   | No file  | `8119e8e96a99`  |
| 1076   | No file  | `8119e8e96a99`  |
| 1069   | No file  | `8119e8e96a99`  |
| 1064   | No file  | `8119e8e96a99`  |
| 1058   | No file  | `8119e8e96a99`  |
| 1051   | No file  | `8119e8e96a99`  |
| 1044   | No file  | `8119e8e96a99`  |
| 1036   | No file  | `8119e8e96a99`  |
| 1026   | No file  | `8119e8e96a99`  |
| 1016   | No file  | `8119e8e96a99`  |
| 1009   | No file  | `8119e8e96a99`  |
| 1005   | No file  | `8119e8e96a99`  |
| 1000   | No file  | `8119e8e96a99`  |
| 998    | No file  | `8119e8e96a99`  |
| 990    | No file  | `8119e8e96a99`  |
| 979    | No file  | `8119e8e96a99`  |
| 972    | No file  | `8119e8e96a99`  |
| 963    | No file  | `8119e8e96a99`  |
| 955    | No file  | `8119e8e96a99`  |
| 946    | No file  | `8119e8e96a99`  |
| 938    | No file  | `8119e8e96a99`  |
| 927    | No file  | `8119e8e96a99`  |
| 911    | No file  | `8119e8e96a99`  |
| 904    | No file  | `8119e8e96a99`  |
| 899    | No file  | `8119e8e96a99`  |
| 894    | No file  | `8119e8e96a99`  |
| 885    | No file  | `8119e8e96a99`  |
| 879    | No file  | `8119e8e96a99`  |
| 872    | No file  | `8119e8e96a99`  |
| 864    | No file  | `8119e8e96a99`  |
| 855    | No file  | `8119e8e96a99`  |
| 853    | No file  | `8119e8e96a99`  |
| 845    | No file  | `8119e8e96a99`  |
| 837    | No file  | `8119e8e96a99`  |
| 829    | No file  | `8119e8e96a99`  |
| 822    | No file  | `8119e8e96a99`  |
| 814    | No file  | `8119e8e96a99`  |
| 805    | No file  | `8119e8e96a99`  |
| 794    | No file  | `8119e8e96a99`  |
| 787    | No file  | `8119e8e96a99`  |
| 780    | No file  | `8119e8e96a99`  |
| 771    | No file  | `8119e8e96a99`  |
| 760    | No file  | `8119e8e96a99`  |
| 748    | No file  | `8119e8e96a99`  |
| 741    | No file  | `8119e8e96a99`  |
| 736    | No file  | `8119e8e96a99`  |
| 731    | No file  | `8119e8e96a99`  |
| 723    | No file  | `8119e8e96a99`  |
| 711    | No file  | `8119e8e96a99`  |
| 707    | No file  | `8119e8e96a99`  |
| 697    | No file  | `8119e8e96a99`  |
| 689    | No file  | `8119e8e96a99`  |
| 683    | No file  | `8119e8e96a99`  |
| 678    | No file  | `8119e8e96a99`  |
| 670    | No file  | `8119e8e96a99`  |
| 661    | No file  | `8119e8e96a99`  |
| 656    | No file  | `8119e8e96a99`  |
| 652    | No file  | `8119e8e96a99`  |
| 643    | No file  | `8119e8e96a99`  |
| 637    | No file  | `8119e8e96a99`  |
| 630    | No file  | `8119e8e96a99`  |
| 627    | No file  | `8119e8e96a99`  |
| 621    | No file  | `8119e8e96a99`  |
| 617    | No file  | `8119e8e96a99`  |
| 615    | No file  | `8119e8e96a99`  |
| 606    | No file  | `8119e8e96a99`  |
| 599    | No file  | `8119e8e96a99`  |
| 592    | No file  | `8119e8e96a99`  |
| 586    | No file  | `8119e8e96a99`  |
| 577    | No file  | `8119e8e96a99`  |
| 569    | No file  | `8119e8e96a99`  |
| 561    | No file  | `8119e8e96a99`  |
| 554    | No file  | `8119e8e96a99`  |
| 542    | No file  | `8119e8e96a99`  |
| 532    | No file  | `8119e8e96a99`  |
| 531    | No file  | `8119e8e96a99`  |
| 526    | No file  | `8119e8e96a99`  |
| 521    | No file  | `8119e8e96a99`  |
| 517    | No file  | `8119e8e96a99`  |
| 510    | No file  | `8119e8e96a99`  |
| 508    | No file  | `8119e8e96a99`  |
| 504    | No file  | `8119e8e96a99`  |
| 497    | No file  | `8119e8e96a99`  |
| 491    | No file  | `8119e8e96a99`  |
| 485    | No file  | `8119e8e96a99`  |
| 478    | No file  | `8119e8e96a99`  |
| 472    | No file  | `8119e8e96a99`  |
| 466    | No file  | `8119e8e96a99`  |
| 457    | No file  | `8119e8e96a99`  |
| 452    | No file  | `8119e8e96a99`  |
| 449    | No file  | `8119e8e96a99`  |
| 435    | No file  | `8119e8e96a99`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                                                 |
| ------------------------ | -------- | -------------------------------------------------------------------- |
| [`growthpasslinkdata.bss`](growthpasslinkdata_bss.md) | Optional | The guide links of each quest cell, keyed by its `quest_chain_id` and `quest_id`; the view lists every service type's addresses once in a Links column |

Every quest key of `growthpasslinkdata.bss` is a quest cell of this file
(37 of 37 on client 3482). Without the file the Links column stays empty.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type                 | Field        | Notes                                              |
| ------------------- | -------------------- | ------------ | -------------------------------------------------- |
| `+0x00`             | char[4]              | magic        | ASCII `PABR`                                       |
| `+0x04`             | u32                  | layout_count | `2` on client 3464                                 |
| `+0x08`             | Layout[layout_count] | layouts      | See Layout; back to back                           |
| `layouts+0x00`      | String Table         | string_table | The PABR string table, here with no strings        |
| `string_table+0x00` | u32                  | table_start  | Offset of the string table, where the grids end    |
| `string_table+0x04` | u32                  | zero         | Always `0`                                         |

### Layout (variable: 12 bytes + cells)

| Offset  | Type        | Field        | Notes                                                  |
| ------- | ----------- | ------------ | ------------------------------------------------------ |
| `+0x00` | u32         | category_key | `growthpasscategory.dbss` key                          |
| `+0x04` | u32         | col_count    | `7` on both layouts                                    |
| `+0x08` | u32         | row_count    | `27` (category 7), `13` (category 9) on client 3464   |
| `+0x0C` | Cell[row_count][col_count] | cells | `row_count * col_count` cells, row by row; the layout ends after the last cell |

### Cell (6 bytes)

| Offset  | Type | Field          | Notes                                                        |
| ------- | ---- | -------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | quest_chain_id | `getQuestGroup()`; `0` on every cell that is not a quest     |
| `+0x02` | u16  | quest_id       | `getQuestId()`; `0` on every cell that is not a quest        |
| `+0x04` | u8   | cell_type      | `getCellType()`, see Cell Types                              |
| `+0x05` | u8   | has_short_line | `1` on a quest with a short line below it, see [Short Lines](#short-lines). `0` on every cell of client 3561 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

The Lua draws even rows quest-tall and odd rows as thin line rows, even columns quest-wide and odd columns as thin line columns. Every quest cell sits on an even row and an even column.

## Cell Types

`cell_type` holds a `__eGrowthPass_CellType_*` value, numbered as the game code
of client 1784 registers them for Lua:

| Value | Name           | Where it sits (client 3464)                                  |
| ----- | -------------- | ------------------------------------------------------------ |
| 0     | `Undefined`    | In no file                                                   |
| 1     | `Blank`        | Empty cells; the Lua draws nothing                           |
| 2     | `Value`        | A quest button                                               |
| 3     | `Vertical`     | Line through an even (tall) row, with lines above and below  |
| 4     | `Horizon`      | Line between two quests in one row                           |
| 5     | `TR`           | Bottom-left corner: line above and to the right              |
| 6     | `LT`           | Bottom-right corner: line to the left and above              |
| 7     | `RB`           | Top-left corner: line to the right and below                 |
| 8     | `BL`           | Top-right corner: line below and to the left                 |
| 9     | `LRB`          | In no file: line to the left, right and below                |
| 10    | `LTR`          | In no file: line to the left, above and to the right         |
| 11    | `LTRB`         | Crossing with a quest on both sides                          |
| 12    | `LTB`          | Mirror of 13 on the right-hand line                          |
| 13    | `TRB`          | Junction on the left-hand line with a quest to its right and none to its left |
| 14    | `MiniVertical` | Line through an odd (thin) row; the Lua draws it with `originalLine_Small` |

`InvalidValue` (15) is in no file. The client sets it on a quest cell whose
quest does not exist, and the Lua draws a quest button for it. The Lua asserts
on any value outside the list.

## Short Lines

The client's loader of the source workbook reads a quest cell as `QuestGroup,
QuestID`, or `QuestGroup, QuestID, *` for a short line below it, and stores the
`*` as this flag. It then puts a `MiniVertical` cell below the quest. The file
holds that cell, so nothing in the game code of client 1784 reads the flag
again. `has_short_line` is my name, no source has one.

| Clients      | Quest cells with `1`                                                           |
| ------------ | ------------------------------------------------------------------------------ |
| 1717         | 33                                                                             |
| 1725 to 3412 | 36: 11 in category 1, 4 in 3, 11 in 4, 6 in 5, 1 in 6 and 3 in 8 (client 1784) |
| 3418 to 3537 | 2: quests 4472 / 11 and 4472 / 12                                              |
| 3561         | none                                                                           |

The workbook of the version 1784 server datasheets has the `*` on the same 36
quests as client 1784.

## Notes

- Decompressed size on client 3464: `1,724` bytes. The grids end at `0x6B0`, the offset in the trailer.
- On client 3464 category 7 holds quests 4470 / 1 to 40 in rows of four with no linking lines between rows, and category 9 holds quests 4472 / 1 to 13 between two vertical lines that branch into each row.
- Some LOC titles are `{StringTableBind(TextBind:...)}` placeholders (4470 / 3). The Title column shows the LOC type 59 text they name (`languagedata_loc.md`, Type 59).
- calpheonlabs has no page for this table.
