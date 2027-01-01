# `moonblessingss.dbss` Format

## Purpose

The Moon's Blessing events of the Pearl Shop: per event its period, the
Pearl total of its top level, a Korean description and its levels. Each
level has a Korean title (`800펄 사용`, "use 800 Pearls"), its item rewards
as quest reward entries and the Pearls spent that unlock it.
`panel_ingamecashshop_moonblessing_renew_all_1.luac` shows the levels
through `ToClient_GetMoonBlessingRewardAt()` (`getTitle()`,
`getBaseRewardCount()`, `getBaseRewardAt(i)`, `getTargetUsedPearl()`) and
the event text through `ToClient_GetMoonBlessingDesc()`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes  | Records                             | Row bytes |
| ------ | -------------- | --------------------- | ------ | ----------------------------------- | --------- |
| 2      | 3561 and later | `moonblessingss.dbss` | 49,738 | 12 Row, 101 Level, 232 Reward Entry | 180       |
| 1      | 2923 to 3537   | `moonblessingss.dbss` | 49,274 | 232 Reward Entry, 101 Level, 12 Row | 178       |

| Layout | File                  | Known            | Unknown     |
| ------ | --------------------- | ---------------- | ----------- |
| 2      | `moonblessingss.dbss` | 49,702 B (99.9%) | 36 B (0.1%) |
| 1      | `moonblessingss.dbss` | 49,238 B (99.9%) | 36 B (0.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `3f92f2b5856b`  |
| 3561   | Layout 2             | `3f92f2b5856b`  |
| 3537   | Layout 1             | `3f92f2b5856b`  |
| 3483   | Layout 1             | `3f92f2b5856b`  |
| 3482   | Layout 1             | `3f92f2b5856b`  |
| 3474   | Layout 1             | `3f92f2b5856b`  |
| 3473   | Layout 1             | `3f92f2b5856b`  |
| 3464   | Layout 1             | `3f92f2b5856b`  |
| 3458   | Layout 1             | `3f92f2b5856b`  |
| 3454   | Layout 1             | `3f92f2b5856b`  |
| 3444   | Layout 1             | `3f92f2b5856b`  |
| 3435   | Layout 1             | `3f92f2b5856b`  |
| 3426   | Layout 1             | `3f92f2b5856b`  |
| 3418   | Layout 1             | `3f92f2b5856b`  |
| 3412   | Layout 1             | `3f92f2b5856b`  |
| 3402   | Layout 1             | `3f92f2b5856b`  |
| 3396   | Layout 1             | `3f92f2b5856b`  |
| 3387   | Layout 1             | `3f92f2b5856b`  |
| 3381   | Layout 1             | `3f92f2b5856b`  |
| 3373   | Layout 1             | `3f92f2b5856b`  |
| 3364   | Layout 1             | `3f92f2b5856b`  |
| 3356   | Layout 1             | `3f92f2b5856b`  |
| 3349   | Layout 1             | `3f92f2b5856b`  |
| 3342   | Layout 1             | `3f92f2b5856b`  |
| 3335   | Layout 1             | `3f92f2b5856b`  |
| 3326   | Layout 1             | `3f92f2b5856b`  |
| 3321   | Layout 1             | `3f92f2b5856b`  |
| 3314   | Layout 1             | `3f92f2b5856b`  |
| 3303   | Layout 1             | `3f92f2b5856b`  |
| 3302   | Layout 1             | `3f92f2b5856b`  |
| 3293   | Layout 1             | `3f92f2b5856b`  |
| 3283   | Layout 1             | `3f92f2b5856b`  |
| 3275   | Layout 1             | `3f92f2b5856b`  |
| 3267   | Layout 1             | `3f92f2b5856b`  |
| 3258   | Layout 1             | `3f92f2b5856b`  |
| 3251   | Layout 1             | `3f92f2b5856b`  |
| 3242   | Layout 1             | `3f92f2b5856b`  |
| 3235   | Layout 1             | `3f92f2b5856b`  |
| 3229   | Layout 1             | `3f92f2b5856b`  |
| 3212   | Layout 1             | `3f92f2b5856b`  |
| 3203   | Layout 1             | `3f92f2b5856b`  |
| 3193   | Layout 1             | `3f92f2b5856b`  |
| 3186   | Layout 1             | `3f92f2b5856b`  |
| 3177   | Layout 1             | `3f92f2b5856b`  |
| 3169   | Layout 1             | `3f92f2b5856b`  |
| 3158   | Layout 1             | `3f92f2b5856b`  |
| 3151   | Layout 1             | `3f92f2b5856b`  |
| 3144   | Layout 1             | `3f92f2b5856b`  |
| 3133   | Layout 1             | `3f92f2b5856b`  |
| 3125   | Layout 1             | `3f92f2b5856b`  |
| 3118   | Layout 1             | `3f92f2b5856b`  |
| 3111   | Layout 1             | `3f92f2b5856b`  |
| 3103   | Layout 1             | `3f92f2b5856b`  |
| 3095   | Layout 1             | `3f92f2b5856b`  |
| 3086   | Layout 1             | `3f92f2b5856b`  |
| 3072   | Layout 1             | `3f92f2b5856b`  |
| 3062   | Layout 1             | `3f92f2b5856b`  |
| 3052   | Layout 1             | `3f92f2b5856b`  |
| 3045   | Layout 1             | `3f92f2b5856b`  |
| 3037   | Layout 1             | `3f92f2b5856b`  |
| 3030   | Layout 1             | `3f92f2b5856b`  |
| 3021   | Layout 1             | `3f92f2b5856b`  |
| 3012   | Layout 1             | `3f92f2b5856b`  |
| 3002   | Layout 1             | `3f92f2b5856b`  |
| 2995   | Layout 1             | `3f92f2b5856b`  |
| 2987   | Layout 1             | `3f92f2b5856b`  |
| 2978   | Layout 1             | `3f92f2b5856b`  |
| 2970   | Layout 1             | `3f92f2b5856b`  |
| 2959   | Layout 1             | `3f92f2b5856b`  |
| 2951   | Layout 1             | `3f92f2b5856b`  |
| 2942   | Layout 1             | `3f92f2b5856b`  |
| 2935   | Layout 1             | `3f92f2b5856b`  |
| 2932   | Layout 1             | `3f92f2b5856b`  |
| 2923   | Layout 1             | `3f92f2b5856b`  |
| 2919   | No documented layout | `3f92f2b5856b`  |
| 2907   | No documented layout | `3f92f2b5856b`  |
| 2900   | No documented layout | `3f92f2b5856b`  |
| 2891   | No documented layout | `3f92f2b5856b`  |
| 2882   | No documented layout | `3f92f2b5856b`  |
| 2872   | No documented layout | `3f92f2b5856b`  |
| 2863   | No documented layout | `3f92f2b5856b`  |
| 2855   | No documented layout | `3f92f2b5856b`  |
| 2849   | No documented layout | `3f92f2b5856b`  |
| 2844   | No documented layout | `3f92f2b5856b`  |
| 2834   | No documented layout | `3f92f2b5856b`  |
| 2825   | No documented layout | `3f92f2b5856b`  |
| 2819   | No documented layout | `3f92f2b5856b`  |
| 2811   | No file              | `3f92f2b5856b`  |
| 2803   | No file              | `3f92f2b5856b`  |
| 2794   | No file              | `3f92f2b5856b`  |
| 2783   | No file              | `3f92f2b5856b`  |
| 2774   | No file              | `3f92f2b5856b`  |
| 2765   | No file              | `3f92f2b5856b`  |
| 2756   | No file              | `3f92f2b5856b`  |
| 2750   | No file              | `3f92f2b5856b`  |
| 2743   | No file              | `3f92f2b5856b`  |
| 2736   | No file              | `3f92f2b5856b`  |
| 2726   | No file              | `3f92f2b5856b`  |
| 2717   | No file              | `3f92f2b5856b`  |
| 2709   | No file              | `3f92f2b5856b`  |
| 2703   | No file              | `3f92f2b5856b`  |
| 2695   | No file              | `3f92f2b5856b`  |
| 2684   | No file              | `3f92f2b5856b`  |
| 2672   | No file              | `3f92f2b5856b`  |
| 2665   | No file              | `3f92f2b5856b`  |
| 2657   | No file              | `3f92f2b5856b`  |
| 2649   | No file              | `3f92f2b5856b`  |
| 2644   | No file              | `3f92f2b5856b`  |
| 2637   | No file              | `3f92f2b5856b`  |
| 2629   | No file              | `3f92f2b5856b`  |
| 2619   | No file              | `3f92f2b5856b`  |
| 2612   | No file              | `3f92f2b5856b`  |
| 2606   | No file              | `3f92f2b5856b`  |
| 2602   | No file              | `3f92f2b5856b`  |
| 2601   | No file              | `3f92f2b5856b`  |
| 2592   | No file              | `3f92f2b5856b`  |
| 2583   | No file              | `3f92f2b5856b`  |
| 2575   | No file              | `3f92f2b5856b`  |
| 2567   | No file              | `3f92f2b5856b`  |
| 2560   | No file              | `3f92f2b5856b`  |
| 2553   | No file              | `3f92f2b5856b`  |
| 2545   | No file              | `3f92f2b5856b`  |
| 2538   | No file              | `3f92f2b5856b`  |
| 2529   | No file              | `3f92f2b5856b`  |
| 2519   | No file              | `3f92f2b5856b`  |
| 2513   | No file              | `3f92f2b5856b`  |
| 2510   | No file              | `3f92f2b5856b`  |
| 2507   | No file              | `3f92f2b5856b`  |
| 2503   | No file              | `3f92f2b5856b`  |
| 2498   | No file              | `3f92f2b5856b`  |
| 2492   | No file              | `3f92f2b5856b`  |
| 2487   | No file              | `3f92f2b5856b`  |
| 2480   | No file              | `3f92f2b5856b`  |
| 2474   | No file              | `3f92f2b5856b`  |
| 2468   | No file              | `3f92f2b5856b`  |
| 2460   | No file              | `3f92f2b5856b`  |
| 2453   | No file              | `3f92f2b5856b`  |
| 2444   | No file              | `3f92f2b5856b`  |
| 2438   | No file              | `3f92f2b5856b`  |
| 2434   | No file              | `3f92f2b5856b`  |
| 2429   | No file              | `3f92f2b5856b`  |
| 2421   | No file              | `3f92f2b5856b`  |
| 2414   | No file              | `3f92f2b5856b`  |
| 2407   | No file              | `3f92f2b5856b`  |
| 2401   | No file              | `3f92f2b5856b`  |
| 2397   | No file              | `3f92f2b5856b`  |
| 2393   | No file              | `3f92f2b5856b`  |
| 2384   | No file              | `3f92f2b5856b`  |
| 2378   | No file              | `3f92f2b5856b`  |
| 2372   | No file              | `3f92f2b5856b`  |
| 2358   | No file              | `3f92f2b5856b`  |
| 2352   | No file              | `3f92f2b5856b`  |
| 2347   | No file              | `3f92f2b5856b`  |
| 2343   | No file              | `3f92f2b5856b`  |
| 2335   | No file              | `3f92f2b5856b`  |
| 2327   | No file              | `3f92f2b5856b`  |
| 2324   | No file              | `3f92f2b5856b`  |
| 2319   | No file              | `3f92f2b5856b`  |
| 2313   | No file              | `3f92f2b5856b`  |
| 2308   | No file              | `3f92f2b5856b`  |
| 2302   | No file              | `3f92f2b5856b`  |
| 2295   | No file              | `3f92f2b5856b`  |
| 2290   | No file              | `3f92f2b5856b`  |
| 2284   | No file              | `3f92f2b5856b`  |
| 2276   | No file              | `3f92f2b5856b`  |
| 2269   | No file              | `3f92f2b5856b`  |
| 2259   | No file              | `3f92f2b5856b`  |
| 2250   | No file              | `3f92f2b5856b`  |
| 2243   | No file              | `3f92f2b5856b`  |
| 2235   | No file              | `3f92f2b5856b`  |
| 2229   | No file              | `3f92f2b5856b`  |
| 2224   | No file              | `3f92f2b5856b`  |
| 2218   | No file              | `3f92f2b5856b`  |
| 2215   | No file              | `3f92f2b5856b`  |
| 2207   | No file              | `3f92f2b5856b`  |
| 2203   | No file              | `3f92f2b5856b`  |
| 2196   | No file              | `3f92f2b5856b`  |
| 2192   | No file              | `3f92f2b5856b`  |
| 2189   | No file              | `3f92f2b5856b`  |
| 2183   | No file              | `3f92f2b5856b`  |
| 2179   | No file              | `3f92f2b5856b`  |
| 2171   | No file              | `3f92f2b5856b`  |
| 2163   | No file              | `3f92f2b5856b`  |
| 2156   | No file              | `3f92f2b5856b`  |
| 2151   | No file              | `3f92f2b5856b`  |
| 2147   | No file              | `3f92f2b5856b`  |
| 2142   | No file              | `3f92f2b5856b`  |
| 2138   | No file              | `3f92f2b5856b`  |
| 2134   | No file              | `3f92f2b5856b`  |
| 2130   | No file              | `3f92f2b5856b`  |
| 2122   | No file              | `3f92f2b5856b`  |
| 2107   | No file              | `3f92f2b5856b`  |
| 2098   | No file              | `3f92f2b5856b`  |
| 2089   | No file              | `3f92f2b5856b`  |
| 2081   | No file              | `3f92f2b5856b`  |
| 2073   | No file              | `3f92f2b5856b`  |
| 2067   | No file              | `3f92f2b5856b`  |
| 2063   | No file              | `3f92f2b5856b`  |
| 2059   | No file              | `3f92f2b5856b`  |
| 2052   | No file              | `3f92f2b5856b`  |
| 2044   | No file              | `3f92f2b5856b`  |
| 2039   | No file              | `3f92f2b5856b`  |
| 2032   | No file              | `3f92f2b5856b`  |
| 2025   | No file              | `3f92f2b5856b`  |
| 2011   | No file              | `3f92f2b5856b`  |
| 2005   | No file              | `3f92f2b5856b`  |
| 2000   | No file              | `3f92f2b5856b`  |
| 1996   | No file              | `3f92f2b5856b`  |
| 1991   | No file              | `3f92f2b5856b`  |
| 1985   | No file              | `3f92f2b5856b`  |
| 1980   | No file              | `3f92f2b5856b`  |
| 1969   | No file              | `3f92f2b5856b`  |
| 1964   | No file              | `3f92f2b5856b`  |
| 1958   | No file              | `3f92f2b5856b`  |
| 1950   | No file              | `3f92f2b5856b`  |
| 1945   | No file              | `3f92f2b5856b`  |
| 1937   | No file              | `3f92f2b5856b`  |
| 1933   | No file              | `3f92f2b5856b`  |
| 1927   | No file              | `3f92f2b5856b`  |
| 1921   | No file              | `3f92f2b5856b`  |
| 1914   | No file              | `3f92f2b5856b`  |
| 1908   | No file              | `3f92f2b5856b`  |
| 1897   | No file              | `3f92f2b5856b`  |
| 1892   | No file              | `3f92f2b5856b`  |
| 1886   | No file              | `3f92f2b5856b`  |
| 1881   | No file              | `3f92f2b5856b`  |
| 1871   | No file              | `3f92f2b5856b`  |
| 1866   | No file              | `3f92f2b5856b`  |
| 1862   | No file              | `3f92f2b5856b`  |
| 1854   | No file              | `3f92f2b5856b`  |
| 1846   | No file              | `3f92f2b5856b`  |
| 1838   | No file              | `3f92f2b5856b`  |
| 1832   | No file              | `3f92f2b5856b`  |
| 1826   | No file              | `3f92f2b5856b`  |
| 1822   | No file              | `3f92f2b5856b`  |
| 1818   | No file              | `3f92f2b5856b`  |
| 1804   | No file              | `3f92f2b5856b`  |
| 1794   | No file              | `3f92f2b5856b`  |
| 1790   | No file              | `3f92f2b5856b`  |
| 1784   | No file              | `3f92f2b5856b`  |
| 1774   | No file              | `3f92f2b5856b`  |
| 1771   | No file              | `3f92f2b5856b`  |
| 1762   | No file              | `3f92f2b5856b`  |
| 1759   | No file              | `3f92f2b5856b`  |
| 1754   | No file              | `3f92f2b5856b`  |
| 1749   | No file              | `3f92f2b5856b`  |
| 1743   | No file              | `3f92f2b5856b`  |
| 1737   | No file              | `3f92f2b5856b`  |
| 1731   | No file              | `3f92f2b5856b`  |
| 1725   | No file              | `3f92f2b5856b`  |
| 1717   | No file              | `3f92f2b5856b`  |
| 1710   | No file              | `3f92f2b5856b`  |
| 1704   | No file              | `3f92f2b5856b`  |
| 1698   | No file              | `3f92f2b5856b`  |
| 1690   | No file              | `3f92f2b5856b`  |
| 1685   | No file              | `3f92f2b5856b`  |
| 1680   | No file              | `3f92f2b5856b`  |
| 1674   | No file              | `3f92f2b5856b`  |
| 1668   | No file              | `3f92f2b5856b`  |
| 1659   | No file              | `3f92f2b5856b`  |
| 1649   | No file              | `3f92f2b5856b`  |
| 1642   | No file              | `3f92f2b5856b`  |
| 1636   | No file              | `3f92f2b5856b`  |
| 1628   | No file              | `3f92f2b5856b`  |
| 1622   | No file              | `3f92f2b5856b`  |
| 1614   | No file              | `3f92f2b5856b`  |
| 1608   | No file              | `3f92f2b5856b`  |
| 1602   | No file              | `3f92f2b5856b`  |
| 1598   | No file              | `3f92f2b5856b`  |
| 1594   | No file              | `3f92f2b5856b`  |
| 1590   | No file              | `3f92f2b5856b`  |
| 1587   | No file              | `3f92f2b5856b`  |
| 1584   | No file              | `3f92f2b5856b`  |
| 1579   | No file              | `3f92f2b5856b`  |
| 1572   | No file              | `3f92f2b5856b`  |
| 1565   | No file              | `3f92f2b5856b`  |
| 1559   | No file              | `3f92f2b5856b`  |
| 1554   | No file              | `3f92f2b5856b`  |
| 1547   | No file              | `3f92f2b5856b`  |
| 1537   | No file              | `3f92f2b5856b`  |
| 1529   | No file              | `3f92f2b5856b`  |
| 1524   | No file              | `3f92f2b5856b`  |
| 1519   | No file              | `3f92f2b5856b`  |
| 1509   | No file              | `3f92f2b5856b`  |
| 1506   | No file              | `3f92f2b5856b`  |
| 1504   | No file              | `3f92f2b5856b`  |
| 1500   | No file              | `3f92f2b5856b`  |
| 1493   | No file              | `3f92f2b5856b`  |
| 1489   | No file              | `3f92f2b5856b`  |
| 1485   | No file              | `3f92f2b5856b`  |
| 1481   | No file              | `3f92f2b5856b`  |
| 1474   | No file              | `3f92f2b5856b`  |
| 1466   | No file              | `3f92f2b5856b`  |
| 1462   | No file              | `3f92f2b5856b`  |
| 1459   | No file              | `3f92f2b5856b`  |
| 1453   | No file              | `3f92f2b5856b`  |
| 1450   | No file              | `3f92f2b5856b`  |
| 1445   | No file              | `3f92f2b5856b`  |
| 1439   | No file              | `3f92f2b5856b`  |
| 1433   | No file              | `3f92f2b5856b`  |
| 1430   | No file              | `3f92f2b5856b`  |
| 1426   | No file              | `3f92f2b5856b`  |
| 1421   | No file              | `3f92f2b5856b`  |
| 1417   | No file              | `3f92f2b5856b`  |
| 1416   | No file              | `3f92f2b5856b`  |
| 1409   | No file              | `3f92f2b5856b`  |
| 1405   | No file              | `3f92f2b5856b`  |
| 1401   | No file              | `3f92f2b5856b`  |
| 1396   | No file              | `3f92f2b5856b`  |
| 1391   | No file              | `3f92f2b5856b`  |
| 1390   | No file              | `3f92f2b5856b`  |
| 1386   | No file              | `3f92f2b5856b`  |
| 1381   | No file              | `3f92f2b5856b`  |
| 1379   | No file              | `3f92f2b5856b`  |
| 1372   | No file              | `3f92f2b5856b`  |
| 1366   | No file              | `3f92f2b5856b`  |
| 1364   | No file              | `3f92f2b5856b`  |
| 1363   | No file              | `3f92f2b5856b`  |
| 1360   | No file              | `3f92f2b5856b`  |
| 1358   | No file              | `3f92f2b5856b`  |
| 1355   | No file              | `3f92f2b5856b`  |
| 1351   | No file              | `3f92f2b5856b`  |
| 1348   | No file              | `3f92f2b5856b`  |
| 1346   | No file              | `3f92f2b5856b`  |
| 1341   | No file              | `3f92f2b5856b`  |
| 1340   | No file              | `3f92f2b5856b`  |
| 1338   | No file              | `3f92f2b5856b`  |
| 1335   | No file              | `3f92f2b5856b`  |
| 1333   | No file              | `3f92f2b5856b`  |
| 1329   | No file              | `3f92f2b5856b`  |
| 1327   | No file              | `3f92f2b5856b`  |
| 1324   | No file              | `3f92f2b5856b`  |
| 1321   | No file              | `3f92f2b5856b`  |
| 1319   | No file              | `3f92f2b5856b`  |
| 1318   | No file              | `3f92f2b5856b`  |
| 1316   | No file              | `3f92f2b5856b`  |
| 1313   | No file              | `3f92f2b5856b`  |
| 1311   | No file              | `3f92f2b5856b`  |
| 1309   | No file              | `3f92f2b5856b`  |
| 1304   | No file              | `3f92f2b5856b`  |
| 1292   | No file              | `3f92f2b5856b`  |
| 1286   | No file              | `3f92f2b5856b`  |
| 1280   | No file              | `3f92f2b5856b`  |
| 1276   | No file              | `3f92f2b5856b`  |
| 1267   | No file              | `3f92f2b5856b`  |
| 1261   | No file              | `3f92f2b5856b`  |
| 1256   | No file              | `3f92f2b5856b`  |
| 1250   | No file              | `3f92f2b5856b`  |
| 1246   | No file              | `3f92f2b5856b`  |
| 1239   | No file              | `3f92f2b5856b`  |
| 1230   | No file              | `3f92f2b5856b`  |
| 1226   | No file              | `3f92f2b5856b`  |
| 1220   | No file              | `3f92f2b5856b`  |
| 1217   | No file              | `3f92f2b5856b`  |
| 1211   | No file              | `3f92f2b5856b`  |
| 1210   | No file              | `3f92f2b5856b`  |
| 1208   | No file              | `3f92f2b5856b`  |
| 1203   | No file              | `3f92f2b5856b`  |
| 1197   | No file              | `3f92f2b5856b`  |
| 1194   | No file              | `3f92f2b5856b`  |
| 1192   | No file              | `3f92f2b5856b`  |
| 1187   | No file              | `3f92f2b5856b`  |
| 1183   | No file              | `3f92f2b5856b`  |
| 1177   | No file              | `3f92f2b5856b`  |
| 1173   | No file              | `3f92f2b5856b`  |
| 1167   | No file              | `3f92f2b5856b`  |
| 1164   | No file              | `3f92f2b5856b`  |
| 1156   | No file              | `3f92f2b5856b`  |
| 1149   | No file              | `3f92f2b5856b`  |
| 1144   | No file              | `3f92f2b5856b`  |
| 1137   | No file              | `3f92f2b5856b`  |
| 1132   | No file              | `3f92f2b5856b`  |
| 1127   | No file              | `3f92f2b5856b`  |
| 1122   | No file              | `3f92f2b5856b`  |
| 1118   | No file              | `3f92f2b5856b`  |
| 1114   | No file              | `3f92f2b5856b`  |
| 1109   | No file              | `3f92f2b5856b`  |
| 1102   | No file              | `3f92f2b5856b`  |
| 1096   | No file              | `3f92f2b5856b`  |
| 1088   | No file              | `3f92f2b5856b`  |
| 1081   | No file              | `3f92f2b5856b`  |
| 1076   | No file              | `3f92f2b5856b`  |
| 1069   | No file              | `3f92f2b5856b`  |
| 1064   | No file              | `3f92f2b5856b`  |
| 1058   | No file              | `3f92f2b5856b`  |
| 1051   | No file              | `3f92f2b5856b`  |
| 1044   | No file              | `3f92f2b5856b`  |
| 1036   | No file              | `3f92f2b5856b`  |
| 1026   | No file              | `3f92f2b5856b`  |
| 1016   | No file              | `3f92f2b5856b`  |
| 1009   | No file              | `3f92f2b5856b`  |
| 1005   | No file              | `3f92f2b5856b`  |
| 1000   | No file              | `3f92f2b5856b`  |
| 998    | No file              | `3f92f2b5856b`  |
| 990    | No file              | `3f92f2b5856b`  |
| 979    | No file              | `3f92f2b5856b`  |
| 972    | No file              | `3f92f2b5856b`  |
| 963    | No file              | `3f92f2b5856b`  |
| 955    | No file              | `3f92f2b5856b`  |
| 946    | No file              | `3f92f2b5856b`  |
| 938    | No file              | `3f92f2b5856b`  |
| 927    | No file              | `3f92f2b5856b`  |
| 911    | No file              | `3f92f2b5856b`  |
| 904    | No file              | `3f92f2b5856b`  |
| 899    | No file              | `3f92f2b5856b`  |
| 894    | No file              | `3f92f2b5856b`  |
| 885    | No file              | `3f92f2b5856b`  |
| 879    | No file              | `3f92f2b5856b`  |
| 872    | No file              | `3f92f2b5856b`  |
| 864    | No file              | `3f92f2b5856b`  |
| 855    | No file              | `3f92f2b5856b`  |
| 853    | No file              | `3f92f2b5856b`  |
| 845    | No file              | `3f92f2b5856b`  |
| 837    | No file              | `3f92f2b5856b`  |
| 829    | No file              | `3f92f2b5856b`  |
| 822    | No file              | `3f92f2b5856b`  |
| 814    | No file              | `3f92f2b5856b`  |
| 805    | No file              | `3f92f2b5856b`  |
| 794    | No file              | `3f92f2b5856b`  |
| 787    | No file              | `3f92f2b5856b`  |
| 780    | No file              | `3f92f2b5856b`  |
| 771    | No file              | `3f92f2b5856b`  |
| 760    | No file              | `3f92f2b5856b`  |
| 748    | No file              | `3f92f2b5856b`  |
| 741    | No file              | `3f92f2b5856b`  |
| 736    | No file              | `3f92f2b5856b`  |
| 731    | No file              | `3f92f2b5856b`  |
| 723    | No file              | `3f92f2b5856b`  |
| 711    | No file              | `3f92f2b5856b`  |
| 707    | No file              | `3f92f2b5856b`  |
| 697    | No file              | `3f92f2b5856b`  |
| 689    | No file              | `3f92f2b5856b`  |
| 683    | No file              | `3f92f2b5856b`  |
| 678    | No file              | `3f92f2b5856b`  |
| 670    | No file              | `3f92f2b5856b`  |
| 661    | No file              | `3f92f2b5856b`  |
| 656    | No file              | `3f92f2b5856b`  |
| 652    | No file              | `3f92f2b5856b`  |
| 643    | No file              | `3f92f2b5856b`  |
| 637    | No file              | `3f92f2b5856b`  |
| 630    | No file              | `3f92f2b5856b`  |
| 627    | No file              | `3f92f2b5856b`  |
| 621    | No file              | `3f92f2b5856b`  |
| 617    | No file              | `3f92f2b5856b`  |
| 615    | No file              | `3f92f2b5856b`  |
| 606    | No file              | `3f92f2b5856b`  |
| 599    | No file              | `3f92f2b5856b`  |
| 592    | No file              | `3f92f2b5856b`  |
| 586    | No file              | `3f92f2b5856b`  |
| 577    | No file              | `3f92f2b5856b`  |
| 569    | No file              | `3f92f2b5856b`  |
| 561    | No file              | `3f92f2b5856b`  |
| 554    | No file              | `3f92f2b5856b`  |
| 542    | No file              | `3f92f2b5856b`  |
| 532    | No file              | `3f92f2b5856b`  |
| 531    | No file              | `3f92f2b5856b`  |
| 526    | No file              | `3f92f2b5856b`  |
| 521    | No file              | `3f92f2b5856b`  |
| 517    | No file              | `3f92f2b5856b`  |
| 510    | No file              | `3f92f2b5856b`  |
| 508    | No file              | `3f92f2b5856b`  |
| 504    | No file              | `3f92f2b5856b`  |
| 497    | No file              | `3f92f2b5856b`  |
| 491    | No file              | `3f92f2b5856b`  |
| 485    | No file              | `3f92f2b5856b`  |
| 478    | No file              | `3f92f2b5856b`  |
| 472    | No file              | `3f92f2b5856b`  |
| 466    | No file              | `3f92f2b5856b`  |
| 457    | No file              | `3f92f2b5856b`  |
| 452    | No file              | `3f92f2b5856b`  |
| 449    | No file              | `3f92f2b5856b`  |
| 435    | No file              | `3f92f2b5856b`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                     |
| --------------------- | -------- | ------------------------ |
| `languagedata_en.loc` | Optional | Item names (LOC type 0)  |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `intimacy_character`, the character key of a Reward Entry,
to a u32. The hex in an `unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 41 bytes + description and levels)

| Offset                | Type               | Field                     | Notes                                                                                |
| --------------------- | ------------------ | ------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`               | u16                | key                       | Row key; `1` to `14` on client 3482, `7` to `9` missing                               |
| `+0x02`               | u64                | start_time                | Unix seconds (UTC); the start date the description names on 10 of 11 rows (client 3482) |
| `+0x0A`               | u64                | end_time                  | Unix seconds (UTC), after `start_time` on every row                                   |
| `+0x12`               | u64                | max_used_pearl            | Equals the last level's `target_used_pearl` on all 11 rows (client 3482); see Field Names |
| `+0x1A`               | u16                | unknown_1a                | `2` on the rows with 7 levels, `4` on those with 8 or 9 (client 3482); see Open Questions |
| `+0x1C`               | str16              | description_kr            | Korean period and rules text with `<PAColor>` tags; `ToClient_GetMoonBlessingDesc()`   |
| `description_kr+0x00` | u8                 | unknown_description_kr_00 | `1` on every row (clients 3002 to 3482)                                               |
| `description_kr+0x01` | u32                | level_count               | Number of `levels`; 7 to 9                                                            |
| `description_kr+0x05` | Level[level_count] | levels                    | See Level                                                                            |

### Level (variable: 22 bytes + title and rewards)

| Offset              | Type                       | Field             | Notes                                                                 |
| ------------------- | -------------------------- | ----------------- | --------------------------------------------------------------------- |
| `+0x00`             | str16                      | title_kr          | Korean level title, `<n>펄 사용`; `getTitle()`                         |
| `title_kr+0x00`     | u32                        | reward_count      | Number of `base_rewards`; `getBaseRewardCount()`                       |
| `title_kr+0x04`     | Reward Entry[reward_count] | base_rewards      | See Reward Entry; `getBaseRewardAt(i)`                                 |
| `base_rewards+0x00` | u16                        | level_no          | The level's 1-based position in the row, on every level (client 3482) |
| `base_rewards+0x02` | u64                        | target_used_pearl | Pearls spent that unlock the level, rising level by level; `getTargetUsedPearl()` |

### Reward Entry (180 bytes)

The 180-byte entry of the [`quest.dbss` Reward Entry](quest_dbss.md#reward-entry-180-bytes),
read by `_common/quest/reward_entry.py`. On client 3482 all 221 entries
are items (type `3`) and hold the values of the guild mission entries of
[`guildquest.dbss`](guildquest_dbss.md#reward-entry-180-bytes) outside the
item fields.

| Offset  | Type      | Field                | Notes |
| ------- | --------- | -------------------- | ----- |
| `+0x00` | u32       | reward_type          | `gc::RewardType`; `3` (item) on every entry of client 3482 |
| `+0x04` | i64       | experience           | `0` on every entry |
| `+0x0C` | i32       | skill_experience     | `0` on every entry |
| `+0x10` | i32       | product_experience   | `0` on every entry |
| `+0x14` | u8        | life_experience_type | `15` on every entry |
| `+0x15` | i32       | life_experience      | `0` on every entry |
| `+0x19` | u32       | item_key             | Reward item, packed as `enchant_level << 24 \| item_id`; `getItemEnchantKey()` |
| `+0x1D` | i64       | item_count           | Amount of `item_key` |
| `+0x25` | u32       | intimacy_character   | NPC of an Amity reward; `getIntimacyCharacter()`; `0` on every entry |
| `+0x29` | i32       | intimacy_value       | `0` on every entry |
| `+0x2D` | i32       | mental_card_key      | `0` on every entry |
| `+0x31` | u16       | coupon               | Coupon number of a type `6` reward. `0` on every entry |
| `+0x33` | u8        | exp_grade            | `0` on every entry |
| `+0x34` | u32       | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x38` | bytes[49] | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `16`, then zeros, on every entry |
| `+0x69` | bytes[53] | family_stat          | The `quest.dbss` [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes); `family_stat_type` `16` (no stat) on every entry |
| `+0x9E` | i32       | bonus_money_rate     | Rate of a type `15` reward, see [Field Names](quest_dbss.md#field-names). `0` on every entry |
| `+0xA2` | u32       | max_fever_point      | `0` on every entry |
| `+0xA6` | u32       | add_fever_point      | `0` on every entry |
| `+0xAA` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `0` on every entry |
| `+0xAB` | u8        | season_no            | `0` on every entry |
| `+0xAC` | i64       | explore_exp          | `0` on every entry; ends the entry |

## Layout 1

`intimacy_character` is a u16.

### Reward Entry (178 bytes)

| Offset  | Type      | Field                | Notes |
| ------- | --------- | -------------------- | ----- |
| `+0x00` | u32       | reward_type | |
| `+0x04` | i64       | experience | |
| `+0x0C` | i32       | skill_experience | |
| `+0x10` | i32       | product_experience | |
| `+0x14` | u8        | life_experience_type | |
| `+0x15` | i32       | life_experience | |
| `+0x19` | u32       | item_key | |
| `+0x1D` | i64       | item_count | |
| `+0x25` | u16       | intimacy_character | |
| `+0x27` | i32       | intimacy_value | |
| `+0x2B` | i32       | mental_card_key | |
| `+0x2F` | u16       | coupon | |
| `+0x31` | u8        | exp_grade | |
| `+0x32` | u32       | instance_contents_point | |
| `+0x36` | bytes[49] | character_stat | |
| `+0x67` | bytes[53] | family_stat | |
| `+0x9C` | i32       | bonus_money_rate | |
| `+0xA0` | u32       | max_fever_point | |
| `+0xA4` | u32       | add_fever_point | |
| `+0xA8` | u8        | has_add_fever_drop_rate | |
| `+0xA9` | u8        | season_no | |
| `+0xAA` | i64       | explore_exp | |

## Field Names

The Moon's Blessing is newer than client 1784: the file is not in its
archives and no sheet of the version 1784 server datasheets covers it. The
level and reward names are the getters of
`panel_ingamecashshop_moonblessing_renew_all_1.luac` (client 3482).
`max_used_pearl` follows `ToClient_GetCurrentMoonblessingMaxUsedPearl()`,
which the same Lua multiplies by the reset count for the progress bar; the
field equals the top level's target on all 11 rows. `start_time` and
`end_time` are named by their values: Unix seconds at 09:00 or 10:00 UTC on
maintenance days, and on 10 of 11 rows `start_time` is the start date of the
description (`기간 : 2025년 3월 13일 정기 점검 후 ~ ...`). Row 1 runs from 2025-02-20
to 2025-02-23 while its text names 27 February to 20 March 2025.

## Notes

- Client 3002 has 4 rows, 3251 has 7, 3474 and 3482 have 11; clients 2765
  and older do not ship the file. The layout is the same on all of them.
- The handler (`_dbss/moonblessingss/`) shows one row per level, in file
  order, with its event's key, period, top target and description and the
  level's rewards as item icons with counts.

## Open Questions

### What `unknown_1a` and `unknown_description_kr_00` Hold

`unknown_1a` is `2` on the three 2025 rows with 7 levels and `4` on the
eight rows with 8 or 9; the Lua reads a reset count and its maximum
(`ToClient_GetCurrentMoonblessingResetCount()`,
`ToClient_GetCurrentMoonblessingMaxResetCount()`), and the maximum fits,
but the descriptions do not state a number to check it against.
`unknown_description_kr_00` is `1` on every row of every client checked.
