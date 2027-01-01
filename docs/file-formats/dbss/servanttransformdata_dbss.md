# `servanttransformdata.dbss` Format

## Purpose

The ship appearance changes a wharf offers: one row per change, from one
ship character to another. On client 3474 the file has 2 rows: form `1`
turns Epheria Sailboat (`31001`) into Epheria Galleon (`31020`), form `2`
turns Epheria Frigate (`31003`) into Panokseon (`31025`). The look change
window of `panel_dialog_servantlookchange_all_1.luac` and `_2.luac` reads
the table through `getServantTransformManager()` when it is opened at a
wharf (its confirm box uses `LUA_WHARFLIST_CHANGECONFIRM_TITLE`), and sends
the chosen form with `stable_servantTransform(slot, formIndex)`. Companion
`servanttransformdataoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes | Records      | Row bytes |
| ------ | -------------- | --------------------------------- | ----- | ------------ | --------- |
| 2      | 3561 and later | `servanttransformdata.dbss`       | 28    | 2 Row        | 12        |
| 2      | 3561 and later | `servanttransformdataoffset.dbss` | 24    | 2 Offset Row | 10        |
| 1      | 1346 to 3537   | `servanttransformdata.dbss`       | 20    | 2 Row        | 8         |
| 1      | 1346 to 3537   | `servanttransformdataoffset.dbss` | 24    | 2 Offset Row | 10        |

| Layout | File                              | Known         | Unknown    |
| ------ | --------------------------------- | ------------- | ---------- |
| 2      | `servanttransformdata.dbss`       | 28 B (100.0%) | 0 B (0.0%) |
| 2      | `servanttransformdataoffset.dbss` | 24 B (100.0%) | 0 B (0.0%) |
| 1      | `servanttransformdata.dbss`       | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `servanttransformdataoffset.dbss` | 24 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `204c9c98c876`  |
| 3561   | Layout 2             | `204c9c98c876`  |
| 3537   | Layout 1             | `204c9c98c876`  |
| 3483   | Layout 1             | `204c9c98c876`  |
| 3482   | Layout 1             | `204c9c98c876`  |
| 3474   | Layout 1             | `204c9c98c876`  |
| 3473   | Layout 1             | `204c9c98c876`  |
| 3464   | Layout 1             | `204c9c98c876`  |
| 3458   | Layout 1             | `204c9c98c876`  |
| 3454   | Layout 1             | `204c9c98c876`  |
| 3444   | Layout 1             | `204c9c98c876`  |
| 3435   | Layout 1             | `204c9c98c876`  |
| 3426   | Layout 1             | `204c9c98c876`  |
| 3418   | Layout 1             | `204c9c98c876`  |
| 3412   | Layout 1             | `204c9c98c876`  |
| 3402   | Layout 1             | `204c9c98c876`  |
| 3396   | Layout 1             | `204c9c98c876`  |
| 3387   | Layout 1             | `204c9c98c876`  |
| 3381   | Layout 1             | `204c9c98c876`  |
| 3373   | Layout 1             | `204c9c98c876`  |
| 3364   | Layout 1             | `204c9c98c876`  |
| 3356   | Layout 1             | `204c9c98c876`  |
| 3349   | Layout 1             | `204c9c98c876`  |
| 3342   | Layout 1             | `204c9c98c876`  |
| 3335   | Layout 1             | `204c9c98c876`  |
| 3326   | Layout 1             | `204c9c98c876`  |
| 3321   | Layout 1             | `204c9c98c876`  |
| 3314   | Layout 1             | `204c9c98c876`  |
| 3303   | Layout 1             | `204c9c98c876`  |
| 3302   | Layout 1             | `204c9c98c876`  |
| 3293   | Layout 1             | `204c9c98c876`  |
| 3283   | Layout 1             | `204c9c98c876`  |
| 3275   | Layout 1             | `204c9c98c876`  |
| 3267   | Layout 1             | `204c9c98c876`  |
| 3258   | Layout 1             | `204c9c98c876`  |
| 3251   | Layout 1             | `204c9c98c876`  |
| 3242   | Layout 1             | `204c9c98c876`  |
| 3235   | Layout 1             | `204c9c98c876`  |
| 3229   | Layout 1             | `204c9c98c876`  |
| 3212   | Layout 1             | `204c9c98c876`  |
| 3203   | Layout 1             | `204c9c98c876`  |
| 3193   | Layout 1             | `204c9c98c876`  |
| 3186   | Layout 1             | `204c9c98c876`  |
| 3177   | Layout 1             | `204c9c98c876`  |
| 3169   | Layout 1             | `204c9c98c876`  |
| 3158   | Layout 1             | `204c9c98c876`  |
| 3151   | Layout 1             | `204c9c98c876`  |
| 3144   | Layout 1             | `204c9c98c876`  |
| 3133   | Layout 1             | `204c9c98c876`  |
| 3125   | Layout 1             | `204c9c98c876`  |
| 3118   | Layout 1             | `204c9c98c876`  |
| 3111   | Layout 1             | `204c9c98c876`  |
| 3103   | Layout 1             | `204c9c98c876`  |
| 3095   | Layout 1             | `204c9c98c876`  |
| 3086   | Layout 1             | `204c9c98c876`  |
| 3072   | Layout 1             | `204c9c98c876`  |
| 3062   | Layout 1             | `204c9c98c876`  |
| 3052   | Layout 1             | `204c9c98c876`  |
| 3045   | Layout 1             | `204c9c98c876`  |
| 3037   | Layout 1             | `204c9c98c876`  |
| 3030   | Layout 1             | `204c9c98c876`  |
| 3021   | Layout 1             | `204c9c98c876`  |
| 3012   | Layout 1             | `204c9c98c876`  |
| 3002   | Layout 1             | `204c9c98c876`  |
| 2995   | Layout 1             | `204c9c98c876`  |
| 2987   | Layout 1             | `204c9c98c876`  |
| 2978   | Layout 1             | `204c9c98c876`  |
| 2970   | Layout 1             | `204c9c98c876`  |
| 2959   | Layout 1             | `204c9c98c876`  |
| 2951   | Layout 1             | `204c9c98c876`  |
| 2942   | Layout 1             | `204c9c98c876`  |
| 2935   | Layout 1             | `204c9c98c876`  |
| 2932   | Layout 1             | `204c9c98c876`  |
| 2923   | Layout 1             | `204c9c98c876`  |
| 2919   | Layout 1             | `204c9c98c876`  |
| 2907   | Layout 1             | `204c9c98c876`  |
| 2900   | Layout 1             | `204c9c98c876`  |
| 2891   | Layout 1             | `204c9c98c876`  |
| 2882   | Layout 1             | `204c9c98c876`  |
| 2872   | Layout 1             | `204c9c98c876`  |
| 2863   | Layout 1             | `204c9c98c876`  |
| 2855   | Layout 1             | `204c9c98c876`  |
| 2849   | Layout 1             | `204c9c98c876`  |
| 2844   | Layout 1             | `204c9c98c876`  |
| 2834   | Layout 1             | `204c9c98c876`  |
| 2825   | Layout 1             | `204c9c98c876`  |
| 2819   | Layout 1             | `204c9c98c876`  |
| 2811   | Layout 1             | `204c9c98c876`  |
| 2803   | Layout 1             | `204c9c98c876`  |
| 2794   | Layout 1             | `204c9c98c876`  |
| 2783   | Layout 1             | `204c9c98c876`  |
| 2774   | Layout 1             | `204c9c98c876`  |
| 2765   | Layout 1             | `204c9c98c876`  |
| 2756   | Layout 1             | `204c9c98c876`  |
| 2750   | Layout 1             | `204c9c98c876`  |
| 2743   | Layout 1             | `204c9c98c876`  |
| 2736   | Layout 1             | `204c9c98c876`  |
| 2726   | Layout 1             | `204c9c98c876`  |
| 2717   | Layout 1             | `204c9c98c876`  |
| 2709   | Layout 1             | `204c9c98c876`  |
| 2703   | Layout 1             | `204c9c98c876`  |
| 2695   | Layout 1             | `204c9c98c876`  |
| 2684   | Layout 1             | `204c9c98c876`  |
| 2672   | Layout 1             | `204c9c98c876`  |
| 2665   | Layout 1             | `204c9c98c876`  |
| 2657   | Layout 1             | `204c9c98c876`  |
| 2649   | Layout 1             | `204c9c98c876`  |
| 2644   | Layout 1             | `204c9c98c876`  |
| 2637   | Layout 1             | `204c9c98c876`  |
| 2629   | Layout 1             | `204c9c98c876`  |
| 2619   | Layout 1             | `204c9c98c876`  |
| 2612   | Layout 1             | `204c9c98c876`  |
| 2606   | Layout 1             | `204c9c98c876`  |
| 2602   | Layout 1             | `204c9c98c876`  |
| 2601   | Layout 1             | `204c9c98c876`  |
| 2592   | Layout 1             | `204c9c98c876`  |
| 2583   | Layout 1             | `204c9c98c876`  |
| 2575   | Layout 1             | `204c9c98c876`  |
| 2567   | Layout 1             | `204c9c98c876`  |
| 2560   | Layout 1             | `204c9c98c876`  |
| 2553   | Layout 1             | `204c9c98c876`  |
| 2545   | Layout 1             | `204c9c98c876`  |
| 2538   | Layout 1             | `204c9c98c876`  |
| 2529   | Layout 1             | `204c9c98c876`  |
| 2519   | Layout 1             | `204c9c98c876`  |
| 2513   | Layout 1             | `204c9c98c876`  |
| 2510   | Layout 1             | `204c9c98c876`  |
| 2507   | Layout 1             | `204c9c98c876`  |
| 2503   | Layout 1             | `204c9c98c876`  |
| 2498   | Layout 1             | `204c9c98c876`  |
| 2492   | Layout 1             | `204c9c98c876`  |
| 2487   | Layout 1             | `204c9c98c876`  |
| 2480   | Layout 1             | `204c9c98c876`  |
| 2474   | Layout 1             | `204c9c98c876`  |
| 2468   | Layout 1             | `204c9c98c876`  |
| 2460   | Layout 1             | `204c9c98c876`  |
| 2453   | Layout 1             | `204c9c98c876`  |
| 2444   | Layout 1             | `204c9c98c876`  |
| 2438   | Layout 1             | `204c9c98c876`  |
| 2434   | Layout 1             | `204c9c98c876`  |
| 2429   | Layout 1             | `204c9c98c876`  |
| 2421   | Layout 1             | `204c9c98c876`  |
| 2414   | Layout 1             | `204c9c98c876`  |
| 2407   | Layout 1             | `204c9c98c876`  |
| 2401   | Layout 1             | `204c9c98c876`  |
| 2397   | Layout 1             | `204c9c98c876`  |
| 2393   | Layout 1             | `204c9c98c876`  |
| 2384   | Layout 1             | `204c9c98c876`  |
| 2378   | Layout 1             | `204c9c98c876`  |
| 2372   | Layout 1             | `204c9c98c876`  |
| 2358   | Layout 1             | `204c9c98c876`  |
| 2352   | Layout 1             | `204c9c98c876`  |
| 2347   | Layout 1             | `204c9c98c876`  |
| 2343   | Layout 1             | `204c9c98c876`  |
| 2335   | Layout 1             | `204c9c98c876`  |
| 2327   | Layout 1             | `204c9c98c876`  |
| 2324   | Layout 1             | `204c9c98c876`  |
| 2319   | Layout 1             | `204c9c98c876`  |
| 2313   | Layout 1             | `204c9c98c876`  |
| 2308   | Layout 1             | `204c9c98c876`  |
| 2302   | Layout 1             | `204c9c98c876`  |
| 2295   | Layout 1             | `204c9c98c876`  |
| 2290   | Layout 1             | `204c9c98c876`  |
| 2284   | Layout 1             | `204c9c98c876`  |
| 2276   | Layout 1             | `204c9c98c876`  |
| 2269   | Layout 1             | `204c9c98c876`  |
| 2259   | Layout 1             | `204c9c98c876`  |
| 2250   | Layout 1             | `204c9c98c876`  |
| 2243   | Layout 1             | `204c9c98c876`  |
| 2235   | Layout 1             | `204c9c98c876`  |
| 2229   | Layout 1             | `204c9c98c876`  |
| 2224   | Layout 1             | `204c9c98c876`  |
| 2218   | Layout 1             | `204c9c98c876`  |
| 2215   | Layout 1             | `204c9c98c876`  |
| 2207   | Layout 1             | `204c9c98c876`  |
| 2203   | Layout 1             | `204c9c98c876`  |
| 2196   | Layout 1             | `204c9c98c876`  |
| 2192   | Layout 1             | `204c9c98c876`  |
| 2189   | Layout 1             | `204c9c98c876`  |
| 2183   | Layout 1             | `204c9c98c876`  |
| 2179   | Layout 1             | `204c9c98c876`  |
| 2171   | Layout 1             | `204c9c98c876`  |
| 2163   | Layout 1             | `204c9c98c876`  |
| 2156   | Layout 1             | `204c9c98c876`  |
| 2151   | Layout 1             | `204c9c98c876`  |
| 2147   | Layout 1             | `204c9c98c876`  |
| 2142   | Layout 1             | `204c9c98c876`  |
| 2138   | Layout 1             | `204c9c98c876`  |
| 2134   | Layout 1             | `204c9c98c876`  |
| 2130   | Layout 1             | `204c9c98c876`  |
| 2122   | Layout 1             | `204c9c98c876`  |
| 2107   | Layout 1             | `204c9c98c876`  |
| 2098   | Layout 1             | `204c9c98c876`  |
| 2089   | Layout 1             | `204c9c98c876`  |
| 2081   | Layout 1             | `204c9c98c876`  |
| 2073   | Layout 1             | `204c9c98c876`  |
| 2067   | Layout 1             | `204c9c98c876`  |
| 2063   | Layout 1             | `204c9c98c876`  |
| 2059   | Layout 1             | `204c9c98c876`  |
| 2052   | Layout 1             | `204c9c98c876`  |
| 2044   | Layout 1             | `204c9c98c876`  |
| 2039   | Layout 1             | `204c9c98c876`  |
| 2032   | Layout 1             | `204c9c98c876`  |
| 2025   | Layout 1             | `204c9c98c876`  |
| 2011   | Layout 1             | `204c9c98c876`  |
| 2005   | Layout 1             | `204c9c98c876`  |
| 2000   | Layout 1             | `204c9c98c876`  |
| 1996   | Layout 1             | `204c9c98c876`  |
| 1991   | Layout 1             | `204c9c98c876`  |
| 1985   | Layout 1             | `204c9c98c876`  |
| 1980   | Layout 1             | `204c9c98c876`  |
| 1969   | Layout 1             | `204c9c98c876`  |
| 1964   | Layout 1             | `204c9c98c876`  |
| 1958   | Layout 1             | `204c9c98c876`  |
| 1950   | Layout 1             | `204c9c98c876`  |
| 1945   | Layout 1             | `204c9c98c876`  |
| 1937   | Layout 1             | `204c9c98c876`  |
| 1933   | Layout 1             | `204c9c98c876`  |
| 1927   | Layout 1             | `204c9c98c876`  |
| 1921   | Layout 1             | `204c9c98c876`  |
| 1914   | Layout 1             | `204c9c98c876`  |
| 1908   | Layout 1             | `204c9c98c876`  |
| 1897   | Layout 1             | `204c9c98c876`  |
| 1892   | Layout 1             | `204c9c98c876`  |
| 1886   | Layout 1             | `204c9c98c876`  |
| 1881   | Layout 1             | `204c9c98c876`  |
| 1871   | Layout 1             | `204c9c98c876`  |
| 1866   | Layout 1             | `204c9c98c876`  |
| 1862   | Layout 1             | `204c9c98c876`  |
| 1854   | Layout 1             | `204c9c98c876`  |
| 1846   | Layout 1             | `204c9c98c876`  |
| 1838   | Layout 1             | `204c9c98c876`  |
| 1832   | Layout 1             | `204c9c98c876`  |
| 1826   | Layout 1             | `204c9c98c876`  |
| 1822   | Layout 1             | `204c9c98c876`  |
| 1818   | Layout 1             | `204c9c98c876`  |
| 1804   | Layout 1             | `204c9c98c876`  |
| 1794   | Layout 1             | `204c9c98c876`  |
| 1790   | Layout 1             | `204c9c98c876`  |
| 1784   | Layout 1             | `204c9c98c876`  |
| 1774   | Layout 1             | `204c9c98c876`  |
| 1771   | Layout 1             | `204c9c98c876`  |
| 1762   | Layout 1             | `204c9c98c876`  |
| 1759   | Layout 1             | `204c9c98c876`  |
| 1754   | Layout 1             | `204c9c98c876`  |
| 1749   | Layout 1             | `204c9c98c876`  |
| 1743   | Layout 1             | `204c9c98c876`  |
| 1737   | Layout 1             | `204c9c98c876`  |
| 1731   | Layout 1             | `204c9c98c876`  |
| 1725   | Layout 1             | `204c9c98c876`  |
| 1717   | Layout 1             | `204c9c98c876`  |
| 1710   | Layout 1             | `204c9c98c876`  |
| 1704   | Layout 1             | `204c9c98c876`  |
| 1698   | Layout 1             | `204c9c98c876`  |
| 1690   | Layout 1             | `204c9c98c876`  |
| 1685   | Layout 1             | `204c9c98c876`  |
| 1680   | Layout 1             | `204c9c98c876`  |
| 1674   | Layout 1             | `204c9c98c876`  |
| 1668   | Layout 1             | `204c9c98c876`  |
| 1659   | Layout 1             | `204c9c98c876`  |
| 1649   | Layout 1             | `204c9c98c876`  |
| 1642   | Layout 1             | `204c9c98c876`  |
| 1636   | Layout 1             | `204c9c98c876`  |
| 1628   | Layout 1             | `204c9c98c876`  |
| 1622   | Layout 1             | `204c9c98c876`  |
| 1614   | Layout 1             | `204c9c98c876`  |
| 1608   | Layout 1             | `204c9c98c876`  |
| 1602   | Layout 1             | `204c9c98c876`  |
| 1598   | Layout 1             | `204c9c98c876`  |
| 1594   | Layout 1             | `204c9c98c876`  |
| 1590   | Layout 1             | `204c9c98c876`  |
| 1587   | Layout 1             | `204c9c98c876`  |
| 1584   | Layout 1             | `204c9c98c876`  |
| 1579   | Layout 1             | `204c9c98c876`  |
| 1572   | Layout 1             | `204c9c98c876`  |
| 1565   | Layout 1             | `204c9c98c876`  |
| 1559   | Layout 1             | `204c9c98c876`  |
| 1554   | Layout 1             | `204c9c98c876`  |
| 1547   | Layout 1             | `204c9c98c876`  |
| 1537   | Layout 1             | `204c9c98c876`  |
| 1529   | Layout 1             | `204c9c98c876`  |
| 1524   | Layout 1             | `204c9c98c876`  |
| 1519   | Layout 1             | `204c9c98c876`  |
| 1509   | Layout 1             | `204c9c98c876`  |
| 1506   | Layout 1             | `204c9c98c876`  |
| 1504   | Layout 1             | `204c9c98c876`  |
| 1500   | Layout 1             | `204c9c98c876`  |
| 1493   | Layout 1             | `204c9c98c876`  |
| 1489   | Layout 1             | `204c9c98c876`  |
| 1485   | Layout 1             | `204c9c98c876`  |
| 1481   | Layout 1             | `204c9c98c876`  |
| 1474   | Layout 1             | `204c9c98c876`  |
| 1466   | Layout 1             | `204c9c98c876`  |
| 1462   | Layout 1             | `204c9c98c876`  |
| 1459   | Layout 1             | `204c9c98c876`  |
| 1453   | Layout 1             | `204c9c98c876`  |
| 1450   | Layout 1             | `204c9c98c876`  |
| 1445   | Layout 1             | `204c9c98c876`  |
| 1439   | Layout 1             | `204c9c98c876`  |
| 1433   | Layout 1             | `204c9c98c876`  |
| 1430   | Layout 1             | `204c9c98c876`  |
| 1426   | Layout 1             | `204c9c98c876`  |
| 1421   | Layout 1             | `204c9c98c876`  |
| 1417   | Layout 1             | `204c9c98c876`  |
| 1416   | Layout 1             | `204c9c98c876`  |
| 1409   | Layout 1             | `204c9c98c876`  |
| 1405   | Layout 1             | `204c9c98c876`  |
| 1401   | Layout 1             | `204c9c98c876`  |
| 1396   | Layout 1             | `204c9c98c876`  |
| 1391   | Layout 1             | `204c9c98c876`  |
| 1390   | Layout 1             | `204c9c98c876`  |
| 1386   | Layout 1             | `204c9c98c876`  |
| 1381   | Layout 1             | `204c9c98c876`  |
| 1379   | Layout 1             | `204c9c98c876`  |
| 1372   | Layout 1             | `204c9c98c876`  |
| 1366   | Layout 1             | `204c9c98c876`  |
| 1364   | Layout 1             | `204c9c98c876`  |
| 1363   | Layout 1             | `204c9c98c876`  |
| 1360   | Layout 1             | `204c9c98c876`  |
| 1358   | Layout 1             | `204c9c98c876`  |
| 1355   | Layout 1             | `204c9c98c876`  |
| 1351   | Layout 1             | `204c9c98c876`  |
| 1348   | Layout 1             | `204c9c98c876`  |
| 1346   | Layout 1             | `204c9c98c876`  |
| 1341   | No documented layout | `204c9c98c876`  |
| 1340   | No documented layout | `204c9c98c876`  |
| 1338   | No documented layout | `204c9c98c876`  |
| 1335   | No documented layout | `204c9c98c876`  |
| 1333   | No documented layout | `204c9c98c876`  |
| 1329   | No documented layout | `204c9c98c876`  |
| 1327   | No documented layout | `204c9c98c876`  |
| 1324   | No documented layout | `204c9c98c876`  |
| 1321   | No documented layout | `204c9c98c876`  |
| 1319   | No documented layout | `204c9c98c876`  |
| 1318   | No documented layout | `204c9c98c876`  |
| 1316   | No documented layout | `204c9c98c876`  |
| 1313   | No documented layout | `204c9c98c876`  |
| 1311   | No documented layout | `204c9c98c876`  |
| 1309   | No documented layout | `204c9c98c876`  |
| 1304   | No documented layout | `204c9c98c876`  |
| 1292   | No documented layout | `204c9c98c876`  |
| 1286   | No documented layout | `204c9c98c876`  |
| 1280   | No documented layout | `204c9c98c876`  |
| 1276   | No documented layout | `204c9c98c876`  |
| 1267   | No file              | `204c9c98c876`  |
| 1261   | No file              | `204c9c98c876`  |
| 1256   | No documented layout | `204c9c98c876`  |
| 1250   | No file              | `204c9c98c876`  |
| 1246   | No file              | `204c9c98c876`  |
| 1239   | No file              | `204c9c98c876`  |
| 1230   | No file              | `204c9c98c876`  |
| 1226   | No file              | `204c9c98c876`  |
| 1220   | No file              | `204c9c98c876`  |
| 1217   | No file              | `204c9c98c876`  |
| 1211   | No file              | `204c9c98c876`  |
| 1210   | No file              | `204c9c98c876`  |
| 1208   | No file              | `204c9c98c876`  |
| 1203   | No file              | `204c9c98c876`  |
| 1197   | No file              | `204c9c98c876`  |
| 1194   | No file              | `204c9c98c876`  |
| 1192   | No file              | `204c9c98c876`  |
| 1187   | No file              | `204c9c98c876`  |
| 1183   | No file              | `204c9c98c876`  |
| 1177   | No file              | `204c9c98c876`  |
| 1173   | No file              | `204c9c98c876`  |
| 1167   | No file              | `204c9c98c876`  |
| 1164   | No file              | `204c9c98c876`  |
| 1156   | No file              | `204c9c98c876`  |
| 1149   | No file              | `204c9c98c876`  |
| 1144   | No file              | `204c9c98c876`  |
| 1137   | No file              | `204c9c98c876`  |
| 1132   | No file              | `204c9c98c876`  |
| 1127   | No file              | `204c9c98c876`  |
| 1122   | No file              | `204c9c98c876`  |
| 1118   | No file              | `204c9c98c876`  |
| 1114   | No file              | `204c9c98c876`  |
| 1109   | No file              | `204c9c98c876`  |
| 1102   | No file              | `204c9c98c876`  |
| 1096   | No file              | `204c9c98c876`  |
| 1088   | No file              | `204c9c98c876`  |
| 1081   | No file              | `204c9c98c876`  |
| 1076   | No file              | `204c9c98c876`  |
| 1069   | No file              | `204c9c98c876`  |
| 1064   | No file              | `204c9c98c876`  |
| 1058   | No file              | `204c9c98c876`  |
| 1051   | No file              | `204c9c98c876`  |
| 1044   | No file              | `204c9c98c876`  |
| 1036   | No file              | `204c9c98c876`  |
| 1026   | No file              | `204c9c98c876`  |
| 1016   | No file              | `204c9c98c876`  |
| 1009   | No file              | `204c9c98c876`  |
| 1005   | No file              | `204c9c98c876`  |
| 1000   | No file              | `204c9c98c876`  |
| 998    | No file              | `204c9c98c876`  |
| 990    | No file              | `204c9c98c876`  |
| 979    | No file              | `204c9c98c876`  |
| 972    | No file              | `204c9c98c876`  |
| 963    | No file              | `204c9c98c876`  |
| 955    | No file              | `204c9c98c876`  |
| 946    | No file              | `204c9c98c876`  |
| 938    | No file              | `204c9c98c876`  |
| 927    | No file              | `204c9c98c876`  |
| 911    | No file              | `204c9c98c876`  |
| 904    | No file              | `204c9c98c876`  |
| 899    | No file              | `204c9c98c876`  |
| 894    | No file              | `204c9c98c876`  |
| 885    | No file              | `204c9c98c876`  |
| 879    | No file              | `204c9c98c876`  |
| 872    | No file              | `204c9c98c876`  |
| 864    | No file              | `204c9c98c876`  |
| 855    | No file              | `204c9c98c876`  |
| 853    | No file              | `204c9c98c876`  |
| 845    | No file              | `204c9c98c876`  |
| 837    | No file              | `204c9c98c876`  |
| 829    | No file              | `204c9c98c876`  |
| 822    | No file              | `204c9c98c876`  |
| 814    | No file              | `204c9c98c876`  |
| 805    | No file              | `204c9c98c876`  |
| 794    | No file              | `204c9c98c876`  |
| 787    | No file              | `204c9c98c876`  |
| 780    | No file              | `204c9c98c876`  |
| 771    | No file              | `204c9c98c876`  |
| 760    | No file              | `204c9c98c876`  |
| 748    | No file              | `204c9c98c876`  |
| 741    | No file              | `204c9c98c876`  |
| 736    | No file              | `204c9c98c876`  |
| 731    | No file              | `204c9c98c876`  |
| 723    | No file              | `204c9c98c876`  |
| 711    | No file              | `204c9c98c876`  |
| 707    | No file              | `204c9c98c876`  |
| 697    | No file              | `204c9c98c876`  |
| 689    | No file              | `204c9c98c876`  |
| 683    | No file              | `204c9c98c876`  |
| 678    | No file              | `204c9c98c876`  |
| 670    | No file              | `204c9c98c876`  |
| 661    | No file              | `204c9c98c876`  |
| 656    | No file              | `204c9c98c876`  |
| 652    | No file              | `204c9c98c876`  |
| 643    | No file              | `204c9c98c876`  |
| 637    | No file              | `204c9c98c876`  |
| 630    | No file              | `204c9c98c876`  |
| 627    | No file              | `204c9c98c876`  |
| 621    | No file              | `204c9c98c876`  |
| 617    | No file              | `204c9c98c876`  |
| 615    | No file              | `204c9c98c876`  |
| 606    | No file              | `204c9c98c876`  |
| 599    | No file              | `204c9c98c876`  |
| 592    | No file              | `204c9c98c876`  |
| 586    | No file              | `204c9c98c876`  |
| 577    | No file              | `204c9c98c876`  |
| 569    | No file              | `204c9c98c876`  |
| 561    | No file              | `204c9c98c876`  |
| 554    | No file              | `204c9c98c876`  |
| 542    | No file              | `204c9c98c876`  |
| 532    | No file              | `204c9c98c876`  |
| 531    | No file              | `204c9c98c876`  |
| 526    | No file              | `204c9c98c876`  |
| 521    | No file              | `204c9c98c876`  |
| 517    | No file              | `204c9c98c876`  |
| 510    | No file              | `204c9c98c876`  |
| 508    | No file              | `204c9c98c876`  |
| 504    | No file              | `204c9c98c876`  |
| 497    | No file              | `204c9c98c876`  |
| 491    | No file              | `204c9c98c876`  |
| 485    | No file              | `204c9c98c876`  |
| 478    | No file              | `204c9c98c876`  |
| 472    | No file              | `204c9c98c876`  |
| 466    | No file              | `204c9c98c876`  |
| 457    | No file              | `204c9c98c876`  |
| 452    | No file              | `204c9c98c876`  |
| 449    | No file              | `204c9c98c876`  |
| 435    | No file              | `204c9c98c876`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                                 |
| --------------------------------- | -------- | -------------------------------------------------------------------- |
| `servanttransformdataoffset.dbss` | Optional | `form_key -> (offset, size)` of every row; the main file can be walked without it |
| `characterstaticoffset.dbss`      | Optional | Tells which keys have a [`characterstatic.dbss`](characterstatic_dbss.md) row, for the key links |
| `languagedata_en.loc`             | Optional | Character names (LOC type 6)                                         |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `from_character_key` and `to_character_key`, which are
character keys, to u32. `form_key` is not a character key and stays a u16.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (12 bytes)

| Offset  | Type | Field              | Notes                                                              |
| ------- | ---- | ------------------ | ------------------------------------------------------------------ |
| `+0x00` | u16  | form_key           | Unique; the `formIndex` the Lua sends to `stable_servantTransform` |
| `+0x02` | u16  | form_key_dup       | Equal to `form_key` in every row; the offset file points here      |
| `+0x04` | u32  | from_character_key | Ship that changes; a [`servant.bss`](../bss/servant_bss.md) row (client 3474) |
| `+0x08` | u32  | to_character_key   | Ship it changes into; a `servant.bss` row (client 3474)            |

### `servanttransformdataoffset.dbss`

| Offset  | Type              | Field | Notes                                        |
| ------- | ----------------- | ----- | -------------------------------------------- |
| `+0x00` | u32               | count | Equals the `servanttransformdata.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer; see Offset Row         |

### Offset Row (10 bytes)

| Offset  | Type | Field    | Notes                                                   |
| ------- | ---- | -------- | ------------------------------------------------------- |
| `+0x00` | u16  | form_key | Key of the row it points at                             |
| `+0x02` | u32  | offset   | Row start + 2, at `form_key_dup`                        |
| `+0x06` | u32  | size     | The row without its leading `form_key`: always `10`     |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in main file order.

## Layout 1

`from_character_key` and `to_character_key` are u16, and `size` in the offset
file is `6`.

### Row (8 bytes)

| Offset  | Type | Field              | Notes                                                              |
| ------- | ---- | ------------------ | ------------------------------------------------------------------ |
| `+0x00` | u16  | form_key | |
| `+0x02` | u16  | form_key_dup | |
| `+0x04` | u16  | from_character_key | |
| `+0x06` | u16  | to_character_key | |

## Field Names

The names follow the `ServantTransform_Table` sheet of the version 1784
server datasheets and the same sheet in its `datasheet_formdatatable.xlsm`
(next to `Form_Table`), columns `FormKey`, `FromCharacterKey` and
`ToCharacterKey`. Its 2 rows match the file by all three values on clients
1784 and 3474 (2 of 2). The `ServantTransform_Table` of the version 519
server emulator holds the same 2 rows.

The decompiled version 1784 server code names the static status
`gc::ServantTransformStaticStatus`, keyed by a `KeyType<unsigned short>`,
and its loader `LoadServantTransformStaticInformation`. Its check messages
call the key member `_transformIndex` and the table "Servant 외형변경 정보"
(servant appearance change info). The client Lua reads the same row with
`getTransformIndex()` and `getTransformCharacterKey()`.

## Notes

- Client 1784 has the same 20-byte file and the same 24-byte offset file,
  byte for byte.
- The file is not sorted by key: form `2` comes first.
- Neither change is a ship upgrade: [`servantupgrade.dbss`](servantupgrade_dbss.md)
  on client 3474 upgrades Epheria Sailboat into Improved Epheria Sailboat
  (`31058`) or Epheria Caravel (`31048`), and Epheria Frigate into Improved
  Epheria Frigate (`31059`) or Epheria Galleass (`31049`). No upgrade row
  leads to Epheria Galleon or Panokseon.
- The decompiled version 1784 server code rejects a row whose two character keys
  are equal, whose keys have no servant, or whose servants differ in
  `servantKind` or `servantKindSub`. The game code of client 1784 has the same
  check. It compares the stored `servant_kind` and `servant_kind_sub` bytes of
  the two [`servant.bss`](../bss/servant_bss.md) rows, with no mapping.
- Both rows fail that check on client 1784. Epheria Sailboat is kind `15`
  (`PersonalTradeShip`) and Epheria Galleon `21` (`CashPersonalTradeShip`).
  Epheria Frigate is `17` (`PersonalBattleShip`) and Panokseon has no servant
  row there. On client 3561 Panokseon has a row, of kind `22`
  (`CashPersonalBattleShip`).
- `CppEnums.ContentsType_ServantTransform` is `67` in
  `global_define_cpp_enum.luac` (client 3474).

## Open Questions

### Whether Newer Clients Dropped the Kind Check

On client 3561 the two servants of each row still differ in `servant_kind`, so
the check of client 1784 would reject both changes. Whether the live client
still has it is open.

### Whether a Change Can Be Undone

The Lua lists the forms for the ship's current character key
(`getFormListSize(fromCharacterKey)`) and greys out the change button when
the picked form's `getTransformCharacterKey()` equals that key. The file
holds only one direction per form, so whether an Epheria Galleon is offered
form `1` back to Epheria Sailboat is open.
