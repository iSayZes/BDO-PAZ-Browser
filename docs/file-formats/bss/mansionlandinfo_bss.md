# `mansionlandinfo.bss` Format

## Purpose

The manors a player rents by the day: one fixed-size row per manor with
the land and building house keys, the contribution points the land costs,
the manor's region, its area as a sector box, the quest that unlocks the
rental and the daily price. Client 3474 lists Blue Maned Lion's Manor and
the three Land of the Morning Light manors Shimhyangje, Solbaram Neowa
House and Hyeollokdang. The manor contract window
(`panel_window_mansioncontract_all_1.luac`) knows the four land keys as
`_eMansionKey` and reads the contribution cost with
`ToClient_getNeenPointMansion(characterKey)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records               | Row bytes |
| ------ | -------------- | --------------------- | ----- | --------------------- | --------- |
| 6      | 1602 and later | `mansionlandinfo.bss` | 408   | 4 Row                 | 97        |
| 5      | 2644 to 3537   | `mansionlandinfo.bss` | 392   | 4 Row                 | 93        |
| 4      | 2602 to 2637   | `mansionlandinfo.bss` | 344   | 4 Row                 | 81        |
| 3      | 2189 to 2601   | `mansionlandinfo.bss` | 251   | 3 Row                 | 77        |
| 2      | 2171 to 2183   | `mansionlandinfo.bss` | 96    | 1 Row, 1 String Table | 76        |
| 1      | 1737 to 2163   | `mansionlandinfo.bss` | 88    | 1 Row, 1 String Table | 68        |

| Layout | File                  | Known         | Unknown       |
| ------ | --------------------- | ------------- | ------------- |
| 6      | `mansionlandinfo.bss` | 212 B (52.0%) | 196 B (48.0%) |
| 5      | `mansionlandinfo.bss` | 196 B (50.0%) | 196 B (50.0%) |
| 4      | `mansionlandinfo.bss` | 196 B (57.0%) | 148 B (43.0%) |
| 3      | `mansionlandinfo.bss` | 152 B (60.6%) | 99 B (39.4%)  |
| 2      | `mansionlandinfo.bss` | 64 B (66.7%)  | 32 B (33.3%)  |
| 1      | `mansionlandinfo.bss` | 64 B (72.7%)  | 24 B (27.3%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 6 | `42f28c8fdd09`  |
| 3537   | Layout 5 | `42f28c8fdd09`  |
| 3483   | Layout 5 | `42f28c8fdd09`  |
| 3482   | Layout 5 | `42f28c8fdd09`  |
| 3474   | Layout 5 | `42f28c8fdd09`  |
| 3473   | Layout 5 | `42f28c8fdd09`  |
| 3464   | Layout 5 | `42f28c8fdd09`  |
| 3458   | Layout 5 | `42f28c8fdd09`  |
| 3454   | Layout 5 | `42f28c8fdd09`  |
| 3444   | Layout 5 | `42f28c8fdd09`  |
| 3435   | Layout 5 | `42f28c8fdd09`  |
| 3426   | Layout 5 | `42f28c8fdd09`  |
| 3418   | Layout 5 | `42f28c8fdd09`  |
| 3412   | Layout 5 | `42f28c8fdd09`  |
| 3402   | Layout 5 | `42f28c8fdd09`  |
| 3396   | Layout 5 | `42f28c8fdd09`  |
| 3387   | Layout 5 | `42f28c8fdd09`  |
| 3381   | Layout 5 | `42f28c8fdd09`  |
| 3373   | Layout 5 | `42f28c8fdd09`  |
| 3364   | Layout 5 | `42f28c8fdd09`  |
| 3356   | Layout 5 | `42f28c8fdd09`  |
| 3349   | Layout 5 | `42f28c8fdd09`  |
| 3342   | Layout 5 | `42f28c8fdd09`  |
| 3335   | Layout 5 | `42f28c8fdd09`  |
| 3326   | Layout 5 | `42f28c8fdd09`  |
| 3321   | Layout 5 | `42f28c8fdd09`  |
| 3314   | Layout 5 | `42f28c8fdd09`  |
| 3303   | Layout 5 | `42f28c8fdd09`  |
| 3302   | Layout 5 | `42f28c8fdd09`  |
| 3293   | Layout 5 | `42f28c8fdd09`  |
| 3283   | Layout 5 | `42f28c8fdd09`  |
| 3275   | Layout 5 | `42f28c8fdd09`  |
| 3267   | Layout 5 | `42f28c8fdd09`  |
| 3258   | Layout 5 | `42f28c8fdd09`  |
| 3251   | Layout 5 | `42f28c8fdd09`  |
| 3242   | Layout 5 | `42f28c8fdd09`  |
| 3235   | Layout 5 | `42f28c8fdd09`  |
| 3229   | Layout 5 | `42f28c8fdd09`  |
| 3212   | Layout 5 | `42f28c8fdd09`  |
| 3203   | Layout 5 | `42f28c8fdd09`  |
| 3193   | Layout 5 | `42f28c8fdd09`  |
| 3186   | Layout 5 | `42f28c8fdd09`  |
| 3177   | Layout 5 | `42f28c8fdd09`  |
| 3169   | Layout 5 | `42f28c8fdd09`  |
| 3158   | Layout 5 | `42f28c8fdd09`  |
| 3151   | Layout 5 | `42f28c8fdd09`  |
| 3144   | Layout 5 | `42f28c8fdd09`  |
| 3133   | Layout 5 | `42f28c8fdd09`  |
| 3125   | Layout 5 | `42f28c8fdd09`  |
| 3118   | Layout 5 | `42f28c8fdd09`  |
| 3111   | Layout 5 | `42f28c8fdd09`  |
| 3103   | Layout 5 | `42f28c8fdd09`  |
| 3095   | Layout 5 | `42f28c8fdd09`  |
| 3086   | Layout 5 | `42f28c8fdd09`  |
| 3072   | Layout 5 | `42f28c8fdd09`  |
| 3062   | Layout 5 | `42f28c8fdd09`  |
| 3052   | Layout 5 | `42f28c8fdd09`  |
| 3045   | Layout 5 | `42f28c8fdd09`  |
| 3037   | Layout 5 | `42f28c8fdd09`  |
| 3030   | Layout 5 | `42f28c8fdd09`  |
| 3021   | Layout 5 | `42f28c8fdd09`  |
| 3012   | Layout 5 | `42f28c8fdd09`  |
| 3002   | Layout 5 | `42f28c8fdd09`  |
| 2995   | Layout 5 | `42f28c8fdd09`  |
| 2987   | Layout 5 | `42f28c8fdd09`  |
| 2978   | Layout 5 | `42f28c8fdd09`  |
| 2970   | Layout 5 | `42f28c8fdd09`  |
| 2959   | Layout 5 | `42f28c8fdd09`  |
| 2951   | Layout 5 | `42f28c8fdd09`  |
| 2942   | Layout 5 | `42f28c8fdd09`  |
| 2935   | Layout 5 | `42f28c8fdd09`  |
| 2932   | Layout 5 | `42f28c8fdd09`  |
| 2923   | Layout 5 | `42f28c8fdd09`  |
| 2919   | Layout 5 | `42f28c8fdd09`  |
| 2907   | Layout 5 | `42f28c8fdd09`  |
| 2900   | Layout 5 | `42f28c8fdd09`  |
| 2891   | Layout 5 | `42f28c8fdd09`  |
| 2882   | Layout 5 | `42f28c8fdd09`  |
| 2872   | Layout 5 | `42f28c8fdd09`  |
| 2863   | Layout 5 | `42f28c8fdd09`  |
| 2855   | Layout 5 | `42f28c8fdd09`  |
| 2849   | Layout 5 | `42f28c8fdd09`  |
| 2844   | Layout 5 | `42f28c8fdd09`  |
| 2834   | Layout 5 | `42f28c8fdd09`  |
| 2825   | Layout 5 | `42f28c8fdd09`  |
| 2819   | Layout 5 | `42f28c8fdd09`  |
| 2811   | Layout 5 | `42f28c8fdd09`  |
| 2803   | Layout 5 | `42f28c8fdd09`  |
| 2794   | Layout 5 | `42f28c8fdd09`  |
| 2783   | Layout 5 | `42f28c8fdd09`  |
| 2774   | Layout 5 | `42f28c8fdd09`  |
| 2765   | Layout 5 | `42f28c8fdd09`  |
| 2756   | Layout 5 | `42f28c8fdd09`  |
| 2750   | Layout 5 | `42f28c8fdd09`  |
| 2743   | Layout 5 | `42f28c8fdd09`  |
| 2736   | Layout 5 | `42f28c8fdd09`  |
| 2726   | Layout 5 | `42f28c8fdd09`  |
| 2717   | Layout 5 | `42f28c8fdd09`  |
| 2709   | Layout 5 | `42f28c8fdd09`  |
| 2703   | Layout 5 | `42f28c8fdd09`  |
| 2695   | Layout 5 | `42f28c8fdd09`  |
| 2684   | Layout 5 | `42f28c8fdd09`  |
| 2672   | Layout 5 | `42f28c8fdd09`  |
| 2665   | Layout 5 | `42f28c8fdd09`  |
| 2657   | Layout 5 | `42f28c8fdd09`  |
| 2649   | Layout 5 | `42f28c8fdd09`  |
| 2644   | Layout 5 | `42f28c8fdd09`  |
| 2637   | Layout 4 | `42f28c8fdd09`  |
| 2629   | Layout 4 | `42f28c8fdd09`  |
| 2619   | Layout 4 | `42f28c8fdd09`  |
| 2612   | Layout 4 | `42f28c8fdd09`  |
| 2606   | Layout 4 | `42f28c8fdd09`  |
| 2602   | Layout 4 | `42f28c8fdd09`  |
| 2601   | Layout 3 | `42f28c8fdd09`  |
| 2592   | Layout 3 | `42f28c8fdd09`  |
| 2583   | Layout 3 | `42f28c8fdd09`  |
| 2575   | Layout 3 | `42f28c8fdd09`  |
| 2567   | Layout 3 | `42f28c8fdd09`  |
| 2560   | Layout 3 | `42f28c8fdd09`  |
| 2553   | Layout 3 | `42f28c8fdd09`  |
| 2545   | Layout 3 | `42f28c8fdd09`  |
| 2538   | Layout 3 | `42f28c8fdd09`  |
| 2529   | Layout 3 | `42f28c8fdd09`  |
| 2519   | Layout 3 | `42f28c8fdd09`  |
| 2513   | Layout 3 | `42f28c8fdd09`  |
| 2510   | Layout 3 | `42f28c8fdd09`  |
| 2507   | Layout 3 | `42f28c8fdd09`  |
| 2503   | Layout 3 | `42f28c8fdd09`  |
| 2498   | Layout 3 | `42f28c8fdd09`  |
| 2492   | Layout 3 | `42f28c8fdd09`  |
| 2487   | Layout 3 | `42f28c8fdd09`  |
| 2480   | Layout 3 | `42f28c8fdd09`  |
| 2474   | Layout 3 | `42f28c8fdd09`  |
| 2468   | Layout 3 | `42f28c8fdd09`  |
| 2460   | Layout 3 | `42f28c8fdd09`  |
| 2453   | Layout 3 | `42f28c8fdd09`  |
| 2444   | Layout 3 | `42f28c8fdd09`  |
| 2438   | Layout 3 | `42f28c8fdd09`  |
| 2434   | Layout 3 | `42f28c8fdd09`  |
| 2429   | Layout 3 | `42f28c8fdd09`  |
| 2421   | Layout 3 | `42f28c8fdd09`  |
| 2414   | Layout 3 | `42f28c8fdd09`  |
| 2407   | Layout 3 | `42f28c8fdd09`  |
| 2401   | Layout 3 | `42f28c8fdd09`  |
| 2397   | Layout 3 | `42f28c8fdd09`  |
| 2393   | Layout 3 | `42f28c8fdd09`  |
| 2384   | Layout 3 | `42f28c8fdd09`  |
| 2378   | Layout 3 | `42f28c8fdd09`  |
| 2372   | Layout 3 | `42f28c8fdd09`  |
| 2358   | Layout 3 | `42f28c8fdd09`  |
| 2352   | Layout 3 | `42f28c8fdd09`  |
| 2347   | Layout 3 | `42f28c8fdd09`  |
| 2343   | Layout 3 | `42f28c8fdd09`  |
| 2335   | Layout 3 | `42f28c8fdd09`  |
| 2327   | Layout 3 | `42f28c8fdd09`  |
| 2324   | Layout 3 | `42f28c8fdd09`  |
| 2319   | Layout 3 | `42f28c8fdd09`  |
| 2313   | Layout 3 | `42f28c8fdd09`  |
| 2308   | Layout 3 | `42f28c8fdd09`  |
| 2302   | Layout 3 | `42f28c8fdd09`  |
| 2295   | Layout 3 | `42f28c8fdd09`  |
| 2290   | Layout 3 | `42f28c8fdd09`  |
| 2284   | Layout 3 | `42f28c8fdd09`  |
| 2276   | Layout 3 | `42f28c8fdd09`  |
| 2269   | Layout 3 | `42f28c8fdd09`  |
| 2259   | Layout 3 | `42f28c8fdd09`  |
| 2250   | Layout 3 | `42f28c8fdd09`  |
| 2243   | Layout 3 | `42f28c8fdd09`  |
| 2235   | Layout 3 | `42f28c8fdd09`  |
| 2229   | Layout 3 | `42f28c8fdd09`  |
| 2224   | Layout 3 | `42f28c8fdd09`  |
| 2218   | Layout 3 | `42f28c8fdd09`  |
| 2215   | Layout 3 | `42f28c8fdd09`  |
| 2207   | Layout 3 | `42f28c8fdd09`  |
| 2203   | Layout 3 | `42f28c8fdd09`  |
| 2196   | Layout 3 | `42f28c8fdd09`  |
| 2192   | Layout 3 | `42f28c8fdd09`  |
| 2189   | Layout 3 | `42f28c8fdd09`  |
| 2183   | Layout 2 | `42f28c8fdd09`  |
| 2179   | Layout 2 | `42f28c8fdd09`  |
| 2171   | Layout 2 | `42f28c8fdd09`  |
| 2163   | Layout 1 | `42f28c8fdd09`  |
| 2156   | Layout 1 | `42f28c8fdd09`  |
| 2151   | Layout 1 | `42f28c8fdd09`  |
| 2147   | Layout 1 | `42f28c8fdd09`  |
| 2142   | Layout 1 | `42f28c8fdd09`  |
| 2138   | Layout 1 | `42f28c8fdd09`  |
| 2134   | Layout 1 | `42f28c8fdd09`  |
| 2130   | Layout 1 | `42f28c8fdd09`  |
| 2122   | Layout 1 | `42f28c8fdd09`  |
| 2107   | Layout 1 | `42f28c8fdd09`  |
| 2098   | Layout 1 | `42f28c8fdd09`  |
| 2089   | Layout 1 | `42f28c8fdd09`  |
| 2081   | Layout 1 | `42f28c8fdd09`  |
| 2073   | Layout 1 | `42f28c8fdd09`  |
| 2067   | Layout 1 | `42f28c8fdd09`  |
| 2063   | Layout 1 | `42f28c8fdd09`  |
| 2059   | Layout 1 | `42f28c8fdd09`  |
| 2052   | Layout 1 | `42f28c8fdd09`  |
| 2044   | Layout 1 | `42f28c8fdd09`  |
| 2039   | Layout 1 | `42f28c8fdd09`  |
| 2032   | Layout 1 | `42f28c8fdd09`  |
| 2025   | Layout 1 | `42f28c8fdd09`  |
| 2011   | Layout 1 | `42f28c8fdd09`  |
| 2005   | Layout 1 | `42f28c8fdd09`  |
| 2000   | Layout 1 | `42f28c8fdd09`  |
| 1996   | Layout 1 | `42f28c8fdd09`  |
| 1991   | Layout 1 | `42f28c8fdd09`  |
| 1985   | Layout 1 | `42f28c8fdd09`  |
| 1980   | Layout 1 | `42f28c8fdd09`  |
| 1969   | Layout 1 | `42f28c8fdd09`  |
| 1964   | Layout 1 | `42f28c8fdd09`  |
| 1958   | Layout 1 | `42f28c8fdd09`  |
| 1950   | Layout 1 | `42f28c8fdd09`  |
| 1945   | Layout 1 | `42f28c8fdd09`  |
| 1937   | Layout 1 | `42f28c8fdd09`  |
| 1933   | Layout 1 | `42f28c8fdd09`  |
| 1927   | Layout 1 | `42f28c8fdd09`  |
| 1921   | Layout 1 | `42f28c8fdd09`  |
| 1914   | Layout 1 | `42f28c8fdd09`  |
| 1908   | Layout 1 | `42f28c8fdd09`  |
| 1897   | Layout 1 | `42f28c8fdd09`  |
| 1892   | Layout 1 | `42f28c8fdd09`  |
| 1886   | Layout 1 | `42f28c8fdd09`  |
| 1881   | Layout 1 | `42f28c8fdd09`  |
| 1871   | Layout 1 | `42f28c8fdd09`  |
| 1866   | Layout 1 | `42f28c8fdd09`  |
| 1862   | Layout 1 | `42f28c8fdd09`  |
| 1854   | Layout 1 | `42f28c8fdd09`  |
| 1846   | Layout 1 | `42f28c8fdd09`  |
| 1838   | Layout 1 | `42f28c8fdd09`  |
| 1832   | Layout 1 | `42f28c8fdd09`  |
| 1826   | Layout 1 | `42f28c8fdd09`  |
| 1822   | Layout 1 | `42f28c8fdd09`  |
| 1818   | Layout 1 | `42f28c8fdd09`  |
| 1804   | Layout 1 | `42f28c8fdd09`  |
| 1794   | Layout 1 | `42f28c8fdd09`  |
| 1790   | Layout 1 | `42f28c8fdd09`  |
| 1784   | Layout 1 | `42f28c8fdd09`  |
| 1774   | Layout 1 | `42f28c8fdd09`  |
| 1771   | Layout 1 | `42f28c8fdd09`  |
| 1762   | Layout 1 | `42f28c8fdd09`  |
| 1759   | Layout 1 | `42f28c8fdd09`  |
| 1754   | Layout 1 | `42f28c8fdd09`  |
| 1749   | Layout 1 | `42f28c8fdd09`  |
| 1743   | Layout 1 | `42f28c8fdd09`  |
| 1737   | Layout 1 | `42f28c8fdd09`  |
| 1731   | Layout 6 | `42f28c8fdd09`  |
| 1725   | Layout 6 | `42f28c8fdd09`  |
| 1717   | Layout 6 | `42f28c8fdd09`  |
| 1710   | Layout 6 | `42f28c8fdd09`  |
| 1704   | Layout 6 | `42f28c8fdd09`  |
| 1698   | Layout 6 | `42f28c8fdd09`  |
| 1690   | Layout 6 | `42f28c8fdd09`  |
| 1685   | Layout 6 | `42f28c8fdd09`  |
| 1680   | Layout 6 | `42f28c8fdd09`  |
| 1674   | Layout 6 | `42f28c8fdd09`  |
| 1668   | Layout 6 | `42f28c8fdd09`  |
| 1659   | Layout 6 | `42f28c8fdd09`  |
| 1649   | Layout 6 | `42f28c8fdd09`  |
| 1642   | Layout 6 | `42f28c8fdd09`  |
| 1636   | Layout 6 | `42f28c8fdd09`  |
| 1628   | Layout 6 | `42f28c8fdd09`  |
| 1622   | Layout 6 | `42f28c8fdd09`  |
| 1614   | Layout 6 | `42f28c8fdd09`  |
| 1608   | Layout 6 | `42f28c8fdd09`  |
| 1602   | Layout 6 | `42f28c8fdd09`  |
| 1598   | No file  | `42f28c8fdd09`  |
| 1594   | No file  | `42f28c8fdd09`  |
| 1590   | No file  | `42f28c8fdd09`  |
| 1587   | No file  | `42f28c8fdd09`  |
| 1584   | No file  | `42f28c8fdd09`  |
| 1579   | No file  | `42f28c8fdd09`  |
| 1572   | No file  | `42f28c8fdd09`  |
| 1565   | No file  | `42f28c8fdd09`  |
| 1559   | No file  | `42f28c8fdd09`  |
| 1554   | No file  | `42f28c8fdd09`  |
| 1547   | No file  | `42f28c8fdd09`  |
| 1537   | No file  | `42f28c8fdd09`  |
| 1529   | No file  | `42f28c8fdd09`  |
| 1524   | No file  | `42f28c8fdd09`  |
| 1519   | No file  | `42f28c8fdd09`  |
| 1509   | No file  | `42f28c8fdd09`  |
| 1506   | No file  | `42f28c8fdd09`  |
| 1504   | No file  | `42f28c8fdd09`  |
| 1500   | No file  | `42f28c8fdd09`  |
| 1493   | No file  | `42f28c8fdd09`  |
| 1489   | No file  | `42f28c8fdd09`  |
| 1485   | No file  | `42f28c8fdd09`  |
| 1481   | No file  | `42f28c8fdd09`  |
| 1474   | No file  | `42f28c8fdd09`  |
| 1466   | No file  | `42f28c8fdd09`  |
| 1462   | No file  | `42f28c8fdd09`  |
| 1459   | No file  | `42f28c8fdd09`  |
| 1453   | No file  | `42f28c8fdd09`  |
| 1450   | No file  | `42f28c8fdd09`  |
| 1445   | No file  | `42f28c8fdd09`  |
| 1439   | No file  | `42f28c8fdd09`  |
| 1433   | No file  | `42f28c8fdd09`  |
| 1430   | No file  | `42f28c8fdd09`  |
| 1426   | No file  | `42f28c8fdd09`  |
| 1421   | No file  | `42f28c8fdd09`  |
| 1417   | No file  | `42f28c8fdd09`  |
| 1416   | No file  | `42f28c8fdd09`  |
| 1409   | No file  | `42f28c8fdd09`  |
| 1405   | No file  | `42f28c8fdd09`  |
| 1401   | No file  | `42f28c8fdd09`  |
| 1396   | No file  | `42f28c8fdd09`  |
| 1391   | No file  | `42f28c8fdd09`  |
| 1390   | No file  | `42f28c8fdd09`  |
| 1386   | No file  | `42f28c8fdd09`  |
| 1381   | No file  | `42f28c8fdd09`  |
| 1379   | No file  | `42f28c8fdd09`  |
| 1372   | No file  | `42f28c8fdd09`  |
| 1366   | No file  | `42f28c8fdd09`  |
| 1364   | No file  | `42f28c8fdd09`  |
| 1363   | No file  | `42f28c8fdd09`  |
| 1360   | No file  | `42f28c8fdd09`  |
| 1358   | No file  | `42f28c8fdd09`  |
| 1355   | No file  | `42f28c8fdd09`  |
| 1351   | No file  | `42f28c8fdd09`  |
| 1348   | No file  | `42f28c8fdd09`  |
| 1346   | No file  | `42f28c8fdd09`  |
| 1341   | No file  | `42f28c8fdd09`  |
| 1340   | No file  | `42f28c8fdd09`  |
| 1338   | No file  | `42f28c8fdd09`  |
| 1335   | No file  | `42f28c8fdd09`  |
| 1333   | No file  | `42f28c8fdd09`  |
| 1329   | No file  | `42f28c8fdd09`  |
| 1327   | No file  | `42f28c8fdd09`  |
| 1324   | No file  | `42f28c8fdd09`  |
| 1321   | No file  | `42f28c8fdd09`  |
| 1319   | No file  | `42f28c8fdd09`  |
| 1318   | No file  | `42f28c8fdd09`  |
| 1316   | No file  | `42f28c8fdd09`  |
| 1313   | No file  | `42f28c8fdd09`  |
| 1311   | No file  | `42f28c8fdd09`  |
| 1309   | No file  | `42f28c8fdd09`  |
| 1304   | No file  | `42f28c8fdd09`  |
| 1292   | No file  | `42f28c8fdd09`  |
| 1286   | No file  | `42f28c8fdd09`  |
| 1280   | No file  | `42f28c8fdd09`  |
| 1276   | No file  | `42f28c8fdd09`  |
| 1267   | No file  | `42f28c8fdd09`  |
| 1261   | No file  | `42f28c8fdd09`  |
| 1256   | No file  | `42f28c8fdd09`  |
| 1250   | No file  | `42f28c8fdd09`  |
| 1246   | No file  | `42f28c8fdd09`  |
| 1239   | No file  | `42f28c8fdd09`  |
| 1230   | No file  | `42f28c8fdd09`  |
| 1226   | No file  | `42f28c8fdd09`  |
| 1220   | No file  | `42f28c8fdd09`  |
| 1217   | No file  | `42f28c8fdd09`  |
| 1211   | No file  | `42f28c8fdd09`  |
| 1210   | No file  | `42f28c8fdd09`  |
| 1208   | No file  | `42f28c8fdd09`  |
| 1203   | No file  | `42f28c8fdd09`  |
| 1197   | No file  | `42f28c8fdd09`  |
| 1194   | No file  | `42f28c8fdd09`  |
| 1192   | No file  | `42f28c8fdd09`  |
| 1187   | No file  | `42f28c8fdd09`  |
| 1183   | No file  | `42f28c8fdd09`  |
| 1177   | No file  | `42f28c8fdd09`  |
| 1173   | No file  | `42f28c8fdd09`  |
| 1167   | No file  | `42f28c8fdd09`  |
| 1164   | No file  | `42f28c8fdd09`  |
| 1156   | No file  | `42f28c8fdd09`  |
| 1149   | No file  | `42f28c8fdd09`  |
| 1144   | No file  | `42f28c8fdd09`  |
| 1137   | No file  | `42f28c8fdd09`  |
| 1132   | No file  | `42f28c8fdd09`  |
| 1127   | No file  | `42f28c8fdd09`  |
| 1122   | No file  | `42f28c8fdd09`  |
| 1118   | No file  | `42f28c8fdd09`  |
| 1114   | No file  | `42f28c8fdd09`  |
| 1109   | No file  | `42f28c8fdd09`  |
| 1102   | No file  | `42f28c8fdd09`  |
| 1096   | No file  | `42f28c8fdd09`  |
| 1088   | No file  | `42f28c8fdd09`  |
| 1081   | No file  | `42f28c8fdd09`  |
| 1076   | No file  | `42f28c8fdd09`  |
| 1069   | No file  | `42f28c8fdd09`  |
| 1064   | No file  | `42f28c8fdd09`  |
| 1058   | No file  | `42f28c8fdd09`  |
| 1051   | No file  | `42f28c8fdd09`  |
| 1044   | No file  | `42f28c8fdd09`  |
| 1036   | No file  | `42f28c8fdd09`  |
| 1026   | No file  | `42f28c8fdd09`  |
| 1016   | No file  | `42f28c8fdd09`  |
| 1009   | No file  | `42f28c8fdd09`  |
| 1005   | No file  | `42f28c8fdd09`  |
| 1000   | No file  | `42f28c8fdd09`  |
| 998    | No file  | `42f28c8fdd09`  |
| 990    | No file  | `42f28c8fdd09`  |
| 979    | No file  | `42f28c8fdd09`  |
| 972    | No file  | `42f28c8fdd09`  |
| 963    | No file  | `42f28c8fdd09`  |
| 955    | No file  | `42f28c8fdd09`  |
| 946    | No file  | `42f28c8fdd09`  |
| 938    | No file  | `42f28c8fdd09`  |
| 927    | No file  | `42f28c8fdd09`  |
| 911    | No file  | `42f28c8fdd09`  |
| 904    | No file  | `42f28c8fdd09`  |
| 899    | No file  | `42f28c8fdd09`  |
| 894    | No file  | `42f28c8fdd09`  |
| 885    | No file  | `42f28c8fdd09`  |
| 879    | No file  | `42f28c8fdd09`  |
| 872    | No file  | `42f28c8fdd09`  |
| 864    | No file  | `42f28c8fdd09`  |
| 855    | No file  | `42f28c8fdd09`  |
| 853    | No file  | `42f28c8fdd09`  |
| 845    | No file  | `42f28c8fdd09`  |
| 837    | No file  | `42f28c8fdd09`  |
| 829    | No file  | `42f28c8fdd09`  |
| 822    | No file  | `42f28c8fdd09`  |
| 814    | No file  | `42f28c8fdd09`  |
| 805    | No file  | `42f28c8fdd09`  |
| 794    | No file  | `42f28c8fdd09`  |
| 787    | No file  | `42f28c8fdd09`  |
| 780    | No file  | `42f28c8fdd09`  |
| 771    | No file  | `42f28c8fdd09`  |
| 760    | No file  | `42f28c8fdd09`  |
| 748    | No file  | `42f28c8fdd09`  |
| 741    | No file  | `42f28c8fdd09`  |
| 736    | No file  | `42f28c8fdd09`  |
| 731    | No file  | `42f28c8fdd09`  |
| 723    | No file  | `42f28c8fdd09`  |
| 711    | No file  | `42f28c8fdd09`  |
| 707    | No file  | `42f28c8fdd09`  |
| 697    | No file  | `42f28c8fdd09`  |
| 689    | No file  | `42f28c8fdd09`  |
| 683    | No file  | `42f28c8fdd09`  |
| 678    | No file  | `42f28c8fdd09`  |
| 670    | No file  | `42f28c8fdd09`  |
| 661    | No file  | `42f28c8fdd09`  |
| 656    | No file  | `42f28c8fdd09`  |
| 652    | No file  | `42f28c8fdd09`  |
| 643    | No file  | `42f28c8fdd09`  |
| 637    | No file  | `42f28c8fdd09`  |
| 630    | No file  | `42f28c8fdd09`  |
| 627    | No file  | `42f28c8fdd09`  |
| 621    | No file  | `42f28c8fdd09`  |
| 617    | No file  | `42f28c8fdd09`  |
| 615    | No file  | `42f28c8fdd09`  |
| 606    | No file  | `42f28c8fdd09`  |
| 599    | No file  | `42f28c8fdd09`  |
| 592    | No file  | `42f28c8fdd09`  |
| 586    | No file  | `42f28c8fdd09`  |
| 577    | No file  | `42f28c8fdd09`  |
| 569    | No file  | `42f28c8fdd09`  |
| 561    | No file  | `42f28c8fdd09`  |
| 554    | No file  | `42f28c8fdd09`  |
| 542    | No file  | `42f28c8fdd09`  |
| 532    | No file  | `42f28c8fdd09`  |
| 531    | No file  | `42f28c8fdd09`  |
| 526    | No file  | `42f28c8fdd09`  |
| 521    | No file  | `42f28c8fdd09`  |
| 517    | No file  | `42f28c8fdd09`  |
| 510    | No file  | `42f28c8fdd09`  |
| 508    | No file  | `42f28c8fdd09`  |
| 504    | No file  | `42f28c8fdd09`  |
| 497    | No file  | `42f28c8fdd09`  |
| 491    | No file  | `42f28c8fdd09`  |
| 485    | No file  | `42f28c8fdd09`  |
| 478    | No file  | `42f28c8fdd09`  |
| 472    | No file  | `42f28c8fdd09`  |
| 466    | No file  | `42f28c8fdd09`  |
| 457    | No file  | `42f28c8fdd09`  |
| 452    | No file  | `42f28c8fdd09`  |
| 449    | No file  | `42f28c8fdd09`  |
| 435    | No file  | `42f28c8fdd09`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                   |
| ---------------------------- | -------- | -------------------------------------------------------------------------------------- |
| `mansionpartinfo.bss`        | Optional | The installation mode parts of each manor building; see [`mansionpartinfo.bss`](mansionpartinfo_bss.md) |
| `languagedata_en.loc`        | Optional | Manor names (type 6), region names (type 17), quest titles (type 18)                   |

All multi-byte values are little-endian.

## Layout 6

Client 3561 widened `land_character_key` and `building_character_key`, which are
character keys, to u32. The hex in an `unknown_<hex>` name is the offset in
Layout 5.

### File Layout

The PABR frame of `buffsimply.bss` with fixed rows and an empty string
table.

| Offset              | Type          | Field        | Notes                                          |
| ------------------- | ------------- | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]       | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32           | count        | Number of rows; 4 on client 3474               |
| `+0x08`             | Row[count]    | rows         | See Row                                        |
| `rows+0x00`         | String Table  | string_table | See String Table                               |
| `string_table+0x00` | u32           | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32           | zero         | Always 0                                       |

### Row (97 bytes)

| Offset  | Type   | Field                    | Notes                                                                                     |
| ------- | ------ | ------------------------ | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32    | land_character_key       | Row key: the manor land, a [`houseinfo.bss`](houseinfo_bss.md) house and `characterstatic.dbss` character |
| `+0x04` | u32    | building_character_key   | The manor building, a `houseinfo.bss` house; the manor key of `mansionpartinfo.bss`       |
| `+0x08` | u16    | need_point               | Contribution points to rent the manor; `5` on every row (client 3474)                     |
| `+0x0A` | u16    | region_key               | `regioninfo.bss` region of the manor; its LOC type 17 name is the manor's name            |
| `+0x0C` | i32[3] | sector_start             | Lowest sector (x, y, z) of the manor area, 12,800 units a sector                          |
| `+0x18` | i32[3] | sector_end               | Highest sector (x, y, z), inclusive                                                       |
| `+0x24` | i32[3] | unknown_20               | `sector_start` times 3 on every row, see Open Questions                                   |
| `+0x30` | i32[3] | unknown_2c               | `sector_end` times 3 on every row                                                         |
| `+0x3C` | u16    | condition_quest_chain_id | Quest that unlocks the rental: chain (LOC type 18 `str_id1`)                              |
| `+0x3E` | u16    | condition_quest_id       | Quest number in the chain (LOC type 18 `str_id2`)                                         |
| `+0x40` | i64    | day_pay                  | Silver per day of rent, `1,000,000` or `100,000` (client 3474)                            |
| `+0x48` | f32    | unknown_44               | `1000`, `0`, `500`, `0` in row order (client 3474)                                        |
| `+0x4C` | f32    | unknown_48               | `0`, `0`, `0`, `600`                                                                      |
| `+0x50` | f32    | unknown_4c               | `500`, `0`, `500`, `500`                                                                  |
| `+0x54` | u8     | unknown_50               | `1`, `2`, `0`, `3`                                                                        |
| `+0x55` | f32[3] | unknown_51               | A world position (x, y, z) inside the row's sector box on every row                       |

Rows on client 3474 in file order: Shimhyangje (land 3841), Solbaram Neowa
House (3843), Blue Maned Lion's Manor (3814), Hyeollokdang (3847).

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                 |
| ------- | ------------------ | ------------ | ------------------------------------- |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3474          |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries; none in the file |

## Layout 5

`land_character_key` and `building_character_key` are u16.

### Row (93 bytes)

| Offset  | Type   | Field                    | Notes                                                                                     |
| ------- | ------ | ------------------------ | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16    | land_character_key | |
| `+0x02` | u16    | building_character_key | |
| `+0x04` | u16    | need_point | |
| `+0x06` | u16    | region_key | |
| `+0x08` | i32[3] | sector_start | |
| `+0x14` | i32[3] | sector_end | |
| `+0x20` | i32[3] | unknown_20 | |
| `+0x2C` | i32[3] | unknown_2c | |
| `+0x38` | u16    | condition_quest_chain_id | |
| `+0x3A` | u16    | condition_quest_id | |
| `+0x3C` | i64    | day_pay | |
| `+0x44` | f32    | unknown_44 | |
| `+0x48` | f32    | unknown_48 | |
| `+0x4C` | f32    | unknown_4c | |
| `+0x50` | u8     | unknown_50 | |
| `+0x51` | f32[3] | unknown_51 | |

## Layout 4

The Row ends after `unknown_50`, with no `unknown_51`.

### Row (81 bytes)

| Offset  | Type   | Field                    | Notes                                    |
| ------- | ------ | ------------------------ | ---------------------------------------- |
| `+0x00` | u16    | land_character_key       |                                          |
| `+0x02` | u16    | building_character_key   |                                          |
| `+0x04` | u16    | need_point               |                                          |
| `+0x06` | u16    | region_key               |                                          |
| `+0x08` | i32[3] | sector_start             |                                          |
| `+0x14` | i32[3] | sector_end               |                                          |
| `+0x20` | i32[3] | unknown_20               |                                          |
| `+0x2C` | i32[3] | unknown_2c               |                                          |
| `+0x38` | u16    | condition_quest_chain_id |                                          |
| `+0x3A` | u16    | condition_quest_id       |                                          |
| `+0x3C` | i64    | day_pay                  |                                          |
| `+0x44` | f32    | unknown_44               |                                          |
| `+0x48` | f32    | unknown_48               |                                          |
| `+0x4C` | f32    | unknown_4c               |                                          |
| `+0x50` | u8     | unknown_50               |                                          |

## Layout 3

The Row has no `unknown_48`. On client 2519 the file holds Shimhyangje, Solbaram
Neowa House and Blue Maned Lion's Manor.

### Row (77 bytes)

| Offset  | Type   | Field                    | Notes                                    |
| ------- | ------ | ------------------------ | ---------------------------------------- |
| `+0x00` | u16    | land_character_key       |                                          |
| `+0x02` | u16    | building_character_key   |                                          |
| `+0x04` | u16    | need_point               |                                          |
| `+0x06` | u16    | region_key               |                                          |
| `+0x08` | i32[3] | sector_start             |                                          |
| `+0x14` | i32[3] | sector_end               |                                          |
| `+0x20` | i32[3] | unknown_20               |                                          |
| `+0x2C` | i32[3] | unknown_2c               |                                          |
| `+0x38` | u16    | condition_quest_chain_id |                                          |
| `+0x3A` | u16    | condition_quest_id       |                                          |
| `+0x3C` | i64    | day_pay                  |                                          |
| `+0x44` | f32    | unknown_44               | Same values as client 3474 for the 3 rows |
| `+0x48` | f32    | unknown_4c               | Same values as client 3474 for the 3 rows |
| `+0x4C` | u8     | unknown_50               | Same values as client 3474 for the 3 rows |

## Layout 2

The Row ends after `unknown_4c`. The file holds Blue Maned Lion's Manor alone,
with `500` in `unknown_44` and in `unknown_4c`.

### Row (76 bytes)

| Offset  | Type   | Field                    | Notes                                    |
| ------- | ------ | ------------------------ | ---------------------------------------- |
| `+0x00` | u16    | land_character_key       |                                          |
| `+0x02` | u16    | building_character_key   |                                          |
| `+0x04` | u16    | need_point               |                                          |
| `+0x06` | u16    | region_key               |                                          |
| `+0x08` | i32[3] | sector_start             |                                          |
| `+0x14` | i32[3] | sector_end               |                                          |
| `+0x20` | i32[3] | unknown_20               |                                          |
| `+0x2C` | i32[3] | unknown_2c               |                                          |
| `+0x38` | u16    | condition_quest_chain_id |                                          |
| `+0x3A` | u16    | condition_quest_id       |                                          |
| `+0x3C` | i64    | day_pay                  |                                          |
| `+0x44` | f32    | unknown_44               |                                          |
| `+0x48` | f32    | unknown_4c               |                                          |

## Layout 1

The Row ends after `day_pay`. The file holds Blue Maned Lion's Manor alone.

### Row (68 bytes)

| Offset  | Type   | Field                    | Notes                  |
| ------- | ------ | ------------------------ | ---------------------- |
| `+0x00` | u16    | land_character_key       |                        |
| `+0x02` | u16    | building_character_key   |                        |
| `+0x04` | u16    | need_point               |                        |
| `+0x06` | u16    | region_key               |                        |
| `+0x08` | i32[3] | sector_start             |                        |
| `+0x14` | i32[3] | sector_end               |                        |
| `+0x20` | i32[3] | unknown_20               |                        |
| `+0x2C` | i32[3] | unknown_2c               |                        |
| `+0x38` | u16    | condition_quest_chain_id |                        |
| `+0x3A` | u16    | condition_quest_id       |                        |
| `+0x3C` | i64    | day_pay                  |                        |

## Field Names

The `MansionLand_Table` sheet of a private server's `DataSheets.bexcel` on
client 1784 has one row with the columns `LandCharacterKey` (3814),
`BuildingCharacterKey` (3815), `NeedPoint` (5), `Region` (1095),
`SectorStartPosion` (`6, -1, -4`), `SectorEndPosition` (`8, 0, -2`),
`Condition` (`2063,8;`) and `DayPay` (1000000). The one row of client 1784
and the Blue Maned Lion's Manor row of client 3474 hold these values in
this order, 1 of 1 keys on both clients. The game code of client 1784 reads
`DayPay` as an i64. The sheet has no column for `unknown_20` to `unknown_51`.

- `land_character_key`: the four keys are the `_eMansionKey` values of the
  manor contract window (`_hidelOut` 3814, `_simHayngOut` 3841,
  `_neoWhaOut` 3843, `_hyunRokOut` 3847). The window passes the visited
  house's character key to `ToClient_getNeenPointMansion()` and stops on
  `-1`, "house info not found".
- `condition_quest_chain_id`, `condition_quest_id`: the sheet's `Condition`
  pair. Each row's pair is a quest (client 3474): 2063/8 "[Manor] A
  Father's Heart" on Blue Maned Lion's Manor, 8516/1 "[LoML] Ruler of
  Taebaek", 8510/9 "[LoML] Dokkebi's Gift" and 8541/3 "[Traveler] Dawn That
  Banishes Darkness" on the other three.
- `region_key`: 1095, 1214, 1228 and 1431 are named Blue Maned Lion's
  Manor, Shimhyangje, Solbaram Neowa House and Hyeollokdang in LOC type 17.
- `sector_start` and `sector_end`: `unknown_51` of each row lies inside the
  box when divided by 12,800 (Blue Maned Lion's Manor: `97168, -2120,
  -30883`, sector `7, -1, -3`).

## Notes

- The files of clients 1602 to 1731 hold no rows, so they fit every layout and
  Versions lists them under Layout 6.
- Each `building_character_key` is a manor of
  [`mansionpartinfo.bss`](mansionpartinfo_bss.md) (3815, 3842, 3844,
  3848), and both keys of every row are house rows of `houseinfo.bss`.
- The land and the building share one LOC type 6 name per manor.
- The contract window reads the daily price from
  `ToClient_GetMansionPricePerDay()`, which takes no manor key; whether it
  returns `day_pay` of the visited manor is not shown by the Lua.

## Open Questions

### What uses the second sector box?

The game code of client 1784 multiplies the six values of `SectorStartPosion`
and `SectorEndPosition` by 3 and stores them as `unknown_20` and `unknown_2c`:
a box in units of a third of a sector (4,266.67). The product holds on every row
of every checked client. The code gives the box no name, and nothing in the
client Lua reads it.

### What do `unknown_44` to `unknown_51` hold?

Client 3474 has three f32 values, a u8 and three f32 values after `day_pay`,
none of them on client 1784.
The last three are a world position inside the manor's sector box; the u8
is `0` on Blue Maned Lion's Manor and `1` to `3` on the three Land of the
Morning Light manors in the order of their land keys. The first three f32 values
are `0`, `500`, `600` or `1000`. No client Lua getter names them.
