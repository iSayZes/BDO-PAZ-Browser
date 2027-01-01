# `employeespawninfo.dbss` Format

## Purpose

Hire data of the sailors that wait in Velia, Port Epheria and Iliya Island (the client calls sailors "employees"). One row per sailor character `59053` to `59072`: its sailor ID in `employeestaticstatus.bss`, the `employeespawnposition.dbss` spots it can appear on, the item a hire costs, and the line the sailor says when it agrees to be hired or turns the player down. Companion `employeespawninfooffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records                      | Row bytes                  |
| ------ | -------------- | ------------------------------ | ----- | ---------------------------- | -------------------------- |
| 3      | 3561 and later | `employeespawninfo.dbss`       | 3,742 | 20 Sailor Row, 20 Hire Block | 138 to 238, 187 on average |
| 3      | 3561 and later | `employeespawninfooffset.dbss` | 244   | 20 Offset Row                | 12                         |
| 2      | 1280 to 3537   | `employeespawninfo.dbss`       | 3,702 | 20 Hire Block, 20 Sailor Row | 44                         |
| 2      | 1280 to 3537   | `employeespawninfooffset.dbss` | 204   | 20 Offset Row                | 10                         |
| 1      | 1267 to 1276   | `employeespawninfo.dbss`       | 2,676 | 15 Hire Block, 15 Sailor Row | 44                         |
| 1      | 1267 to 1276   | `employeespawninfooffset.dbss` | 154   | 15 Offset Row                | 10                         |

| Layout | File                           | Known            | Unknown    |
| ------ | ------------------------------ | ---------------- | ---------- |
| 3      | `employeespawninfo.dbss`       | 3,742 B (100.0%) | 0 B (0.0%) |
| 3      | `employeespawninfooffset.dbss` | 244 B (100.0%)   | 0 B (0.0%) |
| 2      | `employeespawninfo.dbss`       | 3,702 B (100.0%) | 0 B (0.0%) |
| 2      | `employeespawninfooffset.dbss` | 204 B (100.0%)   | 0 B (0.0%) |
| 1      | `employeespawninfo.dbss`       | 2,676 B (100.0%) | 0 B (0.0%) |
| 1      | `employeespawninfooffset.dbss` | 154 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `f927412f802b`  |
| 3561   | Layout 3 | `f927412f802b`  |
| 3537   | Layout 2 | `f927412f802b`  |
| 3483   | Layout 2 | `f927412f802b`  |
| 3482   | Layout 2 | `f927412f802b`  |
| 3474   | Layout 2 | `f927412f802b`  |
| 3473   | Layout 2 | `f927412f802b`  |
| 3464   | Layout 2 | `f927412f802b`  |
| 3458   | Layout 2 | `f927412f802b`  |
| 3454   | Layout 2 | `f927412f802b`  |
| 3444   | Layout 2 | `f927412f802b`  |
| 3435   | Layout 2 | `f927412f802b`  |
| 3426   | Layout 2 | `f927412f802b`  |
| 3418   | Layout 2 | `f927412f802b`  |
| 3412   | Layout 2 | `f927412f802b`  |
| 3402   | Layout 2 | `f927412f802b`  |
| 3396   | Layout 2 | `f927412f802b`  |
| 3387   | Layout 2 | `f927412f802b`  |
| 3381   | Layout 2 | `f927412f802b`  |
| 3373   | Layout 2 | `f927412f802b`  |
| 3364   | Layout 2 | `f927412f802b`  |
| 3356   | Layout 2 | `f927412f802b`  |
| 3349   | Layout 2 | `f927412f802b`  |
| 3342   | Layout 2 | `f927412f802b`  |
| 3335   | Layout 2 | `f927412f802b`  |
| 3326   | Layout 2 | `f927412f802b`  |
| 3321   | Layout 2 | `f927412f802b`  |
| 3314   | Layout 2 | `f927412f802b`  |
| 3303   | Layout 2 | `f927412f802b`  |
| 3302   | Layout 2 | `f927412f802b`  |
| 3293   | Layout 2 | `f927412f802b`  |
| 3283   | Layout 2 | `f927412f802b`  |
| 3275   | Layout 2 | `f927412f802b`  |
| 3267   | Layout 2 | `f927412f802b`  |
| 3258   | Layout 2 | `f927412f802b`  |
| 3251   | Layout 2 | `f927412f802b`  |
| 3242   | Layout 2 | `f927412f802b`  |
| 3235   | Layout 2 | `f927412f802b`  |
| 3229   | Layout 2 | `f927412f802b`  |
| 3212   | Layout 2 | `f927412f802b`  |
| 3203   | Layout 2 | `f927412f802b`  |
| 3193   | Layout 2 | `f927412f802b`  |
| 3186   | Layout 2 | `f927412f802b`  |
| 3177   | Layout 2 | `f927412f802b`  |
| 3169   | Layout 2 | `f927412f802b`  |
| 3158   | Layout 2 | `f927412f802b`  |
| 3151   | Layout 2 | `f927412f802b`  |
| 3144   | Layout 2 | `f927412f802b`  |
| 3133   | Layout 2 | `f927412f802b`  |
| 3125   | Layout 2 | `f927412f802b`  |
| 3118   | Layout 2 | `f927412f802b`  |
| 3111   | Layout 2 | `f927412f802b`  |
| 3103   | Layout 2 | `f927412f802b`  |
| 3095   | Layout 2 | `f927412f802b`  |
| 3086   | Layout 2 | `f927412f802b`  |
| 3072   | Layout 2 | `f927412f802b`  |
| 3062   | Layout 2 | `f927412f802b`  |
| 3052   | Layout 2 | `f927412f802b`  |
| 3045   | Layout 2 | `f927412f802b`  |
| 3037   | Layout 2 | `f927412f802b`  |
| 3030   | Layout 2 | `f927412f802b`  |
| 3021   | Layout 2 | `f927412f802b`  |
| 3012   | Layout 2 | `f927412f802b`  |
| 3002   | Layout 2 | `f927412f802b`  |
| 2995   | Layout 2 | `f927412f802b`  |
| 2987   | Layout 2 | `f927412f802b`  |
| 2978   | Layout 2 | `f927412f802b`  |
| 2970   | Layout 2 | `f927412f802b`  |
| 2959   | Layout 2 | `f927412f802b`  |
| 2951   | Layout 2 | `f927412f802b`  |
| 2942   | Layout 2 | `f927412f802b`  |
| 2935   | Layout 2 | `f927412f802b`  |
| 2932   | Layout 2 | `f927412f802b`  |
| 2923   | Layout 2 | `f927412f802b`  |
| 2919   | Layout 2 | `f927412f802b`  |
| 2907   | Layout 2 | `f927412f802b`  |
| 2900   | Layout 2 | `f927412f802b`  |
| 2891   | Layout 2 | `f927412f802b`  |
| 2882   | Layout 2 | `f927412f802b`  |
| 2872   | Layout 2 | `f927412f802b`  |
| 2863   | Layout 2 | `f927412f802b`  |
| 2855   | Layout 2 | `f927412f802b`  |
| 2849   | Layout 2 | `f927412f802b`  |
| 2844   | Layout 2 | `f927412f802b`  |
| 2834   | Layout 2 | `f927412f802b`  |
| 2825   | Layout 2 | `f927412f802b`  |
| 2819   | Layout 2 | `f927412f802b`  |
| 2811   | Layout 2 | `f927412f802b`  |
| 2803   | Layout 2 | `f927412f802b`  |
| 2794   | Layout 2 | `f927412f802b`  |
| 2783   | Layout 2 | `f927412f802b`  |
| 2774   | Layout 2 | `f927412f802b`  |
| 2765   | Layout 2 | `f927412f802b`  |
| 2756   | Layout 2 | `f927412f802b`  |
| 2750   | Layout 2 | `f927412f802b`  |
| 2743   | Layout 2 | `f927412f802b`  |
| 2736   | Layout 2 | `f927412f802b`  |
| 2726   | Layout 2 | `f927412f802b`  |
| 2717   | Layout 2 | `f927412f802b`  |
| 2709   | Layout 2 | `f927412f802b`  |
| 2703   | Layout 2 | `f927412f802b`  |
| 2695   | Layout 2 | `f927412f802b`  |
| 2684   | Layout 2 | `f927412f802b`  |
| 2672   | Layout 2 | `f927412f802b`  |
| 2665   | Layout 2 | `f927412f802b`  |
| 2657   | Layout 2 | `f927412f802b`  |
| 2649   | Layout 2 | `f927412f802b`  |
| 2644   | Layout 2 | `f927412f802b`  |
| 2637   | Layout 2 | `f927412f802b`  |
| 2629   | Layout 2 | `f927412f802b`  |
| 2619   | Layout 2 | `f927412f802b`  |
| 2612   | Layout 2 | `f927412f802b`  |
| 2606   | Layout 2 | `f927412f802b`  |
| 2602   | Layout 2 | `f927412f802b`  |
| 2601   | Layout 2 | `f927412f802b`  |
| 2592   | Layout 2 | `f927412f802b`  |
| 2583   | Layout 2 | `f927412f802b`  |
| 2575   | Layout 2 | `f927412f802b`  |
| 2567   | Layout 2 | `f927412f802b`  |
| 2560   | Layout 2 | `f927412f802b`  |
| 2553   | Layout 2 | `f927412f802b`  |
| 2545   | Layout 2 | `f927412f802b`  |
| 2538   | Layout 2 | `f927412f802b`  |
| 2529   | Layout 2 | `f927412f802b`  |
| 2519   | Layout 2 | `f927412f802b`  |
| 2513   | Layout 2 | `f927412f802b`  |
| 2510   | Layout 2 | `f927412f802b`  |
| 2507   | Layout 2 | `f927412f802b`  |
| 2503   | Layout 2 | `f927412f802b`  |
| 2498   | Layout 2 | `f927412f802b`  |
| 2492   | Layout 2 | `f927412f802b`  |
| 2487   | Layout 2 | `f927412f802b`  |
| 2480   | Layout 2 | `f927412f802b`  |
| 2474   | Layout 2 | `f927412f802b`  |
| 2468   | Layout 2 | `f927412f802b`  |
| 2460   | Layout 2 | `f927412f802b`  |
| 2453   | Layout 2 | `f927412f802b`  |
| 2444   | Layout 2 | `f927412f802b`  |
| 2438   | Layout 2 | `f927412f802b`  |
| 2434   | Layout 2 | `f927412f802b`  |
| 2429   | Layout 2 | `f927412f802b`  |
| 2421   | Layout 2 | `f927412f802b`  |
| 2414   | Layout 2 | `f927412f802b`  |
| 2407   | Layout 2 | `f927412f802b`  |
| 2401   | Layout 2 | `f927412f802b`  |
| 2397   | Layout 2 | `f927412f802b`  |
| 2393   | Layout 2 | `f927412f802b`  |
| 2384   | Layout 2 | `f927412f802b`  |
| 2378   | Layout 2 | `f927412f802b`  |
| 2372   | Layout 2 | `f927412f802b`  |
| 2358   | Layout 2 | `f927412f802b`  |
| 2352   | Layout 2 | `f927412f802b`  |
| 2347   | Layout 2 | `f927412f802b`  |
| 2343   | Layout 2 | `f927412f802b`  |
| 2335   | Layout 2 | `f927412f802b`  |
| 2327   | Layout 2 | `f927412f802b`  |
| 2324   | Layout 2 | `f927412f802b`  |
| 2319   | Layout 2 | `f927412f802b`  |
| 2313   | Layout 2 | `f927412f802b`  |
| 2308   | Layout 2 | `f927412f802b`  |
| 2302   | Layout 2 | `f927412f802b`  |
| 2295   | Layout 2 | `f927412f802b`  |
| 2290   | Layout 2 | `f927412f802b`  |
| 2284   | Layout 2 | `f927412f802b`  |
| 2276   | Layout 2 | `f927412f802b`  |
| 2269   | Layout 2 | `f927412f802b`  |
| 2259   | Layout 2 | `f927412f802b`  |
| 2250   | Layout 2 | `f927412f802b`  |
| 2243   | Layout 2 | `f927412f802b`  |
| 2235   | Layout 2 | `f927412f802b`  |
| 2229   | Layout 2 | `f927412f802b`  |
| 2224   | Layout 2 | `f927412f802b`  |
| 2218   | Layout 2 | `f927412f802b`  |
| 2215   | Layout 2 | `f927412f802b`  |
| 2207   | Layout 2 | `f927412f802b`  |
| 2203   | Layout 2 | `f927412f802b`  |
| 2196   | Layout 2 | `f927412f802b`  |
| 2192   | Layout 2 | `f927412f802b`  |
| 2189   | Layout 2 | `f927412f802b`  |
| 2183   | Layout 2 | `f927412f802b`  |
| 2179   | Layout 2 | `f927412f802b`  |
| 2171   | Layout 2 | `f927412f802b`  |
| 2163   | Layout 2 | `f927412f802b`  |
| 2156   | Layout 2 | `f927412f802b`  |
| 2151   | Layout 2 | `f927412f802b`  |
| 2147   | Layout 2 | `f927412f802b`  |
| 2142   | Layout 2 | `f927412f802b`  |
| 2138   | Layout 2 | `f927412f802b`  |
| 2134   | Layout 2 | `f927412f802b`  |
| 2130   | Layout 2 | `f927412f802b`  |
| 2122   | Layout 2 | `f927412f802b`  |
| 2107   | Layout 2 | `f927412f802b`  |
| 2098   | Layout 2 | `f927412f802b`  |
| 2089   | Layout 2 | `f927412f802b`  |
| 2081   | Layout 2 | `f927412f802b`  |
| 2073   | Layout 2 | `f927412f802b`  |
| 2067   | Layout 2 | `f927412f802b`  |
| 2063   | Layout 2 | `f927412f802b`  |
| 2059   | Layout 2 | `f927412f802b`  |
| 2052   | Layout 2 | `f927412f802b`  |
| 2044   | Layout 2 | `f927412f802b`  |
| 2039   | Layout 2 | `f927412f802b`  |
| 2032   | Layout 2 | `f927412f802b`  |
| 2025   | Layout 2 | `f927412f802b`  |
| 2011   | Layout 2 | `f927412f802b`  |
| 2005   | Layout 2 | `f927412f802b`  |
| 2000   | Layout 2 | `f927412f802b`  |
| 1996   | Layout 2 | `f927412f802b`  |
| 1991   | Layout 2 | `f927412f802b`  |
| 1985   | Layout 2 | `f927412f802b`  |
| 1980   | Layout 2 | `f927412f802b`  |
| 1969   | Layout 2 | `f927412f802b`  |
| 1964   | Layout 2 | `f927412f802b`  |
| 1958   | Layout 2 | `f927412f802b`  |
| 1950   | Layout 2 | `f927412f802b`  |
| 1945   | Layout 2 | `f927412f802b`  |
| 1937   | Layout 2 | `f927412f802b`  |
| 1933   | Layout 2 | `f927412f802b`  |
| 1927   | Layout 2 | `f927412f802b`  |
| 1921   | Layout 2 | `f927412f802b`  |
| 1914   | Layout 2 | `f927412f802b`  |
| 1908   | Layout 2 | `f927412f802b`  |
| 1897   | Layout 2 | `f927412f802b`  |
| 1892   | Layout 2 | `f927412f802b`  |
| 1886   | Layout 2 | `f927412f802b`  |
| 1881   | Layout 2 | `f927412f802b`  |
| 1871   | Layout 2 | `f927412f802b`  |
| 1866   | Layout 2 | `f927412f802b`  |
| 1862   | Layout 2 | `f927412f802b`  |
| 1854   | Layout 2 | `f927412f802b`  |
| 1846   | Layout 2 | `f927412f802b`  |
| 1838   | Layout 2 | `f927412f802b`  |
| 1832   | Layout 2 | `f927412f802b`  |
| 1826   | Layout 2 | `f927412f802b`  |
| 1822   | Layout 2 | `f927412f802b`  |
| 1818   | Layout 2 | `f927412f802b`  |
| 1804   | Layout 2 | `f927412f802b`  |
| 1794   | Layout 2 | `f927412f802b`  |
| 1790   | Layout 2 | `f927412f802b`  |
| 1784   | Layout 2 | `f927412f802b`  |
| 1774   | Layout 2 | `f927412f802b`  |
| 1771   | Layout 2 | `f927412f802b`  |
| 1762   | Layout 2 | `f927412f802b`  |
| 1759   | Layout 2 | `f927412f802b`  |
| 1754   | Layout 2 | `f927412f802b`  |
| 1749   | Layout 2 | `f927412f802b`  |
| 1743   | Layout 2 | `f927412f802b`  |
| 1737   | Layout 2 | `f927412f802b`  |
| 1731   | Layout 2 | `f927412f802b`  |
| 1725   | Layout 2 | `f927412f802b`  |
| 1717   | Layout 2 | `f927412f802b`  |
| 1710   | Layout 2 | `f927412f802b`  |
| 1704   | Layout 2 | `f927412f802b`  |
| 1698   | Layout 2 | `f927412f802b`  |
| 1690   | Layout 2 | `f927412f802b`  |
| 1685   | Layout 2 | `f927412f802b`  |
| 1680   | Layout 2 | `f927412f802b`  |
| 1674   | Layout 2 | `f927412f802b`  |
| 1668   | Layout 2 | `f927412f802b`  |
| 1659   | Layout 2 | `f927412f802b`  |
| 1649   | Layout 2 | `f927412f802b`  |
| 1642   | Layout 2 | `f927412f802b`  |
| 1636   | Layout 2 | `f927412f802b`  |
| 1628   | Layout 2 | `f927412f802b`  |
| 1622   | Layout 2 | `f927412f802b`  |
| 1614   | Layout 2 | `f927412f802b`  |
| 1608   | Layout 2 | `f927412f802b`  |
| 1602   | Layout 2 | `f927412f802b`  |
| 1598   | Layout 2 | `f927412f802b`  |
| 1594   | Layout 2 | `f927412f802b`  |
| 1590   | Layout 2 | `f927412f802b`  |
| 1587   | Layout 2 | `f927412f802b`  |
| 1584   | Layout 2 | `f927412f802b`  |
| 1579   | Layout 2 | `f927412f802b`  |
| 1572   | Layout 2 | `f927412f802b`  |
| 1565   | Layout 2 | `f927412f802b`  |
| 1559   | Layout 2 | `f927412f802b`  |
| 1554   | Layout 2 | `f927412f802b`  |
| 1547   | Layout 2 | `f927412f802b`  |
| 1537   | Layout 2 | `f927412f802b`  |
| 1529   | Layout 2 | `f927412f802b`  |
| 1524   | Layout 2 | `f927412f802b`  |
| 1519   | Layout 2 | `f927412f802b`  |
| 1509   | Layout 2 | `f927412f802b`  |
| 1506   | Layout 2 | `f927412f802b`  |
| 1504   | Layout 2 | `f927412f802b`  |
| 1500   | Layout 2 | `f927412f802b`  |
| 1493   | Layout 2 | `f927412f802b`  |
| 1489   | Layout 2 | `f927412f802b`  |
| 1485   | Layout 2 | `f927412f802b`  |
| 1481   | Layout 2 | `f927412f802b`  |
| 1474   | Layout 2 | `f927412f802b`  |
| 1466   | Layout 2 | `f927412f802b`  |
| 1462   | Layout 2 | `f927412f802b`  |
| 1459   | Layout 2 | `f927412f802b`  |
| 1453   | Layout 2 | `f927412f802b`  |
| 1450   | Layout 2 | `f927412f802b`  |
| 1445   | Layout 2 | `f927412f802b`  |
| 1439   | Layout 2 | `f927412f802b`  |
| 1433   | Layout 2 | `f927412f802b`  |
| 1430   | Layout 2 | `f927412f802b`  |
| 1426   | Layout 2 | `f927412f802b`  |
| 1421   | Layout 2 | `f927412f802b`  |
| 1417   | Layout 2 | `f927412f802b`  |
| 1416   | Layout 2 | `f927412f802b`  |
| 1409   | Layout 2 | `f927412f802b`  |
| 1405   | Layout 2 | `f927412f802b`  |
| 1401   | Layout 2 | `f927412f802b`  |
| 1396   | Layout 2 | `f927412f802b`  |
| 1391   | Layout 2 | `f927412f802b`  |
| 1390   | Layout 2 | `f927412f802b`  |
| 1386   | Layout 2 | `f927412f802b`  |
| 1381   | Layout 2 | `f927412f802b`  |
| 1379   | Layout 2 | `f927412f802b`  |
| 1372   | Layout 2 | `f927412f802b`  |
| 1366   | Layout 2 | `f927412f802b`  |
| 1364   | Layout 2 | `f927412f802b`  |
| 1363   | Layout 2 | `f927412f802b`  |
| 1360   | Layout 2 | `f927412f802b`  |
| 1358   | Layout 2 | `f927412f802b`  |
| 1355   | Layout 2 | `f927412f802b`  |
| 1351   | Layout 2 | `f927412f802b`  |
| 1348   | Layout 2 | `f927412f802b`  |
| 1346   | Layout 2 | `f927412f802b`  |
| 1341   | Layout 2 | `f927412f802b`  |
| 1340   | Layout 2 | `f927412f802b`  |
| 1338   | Layout 2 | `f927412f802b`  |
| 1335   | Layout 2 | `f927412f802b`  |
| 1333   | Layout 2 | `f927412f802b`  |
| 1329   | Layout 2 | `f927412f802b`  |
| 1327   | Layout 2 | `f927412f802b`  |
| 1324   | Layout 2 | `f927412f802b`  |
| 1321   | Layout 2 | `f927412f802b`  |
| 1319   | Layout 2 | `f927412f802b`  |
| 1318   | Layout 2 | `f927412f802b`  |
| 1316   | Layout 2 | `f927412f802b`  |
| 1313   | Layout 2 | `f927412f802b`  |
| 1311   | Layout 2 | `f927412f802b`  |
| 1309   | Layout 2 | `f927412f802b`  |
| 1304   | Layout 2 | `f927412f802b`  |
| 1292   | Layout 2 | `f927412f802b`  |
| 1286   | Layout 2 | `f927412f802b`  |
| 1280   | Layout 2 | `f927412f802b`  |
| 1276   | Layout 1 | `f927412f802b`  |
| 1267   | Layout 1 | `f927412f802b`  |
| 1261   | No file  | `f927412f802b`  |
| 1256   | No file  | `f927412f802b`  |
| 1250   | No file  | `f927412f802b`  |
| 1246   | No file  | `f927412f802b`  |
| 1239   | No file  | `f927412f802b`  |
| 1230   | No file  | `f927412f802b`  |
| 1226   | No file  | `f927412f802b`  |
| 1220   | No file  | `f927412f802b`  |
| 1217   | No file  | `f927412f802b`  |
| 1211   | No file  | `f927412f802b`  |
| 1210   | No file  | `f927412f802b`  |
| 1208   | No file  | `f927412f802b`  |
| 1203   | No file  | `f927412f802b`  |
| 1197   | No file  | `f927412f802b`  |
| 1194   | No file  | `f927412f802b`  |
| 1192   | No file  | `f927412f802b`  |
| 1187   | No file  | `f927412f802b`  |
| 1183   | No file  | `f927412f802b`  |
| 1177   | No file  | `f927412f802b`  |
| 1173   | No file  | `f927412f802b`  |
| 1167   | No file  | `f927412f802b`  |
| 1164   | No file  | `f927412f802b`  |
| 1156   | No file  | `f927412f802b`  |
| 1149   | No file  | `f927412f802b`  |
| 1144   | No file  | `f927412f802b`  |
| 1137   | No file  | `f927412f802b`  |
| 1132   | No file  | `f927412f802b`  |
| 1127   | No file  | `f927412f802b`  |
| 1122   | No file  | `f927412f802b`  |
| 1118   | No file  | `f927412f802b`  |
| 1114   | No file  | `f927412f802b`  |
| 1109   | No file  | `f927412f802b`  |
| 1102   | No file  | `f927412f802b`  |
| 1096   | No file  | `f927412f802b`  |
| 1088   | No file  | `f927412f802b`  |
| 1081   | No file  | `f927412f802b`  |
| 1076   | No file  | `f927412f802b`  |
| 1069   | No file  | `f927412f802b`  |
| 1064   | No file  | `f927412f802b`  |
| 1058   | No file  | `f927412f802b`  |
| 1051   | No file  | `f927412f802b`  |
| 1044   | No file  | `f927412f802b`  |
| 1036   | No file  | `f927412f802b`  |
| 1026   | No file  | `f927412f802b`  |
| 1016   | No file  | `f927412f802b`  |
| 1009   | No file  | `f927412f802b`  |
| 1005   | No file  | `f927412f802b`  |
| 1000   | No file  | `f927412f802b`  |
| 998    | No file  | `f927412f802b`  |
| 990    | No file  | `f927412f802b`  |
| 979    | No file  | `f927412f802b`  |
| 972    | No file  | `f927412f802b`  |
| 963    | No file  | `f927412f802b`  |
| 955    | No file  | `f927412f802b`  |
| 946    | No file  | `f927412f802b`  |
| 938    | No file  | `f927412f802b`  |
| 927    | No file  | `f927412f802b`  |
| 911    | No file  | `f927412f802b`  |
| 904    | No file  | `f927412f802b`  |
| 899    | No file  | `f927412f802b`  |
| 894    | No file  | `f927412f802b`  |
| 885    | No file  | `f927412f802b`  |
| 879    | No file  | `f927412f802b`  |
| 872    | No file  | `f927412f802b`  |
| 864    | No file  | `f927412f802b`  |
| 855    | No file  | `f927412f802b`  |
| 853    | No file  | `f927412f802b`  |
| 845    | No file  | `f927412f802b`  |
| 837    | No file  | `f927412f802b`  |
| 829    | No file  | `f927412f802b`  |
| 822    | No file  | `f927412f802b`  |
| 814    | No file  | `f927412f802b`  |
| 805    | No file  | `f927412f802b`  |
| 794    | No file  | `f927412f802b`  |
| 787    | No file  | `f927412f802b`  |
| 780    | No file  | `f927412f802b`  |
| 771    | No file  | `f927412f802b`  |
| 760    | No file  | `f927412f802b`  |
| 748    | No file  | `f927412f802b`  |
| 741    | No file  | `f927412f802b`  |
| 736    | No file  | `f927412f802b`  |
| 731    | No file  | `f927412f802b`  |
| 723    | No file  | `f927412f802b`  |
| 711    | No file  | `f927412f802b`  |
| 707    | No file  | `f927412f802b`  |
| 697    | No file  | `f927412f802b`  |
| 689    | No file  | `f927412f802b`  |
| 683    | No file  | `f927412f802b`  |
| 678    | No file  | `f927412f802b`  |
| 670    | No file  | `f927412f802b`  |
| 661    | No file  | `f927412f802b`  |
| 656    | No file  | `f927412f802b`  |
| 652    | No file  | `f927412f802b`  |
| 643    | No file  | `f927412f802b`  |
| 637    | No file  | `f927412f802b`  |
| 630    | No file  | `f927412f802b`  |
| 627    | No file  | `f927412f802b`  |
| 621    | No file  | `f927412f802b`  |
| 617    | No file  | `f927412f802b`  |
| 615    | No file  | `f927412f802b`  |
| 606    | No file  | `f927412f802b`  |
| 599    | No file  | `f927412f802b`  |
| 592    | No file  | `f927412f802b`  |
| 586    | No file  | `f927412f802b`  |
| 577    | No file  | `f927412f802b`  |
| 569    | No file  | `f927412f802b`  |
| 561    | No file  | `f927412f802b`  |
| 554    | No file  | `f927412f802b`  |
| 542    | No file  | `f927412f802b`  |
| 532    | No file  | `f927412f802b`  |
| 531    | No file  | `f927412f802b`  |
| 526    | No file  | `f927412f802b`  |
| 521    | No file  | `f927412f802b`  |
| 517    | No file  | `f927412f802b`  |
| 510    | No file  | `f927412f802b`  |
| 508    | No file  | `f927412f802b`  |
| 504    | No file  | `f927412f802b`  |
| 497    | No file  | `f927412f802b`  |
| 491    | No file  | `f927412f802b`  |
| 485    | No file  | `f927412f802b`  |
| 478    | No file  | `f927412f802b`  |
| 472    | No file  | `f927412f802b`  |
| 466    | No file  | `f927412f802b`  |
| 457    | No file  | `f927412f802b`  |
| 452    | No file  | `f927412f802b`  |
| 449    | No file  | `f927412f802b`  |
| 435    | No file  | `f927412f802b`  |

<!-- versions:end -->

## Companion Files

| File                               | Required | Role                                                                     |
| ---------------------------------- | -------- | ------------------------------------------------------------------------ |
| `employeespawninfooffset.dbss`     | Required | `character_key -> (offset, size)` of every row                           |
| `employeespawnposition.dbss`       | Optional | Region of each spawn position, for the Towns column                       |
| `employeespawnpositionoffset.dbss` | Optional | Offset table of `employeespawnposition.dbss`                              |
| `languagedata_en.loc`              | Optional | Sailor name and title (type 6), accept and refuse lines (type 70), item name (type 0), region names (type 17) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type              | Field | Notes                                                       |
| ------- | ----------------- | ----- | ----------------------------------------------------------- |
| `+0x00` | u32               | count | Number of rows (observed: 20)                               |
| `+0x04` | Sailor Row[count] | rows  | `count` variable-length rows, read through the offset table |

The rows follow each other with no gap and end at the end of the file (3,742 bytes on client 3561).

### Sailor Row (variable: 76 bytes + spawn keys and text)

| Offset                     | Type             | Field                        | Notes                                                                           |
| -------------------------- | ---------------- | ---------------------------- | ------------------------------------------------------------------------------- |
| `+0x00`                    | u32              | character_key                | Row key; the sailor character, `59053` to `59072`                               |
| `+0x04`                    | u32              | employee_key                 | Sailor ID in `employeestaticstatus.bss` (`1` to `20`, the same character there) |
| `+0x08`                    | u32              | spawn_count                  | Number of spawn positions, `1` or `2`                                           |
| `+0x0C`                    | u32[spawn_count] | spawn_position_keys          | Keys of `employeespawnposition.dbss` rows                                       |
| `spawn_position_keys+0x00` | Hire Block       | hire                         | See Hire Block                                                                  |
| `spawn_position_keys+0x2C` | str16            | accept_text_kr               | Korean line when the sailor agrees to be hired; u64 length in UTF-16 units      |
| `accept_text_kr+0x00`      | str16            | refuse_text_kr               | Korean line when the sailor turns the player down                               |
| `refuse_text_kr+0x00`      | u32              | text_no                      | Row number of the two lines in the client's language files, LOC type 70. `0` means no row, and it is `0` on every row of every client (see Field Names) |

The inline text holds real line breaks (`0x0A`), not the `\n` escape of `buff.dbss` and `skill.dbss`.

### Hire Block (44 bytes)

Offsets count from the end of `spawn_position_keys`. Every row of every client from 1267 to 3561 holds the same 44 bytes.

| Offset  | Type | Field                | Notes                                                                                                  |
| ------- | ---- | -------------------- | ------------------------------------------------------------------------------------------------------ |
| `+0x00` | i64  | spawn_cool_time      | Always `0`, a server-only column (see Field Names)                                                      |
| `+0x08` | i64  | spawn_variable_time  | Always `0`, a server-only column                                                                       |
| `+0x10` | i64  | disappear_spawn_time | Always `3600`, in seconds (see Field Names)                                                             |
| `+0x18` | u32  | spawn_probability    | Always `1000000`, 100% out of 1,000,000                                                                |
| `+0x1C` | u32  | hire_item_key        | Always `752030`, Sailor Contract Certificate (LOC type 0)                                              |
| `+0x20` | u64  | hire_item_count      | Always `1`                                                                                             |
| `+0x28` | u32  | employ_success_rate  | Always `1000000`, 100% out of 1,000,000                                                                |

The item text of `752030` reads "A certificate required for hiring a sailor", and the grumpygreen.cricket sailor guide states one certificate per hired sailor, which matches `hire_item_count` `1`. Item counts are 64-bit in the client (`getNeedItemCount_s64` in `panel_dialog_employee_hireitem_all_1.luac`); the upper half of `hire_item_count` is `0` on every row, so a u32 count and a zero u32 would read the same.

### `employeespawninfooffset.dbss`

Bare offset table into `employeespawninfo.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                             |
| ------- | ----------------- | ----- | ------------------------------------------------- |
| `+0x00` | u32               | count | Number of offset rows; equals the main file count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                                    |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                            |
| ------- | ---- | ------------- | ------------------------------------------------ |
| `+0x00` | u32  | character_key | Key of the row it points at                      |
| `+0x04` | u32  | data_offset   | Absolute byte offset in `employeespawninfo.dbss` |
| `+0x08` | u32  | data_size     | Row size in bytes, `138` to `238` on client 3561 |

The rows are in file order, which is not key order (59061, 59053, 59055, 59064, ...). The parser reads the main file through these rows, checks that every row holds the key of the offset row that points at it, and checks that the row ends exactly at `data_offset + data_size`.

## Layout 2

`character_key` is a u16.

### Sailor Row (variable: 74 bytes + spawn keys and text)

| Offset                     | Type             | Field                        | Notes                                                                           |
| -------------------------- | ---------------- | ---------------------------- | ------------------------------------------------------------------------------- |
| `+0x00`                    | u16              | character_key | |
| `+0x02`                    | u32              | employee_key | |
| `+0x06`                    | u32              | spawn_count | |
| `+0x0A`                    | u32[spawn_count] | spawn_position_keys | |
| `spawn_position_keys+0x00` | Hire Block       | hire | |
| `spawn_position_keys+0x2C` | str16            | accept_text_kr | |
| `accept_text_kr+0x00`      | str16            | refuse_text_kr | |
| `refuse_text_kr+0x00`      | u32              | text_no                      | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                            |
| ------- | ---- | ------------- | ------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 1

A row ends after `refuse_text_kr`: client 1280 added `text_no`.

### Sailor Row (variable: 70 bytes + spawn keys and text)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | character_key | |
| `+0x02` | u32 | employee_key | |
| `+0x06` | u32 | spawn_count | |
| `+0x0A` | u32[spawn_count] | spawn_position_keys | |
| `spawn_position_keys+0x00` | Hire Block | hire | |
| `spawn_position_keys+0x2C` | str16 | accept_text_kr | |
| `accept_text_kr+0x00` | str16 | refuse_text_kr | |

## Field Names

The Hire Block is the `EmployeeSpawn_Table` sheet, checked in the game code of
client 1784: `SpawnCoolTime`, `SpawnVariableTime`, `DisappearSpawnTime`,
`Spawnprobability` (the sheet's spelling), `NeedItemKey`, `NeedItemCount` and
`EmploySuccessRate`. All of them equal the sheet of the version 1784 server
datasheets on 20 of 20 rows. The sheet's `ActionIndex` holds `employee_key`.

The source workbook of that server marks `SpawnCoolTime` and
`SpawnVariableTime` with `%`, the prefix of server-only columns. It holds
`43200` and `7200` for sailor `59053`, which a client build writes as `0`. So
the time until a sailor spawns again is not in the client. By its name, the
`3600` is the time after which a spawned sailor disappears. Earlier versions of
this doc called it `respawn_time_s`.

`text_no` has no column. It is the row of the two lines in the language file,
text type 70 (game code of client 1784). The client shows the accept or the
refuse line by whether the hire worked. The name comes from
[`specialemployeeinfostaticstatus.dbss`](specialemployeeinfostaticstatus_dbss.md),
whose rows end with the same two lines and the same u32, a row number in the
language files there. Both files got the u32 with client 1280.

## Localization

| Text            | LOC key                                                  |
| --------------- | -------------------------------------------------------- |
| Name            | type 6, `str_id1` = `character_key`, `str_id4` 0 (`Sailor`) |
| Title           | type 6, `str_id1` = `character_key`, `str_id4` 1 (`<Ambitious>`) |
| Accept line     | type 70, `str_id1` = `character_key`, `str_id4` 0         |
| Refuse line     | type 70, `str_id1` = `character_key`, `str_id4` 1         |
| Hire item       | type 0, `str_id1` = `hire_item_key`                       |
| Town            | type 17, `str_id1` = `region_key` of the spawn position   |

LOC type 70 holds exactly these 40 lines on client 3458, `str_id4` 0 and 1 for each of the 20 characters. The English line matches the inline Korean one (59053: "I will get rid of all the prejudice you have on Goblins." for "고블린에 대한 편견을 다 없애드리지요."). The handler shows the LOC text and falls back to the inline Korean. Without LOC the Name and Title columns show the Korean `characterstatic.dbss` name and title (`59053` `선원 <욕심 있는>`).

## Notes

- `employee_key` is the sailor ID of `employeestaticstatus.bss`: all 20 rows match its level 1 row for the same character (`1` = `59053` to `20` = `59072`). Sailors `21` to `23` of that table (`59101`, `59227`, `59228`) and the First Mates have no row here; they are not hired in a port town.
- The spawn positions of each sailor agree with the location chart of the grumpygreen.cricket sailor guide for 19 of 20 sailors (Ambitious: Velia and Port Epheria; Born in the Sea: Iliya Island; Quick-Witted: Velia and Iliya Island). The guide lists Tenacious (`59062`, positions `2` and `42`) in Velia only.
- Every row has one or two spawn positions, and every two-position row names two different towns.
- The `employeespawnposition.dbss` handler reads this file as an optional companion for its Sailors column (see [employeespawnposition](employeespawnposition_dbss.md)).
