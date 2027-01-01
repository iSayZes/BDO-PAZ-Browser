# `masterlessservantstaticstatus.bss` Format

## Purpose

The Traveler's Horse, the horse a stable keeper lends to a player without a
horse of their own: five rows of an action and its probability, each ending
with the horse's character ID 31560. The client Lua (`panel_dialog_horsewithoutowner_all`)
holds the same ID as `_rentCharacterKeyRaw = 31560` and summons it with
`ToClient_SummonMasterLessHorse`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `masterlessservantstaticstatus.bss` | 100   | 5 Row   | 16        |
| 1      | 1991 to 3537   | `masterlessservantstaticstatus.bss` | 90    | 5 Row   | 14        |

| Layout | File                                | Known          | Unknown    |
| ------ | ----------------------------------- | -------------- | ---------- |
| 2      | `masterlessservantstaticstatus.bss` | 100 B (100.0%) | 0 B (0.0%) |
| 1      | `masterlessservantstaticstatus.bss` | 90 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `6f8f55746cd2`  |
| 3561   | Layout 2 | `6f8f55746cd2`  |
| 3537   | Layout 1 | `6f8f55746cd2`  |
| 3483   | Layout 1 | `6f8f55746cd2`  |
| 3482   | Layout 1 | `6f8f55746cd2`  |
| 3474   | Layout 1 | `6f8f55746cd2`  |
| 3473   | Layout 1 | `6f8f55746cd2`  |
| 3464   | Layout 1 | `6f8f55746cd2`  |
| 3458   | Layout 1 | `6f8f55746cd2`  |
| 3454   | Layout 1 | `6f8f55746cd2`  |
| 3444   | Layout 1 | `6f8f55746cd2`  |
| 3435   | Layout 1 | `6f8f55746cd2`  |
| 3426   | Layout 1 | `6f8f55746cd2`  |
| 3418   | Layout 1 | `6f8f55746cd2`  |
| 3412   | Layout 1 | `6f8f55746cd2`  |
| 3402   | Layout 1 | `6f8f55746cd2`  |
| 3396   | Layout 1 | `6f8f55746cd2`  |
| 3387   | Layout 1 | `6f8f55746cd2`  |
| 3381   | Layout 1 | `6f8f55746cd2`  |
| 3373   | Layout 1 | `6f8f55746cd2`  |
| 3364   | Layout 1 | `6f8f55746cd2`  |
| 3356   | Layout 1 | `6f8f55746cd2`  |
| 3349   | Layout 1 | `6f8f55746cd2`  |
| 3342   | Layout 1 | `6f8f55746cd2`  |
| 3335   | Layout 1 | `6f8f55746cd2`  |
| 3326   | Layout 1 | `6f8f55746cd2`  |
| 3321   | Layout 1 | `6f8f55746cd2`  |
| 3314   | Layout 1 | `6f8f55746cd2`  |
| 3303   | Layout 1 | `6f8f55746cd2`  |
| 3302   | Layout 1 | `6f8f55746cd2`  |
| 3293   | Layout 1 | `6f8f55746cd2`  |
| 3283   | Layout 1 | `6f8f55746cd2`  |
| 3275   | Layout 1 | `6f8f55746cd2`  |
| 3267   | Layout 1 | `6f8f55746cd2`  |
| 3258   | Layout 1 | `6f8f55746cd2`  |
| 3251   | Layout 1 | `6f8f55746cd2`  |
| 3242   | Layout 1 | `6f8f55746cd2`  |
| 3235   | Layout 1 | `6f8f55746cd2`  |
| 3229   | Layout 1 | `6f8f55746cd2`  |
| 3212   | Layout 1 | `6f8f55746cd2`  |
| 3203   | Layout 1 | `6f8f55746cd2`  |
| 3193   | Layout 1 | `6f8f55746cd2`  |
| 3186   | Layout 1 | `6f8f55746cd2`  |
| 3177   | Layout 1 | `6f8f55746cd2`  |
| 3169   | Layout 1 | `6f8f55746cd2`  |
| 3158   | Layout 1 | `6f8f55746cd2`  |
| 3151   | Layout 1 | `6f8f55746cd2`  |
| 3144   | Layout 1 | `6f8f55746cd2`  |
| 3133   | Layout 1 | `6f8f55746cd2`  |
| 3125   | Layout 1 | `6f8f55746cd2`  |
| 3118   | Layout 1 | `6f8f55746cd2`  |
| 3111   | Layout 1 | `6f8f55746cd2`  |
| 3103   | Layout 1 | `6f8f55746cd2`  |
| 3095   | Layout 1 | `6f8f55746cd2`  |
| 3086   | Layout 1 | `6f8f55746cd2`  |
| 3072   | Layout 1 | `6f8f55746cd2`  |
| 3062   | Layout 1 | `6f8f55746cd2`  |
| 3052   | Layout 1 | `6f8f55746cd2`  |
| 3045   | Layout 1 | `6f8f55746cd2`  |
| 3037   | Layout 1 | `6f8f55746cd2`  |
| 3030   | Layout 1 | `6f8f55746cd2`  |
| 3021   | Layout 1 | `6f8f55746cd2`  |
| 3012   | Layout 1 | `6f8f55746cd2`  |
| 3002   | Layout 1 | `6f8f55746cd2`  |
| 2995   | Layout 1 | `6f8f55746cd2`  |
| 2987   | Layout 1 | `6f8f55746cd2`  |
| 2978   | Layout 1 | `6f8f55746cd2`  |
| 2970   | Layout 1 | `6f8f55746cd2`  |
| 2959   | Layout 1 | `6f8f55746cd2`  |
| 2951   | Layout 1 | `6f8f55746cd2`  |
| 2942   | Layout 1 | `6f8f55746cd2`  |
| 2935   | Layout 1 | `6f8f55746cd2`  |
| 2932   | Layout 1 | `6f8f55746cd2`  |
| 2923   | Layout 1 | `6f8f55746cd2`  |
| 2919   | Layout 1 | `6f8f55746cd2`  |
| 2907   | Layout 1 | `6f8f55746cd2`  |
| 2900   | Layout 1 | `6f8f55746cd2`  |
| 2891   | Layout 1 | `6f8f55746cd2`  |
| 2882   | Layout 1 | `6f8f55746cd2`  |
| 2872   | Layout 1 | `6f8f55746cd2`  |
| 2863   | Layout 1 | `6f8f55746cd2`  |
| 2855   | Layout 1 | `6f8f55746cd2`  |
| 2849   | Layout 1 | `6f8f55746cd2`  |
| 2844   | Layout 1 | `6f8f55746cd2`  |
| 2834   | Layout 1 | `6f8f55746cd2`  |
| 2825   | Layout 1 | `6f8f55746cd2`  |
| 2819   | Layout 1 | `6f8f55746cd2`  |
| 2811   | Layout 1 | `6f8f55746cd2`  |
| 2803   | Layout 1 | `6f8f55746cd2`  |
| 2794   | Layout 1 | `6f8f55746cd2`  |
| 2783   | Layout 1 | `6f8f55746cd2`  |
| 2774   | Layout 1 | `6f8f55746cd2`  |
| 2765   | Layout 1 | `6f8f55746cd2`  |
| 2756   | Layout 1 | `6f8f55746cd2`  |
| 2750   | Layout 1 | `6f8f55746cd2`  |
| 2743   | Layout 1 | `6f8f55746cd2`  |
| 2736   | Layout 1 | `6f8f55746cd2`  |
| 2726   | Layout 1 | `6f8f55746cd2`  |
| 2717   | Layout 1 | `6f8f55746cd2`  |
| 2709   | Layout 1 | `6f8f55746cd2`  |
| 2703   | Layout 1 | `6f8f55746cd2`  |
| 2695   | Layout 1 | `6f8f55746cd2`  |
| 2684   | Layout 1 | `6f8f55746cd2`  |
| 2672   | Layout 1 | `6f8f55746cd2`  |
| 2665   | Layout 1 | `6f8f55746cd2`  |
| 2657   | Layout 1 | `6f8f55746cd2`  |
| 2649   | Layout 1 | `6f8f55746cd2`  |
| 2644   | Layout 1 | `6f8f55746cd2`  |
| 2637   | Layout 1 | `6f8f55746cd2`  |
| 2629   | Layout 1 | `6f8f55746cd2`  |
| 2619   | Layout 1 | `6f8f55746cd2`  |
| 2612   | Layout 1 | `6f8f55746cd2`  |
| 2606   | Layout 1 | `6f8f55746cd2`  |
| 2602   | Layout 1 | `6f8f55746cd2`  |
| 2601   | Layout 1 | `6f8f55746cd2`  |
| 2592   | Layout 1 | `6f8f55746cd2`  |
| 2583   | Layout 1 | `6f8f55746cd2`  |
| 2575   | Layout 1 | `6f8f55746cd2`  |
| 2567   | Layout 1 | `6f8f55746cd2`  |
| 2560   | Layout 1 | `6f8f55746cd2`  |
| 2553   | Layout 1 | `6f8f55746cd2`  |
| 2545   | Layout 1 | `6f8f55746cd2`  |
| 2538   | Layout 1 | `6f8f55746cd2`  |
| 2529   | Layout 1 | `6f8f55746cd2`  |
| 2519   | Layout 1 | `6f8f55746cd2`  |
| 2513   | Layout 1 | `6f8f55746cd2`  |
| 2510   | Layout 1 | `6f8f55746cd2`  |
| 2507   | Layout 1 | `6f8f55746cd2`  |
| 2503   | Layout 1 | `6f8f55746cd2`  |
| 2498   | Layout 1 | `6f8f55746cd2`  |
| 2492   | Layout 1 | `6f8f55746cd2`  |
| 2487   | Layout 1 | `6f8f55746cd2`  |
| 2480   | Layout 1 | `6f8f55746cd2`  |
| 2474   | Layout 1 | `6f8f55746cd2`  |
| 2468   | Layout 1 | `6f8f55746cd2`  |
| 2460   | Layout 1 | `6f8f55746cd2`  |
| 2453   | Layout 1 | `6f8f55746cd2`  |
| 2444   | Layout 1 | `6f8f55746cd2`  |
| 2438   | Layout 1 | `6f8f55746cd2`  |
| 2434   | Layout 1 | `6f8f55746cd2`  |
| 2429   | Layout 1 | `6f8f55746cd2`  |
| 2421   | Layout 1 | `6f8f55746cd2`  |
| 2414   | Layout 1 | `6f8f55746cd2`  |
| 2407   | Layout 1 | `6f8f55746cd2`  |
| 2401   | Layout 1 | `6f8f55746cd2`  |
| 2397   | Layout 1 | `6f8f55746cd2`  |
| 2393   | Layout 1 | `6f8f55746cd2`  |
| 2384   | Layout 1 | `6f8f55746cd2`  |
| 2378   | Layout 1 | `6f8f55746cd2`  |
| 2372   | Layout 1 | `6f8f55746cd2`  |
| 2358   | Layout 1 | `6f8f55746cd2`  |
| 2352   | Layout 1 | `6f8f55746cd2`  |
| 2347   | Layout 1 | `6f8f55746cd2`  |
| 2343   | Layout 1 | `6f8f55746cd2`  |
| 2335   | Layout 1 | `6f8f55746cd2`  |
| 2327   | Layout 1 | `6f8f55746cd2`  |
| 2324   | Layout 1 | `6f8f55746cd2`  |
| 2319   | Layout 1 | `6f8f55746cd2`  |
| 2313   | Layout 1 | `6f8f55746cd2`  |
| 2308   | Layout 1 | `6f8f55746cd2`  |
| 2302   | Layout 1 | `6f8f55746cd2`  |
| 2295   | Layout 1 | `6f8f55746cd2`  |
| 2290   | Layout 1 | `6f8f55746cd2`  |
| 2284   | Layout 1 | `6f8f55746cd2`  |
| 2276   | Layout 1 | `6f8f55746cd2`  |
| 2269   | Layout 1 | `6f8f55746cd2`  |
| 2259   | Layout 1 | `6f8f55746cd2`  |
| 2250   | Layout 1 | `6f8f55746cd2`  |
| 2243   | Layout 1 | `6f8f55746cd2`  |
| 2235   | Layout 1 | `6f8f55746cd2`  |
| 2229   | Layout 1 | `6f8f55746cd2`  |
| 2224   | Layout 1 | `6f8f55746cd2`  |
| 2218   | Layout 1 | `6f8f55746cd2`  |
| 2215   | Layout 1 | `6f8f55746cd2`  |
| 2207   | Layout 1 | `6f8f55746cd2`  |
| 2203   | Layout 1 | `6f8f55746cd2`  |
| 2196   | Layout 1 | `6f8f55746cd2`  |
| 2192   | Layout 1 | `6f8f55746cd2`  |
| 2189   | Layout 1 | `6f8f55746cd2`  |
| 2183   | Layout 1 | `6f8f55746cd2`  |
| 2179   | Layout 1 | `6f8f55746cd2`  |
| 2171   | Layout 1 | `6f8f55746cd2`  |
| 2163   | Layout 1 | `6f8f55746cd2`  |
| 2156   | Layout 1 | `6f8f55746cd2`  |
| 2151   | Layout 1 | `6f8f55746cd2`  |
| 2147   | Layout 1 | `6f8f55746cd2`  |
| 2142   | Layout 1 | `6f8f55746cd2`  |
| 2138   | Layout 1 | `6f8f55746cd2`  |
| 2134   | Layout 1 | `6f8f55746cd2`  |
| 2130   | Layout 1 | `6f8f55746cd2`  |
| 2122   | Layout 1 | `6f8f55746cd2`  |
| 2107   | Layout 1 | `6f8f55746cd2`  |
| 2098   | Layout 1 | `6f8f55746cd2`  |
| 2089   | Layout 1 | `6f8f55746cd2`  |
| 2081   | Layout 1 | `6f8f55746cd2`  |
| 2073   | Layout 1 | `6f8f55746cd2`  |
| 2067   | Layout 1 | `6f8f55746cd2`  |
| 2063   | Layout 1 | `6f8f55746cd2`  |
| 2059   | Layout 1 | `6f8f55746cd2`  |
| 2052   | Layout 1 | `6f8f55746cd2`  |
| 2044   | Layout 1 | `6f8f55746cd2`  |
| 2039   | Layout 1 | `6f8f55746cd2`  |
| 2032   | Layout 1 | `6f8f55746cd2`  |
| 2025   | Layout 1 | `6f8f55746cd2`  |
| 2011   | Layout 1 | `6f8f55746cd2`  |
| 2005   | Layout 1 | `6f8f55746cd2`  |
| 2000   | Layout 1 | `6f8f55746cd2`  |
| 1996   | Layout 1 | `6f8f55746cd2`  |
| 1991   | Layout 1 | `6f8f55746cd2`  |
| 1985   | No file  | `6f8f55746cd2`  |
| 1980   | No file  | `6f8f55746cd2`  |
| 1969   | No file  | `6f8f55746cd2`  |
| 1964   | No file  | `6f8f55746cd2`  |
| 1958   | No file  | `6f8f55746cd2`  |
| 1950   | No file  | `6f8f55746cd2`  |
| 1945   | No file  | `6f8f55746cd2`  |
| 1937   | No file  | `6f8f55746cd2`  |
| 1933   | No file  | `6f8f55746cd2`  |
| 1927   | No file  | `6f8f55746cd2`  |
| 1921   | No file  | `6f8f55746cd2`  |
| 1914   | No file  | `6f8f55746cd2`  |
| 1908   | No file  | `6f8f55746cd2`  |
| 1897   | No file  | `6f8f55746cd2`  |
| 1892   | No file  | `6f8f55746cd2`  |
| 1886   | No file  | `6f8f55746cd2`  |
| 1881   | No file  | `6f8f55746cd2`  |
| 1871   | No file  | `6f8f55746cd2`  |
| 1866   | No file  | `6f8f55746cd2`  |
| 1862   | No file  | `6f8f55746cd2`  |
| 1854   | No file  | `6f8f55746cd2`  |
| 1846   | No file  | `6f8f55746cd2`  |
| 1838   | No file  | `6f8f55746cd2`  |
| 1832   | No file  | `6f8f55746cd2`  |
| 1826   | No file  | `6f8f55746cd2`  |
| 1822   | No file  | `6f8f55746cd2`  |
| 1818   | No file  | `6f8f55746cd2`  |
| 1804   | No file  | `6f8f55746cd2`  |
| 1794   | No file  | `6f8f55746cd2`  |
| 1790   | No file  | `6f8f55746cd2`  |
| 1784   | No file  | `6f8f55746cd2`  |
| 1774   | No file  | `6f8f55746cd2`  |
| 1771   | No file  | `6f8f55746cd2`  |
| 1762   | No file  | `6f8f55746cd2`  |
| 1759   | No file  | `6f8f55746cd2`  |
| 1754   | No file  | `6f8f55746cd2`  |
| 1749   | No file  | `6f8f55746cd2`  |
| 1743   | No file  | `6f8f55746cd2`  |
| 1737   | No file  | `6f8f55746cd2`  |
| 1731   | No file  | `6f8f55746cd2`  |
| 1725   | No file  | `6f8f55746cd2`  |
| 1717   | No file  | `6f8f55746cd2`  |
| 1710   | No file  | `6f8f55746cd2`  |
| 1704   | No file  | `6f8f55746cd2`  |
| 1698   | No file  | `6f8f55746cd2`  |
| 1690   | No file  | `6f8f55746cd2`  |
| 1685   | No file  | `6f8f55746cd2`  |
| 1680   | No file  | `6f8f55746cd2`  |
| 1674   | No file  | `6f8f55746cd2`  |
| 1668   | No file  | `6f8f55746cd2`  |
| 1659   | No file  | `6f8f55746cd2`  |
| 1649   | No file  | `6f8f55746cd2`  |
| 1642   | No file  | `6f8f55746cd2`  |
| 1636   | No file  | `6f8f55746cd2`  |
| 1628   | No file  | `6f8f55746cd2`  |
| 1622   | No file  | `6f8f55746cd2`  |
| 1614   | No file  | `6f8f55746cd2`  |
| 1608   | No file  | `6f8f55746cd2`  |
| 1602   | No file  | `6f8f55746cd2`  |
| 1598   | No file  | `6f8f55746cd2`  |
| 1594   | No file  | `6f8f55746cd2`  |
| 1590   | No file  | `6f8f55746cd2`  |
| 1587   | No file  | `6f8f55746cd2`  |
| 1584   | No file  | `6f8f55746cd2`  |
| 1579   | No file  | `6f8f55746cd2`  |
| 1572   | No file  | `6f8f55746cd2`  |
| 1565   | No file  | `6f8f55746cd2`  |
| 1559   | No file  | `6f8f55746cd2`  |
| 1554   | No file  | `6f8f55746cd2`  |
| 1547   | No file  | `6f8f55746cd2`  |
| 1537   | No file  | `6f8f55746cd2`  |
| 1529   | No file  | `6f8f55746cd2`  |
| 1524   | No file  | `6f8f55746cd2`  |
| 1519   | No file  | `6f8f55746cd2`  |
| 1509   | No file  | `6f8f55746cd2`  |
| 1506   | No file  | `6f8f55746cd2`  |
| 1504   | No file  | `6f8f55746cd2`  |
| 1500   | No file  | `6f8f55746cd2`  |
| 1493   | No file  | `6f8f55746cd2`  |
| 1489   | No file  | `6f8f55746cd2`  |
| 1485   | No file  | `6f8f55746cd2`  |
| 1481   | No file  | `6f8f55746cd2`  |
| 1474   | No file  | `6f8f55746cd2`  |
| 1466   | No file  | `6f8f55746cd2`  |
| 1462   | No file  | `6f8f55746cd2`  |
| 1459   | No file  | `6f8f55746cd2`  |
| 1453   | No file  | `6f8f55746cd2`  |
| 1450   | No file  | `6f8f55746cd2`  |
| 1445   | No file  | `6f8f55746cd2`  |
| 1439   | No file  | `6f8f55746cd2`  |
| 1433   | No file  | `6f8f55746cd2`  |
| 1430   | No file  | `6f8f55746cd2`  |
| 1426   | No file  | `6f8f55746cd2`  |
| 1421   | No file  | `6f8f55746cd2`  |
| 1417   | No file  | `6f8f55746cd2`  |
| 1416   | No file  | `6f8f55746cd2`  |
| 1409   | No file  | `6f8f55746cd2`  |
| 1405   | No file  | `6f8f55746cd2`  |
| 1401   | No file  | `6f8f55746cd2`  |
| 1396   | No file  | `6f8f55746cd2`  |
| 1391   | No file  | `6f8f55746cd2`  |
| 1390   | No file  | `6f8f55746cd2`  |
| 1386   | No file  | `6f8f55746cd2`  |
| 1381   | No file  | `6f8f55746cd2`  |
| 1379   | No file  | `6f8f55746cd2`  |
| 1372   | No file  | `6f8f55746cd2`  |
| 1366   | No file  | `6f8f55746cd2`  |
| 1364   | No file  | `6f8f55746cd2`  |
| 1363   | No file  | `6f8f55746cd2`  |
| 1360   | No file  | `6f8f55746cd2`  |
| 1358   | No file  | `6f8f55746cd2`  |
| 1355   | No file  | `6f8f55746cd2`  |
| 1351   | No file  | `6f8f55746cd2`  |
| 1348   | No file  | `6f8f55746cd2`  |
| 1346   | No file  | `6f8f55746cd2`  |
| 1341   | No file  | `6f8f55746cd2`  |
| 1340   | No file  | `6f8f55746cd2`  |
| 1338   | No file  | `6f8f55746cd2`  |
| 1335   | No file  | `6f8f55746cd2`  |
| 1333   | No file  | `6f8f55746cd2`  |
| 1329   | No file  | `6f8f55746cd2`  |
| 1327   | No file  | `6f8f55746cd2`  |
| 1324   | No file  | `6f8f55746cd2`  |
| 1321   | No file  | `6f8f55746cd2`  |
| 1319   | No file  | `6f8f55746cd2`  |
| 1318   | No file  | `6f8f55746cd2`  |
| 1316   | No file  | `6f8f55746cd2`  |
| 1313   | No file  | `6f8f55746cd2`  |
| 1311   | No file  | `6f8f55746cd2`  |
| 1309   | No file  | `6f8f55746cd2`  |
| 1304   | No file  | `6f8f55746cd2`  |
| 1292   | No file  | `6f8f55746cd2`  |
| 1286   | No file  | `6f8f55746cd2`  |
| 1280   | No file  | `6f8f55746cd2`  |
| 1276   | No file  | `6f8f55746cd2`  |
| 1267   | No file  | `6f8f55746cd2`  |
| 1261   | No file  | `6f8f55746cd2`  |
| 1256   | No file  | `6f8f55746cd2`  |
| 1250   | No file  | `6f8f55746cd2`  |
| 1246   | No file  | `6f8f55746cd2`  |
| 1239   | No file  | `6f8f55746cd2`  |
| 1230   | No file  | `6f8f55746cd2`  |
| 1226   | No file  | `6f8f55746cd2`  |
| 1220   | No file  | `6f8f55746cd2`  |
| 1217   | No file  | `6f8f55746cd2`  |
| 1211   | No file  | `6f8f55746cd2`  |
| 1210   | No file  | `6f8f55746cd2`  |
| 1208   | No file  | `6f8f55746cd2`  |
| 1203   | No file  | `6f8f55746cd2`  |
| 1197   | No file  | `6f8f55746cd2`  |
| 1194   | No file  | `6f8f55746cd2`  |
| 1192   | No file  | `6f8f55746cd2`  |
| 1187   | No file  | `6f8f55746cd2`  |
| 1183   | No file  | `6f8f55746cd2`  |
| 1177   | No file  | `6f8f55746cd2`  |
| 1173   | No file  | `6f8f55746cd2`  |
| 1167   | No file  | `6f8f55746cd2`  |
| 1164   | No file  | `6f8f55746cd2`  |
| 1156   | No file  | `6f8f55746cd2`  |
| 1149   | No file  | `6f8f55746cd2`  |
| 1144   | No file  | `6f8f55746cd2`  |
| 1137   | No file  | `6f8f55746cd2`  |
| 1132   | No file  | `6f8f55746cd2`  |
| 1127   | No file  | `6f8f55746cd2`  |
| 1122   | No file  | `6f8f55746cd2`  |
| 1118   | No file  | `6f8f55746cd2`  |
| 1114   | No file  | `6f8f55746cd2`  |
| 1109   | No file  | `6f8f55746cd2`  |
| 1102   | No file  | `6f8f55746cd2`  |
| 1096   | No file  | `6f8f55746cd2`  |
| 1088   | No file  | `6f8f55746cd2`  |
| 1081   | No file  | `6f8f55746cd2`  |
| 1076   | No file  | `6f8f55746cd2`  |
| 1069   | No file  | `6f8f55746cd2`  |
| 1064   | No file  | `6f8f55746cd2`  |
| 1058   | No file  | `6f8f55746cd2`  |
| 1051   | No file  | `6f8f55746cd2`  |
| 1044   | No file  | `6f8f55746cd2`  |
| 1036   | No file  | `6f8f55746cd2`  |
| 1026   | No file  | `6f8f55746cd2`  |
| 1016   | No file  | `6f8f55746cd2`  |
| 1009   | No file  | `6f8f55746cd2`  |
| 1005   | No file  | `6f8f55746cd2`  |
| 1000   | No file  | `6f8f55746cd2`  |
| 998    | No file  | `6f8f55746cd2`  |
| 990    | No file  | `6f8f55746cd2`  |
| 979    | No file  | `6f8f55746cd2`  |
| 972    | No file  | `6f8f55746cd2`  |
| 963    | No file  | `6f8f55746cd2`  |
| 955    | No file  | `6f8f55746cd2`  |
| 946    | No file  | `6f8f55746cd2`  |
| 938    | No file  | `6f8f55746cd2`  |
| 927    | No file  | `6f8f55746cd2`  |
| 911    | No file  | `6f8f55746cd2`  |
| 904    | No file  | `6f8f55746cd2`  |
| 899    | No file  | `6f8f55746cd2`  |
| 894    | No file  | `6f8f55746cd2`  |
| 885    | No file  | `6f8f55746cd2`  |
| 879    | No file  | `6f8f55746cd2`  |
| 872    | No file  | `6f8f55746cd2`  |
| 864    | No file  | `6f8f55746cd2`  |
| 855    | No file  | `6f8f55746cd2`  |
| 853    | No file  | `6f8f55746cd2`  |
| 845    | No file  | `6f8f55746cd2`  |
| 837    | No file  | `6f8f55746cd2`  |
| 829    | No file  | `6f8f55746cd2`  |
| 822    | No file  | `6f8f55746cd2`  |
| 814    | No file  | `6f8f55746cd2`  |
| 805    | No file  | `6f8f55746cd2`  |
| 794    | No file  | `6f8f55746cd2`  |
| 787    | No file  | `6f8f55746cd2`  |
| 780    | No file  | `6f8f55746cd2`  |
| 771    | No file  | `6f8f55746cd2`  |
| 760    | No file  | `6f8f55746cd2`  |
| 748    | No file  | `6f8f55746cd2`  |
| 741    | No file  | `6f8f55746cd2`  |
| 736    | No file  | `6f8f55746cd2`  |
| 731    | No file  | `6f8f55746cd2`  |
| 723    | No file  | `6f8f55746cd2`  |
| 711    | No file  | `6f8f55746cd2`  |
| 707    | No file  | `6f8f55746cd2`  |
| 697    | No file  | `6f8f55746cd2`  |
| 689    | No file  | `6f8f55746cd2`  |
| 683    | No file  | `6f8f55746cd2`  |
| 678    | No file  | `6f8f55746cd2`  |
| 670    | No file  | `6f8f55746cd2`  |
| 661    | No file  | `6f8f55746cd2`  |
| 656    | No file  | `6f8f55746cd2`  |
| 652    | No file  | `6f8f55746cd2`  |
| 643    | No file  | `6f8f55746cd2`  |
| 637    | No file  | `6f8f55746cd2`  |
| 630    | No file  | `6f8f55746cd2`  |
| 627    | No file  | `6f8f55746cd2`  |
| 621    | No file  | `6f8f55746cd2`  |
| 617    | No file  | `6f8f55746cd2`  |
| 615    | No file  | `6f8f55746cd2`  |
| 606    | No file  | `6f8f55746cd2`  |
| 599    | No file  | `6f8f55746cd2`  |
| 592    | No file  | `6f8f55746cd2`  |
| 586    | No file  | `6f8f55746cd2`  |
| 577    | No file  | `6f8f55746cd2`  |
| 569    | No file  | `6f8f55746cd2`  |
| 561    | No file  | `6f8f55746cd2`  |
| 554    | No file  | `6f8f55746cd2`  |
| 542    | No file  | `6f8f55746cd2`  |
| 532    | No file  | `6f8f55746cd2`  |
| 531    | No file  | `6f8f55746cd2`  |
| 526    | No file  | `6f8f55746cd2`  |
| 521    | No file  | `6f8f55746cd2`  |
| 517    | No file  | `6f8f55746cd2`  |
| 510    | No file  | `6f8f55746cd2`  |
| 508    | No file  | `6f8f55746cd2`  |
| 504    | No file  | `6f8f55746cd2`  |
| 497    | No file  | `6f8f55746cd2`  |
| 491    | No file  | `6f8f55746cd2`  |
| 485    | No file  | `6f8f55746cd2`  |
| 478    | No file  | `6f8f55746cd2`  |
| 472    | No file  | `6f8f55746cd2`  |
| 466    | No file  | `6f8f55746cd2`  |
| 457    | No file  | `6f8f55746cd2`  |
| 452    | No file  | `6f8f55746cd2`  |
| 449    | No file  | `6f8f55746cd2`  |
| 435    | No file  | `6f8f55746cd2`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role |
| ---------------------------- | -------- | ---- |
| `languagedata_en.loc`        | Optional | The horse's name (LOC type 6, `str_id1` = `character_id`) |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so a `character_id` without a row shows as plain text instead of a link |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_id`, a character key, to a u32.

### File Layout

| Offset              | Type              | Field              | Notes                              |
| ------------------- | ----------------- | ------------------ | ---------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR`                             |
| `+0x04`             | u32               | record_count       | 5 on client 3474                   |
| `+0x08`             | Row[record_count] | records            | See Row                            |
| `records+0x00`      | String Table      | string_table       | Present but empty                  |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count` |
| `string_table+0x04` | u32               | zero               | `0`                                |

### Row (16 bytes)

| Offset  | Type | Field           | Notes                                                        |
| ------- | ---- | --------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | probability_sum | Running sum of `probability`: 50,000, 150,000, 300,000, 500,000, 1,000,000 (client 3474) |
| `+0x04` | u32  | action_index    | `ActionIndex`, 45 on every row (client 3474)                 |
| `+0x08` | u32  | probability     | `Probability` in millionths: 50,000, 100,000, 150,000, 200,000, 500,000 (client 3474) |
| `+0x0C` | u32  | character_id    | 31560 (Traveler's Horse) on every row                        |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | `0`        |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

`character_id` is a u16.

### Row (14 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | probability_sum |       |
| `+0x04` | u32  | action_index    |       |
| `+0x08` | u32  | probability     |       |
| `+0x0C` | u16  | character_id    |       |

## Field Names

`action_index` and `probability` are columns of the `MasterlessHorse` sheet of a
set of server sheets from about client 2052, equal on all five rows of that
client. `probability_sum` has no column. It adds up the probabilities to
1,000,000, so it reads as the upper bound for one roll that picks a row. The name
is mine.

## Notes

- Client 1784 has no such file, and the version 1784 server datasheets have
  no sheet for it.
- No client Lua reads the numbers: the Traveler's Horse dialog only summons and
  returns character 31560, and its LOC texts (`PANEL_TRAVELHORSE_*`,
  `PANEL_HORSEWITHOUTOWNER_*`) name none of them.
