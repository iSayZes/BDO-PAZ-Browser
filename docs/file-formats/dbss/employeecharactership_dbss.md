# `employeecharactership.dbss` Format

## Purpose

Ship settings per boat character: one row per rowboat, raft, sailboat,
frigate, caravel, galleass, carrack and guild galley with its sailor limit,
the number of sailor positions, its rations, the ration and cannonball
recovery values, the cannon and ship skill bar flags and the manual cannon
fire setup. The client Lua reads it through
`ToClient_EmployeeCharacterShipStaticStatusWrapper(characterKey)`.
Companion `employeecharactershipoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records       | Row bytes                |
| ------ | -------------- | ---------------------------------- | ----- | ------------- | ------------------------ |
| 3      | 3561 and later | `employeecharactership.dbss`       | 3,424 | 38 Ship Row   | 78 to 116, 90 on average |
| 3      | 3561 and later | `employeecharactershipoffset.dbss` | 460   | 38 Offset Row | 12                       |
| 2      | 1340 to 3537   | `employeecharactership.dbss`       | 3,348 | 38 Ship Row   | 76 to 114, 88 on average |
| 2      | 1340 to 3537   | `employeecharactershipoffset.dbss` | 384   | 38 Offset Row | 10                       |
| 1      | 1485 to 3133   | `employeecharactership.dbss`       | 3,652 | 38 Ship Row   | 84 to 122, 96 on average |
| 1      | 1485 to 3133   | `employeecharactershipoffset.dbss` | 384   | 38 Offset Row | 10                       |

| Layout | File                               | Known            | Unknown    |
| ------ | ---------------------------------- | ---------------- | ---------- |
| 3      | `employeecharactership.dbss`       | 3,424 B (100.0%) | 0 B (0.0%) |
| 3      | `employeecharactershipoffset.dbss` | 460 B (100.0%)   | 0 B (0.0%) |
| 2      | `employeecharactership.dbss`       | 3,348 B (100.0%) | 0 B (0.0%) |
| 2      | `employeecharactershipoffset.dbss` | 384 B (100.0%)   | 0 B (0.0%) |
| 1      | `employeecharactership.dbss`       | 3,652 B (100.0%) | 0 B (0.0%) |
| 1      | `employeecharactershipoffset.dbss` | 384 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `befdcd7abe71`  |
| 3561   | Layout 3             | `befdcd7abe71`  |
| 3537   | Layout 2             | `befdcd7abe71`  |
| 3483   | Layout 2             | `befdcd7abe71`  |
| 3482   | Layout 2             | `befdcd7abe71`  |
| 3474   | Layout 2             | `befdcd7abe71`  |
| 3473   | Layout 2             | `befdcd7abe71`  |
| 3464   | Layout 2             | `befdcd7abe71`  |
| 3458   | Layout 2             | `befdcd7abe71`  |
| 3454   | Layout 2             | `befdcd7abe71`  |
| 3444   | Layout 2             | `befdcd7abe71`  |
| 3435   | Layout 2             | `befdcd7abe71`  |
| 3426   | Layout 2             | `befdcd7abe71`  |
| 3418   | Layout 2             | `befdcd7abe71`  |
| 3412   | Layout 2             | `befdcd7abe71`  |
| 3402   | Layout 2             | `befdcd7abe71`  |
| 3396   | Layout 2             | `befdcd7abe71`  |
| 3387   | Layout 2             | `befdcd7abe71`  |
| 3381   | Layout 2             | `befdcd7abe71`  |
| 3373   | Layout 2             | `befdcd7abe71`  |
| 3364   | Layout 2             | `befdcd7abe71`  |
| 3356   | Layout 2             | `befdcd7abe71`  |
| 3349   | Layout 2             | `befdcd7abe71`  |
| 3342   | Layout 2             | `befdcd7abe71`  |
| 3335   | Layout 2             | `befdcd7abe71`  |
| 3326   | Layout 2             | `befdcd7abe71`  |
| 3321   | Layout 2             | `befdcd7abe71`  |
| 3314   | Layout 2             | `befdcd7abe71`  |
| 3303   | Layout 2             | `befdcd7abe71`  |
| 3302   | Layout 2             | `befdcd7abe71`  |
| 3293   | Layout 2             | `befdcd7abe71`  |
| 3283   | Layout 2             | `befdcd7abe71`  |
| 3275   | Layout 2             | `befdcd7abe71`  |
| 3267   | Layout 2             | `befdcd7abe71`  |
| 3258   | Layout 2             | `befdcd7abe71`  |
| 3251   | Layout 2             | `befdcd7abe71`  |
| 3242   | Layout 2             | `befdcd7abe71`  |
| 3235   | Layout 2             | `befdcd7abe71`  |
| 3229   | Layout 2             | `befdcd7abe71`  |
| 3212   | Layout 2             | `befdcd7abe71`  |
| 3203   | Layout 2             | `befdcd7abe71`  |
| 3193   | Layout 2             | `befdcd7abe71`  |
| 3186   | Layout 2             | `befdcd7abe71`  |
| 3177   | Layout 2             | `befdcd7abe71`  |
| 3169   | Layout 2             | `befdcd7abe71`  |
| 3158   | Layout 2             | `befdcd7abe71`  |
| 3151   | Layout 2             | `befdcd7abe71`  |
| 3144   | Layout 2             | `befdcd7abe71`  |
| 3133   | Layout 1             | `befdcd7abe71`  |
| 3125   | Layout 1             | `befdcd7abe71`  |
| 3118   | Layout 1             | `befdcd7abe71`  |
| 3111   | Layout 1             | `befdcd7abe71`  |
| 3103   | Layout 1             | `befdcd7abe71`  |
| 3095   | Layout 1             | `befdcd7abe71`  |
| 3086   | Layout 1             | `befdcd7abe71`  |
| 3072   | Layout 1             | `befdcd7abe71`  |
| 3062   | Layout 1             | `befdcd7abe71`  |
| 3052   | Layout 1             | `befdcd7abe71`  |
| 3045   | Layout 1             | `befdcd7abe71`  |
| 3037   | Layout 1             | `befdcd7abe71`  |
| 3030   | Layout 1             | `befdcd7abe71`  |
| 3021   | Layout 1             | `befdcd7abe71`  |
| 3012   | Layout 1             | `befdcd7abe71`  |
| 3002   | Layout 1             | `befdcd7abe71`  |
| 2995   | Layout 1             | `befdcd7abe71`  |
| 2987   | Layout 1             | `befdcd7abe71`  |
| 2978   | Layout 1             | `befdcd7abe71`  |
| 2970   | Layout 1             | `befdcd7abe71`  |
| 2959   | Layout 1             | `befdcd7abe71`  |
| 2951   | Layout 1             | `befdcd7abe71`  |
| 2942   | Layout 1             | `befdcd7abe71`  |
| 2935   | Layout 1             | `befdcd7abe71`  |
| 2932   | Layout 1             | `befdcd7abe71`  |
| 2923   | Layout 1             | `befdcd7abe71`  |
| 2919   | Layout 1             | `befdcd7abe71`  |
| 2907   | Layout 1             | `befdcd7abe71`  |
| 2900   | Layout 1             | `befdcd7abe71`  |
| 2891   | Layout 1             | `befdcd7abe71`  |
| 2882   | Layout 1             | `befdcd7abe71`  |
| 2872   | Layout 1             | `befdcd7abe71`  |
| 2863   | Layout 1             | `befdcd7abe71`  |
| 2855   | Layout 1             | `befdcd7abe71`  |
| 2849   | Layout 1             | `befdcd7abe71`  |
| 2844   | Layout 1             | `befdcd7abe71`  |
| 2834   | Layout 1             | `befdcd7abe71`  |
| 2825   | Layout 1             | `befdcd7abe71`  |
| 2819   | Layout 1             | `befdcd7abe71`  |
| 2811   | Layout 1             | `befdcd7abe71`  |
| 2803   | Layout 1             | `befdcd7abe71`  |
| 2794   | Layout 1             | `befdcd7abe71`  |
| 2783   | Layout 1             | `befdcd7abe71`  |
| 2774   | Layout 1             | `befdcd7abe71`  |
| 2765   | Layout 1             | `befdcd7abe71`  |
| 2756   | Layout 1             | `befdcd7abe71`  |
| 2750   | Layout 1             | `befdcd7abe71`  |
| 2743   | Layout 1             | `befdcd7abe71`  |
| 2736   | Layout 1             | `befdcd7abe71`  |
| 2726   | Layout 1             | `befdcd7abe71`  |
| 2717   | Layout 1             | `befdcd7abe71`  |
| 2709   | Layout 1             | `befdcd7abe71`  |
| 2703   | Layout 1             | `befdcd7abe71`  |
| 2695   | Layout 1             | `befdcd7abe71`  |
| 2684   | Layout 1             | `befdcd7abe71`  |
| 2672   | Layout 1             | `befdcd7abe71`  |
| 2665   | Layout 1             | `befdcd7abe71`  |
| 2657   | Layout 1             | `befdcd7abe71`  |
| 2649   | Layout 1             | `befdcd7abe71`  |
| 2644   | Layout 1             | `befdcd7abe71`  |
| 2637   | Layout 1             | `befdcd7abe71`  |
| 2629   | Layout 1             | `befdcd7abe71`  |
| 2619   | Layout 1             | `befdcd7abe71`  |
| 2612   | Layout 1             | `befdcd7abe71`  |
| 2606   | Layout 1             | `befdcd7abe71`  |
| 2602   | Layout 1             | `befdcd7abe71`  |
| 2601   | Layout 1             | `befdcd7abe71`  |
| 2592   | Layout 1             | `befdcd7abe71`  |
| 2583   | Layout 1             | `befdcd7abe71`  |
| 2575   | Layout 1             | `befdcd7abe71`  |
| 2567   | Layout 1             | `befdcd7abe71`  |
| 2560   | Layout 1             | `befdcd7abe71`  |
| 2553   | Layout 1             | `befdcd7abe71`  |
| 2545   | Layout 1             | `befdcd7abe71`  |
| 2538   | Layout 1             | `befdcd7abe71`  |
| 2529   | Layout 1             | `befdcd7abe71`  |
| 2519   | Layout 1             | `befdcd7abe71`  |
| 2513   | Layout 1             | `befdcd7abe71`  |
| 2510   | Layout 1             | `befdcd7abe71`  |
| 2507   | Layout 1             | `befdcd7abe71`  |
| 2503   | Layout 1             | `befdcd7abe71`  |
| 2498   | Layout 1             | `befdcd7abe71`  |
| 2492   | Layout 1             | `befdcd7abe71`  |
| 2487   | Layout 1             | `befdcd7abe71`  |
| 2480   | Layout 1             | `befdcd7abe71`  |
| 2474   | Layout 1             | `befdcd7abe71`  |
| 2468   | Layout 1             | `befdcd7abe71`  |
| 2460   | Layout 1             | `befdcd7abe71`  |
| 2453   | Layout 1             | `befdcd7abe71`  |
| 2444   | Layout 1             | `befdcd7abe71`  |
| 2438   | Layout 1             | `befdcd7abe71`  |
| 2434   | Layout 1             | `befdcd7abe71`  |
| 2429   | Layout 1             | `befdcd7abe71`  |
| 2421   | Layout 1             | `befdcd7abe71`  |
| 2414   | Layout 1             | `befdcd7abe71`  |
| 2407   | Layout 1             | `befdcd7abe71`  |
| 2401   | Layout 1             | `befdcd7abe71`  |
| 2397   | Layout 1             | `befdcd7abe71`  |
| 2393   | Layout 1             | `befdcd7abe71`  |
| 2384   | Layout 1             | `befdcd7abe71`  |
| 2378   | Layout 1             | `befdcd7abe71`  |
| 2372   | Layout 1             | `befdcd7abe71`  |
| 2358   | Layout 1             | `befdcd7abe71`  |
| 2352   | Layout 1             | `befdcd7abe71`  |
| 2347   | Layout 1             | `befdcd7abe71`  |
| 2343   | Layout 1             | `befdcd7abe71`  |
| 2335   | Layout 1             | `befdcd7abe71`  |
| 2327   | Layout 1             | `befdcd7abe71`  |
| 2324   | Layout 1             | `befdcd7abe71`  |
| 2319   | Layout 1             | `befdcd7abe71`  |
| 2313   | Layout 1             | `befdcd7abe71`  |
| 2308   | Layout 1             | `befdcd7abe71`  |
| 2302   | Layout 1             | `befdcd7abe71`  |
| 2295   | Layout 1             | `befdcd7abe71`  |
| 2290   | Layout 1             | `befdcd7abe71`  |
| 2284   | Layout 1             | `befdcd7abe71`  |
| 2276   | Layout 1             | `befdcd7abe71`  |
| 2269   | Layout 1             | `befdcd7abe71`  |
| 2259   | Layout 1             | `befdcd7abe71`  |
| 2250   | Layout 1             | `befdcd7abe71`  |
| 2243   | Layout 1             | `befdcd7abe71`  |
| 2235   | Layout 1             | `befdcd7abe71`  |
| 2229   | Layout 1             | `befdcd7abe71`  |
| 2224   | Layout 1             | `befdcd7abe71`  |
| 2218   | Layout 1             | `befdcd7abe71`  |
| 2215   | Layout 1             | `befdcd7abe71`  |
| 2207   | Layout 1             | `befdcd7abe71`  |
| 2203   | Layout 1             | `befdcd7abe71`  |
| 2196   | Layout 1             | `befdcd7abe71`  |
| 2192   | Layout 1             | `befdcd7abe71`  |
| 2189   | Layout 1             | `befdcd7abe71`  |
| 2183   | Layout 1             | `befdcd7abe71`  |
| 2179   | Layout 1             | `befdcd7abe71`  |
| 2171   | Layout 1             | `befdcd7abe71`  |
| 2163   | Layout 1             | `befdcd7abe71`  |
| 2156   | Layout 1             | `befdcd7abe71`  |
| 2151   | Layout 1             | `befdcd7abe71`  |
| 2147   | Layout 1             | `befdcd7abe71`  |
| 2142   | Layout 1             | `befdcd7abe71`  |
| 2138   | Layout 1             | `befdcd7abe71`  |
| 2134   | Layout 1             | `befdcd7abe71`  |
| 2130   | Layout 1             | `befdcd7abe71`  |
| 2122   | Layout 1             | `befdcd7abe71`  |
| 2107   | Layout 1             | `befdcd7abe71`  |
| 2098   | Layout 1             | `befdcd7abe71`  |
| 2089   | Layout 1             | `befdcd7abe71`  |
| 2081   | Layout 1             | `befdcd7abe71`  |
| 2073   | Layout 1             | `befdcd7abe71`  |
| 2067   | Layout 1             | `befdcd7abe71`  |
| 2063   | Layout 1             | `befdcd7abe71`  |
| 2059   | Layout 1             | `befdcd7abe71`  |
| 2052   | Layout 1             | `befdcd7abe71`  |
| 2044   | Layout 1             | `befdcd7abe71`  |
| 2039   | Layout 1             | `befdcd7abe71`  |
| 2032   | Layout 1             | `befdcd7abe71`  |
| 2025   | Layout 1             | `befdcd7abe71`  |
| 2011   | Layout 1             | `befdcd7abe71`  |
| 2005   | Layout 1             | `befdcd7abe71`  |
| 2000   | Layout 1             | `befdcd7abe71`  |
| 1996   | Layout 1             | `befdcd7abe71`  |
| 1991   | Layout 1             | `befdcd7abe71`  |
| 1985   | Layout 1             | `befdcd7abe71`  |
| 1980   | Layout 1             | `befdcd7abe71`  |
| 1969   | Layout 1             | `befdcd7abe71`  |
| 1964   | Layout 1             | `befdcd7abe71`  |
| 1958   | Layout 1             | `befdcd7abe71`  |
| 1950   | Layout 1             | `befdcd7abe71`  |
| 1945   | Layout 1             | `befdcd7abe71`  |
| 1937   | Layout 1             | `befdcd7abe71`  |
| 1933   | Layout 1             | `befdcd7abe71`  |
| 1927   | Layout 1             | `befdcd7abe71`  |
| 1921   | Layout 1             | `befdcd7abe71`  |
| 1914   | Layout 1             | `befdcd7abe71`  |
| 1908   | Layout 1             | `befdcd7abe71`  |
| 1897   | Layout 1             | `befdcd7abe71`  |
| 1892   | Layout 1             | `befdcd7abe71`  |
| 1886   | Layout 1             | `befdcd7abe71`  |
| 1881   | Layout 1             | `befdcd7abe71`  |
| 1871   | Layout 1             | `befdcd7abe71`  |
| 1866   | Layout 1             | `befdcd7abe71`  |
| 1862   | Layout 1             | `befdcd7abe71`  |
| 1854   | Layout 1             | `befdcd7abe71`  |
| 1846   | Layout 1             | `befdcd7abe71`  |
| 1838   | Layout 1             | `befdcd7abe71`  |
| 1832   | Layout 1             | `befdcd7abe71`  |
| 1826   | Layout 1             | `befdcd7abe71`  |
| 1822   | Layout 1             | `befdcd7abe71`  |
| 1818   | Layout 1             | `befdcd7abe71`  |
| 1804   | Layout 1             | `befdcd7abe71`  |
| 1794   | Layout 1             | `befdcd7abe71`  |
| 1790   | Layout 1             | `befdcd7abe71`  |
| 1784   | Layout 1             | `befdcd7abe71`  |
| 1774   | Layout 1             | `befdcd7abe71`  |
| 1771   | Layout 1             | `befdcd7abe71`  |
| 1762   | Layout 1             | `befdcd7abe71`  |
| 1759   | Layout 1             | `befdcd7abe71`  |
| 1754   | Layout 1             | `befdcd7abe71`  |
| 1749   | Layout 1             | `befdcd7abe71`  |
| 1743   | Layout 1             | `befdcd7abe71`  |
| 1737   | Layout 1             | `befdcd7abe71`  |
| 1731   | Layout 1             | `befdcd7abe71`  |
| 1725   | Layout 1             | `befdcd7abe71`  |
| 1717   | Layout 1             | `befdcd7abe71`  |
| 1710   | Layout 1             | `befdcd7abe71`  |
| 1704   | Layout 1             | `befdcd7abe71`  |
| 1698   | Layout 1             | `befdcd7abe71`  |
| 1690   | Layout 1             | `befdcd7abe71`  |
| 1685   | Layout 1             | `befdcd7abe71`  |
| 1680   | Layout 1             | `befdcd7abe71`  |
| 1674   | Layout 1             | `befdcd7abe71`  |
| 1668   | Layout 1             | `befdcd7abe71`  |
| 1659   | Layout 1             | `befdcd7abe71`  |
| 1649   | Layout 1             | `befdcd7abe71`  |
| 1642   | Layout 1             | `befdcd7abe71`  |
| 1636   | Layout 1             | `befdcd7abe71`  |
| 1628   | Layout 1             | `befdcd7abe71`  |
| 1622   | Layout 1             | `befdcd7abe71`  |
| 1614   | Layout 1             | `befdcd7abe71`  |
| 1608   | Layout 1             | `befdcd7abe71`  |
| 1602   | Layout 1             | `befdcd7abe71`  |
| 1598   | Layout 1             | `befdcd7abe71`  |
| 1594   | Layout 1             | `befdcd7abe71`  |
| 1590   | Layout 1             | `befdcd7abe71`  |
| 1587   | Layout 1             | `befdcd7abe71`  |
| 1584   | Layout 1             | `befdcd7abe71`  |
| 1579   | Layout 1             | `befdcd7abe71`  |
| 1572   | Layout 1             | `befdcd7abe71`  |
| 1565   | Layout 1             | `befdcd7abe71`  |
| 1559   | Layout 1             | `befdcd7abe71`  |
| 1554   | Layout 1             | `befdcd7abe71`  |
| 1547   | Layout 1             | `befdcd7abe71`  |
| 1537   | Layout 1             | `befdcd7abe71`  |
| 1529   | Layout 1             | `befdcd7abe71`  |
| 1524   | Layout 1             | `befdcd7abe71`  |
| 1519   | Layout 1             | `befdcd7abe71`  |
| 1509   | Layout 1             | `befdcd7abe71`  |
| 1506   | Layout 1             | `befdcd7abe71`  |
| 1504   | Layout 1             | `befdcd7abe71`  |
| 1500   | Layout 1             | `befdcd7abe71`  |
| 1493   | Layout 1             | `befdcd7abe71`  |
| 1489   | Layout 1             | `befdcd7abe71`  |
| 1485   | Layout 1             | `befdcd7abe71`  |
| 1481   | Layout 2             | `befdcd7abe71`  |
| 1474   | Layout 2             | `befdcd7abe71`  |
| 1466   | Layout 2             | `befdcd7abe71`  |
| 1462   | Layout 2             | `befdcd7abe71`  |
| 1459   | Layout 2             | `befdcd7abe71`  |
| 1453   | Layout 2             | `befdcd7abe71`  |
| 1450   | Layout 2             | `befdcd7abe71`  |
| 1445   | Layout 2             | `befdcd7abe71`  |
| 1439   | Layout 2             | `befdcd7abe71`  |
| 1433   | Layout 2             | `befdcd7abe71`  |
| 1430   | Layout 2             | `befdcd7abe71`  |
| 1426   | Layout 2             | `befdcd7abe71`  |
| 1421   | Layout 2             | `befdcd7abe71`  |
| 1417   | Layout 2             | `befdcd7abe71`  |
| 1416   | Layout 2             | `befdcd7abe71`  |
| 1409   | Layout 2             | `befdcd7abe71`  |
| 1405   | Layout 2             | `befdcd7abe71`  |
| 1401   | Layout 2             | `befdcd7abe71`  |
| 1396   | Layout 2             | `befdcd7abe71`  |
| 1391   | Layout 2             | `befdcd7abe71`  |
| 1390   | Layout 2             | `befdcd7abe71`  |
| 1386   | Layout 2             | `befdcd7abe71`  |
| 1381   | Layout 2             | `befdcd7abe71`  |
| 1379   | Layout 2             | `befdcd7abe71`  |
| 1372   | Layout 2             | `befdcd7abe71`  |
| 1366   | Layout 2             | `befdcd7abe71`  |
| 1364   | Layout 2             | `befdcd7abe71`  |
| 1363   | Layout 2             | `befdcd7abe71`  |
| 1360   | Layout 2             | `befdcd7abe71`  |
| 1358   | Layout 2             | `befdcd7abe71`  |
| 1355   | Layout 2             | `befdcd7abe71`  |
| 1351   | Layout 2             | `befdcd7abe71`  |
| 1348   | Layout 2             | `befdcd7abe71`  |
| 1346   | Layout 2             | `befdcd7abe71`  |
| 1341   | Layout 2             | `befdcd7abe71`  |
| 1340   | Layout 2             | `befdcd7abe71`  |
| 1338   | No documented layout | `befdcd7abe71`  |
| 1335   | No documented layout | `befdcd7abe71`  |
| 1333   | No documented layout | `befdcd7abe71`  |
| 1329   | No documented layout | `befdcd7abe71`  |
| 1327   | No documented layout | `befdcd7abe71`  |
| 1324   | No documented layout | `befdcd7abe71`  |
| 1321   | No documented layout | `befdcd7abe71`  |
| 1319   | No documented layout | `befdcd7abe71`  |
| 1318   | No documented layout | `befdcd7abe71`  |
| 1316   | No documented layout | `befdcd7abe71`  |
| 1313   | No documented layout | `befdcd7abe71`  |
| 1311   | No documented layout | `befdcd7abe71`  |
| 1309   | No documented layout | `befdcd7abe71`  |
| 1304   | No documented layout | `befdcd7abe71`  |
| 1292   | No documented layout | `befdcd7abe71`  |
| 1286   | No documented layout | `befdcd7abe71`  |
| 1280   | No documented layout | `befdcd7abe71`  |
| 1276   | No documented layout | `befdcd7abe71`  |
| 1267   | No documented layout | `befdcd7abe71`  |
| 1261   | No file              | `befdcd7abe71`  |
| 1256   | No file              | `befdcd7abe71`  |
| 1250   | No file              | `befdcd7abe71`  |
| 1246   | No file              | `befdcd7abe71`  |
| 1239   | No file              | `befdcd7abe71`  |
| 1230   | No file              | `befdcd7abe71`  |
| 1226   | No file              | `befdcd7abe71`  |
| 1220   | No file              | `befdcd7abe71`  |
| 1217   | No file              | `befdcd7abe71`  |
| 1211   | No file              | `befdcd7abe71`  |
| 1210   | No file              | `befdcd7abe71`  |
| 1208   | No file              | `befdcd7abe71`  |
| 1203   | No file              | `befdcd7abe71`  |
| 1197   | No file              | `befdcd7abe71`  |
| 1194   | No file              | `befdcd7abe71`  |
| 1192   | No file              | `befdcd7abe71`  |
| 1187   | No file              | `befdcd7abe71`  |
| 1183   | No file              | `befdcd7abe71`  |
| 1177   | No file              | `befdcd7abe71`  |
| 1173   | No file              | `befdcd7abe71`  |
| 1167   | No file              | `befdcd7abe71`  |
| 1164   | No file              | `befdcd7abe71`  |
| 1156   | No file              | `befdcd7abe71`  |
| 1149   | No file              | `befdcd7abe71`  |
| 1144   | No file              | `befdcd7abe71`  |
| 1137   | No file              | `befdcd7abe71`  |
| 1132   | No file              | `befdcd7abe71`  |
| 1127   | No file              | `befdcd7abe71`  |
| 1122   | No file              | `befdcd7abe71`  |
| 1118   | No file              | `befdcd7abe71`  |
| 1114   | No file              | `befdcd7abe71`  |
| 1109   | No file              | `befdcd7abe71`  |
| 1102   | No file              | `befdcd7abe71`  |
| 1096   | No file              | `befdcd7abe71`  |
| 1088   | No file              | `befdcd7abe71`  |
| 1081   | No file              | `befdcd7abe71`  |
| 1076   | No file              | `befdcd7abe71`  |
| 1069   | No file              | `befdcd7abe71`  |
| 1064   | No file              | `befdcd7abe71`  |
| 1058   | No file              | `befdcd7abe71`  |
| 1051   | No file              | `befdcd7abe71`  |
| 1044   | No file              | `befdcd7abe71`  |
| 1036   | No file              | `befdcd7abe71`  |
| 1026   | No file              | `befdcd7abe71`  |
| 1016   | No file              | `befdcd7abe71`  |
| 1009   | No file              | `befdcd7abe71`  |
| 1005   | No file              | `befdcd7abe71`  |
| 1000   | No file              | `befdcd7abe71`  |
| 998    | No file              | `befdcd7abe71`  |
| 990    | No file              | `befdcd7abe71`  |
| 979    | No file              | `befdcd7abe71`  |
| 972    | No file              | `befdcd7abe71`  |
| 963    | No file              | `befdcd7abe71`  |
| 955    | No file              | `befdcd7abe71`  |
| 946    | No file              | `befdcd7abe71`  |
| 938    | No file              | `befdcd7abe71`  |
| 927    | No file              | `befdcd7abe71`  |
| 911    | No file              | `befdcd7abe71`  |
| 904    | No file              | `befdcd7abe71`  |
| 899    | No file              | `befdcd7abe71`  |
| 894    | No file              | `befdcd7abe71`  |
| 885    | No file              | `befdcd7abe71`  |
| 879    | No file              | `befdcd7abe71`  |
| 872    | No file              | `befdcd7abe71`  |
| 864    | No file              | `befdcd7abe71`  |
| 855    | No file              | `befdcd7abe71`  |
| 853    | No file              | `befdcd7abe71`  |
| 845    | No file              | `befdcd7abe71`  |
| 837    | No file              | `befdcd7abe71`  |
| 829    | No file              | `befdcd7abe71`  |
| 822    | No file              | `befdcd7abe71`  |
| 814    | No file              | `befdcd7abe71`  |
| 805    | No file              | `befdcd7abe71`  |
| 794    | No file              | `befdcd7abe71`  |
| 787    | No file              | `befdcd7abe71`  |
| 780    | No file              | `befdcd7abe71`  |
| 771    | No file              | `befdcd7abe71`  |
| 760    | No file              | `befdcd7abe71`  |
| 748    | No file              | `befdcd7abe71`  |
| 741    | No file              | `befdcd7abe71`  |
| 736    | No file              | `befdcd7abe71`  |
| 731    | No file              | `befdcd7abe71`  |
| 723    | No file              | `befdcd7abe71`  |
| 711    | No file              | `befdcd7abe71`  |
| 707    | No file              | `befdcd7abe71`  |
| 697    | No file              | `befdcd7abe71`  |
| 689    | No file              | `befdcd7abe71`  |
| 683    | No file              | `befdcd7abe71`  |
| 678    | No file              | `befdcd7abe71`  |
| 670    | No file              | `befdcd7abe71`  |
| 661    | No file              | `befdcd7abe71`  |
| 656    | No file              | `befdcd7abe71`  |
| 652    | No file              | `befdcd7abe71`  |
| 643    | No file              | `befdcd7abe71`  |
| 637    | No file              | `befdcd7abe71`  |
| 630    | No file              | `befdcd7abe71`  |
| 627    | No file              | `befdcd7abe71`  |
| 621    | No file              | `befdcd7abe71`  |
| 617    | No file              | `befdcd7abe71`  |
| 615    | No file              | `befdcd7abe71`  |
| 606    | No file              | `befdcd7abe71`  |
| 599    | No file              | `befdcd7abe71`  |
| 592    | No file              | `befdcd7abe71`  |
| 586    | No file              | `befdcd7abe71`  |
| 577    | No file              | `befdcd7abe71`  |
| 569    | No file              | `befdcd7abe71`  |
| 561    | No file              | `befdcd7abe71`  |
| 554    | No file              | `befdcd7abe71`  |
| 542    | No file              | `befdcd7abe71`  |
| 532    | No file              | `befdcd7abe71`  |
| 531    | No file              | `befdcd7abe71`  |
| 526    | No file              | `befdcd7abe71`  |
| 521    | No file              | `befdcd7abe71`  |
| 517    | No file              | `befdcd7abe71`  |
| 510    | No file              | `befdcd7abe71`  |
| 508    | No file              | `befdcd7abe71`  |
| 504    | No file              | `befdcd7abe71`  |
| 497    | No file              | `befdcd7abe71`  |
| 491    | No file              | `befdcd7abe71`  |
| 485    | No file              | `befdcd7abe71`  |
| 478    | No file              | `befdcd7abe71`  |
| 472    | No file              | `befdcd7abe71`  |
| 466    | No file              | `befdcd7abe71`  |
| 457    | No file              | `befdcd7abe71`  |
| 452    | No file              | `befdcd7abe71`  |
| 449    | No file              | `befdcd7abe71`  |
| 435    | No file              | `befdcd7abe71`  |

<!-- versions:end -->

## Companion Files

| File                                              | Required | Role                                                                 |
| ------------------------------------------------- | -------- | -------------------------------------------------------------------- |
| `employeecharactershipoffset.dbss`                | Optional | `character_key -> (data_offset, data_size)` of every row; the rows sit back to back and can be walked without it |
| [`characterstatic.dbss`](characterstatic_dbss.md) | Optional | The character a `character_key` names; the handler links each key to its row |

Ship names come from LOC type 6, `str_id1` = `character_key`, `str_id4` 0
("Epheria Caravel" for `31048`).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key` to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 2.

### File Layout

| Offset  | Type            | Field | Notes                                         |
| ------- | --------------- | ----- | --------------------------------------------- |
| `+0x00` | u32             | count | Number of rows; `38` on client 3474           |
| `+0x04` | Ship Row[count] | rows  | Back to back to the end of the file; see Ship Row |

### Ship Row (variable: 78 bytes + condition text)

| Offset  | Type  | Field                                           | Notes                                                        |
| ------- | ----- | ----------------------------------------------- | ------------------------------------------------------------ |
| `+0x00` | u32   | character_key                                   | Boat character; unique per row, the index key                |
| `+0x04` | u32   | employee_max                                    | `0` to `150`; see Notes                                      |
| `+0x08` | u32   | employee_spawn_count                            | `0`, `1`, `3` or `5`; see Notes                              |
| `+0x0C` | u32   | food_max                                        | `10000` to `3000000`                                         |
| `+0x10` | u32   | ocean_ship_cannon_setup                         | `0` to `2000`; `0` on boats without cannons                  |
| `+0x14` | f32   | ship_food_recovery                              | `0` to `5.0`; see Notes                                      |
| `+0x18` | f32   | ship_cannon_recovery                            | `0` or `1000`; see Notes                                     |
| `+0x1C` | f32   | damage_diagram_restoration_cost                 | Whole numbers from `100000` to `100000000`, `0` on boats without cannons |
| `+0x20` | f32   | ocean_ship_angle                                | `0.0` on every row                                           |
| `+0x24` | f32   | ocean_ship_wind                                 | `0.0` on every row                                           |
| `+0x28` | u8    | is_summon_full                                  | `0` or `1`                                                   |
| `+0x29` | u8    | new_cannon_ship_ui                              | `0` or `1`                                                   |
| `+0x2A` | u8    | new_cannon_count                                | `0` to `18`                                                  |
| `+0x2B` | f32   | new_cannon_speed                                | Whole numbers from `10` to `17`, `0` on boats without cannons |
| `+0x2F` | u8    | ocean_ship_skill_ui                             | `0` or `1`                                                   |
| `+0x30` | u8    | manual_cannon_fire                              | `0` or `1`                                                   |
| `+0x31` | f32   | manual_cannon_fire_min_length                   | `0` or `3000`                                                |
| `+0x35` | f32   | manual_cannon_fire_max_length                   | `0`, `15000` or `20000`                                      |
| `+0x39` | f32   | manual_cannon_fire_random_dist                  | `0` or `300`                                                 |
| `+0x3D` | f32   | manual_cannon_fire_random_pos                   | `0` or `100`                                                 |
| `+0x41` | u32   | manual_cannon_fire_max_angle                    | `0` or `10`                                                  |
| `+0x45` | u8    | manual_cannon_fire_decrease_cool_time           | `0` or `1`                                                   |
| `+0x46` | str16 | manual_cannon_fire_decrease_cool_time_condition | Condition script, `getlifelevel(9)>80;` or empty; see Notes  |

The value ranges are from client 3474. A row with an empty condition is
78 bytes, one with `getlifelevel(9)>80;` 116 bytes. The rows are sorted
neither by key nor in index order.

### `employeecharactershipoffset.dbss`

| Offset  | Type              | Field | Notes                                       |
| ------- | ----------------- | ----- | ------------------------------------------- |
| `+0x00` | u32               | count | Equals the `employeecharactership.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer; see Offset Row        |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                               |
| ------- | ---- | ------------- | --------------------------------------------------- |
| `+0x00` | u32  | character_key | Key of the row it points at                         |
| `+0x04` | u32  | data_offset   | Absolute offset of the row start, at `character_key` |
| `+0x08` | u32  | data_size     | Row size in bytes, key included                     |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in neither key nor file order (9048, 9032, 9096, 31048 on client
3474); on clients 1784 and 3474 every index row points at the row with its
key and covers it exactly.

## Layout 2

`character_key` is a u16.

### Ship Row (variable: 76 bytes + condition text)

| Offset  | Type  | Field                                           | Notes |
| ------- | ----- | ----------------------------------------------- | ----- |
| `+0x00` | u16   | character_key                                   |       |
| `+0x02` | u32   | employee_max                                    |       |
| `+0x06` | u32   | employee_spawn_count                            |       |
| `+0x0A` | u32   | food_max                                        |       |
| `+0x0E` | u32   | ocean_ship_cannon_setup                         |       |
| `+0x12` | f32   | ship_food_recovery                              |       |
| `+0x16` | f32   | ship_cannon_recovery                            |       |
| `+0x1A` | f32   | damage_diagram_restoration_cost                 |       |
| `+0x1E` | f32   | ocean_ship_angle                                |       |
| `+0x22` | f32   | ocean_ship_wind                                 |       |
| `+0x26` | u8    | is_summon_full                                  |       |
| `+0x27` | u8    | new_cannon_ship_ui                              |       |
| `+0x28` | u8    | new_cannon_count                                |       |
| `+0x29` | f32   | new_cannon_speed                                |       |
| `+0x2D` | u8    | ocean_ship_skill_ui                             |       |
| `+0x2E` | u8    | manual_cannon_fire                              |       |
| `+0x2F` | f32   | manual_cannon_fire_min_length                   |       |
| `+0x33` | f32   | manual_cannon_fire_max_length                   |       |
| `+0x37` | f32   | manual_cannon_fire_random_dist                  |       |
| `+0x3B` | f32   | manual_cannon_fire_random_pos                   |       |
| `+0x3F` | u32   | manual_cannon_fire_max_angle                    |       |
| `+0x43` | u8    | manual_cannon_fire_decrease_cool_time           |       |
| `+0x44` | str16 | manual_cannon_fire_decrease_cool_time_condition |       |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                               |
| ------- | ---- | ------------- | --------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 1

### Ship Row (variable: 84 bytes + condition text)

| Offset                                                 | Type  | Field                                           | Notes                                                        |
| ------------------------------------------------------ | ----- | ----------------------------------------------- | ------------------------------------------------------------ |
| `+0x00`                                                | u16   | character_key                                   | Boat character                                               |
| `+0x02`                                                | u32   | employee_max                                    |                                                              |
| `+0x06`                                                | u32   | employee_spawn_count                            |                                                              |
| `+0x0A`                                                | u32   | food_max                                        |                                                              |
| `+0x0E`                                                | u32   | ocean_ship_cannon_setup                         |                                                              |
| `+0x12`                                                | f32   | ship_food_recovery                              |                                                              |
| `+0x16`                                                | f32   | ship_cannon_recovery                            |                                                              |
| `+0x1A`                                                | f32   | damage_diagram_restoration_cost                 |                                                              |
| `+0x1E`                                                | f32   | ocean_ship_angle                                | `0` on every row (client 1784)                               |
| `+0x22`                                                | f32   | ocean_ship_wind                                 | `0` on every row (client 1784)                               |
| `+0x26`                                                | u8    | is_summon_full                                  |                                                              |
| `+0x27`                                                | u8    | new_cannon_ship_ui                              |                                                              |
| `+0x28`                                                | u8    | new_cannon_count                                |                                                              |
| `+0x29`                                                | f32   | new_cannon_speed                                |                                                              |
| `+0x2D`                                                | u8    | ocean_ship_skill_ui                             |                                                              |
| `+0x2E`                                                | u8    | manual_cannon_fire                              |                                                              |
| `+0x2F`                                                | f32   | manual_cannon_fire_min_length                   |                                                              |
| `+0x33`                                                | f32   | manual_cannon_fire_max_length                   |                                                              |
| `+0x37`                                                | f32   | manual_cannon_fire_random_dist                  |                                                              |
| `+0x3B`                                                | f32   | manual_cannon_fire_random_pos                   |                                                              |
| `+0x3F`                                                | u32   | manual_cannon_fire_max_angle                    |                                                              |
| `+0x43`                                                | u8    | manual_cannon_fire_decrease_cool_time           |                                                              |
| `+0x44`                                                | str16 | manual_cannon_fire_decrease_cool_time_condition |                                                              |
| `manual_cannon_fire_decrease_cool_time_condition+0x00` | f32   | ship_food_tent_recovery                         | Equal to `ship_food_recovery` on every row of every client   |
| `manual_cannon_fire_decrease_cool_time_condition+0x04` | f32   | ship_cannon_tent_recovery                       | Equal to `ship_cannon_recovery` on every row of every client |

Every row is 8 bytes longer than in Layout 2: the two f32 after the
condition are gone on client 3474. Client 1784 has 36 rows; client 3474
adds `9124` (Improved Galley) and `31025` (Panokseon).

## Field Names

The row is the `CharacterShip_Setup` sheet of the version 1784 server
datasheets, matched by `CharacterKey`. All 36 sheet keys are rows on both
clients. The f32 fields hold the sheet's numbers as floats
(`DamageDiagramRestorationCost` `1000000` is `1000000.0`), and an empty
sheet cell is `0` in the file.

| Field                                           | Column                                      | Same value (client 1784) | Same value (client 3474) |
| ----------------------------------------------- | ------------------------------------------- | ------------------------ | ------------------------ |
| employee_max                                    | `EmployeeMax`                               | 29 of 36                 | 29 of 36                 |
| employee_spawn_count                            | `EmployeeSpawnCount`                        | 36 of 36                 | 36 of 36                 |
| food_max                                        | `FoodMax`                                   | 36 of 36                 | 36 of 36                 |
| ocean_ship_cannon_setup                         | `OceanShipCannonSetup`                      | 36 of 36                 | 35 of 36                 |
| ship_food_recovery                              | `ShipFoodRecovery`                          | 36 of 36                 | 35 of 36                 |
| ship_cannon_recovery                            | `ShipCannonRecovery`                        | 36 of 36                 | 36 of 36                 |
| damage_diagram_restoration_cost                 | `DamageDiagramRestorationCost`              | 36 of 36                 | 35 of 36                 |
| is_summon_full                                  | `IsSummonFull`                              | 36 of 36                 | 36 of 36                 |
| new_cannon_ship_ui                              | `NewCannonShipUI`                           | 36 of 36                 | 36 of 36                 |
| new_cannon_count                                | `NewCannonCount`                            | 36 of 36                 | 35 of 36                 |
| new_cannon_speed                                | `NewCannonSpeed`                            | 36 of 36                 | 35 of 36                 |
| ocean_ship_skill_ui                             | `OceanShipSkillUI`                          | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire                              | `ManualCannonFire`                          | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire_min_length                   | `ManualCannonFireMinLength`                 | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire_max_length                   | `ManualCannonFireMaxLength`                 | 36 of 36                 | 35 of 36                 |
| manual_cannon_fire_random_dist                  | `ManualCannonFireRandomDist`                | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire_random_pos                   | `ManualCannonFireRandomPos`                 | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire_max_angle                    | `ManualCannonFireMaxAngle`                  | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire_decrease_cool_time           | `ManualCannonFireDecreaseCoolTime`          | 36 of 36                 | 36 of 36                 |
| manual_cannon_fire_decrease_cool_time_condition | `ManualCannonFireDecreaseCoolTimeCondition` | 36 of 36                 | 36 of 36                 |

The seven `EmployeeMax` misses are the Carracks `31045`, `31054` to `31057`,
`31084` and `31085`: the bexcel holds `50` where the
`DataSheet_EmployeeDataTable.xlsx` sheet of the version 1784 server
datasheets and the client 1784 file hold `100`. Client 3474 keeps `100` on
`31045` and raises the other six to `110`. The other client 3474 misses are
all `31020` (Epheria Galleon), retuned after client 1784: cannon setup
`1800` to `2000`, ration recovery `1.25` to `1.5`, restoration cost `100000`
to `100000000`, `12` to `8` cannons, cannon speed `16` to `10` and maximum
fire length `20000` to `15000`.

`NewCannonShipUI` and `ManualCannonFire` hold the same value on every row,
and so do `ManualCannonFireDecreaseCoolTime` and both of them on all but
one row. From `is_summon_full` on, the row keeps the sheet's column order,
which places `new_cannon_ship_ui` right after `is_summon_full` and
`manual_cannon_fire` right after `ocean_ship_skill_ui`.

The two f32 after the condition in Layout 1 are the sheet's
`ShipFoodTentRecovery` and `ShipCannonTentRecovery`. They equal
`ShipFoodRecovery` and `ShipCannonRecovery` on every row of the sheet and of
clients 1485 to 3133, so the values cannot tell the two pairs apart. The order
in the game code of client 1784 does: the plain pair is written before the
condition and the tent pair after it. The client Lua
names its getters `getRecoveryFoodCount()` and `getRecoveryCannonCount()`,
without the tent. `OceanShipAngle` and `OceanShipWind` are empty in every
row of the sheet, and the game code of client 1784 puts them between
`damage_diagram_restoration_cost` and `is_summon_full` as f32. `ContentsGroupKey` has no place in the row.

## Notes

- The client Lua calls these getters on the wrapper:
  `getEmployeeMaxCost()` (the sailor manager menu of the wharf shows only
  for a ship above `0`, `panel_dialog_servantlist_all_1.luac`),
  `getRecoveryFoodCount()` and `getRecoveryCannonCount()` (the repair and
  supply price is missing rations times the first plus missing cannonballs
  times the second, `panel_dialog_servantlist_all_2.luac`),
  `getIsSummonFull()`, `getOceanShipSkillUI()` (the ship skill bar for the
  captain's seat, `horsemp.luac`), `getCannonCount()` and
  `getCannonReloadSec()` (the ship upgrade window,
  `panel_window_servantupgradeinfo_1.luac`). The Lua does not show which
  field a getter reads; by name, `getEmployeeMaxCost()` is `employee_max`
  and the two recovery getters are `ship_food_recovery` and
  `ship_cannon_recovery`.
- The condition `getlifelevel(9)>80;` tests life type 9, `sail` in
  `CppEnums.LifeExperienceType` (`global_define_cpp_enum.luac`): Sailing
  level above 80. On client 3474 the 12 rows with a condition are the 12
  rows with manual cannon fire lengths.
- `employee_spawn_count` equals the number of rows per `CharacterKey` in the
  `EmployeeShipSpawnPosition_Table` sheet of the version 1784 server
  datasheets (1 for the Epheria Sailboat, 3 for the Caravel and Galleass, 5
  for the Carracks). The client compiles that sheet to
  [`employeeclientspawn.dbss`](employeeclientspawn_dbss.md), where 12 of the
  13 ships with a count above `0` have that many rows on client 3474; the
  Panokseon (`31025`, count 5) has none.
- On client 3474, 15 rows hold only `food_max` and `is_summon_full`: the
  rowboats, rafts, fishing boats, the three Epheria Cogs and the Trader
  (`9096`). `is_summon_full` is `1` on all of them but the Trader, and on
  the Old Bartali Sailboat (`31015`), and `0` everywhere else.
