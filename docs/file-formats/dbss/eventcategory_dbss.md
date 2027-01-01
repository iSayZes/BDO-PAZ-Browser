# `eventcategory.dbss` Format

## Purpose

The discount events of the pearl shop's event cart
(`panel_ingamecashshop_eventcart.luac`): per event index the cash shop
category, the discount period as text, up to ten discount steps (spend at
least `discount_ceiling` pearls, get `discount_price` off), the largest
discount and the event type. The Lua reads a row with
`ToClient_GetEventCategoryStaticStatusWrapperByKeyRaw(key)` and its
`getEventSize()`, `getEventlDiscountCelling(i)`,
`getEventlDiscountPrice(i)`, `getDiscountType()`, `isSellinPeriod()` and
`isDiscountPeriod()`. On client 3474 the file holds 4 events from
2018-04-13 to 2021-08-11. Companion `eventcategoryoffset.dbss` lists where
every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records                 | Row bytes |
| ------ | -------------- | -------------------------- | ----- | ----------------------- | --------- |
| 1      | 1286 and later | `eventcategory.dbss`       | 1,040 | 4 Row, 40 Discount Step | 16        |
| 1      | 1286 and later | `eventcategoryoffset.dbss` | 44    | 4 Offset Row            | 10        |

| Layout | File                       | Known            | Unknown    |
| ------ | -------------------------- | ---------------- | ---------- |
| 1      | `eventcategory.dbss`       | 1,040 B (100.0%) | 0 B (0.0%) |
| 1      | `eventcategoryoffset.dbss` | 44 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `b22cce14e113`  |
| 3561   | Layout 1 | `b22cce14e113`  |
| 3537   | Layout 1 | `b22cce14e113`  |
| 3483   | Layout 1 | `b22cce14e113`  |
| 3482   | Layout 1 | `b22cce14e113`  |
| 3474   | Layout 1 | `b22cce14e113`  |
| 3473   | Layout 1 | `b22cce14e113`  |
| 3464   | Layout 1 | `b22cce14e113`  |
| 3458   | Layout 1 | `b22cce14e113`  |
| 3454   | Layout 1 | `b22cce14e113`  |
| 3444   | Layout 1 | `b22cce14e113`  |
| 3435   | Layout 1 | `b22cce14e113`  |
| 3426   | Layout 1 | `b22cce14e113`  |
| 3418   | Layout 1 | `b22cce14e113`  |
| 3412   | Layout 1 | `b22cce14e113`  |
| 3402   | Layout 1 | `b22cce14e113`  |
| 3396   | Layout 1 | `b22cce14e113`  |
| 3387   | Layout 1 | `b22cce14e113`  |
| 3381   | Layout 1 | `b22cce14e113`  |
| 3373   | Layout 1 | `b22cce14e113`  |
| 3364   | Layout 1 | `b22cce14e113`  |
| 3356   | Layout 1 | `b22cce14e113`  |
| 3349   | Layout 1 | `b22cce14e113`  |
| 3342   | Layout 1 | `b22cce14e113`  |
| 3335   | Layout 1 | `b22cce14e113`  |
| 3326   | Layout 1 | `b22cce14e113`  |
| 3321   | Layout 1 | `b22cce14e113`  |
| 3314   | Layout 1 | `b22cce14e113`  |
| 3303   | Layout 1 | `b22cce14e113`  |
| 3302   | Layout 1 | `b22cce14e113`  |
| 3293   | Layout 1 | `b22cce14e113`  |
| 3283   | Layout 1 | `b22cce14e113`  |
| 3275   | Layout 1 | `b22cce14e113`  |
| 3267   | Layout 1 | `b22cce14e113`  |
| 3258   | Layout 1 | `b22cce14e113`  |
| 3251   | Layout 1 | `b22cce14e113`  |
| 3242   | Layout 1 | `b22cce14e113`  |
| 3235   | Layout 1 | `b22cce14e113`  |
| 3229   | Layout 1 | `b22cce14e113`  |
| 3212   | Layout 1 | `b22cce14e113`  |
| 3203   | Layout 1 | `b22cce14e113`  |
| 3193   | Layout 1 | `b22cce14e113`  |
| 3186   | Layout 1 | `b22cce14e113`  |
| 3177   | Layout 1 | `b22cce14e113`  |
| 3169   | Layout 1 | `b22cce14e113`  |
| 3158   | Layout 1 | `b22cce14e113`  |
| 3151   | Layout 1 | `b22cce14e113`  |
| 3144   | Layout 1 | `b22cce14e113`  |
| 3133   | Layout 1 | `b22cce14e113`  |
| 3125   | Layout 1 | `b22cce14e113`  |
| 3118   | Layout 1 | `b22cce14e113`  |
| 3111   | Layout 1 | `b22cce14e113`  |
| 3103   | Layout 1 | `b22cce14e113`  |
| 3095   | Layout 1 | `b22cce14e113`  |
| 3086   | Layout 1 | `b22cce14e113`  |
| 3072   | Layout 1 | `b22cce14e113`  |
| 3062   | Layout 1 | `b22cce14e113`  |
| 3052   | Layout 1 | `b22cce14e113`  |
| 3045   | Layout 1 | `b22cce14e113`  |
| 3037   | Layout 1 | `b22cce14e113`  |
| 3030   | Layout 1 | `b22cce14e113`  |
| 3021   | Layout 1 | `b22cce14e113`  |
| 3012   | Layout 1 | `b22cce14e113`  |
| 3002   | Layout 1 | `b22cce14e113`  |
| 2995   | Layout 1 | `b22cce14e113`  |
| 2987   | Layout 1 | `b22cce14e113`  |
| 2978   | Layout 1 | `b22cce14e113`  |
| 2970   | Layout 1 | `b22cce14e113`  |
| 2959   | Layout 1 | `b22cce14e113`  |
| 2951   | Layout 1 | `b22cce14e113`  |
| 2942   | Layout 1 | `b22cce14e113`  |
| 2935   | Layout 1 | `b22cce14e113`  |
| 2932   | Layout 1 | `b22cce14e113`  |
| 2923   | Layout 1 | `b22cce14e113`  |
| 2919   | Layout 1 | `b22cce14e113`  |
| 2907   | Layout 1 | `b22cce14e113`  |
| 2900   | Layout 1 | `b22cce14e113`  |
| 2891   | Layout 1 | `b22cce14e113`  |
| 2882   | Layout 1 | `b22cce14e113`  |
| 2872   | Layout 1 | `b22cce14e113`  |
| 2863   | Layout 1 | `b22cce14e113`  |
| 2855   | Layout 1 | `b22cce14e113`  |
| 2849   | Layout 1 | `b22cce14e113`  |
| 2844   | Layout 1 | `b22cce14e113`  |
| 2834   | Layout 1 | `b22cce14e113`  |
| 2825   | Layout 1 | `b22cce14e113`  |
| 2819   | Layout 1 | `b22cce14e113`  |
| 2811   | Layout 1 | `b22cce14e113`  |
| 2803   | Layout 1 | `b22cce14e113`  |
| 2794   | Layout 1 | `b22cce14e113`  |
| 2783   | Layout 1 | `b22cce14e113`  |
| 2774   | Layout 1 | `b22cce14e113`  |
| 2765   | Layout 1 | `b22cce14e113`  |
| 2756   | Layout 1 | `b22cce14e113`  |
| 2750   | Layout 1 | `b22cce14e113`  |
| 2743   | Layout 1 | `b22cce14e113`  |
| 2736   | Layout 1 | `b22cce14e113`  |
| 2726   | Layout 1 | `b22cce14e113`  |
| 2717   | Layout 1 | `b22cce14e113`  |
| 2709   | Layout 1 | `b22cce14e113`  |
| 2703   | Layout 1 | `b22cce14e113`  |
| 2695   | Layout 1 | `b22cce14e113`  |
| 2684   | Layout 1 | `b22cce14e113`  |
| 2672   | Layout 1 | `b22cce14e113`  |
| 2665   | Layout 1 | `b22cce14e113`  |
| 2657   | Layout 1 | `b22cce14e113`  |
| 2649   | Layout 1 | `b22cce14e113`  |
| 2644   | Layout 1 | `b22cce14e113`  |
| 2637   | Layout 1 | `b22cce14e113`  |
| 2629   | Layout 1 | `b22cce14e113`  |
| 2619   | Layout 1 | `b22cce14e113`  |
| 2612   | Layout 1 | `b22cce14e113`  |
| 2606   | Layout 1 | `b22cce14e113`  |
| 2602   | Layout 1 | `b22cce14e113`  |
| 2601   | Layout 1 | `b22cce14e113`  |
| 2592   | Layout 1 | `b22cce14e113`  |
| 2583   | Layout 1 | `b22cce14e113`  |
| 2575   | Layout 1 | `b22cce14e113`  |
| 2567   | Layout 1 | `b22cce14e113`  |
| 2560   | Layout 1 | `b22cce14e113`  |
| 2553   | Layout 1 | `b22cce14e113`  |
| 2545   | Layout 1 | `b22cce14e113`  |
| 2538   | Layout 1 | `b22cce14e113`  |
| 2529   | Layout 1 | `b22cce14e113`  |
| 2519   | Layout 1 | `b22cce14e113`  |
| 2513   | Layout 1 | `b22cce14e113`  |
| 2510   | Layout 1 | `b22cce14e113`  |
| 2507   | Layout 1 | `b22cce14e113`  |
| 2503   | Layout 1 | `b22cce14e113`  |
| 2498   | Layout 1 | `b22cce14e113`  |
| 2492   | Layout 1 | `b22cce14e113`  |
| 2487   | Layout 1 | `b22cce14e113`  |
| 2480   | Layout 1 | `b22cce14e113`  |
| 2474   | Layout 1 | `b22cce14e113`  |
| 2468   | Layout 1 | `b22cce14e113`  |
| 2460   | Layout 1 | `b22cce14e113`  |
| 2453   | Layout 1 | `b22cce14e113`  |
| 2444   | Layout 1 | `b22cce14e113`  |
| 2438   | Layout 1 | `b22cce14e113`  |
| 2434   | Layout 1 | `b22cce14e113`  |
| 2429   | Layout 1 | `b22cce14e113`  |
| 2421   | Layout 1 | `b22cce14e113`  |
| 2414   | Layout 1 | `b22cce14e113`  |
| 2407   | Layout 1 | `b22cce14e113`  |
| 2401   | Layout 1 | `b22cce14e113`  |
| 2397   | Layout 1 | `b22cce14e113`  |
| 2393   | Layout 1 | `b22cce14e113`  |
| 2384   | Layout 1 | `b22cce14e113`  |
| 2378   | Layout 1 | `b22cce14e113`  |
| 2372   | Layout 1 | `b22cce14e113`  |
| 2358   | Layout 1 | `b22cce14e113`  |
| 2352   | Layout 1 | `b22cce14e113`  |
| 2347   | Layout 1 | `b22cce14e113`  |
| 2343   | Layout 1 | `b22cce14e113`  |
| 2335   | Layout 1 | `b22cce14e113`  |
| 2327   | Layout 1 | `b22cce14e113`  |
| 2324   | Layout 1 | `b22cce14e113`  |
| 2319   | Layout 1 | `b22cce14e113`  |
| 2313   | Layout 1 | `b22cce14e113`  |
| 2308   | Layout 1 | `b22cce14e113`  |
| 2302   | Layout 1 | `b22cce14e113`  |
| 2295   | Layout 1 | `b22cce14e113`  |
| 2290   | Layout 1 | `b22cce14e113`  |
| 2284   | Layout 1 | `b22cce14e113`  |
| 2276   | Layout 1 | `b22cce14e113`  |
| 2269   | Layout 1 | `b22cce14e113`  |
| 2259   | Layout 1 | `b22cce14e113`  |
| 2250   | Layout 1 | `b22cce14e113`  |
| 2243   | Layout 1 | `b22cce14e113`  |
| 2235   | Layout 1 | `b22cce14e113`  |
| 2229   | Layout 1 | `b22cce14e113`  |
| 2224   | Layout 1 | `b22cce14e113`  |
| 2218   | Layout 1 | `b22cce14e113`  |
| 2215   | Layout 1 | `b22cce14e113`  |
| 2207   | Layout 1 | `b22cce14e113`  |
| 2203   | Layout 1 | `b22cce14e113`  |
| 2196   | Layout 1 | `b22cce14e113`  |
| 2192   | Layout 1 | `b22cce14e113`  |
| 2189   | Layout 1 | `b22cce14e113`  |
| 2183   | Layout 1 | `b22cce14e113`  |
| 2179   | Layout 1 | `b22cce14e113`  |
| 2171   | Layout 1 | `b22cce14e113`  |
| 2163   | Layout 1 | `b22cce14e113`  |
| 2156   | Layout 1 | `b22cce14e113`  |
| 2151   | Layout 1 | `b22cce14e113`  |
| 2147   | Layout 1 | `b22cce14e113`  |
| 2142   | Layout 1 | `b22cce14e113`  |
| 2138   | Layout 1 | `b22cce14e113`  |
| 2134   | Layout 1 | `b22cce14e113`  |
| 2130   | Layout 1 | `b22cce14e113`  |
| 2122   | Layout 1 | `b22cce14e113`  |
| 2107   | Layout 1 | `b22cce14e113`  |
| 2098   | Layout 1 | `b22cce14e113`  |
| 2089   | Layout 1 | `b22cce14e113`  |
| 2081   | Layout 1 | `b22cce14e113`  |
| 2073   | Layout 1 | `b22cce14e113`  |
| 2067   | Layout 1 | `b22cce14e113`  |
| 2063   | Layout 1 | `b22cce14e113`  |
| 2059   | Layout 1 | `b22cce14e113`  |
| 2052   | Layout 1 | `b22cce14e113`  |
| 2044   | Layout 1 | `b22cce14e113`  |
| 2039   | Layout 1 | `b22cce14e113`  |
| 2032   | Layout 1 | `b22cce14e113`  |
| 2025   | Layout 1 | `b22cce14e113`  |
| 2011   | Layout 1 | `b22cce14e113`  |
| 2005   | Layout 1 | `b22cce14e113`  |
| 2000   | Layout 1 | `b22cce14e113`  |
| 1996   | Layout 1 | `b22cce14e113`  |
| 1991   | Layout 1 | `b22cce14e113`  |
| 1985   | Layout 1 | `b22cce14e113`  |
| 1980   | Layout 1 | `b22cce14e113`  |
| 1969   | Layout 1 | `b22cce14e113`  |
| 1964   | Layout 1 | `b22cce14e113`  |
| 1958   | Layout 1 | `b22cce14e113`  |
| 1950   | Layout 1 | `b22cce14e113`  |
| 1945   | Layout 1 | `b22cce14e113`  |
| 1937   | Layout 1 | `b22cce14e113`  |
| 1933   | Layout 1 | `b22cce14e113`  |
| 1927   | Layout 1 | `b22cce14e113`  |
| 1921   | Layout 1 | `b22cce14e113`  |
| 1914   | Layout 1 | `b22cce14e113`  |
| 1908   | Layout 1 | `b22cce14e113`  |
| 1897   | Layout 1 | `b22cce14e113`  |
| 1892   | Layout 1 | `b22cce14e113`  |
| 1886   | Layout 1 | `b22cce14e113`  |
| 1881   | Layout 1 | `b22cce14e113`  |
| 1871   | Layout 1 | `b22cce14e113`  |
| 1866   | Layout 1 | `b22cce14e113`  |
| 1862   | Layout 1 | `b22cce14e113`  |
| 1854   | Layout 1 | `b22cce14e113`  |
| 1846   | Layout 1 | `b22cce14e113`  |
| 1838   | Layout 1 | `b22cce14e113`  |
| 1832   | Layout 1 | `b22cce14e113`  |
| 1826   | Layout 1 | `b22cce14e113`  |
| 1822   | Layout 1 | `b22cce14e113`  |
| 1818   | Layout 1 | `b22cce14e113`  |
| 1804   | Layout 1 | `b22cce14e113`  |
| 1794   | Layout 1 | `b22cce14e113`  |
| 1790   | Layout 1 | `b22cce14e113`  |
| 1784   | Layout 1 | `b22cce14e113`  |
| 1774   | Layout 1 | `b22cce14e113`  |
| 1771   | Layout 1 | `b22cce14e113`  |
| 1762   | Layout 1 | `b22cce14e113`  |
| 1759   | Layout 1 | `b22cce14e113`  |
| 1754   | Layout 1 | `b22cce14e113`  |
| 1749   | Layout 1 | `b22cce14e113`  |
| 1743   | Layout 1 | `b22cce14e113`  |
| 1737   | Layout 1 | `b22cce14e113`  |
| 1731   | Layout 1 | `b22cce14e113`  |
| 1725   | Layout 1 | `b22cce14e113`  |
| 1717   | Layout 1 | `b22cce14e113`  |
| 1710   | Layout 1 | `b22cce14e113`  |
| 1704   | Layout 1 | `b22cce14e113`  |
| 1698   | Layout 1 | `b22cce14e113`  |
| 1690   | Layout 1 | `b22cce14e113`  |
| 1685   | Layout 1 | `b22cce14e113`  |
| 1680   | Layout 1 | `b22cce14e113`  |
| 1674   | Layout 1 | `b22cce14e113`  |
| 1668   | Layout 1 | `b22cce14e113`  |
| 1659   | Layout 1 | `b22cce14e113`  |
| 1649   | Layout 1 | `b22cce14e113`  |
| 1642   | Layout 1 | `b22cce14e113`  |
| 1636   | Layout 1 | `b22cce14e113`  |
| 1628   | Layout 1 | `b22cce14e113`  |
| 1622   | Layout 1 | `b22cce14e113`  |
| 1614   | Layout 1 | `b22cce14e113`  |
| 1608   | Layout 1 | `b22cce14e113`  |
| 1602   | Layout 1 | `b22cce14e113`  |
| 1598   | Layout 1 | `b22cce14e113`  |
| 1594   | Layout 1 | `b22cce14e113`  |
| 1590   | Layout 1 | `b22cce14e113`  |
| 1587   | Layout 1 | `b22cce14e113`  |
| 1584   | Layout 1 | `b22cce14e113`  |
| 1579   | Layout 1 | `b22cce14e113`  |
| 1572   | Layout 1 | `b22cce14e113`  |
| 1565   | Layout 1 | `b22cce14e113`  |
| 1559   | Layout 1 | `b22cce14e113`  |
| 1554   | Layout 1 | `b22cce14e113`  |
| 1547   | Layout 1 | `b22cce14e113`  |
| 1537   | Layout 1 | `b22cce14e113`  |
| 1529   | Layout 1 | `b22cce14e113`  |
| 1524   | Layout 1 | `b22cce14e113`  |
| 1519   | Layout 1 | `b22cce14e113`  |
| 1509   | Layout 1 | `b22cce14e113`  |
| 1506   | Layout 1 | `b22cce14e113`  |
| 1504   | Layout 1 | `b22cce14e113`  |
| 1500   | Layout 1 | `b22cce14e113`  |
| 1493   | Layout 1 | `b22cce14e113`  |
| 1489   | Layout 1 | `b22cce14e113`  |
| 1485   | Layout 1 | `b22cce14e113`  |
| 1481   | Layout 1 | `b22cce14e113`  |
| 1474   | Layout 1 | `b22cce14e113`  |
| 1466   | Layout 1 | `b22cce14e113`  |
| 1462   | Layout 1 | `b22cce14e113`  |
| 1459   | Layout 1 | `b22cce14e113`  |
| 1453   | Layout 1 | `b22cce14e113`  |
| 1450   | Layout 1 | `b22cce14e113`  |
| 1445   | Layout 1 | `b22cce14e113`  |
| 1439   | Layout 1 | `b22cce14e113`  |
| 1433   | Layout 1 | `b22cce14e113`  |
| 1430   | Layout 1 | `b22cce14e113`  |
| 1426   | Layout 1 | `b22cce14e113`  |
| 1421   | Layout 1 | `b22cce14e113`  |
| 1417   | Layout 1 | `b22cce14e113`  |
| 1416   | Layout 1 | `b22cce14e113`  |
| 1409   | Layout 1 | `b22cce14e113`  |
| 1405   | Layout 1 | `b22cce14e113`  |
| 1401   | Layout 1 | `b22cce14e113`  |
| 1396   | Layout 1 | `b22cce14e113`  |
| 1391   | Layout 1 | `b22cce14e113`  |
| 1390   | Layout 1 | `b22cce14e113`  |
| 1386   | Layout 1 | `b22cce14e113`  |
| 1381   | Layout 1 | `b22cce14e113`  |
| 1379   | Layout 1 | `b22cce14e113`  |
| 1372   | Layout 1 | `b22cce14e113`  |
| 1366   | Layout 1 | `b22cce14e113`  |
| 1364   | Layout 1 | `b22cce14e113`  |
| 1363   | Layout 1 | `b22cce14e113`  |
| 1360   | Layout 1 | `b22cce14e113`  |
| 1358   | Layout 1 | `b22cce14e113`  |
| 1355   | Layout 1 | `b22cce14e113`  |
| 1351   | Layout 1 | `b22cce14e113`  |
| 1348   | Layout 1 | `b22cce14e113`  |
| 1346   | Layout 1 | `b22cce14e113`  |
| 1341   | Layout 1 | `b22cce14e113`  |
| 1340   | Layout 1 | `b22cce14e113`  |
| 1338   | Layout 1 | `b22cce14e113`  |
| 1335   | Layout 1 | `b22cce14e113`  |
| 1333   | Layout 1 | `b22cce14e113`  |
| 1329   | Layout 1 | `b22cce14e113`  |
| 1327   | Layout 1 | `b22cce14e113`  |
| 1324   | Layout 1 | `b22cce14e113`  |
| 1321   | Layout 1 | `b22cce14e113`  |
| 1319   | Layout 1 | `b22cce14e113`  |
| 1318   | Layout 1 | `b22cce14e113`  |
| 1316   | Layout 1 | `b22cce14e113`  |
| 1313   | Layout 1 | `b22cce14e113`  |
| 1311   | Layout 1 | `b22cce14e113`  |
| 1309   | Layout 1 | `b22cce14e113`  |
| 1304   | Layout 1 | `b22cce14e113`  |
| 1292   | Layout 1 | `b22cce14e113`  |
| 1286   | Layout 1 | `b22cce14e113`  |
| 1280   | No file  | `b22cce14e113`  |
| 1276   | No file  | `b22cce14e113`  |
| 1267   | No file  | `b22cce14e113`  |
| 1261   | No file  | `b22cce14e113`  |
| 1256   | No file  | `b22cce14e113`  |
| 1250   | No file  | `b22cce14e113`  |
| 1246   | No file  | `b22cce14e113`  |
| 1239   | No file  | `b22cce14e113`  |
| 1230   | No file  | `b22cce14e113`  |
| 1226   | No file  | `b22cce14e113`  |
| 1220   | No file  | `b22cce14e113`  |
| 1217   | No file  | `b22cce14e113`  |
| 1211   | No file  | `b22cce14e113`  |
| 1210   | No file  | `b22cce14e113`  |
| 1208   | No file  | `b22cce14e113`  |
| 1203   | No file  | `b22cce14e113`  |
| 1197   | No file  | `b22cce14e113`  |
| 1194   | No file  | `b22cce14e113`  |
| 1192   | No file  | `b22cce14e113`  |
| 1187   | No file  | `b22cce14e113`  |
| 1183   | No file  | `b22cce14e113`  |
| 1177   | No file  | `b22cce14e113`  |
| 1173   | No file  | `b22cce14e113`  |
| 1167   | No file  | `b22cce14e113`  |
| 1164   | No file  | `b22cce14e113`  |
| 1156   | No file  | `b22cce14e113`  |
| 1149   | No file  | `b22cce14e113`  |
| 1144   | No file  | `b22cce14e113`  |
| 1137   | No file  | `b22cce14e113`  |
| 1132   | No file  | `b22cce14e113`  |
| 1127   | No file  | `b22cce14e113`  |
| 1122   | No file  | `b22cce14e113`  |
| 1118   | No file  | `b22cce14e113`  |
| 1114   | No file  | `b22cce14e113`  |
| 1109   | No file  | `b22cce14e113`  |
| 1102   | No file  | `b22cce14e113`  |
| 1096   | No file  | `b22cce14e113`  |
| 1088   | No file  | `b22cce14e113`  |
| 1081   | No file  | `b22cce14e113`  |
| 1076   | No file  | `b22cce14e113`  |
| 1069   | No file  | `b22cce14e113`  |
| 1064   | No file  | `b22cce14e113`  |
| 1058   | No file  | `b22cce14e113`  |
| 1051   | No file  | `b22cce14e113`  |
| 1044   | No file  | `b22cce14e113`  |
| 1036   | No file  | `b22cce14e113`  |
| 1026   | No file  | `b22cce14e113`  |
| 1016   | No file  | `b22cce14e113`  |
| 1009   | No file  | `b22cce14e113`  |
| 1005   | No file  | `b22cce14e113`  |
| 1000   | No file  | `b22cce14e113`  |
| 998    | No file  | `b22cce14e113`  |
| 990    | No file  | `b22cce14e113`  |
| 979    | No file  | `b22cce14e113`  |
| 972    | No file  | `b22cce14e113`  |
| 963    | No file  | `b22cce14e113`  |
| 955    | No file  | `b22cce14e113`  |
| 946    | No file  | `b22cce14e113`  |
| 938    | No file  | `b22cce14e113`  |
| 927    | No file  | `b22cce14e113`  |
| 911    | No file  | `b22cce14e113`  |
| 904    | No file  | `b22cce14e113`  |
| 899    | No file  | `b22cce14e113`  |
| 894    | No file  | `b22cce14e113`  |
| 885    | No file  | `b22cce14e113`  |
| 879    | No file  | `b22cce14e113`  |
| 872    | No file  | `b22cce14e113`  |
| 864    | No file  | `b22cce14e113`  |
| 855    | No file  | `b22cce14e113`  |
| 853    | No file  | `b22cce14e113`  |
| 845    | No file  | `b22cce14e113`  |
| 837    | No file  | `b22cce14e113`  |
| 829    | No file  | `b22cce14e113`  |
| 822    | No file  | `b22cce14e113`  |
| 814    | No file  | `b22cce14e113`  |
| 805    | No file  | `b22cce14e113`  |
| 794    | No file  | `b22cce14e113`  |
| 787    | No file  | `b22cce14e113`  |
| 780    | No file  | `b22cce14e113`  |
| 771    | No file  | `b22cce14e113`  |
| 760    | No file  | `b22cce14e113`  |
| 748    | No file  | `b22cce14e113`  |
| 741    | No file  | `b22cce14e113`  |
| 736    | No file  | `b22cce14e113`  |
| 731    | No file  | `b22cce14e113`  |
| 723    | No file  | `b22cce14e113`  |
| 711    | No file  | `b22cce14e113`  |
| 707    | No file  | `b22cce14e113`  |
| 697    | No file  | `b22cce14e113`  |
| 689    | No file  | `b22cce14e113`  |
| 683    | No file  | `b22cce14e113`  |
| 678    | No file  | `b22cce14e113`  |
| 670    | No file  | `b22cce14e113`  |
| 661    | No file  | `b22cce14e113`  |
| 656    | No file  | `b22cce14e113`  |
| 652    | No file  | `b22cce14e113`  |
| 643    | No file  | `b22cce14e113`  |
| 637    | No file  | `b22cce14e113`  |
| 630    | No file  | `b22cce14e113`  |
| 627    | No file  | `b22cce14e113`  |
| 621    | No file  | `b22cce14e113`  |
| 617    | No file  | `b22cce14e113`  |
| 615    | No file  | `b22cce14e113`  |
| 606    | No file  | `b22cce14e113`  |
| 599    | No file  | `b22cce14e113`  |
| 592    | No file  | `b22cce14e113`  |
| 586    | No file  | `b22cce14e113`  |
| 577    | No file  | `b22cce14e113`  |
| 569    | No file  | `b22cce14e113`  |
| 561    | No file  | `b22cce14e113`  |
| 554    | No file  | `b22cce14e113`  |
| 542    | No file  | `b22cce14e113`  |
| 532    | No file  | `b22cce14e113`  |
| 531    | No file  | `b22cce14e113`  |
| 526    | No file  | `b22cce14e113`  |
| 521    | No file  | `b22cce14e113`  |
| 517    | No file  | `b22cce14e113`  |
| 510    | No file  | `b22cce14e113`  |
| 508    | No file  | `b22cce14e113`  |
| 504    | No file  | `b22cce14e113`  |
| 497    | No file  | `b22cce14e113`  |
| 491    | No file  | `b22cce14e113`  |
| 485    | No file  | `b22cce14e113`  |
| 478    | No file  | `b22cce14e113`  |
| 472    | No file  | `b22cce14e113`  |
| 466    | No file  | `b22cce14e113`  |
| 457    | No file  | `b22cce14e113`  |
| 452    | No file  | `b22cce14e113`  |
| 449    | No file  | `b22cce14e113`  |
| 435    | No file  | `b22cce14e113`  |

<!-- versions:end -->

## Companion Files

| File                       | Required | Role                                                                 |
| -------------------------- | -------- | -------------------------------------------------------------------- |
| `eventcategoryoffset.dbss` | Optional | `index -> (data_offset, data_size)` of every row; the parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 195 bytes + period text)

| Offset                          | Type              | Field                       | Notes                                                       |
| ------------------------------- | ----------------- | --------------------------- | ----------------------------------------------------------- |
| `+0x00`                         | u16               | index                       | Row key; the offset file points here                        |
| `+0x02`                         | i16               | cash_coupon_category_main   | `4` on every row of clients 1784 and 3474                   |
| `+0x04`                         | i16               | cash_coupon_category_middle | `-1` (empty) on every row                                   |
| `+0x06`                         | i16               | cash_coupon_category_small  | `-1` (empty) on every row                                   |
| `+0x08`                         | str16             | discount_start_period       | `YYYY-MM-DD HH:MM`, such as `2021-07-21 09:00`              |
| `discount_start_period+0x00`    | str16             | discount_end_period         | Same form                                                   |
| `discount_end_period+0x00`      | u8                | sell_in_period                                  | `isSellinPeriod()`. `1` on every row of clients 1286 to 3561 |
| `discount_end_period+0x01`      | Discount Step[10] | discount_steps              | See Discount Step; unused steps are `0`                     |
| `discount_end_period+0xA1`      | u8                | discount_type                                   | `getDiscountType()`. `1` on every row of clients 1286 to 3561 |
| `discount_end_period+0xA2`      | i64               | max_discount_pearl          | `10000` on every row                                        |
| `discount_end_period+0xAA`      | u8                | event_type                  | `0`, or `1` on index `2`                                    |

Every row of clients 1784 and 3474 has 16 characters in each period, so
`sell_in_period` and `discount_type` sit at row offsets `+0x58` and `+0xF9` there.

### Discount Step (16 bytes)

| Offset  | Type | Field            | Notes                                                           |
| ------- | ---- | ---------------- | --------------------------------------------------------------- |
| `+0x00` | i64  | discount_ceiling | Pearls to spend for this step, rising from step to step         |
| `+0x08` | i64  | discount_price   | The discount at this step; pearls off, or a rate for `getDiscountType()` rate events (`/ 10000` in the Lua) |

### `eventcategoryoffset.dbss`

Bare offset table into `eventcategory.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                 |
| ------- | ----------------- | ----- | ------------------------------------- |
| `+0x00` | u32               | count | Equals the `eventcategory.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                        |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                           |
| ------- | ---- | ----------- | ----------------------------------------------- |
| `+0x00` | u16  | index       | Key of the row it points at                     |
| `+0x02` | u32  | data_offset | Row start, at `index`                           |
| `+0x06` | u32  | data_size   | The whole row: `259` on clients 1784 and 3474   |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. On clients
1784 and 3474 every index row points at the row with its key.

## Field Names

The names follow the `EventCategory_Table` sheet of the version 1784 server
datasheets: `Index`, `CashCouponCategory_Main`, `_Middle`, `_Small`,
`DiscountStartPeriod`, `DiscountEndPeriod`, `EventType`, `DiscountType`,
`MaxDiscountPearl`, `SellInPeriod` and `DiscountCelling0` to `9` with
`DiscountPrice0` to `9` (`Celling` sic, also in the Lua getter
`getEventlDiscountCelling`). Its 4 rows match the file on all 4 keys and
every value: categories `4`, empty, empty; both periods; `EventType` `1`
only on index `2`; `MaxDiscountPearl` `10000`; the three or five filled
steps. Client 1784 and client 3474 have the same file, byte for byte.

`SellInPeriod` and `DiscountType` are both `1` on all 4 rows, so the values
do not tell the two bytes apart. The game code of client 1784 does: it writes
a row as the two periods, `SellInPeriod`, the ten steps, `DiscountType`,
`MaxDiscountPearl` and `EventType`.
