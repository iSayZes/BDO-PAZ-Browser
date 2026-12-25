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
| 4      | 3561 and later | `mansionlandinfo.bss` | 408   | 4 Row                 | 97        |
| 3      | 1602 to 3537   | `mansionlandinfo.bss` | 392   | 4 Row                 | 93        |
| 2      | 2189 to 2601   | `mansionlandinfo.bss` | 251   | 3 Row                 | 77        |
| 1      | 1737 to 2163   | `mansionlandinfo.bss` | 88    | 1 Row, 1 String Table | 68        |

| Layout | File                  | Known         | Unknown       |
| ------ | --------------------- | ------------- | ------------- |
| 4      | `mansionlandinfo.bss` | 196 B (48.0%) | 212 B (52.0%) |
| 3      | `mansionlandinfo.bss` | 180 B (45.9%) | 212 B (54.1%) |
| 2      | `mansionlandinfo.bss` | 140 B (55.8%) | 111 B (44.2%) |
| 1      | `mansionlandinfo.bss` | 60 B (68.2%)  | 28 B (31.8%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 4             | `15811b96acb5`  |
| 3537   | Layout 3             | `15811b96acb5`  |
| 3483   | Layout 3             | `15811b96acb5`  |
| 3482   | Layout 3             | `15811b96acb5`  |
| 3474   | Layout 3             | `15811b96acb5`  |
| 3473   | Layout 3             | `15811b96acb5`  |
| 3464   | Layout 3             | `15811b96acb5`  |
| 3458   | Layout 3             | `15811b96acb5`  |
| 3454   | Layout 3             | `15811b96acb5`  |
| 3444   | Layout 3             | `15811b96acb5`  |
| 3435   | Layout 3             | `15811b96acb5`  |
| 3426   | Layout 3             | `15811b96acb5`  |
| 3418   | Layout 3             | `15811b96acb5`  |
| 3412   | Layout 3             | `15811b96acb5`  |
| 3402   | Layout 3             | `15811b96acb5`  |
| 3396   | Layout 3             | `15811b96acb5`  |
| 3387   | Layout 3             | `15811b96acb5`  |
| 3381   | Layout 3             | `15811b96acb5`  |
| 3373   | Layout 3             | `15811b96acb5`  |
| 3364   | Layout 3             | `15811b96acb5`  |
| 3356   | Layout 3             | `15811b96acb5`  |
| 3349   | Layout 3             | `15811b96acb5`  |
| 3342   | Layout 3             | `15811b96acb5`  |
| 3335   | Layout 3             | `15811b96acb5`  |
| 3326   | Layout 3             | `15811b96acb5`  |
| 3321   | Layout 3             | `15811b96acb5`  |
| 3314   | Layout 3             | `15811b96acb5`  |
| 3303   | Layout 3             | `15811b96acb5`  |
| 3302   | Layout 3             | `15811b96acb5`  |
| 3293   | Layout 3             | `15811b96acb5`  |
| 3283   | Layout 3             | `15811b96acb5`  |
| 3275   | Layout 3             | `15811b96acb5`  |
| 3267   | Layout 3             | `15811b96acb5`  |
| 3258   | Layout 3             | `15811b96acb5`  |
| 3251   | Layout 3             | `15811b96acb5`  |
| 3242   | Layout 3             | `15811b96acb5`  |
| 3235   | Layout 3             | `15811b96acb5`  |
| 3229   | Layout 3             | `15811b96acb5`  |
| 3212   | Layout 3             | `15811b96acb5`  |
| 3203   | Layout 3             | `15811b96acb5`  |
| 3193   | Layout 3             | `15811b96acb5`  |
| 3186   | Layout 3             | `15811b96acb5`  |
| 3177   | Layout 3             | `15811b96acb5`  |
| 3169   | Layout 3             | `15811b96acb5`  |
| 3158   | Layout 3             | `15811b96acb5`  |
| 3151   | Layout 3             | `15811b96acb5`  |
| 3144   | Layout 3             | `15811b96acb5`  |
| 3133   | Layout 3             | `15811b96acb5`  |
| 3125   | Layout 3             | `15811b96acb5`  |
| 3118   | Layout 3             | `15811b96acb5`  |
| 3111   | Layout 3             | `15811b96acb5`  |
| 3103   | Layout 3             | `15811b96acb5`  |
| 3095   | Layout 3             | `15811b96acb5`  |
| 3086   | Layout 3             | `15811b96acb5`  |
| 3072   | Layout 3             | `15811b96acb5`  |
| 3062   | Layout 3             | `15811b96acb5`  |
| 3052   | Layout 3             | `15811b96acb5`  |
| 3045   | Layout 3             | `15811b96acb5`  |
| 3037   | Layout 3             | `15811b96acb5`  |
| 3030   | Layout 3             | `15811b96acb5`  |
| 3021   | Layout 3             | `15811b96acb5`  |
| 3012   | Layout 3             | `15811b96acb5`  |
| 3002   | Layout 3             | `15811b96acb5`  |
| 2995   | Layout 3             | `15811b96acb5`  |
| 2987   | Layout 3             | `15811b96acb5`  |
| 2978   | Layout 3             | `15811b96acb5`  |
| 2970   | Layout 3             | `15811b96acb5`  |
| 2959   | Layout 3             | `15811b96acb5`  |
| 2951   | Layout 3             | `15811b96acb5`  |
| 2942   | Layout 3             | `15811b96acb5`  |
| 2935   | Layout 3             | `15811b96acb5`  |
| 2932   | Layout 3             | `15811b96acb5`  |
| 2923   | Layout 3             | `15811b96acb5`  |
| 2919   | Layout 3             | `15811b96acb5`  |
| 2907   | Layout 3             | `15811b96acb5`  |
| 2900   | Layout 3             | `15811b96acb5`  |
| 2891   | Layout 3             | `15811b96acb5`  |
| 2882   | Layout 3             | `15811b96acb5`  |
| 2872   | Layout 3             | `15811b96acb5`  |
| 2863   | Layout 3             | `15811b96acb5`  |
| 2855   | Layout 3             | `15811b96acb5`  |
| 2849   | Layout 3             | `15811b96acb5`  |
| 2844   | Layout 3             | `15811b96acb5`  |
| 2834   | Layout 3             | `15811b96acb5`  |
| 2825   | Layout 3             | `15811b96acb5`  |
| 2819   | Layout 3             | `15811b96acb5`  |
| 2811   | Layout 3             | `15811b96acb5`  |
| 2803   | Layout 3             | `15811b96acb5`  |
| 2794   | Layout 3             | `15811b96acb5`  |
| 2783   | Layout 3             | `15811b96acb5`  |
| 2774   | Layout 3             | `15811b96acb5`  |
| 2765   | Layout 3             | `15811b96acb5`  |
| 2756   | Layout 3             | `15811b96acb5`  |
| 2750   | Layout 3             | `15811b96acb5`  |
| 2743   | Layout 3             | `15811b96acb5`  |
| 2736   | Layout 3             | `15811b96acb5`  |
| 2726   | Layout 3             | `15811b96acb5`  |
| 2717   | Layout 3             | `15811b96acb5`  |
| 2709   | Layout 3             | `15811b96acb5`  |
| 2703   | Layout 3             | `15811b96acb5`  |
| 2695   | Layout 3             | `15811b96acb5`  |
| 2684   | Layout 3             | `15811b96acb5`  |
| 2672   | Layout 3             | `15811b96acb5`  |
| 2665   | Layout 3             | `15811b96acb5`  |
| 2657   | Layout 3             | `15811b96acb5`  |
| 2649   | Layout 3             | `15811b96acb5`  |
| 2644   | Layout 3             | `15811b96acb5`  |
| 2637   | No documented layout | `15811b96acb5`  |
| 2629   | No documented layout | `15811b96acb5`  |
| 2619   | No documented layout | `15811b96acb5`  |
| 2612   | No documented layout | `15811b96acb5`  |
| 2606   | No documented layout | `15811b96acb5`  |
| 2602   | No documented layout | `15811b96acb5`  |
| 2601   | Layout 2             | `15811b96acb5`  |
| 2592   | Layout 2             | `15811b96acb5`  |
| 2583   | Layout 2             | `15811b96acb5`  |
| 2575   | Layout 2             | `15811b96acb5`  |
| 2567   | Layout 2             | `15811b96acb5`  |
| 2560   | Layout 2             | `15811b96acb5`  |
| 2553   | Layout 2             | `15811b96acb5`  |
| 2545   | Layout 2             | `15811b96acb5`  |
| 2538   | Layout 2             | `15811b96acb5`  |
| 2529   | Layout 2             | `15811b96acb5`  |
| 2519   | Layout 2             | `15811b96acb5`  |
| 2513   | Layout 2             | `15811b96acb5`  |
| 2510   | Layout 2             | `15811b96acb5`  |
| 2507   | Layout 2             | `15811b96acb5`  |
| 2503   | Layout 2             | `15811b96acb5`  |
| 2498   | Layout 2             | `15811b96acb5`  |
| 2492   | Layout 2             | `15811b96acb5`  |
| 2487   | Layout 2             | `15811b96acb5`  |
| 2480   | Layout 2             | `15811b96acb5`  |
| 2474   | Layout 2             | `15811b96acb5`  |
| 2468   | Layout 2             | `15811b96acb5`  |
| 2460   | Layout 2             | `15811b96acb5`  |
| 2453   | Layout 2             | `15811b96acb5`  |
| 2444   | Layout 2             | `15811b96acb5`  |
| 2438   | Layout 2             | `15811b96acb5`  |
| 2434   | Layout 2             | `15811b96acb5`  |
| 2429   | Layout 2             | `15811b96acb5`  |
| 2421   | Layout 2             | `15811b96acb5`  |
| 2414   | Layout 2             | `15811b96acb5`  |
| 2407   | Layout 2             | `15811b96acb5`  |
| 2401   | Layout 2             | `15811b96acb5`  |
| 2397   | Layout 2             | `15811b96acb5`  |
| 2393   | Layout 2             | `15811b96acb5`  |
| 2384   | Layout 2             | `15811b96acb5`  |
| 2378   | Layout 2             | `15811b96acb5`  |
| 2372   | Layout 2             | `15811b96acb5`  |
| 2358   | Layout 2             | `15811b96acb5`  |
| 2352   | Layout 2             | `15811b96acb5`  |
| 2347   | Layout 2             | `15811b96acb5`  |
| 2343   | Layout 2             | `15811b96acb5`  |
| 2335   | Layout 2             | `15811b96acb5`  |
| 2327   | Layout 2             | `15811b96acb5`  |
| 2324   | Layout 2             | `15811b96acb5`  |
| 2319   | Layout 2             | `15811b96acb5`  |
| 2313   | Layout 2             | `15811b96acb5`  |
| 2308   | Layout 2             | `15811b96acb5`  |
| 2302   | Layout 2             | `15811b96acb5`  |
| 2295   | Layout 2             | `15811b96acb5`  |
| 2290   | Layout 2             | `15811b96acb5`  |
| 2284   | Layout 2             | `15811b96acb5`  |
| 2276   | Layout 2             | `15811b96acb5`  |
| 2269   | Layout 2             | `15811b96acb5`  |
| 2259   | Layout 2             | `15811b96acb5`  |
| 2250   | Layout 2             | `15811b96acb5`  |
| 2243   | Layout 2             | `15811b96acb5`  |
| 2235   | Layout 2             | `15811b96acb5`  |
| 2229   | Layout 2             | `15811b96acb5`  |
| 2224   | Layout 2             | `15811b96acb5`  |
| 2218   | Layout 2             | `15811b96acb5`  |
| 2215   | Layout 2             | `15811b96acb5`  |
| 2207   | Layout 2             | `15811b96acb5`  |
| 2203   | Layout 2             | `15811b96acb5`  |
| 2196   | Layout 2             | `15811b96acb5`  |
| 2192   | Layout 2             | `15811b96acb5`  |
| 2189   | Layout 2             | `15811b96acb5`  |
| 2183   | No documented layout | `15811b96acb5`  |
| 2179   | No documented layout | `15811b96acb5`  |
| 2171   | No documented layout | `15811b96acb5`  |
| 2163   | Layout 1             | `15811b96acb5`  |
| 2156   | Layout 1             | `15811b96acb5`  |
| 2151   | Layout 1             | `15811b96acb5`  |
| 2147   | Layout 1             | `15811b96acb5`  |
| 2142   | Layout 1             | `15811b96acb5`  |
| 2138   | Layout 1             | `15811b96acb5`  |
| 2134   | Layout 1             | `15811b96acb5`  |
| 2130   | Layout 1             | `15811b96acb5`  |
| 2122   | Layout 1             | `15811b96acb5`  |
| 2107   | Layout 1             | `15811b96acb5`  |
| 2098   | Layout 1             | `15811b96acb5`  |
| 2089   | Layout 1             | `15811b96acb5`  |
| 2081   | Layout 1             | `15811b96acb5`  |
| 2073   | Layout 1             | `15811b96acb5`  |
| 2067   | Layout 1             | `15811b96acb5`  |
| 2063   | Layout 1             | `15811b96acb5`  |
| 2059   | Layout 1             | `15811b96acb5`  |
| 2052   | Layout 1             | `15811b96acb5`  |
| 2044   | Layout 1             | `15811b96acb5`  |
| 2039   | Layout 1             | `15811b96acb5`  |
| 2032   | Layout 1             | `15811b96acb5`  |
| 2025   | Layout 1             | `15811b96acb5`  |
| 2011   | Layout 1             | `15811b96acb5`  |
| 2005   | Layout 1             | `15811b96acb5`  |
| 2000   | Layout 1             | `15811b96acb5`  |
| 1996   | Layout 1             | `15811b96acb5`  |
| 1991   | Layout 1             | `15811b96acb5`  |
| 1985   | Layout 1             | `15811b96acb5`  |
| 1980   | Layout 1             | `15811b96acb5`  |
| 1969   | Layout 1             | `15811b96acb5`  |
| 1964   | Layout 1             | `15811b96acb5`  |
| 1958   | Layout 1             | `15811b96acb5`  |
| 1950   | Layout 1             | `15811b96acb5`  |
| 1945   | Layout 1             | `15811b96acb5`  |
| 1937   | Layout 1             | `15811b96acb5`  |
| 1933   | Layout 1             | `15811b96acb5`  |
| 1927   | Layout 1             | `15811b96acb5`  |
| 1921   | Layout 1             | `15811b96acb5`  |
| 1914   | Layout 1             | `15811b96acb5`  |
| 1908   | Layout 1             | `15811b96acb5`  |
| 1897   | Layout 1             | `15811b96acb5`  |
| 1892   | Layout 1             | `15811b96acb5`  |
| 1886   | Layout 1             | `15811b96acb5`  |
| 1881   | Layout 1             | `15811b96acb5`  |
| 1871   | Layout 1             | `15811b96acb5`  |
| 1866   | Layout 1             | `15811b96acb5`  |
| 1862   | Layout 1             | `15811b96acb5`  |
| 1854   | Layout 1             | `15811b96acb5`  |
| 1846   | Layout 1             | `15811b96acb5`  |
| 1838   | Layout 1             | `15811b96acb5`  |
| 1832   | Layout 1             | `15811b96acb5`  |
| 1826   | Layout 1             | `15811b96acb5`  |
| 1822   | Layout 1             | `15811b96acb5`  |
| 1818   | Layout 1             | `15811b96acb5`  |
| 1804   | Layout 1             | `15811b96acb5`  |
| 1794   | Layout 1             | `15811b96acb5`  |
| 1790   | Layout 1             | `15811b96acb5`  |
| 1784   | Layout 1             | `15811b96acb5`  |
| 1774   | Layout 1             | `15811b96acb5`  |
| 1771   | Layout 1             | `15811b96acb5`  |
| 1762   | Layout 1             | `15811b96acb5`  |
| 1759   | Layout 1             | `15811b96acb5`  |
| 1754   | Layout 1             | `15811b96acb5`  |
| 1749   | Layout 1             | `15811b96acb5`  |
| 1743   | Layout 1             | `15811b96acb5`  |
| 1737   | Layout 1             | `15811b96acb5`  |
| 1731   | Layout 3             | `15811b96acb5`  |
| 1725   | Layout 3             | `15811b96acb5`  |
| 1717   | Layout 3             | `15811b96acb5`  |
| 1710   | Layout 3             | `15811b96acb5`  |
| 1704   | Layout 3             | `15811b96acb5`  |
| 1698   | Layout 3             | `15811b96acb5`  |
| 1690   | Layout 3             | `15811b96acb5`  |
| 1685   | Layout 3             | `15811b96acb5`  |
| 1680   | Layout 3             | `15811b96acb5`  |
| 1674   | Layout 3             | `15811b96acb5`  |
| 1668   | Layout 3             | `15811b96acb5`  |
| 1659   | Layout 3             | `15811b96acb5`  |
| 1649   | Layout 3             | `15811b96acb5`  |
| 1642   | Layout 3             | `15811b96acb5`  |
| 1636   | Layout 3             | `15811b96acb5`  |
| 1628   | Layout 3             | `15811b96acb5`  |
| 1622   | Layout 3             | `15811b96acb5`  |
| 1614   | Layout 3             | `15811b96acb5`  |
| 1608   | Layout 3             | `15811b96acb5`  |
| 1602   | Layout 3             | `15811b96acb5`  |
| 1598   | No file              | `15811b96acb5`  |
| 1594   | No file              | `15811b96acb5`  |
| 1590   | No file              | `15811b96acb5`  |
| 1587   | No file              | `15811b96acb5`  |
| 1584   | No file              | `15811b96acb5`  |
| 1579   | No file              | `15811b96acb5`  |
| 1572   | No file              | `15811b96acb5`  |
| 1565   | No file              | `15811b96acb5`  |
| 1559   | No file              | `15811b96acb5`  |
| 1554   | No file              | `15811b96acb5`  |
| 1547   | No file              | `15811b96acb5`  |
| 1537   | No file              | `15811b96acb5`  |
| 1529   | No file              | `15811b96acb5`  |
| 1524   | No file              | `15811b96acb5`  |
| 1519   | No file              | `15811b96acb5`  |
| 1509   | No file              | `15811b96acb5`  |
| 1506   | No file              | `15811b96acb5`  |
| 1504   | No file              | `15811b96acb5`  |
| 1500   | No file              | `15811b96acb5`  |
| 1493   | No file              | `15811b96acb5`  |
| 1489   | No file              | `15811b96acb5`  |
| 1485   | No file              | `15811b96acb5`  |
| 1481   | No file              | `15811b96acb5`  |
| 1474   | No file              | `15811b96acb5`  |
| 1466   | No file              | `15811b96acb5`  |
| 1462   | No file              | `15811b96acb5`  |
| 1459   | No file              | `15811b96acb5`  |
| 1453   | No file              | `15811b96acb5`  |
| 1450   | No file              | `15811b96acb5`  |
| 1445   | No file              | `15811b96acb5`  |
| 1439   | No file              | `15811b96acb5`  |
| 1433   | No file              | `15811b96acb5`  |
| 1430   | No file              | `15811b96acb5`  |
| 1426   | No file              | `15811b96acb5`  |
| 1421   | No file              | `15811b96acb5`  |
| 1417   | No file              | `15811b96acb5`  |
| 1416   | No file              | `15811b96acb5`  |
| 1409   | No file              | `15811b96acb5`  |
| 1405   | No file              | `15811b96acb5`  |
| 1401   | No file              | `15811b96acb5`  |
| 1396   | No file              | `15811b96acb5`  |
| 1391   | No file              | `15811b96acb5`  |
| 1390   | No file              | `15811b96acb5`  |
| 1386   | No file              | `15811b96acb5`  |
| 1381   | No file              | `15811b96acb5`  |
| 1379   | No file              | `15811b96acb5`  |
| 1372   | No file              | `15811b96acb5`  |
| 1366   | No file              | `15811b96acb5`  |
| 1364   | No file              | `15811b96acb5`  |
| 1363   | No file              | `15811b96acb5`  |
| 1360   | No file              | `15811b96acb5`  |
| 1358   | No file              | `15811b96acb5`  |
| 1355   | No file              | `15811b96acb5`  |
| 1351   | No file              | `15811b96acb5`  |
| 1348   | No file              | `15811b96acb5`  |
| 1346   | No file              | `15811b96acb5`  |
| 1341   | No file              | `15811b96acb5`  |
| 1340   | No file              | `15811b96acb5`  |
| 1338   | No file              | `15811b96acb5`  |
| 1335   | No file              | `15811b96acb5`  |
| 1333   | No file              | `15811b96acb5`  |
| 1329   | No file              | `15811b96acb5`  |
| 1327   | No file              | `15811b96acb5`  |
| 1324   | No file              | `15811b96acb5`  |
| 1321   | No file              | `15811b96acb5`  |
| 1319   | No file              | `15811b96acb5`  |
| 1318   | No file              | `15811b96acb5`  |
| 1316   | No file              | `15811b96acb5`  |
| 1313   | No file              | `15811b96acb5`  |
| 1311   | No file              | `15811b96acb5`  |
| 1309   | No file              | `15811b96acb5`  |
| 1304   | No file              | `15811b96acb5`  |
| 1292   | No file              | `15811b96acb5`  |
| 1286   | No file              | `15811b96acb5`  |
| 1280   | No file              | `15811b96acb5`  |
| 1276   | No file              | `15811b96acb5`  |
| 1267   | No file              | `15811b96acb5`  |
| 1261   | No file              | `15811b96acb5`  |
| 1256   | No file              | `15811b96acb5`  |
| 1250   | No file              | `15811b96acb5`  |
| 1246   | No file              | `15811b96acb5`  |
| 1239   | No file              | `15811b96acb5`  |
| 1230   | No file              | `15811b96acb5`  |
| 1226   | No file              | `15811b96acb5`  |
| 1220   | No file              | `15811b96acb5`  |
| 1217   | No file              | `15811b96acb5`  |
| 1211   | No file              | `15811b96acb5`  |
| 1210   | No file              | `15811b96acb5`  |
| 1208   | No file              | `15811b96acb5`  |
| 1203   | No file              | `15811b96acb5`  |
| 1197   | No file              | `15811b96acb5`  |
| 1194   | No file              | `15811b96acb5`  |
| 1192   | No file              | `15811b96acb5`  |
| 1187   | No file              | `15811b96acb5`  |
| 1183   | No file              | `15811b96acb5`  |
| 1177   | No file              | `15811b96acb5`  |
| 1173   | No file              | `15811b96acb5`  |
| 1167   | No file              | `15811b96acb5`  |
| 1164   | No file              | `15811b96acb5`  |
| 1156   | No file              | `15811b96acb5`  |
| 1149   | No file              | `15811b96acb5`  |
| 1144   | No file              | `15811b96acb5`  |
| 1137   | No file              | `15811b96acb5`  |
| 1132   | No file              | `15811b96acb5`  |
| 1127   | No file              | `15811b96acb5`  |
| 1122   | No file              | `15811b96acb5`  |
| 1118   | No file              | `15811b96acb5`  |
| 1114   | No file              | `15811b96acb5`  |
| 1109   | No file              | `15811b96acb5`  |
| 1102   | No file              | `15811b96acb5`  |
| 1096   | No file              | `15811b96acb5`  |
| 1088   | No file              | `15811b96acb5`  |
| 1081   | No file              | `15811b96acb5`  |
| 1076   | No file              | `15811b96acb5`  |
| 1069   | No file              | `15811b96acb5`  |
| 1064   | No file              | `15811b96acb5`  |
| 1058   | No file              | `15811b96acb5`  |
| 1051   | No file              | `15811b96acb5`  |
| 1044   | No file              | `15811b96acb5`  |
| 1036   | No file              | `15811b96acb5`  |
| 1026   | No file              | `15811b96acb5`  |
| 1016   | No file              | `15811b96acb5`  |
| 1009   | No file              | `15811b96acb5`  |
| 1005   | No file              | `15811b96acb5`  |
| 1000   | No file              | `15811b96acb5`  |
| 998    | No file              | `15811b96acb5`  |
| 990    | No file              | `15811b96acb5`  |
| 979    | No file              | `15811b96acb5`  |
| 972    | No file              | `15811b96acb5`  |
| 963    | No file              | `15811b96acb5`  |
| 955    | No file              | `15811b96acb5`  |
| 946    | No file              | `15811b96acb5`  |
| 938    | No file              | `15811b96acb5`  |
| 927    | No file              | `15811b96acb5`  |
| 911    | No file              | `15811b96acb5`  |
| 904    | No file              | `15811b96acb5`  |
| 899    | No file              | `15811b96acb5`  |
| 894    | No file              | `15811b96acb5`  |
| 885    | No file              | `15811b96acb5`  |
| 879    | No file              | `15811b96acb5`  |
| 872    | No file              | `15811b96acb5`  |
| 864    | No file              | `15811b96acb5`  |
| 855    | No file              | `15811b96acb5`  |
| 853    | No file              | `15811b96acb5`  |
| 845    | No file              | `15811b96acb5`  |
| 837    | No file              | `15811b96acb5`  |
| 829    | No file              | `15811b96acb5`  |
| 822    | No file              | `15811b96acb5`  |
| 814    | No file              | `15811b96acb5`  |
| 805    | No file              | `15811b96acb5`  |
| 794    | No file              | `15811b96acb5`  |
| 787    | No file              | `15811b96acb5`  |
| 780    | No file              | `15811b96acb5`  |
| 771    | No file              | `15811b96acb5`  |
| 760    | No file              | `15811b96acb5`  |
| 748    | No file              | `15811b96acb5`  |
| 741    | No file              | `15811b96acb5`  |
| 736    | No file              | `15811b96acb5`  |
| 731    | No file              | `15811b96acb5`  |
| 723    | No file              | `15811b96acb5`  |
| 711    | No file              | `15811b96acb5`  |
| 707    | No file              | `15811b96acb5`  |
| 697    | No file              | `15811b96acb5`  |
| 689    | No file              | `15811b96acb5`  |
| 683    | No file              | `15811b96acb5`  |
| 678    | No file              | `15811b96acb5`  |
| 670    | No file              | `15811b96acb5`  |
| 661    | No file              | `15811b96acb5`  |
| 656    | No file              | `15811b96acb5`  |
| 652    | No file              | `15811b96acb5`  |
| 643    | No file              | `15811b96acb5`  |
| 637    | No file              | `15811b96acb5`  |
| 630    | No file              | `15811b96acb5`  |
| 627    | No file              | `15811b96acb5`  |
| 621    | No file              | `15811b96acb5`  |
| 617    | No file              | `15811b96acb5`  |
| 615    | No file              | `15811b96acb5`  |
| 606    | No file              | `15811b96acb5`  |
| 599    | No file              | `15811b96acb5`  |
| 592    | No file              | `15811b96acb5`  |
| 586    | No file              | `15811b96acb5`  |
| 577    | No file              | `15811b96acb5`  |
| 569    | No file              | `15811b96acb5`  |
| 561    | No file              | `15811b96acb5`  |
| 554    | No file              | `15811b96acb5`  |
| 542    | No file              | `15811b96acb5`  |
| 532    | No file              | `15811b96acb5`  |
| 531    | No file              | `15811b96acb5`  |
| 526    | No file              | `15811b96acb5`  |
| 521    | No file              | `15811b96acb5`  |
| 517    | No file              | `15811b96acb5`  |
| 510    | No file              | `15811b96acb5`  |
| 508    | No file              | `15811b96acb5`  |
| 504    | No file              | `15811b96acb5`  |
| 497    | No file              | `15811b96acb5`  |
| 491    | No file              | `15811b96acb5`  |
| 485    | No file              | `15811b96acb5`  |
| 478    | No file              | `15811b96acb5`  |
| 472    | No file              | `15811b96acb5`  |
| 466    | No file              | `15811b96acb5`  |
| 457    | No file              | `15811b96acb5`  |
| 452    | No file              | `15811b96acb5`  |
| 449    | No file              | `15811b96acb5`  |
| 435    | No file              | `15811b96acb5`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                   |
| ---------------------------- | -------- | -------------------------------------------------------------------------------------- |
| `mansionpartinfo.bss`        | Optional | The installation mode parts of each manor building; see [`mansionpartinfo.bss`](mansionpartinfo_bss.md) |
| `languagedata_en.loc`        | Optional | Manor names (type 6), region names (type 17), quest titles (type 18)                   |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `land_character_key` and `building_character_key`, which are
character keys, to u32. The hex in an `unknown_<hex>` name is the offset in
Layout 3.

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
| `+0x24` | i32[3] | unknown_20               | `sector_start` times 3 on every row; see Open Questions                                   |
| `+0x30` | i32[3] | unknown_2c               | `sector_end` times 3 on every row                                                         |
| `+0x3C` | u16    | condition_quest_chain_id | Quest that unlocks the rental: chain (LOC type 18 `str_id1`)                              |
| `+0x3E` | u16    | condition_quest_id       | Quest number in the chain (LOC type 18 `str_id2`)                                         |
| `+0x40` | u32    | day_pay                  | Silver per day of rent; `1,000,000` or `100,000` (client 3474)                            |
| `+0x44` | f32    | unknown_40               | `0` on every row (clients 1784 and 3474)                                                  |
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

## Layout 3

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
| `+0x3C` | u32    | day_pay | |
| `+0x40` | f32    | unknown_40 | |
| `+0x44` | f32    | unknown_44 | |
| `+0x48` | f32    | unknown_48 | |
| `+0x4C` | f32    | unknown_4c | |
| `+0x50` | u8     | unknown_50 | |
| `+0x51` | f32[3] | unknown_51 | |

## Layout 2

Client 2519 rows have no `unknown_48` and no `unknown_51`: 77 bytes. The
file holds Shimhyangje, Solbaram Neowa House and Blue Maned Lion's Manor.
Only the Row differs from Layout 3.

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
| `+0x3C` | u32    | day_pay                  |                                          |
| `+0x40` | f32    | unknown_40               |                                          |
| `+0x44` | f32    | unknown_44               | Same values as client 3474 for the 3 rows |
| `+0x48` | f32    | unknown_4c               | Same values as client 3474 for the 3 rows |
| `+0x4C` | u8     | unknown_50               | Same values as client 3474 for the 3 rows |

## Layout 1

Rows of clients 1784 and 2107 end after `unknown_40`: 68 bytes, with no
`unknown_44`, `unknown_4c` and `unknown_50`. The file holds Blue Maned
Lion's Manor alone. Only the Row differs from Layout 2.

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
| `+0x3C` | u32    | day_pay                  |                        |
| `+0x40` | f32    | unknown_40               | `0` on client 1784     |

## Field Names

The `MansionLand_Table` sheet of a private server's `DataSheets.bexcel` on
client 1784 has one row with the columns `LandCharacterKey` (3814),
`BuildingCharacterKey` (3815), `NeedPoint` (5), `Region` (1095),
`SectorStartPosion` (`6, -1, -4`), `SectorEndPosition` (`8, 0, -2`),
`Condition` (`2063,8;`) and `DayPay` (1000000). The one row of client 1784
and the Blue Maned Lion's Manor row of client 3474 hold these values in
this order, 1 of 1 keys on both clients. The sheet has no column for
`unknown_20` to `unknown_51`.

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

- Each `building_character_key` is a manor of
  [`mansionpartinfo.bss`](mansionpartinfo_bss.md) (3815, 3842, 3844,
  3848), and both keys of every row are house rows of `houseinfo.bss`.
- The land and the building share one LOC type 6 name per manor.
- The contract window reads the daily price from
  `ToClient_GetMansionPricePerDay()`, which takes no manor key; whether it
  returns `day_pay` of the visited manor is not shown by the Lua.

## Open Questions

### What is the second sector box?

`unknown_20` and `unknown_2c` hold `sector_start` and `sector_end` times 3
on all four rows (client 3474) and on the row of client 1784: a box in
units of a third of a sector (4,266.67). Nothing in the client Lua reads
it, and the sheet has no column for it.

### What do `unknown_40` to `unknown_51` hold?

Client 3474 adds four f32 values, a u8 and three f32 values to each row.
The last three are a world position inside the manor's sector box; the u8
is `0` on Blue Maned Lion's Manor and `1` to `3` on the three Land of the
Morning Light manors in the order of their land keys. The four f32 values
are `0`, `500`, `600` or `1000`. No client Lua getter names them.
