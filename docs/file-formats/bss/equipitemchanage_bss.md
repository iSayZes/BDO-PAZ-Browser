# `equipitemchanage.bss` Format

## Purpose

The season gear conversions: per row a Naru item at an enhancement level and
the Tuvala item it turns into (`Naru Mareca` at PEN (V), level 20, to `Tuvala
Mareca` at PRI (I), level 16). The season equipment window
([`panel_window_season_equipment_upgrade_all_1.luac`](../lua/panel_window_season_equipment_upgrade_all_1_luac.md))
shows the Tuvala item a Naru item makes and sends the conversion with
`ToClient_RequestChangeEquipItem(inventoryType, slotNo)`. The file name
spells "change" as `chanage`, and the client's own loader opens it under that
name. The live client ships the file with no rows.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records        | Row bytes |
| ------ | -------------- | ---------------------- | ----- | -------------- | --------- |
| 1      | 1754 and later | `equipitemchanage.bss` | 20    | 1 String Table | 4         |

| Layout | File                   | Known         | Unknown    |
| ------ | ---------------------- | ------------- | ---------- |
| 1      | `equipitemchanage.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `95a2d85e9c16`  |
| 3537   | Layout 1 | `95a2d85e9c16`  |
| 3483   | Layout 1 | `95a2d85e9c16`  |
| 3482   | Layout 1 | `95a2d85e9c16`  |
| 3474   | Layout 1 | `95a2d85e9c16`  |
| 3473   | Layout 1 | `95a2d85e9c16`  |
| 3464   | Layout 1 | `95a2d85e9c16`  |
| 3458   | Layout 1 | `95a2d85e9c16`  |
| 3454   | Layout 1 | `95a2d85e9c16`  |
| 3444   | Layout 1 | `95a2d85e9c16`  |
| 3435   | Layout 1 | `95a2d85e9c16`  |
| 3426   | Layout 1 | `95a2d85e9c16`  |
| 3418   | Layout 1 | `95a2d85e9c16`  |
| 3412   | Layout 1 | `95a2d85e9c16`  |
| 3402   | Layout 1 | `95a2d85e9c16`  |
| 3396   | Layout 1 | `95a2d85e9c16`  |
| 3387   | Layout 1 | `95a2d85e9c16`  |
| 3381   | Layout 1 | `95a2d85e9c16`  |
| 3373   | Layout 1 | `95a2d85e9c16`  |
| 3364   | Layout 1 | `95a2d85e9c16`  |
| 3356   | Layout 1 | `95a2d85e9c16`  |
| 3349   | Layout 1 | `95a2d85e9c16`  |
| 3342   | Layout 1 | `95a2d85e9c16`  |
| 3335   | Layout 1 | `95a2d85e9c16`  |
| 3326   | Layout 1 | `95a2d85e9c16`  |
| 3321   | Layout 1 | `95a2d85e9c16`  |
| 3314   | Layout 1 | `95a2d85e9c16`  |
| 3303   | Layout 1 | `95a2d85e9c16`  |
| 3302   | Layout 1 | `95a2d85e9c16`  |
| 3293   | Layout 1 | `95a2d85e9c16`  |
| 3283   | Layout 1 | `95a2d85e9c16`  |
| 3275   | Layout 1 | `95a2d85e9c16`  |
| 3267   | Layout 1 | `95a2d85e9c16`  |
| 3258   | Layout 1 | `95a2d85e9c16`  |
| 3251   | Layout 1 | `95a2d85e9c16`  |
| 3242   | Layout 1 | `95a2d85e9c16`  |
| 3235   | Layout 1 | `95a2d85e9c16`  |
| 3229   | Layout 1 | `95a2d85e9c16`  |
| 3212   | Layout 1 | `95a2d85e9c16`  |
| 3203   | Layout 1 | `95a2d85e9c16`  |
| 3193   | Layout 1 | `95a2d85e9c16`  |
| 3186   | Layout 1 | `95a2d85e9c16`  |
| 3177   | Layout 1 | `95a2d85e9c16`  |
| 3169   | Layout 1 | `95a2d85e9c16`  |
| 3158   | Layout 1 | `95a2d85e9c16`  |
| 3151   | Layout 1 | `95a2d85e9c16`  |
| 3144   | Layout 1 | `95a2d85e9c16`  |
| 3133   | Layout 1 | `95a2d85e9c16`  |
| 3125   | Layout 1 | `95a2d85e9c16`  |
| 3118   | Layout 1 | `95a2d85e9c16`  |
| 3111   | Layout 1 | `95a2d85e9c16`  |
| 3103   | Layout 1 | `95a2d85e9c16`  |
| 3095   | Layout 1 | `95a2d85e9c16`  |
| 3086   | Layout 1 | `95a2d85e9c16`  |
| 3072   | Layout 1 | `95a2d85e9c16`  |
| 3062   | Layout 1 | `95a2d85e9c16`  |
| 3052   | Layout 1 | `95a2d85e9c16`  |
| 3045   | Layout 1 | `95a2d85e9c16`  |
| 3037   | Layout 1 | `95a2d85e9c16`  |
| 3030   | Layout 1 | `95a2d85e9c16`  |
| 3021   | Layout 1 | `95a2d85e9c16`  |
| 3012   | Layout 1 | `95a2d85e9c16`  |
| 3002   | Layout 1 | `95a2d85e9c16`  |
| 2995   | Layout 1 | `95a2d85e9c16`  |
| 2987   | Layout 1 | `95a2d85e9c16`  |
| 2978   | Layout 1 | `95a2d85e9c16`  |
| 2970   | Layout 1 | `95a2d85e9c16`  |
| 2959   | Layout 1 | `95a2d85e9c16`  |
| 2951   | Layout 1 | `95a2d85e9c16`  |
| 2942   | Layout 1 | `95a2d85e9c16`  |
| 2935   | Layout 1 | `95a2d85e9c16`  |
| 2932   | Layout 1 | `95a2d85e9c16`  |
| 2923   | Layout 1 | `95a2d85e9c16`  |
| 2919   | Layout 1 | `95a2d85e9c16`  |
| 2907   | Layout 1 | `95a2d85e9c16`  |
| 2900   | Layout 1 | `95a2d85e9c16`  |
| 2891   | Layout 1 | `95a2d85e9c16`  |
| 2882   | Layout 1 | `95a2d85e9c16`  |
| 2872   | Layout 1 | `95a2d85e9c16`  |
| 2863   | Layout 1 | `95a2d85e9c16`  |
| 2855   | Layout 1 | `95a2d85e9c16`  |
| 2849   | Layout 1 | `95a2d85e9c16`  |
| 2844   | Layout 1 | `95a2d85e9c16`  |
| 2834   | Layout 1 | `95a2d85e9c16`  |
| 2825   | Layout 1 | `95a2d85e9c16`  |
| 2819   | Layout 1 | `95a2d85e9c16`  |
| 2811   | Layout 1 | `95a2d85e9c16`  |
| 2803   | Layout 1 | `95a2d85e9c16`  |
| 2794   | Layout 1 | `95a2d85e9c16`  |
| 2783   | Layout 1 | `95a2d85e9c16`  |
| 2774   | Layout 1 | `95a2d85e9c16`  |
| 2765   | Layout 1 | `95a2d85e9c16`  |
| 2756   | Layout 1 | `95a2d85e9c16`  |
| 2750   | Layout 1 | `95a2d85e9c16`  |
| 2743   | Layout 1 | `95a2d85e9c16`  |
| 2736   | Layout 1 | `95a2d85e9c16`  |
| 2726   | Layout 1 | `95a2d85e9c16`  |
| 2717   | Layout 1 | `95a2d85e9c16`  |
| 2709   | Layout 1 | `95a2d85e9c16`  |
| 2703   | Layout 1 | `95a2d85e9c16`  |
| 2695   | Layout 1 | `95a2d85e9c16`  |
| 2684   | Layout 1 | `95a2d85e9c16`  |
| 2672   | Layout 1 | `95a2d85e9c16`  |
| 2665   | Layout 1 | `95a2d85e9c16`  |
| 2657   | Layout 1 | `95a2d85e9c16`  |
| 2649   | Layout 1 | `95a2d85e9c16`  |
| 2644   | Layout 1 | `95a2d85e9c16`  |
| 2637   | Layout 1 | `95a2d85e9c16`  |
| 2629   | Layout 1 | `95a2d85e9c16`  |
| 2619   | Layout 1 | `95a2d85e9c16`  |
| 2612   | Layout 1 | `95a2d85e9c16`  |
| 2606   | Layout 1 | `95a2d85e9c16`  |
| 2602   | Layout 1 | `95a2d85e9c16`  |
| 2601   | Layout 1 | `95a2d85e9c16`  |
| 2592   | Layout 1 | `95a2d85e9c16`  |
| 2583   | Layout 1 | `95a2d85e9c16`  |
| 2575   | Layout 1 | `95a2d85e9c16`  |
| 2567   | Layout 1 | `95a2d85e9c16`  |
| 2560   | Layout 1 | `95a2d85e9c16`  |
| 2553   | Layout 1 | `95a2d85e9c16`  |
| 2545   | Layout 1 | `95a2d85e9c16`  |
| 2538   | Layout 1 | `95a2d85e9c16`  |
| 2529   | Layout 1 | `95a2d85e9c16`  |
| 2519   | Layout 1 | `95a2d85e9c16`  |
| 2513   | Layout 1 | `95a2d85e9c16`  |
| 2510   | Layout 1 | `95a2d85e9c16`  |
| 2507   | Layout 1 | `95a2d85e9c16`  |
| 2503   | Layout 1 | `95a2d85e9c16`  |
| 2498   | Layout 1 | `95a2d85e9c16`  |
| 2492   | Layout 1 | `95a2d85e9c16`  |
| 2487   | Layout 1 | `95a2d85e9c16`  |
| 2480   | Layout 1 | `95a2d85e9c16`  |
| 2474   | Layout 1 | `95a2d85e9c16`  |
| 2468   | Layout 1 | `95a2d85e9c16`  |
| 2460   | Layout 1 | `95a2d85e9c16`  |
| 2453   | Layout 1 | `95a2d85e9c16`  |
| 2444   | Layout 1 | `95a2d85e9c16`  |
| 2438   | Layout 1 | `95a2d85e9c16`  |
| 2434   | Layout 1 | `95a2d85e9c16`  |
| 2429   | Layout 1 | `95a2d85e9c16`  |
| 2421   | Layout 1 | `95a2d85e9c16`  |
| 2414   | Layout 1 | `95a2d85e9c16`  |
| 2407   | Layout 1 | `95a2d85e9c16`  |
| 2401   | Layout 1 | `95a2d85e9c16`  |
| 2397   | Layout 1 | `95a2d85e9c16`  |
| 2393   | Layout 1 | `95a2d85e9c16`  |
| 2384   | Layout 1 | `95a2d85e9c16`  |
| 2378   | Layout 1 | `95a2d85e9c16`  |
| 2372   | Layout 1 | `95a2d85e9c16`  |
| 2358   | Layout 1 | `95a2d85e9c16`  |
| 2352   | Layout 1 | `95a2d85e9c16`  |
| 2347   | Layout 1 | `95a2d85e9c16`  |
| 2343   | Layout 1 | `95a2d85e9c16`  |
| 2335   | Layout 1 | `95a2d85e9c16`  |
| 2327   | Layout 1 | `95a2d85e9c16`  |
| 2324   | Layout 1 | `95a2d85e9c16`  |
| 2319   | Layout 1 | `95a2d85e9c16`  |
| 2313   | Layout 1 | `95a2d85e9c16`  |
| 2308   | Layout 1 | `95a2d85e9c16`  |
| 2302   | Layout 1 | `95a2d85e9c16`  |
| 2295   | Layout 1 | `95a2d85e9c16`  |
| 2290   | Layout 1 | `95a2d85e9c16`  |
| 2284   | Layout 1 | `95a2d85e9c16`  |
| 2276   | Layout 1 | `95a2d85e9c16`  |
| 2269   | Layout 1 | `95a2d85e9c16`  |
| 2259   | Layout 1 | `95a2d85e9c16`  |
| 2250   | Layout 1 | `95a2d85e9c16`  |
| 2243   | Layout 1 | `95a2d85e9c16`  |
| 2235   | Layout 1 | `95a2d85e9c16`  |
| 2229   | Layout 1 | `95a2d85e9c16`  |
| 2224   | Layout 1 | `95a2d85e9c16`  |
| 2218   | Layout 1 | `95a2d85e9c16`  |
| 2215   | Layout 1 | `95a2d85e9c16`  |
| 2207   | Layout 1 | `95a2d85e9c16`  |
| 2203   | Layout 1 | `95a2d85e9c16`  |
| 2196   | Layout 1 | `95a2d85e9c16`  |
| 2192   | Layout 1 | `95a2d85e9c16`  |
| 2189   | Layout 1 | `95a2d85e9c16`  |
| 2183   | Layout 1 | `95a2d85e9c16`  |
| 2179   | Layout 1 | `95a2d85e9c16`  |
| 2171   | Layout 1 | `95a2d85e9c16`  |
| 2163   | Layout 1 | `95a2d85e9c16`  |
| 2156   | Layout 1 | `95a2d85e9c16`  |
| 2151   | Layout 1 | `95a2d85e9c16`  |
| 2147   | Layout 1 | `95a2d85e9c16`  |
| 2142   | Layout 1 | `95a2d85e9c16`  |
| 2138   | Layout 1 | `95a2d85e9c16`  |
| 2134   | Layout 1 | `95a2d85e9c16`  |
| 2130   | Layout 1 | `95a2d85e9c16`  |
| 2122   | Layout 1 | `95a2d85e9c16`  |
| 2107   | Layout 1 | `95a2d85e9c16`  |
| 2098   | Layout 1 | `95a2d85e9c16`  |
| 2089   | Layout 1 | `95a2d85e9c16`  |
| 2081   | Layout 1 | `95a2d85e9c16`  |
| 2073   | Layout 1 | `95a2d85e9c16`  |
| 2067   | Layout 1 | `95a2d85e9c16`  |
| 2063   | Layout 1 | `95a2d85e9c16`  |
| 2059   | Layout 1 | `95a2d85e9c16`  |
| 2052   | Layout 1 | `95a2d85e9c16`  |
| 2044   | Layout 1 | `95a2d85e9c16`  |
| 2039   | Layout 1 | `95a2d85e9c16`  |
| 2032   | Layout 1 | `95a2d85e9c16`  |
| 2025   | Layout 1 | `95a2d85e9c16`  |
| 2011   | Layout 1 | `95a2d85e9c16`  |
| 2005   | Layout 1 | `95a2d85e9c16`  |
| 2000   | Layout 1 | `95a2d85e9c16`  |
| 1996   | Layout 1 | `95a2d85e9c16`  |
| 1991   | Layout 1 | `95a2d85e9c16`  |
| 1985   | Layout 1 | `95a2d85e9c16`  |
| 1980   | Layout 1 | `95a2d85e9c16`  |
| 1969   | Layout 1 | `95a2d85e9c16`  |
| 1964   | Layout 1 | `95a2d85e9c16`  |
| 1958   | Layout 1 | `95a2d85e9c16`  |
| 1950   | Layout 1 | `95a2d85e9c16`  |
| 1945   | Layout 1 | `95a2d85e9c16`  |
| 1937   | Layout 1 | `95a2d85e9c16`  |
| 1933   | Layout 1 | `95a2d85e9c16`  |
| 1927   | Layout 1 | `95a2d85e9c16`  |
| 1921   | Layout 1 | `95a2d85e9c16`  |
| 1914   | Layout 1 | `95a2d85e9c16`  |
| 1908   | Layout 1 | `95a2d85e9c16`  |
| 1897   | Layout 1 | `95a2d85e9c16`  |
| 1892   | Layout 1 | `95a2d85e9c16`  |
| 1886   | Layout 1 | `95a2d85e9c16`  |
| 1881   | Layout 1 | `95a2d85e9c16`  |
| 1871   | Layout 1 | `95a2d85e9c16`  |
| 1866   | Layout 1 | `95a2d85e9c16`  |
| 1862   | Layout 1 | `95a2d85e9c16`  |
| 1854   | Layout 1 | `95a2d85e9c16`  |
| 1846   | Layout 1 | `95a2d85e9c16`  |
| 1838   | Layout 1 | `95a2d85e9c16`  |
| 1832   | Layout 1 | `95a2d85e9c16`  |
| 1826   | Layout 1 | `95a2d85e9c16`  |
| 1822   | Layout 1 | `95a2d85e9c16`  |
| 1818   | Layout 1 | `95a2d85e9c16`  |
| 1804   | Layout 1 | `95a2d85e9c16`  |
| 1794   | Layout 1 | `95a2d85e9c16`  |
| 1790   | Layout 1 | `95a2d85e9c16`  |
| 1784   | Layout 1 | `95a2d85e9c16`  |
| 1774   | Layout 1 | `95a2d85e9c16`  |
| 1771   | Layout 1 | `95a2d85e9c16`  |
| 1762   | Layout 1 | `95a2d85e9c16`  |
| 1759   | Layout 1 | `95a2d85e9c16`  |
| 1754   | Layout 1 | `95a2d85e9c16`  |
| 1749   | No file  | `95a2d85e9c16`  |
| 1743   | No file  | `95a2d85e9c16`  |
| 1737   | No file  | `95a2d85e9c16`  |
| 1731   | No file  | `95a2d85e9c16`  |
| 1725   | No file  | `95a2d85e9c16`  |
| 1717   | No file  | `95a2d85e9c16`  |
| 1710   | No file  | `95a2d85e9c16`  |
| 1704   | No file  | `95a2d85e9c16`  |
| 1698   | No file  | `95a2d85e9c16`  |
| 1690   | No file  | `95a2d85e9c16`  |
| 1685   | No file  | `95a2d85e9c16`  |
| 1680   | No file  | `95a2d85e9c16`  |
| 1674   | No file  | `95a2d85e9c16`  |
| 1668   | No file  | `95a2d85e9c16`  |
| 1659   | No file  | `95a2d85e9c16`  |
| 1649   | No file  | `95a2d85e9c16`  |
| 1642   | No file  | `95a2d85e9c16`  |
| 1636   | No file  | `95a2d85e9c16`  |
| 1628   | No file  | `95a2d85e9c16`  |
| 1622   | No file  | `95a2d85e9c16`  |
| 1614   | No file  | `95a2d85e9c16`  |
| 1608   | No file  | `95a2d85e9c16`  |
| 1602   | No file  | `95a2d85e9c16`  |
| 1598   | No file  | `95a2d85e9c16`  |
| 1594   | No file  | `95a2d85e9c16`  |
| 1590   | No file  | `95a2d85e9c16`  |
| 1587   | No file  | `95a2d85e9c16`  |
| 1584   | No file  | `95a2d85e9c16`  |
| 1579   | No file  | `95a2d85e9c16`  |
| 1572   | No file  | `95a2d85e9c16`  |
| 1565   | No file  | `95a2d85e9c16`  |
| 1559   | No file  | `95a2d85e9c16`  |
| 1554   | No file  | `95a2d85e9c16`  |
| 1547   | No file  | `95a2d85e9c16`  |
| 1537   | No file  | `95a2d85e9c16`  |
| 1529   | No file  | `95a2d85e9c16`  |
| 1524   | No file  | `95a2d85e9c16`  |
| 1519   | No file  | `95a2d85e9c16`  |
| 1509   | No file  | `95a2d85e9c16`  |
| 1506   | No file  | `95a2d85e9c16`  |
| 1504   | No file  | `95a2d85e9c16`  |
| 1500   | No file  | `95a2d85e9c16`  |
| 1493   | No file  | `95a2d85e9c16`  |
| 1489   | No file  | `95a2d85e9c16`  |
| 1485   | No file  | `95a2d85e9c16`  |
| 1481   | No file  | `95a2d85e9c16`  |
| 1474   | No file  | `95a2d85e9c16`  |
| 1466   | No file  | `95a2d85e9c16`  |
| 1462   | No file  | `95a2d85e9c16`  |
| 1459   | No file  | `95a2d85e9c16`  |
| 1453   | No file  | `95a2d85e9c16`  |
| 1450   | No file  | `95a2d85e9c16`  |
| 1445   | No file  | `95a2d85e9c16`  |
| 1439   | No file  | `95a2d85e9c16`  |
| 1433   | No file  | `95a2d85e9c16`  |
| 1430   | No file  | `95a2d85e9c16`  |
| 1426   | No file  | `95a2d85e9c16`  |
| 1421   | No file  | `95a2d85e9c16`  |
| 1417   | No file  | `95a2d85e9c16`  |
| 1416   | No file  | `95a2d85e9c16`  |
| 1409   | No file  | `95a2d85e9c16`  |
| 1405   | No file  | `95a2d85e9c16`  |
| 1401   | No file  | `95a2d85e9c16`  |
| 1396   | No file  | `95a2d85e9c16`  |
| 1391   | No file  | `95a2d85e9c16`  |
| 1390   | No file  | `95a2d85e9c16`  |
| 1386   | No file  | `95a2d85e9c16`  |
| 1381   | No file  | `95a2d85e9c16`  |
| 1379   | No file  | `95a2d85e9c16`  |
| 1372   | No file  | `95a2d85e9c16`  |
| 1366   | No file  | `95a2d85e9c16`  |
| 1364   | No file  | `95a2d85e9c16`  |
| 1363   | No file  | `95a2d85e9c16`  |
| 1360   | No file  | `95a2d85e9c16`  |
| 1358   | No file  | `95a2d85e9c16`  |
| 1355   | No file  | `95a2d85e9c16`  |
| 1351   | No file  | `95a2d85e9c16`  |
| 1348   | No file  | `95a2d85e9c16`  |
| 1346   | No file  | `95a2d85e9c16`  |
| 1341   | No file  | `95a2d85e9c16`  |
| 1340   | No file  | `95a2d85e9c16`  |
| 1338   | No file  | `95a2d85e9c16`  |
| 1335   | No file  | `95a2d85e9c16`  |
| 1333   | No file  | `95a2d85e9c16`  |
| 1329   | No file  | `95a2d85e9c16`  |
| 1327   | No file  | `95a2d85e9c16`  |
| 1324   | No file  | `95a2d85e9c16`  |
| 1321   | No file  | `95a2d85e9c16`  |
| 1319   | No file  | `95a2d85e9c16`  |
| 1318   | No file  | `95a2d85e9c16`  |
| 1316   | No file  | `95a2d85e9c16`  |
| 1313   | No file  | `95a2d85e9c16`  |
| 1311   | No file  | `95a2d85e9c16`  |
| 1309   | No file  | `95a2d85e9c16`  |
| 1304   | No file  | `95a2d85e9c16`  |
| 1292   | No file  | `95a2d85e9c16`  |
| 1286   | No file  | `95a2d85e9c16`  |
| 1280   | No file  | `95a2d85e9c16`  |
| 1276   | No file  | `95a2d85e9c16`  |
| 1267   | No file  | `95a2d85e9c16`  |
| 1261   | No file  | `95a2d85e9c16`  |
| 1256   | No file  | `95a2d85e9c16`  |
| 1250   | No file  | `95a2d85e9c16`  |
| 1246   | No file  | `95a2d85e9c16`  |
| 1239   | No file  | `95a2d85e9c16`  |
| 1230   | No file  | `95a2d85e9c16`  |
| 1226   | No file  | `95a2d85e9c16`  |
| 1220   | No file  | `95a2d85e9c16`  |
| 1217   | No file  | `95a2d85e9c16`  |
| 1211   | No file  | `95a2d85e9c16`  |
| 1210   | No file  | `95a2d85e9c16`  |
| 1208   | No file  | `95a2d85e9c16`  |
| 1203   | No file  | `95a2d85e9c16`  |
| 1197   | No file  | `95a2d85e9c16`  |
| 1194   | No file  | `95a2d85e9c16`  |
| 1192   | No file  | `95a2d85e9c16`  |
| 1187   | No file  | `95a2d85e9c16`  |
| 1183   | No file  | `95a2d85e9c16`  |
| 1177   | No file  | `95a2d85e9c16`  |
| 1173   | No file  | `95a2d85e9c16`  |
| 1167   | No file  | `95a2d85e9c16`  |
| 1164   | No file  | `95a2d85e9c16`  |
| 1156   | No file  | `95a2d85e9c16`  |
| 1149   | No file  | `95a2d85e9c16`  |
| 1144   | No file  | `95a2d85e9c16`  |
| 1137   | No file  | `95a2d85e9c16`  |
| 1132   | No file  | `95a2d85e9c16`  |
| 1127   | No file  | `95a2d85e9c16`  |
| 1122   | No file  | `95a2d85e9c16`  |
| 1118   | No file  | `95a2d85e9c16`  |
| 1114   | No file  | `95a2d85e9c16`  |
| 1109   | No file  | `95a2d85e9c16`  |
| 1102   | No file  | `95a2d85e9c16`  |
| 1096   | No file  | `95a2d85e9c16`  |
| 1088   | No file  | `95a2d85e9c16`  |
| 1081   | No file  | `95a2d85e9c16`  |
| 1076   | No file  | `95a2d85e9c16`  |
| 1069   | No file  | `95a2d85e9c16`  |
| 1064   | No file  | `95a2d85e9c16`  |
| 1058   | No file  | `95a2d85e9c16`  |
| 1051   | No file  | `95a2d85e9c16`  |
| 1044   | No file  | `95a2d85e9c16`  |
| 1036   | No file  | `95a2d85e9c16`  |
| 1026   | No file  | `95a2d85e9c16`  |
| 1016   | No file  | `95a2d85e9c16`  |
| 1009   | No file  | `95a2d85e9c16`  |
| 1005   | No file  | `95a2d85e9c16`  |
| 1000   | No file  | `95a2d85e9c16`  |
| 998    | No file  | `95a2d85e9c16`  |
| 990    | No file  | `95a2d85e9c16`  |
| 979    | No file  | `95a2d85e9c16`  |
| 972    | No file  | `95a2d85e9c16`  |
| 963    | No file  | `95a2d85e9c16`  |
| 955    | No file  | `95a2d85e9c16`  |
| 946    | No file  | `95a2d85e9c16`  |
| 938    | No file  | `95a2d85e9c16`  |
| 927    | No file  | `95a2d85e9c16`  |
| 911    | No file  | `95a2d85e9c16`  |
| 904    | No file  | `95a2d85e9c16`  |
| 899    | No file  | `95a2d85e9c16`  |
| 894    | No file  | `95a2d85e9c16`  |
| 885    | No file  | `95a2d85e9c16`  |
| 879    | No file  | `95a2d85e9c16`  |
| 872    | No file  | `95a2d85e9c16`  |
| 864    | No file  | `95a2d85e9c16`  |
| 855    | No file  | `95a2d85e9c16`  |
| 853    | No file  | `95a2d85e9c16`  |
| 845    | No file  | `95a2d85e9c16`  |
| 837    | No file  | `95a2d85e9c16`  |
| 829    | No file  | `95a2d85e9c16`  |
| 822    | No file  | `95a2d85e9c16`  |
| 814    | No file  | `95a2d85e9c16`  |
| 805    | No file  | `95a2d85e9c16`  |
| 794    | No file  | `95a2d85e9c16`  |
| 787    | No file  | `95a2d85e9c16`  |
| 780    | No file  | `95a2d85e9c16`  |
| 771    | No file  | `95a2d85e9c16`  |
| 760    | No file  | `95a2d85e9c16`  |
| 748    | No file  | `95a2d85e9c16`  |
| 741    | No file  | `95a2d85e9c16`  |
| 736    | No file  | `95a2d85e9c16`  |
| 731    | No file  | `95a2d85e9c16`  |
| 723    | No file  | `95a2d85e9c16`  |
| 711    | No file  | `95a2d85e9c16`  |
| 707    | No file  | `95a2d85e9c16`  |
| 697    | No file  | `95a2d85e9c16`  |
| 689    | No file  | `95a2d85e9c16`  |
| 683    | No file  | `95a2d85e9c16`  |
| 678    | No file  | `95a2d85e9c16`  |
| 670    | No file  | `95a2d85e9c16`  |
| 661    | No file  | `95a2d85e9c16`  |
| 656    | No file  | `95a2d85e9c16`  |
| 652    | No file  | `95a2d85e9c16`  |
| 643    | No file  | `95a2d85e9c16`  |
| 637    | No file  | `95a2d85e9c16`  |
| 630    | No file  | `95a2d85e9c16`  |
| 627    | No file  | `95a2d85e9c16`  |
| 621    | No file  | `95a2d85e9c16`  |
| 617    | No file  | `95a2d85e9c16`  |
| 615    | No file  | `95a2d85e9c16`  |
| 606    | No file  | `95a2d85e9c16`  |
| 599    | No file  | `95a2d85e9c16`  |
| 592    | No file  | `95a2d85e9c16`  |
| 586    | No file  | `95a2d85e9c16`  |
| 577    | No file  | `95a2d85e9c16`  |
| 569    | No file  | `95a2d85e9c16`  |
| 561    | No file  | `95a2d85e9c16`  |
| 554    | No file  | `95a2d85e9c16`  |
| 542    | No file  | `95a2d85e9c16`  |
| 532    | No file  | `95a2d85e9c16`  |
| 531    | No file  | `95a2d85e9c16`  |
| 526    | No file  | `95a2d85e9c16`  |
| 521    | No file  | `95a2d85e9c16`  |
| 517    | No file  | `95a2d85e9c16`  |
| 510    | No file  | `95a2d85e9c16`  |
| 508    | No file  | `95a2d85e9c16`  |
| 504    | No file  | `95a2d85e9c16`  |
| 497    | No file  | `95a2d85e9c16`  |
| 491    | No file  | `95a2d85e9c16`  |
| 485    | No file  | `95a2d85e9c16`  |
| 478    | No file  | `95a2d85e9c16`  |
| 472    | No file  | `95a2d85e9c16`  |
| 466    | No file  | `95a2d85e9c16`  |
| 457    | No file  | `95a2d85e9c16`  |
| 452    | No file  | `95a2d85e9c16`  |
| 449    | No file  | `95a2d85e9c16`  |
| 435    | No file  | `95a2d85e9c16`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                    |
| --------------------- | -------- | ----------------------- |
| `languagedata_en.loc` | Optional | Item names (LOC type 0) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows; `0` on the live client        |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

The map key, then the two members of the client's
`gc::EquipItemChangeStaticStatus`. All three are packed item keys
(`enchant_level << 24 | item_id`).

| Offset  | Type | Field         | Notes                                                                       |
| ------- | ---- | ------------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | key           | Map key, a `gc::ItemEnchantKey`, equal to `from_item_key` on every row of client 1784 |
| `+0x04` | u32  | from_item_key | The Naru item the conversion takes, at enhancement level `20` on every row of client 1784 |
| `+0x08` | u32  | to_item_key   | The Tuvala item it makes, at enhancement level `16` on every row of client 1784 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The client 1784 exe reads the file in
`EquipItemChangeStaticStatusManager::readFromBinary` (VA `0x141489490`, named
by its own log text): the u32 row count, then per row a u32 map key and the
two u32 members of an 8-byte `gc::EquipItemChangeStaticStatus`, keyed by
`gc::ItemEnchantKey`. Its writer (VA `0x141489200`) writes the same three
u32 per row. `ToClient_getTubalaItemForNaruItemEnchantKey(itemEnchantKey)`
(VA `0x140d09c40`) looks the key up in this manager and returns the member
at `+4`, so `to_item_key` is the item made. The season equipment window
shows that item in its result slot
([`panel_window_season_equipment_upgrade_all_1.luac`](../lua/panel_window_season_equipment_upgrade_all_1_luac.md)).

The `EquipItemChange_Table` sheet of a private server's `DataSheets.bexcel`
on client 1784 has the columns `FromItemKey`, `FromEnchantLevel`,
`ToItemKey` and `ToEnchantLevel`, one sheet row per row:

| Field         | Columns                           | Same value (client 1784) |
| ------------- | --------------------------------- | ------------------------ |
| from_item_key | `FromItemKey`, `FromEnchantLevel` | 37 of 37                 |
| to_item_key   | `ToItemKey`, `ToEnchantLevel`     | 37 of 37                 |

The file stores the rows in the reverse of the sheet order.

## Notes

- The LOC text of the Naru items on client 3537 says "Season Characters can
  convert PEN (V) Naru gear to PRI (I) Tuvala gear via the button on the left
  side of the Equipment UI", which matches the levels `20` and `16` of every
  row on client 1784.
- `ToClient_RequestChangeEquipItem` (VA `0x140b7b390`) sends the request only
  when the item in the slot has a row here, keyed by its item enchant key.
- The handler (`_bss/equipitemchanage/`) shows one row per conversion with
  the Naru item's ID and both items with their levels.
