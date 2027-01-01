# `itemmarketcategory.bss` Format

## Purpose

The Central Market category tree: one row per main category (Main Weapon,
Sub-weapon, Awakening, Armor and on to Artifact/Lightstone) with its
sub-categories, the entries of the market's category list, and two filter
lists per main category. Filter 1 holds the enhancement levels on gear rows,
the stone tiers on Alchemy Stone, the classes on Pearl Item and the colours
on Dye; filter 2 holds the grade colours on Main Weapon and Alchemy Stone.
The market sends the main and sub category numbers to the server as they
stand here (`ToClient_requestListByWorldMarket(__eWorldMarketKeyType_Item,
mainCategoryValue:getCategoryNo(), subCategoryValue:getCategoryNo())` in
`panel_window_marketplace_itemmarket_renew.luac`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records                    | Row bytes |
| ------ | -------------- | ------------------------ | ----- | -------------------------- | --------- |
| 1      | 1280 and later | `itemmarketcategory.bss` | 6,015 | 18 Row, 421 Category Value | 5         |

| Layout | File                     | Known            | Unknown    |
| ------ | ------------------------ | ---------------- | ---------- |
| 1      | `itemmarketcategory.bss` | 6,015 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `faa47a01c43e`  |
| 3561   | Layout 1             | `faa47a01c43e`  |
| 3537   | Layout 1             | `faa47a01c43e`  |
| 3483   | Layout 1             | `faa47a01c43e`  |
| 3482   | Layout 1             | `faa47a01c43e`  |
| 3474   | Layout 1             | `faa47a01c43e`  |
| 3473   | Layout 1             | `faa47a01c43e`  |
| 3464   | Layout 1             | `faa47a01c43e`  |
| 3458   | Layout 1             | `faa47a01c43e`  |
| 3454   | Layout 1             | `faa47a01c43e`  |
| 3444   | Layout 1             | `faa47a01c43e`  |
| 3435   | Layout 1             | `faa47a01c43e`  |
| 3426   | Layout 1             | `faa47a01c43e`  |
| 3418   | Layout 1             | `faa47a01c43e`  |
| 3412   | Layout 1             | `faa47a01c43e`  |
| 3402   | Layout 1             | `faa47a01c43e`  |
| 3396   | Layout 1             | `faa47a01c43e`  |
| 3387   | Layout 1             | `faa47a01c43e`  |
| 3381   | Layout 1             | `faa47a01c43e`  |
| 3373   | Layout 1             | `faa47a01c43e`  |
| 3364   | Layout 1             | `faa47a01c43e`  |
| 3356   | Layout 1             | `faa47a01c43e`  |
| 3349   | Layout 1             | `faa47a01c43e`  |
| 3342   | Layout 1             | `faa47a01c43e`  |
| 3335   | Layout 1             | `faa47a01c43e`  |
| 3326   | Layout 1             | `faa47a01c43e`  |
| 3321   | Layout 1             | `faa47a01c43e`  |
| 3314   | Layout 1             | `faa47a01c43e`  |
| 3303   | Layout 1             | `faa47a01c43e`  |
| 3302   | Layout 1             | `faa47a01c43e`  |
| 3293   | Layout 1             | `faa47a01c43e`  |
| 3283   | Layout 1             | `faa47a01c43e`  |
| 3275   | Layout 1             | `faa47a01c43e`  |
| 3267   | Layout 1             | `faa47a01c43e`  |
| 3258   | Layout 1             | `faa47a01c43e`  |
| 3251   | Layout 1             | `faa47a01c43e`  |
| 3242   | Layout 1             | `faa47a01c43e`  |
| 3235   | Layout 1             | `faa47a01c43e`  |
| 3229   | Layout 1             | `faa47a01c43e`  |
| 3212   | Layout 1             | `faa47a01c43e`  |
| 3203   | Layout 1             | `faa47a01c43e`  |
| 3193   | Layout 1             | `faa47a01c43e`  |
| 3186   | Layout 1             | `faa47a01c43e`  |
| 3177   | Layout 1             | `faa47a01c43e`  |
| 3169   | Layout 1             | `faa47a01c43e`  |
| 3158   | Layout 1             | `faa47a01c43e`  |
| 3151   | Layout 1             | `faa47a01c43e`  |
| 3144   | Layout 1             | `faa47a01c43e`  |
| 3133   | Layout 1             | `faa47a01c43e`  |
| 3125   | Layout 1             | `faa47a01c43e`  |
| 3118   | Layout 1             | `faa47a01c43e`  |
| 3111   | Layout 1             | `faa47a01c43e`  |
| 3103   | Layout 1             | `faa47a01c43e`  |
| 3095   | Layout 1             | `faa47a01c43e`  |
| 3086   | Layout 1             | `faa47a01c43e`  |
| 3072   | Layout 1             | `faa47a01c43e`  |
| 3062   | Layout 1             | `faa47a01c43e`  |
| 3052   | Layout 1             | `faa47a01c43e`  |
| 3045   | Layout 1             | `faa47a01c43e`  |
| 3037   | Layout 1             | `faa47a01c43e`  |
| 3030   | Layout 1             | `faa47a01c43e`  |
| 3021   | Layout 1             | `faa47a01c43e`  |
| 3012   | Layout 1             | `faa47a01c43e`  |
| 3002   | Layout 1             | `faa47a01c43e`  |
| 2995   | Layout 1             | `faa47a01c43e`  |
| 2987   | Layout 1             | `faa47a01c43e`  |
| 2978   | Layout 1             | `faa47a01c43e`  |
| 2970   | Layout 1             | `faa47a01c43e`  |
| 2959   | Layout 1             | `faa47a01c43e`  |
| 2951   | Layout 1             | `faa47a01c43e`  |
| 2942   | Layout 1             | `faa47a01c43e`  |
| 2935   | Layout 1             | `faa47a01c43e`  |
| 2932   | Layout 1             | `faa47a01c43e`  |
| 2923   | Layout 1             | `faa47a01c43e`  |
| 2919   | Layout 1             | `faa47a01c43e`  |
| 2907   | Layout 1             | `faa47a01c43e`  |
| 2900   | Layout 1             | `faa47a01c43e`  |
| 2891   | Layout 1             | `faa47a01c43e`  |
| 2882   | Layout 1             | `faa47a01c43e`  |
| 2872   | Layout 1             | `faa47a01c43e`  |
| 2863   | Layout 1             | `faa47a01c43e`  |
| 2855   | Layout 1             | `faa47a01c43e`  |
| 2849   | Layout 1             | `faa47a01c43e`  |
| 2844   | Layout 1             | `faa47a01c43e`  |
| 2834   | Layout 1             | `faa47a01c43e`  |
| 2825   | Layout 1             | `faa47a01c43e`  |
| 2819   | Layout 1             | `faa47a01c43e`  |
| 2811   | Layout 1             | `faa47a01c43e`  |
| 2803   | Layout 1             | `faa47a01c43e`  |
| 2794   | Layout 1             | `faa47a01c43e`  |
| 2783   | Layout 1             | `faa47a01c43e`  |
| 2774   | Layout 1             | `faa47a01c43e`  |
| 2765   | Layout 1             | `faa47a01c43e`  |
| 2756   | Layout 1             | `faa47a01c43e`  |
| 2750   | Layout 1             | `faa47a01c43e`  |
| 2743   | Layout 1             | `faa47a01c43e`  |
| 2736   | Layout 1             | `faa47a01c43e`  |
| 2726   | Layout 1             | `faa47a01c43e`  |
| 2717   | Layout 1             | `faa47a01c43e`  |
| 2709   | Layout 1             | `faa47a01c43e`  |
| 2703   | Layout 1             | `faa47a01c43e`  |
| 2695   | Layout 1             | `faa47a01c43e`  |
| 2684   | Layout 1             | `faa47a01c43e`  |
| 2672   | Layout 1             | `faa47a01c43e`  |
| 2665   | Layout 1             | `faa47a01c43e`  |
| 2657   | Layout 1             | `faa47a01c43e`  |
| 2649   | Layout 1             | `faa47a01c43e`  |
| 2644   | Layout 1             | `faa47a01c43e`  |
| 2637   | Layout 1             | `faa47a01c43e`  |
| 2629   | Layout 1             | `faa47a01c43e`  |
| 2619   | Layout 1             | `faa47a01c43e`  |
| 2612   | Layout 1             | `faa47a01c43e`  |
| 2606   | Layout 1             | `faa47a01c43e`  |
| 2602   | Layout 1             | `faa47a01c43e`  |
| 2601   | Layout 1             | `faa47a01c43e`  |
| 2592   | Layout 1             | `faa47a01c43e`  |
| 2583   | Layout 1             | `faa47a01c43e`  |
| 2575   | Layout 1             | `faa47a01c43e`  |
| 2567   | Layout 1             | `faa47a01c43e`  |
| 2560   | Layout 1             | `faa47a01c43e`  |
| 2553   | Layout 1             | `faa47a01c43e`  |
| 2545   | Layout 1             | `faa47a01c43e`  |
| 2538   | Layout 1             | `faa47a01c43e`  |
| 2529   | Layout 1             | `faa47a01c43e`  |
| 2519   | Layout 1             | `faa47a01c43e`  |
| 2513   | Layout 1             | `faa47a01c43e`  |
| 2510   | Layout 1             | `faa47a01c43e`  |
| 2507   | Layout 1             | `faa47a01c43e`  |
| 2503   | Layout 1             | `faa47a01c43e`  |
| 2498   | Layout 1             | `faa47a01c43e`  |
| 2492   | Layout 1             | `faa47a01c43e`  |
| 2487   | Layout 1             | `faa47a01c43e`  |
| 2480   | Layout 1             | `faa47a01c43e`  |
| 2474   | Layout 1             | `faa47a01c43e`  |
| 2468   | Layout 1             | `faa47a01c43e`  |
| 2460   | Layout 1             | `faa47a01c43e`  |
| 2453   | Layout 1             | `faa47a01c43e`  |
| 2444   | Layout 1             | `faa47a01c43e`  |
| 2438   | Layout 1             | `faa47a01c43e`  |
| 2434   | Layout 1             | `faa47a01c43e`  |
| 2429   | Layout 1             | `faa47a01c43e`  |
| 2421   | Layout 1             | `faa47a01c43e`  |
| 2414   | Layout 1             | `faa47a01c43e`  |
| 2407   | Layout 1             | `faa47a01c43e`  |
| 2401   | Layout 1             | `faa47a01c43e`  |
| 2397   | Layout 1             | `faa47a01c43e`  |
| 2393   | Layout 1             | `faa47a01c43e`  |
| 2384   | Layout 1             | `faa47a01c43e`  |
| 2378   | Layout 1             | `faa47a01c43e`  |
| 2372   | Layout 1             | `faa47a01c43e`  |
| 2358   | Layout 1             | `faa47a01c43e`  |
| 2352   | Layout 1             | `faa47a01c43e`  |
| 2347   | Layout 1             | `faa47a01c43e`  |
| 2343   | Layout 1             | `faa47a01c43e`  |
| 2335   | Layout 1             | `faa47a01c43e`  |
| 2327   | Layout 1             | `faa47a01c43e`  |
| 2324   | Layout 1             | `faa47a01c43e`  |
| 2319   | Layout 1             | `faa47a01c43e`  |
| 2313   | Layout 1             | `faa47a01c43e`  |
| 2308   | Layout 1             | `faa47a01c43e`  |
| 2302   | Layout 1             | `faa47a01c43e`  |
| 2295   | Layout 1             | `faa47a01c43e`  |
| 2290   | Layout 1             | `faa47a01c43e`  |
| 2284   | Layout 1             | `faa47a01c43e`  |
| 2276   | Layout 1             | `faa47a01c43e`  |
| 2269   | Layout 1             | `faa47a01c43e`  |
| 2259   | Layout 1             | `faa47a01c43e`  |
| 2250   | Layout 1             | `faa47a01c43e`  |
| 2243   | Layout 1             | `faa47a01c43e`  |
| 2235   | Layout 1             | `faa47a01c43e`  |
| 2229   | Layout 1             | `faa47a01c43e`  |
| 2224   | Layout 1             | `faa47a01c43e`  |
| 2218   | Layout 1             | `faa47a01c43e`  |
| 2215   | Layout 1             | `faa47a01c43e`  |
| 2207   | Layout 1             | `faa47a01c43e`  |
| 2203   | Layout 1             | `faa47a01c43e`  |
| 2196   | Layout 1             | `faa47a01c43e`  |
| 2192   | Layout 1             | `faa47a01c43e`  |
| 2189   | Layout 1             | `faa47a01c43e`  |
| 2183   | Layout 1             | `faa47a01c43e`  |
| 2179   | Layout 1             | `faa47a01c43e`  |
| 2171   | Layout 1             | `faa47a01c43e`  |
| 2163   | Layout 1             | `faa47a01c43e`  |
| 2156   | Layout 1             | `faa47a01c43e`  |
| 2151   | Layout 1             | `faa47a01c43e`  |
| 2147   | Layout 1             | `faa47a01c43e`  |
| 2142   | Layout 1             | `faa47a01c43e`  |
| 2138   | Layout 1             | `faa47a01c43e`  |
| 2134   | Layout 1             | `faa47a01c43e`  |
| 2130   | Layout 1             | `faa47a01c43e`  |
| 2122   | Layout 1             | `faa47a01c43e`  |
| 2107   | Layout 1             | `faa47a01c43e`  |
| 2098   | Layout 1             | `faa47a01c43e`  |
| 2089   | Layout 1             | `faa47a01c43e`  |
| 2081   | Layout 1             | `faa47a01c43e`  |
| 2073   | Layout 1             | `faa47a01c43e`  |
| 2067   | Layout 1             | `faa47a01c43e`  |
| 2063   | Layout 1             | `faa47a01c43e`  |
| 2059   | Layout 1             | `faa47a01c43e`  |
| 2052   | Layout 1             | `faa47a01c43e`  |
| 2044   | Layout 1             | `faa47a01c43e`  |
| 2039   | Layout 1             | `faa47a01c43e`  |
| 2032   | Layout 1             | `faa47a01c43e`  |
| 2025   | Layout 1             | `faa47a01c43e`  |
| 2011   | Layout 1             | `faa47a01c43e`  |
| 2005   | Layout 1             | `faa47a01c43e`  |
| 2000   | Layout 1             | `faa47a01c43e`  |
| 1996   | Layout 1             | `faa47a01c43e`  |
| 1991   | Layout 1             | `faa47a01c43e`  |
| 1985   | Layout 1             | `faa47a01c43e`  |
| 1980   | Layout 1             | `faa47a01c43e`  |
| 1969   | Layout 1             | `faa47a01c43e`  |
| 1964   | Layout 1             | `faa47a01c43e`  |
| 1958   | Layout 1             | `faa47a01c43e`  |
| 1950   | Layout 1             | `faa47a01c43e`  |
| 1945   | Layout 1             | `faa47a01c43e`  |
| 1937   | Layout 1             | `faa47a01c43e`  |
| 1933   | Layout 1             | `faa47a01c43e`  |
| 1927   | Layout 1             | `faa47a01c43e`  |
| 1921   | Layout 1             | `faa47a01c43e`  |
| 1914   | Layout 1             | `faa47a01c43e`  |
| 1908   | Layout 1             | `faa47a01c43e`  |
| 1897   | Layout 1             | `faa47a01c43e`  |
| 1892   | Layout 1             | `faa47a01c43e`  |
| 1886   | Layout 1             | `faa47a01c43e`  |
| 1881   | Layout 1             | `faa47a01c43e`  |
| 1871   | Layout 1             | `faa47a01c43e`  |
| 1866   | Layout 1             | `faa47a01c43e`  |
| 1862   | Layout 1             | `faa47a01c43e`  |
| 1854   | Layout 1             | `faa47a01c43e`  |
| 1846   | Layout 1             | `faa47a01c43e`  |
| 1838   | Layout 1             | `faa47a01c43e`  |
| 1832   | Layout 1             | `faa47a01c43e`  |
| 1826   | Layout 1             | `faa47a01c43e`  |
| 1822   | Layout 1             | `faa47a01c43e`  |
| 1818   | Layout 1             | `faa47a01c43e`  |
| 1804   | Layout 1             | `faa47a01c43e`  |
| 1794   | Layout 1             | `faa47a01c43e`  |
| 1790   | Layout 1             | `faa47a01c43e`  |
| 1784   | Layout 1             | `faa47a01c43e`  |
| 1774   | Layout 1             | `faa47a01c43e`  |
| 1771   | Layout 1             | `faa47a01c43e`  |
| 1762   | Layout 1             | `faa47a01c43e`  |
| 1759   | Layout 1             | `faa47a01c43e`  |
| 1754   | Layout 1             | `faa47a01c43e`  |
| 1749   | Layout 1             | `faa47a01c43e`  |
| 1743   | Layout 1             | `faa47a01c43e`  |
| 1737   | Layout 1             | `faa47a01c43e`  |
| 1731   | Layout 1             | `faa47a01c43e`  |
| 1725   | Layout 1             | `faa47a01c43e`  |
| 1717   | Layout 1             | `faa47a01c43e`  |
| 1710   | Layout 1             | `faa47a01c43e`  |
| 1704   | Layout 1             | `faa47a01c43e`  |
| 1698   | Layout 1             | `faa47a01c43e`  |
| 1690   | Layout 1             | `faa47a01c43e`  |
| 1685   | Layout 1             | `faa47a01c43e`  |
| 1680   | Layout 1             | `faa47a01c43e`  |
| 1674   | Layout 1             | `faa47a01c43e`  |
| 1668   | Layout 1             | `faa47a01c43e`  |
| 1659   | Layout 1             | `faa47a01c43e`  |
| 1649   | Layout 1             | `faa47a01c43e`  |
| 1642   | Layout 1             | `faa47a01c43e`  |
| 1636   | Layout 1             | `faa47a01c43e`  |
| 1628   | Layout 1             | `faa47a01c43e`  |
| 1622   | Layout 1             | `faa47a01c43e`  |
| 1614   | Layout 1             | `faa47a01c43e`  |
| 1608   | Layout 1             | `faa47a01c43e`  |
| 1602   | Layout 1             | `faa47a01c43e`  |
| 1598   | Layout 1             | `faa47a01c43e`  |
| 1594   | Layout 1             | `faa47a01c43e`  |
| 1590   | Layout 1             | `faa47a01c43e`  |
| 1587   | Layout 1             | `faa47a01c43e`  |
| 1584   | Layout 1             | `faa47a01c43e`  |
| 1579   | Layout 1             | `faa47a01c43e`  |
| 1572   | Layout 1             | `faa47a01c43e`  |
| 1565   | Layout 1             | `faa47a01c43e`  |
| 1559   | Layout 1             | `faa47a01c43e`  |
| 1554   | Layout 1             | `faa47a01c43e`  |
| 1547   | Layout 1             | `faa47a01c43e`  |
| 1537   | Layout 1             | `faa47a01c43e`  |
| 1529   | Layout 1             | `faa47a01c43e`  |
| 1524   | Layout 1             | `faa47a01c43e`  |
| 1519   | Layout 1             | `faa47a01c43e`  |
| 1509   | Layout 1             | `faa47a01c43e`  |
| 1506   | Layout 1             | `faa47a01c43e`  |
| 1504   | Layout 1             | `faa47a01c43e`  |
| 1500   | Layout 1             | `faa47a01c43e`  |
| 1493   | Layout 1             | `faa47a01c43e`  |
| 1489   | Layout 1             | `faa47a01c43e`  |
| 1485   | Layout 1             | `faa47a01c43e`  |
| 1481   | Layout 1             | `faa47a01c43e`  |
| 1474   | Layout 1             | `faa47a01c43e`  |
| 1466   | Layout 1             | `faa47a01c43e`  |
| 1462   | Layout 1             | `faa47a01c43e`  |
| 1459   | Layout 1             | `faa47a01c43e`  |
| 1453   | Layout 1             | `faa47a01c43e`  |
| 1450   | Layout 1             | `faa47a01c43e`  |
| 1445   | Layout 1             | `faa47a01c43e`  |
| 1439   | Layout 1             | `faa47a01c43e`  |
| 1433   | Layout 1             | `faa47a01c43e`  |
| 1430   | Layout 1             | `faa47a01c43e`  |
| 1426   | Layout 1             | `faa47a01c43e`  |
| 1421   | Layout 1             | `faa47a01c43e`  |
| 1417   | Layout 1             | `faa47a01c43e`  |
| 1416   | Layout 1             | `faa47a01c43e`  |
| 1409   | Layout 1             | `faa47a01c43e`  |
| 1405   | Layout 1             | `faa47a01c43e`  |
| 1401   | Layout 1             | `faa47a01c43e`  |
| 1396   | Layout 1             | `faa47a01c43e`  |
| 1391   | Layout 1             | `faa47a01c43e`  |
| 1390   | Layout 1             | `faa47a01c43e`  |
| 1386   | Layout 1             | `faa47a01c43e`  |
| 1381   | Layout 1             | `faa47a01c43e`  |
| 1379   | Layout 1             | `faa47a01c43e`  |
| 1372   | Layout 1             | `faa47a01c43e`  |
| 1366   | Layout 1             | `faa47a01c43e`  |
| 1364   | Layout 1             | `faa47a01c43e`  |
| 1363   | Layout 1             | `faa47a01c43e`  |
| 1360   | Layout 1             | `faa47a01c43e`  |
| 1358   | Layout 1             | `faa47a01c43e`  |
| 1355   | Layout 1             | `faa47a01c43e`  |
| 1351   | Layout 1             | `faa47a01c43e`  |
| 1348   | Layout 1             | `faa47a01c43e`  |
| 1346   | Layout 1             | `faa47a01c43e`  |
| 1341   | Layout 1             | `faa47a01c43e`  |
| 1340   | Layout 1             | `faa47a01c43e`  |
| 1338   | Layout 1             | `faa47a01c43e`  |
| 1335   | Layout 1             | `faa47a01c43e`  |
| 1333   | Layout 1             | `faa47a01c43e`  |
| 1329   | Layout 1             | `faa47a01c43e`  |
| 1327   | Layout 1             | `faa47a01c43e`  |
| 1324   | Layout 1             | `faa47a01c43e`  |
| 1321   | Layout 1             | `faa47a01c43e`  |
| 1319   | Layout 1             | `faa47a01c43e`  |
| 1318   | Layout 1             | `faa47a01c43e`  |
| 1316   | Layout 1             | `faa47a01c43e`  |
| 1313   | Layout 1             | `faa47a01c43e`  |
| 1311   | Layout 1             | `faa47a01c43e`  |
| 1309   | Layout 1             | `faa47a01c43e`  |
| 1304   | Layout 1             | `faa47a01c43e`  |
| 1292   | Layout 1             | `faa47a01c43e`  |
| 1286   | Layout 1             | `faa47a01c43e`  |
| 1280   | Layout 1             | `faa47a01c43e`  |
| 1276   | No documented layout | `faa47a01c43e`  |
| 1267   | No documented layout | `faa47a01c43e`  |
| 1261   | No documented layout | `faa47a01c43e`  |
| 1256   | No documented layout | `faa47a01c43e`  |
| 1250   | No documented layout | `faa47a01c43e`  |
| 1246   | No documented layout | `faa47a01c43e`  |
| 1239   | No documented layout | `faa47a01c43e`  |
| 1230   | No documented layout | `faa47a01c43e`  |
| 1226   | No documented layout | `faa47a01c43e`  |
| 1220   | No documented layout | `faa47a01c43e`  |
| 1217   | No documented layout | `faa47a01c43e`  |
| 1211   | No documented layout | `faa47a01c43e`  |
| 1210   | No documented layout | `faa47a01c43e`  |
| 1208   | No documented layout | `faa47a01c43e`  |
| 1203   | No documented layout | `faa47a01c43e`  |
| 1197   | No documented layout | `faa47a01c43e`  |
| 1194   | No documented layout | `faa47a01c43e`  |
| 1192   | No documented layout | `faa47a01c43e`  |
| 1187   | No documented layout | `faa47a01c43e`  |
| 1183   | No documented layout | `faa47a01c43e`  |
| 1177   | No documented layout | `faa47a01c43e`  |
| 1173   | No documented layout | `faa47a01c43e`  |
| 1167   | No documented layout | `faa47a01c43e`  |
| 1164   | No documented layout | `faa47a01c43e`  |
| 1156   | No documented layout | `faa47a01c43e`  |
| 1149   | No documented layout | `faa47a01c43e`  |
| 1144   | No documented layout | `faa47a01c43e`  |
| 1137   | No documented layout | `faa47a01c43e`  |
| 1132   | No documented layout | `faa47a01c43e`  |
| 1127   | No documented layout | `faa47a01c43e`  |
| 1122   | No documented layout | `faa47a01c43e`  |
| 1118   | No documented layout | `faa47a01c43e`  |
| 1114   | No documented layout | `faa47a01c43e`  |
| 1109   | No documented layout | `faa47a01c43e`  |
| 1102   | No documented layout | `faa47a01c43e`  |
| 1096   | No documented layout | `faa47a01c43e`  |
| 1088   | No documented layout | `faa47a01c43e`  |
| 1081   | No documented layout | `faa47a01c43e`  |
| 1076   | No documented layout | `faa47a01c43e`  |
| 1069   | No documented layout | `faa47a01c43e`  |
| 1064   | No documented layout | `faa47a01c43e`  |
| 1058   | No documented layout | `faa47a01c43e`  |
| 1051   | No documented layout | `faa47a01c43e`  |
| 1044   | No documented layout | `faa47a01c43e`  |
| 1036   | No documented layout | `faa47a01c43e`  |
| 1026   | No documented layout | `faa47a01c43e`  |
| 1016   | No documented layout | `faa47a01c43e`  |
| 1009   | No documented layout | `faa47a01c43e`  |
| 1005   | No documented layout | `faa47a01c43e`  |
| 1000   | No documented layout | `faa47a01c43e`  |
| 998    | No documented layout | `faa47a01c43e`  |
| 990    | No documented layout | `faa47a01c43e`  |
| 979    | No documented layout | `faa47a01c43e`  |
| 972    | No documented layout | `faa47a01c43e`  |
| 963    | No documented layout | `faa47a01c43e`  |
| 955    | No documented layout | `faa47a01c43e`  |
| 946    | No documented layout | `faa47a01c43e`  |
| 938    | No documented layout | `faa47a01c43e`  |
| 927    | No documented layout | `faa47a01c43e`  |
| 911    | No documented layout | `faa47a01c43e`  |
| 904    | No documented layout | `faa47a01c43e`  |
| 899    | No documented layout | `faa47a01c43e`  |
| 894    | No documented layout | `faa47a01c43e`  |
| 885    | No documented layout | `faa47a01c43e`  |
| 879    | No documented layout | `faa47a01c43e`  |
| 872    | No documented layout | `faa47a01c43e`  |
| 864    | No documented layout | `faa47a01c43e`  |
| 855    | No documented layout | `faa47a01c43e`  |
| 853    | No documented layout | `faa47a01c43e`  |
| 845    | No documented layout | `faa47a01c43e`  |
| 837    | No documented layout | `faa47a01c43e`  |
| 829    | No documented layout | `faa47a01c43e`  |
| 822    | No documented layout | `faa47a01c43e`  |
| 814    | No documented layout | `faa47a01c43e`  |
| 805    | No documented layout | `faa47a01c43e`  |
| 794    | No documented layout | `faa47a01c43e`  |
| 787    | No documented layout | `faa47a01c43e`  |
| 780    | No documented layout | `faa47a01c43e`  |
| 771    | No documented layout | `faa47a01c43e`  |
| 760    | No documented layout | `faa47a01c43e`  |
| 748    | No documented layout | `faa47a01c43e`  |
| 741    | No documented layout | `faa47a01c43e`  |
| 736    | No documented layout | `faa47a01c43e`  |
| 731    | No documented layout | `faa47a01c43e`  |
| 723    | No documented layout | `faa47a01c43e`  |
| 711    | No documented layout | `faa47a01c43e`  |
| 707    | No documented layout | `faa47a01c43e`  |
| 697    | No documented layout | `faa47a01c43e`  |
| 689    | No documented layout | `faa47a01c43e`  |
| 683    | No documented layout | `faa47a01c43e`  |
| 678    | No documented layout | `faa47a01c43e`  |
| 670    | No documented layout | `faa47a01c43e`  |
| 661    | No documented layout | `faa47a01c43e`  |
| 656    | No documented layout | `faa47a01c43e`  |
| 652    | No documented layout | `faa47a01c43e`  |
| 643    | No documented layout | `faa47a01c43e`  |
| 637    | No documented layout | `faa47a01c43e`  |
| 630    | No documented layout | `faa47a01c43e`  |
| 627    | No documented layout | `faa47a01c43e`  |
| 621    | No documented layout | `faa47a01c43e`  |
| 617    | No documented layout | `faa47a01c43e`  |
| 615    | No documented layout | `faa47a01c43e`  |
| 606    | No documented layout | `faa47a01c43e`  |
| 599    | No documented layout | `faa47a01c43e`  |
| 592    | No documented layout | `faa47a01c43e`  |
| 586    | No documented layout | `faa47a01c43e`  |
| 577    | No documented layout | `faa47a01c43e`  |
| 569    | No documented layout | `faa47a01c43e`  |
| 561    | No documented layout | `faa47a01c43e`  |
| 554    | No documented layout | `faa47a01c43e`  |
| 542    | No documented layout | `faa47a01c43e`  |
| 532    | No documented layout | `faa47a01c43e`  |
| 531    | No documented layout | `faa47a01c43e`  |
| 526    | No documented layout | `faa47a01c43e`  |
| 521    | No documented layout | `faa47a01c43e`  |
| 517    | No documented layout | `faa47a01c43e`  |
| 510    | No documented layout | `faa47a01c43e`  |
| 508    | No documented layout | `faa47a01c43e`  |
| 504    | No documented layout | `faa47a01c43e`  |
| 497    | No documented layout | `faa47a01c43e`  |
| 491    | No documented layout | `faa47a01c43e`  |
| 485    | No documented layout | `faa47a01c43e`  |
| 478    | No documented layout | `faa47a01c43e`  |
| 472    | No documented layout | `faa47a01c43e`  |
| 466    | No documented layout | `faa47a01c43e`  |
| 457    | No documented layout | `faa47a01c43e`  |
| 452    | No documented layout | `faa47a01c43e`  |
| 449    | No documented layout | `faa47a01c43e`  |
| 435    | No documented layout | `faa47a01c43e`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                 |
| --------------------- | -------- | -------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Category names, type 44 keyed (main, sub, filter 1, filter 2); see Notes |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type            | Field              | Notes                                                   |
| ------------------- | --------------- | ------------------ | ------------------------------------------------------- |
| `+0x00`             | char[4]         | magic              | ASCII `PABR`                                            |
| `+0x04`             | u32             | row_count          | Number of main categories; `18` on client 3474          |
| `+0x08`             | Row[row_count]  | rows               | See Row; sorted by `key`                                |
| `rows+0x00`         | String Table    | string_table       | The Korean category names                               |
| `string_table+0x00` | u32             | string_table_start | Absolute offset of `string_count` (`0x96E` on client 3474) |
| `string_table+0x04` | u32             | zero               | Always `0`                                              |

### Row (variable: 22 bytes + lists)

A list is a u32 count followed by that many Category Values.

| Offset                  | Type                               | Field                     | Notes                                                                 |
| ----------------------- | ---------------------------------- | ------------------------- | --------------------------------------------------------------------- |
| `+0x00`                 | u8                                 | key                       | Main category number; equals `main_category.category_no` on every row (clients 1784 and 3474) |
| `+0x01`                 | Category Value                     | main_category             | `getMainCategoryValue()`; `1`, then `5` to `85` in steps of 5       |
| `+0x06`                 | u32                                | sub_category_count        | Number of `sub_categories`; `getSubCategoryListCount()`               |
| `+0x0A`                 | Category Value[sub_category_count] | sub_categories            | `getSubCategoryAt(i)`; the entries of the market's category list      |
| `sub_categories+0x00`   | u32                                | filter1_count             | Number of `filter1_values`; `0` on 6 of 18 rows (client 3474)         |
| `sub_categories+0x04`   | Category Value[filter1_count]      | filter1_values            | Enhancement levels (`+ 0` to `PEN (V)`), stone tiers, classes or dye colours |
| `filter1_values+0x00`   | u32                                | filter2_count             | Number of `filter2_values`; only Main Weapon (3) and Alchemy Stone (4) have any |
| `filter1_values+0x04`   | Category Value[filter2_count]      | filter2_values            | Grade colours: `2` green, `3` blue, `4` yellow, and `1` white on Alchemy Stone |
| `filter2_values+0x00`   | u32                                | text_no                   | Leftover memory, see Field Names                                      |

### Category Value (5 bytes)

| Offset  | Type | Field       | Notes                                                                  |
| ------- | ---- | ----------- | ---------------------------------------------------------------------- |
| `+0x00` | u8   | category_no | `getCategoryNo()`; unique within its list, from 1 with gaps            |
| `+0x01` | u32  | name_ref    | String table index of the Korean name (`getCategoryName()` text in the Korean client) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                    |
| ------- | ------------------ | ------------ | -------------------------------------------------------- |
| `+0x00` | u32                | string_count | `291` on client 3474                                     |
| `+0x04` | pstr[string_count] | strings      | All wide; `name_ref` indexes them, each string once      |

## Field Names

The names are the `MarketCategoryNameTag` sheet of the version 1784 server
datasheets, with the columns `MarketCategory1`, `MarketCategory2`,
`MarketFilter1`, `MarketFilter2` and `NameTag`. A sheet row with only
`MarketCategory1` set is a `main_category`, one with `MarketCategory2` set a
`sub_categories` entry, and one with `MarketFilter1` or `MarketFilter2` set
a `filter1_values` or `filter2_values` entry; its `NameTag` is the string
`name_ref` points at.

| Keys compared                          | Same name (client 1784) | Same name (client 3474) |
| -------------------------------------- | ----------------------- | ----------------------- |
| (category, sub-category, filter 1, filter 2) | 359 of 359        | 328 of 344              |

The sheet has 360 rows; its one row with no entry in the file is
`MarketCategory1` 10, `MarketCategory2` 18 (`악기`), and both clients skip
sub-category 18 under Awakening. The 16 misses on client 3474 are lists
that were re-sorted after client 1784: Material, Enhancement, Consumables
and Magic Crystal (Magic Crystal's sub-categories were gear slots on
client 1784 and are crystal types on client 3474).

`text_no` is the row number of the category's names in
`Head_LanguageData_*.dbss` (LOC type 44), which the client uses to replace the
Korean names of the category, its sub-categories and its filters. I checked
this in the game code of client 1784. The value in the file has no meaning:
it is `7` on 10 of 18 rows on client 3474 and on 13 of 17 rows on client 1784
(`0` on 3 more there), and the other rows hold bytes that read as UTF-16 text
fragments (`72 00 71 00` is `rq`), memory the build did not clear.

## Notes

- LOC type 44 holds the English names, keyed `str_id1` main category,
  `str_id2` sub-category, `str_id3` filter 1 and `str_id4` filter 2, with
  `0` for the parts a row does not have: (1, 0, 0, 0) is `Main Weapon`,
  (10, 17, 0, 0) `Greatbow`, (1, 0, 17, 0) `PRI (I)`. On client 3474 it
  covers 413 of the 420 keys of the file; the 7 others are the
  `filter2_values` grade colours, which have no LOC text. LOC also keeps 8
  keys the file no longer has (Magic Crystal's old gear-slot entries and
  Dye filter 1 `Real Red`).
- The market lists the categories through
  `PaGlobalFunc_getItemMarketCategoryListAndSetUI` in
  `global_util_itemacquirehelper.luac`, in file order: each row, then its
  `sub_categories`. The Lua reads `getFilterListCount(0)` in two places and
  uses the result nowhere; no Lua reads a filter entry.
- The sheet `MarketCategoryOrder` of the same client 1784 source has a
  `ContentsGroupKey` per (`MarketCategory1`, `MarketCategory2`); the file
  holds no such column.
