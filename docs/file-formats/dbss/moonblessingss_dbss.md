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
| 2      | 3561 and later | `moonblessingss.dbss` | 49,738 | 232 Reward Entry, 101 Level, 12 Row | 180       |
| 1      | 2923 to 3537   | `moonblessingss.dbss` | 49,274 | 232 Reward Entry, 101 Level, 12 Row | 178       |

| Layout | File                  | Known            | Unknown      |
| ------ | --------------------- | ---------------- | ------------ |
| 2      | `moonblessingss.dbss` | 48,774 B (98.1%) | 964 B (1.9%) |
| 1      | `moonblessingss.dbss` | 48,310 B (98.0%) | 964 B (2.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `eabc820011ab`  |
| 3537   | Layout 1             | `eabc820011ab`  |
| 3483   | Layout 1             | `6d99a469eb86`  |
| 3482   | Layout 1             | `eabc820011ab`  |
| 3474   | Layout 1             | `eabc820011ab`  |
| 3473   | Layout 1             | `eabc820011ab`  |
| 3464   | Layout 1             | `eabc820011ab`  |
| 3458   | Layout 1             | `eabc820011ab`  |
| 3454   | Layout 1             | `eabc820011ab`  |
| 3444   | Layout 1             | `eabc820011ab`  |
| 3435   | Layout 1             | `eabc820011ab`  |
| 3426   | Layout 1             | `eabc820011ab`  |
| 3418   | Layout 1             | `eabc820011ab`  |
| 3412   | Layout 1             | `eabc820011ab`  |
| 3402   | Layout 1             | `eabc820011ab`  |
| 3396   | Layout 1             | `eabc820011ab`  |
| 3387   | Layout 1             | `eabc820011ab`  |
| 3381   | Layout 1             | `eabc820011ab`  |
| 3373   | Layout 1             | `eabc820011ab`  |
| 3364   | Layout 1             | `eabc820011ab`  |
| 3356   | Layout 1             | `eabc820011ab`  |
| 3349   | Layout 1             | `eabc820011ab`  |
| 3342   | Layout 1             | `eabc820011ab`  |
| 3335   | Layout 1             | `eabc820011ab`  |
| 3326   | Layout 1             | `eabc820011ab`  |
| 3321   | Layout 1             | `eabc820011ab`  |
| 3314   | Layout 1             | `eabc820011ab`  |
| 3303   | Layout 1             | `eabc820011ab`  |
| 3302   | Layout 1             | `eabc820011ab`  |
| 3293   | Layout 1             | `eabc820011ab`  |
| 3283   | Layout 1             | `eabc820011ab`  |
| 3275   | Layout 1             | `eabc820011ab`  |
| 3267   | Layout 1             | `eabc820011ab`  |
| 3258   | Layout 1             | `eabc820011ab`  |
| 3251   | Layout 1             | `eabc820011ab`  |
| 3242   | Layout 1             | `eabc820011ab`  |
| 3235   | Layout 1             | `eabc820011ab`  |
| 3229   | Layout 1             | `eabc820011ab`  |
| 3212   | Layout 1             | `eabc820011ab`  |
| 3203   | Layout 1             | `eabc820011ab`  |
| 3193   | Layout 1             | `eabc820011ab`  |
| 3186   | Layout 1             | `eabc820011ab`  |
| 3177   | Layout 1             | `eabc820011ab`  |
| 3169   | Layout 1             | `eabc820011ab`  |
| 3158   | Layout 1             | `eabc820011ab`  |
| 3151   | Layout 1             | `eabc820011ab`  |
| 3144   | Layout 1             | `eabc820011ab`  |
| 3133   | Layout 1             | `eabc820011ab`  |
| 3125   | Layout 1             | `eabc820011ab`  |
| 3118   | Layout 1             | `eabc820011ab`  |
| 3111   | Layout 1             | `eabc820011ab`  |
| 3103   | Layout 1             | `eabc820011ab`  |
| 3095   | Layout 1             | `eabc820011ab`  |
| 3086   | Layout 1             | `eabc820011ab`  |
| 3072   | Layout 1             | `eabc820011ab`  |
| 3062   | Layout 1             | `eabc820011ab`  |
| 3052   | Layout 1             | `eabc820011ab`  |
| 3045   | Layout 1             | `eabc820011ab`  |
| 3037   | Layout 1             | `eabc820011ab`  |
| 3030   | Layout 1             | `eabc820011ab`  |
| 3021   | Layout 1             | `eabc820011ab`  |
| 3012   | Layout 1             | `eabc820011ab`  |
| 3002   | Layout 1             | `eabc820011ab`  |
| 2995   | Layout 1             | `eabc820011ab`  |
| 2987   | Layout 1             | `eabc820011ab`  |
| 2978   | Layout 1             | `eabc820011ab`  |
| 2970   | Layout 1             | `eabc820011ab`  |
| 2959   | Layout 1             | `eabc820011ab`  |
| 2951   | Layout 1             | `eabc820011ab`  |
| 2942   | Layout 1             | `eabc820011ab`  |
| 2935   | Layout 1             | `eabc820011ab`  |
| 2932   | Layout 1             | `eabc820011ab`  |
| 2923   | Layout 1             | `eabc820011ab`  |
| 2919   | No documented layout | `eabc820011ab`  |
| 2907   | No documented layout | `eabc820011ab`  |
| 2900   | No documented layout | `eabc820011ab`  |
| 2891   | No documented layout | `eabc820011ab`  |
| 2882   | No documented layout | `eabc820011ab`  |
| 2872   | No documented layout | `eabc820011ab`  |
| 2863   | No documented layout | `eabc820011ab`  |
| 2855   | No documented layout | `eabc820011ab`  |
| 2849   | No documented layout | `eabc820011ab`  |
| 2844   | No documented layout | `eabc820011ab`  |
| 2834   | No documented layout | `eabc820011ab`  |
| 2825   | No documented layout | `eabc820011ab`  |
| 2819   | No documented layout | `eabc820011ab`  |
| 2811   | No file              | `eabc820011ab`  |
| 2803   | No file              | `eabc820011ab`  |
| 2794   | No file              | `eabc820011ab`  |
| 2783   | No file              | `eabc820011ab`  |
| 2774   | No file              | `eabc820011ab`  |
| 2765   | No file              | `eabc820011ab`  |
| 2756   | No file              | `eabc820011ab`  |
| 2750   | No file              | `eabc820011ab`  |
| 2743   | No file              | `eabc820011ab`  |
| 2736   | No file              | `eabc820011ab`  |
| 2726   | No file              | `eabc820011ab`  |
| 2717   | No file              | `eabc820011ab`  |
| 2709   | No file              | `eabc820011ab`  |
| 2703   | No file              | `eabc820011ab`  |
| 2695   | No file              | `eabc820011ab`  |
| 2684   | No file              | `eabc820011ab`  |
| 2672   | No file              | `eabc820011ab`  |
| 2665   | No file              | `eabc820011ab`  |
| 2657   | No file              | `eabc820011ab`  |
| 2649   | No file              | `eabc820011ab`  |
| 2644   | No file              | `eabc820011ab`  |
| 2637   | No file              | `eabc820011ab`  |
| 2629   | No file              | `eabc820011ab`  |
| 2619   | No file              | `eabc820011ab`  |
| 2612   | No file              | `eabc820011ab`  |
| 2606   | No file              | `eabc820011ab`  |
| 2602   | No file              | `eabc820011ab`  |
| 2601   | No file              | `eabc820011ab`  |
| 2592   | No file              | `eabc820011ab`  |
| 2583   | No file              | `eabc820011ab`  |
| 2575   | No file              | `eabc820011ab`  |
| 2567   | No file              | `eabc820011ab`  |
| 2560   | No file              | `eabc820011ab`  |
| 2553   | No file              | `eabc820011ab`  |
| 2545   | No file              | `eabc820011ab`  |
| 2538   | No file              | `eabc820011ab`  |
| 2529   | No file              | `eabc820011ab`  |
| 2519   | No file              | `eabc820011ab`  |
| 2513   | No file              | `eabc820011ab`  |
| 2510   | No file              | `eabc820011ab`  |
| 2507   | No file              | `eabc820011ab`  |
| 2503   | No file              | `eabc820011ab`  |
| 2498   | No file              | `eabc820011ab`  |
| 2492   | No file              | `eabc820011ab`  |
| 2487   | No file              | `eabc820011ab`  |
| 2480   | No file              | `eabc820011ab`  |
| 2474   | No file              | `eabc820011ab`  |
| 2468   | No file              | `eabc820011ab`  |
| 2460   | No file              | `eabc820011ab`  |
| 2453   | No file              | `eabc820011ab`  |
| 2444   | No file              | `eabc820011ab`  |
| 2438   | No file              | `eabc820011ab`  |
| 2434   | No file              | `eabc820011ab`  |
| 2429   | No file              | `eabc820011ab`  |
| 2421   | No file              | `eabc820011ab`  |
| 2414   | No file              | `eabc820011ab`  |
| 2407   | No file              | `eabc820011ab`  |
| 2401   | No file              | `eabc820011ab`  |
| 2397   | No file              | `eabc820011ab`  |
| 2393   | No file              | `eabc820011ab`  |
| 2384   | No file              | `eabc820011ab`  |
| 2378   | No file              | `eabc820011ab`  |
| 2372   | No file              | `eabc820011ab`  |
| 2358   | No file              | `eabc820011ab`  |
| 2352   | No file              | `eabc820011ab`  |
| 2347   | No file              | `eabc820011ab`  |
| 2343   | No file              | `eabc820011ab`  |
| 2335   | No file              | `eabc820011ab`  |
| 2327   | No file              | `eabc820011ab`  |
| 2324   | No file              | `eabc820011ab`  |
| 2319   | No file              | `eabc820011ab`  |
| 2313   | No file              | `eabc820011ab`  |
| 2308   | No file              | `eabc820011ab`  |
| 2302   | No file              | `eabc820011ab`  |
| 2295   | No file              | `eabc820011ab`  |
| 2290   | No file              | `eabc820011ab`  |
| 2284   | No file              | `eabc820011ab`  |
| 2276   | No file              | `eabc820011ab`  |
| 2269   | No file              | `eabc820011ab`  |
| 2259   | No file              | `eabc820011ab`  |
| 2250   | No file              | `eabc820011ab`  |
| 2243   | No file              | `eabc820011ab`  |
| 2235   | No file              | `eabc820011ab`  |
| 2229   | No file              | `eabc820011ab`  |
| 2224   | No file              | `eabc820011ab`  |
| 2218   | No file              | `eabc820011ab`  |
| 2215   | No file              | `eabc820011ab`  |
| 2207   | No file              | `eabc820011ab`  |
| 2203   | No file              | `eabc820011ab`  |
| 2196   | No file              | `eabc820011ab`  |
| 2192   | No file              | `eabc820011ab`  |
| 2189   | No file              | `eabc820011ab`  |
| 2183   | No file              | `eabc820011ab`  |
| 2179   | No file              | `eabc820011ab`  |
| 2171   | No file              | `eabc820011ab`  |
| 2163   | No file              | `eabc820011ab`  |
| 2156   | No file              | `eabc820011ab`  |
| 2151   | No file              | `eabc820011ab`  |
| 2147   | No file              | `eabc820011ab`  |
| 2142   | No file              | `eabc820011ab`  |
| 2138   | No file              | `eabc820011ab`  |
| 2134   | No file              | `eabc820011ab`  |
| 2130   | No file              | `eabc820011ab`  |
| 2122   | No file              | `eabc820011ab`  |
| 2107   | No file              | `eabc820011ab`  |
| 2098   | No file              | `eabc820011ab`  |
| 2089   | No file              | `eabc820011ab`  |
| 2081   | No file              | `eabc820011ab`  |
| 2073   | No file              | `eabc820011ab`  |
| 2067   | No file              | `eabc820011ab`  |
| 2063   | No file              | `eabc820011ab`  |
| 2059   | No file              | `eabc820011ab`  |
| 2052   | No file              | `eabc820011ab`  |
| 2044   | No file              | `eabc820011ab`  |
| 2039   | No file              | `eabc820011ab`  |
| 2032   | No file              | `eabc820011ab`  |
| 2025   | No file              | `eabc820011ab`  |
| 2011   | No file              | `eabc820011ab`  |
| 2005   | No file              | `eabc820011ab`  |
| 2000   | No file              | `eabc820011ab`  |
| 1996   | No file              | `eabc820011ab`  |
| 1991   | No file              | `eabc820011ab`  |
| 1985   | No file              | `eabc820011ab`  |
| 1980   | No file              | `eabc820011ab`  |
| 1969   | No file              | `eabc820011ab`  |
| 1964   | No file              | `eabc820011ab`  |
| 1958   | No file              | `eabc820011ab`  |
| 1950   | No file              | `eabc820011ab`  |
| 1945   | No file              | `eabc820011ab`  |
| 1937   | No file              | `eabc820011ab`  |
| 1933   | No file              | `eabc820011ab`  |
| 1927   | No file              | `eabc820011ab`  |
| 1921   | No file              | `eabc820011ab`  |
| 1914   | No file              | `eabc820011ab`  |
| 1908   | No file              | `eabc820011ab`  |
| 1897   | No file              | `eabc820011ab`  |
| 1892   | No file              | `eabc820011ab`  |
| 1886   | No file              | `eabc820011ab`  |
| 1881   | No file              | `eabc820011ab`  |
| 1871   | No file              | `eabc820011ab`  |
| 1866   | No file              | `eabc820011ab`  |
| 1862   | No file              | `eabc820011ab`  |
| 1854   | No file              | `eabc820011ab`  |
| 1846   | No file              | `eabc820011ab`  |
| 1838   | No file              | `eabc820011ab`  |
| 1832   | No file              | `eabc820011ab`  |
| 1826   | No file              | `eabc820011ab`  |
| 1822   | No file              | `eabc820011ab`  |
| 1818   | No file              | `eabc820011ab`  |
| 1804   | No file              | `eabc820011ab`  |
| 1794   | No file              | `eabc820011ab`  |
| 1790   | No file              | `eabc820011ab`  |
| 1784   | No file              | `eabc820011ab`  |
| 1774   | No file              | `eabc820011ab`  |
| 1771   | No file              | `eabc820011ab`  |
| 1762   | No file              | `eabc820011ab`  |
| 1759   | No file              | `eabc820011ab`  |
| 1754   | No file              | `eabc820011ab`  |
| 1749   | No file              | `eabc820011ab`  |
| 1743   | No file              | `eabc820011ab`  |
| 1737   | No file              | `eabc820011ab`  |
| 1731   | No file              | `eabc820011ab`  |
| 1725   | No file              | `eabc820011ab`  |
| 1717   | No file              | `eabc820011ab`  |
| 1710   | No file              | `eabc820011ab`  |
| 1704   | No file              | `eabc820011ab`  |
| 1698   | No file              | `eabc820011ab`  |
| 1690   | No file              | `eabc820011ab`  |
| 1685   | No file              | `eabc820011ab`  |
| 1680   | No file              | `eabc820011ab`  |
| 1674   | No file              | `eabc820011ab`  |
| 1668   | No file              | `eabc820011ab`  |
| 1659   | No file              | `eabc820011ab`  |
| 1649   | No file              | `eabc820011ab`  |
| 1642   | No file              | `eabc820011ab`  |
| 1636   | No file              | `eabc820011ab`  |
| 1628   | No file              | `eabc820011ab`  |
| 1622   | No file              | `eabc820011ab`  |
| 1614   | No file              | `eabc820011ab`  |
| 1608   | No file              | `eabc820011ab`  |
| 1602   | No file              | `eabc820011ab`  |
| 1598   | No file              | `eabc820011ab`  |
| 1594   | No file              | `eabc820011ab`  |
| 1590   | No file              | `eabc820011ab`  |
| 1587   | No file              | `eabc820011ab`  |
| 1584   | No file              | `eabc820011ab`  |
| 1579   | No file              | `eabc820011ab`  |
| 1572   | No file              | `eabc820011ab`  |
| 1565   | No file              | `eabc820011ab`  |
| 1559   | No file              | `eabc820011ab`  |
| 1554   | No file              | `eabc820011ab`  |
| 1547   | No file              | `eabc820011ab`  |
| 1537   | No file              | `eabc820011ab`  |
| 1529   | No file              | `eabc820011ab`  |
| 1524   | No file              | `eabc820011ab`  |
| 1519   | No file              | `eabc820011ab`  |
| 1509   | No file              | `eabc820011ab`  |
| 1506   | No file              | `eabc820011ab`  |
| 1504   | No file              | `eabc820011ab`  |
| 1500   | No file              | `eabc820011ab`  |
| 1493   | No file              | `eabc820011ab`  |
| 1489   | No file              | `eabc820011ab`  |
| 1485   | No file              | `eabc820011ab`  |
| 1481   | No file              | `eabc820011ab`  |
| 1474   | No file              | `eabc820011ab`  |
| 1466   | No file              | `eabc820011ab`  |
| 1462   | No file              | `eabc820011ab`  |
| 1459   | No file              | `eabc820011ab`  |
| 1453   | No file              | `eabc820011ab`  |
| 1450   | No file              | `eabc820011ab`  |
| 1445   | No file              | `eabc820011ab`  |
| 1439   | No file              | `eabc820011ab`  |
| 1433   | No file              | `eabc820011ab`  |
| 1430   | No file              | `eabc820011ab`  |
| 1426   | No file              | `eabc820011ab`  |
| 1421   | No file              | `eabc820011ab`  |
| 1417   | No file              | `eabc820011ab`  |
| 1416   | No file              | `eabc820011ab`  |
| 1409   | No file              | `eabc820011ab`  |
| 1405   | No file              | `eabc820011ab`  |
| 1401   | No file              | `eabc820011ab`  |
| 1396   | No file              | `eabc820011ab`  |
| 1391   | No file              | `eabc820011ab`  |
| 1390   | No file              | `eabc820011ab`  |
| 1386   | No file              | `eabc820011ab`  |
| 1381   | No file              | `eabc820011ab`  |
| 1379   | No file              | `eabc820011ab`  |
| 1372   | No file              | `eabc820011ab`  |
| 1366   | No file              | `eabc820011ab`  |
| 1364   | No file              | `eabc820011ab`  |
| 1363   | No file              | `eabc820011ab`  |
| 1360   | No file              | `eabc820011ab`  |
| 1358   | No file              | `eabc820011ab`  |
| 1355   | No file              | `eabc820011ab`  |
| 1351   | No file              | `eabc820011ab`  |
| 1348   | No file              | `eabc820011ab`  |
| 1346   | No file              | `eabc820011ab`  |
| 1341   | No file              | `eabc820011ab`  |
| 1340   | No file              | `eabc820011ab`  |
| 1338   | No file              | `eabc820011ab`  |
| 1335   | No file              | `eabc820011ab`  |
| 1333   | No file              | `eabc820011ab`  |
| 1329   | No file              | `eabc820011ab`  |
| 1327   | No file              | `eabc820011ab`  |
| 1324   | No file              | `eabc820011ab`  |
| 1321   | No file              | `eabc820011ab`  |
| 1319   | No file              | `eabc820011ab`  |
| 1318   | No file              | `eabc820011ab`  |
| 1316   | No file              | `eabc820011ab`  |
| 1313   | No file              | `eabc820011ab`  |
| 1311   | No file              | `eabc820011ab`  |
| 1309   | No file              | `eabc820011ab`  |
| 1304   | No file              | `eabc820011ab`  |
| 1292   | No file              | `eabc820011ab`  |
| 1286   | No file              | `eabc820011ab`  |
| 1280   | No file              | `eabc820011ab`  |
| 1276   | No file              | `eabc820011ab`  |
| 1267   | No file              | `eabc820011ab`  |
| 1261   | No file              | `eabc820011ab`  |
| 1256   | No file              | `eabc820011ab`  |
| 1250   | No file              | `eabc820011ab`  |
| 1246   | No file              | `eabc820011ab`  |
| 1239   | No file              | `eabc820011ab`  |
| 1230   | No file              | `eabc820011ab`  |
| 1226   | No file              | `eabc820011ab`  |
| 1220   | No file              | `eabc820011ab`  |
| 1217   | No file              | `eabc820011ab`  |
| 1211   | No file              | `eabc820011ab`  |
| 1210   | No file              | `eabc820011ab`  |
| 1208   | No file              | `eabc820011ab`  |
| 1203   | No file              | `eabc820011ab`  |
| 1197   | No file              | `eabc820011ab`  |
| 1194   | No file              | `eabc820011ab`  |
| 1192   | No file              | `eabc820011ab`  |
| 1187   | No file              | `eabc820011ab`  |
| 1183   | No file              | `eabc820011ab`  |
| 1177   | No file              | `eabc820011ab`  |
| 1173   | No file              | `eabc820011ab`  |
| 1167   | No file              | `eabc820011ab`  |
| 1164   | No file              | `eabc820011ab`  |
| 1156   | No file              | `eabc820011ab`  |
| 1149   | No file              | `eabc820011ab`  |
| 1144   | No file              | `eabc820011ab`  |
| 1137   | No file              | `eabc820011ab`  |
| 1132   | No file              | `eabc820011ab`  |
| 1127   | No file              | `eabc820011ab`  |
| 1122   | No file              | `eabc820011ab`  |
| 1118   | No file              | `eabc820011ab`  |
| 1114   | No file              | `eabc820011ab`  |
| 1109   | No file              | `eabc820011ab`  |
| 1102   | No file              | `eabc820011ab`  |
| 1096   | No file              | `eabc820011ab`  |
| 1088   | No file              | `eabc820011ab`  |
| 1081   | No file              | `eabc820011ab`  |
| 1076   | No file              | `eabc820011ab`  |
| 1069   | No file              | `eabc820011ab`  |
| 1064   | No file              | `eabc820011ab`  |
| 1058   | No file              | `eabc820011ab`  |
| 1051   | No file              | `eabc820011ab`  |
| 1044   | No file              | `eabc820011ab`  |
| 1036   | No file              | `eabc820011ab`  |
| 1026   | No file              | `eabc820011ab`  |
| 1016   | No file              | `eabc820011ab`  |
| 1009   | No file              | `eabc820011ab`  |
| 1005   | No file              | `eabc820011ab`  |
| 1000   | No file              | `eabc820011ab`  |
| 998    | No file              | `eabc820011ab`  |
| 990    | No file              | `eabc820011ab`  |
| 979    | No file              | `eabc820011ab`  |
| 972    | No file              | `eabc820011ab`  |
| 963    | No file              | `eabc820011ab`  |
| 955    | No file              | `eabc820011ab`  |
| 946    | No file              | `eabc820011ab`  |
| 938    | No file              | `eabc820011ab`  |
| 927    | No file              | `eabc820011ab`  |
| 911    | No file              | `eabc820011ab`  |
| 904    | No file              | `eabc820011ab`  |
| 899    | No file              | `eabc820011ab`  |
| 894    | No file              | `eabc820011ab`  |
| 885    | No file              | `eabc820011ab`  |
| 879    | No file              | `eabc820011ab`  |
| 872    | No file              | `eabc820011ab`  |
| 864    | No file              | `eabc820011ab`  |
| 855    | No file              | `eabc820011ab`  |
| 853    | No file              | `eabc820011ab`  |
| 845    | No file              | `eabc820011ab`  |
| 837    | No file              | `eabc820011ab`  |
| 829    | No file              | `eabc820011ab`  |
| 822    | No file              | `eabc820011ab`  |
| 814    | No file              | `eabc820011ab`  |
| 805    | No file              | `eabc820011ab`  |
| 794    | No file              | `eabc820011ab`  |
| 787    | No file              | `eabc820011ab`  |
| 780    | No file              | `eabc820011ab`  |
| 771    | No file              | `eabc820011ab`  |
| 760    | No file              | `eabc820011ab`  |
| 748    | No file              | `eabc820011ab`  |
| 741    | No file              | `eabc820011ab`  |
| 736    | No file              | `eabc820011ab`  |
| 731    | No file              | `eabc820011ab`  |
| 723    | No file              | `eabc820011ab`  |
| 711    | No file              | `eabc820011ab`  |
| 707    | No file              | `eabc820011ab`  |
| 697    | No file              | `eabc820011ab`  |
| 689    | No file              | `eabc820011ab`  |
| 683    | No file              | `eabc820011ab`  |
| 678    | No file              | `eabc820011ab`  |
| 670    | No file              | `eabc820011ab`  |
| 661    | No file              | `eabc820011ab`  |
| 656    | No file              | `eabc820011ab`  |
| 652    | No file              | `eabc820011ab`  |
| 643    | No file              | `eabc820011ab`  |
| 637    | No file              | `eabc820011ab`  |
| 630    | No file              | `eabc820011ab`  |
| 627    | No file              | `eabc820011ab`  |
| 621    | No file              | `eabc820011ab`  |
| 617    | No file              | `eabc820011ab`  |
| 615    | No file              | `eabc820011ab`  |
| 606    | No file              | `eabc820011ab`  |
| 599    | No file              | `eabc820011ab`  |
| 592    | No file              | `eabc820011ab`  |
| 586    | No file              | `eabc820011ab`  |
| 577    | No file              | `eabc820011ab`  |
| 569    | No file              | `eabc820011ab`  |
| 561    | No file              | `eabc820011ab`  |
| 554    | No file              | `eabc820011ab`  |
| 542    | No file              | `eabc820011ab`  |
| 532    | No file              | `eabc820011ab`  |
| 531    | No file              | `eabc820011ab`  |
| 526    | No file              | `eabc820011ab`  |
| 521    | No file              | `eabc820011ab`  |
| 517    | No file              | `eabc820011ab`  |
| 510    | No file              | `eabc820011ab`  |
| 508    | No file              | `eabc820011ab`  |
| 504    | No file              | `eabc820011ab`  |
| 497    | No file              | `eabc820011ab`  |
| 491    | No file              | `eabc820011ab`  |
| 485    | No file              | `eabc820011ab`  |
| 478    | No file              | `eabc820011ab`  |
| 472    | No file              | `eabc820011ab`  |
| 466    | No file              | `eabc820011ab`  |
| 457    | No file              | `eabc820011ab`  |
| 452    | No file              | `eabc820011ab`  |
| 449    | No file              | `eabc820011ab`  |
| 435    | No file              | `eabc820011ab`  |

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
| `+0x9E` | i32       | unknown_9c           | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open. `0` on every entry |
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
| `+0x9C` | i32       | unknown_9c | |
| `+0xA0` | u32       | max_fever_point | |
| `+0xA4` | u32       | add_fever_point | |
| `+0xA8` | u8        | has_add_fever_drop_rate | |
| `+0xA9` | u8        | season_no | |
| `+0xAA` | i64       | explore_exp | |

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
