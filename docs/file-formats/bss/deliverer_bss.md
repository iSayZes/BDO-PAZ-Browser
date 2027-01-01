# `deliverer.bss` Format

## Purpose

The wagons and ships that carry goods between towns for the Transport
window and drive along their routes on the world map: one row per carrier
character with its route number, load, fee, world map model, the names of
up to 20 route waypoints and its `CppEnums.DelivererType`. The world map
Lua (`new_worldmap_actortooltip.luac`) reads the type from a carrier icon
through `FromClient_getDelivererType()` and opens no cargo window for a
`WagonForPerson` or `OfferingCarrier`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes | Records | Row bytes |
| ------ | -------------- | --------------- | ----- | ------- | --------- |
| 3      | 3561 and later | `deliverer.bss` | 7,605 | 27 Row  | 110       |
| 2      | 2429 to 3537   | `deliverer.bss` | 7,497 | 27 Row  | 106       |
| 1      | 805 to 2421    | `deliverer.bss` | 6,718 | 24 Row  | 104       |

| Layout | File            | Known            | Unknown     |
| ------ | --------------- | ---------------- | ----------- |
| 3      | `deliverer.bss` | 7,578 B (99.6%)  | 27 B (0.4%) |
| 2      | `deliverer.bss` | 7,470 B (99.6%)  | 27 B (0.4%) |
| 1      | `deliverer.bss` | 6,718 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `fc7dc4a12b90`  |
| 3561   | Layout 3             | `fc7dc4a12b90`  |
| 3537   | Layout 2             | `fc7dc4a12b90`  |
| 3483   | Layout 2             | `fc7dc4a12b90`  |
| 3482   | Layout 2             | `fc7dc4a12b90`  |
| 3474   | Layout 2             | `fc7dc4a12b90`  |
| 3473   | Layout 2             | `fc7dc4a12b90`  |
| 3464   | Layout 2             | `fc7dc4a12b90`  |
| 3458   | Layout 2             | `fc7dc4a12b90`  |
| 3454   | Layout 2             | `fc7dc4a12b90`  |
| 3444   | Layout 2             | `fc7dc4a12b90`  |
| 3435   | Layout 2             | `fc7dc4a12b90`  |
| 3426   | Layout 2             | `fc7dc4a12b90`  |
| 3418   | Layout 2             | `fc7dc4a12b90`  |
| 3412   | Layout 2             | `fc7dc4a12b90`  |
| 3402   | Layout 2             | `fc7dc4a12b90`  |
| 3396   | Layout 2             | `fc7dc4a12b90`  |
| 3387   | Layout 2             | `fc7dc4a12b90`  |
| 3381   | Layout 2             | `fc7dc4a12b90`  |
| 3373   | Layout 2             | `fc7dc4a12b90`  |
| 3364   | Layout 2             | `fc7dc4a12b90`  |
| 3356   | Layout 2             | `fc7dc4a12b90`  |
| 3349   | Layout 2             | `fc7dc4a12b90`  |
| 3342   | Layout 2             | `fc7dc4a12b90`  |
| 3335   | Layout 2             | `fc7dc4a12b90`  |
| 3326   | Layout 2             | `fc7dc4a12b90`  |
| 3321   | Layout 2             | `fc7dc4a12b90`  |
| 3314   | Layout 2             | `fc7dc4a12b90`  |
| 3303   | Layout 2             | `fc7dc4a12b90`  |
| 3302   | Layout 2             | `fc7dc4a12b90`  |
| 3293   | Layout 2             | `fc7dc4a12b90`  |
| 3283   | Layout 2             | `fc7dc4a12b90`  |
| 3275   | Layout 2             | `fc7dc4a12b90`  |
| 3267   | Layout 2             | `fc7dc4a12b90`  |
| 3258   | Layout 2             | `fc7dc4a12b90`  |
| 3251   | Layout 2             | `fc7dc4a12b90`  |
| 3242   | Layout 2             | `fc7dc4a12b90`  |
| 3235   | Layout 2             | `fc7dc4a12b90`  |
| 3229   | Layout 2             | `fc7dc4a12b90`  |
| 3212   | Layout 2             | `fc7dc4a12b90`  |
| 3203   | Layout 2             | `fc7dc4a12b90`  |
| 3193   | Layout 2             | `fc7dc4a12b90`  |
| 3186   | Layout 2             | `fc7dc4a12b90`  |
| 3177   | Layout 2             | `fc7dc4a12b90`  |
| 3169   | Layout 2             | `fc7dc4a12b90`  |
| 3158   | Layout 2             | `fc7dc4a12b90`  |
| 3151   | Layout 2             | `fc7dc4a12b90`  |
| 3144   | Layout 2             | `fc7dc4a12b90`  |
| 3133   | Layout 2             | `fc7dc4a12b90`  |
| 3125   | Layout 2             | `fc7dc4a12b90`  |
| 3118   | Layout 2             | `fc7dc4a12b90`  |
| 3111   | Layout 2             | `fc7dc4a12b90`  |
| 3103   | Layout 2             | `fc7dc4a12b90`  |
| 3095   | Layout 2             | `fc7dc4a12b90`  |
| 3086   | Layout 2             | `fc7dc4a12b90`  |
| 3072   | Layout 2             | `fc7dc4a12b90`  |
| 3062   | Layout 2             | `fc7dc4a12b90`  |
| 3052   | Layout 2             | `fc7dc4a12b90`  |
| 3045   | Layout 2             | `fc7dc4a12b90`  |
| 3037   | Layout 2             | `fc7dc4a12b90`  |
| 3030   | Layout 2             | `fc7dc4a12b90`  |
| 3021   | Layout 2             | `fc7dc4a12b90`  |
| 3012   | Layout 2             | `fc7dc4a12b90`  |
| 3002   | Layout 2             | `fc7dc4a12b90`  |
| 2995   | Layout 2             | `fc7dc4a12b90`  |
| 2987   | Layout 2             | `fc7dc4a12b90`  |
| 2978   | Layout 2             | `fc7dc4a12b90`  |
| 2970   | Layout 2             | `fc7dc4a12b90`  |
| 2959   | Layout 2             | `fc7dc4a12b90`  |
| 2951   | Layout 2             | `fc7dc4a12b90`  |
| 2942   | Layout 2             | `fc7dc4a12b90`  |
| 2935   | Layout 2             | `fc7dc4a12b90`  |
| 2932   | Layout 2             | `fc7dc4a12b90`  |
| 2923   | Layout 2             | `fc7dc4a12b90`  |
| 2919   | Layout 2             | `fc7dc4a12b90`  |
| 2907   | Layout 2             | `fc7dc4a12b90`  |
| 2900   | Layout 2             | `fc7dc4a12b90`  |
| 2891   | Layout 2             | `fc7dc4a12b90`  |
| 2882   | Layout 2             | `fc7dc4a12b90`  |
| 2872   | Layout 2             | `fc7dc4a12b90`  |
| 2863   | Layout 2             | `fc7dc4a12b90`  |
| 2855   | Layout 2             | `fc7dc4a12b90`  |
| 2849   | Layout 2             | `fc7dc4a12b90`  |
| 2844   | Layout 2             | `fc7dc4a12b90`  |
| 2834   | Layout 2             | `fc7dc4a12b90`  |
| 2825   | Layout 2             | `fc7dc4a12b90`  |
| 2819   | Layout 2             | `fc7dc4a12b90`  |
| 2811   | Layout 2             | `fc7dc4a12b90`  |
| 2803   | Layout 2             | `fc7dc4a12b90`  |
| 2794   | Layout 2             | `fc7dc4a12b90`  |
| 2783   | Layout 2             | `fc7dc4a12b90`  |
| 2774   | Layout 2             | `fc7dc4a12b90`  |
| 2765   | Layout 2             | `fc7dc4a12b90`  |
| 2756   | Layout 2             | `fc7dc4a12b90`  |
| 2750   | Layout 2             | `fc7dc4a12b90`  |
| 2743   | Layout 2             | `fc7dc4a12b90`  |
| 2736   | Layout 2             | `fc7dc4a12b90`  |
| 2726   | Layout 2             | `fc7dc4a12b90`  |
| 2717   | Layout 2             | `fc7dc4a12b90`  |
| 2709   | Layout 2             | `fc7dc4a12b90`  |
| 2703   | Layout 2             | `fc7dc4a12b90`  |
| 2695   | Layout 2             | `fc7dc4a12b90`  |
| 2684   | Layout 2             | `fc7dc4a12b90`  |
| 2672   | Layout 2             | `fc7dc4a12b90`  |
| 2665   | Layout 2             | `fc7dc4a12b90`  |
| 2657   | Layout 2             | `fc7dc4a12b90`  |
| 2649   | Layout 2             | `fc7dc4a12b90`  |
| 2644   | Layout 2             | `fc7dc4a12b90`  |
| 2637   | Layout 2             | `fc7dc4a12b90`  |
| 2629   | Layout 2             | `fc7dc4a12b90`  |
| 2619   | Layout 2             | `fc7dc4a12b90`  |
| 2612   | Layout 2             | `fc7dc4a12b90`  |
| 2606   | Layout 2             | `fc7dc4a12b90`  |
| 2602   | Layout 2             | `fc7dc4a12b90`  |
| 2601   | Layout 2             | `fc7dc4a12b90`  |
| 2592   | Layout 2             | `fc7dc4a12b90`  |
| 2583   | Layout 2             | `fc7dc4a12b90`  |
| 2575   | Layout 2             | `fc7dc4a12b90`  |
| 2567   | Layout 2             | `fc7dc4a12b90`  |
| 2560   | Layout 2             | `fc7dc4a12b90`  |
| 2553   | Layout 2             | `fc7dc4a12b90`  |
| 2545   | Layout 2             | `fc7dc4a12b90`  |
| 2538   | Layout 2             | `fc7dc4a12b90`  |
| 2529   | Layout 2             | `fc7dc4a12b90`  |
| 2519   | Layout 2             | `fc7dc4a12b90`  |
| 2513   | Layout 2             | `fc7dc4a12b90`  |
| 2510   | Layout 2             | `fc7dc4a12b90`  |
| 2507   | Layout 2             | `fc7dc4a12b90`  |
| 2503   | Layout 2             | `fc7dc4a12b90`  |
| 2498   | Layout 2             | `fc7dc4a12b90`  |
| 2492   | Layout 2             | `fc7dc4a12b90`  |
| 2487   | Layout 2             | `fc7dc4a12b90`  |
| 2480   | Layout 2             | `fc7dc4a12b90`  |
| 2474   | Layout 2             | `fc7dc4a12b90`  |
| 2468   | Layout 2             | `fc7dc4a12b90`  |
| 2460   | Layout 2             | `fc7dc4a12b90`  |
| 2453   | Layout 2             | `fc7dc4a12b90`  |
| 2444   | Layout 2             | `fc7dc4a12b90`  |
| 2438   | Layout 2             | `fc7dc4a12b90`  |
| 2434   | Layout 2             | `fc7dc4a12b90`  |
| 2429   | Layout 2             | `fc7dc4a12b90`  |
| 2421   | Layout 1             | `fc7dc4a12b90`  |
| 2414   | Layout 1             | `fc7dc4a12b90`  |
| 2407   | Layout 1             | `fc7dc4a12b90`  |
| 2401   | Layout 1             | `fc7dc4a12b90`  |
| 2397   | Layout 1             | `fc7dc4a12b90`  |
| 2393   | Layout 1             | `fc7dc4a12b90`  |
| 2384   | Layout 1             | `fc7dc4a12b90`  |
| 2378   | Layout 1             | `fc7dc4a12b90`  |
| 2372   | Layout 1             | `fc7dc4a12b90`  |
| 2358   | Layout 1             | `fc7dc4a12b90`  |
| 2352   | Layout 1             | `fc7dc4a12b90`  |
| 2347   | Layout 1             | `fc7dc4a12b90`  |
| 2343   | Layout 1             | `fc7dc4a12b90`  |
| 2335   | Layout 1             | `fc7dc4a12b90`  |
| 2327   | Layout 1             | `fc7dc4a12b90`  |
| 2324   | Layout 1             | `fc7dc4a12b90`  |
| 2319   | Layout 1             | `fc7dc4a12b90`  |
| 2313   | Layout 1             | `fc7dc4a12b90`  |
| 2308   | Layout 1             | `fc7dc4a12b90`  |
| 2302   | Layout 1             | `fc7dc4a12b90`  |
| 2295   | Layout 1             | `fc7dc4a12b90`  |
| 2290   | Layout 1             | `fc7dc4a12b90`  |
| 2284   | Layout 1             | `fc7dc4a12b90`  |
| 2276   | Layout 1             | `fc7dc4a12b90`  |
| 2269   | Layout 1             | `fc7dc4a12b90`  |
| 2259   | Layout 1             | `fc7dc4a12b90`  |
| 2250   | Layout 1             | `fc7dc4a12b90`  |
| 2243   | Layout 1             | `fc7dc4a12b90`  |
| 2235   | Layout 1             | `fc7dc4a12b90`  |
| 2229   | Layout 1             | `fc7dc4a12b90`  |
| 2224   | Layout 1             | `fc7dc4a12b90`  |
| 2218   | Layout 1             | `fc7dc4a12b90`  |
| 2215   | Layout 1             | `fc7dc4a12b90`  |
| 2207   | Layout 1             | `fc7dc4a12b90`  |
| 2203   | Layout 1             | `fc7dc4a12b90`  |
| 2196   | Layout 1             | `fc7dc4a12b90`  |
| 2192   | Layout 1             | `fc7dc4a12b90`  |
| 2189   | Layout 1             | `fc7dc4a12b90`  |
| 2183   | Layout 1             | `fc7dc4a12b90`  |
| 2179   | Layout 1             | `fc7dc4a12b90`  |
| 2171   | Layout 1             | `fc7dc4a12b90`  |
| 2163   | Layout 1             | `fc7dc4a12b90`  |
| 2156   | Layout 1             | `fc7dc4a12b90`  |
| 2151   | Layout 1             | `fc7dc4a12b90`  |
| 2147   | Layout 1             | `fc7dc4a12b90`  |
| 2142   | Layout 1             | `fc7dc4a12b90`  |
| 2138   | Layout 1             | `fc7dc4a12b90`  |
| 2134   | Layout 1             | `fc7dc4a12b90`  |
| 2130   | Layout 1             | `fc7dc4a12b90`  |
| 2122   | Layout 1             | `fc7dc4a12b90`  |
| 2107   | Layout 1             | `fc7dc4a12b90`  |
| 2098   | Layout 1             | `fc7dc4a12b90`  |
| 2089   | Layout 1             | `fc7dc4a12b90`  |
| 2081   | Layout 1             | `fc7dc4a12b90`  |
| 2073   | Layout 1             | `fc7dc4a12b90`  |
| 2067   | Layout 1             | `fc7dc4a12b90`  |
| 2063   | Layout 1             | `fc7dc4a12b90`  |
| 2059   | Layout 1             | `fc7dc4a12b90`  |
| 2052   | Layout 1             | `fc7dc4a12b90`  |
| 2044   | Layout 1             | `fc7dc4a12b90`  |
| 2039   | Layout 1             | `fc7dc4a12b90`  |
| 2032   | Layout 1             | `fc7dc4a12b90`  |
| 2025   | Layout 1             | `fc7dc4a12b90`  |
| 2011   | Layout 1             | `fc7dc4a12b90`  |
| 2005   | Layout 1             | `fc7dc4a12b90`  |
| 2000   | Layout 1             | `fc7dc4a12b90`  |
| 1996   | Layout 1             | `fc7dc4a12b90`  |
| 1991   | Layout 1             | `fc7dc4a12b90`  |
| 1985   | Layout 1             | `fc7dc4a12b90`  |
| 1980   | Layout 1             | `fc7dc4a12b90`  |
| 1969   | Layout 1             | `fc7dc4a12b90`  |
| 1964   | Layout 1             | `fc7dc4a12b90`  |
| 1958   | Layout 1             | `fc7dc4a12b90`  |
| 1950   | Layout 1             | `fc7dc4a12b90`  |
| 1945   | Layout 1             | `fc7dc4a12b90`  |
| 1937   | Layout 1             | `fc7dc4a12b90`  |
| 1933   | Layout 1             | `fc7dc4a12b90`  |
| 1927   | Layout 1             | `fc7dc4a12b90`  |
| 1921   | Layout 1             | `fc7dc4a12b90`  |
| 1914   | Layout 1             | `fc7dc4a12b90`  |
| 1908   | Layout 1             | `fc7dc4a12b90`  |
| 1897   | Layout 1             | `fc7dc4a12b90`  |
| 1892   | Layout 1             | `fc7dc4a12b90`  |
| 1886   | Layout 1             | `fc7dc4a12b90`  |
| 1881   | Layout 1             | `fc7dc4a12b90`  |
| 1871   | Layout 1             | `fc7dc4a12b90`  |
| 1866   | Layout 1             | `fc7dc4a12b90`  |
| 1862   | Layout 1             | `fc7dc4a12b90`  |
| 1854   | Layout 1             | `fc7dc4a12b90`  |
| 1846   | Layout 1             | `fc7dc4a12b90`  |
| 1838   | Layout 1             | `fc7dc4a12b90`  |
| 1832   | Layout 1             | `fc7dc4a12b90`  |
| 1826   | Layout 1             | `fc7dc4a12b90`  |
| 1822   | Layout 1             | `fc7dc4a12b90`  |
| 1818   | Layout 1             | `fc7dc4a12b90`  |
| 1804   | Layout 1             | `fc7dc4a12b90`  |
| 1794   | Layout 1             | `fc7dc4a12b90`  |
| 1790   | Layout 1             | `fc7dc4a12b90`  |
| 1784   | Layout 1             | `fc7dc4a12b90`  |
| 1774   | Layout 1             | `fc7dc4a12b90`  |
| 1771   | Layout 1             | `fc7dc4a12b90`  |
| 1762   | Layout 1             | `fc7dc4a12b90`  |
| 1759   | Layout 1             | `fc7dc4a12b90`  |
| 1754   | Layout 1             | `fc7dc4a12b90`  |
| 1749   | Layout 1             | `fc7dc4a12b90`  |
| 1743   | Layout 1             | `fc7dc4a12b90`  |
| 1737   | Layout 1             | `fc7dc4a12b90`  |
| 1731   | Layout 1             | `fc7dc4a12b90`  |
| 1725   | Layout 1             | `fc7dc4a12b90`  |
| 1717   | Layout 1             | `fc7dc4a12b90`  |
| 1710   | Layout 1             | `fc7dc4a12b90`  |
| 1704   | Layout 1             | `fc7dc4a12b90`  |
| 1698   | Layout 1             | `fc7dc4a12b90`  |
| 1690   | Layout 1             | `fc7dc4a12b90`  |
| 1685   | Layout 1             | `fc7dc4a12b90`  |
| 1680   | Layout 1             | `fc7dc4a12b90`  |
| 1674   | Layout 1             | `fc7dc4a12b90`  |
| 1668   | Layout 1             | `fc7dc4a12b90`  |
| 1659   | Layout 1             | `fc7dc4a12b90`  |
| 1649   | Layout 1             | `fc7dc4a12b90`  |
| 1642   | Layout 1             | `fc7dc4a12b90`  |
| 1636   | Layout 1             | `fc7dc4a12b90`  |
| 1628   | Layout 1             | `fc7dc4a12b90`  |
| 1622   | Layout 1             | `fc7dc4a12b90`  |
| 1614   | Layout 1             | `fc7dc4a12b90`  |
| 1608   | Layout 1             | `fc7dc4a12b90`  |
| 1602   | Layout 1             | `fc7dc4a12b90`  |
| 1598   | Layout 1             | `fc7dc4a12b90`  |
| 1594   | Layout 1             | `fc7dc4a12b90`  |
| 1590   | Layout 1             | `fc7dc4a12b90`  |
| 1587   | Layout 1             | `fc7dc4a12b90`  |
| 1584   | Layout 1             | `fc7dc4a12b90`  |
| 1579   | Layout 1             | `fc7dc4a12b90`  |
| 1572   | Layout 1             | `fc7dc4a12b90`  |
| 1565   | Layout 1             | `fc7dc4a12b90`  |
| 1559   | Layout 1             | `fc7dc4a12b90`  |
| 1554   | Layout 1             | `fc7dc4a12b90`  |
| 1547   | Layout 1             | `fc7dc4a12b90`  |
| 1537   | Layout 1             | `fc7dc4a12b90`  |
| 1529   | Layout 1             | `fc7dc4a12b90`  |
| 1524   | Layout 1             | `fc7dc4a12b90`  |
| 1519   | Layout 1             | `fc7dc4a12b90`  |
| 1509   | Layout 1             | `fc7dc4a12b90`  |
| 1506   | Layout 1             | `fc7dc4a12b90`  |
| 1504   | Layout 1             | `fc7dc4a12b90`  |
| 1500   | Layout 1             | `fc7dc4a12b90`  |
| 1493   | Layout 1             | `fc7dc4a12b90`  |
| 1489   | Layout 1             | `fc7dc4a12b90`  |
| 1485   | Layout 1             | `fc7dc4a12b90`  |
| 1481   | Layout 1             | `fc7dc4a12b90`  |
| 1474   | Layout 1             | `fc7dc4a12b90`  |
| 1466   | Layout 1             | `fc7dc4a12b90`  |
| 1462   | Layout 1             | `fc7dc4a12b90`  |
| 1459   | Layout 1             | `fc7dc4a12b90`  |
| 1453   | Layout 1             | `fc7dc4a12b90`  |
| 1450   | Layout 1             | `fc7dc4a12b90`  |
| 1445   | Layout 1             | `fc7dc4a12b90`  |
| 1439   | Layout 1             | `fc7dc4a12b90`  |
| 1433   | Layout 1             | `fc7dc4a12b90`  |
| 1430   | Layout 1             | `fc7dc4a12b90`  |
| 1426   | Layout 1             | `fc7dc4a12b90`  |
| 1421   | Layout 1             | `fc7dc4a12b90`  |
| 1417   | Layout 1             | `fc7dc4a12b90`  |
| 1416   | Layout 1             | `fc7dc4a12b90`  |
| 1409   | Layout 1             | `fc7dc4a12b90`  |
| 1405   | Layout 1             | `fc7dc4a12b90`  |
| 1401   | Layout 1             | `fc7dc4a12b90`  |
| 1396   | Layout 1             | `fc7dc4a12b90`  |
| 1391   | Layout 1             | `fc7dc4a12b90`  |
| 1390   | Layout 1             | `fc7dc4a12b90`  |
| 1386   | Layout 1             | `fc7dc4a12b90`  |
| 1381   | Layout 1             | `fc7dc4a12b90`  |
| 1379   | Layout 1             | `fc7dc4a12b90`  |
| 1372   | Layout 1             | `fc7dc4a12b90`  |
| 1366   | Layout 1             | `fc7dc4a12b90`  |
| 1364   | Layout 1             | `fc7dc4a12b90`  |
| 1363   | Layout 1             | `fc7dc4a12b90`  |
| 1360   | Layout 1             | `fc7dc4a12b90`  |
| 1358   | Layout 1             | `fc7dc4a12b90`  |
| 1355   | Layout 1             | `fc7dc4a12b90`  |
| 1351   | Layout 1             | `fc7dc4a12b90`  |
| 1348   | Layout 1             | `fc7dc4a12b90`  |
| 1346   | Layout 1             | `fc7dc4a12b90`  |
| 1341   | Layout 1             | `fc7dc4a12b90`  |
| 1340   | Layout 1             | `fc7dc4a12b90`  |
| 1338   | Layout 1             | `fc7dc4a12b90`  |
| 1335   | Layout 1             | `fc7dc4a12b90`  |
| 1333   | Layout 1             | `fc7dc4a12b90`  |
| 1329   | Layout 1             | `fc7dc4a12b90`  |
| 1327   | Layout 1             | `fc7dc4a12b90`  |
| 1324   | Layout 1             | `fc7dc4a12b90`  |
| 1321   | Layout 1             | `fc7dc4a12b90`  |
| 1319   | Layout 1             | `fc7dc4a12b90`  |
| 1318   | Layout 1             | `fc7dc4a12b90`  |
| 1316   | Layout 1             | `fc7dc4a12b90`  |
| 1313   | Layout 1             | `fc7dc4a12b90`  |
| 1311   | Layout 1             | `fc7dc4a12b90`  |
| 1309   | Layout 1             | `fc7dc4a12b90`  |
| 1304   | Layout 1             | `fc7dc4a12b90`  |
| 1292   | Layout 1             | `fc7dc4a12b90`  |
| 1286   | Layout 1             | `fc7dc4a12b90`  |
| 1280   | Layout 1             | `fc7dc4a12b90`  |
| 1276   | Layout 1             | `fc7dc4a12b90`  |
| 1267   | Layout 1             | `fc7dc4a12b90`  |
| 1261   | Layout 1             | `fc7dc4a12b90`  |
| 1256   | Layout 1             | `fc7dc4a12b90`  |
| 1250   | Layout 1             | `fc7dc4a12b90`  |
| 1246   | Layout 1             | `fc7dc4a12b90`  |
| 1239   | Layout 1             | `fc7dc4a12b90`  |
| 1230   | Layout 1             | `fc7dc4a12b90`  |
| 1226   | Layout 1             | `fc7dc4a12b90`  |
| 1220   | Layout 1             | `fc7dc4a12b90`  |
| 1217   | Layout 1             | `fc7dc4a12b90`  |
| 1211   | Layout 1             | `fc7dc4a12b90`  |
| 1210   | Layout 1             | `fc7dc4a12b90`  |
| 1208   | Layout 1             | `fc7dc4a12b90`  |
| 1203   | Layout 1             | `fc7dc4a12b90`  |
| 1197   | Layout 1             | `fc7dc4a12b90`  |
| 1194   | Layout 1             | `fc7dc4a12b90`  |
| 1192   | Layout 1             | `fc7dc4a12b90`  |
| 1187   | Layout 1             | `fc7dc4a12b90`  |
| 1183   | Layout 1             | `fc7dc4a12b90`  |
| 1177   | Layout 1             | `fc7dc4a12b90`  |
| 1173   | Layout 1             | `fc7dc4a12b90`  |
| 1167   | Layout 1             | `fc7dc4a12b90`  |
| 1164   | Layout 1             | `fc7dc4a12b90`  |
| 1156   | Layout 1             | `fc7dc4a12b90`  |
| 1149   | Layout 1             | `fc7dc4a12b90`  |
| 1144   | Layout 1             | `fc7dc4a12b90`  |
| 1137   | Layout 1             | `fc7dc4a12b90`  |
| 1132   | Layout 1             | `fc7dc4a12b90`  |
| 1127   | Layout 1             | `fc7dc4a12b90`  |
| 1122   | Layout 1             | `fc7dc4a12b90`  |
| 1118   | Layout 1             | `fc7dc4a12b90`  |
| 1114   | Layout 1             | `fc7dc4a12b90`  |
| 1109   | Layout 1             | `fc7dc4a12b90`  |
| 1102   | Layout 1             | `fc7dc4a12b90`  |
| 1096   | Layout 1             | `fc7dc4a12b90`  |
| 1088   | Layout 1             | `fc7dc4a12b90`  |
| 1081   | Layout 1             | `fc7dc4a12b90`  |
| 1076   | Layout 1             | `fc7dc4a12b90`  |
| 1069   | Layout 1             | `fc7dc4a12b90`  |
| 1064   | Layout 1             | `fc7dc4a12b90`  |
| 1058   | Layout 1             | `fc7dc4a12b90`  |
| 1051   | Layout 1             | `fc7dc4a12b90`  |
| 1044   | Layout 1             | `fc7dc4a12b90`  |
| 1036   | Layout 1             | `fc7dc4a12b90`  |
| 1026   | Layout 1             | `fc7dc4a12b90`  |
| 1016   | Layout 1             | `fc7dc4a12b90`  |
| 1009   | Layout 1             | `fc7dc4a12b90`  |
| 1005   | Layout 1             | `fc7dc4a12b90`  |
| 1000   | Layout 1             | `fc7dc4a12b90`  |
| 998    | Layout 1             | `fc7dc4a12b90`  |
| 990    | Layout 1             | `fc7dc4a12b90`  |
| 979    | Layout 1             | `fc7dc4a12b90`  |
| 972    | Layout 1             | `fc7dc4a12b90`  |
| 963    | Layout 1             | `fc7dc4a12b90`  |
| 955    | Layout 1             | `fc7dc4a12b90`  |
| 946    | Layout 1             | `fc7dc4a12b90`  |
| 938    | Layout 1             | `fc7dc4a12b90`  |
| 927    | Layout 1             | `fc7dc4a12b90`  |
| 911    | Layout 1             | `fc7dc4a12b90`  |
| 904    | Layout 1             | `fc7dc4a12b90`  |
| 899    | Layout 1             | `fc7dc4a12b90`  |
| 894    | Layout 1             | `fc7dc4a12b90`  |
| 885    | Layout 1             | `fc7dc4a12b90`  |
| 879    | Layout 1             | `fc7dc4a12b90`  |
| 872    | Layout 1             | `fc7dc4a12b90`  |
| 864    | Layout 1             | `fc7dc4a12b90`  |
| 855    | Layout 1             | `fc7dc4a12b90`  |
| 853    | Layout 1             | `fc7dc4a12b90`  |
| 845    | Layout 1             | `fc7dc4a12b90`  |
| 837    | Layout 1             | `fc7dc4a12b90`  |
| 829    | Layout 1             | `fc7dc4a12b90`  |
| 822    | Layout 1             | `fc7dc4a12b90`  |
| 814    | Layout 1             | `fc7dc4a12b90`  |
| 805    | Layout 1             | `fc7dc4a12b90`  |
| 794    | No documented layout | `fc7dc4a12b90`  |
| 787    | No documented layout | `fc7dc4a12b90`  |
| 780    | No documented layout | `fc7dc4a12b90`  |
| 771    | No documented layout | `fc7dc4a12b90`  |
| 760    | No documented layout | `fc7dc4a12b90`  |
| 748    | No documented layout | `fc7dc4a12b90`  |
| 741    | No documented layout | `fc7dc4a12b90`  |
| 736    | No documented layout | `fc7dc4a12b90`  |
| 731    | No documented layout | `fc7dc4a12b90`  |
| 723    | No documented layout | `fc7dc4a12b90`  |
| 711    | No documented layout | `fc7dc4a12b90`  |
| 707    | No documented layout | `fc7dc4a12b90`  |
| 697    | No documented layout | `fc7dc4a12b90`  |
| 689    | No documented layout | `fc7dc4a12b90`  |
| 683    | No documented layout | `fc7dc4a12b90`  |
| 678    | No documented layout | `fc7dc4a12b90`  |
| 670    | No documented layout | `fc7dc4a12b90`  |
| 661    | No documented layout | `fc7dc4a12b90`  |
| 656    | No documented layout | `fc7dc4a12b90`  |
| 652    | No documented layout | `fc7dc4a12b90`  |
| 643    | No documented layout | `fc7dc4a12b90`  |
| 637    | No documented layout | `fc7dc4a12b90`  |
| 630    | No documented layout | `fc7dc4a12b90`  |
| 627    | No documented layout | `fc7dc4a12b90`  |
| 621    | No documented layout | `fc7dc4a12b90`  |
| 617    | No documented layout | `fc7dc4a12b90`  |
| 615    | No documented layout | `fc7dc4a12b90`  |
| 606    | No documented layout | `fc7dc4a12b90`  |
| 599    | No documented layout | `fc7dc4a12b90`  |
| 592    | No documented layout | `fc7dc4a12b90`  |
| 586    | No documented layout | `fc7dc4a12b90`  |
| 577    | No documented layout | `fc7dc4a12b90`  |
| 569    | No documented layout | `fc7dc4a12b90`  |
| 561    | No documented layout | `fc7dc4a12b90`  |
| 554    | No documented layout | `fc7dc4a12b90`  |
| 542    | No documented layout | `fc7dc4a12b90`  |
| 532    | No documented layout | `fc7dc4a12b90`  |
| 531    | No documented layout | `fc7dc4a12b90`  |
| 526    | No documented layout | `fc7dc4a12b90`  |
| 521    | No documented layout | `fc7dc4a12b90`  |
| 517    | No documented layout | `fc7dc4a12b90`  |
| 510    | No documented layout | `fc7dc4a12b90`  |
| 508    | No documented layout | `fc7dc4a12b90`  |
| 504    | No documented layout | `fc7dc4a12b90`  |
| 497    | No documented layout | `fc7dc4a12b90`  |
| 491    | No documented layout | `fc7dc4a12b90`  |
| 485    | No documented layout | `fc7dc4a12b90`  |
| 478    | No documented layout | `fc7dc4a12b90`  |
| 472    | No documented layout | `fc7dc4a12b90`  |
| 466    | No documented layout | `fc7dc4a12b90`  |
| 457    | No documented layout | `fc7dc4a12b90`  |
| 452    | No documented layout | `fc7dc4a12b90`  |
| 449    | No documented layout | `fc7dc4a12b90`  |
| 435    | No documented layout | `fc7dc4a12b90`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                            |
| ---------------------------- | -------- | ------------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a carrier key without a row shows as plain text |
| `languagedata_en.loc`        | Optional | Carrier names, LOC type 6                                                       |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key` and its copy to u32. The hex in an
`unknown_<hex>` name is the offset in Layout 2.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of carriers                            |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (110 bytes)

| Offset  | Type    | Field                 | Notes                                                                                     |
| ------- | ------- | --------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32     | character_key         | Carrier character (LOC type 6 name, `522` Velia Freight Wagon); the rows are in no key order |
| `+0x04` | u32     | character_key_dup     | Equals `character_key` on every row                                                       |
| `+0x08` | u32     | delivery_route        | Route number, `1` to `34` on client 3482; the Altinova (`791`) and O'dyllita (`809`) Freight Wagons share `25` |
| `+0x0C` | u32     | load_age              | `30` on every row of clients 1784 and 3482                                                |
| `+0x10` | i64     | fee                   | `10` on every row of clients 1784 and 3482                                                |
| `+0x18` | u32     | object_file_index     | Index into `strings`: the world map model (`WorldMap/WorldMap_Cart.pam`)                  |
| `+0x1C` | u32[20] | waypoint_name_indexes | Indexes into `strings`: waypoint names along the route (`loopline_1`); an unused slot points at an empty string |
| `+0x6C` | u8      | deliverer_type        | `CppEnums.DelivererType`; see Deliverer Type                                              |
| `+0x6D` | u8      | unknown_69            | `0` on every row of client 3482                                                           |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                   |
| ------- | ------------------ | ------------ | ----------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                                       |
| `+0x04` | pstr[string_count] | strings      | Model paths and waypoint names, UTF-16LE; a string several rows use is stored once |

## Layout 2

`character_key` and `character_key_dup` are u16.

### Row (106 bytes)

| Offset  | Type    | Field                 | Notes                                                                                     |
| ------- | ------- | --------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16     | character_key | |
| `+0x02` | u16     | character_key_dup | |
| `+0x04` | u32     | delivery_route | |
| `+0x08` | u32     | load_age | |
| `+0x0C` | i64     | fee | |
| `+0x14` | u32     | object_file_index | |
| `+0x18` | u32[20] | waypoint_name_indexes | |
| `+0x68` | u8      | deliverer_type | |
| `+0x69` | u8      | unknown_69 | |

## Layout 1

No `deliverer_type` and `unknown_69` at the end of the row. Only the Row
differs from Layout 2.

### Row (104 bytes)

| Offset  | Type    | Field                 | Notes |
| ------- | ------- | --------------------- | ----- |
| `+0x00` | u16     | character_key         |       |
| `+0x02` | u16     | character_key_dup     |       |
| `+0x04` | u32     | delivery_route        |       |
| `+0x08` | u32     | load_age              |       |
| `+0x0C` | i64     | fee                   |       |
| `+0x14` | u32     | object_file_index     |       |
| `+0x18` | u32[20] | waypoint_name_indexes |       |

## Deliverer Type

`CppEnums.DelivererType` of the client 3482 Lua
(`global_define_cpp_enum.luac`). Rows on client 3482 in the last column;
the type follows the model on every row but two `WoodenBoat_small` ships.

| Value | Name            | Models (client 3482)                                  | Rows (client 3482) |
| ----- | --------------- | ----------------------------------------------------- | ------------------ |
| 0     | NotDeliverer    |                                                       | 0                  |
| 1     | Wagon           | `WorldMap_Cart.pam`                                   | 13                 |
| 2     | TransportShip   | `WorldMap_WoodenBoat_small.pam`                       | 2                  |
| 3     | TradingShip     | `WorldMap_SailingShip.pam`, `Worldmap_R0001_ShipM.pam`, `WorldMap_WoodenBoat_small.pam` | 10 |
| 4     | WagonForPerson  |                                                       | 0                  |
| 5     | OfferingCarrier | `WorldMap_Cartgold.pam` (the Velia and Heidel Tribute Wagons) | 2          |

## Field Names

The 2016 `gc::DelivererStaticStatus` holds `_characterKey`,
`_deliveryRoute`, `_loadAge`, `_fee`, `_waypointNameList` (20 strings),
`_waypointList` (resolved, not stored) and `_objectFile`; the file stores
the object file before the waypoint names. The `Carriage_Table` sheet of the
version 1784 server datasheets has the columns `CharacterKey`, `Loadage`,
`Price`, `MoveSpeed`, `Way Index`, `WaypointName0` to `WaypointName19`,
`Waypoint0` to `Waypoint19`, `ObjectName` and `ContentsGroupKey`, 23 rows.
`MoveSpeed`, the waypoint numbers and the contents groups have no field.

| Field                 | Column                      | Same value (client 1784) | Same value (client 3482) |
| --------------------- | --------------------------- | ------------------------ | ------------------------ |
| character_key         | `CharacterKey`              | 20 of 20                 | 21 of 21                 |
| delivery_route        | `Way Index`                 | 20 of 20                 | 21 of 21                 |
| load_age              | `Loadage`                   | 20 of 20                 | 21 of 21                 |
| fee                   | `Price`                     | 20 of 20                 | 21 of 21                 |
| object_file_index     | `ObjectName`                | 20 of 20                 | 21 of 21                 |
| waypoint_name_indexes | `WaypointName0` to `19`     | 20 of 20                 | 20 of 21                 |

The string columns compare the strings the indexes point at, the waypoint
names as one list. On client 3482 the Port Ratt Freight Ship (`729`) has
`LotWay_001` and `LotWay_118` where the sheet has `LotWay_0001` and
`LotWay_0153`. Client 3482 adds six carriers the sheet lacks (`730`, `731`,
`50987`, `59898`, `59902`, `62095`); the sheet's `714` and `9106` are not
in either file.

## Notes

- The waypoint names belong to waypoints of the world map route graph; the
  wagons and ships move between them on the world map.

## Open Questions

### What the Byte After the Type Holds

`unknown_69` is `0` on every row of client 3482 and has no column or Lua
getter. `deliverer_type` and `unknown_69` may be one u16 field.
