# `landscapepaintingdropstaticstatus.bss` Format

## Purpose

The landscape paintings of the `Panel_Window_LandscapePaintingDrop`
window: one row per painting with its Korean name, a list of characters and
the treasure item piece the window names for it. The window Lua
(`panel_window_landscapepaintingdrop_1.luac`) reads a painting by its type
through `ToClient_landscapePaintingDropString(type)` (the name) and
`ToClient_landscapePaintingDropItemEnchantKey(type)` (the drop item), and
the paints that charge it through
`ToClient_getItemLandScapePaintingChargeByIndex(type, index)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes  | Records                 | Row bytes |
| ------ | -------------- | --------------------------------------- | ------ | ----------------------- | --------- |
| 3      | 3561 and later | `landscapepaintingdropstaticstatus.bss` | 33,816 | 14 Row, 4,160 Character | 8         |
| 2      | 3387 to 3537   | `landscapepaintingdropstaticstatus.bss` | 15,776 | 3,810 Character, 14 Row | 4         |
| 1      | 3012 to 3381   | `landscapepaintingdropstaticstatus.bss` | 10,926 | 2,628 Character, 12 Row | 4         |

| Layout | File                                    | Known            | Unknown         |
| ------ | --------------------------------------- | ---------------- | --------------- |
| 3      | `landscapepaintingdropstaticstatus.bss` | 29,600 B (87.5%) | 4,216 B (12.5%) |
| 2      | `landscapepaintingdropstaticstatus.bss` | 11,910 B (75.5%) | 3,866 B (24.5%) |
| 1      | `landscapepaintingdropstaticstatus.bss` | 8,250 B (75.5%)  | 2,676 B (24.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `ff1ae86386f0`  |
| 3561   | Layout 3 | `ff1ae86386f0`  |
| 3537   | Layout 2 | `ff1ae86386f0`  |
| 3483   | Layout 2 | `ff1ae86386f0`  |
| 3482   | Layout 2 | `ff1ae86386f0`  |
| 3474   | Layout 2 | `ff1ae86386f0`  |
| 3473   | Layout 2 | `ff1ae86386f0`  |
| 3464   | Layout 2 | `ff1ae86386f0`  |
| 3458   | Layout 2 | `ff1ae86386f0`  |
| 3454   | Layout 2 | `ff1ae86386f0`  |
| 3444   | Layout 2 | `ff1ae86386f0`  |
| 3435   | Layout 2 | `ff1ae86386f0`  |
| 3426   | Layout 2 | `ff1ae86386f0`  |
| 3418   | Layout 2 | `ff1ae86386f0`  |
| 3412   | Layout 2 | `ff1ae86386f0`  |
| 3402   | Layout 2 | `ff1ae86386f0`  |
| 3396   | Layout 2 | `ff1ae86386f0`  |
| 3387   | Layout 2 | `ff1ae86386f0`  |
| 3381   | Layout 1 | `ff1ae86386f0`  |
| 3373   | Layout 1 | `ff1ae86386f0`  |
| 3364   | Layout 1 | `ff1ae86386f0`  |
| 3356   | Layout 1 | `ff1ae86386f0`  |
| 3349   | Layout 1 | `ff1ae86386f0`  |
| 3342   | Layout 1 | `ff1ae86386f0`  |
| 3335   | Layout 1 | `ff1ae86386f0`  |
| 3326   | Layout 1 | `ff1ae86386f0`  |
| 3321   | Layout 1 | `ff1ae86386f0`  |
| 3314   | Layout 1 | `ff1ae86386f0`  |
| 3303   | Layout 1 | `ff1ae86386f0`  |
| 3302   | Layout 1 | `ff1ae86386f0`  |
| 3293   | Layout 1 | `ff1ae86386f0`  |
| 3283   | Layout 1 | `ff1ae86386f0`  |
| 3275   | Layout 1 | `ff1ae86386f0`  |
| 3267   | Layout 1 | `ff1ae86386f0`  |
| 3258   | Layout 1 | `ff1ae86386f0`  |
| 3251   | Layout 1 | `ff1ae86386f0`  |
| 3242   | Layout 1 | `ff1ae86386f0`  |
| 3235   | Layout 1 | `ff1ae86386f0`  |
| 3229   | Layout 1 | `ff1ae86386f0`  |
| 3212   | Layout 1 | `ff1ae86386f0`  |
| 3203   | Layout 1 | `ff1ae86386f0`  |
| 3193   | Layout 1 | `ff1ae86386f0`  |
| 3186   | Layout 1 | `ff1ae86386f0`  |
| 3177   | Layout 1 | `ff1ae86386f0`  |
| 3169   | Layout 1 | `ff1ae86386f0`  |
| 3158   | Layout 1 | `ff1ae86386f0`  |
| 3151   | Layout 1 | `ff1ae86386f0`  |
| 3144   | Layout 1 | `ff1ae86386f0`  |
| 3133   | Layout 1 | `ff1ae86386f0`  |
| 3125   | Layout 1 | `ff1ae86386f0`  |
| 3118   | Layout 1 | `ff1ae86386f0`  |
| 3111   | Layout 1 | `ff1ae86386f0`  |
| 3103   | Layout 1 | `ff1ae86386f0`  |
| 3095   | Layout 1 | `ff1ae86386f0`  |
| 3086   | Layout 1 | `ff1ae86386f0`  |
| 3072   | Layout 1 | `ff1ae86386f0`  |
| 3062   | Layout 1 | `ff1ae86386f0`  |
| 3052   | Layout 1 | `ff1ae86386f0`  |
| 3045   | Layout 1 | `ff1ae86386f0`  |
| 3037   | Layout 1 | `ff1ae86386f0`  |
| 3030   | Layout 1 | `ff1ae86386f0`  |
| 3021   | Layout 1 | `ff1ae86386f0`  |
| 3012   | Layout 1 | `ff1ae86386f0`  |
| 3002   | No file  | `ff1ae86386f0`  |
| 2995   | No file  | `ff1ae86386f0`  |
| 2987   | No file  | `ff1ae86386f0`  |
| 2978   | No file  | `ff1ae86386f0`  |
| 2970   | No file  | `ff1ae86386f0`  |
| 2959   | No file  | `ff1ae86386f0`  |
| 2951   | No file  | `ff1ae86386f0`  |
| 2942   | No file  | `ff1ae86386f0`  |
| 2935   | No file  | `ff1ae86386f0`  |
| 2932   | No file  | `ff1ae86386f0`  |
| 2923   | No file  | `ff1ae86386f0`  |
| 2919   | No file  | `ff1ae86386f0`  |
| 2907   | No file  | `ff1ae86386f0`  |
| 2900   | No file  | `ff1ae86386f0`  |
| 2891   | No file  | `ff1ae86386f0`  |
| 2882   | No file  | `ff1ae86386f0`  |
| 2872   | No file  | `ff1ae86386f0`  |
| 2863   | No file  | `ff1ae86386f0`  |
| 2855   | No file  | `ff1ae86386f0`  |
| 2849   | No file  | `ff1ae86386f0`  |
| 2844   | No file  | `ff1ae86386f0`  |
| 2834   | No file  | `ff1ae86386f0`  |
| 2825   | No file  | `ff1ae86386f0`  |
| 2819   | No file  | `ff1ae86386f0`  |
| 2811   | No file  | `ff1ae86386f0`  |
| 2803   | No file  | `ff1ae86386f0`  |
| 2794   | No file  | `ff1ae86386f0`  |
| 2783   | No file  | `ff1ae86386f0`  |
| 2774   | No file  | `ff1ae86386f0`  |
| 2765   | No file  | `ff1ae86386f0`  |
| 2756   | No file  | `ff1ae86386f0`  |
| 2750   | No file  | `ff1ae86386f0`  |
| 2743   | No file  | `ff1ae86386f0`  |
| 2736   | No file  | `ff1ae86386f0`  |
| 2726   | No file  | `ff1ae86386f0`  |
| 2717   | No file  | `ff1ae86386f0`  |
| 2709   | No file  | `ff1ae86386f0`  |
| 2703   | No file  | `ff1ae86386f0`  |
| 2695   | No file  | `ff1ae86386f0`  |
| 2684   | No file  | `ff1ae86386f0`  |
| 2672   | No file  | `ff1ae86386f0`  |
| 2665   | No file  | `ff1ae86386f0`  |
| 2657   | No file  | `ff1ae86386f0`  |
| 2649   | No file  | `ff1ae86386f0`  |
| 2644   | No file  | `ff1ae86386f0`  |
| 2637   | No file  | `ff1ae86386f0`  |
| 2629   | No file  | `ff1ae86386f0`  |
| 2619   | No file  | `ff1ae86386f0`  |
| 2612   | No file  | `ff1ae86386f0`  |
| 2606   | No file  | `ff1ae86386f0`  |
| 2602   | No file  | `ff1ae86386f0`  |
| 2601   | No file  | `ff1ae86386f0`  |
| 2592   | No file  | `ff1ae86386f0`  |
| 2583   | No file  | `ff1ae86386f0`  |
| 2575   | No file  | `ff1ae86386f0`  |
| 2567   | No file  | `ff1ae86386f0`  |
| 2560   | No file  | `ff1ae86386f0`  |
| 2553   | No file  | `ff1ae86386f0`  |
| 2545   | No file  | `ff1ae86386f0`  |
| 2538   | No file  | `ff1ae86386f0`  |
| 2529   | No file  | `ff1ae86386f0`  |
| 2519   | No file  | `ff1ae86386f0`  |
| 2513   | No file  | `ff1ae86386f0`  |
| 2510   | No file  | `ff1ae86386f0`  |
| 2507   | No file  | `ff1ae86386f0`  |
| 2503   | No file  | `ff1ae86386f0`  |
| 2498   | No file  | `ff1ae86386f0`  |
| 2492   | No file  | `ff1ae86386f0`  |
| 2487   | No file  | `ff1ae86386f0`  |
| 2480   | No file  | `ff1ae86386f0`  |
| 2474   | No file  | `ff1ae86386f0`  |
| 2468   | No file  | `ff1ae86386f0`  |
| 2460   | No file  | `ff1ae86386f0`  |
| 2453   | No file  | `ff1ae86386f0`  |
| 2444   | No file  | `ff1ae86386f0`  |
| 2438   | No file  | `ff1ae86386f0`  |
| 2434   | No file  | `ff1ae86386f0`  |
| 2429   | No file  | `ff1ae86386f0`  |
| 2421   | No file  | `ff1ae86386f0`  |
| 2414   | No file  | `ff1ae86386f0`  |
| 2407   | No file  | `ff1ae86386f0`  |
| 2401   | No file  | `ff1ae86386f0`  |
| 2397   | No file  | `ff1ae86386f0`  |
| 2393   | No file  | `ff1ae86386f0`  |
| 2384   | No file  | `ff1ae86386f0`  |
| 2378   | No file  | `ff1ae86386f0`  |
| 2372   | No file  | `ff1ae86386f0`  |
| 2358   | No file  | `ff1ae86386f0`  |
| 2352   | No file  | `ff1ae86386f0`  |
| 2347   | No file  | `ff1ae86386f0`  |
| 2343   | No file  | `ff1ae86386f0`  |
| 2335   | No file  | `ff1ae86386f0`  |
| 2327   | No file  | `ff1ae86386f0`  |
| 2324   | No file  | `ff1ae86386f0`  |
| 2319   | No file  | `ff1ae86386f0`  |
| 2313   | No file  | `ff1ae86386f0`  |
| 2308   | No file  | `ff1ae86386f0`  |
| 2302   | No file  | `ff1ae86386f0`  |
| 2295   | No file  | `ff1ae86386f0`  |
| 2290   | No file  | `ff1ae86386f0`  |
| 2284   | No file  | `ff1ae86386f0`  |
| 2276   | No file  | `ff1ae86386f0`  |
| 2269   | No file  | `ff1ae86386f0`  |
| 2259   | No file  | `ff1ae86386f0`  |
| 2250   | No file  | `ff1ae86386f0`  |
| 2243   | No file  | `ff1ae86386f0`  |
| 2235   | No file  | `ff1ae86386f0`  |
| 2229   | No file  | `ff1ae86386f0`  |
| 2224   | No file  | `ff1ae86386f0`  |
| 2218   | No file  | `ff1ae86386f0`  |
| 2215   | No file  | `ff1ae86386f0`  |
| 2207   | No file  | `ff1ae86386f0`  |
| 2203   | No file  | `ff1ae86386f0`  |
| 2196   | No file  | `ff1ae86386f0`  |
| 2192   | No file  | `ff1ae86386f0`  |
| 2189   | No file  | `ff1ae86386f0`  |
| 2183   | No file  | `ff1ae86386f0`  |
| 2179   | No file  | `ff1ae86386f0`  |
| 2171   | No file  | `ff1ae86386f0`  |
| 2163   | No file  | `ff1ae86386f0`  |
| 2156   | No file  | `ff1ae86386f0`  |
| 2151   | No file  | `ff1ae86386f0`  |
| 2147   | No file  | `ff1ae86386f0`  |
| 2142   | No file  | `ff1ae86386f0`  |
| 2138   | No file  | `ff1ae86386f0`  |
| 2134   | No file  | `ff1ae86386f0`  |
| 2130   | No file  | `ff1ae86386f0`  |
| 2122   | No file  | `ff1ae86386f0`  |
| 2107   | No file  | `ff1ae86386f0`  |
| 2098   | No file  | `ff1ae86386f0`  |
| 2089   | No file  | `ff1ae86386f0`  |
| 2081   | No file  | `ff1ae86386f0`  |
| 2073   | No file  | `ff1ae86386f0`  |
| 2067   | No file  | `ff1ae86386f0`  |
| 2063   | No file  | `ff1ae86386f0`  |
| 2059   | No file  | `ff1ae86386f0`  |
| 2052   | No file  | `ff1ae86386f0`  |
| 2044   | No file  | `ff1ae86386f0`  |
| 2039   | No file  | `ff1ae86386f0`  |
| 2032   | No file  | `ff1ae86386f0`  |
| 2025   | No file  | `ff1ae86386f0`  |
| 2011   | No file  | `ff1ae86386f0`  |
| 2005   | No file  | `ff1ae86386f0`  |
| 2000   | No file  | `ff1ae86386f0`  |
| 1996   | No file  | `ff1ae86386f0`  |
| 1991   | No file  | `ff1ae86386f0`  |
| 1985   | No file  | `ff1ae86386f0`  |
| 1980   | No file  | `ff1ae86386f0`  |
| 1969   | No file  | `ff1ae86386f0`  |
| 1964   | No file  | `ff1ae86386f0`  |
| 1958   | No file  | `ff1ae86386f0`  |
| 1950   | No file  | `ff1ae86386f0`  |
| 1945   | No file  | `ff1ae86386f0`  |
| 1937   | No file  | `ff1ae86386f0`  |
| 1933   | No file  | `ff1ae86386f0`  |
| 1927   | No file  | `ff1ae86386f0`  |
| 1921   | No file  | `ff1ae86386f0`  |
| 1914   | No file  | `ff1ae86386f0`  |
| 1908   | No file  | `ff1ae86386f0`  |
| 1897   | No file  | `ff1ae86386f0`  |
| 1892   | No file  | `ff1ae86386f0`  |
| 1886   | No file  | `ff1ae86386f0`  |
| 1881   | No file  | `ff1ae86386f0`  |
| 1871   | No file  | `ff1ae86386f0`  |
| 1866   | No file  | `ff1ae86386f0`  |
| 1862   | No file  | `ff1ae86386f0`  |
| 1854   | No file  | `ff1ae86386f0`  |
| 1846   | No file  | `ff1ae86386f0`  |
| 1838   | No file  | `ff1ae86386f0`  |
| 1832   | No file  | `ff1ae86386f0`  |
| 1826   | No file  | `ff1ae86386f0`  |
| 1822   | No file  | `ff1ae86386f0`  |
| 1818   | No file  | `ff1ae86386f0`  |
| 1804   | No file  | `ff1ae86386f0`  |
| 1794   | No file  | `ff1ae86386f0`  |
| 1790   | No file  | `ff1ae86386f0`  |
| 1784   | No file  | `ff1ae86386f0`  |
| 1774   | No file  | `ff1ae86386f0`  |
| 1771   | No file  | `ff1ae86386f0`  |
| 1762   | No file  | `ff1ae86386f0`  |
| 1759   | No file  | `ff1ae86386f0`  |
| 1754   | No file  | `ff1ae86386f0`  |
| 1749   | No file  | `ff1ae86386f0`  |
| 1743   | No file  | `ff1ae86386f0`  |
| 1737   | No file  | `ff1ae86386f0`  |
| 1731   | No file  | `ff1ae86386f0`  |
| 1725   | No file  | `ff1ae86386f0`  |
| 1717   | No file  | `ff1ae86386f0`  |
| 1710   | No file  | `ff1ae86386f0`  |
| 1704   | No file  | `ff1ae86386f0`  |
| 1698   | No file  | `ff1ae86386f0`  |
| 1690   | No file  | `ff1ae86386f0`  |
| 1685   | No file  | `ff1ae86386f0`  |
| 1680   | No file  | `ff1ae86386f0`  |
| 1674   | No file  | `ff1ae86386f0`  |
| 1668   | No file  | `ff1ae86386f0`  |
| 1659   | No file  | `ff1ae86386f0`  |
| 1649   | No file  | `ff1ae86386f0`  |
| 1642   | No file  | `ff1ae86386f0`  |
| 1636   | No file  | `ff1ae86386f0`  |
| 1628   | No file  | `ff1ae86386f0`  |
| 1622   | No file  | `ff1ae86386f0`  |
| 1614   | No file  | `ff1ae86386f0`  |
| 1608   | No file  | `ff1ae86386f0`  |
| 1602   | No file  | `ff1ae86386f0`  |
| 1598   | No file  | `ff1ae86386f0`  |
| 1594   | No file  | `ff1ae86386f0`  |
| 1590   | No file  | `ff1ae86386f0`  |
| 1587   | No file  | `ff1ae86386f0`  |
| 1584   | No file  | `ff1ae86386f0`  |
| 1579   | No file  | `ff1ae86386f0`  |
| 1572   | No file  | `ff1ae86386f0`  |
| 1565   | No file  | `ff1ae86386f0`  |
| 1559   | No file  | `ff1ae86386f0`  |
| 1554   | No file  | `ff1ae86386f0`  |
| 1547   | No file  | `ff1ae86386f0`  |
| 1537   | No file  | `ff1ae86386f0`  |
| 1529   | No file  | `ff1ae86386f0`  |
| 1524   | No file  | `ff1ae86386f0`  |
| 1519   | No file  | `ff1ae86386f0`  |
| 1509   | No file  | `ff1ae86386f0`  |
| 1506   | No file  | `ff1ae86386f0`  |
| 1504   | No file  | `ff1ae86386f0`  |
| 1500   | No file  | `ff1ae86386f0`  |
| 1493   | No file  | `ff1ae86386f0`  |
| 1489   | No file  | `ff1ae86386f0`  |
| 1485   | No file  | `ff1ae86386f0`  |
| 1481   | No file  | `ff1ae86386f0`  |
| 1474   | No file  | `ff1ae86386f0`  |
| 1466   | No file  | `ff1ae86386f0`  |
| 1462   | No file  | `ff1ae86386f0`  |
| 1459   | No file  | `ff1ae86386f0`  |
| 1453   | No file  | `ff1ae86386f0`  |
| 1450   | No file  | `ff1ae86386f0`  |
| 1445   | No file  | `ff1ae86386f0`  |
| 1439   | No file  | `ff1ae86386f0`  |
| 1433   | No file  | `ff1ae86386f0`  |
| 1430   | No file  | `ff1ae86386f0`  |
| 1426   | No file  | `ff1ae86386f0`  |
| 1421   | No file  | `ff1ae86386f0`  |
| 1417   | No file  | `ff1ae86386f0`  |
| 1416   | No file  | `ff1ae86386f0`  |
| 1409   | No file  | `ff1ae86386f0`  |
| 1405   | No file  | `ff1ae86386f0`  |
| 1401   | No file  | `ff1ae86386f0`  |
| 1396   | No file  | `ff1ae86386f0`  |
| 1391   | No file  | `ff1ae86386f0`  |
| 1390   | No file  | `ff1ae86386f0`  |
| 1386   | No file  | `ff1ae86386f0`  |
| 1381   | No file  | `ff1ae86386f0`  |
| 1379   | No file  | `ff1ae86386f0`  |
| 1372   | No file  | `ff1ae86386f0`  |
| 1366   | No file  | `ff1ae86386f0`  |
| 1364   | No file  | `ff1ae86386f0`  |
| 1363   | No file  | `ff1ae86386f0`  |
| 1360   | No file  | `ff1ae86386f0`  |
| 1358   | No file  | `ff1ae86386f0`  |
| 1355   | No file  | `ff1ae86386f0`  |
| 1351   | No file  | `ff1ae86386f0`  |
| 1348   | No file  | `ff1ae86386f0`  |
| 1346   | No file  | `ff1ae86386f0`  |
| 1341   | No file  | `ff1ae86386f0`  |
| 1340   | No file  | `ff1ae86386f0`  |
| 1338   | No file  | `ff1ae86386f0`  |
| 1335   | No file  | `ff1ae86386f0`  |
| 1333   | No file  | `ff1ae86386f0`  |
| 1329   | No file  | `ff1ae86386f0`  |
| 1327   | No file  | `ff1ae86386f0`  |
| 1324   | No file  | `ff1ae86386f0`  |
| 1321   | No file  | `ff1ae86386f0`  |
| 1319   | No file  | `ff1ae86386f0`  |
| 1318   | No file  | `ff1ae86386f0`  |
| 1316   | No file  | `ff1ae86386f0`  |
| 1313   | No file  | `ff1ae86386f0`  |
| 1311   | No file  | `ff1ae86386f0`  |
| 1309   | No file  | `ff1ae86386f0`  |
| 1304   | No file  | `ff1ae86386f0`  |
| 1292   | No file  | `ff1ae86386f0`  |
| 1286   | No file  | `ff1ae86386f0`  |
| 1280   | No file  | `ff1ae86386f0`  |
| 1276   | No file  | `ff1ae86386f0`  |
| 1267   | No file  | `ff1ae86386f0`  |
| 1261   | No file  | `ff1ae86386f0`  |
| 1256   | No file  | `ff1ae86386f0`  |
| 1250   | No file  | `ff1ae86386f0`  |
| 1246   | No file  | `ff1ae86386f0`  |
| 1239   | No file  | `ff1ae86386f0`  |
| 1230   | No file  | `ff1ae86386f0`  |
| 1226   | No file  | `ff1ae86386f0`  |
| 1220   | No file  | `ff1ae86386f0`  |
| 1217   | No file  | `ff1ae86386f0`  |
| 1211   | No file  | `ff1ae86386f0`  |
| 1210   | No file  | `ff1ae86386f0`  |
| 1208   | No file  | `ff1ae86386f0`  |
| 1203   | No file  | `ff1ae86386f0`  |
| 1197   | No file  | `ff1ae86386f0`  |
| 1194   | No file  | `ff1ae86386f0`  |
| 1192   | No file  | `ff1ae86386f0`  |
| 1187   | No file  | `ff1ae86386f0`  |
| 1183   | No file  | `ff1ae86386f0`  |
| 1177   | No file  | `ff1ae86386f0`  |
| 1173   | No file  | `ff1ae86386f0`  |
| 1167   | No file  | `ff1ae86386f0`  |
| 1164   | No file  | `ff1ae86386f0`  |
| 1156   | No file  | `ff1ae86386f0`  |
| 1149   | No file  | `ff1ae86386f0`  |
| 1144   | No file  | `ff1ae86386f0`  |
| 1137   | No file  | `ff1ae86386f0`  |
| 1132   | No file  | `ff1ae86386f0`  |
| 1127   | No file  | `ff1ae86386f0`  |
| 1122   | No file  | `ff1ae86386f0`  |
| 1118   | No file  | `ff1ae86386f0`  |
| 1114   | No file  | `ff1ae86386f0`  |
| 1109   | No file  | `ff1ae86386f0`  |
| 1102   | No file  | `ff1ae86386f0`  |
| 1096   | No file  | `ff1ae86386f0`  |
| 1088   | No file  | `ff1ae86386f0`  |
| 1081   | No file  | `ff1ae86386f0`  |
| 1076   | No file  | `ff1ae86386f0`  |
| 1069   | No file  | `ff1ae86386f0`  |
| 1064   | No file  | `ff1ae86386f0`  |
| 1058   | No file  | `ff1ae86386f0`  |
| 1051   | No file  | `ff1ae86386f0`  |
| 1044   | No file  | `ff1ae86386f0`  |
| 1036   | No file  | `ff1ae86386f0`  |
| 1026   | No file  | `ff1ae86386f0`  |
| 1016   | No file  | `ff1ae86386f0`  |
| 1009   | No file  | `ff1ae86386f0`  |
| 1005   | No file  | `ff1ae86386f0`  |
| 1000   | No file  | `ff1ae86386f0`  |
| 998    | No file  | `ff1ae86386f0`  |
| 990    | No file  | `ff1ae86386f0`  |
| 979    | No file  | `ff1ae86386f0`  |
| 972    | No file  | `ff1ae86386f0`  |
| 963    | No file  | `ff1ae86386f0`  |
| 955    | No file  | `ff1ae86386f0`  |
| 946    | No file  | `ff1ae86386f0`  |
| 938    | No file  | `ff1ae86386f0`  |
| 927    | No file  | `ff1ae86386f0`  |
| 911    | No file  | `ff1ae86386f0`  |
| 904    | No file  | `ff1ae86386f0`  |
| 899    | No file  | `ff1ae86386f0`  |
| 894    | No file  | `ff1ae86386f0`  |
| 885    | No file  | `ff1ae86386f0`  |
| 879    | No file  | `ff1ae86386f0`  |
| 872    | No file  | `ff1ae86386f0`  |
| 864    | No file  | `ff1ae86386f0`  |
| 855    | No file  | `ff1ae86386f0`  |
| 853    | No file  | `ff1ae86386f0`  |
| 845    | No file  | `ff1ae86386f0`  |
| 837    | No file  | `ff1ae86386f0`  |
| 829    | No file  | `ff1ae86386f0`  |
| 822    | No file  | `ff1ae86386f0`  |
| 814    | No file  | `ff1ae86386f0`  |
| 805    | No file  | `ff1ae86386f0`  |
| 794    | No file  | `ff1ae86386f0`  |
| 787    | No file  | `ff1ae86386f0`  |
| 780    | No file  | `ff1ae86386f0`  |
| 771    | No file  | `ff1ae86386f0`  |
| 760    | No file  | `ff1ae86386f0`  |
| 748    | No file  | `ff1ae86386f0`  |
| 741    | No file  | `ff1ae86386f0`  |
| 736    | No file  | `ff1ae86386f0`  |
| 731    | No file  | `ff1ae86386f0`  |
| 723    | No file  | `ff1ae86386f0`  |
| 711    | No file  | `ff1ae86386f0`  |
| 707    | No file  | `ff1ae86386f0`  |
| 697    | No file  | `ff1ae86386f0`  |
| 689    | No file  | `ff1ae86386f0`  |
| 683    | No file  | `ff1ae86386f0`  |
| 678    | No file  | `ff1ae86386f0`  |
| 670    | No file  | `ff1ae86386f0`  |
| 661    | No file  | `ff1ae86386f0`  |
| 656    | No file  | `ff1ae86386f0`  |
| 652    | No file  | `ff1ae86386f0`  |
| 643    | No file  | `ff1ae86386f0`  |
| 637    | No file  | `ff1ae86386f0`  |
| 630    | No file  | `ff1ae86386f0`  |
| 627    | No file  | `ff1ae86386f0`  |
| 621    | No file  | `ff1ae86386f0`  |
| 617    | No file  | `ff1ae86386f0`  |
| 615    | No file  | `ff1ae86386f0`  |
| 606    | No file  | `ff1ae86386f0`  |
| 599    | No file  | `ff1ae86386f0`  |
| 592    | No file  | `ff1ae86386f0`  |
| 586    | No file  | `ff1ae86386f0`  |
| 577    | No file  | `ff1ae86386f0`  |
| 569    | No file  | `ff1ae86386f0`  |
| 561    | No file  | `ff1ae86386f0`  |
| 554    | No file  | `ff1ae86386f0`  |
| 542    | No file  | `ff1ae86386f0`  |
| 532    | No file  | `ff1ae86386f0`  |
| 531    | No file  | `ff1ae86386f0`  |
| 526    | No file  | `ff1ae86386f0`  |
| 521    | No file  | `ff1ae86386f0`  |
| 517    | No file  | `ff1ae86386f0`  |
| 510    | No file  | `ff1ae86386f0`  |
| 508    | No file  | `ff1ae86386f0`  |
| 504    | No file  | `ff1ae86386f0`  |
| 497    | No file  | `ff1ae86386f0`  |
| 491    | No file  | `ff1ae86386f0`  |
| 485    | No file  | `ff1ae86386f0`  |
| 478    | No file  | `ff1ae86386f0`  |
| 472    | No file  | `ff1ae86386f0`  |
| 466    | No file  | `ff1ae86386f0`  |
| 457    | No file  | `ff1ae86386f0`  |
| 452    | No file  | `ff1ae86386f0`  |
| 449    | No file  | `ff1ae86386f0`  |
| 435    | No file  | `ff1ae86386f0`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                      |
| --------------------- | -------- | --------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Painting names (type 126) and drop item names (type 0)    |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key` to a u32. The hex in an `unknown_<hex>` name is the offset in Layout 2.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of paintings; `14` on client 3482      |
| `+0x08`             | Row[row_count] | rows         | See Row; in type order                        |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 17 bytes + characters)

| Offset            | Type             | Field                   | Notes                                                                          |
| ----------------- | ---------------- | ----------------------- | ------------------------------------------------------------------------------ |
| `+0x00`           | u8               | landscape_painting_type | The painting, `0` to `13`; LOC type 126 name. See Paintings                    |
| `+0x01`           | u32              | unknown_01              | `30009` plus `landscape_painting_type` on every row (client 3482)              |
| `+0x05`           | u32              | name_index              | Index into `strings`: the Korean name; equal to the type on every row          |
| `+0x09`           | u32              | character_count         | Number of `characters`; `259` to `309` on client 3561                         |
| `+0x0D`           | Character[character_count] | characters    | See Character                                                                  |
| `characters+0x00` | u32              | drop_item_key           | The treasure piece (LOC type 0 name); the window opens the drop search on its name |

### Character (8 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | character_key | A [`characterstatic.dbss`](../dbss/characterstatic_dbss.md) character; see The Listed Characters |
| `+0x04` | u8   | unknown_02    | `3` on every entry of clients 3251, 3537 and 3561            |
| `+0x05` | bytes[3] | padding_05 | Alignment, fills the entry up to 8 bytes: `01 00 00` on every entry of client 3561, see Notes |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                            |
| ------- | ------------------ | ------------ | ------------------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings; `14` on client 3482           |
| `+0x04` | pstr[string_count] | strings      | The Korean painting names, UTF-16LE, in row order |

## Layout 2

A listed character is 4 bytes: `character_key` is a u16, and one byte
of padding follows `unknown_02`.

### Character (4 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u8   | unknown_02 | |
| `+0x03` | u8   | padding_05 | Alignment, see Notes |

## Layout 1

No `drop_item_key`: the row ends with the `characters` list. 12 paintings
on client 3251. Only the Row differs from Layout 2.

### Row (variable: 13 bytes + characters)

| Offset  | Type            | Field                   | Notes |
| ------- | --------------- | ----------------------- | ----- |
| `+0x00` | u8              | landscape_painting_type |       |
| `+0x01` | u32             | unknown_01              |       |
| `+0x05` | u32             | name_index              |       |
| `+0x09` | u32             | character_count         |       |
| `+0x0D` | Character[character_count] | characters   |       |

## Paintings

Client 3482, in file order. The type is the index the window Lua passes
to every `ToClient_*LandScapePainting*` call; its `_indexForType` table
names the same order with the `__eLandscapePaintingType_*` members, whose
numbers are not in the Lua. LOC type 126 `str_id1` is the type.

| Type | LOC type 126 name         | Lua member               | `drop_item_key`                                    |
| ---- | ------------------------- | ------------------------ | -------------------------------------------------- |
| 0    | Roud Sulfur Mine          | `Sulfur`                 | 44273 Archaeologist's Map Piece                    |
| 1    | Pila Ku Jail              | `PilaKu`                 | 44273 Archaeologist's Map Piece                    |
| 2    | Aakman Temple             | `Aakman`                 | 44278 Lafi Bedmountain's Upgraded Compass Parts    |
| 3    | Hystria Ruins             | `Hystria`                | 44278 Lafi Bedmountain's Upgraded Compass Parts    |
| 4    | Sycraia Underwater Ruins  | `SycraiaUpper`           | 44270 Al Yurad's Ring Piece                        |
| 5    | Padix Island              | `Padix`                  | 44270 Al Yurad's Ring Piece                        |
| 6    | Ash Forest                | `AshForest`              | 44270 Al Yurad's Ring Piece                        |
| 7    | Crypt of Resting Thoughts | `CryptOfRestingThoughts` | 44270 Al Yurad's Ring Piece                        |
| 8    | Olun's Valley             | `OlunsValley`            | 44270 Al Yurad's Ring Piece                        |
| 9    | City of the Dead          | `CityOfTheDead`          | 65331 Lafi Bedmountain's Upgraded Telescope Parts  |
| 10   | Tungrad Ruins             | `Tungrad`                | 65331 Lafi Bedmountain's Upgraded Telescope Parts  |
| 11   | Darkseekers' Retreat      | `Darkseekers`            | 65331 Lafi Bedmountain's Upgraded Telescope Parts  |
| 12   | Gavinya Coastal Cliff     | `SulfurGolem`            | 44270 Al Yurad's Ring Piece                        |
| 13   | La Orzeca                 | `LaOrzeca`               | 45013 Quturan's Left Lung                          |

## Notes

- The paints that charge a painting (Roud Sulfur Mine Paint `761714`,
  Pila Ku Jail Paint `761715`, Aakman Temple Paint `761716`) are items
  with `contents_event_type` `154` in `itemenchant.dbss`, their
  `contents_event_param1` the painting type and `contents_event_param2`
  the points (`10000`). The window reads the points with
  `getContentsEventParam2()`.
- The file is not in client 1784.
- `padding_05` is the gap after `unknown_02` that rounds the entry up to a
  multiple of the key's width: 4 bytes with the u16 key and 8 with the u32 one. When client 3561 widened the key by 2 bytes, the entry grew by 4. The byte
  after `unknown_02` holds one value on every entry of a file, and that value
  changes with the client build: `251` on 3012 to 3062, `254` on 3072 to 3186,
  `187` on 3193, `153` on 3203 and 3212, `0` on 3229 to 3381, `136` on 3387, `53`
  on 3396, `0` on 3402 to 3537 and `1` on 3561. Leftover memory gives that pattern
  and a table column does not.

## The Listed Characters

Every key of the lists is a `characterstatic.dbss` character: 224 different
ones on client 3251, 280 on client 3537 and 305 on client 3561, keys `20841` to
`29533`. The lists of the paintings are nearly the same, so they do not name
the monsters of one area. Each painting keeps its client 3537 characters on
client 3561 and gets 25 more.

An earlier version of this doc read each entry as one u32 and gave the keys as
`217619` and up, which is the character key with `unknown_02` above it.

## Open Questions

### What `unknown_02` of a Character Holds

`unknown_02` is `3` on every entry of every client from 3012 to 3561.

### What `unknown_01` Is

`unknown_01` runs from `30009` to `30022`, one per painting. LOC type 0
and 10 have names under these numbers (`30009` Tachros), which do not fit
the paintings, so the key is from another table.
