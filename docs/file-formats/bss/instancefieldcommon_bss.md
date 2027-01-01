# `instancefieldcommon.bss` Format

## Purpose

Entry limits of an instance: per instance type and mode the lowest
character level, the quest that must be done first and the Korean message
shown when a character is turned away. The only row on client 3482 asks
for level 56 and quest `804, 1` ("[Awakening] The Black Spirit's Strange
Power"). Its message says that `가시나무 성` can only be entered after the
character awakening quest, and not below level 56. A second list names the
instance types that turn camouflage off. The file is the sheets
`InstanceCommonOption` and `InstanceCamoDisableOption` compiled into one
PABR table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records               | Row bytes |
| ------ | -------------- | ------------------------- | ----- | --------------------- | --------- |
| 2      | 1459 and later | `instancefieldcommon.bss` | 185   | 1 Row, 1 String Table | 16        |
| 1      | 1421 to 1453   | `instancefieldcommon.bss` | 257   | 1 Row, 1 String Table | 16        |

| Layout | File                      | Known          | Unknown    |
| ------ | ------------------------- | -------------- | ---------- |
| 2      | `instancefieldcommon.bss` | 185 B (100.0%) | 0 B (0.0%) |
| 1      | `instancefieldcommon.bss` | 257 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `d2e25a1f433c`  |
| 3561   | Layout 2 | `d2e25a1f433c`  |
| 3537   | Layout 2 | `d2e25a1f433c`  |
| 3483   | Layout 2 | `d2e25a1f433c`  |
| 3482   | Layout 2 | `d2e25a1f433c`  |
| 3474   | Layout 2 | `d2e25a1f433c`  |
| 3473   | Layout 2 | `d2e25a1f433c`  |
| 3464   | Layout 2 | `d2e25a1f433c`  |
| 3458   | Layout 2 | `d2e25a1f433c`  |
| 3454   | Layout 2 | `d2e25a1f433c`  |
| 3444   | Layout 2 | `d2e25a1f433c`  |
| 3435   | Layout 2 | `d2e25a1f433c`  |
| 3426   | Layout 2 | `d2e25a1f433c`  |
| 3418   | Layout 2 | `d2e25a1f433c`  |
| 3412   | Layout 2 | `d2e25a1f433c`  |
| 3402   | Layout 2 | `d2e25a1f433c`  |
| 3396   | Layout 2 | `d2e25a1f433c`  |
| 3387   | Layout 2 | `d2e25a1f433c`  |
| 3381   | Layout 2 | `d2e25a1f433c`  |
| 3373   | Layout 2 | `d2e25a1f433c`  |
| 3364   | Layout 2 | `d2e25a1f433c`  |
| 3356   | Layout 2 | `d2e25a1f433c`  |
| 3349   | Layout 2 | `d2e25a1f433c`  |
| 3342   | Layout 2 | `d2e25a1f433c`  |
| 3335   | Layout 2 | `d2e25a1f433c`  |
| 3326   | Layout 2 | `d2e25a1f433c`  |
| 3321   | Layout 2 | `d2e25a1f433c`  |
| 3314   | Layout 2 | `d2e25a1f433c`  |
| 3303   | Layout 2 | `d2e25a1f433c`  |
| 3302   | Layout 2 | `d2e25a1f433c`  |
| 3293   | Layout 2 | `d2e25a1f433c`  |
| 3283   | Layout 2 | `d2e25a1f433c`  |
| 3275   | Layout 2 | `d2e25a1f433c`  |
| 3267   | Layout 2 | `d2e25a1f433c`  |
| 3258   | Layout 2 | `d2e25a1f433c`  |
| 3251   | Layout 2 | `d2e25a1f433c`  |
| 3242   | Layout 2 | `d2e25a1f433c`  |
| 3235   | Layout 2 | `d2e25a1f433c`  |
| 3229   | Layout 2 | `d2e25a1f433c`  |
| 3212   | Layout 2 | `d2e25a1f433c`  |
| 3203   | Layout 2 | `d2e25a1f433c`  |
| 3193   | Layout 2 | `d2e25a1f433c`  |
| 3186   | Layout 2 | `d2e25a1f433c`  |
| 3177   | Layout 2 | `d2e25a1f433c`  |
| 3169   | Layout 2 | `d2e25a1f433c`  |
| 3158   | Layout 2 | `d2e25a1f433c`  |
| 3151   | Layout 2 | `d2e25a1f433c`  |
| 3144   | Layout 2 | `d2e25a1f433c`  |
| 3133   | Layout 2 | `d2e25a1f433c`  |
| 3125   | Layout 2 | `d2e25a1f433c`  |
| 3118   | Layout 2 | `d2e25a1f433c`  |
| 3111   | Layout 2 | `d2e25a1f433c`  |
| 3103   | Layout 2 | `d2e25a1f433c`  |
| 3095   | Layout 2 | `d2e25a1f433c`  |
| 3086   | Layout 2 | `d2e25a1f433c`  |
| 3072   | Layout 2 | `d2e25a1f433c`  |
| 3062   | Layout 2 | `d2e25a1f433c`  |
| 3052   | Layout 2 | `d2e25a1f433c`  |
| 3045   | Layout 2 | `d2e25a1f433c`  |
| 3037   | Layout 2 | `d2e25a1f433c`  |
| 3030   | Layout 2 | `d2e25a1f433c`  |
| 3021   | Layout 2 | `d2e25a1f433c`  |
| 3012   | Layout 2 | `d2e25a1f433c`  |
| 3002   | Layout 2 | `d2e25a1f433c`  |
| 2995   | Layout 2 | `d2e25a1f433c`  |
| 2987   | Layout 2 | `d2e25a1f433c`  |
| 2978   | Layout 2 | `d2e25a1f433c`  |
| 2970   | Layout 2 | `d2e25a1f433c`  |
| 2959   | Layout 2 | `d2e25a1f433c`  |
| 2951   | Layout 2 | `d2e25a1f433c`  |
| 2942   | Layout 2 | `d2e25a1f433c`  |
| 2935   | Layout 2 | `d2e25a1f433c`  |
| 2932   | Layout 2 | `d2e25a1f433c`  |
| 2923   | Layout 2 | `d2e25a1f433c`  |
| 2919   | Layout 2 | `d2e25a1f433c`  |
| 2907   | Layout 2 | `d2e25a1f433c`  |
| 2900   | Layout 2 | `d2e25a1f433c`  |
| 2891   | Layout 2 | `d2e25a1f433c`  |
| 2882   | Layout 2 | `d2e25a1f433c`  |
| 2872   | Layout 2 | `d2e25a1f433c`  |
| 2863   | Layout 2 | `d2e25a1f433c`  |
| 2855   | Layout 2 | `d2e25a1f433c`  |
| 2849   | Layout 2 | `d2e25a1f433c`  |
| 2844   | Layout 2 | `d2e25a1f433c`  |
| 2834   | Layout 2 | `d2e25a1f433c`  |
| 2825   | Layout 2 | `d2e25a1f433c`  |
| 2819   | Layout 2 | `d2e25a1f433c`  |
| 2811   | Layout 2 | `d2e25a1f433c`  |
| 2803   | Layout 2 | `d2e25a1f433c`  |
| 2794   | Layout 2 | `d2e25a1f433c`  |
| 2783   | Layout 2 | `d2e25a1f433c`  |
| 2774   | Layout 2 | `d2e25a1f433c`  |
| 2765   | Layout 2 | `d2e25a1f433c`  |
| 2756   | Layout 2 | `d2e25a1f433c`  |
| 2750   | Layout 2 | `d2e25a1f433c`  |
| 2743   | Layout 2 | `d2e25a1f433c`  |
| 2736   | Layout 2 | `d2e25a1f433c`  |
| 2726   | Layout 2 | `d2e25a1f433c`  |
| 2717   | Layout 2 | `d2e25a1f433c`  |
| 2709   | Layout 2 | `d2e25a1f433c`  |
| 2703   | Layout 2 | `d2e25a1f433c`  |
| 2695   | Layout 2 | `d2e25a1f433c`  |
| 2684   | Layout 2 | `d2e25a1f433c`  |
| 2672   | Layout 2 | `d2e25a1f433c`  |
| 2665   | Layout 2 | `d2e25a1f433c`  |
| 2657   | Layout 2 | `d2e25a1f433c`  |
| 2649   | Layout 2 | `d2e25a1f433c`  |
| 2644   | Layout 2 | `d2e25a1f433c`  |
| 2637   | Layout 2 | `d2e25a1f433c`  |
| 2629   | Layout 2 | `d2e25a1f433c`  |
| 2619   | Layout 2 | `d2e25a1f433c`  |
| 2612   | Layout 2 | `d2e25a1f433c`  |
| 2606   | Layout 2 | `d2e25a1f433c`  |
| 2602   | Layout 2 | `d2e25a1f433c`  |
| 2601   | Layout 2 | `d2e25a1f433c`  |
| 2592   | Layout 2 | `d2e25a1f433c`  |
| 2583   | Layout 2 | `d2e25a1f433c`  |
| 2575   | Layout 2 | `d2e25a1f433c`  |
| 2567   | Layout 2 | `d2e25a1f433c`  |
| 2560   | Layout 2 | `d2e25a1f433c`  |
| 2553   | Layout 2 | `d2e25a1f433c`  |
| 2545   | Layout 2 | `d2e25a1f433c`  |
| 2538   | Layout 2 | `d2e25a1f433c`  |
| 2529   | Layout 2 | `d2e25a1f433c`  |
| 2519   | Layout 2 | `d2e25a1f433c`  |
| 2513   | Layout 2 | `d2e25a1f433c`  |
| 2510   | Layout 2 | `d2e25a1f433c`  |
| 2507   | Layout 2 | `d2e25a1f433c`  |
| 2503   | Layout 2 | `d2e25a1f433c`  |
| 2498   | Layout 2 | `d2e25a1f433c`  |
| 2492   | Layout 2 | `d2e25a1f433c`  |
| 2487   | Layout 2 | `d2e25a1f433c`  |
| 2480   | Layout 2 | `d2e25a1f433c`  |
| 2474   | Layout 2 | `d2e25a1f433c`  |
| 2468   | Layout 2 | `d2e25a1f433c`  |
| 2460   | Layout 2 | `d2e25a1f433c`  |
| 2453   | Layout 2 | `d2e25a1f433c`  |
| 2444   | Layout 2 | `d2e25a1f433c`  |
| 2438   | Layout 2 | `d2e25a1f433c`  |
| 2434   | Layout 2 | `d2e25a1f433c`  |
| 2429   | Layout 2 | `d2e25a1f433c`  |
| 2421   | Layout 2 | `d2e25a1f433c`  |
| 2414   | Layout 2 | `d2e25a1f433c`  |
| 2407   | Layout 2 | `d2e25a1f433c`  |
| 2401   | Layout 2 | `d2e25a1f433c`  |
| 2397   | Layout 2 | `d2e25a1f433c`  |
| 2393   | Layout 2 | `d2e25a1f433c`  |
| 2384   | Layout 2 | `d2e25a1f433c`  |
| 2378   | Layout 2 | `d2e25a1f433c`  |
| 2372   | Layout 2 | `d2e25a1f433c`  |
| 2358   | Layout 2 | `d2e25a1f433c`  |
| 2352   | Layout 2 | `d2e25a1f433c`  |
| 2347   | Layout 2 | `d2e25a1f433c`  |
| 2343   | Layout 2 | `d2e25a1f433c`  |
| 2335   | Layout 2 | `d2e25a1f433c`  |
| 2327   | Layout 2 | `d2e25a1f433c`  |
| 2324   | Layout 2 | `d2e25a1f433c`  |
| 2319   | Layout 2 | `d2e25a1f433c`  |
| 2313   | Layout 2 | `d2e25a1f433c`  |
| 2308   | Layout 2 | `d2e25a1f433c`  |
| 2302   | Layout 2 | `d2e25a1f433c`  |
| 2295   | Layout 2 | `d2e25a1f433c`  |
| 2290   | Layout 2 | `d2e25a1f433c`  |
| 2284   | Layout 2 | `d2e25a1f433c`  |
| 2276   | Layout 2 | `d2e25a1f433c`  |
| 2269   | Layout 2 | `d2e25a1f433c`  |
| 2259   | Layout 2 | `d2e25a1f433c`  |
| 2250   | Layout 2 | `d2e25a1f433c`  |
| 2243   | Layout 2 | `d2e25a1f433c`  |
| 2235   | Layout 2 | `d2e25a1f433c`  |
| 2229   | Layout 2 | `d2e25a1f433c`  |
| 2224   | Layout 2 | `d2e25a1f433c`  |
| 2218   | Layout 2 | `d2e25a1f433c`  |
| 2215   | Layout 2 | `d2e25a1f433c`  |
| 2207   | Layout 2 | `d2e25a1f433c`  |
| 2203   | Layout 2 | `d2e25a1f433c`  |
| 2196   | Layout 2 | `d2e25a1f433c`  |
| 2192   | Layout 2 | `d2e25a1f433c`  |
| 2189   | Layout 2 | `d2e25a1f433c`  |
| 2183   | Layout 2 | `d2e25a1f433c`  |
| 2179   | Layout 2 | `d2e25a1f433c`  |
| 2171   | Layout 2 | `d2e25a1f433c`  |
| 2163   | Layout 2 | `d2e25a1f433c`  |
| 2156   | Layout 2 | `d2e25a1f433c`  |
| 2151   | Layout 2 | `d2e25a1f433c`  |
| 2147   | Layout 2 | `d2e25a1f433c`  |
| 2142   | Layout 2 | `d2e25a1f433c`  |
| 2138   | Layout 2 | `d2e25a1f433c`  |
| 2134   | Layout 2 | `d2e25a1f433c`  |
| 2130   | Layout 2 | `d2e25a1f433c`  |
| 2122   | Layout 2 | `d2e25a1f433c`  |
| 2107   | Layout 2 | `d2e25a1f433c`  |
| 2098   | Layout 2 | `d2e25a1f433c`  |
| 2089   | Layout 2 | `d2e25a1f433c`  |
| 2081   | Layout 2 | `d2e25a1f433c`  |
| 2073   | Layout 2 | `d2e25a1f433c`  |
| 2067   | Layout 2 | `d2e25a1f433c`  |
| 2063   | Layout 2 | `d2e25a1f433c`  |
| 2059   | Layout 2 | `d2e25a1f433c`  |
| 2052   | Layout 2 | `d2e25a1f433c`  |
| 2044   | Layout 2 | `d2e25a1f433c`  |
| 2039   | Layout 2 | `d2e25a1f433c`  |
| 2032   | Layout 2 | `d2e25a1f433c`  |
| 2025   | Layout 2 | `d2e25a1f433c`  |
| 2011   | Layout 2 | `d2e25a1f433c`  |
| 2005   | Layout 2 | `d2e25a1f433c`  |
| 2000   | Layout 2 | `d2e25a1f433c`  |
| 1996   | Layout 2 | `d2e25a1f433c`  |
| 1991   | Layout 2 | `d2e25a1f433c`  |
| 1985   | Layout 2 | `d2e25a1f433c`  |
| 1980   | Layout 2 | `d2e25a1f433c`  |
| 1969   | Layout 2 | `d2e25a1f433c`  |
| 1964   | Layout 2 | `d2e25a1f433c`  |
| 1958   | Layout 2 | `d2e25a1f433c`  |
| 1950   | Layout 2 | `d2e25a1f433c`  |
| 1945   | Layout 2 | `d2e25a1f433c`  |
| 1937   | Layout 2 | `d2e25a1f433c`  |
| 1933   | Layout 2 | `d2e25a1f433c`  |
| 1927   | Layout 2 | `d2e25a1f433c`  |
| 1921   | Layout 2 | `d2e25a1f433c`  |
| 1914   | Layout 2 | `d2e25a1f433c`  |
| 1908   | Layout 2 | `d2e25a1f433c`  |
| 1897   | Layout 2 | `d2e25a1f433c`  |
| 1892   | Layout 2 | `d2e25a1f433c`  |
| 1886   | Layout 2 | `d2e25a1f433c`  |
| 1881   | Layout 2 | `d2e25a1f433c`  |
| 1871   | Layout 2 | `d2e25a1f433c`  |
| 1866   | Layout 2 | `d2e25a1f433c`  |
| 1862   | Layout 2 | `d2e25a1f433c`  |
| 1854   | Layout 2 | `d2e25a1f433c`  |
| 1846   | Layout 2 | `d2e25a1f433c`  |
| 1838   | Layout 2 | `d2e25a1f433c`  |
| 1832   | Layout 2 | `d2e25a1f433c`  |
| 1826   | Layout 2 | `d2e25a1f433c`  |
| 1822   | Layout 2 | `d2e25a1f433c`  |
| 1818   | Layout 2 | `d2e25a1f433c`  |
| 1804   | Layout 2 | `d2e25a1f433c`  |
| 1794   | Layout 2 | `d2e25a1f433c`  |
| 1790   | Layout 2 | `d2e25a1f433c`  |
| 1784   | Layout 2 | `d2e25a1f433c`  |
| 1774   | Layout 2 | `d2e25a1f433c`  |
| 1771   | Layout 2 | `d2e25a1f433c`  |
| 1762   | Layout 2 | `d2e25a1f433c`  |
| 1759   | Layout 2 | `d2e25a1f433c`  |
| 1754   | Layout 2 | `d2e25a1f433c`  |
| 1749   | Layout 2 | `d2e25a1f433c`  |
| 1743   | Layout 2 | `d2e25a1f433c`  |
| 1737   | Layout 2 | `d2e25a1f433c`  |
| 1731   | Layout 2 | `d2e25a1f433c`  |
| 1725   | Layout 2 | `d2e25a1f433c`  |
| 1717   | Layout 2 | `d2e25a1f433c`  |
| 1710   | Layout 2 | `d2e25a1f433c`  |
| 1704   | Layout 2 | `d2e25a1f433c`  |
| 1698   | Layout 2 | `d2e25a1f433c`  |
| 1690   | Layout 2 | `d2e25a1f433c`  |
| 1685   | Layout 2 | `d2e25a1f433c`  |
| 1680   | Layout 2 | `d2e25a1f433c`  |
| 1674   | Layout 2 | `d2e25a1f433c`  |
| 1668   | Layout 2 | `d2e25a1f433c`  |
| 1659   | Layout 2 | `d2e25a1f433c`  |
| 1649   | Layout 2 | `d2e25a1f433c`  |
| 1642   | Layout 2 | `d2e25a1f433c`  |
| 1636   | Layout 2 | `d2e25a1f433c`  |
| 1628   | Layout 2 | `d2e25a1f433c`  |
| 1622   | Layout 2 | `d2e25a1f433c`  |
| 1614   | Layout 2 | `d2e25a1f433c`  |
| 1608   | Layout 2 | `d2e25a1f433c`  |
| 1602   | Layout 2 | `d2e25a1f433c`  |
| 1598   | Layout 2 | `d2e25a1f433c`  |
| 1594   | Layout 2 | `d2e25a1f433c`  |
| 1590   | Layout 2 | `d2e25a1f433c`  |
| 1587   | Layout 2 | `d2e25a1f433c`  |
| 1584   | Layout 2 | `d2e25a1f433c`  |
| 1579   | Layout 2 | `d2e25a1f433c`  |
| 1572   | Layout 2 | `d2e25a1f433c`  |
| 1565   | Layout 2 | `d2e25a1f433c`  |
| 1559   | Layout 2 | `d2e25a1f433c`  |
| 1554   | Layout 2 | `d2e25a1f433c`  |
| 1547   | Layout 2 | `d2e25a1f433c`  |
| 1537   | Layout 2 | `d2e25a1f433c`  |
| 1529   | Layout 2 | `d2e25a1f433c`  |
| 1524   | Layout 2 | `d2e25a1f433c`  |
| 1519   | Layout 2 | `d2e25a1f433c`  |
| 1509   | Layout 2 | `d2e25a1f433c`  |
| 1506   | Layout 2 | `d2e25a1f433c`  |
| 1504   | Layout 2 | `d2e25a1f433c`  |
| 1500   | Layout 2 | `d2e25a1f433c`  |
| 1493   | Layout 2 | `d2e25a1f433c`  |
| 1489   | Layout 2 | `d2e25a1f433c`  |
| 1485   | Layout 2 | `d2e25a1f433c`  |
| 1481   | Layout 2 | `d2e25a1f433c`  |
| 1474   | Layout 2 | `d2e25a1f433c`  |
| 1466   | Layout 2 | `d2e25a1f433c`  |
| 1462   | Layout 2 | `d2e25a1f433c`  |
| 1459   | Layout 2 | `d2e25a1f433c`  |
| 1453   | Layout 1 | `d2e25a1f433c`  |
| 1450   | Layout 1 | `d2e25a1f433c`  |
| 1445   | Layout 1 | `d2e25a1f433c`  |
| 1439   | Layout 1 | `d2e25a1f433c`  |
| 1433   | Layout 1 | `d2e25a1f433c`  |
| 1430   | Layout 1 | `d2e25a1f433c`  |
| 1426   | Layout 1 | `d2e25a1f433c`  |
| 1421   | Layout 1 | `d2e25a1f433c`  |
| 1417   | No file  | `d2e25a1f433c`  |
| 1416   | No file  | `d2e25a1f433c`  |
| 1409   | No file  | `d2e25a1f433c`  |
| 1405   | No file  | `d2e25a1f433c`  |
| 1401   | No file  | `d2e25a1f433c`  |
| 1396   | No file  | `d2e25a1f433c`  |
| 1391   | No file  | `d2e25a1f433c`  |
| 1390   | No file  | `d2e25a1f433c`  |
| 1386   | No file  | `d2e25a1f433c`  |
| 1381   | No file  | `d2e25a1f433c`  |
| 1379   | No file  | `d2e25a1f433c`  |
| 1372   | No file  | `d2e25a1f433c`  |
| 1366   | No file  | `d2e25a1f433c`  |
| 1364   | No file  | `d2e25a1f433c`  |
| 1363   | No file  | `d2e25a1f433c`  |
| 1360   | No file  | `d2e25a1f433c`  |
| 1358   | No file  | `d2e25a1f433c`  |
| 1355   | No file  | `d2e25a1f433c`  |
| 1351   | No file  | `d2e25a1f433c`  |
| 1348   | No file  | `d2e25a1f433c`  |
| 1346   | No file  | `d2e25a1f433c`  |
| 1341   | No file  | `d2e25a1f433c`  |
| 1340   | No file  | `d2e25a1f433c`  |
| 1338   | No file  | `d2e25a1f433c`  |
| 1335   | No file  | `d2e25a1f433c`  |
| 1333   | No file  | `d2e25a1f433c`  |
| 1329   | No file  | `d2e25a1f433c`  |
| 1327   | No file  | `d2e25a1f433c`  |
| 1324   | No file  | `d2e25a1f433c`  |
| 1321   | No file  | `d2e25a1f433c`  |
| 1319   | No file  | `d2e25a1f433c`  |
| 1318   | No file  | `d2e25a1f433c`  |
| 1316   | No file  | `d2e25a1f433c`  |
| 1313   | No file  | `d2e25a1f433c`  |
| 1311   | No file  | `d2e25a1f433c`  |
| 1309   | No file  | `d2e25a1f433c`  |
| 1304   | No file  | `d2e25a1f433c`  |
| 1292   | No file  | `d2e25a1f433c`  |
| 1286   | No file  | `d2e25a1f433c`  |
| 1280   | No file  | `d2e25a1f433c`  |
| 1276   | No file  | `d2e25a1f433c`  |
| 1267   | No file  | `d2e25a1f433c`  |
| 1261   | No file  | `d2e25a1f433c`  |
| 1256   | No file  | `d2e25a1f433c`  |
| 1250   | No file  | `d2e25a1f433c`  |
| 1246   | No file  | `d2e25a1f433c`  |
| 1239   | No file  | `d2e25a1f433c`  |
| 1230   | No file  | `d2e25a1f433c`  |
| 1226   | No file  | `d2e25a1f433c`  |
| 1220   | No file  | `d2e25a1f433c`  |
| 1217   | No file  | `d2e25a1f433c`  |
| 1211   | No file  | `d2e25a1f433c`  |
| 1210   | No file  | `d2e25a1f433c`  |
| 1208   | No file  | `d2e25a1f433c`  |
| 1203   | No file  | `d2e25a1f433c`  |
| 1197   | No file  | `d2e25a1f433c`  |
| 1194   | No file  | `d2e25a1f433c`  |
| 1192   | No file  | `d2e25a1f433c`  |
| 1187   | No file  | `d2e25a1f433c`  |
| 1183   | No file  | `d2e25a1f433c`  |
| 1177   | No file  | `d2e25a1f433c`  |
| 1173   | No file  | `d2e25a1f433c`  |
| 1167   | No file  | `d2e25a1f433c`  |
| 1164   | No file  | `d2e25a1f433c`  |
| 1156   | No file  | `d2e25a1f433c`  |
| 1149   | No file  | `d2e25a1f433c`  |
| 1144   | No file  | `d2e25a1f433c`  |
| 1137   | No file  | `d2e25a1f433c`  |
| 1132   | No file  | `d2e25a1f433c`  |
| 1127   | No file  | `d2e25a1f433c`  |
| 1122   | No file  | `d2e25a1f433c`  |
| 1118   | No file  | `d2e25a1f433c`  |
| 1114   | No file  | `d2e25a1f433c`  |
| 1109   | No file  | `d2e25a1f433c`  |
| 1102   | No file  | `d2e25a1f433c`  |
| 1096   | No file  | `d2e25a1f433c`  |
| 1088   | No file  | `d2e25a1f433c`  |
| 1081   | No file  | `d2e25a1f433c`  |
| 1076   | No file  | `d2e25a1f433c`  |
| 1069   | No file  | `d2e25a1f433c`  |
| 1064   | No file  | `d2e25a1f433c`  |
| 1058   | No file  | `d2e25a1f433c`  |
| 1051   | No file  | `d2e25a1f433c`  |
| 1044   | No file  | `d2e25a1f433c`  |
| 1036   | No file  | `d2e25a1f433c`  |
| 1026   | No file  | `d2e25a1f433c`  |
| 1016   | No file  | `d2e25a1f433c`  |
| 1009   | No file  | `d2e25a1f433c`  |
| 1005   | No file  | `d2e25a1f433c`  |
| 1000   | No file  | `d2e25a1f433c`  |
| 998    | No file  | `d2e25a1f433c`  |
| 990    | No file  | `d2e25a1f433c`  |
| 979    | No file  | `d2e25a1f433c`  |
| 972    | No file  | `d2e25a1f433c`  |
| 963    | No file  | `d2e25a1f433c`  |
| 955    | No file  | `d2e25a1f433c`  |
| 946    | No file  | `d2e25a1f433c`  |
| 938    | No file  | `d2e25a1f433c`  |
| 927    | No file  | `d2e25a1f433c`  |
| 911    | No file  | `d2e25a1f433c`  |
| 904    | No file  | `d2e25a1f433c`  |
| 899    | No file  | `d2e25a1f433c`  |
| 894    | No file  | `d2e25a1f433c`  |
| 885    | No file  | `d2e25a1f433c`  |
| 879    | No file  | `d2e25a1f433c`  |
| 872    | No file  | `d2e25a1f433c`  |
| 864    | No file  | `d2e25a1f433c`  |
| 855    | No file  | `d2e25a1f433c`  |
| 853    | No file  | `d2e25a1f433c`  |
| 845    | No file  | `d2e25a1f433c`  |
| 837    | No file  | `d2e25a1f433c`  |
| 829    | No file  | `d2e25a1f433c`  |
| 822    | No file  | `d2e25a1f433c`  |
| 814    | No file  | `d2e25a1f433c`  |
| 805    | No file  | `d2e25a1f433c`  |
| 794    | No file  | `d2e25a1f433c`  |
| 787    | No file  | `d2e25a1f433c`  |
| 780    | No file  | `d2e25a1f433c`  |
| 771    | No file  | `d2e25a1f433c`  |
| 760    | No file  | `d2e25a1f433c`  |
| 748    | No file  | `d2e25a1f433c`  |
| 741    | No file  | `d2e25a1f433c`  |
| 736    | No file  | `d2e25a1f433c`  |
| 731    | No file  | `d2e25a1f433c`  |
| 723    | No file  | `d2e25a1f433c`  |
| 711    | No file  | `d2e25a1f433c`  |
| 707    | No file  | `d2e25a1f433c`  |
| 697    | No file  | `d2e25a1f433c`  |
| 689    | No file  | `d2e25a1f433c`  |
| 683    | No file  | `d2e25a1f433c`  |
| 678    | No file  | `d2e25a1f433c`  |
| 670    | No file  | `d2e25a1f433c`  |
| 661    | No file  | `d2e25a1f433c`  |
| 656    | No file  | `d2e25a1f433c`  |
| 652    | No file  | `d2e25a1f433c`  |
| 643    | No file  | `d2e25a1f433c`  |
| 637    | No file  | `d2e25a1f433c`  |
| 630    | No file  | `d2e25a1f433c`  |
| 627    | No file  | `d2e25a1f433c`  |
| 621    | No file  | `d2e25a1f433c`  |
| 617    | No file  | `d2e25a1f433c`  |
| 615    | No file  | `d2e25a1f433c`  |
| 606    | No file  | `d2e25a1f433c`  |
| 599    | No file  | `d2e25a1f433c`  |
| 592    | No file  | `d2e25a1f433c`  |
| 586    | No file  | `d2e25a1f433c`  |
| 577    | No file  | `d2e25a1f433c`  |
| 569    | No file  | `d2e25a1f433c`  |
| 561    | No file  | `d2e25a1f433c`  |
| 554    | No file  | `d2e25a1f433c`  |
| 542    | No file  | `d2e25a1f433c`  |
| 532    | No file  | `d2e25a1f433c`  |
| 531    | No file  | `d2e25a1f433c`  |
| 526    | No file  | `d2e25a1f433c`  |
| 521    | No file  | `d2e25a1f433c`  |
| 517    | No file  | `d2e25a1f433c`  |
| 510    | No file  | `d2e25a1f433c`  |
| 508    | No file  | `d2e25a1f433c`  |
| 504    | No file  | `d2e25a1f433c`  |
| 497    | No file  | `d2e25a1f433c`  |
| 491    | No file  | `d2e25a1f433c`  |
| 485    | No file  | `d2e25a1f433c`  |
| 478    | No file  | `d2e25a1f433c`  |
| 472    | No file  | `d2e25a1f433c`  |
| 466    | No file  | `d2e25a1f433c`  |
| 457    | No file  | `d2e25a1f433c`  |
| 452    | No file  | `d2e25a1f433c`  |
| 449    | No file  | `d2e25a1f433c`  |
| 435    | No file  | `d2e25a1f433c`  |

<!-- versions:end -->

## Companion Files

None. The handler names the quest from LOC type 18.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type              | Field              | Notes                              |
| ------------------- | ----------------- | ------------------ | ---------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR`                             |
| `+0x04`             | u32               | record_count       | Number of rows                     |
| `+0x08`             | Row[record_count] | records            | See Row                            |
| `records+0x00`      | u32               | camo_disable_count | Number of instance types, `1`      |
| `records+0x04`      | u16[camo_disable_count] | camo_disable_instance_types | Instance types that turn camouflage off, `4` on every client |
| `camo_disable_instance_types+0x00` | String Table      | string_table       | The limit messages                 |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`  |
| `string_table+0x04` | u32               | zero               | `0`                                |

### Row (16 bytes)

| Offset  | Type             | Field                   | Notes |
| ------- | ---------------- | ----------------------- | ----- |
| `+0x00` | u16              | instance_mode           | `0`; together with `instance_type` the row key |
| `+0x02` | u16              | instance_type           | `4` |
| `+0x04` | u32              | limited_character_level | Lowest character level, `56` |
| `+0x08` | u16              | limited_quest_group     | Quest chain of the required quest, `804` |
| `+0x0A` | u16              | limited_quest_id        | Quest number in that chain, `1` |
| `+0x0C` | u32              | limited_quest_string    | Index into `strings`: the message for a character that lacks the quest or the level |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `1` on client 3482 |
| `+0x04` | pstr[string_count] | strings      | Korean text, wide (`is_wide` 1); a `\n` is stored as the two characters `\` and `n` |

## Layout 1

The file ends after the rows, without the camouflage list. The row of every
client but 1450 asks for quest `8003, 2` and level 56, with a longer
message.

### File Layout

| Offset              | Type              | Field              | Notes                              |
| ------------------- | ----------------- | ------------------ | ---------------------------------- |
| `+0x00`             | char[4]           | magic              | `PABR`                             |
| `+0x04`             | u32               | record_count       | Number of rows                     |
| `+0x08`             | Row[record_count] | records            | Row of Layout 2                    |
| `records+0x00`      | String Table      | string_table       | String Table of Layout 2           |
| `string_table+0x00` | u32               | string_table_start |                                    |
| `string_table+0x04` | u32               | zero               | `0`                                |

## Field Names

The names follow the `InstanceCommonOption` sheet of the version 1784 server
datasheets (`InstanceType`, `InstanceMode`, `LimitedCharacterLevel`,
`LimitedQuestGroup`, `LimitedQuestID`, `LimitedQuestString`). The sheet has
one row, and every one of those six values equals the file of client 1784,
which is byte for byte the file of client 3482. The sheet's last column,
`ContentsGroupKey` (`7`), is not in the file.

`camo_disable_instance_types` is the `InstanceType` column (`4`) of the
`InstanceCamoDisableOption` sheet of the same server. The list follows all
rows, checked in the game code of client 1784.

## Notes

- The file has not changed from client 1784 to client 3482.
