# `coupon.dbss` Format

## Purpose

The Pearl Shop discount coupons: per coupon its Korean name, how many days
it stays valid, the discount (a rate, or a Pearl amount off a minimum
price), the cap of a rate discount, the icon and the Pearl Shop category it
applies to. The coupon window Lua (`panel_ingamecashshop_coupon.luac`)
reads a held coupon through `ToClient_GetCouponInfoWrapper(index)` and the
getters `getCouponKey()`, `getCouponName()`, `getCouponDisCountRate()`,
`getCouponDisCountPearl()`, `getCouponMaxDisCountPearl()`,
`getCouponMinProductPearl()` and `getCouponCategoryExpression()`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes  | Records        | Row bytes                  |
| ------ | -------------- | ------------------- | ------ | -------------- | -------------------------- |
| 1      | 1256 and later | `coupon.dbss`       | 22,634 | 122 Row        | 155 to 239, 185 on average |
| 1      | 1256 and later | `couponoffset.dbss` | 1,224  | 122 Offset Row | 10                         |

| Layout | File                | Known            | Unknown      |
| ------ | ------------------- | ---------------- | ------------ |
| 1      | `coupon.dbss`       | 22,146 B (97.8%) | 488 B (2.2%) |
| 1      | `couponoffset.dbss` | 1,224 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `28c028c17089`  |
| 3561   | Layout 1 | `28c028c17089`  |
| 3537   | Layout 1 | `28c028c17089`  |
| 3483   | Layout 1 | `28c028c17089`  |
| 3482   | Layout 1 | `28c028c17089`  |
| 3474   | Layout 1 | `28c028c17089`  |
| 3473   | Layout 1 | `28c028c17089`  |
| 3464   | Layout 1 | `28c028c17089`  |
| 3458   | Layout 1 | `28c028c17089`  |
| 3454   | Layout 1 | `28c028c17089`  |
| 3444   | Layout 1 | `28c028c17089`  |
| 3435   | Layout 1 | `28c028c17089`  |
| 3426   | Layout 1 | `28c028c17089`  |
| 3418   | Layout 1 | `28c028c17089`  |
| 3412   | Layout 1 | `28c028c17089`  |
| 3402   | Layout 1 | `28c028c17089`  |
| 3396   | Layout 1 | `28c028c17089`  |
| 3387   | Layout 1 | `28c028c17089`  |
| 3381   | Layout 1 | `28c028c17089`  |
| 3373   | Layout 1 | `28c028c17089`  |
| 3364   | Layout 1 | `28c028c17089`  |
| 3356   | Layout 1 | `28c028c17089`  |
| 3349   | Layout 1 | `28c028c17089`  |
| 3342   | Layout 1 | `28c028c17089`  |
| 3335   | Layout 1 | `28c028c17089`  |
| 3326   | Layout 1 | `28c028c17089`  |
| 3321   | Layout 1 | `28c028c17089`  |
| 3314   | Layout 1 | `28c028c17089`  |
| 3303   | Layout 1 | `28c028c17089`  |
| 3302   | Layout 1 | `28c028c17089`  |
| 3293   | Layout 1 | `28c028c17089`  |
| 3283   | Layout 1 | `28c028c17089`  |
| 3275   | Layout 1 | `28c028c17089`  |
| 3267   | Layout 1 | `28c028c17089`  |
| 3258   | Layout 1 | `28c028c17089`  |
| 3251   | Layout 1 | `28c028c17089`  |
| 3242   | Layout 1 | `28c028c17089`  |
| 3235   | Layout 1 | `28c028c17089`  |
| 3229   | Layout 1 | `28c028c17089`  |
| 3212   | Layout 1 | `28c028c17089`  |
| 3203   | Layout 1 | `28c028c17089`  |
| 3193   | Layout 1 | `28c028c17089`  |
| 3186   | Layout 1 | `28c028c17089`  |
| 3177   | Layout 1 | `28c028c17089`  |
| 3169   | Layout 1 | `28c028c17089`  |
| 3158   | Layout 1 | `28c028c17089`  |
| 3151   | Layout 1 | `28c028c17089`  |
| 3144   | Layout 1 | `28c028c17089`  |
| 3133   | Layout 1 | `28c028c17089`  |
| 3125   | Layout 1 | `28c028c17089`  |
| 3118   | Layout 1 | `28c028c17089`  |
| 3111   | Layout 1 | `28c028c17089`  |
| 3103   | Layout 1 | `28c028c17089`  |
| 3095   | Layout 1 | `28c028c17089`  |
| 3086   | Layout 1 | `28c028c17089`  |
| 3072   | Layout 1 | `28c028c17089`  |
| 3062   | Layout 1 | `28c028c17089`  |
| 3052   | Layout 1 | `28c028c17089`  |
| 3045   | Layout 1 | `28c028c17089`  |
| 3037   | Layout 1 | `28c028c17089`  |
| 3030   | Layout 1 | `28c028c17089`  |
| 3021   | Layout 1 | `28c028c17089`  |
| 3012   | Layout 1 | `28c028c17089`  |
| 3002   | Layout 1 | `28c028c17089`  |
| 2995   | Layout 1 | `28c028c17089`  |
| 2987   | Layout 1 | `28c028c17089`  |
| 2978   | Layout 1 | `28c028c17089`  |
| 2970   | Layout 1 | `28c028c17089`  |
| 2959   | Layout 1 | `28c028c17089`  |
| 2951   | Layout 1 | `28c028c17089`  |
| 2942   | Layout 1 | `28c028c17089`  |
| 2935   | Layout 1 | `28c028c17089`  |
| 2932   | Layout 1 | `28c028c17089`  |
| 2923   | Layout 1 | `28c028c17089`  |
| 2919   | Layout 1 | `28c028c17089`  |
| 2907   | Layout 1 | `28c028c17089`  |
| 2900   | Layout 1 | `28c028c17089`  |
| 2891   | Layout 1 | `28c028c17089`  |
| 2882   | Layout 1 | `28c028c17089`  |
| 2872   | Layout 1 | `28c028c17089`  |
| 2863   | Layout 1 | `28c028c17089`  |
| 2855   | Layout 1 | `28c028c17089`  |
| 2849   | Layout 1 | `28c028c17089`  |
| 2844   | Layout 1 | `28c028c17089`  |
| 2834   | Layout 1 | `28c028c17089`  |
| 2825   | Layout 1 | `28c028c17089`  |
| 2819   | Layout 1 | `28c028c17089`  |
| 2811   | Layout 1 | `28c028c17089`  |
| 2803   | Layout 1 | `28c028c17089`  |
| 2794   | Layout 1 | `28c028c17089`  |
| 2783   | Layout 1 | `28c028c17089`  |
| 2774   | Layout 1 | `28c028c17089`  |
| 2765   | Layout 1 | `28c028c17089`  |
| 2756   | Layout 1 | `28c028c17089`  |
| 2750   | Layout 1 | `28c028c17089`  |
| 2743   | Layout 1 | `28c028c17089`  |
| 2736   | Layout 1 | `28c028c17089`  |
| 2726   | Layout 1 | `28c028c17089`  |
| 2717   | Layout 1 | `28c028c17089`  |
| 2709   | Layout 1 | `28c028c17089`  |
| 2703   | Layout 1 | `28c028c17089`  |
| 2695   | Layout 1 | `28c028c17089`  |
| 2684   | Layout 1 | `28c028c17089`  |
| 2672   | Layout 1 | `28c028c17089`  |
| 2665   | Layout 1 | `28c028c17089`  |
| 2657   | Layout 1 | `28c028c17089`  |
| 2649   | Layout 1 | `28c028c17089`  |
| 2644   | Layout 1 | `28c028c17089`  |
| 2637   | Layout 1 | `28c028c17089`  |
| 2629   | Layout 1 | `28c028c17089`  |
| 2619   | Layout 1 | `28c028c17089`  |
| 2612   | Layout 1 | `28c028c17089`  |
| 2606   | Layout 1 | `28c028c17089`  |
| 2602   | Layout 1 | `28c028c17089`  |
| 2601   | Layout 1 | `28c028c17089`  |
| 2592   | Layout 1 | `28c028c17089`  |
| 2583   | Layout 1 | `28c028c17089`  |
| 2575   | Layout 1 | `28c028c17089`  |
| 2567   | Layout 1 | `28c028c17089`  |
| 2560   | Layout 1 | `28c028c17089`  |
| 2553   | Layout 1 | `28c028c17089`  |
| 2545   | Layout 1 | `28c028c17089`  |
| 2538   | Layout 1 | `28c028c17089`  |
| 2529   | Layout 1 | `28c028c17089`  |
| 2519   | Layout 1 | `28c028c17089`  |
| 2513   | Layout 1 | `28c028c17089`  |
| 2510   | Layout 1 | `28c028c17089`  |
| 2507   | Layout 1 | `28c028c17089`  |
| 2503   | Layout 1 | `28c028c17089`  |
| 2498   | Layout 1 | `28c028c17089`  |
| 2492   | Layout 1 | `28c028c17089`  |
| 2487   | Layout 1 | `28c028c17089`  |
| 2480   | Layout 1 | `28c028c17089`  |
| 2474   | Layout 1 | `28c028c17089`  |
| 2468   | Layout 1 | `28c028c17089`  |
| 2460   | Layout 1 | `28c028c17089`  |
| 2453   | Layout 1 | `28c028c17089`  |
| 2444   | Layout 1 | `28c028c17089`  |
| 2438   | Layout 1 | `28c028c17089`  |
| 2434   | Layout 1 | `28c028c17089`  |
| 2429   | Layout 1 | `28c028c17089`  |
| 2421   | Layout 1 | `28c028c17089`  |
| 2414   | Layout 1 | `28c028c17089`  |
| 2407   | Layout 1 | `28c028c17089`  |
| 2401   | Layout 1 | `28c028c17089`  |
| 2397   | Layout 1 | `28c028c17089`  |
| 2393   | Layout 1 | `28c028c17089`  |
| 2384   | Layout 1 | `28c028c17089`  |
| 2378   | Layout 1 | `28c028c17089`  |
| 2372   | Layout 1 | `28c028c17089`  |
| 2358   | Layout 1 | `28c028c17089`  |
| 2352   | Layout 1 | `28c028c17089`  |
| 2347   | Layout 1 | `28c028c17089`  |
| 2343   | Layout 1 | `28c028c17089`  |
| 2335   | Layout 1 | `28c028c17089`  |
| 2327   | Layout 1 | `28c028c17089`  |
| 2324   | Layout 1 | `28c028c17089`  |
| 2319   | Layout 1 | `28c028c17089`  |
| 2313   | Layout 1 | `28c028c17089`  |
| 2308   | Layout 1 | `28c028c17089`  |
| 2302   | Layout 1 | `28c028c17089`  |
| 2295   | Layout 1 | `28c028c17089`  |
| 2290   | Layout 1 | `28c028c17089`  |
| 2284   | Layout 1 | `28c028c17089`  |
| 2276   | Layout 1 | `28c028c17089`  |
| 2269   | Layout 1 | `28c028c17089`  |
| 2259   | Layout 1 | `28c028c17089`  |
| 2250   | Layout 1 | `28c028c17089`  |
| 2243   | Layout 1 | `28c028c17089`  |
| 2235   | Layout 1 | `28c028c17089`  |
| 2229   | Layout 1 | `28c028c17089`  |
| 2224   | Layout 1 | `28c028c17089`  |
| 2218   | Layout 1 | `28c028c17089`  |
| 2215   | Layout 1 | `28c028c17089`  |
| 2207   | Layout 1 | `28c028c17089`  |
| 2203   | Layout 1 | `28c028c17089`  |
| 2196   | Layout 1 | `28c028c17089`  |
| 2192   | Layout 1 | `28c028c17089`  |
| 2189   | Layout 1 | `28c028c17089`  |
| 2183   | Layout 1 | `28c028c17089`  |
| 2179   | Layout 1 | `28c028c17089`  |
| 2171   | Layout 1 | `28c028c17089`  |
| 2163   | Layout 1 | `28c028c17089`  |
| 2156   | Layout 1 | `28c028c17089`  |
| 2151   | Layout 1 | `28c028c17089`  |
| 2147   | Layout 1 | `28c028c17089`  |
| 2142   | Layout 1 | `28c028c17089`  |
| 2138   | Layout 1 | `28c028c17089`  |
| 2134   | Layout 1 | `28c028c17089`  |
| 2130   | Layout 1 | `28c028c17089`  |
| 2122   | Layout 1 | `28c028c17089`  |
| 2107   | Layout 1 | `28c028c17089`  |
| 2098   | Layout 1 | `28c028c17089`  |
| 2089   | Layout 1 | `28c028c17089`  |
| 2081   | Layout 1 | `28c028c17089`  |
| 2073   | Layout 1 | `28c028c17089`  |
| 2067   | Layout 1 | `28c028c17089`  |
| 2063   | Layout 1 | `28c028c17089`  |
| 2059   | Layout 1 | `28c028c17089`  |
| 2052   | Layout 1 | `28c028c17089`  |
| 2044   | Layout 1 | `28c028c17089`  |
| 2039   | Layout 1 | `28c028c17089`  |
| 2032   | Layout 1 | `28c028c17089`  |
| 2025   | Layout 1 | `28c028c17089`  |
| 2011   | Layout 1 | `28c028c17089`  |
| 2005   | Layout 1 | `28c028c17089`  |
| 2000   | Layout 1 | `28c028c17089`  |
| 1996   | Layout 1 | `28c028c17089`  |
| 1991   | Layout 1 | `28c028c17089`  |
| 1985   | Layout 1 | `28c028c17089`  |
| 1980   | Layout 1 | `28c028c17089`  |
| 1969   | Layout 1 | `28c028c17089`  |
| 1964   | Layout 1 | `28c028c17089`  |
| 1958   | Layout 1 | `28c028c17089`  |
| 1950   | Layout 1 | `28c028c17089`  |
| 1945   | Layout 1 | `28c028c17089`  |
| 1937   | Layout 1 | `28c028c17089`  |
| 1933   | Layout 1 | `28c028c17089`  |
| 1927   | Layout 1 | `28c028c17089`  |
| 1921   | Layout 1 | `28c028c17089`  |
| 1914   | Layout 1 | `28c028c17089`  |
| 1908   | Layout 1 | `28c028c17089`  |
| 1897   | Layout 1 | `28c028c17089`  |
| 1892   | Layout 1 | `28c028c17089`  |
| 1886   | Layout 1 | `28c028c17089`  |
| 1881   | Layout 1 | `28c028c17089`  |
| 1871   | Layout 1 | `28c028c17089`  |
| 1866   | Layout 1 | `28c028c17089`  |
| 1862   | Layout 1 | `28c028c17089`  |
| 1854   | Layout 1 | `28c028c17089`  |
| 1846   | Layout 1 | `28c028c17089`  |
| 1838   | Layout 1 | `28c028c17089`  |
| 1832   | Layout 1 | `28c028c17089`  |
| 1826   | Layout 1 | `28c028c17089`  |
| 1822   | Layout 1 | `28c028c17089`  |
| 1818   | Layout 1 | `28c028c17089`  |
| 1804   | Layout 1 | `28c028c17089`  |
| 1794   | Layout 1 | `28c028c17089`  |
| 1790   | Layout 1 | `28c028c17089`  |
| 1784   | Layout 1 | `28c028c17089`  |
| 1774   | Layout 1 | `28c028c17089`  |
| 1771   | Layout 1 | `28c028c17089`  |
| 1762   | Layout 1 | `28c028c17089`  |
| 1759   | Layout 1 | `28c028c17089`  |
| 1754   | Layout 1 | `28c028c17089`  |
| 1749   | Layout 1 | `28c028c17089`  |
| 1743   | Layout 1 | `28c028c17089`  |
| 1737   | Layout 1 | `28c028c17089`  |
| 1731   | Layout 1 | `28c028c17089`  |
| 1725   | Layout 1 | `28c028c17089`  |
| 1717   | Layout 1 | `28c028c17089`  |
| 1710   | Layout 1 | `28c028c17089`  |
| 1704   | Layout 1 | `28c028c17089`  |
| 1698   | Layout 1 | `28c028c17089`  |
| 1690   | Layout 1 | `28c028c17089`  |
| 1685   | Layout 1 | `28c028c17089`  |
| 1680   | Layout 1 | `28c028c17089`  |
| 1674   | Layout 1 | `28c028c17089`  |
| 1668   | Layout 1 | `28c028c17089`  |
| 1659   | Layout 1 | `28c028c17089`  |
| 1649   | Layout 1 | `28c028c17089`  |
| 1642   | Layout 1 | `28c028c17089`  |
| 1636   | Layout 1 | `28c028c17089`  |
| 1628   | Layout 1 | `28c028c17089`  |
| 1622   | Layout 1 | `28c028c17089`  |
| 1614   | Layout 1 | `28c028c17089`  |
| 1608   | Layout 1 | `28c028c17089`  |
| 1602   | Layout 1 | `28c028c17089`  |
| 1598   | Layout 1 | `28c028c17089`  |
| 1594   | Layout 1 | `28c028c17089`  |
| 1590   | Layout 1 | `28c028c17089`  |
| 1587   | Layout 1 | `28c028c17089`  |
| 1584   | Layout 1 | `28c028c17089`  |
| 1579   | Layout 1 | `28c028c17089`  |
| 1572   | Layout 1 | `28c028c17089`  |
| 1565   | Layout 1 | `28c028c17089`  |
| 1559   | Layout 1 | `28c028c17089`  |
| 1554   | Layout 1 | `28c028c17089`  |
| 1547   | Layout 1 | `28c028c17089`  |
| 1537   | Layout 1 | `28c028c17089`  |
| 1529   | Layout 1 | `28c028c17089`  |
| 1524   | Layout 1 | `28c028c17089`  |
| 1519   | Layout 1 | `28c028c17089`  |
| 1509   | Layout 1 | `28c028c17089`  |
| 1506   | Layout 1 | `28c028c17089`  |
| 1504   | Layout 1 | `28c028c17089`  |
| 1500   | Layout 1 | `28c028c17089`  |
| 1493   | Layout 1 | `28c028c17089`  |
| 1489   | Layout 1 | `28c028c17089`  |
| 1485   | Layout 1 | `28c028c17089`  |
| 1481   | Layout 1 | `28c028c17089`  |
| 1474   | Layout 1 | `28c028c17089`  |
| 1466   | Layout 1 | `28c028c17089`  |
| 1462   | Layout 1 | `28c028c17089`  |
| 1459   | Layout 1 | `28c028c17089`  |
| 1453   | Layout 1 | `28c028c17089`  |
| 1450   | Layout 1 | `28c028c17089`  |
| 1445   | Layout 1 | `28c028c17089`  |
| 1439   | Layout 1 | `28c028c17089`  |
| 1433   | Layout 1 | `28c028c17089`  |
| 1430   | Layout 1 | `28c028c17089`  |
| 1426   | Layout 1 | `28c028c17089`  |
| 1421   | Layout 1 | `28c028c17089`  |
| 1417   | Layout 1 | `28c028c17089`  |
| 1416   | Layout 1 | `28c028c17089`  |
| 1409   | Layout 1 | `28c028c17089`  |
| 1405   | Layout 1 | `28c028c17089`  |
| 1401   | Layout 1 | `28c028c17089`  |
| 1396   | Layout 1 | `28c028c17089`  |
| 1391   | Layout 1 | `28c028c17089`  |
| 1390   | Layout 1 | `28c028c17089`  |
| 1386   | Layout 1 | `28c028c17089`  |
| 1381   | Layout 1 | `28c028c17089`  |
| 1379   | Layout 1 | `28c028c17089`  |
| 1372   | Layout 1 | `28c028c17089`  |
| 1366   | Layout 1 | `28c028c17089`  |
| 1364   | Layout 1 | `28c028c17089`  |
| 1363   | Layout 1 | `28c028c17089`  |
| 1360   | Layout 1 | `28c028c17089`  |
| 1358   | Layout 1 | `28c028c17089`  |
| 1355   | Layout 1 | `28c028c17089`  |
| 1351   | Layout 1 | `28c028c17089`  |
| 1348   | Layout 1 | `28c028c17089`  |
| 1346   | Layout 1 | `28c028c17089`  |
| 1341   | Layout 1 | `28c028c17089`  |
| 1340   | Layout 1 | `28c028c17089`  |
| 1338   | Layout 1 | `28c028c17089`  |
| 1335   | Layout 1 | `28c028c17089`  |
| 1333   | Layout 1 | `28c028c17089`  |
| 1329   | Layout 1 | `28c028c17089`  |
| 1327   | Layout 1 | `28c028c17089`  |
| 1324   | Layout 1 | `28c028c17089`  |
| 1321   | Layout 1 | `28c028c17089`  |
| 1319   | Layout 1 | `28c028c17089`  |
| 1318   | Layout 1 | `28c028c17089`  |
| 1316   | Layout 1 | `28c028c17089`  |
| 1313   | Layout 1 | `28c028c17089`  |
| 1311   | Layout 1 | `28c028c17089`  |
| 1309   | Layout 1 | `28c028c17089`  |
| 1304   | Layout 1 | `28c028c17089`  |
| 1292   | Layout 1 | `28c028c17089`  |
| 1286   | Layout 1 | `28c028c17089`  |
| 1280   | Layout 1 | `28c028c17089`  |
| 1276   | Layout 1 | `28c028c17089`  |
| 1267   | Layout 1 | `28c028c17089`  |
| 1261   | Layout 1 | `28c028c17089`  |
| 1256   | Layout 1 | `28c028c17089`  |
| 1250   | No file  | `28c028c17089`  |
| 1246   | No file  | `28c028c17089`  |
| 1239   | No file  | `28c028c17089`  |
| 1230   | No file  | `28c028c17089`  |
| 1226   | No file  | `28c028c17089`  |
| 1220   | No file  | `28c028c17089`  |
| 1217   | No file  | `28c028c17089`  |
| 1211   | No file  | `28c028c17089`  |
| 1210   | No file  | `28c028c17089`  |
| 1208   | No file  | `28c028c17089`  |
| 1203   | No file  | `28c028c17089`  |
| 1197   | No file  | `28c028c17089`  |
| 1194   | No file  | `28c028c17089`  |
| 1192   | No file  | `28c028c17089`  |
| 1187   | No file  | `28c028c17089`  |
| 1183   | No file  | `28c028c17089`  |
| 1177   | No file  | `28c028c17089`  |
| 1173   | No file  | `28c028c17089`  |
| 1167   | No file  | `28c028c17089`  |
| 1164   | No file  | `28c028c17089`  |
| 1156   | No file  | `28c028c17089`  |
| 1149   | No file  | `28c028c17089`  |
| 1144   | No file  | `28c028c17089`  |
| 1137   | No file  | `28c028c17089`  |
| 1132   | No file  | `28c028c17089`  |
| 1127   | No file  | `28c028c17089`  |
| 1122   | No file  | `28c028c17089`  |
| 1118   | No file  | `28c028c17089`  |
| 1114   | No file  | `28c028c17089`  |
| 1109   | No file  | `28c028c17089`  |
| 1102   | No file  | `28c028c17089`  |
| 1096   | No file  | `28c028c17089`  |
| 1088   | No file  | `28c028c17089`  |
| 1081   | No file  | `28c028c17089`  |
| 1076   | No file  | `28c028c17089`  |
| 1069   | No file  | `28c028c17089`  |
| 1064   | No file  | `28c028c17089`  |
| 1058   | No file  | `28c028c17089`  |
| 1051   | No file  | `28c028c17089`  |
| 1044   | No file  | `28c028c17089`  |
| 1036   | No file  | `28c028c17089`  |
| 1026   | No file  | `28c028c17089`  |
| 1016   | No file  | `28c028c17089`  |
| 1009   | No file  | `28c028c17089`  |
| 1005   | No file  | `28c028c17089`  |
| 1000   | No file  | `28c028c17089`  |
| 998    | No file  | `28c028c17089`  |
| 990    | No file  | `28c028c17089`  |
| 979    | No file  | `28c028c17089`  |
| 972    | No file  | `28c028c17089`  |
| 963    | No file  | `28c028c17089`  |
| 955    | No file  | `28c028c17089`  |
| 946    | No file  | `28c028c17089`  |
| 938    | No file  | `28c028c17089`  |
| 927    | No file  | `28c028c17089`  |
| 911    | No file  | `28c028c17089`  |
| 904    | No file  | `28c028c17089`  |
| 899    | No file  | `28c028c17089`  |
| 894    | No file  | `28c028c17089`  |
| 885    | No file  | `28c028c17089`  |
| 879    | No file  | `28c028c17089`  |
| 872    | No file  | `28c028c17089`  |
| 864    | No file  | `28c028c17089`  |
| 855    | No file  | `28c028c17089`  |
| 853    | No file  | `28c028c17089`  |
| 845    | No file  | `28c028c17089`  |
| 837    | No file  | `28c028c17089`  |
| 829    | No file  | `28c028c17089`  |
| 822    | No file  | `28c028c17089`  |
| 814    | No file  | `28c028c17089`  |
| 805    | No file  | `28c028c17089`  |
| 794    | No file  | `28c028c17089`  |
| 787    | No file  | `28c028c17089`  |
| 780    | No file  | `28c028c17089`  |
| 771    | No file  | `28c028c17089`  |
| 760    | No file  | `28c028c17089`  |
| 748    | No file  | `28c028c17089`  |
| 741    | No file  | `28c028c17089`  |
| 736    | No file  | `28c028c17089`  |
| 731    | No file  | `28c028c17089`  |
| 723    | No file  | `28c028c17089`  |
| 711    | No file  | `28c028c17089`  |
| 707    | No file  | `28c028c17089`  |
| 697    | No file  | `28c028c17089`  |
| 689    | No file  | `28c028c17089`  |
| 683    | No file  | `28c028c17089`  |
| 678    | No file  | `28c028c17089`  |
| 670    | No file  | `28c028c17089`  |
| 661    | No file  | `28c028c17089`  |
| 656    | No file  | `28c028c17089`  |
| 652    | No file  | `28c028c17089`  |
| 643    | No file  | `28c028c17089`  |
| 637    | No file  | `28c028c17089`  |
| 630    | No file  | `28c028c17089`  |
| 627    | No file  | `28c028c17089`  |
| 621    | No file  | `28c028c17089`  |
| 617    | No file  | `28c028c17089`  |
| 615    | No file  | `28c028c17089`  |
| 606    | No file  | `28c028c17089`  |
| 599    | No file  | `28c028c17089`  |
| 592    | No file  | `28c028c17089`  |
| 586    | No file  | `28c028c17089`  |
| 577    | No file  | `28c028c17089`  |
| 569    | No file  | `28c028c17089`  |
| 561    | No file  | `28c028c17089`  |
| 554    | No file  | `28c028c17089`  |
| 542    | No file  | `28c028c17089`  |
| 532    | No file  | `28c028c17089`  |
| 531    | No file  | `28c028c17089`  |
| 526    | No file  | `28c028c17089`  |
| 521    | No file  | `28c028c17089`  |
| 517    | No file  | `28c028c17089`  |
| 510    | No file  | `28c028c17089`  |
| 508    | No file  | `28c028c17089`  |
| 504    | No file  | `28c028c17089`  |
| 497    | No file  | `28c028c17089`  |
| 491    | No file  | `28c028c17089`  |
| 485    | No file  | `28c028c17089`  |
| 478    | No file  | `28c028c17089`  |
| 472    | No file  | `28c028c17089`  |
| 466    | No file  | `28c028c17089`  |
| 457    | No file  | `28c028c17089`  |
| 452    | No file  | `28c028c17089`  |
| 449    | No file  | `28c028c17089`  |
| 435    | No file  | `28c028c17089`  |

<!-- versions:end -->

## Companion Files

| File                       | Required | Role                                                                                 |
| -------------------------- | -------- | ------------------------------------------------------------------------------------ |
| `couponoffset.dbss`        | Optional | `coupon_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`      | Optional | Coupon names (LOC type 47) and the category names (LOC type 51)                      |

The handler names the category in the loaded language from LOC type 51,
the key layout of [`cashproductcategory.dbss`](cashproductcategory_dbss.md).

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes             |
| ------- | ---------- | ----- | ----------------- |
| `+0x00` | u32        | count | Number of coupons |
| `+0x04` | Row[count] | rows  | See Row           |

### Row (variable: 69 bytes + texts)

| Offset                        | Type  | Field                             | Notes                                                                                          |
| ----------------------------- | ----- | --------------------------------- | ---------------------------------------------------------------------------------------------- |
| `+0x00`                       | u16   | coupon_key                        | Row key; LOC type 47 `str_id1` of the name                                                     |
| `+0x02`                       | u8    | coupon_type                       | `getCouponType()`. `2` on every coupon of clients 1256 to 3561, see Open Questions |
| `+0x03`                       | u64   | max_discount_pearl                | Cap of a rate discount in Pearls, `0` for none; `1000` and `2000` on four coupons of client 3482 |
| `+0x0B`                       | u64   | min_product_pearl                 | Lowest product price a Pearl discount applies to, `0` for none                                  |
| `+0x13`                       | str16 | name_kr                           | Korean name                                                                                    |
| `name_kr+0x00`                | u32   | expiration_days                   | Days the coupon stays valid after it is given, `1` to `365` on client 3482                     |
| `name_kr+0x04`                | u32   | discount_rate                     | Discount on the 1,000,000 = 100% scale (`300000` is 30%), `0` on Pearl discount coupons        |
| `name_kr+0x08`                | u64   | discount_pearl                    | Pearls off the price, `0` on rate coupons                                                      |
| `name_kr+0x10`                | str16 | icon_path                         | Icon under `ui_texture/icon/` (`New_Icon/09_Cash/00017718.dds` on all 117 coupons of client 3482) |
| `icon_path+0x00`              | str16 | category_expression_kr            | Korean category text: the category path as `main(middle(small))`, else the all-categories name of `cashproductcategory.dbss` |
| `category_expression_kr+0x00` | u16   | category_main                     | `cashproductcategory.dbss` main key, `65535` for every category                                |
| `category_expression_kr+0x02` | u16   | category_middle                   | Middle key under it, `65535` for none                                                          |
| `category_expression_kr+0x04` | u16   | category_small                    | Small key under that, `65535` for none                                                         |
| `category_expression_kr+0x06` | u32   | unknown_category_expression_kr_06 | `0` on every coupon of clients 1256 to 3561 |

On client 3482 the file holds 117 coupons; 52 apply to every category, 33
to a main category, 28 to a middle and 4 to a small one. Every category
path the coupons name is a category of `cashproductcategory.dbss` on
clients 1784 and 3482.

### `couponoffset.dbss`

Bare offset table into `coupon.dbss` (no PABR magic, no trailer), read by
`parse_bare_offset_rows()` in `_common/pabr_offset.py`.

| Offset  | Type              | Field | Notes                         |
| ------- | ----------------- | ----- | ----------------------------- |
| `+0x00` | u32               | count | Equals the `coupon.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                  |
| ------- | ---- | ----------- | ------------------------------------------------------ |
| `+0x00` | u16  | coupon_key  | Key of the row it points at                            |
| `+0x02` | u32  | data_offset | Absolute offset of the row in `coupon.dbss`, at `coupon_key` |
| `+0x06` | u32  | data_size   | The whole row                                          |

The index rows are in another order than the file; on clients 1784 and
3482 every index row points at the row with its key.

## Field Names

The `Coupon_Table` sheet of the version 1784 server datasheets has the
columns `CouponKey`, `Name`, `ExpirationDate`, `DisCountRate`,
`MaxDiscountPearl`, `MinProductPearl`, `DiscountPearl`, `Categorys`,
`CouponCategory_Main`, `CouponCategory_Middle`, `CouponCategory_Small` and
`IconPath`, 65 rows. An empty cell compares as `0`, an empty category as
`65535`.

| Field              | Column                  | Same value (client 1784) | Same value (client 3482) |
| ------------------ | ----------------------- | ------------------------ | ------------------------ |
| coupon_key         | `CouponKey`             | 65 of 65                 | 65 of 65                 |
| name_kr            | `Name`                  | 65 of 65                 | 65 of 65                 |
| expiration_days    | `ExpirationDate`        | 65 of 65                 | 65 of 65                 |
| discount_rate      | `DisCountRate`          | 65 of 65                 | 65 of 65                 |
| max_discount_pearl | `MaxDiscountPearl`      | 65 of 65                 | 65 of 65                 |
| min_product_pearl  | `MinProductPearl`       | 65 of 65                 | 65 of 65                 |
| discount_pearl     | `DiscountPearl`         | 65 of 65                 | 65 of 65                 |
| icon_path          | `IconPath`              | 65 of 65                 | 65 of 65                 |
| category_main      | `CouponCategory_Main`   | 65 of 65                 | 65 of 65                 |
| category_middle    | `CouponCategory_Middle` | 65 of 65                 | 65 of 65                 |
| category_small     | `CouponCategory_Small`  | 65 of 65                 | 65 of 65                 |

`Categorys` is empty on all 65 rows, and the client does not read it. No
column fills `coupon_type` or `unknown_category_expression_kr_06`: the sheet
loader sets them to `2` and `0` itself (checked in the game code of client
1784).

## Notes

- LOC type 47 holds the coupon names under `coupon_key`: all 117 coupons of
  client 3482 have an English name (`Mount 30% DC` for `1507`).
- The category text of a coupon for every category is LOC type 51 key
  `(99, 65535, 255)`, `All (Except for Pearl, Loyalty)`; see LOC Names in
  [`cashproductcategory.dbss`](cashproductcategory_dbss.md).

## Open Questions

### What the Other Coupon Types Are

`coupon_type` is `2` on every coupon of clients 1256 to 3561, rate and Pearl
coupons alike. The Lua getter `getCouponType()` returns it, but no UI script
calls it. The Lua tells the two kinds apart with `isDisCountPearl()`, which
the `discount_pearl` field answers on its own.

### What the Trailing u32 Holds

`unknown_category_expression_kr_06` is `0` on every coupon of clients 1256 to
3561, and nothing in the game code of client 1784 sets another value.
