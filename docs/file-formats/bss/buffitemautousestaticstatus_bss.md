# `buffitemautousestaticstatus.bss` Format

## Purpose

The items the auto-use of buff items (a Fairy skill) can use: one 9-byte
row per item with its category. The categories are the rows of
[`autousebuffitemcategoryinfo.bss`](autousebuffitemcategoryinfo_bss.md). The auto-use window
(`panel_window_autousebuffitem_1.luac`) walks
`ToClient_getAutoUseBuffItemCategoryCount()` and
`ToClient_getAutoUseBuffItemCategoryKey(index)`, names each category with
`ToClient_getAutoUseBuffItemCategoryStaticStatusWrapper(categoryKey):getCategoryName()`
and lists its items with
`ToClient_getAutoUseBuffItemElement(categoryKey, buffCategory, index)`,
whose `getItemKey()` is the item.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes | Records | Row bytes |
| ------ | -------------- | --------------------------------- | ----- | ------- | --------- |
| 3      | 2583 and later | `buffitemautousestaticstatus.bss` | 8,273 | 917 Row | 9         |
| 2      | 1969 to 2575   | `buffitemautousestaticstatus.bss` | 4,980 | 620 Row | 8         |
| 1      | 1945           | `buffitemautousestaticstatus.bss` | 205   | 37 Row  | 5         |

| Layout | File                              | Known            | Unknown       |
| ------ | --------------------------------- | ---------------- | ------------- |
| 3      | `buffitemautousestaticstatus.bss` | 7,356 B (88.9%)  | 917 B (11.1%) |
| 2      | `buffitemautousestaticstatus.bss` | 4,980 B (100.0%) | 0 B (0.0%)    |
| 1      | `buffitemautousestaticstatus.bss` | 205 B (100.0%)   | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `3201188adef9`  |
| 3561   | Layout 3 | `3201188adef9`  |
| 3537   | Layout 3 | `3201188adef9`  |
| 3483   | Layout 3 | `3201188adef9`  |
| 3482   | Layout 3 | `3201188adef9`  |
| 3474   | Layout 3 | `3201188adef9`  |
| 3473   | Layout 3 | `3201188adef9`  |
| 3464   | Layout 3 | `3201188adef9`  |
| 3458   | Layout 3 | `3201188adef9`  |
| 3454   | Layout 3 | `3201188adef9`  |
| 3444   | Layout 3 | `3201188adef9`  |
| 3435   | Layout 3 | `3201188adef9`  |
| 3426   | Layout 3 | `3201188adef9`  |
| 3418   | Layout 3 | `3201188adef9`  |
| 3412   | Layout 3 | `3201188adef9`  |
| 3402   | Layout 3 | `3201188adef9`  |
| 3396   | Layout 3 | `3201188adef9`  |
| 3387   | Layout 3 | `3201188adef9`  |
| 3381   | Layout 3 | `3201188adef9`  |
| 3373   | Layout 3 | `3201188adef9`  |
| 3364   | Layout 3 | `3201188adef9`  |
| 3356   | Layout 3 | `3201188adef9`  |
| 3349   | Layout 3 | `3201188adef9`  |
| 3342   | Layout 3 | `3201188adef9`  |
| 3335   | Layout 3 | `3201188adef9`  |
| 3326   | Layout 3 | `3201188adef9`  |
| 3321   | Layout 3 | `3201188adef9`  |
| 3314   | Layout 3 | `3201188adef9`  |
| 3303   | Layout 3 | `3201188adef9`  |
| 3302   | Layout 3 | `3201188adef9`  |
| 3293   | Layout 3 | `3201188adef9`  |
| 3283   | Layout 3 | `3201188adef9`  |
| 3275   | Layout 3 | `3201188adef9`  |
| 3267   | Layout 3 | `3201188adef9`  |
| 3258   | Layout 3 | `3201188adef9`  |
| 3251   | Layout 3 | `3201188adef9`  |
| 3242   | Layout 3 | `3201188adef9`  |
| 3235   | Layout 3 | `3201188adef9`  |
| 3229   | Layout 3 | `3201188adef9`  |
| 3212   | Layout 3 | `3201188adef9`  |
| 3203   | Layout 3 | `3201188adef9`  |
| 3193   | Layout 3 | `3201188adef9`  |
| 3186   | Layout 3 | `3201188adef9`  |
| 3177   | Layout 3 | `3201188adef9`  |
| 3169   | Layout 3 | `3201188adef9`  |
| 3158   | Layout 3 | `3201188adef9`  |
| 3151   | Layout 3 | `3201188adef9`  |
| 3144   | Layout 3 | `3201188adef9`  |
| 3133   | Layout 3 | `3201188adef9`  |
| 3125   | Layout 3 | `3201188adef9`  |
| 3118   | Layout 3 | `3201188adef9`  |
| 3111   | Layout 3 | `3201188adef9`  |
| 3103   | Layout 3 | `3201188adef9`  |
| 3095   | Layout 3 | `3201188adef9`  |
| 3086   | Layout 3 | `3201188adef9`  |
| 3072   | Layout 3 | `3201188adef9`  |
| 3062   | Layout 3 | `3201188adef9`  |
| 3052   | Layout 3 | `3201188adef9`  |
| 3045   | Layout 3 | `3201188adef9`  |
| 3037   | Layout 3 | `3201188adef9`  |
| 3030   | Layout 3 | `3201188adef9`  |
| 3021   | Layout 3 | `3201188adef9`  |
| 3012   | Layout 3 | `3201188adef9`  |
| 3002   | Layout 3 | `3201188adef9`  |
| 2995   | Layout 3 | `3201188adef9`  |
| 2987   | Layout 3 | `3201188adef9`  |
| 2978   | Layout 3 | `3201188adef9`  |
| 2970   | Layout 3 | `3201188adef9`  |
| 2959   | Layout 3 | `3201188adef9`  |
| 2951   | Layout 3 | `3201188adef9`  |
| 2942   | Layout 3 | `3201188adef9`  |
| 2935   | Layout 3 | `3201188adef9`  |
| 2932   | Layout 3 | `3201188adef9`  |
| 2923   | Layout 3 | `3201188adef9`  |
| 2919   | Layout 3 | `3201188adef9`  |
| 2907   | Layout 3 | `3201188adef9`  |
| 2900   | Layout 3 | `3201188adef9`  |
| 2891   | Layout 3 | `3201188adef9`  |
| 2882   | Layout 3 | `3201188adef9`  |
| 2872   | Layout 3 | `3201188adef9`  |
| 2863   | Layout 3 | `3201188adef9`  |
| 2855   | Layout 3 | `3201188adef9`  |
| 2849   | Layout 3 | `3201188adef9`  |
| 2844   | Layout 3 | `3201188adef9`  |
| 2834   | Layout 3 | `3201188adef9`  |
| 2825   | Layout 3 | `3201188adef9`  |
| 2819   | Layout 3 | `3201188adef9`  |
| 2811   | Layout 3 | `3201188adef9`  |
| 2803   | Layout 3 | `3201188adef9`  |
| 2794   | Layout 3 | `3201188adef9`  |
| 2783   | Layout 3 | `3201188adef9`  |
| 2774   | Layout 3 | `3201188adef9`  |
| 2765   | Layout 3 | `3201188adef9`  |
| 2756   | Layout 3 | `3201188adef9`  |
| 2750   | Layout 3 | `3201188adef9`  |
| 2743   | Layout 3 | `3201188adef9`  |
| 2736   | Layout 3 | `3201188adef9`  |
| 2726   | Layout 3 | `3201188adef9`  |
| 2717   | Layout 3 | `3201188adef9`  |
| 2709   | Layout 3 | `3201188adef9`  |
| 2703   | Layout 3 | `3201188adef9`  |
| 2695   | Layout 3 | `3201188adef9`  |
| 2684   | Layout 3 | `3201188adef9`  |
| 2672   | Layout 3 | `3201188adef9`  |
| 2665   | Layout 3 | `3201188adef9`  |
| 2657   | Layout 3 | `3201188adef9`  |
| 2649   | Layout 3 | `3201188adef9`  |
| 2644   | Layout 3 | `3201188adef9`  |
| 2637   | Layout 3 | `3201188adef9`  |
| 2629   | Layout 3 | `3201188adef9`  |
| 2619   | Layout 3 | `3201188adef9`  |
| 2612   | Layout 3 | `3201188adef9`  |
| 2606   | Layout 3 | `3201188adef9`  |
| 2602   | Layout 3 | `3201188adef9`  |
| 2601   | Layout 3 | `3201188adef9`  |
| 2592   | Layout 3 | `3201188adef9`  |
| 2583   | Layout 3 | `3201188adef9`  |
| 2575   | Layout 2 | `3201188adef9`  |
| 2567   | Layout 2 | `3201188adef9`  |
| 2560   | Layout 2 | `3201188adef9`  |
| 2553   | Layout 2 | `3201188adef9`  |
| 2545   | Layout 2 | `3201188adef9`  |
| 2538   | Layout 2 | `3201188adef9`  |
| 2529   | Layout 2 | `3201188adef9`  |
| 2519   | Layout 2 | `3201188adef9`  |
| 2513   | Layout 2 | `3201188adef9`  |
| 2510   | Layout 2 | `3201188adef9`  |
| 2507   | Layout 2 | `3201188adef9`  |
| 2503   | Layout 2 | `3201188adef9`  |
| 2498   | Layout 2 | `3201188adef9`  |
| 2492   | Layout 2 | `3201188adef9`  |
| 2487   | Layout 2 | `3201188adef9`  |
| 2480   | Layout 2 | `3201188adef9`  |
| 2474   | Layout 2 | `3201188adef9`  |
| 2468   | Layout 2 | `3201188adef9`  |
| 2460   | Layout 2 | `3201188adef9`  |
| 2453   | Layout 2 | `3201188adef9`  |
| 2444   | Layout 2 | `3201188adef9`  |
| 2438   | Layout 2 | `3201188adef9`  |
| 2434   | Layout 2 | `3201188adef9`  |
| 2429   | Layout 2 | `3201188adef9`  |
| 2421   | Layout 2 | `3201188adef9`  |
| 2414   | Layout 2 | `3201188adef9`  |
| 2407   | Layout 2 | `3201188adef9`  |
| 2401   | Layout 2 | `3201188adef9`  |
| 2397   | Layout 2 | `3201188adef9`  |
| 2393   | Layout 2 | `3201188adef9`  |
| 2384   | Layout 2 | `3201188adef9`  |
| 2378   | Layout 2 | `3201188adef9`  |
| 2372   | Layout 2 | `3201188adef9`  |
| 2358   | Layout 2 | `3201188adef9`  |
| 2352   | Layout 2 | `3201188adef9`  |
| 2347   | Layout 2 | `3201188adef9`  |
| 2343   | Layout 2 | `3201188adef9`  |
| 2335   | Layout 2 | `3201188adef9`  |
| 2327   | Layout 2 | `3201188adef9`  |
| 2324   | Layout 2 | `3201188adef9`  |
| 2319   | Layout 2 | `3201188adef9`  |
| 2313   | Layout 2 | `3201188adef9`  |
| 2308   | Layout 2 | `3201188adef9`  |
| 2302   | Layout 2 | `3201188adef9`  |
| 2295   | Layout 2 | `3201188adef9`  |
| 2290   | Layout 2 | `3201188adef9`  |
| 2284   | Layout 2 | `3201188adef9`  |
| 2276   | Layout 2 | `3201188adef9`  |
| 2269   | Layout 2 | `3201188adef9`  |
| 2259   | Layout 2 | `3201188adef9`  |
| 2250   | Layout 2 | `3201188adef9`  |
| 2243   | Layout 2 | `3201188adef9`  |
| 2235   | Layout 2 | `3201188adef9`  |
| 2229   | Layout 2 | `3201188adef9`  |
| 2224   | Layout 2 | `3201188adef9`  |
| 2218   | Layout 2 | `3201188adef9`  |
| 2215   | Layout 2 | `3201188adef9`  |
| 2207   | Layout 2 | `3201188adef9`  |
| 2203   | Layout 2 | `3201188adef9`  |
| 2196   | Layout 2 | `3201188adef9`  |
| 2192   | Layout 2 | `3201188adef9`  |
| 2189   | Layout 2 | `3201188adef9`  |
| 2183   | Layout 2 | `3201188adef9`  |
| 2179   | Layout 2 | `3201188adef9`  |
| 2171   | Layout 2 | `3201188adef9`  |
| 2163   | Layout 2 | `3201188adef9`  |
| 2156   | Layout 2 | `3201188adef9`  |
| 2151   | Layout 2 | `3201188adef9`  |
| 2147   | Layout 2 | `3201188adef9`  |
| 2142   | Layout 2 | `3201188adef9`  |
| 2138   | Layout 2 | `3201188adef9`  |
| 2134   | Layout 2 | `3201188adef9`  |
| 2130   | Layout 2 | `3201188adef9`  |
| 2122   | Layout 2 | `3201188adef9`  |
| 2107   | Layout 2 | `3201188adef9`  |
| 2098   | Layout 2 | `3201188adef9`  |
| 2089   | Layout 2 | `3201188adef9`  |
| 2081   | Layout 2 | `3201188adef9`  |
| 2073   | Layout 2 | `3201188adef9`  |
| 2067   | Layout 2 | `3201188adef9`  |
| 2063   | Layout 2 | `3201188adef9`  |
| 2059   | Layout 2 | `3201188adef9`  |
| 2052   | Layout 2 | `3201188adef9`  |
| 2044   | Layout 2 | `3201188adef9`  |
| 2039   | Layout 2 | `3201188adef9`  |
| 2032   | Layout 2 | `3201188adef9`  |
| 2025   | Layout 2 | `3201188adef9`  |
| 2011   | Layout 2 | `3201188adef9`  |
| 2005   | Layout 2 | `3201188adef9`  |
| 2000   | Layout 2 | `3201188adef9`  |
| 1996   | Layout 2 | `3201188adef9`  |
| 1991   | Layout 2 | `3201188adef9`  |
| 1985   | Layout 2 | `3201188adef9`  |
| 1980   | Layout 2 | `3201188adef9`  |
| 1969   | Layout 2 | `3201188adef9`  |
| 1964   | No file  | `3201188adef9`  |
| 1958   | No file  | `3201188adef9`  |
| 1950   | No file  | `3201188adef9`  |
| 1945   | Layout 1 | `3201188adef9`  |
| 1937   | No file  | `3201188adef9`  |
| 1933   | No file  | `3201188adef9`  |
| 1927   | No file  | `3201188adef9`  |
| 1921   | No file  | `3201188adef9`  |
| 1914   | No file  | `3201188adef9`  |
| 1908   | No file  | `3201188adef9`  |
| 1897   | No file  | `3201188adef9`  |
| 1892   | No file  | `3201188adef9`  |
| 1886   | No file  | `3201188adef9`  |
| 1881   | No file  | `3201188adef9`  |
| 1871   | No file  | `3201188adef9`  |
| 1866   | No file  | `3201188adef9`  |
| 1862   | No file  | `3201188adef9`  |
| 1854   | No file  | `3201188adef9`  |
| 1846   | No file  | `3201188adef9`  |
| 1838   | No file  | `3201188adef9`  |
| 1832   | No file  | `3201188adef9`  |
| 1826   | No file  | `3201188adef9`  |
| 1822   | No file  | `3201188adef9`  |
| 1818   | No file  | `3201188adef9`  |
| 1804   | No file  | `3201188adef9`  |
| 1794   | No file  | `3201188adef9`  |
| 1790   | No file  | `3201188adef9`  |
| 1784   | No file  | `3201188adef9`  |
| 1774   | No file  | `3201188adef9`  |
| 1771   | No file  | `3201188adef9`  |
| 1762   | No file  | `3201188adef9`  |
| 1759   | No file  | `3201188adef9`  |
| 1754   | No file  | `3201188adef9`  |
| 1749   | No file  | `3201188adef9`  |
| 1743   | No file  | `3201188adef9`  |
| 1737   | No file  | `3201188adef9`  |
| 1731   | No file  | `3201188adef9`  |
| 1725   | No file  | `3201188adef9`  |
| 1717   | No file  | `3201188adef9`  |
| 1710   | No file  | `3201188adef9`  |
| 1704   | No file  | `3201188adef9`  |
| 1698   | No file  | `3201188adef9`  |
| 1690   | No file  | `3201188adef9`  |
| 1685   | No file  | `3201188adef9`  |
| 1680   | No file  | `3201188adef9`  |
| 1674   | No file  | `3201188adef9`  |
| 1668   | No file  | `3201188adef9`  |
| 1659   | No file  | `3201188adef9`  |
| 1649   | No file  | `3201188adef9`  |
| 1642   | No file  | `3201188adef9`  |
| 1636   | No file  | `3201188adef9`  |
| 1628   | No file  | `3201188adef9`  |
| 1622   | No file  | `3201188adef9`  |
| 1614   | No file  | `3201188adef9`  |
| 1608   | No file  | `3201188adef9`  |
| 1602   | No file  | `3201188adef9`  |
| 1598   | No file  | `3201188adef9`  |
| 1594   | No file  | `3201188adef9`  |
| 1590   | No file  | `3201188adef9`  |
| 1587   | No file  | `3201188adef9`  |
| 1584   | No file  | `3201188adef9`  |
| 1579   | No file  | `3201188adef9`  |
| 1572   | No file  | `3201188adef9`  |
| 1565   | No file  | `3201188adef9`  |
| 1559   | No file  | `3201188adef9`  |
| 1554   | No file  | `3201188adef9`  |
| 1547   | No file  | `3201188adef9`  |
| 1537   | No file  | `3201188adef9`  |
| 1529   | No file  | `3201188adef9`  |
| 1524   | No file  | `3201188adef9`  |
| 1519   | No file  | `3201188adef9`  |
| 1509   | No file  | `3201188adef9`  |
| 1506   | No file  | `3201188adef9`  |
| 1504   | No file  | `3201188adef9`  |
| 1500   | No file  | `3201188adef9`  |
| 1493   | No file  | `3201188adef9`  |
| 1489   | No file  | `3201188adef9`  |
| 1485   | No file  | `3201188adef9`  |
| 1481   | No file  | `3201188adef9`  |
| 1474   | No file  | `3201188adef9`  |
| 1466   | No file  | `3201188adef9`  |
| 1462   | No file  | `3201188adef9`  |
| 1459   | No file  | `3201188adef9`  |
| 1453   | No file  | `3201188adef9`  |
| 1450   | No file  | `3201188adef9`  |
| 1445   | No file  | `3201188adef9`  |
| 1439   | No file  | `3201188adef9`  |
| 1433   | No file  | `3201188adef9`  |
| 1430   | No file  | `3201188adef9`  |
| 1426   | No file  | `3201188adef9`  |
| 1421   | No file  | `3201188adef9`  |
| 1417   | No file  | `3201188adef9`  |
| 1416   | No file  | `3201188adef9`  |
| 1409   | No file  | `3201188adef9`  |
| 1405   | No file  | `3201188adef9`  |
| 1401   | No file  | `3201188adef9`  |
| 1396   | No file  | `3201188adef9`  |
| 1391   | No file  | `3201188adef9`  |
| 1390   | No file  | `3201188adef9`  |
| 1386   | No file  | `3201188adef9`  |
| 1381   | No file  | `3201188adef9`  |
| 1379   | No file  | `3201188adef9`  |
| 1372   | No file  | `3201188adef9`  |
| 1366   | No file  | `3201188adef9`  |
| 1364   | No file  | `3201188adef9`  |
| 1363   | No file  | `3201188adef9`  |
| 1360   | No file  | `3201188adef9`  |
| 1358   | No file  | `3201188adef9`  |
| 1355   | No file  | `3201188adef9`  |
| 1351   | No file  | `3201188adef9`  |
| 1348   | No file  | `3201188adef9`  |
| 1346   | No file  | `3201188adef9`  |
| 1341   | No file  | `3201188adef9`  |
| 1340   | No file  | `3201188adef9`  |
| 1338   | No file  | `3201188adef9`  |
| 1335   | No file  | `3201188adef9`  |
| 1333   | No file  | `3201188adef9`  |
| 1329   | No file  | `3201188adef9`  |
| 1327   | No file  | `3201188adef9`  |
| 1324   | No file  | `3201188adef9`  |
| 1321   | No file  | `3201188adef9`  |
| 1319   | No file  | `3201188adef9`  |
| 1318   | No file  | `3201188adef9`  |
| 1316   | No file  | `3201188adef9`  |
| 1313   | No file  | `3201188adef9`  |
| 1311   | No file  | `3201188adef9`  |
| 1309   | No file  | `3201188adef9`  |
| 1304   | No file  | `3201188adef9`  |
| 1292   | No file  | `3201188adef9`  |
| 1286   | No file  | `3201188adef9`  |
| 1280   | No file  | `3201188adef9`  |
| 1276   | No file  | `3201188adef9`  |
| 1267   | No file  | `3201188adef9`  |
| 1261   | No file  | `3201188adef9`  |
| 1256   | No file  | `3201188adef9`  |
| 1250   | No file  | `3201188adef9`  |
| 1246   | No file  | `3201188adef9`  |
| 1239   | No file  | `3201188adef9`  |
| 1230   | No file  | `3201188adef9`  |
| 1226   | No file  | `3201188adef9`  |
| 1220   | No file  | `3201188adef9`  |
| 1217   | No file  | `3201188adef9`  |
| 1211   | No file  | `3201188adef9`  |
| 1210   | No file  | `3201188adef9`  |
| 1208   | No file  | `3201188adef9`  |
| 1203   | No file  | `3201188adef9`  |
| 1197   | No file  | `3201188adef9`  |
| 1194   | No file  | `3201188adef9`  |
| 1192   | No file  | `3201188adef9`  |
| 1187   | No file  | `3201188adef9`  |
| 1183   | No file  | `3201188adef9`  |
| 1177   | No file  | `3201188adef9`  |
| 1173   | No file  | `3201188adef9`  |
| 1167   | No file  | `3201188adef9`  |
| 1164   | No file  | `3201188adef9`  |
| 1156   | No file  | `3201188adef9`  |
| 1149   | No file  | `3201188adef9`  |
| 1144   | No file  | `3201188adef9`  |
| 1137   | No file  | `3201188adef9`  |
| 1132   | No file  | `3201188adef9`  |
| 1127   | No file  | `3201188adef9`  |
| 1122   | No file  | `3201188adef9`  |
| 1118   | No file  | `3201188adef9`  |
| 1114   | No file  | `3201188adef9`  |
| 1109   | No file  | `3201188adef9`  |
| 1102   | No file  | `3201188adef9`  |
| 1096   | No file  | `3201188adef9`  |
| 1088   | No file  | `3201188adef9`  |
| 1081   | No file  | `3201188adef9`  |
| 1076   | No file  | `3201188adef9`  |
| 1069   | No file  | `3201188adef9`  |
| 1064   | No file  | `3201188adef9`  |
| 1058   | No file  | `3201188adef9`  |
| 1051   | No file  | `3201188adef9`  |
| 1044   | No file  | `3201188adef9`  |
| 1036   | No file  | `3201188adef9`  |
| 1026   | No file  | `3201188adef9`  |
| 1016   | No file  | `3201188adef9`  |
| 1009   | No file  | `3201188adef9`  |
| 1005   | No file  | `3201188adef9`  |
| 1000   | No file  | `3201188adef9`  |
| 998    | No file  | `3201188adef9`  |
| 990    | No file  | `3201188adef9`  |
| 979    | No file  | `3201188adef9`  |
| 972    | No file  | `3201188adef9`  |
| 963    | No file  | `3201188adef9`  |
| 955    | No file  | `3201188adef9`  |
| 946    | No file  | `3201188adef9`  |
| 938    | No file  | `3201188adef9`  |
| 927    | No file  | `3201188adef9`  |
| 911    | No file  | `3201188adef9`  |
| 904    | No file  | `3201188adef9`  |
| 899    | No file  | `3201188adef9`  |
| 894    | No file  | `3201188adef9`  |
| 885    | No file  | `3201188adef9`  |
| 879    | No file  | `3201188adef9`  |
| 872    | No file  | `3201188adef9`  |
| 864    | No file  | `3201188adef9`  |
| 855    | No file  | `3201188adef9`  |
| 853    | No file  | `3201188adef9`  |
| 845    | No file  | `3201188adef9`  |
| 837    | No file  | `3201188adef9`  |
| 829    | No file  | `3201188adef9`  |
| 822    | No file  | `3201188adef9`  |
| 814    | No file  | `3201188adef9`  |
| 805    | No file  | `3201188adef9`  |
| 794    | No file  | `3201188adef9`  |
| 787    | No file  | `3201188adef9`  |
| 780    | No file  | `3201188adef9`  |
| 771    | No file  | `3201188adef9`  |
| 760    | No file  | `3201188adef9`  |
| 748    | No file  | `3201188adef9`  |
| 741    | No file  | `3201188adef9`  |
| 736    | No file  | `3201188adef9`  |
| 731    | No file  | `3201188adef9`  |
| 723    | No file  | `3201188adef9`  |
| 711    | No file  | `3201188adef9`  |
| 707    | No file  | `3201188adef9`  |
| 697    | No file  | `3201188adef9`  |
| 689    | No file  | `3201188adef9`  |
| 683    | No file  | `3201188adef9`  |
| 678    | No file  | `3201188adef9`  |
| 670    | No file  | `3201188adef9`  |
| 661    | No file  | `3201188adef9`  |
| 656    | No file  | `3201188adef9`  |
| 652    | No file  | `3201188adef9`  |
| 643    | No file  | `3201188adef9`  |
| 637    | No file  | `3201188adef9`  |
| 630    | No file  | `3201188adef9`  |
| 627    | No file  | `3201188adef9`  |
| 621    | No file  | `3201188adef9`  |
| 617    | No file  | `3201188adef9`  |
| 615    | No file  | `3201188adef9`  |
| 606    | No file  | `3201188adef9`  |
| 599    | No file  | `3201188adef9`  |
| 592    | No file  | `3201188adef9`  |
| 586    | No file  | `3201188adef9`  |
| 577    | No file  | `3201188adef9`  |
| 569    | No file  | `3201188adef9`  |
| 561    | No file  | `3201188adef9`  |
| 554    | No file  | `3201188adef9`  |
| 542    | No file  | `3201188adef9`  |
| 532    | No file  | `3201188adef9`  |
| 531    | No file  | `3201188adef9`  |
| 526    | No file  | `3201188adef9`  |
| 521    | No file  | `3201188adef9`  |
| 517    | No file  | `3201188adef9`  |
| 510    | No file  | `3201188adef9`  |
| 508    | No file  | `3201188adef9`  |
| 504    | No file  | `3201188adef9`  |
| 497    | No file  | `3201188adef9`  |
| 491    | No file  | `3201188adef9`  |
| 485    | No file  | `3201188adef9`  |
| 478    | No file  | `3201188adef9`  |
| 472    | No file  | `3201188adef9`  |
| 466    | No file  | `3201188adef9`  |
| 457    | No file  | `3201188adef9`  |
| 452    | No file  | `3201188adef9`  |
| 449    | No file  | `3201188adef9`  |
| 435    | No file  | `3201188adef9`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                |
| --------------------- | -------- | ------------------- |
| `languagedata_en.loc` | Optional | Item names (type 0) |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of items                               |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed, in no key order         |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (9 bytes)

| Offset  | Type | Field        | Notes                                                                      |
| ------- | ---- | ------------ | -------------------------------------------------------------------------- |
| `+0x00` | u32  | category_key | The `autousebuffitemcategoryinfo.bss` category; see Categories             |
| `+0x04` | u32  | item_key     | The item (LOC type 0 name); unique per row, top byte `0` on every row      |
| `+0x08` | u8   | unknown_08   | `1` on 892 of 912 rows (client 3482); see Open Questions                   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                              |
| ------- | ------------------ | ------------ | ---------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on client 3482 |
| `+0x04` | pstr[string_count] | strings      | Empty                              |

## Layout 2

No `unknown_08`: a row is 8 bytes. Only the Row differs from Layout 3.

### Row (8 bytes)

| Offset  | Type | Field        | Notes |
| ------- | ---- | ------------ | ----- |
| `+0x00` | u32  | category_key |       |
| `+0x04` | u32  | item_key     |       |

## Layout 1

Client 1945 has 37 rows of 5 bytes, with the item first. Only the Row differs
from Layout 3.

### Row (5 bytes)

| Offset  | Type | Field          | Notes                                        |
| ------- | ---- | -------------- | -------------------------------------------- |
| `+0x00` | u32  | item_key       |                                              |
| `+0x04` | u8   | category_index | `0` to `3`: the later `category_key` minus 1 |

32 of the 37 items are also in the file of client 1969, each with a
`category_key` one above its `category_index`: the Cron Meals go from `0` to
`1`, the draughts from `1` to `2`, the perfumes from `2` to `3`. Client 1945 has
no `autousebuffitemcategoryinfo.bss`.

## Categories

`autousebuffitemcategoryinfo.bss` holds the nine category keys `1` to `9`,
each with a Korean name in its string table and an English name in LOC
type 118. Every `category_key` of this file is one of them, and the items
of each key fit its name. Counts are from client 3482.

| `category_key` | Korean name (`autousebuffitemcategoryinfo.bss`) | Items | Examples                                       |
| -------------- | ----------------------------------------------- | ----- | ---------------------------------------------- |
| 1              | `크론 정식 /음식` (Cron Meal / food)            | 270   | Crispy Stir-Fried Vegetables, Savory Sungnyung |
| 2              | `영약 / 비약` (draughts / elixirs)              | 263   | [Party] Merciless Sky Elixir                   |
| 3              | `향수` (perfumes)                               | 36    | Perfume of Charm                               |
| 4              | `별채 주문서` (annex scrolls)                   | 2     | [Scroll] Turning Gates, [Scroll] Body Enhancement |
| 5              | `모험의 가호 주문서` (adventure boon scroll)    | 1     | [Scroll] Adventure's Boon                      |
| 6              | `영물의 축복` (mystic beast blessings)          | 6     | Blessing of Mystic Beasts - All AP             |
| 7              | `황금 축복` (golden blessings)                  | 8     | [Event] Golden Blessing of Agris               |
| 8              | `주문서` (scrolls)                              | 107   | Max HP Increase Scroll, Mercenary's Skill (60 min) |
| 9              | `기타` (other)                                  | 219   | [Event] Pineapple Skewer                       |

## Open Questions

### What `unknown_08` Holds

`unknown_08` is `1` on 892 rows, `15` on the ten Harmony Draughts (item
keys `1399` to `1408`) and `4` on the ten Draughts `1389` to `1398`
(Fury, Adaptation, Potential, Corruption, Berserk and their Immortal
versions) on client 3482. The window groups each category's items by a
`buffCategory` (`ToClient_getAutoUseBuffItemBuffCategory(categoryKey,
groupIndex)`), which could be this byte or come from the item's buff.
