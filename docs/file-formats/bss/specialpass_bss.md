# `specialpass.bss` Format

## Purpose

The Special Pass events of the event window: per pass its period, the end
of the pass sale, string table indices of its Korean title, period text
and description, and its content type (Daily, Solare, Combat, Sailing or
Gathering Special); from client 3537 on also the string table indices of
eight window textures. A reward track per pass follows the rows, 14 steps of
a basic item, a pass item and the Pass Points that unlock the step.
`panel_event_specialpass_all_1.luac` picks a pass through
`ToClient_GetCurrentSpecialPassKey(passType)` and reads it through
`ToClient_GetSpecialPassTitle`, `ToClient_GetSpecialPassPeriod`,
`ToClient_GetSpecialPassDesc`, `ToClient_GetSpecialPassItemEnchantKey(passKey,
isPass, index)`, `ToClient_GetSpecialPassItemCount(passKey, isPass, index)`
and `ToClient_GetSpecialPassItemRewardPoint(passKey, index)`, for index `0`
to `__eSPECIALPASS_MAX_COUNT - 1`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes  | Records                           | Row bytes |
| ------ | -------------- | ----------------- | ------ | --------------------------------- | --------- |
| 3      | 3537 and later | `specialpass.bss` | 45,317 | 34 Row, 34 Reward Track, 476 Step | 34        |
| 2      | 2844 to 3483   | `specialpass.bss` | 39,107 | 31 Row, 434 Step, 31 Reward Track | 34        |
| 1      | 2059 to 2834   | `specialpass.bss` | 16,481 | 13 Row, 182 Step, 13 Reward Track | 26        |

| Layout | File              | Known            | Unknown      |
| ------ | ----------------- | ---------------- | ------------ |
| 3      | `specialpass.bss` | 45,115 B (99.6%) | 202 B (0.4%) |
| 2      | `specialpass.bss` | 38,908 B (99.5%) | 199 B (0.5%) |
| 1      | `specialpass.bss` | 16,429 B (99.7%) | 52 B (0.3%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `acc95b2ef0f3`  |
| 3561   | Layout 3             | `acc95b2ef0f3`  |
| 3537   | Layout 3             | `acc95b2ef0f3`  |
| 3483   | Layout 2             | `acc95b2ef0f3`  |
| 3482   | Layout 2             | `acc95b2ef0f3`  |
| 3474   | Layout 2             | `acc95b2ef0f3`  |
| 3473   | Layout 2             | `acc95b2ef0f3`  |
| 3464   | Layout 2             | `acc95b2ef0f3`  |
| 3458   | Layout 2             | `acc95b2ef0f3`  |
| 3454   | Layout 2             | `acc95b2ef0f3`  |
| 3444   | Layout 2             | `acc95b2ef0f3`  |
| 3435   | Layout 2             | `acc95b2ef0f3`  |
| 3426   | Layout 2             | `acc95b2ef0f3`  |
| 3418   | Layout 2             | `acc95b2ef0f3`  |
| 3412   | Layout 2             | `acc95b2ef0f3`  |
| 3402   | Layout 2             | `acc95b2ef0f3`  |
| 3396   | Layout 2             | `acc95b2ef0f3`  |
| 3387   | Layout 2             | `acc95b2ef0f3`  |
| 3381   | Layout 2             | `acc95b2ef0f3`  |
| 3373   | Layout 2             | `acc95b2ef0f3`  |
| 3364   | Layout 2             | `acc95b2ef0f3`  |
| 3356   | Layout 2             | `acc95b2ef0f3`  |
| 3349   | Layout 2             | `acc95b2ef0f3`  |
| 3342   | Layout 2             | `acc95b2ef0f3`  |
| 3335   | Layout 2             | `acc95b2ef0f3`  |
| 3326   | Layout 2             | `acc95b2ef0f3`  |
| 3321   | Layout 2             | `acc95b2ef0f3`  |
| 3314   | Layout 2             | `acc95b2ef0f3`  |
| 3303   | Layout 2             | `acc95b2ef0f3`  |
| 3302   | Layout 2             | `acc95b2ef0f3`  |
| 3293   | Layout 2             | `acc95b2ef0f3`  |
| 3283   | Layout 2             | `acc95b2ef0f3`  |
| 3275   | Layout 2             | `acc95b2ef0f3`  |
| 3267   | Layout 2             | `acc95b2ef0f3`  |
| 3258   | Layout 2             | `acc95b2ef0f3`  |
| 3251   | Layout 2             | `acc95b2ef0f3`  |
| 3242   | Layout 2             | `acc95b2ef0f3`  |
| 3235   | Layout 2             | `acc95b2ef0f3`  |
| 3229   | Layout 2             | `acc95b2ef0f3`  |
| 3212   | Layout 2             | `acc95b2ef0f3`  |
| 3203   | Layout 2             | `acc95b2ef0f3`  |
| 3193   | Layout 2             | `acc95b2ef0f3`  |
| 3186   | Layout 2             | `acc95b2ef0f3`  |
| 3177   | Layout 2             | `acc95b2ef0f3`  |
| 3169   | Layout 2             | `acc95b2ef0f3`  |
| 3158   | Layout 2             | `acc95b2ef0f3`  |
| 3151   | Layout 2             | `acc95b2ef0f3`  |
| 3144   | Layout 2             | `acc95b2ef0f3`  |
| 3133   | Layout 2             | `acc95b2ef0f3`  |
| 3125   | Layout 2             | `acc95b2ef0f3`  |
| 3118   | Layout 2             | `acc95b2ef0f3`  |
| 3111   | Layout 2             | `acc95b2ef0f3`  |
| 3103   | Layout 2             | `acc95b2ef0f3`  |
| 3095   | Layout 2             | `acc95b2ef0f3`  |
| 3086   | Layout 2             | `acc95b2ef0f3`  |
| 3072   | Layout 2             | `acc95b2ef0f3`  |
| 3062   | Layout 2             | `acc95b2ef0f3`  |
| 3052   | Layout 2             | `acc95b2ef0f3`  |
| 3045   | Layout 2             | `acc95b2ef0f3`  |
| 3037   | Layout 2             | `acc95b2ef0f3`  |
| 3030   | Layout 2             | `acc95b2ef0f3`  |
| 3021   | Layout 2             | `acc95b2ef0f3`  |
| 3012   | Layout 2             | `acc95b2ef0f3`  |
| 3002   | Layout 2             | `acc95b2ef0f3`  |
| 2995   | Layout 2             | `acc95b2ef0f3`  |
| 2987   | Layout 2             | `acc95b2ef0f3`  |
| 2978   | Layout 2             | `acc95b2ef0f3`  |
| 2970   | Layout 2             | `acc95b2ef0f3`  |
| 2959   | Layout 2             | `acc95b2ef0f3`  |
| 2951   | Layout 2             | `acc95b2ef0f3`  |
| 2942   | Layout 2             | `acc95b2ef0f3`  |
| 2935   | Layout 2             | `acc95b2ef0f3`  |
| 2932   | Layout 2             | `acc95b2ef0f3`  |
| 2923   | Layout 2             | `acc95b2ef0f3`  |
| 2919   | Layout 2             | `acc95b2ef0f3`  |
| 2907   | Layout 2             | `acc95b2ef0f3`  |
| 2900   | Layout 2             | `acc95b2ef0f3`  |
| 2891   | Layout 2             | `acc95b2ef0f3`  |
| 2882   | Layout 2             | `acc95b2ef0f3`  |
| 2872   | Layout 2             | `acc95b2ef0f3`  |
| 2863   | Layout 2             | `acc95b2ef0f3`  |
| 2855   | Layout 2             | `acc95b2ef0f3`  |
| 2849   | Layout 2             | `acc95b2ef0f3`  |
| 2844   | Layout 2             | `acc95b2ef0f3`  |
| 2834   | Layout 1             | `acc95b2ef0f3`  |
| 2825   | Layout 1             | `acc95b2ef0f3`  |
| 2819   | Layout 1             | `acc95b2ef0f3`  |
| 2811   | Layout 1             | `acc95b2ef0f3`  |
| 2803   | Layout 1             | `acc95b2ef0f3`  |
| 2794   | Layout 1             | `acc95b2ef0f3`  |
| 2783   | Layout 1             | `acc95b2ef0f3`  |
| 2774   | Layout 1             | `acc95b2ef0f3`  |
| 2765   | Layout 1             | `acc95b2ef0f3`  |
| 2756   | Layout 1             | `acc95b2ef0f3`  |
| 2750   | Layout 1             | `acc95b2ef0f3`  |
| 2743   | Layout 1             | `acc95b2ef0f3`  |
| 2736   | Layout 1             | `acc95b2ef0f3`  |
| 2726   | Layout 1             | `acc95b2ef0f3`  |
| 2717   | Layout 1             | `acc95b2ef0f3`  |
| 2709   | Layout 1             | `acc95b2ef0f3`  |
| 2703   | Layout 1             | `acc95b2ef0f3`  |
| 2695   | Layout 1             | `acc95b2ef0f3`  |
| 2684   | Layout 1             | `acc95b2ef0f3`  |
| 2672   | Layout 1             | `acc95b2ef0f3`  |
| 2665   | Layout 1             | `acc95b2ef0f3`  |
| 2657   | Layout 1             | `acc95b2ef0f3`  |
| 2649   | Layout 1             | `acc95b2ef0f3`  |
| 2644   | Layout 1             | `acc95b2ef0f3`  |
| 2637   | Layout 1             | `acc95b2ef0f3`  |
| 2629   | Layout 1             | `acc95b2ef0f3`  |
| 2619   | Layout 1             | `acc95b2ef0f3`  |
| 2612   | Layout 1             | `acc95b2ef0f3`  |
| 2606   | Layout 1             | `acc95b2ef0f3`  |
| 2602   | Layout 1             | `acc95b2ef0f3`  |
| 2601   | Layout 1             | `acc95b2ef0f3`  |
| 2592   | Layout 1             | `acc95b2ef0f3`  |
| 2583   | Layout 1             | `acc95b2ef0f3`  |
| 2575   | Layout 1             | `acc95b2ef0f3`  |
| 2567   | Layout 1             | `acc95b2ef0f3`  |
| 2560   | Layout 1             | `acc95b2ef0f3`  |
| 2553   | Layout 1             | `acc95b2ef0f3`  |
| 2545   | Layout 1             | `acc95b2ef0f3`  |
| 2538   | Layout 1             | `acc95b2ef0f3`  |
| 2529   | Layout 1             | `acc95b2ef0f3`  |
| 2519   | Layout 1             | `acc95b2ef0f3`  |
| 2513   | Layout 1             | `acc95b2ef0f3`  |
| 2510   | Layout 1             | `acc95b2ef0f3`  |
| 2507   | Layout 1             | `acc95b2ef0f3`  |
| 2503   | Layout 1             | `acc95b2ef0f3`  |
| 2498   | Layout 1             | `acc95b2ef0f3`  |
| 2492   | Layout 1             | `acc95b2ef0f3`  |
| 2487   | Layout 1             | `acc95b2ef0f3`  |
| 2480   | Layout 1             | `acc95b2ef0f3`  |
| 2474   | Layout 1             | `acc95b2ef0f3`  |
| 2468   | Layout 1             | `acc95b2ef0f3`  |
| 2460   | Layout 1             | `acc95b2ef0f3`  |
| 2453   | Layout 1             | `acc95b2ef0f3`  |
| 2444   | Layout 1             | `acc95b2ef0f3`  |
| 2438   | Layout 1             | `acc95b2ef0f3`  |
| 2434   | Layout 1             | `acc95b2ef0f3`  |
| 2429   | Layout 1             | `acc95b2ef0f3`  |
| 2421   | Layout 1             | `acc95b2ef0f3`  |
| 2414   | Layout 1             | `acc95b2ef0f3`  |
| 2407   | Layout 1             | `acc95b2ef0f3`  |
| 2401   | Layout 1             | `acc95b2ef0f3`  |
| 2397   | Layout 1             | `acc95b2ef0f3`  |
| 2393   | Layout 1             | `acc95b2ef0f3`  |
| 2384   | Layout 1             | `acc95b2ef0f3`  |
| 2378   | Layout 1             | `acc95b2ef0f3`  |
| 2372   | Layout 1             | `acc95b2ef0f3`  |
| 2358   | Layout 1             | `acc95b2ef0f3`  |
| 2352   | Layout 1             | `acc95b2ef0f3`  |
| 2347   | Layout 1             | `acc95b2ef0f3`  |
| 2343   | Layout 1             | `acc95b2ef0f3`  |
| 2335   | Layout 1             | `acc95b2ef0f3`  |
| 2327   | Layout 1             | `acc95b2ef0f3`  |
| 2324   | Layout 1             | `acc95b2ef0f3`  |
| 2319   | Layout 1             | `acc95b2ef0f3`  |
| 2313   | Layout 1             | `acc95b2ef0f3`  |
| 2308   | Layout 1             | `acc95b2ef0f3`  |
| 2302   | Layout 1             | `acc95b2ef0f3`  |
| 2295   | Layout 1             | `acc95b2ef0f3`  |
| 2290   | Layout 1             | `acc95b2ef0f3`  |
| 2284   | Layout 1             | `acc95b2ef0f3`  |
| 2276   | Layout 1             | `acc95b2ef0f3`  |
| 2269   | Layout 1             | `acc95b2ef0f3`  |
| 2259   | Layout 1             | `acc95b2ef0f3`  |
| 2250   | Layout 1             | `acc95b2ef0f3`  |
| 2243   | Layout 1             | `acc95b2ef0f3`  |
| 2235   | Layout 1             | `acc95b2ef0f3`  |
| 2229   | Layout 1             | `acc95b2ef0f3`  |
| 2224   | Layout 1             | `acc95b2ef0f3`  |
| 2218   | Layout 1             | `acc95b2ef0f3`  |
| 2215   | Layout 1             | `acc95b2ef0f3`  |
| 2207   | Layout 1             | `acc95b2ef0f3`  |
| 2203   | Layout 1             | `acc95b2ef0f3`  |
| 2196   | Layout 1             | `acc95b2ef0f3`  |
| 2192   | Layout 1             | `acc95b2ef0f3`  |
| 2189   | Layout 1             | `acc95b2ef0f3`  |
| 2183   | Layout 1             | `acc95b2ef0f3`  |
| 2179   | Layout 1             | `acc95b2ef0f3`  |
| 2171   | Layout 1             | `acc95b2ef0f3`  |
| 2163   | Layout 1             | `acc95b2ef0f3`  |
| 2156   | Layout 1             | `acc95b2ef0f3`  |
| 2151   | Layout 1             | `acc95b2ef0f3`  |
| 2147   | Layout 1             | `acc95b2ef0f3`  |
| 2142   | Layout 1             | `acc95b2ef0f3`  |
| 2138   | Layout 1             | `acc95b2ef0f3`  |
| 2134   | Layout 1             | `acc95b2ef0f3`  |
| 2130   | Layout 1             | `acc95b2ef0f3`  |
| 2122   | Layout 1             | `acc95b2ef0f3`  |
| 2107   | Layout 1             | `acc95b2ef0f3`  |
| 2098   | Layout 1             | `acc95b2ef0f3`  |
| 2089   | Layout 1             | `acc95b2ef0f3`  |
| 2081   | Layout 1             | `acc95b2ef0f3`  |
| 2073   | Layout 1             | `acc95b2ef0f3`  |
| 2067   | Layout 1             | `acc95b2ef0f3`  |
| 2063   | Layout 1             | `acc95b2ef0f3`  |
| 2059   | Layout 1             | `acc95b2ef0f3`  |
| 2052   | No documented layout | `acc95b2ef0f3`  |
| 2044   | No file              | `acc95b2ef0f3`  |
| 2039   | No file              | `acc95b2ef0f3`  |
| 2032   | No file              | `acc95b2ef0f3`  |
| 2025   | No file              | `acc95b2ef0f3`  |
| 2011   | No file              | `acc95b2ef0f3`  |
| 2005   | No file              | `acc95b2ef0f3`  |
| 2000   | No file              | `acc95b2ef0f3`  |
| 1996   | No file              | `acc95b2ef0f3`  |
| 1991   | No file              | `acc95b2ef0f3`  |
| 1985   | No file              | `acc95b2ef0f3`  |
| 1980   | No file              | `acc95b2ef0f3`  |
| 1969   | No file              | `acc95b2ef0f3`  |
| 1964   | No file              | `acc95b2ef0f3`  |
| 1958   | No file              | `acc95b2ef0f3`  |
| 1950   | No file              | `acc95b2ef0f3`  |
| 1945   | No file              | `acc95b2ef0f3`  |
| 1937   | No file              | `acc95b2ef0f3`  |
| 1933   | No file              | `acc95b2ef0f3`  |
| 1927   | No file              | `acc95b2ef0f3`  |
| 1921   | No file              | `acc95b2ef0f3`  |
| 1914   | No file              | `acc95b2ef0f3`  |
| 1908   | No file              | `acc95b2ef0f3`  |
| 1897   | No file              | `acc95b2ef0f3`  |
| 1892   | No file              | `acc95b2ef0f3`  |
| 1886   | No file              | `acc95b2ef0f3`  |
| 1881   | No file              | `acc95b2ef0f3`  |
| 1871   | No file              | `acc95b2ef0f3`  |
| 1866   | No file              | `acc95b2ef0f3`  |
| 1862   | No file              | `acc95b2ef0f3`  |
| 1854   | No file              | `acc95b2ef0f3`  |
| 1846   | No file              | `acc95b2ef0f3`  |
| 1838   | No file              | `acc95b2ef0f3`  |
| 1832   | No file              | `acc95b2ef0f3`  |
| 1826   | No file              | `acc95b2ef0f3`  |
| 1822   | No file              | `acc95b2ef0f3`  |
| 1818   | No file              | `acc95b2ef0f3`  |
| 1804   | No file              | `acc95b2ef0f3`  |
| 1794   | No file              | `acc95b2ef0f3`  |
| 1790   | No file              | `acc95b2ef0f3`  |
| 1784   | No file              | `acc95b2ef0f3`  |
| 1774   | No file              | `acc95b2ef0f3`  |
| 1771   | No file              | `acc95b2ef0f3`  |
| 1762   | No file              | `acc95b2ef0f3`  |
| 1759   | No file              | `acc95b2ef0f3`  |
| 1754   | No file              | `acc95b2ef0f3`  |
| 1749   | No file              | `acc95b2ef0f3`  |
| 1743   | No file              | `acc95b2ef0f3`  |
| 1737   | No file              | `acc95b2ef0f3`  |
| 1731   | No file              | `acc95b2ef0f3`  |
| 1725   | No file              | `acc95b2ef0f3`  |
| 1717   | No file              | `acc95b2ef0f3`  |
| 1710   | No file              | `acc95b2ef0f3`  |
| 1704   | No file              | `acc95b2ef0f3`  |
| 1698   | No file              | `acc95b2ef0f3`  |
| 1690   | No file              | `acc95b2ef0f3`  |
| 1685   | No file              | `acc95b2ef0f3`  |
| 1680   | No file              | `acc95b2ef0f3`  |
| 1674   | No file              | `acc95b2ef0f3`  |
| 1668   | No file              | `acc95b2ef0f3`  |
| 1659   | No file              | `acc95b2ef0f3`  |
| 1649   | No file              | `acc95b2ef0f3`  |
| 1642   | No file              | `acc95b2ef0f3`  |
| 1636   | No file              | `acc95b2ef0f3`  |
| 1628   | No file              | `acc95b2ef0f3`  |
| 1622   | No file              | `acc95b2ef0f3`  |
| 1614   | No file              | `acc95b2ef0f3`  |
| 1608   | No file              | `acc95b2ef0f3`  |
| 1602   | No file              | `acc95b2ef0f3`  |
| 1598   | No file              | `acc95b2ef0f3`  |
| 1594   | No file              | `acc95b2ef0f3`  |
| 1590   | No file              | `acc95b2ef0f3`  |
| 1587   | No file              | `acc95b2ef0f3`  |
| 1584   | No file              | `acc95b2ef0f3`  |
| 1579   | No file              | `acc95b2ef0f3`  |
| 1572   | No file              | `acc95b2ef0f3`  |
| 1565   | No file              | `acc95b2ef0f3`  |
| 1559   | No file              | `acc95b2ef0f3`  |
| 1554   | No file              | `acc95b2ef0f3`  |
| 1547   | No file              | `acc95b2ef0f3`  |
| 1537   | No file              | `acc95b2ef0f3`  |
| 1529   | No file              | `acc95b2ef0f3`  |
| 1524   | No file              | `acc95b2ef0f3`  |
| 1519   | No file              | `acc95b2ef0f3`  |
| 1509   | No file              | `acc95b2ef0f3`  |
| 1506   | No file              | `acc95b2ef0f3`  |
| 1504   | No file              | `acc95b2ef0f3`  |
| 1500   | No file              | `acc95b2ef0f3`  |
| 1493   | No file              | `acc95b2ef0f3`  |
| 1489   | No file              | `acc95b2ef0f3`  |
| 1485   | No file              | `acc95b2ef0f3`  |
| 1481   | No file              | `acc95b2ef0f3`  |
| 1474   | No file              | `acc95b2ef0f3`  |
| 1466   | No file              | `acc95b2ef0f3`  |
| 1462   | No file              | `acc95b2ef0f3`  |
| 1459   | No file              | `acc95b2ef0f3`  |
| 1453   | No file              | `acc95b2ef0f3`  |
| 1450   | No file              | `acc95b2ef0f3`  |
| 1445   | No file              | `acc95b2ef0f3`  |
| 1439   | No file              | `acc95b2ef0f3`  |
| 1433   | No file              | `acc95b2ef0f3`  |
| 1430   | No file              | `acc95b2ef0f3`  |
| 1426   | No file              | `acc95b2ef0f3`  |
| 1421   | No file              | `acc95b2ef0f3`  |
| 1417   | No file              | `acc95b2ef0f3`  |
| 1416   | No file              | `acc95b2ef0f3`  |
| 1409   | No file              | `acc95b2ef0f3`  |
| 1405   | No file              | `acc95b2ef0f3`  |
| 1401   | No file              | `acc95b2ef0f3`  |
| 1396   | No file              | `acc95b2ef0f3`  |
| 1391   | No file              | `acc95b2ef0f3`  |
| 1390   | No file              | `acc95b2ef0f3`  |
| 1386   | No file              | `acc95b2ef0f3`  |
| 1381   | No file              | `acc95b2ef0f3`  |
| 1379   | No file              | `acc95b2ef0f3`  |
| 1372   | No file              | `acc95b2ef0f3`  |
| 1366   | No file              | `acc95b2ef0f3`  |
| 1364   | No file              | `acc95b2ef0f3`  |
| 1363   | No file              | `acc95b2ef0f3`  |
| 1360   | No file              | `acc95b2ef0f3`  |
| 1358   | No file              | `acc95b2ef0f3`  |
| 1355   | No file              | `acc95b2ef0f3`  |
| 1351   | No file              | `acc95b2ef0f3`  |
| 1348   | No file              | `acc95b2ef0f3`  |
| 1346   | No file              | `acc95b2ef0f3`  |
| 1341   | No file              | `acc95b2ef0f3`  |
| 1340   | No file              | `acc95b2ef0f3`  |
| 1338   | No file              | `acc95b2ef0f3`  |
| 1335   | No file              | `acc95b2ef0f3`  |
| 1333   | No file              | `acc95b2ef0f3`  |
| 1329   | No file              | `acc95b2ef0f3`  |
| 1327   | No file              | `acc95b2ef0f3`  |
| 1324   | No file              | `acc95b2ef0f3`  |
| 1321   | No file              | `acc95b2ef0f3`  |
| 1319   | No file              | `acc95b2ef0f3`  |
| 1318   | No file              | `acc95b2ef0f3`  |
| 1316   | No file              | `acc95b2ef0f3`  |
| 1313   | No file              | `acc95b2ef0f3`  |
| 1311   | No file              | `acc95b2ef0f3`  |
| 1309   | No file              | `acc95b2ef0f3`  |
| 1304   | No file              | `acc95b2ef0f3`  |
| 1292   | No file              | `acc95b2ef0f3`  |
| 1286   | No file              | `acc95b2ef0f3`  |
| 1280   | No file              | `acc95b2ef0f3`  |
| 1276   | No file              | `acc95b2ef0f3`  |
| 1267   | No file              | `acc95b2ef0f3`  |
| 1261   | No file              | `acc95b2ef0f3`  |
| 1256   | No file              | `acc95b2ef0f3`  |
| 1250   | No file              | `acc95b2ef0f3`  |
| 1246   | No file              | `acc95b2ef0f3`  |
| 1239   | No file              | `acc95b2ef0f3`  |
| 1230   | No file              | `acc95b2ef0f3`  |
| 1226   | No file              | `acc95b2ef0f3`  |
| 1220   | No file              | `acc95b2ef0f3`  |
| 1217   | No file              | `acc95b2ef0f3`  |
| 1211   | No file              | `acc95b2ef0f3`  |
| 1210   | No file              | `acc95b2ef0f3`  |
| 1208   | No file              | `acc95b2ef0f3`  |
| 1203   | No file              | `acc95b2ef0f3`  |
| 1197   | No file              | `acc95b2ef0f3`  |
| 1194   | No file              | `acc95b2ef0f3`  |
| 1192   | No file              | `acc95b2ef0f3`  |
| 1187   | No file              | `acc95b2ef0f3`  |
| 1183   | No file              | `acc95b2ef0f3`  |
| 1177   | No file              | `acc95b2ef0f3`  |
| 1173   | No file              | `acc95b2ef0f3`  |
| 1167   | No file              | `acc95b2ef0f3`  |
| 1164   | No file              | `acc95b2ef0f3`  |
| 1156   | No file              | `acc95b2ef0f3`  |
| 1149   | No file              | `acc95b2ef0f3`  |
| 1144   | No file              | `acc95b2ef0f3`  |
| 1137   | No file              | `acc95b2ef0f3`  |
| 1132   | No file              | `acc95b2ef0f3`  |
| 1127   | No file              | `acc95b2ef0f3`  |
| 1122   | No file              | `acc95b2ef0f3`  |
| 1118   | No file              | `acc95b2ef0f3`  |
| 1114   | No file              | `acc95b2ef0f3`  |
| 1109   | No file              | `acc95b2ef0f3`  |
| 1102   | No file              | `acc95b2ef0f3`  |
| 1096   | No file              | `acc95b2ef0f3`  |
| 1088   | No file              | `acc95b2ef0f3`  |
| 1081   | No file              | `acc95b2ef0f3`  |
| 1076   | No file              | `acc95b2ef0f3`  |
| 1069   | No file              | `acc95b2ef0f3`  |
| 1064   | No file              | `acc95b2ef0f3`  |
| 1058   | No file              | `acc95b2ef0f3`  |
| 1051   | No file              | `acc95b2ef0f3`  |
| 1044   | No file              | `acc95b2ef0f3`  |
| 1036   | No file              | `acc95b2ef0f3`  |
| 1026   | No file              | `acc95b2ef0f3`  |
| 1016   | No file              | `acc95b2ef0f3`  |
| 1009   | No file              | `acc95b2ef0f3`  |
| 1005   | No file              | `acc95b2ef0f3`  |
| 1000   | No file              | `acc95b2ef0f3`  |
| 998    | No file              | `acc95b2ef0f3`  |
| 990    | No file              | `acc95b2ef0f3`  |
| 979    | No file              | `acc95b2ef0f3`  |
| 972    | No file              | `acc95b2ef0f3`  |
| 963    | No file              | `acc95b2ef0f3`  |
| 955    | No file              | `acc95b2ef0f3`  |
| 946    | No file              | `acc95b2ef0f3`  |
| 938    | No file              | `acc95b2ef0f3`  |
| 927    | No file              | `acc95b2ef0f3`  |
| 911    | No file              | `acc95b2ef0f3`  |
| 904    | No file              | `acc95b2ef0f3`  |
| 899    | No file              | `acc95b2ef0f3`  |
| 894    | No file              | `acc95b2ef0f3`  |
| 885    | No file              | `acc95b2ef0f3`  |
| 879    | No file              | `acc95b2ef0f3`  |
| 872    | No file              | `acc95b2ef0f3`  |
| 864    | No file              | `acc95b2ef0f3`  |
| 855    | No file              | `acc95b2ef0f3`  |
| 853    | No file              | `acc95b2ef0f3`  |
| 845    | No file              | `acc95b2ef0f3`  |
| 837    | No file              | `acc95b2ef0f3`  |
| 829    | No file              | `acc95b2ef0f3`  |
| 822    | No file              | `acc95b2ef0f3`  |
| 814    | No file              | `acc95b2ef0f3`  |
| 805    | No file              | `acc95b2ef0f3`  |
| 794    | No file              | `acc95b2ef0f3`  |
| 787    | No file              | `acc95b2ef0f3`  |
| 780    | No file              | `acc95b2ef0f3`  |
| 771    | No file              | `acc95b2ef0f3`  |
| 760    | No file              | `acc95b2ef0f3`  |
| 748    | No file              | `acc95b2ef0f3`  |
| 741    | No file              | `acc95b2ef0f3`  |
| 736    | No file              | `acc95b2ef0f3`  |
| 731    | No file              | `acc95b2ef0f3`  |
| 723    | No file              | `acc95b2ef0f3`  |
| 711    | No file              | `acc95b2ef0f3`  |
| 707    | No file              | `acc95b2ef0f3`  |
| 697    | No file              | `acc95b2ef0f3`  |
| 689    | No file              | `acc95b2ef0f3`  |
| 683    | No file              | `acc95b2ef0f3`  |
| 678    | No file              | `acc95b2ef0f3`  |
| 670    | No file              | `acc95b2ef0f3`  |
| 661    | No file              | `acc95b2ef0f3`  |
| 656    | No file              | `acc95b2ef0f3`  |
| 652    | No file              | `acc95b2ef0f3`  |
| 643    | No file              | `acc95b2ef0f3`  |
| 637    | No file              | `acc95b2ef0f3`  |
| 630    | No file              | `acc95b2ef0f3`  |
| 627    | No file              | `acc95b2ef0f3`  |
| 621    | No file              | `acc95b2ef0f3`  |
| 617    | No file              | `acc95b2ef0f3`  |
| 615    | No file              | `acc95b2ef0f3`  |
| 606    | No file              | `acc95b2ef0f3`  |
| 599    | No file              | `acc95b2ef0f3`  |
| 592    | No file              | `acc95b2ef0f3`  |
| 586    | No file              | `acc95b2ef0f3`  |
| 577    | No file              | `acc95b2ef0f3`  |
| 569    | No file              | `acc95b2ef0f3`  |
| 561    | No file              | `acc95b2ef0f3`  |
| 554    | No file              | `acc95b2ef0f3`  |
| 542    | No file              | `acc95b2ef0f3`  |
| 532    | No file              | `acc95b2ef0f3`  |
| 531    | No file              | `acc95b2ef0f3`  |
| 526    | No file              | `acc95b2ef0f3`  |
| 521    | No file              | `acc95b2ef0f3`  |
| 517    | No file              | `acc95b2ef0f3`  |
| 510    | No file              | `acc95b2ef0f3`  |
| 508    | No file              | `acc95b2ef0f3`  |
| 504    | No file              | `acc95b2ef0f3`  |
| 497    | No file              | `acc95b2ef0f3`  |
| 491    | No file              | `acc95b2ef0f3`  |
| 485    | No file              | `acc95b2ef0f3`  |
| 478    | No file              | `acc95b2ef0f3`  |
| 472    | No file              | `acc95b2ef0f3`  |
| 466    | No file              | `acc95b2ef0f3`  |
| 457    | No file              | `acc95b2ef0f3`  |
| 452    | No file              | `acc95b2ef0f3`  |
| 449    | No file              | `acc95b2ef0f3`  |
| 435    | No file              | `acc95b2ef0f3`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                    |
| --------------------- | -------- | ----------------------- |
| `languagedata_en.loc` | Optional | Item names (LOC type 0) |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset                      | Type                      | Field                | Notes                                                       |
| --------------------------- | ------------------------- | -------------------- | ----------------------------------------------------------- |
| `+0x00`                     | char[4]                   | magic                | ASCII `PABR`                                                |
| `+0x04`                     | u32                       | row_count            | Number of rows                                              |
| `+0x08`                     | Row[row_count]            | rows                 | See Row                                                     |
| `rows+0x00`                 | u32                       | track_count          | Number of `tracks`; equals `row_count` (clients 2107 to 3482, and 3537) |
| `rows+0x04`                 | Reward Track[track_count = row_count] | tracks   | One per row, in row order; see Reward Track and Notes |
| `tracks+0x00`               | u32[..table_start]        | unknown_after_tracks | 0 bytes up to client 3002, 48 on 3251, 168 on 3482; see Open Questions |
| `unknown_after_tracks+0x00` | String Table              | string_table         | See String Table                                            |
| `EOF-0x08`                  | u32                       | table_start          | Offset of the string table                                  |
| `EOF-0x04`                  | u32                       | zero                 | Always `0`                                                  |

### Row (75 bytes)

| Offset  | Type   | Field             | Notes                                                                                     |
| ------- | ------ | ----------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16    | pass_key          | Row key, `1` to `31` on client 3482; `ToClient_GetCurrentSpecialPassKey()`                  |
| `+0x02` | u64    | start_time        | Unix seconds (UTC); the start date of the period text on 30 of 31 rows (client 3482)       |
| `+0x0A` | u64    | end_time          | Unix seconds (UTC); the end date of the period text on 30 of 31 rows                       |
| `+0x12` | u64    | sale_end_time     | Unix seconds (UTC), between the two; the end of the `패스 판매 기간` (pass sale) the description names, 31 of 31 |
| `+0x1A` | u32    | title_index       | String table index of the title (`스페셜 패스 - 솔라레 스페셜`); `ToClient_GetSpecialPassTitle` |
| `+0x1E` | u32    | period_index      | String table index of the period text (`2026년 4월 30일 ~ 2026년 5월 28일`); `ToClient_GetSpecialPassPeriod` |
| `+0x22` | u32    | description_index | String table index of the description; `ToClient_GetSpecialPassDesc`                       |
| `+0x26` | u32[8] | texture_indices   | String table indices of texture keys, one per `__eSpecialPassTextureIDType_*`; see Textures |
| `+0x46` | u32    | content_type      | `__eSpecialPassContentType_*`; see Content Types                                           |
| `+0x4A` | u8     | unknown_4a        | `0` on every row (clients 3002 to 3537)                                                    |

### Reward Track (variable: 4 bytes + steps)

| Offset  | Type             | Field      | Notes                                                        |
| ------- | ---------------- | ---------- | ------------------------------------------------------------ |
| `+0x00` | u32              | step_count | Number of `steps`; `14` on every track (clients 2107 to 3482) |
| `+0x04` | Step[step_count] | steps      | See Step                                                     |

### Step (34 bytes)

| Offset  | Type | Field            | Notes                                                                           |
| ------- | ---- | ---------------- | ------------------------------------------------------------------------------- |
| `+0x00` | u16  | pass_key         | The `pass_key` of the track's row, on every step                                |
| `+0x02` | u32  | basic_item_key   | Free reward, packed as `enchant_level << 24 \| item_id`; `ToClient_GetSpecialPassItemEnchantKey(key, false, i)` |
| `+0x06` | u64  | basic_item_count | Amount of `basic_item_key`; `ToClient_GetSpecialPassItemCount(key, false, i)`    |
| `+0x0E` | u32  | pass_item_key    | Reward of pass holders, packed the same way; `isPass` `true`                     |
| `+0x12` | u64  | pass_item_count  | Amount of `pass_item_key`                                                        |
| `+0x1A` | u64  | reward_point     | Pass Points that unlock the step, rising step by step; `ToClient_GetSpecialPassItemRewardPoint` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                   |
| ------- | ------------------ | ------------ | --------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; 68 on client 3482    |
| `+0x04` | pstr[string_count] | strings      | UTF-16LE Korean texts the rows index    |

## Layout 2

The row has no `texture_indices`. Client 3537 keeps every other field of
the 31 rows of client 3482.

### Row (43 bytes)

| Offset  | Type | Field             | Notes |
| ------- | ---- | ----------------- | ----- |
| `+0x00` | u16  | pass_key          |       |
| `+0x02` | u64  | start_time        |       |
| `+0x0A` | u64  | end_time          |       |
| `+0x12` | u64  | sale_end_time     |       |
| `+0x1A` | u32  | title_index       |       |
| `+0x1E` | u32  | period_index      |       |
| `+0x22` | u32  | description_index |       |
| `+0x26` | u32  | content_type      |       |
| `+0x2A` | u8   | unknown_4a        |       |

## Layout 1

### Row (42 bytes)

| Offset  | Type | Field             | Notes                                      |
| ------- | ---- | ----------------- | ------------------------------------------ |
| `+0x00` | u16  | pass_key          |                                            |
| `+0x02` | u64  | start_time        |                                            |
| `+0x0A` | u64  | end_time          |                                            |
| `+0x12` | u64  | sale_end_time     |                                            |
| `+0x1A` | u32  | title_index       |                                            |
| `+0x1E` | u32  | period_index      |                                            |
| `+0x22` | u32  | description_index |                                            |
| `+0x26` | u32  | unknown_26        | `0` on every row (clients 2107 to 2765)    |

### Step (26 bytes)

| Offset  | Type | Field            | Notes                              |
| ------- | ---- | ---------------- | ---------------------------------- |
| `+0x00` | u16  | pass_key         |                                    |
| `+0x02` | u32  | basic_item_key   |                                    |
| `+0x06` | u64  | basic_item_count |                                    |
| `+0x0E` | u32  | pass_item_key    |                                    |
| `+0x12` | u64  | pass_item_count  | No `reward_point`: a step is a day |

## Content Types

The Lua lists the five `__eSpecialPassContentType_*` values in this order
for the window's type buttons; the titles of the rows give the numbers
(client 3482):

| Value | Lua enum  | Title of the rows        | English (LOC type 0 pass item) | Rows |
| ----- | --------- | ------------------------ | ------------------------------ | ---- |
| 1     | `Daily`   | (스페셜 패스 -) 데일리 스페셜 | Daily Special Pass           | 21   |
| 2     | `Solare`  | 스페셜 패스 - 솔라레 스페셜  | Solare Special Pass            | 5    |
| 3     | `Monster` | 스페셜 패스 - 사냥 스페셜    | Combat Special Pass            | 3    |
| 4     | `Barter`  | 스페셜 패스 - 항해 스페셜    | Sailing Special Pass           | 1    |
| 5     | `Collect` | 스페셜 패스 - 채집 스페셜    | Gathering Special Pass         | 1    |

The Daily tracks count days (`reward_point` `1` to `14`), the others
Pass Points: `2` to `70` (Solare), `500` to `16000` (Combat), `10` to
`400` (Sailing) and `50` to `5000` (Gathering) on client 3482. The LOC
type 0 text of the Gathering pass item says "Earn Pass Points through
gathering activities", that of the Sailing pass "Earn Pass Points from
bartering".

## Field Names

The Special Pass is newer than client 1784: the file is not in its archives and
no sheet of the version 1784 server datasheets covers it. The names follow the
getters of `panel_event_specialpass_all_1.luac` (client 3482); the free item is
the `isPass` `false` slot because every step's second item is the better one
(Black Friday Box I and II, a 7-day Value Pack and a Classic Outfit Box). The
three times are named by the texts the row indexes: the period text holds the
dates of `start_time` and `end_time`, and every description ends with the pass
sale period, whose last day is `sale_end_time` on all 31 rows. Pass 5 starts at
2023-08-22 21:01 UTC, the evening before its text's 23 August; pass 16 ends a
week after its text's 27 November 2025. `texture_indices` follows
`ToClient_GetSpecialPassTextureID(passKey, textureType)` in
[`panel_event_specialpass_all_1.luac`](../lua/panel_event_specialpass_all_1_luac.md)
(client 3537); see Textures.

## Textures

Client 3537 calls `ToClient_GetSpecialPassTextureID(passKey, type)` with
eight `__eSpecialPassTextureIDType_*` values for the window background,
title image, title line, Pearl Shop button and item slots. The eight
indices of a row name texture keys of the same kinds in the same order
(pass 26, client 3537):

| Index | Lua type                | Key on pass 26                                          |
| ----- | ----------------------- | ------------------------------------------------------- |
| 0     | `MainBg`                | `Ingame_Banner_Event_NewType_21`                        |
| 1     | `Title`                 | `Ingame_Banner_Event_NewType_Title_08`                  |
| 2     | `DecoLine`              | `Combine_Etc_Event_New_Type_04_Deco_MainTitle_Line`     |
| 3     | `PearlShopButton`       | `Combine_Etc_Event_New_Type_04_BTN_MainTitle_02_Normal` |
| 4     | `PearlShopButton_On`    | `Combine_Etc_Event_New_Type_04_BTN_MainTitle_02_Over`   |
| 5     | `PearlShopButton_Click` | `Combine_Etc_Event_New_Type_04_BTN_MainTitle_02_Click`  |
| 6     | `ItemSlotNormal`        | `Combine_Etc_Event_New_Type_04_Frm_Slot_02`             |
| 7     | `ItemSlotNoticeLine`    | `Combine_Etc_Event_New_Type_04_Frm_Slot_04`             |

On client 3537, 7 of the 32 passes (26, 27, 29 to 32) set textures; the
others point all eight indices at the empty string. Passes 30 and 31 share
the frames of pass 26 under their own background and title.

## Notes

- Client 2107 has 1 pass, 2519 has 9, 2765 has 12 (Layout 1); 3002 has
  15, 3251 has 18 and 3474 and 3482 have 31 (Layout 2); 3537 has 32
  (Layout 3). Client 3251 is the first with a type other than Daily (one
  Solare pass).
- `tracks` is counted by `track_count` tied to `row_count`
  (`[track_count = row_count]`) because an older file can walk Layout 3
  otherwise: the 15 rows of client 3062, read 32 bytes longer each, end
  exactly at its second reward track (15 x 32 = 480 bytes, one track of
  14 steps), and the walk goes on in step. Read that way, `track_count` is
  `0` where `row_count` is `15`. The parser (`_bss/specialpass/`) makes the
  same check.
- The handler (`_bss/specialpass/`) shows one row per step, in file order:
  the pass key, type, title, the three times, the step number, Pass
  Points, both reward items with their counts, the set textures as
  `MainBg: Ingame_Banner_Event_NewType_21` (Lua type and key; `-` for a
  pass without textures or a file older than Layout 3) and the description.
  Layout 1 steps show `-` for the type and the Pass Points.

## Open Questions

### What the u32 Values After the Tracks Hold

`unknown_after_tracks` grows with the content types in use. Client 3251
(Daily and Solare) holds `0 0 0 0 1 | 0 0 0 0 5 2 3`, client 3482 (all
five types) `0 0 0 0 0 0 0 1 | 0 0 0 0 0 0 0 5 2 3 | 0 0 0 0 0 0 0 1 |
0 0 0 0 0 0 0 1 | 0 0 0 0 0 0 0 1`: one group per type in value order,
each a run of zeros (4 on 3251, 7 on 3482) and a `1`, the Solare group
`5 2 3`. Pass Points per action (one per day, monster, barter or
gathering, and per Solare result) fit the values, but no Lua getter reads
them and the zero runs do not match a count in the file.

### What `unknown_4a` and Layout 1 `unknown_26` Hold

The u8 at the end of a row is `0` on all 31 rows of client 3482 and all 32
of client 3537; Layout 1 has a u32 `0` where Layout 2 has `content_type`.
Whether the old u32 is the content type before Daily was numbered `1` is
open.
