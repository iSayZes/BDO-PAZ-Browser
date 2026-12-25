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
| 1      | 2923 and later | `moonblessingss.dbss` | 49,274 | 232 Reward Entry, 101 Level, 12 Row | 178       |

| Layout | File                  | Known            | Unknown      |
| ------ | --------------------- | ---------------- | ------------ |
| 1      | `moonblessingss.dbss` | 48,310 B (98.0%) | 964 B (2.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3537   | Layout 1             | `b32c1421793c`  |
| 3483   | Layout 1             | `6d99a469eb86`  |
| 3482   | Layout 1             | `b32c1421793c`  |
| 3474   | Layout 1             | `b32c1421793c`  |
| 3473   | Layout 1             | `b32c1421793c`  |
| 3464   | Layout 1             | `b32c1421793c`  |
| 3458   | Layout 1             | `b32c1421793c`  |
| 3454   | Layout 1             | `b32c1421793c`  |
| 3444   | Layout 1             | `b32c1421793c`  |
| 3435   | Layout 1             | `b32c1421793c`  |
| 3426   | Layout 1             | `b32c1421793c`  |
| 3418   | Layout 1             | `b32c1421793c`  |
| 3412   | Layout 1             | `b32c1421793c`  |
| 3402   | Layout 1             | `b32c1421793c`  |
| 3396   | Layout 1             | `b32c1421793c`  |
| 3387   | Layout 1             | `b32c1421793c`  |
| 3381   | Layout 1             | `b32c1421793c`  |
| 3373   | Layout 1             | `b32c1421793c`  |
| 3364   | Layout 1             | `b32c1421793c`  |
| 3356   | Layout 1             | `b32c1421793c`  |
| 3349   | Layout 1             | `b32c1421793c`  |
| 3342   | Layout 1             | `b32c1421793c`  |
| 3335   | Layout 1             | `b32c1421793c`  |
| 3326   | Layout 1             | `b32c1421793c`  |
| 3321   | Layout 1             | `b32c1421793c`  |
| 3314   | Layout 1             | `b32c1421793c`  |
| 3303   | Layout 1             | `b32c1421793c`  |
| 3302   | Layout 1             | `b32c1421793c`  |
| 3293   | Layout 1             | `b32c1421793c`  |
| 3283   | Layout 1             | `b32c1421793c`  |
| 3275   | Layout 1             | `b32c1421793c`  |
| 3267   | Layout 1             | `b32c1421793c`  |
| 3258   | Layout 1             | `b32c1421793c`  |
| 3251   | Layout 1             | `b32c1421793c`  |
| 3242   | Layout 1             | `b32c1421793c`  |
| 3235   | Layout 1             | `b32c1421793c`  |
| 3229   | Layout 1             | `b32c1421793c`  |
| 3212   | Layout 1             | `b32c1421793c`  |
| 3203   | Layout 1             | `b32c1421793c`  |
| 3193   | Layout 1             | `b32c1421793c`  |
| 3186   | Layout 1             | `b32c1421793c`  |
| 3177   | Layout 1             | `b32c1421793c`  |
| 3169   | Layout 1             | `b32c1421793c`  |
| 3158   | Layout 1             | `b32c1421793c`  |
| 3151   | Layout 1             | `b32c1421793c`  |
| 3144   | Layout 1             | `b32c1421793c`  |
| 3133   | Layout 1             | `b32c1421793c`  |
| 3125   | Layout 1             | `b32c1421793c`  |
| 3118   | Layout 1             | `b32c1421793c`  |
| 3111   | Layout 1             | `b32c1421793c`  |
| 3103   | Layout 1             | `b32c1421793c`  |
| 3095   | Layout 1             | `b32c1421793c`  |
| 3086   | Layout 1             | `b32c1421793c`  |
| 3072   | Layout 1             | `b32c1421793c`  |
| 3062   | Layout 1             | `b32c1421793c`  |
| 3052   | Layout 1             | `b32c1421793c`  |
| 3045   | Layout 1             | `b32c1421793c`  |
| 3037   | Layout 1             | `b32c1421793c`  |
| 3030   | Layout 1             | `b32c1421793c`  |
| 3021   | Layout 1             | `b32c1421793c`  |
| 3012   | Layout 1             | `b32c1421793c`  |
| 3002   | Layout 1             | `b32c1421793c`  |
| 2995   | Layout 1             | `b32c1421793c`  |
| 2987   | Layout 1             | `b32c1421793c`  |
| 2978   | Layout 1             | `b32c1421793c`  |
| 2970   | Layout 1             | `b32c1421793c`  |
| 2959   | Layout 1             | `b32c1421793c`  |
| 2951   | Layout 1             | `b32c1421793c`  |
| 2942   | Layout 1             | `b32c1421793c`  |
| 2935   | Layout 1             | `b32c1421793c`  |
| 2932   | Layout 1             | `b32c1421793c`  |
| 2923   | Layout 1             | `b32c1421793c`  |
| 2919   | No documented layout | `b32c1421793c`  |
| 2907   | No documented layout | `b32c1421793c`  |
| 2900   | No documented layout | `b32c1421793c`  |
| 2891   | No documented layout | `b32c1421793c`  |
| 2882   | No documented layout | `b32c1421793c`  |
| 2872   | No documented layout | `b32c1421793c`  |
| 2863   | No documented layout | `b32c1421793c`  |
| 2855   | No documented layout | `b32c1421793c`  |
| 2849   | No documented layout | `b32c1421793c`  |
| 2844   | No documented layout | `b32c1421793c`  |
| 2834   | No documented layout | `b32c1421793c`  |
| 2825   | No documented layout | `b32c1421793c`  |
| 2819   | No documented layout | `b32c1421793c`  |
| 2811   | No file              | `b32c1421793c`  |
| 2803   | No file              | `b32c1421793c`  |
| 2794   | No file              | `b32c1421793c`  |
| 2783   | No file              | `b32c1421793c`  |
| 2774   | No file              | `b32c1421793c`  |
| 2765   | No file              | `b32c1421793c`  |
| 2756   | No file              | `b32c1421793c`  |
| 2750   | No file              | `b32c1421793c`  |
| 2743   | No file              | `b32c1421793c`  |
| 2736   | No file              | `b32c1421793c`  |
| 2726   | No file              | `b32c1421793c`  |
| 2717   | No file              | `b32c1421793c`  |
| 2709   | No file              | `b32c1421793c`  |
| 2703   | No file              | `b32c1421793c`  |
| 2695   | No file              | `b32c1421793c`  |
| 2684   | No file              | `b32c1421793c`  |
| 2672   | No file              | `b32c1421793c`  |
| 2665   | No file              | `b32c1421793c`  |
| 2657   | No file              | `b32c1421793c`  |
| 2649   | No file              | `b32c1421793c`  |
| 2644   | No file              | `b32c1421793c`  |
| 2637   | No file              | `b32c1421793c`  |
| 2629   | No file              | `b32c1421793c`  |
| 2619   | No file              | `b32c1421793c`  |
| 2612   | No file              | `b32c1421793c`  |
| 2606   | No file              | `b32c1421793c`  |
| 2602   | No file              | `b32c1421793c`  |
| 2601   | No file              | `b32c1421793c`  |
| 2592   | No file              | `b32c1421793c`  |
| 2583   | No file              | `b32c1421793c`  |
| 2575   | No file              | `b32c1421793c`  |
| 2567   | No file              | `b32c1421793c`  |
| 2560   | No file              | `b32c1421793c`  |
| 2553   | No file              | `b32c1421793c`  |
| 2545   | No file              | `b32c1421793c`  |
| 2538   | No file              | `b32c1421793c`  |
| 2529   | No file              | `b32c1421793c`  |
| 2519   | No file              | `b32c1421793c`  |
| 2513   | No file              | `b32c1421793c`  |
| 2510   | No file              | `b32c1421793c`  |
| 2507   | No file              | `b32c1421793c`  |
| 2503   | No file              | `b32c1421793c`  |
| 2498   | No file              | `b32c1421793c`  |
| 2492   | No file              | `b32c1421793c`  |
| 2487   | No file              | `b32c1421793c`  |
| 2480   | No file              | `b32c1421793c`  |
| 2474   | No file              | `b32c1421793c`  |
| 2468   | No file              | `b32c1421793c`  |
| 2460   | No file              | `b32c1421793c`  |
| 2453   | No file              | `b32c1421793c`  |
| 2444   | No file              | `b32c1421793c`  |
| 2438   | No file              | `b32c1421793c`  |
| 2434   | No file              | `b32c1421793c`  |
| 2429   | No file              | `b32c1421793c`  |
| 2421   | No file              | `b32c1421793c`  |
| 2414   | No file              | `b32c1421793c`  |
| 2407   | No file              | `b32c1421793c`  |
| 2401   | No file              | `b32c1421793c`  |
| 2397   | No file              | `b32c1421793c`  |
| 2393   | No file              | `b32c1421793c`  |
| 2384   | No file              | `b32c1421793c`  |
| 2378   | No file              | `b32c1421793c`  |
| 2372   | No file              | `b32c1421793c`  |
| 2358   | No file              | `b32c1421793c`  |
| 2352   | No file              | `b32c1421793c`  |
| 2347   | No file              | `b32c1421793c`  |
| 2343   | No file              | `b32c1421793c`  |
| 2335   | No file              | `b32c1421793c`  |
| 2327   | No file              | `b32c1421793c`  |
| 2324   | No file              | `b32c1421793c`  |
| 2319   | No file              | `b32c1421793c`  |
| 2313   | No file              | `b32c1421793c`  |
| 2308   | No file              | `b32c1421793c`  |
| 2302   | No file              | `b32c1421793c`  |
| 2295   | No file              | `b32c1421793c`  |
| 2290   | No file              | `b32c1421793c`  |
| 2284   | No file              | `b32c1421793c`  |
| 2276   | No file              | `b32c1421793c`  |
| 2269   | No file              | `b32c1421793c`  |
| 2259   | No file              | `b32c1421793c`  |
| 2250   | No file              | `b32c1421793c`  |
| 2243   | No file              | `b32c1421793c`  |
| 2235   | No file              | `b32c1421793c`  |
| 2229   | No file              | `b32c1421793c`  |
| 2224   | No file              | `b32c1421793c`  |
| 2218   | No file              | `b32c1421793c`  |
| 2215   | No file              | `b32c1421793c`  |
| 2207   | No file              | `b32c1421793c`  |
| 2203   | No file              | `b32c1421793c`  |
| 2196   | No file              | `b32c1421793c`  |
| 2192   | No file              | `b32c1421793c`  |
| 2189   | No file              | `b32c1421793c`  |
| 2183   | No file              | `b32c1421793c`  |
| 2179   | No file              | `b32c1421793c`  |
| 2171   | No file              | `b32c1421793c`  |
| 2163   | No file              | `b32c1421793c`  |
| 2156   | No file              | `b32c1421793c`  |
| 2151   | No file              | `b32c1421793c`  |
| 2147   | No file              | `b32c1421793c`  |
| 2142   | No file              | `b32c1421793c`  |
| 2138   | No file              | `b32c1421793c`  |
| 2134   | No file              | `b32c1421793c`  |
| 2130   | No file              | `b32c1421793c`  |
| 2122   | No file              | `b32c1421793c`  |
| 2107   | No file              | `b32c1421793c`  |
| 2098   | No file              | `b32c1421793c`  |
| 2089   | No file              | `b32c1421793c`  |
| 2081   | No file              | `b32c1421793c`  |
| 2073   | No file              | `b32c1421793c`  |
| 2067   | No file              | `b32c1421793c`  |
| 2063   | No file              | `b32c1421793c`  |
| 2059   | No file              | `b32c1421793c`  |
| 2052   | No file              | `b32c1421793c`  |
| 2044   | No file              | `b32c1421793c`  |
| 2039   | No file              | `b32c1421793c`  |
| 2032   | No file              | `b32c1421793c`  |
| 2025   | No file              | `b32c1421793c`  |
| 2011   | No file              | `b32c1421793c`  |
| 2005   | No file              | `b32c1421793c`  |
| 2000   | No file              | `b32c1421793c`  |
| 1996   | No file              | `b32c1421793c`  |
| 1991   | No file              | `b32c1421793c`  |
| 1985   | No file              | `b32c1421793c`  |
| 1980   | No file              | `b32c1421793c`  |
| 1969   | No file              | `b32c1421793c`  |
| 1964   | No file              | `b32c1421793c`  |
| 1958   | No file              | `b32c1421793c`  |
| 1950   | No file              | `b32c1421793c`  |
| 1945   | No file              | `b32c1421793c`  |
| 1937   | No file              | `b32c1421793c`  |
| 1933   | No file              | `b32c1421793c`  |
| 1927   | No file              | `b32c1421793c`  |
| 1921   | No file              | `b32c1421793c`  |
| 1914   | No file              | `b32c1421793c`  |
| 1908   | No file              | `b32c1421793c`  |
| 1897   | No file              | `b32c1421793c`  |
| 1892   | No file              | `b32c1421793c`  |
| 1886   | No file              | `b32c1421793c`  |
| 1881   | No file              | `b32c1421793c`  |
| 1871   | No file              | `b32c1421793c`  |
| 1866   | No file              | `b32c1421793c`  |
| 1862   | No file              | `b32c1421793c`  |
| 1854   | No file              | `b32c1421793c`  |
| 1846   | No file              | `b32c1421793c`  |
| 1838   | No file              | `b32c1421793c`  |
| 1832   | No file              | `b32c1421793c`  |
| 1826   | No file              | `b32c1421793c`  |
| 1822   | No file              | `b32c1421793c`  |
| 1818   | No file              | `b32c1421793c`  |
| 1804   | No file              | `b32c1421793c`  |
| 1794   | No file              | `b32c1421793c`  |
| 1790   | No file              | `b32c1421793c`  |
| 1784   | No file              | `b32c1421793c`  |
| 1774   | No file              | `b32c1421793c`  |
| 1771   | No file              | `b32c1421793c`  |
| 1762   | No file              | `b32c1421793c`  |
| 1759   | No file              | `b32c1421793c`  |
| 1754   | No file              | `b32c1421793c`  |
| 1749   | No file              | `b32c1421793c`  |
| 1743   | No file              | `b32c1421793c`  |
| 1737   | No file              | `b32c1421793c`  |
| 1731   | No file              | `b32c1421793c`  |
| 1725   | No file              | `b32c1421793c`  |
| 1717   | No file              | `b32c1421793c`  |
| 1710   | No file              | `b32c1421793c`  |
| 1704   | No file              | `b32c1421793c`  |
| 1698   | No file              | `b32c1421793c`  |
| 1690   | No file              | `b32c1421793c`  |
| 1685   | No file              | `b32c1421793c`  |
| 1680   | No file              | `b32c1421793c`  |
| 1674   | No file              | `b32c1421793c`  |
| 1668   | No file              | `b32c1421793c`  |
| 1659   | No file              | `b32c1421793c`  |
| 1649   | No file              | `b32c1421793c`  |
| 1642   | No file              | `b32c1421793c`  |
| 1636   | No file              | `b32c1421793c`  |
| 1628   | No file              | `b32c1421793c`  |
| 1622   | No file              | `b32c1421793c`  |
| 1614   | No file              | `b32c1421793c`  |
| 1608   | No file              | `b32c1421793c`  |
| 1602   | No file              | `b32c1421793c`  |
| 1598   | No file              | `b32c1421793c`  |
| 1594   | No file              | `b32c1421793c`  |
| 1590   | No file              | `b32c1421793c`  |
| 1587   | No file              | `b32c1421793c`  |
| 1584   | No file              | `b32c1421793c`  |
| 1579   | No file              | `b32c1421793c`  |
| 1572   | No file              | `b32c1421793c`  |
| 1565   | No file              | `b32c1421793c`  |
| 1559   | No file              | `b32c1421793c`  |
| 1554   | No file              | `b32c1421793c`  |
| 1547   | No file              | `b32c1421793c`  |
| 1537   | No file              | `b32c1421793c`  |
| 1529   | No file              | `b32c1421793c`  |
| 1524   | No file              | `b32c1421793c`  |
| 1519   | No file              | `b32c1421793c`  |
| 1509   | No file              | `b32c1421793c`  |
| 1506   | No file              | `b32c1421793c`  |
| 1504   | No file              | `b32c1421793c`  |
| 1500   | No file              | `b32c1421793c`  |
| 1493   | No file              | `b32c1421793c`  |
| 1489   | No file              | `b32c1421793c`  |
| 1485   | No file              | `b32c1421793c`  |
| 1481   | No file              | `b32c1421793c`  |
| 1474   | No file              | `b32c1421793c`  |
| 1466   | No file              | `b32c1421793c`  |
| 1462   | No file              | `b32c1421793c`  |
| 1459   | No file              | `b32c1421793c`  |
| 1453   | No file              | `b32c1421793c`  |
| 1450   | No file              | `b32c1421793c`  |
| 1445   | No file              | `b32c1421793c`  |
| 1439   | No file              | `b32c1421793c`  |
| 1433   | No file              | `b32c1421793c`  |
| 1430   | No file              | `b32c1421793c`  |
| 1426   | No file              | `b32c1421793c`  |
| 1421   | No file              | `b32c1421793c`  |
| 1417   | No file              | `b32c1421793c`  |
| 1416   | No file              | `b32c1421793c`  |
| 1409   | No file              | `b32c1421793c`  |
| 1405   | No file              | `b32c1421793c`  |
| 1401   | No file              | `b32c1421793c`  |
| 1396   | No file              | `b32c1421793c`  |
| 1391   | No file              | `b32c1421793c`  |
| 1390   | No file              | `b32c1421793c`  |
| 1386   | No file              | `b32c1421793c`  |
| 1381   | No file              | `b32c1421793c`  |
| 1379   | No file              | `b32c1421793c`  |
| 1372   | No file              | `b32c1421793c`  |
| 1366   | No file              | `b32c1421793c`  |
| 1364   | No file              | `b32c1421793c`  |
| 1363   | No file              | `b32c1421793c`  |
| 1360   | No file              | `b32c1421793c`  |
| 1358   | No file              | `b32c1421793c`  |
| 1355   | No file              | `b32c1421793c`  |
| 1351   | No file              | `b32c1421793c`  |
| 1348   | No file              | `b32c1421793c`  |
| 1346   | No file              | `b32c1421793c`  |
| 1341   | No file              | `b32c1421793c`  |
| 1340   | No file              | `b32c1421793c`  |
| 1338   | No file              | `b32c1421793c`  |
| 1335   | No file              | `b32c1421793c`  |
| 1333   | No file              | `b32c1421793c`  |
| 1329   | No file              | `b32c1421793c`  |
| 1327   | No file              | `b32c1421793c`  |
| 1324   | No file              | `b32c1421793c`  |
| 1321   | No file              | `b32c1421793c`  |
| 1319   | No file              | `b32c1421793c`  |
| 1318   | No file              | `b32c1421793c`  |
| 1316   | No file              | `b32c1421793c`  |
| 1313   | No file              | `b32c1421793c`  |
| 1311   | No file              | `b32c1421793c`  |
| 1309   | No file              | `b32c1421793c`  |
| 1304   | No file              | `b32c1421793c`  |
| 1292   | No file              | `b32c1421793c`  |
| 1286   | No file              | `b32c1421793c`  |
| 1280   | No file              | `b32c1421793c`  |
| 1276   | No file              | `b32c1421793c`  |
| 1267   | No file              | `b32c1421793c`  |
| 1261   | No file              | `b32c1421793c`  |
| 1256   | No file              | `b32c1421793c`  |
| 1250   | No file              | `b32c1421793c`  |
| 1246   | No file              | `b32c1421793c`  |
| 1239   | No file              | `b32c1421793c`  |
| 1230   | No file              | `b32c1421793c`  |
| 1226   | No file              | `b32c1421793c`  |
| 1220   | No file              | `b32c1421793c`  |
| 1217   | No file              | `b32c1421793c`  |
| 1211   | No file              | `b32c1421793c`  |
| 1210   | No file              | `b32c1421793c`  |
| 1208   | No file              | `b32c1421793c`  |
| 1203   | No file              | `b32c1421793c`  |
| 1197   | No file              | `b32c1421793c`  |
| 1194   | No file              | `b32c1421793c`  |
| 1192   | No file              | `b32c1421793c`  |
| 1187   | No file              | `b32c1421793c`  |
| 1183   | No file              | `b32c1421793c`  |
| 1177   | No file              | `b32c1421793c`  |
| 1173   | No file              | `b32c1421793c`  |
| 1167   | No file              | `b32c1421793c`  |
| 1164   | No file              | `b32c1421793c`  |
| 1156   | No file              | `b32c1421793c`  |
| 1149   | No file              | `b32c1421793c`  |
| 1144   | No file              | `b32c1421793c`  |
| 1137   | No file              | `b32c1421793c`  |
| 1132   | No file              | `b32c1421793c`  |
| 1127   | No file              | `b32c1421793c`  |
| 1122   | No file              | `b32c1421793c`  |
| 1118   | No file              | `b32c1421793c`  |
| 1114   | No file              | `b32c1421793c`  |
| 1109   | No file              | `b32c1421793c`  |
| 1102   | No file              | `b32c1421793c`  |
| 1096   | No file              | `b32c1421793c`  |
| 1088   | No file              | `b32c1421793c`  |
| 1081   | No file              | `b32c1421793c`  |
| 1076   | No file              | `b32c1421793c`  |
| 1069   | No file              | `b32c1421793c`  |
| 1064   | No file              | `b32c1421793c`  |
| 1058   | No file              | `b32c1421793c`  |
| 1051   | No file              | `b32c1421793c`  |
| 1044   | No file              | `b32c1421793c`  |
| 1036   | No file              | `b32c1421793c`  |
| 1026   | No file              | `b32c1421793c`  |
| 1016   | No file              | `b32c1421793c`  |
| 1009   | No file              | `b32c1421793c`  |
| 1005   | No file              | `b32c1421793c`  |
| 1000   | No file              | `b32c1421793c`  |
| 998    | No file              | `b32c1421793c`  |
| 990    | No file              | `b32c1421793c`  |
| 979    | No file              | `b32c1421793c`  |
| 972    | No file              | `b32c1421793c`  |
| 963    | No file              | `b32c1421793c`  |
| 955    | No file              | `b32c1421793c`  |
| 946    | No file              | `b32c1421793c`  |
| 938    | No file              | `b32c1421793c`  |
| 927    | No file              | `b32c1421793c`  |
| 911    | No file              | `b32c1421793c`  |
| 904    | No file              | `b32c1421793c`  |
| 899    | No file              | `b32c1421793c`  |
| 894    | No file              | `b32c1421793c`  |
| 885    | No file              | `b32c1421793c`  |
| 879    | No file              | `b32c1421793c`  |
| 872    | No file              | `b32c1421793c`  |
| 864    | No file              | `b32c1421793c`  |
| 855    | No file              | `b32c1421793c`  |
| 853    | No file              | `b32c1421793c`  |
| 845    | No file              | `b32c1421793c`  |
| 837    | No file              | `b32c1421793c`  |
| 829    | No file              | `b32c1421793c`  |
| 822    | No file              | `b32c1421793c`  |
| 814    | No file              | `b32c1421793c`  |
| 805    | No file              | `b32c1421793c`  |
| 794    | No file              | `b32c1421793c`  |
| 787    | No file              | `b32c1421793c`  |
| 780    | No file              | `b32c1421793c`  |
| 771    | No file              | `b32c1421793c`  |
| 760    | No file              | `b32c1421793c`  |
| 748    | No file              | `b32c1421793c`  |
| 741    | No file              | `b32c1421793c`  |
| 736    | No file              | `b32c1421793c`  |
| 731    | No file              | `b32c1421793c`  |
| 723    | No file              | `b32c1421793c`  |
| 711    | No file              | `b32c1421793c`  |
| 707    | No file              | `b32c1421793c`  |
| 697    | No file              | `b32c1421793c`  |
| 689    | No file              | `b32c1421793c`  |
| 683    | No file              | `b32c1421793c`  |
| 678    | No file              | `b32c1421793c`  |
| 670    | No file              | `b32c1421793c`  |
| 661    | No file              | `b32c1421793c`  |
| 656    | No file              | `b32c1421793c`  |
| 652    | No file              | `b32c1421793c`  |
| 643    | No file              | `b32c1421793c`  |
| 637    | No file              | `b32c1421793c`  |
| 630    | No file              | `b32c1421793c`  |
| 627    | No file              | `b32c1421793c`  |
| 621    | No file              | `b32c1421793c`  |
| 617    | No file              | `b32c1421793c`  |
| 615    | No file              | `b32c1421793c`  |
| 606    | No file              | `b32c1421793c`  |
| 599    | No file              | `b32c1421793c`  |
| 592    | No file              | `b32c1421793c`  |
| 586    | No file              | `b32c1421793c`  |
| 577    | No file              | `b32c1421793c`  |
| 569    | No file              | `b32c1421793c`  |
| 561    | No file              | `b32c1421793c`  |
| 554    | No file              | `b32c1421793c`  |
| 542    | No file              | `b32c1421793c`  |
| 532    | No file              | `b32c1421793c`  |
| 531    | No file              | `b32c1421793c`  |
| 526    | No file              | `b32c1421793c`  |
| 521    | No file              | `b32c1421793c`  |
| 517    | No file              | `b32c1421793c`  |
| 510    | No file              | `b32c1421793c`  |
| 508    | No file              | `b32c1421793c`  |
| 504    | No file              | `b32c1421793c`  |
| 497    | No file              | `b32c1421793c`  |
| 491    | No file              | `b32c1421793c`  |
| 485    | No file              | `b32c1421793c`  |
| 478    | No file              | `b32c1421793c`  |
| 472    | No file              | `b32c1421793c`  |
| 466    | No file              | `b32c1421793c`  |
| 457    | No file              | `b32c1421793c`  |
| 452    | No file              | `b32c1421793c`  |
| 449    | No file              | `b32c1421793c`  |
| 435    | No file              | `b32c1421793c`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                     |
| --------------------- | -------- | ------------------------ |
| `languagedata_en.loc` | Optional | Item names (LOC type 0)  |

All multi-byte values are little-endian.

## Layout 1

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

### Reward Entry (178 bytes)

The 178-byte entry of the [`quest.dbss` Reward Entry](quest_dbss.md#reward-entry-178-bytes),
read by `_common/quest/reward_entry.py`. On client 3482 all 221 entries
are items (type `3`) and hold the values of the guild mission entries of
[`guildquest.dbss`](guildquest_dbss.md#reward-entry-178-bytes) outside the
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
| `+0x25` | u16       | intimacy_character   | NPC of an Amity reward; `getIntimacyCharacter()`; `0` on every entry |
| `+0x27` | i32       | intimacy_value       | `0` on every entry |
| `+0x2B` | i32       | mental_card_key      | `0` on every entry |
| `+0x2F` | u16       | coupon               | Coupon number of a type `6` reward. `0` on every entry |
| `+0x31` | u8        | exp_grade            | `0` on every entry |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x36` | bytes[49] | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `16`, then zeros, on every entry |
| `+0x67` | bytes[53] | family_stat          | The `quest.dbss` [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes); `family_stat_type` `16` (no stat) on every entry |
| `+0x9C` | i32       | unknown_9c           | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open. `0` on every entry |
| `+0xA0` | u32       | max_fever_point      | `0` on every entry |
| `+0xA4` | u32       | add_fever_point      | `0` on every entry |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `0` on every entry |
| `+0xA9` | u8        | season_no            | `0` on every entry |
| `+0xAA` | i64       | explore_exp          | `0` on every entry; ends the entry |

## Field Names

The Moon's Blessing is newer than client 1784: the file is not in its
archives and no sheet of a private server's `DataSheets.bexcel` on that
client covers it. The level and reward names are the getters of
`panel_ingamecashshop_moonblessing_renew_all_1.luac` (client 3482).
`max_used_pearl` follows `ToClient_GetCurrentMoonblessingMaxUsedPearl()`,
which the same Lua multiplies by the reset count for the progress bar; the
field equals the top level's target on all 11 rows. `start_time` and
`end_time` are named by their values: Unix seconds at 09:00 or 10:00 UTC
on maintenance days, and on 10 of 11 rows `start_time` is the start date of
the description (`기간 : 2025년 3월 13일 정기 점검 후 ~ ...`). Row 1 runs
from 2025-02-20 to 2025-02-23 while its text names 27 February to
20 March 2025.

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
