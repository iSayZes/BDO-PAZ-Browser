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
| 3      | 3561 and later | `landscapepaintingdropstaticstatus.bss` | 33,816 | 4,160 Character, 14 Row | 8         |
| 2      | 3387 to 3537   | `landscapepaintingdropstaticstatus.bss` | 15,776 | 3,810 Character, 14 Row | 4         |
| 1      | 3012 to 3381   | `landscapepaintingdropstaticstatus.bss` | 10,926 | 2,628 Character, 12 Row | 4         |

| Layout | File                                    | Known            | Unknown          |
| ------ | --------------------------------------- | ---------------- | ---------------- |
| 3      | `landscapepaintingdropstaticstatus.bss` | 17,120 B (50.6%) | 16,696 B (49.4%) |
| 2      | `landscapepaintingdropstaticstatus.bss` | 8,100 B (51.3%)  | 7,676 B (48.7%)  |
| 1      | `landscapepaintingdropstaticstatus.bss` | 5,622 B (51.5%)  | 5,304 B (48.5%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `520f9795fa71`  |
| 3537   | Layout 2 | `520f9795fa71`  |
| 3483   | Layout 2 | `520f9795fa71`  |
| 3482   | Layout 2 | `520f9795fa71`  |
| 3474   | Layout 2 | `520f9795fa71`  |
| 3473   | Layout 2 | `520f9795fa71`  |
| 3464   | Layout 2 | `520f9795fa71`  |
| 3458   | Layout 2 | `520f9795fa71`  |
| 3454   | Layout 2 | `520f9795fa71`  |
| 3444   | Layout 2 | `520f9795fa71`  |
| 3435   | Layout 2 | `520f9795fa71`  |
| 3426   | Layout 2 | `520f9795fa71`  |
| 3418   | Layout 2 | `520f9795fa71`  |
| 3412   | Layout 2 | `520f9795fa71`  |
| 3402   | Layout 2 | `520f9795fa71`  |
| 3396   | Layout 2 | `520f9795fa71`  |
| 3387   | Layout 2 | `520f9795fa71`  |
| 3381   | Layout 1 | `520f9795fa71`  |
| 3373   | Layout 1 | `520f9795fa71`  |
| 3364   | Layout 1 | `520f9795fa71`  |
| 3356   | Layout 1 | `520f9795fa71`  |
| 3349   | Layout 1 | `520f9795fa71`  |
| 3342   | Layout 1 | `520f9795fa71`  |
| 3335   | Layout 1 | `520f9795fa71`  |
| 3326   | Layout 1 | `520f9795fa71`  |
| 3321   | Layout 1 | `520f9795fa71`  |
| 3314   | Layout 1 | `520f9795fa71`  |
| 3303   | Layout 1 | `520f9795fa71`  |
| 3302   | Layout 1 | `520f9795fa71`  |
| 3293   | Layout 1 | `520f9795fa71`  |
| 3283   | Layout 1 | `520f9795fa71`  |
| 3275   | Layout 1 | `520f9795fa71`  |
| 3267   | Layout 1 | `520f9795fa71`  |
| 3258   | Layout 1 | `520f9795fa71`  |
| 3251   | Layout 1 | `520f9795fa71`  |
| 3242   | Layout 1 | `520f9795fa71`  |
| 3235   | Layout 1 | `520f9795fa71`  |
| 3229   | Layout 1 | `520f9795fa71`  |
| 3212   | Layout 1 | `520f9795fa71`  |
| 3203   | Layout 1 | `520f9795fa71`  |
| 3193   | Layout 1 | `520f9795fa71`  |
| 3186   | Layout 1 | `520f9795fa71`  |
| 3177   | Layout 1 | `520f9795fa71`  |
| 3169   | Layout 1 | `520f9795fa71`  |
| 3158   | Layout 1 | `520f9795fa71`  |
| 3151   | Layout 1 | `520f9795fa71`  |
| 3144   | Layout 1 | `520f9795fa71`  |
| 3133   | Layout 1 | `520f9795fa71`  |
| 3125   | Layout 1 | `520f9795fa71`  |
| 3118   | Layout 1 | `520f9795fa71`  |
| 3111   | Layout 1 | `520f9795fa71`  |
| 3103   | Layout 1 | `520f9795fa71`  |
| 3095   | Layout 1 | `520f9795fa71`  |
| 3086   | Layout 1 | `520f9795fa71`  |
| 3072   | Layout 1 | `520f9795fa71`  |
| 3062   | Layout 1 | `520f9795fa71`  |
| 3052   | Layout 1 | `520f9795fa71`  |
| 3045   | Layout 1 | `520f9795fa71`  |
| 3037   | Layout 1 | `520f9795fa71`  |
| 3030   | Layout 1 | `520f9795fa71`  |
| 3021   | Layout 1 | `520f9795fa71`  |
| 3012   | Layout 1 | `520f9795fa71`  |
| 3002   | No file  | `520f9795fa71`  |
| 2995   | No file  | `520f9795fa71`  |
| 2987   | No file  | `520f9795fa71`  |
| 2978   | No file  | `520f9795fa71`  |
| 2970   | No file  | `520f9795fa71`  |
| 2959   | No file  | `520f9795fa71`  |
| 2951   | No file  | `520f9795fa71`  |
| 2942   | No file  | `520f9795fa71`  |
| 2935   | No file  | `520f9795fa71`  |
| 2932   | No file  | `520f9795fa71`  |
| 2923   | No file  | `520f9795fa71`  |
| 2919   | No file  | `520f9795fa71`  |
| 2907   | No file  | `520f9795fa71`  |
| 2900   | No file  | `520f9795fa71`  |
| 2891   | No file  | `520f9795fa71`  |
| 2882   | No file  | `520f9795fa71`  |
| 2872   | No file  | `520f9795fa71`  |
| 2863   | No file  | `520f9795fa71`  |
| 2855   | No file  | `520f9795fa71`  |
| 2849   | No file  | `520f9795fa71`  |
| 2844   | No file  | `520f9795fa71`  |
| 2834   | No file  | `520f9795fa71`  |
| 2825   | No file  | `520f9795fa71`  |
| 2819   | No file  | `520f9795fa71`  |
| 2811   | No file  | `520f9795fa71`  |
| 2803   | No file  | `520f9795fa71`  |
| 2794   | No file  | `520f9795fa71`  |
| 2783   | No file  | `520f9795fa71`  |
| 2774   | No file  | `520f9795fa71`  |
| 2765   | No file  | `520f9795fa71`  |
| 2756   | No file  | `520f9795fa71`  |
| 2750   | No file  | `520f9795fa71`  |
| 2743   | No file  | `520f9795fa71`  |
| 2736   | No file  | `520f9795fa71`  |
| 2726   | No file  | `520f9795fa71`  |
| 2717   | No file  | `520f9795fa71`  |
| 2709   | No file  | `520f9795fa71`  |
| 2703   | No file  | `520f9795fa71`  |
| 2695   | No file  | `520f9795fa71`  |
| 2684   | No file  | `520f9795fa71`  |
| 2672   | No file  | `520f9795fa71`  |
| 2665   | No file  | `520f9795fa71`  |
| 2657   | No file  | `520f9795fa71`  |
| 2649   | No file  | `520f9795fa71`  |
| 2644   | No file  | `520f9795fa71`  |
| 2637   | No file  | `520f9795fa71`  |
| 2629   | No file  | `520f9795fa71`  |
| 2619   | No file  | `520f9795fa71`  |
| 2612   | No file  | `520f9795fa71`  |
| 2606   | No file  | `520f9795fa71`  |
| 2602   | No file  | `520f9795fa71`  |
| 2601   | No file  | `520f9795fa71`  |
| 2592   | No file  | `520f9795fa71`  |
| 2583   | No file  | `520f9795fa71`  |
| 2575   | No file  | `520f9795fa71`  |
| 2567   | No file  | `520f9795fa71`  |
| 2560   | No file  | `520f9795fa71`  |
| 2553   | No file  | `520f9795fa71`  |
| 2545   | No file  | `520f9795fa71`  |
| 2538   | No file  | `520f9795fa71`  |
| 2529   | No file  | `520f9795fa71`  |
| 2519   | No file  | `520f9795fa71`  |
| 2513   | No file  | `520f9795fa71`  |
| 2510   | No file  | `520f9795fa71`  |
| 2507   | No file  | `520f9795fa71`  |
| 2503   | No file  | `520f9795fa71`  |
| 2498   | No file  | `520f9795fa71`  |
| 2492   | No file  | `520f9795fa71`  |
| 2487   | No file  | `520f9795fa71`  |
| 2480   | No file  | `520f9795fa71`  |
| 2474   | No file  | `520f9795fa71`  |
| 2468   | No file  | `520f9795fa71`  |
| 2460   | No file  | `520f9795fa71`  |
| 2453   | No file  | `520f9795fa71`  |
| 2444   | No file  | `520f9795fa71`  |
| 2438   | No file  | `520f9795fa71`  |
| 2434   | No file  | `520f9795fa71`  |
| 2429   | No file  | `520f9795fa71`  |
| 2421   | No file  | `520f9795fa71`  |
| 2414   | No file  | `520f9795fa71`  |
| 2407   | No file  | `520f9795fa71`  |
| 2401   | No file  | `520f9795fa71`  |
| 2397   | No file  | `520f9795fa71`  |
| 2393   | No file  | `520f9795fa71`  |
| 2384   | No file  | `520f9795fa71`  |
| 2378   | No file  | `520f9795fa71`  |
| 2372   | No file  | `520f9795fa71`  |
| 2358   | No file  | `520f9795fa71`  |
| 2352   | No file  | `520f9795fa71`  |
| 2347   | No file  | `520f9795fa71`  |
| 2343   | No file  | `520f9795fa71`  |
| 2335   | No file  | `520f9795fa71`  |
| 2327   | No file  | `520f9795fa71`  |
| 2324   | No file  | `520f9795fa71`  |
| 2319   | No file  | `520f9795fa71`  |
| 2313   | No file  | `520f9795fa71`  |
| 2308   | No file  | `520f9795fa71`  |
| 2302   | No file  | `520f9795fa71`  |
| 2295   | No file  | `520f9795fa71`  |
| 2290   | No file  | `520f9795fa71`  |
| 2284   | No file  | `520f9795fa71`  |
| 2276   | No file  | `520f9795fa71`  |
| 2269   | No file  | `520f9795fa71`  |
| 2259   | No file  | `520f9795fa71`  |
| 2250   | No file  | `520f9795fa71`  |
| 2243   | No file  | `520f9795fa71`  |
| 2235   | No file  | `520f9795fa71`  |
| 2229   | No file  | `520f9795fa71`  |
| 2224   | No file  | `520f9795fa71`  |
| 2218   | No file  | `520f9795fa71`  |
| 2215   | No file  | `520f9795fa71`  |
| 2207   | No file  | `520f9795fa71`  |
| 2203   | No file  | `520f9795fa71`  |
| 2196   | No file  | `520f9795fa71`  |
| 2192   | No file  | `520f9795fa71`  |
| 2189   | No file  | `520f9795fa71`  |
| 2183   | No file  | `520f9795fa71`  |
| 2179   | No file  | `520f9795fa71`  |
| 2171   | No file  | `520f9795fa71`  |
| 2163   | No file  | `520f9795fa71`  |
| 2156   | No file  | `520f9795fa71`  |
| 2151   | No file  | `520f9795fa71`  |
| 2147   | No file  | `520f9795fa71`  |
| 2142   | No file  | `520f9795fa71`  |
| 2138   | No file  | `520f9795fa71`  |
| 2134   | No file  | `520f9795fa71`  |
| 2130   | No file  | `520f9795fa71`  |
| 2122   | No file  | `520f9795fa71`  |
| 2107   | No file  | `520f9795fa71`  |
| 2098   | No file  | `520f9795fa71`  |
| 2089   | No file  | `520f9795fa71`  |
| 2081   | No file  | `520f9795fa71`  |
| 2073   | No file  | `520f9795fa71`  |
| 2067   | No file  | `520f9795fa71`  |
| 2063   | No file  | `520f9795fa71`  |
| 2059   | No file  | `520f9795fa71`  |
| 2052   | No file  | `520f9795fa71`  |
| 2044   | No file  | `520f9795fa71`  |
| 2039   | No file  | `520f9795fa71`  |
| 2032   | No file  | `520f9795fa71`  |
| 2025   | No file  | `520f9795fa71`  |
| 2011   | No file  | `520f9795fa71`  |
| 2005   | No file  | `520f9795fa71`  |
| 2000   | No file  | `520f9795fa71`  |
| 1996   | No file  | `520f9795fa71`  |
| 1991   | No file  | `520f9795fa71`  |
| 1985   | No file  | `520f9795fa71`  |
| 1980   | No file  | `520f9795fa71`  |
| 1969   | No file  | `520f9795fa71`  |
| 1964   | No file  | `520f9795fa71`  |
| 1958   | No file  | `520f9795fa71`  |
| 1950   | No file  | `520f9795fa71`  |
| 1945   | No file  | `520f9795fa71`  |
| 1937   | No file  | `520f9795fa71`  |
| 1933   | No file  | `520f9795fa71`  |
| 1927   | No file  | `520f9795fa71`  |
| 1921   | No file  | `520f9795fa71`  |
| 1914   | No file  | `520f9795fa71`  |
| 1908   | No file  | `520f9795fa71`  |
| 1897   | No file  | `520f9795fa71`  |
| 1892   | No file  | `520f9795fa71`  |
| 1886   | No file  | `520f9795fa71`  |
| 1881   | No file  | `520f9795fa71`  |
| 1871   | No file  | `520f9795fa71`  |
| 1866   | No file  | `520f9795fa71`  |
| 1862   | No file  | `520f9795fa71`  |
| 1854   | No file  | `520f9795fa71`  |
| 1846   | No file  | `520f9795fa71`  |
| 1838   | No file  | `520f9795fa71`  |
| 1832   | No file  | `520f9795fa71`  |
| 1826   | No file  | `520f9795fa71`  |
| 1822   | No file  | `520f9795fa71`  |
| 1818   | No file  | `520f9795fa71`  |
| 1804   | No file  | `520f9795fa71`  |
| 1794   | No file  | `520f9795fa71`  |
| 1790   | No file  | `520f9795fa71`  |
| 1784   | No file  | `520f9795fa71`  |
| 1774   | No file  | `520f9795fa71`  |
| 1771   | No file  | `520f9795fa71`  |
| 1762   | No file  | `520f9795fa71`  |
| 1759   | No file  | `520f9795fa71`  |
| 1754   | No file  | `520f9795fa71`  |
| 1749   | No file  | `520f9795fa71`  |
| 1743   | No file  | `520f9795fa71`  |
| 1737   | No file  | `520f9795fa71`  |
| 1731   | No file  | `520f9795fa71`  |
| 1725   | No file  | `520f9795fa71`  |
| 1717   | No file  | `520f9795fa71`  |
| 1710   | No file  | `520f9795fa71`  |
| 1704   | No file  | `520f9795fa71`  |
| 1698   | No file  | `520f9795fa71`  |
| 1690   | No file  | `520f9795fa71`  |
| 1685   | No file  | `520f9795fa71`  |
| 1680   | No file  | `520f9795fa71`  |
| 1674   | No file  | `520f9795fa71`  |
| 1668   | No file  | `520f9795fa71`  |
| 1659   | No file  | `520f9795fa71`  |
| 1649   | No file  | `520f9795fa71`  |
| 1642   | No file  | `520f9795fa71`  |
| 1636   | No file  | `520f9795fa71`  |
| 1628   | No file  | `520f9795fa71`  |
| 1622   | No file  | `520f9795fa71`  |
| 1614   | No file  | `520f9795fa71`  |
| 1608   | No file  | `520f9795fa71`  |
| 1602   | No file  | `520f9795fa71`  |
| 1598   | No file  | `520f9795fa71`  |
| 1594   | No file  | `520f9795fa71`  |
| 1590   | No file  | `520f9795fa71`  |
| 1587   | No file  | `520f9795fa71`  |
| 1584   | No file  | `520f9795fa71`  |
| 1579   | No file  | `520f9795fa71`  |
| 1572   | No file  | `520f9795fa71`  |
| 1565   | No file  | `520f9795fa71`  |
| 1559   | No file  | `520f9795fa71`  |
| 1554   | No file  | `520f9795fa71`  |
| 1547   | No file  | `520f9795fa71`  |
| 1537   | No file  | `520f9795fa71`  |
| 1529   | No file  | `520f9795fa71`  |
| 1524   | No file  | `520f9795fa71`  |
| 1519   | No file  | `520f9795fa71`  |
| 1509   | No file  | `520f9795fa71`  |
| 1506   | No file  | `520f9795fa71`  |
| 1504   | No file  | `520f9795fa71`  |
| 1500   | No file  | `520f9795fa71`  |
| 1493   | No file  | `520f9795fa71`  |
| 1489   | No file  | `520f9795fa71`  |
| 1485   | No file  | `520f9795fa71`  |
| 1481   | No file  | `520f9795fa71`  |
| 1474   | No file  | `520f9795fa71`  |
| 1466   | No file  | `520f9795fa71`  |
| 1462   | No file  | `520f9795fa71`  |
| 1459   | No file  | `520f9795fa71`  |
| 1453   | No file  | `520f9795fa71`  |
| 1450   | No file  | `520f9795fa71`  |
| 1445   | No file  | `520f9795fa71`  |
| 1439   | No file  | `520f9795fa71`  |
| 1433   | No file  | `520f9795fa71`  |
| 1430   | No file  | `520f9795fa71`  |
| 1426   | No file  | `520f9795fa71`  |
| 1421   | No file  | `520f9795fa71`  |
| 1417   | No file  | `520f9795fa71`  |
| 1416   | No file  | `520f9795fa71`  |
| 1409   | No file  | `520f9795fa71`  |
| 1405   | No file  | `520f9795fa71`  |
| 1401   | No file  | `520f9795fa71`  |
| 1396   | No file  | `520f9795fa71`  |
| 1391   | No file  | `520f9795fa71`  |
| 1390   | No file  | `520f9795fa71`  |
| 1386   | No file  | `520f9795fa71`  |
| 1381   | No file  | `520f9795fa71`  |
| 1379   | No file  | `520f9795fa71`  |
| 1372   | No file  | `520f9795fa71`  |
| 1366   | No file  | `520f9795fa71`  |
| 1364   | No file  | `520f9795fa71`  |
| 1363   | No file  | `520f9795fa71`  |
| 1360   | No file  | `520f9795fa71`  |
| 1358   | No file  | `520f9795fa71`  |
| 1355   | No file  | `520f9795fa71`  |
| 1351   | No file  | `520f9795fa71`  |
| 1348   | No file  | `520f9795fa71`  |
| 1346   | No file  | `520f9795fa71`  |
| 1341   | No file  | `520f9795fa71`  |
| 1340   | No file  | `520f9795fa71`  |
| 1338   | No file  | `520f9795fa71`  |
| 1335   | No file  | `520f9795fa71`  |
| 1333   | No file  | `520f9795fa71`  |
| 1329   | No file  | `520f9795fa71`  |
| 1327   | No file  | `520f9795fa71`  |
| 1324   | No file  | `520f9795fa71`  |
| 1321   | No file  | `520f9795fa71`  |
| 1319   | No file  | `520f9795fa71`  |
| 1318   | No file  | `520f9795fa71`  |
| 1316   | No file  | `520f9795fa71`  |
| 1313   | No file  | `520f9795fa71`  |
| 1311   | No file  | `520f9795fa71`  |
| 1309   | No file  | `520f9795fa71`  |
| 1304   | No file  | `520f9795fa71`  |
| 1292   | No file  | `520f9795fa71`  |
| 1286   | No file  | `520f9795fa71`  |
| 1280   | No file  | `520f9795fa71`  |
| 1276   | No file  | `520f9795fa71`  |
| 1267   | No file  | `520f9795fa71`  |
| 1261   | No file  | `520f9795fa71`  |
| 1256   | No file  | `520f9795fa71`  |
| 1250   | No file  | `520f9795fa71`  |
| 1246   | No file  | `520f9795fa71`  |
| 1239   | No file  | `520f9795fa71`  |
| 1230   | No file  | `520f9795fa71`  |
| 1226   | No file  | `520f9795fa71`  |
| 1220   | No file  | `520f9795fa71`  |
| 1217   | No file  | `520f9795fa71`  |
| 1211   | No file  | `520f9795fa71`  |
| 1210   | No file  | `520f9795fa71`  |
| 1208   | No file  | `520f9795fa71`  |
| 1203   | No file  | `520f9795fa71`  |
| 1197   | No file  | `520f9795fa71`  |
| 1194   | No file  | `520f9795fa71`  |
| 1192   | No file  | `520f9795fa71`  |
| 1187   | No file  | `520f9795fa71`  |
| 1183   | No file  | `520f9795fa71`  |
| 1177   | No file  | `520f9795fa71`  |
| 1173   | No file  | `520f9795fa71`  |
| 1167   | No file  | `520f9795fa71`  |
| 1164   | No file  | `520f9795fa71`  |
| 1156   | No file  | `520f9795fa71`  |
| 1149   | No file  | `520f9795fa71`  |
| 1144   | No file  | `520f9795fa71`  |
| 1137   | No file  | `520f9795fa71`  |
| 1132   | No file  | `520f9795fa71`  |
| 1127   | No file  | `520f9795fa71`  |
| 1122   | No file  | `520f9795fa71`  |
| 1118   | No file  | `520f9795fa71`  |
| 1114   | No file  | `520f9795fa71`  |
| 1109   | No file  | `520f9795fa71`  |
| 1102   | No file  | `520f9795fa71`  |
| 1096   | No file  | `520f9795fa71`  |
| 1088   | No file  | `520f9795fa71`  |
| 1081   | No file  | `520f9795fa71`  |
| 1076   | No file  | `520f9795fa71`  |
| 1069   | No file  | `520f9795fa71`  |
| 1064   | No file  | `520f9795fa71`  |
| 1058   | No file  | `520f9795fa71`  |
| 1051   | No file  | `520f9795fa71`  |
| 1044   | No file  | `520f9795fa71`  |
| 1036   | No file  | `520f9795fa71`  |
| 1026   | No file  | `520f9795fa71`  |
| 1016   | No file  | `520f9795fa71`  |
| 1009   | No file  | `520f9795fa71`  |
| 1005   | No file  | `520f9795fa71`  |
| 1000   | No file  | `520f9795fa71`  |
| 998    | No file  | `520f9795fa71`  |
| 990    | No file  | `520f9795fa71`  |
| 979    | No file  | `520f9795fa71`  |
| 972    | No file  | `520f9795fa71`  |
| 963    | No file  | `520f9795fa71`  |
| 955    | No file  | `520f9795fa71`  |
| 946    | No file  | `520f9795fa71`  |
| 938    | No file  | `520f9795fa71`  |
| 927    | No file  | `520f9795fa71`  |
| 911    | No file  | `520f9795fa71`  |
| 904    | No file  | `520f9795fa71`  |
| 899    | No file  | `520f9795fa71`  |
| 894    | No file  | `520f9795fa71`  |
| 885    | No file  | `520f9795fa71`  |
| 879    | No file  | `520f9795fa71`  |
| 872    | No file  | `520f9795fa71`  |
| 864    | No file  | `520f9795fa71`  |
| 855    | No file  | `520f9795fa71`  |
| 853    | No file  | `520f9795fa71`  |
| 845    | No file  | `520f9795fa71`  |
| 837    | No file  | `520f9795fa71`  |
| 829    | No file  | `520f9795fa71`  |
| 822    | No file  | `520f9795fa71`  |
| 814    | No file  | `520f9795fa71`  |
| 805    | No file  | `520f9795fa71`  |
| 794    | No file  | `520f9795fa71`  |
| 787    | No file  | `520f9795fa71`  |
| 780    | No file  | `520f9795fa71`  |
| 771    | No file  | `520f9795fa71`  |
| 760    | No file  | `520f9795fa71`  |
| 748    | No file  | `520f9795fa71`  |
| 741    | No file  | `520f9795fa71`  |
| 736    | No file  | `520f9795fa71`  |
| 731    | No file  | `520f9795fa71`  |
| 723    | No file  | `520f9795fa71`  |
| 711    | No file  | `520f9795fa71`  |
| 707    | No file  | `520f9795fa71`  |
| 697    | No file  | `520f9795fa71`  |
| 689    | No file  | `520f9795fa71`  |
| 683    | No file  | `520f9795fa71`  |
| 678    | No file  | `520f9795fa71`  |
| 670    | No file  | `520f9795fa71`  |
| 661    | No file  | `520f9795fa71`  |
| 656    | No file  | `520f9795fa71`  |
| 652    | No file  | `520f9795fa71`  |
| 643    | No file  | `520f9795fa71`  |
| 637    | No file  | `520f9795fa71`  |
| 630    | No file  | `520f9795fa71`  |
| 627    | No file  | `520f9795fa71`  |
| 621    | No file  | `520f9795fa71`  |
| 617    | No file  | `520f9795fa71`  |
| 615    | No file  | `520f9795fa71`  |
| 606    | No file  | `520f9795fa71`  |
| 599    | No file  | `520f9795fa71`  |
| 592    | No file  | `520f9795fa71`  |
| 586    | No file  | `520f9795fa71`  |
| 577    | No file  | `520f9795fa71`  |
| 569    | No file  | `520f9795fa71`  |
| 561    | No file  | `520f9795fa71`  |
| 554    | No file  | `520f9795fa71`  |
| 542    | No file  | `520f9795fa71`  |
| 532    | No file  | `520f9795fa71`  |
| 531    | No file  | `520f9795fa71`  |
| 526    | No file  | `520f9795fa71`  |
| 521    | No file  | `520f9795fa71`  |
| 517    | No file  | `520f9795fa71`  |
| 510    | No file  | `520f9795fa71`  |
| 508    | No file  | `520f9795fa71`  |
| 504    | No file  | `520f9795fa71`  |
| 497    | No file  | `520f9795fa71`  |
| 491    | No file  | `520f9795fa71`  |
| 485    | No file  | `520f9795fa71`  |
| 478    | No file  | `520f9795fa71`  |
| 472    | No file  | `520f9795fa71`  |
| 466    | No file  | `520f9795fa71`  |
| 457    | No file  | `520f9795fa71`  |
| 452    | No file  | `520f9795fa71`  |
| 449    | No file  | `520f9795fa71`  |
| 435    | No file  | `520f9795fa71`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                      |
| --------------------- | -------- | --------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Painting names (type 126) and drop item names (type 0)    |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32. Two zero bytes
now end the entry. The hex in an `unknown_<hex>` name is the offset in Layout 2.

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
| `+0x05` | u8   | unknown_03    | `1` on every entry of client 3561, `0` on clients 3251 and 3537 |
| `+0x06` | u16 | unknown_layout_3_06 | `0` on every entry (client 3561) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                            |
| ------- | ------------------ | ------------ | ------------------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings; `14` on client 3482           |
| `+0x04` | pstr[string_count] | strings      | The Korean painting names, UTF-16LE, in row order |

## Layout 2

A listed character is 4 bytes: `character_key` is a u16, and
`unknown_layout_3_06` is missing.

### Character (4 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u8   | unknown_02 | |
| `+0x03` | u8   | unknown_03 | |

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

## The Listed Characters

Every key of the lists is a `characterstatic.dbss` character: 224 different
ones on client 3251, 280 on client 3537 and 305 on client 3561, keys `20841` to
`29533`. The lists of the paintings are nearly the same, so they do not name
the monsters of one area. Each painting keeps its client 3537 characters on
client 3561 and gets 25 more.

An earlier version of this doc read each entry as one u32 and gave the keys as
`217619` and up, which is the character key with `unknown_02` above it.

## Open Questions

### What `unknown_02` and `unknown_03` of a Character Hold

`unknown_02` is `3` on every entry of clients 3251, 3537 and 3561.
`unknown_03` is also the same on every entry of a file, but it changes with the
client: `251` on client 3012, `0` on 3251 to 3381, `136` on 3387, `53` on 3396,
`0` on 3402 to 3537 and `1` on 3561 (checked on 3012, 3251, 3373, 3381, 3387,
3396, 3402, 3412, 3458, 3483, 3537 and 3561). That fits a padding byte the export
does not set, but nothing in the file proves it.

### What `unknown_01` Is

`unknown_01` runs from `30009` to `30022`, one per painting. LOC type 0
and 10 have names under these numbers (`30009` Tachros), which do not fit
the paintings, so the key is from another table.
