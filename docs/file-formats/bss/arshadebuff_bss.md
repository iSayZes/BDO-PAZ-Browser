# `arshadebuff.bss` Format

## Purpose

The Arena of Arsha debuff steps: one row per step with its timer and the
two HP reductions of the step, which are `0` on every row. On client 3474
the file has 3 rows with timers `0`, `330000` and `660000`. The client Lua
turns the debuff on and off with `ToClient_ArshaDebuffOnOff(isOn)`
(`panel_window_arsha_func_all`) and listens for `FromClient_ArshaDebuff`.
It reads no row of this file by name.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File              | Bytes | Records | Row bytes |
| ------ | ------------- | ----------------- | ----- | ------- | --------- |
| 2      | 805 and later | `arshadebuff.bss` | 56    | 3 Row   | 12        |
| 1      | 599 to 794    | `arshadebuff.bss` | 40    | 3 Row   | 12        |

| Layout | File              | Known         | Unknown    |
| ------ | ----------------- | ------------- | ---------- |
| 2      | `arshadebuff.bss` | 56 B (100.0%) | 0 B (0.0%) |
| 1      | `arshadebuff.bss` | 40 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `b09552e7702e`  |
| 3561   | Layout 2 | `b09552e7702e`  |
| 3537   | Layout 2 | `b09552e7702e`  |
| 3483   | Layout 2 | `b09552e7702e`  |
| 3482   | Layout 2 | `b09552e7702e`  |
| 3474   | Layout 2 | `b09552e7702e`  |
| 3473   | Layout 2 | `b09552e7702e`  |
| 3464   | Layout 2 | `b09552e7702e`  |
| 3458   | Layout 2 | `b09552e7702e`  |
| 3454   | Layout 2 | `b09552e7702e`  |
| 3444   | Layout 2 | `b09552e7702e`  |
| 3435   | Layout 2 | `b09552e7702e`  |
| 3426   | Layout 2 | `b09552e7702e`  |
| 3418   | Layout 2 | `b09552e7702e`  |
| 3412   | Layout 2 | `b09552e7702e`  |
| 3402   | Layout 2 | `b09552e7702e`  |
| 3396   | Layout 2 | `b09552e7702e`  |
| 3387   | Layout 2 | `b09552e7702e`  |
| 3381   | Layout 2 | `b09552e7702e`  |
| 3373   | Layout 2 | `b09552e7702e`  |
| 3364   | Layout 2 | `b09552e7702e`  |
| 3356   | Layout 2 | `b09552e7702e`  |
| 3349   | Layout 2 | `b09552e7702e`  |
| 3342   | Layout 2 | `b09552e7702e`  |
| 3335   | Layout 2 | `b09552e7702e`  |
| 3326   | Layout 2 | `b09552e7702e`  |
| 3321   | Layout 2 | `b09552e7702e`  |
| 3314   | Layout 2 | `b09552e7702e`  |
| 3303   | Layout 2 | `b09552e7702e`  |
| 3302   | Layout 2 | `b09552e7702e`  |
| 3293   | Layout 2 | `b09552e7702e`  |
| 3283   | Layout 2 | `b09552e7702e`  |
| 3275   | Layout 2 | `b09552e7702e`  |
| 3267   | Layout 2 | `b09552e7702e`  |
| 3258   | Layout 2 | `b09552e7702e`  |
| 3251   | Layout 2 | `b09552e7702e`  |
| 3242   | Layout 2 | `b09552e7702e`  |
| 3235   | Layout 2 | `b09552e7702e`  |
| 3229   | Layout 2 | `b09552e7702e`  |
| 3212   | Layout 2 | `b09552e7702e`  |
| 3203   | Layout 2 | `b09552e7702e`  |
| 3193   | Layout 2 | `b09552e7702e`  |
| 3186   | Layout 2 | `b09552e7702e`  |
| 3177   | Layout 2 | `b09552e7702e`  |
| 3169   | Layout 2 | `b09552e7702e`  |
| 3158   | Layout 2 | `b09552e7702e`  |
| 3151   | Layout 2 | `b09552e7702e`  |
| 3144   | Layout 2 | `b09552e7702e`  |
| 3133   | Layout 2 | `b09552e7702e`  |
| 3125   | Layout 2 | `b09552e7702e`  |
| 3118   | Layout 2 | `b09552e7702e`  |
| 3111   | Layout 2 | `b09552e7702e`  |
| 3103   | Layout 2 | `b09552e7702e`  |
| 3095   | Layout 2 | `b09552e7702e`  |
| 3086   | Layout 2 | `b09552e7702e`  |
| 3072   | Layout 2 | `b09552e7702e`  |
| 3062   | Layout 2 | `b09552e7702e`  |
| 3052   | Layout 2 | `b09552e7702e`  |
| 3045   | Layout 2 | `b09552e7702e`  |
| 3037   | Layout 2 | `b09552e7702e`  |
| 3030   | Layout 2 | `b09552e7702e`  |
| 3021   | Layout 2 | `b09552e7702e`  |
| 3012   | Layout 2 | `b09552e7702e`  |
| 3002   | Layout 2 | `b09552e7702e`  |
| 2995   | Layout 2 | `b09552e7702e`  |
| 2987   | Layout 2 | `b09552e7702e`  |
| 2978   | Layout 2 | `b09552e7702e`  |
| 2970   | Layout 2 | `b09552e7702e`  |
| 2959   | Layout 2 | `b09552e7702e`  |
| 2951   | Layout 2 | `b09552e7702e`  |
| 2942   | Layout 2 | `b09552e7702e`  |
| 2935   | Layout 2 | `b09552e7702e`  |
| 2932   | Layout 2 | `b09552e7702e`  |
| 2923   | Layout 2 | `b09552e7702e`  |
| 2919   | Layout 2 | `b09552e7702e`  |
| 2907   | Layout 2 | `b09552e7702e`  |
| 2900   | Layout 2 | `b09552e7702e`  |
| 2891   | Layout 2 | `b09552e7702e`  |
| 2882   | Layout 2 | `b09552e7702e`  |
| 2872   | Layout 2 | `b09552e7702e`  |
| 2863   | Layout 2 | `b09552e7702e`  |
| 2855   | Layout 2 | `b09552e7702e`  |
| 2849   | Layout 2 | `b09552e7702e`  |
| 2844   | Layout 2 | `b09552e7702e`  |
| 2834   | Layout 2 | `b09552e7702e`  |
| 2825   | Layout 2 | `b09552e7702e`  |
| 2819   | Layout 2 | `b09552e7702e`  |
| 2811   | Layout 2 | `b09552e7702e`  |
| 2803   | Layout 2 | `b09552e7702e`  |
| 2794   | Layout 2 | `b09552e7702e`  |
| 2783   | Layout 2 | `b09552e7702e`  |
| 2774   | Layout 2 | `b09552e7702e`  |
| 2765   | Layout 2 | `b09552e7702e`  |
| 2756   | Layout 2 | `b09552e7702e`  |
| 2750   | Layout 2 | `b09552e7702e`  |
| 2743   | Layout 2 | `b09552e7702e`  |
| 2736   | Layout 2 | `b09552e7702e`  |
| 2726   | Layout 2 | `b09552e7702e`  |
| 2717   | Layout 2 | `b09552e7702e`  |
| 2709   | Layout 2 | `b09552e7702e`  |
| 2703   | Layout 2 | `b09552e7702e`  |
| 2695   | Layout 2 | `b09552e7702e`  |
| 2684   | Layout 2 | `b09552e7702e`  |
| 2672   | Layout 2 | `b09552e7702e`  |
| 2665   | Layout 2 | `b09552e7702e`  |
| 2657   | Layout 2 | `b09552e7702e`  |
| 2649   | Layout 2 | `b09552e7702e`  |
| 2644   | Layout 2 | `b09552e7702e`  |
| 2637   | Layout 2 | `b09552e7702e`  |
| 2629   | Layout 2 | `b09552e7702e`  |
| 2619   | Layout 2 | `b09552e7702e`  |
| 2612   | Layout 2 | `b09552e7702e`  |
| 2606   | Layout 2 | `b09552e7702e`  |
| 2602   | Layout 2 | `b09552e7702e`  |
| 2601   | Layout 2 | `b09552e7702e`  |
| 2592   | Layout 2 | `b09552e7702e`  |
| 2583   | Layout 2 | `b09552e7702e`  |
| 2575   | Layout 2 | `b09552e7702e`  |
| 2567   | Layout 2 | `b09552e7702e`  |
| 2560   | Layout 2 | `b09552e7702e`  |
| 2553   | Layout 2 | `b09552e7702e`  |
| 2545   | Layout 2 | `b09552e7702e`  |
| 2538   | Layout 2 | `b09552e7702e`  |
| 2529   | Layout 2 | `b09552e7702e`  |
| 2519   | Layout 2 | `b09552e7702e`  |
| 2513   | Layout 2 | `b09552e7702e`  |
| 2510   | Layout 2 | `b09552e7702e`  |
| 2507   | Layout 2 | `b09552e7702e`  |
| 2503   | Layout 2 | `b09552e7702e`  |
| 2498   | Layout 2 | `b09552e7702e`  |
| 2492   | Layout 2 | `b09552e7702e`  |
| 2487   | Layout 2 | `b09552e7702e`  |
| 2480   | Layout 2 | `b09552e7702e`  |
| 2474   | Layout 2 | `b09552e7702e`  |
| 2468   | Layout 2 | `b09552e7702e`  |
| 2460   | Layout 2 | `b09552e7702e`  |
| 2453   | Layout 2 | `b09552e7702e`  |
| 2444   | Layout 2 | `b09552e7702e`  |
| 2438   | Layout 2 | `b09552e7702e`  |
| 2434   | Layout 2 | `b09552e7702e`  |
| 2429   | Layout 2 | `b09552e7702e`  |
| 2421   | Layout 2 | `b09552e7702e`  |
| 2414   | Layout 2 | `b09552e7702e`  |
| 2407   | Layout 2 | `b09552e7702e`  |
| 2401   | Layout 2 | `b09552e7702e`  |
| 2397   | Layout 2 | `b09552e7702e`  |
| 2393   | Layout 2 | `b09552e7702e`  |
| 2384   | Layout 2 | `b09552e7702e`  |
| 2378   | Layout 2 | `b09552e7702e`  |
| 2372   | Layout 2 | `b09552e7702e`  |
| 2358   | Layout 2 | `b09552e7702e`  |
| 2352   | Layout 2 | `b09552e7702e`  |
| 2347   | Layout 2 | `b09552e7702e`  |
| 2343   | Layout 2 | `b09552e7702e`  |
| 2335   | Layout 2 | `b09552e7702e`  |
| 2327   | Layout 2 | `b09552e7702e`  |
| 2324   | Layout 2 | `b09552e7702e`  |
| 2319   | Layout 2 | `b09552e7702e`  |
| 2313   | Layout 2 | `b09552e7702e`  |
| 2308   | Layout 2 | `b09552e7702e`  |
| 2302   | Layout 2 | `b09552e7702e`  |
| 2295   | Layout 2 | `b09552e7702e`  |
| 2290   | Layout 2 | `b09552e7702e`  |
| 2284   | Layout 2 | `b09552e7702e`  |
| 2276   | Layout 2 | `b09552e7702e`  |
| 2269   | Layout 2 | `b09552e7702e`  |
| 2259   | Layout 2 | `b09552e7702e`  |
| 2250   | Layout 2 | `b09552e7702e`  |
| 2243   | Layout 2 | `b09552e7702e`  |
| 2235   | Layout 2 | `b09552e7702e`  |
| 2229   | Layout 2 | `b09552e7702e`  |
| 2224   | Layout 2 | `b09552e7702e`  |
| 2218   | Layout 2 | `b09552e7702e`  |
| 2215   | Layout 2 | `b09552e7702e`  |
| 2207   | Layout 2 | `b09552e7702e`  |
| 2203   | Layout 2 | `b09552e7702e`  |
| 2196   | Layout 2 | `b09552e7702e`  |
| 2192   | Layout 2 | `b09552e7702e`  |
| 2189   | Layout 2 | `b09552e7702e`  |
| 2183   | Layout 2 | `b09552e7702e`  |
| 2179   | Layout 2 | `b09552e7702e`  |
| 2171   | Layout 2 | `b09552e7702e`  |
| 2163   | Layout 2 | `b09552e7702e`  |
| 2156   | Layout 2 | `b09552e7702e`  |
| 2151   | Layout 2 | `b09552e7702e`  |
| 2147   | Layout 2 | `b09552e7702e`  |
| 2142   | Layout 2 | `b09552e7702e`  |
| 2138   | Layout 2 | `b09552e7702e`  |
| 2134   | Layout 2 | `b09552e7702e`  |
| 2130   | Layout 2 | `b09552e7702e`  |
| 2122   | Layout 2 | `b09552e7702e`  |
| 2107   | Layout 2 | `b09552e7702e`  |
| 2098   | Layout 2 | `b09552e7702e`  |
| 2089   | Layout 2 | `b09552e7702e`  |
| 2081   | Layout 2 | `b09552e7702e`  |
| 2073   | Layout 2 | `b09552e7702e`  |
| 2067   | Layout 2 | `b09552e7702e`  |
| 2063   | Layout 2 | `b09552e7702e`  |
| 2059   | Layout 2 | `b09552e7702e`  |
| 2052   | Layout 2 | `b09552e7702e`  |
| 2044   | Layout 2 | `b09552e7702e`  |
| 2039   | Layout 2 | `b09552e7702e`  |
| 2032   | Layout 2 | `b09552e7702e`  |
| 2025   | Layout 2 | `b09552e7702e`  |
| 2011   | Layout 2 | `b09552e7702e`  |
| 2005   | Layout 2 | `b09552e7702e`  |
| 2000   | Layout 2 | `b09552e7702e`  |
| 1996   | Layout 2 | `b09552e7702e`  |
| 1991   | Layout 2 | `b09552e7702e`  |
| 1985   | Layout 2 | `b09552e7702e`  |
| 1980   | Layout 2 | `b09552e7702e`  |
| 1969   | Layout 2 | `b09552e7702e`  |
| 1964   | Layout 2 | `b09552e7702e`  |
| 1958   | Layout 2 | `b09552e7702e`  |
| 1950   | Layout 2 | `b09552e7702e`  |
| 1945   | Layout 2 | `b09552e7702e`  |
| 1937   | Layout 2 | `b09552e7702e`  |
| 1933   | Layout 2 | `b09552e7702e`  |
| 1927   | Layout 2 | `b09552e7702e`  |
| 1921   | Layout 2 | `b09552e7702e`  |
| 1914   | Layout 2 | `b09552e7702e`  |
| 1908   | Layout 2 | `b09552e7702e`  |
| 1897   | Layout 2 | `b09552e7702e`  |
| 1892   | Layout 2 | `b09552e7702e`  |
| 1886   | Layout 2 | `b09552e7702e`  |
| 1881   | Layout 2 | `b09552e7702e`  |
| 1871   | Layout 2 | `b09552e7702e`  |
| 1866   | Layout 2 | `b09552e7702e`  |
| 1862   | Layout 2 | `b09552e7702e`  |
| 1854   | Layout 2 | `b09552e7702e`  |
| 1846   | Layout 2 | `b09552e7702e`  |
| 1838   | Layout 2 | `b09552e7702e`  |
| 1832   | Layout 2 | `b09552e7702e`  |
| 1826   | Layout 2 | `b09552e7702e`  |
| 1822   | Layout 2 | `b09552e7702e`  |
| 1818   | Layout 2 | `b09552e7702e`  |
| 1804   | Layout 2 | `b09552e7702e`  |
| 1794   | Layout 2 | `b09552e7702e`  |
| 1790   | Layout 2 | `b09552e7702e`  |
| 1784   | Layout 2 | `b09552e7702e`  |
| 1774   | Layout 2 | `b09552e7702e`  |
| 1771   | Layout 2 | `b09552e7702e`  |
| 1762   | Layout 2 | `b09552e7702e`  |
| 1759   | Layout 2 | `b09552e7702e`  |
| 1754   | Layout 2 | `b09552e7702e`  |
| 1749   | Layout 2 | `b09552e7702e`  |
| 1743   | Layout 2 | `b09552e7702e`  |
| 1737   | Layout 2 | `b09552e7702e`  |
| 1731   | Layout 2 | `b09552e7702e`  |
| 1725   | Layout 2 | `b09552e7702e`  |
| 1717   | Layout 2 | `b09552e7702e`  |
| 1710   | Layout 2 | `b09552e7702e`  |
| 1704   | Layout 2 | `b09552e7702e`  |
| 1698   | Layout 2 | `b09552e7702e`  |
| 1690   | Layout 2 | `b09552e7702e`  |
| 1685   | Layout 2 | `b09552e7702e`  |
| 1680   | Layout 2 | `b09552e7702e`  |
| 1674   | Layout 2 | `b09552e7702e`  |
| 1668   | Layout 2 | `b09552e7702e`  |
| 1659   | Layout 2 | `b09552e7702e`  |
| 1649   | Layout 2 | `b09552e7702e`  |
| 1642   | Layout 2 | `b09552e7702e`  |
| 1636   | Layout 2 | `b09552e7702e`  |
| 1628   | Layout 2 | `b09552e7702e`  |
| 1622   | Layout 2 | `b09552e7702e`  |
| 1614   | Layout 2 | `b09552e7702e`  |
| 1608   | Layout 2 | `b09552e7702e`  |
| 1602   | Layout 2 | `b09552e7702e`  |
| 1598   | Layout 2 | `b09552e7702e`  |
| 1594   | Layout 2 | `b09552e7702e`  |
| 1590   | Layout 2 | `b09552e7702e`  |
| 1587   | Layout 2 | `b09552e7702e`  |
| 1584   | Layout 2 | `b09552e7702e`  |
| 1579   | Layout 2 | `b09552e7702e`  |
| 1572   | Layout 2 | `b09552e7702e`  |
| 1565   | Layout 2 | `b09552e7702e`  |
| 1559   | Layout 2 | `b09552e7702e`  |
| 1554   | Layout 2 | `b09552e7702e`  |
| 1547   | Layout 2 | `b09552e7702e`  |
| 1537   | Layout 2 | `b09552e7702e`  |
| 1529   | Layout 2 | `b09552e7702e`  |
| 1524   | Layout 2 | `b09552e7702e`  |
| 1519   | Layout 2 | `b09552e7702e`  |
| 1509   | Layout 2 | `b09552e7702e`  |
| 1506   | Layout 2 | `b09552e7702e`  |
| 1504   | Layout 2 | `b09552e7702e`  |
| 1500   | Layout 2 | `b09552e7702e`  |
| 1493   | Layout 2 | `b09552e7702e`  |
| 1489   | Layout 2 | `b09552e7702e`  |
| 1485   | Layout 2 | `b09552e7702e`  |
| 1481   | Layout 2 | `b09552e7702e`  |
| 1474   | Layout 2 | `b09552e7702e`  |
| 1466   | Layout 2 | `b09552e7702e`  |
| 1462   | Layout 2 | `b09552e7702e`  |
| 1459   | Layout 2 | `b09552e7702e`  |
| 1453   | Layout 2 | `b09552e7702e`  |
| 1450   | Layout 2 | `b09552e7702e`  |
| 1445   | Layout 2 | `b09552e7702e`  |
| 1439   | Layout 2 | `b09552e7702e`  |
| 1433   | Layout 2 | `b09552e7702e`  |
| 1430   | Layout 2 | `b09552e7702e`  |
| 1426   | Layout 2 | `b09552e7702e`  |
| 1421   | Layout 2 | `b09552e7702e`  |
| 1417   | Layout 2 | `b09552e7702e`  |
| 1416   | Layout 2 | `b09552e7702e`  |
| 1409   | Layout 2 | `b09552e7702e`  |
| 1405   | Layout 2 | `b09552e7702e`  |
| 1401   | Layout 2 | `b09552e7702e`  |
| 1396   | Layout 2 | `b09552e7702e`  |
| 1391   | Layout 2 | `b09552e7702e`  |
| 1390   | Layout 2 | `b09552e7702e`  |
| 1386   | Layout 2 | `b09552e7702e`  |
| 1381   | Layout 2 | `b09552e7702e`  |
| 1379   | Layout 2 | `b09552e7702e`  |
| 1372   | Layout 2 | `b09552e7702e`  |
| 1366   | Layout 2 | `b09552e7702e`  |
| 1364   | Layout 2 | `b09552e7702e`  |
| 1363   | Layout 2 | `b09552e7702e`  |
| 1360   | Layout 2 | `b09552e7702e`  |
| 1358   | Layout 2 | `b09552e7702e`  |
| 1355   | Layout 2 | `b09552e7702e`  |
| 1351   | Layout 2 | `b09552e7702e`  |
| 1348   | Layout 2 | `b09552e7702e`  |
| 1346   | Layout 2 | `b09552e7702e`  |
| 1341   | Layout 2 | `b09552e7702e`  |
| 1340   | Layout 2 | `b09552e7702e`  |
| 1338   | Layout 2 | `b09552e7702e`  |
| 1335   | Layout 2 | `b09552e7702e`  |
| 1333   | Layout 2 | `b09552e7702e`  |
| 1329   | Layout 2 | `b09552e7702e`  |
| 1327   | Layout 2 | `b09552e7702e`  |
| 1324   | Layout 2 | `b09552e7702e`  |
| 1321   | Layout 2 | `b09552e7702e`  |
| 1319   | Layout 2 | `b09552e7702e`  |
| 1318   | Layout 2 | `b09552e7702e`  |
| 1316   | Layout 2 | `b09552e7702e`  |
| 1313   | Layout 2 | `b09552e7702e`  |
| 1311   | Layout 2 | `b09552e7702e`  |
| 1309   | Layout 2 | `b09552e7702e`  |
| 1304   | Layout 2 | `b09552e7702e`  |
| 1292   | Layout 2 | `b09552e7702e`  |
| 1286   | Layout 2 | `b09552e7702e`  |
| 1280   | Layout 2 | `b09552e7702e`  |
| 1276   | Layout 2 | `b09552e7702e`  |
| 1267   | Layout 2 | `b09552e7702e`  |
| 1261   | Layout 2 | `b09552e7702e`  |
| 1256   | Layout 2 | `b09552e7702e`  |
| 1250   | Layout 2 | `b09552e7702e`  |
| 1246   | Layout 2 | `b09552e7702e`  |
| 1239   | Layout 2 | `b09552e7702e`  |
| 1230   | Layout 2 | `b09552e7702e`  |
| 1226   | Layout 2 | `b09552e7702e`  |
| 1220   | Layout 2 | `b09552e7702e`  |
| 1217   | Layout 2 | `b09552e7702e`  |
| 1211   | Layout 2 | `b09552e7702e`  |
| 1210   | Layout 2 | `b09552e7702e`  |
| 1208   | Layout 2 | `b09552e7702e`  |
| 1203   | Layout 2 | `b09552e7702e`  |
| 1197   | Layout 2 | `b09552e7702e`  |
| 1194   | Layout 2 | `b09552e7702e`  |
| 1192   | Layout 2 | `b09552e7702e`  |
| 1187   | Layout 2 | `b09552e7702e`  |
| 1183   | Layout 2 | `b09552e7702e`  |
| 1177   | Layout 2 | `b09552e7702e`  |
| 1173   | Layout 2 | `b09552e7702e`  |
| 1167   | Layout 2 | `b09552e7702e`  |
| 1164   | Layout 2 | `b09552e7702e`  |
| 1156   | Layout 2 | `b09552e7702e`  |
| 1149   | Layout 2 | `b09552e7702e`  |
| 1144   | Layout 2 | `b09552e7702e`  |
| 1137   | Layout 2 | `b09552e7702e`  |
| 1132   | Layout 2 | `b09552e7702e`  |
| 1127   | Layout 2 | `b09552e7702e`  |
| 1122   | Layout 2 | `b09552e7702e`  |
| 1118   | Layout 2 | `b09552e7702e`  |
| 1114   | Layout 2 | `b09552e7702e`  |
| 1109   | Layout 2 | `b09552e7702e`  |
| 1102   | Layout 2 | `b09552e7702e`  |
| 1096   | Layout 2 | `b09552e7702e`  |
| 1088   | Layout 2 | `b09552e7702e`  |
| 1081   | Layout 2 | `b09552e7702e`  |
| 1076   | Layout 2 | `b09552e7702e`  |
| 1069   | Layout 2 | `b09552e7702e`  |
| 1064   | Layout 2 | `b09552e7702e`  |
| 1058   | Layout 2 | `b09552e7702e`  |
| 1051   | Layout 2 | `b09552e7702e`  |
| 1044   | Layout 2 | `b09552e7702e`  |
| 1036   | Layout 2 | `b09552e7702e`  |
| 1026   | Layout 2 | `b09552e7702e`  |
| 1016   | Layout 2 | `b09552e7702e`  |
| 1009   | Layout 2 | `b09552e7702e`  |
| 1005   | Layout 2 | `b09552e7702e`  |
| 1000   | Layout 2 | `b09552e7702e`  |
| 998    | Layout 2 | `b09552e7702e`  |
| 990    | Layout 2 | `b09552e7702e`  |
| 979    | Layout 2 | `b09552e7702e`  |
| 972    | Layout 2 | `b09552e7702e`  |
| 963    | Layout 2 | `b09552e7702e`  |
| 955    | Layout 2 | `b09552e7702e`  |
| 946    | Layout 2 | `b09552e7702e`  |
| 938    | Layout 2 | `b09552e7702e`  |
| 927    | Layout 2 | `b09552e7702e`  |
| 911    | Layout 2 | `b09552e7702e`  |
| 904    | Layout 2 | `b09552e7702e`  |
| 899    | Layout 2 | `b09552e7702e`  |
| 894    | Layout 2 | `b09552e7702e`  |
| 885    | Layout 2 | `b09552e7702e`  |
| 879    | Layout 2 | `b09552e7702e`  |
| 872    | Layout 2 | `b09552e7702e`  |
| 864    | Layout 2 | `b09552e7702e`  |
| 855    | Layout 2 | `b09552e7702e`  |
| 853    | Layout 2 | `b09552e7702e`  |
| 845    | Layout 2 | `b09552e7702e`  |
| 837    | Layout 2 | `b09552e7702e`  |
| 829    | Layout 2 | `b09552e7702e`  |
| 822    | Layout 2 | `b09552e7702e`  |
| 814    | Layout 2 | `b09552e7702e`  |
| 805    | Layout 2 | `b09552e7702e`  |
| 794    | Layout 1 | `b09552e7702e`  |
| 787    | Layout 1 | `b09552e7702e`  |
| 780    | Layout 1 | `b09552e7702e`  |
| 771    | Layout 1 | `b09552e7702e`  |
| 760    | Layout 1 | `b09552e7702e`  |
| 748    | Layout 1 | `b09552e7702e`  |
| 741    | Layout 1 | `b09552e7702e`  |
| 736    | Layout 1 | `b09552e7702e`  |
| 731    | Layout 1 | `b09552e7702e`  |
| 723    | Layout 1 | `b09552e7702e`  |
| 711    | Layout 1 | `b09552e7702e`  |
| 707    | Layout 1 | `b09552e7702e`  |
| 697    | Layout 1 | `b09552e7702e`  |
| 689    | Layout 1 | `b09552e7702e`  |
| 683    | Layout 1 | `b09552e7702e`  |
| 678    | Layout 1 | `b09552e7702e`  |
| 670    | Layout 1 | `b09552e7702e`  |
| 661    | Layout 1 | `b09552e7702e`  |
| 656    | Layout 1 | `b09552e7702e`  |
| 652    | Layout 1 | `b09552e7702e`  |
| 643    | Layout 1 | `b09552e7702e`  |
| 637    | Layout 1 | `b09552e7702e`  |
| 630    | Layout 1 | `b09552e7702e`  |
| 627    | Layout 1 | `b09552e7702e`  |
| 621    | Layout 1 | `b09552e7702e`  |
| 617    | Layout 1 | `b09552e7702e`  |
| 615    | Layout 1 | `b09552e7702e`  |
| 606    | Layout 1 | `b09552e7702e`  |
| 599    | Layout 1 | `b09552e7702e`  |
| 592    | No file  | `b09552e7702e`  |
| 586    | No file  | `b09552e7702e`  |
| 577    | No file  | `b09552e7702e`  |
| 569    | No file  | `b09552e7702e`  |
| 561    | No file  | `b09552e7702e`  |
| 554    | No file  | `b09552e7702e`  |
| 542    | No file  | `b09552e7702e`  |
| 532    | No file  | `b09552e7702e`  |
| 531    | No file  | `b09552e7702e`  |
| 526    | No file  | `b09552e7702e`  |
| 521    | No file  | `b09552e7702e`  |
| 517    | No file  | `b09552e7702e`  |
| 510    | No file  | `b09552e7702e`  |
| 508    | No file  | `b09552e7702e`  |
| 504    | No file  | `b09552e7702e`  |
| 497    | No file  | `b09552e7702e`  |
| 491    | No file  | `b09552e7702e`  |
| 485    | No file  | `b09552e7702e`  |
| 478    | No file  | `b09552e7702e`  |
| 472    | No file  | `b09552e7702e`  |
| 466    | No file  | `b09552e7702e`  |
| 457    | No file  | `b09552e7702e`  |
| 452    | No file  | `b09552e7702e`  |
| 449    | No file  | `b09552e7702e`  |
| 435    | No file  | `b09552e7702e`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

| Offset  | Type | Field        | Notes                                                               |
| ------- | ---- | ------------ | ------------------------------------------------------------------- |
| `+0x00` | u32  | debuff_timer | `0`, `330000`, `660000` on every client checked; see Field Names    |
| `+0x04` | u32  | decrease_max_hp | `0` on every row of every client                                    |
| `+0x08` | u32  | decrease_recovery_hp | `0` on every row of every client                                    |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

The same rows with no magic, string table or trailer.

### File Layout

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u32 | row_count | Number of rows |
| `+0x04` | Row[row_count] | rows | Row of Layout 2 |

## Field Names

The names are columns of the `ArshaDebuff_Table` sheet of the version 1784
server datasheets: `debuffTimer`, `decreaseMaxHp` and `decreaseRecoveryHp`.
`debuff_timer` matches 3 of 3 rows of the client 1784 file. The other two
columns are `0` on every row, in the sheet and in the file. I checked their
order in the game code of client 1784.

## Notes

- The rows are the same on every client from 599 to 3561.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/pvp_tables.py`. The two
  HP columns stay out of the table while they are `0`.

## Open Questions

### Timer Unit

The unit of `debuff_timer`. As milliseconds, `330000` and `660000` are
5 min 30 s and 11 min of a match; no Lua shows the value.
