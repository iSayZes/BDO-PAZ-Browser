# `oceanshipchangeitemstaticstatus.bss` Format

## Purpose

The ships a wharf can turn back into their Ship License item, and the
silver fee for it. On client 3482 the five rows are the Epheria Carrack
and its four upgraded forms, each with its own license. The servant list
offers the change only for a ship of `CppEnums.VehicleType.Type_Carrack`
that `ToClient_oceanShipChangeItemPossible(characterKey)` accepts
(`panel_dialog_servantlist_all_1.luac`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                  | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `oceanshipchangeitemstaticstatus.bss` | 64    | 5 Row   | 8         |
| 1      | 2703 to 3537   | `oceanshipchangeitemstaticstatus.bss` | 54    | 5 Row   | 6         |

| Layout | File                                  | Known         | Unknown    |
| ------ | ------------------------------------- | ------------- | ---------- |
| 2      | `oceanshipchangeitemstaticstatus.bss` | 64 B (100.0%) | 0 B (0.0%) |
| 1      | `oceanshipchangeitemstaticstatus.bss` | 54 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `7cb5f73e9d98`  |
| 3561   | Layout 2 | `7cb5f73e9d98`  |
| 3537   | Layout 1 | `7cb5f73e9d98`  |
| 3483   | Layout 1 | `7cb5f73e9d98`  |
| 3482   | Layout 1 | `7cb5f73e9d98`  |
| 3474   | Layout 1 | `7cb5f73e9d98`  |
| 3473   | Layout 1 | `7cb5f73e9d98`  |
| 3464   | Layout 1 | `7cb5f73e9d98`  |
| 3458   | Layout 1 | `7cb5f73e9d98`  |
| 3454   | Layout 1 | `7cb5f73e9d98`  |
| 3444   | Layout 1 | `7cb5f73e9d98`  |
| 3435   | Layout 1 | `7cb5f73e9d98`  |
| 3426   | Layout 1 | `7cb5f73e9d98`  |
| 3418   | Layout 1 | `7cb5f73e9d98`  |
| 3412   | Layout 1 | `7cb5f73e9d98`  |
| 3402   | Layout 1 | `7cb5f73e9d98`  |
| 3396   | Layout 1 | `7cb5f73e9d98`  |
| 3387   | Layout 1 | `7cb5f73e9d98`  |
| 3381   | Layout 1 | `7cb5f73e9d98`  |
| 3373   | Layout 1 | `7cb5f73e9d98`  |
| 3364   | Layout 1 | `7cb5f73e9d98`  |
| 3356   | Layout 1 | `7cb5f73e9d98`  |
| 3349   | Layout 1 | `7cb5f73e9d98`  |
| 3342   | Layout 1 | `7cb5f73e9d98`  |
| 3335   | Layout 1 | `7cb5f73e9d98`  |
| 3326   | Layout 1 | `7cb5f73e9d98`  |
| 3321   | Layout 1 | `7cb5f73e9d98`  |
| 3314   | Layout 1 | `7cb5f73e9d98`  |
| 3303   | Layout 1 | `7cb5f73e9d98`  |
| 3302   | Layout 1 | `7cb5f73e9d98`  |
| 3293   | Layout 1 | `7cb5f73e9d98`  |
| 3283   | Layout 1 | `7cb5f73e9d98`  |
| 3275   | Layout 1 | `7cb5f73e9d98`  |
| 3267   | Layout 1 | `7cb5f73e9d98`  |
| 3258   | Layout 1 | `7cb5f73e9d98`  |
| 3251   | Layout 1 | `7cb5f73e9d98`  |
| 3242   | Layout 1 | `7cb5f73e9d98`  |
| 3235   | Layout 1 | `7cb5f73e9d98`  |
| 3229   | Layout 1 | `7cb5f73e9d98`  |
| 3212   | Layout 1 | `7cb5f73e9d98`  |
| 3203   | Layout 1 | `7cb5f73e9d98`  |
| 3193   | Layout 1 | `7cb5f73e9d98`  |
| 3186   | Layout 1 | `7cb5f73e9d98`  |
| 3177   | Layout 1 | `7cb5f73e9d98`  |
| 3169   | Layout 1 | `7cb5f73e9d98`  |
| 3158   | Layout 1 | `7cb5f73e9d98`  |
| 3151   | Layout 1 | `7cb5f73e9d98`  |
| 3144   | Layout 1 | `7cb5f73e9d98`  |
| 3133   | Layout 1 | `7cb5f73e9d98`  |
| 3125   | Layout 1 | `7cb5f73e9d98`  |
| 3118   | Layout 1 | `7cb5f73e9d98`  |
| 3111   | Layout 1 | `7cb5f73e9d98`  |
| 3103   | Layout 1 | `7cb5f73e9d98`  |
| 3095   | Layout 1 | `7cb5f73e9d98`  |
| 3086   | Layout 1 | `7cb5f73e9d98`  |
| 3072   | Layout 1 | `7cb5f73e9d98`  |
| 3062   | Layout 1 | `7cb5f73e9d98`  |
| 3052   | Layout 1 | `7cb5f73e9d98`  |
| 3045   | Layout 1 | `7cb5f73e9d98`  |
| 3037   | Layout 1 | `7cb5f73e9d98`  |
| 3030   | Layout 1 | `7cb5f73e9d98`  |
| 3021   | Layout 1 | `7cb5f73e9d98`  |
| 3012   | Layout 1 | `7cb5f73e9d98`  |
| 3002   | Layout 1 | `7cb5f73e9d98`  |
| 2995   | Layout 1 | `7cb5f73e9d98`  |
| 2987   | Layout 1 | `7cb5f73e9d98`  |
| 2978   | Layout 1 | `7cb5f73e9d98`  |
| 2970   | Layout 1 | `7cb5f73e9d98`  |
| 2959   | Layout 1 | `7cb5f73e9d98`  |
| 2951   | Layout 1 | `7cb5f73e9d98`  |
| 2942   | Layout 1 | `7cb5f73e9d98`  |
| 2935   | Layout 1 | `7cb5f73e9d98`  |
| 2932   | Layout 1 | `7cb5f73e9d98`  |
| 2923   | Layout 1 | `7cb5f73e9d98`  |
| 2919   | Layout 1 | `7cb5f73e9d98`  |
| 2907   | Layout 1 | `7cb5f73e9d98`  |
| 2900   | Layout 1 | `7cb5f73e9d98`  |
| 2891   | Layout 1 | `7cb5f73e9d98`  |
| 2882   | Layout 1 | `7cb5f73e9d98`  |
| 2872   | Layout 1 | `7cb5f73e9d98`  |
| 2863   | Layout 1 | `7cb5f73e9d98`  |
| 2855   | Layout 1 | `7cb5f73e9d98`  |
| 2849   | Layout 1 | `7cb5f73e9d98`  |
| 2844   | Layout 1 | `7cb5f73e9d98`  |
| 2834   | Layout 1 | `7cb5f73e9d98`  |
| 2825   | Layout 1 | `7cb5f73e9d98`  |
| 2819   | Layout 1 | `7cb5f73e9d98`  |
| 2811   | Layout 1 | `7cb5f73e9d98`  |
| 2803   | Layout 1 | `7cb5f73e9d98`  |
| 2794   | Layout 1 | `7cb5f73e9d98`  |
| 2783   | Layout 1 | `7cb5f73e9d98`  |
| 2774   | Layout 1 | `7cb5f73e9d98`  |
| 2765   | Layout 1 | `7cb5f73e9d98`  |
| 2756   | Layout 1 | `7cb5f73e9d98`  |
| 2750   | Layout 1 | `7cb5f73e9d98`  |
| 2743   | Layout 1 | `7cb5f73e9d98`  |
| 2736   | Layout 1 | `7cb5f73e9d98`  |
| 2726   | Layout 1 | `7cb5f73e9d98`  |
| 2717   | Layout 1 | `7cb5f73e9d98`  |
| 2709   | Layout 1 | `7cb5f73e9d98`  |
| 2703   | Layout 1 | `7cb5f73e9d98`  |
| 2695   | No file  | `7cb5f73e9d98`  |
| 2684   | No file  | `7cb5f73e9d98`  |
| 2672   | No file  | `7cb5f73e9d98`  |
| 2665   | No file  | `7cb5f73e9d98`  |
| 2657   | No file  | `7cb5f73e9d98`  |
| 2649   | No file  | `7cb5f73e9d98`  |
| 2644   | No file  | `7cb5f73e9d98`  |
| 2637   | No file  | `7cb5f73e9d98`  |
| 2629   | No file  | `7cb5f73e9d98`  |
| 2619   | No file  | `7cb5f73e9d98`  |
| 2612   | No file  | `7cb5f73e9d98`  |
| 2606   | No file  | `7cb5f73e9d98`  |
| 2602   | No file  | `7cb5f73e9d98`  |
| 2601   | No file  | `7cb5f73e9d98`  |
| 2592   | No file  | `7cb5f73e9d98`  |
| 2583   | No file  | `7cb5f73e9d98`  |
| 2575   | No file  | `7cb5f73e9d98`  |
| 2567   | No file  | `7cb5f73e9d98`  |
| 2560   | No file  | `7cb5f73e9d98`  |
| 2553   | No file  | `7cb5f73e9d98`  |
| 2545   | No file  | `7cb5f73e9d98`  |
| 2538   | No file  | `7cb5f73e9d98`  |
| 2529   | No file  | `7cb5f73e9d98`  |
| 2519   | No file  | `7cb5f73e9d98`  |
| 2513   | No file  | `7cb5f73e9d98`  |
| 2510   | No file  | `7cb5f73e9d98`  |
| 2507   | No file  | `7cb5f73e9d98`  |
| 2503   | No file  | `7cb5f73e9d98`  |
| 2498   | No file  | `7cb5f73e9d98`  |
| 2492   | No file  | `7cb5f73e9d98`  |
| 2487   | No file  | `7cb5f73e9d98`  |
| 2480   | No file  | `7cb5f73e9d98`  |
| 2474   | No file  | `7cb5f73e9d98`  |
| 2468   | No file  | `7cb5f73e9d98`  |
| 2460   | No file  | `7cb5f73e9d98`  |
| 2453   | No file  | `7cb5f73e9d98`  |
| 2444   | No file  | `7cb5f73e9d98`  |
| 2438   | No file  | `7cb5f73e9d98`  |
| 2434   | No file  | `7cb5f73e9d98`  |
| 2429   | No file  | `7cb5f73e9d98`  |
| 2421   | No file  | `7cb5f73e9d98`  |
| 2414   | No file  | `7cb5f73e9d98`  |
| 2407   | No file  | `7cb5f73e9d98`  |
| 2401   | No file  | `7cb5f73e9d98`  |
| 2397   | No file  | `7cb5f73e9d98`  |
| 2393   | No file  | `7cb5f73e9d98`  |
| 2384   | No file  | `7cb5f73e9d98`  |
| 2378   | No file  | `7cb5f73e9d98`  |
| 2372   | No file  | `7cb5f73e9d98`  |
| 2358   | No file  | `7cb5f73e9d98`  |
| 2352   | No file  | `7cb5f73e9d98`  |
| 2347   | No file  | `7cb5f73e9d98`  |
| 2343   | No file  | `7cb5f73e9d98`  |
| 2335   | No file  | `7cb5f73e9d98`  |
| 2327   | No file  | `7cb5f73e9d98`  |
| 2324   | No file  | `7cb5f73e9d98`  |
| 2319   | No file  | `7cb5f73e9d98`  |
| 2313   | No file  | `7cb5f73e9d98`  |
| 2308   | No file  | `7cb5f73e9d98`  |
| 2302   | No file  | `7cb5f73e9d98`  |
| 2295   | No file  | `7cb5f73e9d98`  |
| 2290   | No file  | `7cb5f73e9d98`  |
| 2284   | No file  | `7cb5f73e9d98`  |
| 2276   | No file  | `7cb5f73e9d98`  |
| 2269   | No file  | `7cb5f73e9d98`  |
| 2259   | No file  | `7cb5f73e9d98`  |
| 2250   | No file  | `7cb5f73e9d98`  |
| 2243   | No file  | `7cb5f73e9d98`  |
| 2235   | No file  | `7cb5f73e9d98`  |
| 2229   | No file  | `7cb5f73e9d98`  |
| 2224   | No file  | `7cb5f73e9d98`  |
| 2218   | No file  | `7cb5f73e9d98`  |
| 2215   | No file  | `7cb5f73e9d98`  |
| 2207   | No file  | `7cb5f73e9d98`  |
| 2203   | No file  | `7cb5f73e9d98`  |
| 2196   | No file  | `7cb5f73e9d98`  |
| 2192   | No file  | `7cb5f73e9d98`  |
| 2189   | No file  | `7cb5f73e9d98`  |
| 2183   | No file  | `7cb5f73e9d98`  |
| 2179   | No file  | `7cb5f73e9d98`  |
| 2171   | No file  | `7cb5f73e9d98`  |
| 2163   | No file  | `7cb5f73e9d98`  |
| 2156   | No file  | `7cb5f73e9d98`  |
| 2151   | No file  | `7cb5f73e9d98`  |
| 2147   | No file  | `7cb5f73e9d98`  |
| 2142   | No file  | `7cb5f73e9d98`  |
| 2138   | No file  | `7cb5f73e9d98`  |
| 2134   | No file  | `7cb5f73e9d98`  |
| 2130   | No file  | `7cb5f73e9d98`  |
| 2122   | No file  | `7cb5f73e9d98`  |
| 2107   | No file  | `7cb5f73e9d98`  |
| 2098   | No file  | `7cb5f73e9d98`  |
| 2089   | No file  | `7cb5f73e9d98`  |
| 2081   | No file  | `7cb5f73e9d98`  |
| 2073   | No file  | `7cb5f73e9d98`  |
| 2067   | No file  | `7cb5f73e9d98`  |
| 2063   | No file  | `7cb5f73e9d98`  |
| 2059   | No file  | `7cb5f73e9d98`  |
| 2052   | No file  | `7cb5f73e9d98`  |
| 2044   | No file  | `7cb5f73e9d98`  |
| 2039   | No file  | `7cb5f73e9d98`  |
| 2032   | No file  | `7cb5f73e9d98`  |
| 2025   | No file  | `7cb5f73e9d98`  |
| 2011   | No file  | `7cb5f73e9d98`  |
| 2005   | No file  | `7cb5f73e9d98`  |
| 2000   | No file  | `7cb5f73e9d98`  |
| 1996   | No file  | `7cb5f73e9d98`  |
| 1991   | No file  | `7cb5f73e9d98`  |
| 1985   | No file  | `7cb5f73e9d98`  |
| 1980   | No file  | `7cb5f73e9d98`  |
| 1969   | No file  | `7cb5f73e9d98`  |
| 1964   | No file  | `7cb5f73e9d98`  |
| 1958   | No file  | `7cb5f73e9d98`  |
| 1950   | No file  | `7cb5f73e9d98`  |
| 1945   | No file  | `7cb5f73e9d98`  |
| 1937   | No file  | `7cb5f73e9d98`  |
| 1933   | No file  | `7cb5f73e9d98`  |
| 1927   | No file  | `7cb5f73e9d98`  |
| 1921   | No file  | `7cb5f73e9d98`  |
| 1914   | No file  | `7cb5f73e9d98`  |
| 1908   | No file  | `7cb5f73e9d98`  |
| 1897   | No file  | `7cb5f73e9d98`  |
| 1892   | No file  | `7cb5f73e9d98`  |
| 1886   | No file  | `7cb5f73e9d98`  |
| 1881   | No file  | `7cb5f73e9d98`  |
| 1871   | No file  | `7cb5f73e9d98`  |
| 1866   | No file  | `7cb5f73e9d98`  |
| 1862   | No file  | `7cb5f73e9d98`  |
| 1854   | No file  | `7cb5f73e9d98`  |
| 1846   | No file  | `7cb5f73e9d98`  |
| 1838   | No file  | `7cb5f73e9d98`  |
| 1832   | No file  | `7cb5f73e9d98`  |
| 1826   | No file  | `7cb5f73e9d98`  |
| 1822   | No file  | `7cb5f73e9d98`  |
| 1818   | No file  | `7cb5f73e9d98`  |
| 1804   | No file  | `7cb5f73e9d98`  |
| 1794   | No file  | `7cb5f73e9d98`  |
| 1790   | No file  | `7cb5f73e9d98`  |
| 1784   | No file  | `7cb5f73e9d98`  |
| 1774   | No file  | `7cb5f73e9d98`  |
| 1771   | No file  | `7cb5f73e9d98`  |
| 1762   | No file  | `7cb5f73e9d98`  |
| 1759   | No file  | `7cb5f73e9d98`  |
| 1754   | No file  | `7cb5f73e9d98`  |
| 1749   | No file  | `7cb5f73e9d98`  |
| 1743   | No file  | `7cb5f73e9d98`  |
| 1737   | No file  | `7cb5f73e9d98`  |
| 1731   | No file  | `7cb5f73e9d98`  |
| 1725   | No file  | `7cb5f73e9d98`  |
| 1717   | No file  | `7cb5f73e9d98`  |
| 1710   | No file  | `7cb5f73e9d98`  |
| 1704   | No file  | `7cb5f73e9d98`  |
| 1698   | No file  | `7cb5f73e9d98`  |
| 1690   | No file  | `7cb5f73e9d98`  |
| 1685   | No file  | `7cb5f73e9d98`  |
| 1680   | No file  | `7cb5f73e9d98`  |
| 1674   | No file  | `7cb5f73e9d98`  |
| 1668   | No file  | `7cb5f73e9d98`  |
| 1659   | No file  | `7cb5f73e9d98`  |
| 1649   | No file  | `7cb5f73e9d98`  |
| 1642   | No file  | `7cb5f73e9d98`  |
| 1636   | No file  | `7cb5f73e9d98`  |
| 1628   | No file  | `7cb5f73e9d98`  |
| 1622   | No file  | `7cb5f73e9d98`  |
| 1614   | No file  | `7cb5f73e9d98`  |
| 1608   | No file  | `7cb5f73e9d98`  |
| 1602   | No file  | `7cb5f73e9d98`  |
| 1598   | No file  | `7cb5f73e9d98`  |
| 1594   | No file  | `7cb5f73e9d98`  |
| 1590   | No file  | `7cb5f73e9d98`  |
| 1587   | No file  | `7cb5f73e9d98`  |
| 1584   | No file  | `7cb5f73e9d98`  |
| 1579   | No file  | `7cb5f73e9d98`  |
| 1572   | No file  | `7cb5f73e9d98`  |
| 1565   | No file  | `7cb5f73e9d98`  |
| 1559   | No file  | `7cb5f73e9d98`  |
| 1554   | No file  | `7cb5f73e9d98`  |
| 1547   | No file  | `7cb5f73e9d98`  |
| 1537   | No file  | `7cb5f73e9d98`  |
| 1529   | No file  | `7cb5f73e9d98`  |
| 1524   | No file  | `7cb5f73e9d98`  |
| 1519   | No file  | `7cb5f73e9d98`  |
| 1509   | No file  | `7cb5f73e9d98`  |
| 1506   | No file  | `7cb5f73e9d98`  |
| 1504   | No file  | `7cb5f73e9d98`  |
| 1500   | No file  | `7cb5f73e9d98`  |
| 1493   | No file  | `7cb5f73e9d98`  |
| 1489   | No file  | `7cb5f73e9d98`  |
| 1485   | No file  | `7cb5f73e9d98`  |
| 1481   | No file  | `7cb5f73e9d98`  |
| 1474   | No file  | `7cb5f73e9d98`  |
| 1466   | No file  | `7cb5f73e9d98`  |
| 1462   | No file  | `7cb5f73e9d98`  |
| 1459   | No file  | `7cb5f73e9d98`  |
| 1453   | No file  | `7cb5f73e9d98`  |
| 1450   | No file  | `7cb5f73e9d98`  |
| 1445   | No file  | `7cb5f73e9d98`  |
| 1439   | No file  | `7cb5f73e9d98`  |
| 1433   | No file  | `7cb5f73e9d98`  |
| 1430   | No file  | `7cb5f73e9d98`  |
| 1426   | No file  | `7cb5f73e9d98`  |
| 1421   | No file  | `7cb5f73e9d98`  |
| 1417   | No file  | `7cb5f73e9d98`  |
| 1416   | No file  | `7cb5f73e9d98`  |
| 1409   | No file  | `7cb5f73e9d98`  |
| 1405   | No file  | `7cb5f73e9d98`  |
| 1401   | No file  | `7cb5f73e9d98`  |
| 1396   | No file  | `7cb5f73e9d98`  |
| 1391   | No file  | `7cb5f73e9d98`  |
| 1390   | No file  | `7cb5f73e9d98`  |
| 1386   | No file  | `7cb5f73e9d98`  |
| 1381   | No file  | `7cb5f73e9d98`  |
| 1379   | No file  | `7cb5f73e9d98`  |
| 1372   | No file  | `7cb5f73e9d98`  |
| 1366   | No file  | `7cb5f73e9d98`  |
| 1364   | No file  | `7cb5f73e9d98`  |
| 1363   | No file  | `7cb5f73e9d98`  |
| 1360   | No file  | `7cb5f73e9d98`  |
| 1358   | No file  | `7cb5f73e9d98`  |
| 1355   | No file  | `7cb5f73e9d98`  |
| 1351   | No file  | `7cb5f73e9d98`  |
| 1348   | No file  | `7cb5f73e9d98`  |
| 1346   | No file  | `7cb5f73e9d98`  |
| 1341   | No file  | `7cb5f73e9d98`  |
| 1340   | No file  | `7cb5f73e9d98`  |
| 1338   | No file  | `7cb5f73e9d98`  |
| 1335   | No file  | `7cb5f73e9d98`  |
| 1333   | No file  | `7cb5f73e9d98`  |
| 1329   | No file  | `7cb5f73e9d98`  |
| 1327   | No file  | `7cb5f73e9d98`  |
| 1324   | No file  | `7cb5f73e9d98`  |
| 1321   | No file  | `7cb5f73e9d98`  |
| 1319   | No file  | `7cb5f73e9d98`  |
| 1318   | No file  | `7cb5f73e9d98`  |
| 1316   | No file  | `7cb5f73e9d98`  |
| 1313   | No file  | `7cb5f73e9d98`  |
| 1311   | No file  | `7cb5f73e9d98`  |
| 1309   | No file  | `7cb5f73e9d98`  |
| 1304   | No file  | `7cb5f73e9d98`  |
| 1292   | No file  | `7cb5f73e9d98`  |
| 1286   | No file  | `7cb5f73e9d98`  |
| 1280   | No file  | `7cb5f73e9d98`  |
| 1276   | No file  | `7cb5f73e9d98`  |
| 1267   | No file  | `7cb5f73e9d98`  |
| 1261   | No file  | `7cb5f73e9d98`  |
| 1256   | No file  | `7cb5f73e9d98`  |
| 1250   | No file  | `7cb5f73e9d98`  |
| 1246   | No file  | `7cb5f73e9d98`  |
| 1239   | No file  | `7cb5f73e9d98`  |
| 1230   | No file  | `7cb5f73e9d98`  |
| 1226   | No file  | `7cb5f73e9d98`  |
| 1220   | No file  | `7cb5f73e9d98`  |
| 1217   | No file  | `7cb5f73e9d98`  |
| 1211   | No file  | `7cb5f73e9d98`  |
| 1210   | No file  | `7cb5f73e9d98`  |
| 1208   | No file  | `7cb5f73e9d98`  |
| 1203   | No file  | `7cb5f73e9d98`  |
| 1197   | No file  | `7cb5f73e9d98`  |
| 1194   | No file  | `7cb5f73e9d98`  |
| 1192   | No file  | `7cb5f73e9d98`  |
| 1187   | No file  | `7cb5f73e9d98`  |
| 1183   | No file  | `7cb5f73e9d98`  |
| 1177   | No file  | `7cb5f73e9d98`  |
| 1173   | No file  | `7cb5f73e9d98`  |
| 1167   | No file  | `7cb5f73e9d98`  |
| 1164   | No file  | `7cb5f73e9d98`  |
| 1156   | No file  | `7cb5f73e9d98`  |
| 1149   | No file  | `7cb5f73e9d98`  |
| 1144   | No file  | `7cb5f73e9d98`  |
| 1137   | No file  | `7cb5f73e9d98`  |
| 1132   | No file  | `7cb5f73e9d98`  |
| 1127   | No file  | `7cb5f73e9d98`  |
| 1122   | No file  | `7cb5f73e9d98`  |
| 1118   | No file  | `7cb5f73e9d98`  |
| 1114   | No file  | `7cb5f73e9d98`  |
| 1109   | No file  | `7cb5f73e9d98`  |
| 1102   | No file  | `7cb5f73e9d98`  |
| 1096   | No file  | `7cb5f73e9d98`  |
| 1088   | No file  | `7cb5f73e9d98`  |
| 1081   | No file  | `7cb5f73e9d98`  |
| 1076   | No file  | `7cb5f73e9d98`  |
| 1069   | No file  | `7cb5f73e9d98`  |
| 1064   | No file  | `7cb5f73e9d98`  |
| 1058   | No file  | `7cb5f73e9d98`  |
| 1051   | No file  | `7cb5f73e9d98`  |
| 1044   | No file  | `7cb5f73e9d98`  |
| 1036   | No file  | `7cb5f73e9d98`  |
| 1026   | No file  | `7cb5f73e9d98`  |
| 1016   | No file  | `7cb5f73e9d98`  |
| 1009   | No file  | `7cb5f73e9d98`  |
| 1005   | No file  | `7cb5f73e9d98`  |
| 1000   | No file  | `7cb5f73e9d98`  |
| 998    | No file  | `7cb5f73e9d98`  |
| 990    | No file  | `7cb5f73e9d98`  |
| 979    | No file  | `7cb5f73e9d98`  |
| 972    | No file  | `7cb5f73e9d98`  |
| 963    | No file  | `7cb5f73e9d98`  |
| 955    | No file  | `7cb5f73e9d98`  |
| 946    | No file  | `7cb5f73e9d98`  |
| 938    | No file  | `7cb5f73e9d98`  |
| 927    | No file  | `7cb5f73e9d98`  |
| 911    | No file  | `7cb5f73e9d98`  |
| 904    | No file  | `7cb5f73e9d98`  |
| 899    | No file  | `7cb5f73e9d98`  |
| 894    | No file  | `7cb5f73e9d98`  |
| 885    | No file  | `7cb5f73e9d98`  |
| 879    | No file  | `7cb5f73e9d98`  |
| 872    | No file  | `7cb5f73e9d98`  |
| 864    | No file  | `7cb5f73e9d98`  |
| 855    | No file  | `7cb5f73e9d98`  |
| 853    | No file  | `7cb5f73e9d98`  |
| 845    | No file  | `7cb5f73e9d98`  |
| 837    | No file  | `7cb5f73e9d98`  |
| 829    | No file  | `7cb5f73e9d98`  |
| 822    | No file  | `7cb5f73e9d98`  |
| 814    | No file  | `7cb5f73e9d98`  |
| 805    | No file  | `7cb5f73e9d98`  |
| 794    | No file  | `7cb5f73e9d98`  |
| 787    | No file  | `7cb5f73e9d98`  |
| 780    | No file  | `7cb5f73e9d98`  |
| 771    | No file  | `7cb5f73e9d98`  |
| 760    | No file  | `7cb5f73e9d98`  |
| 748    | No file  | `7cb5f73e9d98`  |
| 741    | No file  | `7cb5f73e9d98`  |
| 736    | No file  | `7cb5f73e9d98`  |
| 731    | No file  | `7cb5f73e9d98`  |
| 723    | No file  | `7cb5f73e9d98`  |
| 711    | No file  | `7cb5f73e9d98`  |
| 707    | No file  | `7cb5f73e9d98`  |
| 697    | No file  | `7cb5f73e9d98`  |
| 689    | No file  | `7cb5f73e9d98`  |
| 683    | No file  | `7cb5f73e9d98`  |
| 678    | No file  | `7cb5f73e9d98`  |
| 670    | No file  | `7cb5f73e9d98`  |
| 661    | No file  | `7cb5f73e9d98`  |
| 656    | No file  | `7cb5f73e9d98`  |
| 652    | No file  | `7cb5f73e9d98`  |
| 643    | No file  | `7cb5f73e9d98`  |
| 637    | No file  | `7cb5f73e9d98`  |
| 630    | No file  | `7cb5f73e9d98`  |
| 627    | No file  | `7cb5f73e9d98`  |
| 621    | No file  | `7cb5f73e9d98`  |
| 617    | No file  | `7cb5f73e9d98`  |
| 615    | No file  | `7cb5f73e9d98`  |
| 606    | No file  | `7cb5f73e9d98`  |
| 599    | No file  | `7cb5f73e9d98`  |
| 592    | No file  | `7cb5f73e9d98`  |
| 586    | No file  | `7cb5f73e9d98`  |
| 577    | No file  | `7cb5f73e9d98`  |
| 569    | No file  | `7cb5f73e9d98`  |
| 561    | No file  | `7cb5f73e9d98`  |
| 554    | No file  | `7cb5f73e9d98`  |
| 542    | No file  | `7cb5f73e9d98`  |
| 532    | No file  | `7cb5f73e9d98`  |
| 531    | No file  | `7cb5f73e9d98`  |
| 526    | No file  | `7cb5f73e9d98`  |
| 521    | No file  | `7cb5f73e9d98`  |
| 517    | No file  | `7cb5f73e9d98`  |
| 510    | No file  | `7cb5f73e9d98`  |
| 508    | No file  | `7cb5f73e9d98`  |
| 504    | No file  | `7cb5f73e9d98`  |
| 497    | No file  | `7cb5f73e9d98`  |
| 491    | No file  | `7cb5f73e9d98`  |
| 485    | No file  | `7cb5f73e9d98`  |
| 478    | No file  | `7cb5f73e9d98`  |
| 472    | No file  | `7cb5f73e9d98`  |
| 466    | No file  | `7cb5f73e9d98`  |
| 457    | No file  | `7cb5f73e9d98`  |
| 452    | No file  | `7cb5f73e9d98`  |
| 449    | No file  | `7cb5f73e9d98`  |
| 435    | No file  | `7cb5f73e9d98`  |

<!-- versions:end -->

## Companion Files

None. The handler names the ship (LOC type 6) and the item (LOC type 0)
from `languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                                                 |
| ------------------- | -------------- | ------------ | --------------------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                          |
| `+0x04`             | u32            | fee_money    | Silver fee of the change; `100000000` on client 3482                  |
| `+0x08`             | u32            | row_count    | Number of rows                                                        |
| `+0x0C`             | Row[row_count] | rows         | See Row; byte-packed                                                  |
| `rows+0x00`         | String Table   | string_table | See String Table                                                      |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                         |
| `string_table+0x04` | u32            | zero         | Always `0`                                                            |

### Row (8 bytes)

| Offset  | Type | Field         | Notes                                                                  |
| ------- | ---- | ------------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | The ship's character key (LOC type 6); unique per row                  |
| `+0x04` | u32  | item_id       | The Ship License the ship turns into (LOC type 0); unique per row      |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (6 bytes)

| Offset  | Type | Field         | Notes                                                                  |
| ------- | ---- | ------------- | ---------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | item_id | |

## Rows

Client 3482, in file order.

| `character_key` | Ship                     | `item_id` | Item                                    |
| --------------- | ------------------------ | --------- | --------------------------------------- |
| 31045           | Epheria Carrack          | 49021     | Ship License: Epheria Carrack           |
| 31054           | Epheria Carrack: Advance | 49029     | Ship License: Epheria Carrack - Advance |
| 31055           | Epheria Carrack: Balance | 49030     | Ship License: Epheria Carrack - Balance |
| 31056           | Epheria Carrack: Volante | 49031     | Ship License: Epheria Carrack - Volante |
| 31057           | Epheria Carrack: Valor   | 49032     | Ship License: Epheria Carrack - Valor   |

## Field Names

The file is newer than client 1784, and no sheet or column name of the
version 1784 server datasheets contains `ShipChange`. The names come from
the client Lua (`panel_dialog_servantlist_all_2.luac`, client 3482): the
confirm box shows `makeDotMoney(ToClient_oceanShipChangeItemFeeMoney())` as
the `needSilver` of `LUA_OCEAN_SHIP_TRADE_ITEM_02`, so the value stored once
before the rows is `fee_money`. `character_key` resolves to the ship's LOC
type 6 name and `item_id` to the matching Ship License on every row.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/greatsea_tables.py`: the
  ship and its license with names and icon, and the fee on every row.
