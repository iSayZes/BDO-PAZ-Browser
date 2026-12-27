# `uigrowthpasslayout.bss` Format

## Purpose

The quest grid of each Growth Pass category: a column and row count per [`growthpasscategory.dbss`](../dbss/growthpasscategory_dbss.md) key, then one cell per grid position that is blank, a quest, or a piece of the line that links the quests. `panel_window_growthpass_1.luac` builds the window from it through `ToClient_getGrowthPassLayoutWrapper(categoryKey)`, `getColCount()`, `getRowCount()` and `getCellObjectWrapper(row, col)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records            | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------------------ | --------- |
| 1      | 1717 and later | `uigrowthpasslayout.bss` | 3,398 | 553 Cell, 5 Layout | 6         |

| Layout | File                     | Known           | Unknown       |
| ------ | ------------------------ | --------------- | ------------- |
| 1      | `uigrowthpasslayout.bss` | 2,845 B (83.7%) | 553 B (16.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `02f8197b3526`  |
| 3537   | Layout 1 | `02f8197b3526`  |
| 3483   | Layout 1 | `02f8197b3526`  |
| 3482   | Layout 1 | `02f8197b3526`  |
| 3474   | Layout 1 | `02f8197b3526`  |
| 3473   | Layout 1 | `02f8197b3526`  |
| 3464   | Layout 1 | `02f8197b3526`  |
| 3458   | Layout 1 | `02f8197b3526`  |
| 3454   | Layout 1 | `02f8197b3526`  |
| 3444   | Layout 1 | `02f8197b3526`  |
| 3435   | Layout 1 | `02f8197b3526`  |
| 3426   | Layout 1 | `02f8197b3526`  |
| 3418   | Layout 1 | `02f8197b3526`  |
| 3412   | Layout 1 | `02f8197b3526`  |
| 3402   | Layout 1 | `02f8197b3526`  |
| 3396   | Layout 1 | `02f8197b3526`  |
| 3387   | Layout 1 | `02f8197b3526`  |
| 3381   | Layout 1 | `02f8197b3526`  |
| 3373   | Layout 1 | `02f8197b3526`  |
| 3364   | Layout 1 | `02f8197b3526`  |
| 3356   | Layout 1 | `02f8197b3526`  |
| 3349   | Layout 1 | `02f8197b3526`  |
| 3342   | Layout 1 | `02f8197b3526`  |
| 3335   | Layout 1 | `02f8197b3526`  |
| 3326   | Layout 1 | `02f8197b3526`  |
| 3321   | Layout 1 | `02f8197b3526`  |
| 3314   | Layout 1 | `02f8197b3526`  |
| 3303   | Layout 1 | `02f8197b3526`  |
| 3302   | Layout 1 | `02f8197b3526`  |
| 3293   | Layout 1 | `02f8197b3526`  |
| 3283   | Layout 1 | `02f8197b3526`  |
| 3275   | Layout 1 | `02f8197b3526`  |
| 3267   | Layout 1 | `02f8197b3526`  |
| 3258   | Layout 1 | `02f8197b3526`  |
| 3251   | Layout 1 | `02f8197b3526`  |
| 3242   | Layout 1 | `02f8197b3526`  |
| 3235   | Layout 1 | `02f8197b3526`  |
| 3229   | Layout 1 | `02f8197b3526`  |
| 3212   | Layout 1 | `02f8197b3526`  |
| 3203   | Layout 1 | `02f8197b3526`  |
| 3193   | Layout 1 | `02f8197b3526`  |
| 3186   | Layout 1 | `02f8197b3526`  |
| 3177   | Layout 1 | `02f8197b3526`  |
| 3169   | Layout 1 | `02f8197b3526`  |
| 3158   | Layout 1 | `02f8197b3526`  |
| 3151   | Layout 1 | `02f8197b3526`  |
| 3144   | Layout 1 | `02f8197b3526`  |
| 3133   | Layout 1 | `02f8197b3526`  |
| 3125   | Layout 1 | `02f8197b3526`  |
| 3118   | Layout 1 | `02f8197b3526`  |
| 3111   | Layout 1 | `02f8197b3526`  |
| 3103   | Layout 1 | `02f8197b3526`  |
| 3095   | Layout 1 | `02f8197b3526`  |
| 3086   | Layout 1 | `02f8197b3526`  |
| 3072   | Layout 1 | `02f8197b3526`  |
| 3062   | Layout 1 | `02f8197b3526`  |
| 3052   | Layout 1 | `02f8197b3526`  |
| 3045   | Layout 1 | `02f8197b3526`  |
| 3037   | Layout 1 | `02f8197b3526`  |
| 3030   | Layout 1 | `02f8197b3526`  |
| 3021   | Layout 1 | `02f8197b3526`  |
| 3012   | Layout 1 | `02f8197b3526`  |
| 3002   | Layout 1 | `02f8197b3526`  |
| 2995   | Layout 1 | `02f8197b3526`  |
| 2987   | Layout 1 | `02f8197b3526`  |
| 2978   | Layout 1 | `02f8197b3526`  |
| 2970   | Layout 1 | `02f8197b3526`  |
| 2959   | Layout 1 | `02f8197b3526`  |
| 2951   | Layout 1 | `02f8197b3526`  |
| 2942   | Layout 1 | `02f8197b3526`  |
| 2935   | Layout 1 | `02f8197b3526`  |
| 2932   | Layout 1 | `02f8197b3526`  |
| 2923   | Layout 1 | `02f8197b3526`  |
| 2919   | Layout 1 | `02f8197b3526`  |
| 2907   | Layout 1 | `02f8197b3526`  |
| 2900   | Layout 1 | `02f8197b3526`  |
| 2891   | Layout 1 | `02f8197b3526`  |
| 2882   | Layout 1 | `02f8197b3526`  |
| 2872   | Layout 1 | `02f8197b3526`  |
| 2863   | Layout 1 | `02f8197b3526`  |
| 2855   | Layout 1 | `02f8197b3526`  |
| 2849   | Layout 1 | `02f8197b3526`  |
| 2844   | Layout 1 | `02f8197b3526`  |
| 2834   | Layout 1 | `02f8197b3526`  |
| 2825   | Layout 1 | `02f8197b3526`  |
| 2819   | Layout 1 | `02f8197b3526`  |
| 2811   | Layout 1 | `02f8197b3526`  |
| 2803   | Layout 1 | `02f8197b3526`  |
| 2794   | Layout 1 | `02f8197b3526`  |
| 2783   | Layout 1 | `02f8197b3526`  |
| 2774   | Layout 1 | `02f8197b3526`  |
| 2765   | Layout 1 | `02f8197b3526`  |
| 2756   | Layout 1 | `02f8197b3526`  |
| 2750   | Layout 1 | `02f8197b3526`  |
| 2743   | Layout 1 | `02f8197b3526`  |
| 2736   | Layout 1 | `02f8197b3526`  |
| 2726   | Layout 1 | `02f8197b3526`  |
| 2717   | Layout 1 | `02f8197b3526`  |
| 2709   | Layout 1 | `02f8197b3526`  |
| 2703   | Layout 1 | `02f8197b3526`  |
| 2695   | Layout 1 | `02f8197b3526`  |
| 2684   | Layout 1 | `02f8197b3526`  |
| 2672   | Layout 1 | `02f8197b3526`  |
| 2665   | Layout 1 | `02f8197b3526`  |
| 2657   | Layout 1 | `02f8197b3526`  |
| 2649   | Layout 1 | `02f8197b3526`  |
| 2644   | Layout 1 | `02f8197b3526`  |
| 2637   | Layout 1 | `02f8197b3526`  |
| 2629   | Layout 1 | `02f8197b3526`  |
| 2619   | Layout 1 | `02f8197b3526`  |
| 2612   | Layout 1 | `02f8197b3526`  |
| 2606   | Layout 1 | `02f8197b3526`  |
| 2602   | Layout 1 | `02f8197b3526`  |
| 2601   | Layout 1 | `02f8197b3526`  |
| 2592   | Layout 1 | `02f8197b3526`  |
| 2583   | Layout 1 | `02f8197b3526`  |
| 2575   | Layout 1 | `02f8197b3526`  |
| 2567   | Layout 1 | `02f8197b3526`  |
| 2560   | Layout 1 | `02f8197b3526`  |
| 2553   | Layout 1 | `02f8197b3526`  |
| 2545   | Layout 1 | `02f8197b3526`  |
| 2538   | Layout 1 | `02f8197b3526`  |
| 2529   | Layout 1 | `02f8197b3526`  |
| 2519   | Layout 1 | `02f8197b3526`  |
| 2513   | Layout 1 | `02f8197b3526`  |
| 2510   | Layout 1 | `02f8197b3526`  |
| 2507   | Layout 1 | `02f8197b3526`  |
| 2503   | Layout 1 | `02f8197b3526`  |
| 2498   | Layout 1 | `02f8197b3526`  |
| 2492   | Layout 1 | `02f8197b3526`  |
| 2487   | Layout 1 | `02f8197b3526`  |
| 2480   | Layout 1 | `02f8197b3526`  |
| 2474   | Layout 1 | `02f8197b3526`  |
| 2468   | Layout 1 | `02f8197b3526`  |
| 2460   | Layout 1 | `02f8197b3526`  |
| 2453   | Layout 1 | `02f8197b3526`  |
| 2444   | Layout 1 | `02f8197b3526`  |
| 2438   | Layout 1 | `02f8197b3526`  |
| 2434   | Layout 1 | `02f8197b3526`  |
| 2429   | Layout 1 | `02f8197b3526`  |
| 2421   | Layout 1 | `02f8197b3526`  |
| 2414   | Layout 1 | `02f8197b3526`  |
| 2407   | Layout 1 | `02f8197b3526`  |
| 2401   | Layout 1 | `02f8197b3526`  |
| 2397   | Layout 1 | `02f8197b3526`  |
| 2393   | Layout 1 | `02f8197b3526`  |
| 2384   | Layout 1 | `02f8197b3526`  |
| 2378   | Layout 1 | `02f8197b3526`  |
| 2372   | Layout 1 | `02f8197b3526`  |
| 2358   | Layout 1 | `02f8197b3526`  |
| 2352   | Layout 1 | `02f8197b3526`  |
| 2347   | Layout 1 | `02f8197b3526`  |
| 2343   | Layout 1 | `02f8197b3526`  |
| 2335   | Layout 1 | `02f8197b3526`  |
| 2327   | Layout 1 | `02f8197b3526`  |
| 2324   | Layout 1 | `02f8197b3526`  |
| 2319   | Layout 1 | `02f8197b3526`  |
| 2313   | Layout 1 | `02f8197b3526`  |
| 2308   | Layout 1 | `02f8197b3526`  |
| 2302   | Layout 1 | `02f8197b3526`  |
| 2295   | Layout 1 | `02f8197b3526`  |
| 2290   | Layout 1 | `02f8197b3526`  |
| 2284   | Layout 1 | `02f8197b3526`  |
| 2276   | Layout 1 | `02f8197b3526`  |
| 2269   | Layout 1 | `02f8197b3526`  |
| 2259   | Layout 1 | `02f8197b3526`  |
| 2250   | Layout 1 | `02f8197b3526`  |
| 2243   | Layout 1 | `02f8197b3526`  |
| 2235   | Layout 1 | `02f8197b3526`  |
| 2229   | Layout 1 | `02f8197b3526`  |
| 2224   | Layout 1 | `02f8197b3526`  |
| 2218   | Layout 1 | `02f8197b3526`  |
| 2215   | Layout 1 | `02f8197b3526`  |
| 2207   | Layout 1 | `02f8197b3526`  |
| 2203   | Layout 1 | `02f8197b3526`  |
| 2196   | Layout 1 | `02f8197b3526`  |
| 2192   | Layout 1 | `02f8197b3526`  |
| 2189   | Layout 1 | `02f8197b3526`  |
| 2183   | Layout 1 | `02f8197b3526`  |
| 2179   | Layout 1 | `02f8197b3526`  |
| 2171   | Layout 1 | `02f8197b3526`  |
| 2163   | Layout 1 | `02f8197b3526`  |
| 2156   | Layout 1 | `02f8197b3526`  |
| 2151   | Layout 1 | `02f8197b3526`  |
| 2147   | Layout 1 | `02f8197b3526`  |
| 2142   | Layout 1 | `02f8197b3526`  |
| 2138   | Layout 1 | `02f8197b3526`  |
| 2134   | Layout 1 | `02f8197b3526`  |
| 2130   | Layout 1 | `02f8197b3526`  |
| 2122   | Layout 1 | `02f8197b3526`  |
| 2107   | Layout 1 | `02f8197b3526`  |
| 2098   | Layout 1 | `02f8197b3526`  |
| 2089   | Layout 1 | `02f8197b3526`  |
| 2081   | Layout 1 | `02f8197b3526`  |
| 2073   | Layout 1 | `02f8197b3526`  |
| 2067   | Layout 1 | `02f8197b3526`  |
| 2063   | Layout 1 | `02f8197b3526`  |
| 2059   | Layout 1 | `02f8197b3526`  |
| 2052   | Layout 1 | `02f8197b3526`  |
| 2044   | Layout 1 | `02f8197b3526`  |
| 2039   | Layout 1 | `02f8197b3526`  |
| 2032   | Layout 1 | `02f8197b3526`  |
| 2025   | Layout 1 | `02f8197b3526`  |
| 2011   | Layout 1 | `02f8197b3526`  |
| 2005   | Layout 1 | `02f8197b3526`  |
| 2000   | Layout 1 | `02f8197b3526`  |
| 1996   | Layout 1 | `02f8197b3526`  |
| 1991   | Layout 1 | `02f8197b3526`  |
| 1985   | Layout 1 | `02f8197b3526`  |
| 1980   | Layout 1 | `02f8197b3526`  |
| 1969   | Layout 1 | `02f8197b3526`  |
| 1964   | Layout 1 | `02f8197b3526`  |
| 1958   | Layout 1 | `02f8197b3526`  |
| 1950   | Layout 1 | `02f8197b3526`  |
| 1945   | Layout 1 | `02f8197b3526`  |
| 1937   | Layout 1 | `02f8197b3526`  |
| 1933   | Layout 1 | `02f8197b3526`  |
| 1927   | Layout 1 | `02f8197b3526`  |
| 1921   | Layout 1 | `02f8197b3526`  |
| 1914   | Layout 1 | `02f8197b3526`  |
| 1908   | Layout 1 | `02f8197b3526`  |
| 1897   | Layout 1 | `02f8197b3526`  |
| 1892   | Layout 1 | `02f8197b3526`  |
| 1886   | Layout 1 | `02f8197b3526`  |
| 1881   | Layout 1 | `02f8197b3526`  |
| 1871   | Layout 1 | `02f8197b3526`  |
| 1866   | Layout 1 | `02f8197b3526`  |
| 1862   | Layout 1 | `02f8197b3526`  |
| 1854   | Layout 1 | `02f8197b3526`  |
| 1846   | Layout 1 | `02f8197b3526`  |
| 1838   | Layout 1 | `02f8197b3526`  |
| 1832   | Layout 1 | `02f8197b3526`  |
| 1826   | Layout 1 | `02f8197b3526`  |
| 1822   | Layout 1 | `02f8197b3526`  |
| 1818   | Layout 1 | `02f8197b3526`  |
| 1804   | Layout 1 | `02f8197b3526`  |
| 1794   | Layout 1 | `02f8197b3526`  |
| 1790   | Layout 1 | `02f8197b3526`  |
| 1784   | Layout 1 | `02f8197b3526`  |
| 1774   | Layout 1 | `02f8197b3526`  |
| 1771   | Layout 1 | `02f8197b3526`  |
| 1762   | Layout 1 | `02f8197b3526`  |
| 1759   | Layout 1 | `02f8197b3526`  |
| 1754   | Layout 1 | `02f8197b3526`  |
| 1749   | Layout 1 | `02f8197b3526`  |
| 1743   | Layout 1 | `02f8197b3526`  |
| 1737   | Layout 1 | `02f8197b3526`  |
| 1731   | Layout 1 | `02f8197b3526`  |
| 1725   | Layout 1 | `02f8197b3526`  |
| 1717   | Layout 1 | `02f8197b3526`  |
| 1710   | No file  | `02f8197b3526`  |
| 1704   | No file  | `02f8197b3526`  |
| 1698   | No file  | `02f8197b3526`  |
| 1690   | No file  | `02f8197b3526`  |
| 1685   | No file  | `02f8197b3526`  |
| 1680   | No file  | `02f8197b3526`  |
| 1674   | No file  | `02f8197b3526`  |
| 1668   | No file  | `02f8197b3526`  |
| 1659   | No file  | `02f8197b3526`  |
| 1649   | No file  | `02f8197b3526`  |
| 1642   | No file  | `02f8197b3526`  |
| 1636   | No file  | `02f8197b3526`  |
| 1628   | No file  | `02f8197b3526`  |
| 1622   | No file  | `02f8197b3526`  |
| 1614   | No file  | `02f8197b3526`  |
| 1608   | No file  | `02f8197b3526`  |
| 1602   | No file  | `02f8197b3526`  |
| 1598   | No file  | `02f8197b3526`  |
| 1594   | No file  | `02f8197b3526`  |
| 1590   | No file  | `02f8197b3526`  |
| 1587   | No file  | `02f8197b3526`  |
| 1584   | No file  | `02f8197b3526`  |
| 1579   | No file  | `02f8197b3526`  |
| 1572   | No file  | `02f8197b3526`  |
| 1565   | No file  | `02f8197b3526`  |
| 1559   | No file  | `02f8197b3526`  |
| 1554   | No file  | `02f8197b3526`  |
| 1547   | No file  | `02f8197b3526`  |
| 1537   | No file  | `02f8197b3526`  |
| 1529   | No file  | `02f8197b3526`  |
| 1524   | No file  | `02f8197b3526`  |
| 1519   | No file  | `02f8197b3526`  |
| 1509   | No file  | `02f8197b3526`  |
| 1506   | No file  | `02f8197b3526`  |
| 1504   | No file  | `02f8197b3526`  |
| 1500   | No file  | `02f8197b3526`  |
| 1493   | No file  | `02f8197b3526`  |
| 1489   | No file  | `02f8197b3526`  |
| 1485   | No file  | `02f8197b3526`  |
| 1481   | No file  | `02f8197b3526`  |
| 1474   | No file  | `02f8197b3526`  |
| 1466   | No file  | `02f8197b3526`  |
| 1462   | No file  | `02f8197b3526`  |
| 1459   | No file  | `02f8197b3526`  |
| 1453   | No file  | `02f8197b3526`  |
| 1450   | No file  | `02f8197b3526`  |
| 1445   | No file  | `02f8197b3526`  |
| 1439   | No file  | `02f8197b3526`  |
| 1433   | No file  | `02f8197b3526`  |
| 1430   | No file  | `02f8197b3526`  |
| 1426   | No file  | `02f8197b3526`  |
| 1421   | No file  | `02f8197b3526`  |
| 1417   | No file  | `02f8197b3526`  |
| 1416   | No file  | `02f8197b3526`  |
| 1409   | No file  | `02f8197b3526`  |
| 1405   | No file  | `02f8197b3526`  |
| 1401   | No file  | `02f8197b3526`  |
| 1396   | No file  | `02f8197b3526`  |
| 1391   | No file  | `02f8197b3526`  |
| 1390   | No file  | `02f8197b3526`  |
| 1386   | No file  | `02f8197b3526`  |
| 1381   | No file  | `02f8197b3526`  |
| 1379   | No file  | `02f8197b3526`  |
| 1372   | No file  | `02f8197b3526`  |
| 1366   | No file  | `02f8197b3526`  |
| 1364   | No file  | `02f8197b3526`  |
| 1363   | No file  | `02f8197b3526`  |
| 1360   | No file  | `02f8197b3526`  |
| 1358   | No file  | `02f8197b3526`  |
| 1355   | No file  | `02f8197b3526`  |
| 1351   | No file  | `02f8197b3526`  |
| 1348   | No file  | `02f8197b3526`  |
| 1346   | No file  | `02f8197b3526`  |
| 1341   | No file  | `02f8197b3526`  |
| 1340   | No file  | `02f8197b3526`  |
| 1338   | No file  | `02f8197b3526`  |
| 1335   | No file  | `02f8197b3526`  |
| 1333   | No file  | `02f8197b3526`  |
| 1329   | No file  | `02f8197b3526`  |
| 1327   | No file  | `02f8197b3526`  |
| 1324   | No file  | `02f8197b3526`  |
| 1321   | No file  | `02f8197b3526`  |
| 1319   | No file  | `02f8197b3526`  |
| 1318   | No file  | `02f8197b3526`  |
| 1316   | No file  | `02f8197b3526`  |
| 1313   | No file  | `02f8197b3526`  |
| 1311   | No file  | `02f8197b3526`  |
| 1309   | No file  | `02f8197b3526`  |
| 1304   | No file  | `02f8197b3526`  |
| 1292   | No file  | `02f8197b3526`  |
| 1286   | No file  | `02f8197b3526`  |
| 1280   | No file  | `02f8197b3526`  |
| 1276   | No file  | `02f8197b3526`  |
| 1267   | No file  | `02f8197b3526`  |
| 1261   | No file  | `02f8197b3526`  |
| 1256   | No file  | `02f8197b3526`  |
| 1250   | No file  | `02f8197b3526`  |
| 1246   | No file  | `02f8197b3526`  |
| 1239   | No file  | `02f8197b3526`  |
| 1230   | No file  | `02f8197b3526`  |
| 1226   | No file  | `02f8197b3526`  |
| 1220   | No file  | `02f8197b3526`  |
| 1217   | No file  | `02f8197b3526`  |
| 1211   | No file  | `02f8197b3526`  |
| 1210   | No file  | `02f8197b3526`  |
| 1208   | No file  | `02f8197b3526`  |
| 1203   | No file  | `02f8197b3526`  |
| 1197   | No file  | `02f8197b3526`  |
| 1194   | No file  | `02f8197b3526`  |
| 1192   | No file  | `02f8197b3526`  |
| 1187   | No file  | `02f8197b3526`  |
| 1183   | No file  | `02f8197b3526`  |
| 1177   | No file  | `02f8197b3526`  |
| 1173   | No file  | `02f8197b3526`  |
| 1167   | No file  | `02f8197b3526`  |
| 1164   | No file  | `02f8197b3526`  |
| 1156   | No file  | `02f8197b3526`  |
| 1149   | No file  | `02f8197b3526`  |
| 1144   | No file  | `02f8197b3526`  |
| 1137   | No file  | `02f8197b3526`  |
| 1132   | No file  | `02f8197b3526`  |
| 1127   | No file  | `02f8197b3526`  |
| 1122   | No file  | `02f8197b3526`  |
| 1118   | No file  | `02f8197b3526`  |
| 1114   | No file  | `02f8197b3526`  |
| 1109   | No file  | `02f8197b3526`  |
| 1102   | No file  | `02f8197b3526`  |
| 1096   | No file  | `02f8197b3526`  |
| 1088   | No file  | `02f8197b3526`  |
| 1081   | No file  | `02f8197b3526`  |
| 1076   | No file  | `02f8197b3526`  |
| 1069   | No file  | `02f8197b3526`  |
| 1064   | No file  | `02f8197b3526`  |
| 1058   | No file  | `02f8197b3526`  |
| 1051   | No file  | `02f8197b3526`  |
| 1044   | No file  | `02f8197b3526`  |
| 1036   | No file  | `02f8197b3526`  |
| 1026   | No file  | `02f8197b3526`  |
| 1016   | No file  | `02f8197b3526`  |
| 1009   | No file  | `02f8197b3526`  |
| 1005   | No file  | `02f8197b3526`  |
| 1000   | No file  | `02f8197b3526`  |
| 998    | No file  | `02f8197b3526`  |
| 990    | No file  | `02f8197b3526`  |
| 979    | No file  | `02f8197b3526`  |
| 972    | No file  | `02f8197b3526`  |
| 963    | No file  | `02f8197b3526`  |
| 955    | No file  | `02f8197b3526`  |
| 946    | No file  | `02f8197b3526`  |
| 938    | No file  | `02f8197b3526`  |
| 927    | No file  | `02f8197b3526`  |
| 911    | No file  | `02f8197b3526`  |
| 904    | No file  | `02f8197b3526`  |
| 899    | No file  | `02f8197b3526`  |
| 894    | No file  | `02f8197b3526`  |
| 885    | No file  | `02f8197b3526`  |
| 879    | No file  | `02f8197b3526`  |
| 872    | No file  | `02f8197b3526`  |
| 864    | No file  | `02f8197b3526`  |
| 855    | No file  | `02f8197b3526`  |
| 853    | No file  | `02f8197b3526`  |
| 845    | No file  | `02f8197b3526`  |
| 837    | No file  | `02f8197b3526`  |
| 829    | No file  | `02f8197b3526`  |
| 822    | No file  | `02f8197b3526`  |
| 814    | No file  | `02f8197b3526`  |
| 805    | No file  | `02f8197b3526`  |
| 794    | No file  | `02f8197b3526`  |
| 787    | No file  | `02f8197b3526`  |
| 780    | No file  | `02f8197b3526`  |
| 771    | No file  | `02f8197b3526`  |
| 760    | No file  | `02f8197b3526`  |
| 748    | No file  | `02f8197b3526`  |
| 741    | No file  | `02f8197b3526`  |
| 736    | No file  | `02f8197b3526`  |
| 731    | No file  | `02f8197b3526`  |
| 723    | No file  | `02f8197b3526`  |
| 711    | No file  | `02f8197b3526`  |
| 707    | No file  | `02f8197b3526`  |
| 697    | No file  | `02f8197b3526`  |
| 689    | No file  | `02f8197b3526`  |
| 683    | No file  | `02f8197b3526`  |
| 678    | No file  | `02f8197b3526`  |
| 670    | No file  | `02f8197b3526`  |
| 661    | No file  | `02f8197b3526`  |
| 656    | No file  | `02f8197b3526`  |
| 652    | No file  | `02f8197b3526`  |
| 643    | No file  | `02f8197b3526`  |
| 637    | No file  | `02f8197b3526`  |
| 630    | No file  | `02f8197b3526`  |
| 627    | No file  | `02f8197b3526`  |
| 621    | No file  | `02f8197b3526`  |
| 617    | No file  | `02f8197b3526`  |
| 615    | No file  | `02f8197b3526`  |
| 606    | No file  | `02f8197b3526`  |
| 599    | No file  | `02f8197b3526`  |
| 592    | No file  | `02f8197b3526`  |
| 586    | No file  | `02f8197b3526`  |
| 577    | No file  | `02f8197b3526`  |
| 569    | No file  | `02f8197b3526`  |
| 561    | No file  | `02f8197b3526`  |
| 554    | No file  | `02f8197b3526`  |
| 542    | No file  | `02f8197b3526`  |
| 532    | No file  | `02f8197b3526`  |
| 531    | No file  | `02f8197b3526`  |
| 526    | No file  | `02f8197b3526`  |
| 521    | No file  | `02f8197b3526`  |
| 517    | No file  | `02f8197b3526`  |
| 510    | No file  | `02f8197b3526`  |
| 508    | No file  | `02f8197b3526`  |
| 504    | No file  | `02f8197b3526`  |
| 497    | No file  | `02f8197b3526`  |
| 491    | No file  | `02f8197b3526`  |
| 485    | No file  | `02f8197b3526`  |
| 478    | No file  | `02f8197b3526`  |
| 472    | No file  | `02f8197b3526`  |
| 466    | No file  | `02f8197b3526`  |
| 457    | No file  | `02f8197b3526`  |
| 452    | No file  | `02f8197b3526`  |
| 449    | No file  | `02f8197b3526`  |
| 435    | No file  | `02f8197b3526`  |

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

| Offset  | Type | Field          | Notes                                                       |
| ------- | ---- | -------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | quest_chain_id | `getQuestGroup()`; `0` on every cell that is not a quest    |
| `+0x02` | u16  | quest_id       | `getQuestId()`; `0` on every cell that is not a quest       |
| `+0x04` | u8   | cell_type      | `getCellType()`, see Cell Types                             |
| `+0x05` | u8   | unknown_05     | `0` or `1`, `0` on every cell of client 3561, see Open Questions |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

The Lua draws even rows quest-tall and odd rows as thin line rows, even columns quest-wide and odd columns as thin line columns. Every quest cell sits on an even row and an even column.

## Cell Types

`cell_type` holds a `__eGrowthPass_CellType_*` value. The Lua compares against the names only; the game code sets the numbers, and `global_define_cpp_enum.luac` does not list them. Each value below is matched to a name by the cells around it in the two grids:

| Value | Name           | Where it sits (client 3464)                                              |
| ----- | -------------- | ------------------------------------------------------------------------ |
| 1     | `Blank`        | Empty cells; the Lua draws nothing                                       |
| 2     | `Value`        | A quest button                                                           |
| 3     | `Vertical`     | Line through an even (tall) row, with lines above and below              |
| 4     | `Horizon`      | Line between two quests in one row                                       |
| 5     | `TR`           | Bottom-left corner: line above and to the right                          |
| 6     | `LT`           | Bottom-right corner: line to the left and above                          |
| 7     | `RB`           | Top-left corner: line to the right and below                             |
| 8     | `BL`           | Top-right corner: line below and to the left                             |
| 11    | `LTRB`         | Crossing with a quest on both sides                                      |
| 12    | `LTB`          | Mirror of 13 on the right-hand line                                      |
| 13    | `TRB`          | Junction on the left-hand line with a quest to its right and none to its left |
| 14    | `MiniVertical` | Line through an odd (thin) row; the Lua draws it with `originalLine_Small` |

`InvalidValue`, `LTR` and `LRB` do not occur. The Lua has a branch for `InvalidValue` (it draws a quest button) and asserts on any value outside the list.

## Notes

- Decompressed size on client 3464: `1,724` bytes; the grids end at `0x6B0`, the offset in the trailer.
- On client 3464 category 7 holds quests 4470 / 1 to 40 in rows of four with no linking lines between rows, and category 9 holds quests 4472 / 1 to 13 between two vertical lines that branch into each row.
- Some LOC titles are `{StringTableBind(TextBind:...)}` placeholders (4470 / 3); the Title column shows the LOC type 59 text they name (`languagedata_loc.md`, Type 59).
- calpheonlabs has no page for this table.

## Open Questions

### Cell Byte `unknown_05`

A flag set on quest cells (`cell_type` `2`) only. The Lua cell object has no getter for it, checked in the game code of client 1784.

| Clients      | Quest cells with `1`                                                           |
| ------------ | ------------------------------------------------------------------------------ |
| 1717         | 33                                                                             |
| 1725 to 3412 | 36: 11 in category 1, 4 in 3, 11 in 4, 6 in 5, 1 in 6 and 3 in 8 (client 1784) |
| 3418 to 3537 | 2: quests 4472 / 11 and 4472 / 12                                              |
| 3561         | none                                                                           |

What the flag marks is open.

### LTR and LRB Values

9 and 10 are the two unused values and `LTR` / `LRB` the two unused names, so the pair is likely, but which is which needs a grid that uses one.
