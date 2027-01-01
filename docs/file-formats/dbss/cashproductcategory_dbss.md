# `cashproductcategory.dbss` Format

## Purpose

The Pearl Shop category tree: the main categories (the shop tabs), their
middle categories and the small categories under those, each with its
Korean name, price type, tag and the unique number coupons and products
point at. The Pearl Shop Lua (`panel_pearlshop_category.luac`,
`panel_ingamecashshop.luac`) reads a main category through
`ToClient_GetMainCategoryStaticStatusWrapperByKeyRaw(key)` and the names
through `getCashCategoryName(main, middle)`; the main keys are
`CppEnums.CashProductCategory` (`1` Pearl, `2` Mileage, `3` Normal, `4`
Costumes, `5` Furniture, `6` Servant, `7` Pet, `8` Beauty, `9` HotNew, `15`
StepUp). [`coupon.dbss`](coupon_dbss.md) names its category by these keys.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records       | Row bytes                   |
| ------ | -------------- | -------------------------------- | ----- | ------------- | --------------------------- |
| 1      | 1286 and later | `cashproductcategory.dbss`       | 6,695 | 138 Category  | 34 to 1,958, 118 on average |
| 1      | 1286 and later | `cashproductcategoryoffset.dbss` | 170   | 15 Offset Row | 10                          |

| Layout | File                             | Known            | Unknown    |
| ------ | -------------------------------- | ---------------- | ---------- |
| 1      | `cashproductcategory.dbss`       | 6,695 B (100.0%) | 0 B (0.0%) |
| 1      | `cashproductcategoryoffset.dbss` | 170 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `dfd762077c84`  |
| 3561   | Layout 1 | `dfd762077c84`  |
| 3537   | Layout 1 | `dfd762077c84`  |
| 3483   | Layout 1 | `dfd762077c84`  |
| 3482   | Layout 1 | `dfd762077c84`  |
| 3474   | Layout 1 | `dfd762077c84`  |
| 3473   | Layout 1 | `dfd762077c84`  |
| 3464   | Layout 1 | `dfd762077c84`  |
| 3458   | Layout 1 | `dfd762077c84`  |
| 3454   | Layout 1 | `dfd762077c84`  |
| 3444   | Layout 1 | `dfd762077c84`  |
| 3435   | Layout 1 | `dfd762077c84`  |
| 3426   | Layout 1 | `dfd762077c84`  |
| 3418   | Layout 1 | `dfd762077c84`  |
| 3412   | Layout 1 | `dfd762077c84`  |
| 3402   | Layout 1 | `dfd762077c84`  |
| 3396   | Layout 1 | `dfd762077c84`  |
| 3387   | Layout 1 | `dfd762077c84`  |
| 3381   | Layout 1 | `dfd762077c84`  |
| 3373   | Layout 1 | `dfd762077c84`  |
| 3364   | Layout 1 | `dfd762077c84`  |
| 3356   | Layout 1 | `dfd762077c84`  |
| 3349   | Layout 1 | `dfd762077c84`  |
| 3342   | Layout 1 | `dfd762077c84`  |
| 3335   | Layout 1 | `dfd762077c84`  |
| 3326   | Layout 1 | `dfd762077c84`  |
| 3321   | Layout 1 | `dfd762077c84`  |
| 3314   | Layout 1 | `dfd762077c84`  |
| 3303   | Layout 1 | `dfd762077c84`  |
| 3302   | Layout 1 | `dfd762077c84`  |
| 3293   | Layout 1 | `dfd762077c84`  |
| 3283   | Layout 1 | `dfd762077c84`  |
| 3275   | Layout 1 | `dfd762077c84`  |
| 3267   | Layout 1 | `dfd762077c84`  |
| 3258   | Layout 1 | `dfd762077c84`  |
| 3251   | Layout 1 | `dfd762077c84`  |
| 3242   | Layout 1 | `dfd762077c84`  |
| 3235   | Layout 1 | `dfd762077c84`  |
| 3229   | Layout 1 | `dfd762077c84`  |
| 3212   | Layout 1 | `dfd762077c84`  |
| 3203   | Layout 1 | `dfd762077c84`  |
| 3193   | Layout 1 | `dfd762077c84`  |
| 3186   | Layout 1 | `dfd762077c84`  |
| 3177   | Layout 1 | `dfd762077c84`  |
| 3169   | Layout 1 | `dfd762077c84`  |
| 3158   | Layout 1 | `dfd762077c84`  |
| 3151   | Layout 1 | `dfd762077c84`  |
| 3144   | Layout 1 | `dfd762077c84`  |
| 3133   | Layout 1 | `dfd762077c84`  |
| 3125   | Layout 1 | `dfd762077c84`  |
| 3118   | Layout 1 | `dfd762077c84`  |
| 3111   | Layout 1 | `dfd762077c84`  |
| 3103   | Layout 1 | `dfd762077c84`  |
| 3095   | Layout 1 | `dfd762077c84`  |
| 3086   | Layout 1 | `dfd762077c84`  |
| 3072   | Layout 1 | `dfd762077c84`  |
| 3062   | Layout 1 | `dfd762077c84`  |
| 3052   | Layout 1 | `dfd762077c84`  |
| 3045   | Layout 1 | `dfd762077c84`  |
| 3037   | Layout 1 | `dfd762077c84`  |
| 3030   | Layout 1 | `dfd762077c84`  |
| 3021   | Layout 1 | `dfd762077c84`  |
| 3012   | Layout 1 | `dfd762077c84`  |
| 3002   | Layout 1 | `dfd762077c84`  |
| 2995   | Layout 1 | `dfd762077c84`  |
| 2987   | Layout 1 | `dfd762077c84`  |
| 2978   | Layout 1 | `dfd762077c84`  |
| 2970   | Layout 1 | `dfd762077c84`  |
| 2959   | Layout 1 | `dfd762077c84`  |
| 2951   | Layout 1 | `dfd762077c84`  |
| 2942   | Layout 1 | `dfd762077c84`  |
| 2935   | Layout 1 | `dfd762077c84`  |
| 2932   | Layout 1 | `dfd762077c84`  |
| 2923   | Layout 1 | `dfd762077c84`  |
| 2919   | Layout 1 | `dfd762077c84`  |
| 2907   | Layout 1 | `dfd762077c84`  |
| 2900   | Layout 1 | `dfd762077c84`  |
| 2891   | Layout 1 | `dfd762077c84`  |
| 2882   | Layout 1 | `dfd762077c84`  |
| 2872   | Layout 1 | `dfd762077c84`  |
| 2863   | Layout 1 | `dfd762077c84`  |
| 2855   | Layout 1 | `dfd762077c84`  |
| 2849   | Layout 1 | `dfd762077c84`  |
| 2844   | Layout 1 | `dfd762077c84`  |
| 2834   | Layout 1 | `dfd762077c84`  |
| 2825   | Layout 1 | `dfd762077c84`  |
| 2819   | Layout 1 | `dfd762077c84`  |
| 2811   | Layout 1 | `dfd762077c84`  |
| 2803   | Layout 1 | `dfd762077c84`  |
| 2794   | Layout 1 | `dfd762077c84`  |
| 2783   | Layout 1 | `dfd762077c84`  |
| 2774   | Layout 1 | `dfd762077c84`  |
| 2765   | Layout 1 | `dfd762077c84`  |
| 2756   | Layout 1 | `dfd762077c84`  |
| 2750   | Layout 1 | `dfd762077c84`  |
| 2743   | Layout 1 | `dfd762077c84`  |
| 2736   | Layout 1 | `dfd762077c84`  |
| 2726   | Layout 1 | `dfd762077c84`  |
| 2717   | Layout 1 | `dfd762077c84`  |
| 2709   | Layout 1 | `dfd762077c84`  |
| 2703   | Layout 1 | `dfd762077c84`  |
| 2695   | Layout 1 | `dfd762077c84`  |
| 2684   | Layout 1 | `dfd762077c84`  |
| 2672   | Layout 1 | `dfd762077c84`  |
| 2665   | Layout 1 | `dfd762077c84`  |
| 2657   | Layout 1 | `dfd762077c84`  |
| 2649   | Layout 1 | `dfd762077c84`  |
| 2644   | Layout 1 | `dfd762077c84`  |
| 2637   | Layout 1 | `dfd762077c84`  |
| 2629   | Layout 1 | `dfd762077c84`  |
| 2619   | Layout 1 | `dfd762077c84`  |
| 2612   | Layout 1 | `dfd762077c84`  |
| 2606   | Layout 1 | `dfd762077c84`  |
| 2602   | Layout 1 | `dfd762077c84`  |
| 2601   | Layout 1 | `dfd762077c84`  |
| 2592   | Layout 1 | `dfd762077c84`  |
| 2583   | Layout 1 | `dfd762077c84`  |
| 2575   | Layout 1 | `dfd762077c84`  |
| 2567   | Layout 1 | `dfd762077c84`  |
| 2560   | Layout 1 | `dfd762077c84`  |
| 2553   | Layout 1 | `dfd762077c84`  |
| 2545   | Layout 1 | `dfd762077c84`  |
| 2538   | Layout 1 | `dfd762077c84`  |
| 2529   | Layout 1 | `dfd762077c84`  |
| 2519   | Layout 1 | `dfd762077c84`  |
| 2513   | Layout 1 | `dfd762077c84`  |
| 2510   | Layout 1 | `dfd762077c84`  |
| 2507   | Layout 1 | `dfd762077c84`  |
| 2503   | Layout 1 | `dfd762077c84`  |
| 2498   | Layout 1 | `dfd762077c84`  |
| 2492   | Layout 1 | `dfd762077c84`  |
| 2487   | Layout 1 | `dfd762077c84`  |
| 2480   | Layout 1 | `dfd762077c84`  |
| 2474   | Layout 1 | `dfd762077c84`  |
| 2468   | Layout 1 | `dfd762077c84`  |
| 2460   | Layout 1 | `dfd762077c84`  |
| 2453   | Layout 1 | `dfd762077c84`  |
| 2444   | Layout 1 | `dfd762077c84`  |
| 2438   | Layout 1 | `dfd762077c84`  |
| 2434   | Layout 1 | `dfd762077c84`  |
| 2429   | Layout 1 | `dfd762077c84`  |
| 2421   | Layout 1 | `dfd762077c84`  |
| 2414   | Layout 1 | `dfd762077c84`  |
| 2407   | Layout 1 | `dfd762077c84`  |
| 2401   | Layout 1 | `dfd762077c84`  |
| 2397   | Layout 1 | `dfd762077c84`  |
| 2393   | Layout 1 | `dfd762077c84`  |
| 2384   | Layout 1 | `dfd762077c84`  |
| 2378   | Layout 1 | `dfd762077c84`  |
| 2372   | Layout 1 | `dfd762077c84`  |
| 2358   | Layout 1 | `dfd762077c84`  |
| 2352   | Layout 1 | `dfd762077c84`  |
| 2347   | Layout 1 | `dfd762077c84`  |
| 2343   | Layout 1 | `dfd762077c84`  |
| 2335   | Layout 1 | `dfd762077c84`  |
| 2327   | Layout 1 | `dfd762077c84`  |
| 2324   | Layout 1 | `dfd762077c84`  |
| 2319   | Layout 1 | `dfd762077c84`  |
| 2313   | Layout 1 | `dfd762077c84`  |
| 2308   | Layout 1 | `dfd762077c84`  |
| 2302   | Layout 1 | `dfd762077c84`  |
| 2295   | Layout 1 | `dfd762077c84`  |
| 2290   | Layout 1 | `dfd762077c84`  |
| 2284   | Layout 1 | `dfd762077c84`  |
| 2276   | Layout 1 | `dfd762077c84`  |
| 2269   | Layout 1 | `dfd762077c84`  |
| 2259   | Layout 1 | `dfd762077c84`  |
| 2250   | Layout 1 | `dfd762077c84`  |
| 2243   | Layout 1 | `dfd762077c84`  |
| 2235   | Layout 1 | `dfd762077c84`  |
| 2229   | Layout 1 | `dfd762077c84`  |
| 2224   | Layout 1 | `dfd762077c84`  |
| 2218   | Layout 1 | `dfd762077c84`  |
| 2215   | Layout 1 | `dfd762077c84`  |
| 2207   | Layout 1 | `dfd762077c84`  |
| 2203   | Layout 1 | `dfd762077c84`  |
| 2196   | Layout 1 | `dfd762077c84`  |
| 2192   | Layout 1 | `dfd762077c84`  |
| 2189   | Layout 1 | `dfd762077c84`  |
| 2183   | Layout 1 | `dfd762077c84`  |
| 2179   | Layout 1 | `dfd762077c84`  |
| 2171   | Layout 1 | `dfd762077c84`  |
| 2163   | Layout 1 | `dfd762077c84`  |
| 2156   | Layout 1 | `dfd762077c84`  |
| 2151   | Layout 1 | `dfd762077c84`  |
| 2147   | Layout 1 | `dfd762077c84`  |
| 2142   | Layout 1 | `dfd762077c84`  |
| 2138   | Layout 1 | `dfd762077c84`  |
| 2134   | Layout 1 | `dfd762077c84`  |
| 2130   | Layout 1 | `dfd762077c84`  |
| 2122   | Layout 1 | `dfd762077c84`  |
| 2107   | Layout 1 | `dfd762077c84`  |
| 2098   | Layout 1 | `dfd762077c84`  |
| 2089   | Layout 1 | `dfd762077c84`  |
| 2081   | Layout 1 | `dfd762077c84`  |
| 2073   | Layout 1 | `dfd762077c84`  |
| 2067   | Layout 1 | `dfd762077c84`  |
| 2063   | Layout 1 | `dfd762077c84`  |
| 2059   | Layout 1 | `dfd762077c84`  |
| 2052   | Layout 1 | `dfd762077c84`  |
| 2044   | Layout 1 | `dfd762077c84`  |
| 2039   | Layout 1 | `dfd762077c84`  |
| 2032   | Layout 1 | `dfd762077c84`  |
| 2025   | Layout 1 | `dfd762077c84`  |
| 2011   | Layout 1 | `dfd762077c84`  |
| 2005   | Layout 1 | `dfd762077c84`  |
| 2000   | Layout 1 | `dfd762077c84`  |
| 1996   | Layout 1 | `dfd762077c84`  |
| 1991   | Layout 1 | `dfd762077c84`  |
| 1985   | Layout 1 | `dfd762077c84`  |
| 1980   | Layout 1 | `dfd762077c84`  |
| 1969   | Layout 1 | `dfd762077c84`  |
| 1964   | Layout 1 | `dfd762077c84`  |
| 1958   | Layout 1 | `dfd762077c84`  |
| 1950   | Layout 1 | `dfd762077c84`  |
| 1945   | Layout 1 | `dfd762077c84`  |
| 1937   | Layout 1 | `dfd762077c84`  |
| 1933   | Layout 1 | `dfd762077c84`  |
| 1927   | Layout 1 | `dfd762077c84`  |
| 1921   | Layout 1 | `dfd762077c84`  |
| 1914   | Layout 1 | `dfd762077c84`  |
| 1908   | Layout 1 | `dfd762077c84`  |
| 1897   | Layout 1 | `dfd762077c84`  |
| 1892   | Layout 1 | `dfd762077c84`  |
| 1886   | Layout 1 | `dfd762077c84`  |
| 1881   | Layout 1 | `dfd762077c84`  |
| 1871   | Layout 1 | `dfd762077c84`  |
| 1866   | Layout 1 | `dfd762077c84`  |
| 1862   | Layout 1 | `dfd762077c84`  |
| 1854   | Layout 1 | `dfd762077c84`  |
| 1846   | Layout 1 | `dfd762077c84`  |
| 1838   | Layout 1 | `dfd762077c84`  |
| 1832   | Layout 1 | `dfd762077c84`  |
| 1826   | Layout 1 | `dfd762077c84`  |
| 1822   | Layout 1 | `dfd762077c84`  |
| 1818   | Layout 1 | `dfd762077c84`  |
| 1804   | Layout 1 | `dfd762077c84`  |
| 1794   | Layout 1 | `dfd762077c84`  |
| 1790   | Layout 1 | `dfd762077c84`  |
| 1784   | Layout 1 | `dfd762077c84`  |
| 1774   | Layout 1 | `dfd762077c84`  |
| 1771   | Layout 1 | `dfd762077c84`  |
| 1762   | Layout 1 | `dfd762077c84`  |
| 1759   | Layout 1 | `dfd762077c84`  |
| 1754   | Layout 1 | `dfd762077c84`  |
| 1749   | Layout 1 | `dfd762077c84`  |
| 1743   | Layout 1 | `dfd762077c84`  |
| 1737   | Layout 1 | `dfd762077c84`  |
| 1731   | Layout 1 | `dfd762077c84`  |
| 1725   | Layout 1 | `dfd762077c84`  |
| 1717   | Layout 1 | `dfd762077c84`  |
| 1710   | Layout 1 | `dfd762077c84`  |
| 1704   | Layout 1 | `dfd762077c84`  |
| 1698   | Layout 1 | `dfd762077c84`  |
| 1690   | Layout 1 | `dfd762077c84`  |
| 1685   | Layout 1 | `dfd762077c84`  |
| 1680   | Layout 1 | `dfd762077c84`  |
| 1674   | Layout 1 | `dfd762077c84`  |
| 1668   | Layout 1 | `dfd762077c84`  |
| 1659   | Layout 1 | `dfd762077c84`  |
| 1649   | Layout 1 | `dfd762077c84`  |
| 1642   | Layout 1 | `dfd762077c84`  |
| 1636   | Layout 1 | `dfd762077c84`  |
| 1628   | Layout 1 | `dfd762077c84`  |
| 1622   | Layout 1 | `dfd762077c84`  |
| 1614   | Layout 1 | `dfd762077c84`  |
| 1608   | Layout 1 | `dfd762077c84`  |
| 1602   | Layout 1 | `dfd762077c84`  |
| 1598   | Layout 1 | `dfd762077c84`  |
| 1594   | Layout 1 | `dfd762077c84`  |
| 1590   | Layout 1 | `dfd762077c84`  |
| 1587   | Layout 1 | `dfd762077c84`  |
| 1584   | Layout 1 | `dfd762077c84`  |
| 1579   | Layout 1 | `dfd762077c84`  |
| 1572   | Layout 1 | `dfd762077c84`  |
| 1565   | Layout 1 | `dfd762077c84`  |
| 1559   | Layout 1 | `dfd762077c84`  |
| 1554   | Layout 1 | `dfd762077c84`  |
| 1547   | Layout 1 | `dfd762077c84`  |
| 1537   | Layout 1 | `dfd762077c84`  |
| 1529   | Layout 1 | `dfd762077c84`  |
| 1524   | Layout 1 | `dfd762077c84`  |
| 1519   | Layout 1 | `dfd762077c84`  |
| 1509   | Layout 1 | `dfd762077c84`  |
| 1506   | Layout 1 | `dfd762077c84`  |
| 1504   | Layout 1 | `dfd762077c84`  |
| 1500   | Layout 1 | `dfd762077c84`  |
| 1493   | Layout 1 | `dfd762077c84`  |
| 1489   | Layout 1 | `dfd762077c84`  |
| 1485   | Layout 1 | `dfd762077c84`  |
| 1481   | Layout 1 | `dfd762077c84`  |
| 1474   | Layout 1 | `dfd762077c84`  |
| 1466   | Layout 1 | `dfd762077c84`  |
| 1462   | Layout 1 | `dfd762077c84`  |
| 1459   | Layout 1 | `dfd762077c84`  |
| 1453   | Layout 1 | `dfd762077c84`  |
| 1450   | Layout 1 | `dfd762077c84`  |
| 1445   | Layout 1 | `dfd762077c84`  |
| 1439   | Layout 1 | `dfd762077c84`  |
| 1433   | Layout 1 | `dfd762077c84`  |
| 1430   | Layout 1 | `dfd762077c84`  |
| 1426   | Layout 1 | `dfd762077c84`  |
| 1421   | Layout 1 | `dfd762077c84`  |
| 1417   | Layout 1 | `dfd762077c84`  |
| 1416   | Layout 1 | `dfd762077c84`  |
| 1409   | Layout 1 | `dfd762077c84`  |
| 1405   | Layout 1 | `dfd762077c84`  |
| 1401   | Layout 1 | `dfd762077c84`  |
| 1396   | Layout 1 | `dfd762077c84`  |
| 1391   | Layout 1 | `dfd762077c84`  |
| 1390   | Layout 1 | `dfd762077c84`  |
| 1386   | Layout 1 | `dfd762077c84`  |
| 1381   | Layout 1 | `dfd762077c84`  |
| 1379   | Layout 1 | `dfd762077c84`  |
| 1372   | Layout 1 | `dfd762077c84`  |
| 1366   | Layout 1 | `dfd762077c84`  |
| 1364   | Layout 1 | `dfd762077c84`  |
| 1363   | Layout 1 | `dfd762077c84`  |
| 1360   | Layout 1 | `dfd762077c84`  |
| 1358   | Layout 1 | `dfd762077c84`  |
| 1355   | Layout 1 | `dfd762077c84`  |
| 1351   | Layout 1 | `dfd762077c84`  |
| 1348   | Layout 1 | `dfd762077c84`  |
| 1346   | Layout 1 | `dfd762077c84`  |
| 1341   | Layout 1 | `dfd762077c84`  |
| 1340   | Layout 1 | `dfd762077c84`  |
| 1338   | Layout 1 | `dfd762077c84`  |
| 1335   | Layout 1 | `dfd762077c84`  |
| 1333   | Layout 1 | `dfd762077c84`  |
| 1329   | Layout 1 | `dfd762077c84`  |
| 1327   | Layout 1 | `dfd762077c84`  |
| 1324   | Layout 1 | `dfd762077c84`  |
| 1321   | Layout 1 | `dfd762077c84`  |
| 1319   | Layout 1 | `dfd762077c84`  |
| 1318   | Layout 1 | `dfd762077c84`  |
| 1316   | Layout 1 | `dfd762077c84`  |
| 1313   | Layout 1 | `dfd762077c84`  |
| 1311   | Layout 1 | `dfd762077c84`  |
| 1309   | Layout 1 | `dfd762077c84`  |
| 1304   | Layout 1 | `dfd762077c84`  |
| 1292   | Layout 1 | `dfd762077c84`  |
| 1286   | Layout 1 | `dfd762077c84`  |
| 1280   | No file  | `dfd762077c84`  |
| 1276   | No file  | `dfd762077c84`  |
| 1267   | No file  | `dfd762077c84`  |
| 1261   | No file  | `dfd762077c84`  |
| 1256   | No file  | `dfd762077c84`  |
| 1250   | No file  | `dfd762077c84`  |
| 1246   | No file  | `dfd762077c84`  |
| 1239   | No file  | `dfd762077c84`  |
| 1230   | No file  | `dfd762077c84`  |
| 1226   | No file  | `dfd762077c84`  |
| 1220   | No file  | `dfd762077c84`  |
| 1217   | No file  | `dfd762077c84`  |
| 1211   | No file  | `dfd762077c84`  |
| 1210   | No file  | `dfd762077c84`  |
| 1208   | No file  | `dfd762077c84`  |
| 1203   | No file  | `dfd762077c84`  |
| 1197   | No file  | `dfd762077c84`  |
| 1194   | No file  | `dfd762077c84`  |
| 1192   | No file  | `dfd762077c84`  |
| 1187   | No file  | `dfd762077c84`  |
| 1183   | No file  | `dfd762077c84`  |
| 1177   | No file  | `dfd762077c84`  |
| 1173   | No file  | `dfd762077c84`  |
| 1167   | No file  | `dfd762077c84`  |
| 1164   | No file  | `dfd762077c84`  |
| 1156   | No file  | `dfd762077c84`  |
| 1149   | No file  | `dfd762077c84`  |
| 1144   | No file  | `dfd762077c84`  |
| 1137   | No file  | `dfd762077c84`  |
| 1132   | No file  | `dfd762077c84`  |
| 1127   | No file  | `dfd762077c84`  |
| 1122   | No file  | `dfd762077c84`  |
| 1118   | No file  | `dfd762077c84`  |
| 1114   | No file  | `dfd762077c84`  |
| 1109   | No file  | `dfd762077c84`  |
| 1102   | No file  | `dfd762077c84`  |
| 1096   | No file  | `dfd762077c84`  |
| 1088   | No file  | `dfd762077c84`  |
| 1081   | No file  | `dfd762077c84`  |
| 1076   | No file  | `dfd762077c84`  |
| 1069   | No file  | `dfd762077c84`  |
| 1064   | No file  | `dfd762077c84`  |
| 1058   | No file  | `dfd762077c84`  |
| 1051   | No file  | `dfd762077c84`  |
| 1044   | No file  | `dfd762077c84`  |
| 1036   | No file  | `dfd762077c84`  |
| 1026   | No file  | `dfd762077c84`  |
| 1016   | No file  | `dfd762077c84`  |
| 1009   | No file  | `dfd762077c84`  |
| 1005   | No file  | `dfd762077c84`  |
| 1000   | No file  | `dfd762077c84`  |
| 998    | No file  | `dfd762077c84`  |
| 990    | No file  | `dfd762077c84`  |
| 979    | No file  | `dfd762077c84`  |
| 972    | No file  | `dfd762077c84`  |
| 963    | No file  | `dfd762077c84`  |
| 955    | No file  | `dfd762077c84`  |
| 946    | No file  | `dfd762077c84`  |
| 938    | No file  | `dfd762077c84`  |
| 927    | No file  | `dfd762077c84`  |
| 911    | No file  | `dfd762077c84`  |
| 904    | No file  | `dfd762077c84`  |
| 899    | No file  | `dfd762077c84`  |
| 894    | No file  | `dfd762077c84`  |
| 885    | No file  | `dfd762077c84`  |
| 879    | No file  | `dfd762077c84`  |
| 872    | No file  | `dfd762077c84`  |
| 864    | No file  | `dfd762077c84`  |
| 855    | No file  | `dfd762077c84`  |
| 853    | No file  | `dfd762077c84`  |
| 845    | No file  | `dfd762077c84`  |
| 837    | No file  | `dfd762077c84`  |
| 829    | No file  | `dfd762077c84`  |
| 822    | No file  | `dfd762077c84`  |
| 814    | No file  | `dfd762077c84`  |
| 805    | No file  | `dfd762077c84`  |
| 794    | No file  | `dfd762077c84`  |
| 787    | No file  | `dfd762077c84`  |
| 780    | No file  | `dfd762077c84`  |
| 771    | No file  | `dfd762077c84`  |
| 760    | No file  | `dfd762077c84`  |
| 748    | No file  | `dfd762077c84`  |
| 741    | No file  | `dfd762077c84`  |
| 736    | No file  | `dfd762077c84`  |
| 731    | No file  | `dfd762077c84`  |
| 723    | No file  | `dfd762077c84`  |
| 711    | No file  | `dfd762077c84`  |
| 707    | No file  | `dfd762077c84`  |
| 697    | No file  | `dfd762077c84`  |
| 689    | No file  | `dfd762077c84`  |
| 683    | No file  | `dfd762077c84`  |
| 678    | No file  | `dfd762077c84`  |
| 670    | No file  | `dfd762077c84`  |
| 661    | No file  | `dfd762077c84`  |
| 656    | No file  | `dfd762077c84`  |
| 652    | No file  | `dfd762077c84`  |
| 643    | No file  | `dfd762077c84`  |
| 637    | No file  | `dfd762077c84`  |
| 630    | No file  | `dfd762077c84`  |
| 627    | No file  | `dfd762077c84`  |
| 621    | No file  | `dfd762077c84`  |
| 617    | No file  | `dfd762077c84`  |
| 615    | No file  | `dfd762077c84`  |
| 606    | No file  | `dfd762077c84`  |
| 599    | No file  | `dfd762077c84`  |
| 592    | No file  | `dfd762077c84`  |
| 586    | No file  | `dfd762077c84`  |
| 577    | No file  | `dfd762077c84`  |
| 569    | No file  | `dfd762077c84`  |
| 561    | No file  | `dfd762077c84`  |
| 554    | No file  | `dfd762077c84`  |
| 542    | No file  | `dfd762077c84`  |
| 532    | No file  | `dfd762077c84`  |
| 531    | No file  | `dfd762077c84`  |
| 526    | No file  | `dfd762077c84`  |
| 521    | No file  | `dfd762077c84`  |
| 517    | No file  | `dfd762077c84`  |
| 510    | No file  | `dfd762077c84`  |
| 508    | No file  | `dfd762077c84`  |
| 504    | No file  | `dfd762077c84`  |
| 497    | No file  | `dfd762077c84`  |
| 491    | No file  | `dfd762077c84`  |
| 485    | No file  | `dfd762077c84`  |
| 478    | No file  | `dfd762077c84`  |
| 472    | No file  | `dfd762077c84`  |
| 466    | No file  | `dfd762077c84`  |
| 457    | No file  | `dfd762077c84`  |
| 452    | No file  | `dfd762077c84`  |
| 449    | No file  | `dfd762077c84`  |
| 435    | No file  | `dfd762077c84`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                                                      |
| -------------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `cashproductcategoryoffset.dbss` | Optional | `main_key -> (data_offset, data_size)` of every main category; the parser walks the main file without it |
| `languagedata_en.loc`            | Optional | Category names, LOC type 51                                                               |

All multi-byte values are little-endian.

## Layout 1

### File Layout

No `PABR` magic. The name of the all-categories entry, then the main
categories, each followed by its children.

| Offset             | Type            | Field                  | Notes                                                                  |
| ------------------ | --------------- | ---------------------- | ---------------------------------------------------------------------- |
| `+0x00`            | str16           | all_name_kr            | `전체(펄 상자, 마일리지 제외)` (all, Pearl Box and Mileage excluded); see Notes |
| `all_name_kr+0x00` | u32             | text_no                | `0` on clients 1286 to 3561. The row of the texts (LOC type `51`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |
| `all_name_kr+0x04` | u8              | is_loaded              | `1` on clients 1286 to 3561, see Notes |
| `all_name_kr+0x05` | u32             | count                  | Number of main categories, `15` on client 3482                         |
| `all_name_kr+0x09` | Category[count] | categories             | See Category                                                           |

### Category (variable: 32 bytes + name and children)

One category; its children follow inside it. A main category's children
are middle categories, theirs small categories; no small category of
clients 1784 and 3482 has children.

| Offset          | Type                  | Field                 | Notes                                                                                        |
| --------------- | --------------------- | --------------------- | -------------------------------------------------------------------------------------------- |
| `+0x00`         | u16                   | category_key          | Main key (`CppEnums.CashProductCategory`), else the key under the parent, from `1`          |
| `+0x02`         | str16                 | name_kr               | Korean name; main names start with a space, `\n` (two characters) breaks a line              |
| `name_kr+0x00`  | u8                    | is_useable            | `0` on main categories `1` and `13` of client 3482, `1` on the other 133 categories          |
| `name_kr+0x01`  | u8                    | price_type            | See Price Types                                                                              |
| `name_kr+0x02`  | u8                    | special_category_type | `2` on main 5 (Furniture) and its seven children and on Step Up 1 to 10, `3` on the appearance change coupons (8, 2), `1` on Hot&New Special (9, 7), else `0` (client 3482) |
| `name_kr+0x03`  | u8                    | tag_type              | Hot&New tag: `1` New, `2` Hot, `3` Event, `4` Sale, `5` Best, `7` Special, `8` to `17` Step Up 1 to 10; `0` elsewhere |
| `name_kr+0x04`  | i32                   | tag_order             | Order of the tag, `1` to `7` on client 3482, `0` where `tag_type` is `0`. `-99` on Step Up 1 to 10 of clients 2215 to 2487 |
| `name_kr+0x08`  | u32                   | unique_no             | Unique number of the category, `1` to `999` on client 3482                                   |
| `name_kr+0x0C`  | u32                   | child_count           | Number of `children`                                                                         |
| `name_kr+0x10`  | Category[child_count] | children              | The categories one level down                                                                |
| `children+0x00` | i16                   | highlight_category_key | The child category the shop opens first, `-1` for none, the value on every category of clients 1286 to 3561, see Notes |
| `children+0x02` | u32                   | text_no               | `0` on clients 1286 to 3561. The row of the texts (LOC type `51`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |

On client 3482 the file holds 15 main, 54 middle and 66 small categories.

### `cashproductcategoryoffset.dbss`

The `PABR` index layout of `characterstaticoffset.dbss`, read by
`parse_pabr_offset_rows()` in `_common/pabr_offset.py`.

| Offset      | Type              | Field        | Notes                                          |
| ----------- | ----------------- | ------------ | ---------------------------------------------- |
| `+0x00`     | char[4]           | magic        | `PABR`                                         |
| `+0x04`     | u32               | count        | Equals the main category count                 |
| `+0x08`     | Offset Row[count] | rows         | See Offset Row                                 |
| `rows+0x00` | u32               | string_count | `0`: the empty PABR string table               |
| `rows+0x04` | u32               | table_start  | End of the rows (`8 + 10 * count`)             |
| `rows+0x08` | u32               | zero         | Always `0`                                     |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                       |
| ------- | ---- | ----------- | ----------------------------------------------------------- |
| `+0x00` | u16  | main_key    | `category_key` of the main category it points at            |
| `+0x02` | u32  | data_offset | Absolute offset of that main category, at its `category_key` |
| `+0x06` | u32  | data_size   | The main category with all its children                     |

On clients 1784 and 3482 the index rows follow the file order and every
one points at the main category with its key.

## Price Types

`price_type` against the `PriceType` text of the version 1784 server sheet (see
Field Names), 88 of 88 categories. The Lua knows the same four as
`__ePriceType_Cash`, `__ePriceType_Pearl`, `__ePriceType_Mileage` and
`__ePriceType_Sliver`.

| Value | Sheet `PriceType` | Categories (client 3482)                      |
| ----- | ----------------- | --------------------------------------------- |
| 0     | `Silver`          | Silver Event Items (main 2, middle 2)          |
| 1     | `Cash`            | Pearl Box (main 1)                             |
| 2     | `Pearl`           | The other 132                                  |
| 3     | `Mileage`         | Loyalties (main 2, middle 1)                   |

## LOC Names

LOC type 51 holds each category's name under `(main, middle, small)`: a
main category writes middle `65535` and small `255`, a middle category
small `255`. All 135 categories of client 3482 have an English name. The
key `(99, 65535, 255)` names the all-categories entry of the file head
(`All (Except for Pearl, Loyalty)`). Older rows with middle or small `0`
(`(1, 0, 0)` `Pearl Box`) are not used by the file.

## Field Names

The `CouponCategory_Table` sheet of the version 1784 server datasheets has the
columns `CashCouponCategory_Main`, `_Middle` and `_Small` (the path),
`IsUseable`, `MoneyType`, `PriceType`, `TagType`, `TagOrder`,
`specialCategoryType`, `CashCouponCategory_Name`, `UniqueNo` and
`IsHighLightCategory` (`0` on every row), 89 rows. 88 of them are the categories
of the client 1784 file; row `99` (`UniqueNo` 70) has the text of `all_name_kr`.

| Field                 | Column                    | Same value (client 1784) | Same value (client 3482) |
| --------------------- | ------------------------- | ------------------------ | ------------------------ |
| category_key          | the path columns          | 88 of 88                 | 83 of 88                 |
| name_kr               | `CashCouponCategory_Name` | 88 of 88                 | 71 of 83                 |
| is_useable            | `IsUseable`               | 88 of 88                 | 82 of 83                 |
| price_type            | `PriceType`               | 88 of 88                 | 82 of 83                 |
| special_category_type | `specialCategoryType`     | 88 of 88                 | 82 of 83                 |
| tag_type              | `TagType`                 | 88 of 88                 | 83 of 83                 |
| tag_order             | `TagOrder`                | 88 of 88                 | 79 of 83                 |
| unique_no             | `UniqueNo`                | 88 of 88                 | 83 of 83                 |

Client 3482 renames 12 of the 83 shared categories, turns main 2 into
`마일리지/\n 은화 상품` with two middle categories (Mileage and the Silver
event items, which the sheet keeps under main 10) and moves the Hot&New
tag orders up by one for Step Up. `MoneyType` (`0` Cash, `1` Pearl, `2`
Mileage, `3` Silver) names the same four in another order, so
`price_type` matches it as well; no other byte holds it.

## Notes

- The name of the all-categories entry is the coupon category text of a
  coupon valid in every category: [`coupon.dbss`](coupon_dbss.md) stores it
  as `category_expression_kr` of 52 of its 117 coupons on client 3482.
- `text_no` is the row the client opens when it runs with split language
  files, once for the all-categories name and once per category. Checked in
  the game code of client 1784.
- `is_loaded` is the state the table had when the file was written: the
  sheet loader adds categories while it is `0`, and the category lookups
  answer only when it is not `0` (game code of client 1784).
- `highlight_category_key` is what `getHighLightCategoryNo(mainKey)` returns,
  and [`panel_ingamecashshop.luac`](../lua/panel_ingamecashshop_luac.md) opens
  that sub tab with the main tab. In the game code of client 1784 a main
  category takes the key of its first middle category added as highlighted,
  but no sheet column sets that mark: `IsHighLightCategory` is not read, so
  the key stays `-1`.
