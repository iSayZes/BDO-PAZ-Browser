# `gameoption.bss` Format

## Purpose

The client's copy of the game option values in one PABR record. The record
holds the one-row option sheets one after another, each in its loader's read
order: the `BattleOption` columns in the head, then, after twelve arrays of
1000 values, the `ServantOption`, `MovementVerifyOption` and `EtcOption`
runs, later the `GuildOption` and `ItemMarket` runs, part of the
`LocalizingOption` run and the `EtcOption` and `BattleOption` arena values
near the end. Up to client 3062 the contents group lists follow the
`LocalizingOption` run (see Contents Groups). The bytes between these runs are
unknown runs (see Runs Past the Head and Open Questions).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes   | Records                                                               | Row bytes               |
| ------ | -------------- | ---------------- | ------- | --------------------------------------------------------------------- | ----------------------- |
| 8      | 3561 and later | `gameoption.bss` | 124,525 | 12 Int Float Pair, 18 Byte Int Pair, 20 Character Value, 222 Key List | 12 to 40, 16 on average |
| 7      | 3537           | `gameoption.bss` | 123,987 | 12 Int Float Pair, 18 Byte Int Pair, 218 Key List                     | 10 to 38, 14 on average |
| 6      | 3464 to 3483   | `gameoption.bss` | 123,989 | 12 Int Float Pair, 18 Byte Int Pair                                   | 5                       |
| 5      | 3435 to 3454   | `gameoption.bss` | 124,109 | 1 Servant Option, 1 Movement Verify Option, 1 String Table            | 430                     |
| 4      | 3002           | `gameoption.bss` | 241,041 | 1 Servant Option, 1 Movement Verify Option, 1 String Table            | 430                     |
| 3      | 2736           | `gameoption.bss` | 343,627 | 1 Servant Option, 1 Movement Verify Option, 1 String Table            | 434                     |
| 2      | 2414           | `gameoption.bss` | 340,961 | 1 Servant Option, 1 Movement Verify Option, 1 String Table            | 434                     |
| 1      | 1784 to 1790   | `gameoption.bss` | 329,532 | 17 Byte Int Pair, 1,564 Contents Group                                | 8                       |

| Layout | File             | Known            | Unknown           |
| ------ | ---------------- | ---------------- | ----------------- |
| 8      | `gameoption.bss` | 3,732 B (3.0%)   | 120,793 B (97.0%) |
| 7      | `gameoption.bss` | 3,650 B (2.9%)   | 120,337 B (97.1%) |
| 6      | `gameoption.bss` | 3,590 B (2.9%)   | 120,399 B (97.1%) |
| 5      | `gameoption.bss` | 2,176 B (1.8%)   | 121,933 B (98.2%) |
| 4      | `gameoption.bss` | 31,689 B (13.1%) | 209,352 B (86.9%) |
| 3      | `gameoption.bss` | 25,905 B (7.5%)  | 317,722 B (92.5%) |
| 2      | `gameoption.bss` | 24,558 B (7.2%)  | 316,403 B (92.8%) |
| 1      | `gameoption.bss` | 38,294 B (11.6%) | 291,238 B (88.4%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 8             | `d493087e6aae`  |
| 3537   | Layout 7             | `d493087e6aae`  |
| 3483   | Layout 6             | `1d96a417b5bf`  |
| 3482   | Layout 6             | `d493087e6aae`  |
| 3474   | Layout 6             | `d493087e6aae`  |
| 3473   | Layout 6             | `d493087e6aae`  |
| 3464   | Layout 6             | `d493087e6aae`  |
| 3458   | No documented layout | `d493087e6aae`  |
| 3454   | Layout 5             | `d493087e6aae`  |
| 3444   | Layout 5             | `d493087e6aae`  |
| 3435   | Layout 5             | `d493087e6aae`  |
| 3426   | No documented layout | `d493087e6aae`  |
| 3418   | No documented layout | `d493087e6aae`  |
| 3412   | No documented layout | `d493087e6aae`  |
| 3402   | No documented layout | `d493087e6aae`  |
| 3396   | No documented layout | `d493087e6aae`  |
| 3387   | No documented layout | `d493087e6aae`  |
| 3381   | No documented layout | `d493087e6aae`  |
| 3373   | No documented layout | `d493087e6aae`  |
| 3364   | No documented layout | `d493087e6aae`  |
| 3356   | No documented layout | `d493087e6aae`  |
| 3349   | No documented layout | `d493087e6aae`  |
| 3342   | No documented layout | `d493087e6aae`  |
| 3335   | No documented layout | `d493087e6aae`  |
| 3326   | No documented layout | `d493087e6aae`  |
| 3321   | No documented layout | `d493087e6aae`  |
| 3314   | No documented layout | `d493087e6aae`  |
| 3303   | No documented layout | `d493087e6aae`  |
| 3302   | No documented layout | `d493087e6aae`  |
| 3293   | No documented layout | `d493087e6aae`  |
| 3283   | No documented layout | `d493087e6aae`  |
| 3275   | No documented layout | `d493087e6aae`  |
| 3267   | No documented layout | `d493087e6aae`  |
| 3258   | No documented layout | `d493087e6aae`  |
| 3251   | No documented layout | `d493087e6aae`  |
| 3242   | No documented layout | `d493087e6aae`  |
| 3235   | No documented layout | `d493087e6aae`  |
| 3229   | No documented layout | `d493087e6aae`  |
| 3212   | No documented layout | `d493087e6aae`  |
| 3203   | No documented layout | `d493087e6aae`  |
| 3193   | No documented layout | `d493087e6aae`  |
| 3186   | No documented layout | `d493087e6aae`  |
| 3177   | No documented layout | `d493087e6aae`  |
| 3169   | No documented layout | `d493087e6aae`  |
| 3158   | No documented layout | `d493087e6aae`  |
| 3151   | No documented layout | `d493087e6aae`  |
| 3144   | No documented layout | `d493087e6aae`  |
| 3133   | No documented layout | `d493087e6aae`  |
| 3125   | No documented layout | `d493087e6aae`  |
| 3118   | No documented layout | `d493087e6aae`  |
| 3111   | No documented layout | `d493087e6aae`  |
| 3103   | No documented layout | `d493087e6aae`  |
| 3095   | No documented layout | `d493087e6aae`  |
| 3086   | No documented layout | `d493087e6aae`  |
| 3072   | No documented layout | `d493087e6aae`  |
| 3062   | No documented layout | `d493087e6aae`  |
| 3052   | No documented layout | `d493087e6aae`  |
| 3045   | No documented layout | `d493087e6aae`  |
| 3037   | No documented layout | `d493087e6aae`  |
| 3030   | No documented layout | `d493087e6aae`  |
| 3021   | No documented layout | `d493087e6aae`  |
| 3012   | No documented layout | `d493087e6aae`  |
| 3002   | Layout 4             | `d493087e6aae`  |
| 2995   | No documented layout | `d493087e6aae`  |
| 2987   | No documented layout | `d493087e6aae`  |
| 2978   | No documented layout | `d493087e6aae`  |
| 2970   | No documented layout | `d493087e6aae`  |
| 2959   | No documented layout | `d493087e6aae`  |
| 2951   | No documented layout | `d493087e6aae`  |
| 2942   | No documented layout | `d493087e6aae`  |
| 2935   | No documented layout | `d493087e6aae`  |
| 2932   | No documented layout | `d493087e6aae`  |
| 2923   | No documented layout | `d493087e6aae`  |
| 2919   | No documented layout | `d493087e6aae`  |
| 2907   | No documented layout | `d493087e6aae`  |
| 2900   | No documented layout | `d493087e6aae`  |
| 2891   | No documented layout | `d493087e6aae`  |
| 2882   | No documented layout | `d493087e6aae`  |
| 2872   | No documented layout | `d493087e6aae`  |
| 2863   | No documented layout | `d493087e6aae`  |
| 2855   | No documented layout | `d493087e6aae`  |
| 2849   | No documented layout | `d493087e6aae`  |
| 2844   | No documented layout | `d493087e6aae`  |
| 2834   | No documented layout | `d493087e6aae`  |
| 2825   | No documented layout | `d493087e6aae`  |
| 2819   | No documented layout | `d493087e6aae`  |
| 2811   | No documented layout | `d493087e6aae`  |
| 2803   | No documented layout | `d493087e6aae`  |
| 2794   | No documented layout | `d493087e6aae`  |
| 2783   | No documented layout | `d493087e6aae`  |
| 2774   | No documented layout | `d493087e6aae`  |
| 2765   | No documented layout | `d493087e6aae`  |
| 2756   | No documented layout | `d493087e6aae`  |
| 2750   | No documented layout | `d493087e6aae`  |
| 2743   | No documented layout | `d493087e6aae`  |
| 2736   | Layout 3             | `d493087e6aae`  |
| 2726   | No documented layout | `d493087e6aae`  |
| 2717   | No documented layout | `d493087e6aae`  |
| 2709   | No documented layout | `d493087e6aae`  |
| 2703   | No documented layout | `d493087e6aae`  |
| 2695   | No documented layout | `d493087e6aae`  |
| 2684   | No documented layout | `d493087e6aae`  |
| 2672   | No documented layout | `d493087e6aae`  |
| 2665   | No documented layout | `d493087e6aae`  |
| 2657   | No documented layout | `d493087e6aae`  |
| 2649   | No documented layout | `d493087e6aae`  |
| 2644   | No documented layout | `d493087e6aae`  |
| 2637   | No documented layout | `d493087e6aae`  |
| 2629   | No documented layout | `d493087e6aae`  |
| 2619   | No documented layout | `d493087e6aae`  |
| 2612   | No documented layout | `d493087e6aae`  |
| 2606   | No documented layout | `d493087e6aae`  |
| 2602   | No documented layout | `d493087e6aae`  |
| 2601   | No documented layout | `d493087e6aae`  |
| 2592   | No documented layout | `d493087e6aae`  |
| 2583   | No documented layout | `d493087e6aae`  |
| 2575   | No documented layout | `d493087e6aae`  |
| 2567   | No documented layout | `d493087e6aae`  |
| 2560   | No documented layout | `d493087e6aae`  |
| 2553   | No documented layout | `d493087e6aae`  |
| 2545   | No documented layout | `d493087e6aae`  |
| 2538   | No documented layout | `d493087e6aae`  |
| 2529   | No documented layout | `d493087e6aae`  |
| 2519   | No documented layout | `d493087e6aae`  |
| 2513   | No documented layout | `d493087e6aae`  |
| 2510   | No documented layout | `d493087e6aae`  |
| 2507   | No documented layout | `d493087e6aae`  |
| 2503   | No documented layout | `d493087e6aae`  |
| 2498   | No documented layout | `d493087e6aae`  |
| 2492   | No documented layout | `d493087e6aae`  |
| 2487   | No documented layout | `d493087e6aae`  |
| 2480   | No documented layout | `d493087e6aae`  |
| 2474   | No documented layout | `d493087e6aae`  |
| 2468   | No documented layout | `d493087e6aae`  |
| 2460   | No documented layout | `d493087e6aae`  |
| 2453   | No documented layout | `d493087e6aae`  |
| 2444   | No documented layout | `d493087e6aae`  |
| 2438   | No documented layout | `d493087e6aae`  |
| 2434   | No documented layout | `d493087e6aae`  |
| 2429   | No documented layout | `d493087e6aae`  |
| 2421   | No documented layout | `d493087e6aae`  |
| 2414   | Layout 2             | `d493087e6aae`  |
| 2407   | No documented layout | `d493087e6aae`  |
| 2401   | No documented layout | `d493087e6aae`  |
| 2397   | No documented layout | `d493087e6aae`  |
| 2393   | No documented layout | `d493087e6aae`  |
| 2384   | No documented layout | `d493087e6aae`  |
| 2378   | No documented layout | `d493087e6aae`  |
| 2372   | No documented layout | `d493087e6aae`  |
| 2358   | No documented layout | `d493087e6aae`  |
| 2352   | No documented layout | `d493087e6aae`  |
| 2347   | No documented layout | `d493087e6aae`  |
| 2343   | No documented layout | `d493087e6aae`  |
| 2335   | No documented layout | `d493087e6aae`  |
| 2327   | No documented layout | `d493087e6aae`  |
| 2324   | No documented layout | `d493087e6aae`  |
| 2319   | No documented layout | `d493087e6aae`  |
| 2313   | No documented layout | `d493087e6aae`  |
| 2308   | No documented layout | `d493087e6aae`  |
| 2302   | No documented layout | `d493087e6aae`  |
| 2295   | No documented layout | `d493087e6aae`  |
| 2290   | No documented layout | `d493087e6aae`  |
| 2284   | No documented layout | `d493087e6aae`  |
| 2276   | No documented layout | `d493087e6aae`  |
| 2269   | No documented layout | `d493087e6aae`  |
| 2259   | No documented layout | `d493087e6aae`  |
| 2250   | No documented layout | `d493087e6aae`  |
| 2243   | No documented layout | `d493087e6aae`  |
| 2235   | No documented layout | `d493087e6aae`  |
| 2229   | No documented layout | `d493087e6aae`  |
| 2224   | No documented layout | `d493087e6aae`  |
| 2218   | No documented layout | `d493087e6aae`  |
| 2215   | No documented layout | `d493087e6aae`  |
| 2207   | No documented layout | `d493087e6aae`  |
| 2203   | No documented layout | `d493087e6aae`  |
| 2196   | No documented layout | `d493087e6aae`  |
| 2192   | No documented layout | `d493087e6aae`  |
| 2189   | No documented layout | `d493087e6aae`  |
| 2183   | No documented layout | `d493087e6aae`  |
| 2179   | No documented layout | `d493087e6aae`  |
| 2171   | No documented layout | `d493087e6aae`  |
| 2163   | No documented layout | `d493087e6aae`  |
| 2156   | No documented layout | `d493087e6aae`  |
| 2151   | No documented layout | `d493087e6aae`  |
| 2147   | No documented layout | `d493087e6aae`  |
| 2142   | No documented layout | `d493087e6aae`  |
| 2138   | No documented layout | `d493087e6aae`  |
| 2134   | No documented layout | `d493087e6aae`  |
| 2130   | No documented layout | `d493087e6aae`  |
| 2122   | No documented layout | `d493087e6aae`  |
| 2107   | No documented layout | `d493087e6aae`  |
| 2098   | No documented layout | `d493087e6aae`  |
| 2089   | No documented layout | `d493087e6aae`  |
| 2081   | No documented layout | `d493087e6aae`  |
| 2073   | No documented layout | `d493087e6aae`  |
| 2067   | No documented layout | `d493087e6aae`  |
| 2063   | No documented layout | `d493087e6aae`  |
| 2059   | No documented layout | `d493087e6aae`  |
| 2052   | No documented layout | `d493087e6aae`  |
| 2044   | No documented layout | `d493087e6aae`  |
| 2039   | No documented layout | `d493087e6aae`  |
| 2032   | No documented layout | `d493087e6aae`  |
| 2025   | No documented layout | `d493087e6aae`  |
| 2011   | No documented layout | `d493087e6aae`  |
| 2005   | No documented layout | `d493087e6aae`  |
| 2000   | No documented layout | `d493087e6aae`  |
| 1996   | No documented layout | `d493087e6aae`  |
| 1991   | No documented layout | `d493087e6aae`  |
| 1985   | No documented layout | `d493087e6aae`  |
| 1980   | No documented layout | `d493087e6aae`  |
| 1969   | No documented layout | `d493087e6aae`  |
| 1964   | No documented layout | `d493087e6aae`  |
| 1958   | No documented layout | `d493087e6aae`  |
| 1950   | No documented layout | `d493087e6aae`  |
| 1945   | No documented layout | `d493087e6aae`  |
| 1937   | No documented layout | `d493087e6aae`  |
| 1933   | No documented layout | `d493087e6aae`  |
| 1927   | No documented layout | `d493087e6aae`  |
| 1921   | No documented layout | `d493087e6aae`  |
| 1914   | No documented layout | `d493087e6aae`  |
| 1908   | No documented layout | `d493087e6aae`  |
| 1897   | No documented layout | `d493087e6aae`  |
| 1892   | No documented layout | `d493087e6aae`  |
| 1886   | No documented layout | `d493087e6aae`  |
| 1881   | No documented layout | `d493087e6aae`  |
| 1871   | No documented layout | `d493087e6aae`  |
| 1866   | No documented layout | `d493087e6aae`  |
| 1862   | No documented layout | `d493087e6aae`  |
| 1854   | No documented layout | `d493087e6aae`  |
| 1846   | No documented layout | `d493087e6aae`  |
| 1838   | No documented layout | `d493087e6aae`  |
| 1832   | No documented layout | `d493087e6aae`  |
| 1826   | No documented layout | `d493087e6aae`  |
| 1822   | No documented layout | `d493087e6aae`  |
| 1818   | No documented layout | `d493087e6aae`  |
| 1804   | No documented layout | `d493087e6aae`  |
| 1794   | No documented layout | `d493087e6aae`  |
| 1790   | Layout 1             | `d493087e6aae`  |
| 1784   | Layout 1             | `d493087e6aae`  |
| 1774   | No documented layout | `d493087e6aae`  |
| 1771   | No documented layout | `d493087e6aae`  |
| 1762   | No documented layout | `d493087e6aae`  |
| 1759   | No documented layout | `d493087e6aae`  |
| 1754   | No documented layout | `d493087e6aae`  |
| 1749   | No documented layout | `d493087e6aae`  |
| 1743   | No documented layout | `d493087e6aae`  |
| 1737   | No documented layout | `d493087e6aae`  |
| 1731   | No documented layout | `d493087e6aae`  |
| 1725   | No documented layout | `d493087e6aae`  |
| 1717   | No documented layout | `d493087e6aae`  |
| 1710   | No documented layout | `d493087e6aae`  |
| 1704   | No documented layout | `d493087e6aae`  |
| 1698   | No documented layout | `d493087e6aae`  |
| 1690   | No documented layout | `d493087e6aae`  |
| 1685   | No documented layout | `d493087e6aae`  |
| 1680   | No documented layout | `d493087e6aae`  |
| 1674   | No documented layout | `d493087e6aae`  |
| 1668   | No documented layout | `d493087e6aae`  |
| 1659   | No documented layout | `d493087e6aae`  |
| 1649   | No documented layout | `d493087e6aae`  |
| 1642   | No documented layout | `d493087e6aae`  |
| 1636   | No documented layout | `d493087e6aae`  |
| 1628   | No documented layout | `d493087e6aae`  |
| 1622   | No documented layout | `d493087e6aae`  |
| 1614   | No documented layout | `d493087e6aae`  |
| 1608   | No documented layout | `d493087e6aae`  |
| 1602   | No documented layout | `d493087e6aae`  |
| 1598   | No documented layout | `d493087e6aae`  |
| 1594   | No documented layout | `d493087e6aae`  |
| 1590   | No documented layout | `d493087e6aae`  |
| 1587   | No documented layout | `d493087e6aae`  |
| 1584   | No documented layout | `d493087e6aae`  |
| 1579   | No documented layout | `d493087e6aae`  |
| 1572   | No documented layout | `d493087e6aae`  |
| 1565   | No documented layout | `d493087e6aae`  |
| 1559   | No documented layout | `d493087e6aae`  |
| 1554   | No documented layout | `d493087e6aae`  |
| 1547   | No documented layout | `d493087e6aae`  |
| 1537   | No documented layout | `d493087e6aae`  |
| 1529   | No documented layout | `d493087e6aae`  |
| 1524   | No documented layout | `d493087e6aae`  |
| 1519   | No documented layout | `d493087e6aae`  |
| 1509   | No documented layout | `d493087e6aae`  |
| 1506   | No documented layout | `d493087e6aae`  |
| 1504   | No documented layout | `d493087e6aae`  |
| 1500   | No documented layout | `d493087e6aae`  |
| 1493   | No documented layout | `d493087e6aae`  |
| 1489   | No documented layout | `d493087e6aae`  |
| 1485   | No documented layout | `d493087e6aae`  |
| 1481   | No documented layout | `d493087e6aae`  |
| 1474   | No documented layout | `d493087e6aae`  |
| 1466   | No documented layout | `d493087e6aae`  |
| 1462   | No documented layout | `d493087e6aae`  |
| 1459   | No documented layout | `d493087e6aae`  |
| 1453   | No documented layout | `d493087e6aae`  |
| 1450   | No documented layout | `d493087e6aae`  |
| 1445   | No documented layout | `d493087e6aae`  |
| 1439   | No documented layout | `d493087e6aae`  |
| 1433   | No documented layout | `d493087e6aae`  |
| 1430   | No documented layout | `d493087e6aae`  |
| 1426   | No documented layout | `d493087e6aae`  |
| 1421   | No documented layout | `d493087e6aae`  |
| 1417   | No documented layout | `d493087e6aae`  |
| 1416   | No documented layout | `d493087e6aae`  |
| 1409   | No documented layout | `d493087e6aae`  |
| 1405   | No documented layout | `d493087e6aae`  |
| 1401   | No documented layout | `d493087e6aae`  |
| 1396   | No documented layout | `d493087e6aae`  |
| 1391   | No documented layout | `d493087e6aae`  |
| 1390   | No documented layout | `d493087e6aae`  |
| 1386   | No documented layout | `d493087e6aae`  |
| 1381   | No documented layout | `d493087e6aae`  |
| 1379   | No documented layout | `d493087e6aae`  |
| 1372   | No documented layout | `d493087e6aae`  |
| 1366   | No documented layout | `d493087e6aae`  |
| 1364   | No documented layout | `d493087e6aae`  |
| 1363   | No documented layout | `d493087e6aae`  |
| 1360   | No documented layout | `d493087e6aae`  |
| 1358   | No documented layout | `d493087e6aae`  |
| 1355   | No documented layout | `d493087e6aae`  |
| 1351   | No documented layout | `d493087e6aae`  |
| 1348   | No documented layout | `d493087e6aae`  |
| 1346   | No documented layout | `d493087e6aae`  |
| 1341   | No documented layout | `d493087e6aae`  |
| 1340   | No documented layout | `d493087e6aae`  |
| 1338   | No documented layout | `d493087e6aae`  |
| 1335   | No documented layout | `d493087e6aae`  |
| 1333   | No documented layout | `d493087e6aae`  |
| 1329   | No documented layout | `d493087e6aae`  |
| 1327   | No documented layout | `d493087e6aae`  |
| 1324   | No documented layout | `d493087e6aae`  |
| 1321   | No documented layout | `d493087e6aae`  |
| 1319   | No documented layout | `d493087e6aae`  |
| 1318   | No documented layout | `d493087e6aae`  |
| 1316   | No documented layout | `d493087e6aae`  |
| 1313   | No documented layout | `d493087e6aae`  |
| 1311   | No documented layout | `d493087e6aae`  |
| 1309   | No documented layout | `d493087e6aae`  |
| 1304   | No documented layout | `d493087e6aae`  |
| 1292   | No documented layout | `d493087e6aae`  |
| 1286   | No documented layout | `d493087e6aae`  |
| 1280   | No documented layout | `d493087e6aae`  |
| 1276   | No documented layout | `d493087e6aae`  |
| 1267   | No documented layout | `d493087e6aae`  |
| 1261   | No documented layout | `d493087e6aae`  |
| 1256   | No documented layout | `d493087e6aae`  |
| 1250   | No documented layout | `d493087e6aae`  |
| 1246   | No documented layout | `d493087e6aae`  |
| 1239   | No documented layout | `d493087e6aae`  |
| 1230   | No documented layout | `d493087e6aae`  |
| 1226   | No documented layout | `d493087e6aae`  |
| 1220   | No documented layout | `d493087e6aae`  |
| 1217   | No documented layout | `d493087e6aae`  |
| 1211   | No documented layout | `d493087e6aae`  |
| 1210   | No documented layout | `d493087e6aae`  |
| 1208   | No documented layout | `d493087e6aae`  |
| 1203   | No documented layout | `d493087e6aae`  |
| 1197   | No documented layout | `d493087e6aae`  |
| 1194   | No documented layout | `d493087e6aae`  |
| 1192   | No documented layout | `d493087e6aae`  |
| 1187   | No documented layout | `d493087e6aae`  |
| 1183   | No documented layout | `d493087e6aae`  |
| 1177   | No documented layout | `d493087e6aae`  |
| 1173   | No documented layout | `d493087e6aae`  |
| 1167   | No documented layout | `d493087e6aae`  |
| 1164   | No documented layout | `d493087e6aae`  |
| 1156   | No documented layout | `d493087e6aae`  |
| 1149   | No documented layout | `d493087e6aae`  |
| 1144   | No documented layout | `d493087e6aae`  |
| 1137   | No documented layout | `d493087e6aae`  |
| 1132   | No documented layout | `d493087e6aae`  |
| 1127   | No documented layout | `d493087e6aae`  |
| 1122   | No documented layout | `d493087e6aae`  |
| 1118   | No documented layout | `d493087e6aae`  |
| 1114   | No documented layout | `d493087e6aae`  |
| 1109   | No documented layout | `d493087e6aae`  |
| 1102   | No documented layout | `d493087e6aae`  |
| 1096   | No documented layout | `d493087e6aae`  |
| 1088   | No documented layout | `d493087e6aae`  |
| 1081   | No documented layout | `d493087e6aae`  |
| 1076   | No documented layout | `d493087e6aae`  |
| 1069   | No documented layout | `d493087e6aae`  |
| 1064   | No documented layout | `d493087e6aae`  |
| 1058   | No documented layout | `d493087e6aae`  |
| 1051   | No documented layout | `d493087e6aae`  |
| 1044   | No documented layout | `d493087e6aae`  |
| 1036   | No documented layout | `d493087e6aae`  |
| 1026   | No documented layout | `d493087e6aae`  |
| 1016   | No documented layout | `d493087e6aae`  |
| 1009   | No documented layout | `d493087e6aae`  |
| 1005   | No documented layout | `d493087e6aae`  |
| 1000   | No documented layout | `d493087e6aae`  |
| 998    | No documented layout | `d493087e6aae`  |
| 990    | No documented layout | `d493087e6aae`  |
| 979    | No documented layout | `d493087e6aae`  |
| 972    | No documented layout | `d493087e6aae`  |
| 963    | No documented layout | `d493087e6aae`  |
| 955    | No documented layout | `d493087e6aae`  |
| 946    | No documented layout | `d493087e6aae`  |
| 938    | No documented layout | `d493087e6aae`  |
| 927    | No documented layout | `d493087e6aae`  |
| 911    | No documented layout | `d493087e6aae`  |
| 904    | No documented layout | `d493087e6aae`  |
| 899    | No documented layout | `d493087e6aae`  |
| 894    | No documented layout | `d493087e6aae`  |
| 885    | No documented layout | `d493087e6aae`  |
| 879    | No documented layout | `d493087e6aae`  |
| 872    | No documented layout | `d493087e6aae`  |
| 864    | No documented layout | `d493087e6aae`  |
| 855    | No documented layout | `d493087e6aae`  |
| 853    | No documented layout | `d493087e6aae`  |
| 845    | No documented layout | `d493087e6aae`  |
| 837    | No documented layout | `d493087e6aae`  |
| 829    | No documented layout | `d493087e6aae`  |
| 822    | No documented layout | `d493087e6aae`  |
| 814    | No documented layout | `d493087e6aae`  |
| 805    | No documented layout | `d493087e6aae`  |
| 794    | No documented layout | `d493087e6aae`  |
| 787    | No documented layout | `d493087e6aae`  |
| 780    | No documented layout | `d493087e6aae`  |
| 771    | No documented layout | `d493087e6aae`  |
| 760    | No documented layout | `d493087e6aae`  |
| 748    | No documented layout | `d493087e6aae`  |
| 741    | No documented layout | `d493087e6aae`  |
| 736    | No documented layout | `d493087e6aae`  |
| 731    | No documented layout | `d493087e6aae`  |
| 723    | No documented layout | `d493087e6aae`  |
| 711    | No documented layout | `d493087e6aae`  |
| 707    | No documented layout | `d493087e6aae`  |
| 697    | No documented layout | `d493087e6aae`  |
| 689    | No documented layout | `d493087e6aae`  |
| 683    | No documented layout | `d493087e6aae`  |
| 678    | No documented layout | `d493087e6aae`  |
| 670    | No documented layout | `d493087e6aae`  |
| 661    | No documented layout | `d493087e6aae`  |
| 656    | No documented layout | `d493087e6aae`  |
| 652    | No documented layout | `d493087e6aae`  |
| 643    | No documented layout | `d493087e6aae`  |
| 637    | No documented layout | `d493087e6aae`  |
| 630    | No documented layout | `d493087e6aae`  |
| 627    | No documented layout | `d493087e6aae`  |
| 621    | No documented layout | `d493087e6aae`  |
| 617    | No documented layout | `d493087e6aae`  |
| 615    | No documented layout | `d493087e6aae`  |
| 606    | No documented layout | `d493087e6aae`  |
| 599    | No documented layout | `d493087e6aae`  |
| 592    | No documented layout | `d493087e6aae`  |
| 586    | No documented layout | `d493087e6aae`  |
| 577    | No documented layout | `d493087e6aae`  |
| 569    | No documented layout | `d493087e6aae`  |
| 561    | No documented layout | `d493087e6aae`  |
| 554    | No documented layout | `d493087e6aae`  |
| 542    | No documented layout | `d493087e6aae`  |
| 532    | No documented layout | `d493087e6aae`  |
| 531    | No documented layout | `d493087e6aae`  |
| 526    | No documented layout | `d493087e6aae`  |
| 521    | No documented layout | `d493087e6aae`  |
| 517    | No documented layout | `d493087e6aae`  |
| 510    | No documented layout | `d493087e6aae`  |
| 508    | No documented layout | `d493087e6aae`  |
| 504    | No documented layout | `d493087e6aae`  |
| 497    | No documented layout | `d493087e6aae`  |
| 491    | No documented layout | `d493087e6aae`  |
| 485    | No documented layout | `d493087e6aae`  |
| 478    | No documented layout | `d493087e6aae`  |
| 472    | No documented layout | `d493087e6aae`  |
| 466    | No documented layout | `d493087e6aae`  |
| 457    | No documented layout | `d493087e6aae`  |
| 452    | No documented layout | `d493087e6aae`  |
| 449    | No documented layout | `d493087e6aae`  |
| 435    | No documented layout | `d493087e6aae`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 8

Client 3561 widened the character keys to u32:
`desert_storm_shielder_character_keys` in the Etc Option, the key of the Key
List and the keys of a list in the bytes before the Arena, which I can now
place. A u32 comes right before the Arena and a u64 near the end of the record.

### File Layout

| Offset                           | Type                                   | Field                                    | Notes                                                                                        |
| -------------------------------- | -------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| `+0x00`                          | char[4]                                | magic                                    | ASCII `PABR`                                                                                 |
| `+0x04`                          | bytes[36]                              | unknown_04                               | All `0` on client 3482; see Open Questions                                                   |
| `+0x28`                          | i64                                    | inn_rental_time                          | `216000` on client 3482: the sheet's `3600` times 60                                         |
| `+0x30`                          | i16                                    | inn_room_service_time                    | `1` on client 3482                                                                           |
| `+0x32`                          | bytes[10]                              | unknown_32                               | All `0` on client 3482; see Open Questions                                                   |
| `+0x3C`                          | u32                                    | summon_monster_count_limit               | `10` on client 3482                                                                          |
| `+0x40`                          | f32                                    | max_decreasable_hp_by_damage_rate_module | `2000` on client 3482                                                                        |
| `+0x44`                          | i32                                    | max_decreasable_mp_by_damage_rate_module | `1500` on client 3482                                                                        |
| `+0x48`                          | bytes[13]                              | unknown_48                               | A u32 `0`, a u32 `1500000`, a u32 `100000` and a u8 `0` on client 3482 if read in that order |
| `+0x55`                          | u64                                    | saving_buff_time                         | `10000` on client 3482                                                                       |
| `+0x5D`                          | u64                                    | saving_cool_time                         | `60000` on client 3482                                                                       |
| `+0x65`                          | bytes[24]                              | unknown_65                               | All `0` on client 3482                                                                       |
| `+0x7D`                          | u8                                     | authentic_password_limit                 | `3` on client 3482                                                                           |
| `+0x7E`                          | u8                                     | password_length_min                      | `6` on client 3482                                                                           |
| `+0x7F`                          | u8                                     | password_length_max                      | `12` on client 3482                                                                          |
| `+0x80`                          | u32                                    | revival_product_no                       | `5017` on client 3482                                                                        |
| `+0x84`                          | u64                                    | rescue_cool_time                         | `1800000` on client 3482                                                                     |
| `+0x8C`                          | u32                                    | final_level_up_condition_ref             | Index into `strings`; string `0` (`"0"`) on client 3482                                      |
| `+0x90`                          | u64                                    | mail_remain_time                         | `864000` on client 3482                                                                      |
| `+0x98`                          | u64                                    | unknown_98                               | `259200` on client 3482; see Open Questions                                                  |
| `+0xA0`                          | i64                                    | reset_awakening_need_exp                 | `31000000` on client 3482                                                                    |
| `+0xA8`                          | u8                                     | expired_tent_check_day                   | `28` on client 3482, `14` on client 3283                                                     |
| `+0xA9`                          | bytes[20]                              | unknown_a9                               | All `0` on client 3482                                                                       |
| `+0xBD`                          | i32                                    | attack_to_servant_rate                   | `100000` on client 3482                                                                      |
| `+0xC1`                          | u32                                    | re_awakening_item_key                    | Item key; `44195` (Memory Fragment) on client 3482                                           |
| `+0xC5`                          | bytes[48000]                           | unknown_c5                               | Twelve arrays of 1000 4-byte values; see Notes                                               |
| `+0xBC45`                        | Unknown Lists                          | unknown_bc45                             | See Unknown Lists                                                                            |
| `unknown_bc45+0x00`              | Servant Option                         | servant_option                           | The `ServantOption` run; at `0xBCC9` on client 3482                                          |
| `servant_option+0x00`            | Movement Verify Option                 | movement_verify_option                   | The `MovementVerifyOption` run                                                               |
| `servant_option+0x72`            | Etc Option                             | etc_option                               | The first `EtcOption` run                                                                    |
| `etc_option+0x00`                | bytes[2800]                            | unknown_etc_option_00                    | Seven arrays of 100 i32; see Notes                                                           |
| `etc_option+0xAF0`               | Guild Option                           | guild_option                             | The `GuildOption` run; at `0xCBDE` on client 3482                                            |
| `guild_option+0x00`              | u32                                    | unknown_guild_option_00                  | Number of `unknown_guild_option_04`; `18` on client 3482                                     |
| `guild_option+0x04`              | Byte Int Pair[unknown_guild_option_00] | unknown_guild_option_04                  | See Byte Int Pair                                                                            |
| `unknown_guild_option_04+0x00`   | Item Market                            | item_market                              | The `ItemMarket` run                                                                         |
| `unknown_guild_option_04+0x53`   | bytes[26618]                           | unknown_guild_option_04_53               | See Open Questions                                                                           |
| `unknown_guild_option_04+0x684D` | Localizing Option                      | localizing_option                        | Part of the `LocalizingOption` run; at `0x13507` on client 3482                              |
| `localizing_option+0x00`         | bytes[397]                             | unknown_localizing_option_00             | See Open Questions                                                                           |
| `localizing_option+0x18D`        | Inventory Slots                        | inventory_slots                          | At `0x13AA5` on client 3537                                                                  |
| `localizing_option+0x199`        | bytes[36854]                           | unknown_localizing_option_199            | See Open Questions                                                                           |
| `localizing_option+0x918F` | u32 | unknown_layout_8_localizing_option_918f | Number of `unknown_layout_8_localizing_option_9193`; `20` on clients 3537 and 3561 |
| `localizing_option+0x9193` | Character Value[unknown_layout_8_localizing_option_918f] | unknown_layout_8_localizing_option_9193 | See Character Value |
| `unknown_layout_8_localizing_option_9193+0x00` | bytes[578] | unknown_layout_8_localizing_option_9193_00 | See Open Questions |
| `unknown_layout_8_localizing_option_9193+0x242` | u32 | unknown_layout_8_localizing_option_9193_242 | `2000000` on client 3561; see Open Questions |
| `unknown_layout_8_localizing_option_9193+0x246` | Arena | arena | The arena values; at `0x1CD6B` on client 3561 |
| `arena+0x00`                     | bytes[318]                             | unknown_arena_00                         | See Open Questions                                                                           |
| `arena+0x13E`                    | u32                                    | unknown_arena_13e                        | Number of `unknown_arena_142`; `218` on client 3537                                          |
| `arena+0x142`                    | Key List[unknown_arena_13e]            | unknown_arena_142                        | See Key List                                                                                 |
| `unknown_arena_142+0x00` | bytes[884] | unknown_arena_142_00 | See Open Questions |
| `unknown_arena_142+0x374` | u64 | unknown_layout_8_arena_142_374 | `25000000` on client 3561; see Open Questions |
| `unknown_arena_142+0x37C` | bytes[16] | unknown_layout_8_arena_142_37c | The rest of the record up to the string table |
| `unknown_arena_142+0x38C`        | String Table                           | string_table                             | See String Table                                                                             |
| `EOF-0x08`                       | u32                                    | table_start                              | Offset of the string table                                                                   |
| `EOF-0x04`                       | u32                                    | zero                                     | Always `0`                                                                                   |

### Unknown Lists (variable: 20 bytes + entries)

Three counted lists and two i32 between the arrays of `unknown_c5` and the
`ServantOption` run, first on client 3464; client 3458 holds 8 `0` bytes in
their place.

| Offset                  | Type                          | Field               | Notes                                                                    |
| ----------------------- | ----------------------------- | ------------------- | ------------------------------------------------------------------------ |
| `+0x00`                 | u32                           | unknown_00          | Number of `unknown_04`; `6` on client 3482                               |
| `+0x04`                 | Int Float Pair[unknown_00]    | unknown_04          | `(70, 3), (71, 6), (72, 9), (73, 12), (74, 15), (75, 18)` on client 3482 |
| `unknown_04+0x00`       | u32                           | unknown_04_00       | Number of `unknown_04_04`; `6` on client 3482                            |
| `unknown_04+0x04`       | Int Float Pair[unknown_04_00] | unknown_04_04       | `(70, 3), (71, 6), (72, 9), (73, 12), (74, 15), (75, 18)` on client 3482 |
| `unknown_04_04+0x00`    | u32                           | unknown_04_04_00    | Number of `unknown_04_04_04`; `4` on client 3482                         |
| `unknown_04_04+0x04`    | f32[unknown_04_04_00]         | unknown_04_04_04    | `9, 6, 3, 0` on client 3482                                              |
| `unknown_04_04_04+0x00` | i32                           | unknown_04_04_04_00 | `-3` on client 3482                                                      |
| `unknown_04_04_04+0x04` | i32                           | unknown_04_04_04_04 | `0` on client 3482                                                       |

### Int Float Pair (8 bytes)

| Offset  | Type | Field      | Notes                                      |
| ------- | ---- | ---------- | ------------------------------------------ |
| `+0x00` | u32  | unknown_00 | `70` to `75` on client 3482                |
| `+0x04` | f32  | unknown_04 | `3` to `18` in steps of `3` on client 3482 |

### Servant Option (variable: 350 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         | `8640` on client 3482; the sheet's `8640000` divided by 1000                         |
| `+0x08`             | u64                    | mating_regist_time                                  | `43200000` on client 3482                                                            |
| `+0x10`             | i32                    | taming_rate                                         | `300000` on client 3482                                                              |
| `+0x14`             | i32                    | taming_value                                        | `1000000` on client 3482, `200000` on client 1784                                    |
| `+0x18`             | u32                    | elephant_taming_item_key                            | Item key; `54019` ([Guild] Desert Peanut) on client 3482                             |
| `+0x1C`             | i32                    | elephant_taming_value                               | `100000` on client 3482                                                              |
| `+0x20`             | i32                    | elephant_taming_rate                                | `50000` on client 3482                                                               |
| `+0x24`             | i32                    | elephant_taming_fail_rate                           | `150000` on client 3482                                                              |
| `+0x28`             | i32                    | taming_max_level                                    | `20` on client 3482, `10` on client 1784                                             |
| `+0x2C`             | u64                    | market_regist_time                                  | `0` on client 3482                                                                   |
| `+0x34`             | i64                    | vehicle_seal_cost                                   | `1000` on client 3482                                                                |
| `+0x3C`             | i64                    | vehicle_recovery_cost                               | `500` on client 3482                                                                 |
| `+0x44`             | i32                    | vehicle_mating_mp                                   | `1000000` on client 3482                                                             |
| `+0x48`             | i64                    | vehicle_sell_cost                                   | `20` on client 3482                                                                  |
| `+0x50`             | i64                    | vehicle_emission_experience                         | `255` on client 3482                                                                 |
| `+0x58`             | i16                    | stable_slot_limit                                   | `3` on client 3482                                                                   |
| `+0x5A`             | i32                    | discount_percent_for_servant_mating_place           | `700000` on client 3482                                                              |
| `+0x5E`             | i32                    | discount_percent_for_servant_imprint                | `300000` on client 3482                                                              |
| `+0x62`             | i64                    | taming_life_experience                              | `15300` on client 3482                                                               |
| `+0x6A`             | i64                    | vehicle_level_up_life_experience                    | `17` on client 3482                                                                  |
| `+0x72`             | i64                    | register_delay_from_mating                          | `0` on client 3482                                                                   |
| `+0x7A`             | i64                    | register_delay_from_market                          | `0` on client 3482                                                                   |
| `+0x82`             | i64                    | vehicle_self_mating_price                           | `35000` on client 3482                                                               |
| `+0x8A`             | f32                    | vehicle_add_exp_by_training                         | `1.5` on client 3482                                                                 |
| `+0x8E`             | i32                    | vehicle_add_taming_by_training                      | `3000` on client 3482                                                                |
| `+0x92`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           | `100000` on client 3482                                                              |
| `+0x96`             | f32                    | vehicle_seal_distance                               | `3000` on client 3482                                                                |
| `+0x9A`             | f32                    | idle_vehicle_seal_distance                          | `4000` on client 3482                                                                |
| `+0x9E`             | i64                    | idle_vehicle_seal_time                              | `3600` on client 3482, `7200` on client 1784                                         |
| `+0xA6`             | i32                    | vehicle_decrease_cost_by_mating_count               | `250000` on client 3482                                                              |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_clear               | `150000` on client 3482                                                              |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_dead_clear                 | `50000` on client 3482                                                               |
| `+0xB2`             | i32                    | vehicle_learn_skill_by_level                        | `0` on client 3482, `50000` on client 1784                                           |
| `+0xB6`             | i32                    | vehicle_skill_change_value                          | `250000` on client 3482                                                              |
| `+0xBA`             | i32                    | vehicle_min_price                                   | `0` on client 3482                                                                   |
| `+0xBE`             | i32                    | vehicle_max_price                                   | `0` on client 3482                                                                   |
| `+0xC2`             | i32                    | vehicle_change_form_with_skill_rate                 | `300000` on client 3482                                                              |
| `+0xC6`             | i64                    | vehicle_change_form_with_skill_vary_experience      | `200000` on client 3482                                                              |
| `+0xCE`             | i32                    | vehicle_register_price_rate                         | `300000` on client 3482                                                              |
| `+0xD2`             | i64                    | skill_exp_training_time                             | `0` on client 3482, `3600` on client 1784 (the sheet's `3600000` divided by 1000)    |
| `+0xDA`             | i64                    | stallion_skill_exp_training_time                    | `0` on client 3482                                                                   |
| `+0xE2`             | u32                    | exchange_elephant_item                              | Item key; `9916` ([Guild] Baby Elephant) on client 3482                              |
| `+0xE6`             | i32                    | down_grade_from_dead_count                          | `5000` on client 3482                                                                |
| `+0xEA`             | u64                    | unseal_delay_time                                   | `300000` on client 3482                                                              |
| `+0xF2`             | f32                    | pc_room_whistle_distance                            | `30000` on client 3482                                                               |
| `+0xF6`             | i32                    | pc_room_whistle_type                                | `15` on client 3482                                                                  |
| `+0xFA`             | i32                    | add_percent_for_stallion_market_price               | `1700000` on client 3482, `2600000` on client 1784                                   |
| `+0xFE`             | i32                    | add_percent_for_stallion_mating_market_price        | `1700000` on client 3482, `2600000` on client 1784                                   |
| `+0x102`            | i32                    | stallion_child_base_skill_add_rate                  | `500000` on client 3482                                                              |
| `+0x106`            | i32                    | stallion_training_complete_required_experience      | `60000` on client 3482                                                               |
| `+0x10A`            | i32                    | nine_tier_horse_acquisition_rate                    | `0` on client 3482                                                                   |
| `+0x10E`            | i32                    | stallion_training_skill_default_rate                | `300000` on client 3482                                                              |
| `+0x112`            | i32                    | stallion_training_skill_add_rate                    | `100000` on client 3482                                                              |
| `+0x116`            | u32                    | stallion_training_complete_required_item            | Item key; `50801` (Krogdalo's Origin Stone) on client 3482                           |
| `+0x11A`            | i64                    | stallion_training_complete_required_item_count      | `1` on client 3482                                                                   |
| `+0x122`            | u32                    | prevent_stallion_training_skill_exp_down_item       | Item key; `16080` (Cron Stone) on client 3482                                        |
| `+0x126`            | i64                    | prevent_stallion_training_skill_exp_down_item_count | `100` on client 3482                                                                 |
| `+0x12E`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  | `500000` on client 3482                                                              |
| `+0x132`            | u64                    | revive_cost_count                                   | Number of `revive_costs`; `10` on client 3482                                        |
| `+0x13A`            | i64[revive_cost_count] | revive_costs                                        | `100000, 2000, 4000, 7000, 10000, 15000, 20000, 25000, 35000, 100000` on client 3482 |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 | `100000000` on client 3482                                                           |
| `revive_costs+0x08` | u64                    | unknown_revive_costs_08                             | `300000000` on client 3482; not on client 1784                                       |
| `revive_costs+0x10` | u32                    | fantasy_upgrade_need_item_key                       | Item key; `757008` (Mythical Censer) on client 3482                                  |
| `revive_costs+0x14` | i64                    | fantasy_upgrade_item_max_count                      | `1` on client 3482                                                                   |
| `revive_costs+0x1C` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 3482                                                                   |
| `revive_costs+0x20` | i32                    | fantasy_upgrade_max_success_rate                    | `30000` on client 3482                                                               |

### Movement Verify Option (114 bytes)

| Offset  | Type | Field                          | Notes                   |
| ------- | ---- | ------------------------------ | ----------------------- |
| `+0x00` | f32  | pc_move_tr_send_term           | `0.8` on client 3482    |
| `+0x04` | f32  | pc_rotation_tr_send_term       | `0.2` on client 3482    |
| `+0x08` | i32  | send_direction_threshold       | `150` on client 3482    |
| `+0x0C` | f32  | movement_limit                 | `0` on client 3482      |
| `+0x10` | f32  | movement_limit_on_vehicle      | `0` on client 3482      |
| `+0x14` | f32  | once_rate                      | `0` on client 3482      |
| `+0x18` | f32  | once_tolerance                 | `0` on client 3482      |
| `+0x1C` | u64  | once_tick_tolerance            | `0` on client 3482      |
| `+0x24` | i32  | term_skip_count                | `0` on client 3482      |
| `+0x28` | f32  | term_rate                      | `0` on client 3482      |
| `+0x2C` | f32  | term_tolerance                 | `0` on client 3482      |
| `+0x30` | u64  | term_tick_tolerance            | `0` on client 3482      |
| `+0x38` | u64  | action_verify_count            | `100` on client 3482    |
| `+0x40` | f32  | action_verify_fast_value       | `1000` on client 3482   |
| `+0x44` | f32  | action_verify_slow_value       | `60000` on client 3482  |
| `+0x48` | i32  | action_verify_once             | `3000` on client 3482   |
| `+0x4C` | u64  | action_verify_stun_time        | `5000` on client 3482   |
| `+0x54` | u8   | buff_speed_verify_active_check | `1` on client 3482      |
| `+0x55` | u64  | buff_speed_verify_check_tick   | `600000` on client 3482 |
| `+0x5D` | u8   | is_rough_check_to_attack       | `1` on client 3482      |
| `+0x5E` | i32  | tolerance_to_attack_front_rate | `300000` on client 3482 |
| `+0x62` | f32  | tolerance_to_attack_back_value | `200` on client 3482    |
| `+0x66` | i32  | speed_hack_check_count         | `0` on client 3482      |
| `+0x6A` | i64  | client_version                 | `51` on client 3482     |

### Etc Option (variable: 459 bytes + keys and values)

| Offset                                      | Type                                           | Field                                          | Notes                                                                                                                                                        |
| ------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00`                                     | u64                                            | house_auction_sale_time                        | `86400000` on client 3482                                                                                                                                    |
| `+0x08`                                     | u32                                            | tutorial_condition_ref                         | Index into `strings`; `1` on client 3482, string `getLevel()<5`                                                                                              |
| `+0x0C`                                     | i32                                            | delivery_price_per_distance                    | `100` on client 3482                                                                                                                                         |
| `+0x10`                                     | i32                                            | delivery_link_node_penalty                     | `3000000` on client 3482                                                                                                                                     |
| `+0x14`                                     | i32                                            | delivery_trade_penalty                         | `3` on client 3482                                                                                                                                           |
| `+0x18`                                     | i32                                            | delivery_packing_weight                        | `500000` on client 3482                                                                                                                                      |
| `+0x1C`                                     | f32                                            | trade_distance_vehicle                         | `3000` on client 3482                                                                                                                                        |
| `+0x20`                                     | f32                                            | trade_distance_ship                            | `30000` on client 3482                                                                                                                                       |
| `+0x24`                                     | i32                                            | working_base_work_time                         | `600000` on client 3482                                                                                                                                      |
| `+0x28`                                     | i32                                            | working_base_work_time_for_house               | `300000` on client 3482                                                                                                                                      |
| `+0x2C`                                     | i32                                            | npc_upgrade_time                               | `28800000` on client 3482, `86400000` on client 1784                                                                                                         |
| `+0x30`                                     | i32                                            | npc_house_party_time                           | `600000` on client 3482                                                                                                                                      |
| `+0x34`                                     | i64                                            | npc_working_exp                                | `10` on client 3482, `0` on client 1784                                                                                                                      |
| `+0x3C`                                     | i64                                            | npc_working_time_exp                           | `1` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x44`                                     | i64                                            | npc_working_time_rate                          | `50` on client 3482, `0` on client 1784                                                                                                                      |
| `+0x4C`                                     | i64                                            | npc_working_harvesting_exp                     | `3` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x54`                                     | i32                                            | npc_worker_min_max_price_percent               | `0` on client 3482                                                                                                                                           |
| `+0x58`                                     | i64                                            | npc_worker_upgrade_point_price                 | `300000` on client 3482                                                                                                                                      |
| `+0x60`                                     | u64                                            | npc_worker_auction_expire_time                 | `86400000` on client 3482                                                                                                                                    |
| `+0x68`                                     | i32                                            | guild_house_craft_max_working_count            | `200` on client 3482                                                                                                                                         |
| `+0x6C`                                     | u32                                            | unknown_6c                                     | `0` on client 3482                                                                                                                                           |
| `+0x70`                                     | i32                                            | unknown_70                                     | `330000` on client 3482, `0` on client 1784                                                                                                                  |
| `+0x74`                                     | i64                                            | detect_player_price                            | `10000` on client 3482                                                                                                                                       |
| `+0x7C`                                     | i32                                            | tendency_from_seal                             | `-2000` on client 3482                                                                                                                                       |
| `+0x80`                                     | i32                                            | tendency_from_trade                            | `-5000` on client 3482                                                                                                                                       |
| `+0x84`                                     | u8                                             | is_check_for_operation                         | `0` on client 3482                                                                                                                                           |
| `+0x85`                                     | u8                                             | is_calculate_interior_point_all                | `0` on client 3482                                                                                                                                           |
| `+0x86`                                     | i16                                            | limited_bid_count_for_house_auction            | `3` on client 3482                                                                                                                                           |
| `+0x88`                                     | f32                                            | add_hit_by_knowledge                           | `6` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x8C`                                     | f32                                            | guard_pvp_rate                                 | `2.4` on client 3482, `0` on client 1784                                                                                                                     |
| `+0x90`                                     | f32                                            | guard_rate                                     | `1` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x94`                                     | f32                                            | guard_pvp_rate_in_battle_royal                 | `2` on client 3482, `0` on client 1784                                                                                                                       |
| `+0x98`                                     | i16                                            | collect_consume_wp                             | `1` on client 3482                                                                                                                                           |
| `+0x9A`                                     | f32                                            | quote_view_consume_wp                          | `1500000` on client 3482                                                                                                                                     |
| `+0x9E`                                     | i32                                            | unknown_9e                                     | `1000000` on client 3482; not on client 1784                                                                                                                 |
| `+0xA2`                                     | i32                                            | unknown_a2                                     | `500000` on client 3482; not on client 1784                                                                                                                  |
| `+0xA6`                                     | i32                                            | world_chat_condition                           | `99` on client 3482                                                                                                                                          |
| `+0xAA`                                     | i32                                            | max_endurance_increase_rate                    | `100000` on client 3482, `0` on client 1784                                                                                                                  |
| `+0xAE`                                     | i32                                            | trade_bonus_exp_percent                        | `200` on client 3482                                                                                                                                         |
| `+0xB2`                                     | i32                                            | trade_bonus_gold_percent                       | `68` on client 3482                                                                                                                                          |
| `+0xB6`                                     | i32                                            | max_distance_bonus                             | `1500000` on client 3482                                                                                                                                     |
| `+0xBA`                                     | u64                                            | catch_resistance_time                          | `12000` on client 3482                                                                                                                                       |
| `+0xC2`                                     | i32                                            | catch_resistance_rate                          | `30000` on client 3482                                                                                                                                       |
| `+0xC6`                                     | i32                                            | catch_resistance_extra_rate                    | `5000000` on client 3482                                                                                                                                     |
| `+0xCA`                                     | i32                                            | reduce_repair_price_for_seal                   | `670000` on client 3482                                                                                                                                      |
| `+0xCE`                                     | i32                                            | endurance_decrease_percent_equip_item_for_seal | `500000` on client 3482                                                                                                                                      |
| `+0xD2`                                     | u16                                            | worker_shop_consume_wp                         | `5` on client 3482                                                                                                                                           |
| `+0xD4`                                     | u16                                            | world_item_market_consume_wp                   | `1` on client 3482                                                                                                                                           |
| `+0xD6`                                     | i32                                            | trade_game_bonus_percent                       | `50000` on client 3482                                                                                                                                       |
| `+0xDA`                                     | u16                                            | trade_game_consume_wp                          | `5` on client 3482                                                                                                                                           |
| `+0xDC`                                     | i32                                            | trade_game_try_count                           | `3` on client 3482                                                                                                                                           |
| `+0xE0`                                     | i32                                            | trade_game_goal_interval                       | `3` on client 3482                                                                                                                                           |
| `+0xE4`                                     | u16                                            | other_region_trade_graph_show_wp               | `1` on client 3482                                                                                                                                           |
| `+0xE6`                                     | i32                                            | territory_supply_max_sell_rate                 | `2500000` on client 3482                                                                                                                                     |
| `+0xEA`                                     | i32                                            | trade_supply_max_sell_rate                     | `2500000` on client 3482                                                                                                                                     |
| `+0xEE`                                     | u32                                            | dyeing_combine_item                            | Item key; `17030` (Unknown Dye Box) on client 3482                                                                                                           |
| `+0xF2`                                     | f32                                            | unknown_f2                                     | `-0.4` on client 3482; see Open Questions                                                                                                                    |
| `+0xF6`                                     | f32                                            | unknown_f6                                     | `120` on client 3482; see Open Questions                                                                                                                     |
| `+0xFA`                                     | f32                                            | unknown_fa                                     | `1.8` on client 3482; see Open Questions                                                                                                                     |
| `+0xFE`                                     | f32                                            | unknown_fe                                     | `100` on client 3482; not on client 1784; see Open Questions                                                                                                 |
| `+0x102`                                    | u16                                            | day_random_shop_consume_wp                     | `10` on client 3482                                                                                                                                          |
| `+0x104`                                    | i32                                            | free_revival_level                             | `20` on client 3482                                                                                                                                          |
| `+0x108`                                    | f32                                            | fishing_add_rate                               | `2.5` on client 3482                                                                                                                                         |
| `+0x10C`                                    | i32                                            | fishing_decrease_endurance_rate                | `900000` on client 3482                                                                                                                                      |
| `+0x110`                                    | i32                                            | fishing_decrease_endurance_rate_add_per_level  | `5000` on client 3482                                                                                                                                        |
| `+0x114`                                    | i32                                            | fishing_minimum_decrease_endurance_rate        | `400000` on client 3482                                                                                                                                      |
| `+0x118`                                    | u32                                            | alchemy_residue_item_key                       | Item key; `9725` (Burnt Reagent) on client 3482                                                                                                              |
| `+0x11C`                                    | i32                                            | alchemy_residue_error_count                    | `3` on client 3482                                                                                                                                           |
| `+0x120`                                    | u32                                            | cook_residue_item_key                          | Item key; `9724` (Failed Dish) on client 3482                                                                                                                |
| `+0x124`                                    | i32                                            | cook_residue_error_count                       | `3` on client 3482                                                                                                                                           |
| `+0x128`                                    | i32                                            | node_increase_item_drop_percent                | `50000` on client 3482                                                                                                                                       |
| `+0x12C`                                    | i32                                            | unknown_12c                                    | `5000` on client 3482; not on client 1784                                                                                                                    |
| `+0x130`                                    | i32                                            | unknown_130                                    | `2000000` on client 3482; not on client 1784                                                                                                                 |
| `+0x134`                                    | i16                                            | supply_shop_interval                           | `3` on client 3482                                                                                                                                           |
| `+0x136`                                    | i32                                            | supply_shop_refresh_percent                    | `100` on client 3482                                                                                                                                         |
| `+0x13A`                                    | i16                                            | territory_supply_shop_interval                 | `4` on client 3482                                                                                                                                           |
| `+0x13C`                                    | i32[8]                                         | alchemy_stone_up_grade_rate                    | `3000, 1000, 750, 2000, 800, 700, 500, 0` on client 3482, `3000, 1000, 750, 250, 65, 13, 2, 0` on client 1784; see Field Names                               |
| `+0x15C`                                    | u32                                            | pruning                                        | `57965` on client 3482                                                                                                                                       |
| `+0x160`                                    | u32                                            | catchbug                                       | `57966` on client 3482                                                                                                                                       |
| `+0x164`                                    | u32                                            | prevent_downgrade_item_key                     | Item key; `16080` (Cron Stone) on client 3482                                                                                                                |
| `+0x168`                                    | u32                                            | promotion_enchant_item_key                     | Item key; `721003` (Caphras Stone) on client 3482                                                                                                            |
| `+0x16C`                                    | i32                                            | accessory_broken_rate                          | `400000` on client 3482                                                                                                                                      |
| `+0x170`                                    | i32                                            | min_random_price                               | `1000000` on client 3482                                                                                                                                     |
| `+0x174`                                    | i32                                            | added_pet_collect_drop_rate                    | `-700000` on client 3482                                                                                                                                     |
| `+0x178`                                    | u8                                             | commerce_type_for_trade_game                   | `7` on client 3482                                                                                                                                           |
| `+0x179`                                    | i32                                            | commerce_type_for_trade_game_percent           | `2000000` on client 3482                                                                                                                                     |
| `+0x17D`                                    | u64                                            | world_chat_item_key_count                      | Number of `world_chat_item_keys`; `2` on client 3482                                                                                                         |
| `+0x185`                                    | u32[world_chat_item_key_count]                 | world_chat_item_keys                           | `17645, 18851` on client 3482; item keys ([Event] Megaphone, Megaphone)                                                                                      |
| `world_chat_item_keys+0x00`                 | u64                                            | desert_storm_shielder_character_key_count      | Number of `desert_storm_shielder_character_keys`; `1` on client 3482                                                                                         |
| `world_chat_item_keys+0x08`                 | u32[desert_storm_shielder_character_key_count] | desert_storm_shielder_character_keys           | `910` on client 3482; character keys                                                                                                                         |
| `desert_storm_shielder_character_keys+0x00` | u32                                            | resist_desert_count                            | Number of `resist_desert`; `6` on client 3482, `5` on client 1784                                                                                            |
| `desert_storm_shielder_character_keys+0x04` | u32[resist_desert_count]                       | resist_desert                                  | `16012, 16016, 18858, 608814, 750567, 751503` on client 3482, `16012, 16016, 18858, 750567, 751503` on client 1784; item keys (compasses) in ascending order |
| `resist_desert+0x00`                        | u64                                            | add_resist_value_count                         | Number of `add_resist_values`; `6` on client 3482                                                                                                            |
| `resist_desert+0x08`                        | i32[add_resist_value_count]                    | add_resist_values                              | `1, 1, 1, 1, 1, 1` on client 3482                                                                                                                            |
| `add_resist_values+0x00`                    | u64                                            | keep_resist_time                               | `5000` on client 3482; see Field Names                                                                                                                       |
| `add_resist_values+0x08`                    | u64                                            | ignore_resist_overlap_time                     | `1000` on client 3482                                                                                                                                        |
| `add_resist_values+0x10`                    | i32                                            | comeback_standard_time                         | `720` on client 3482, `0` on client 1784                                                                                                                     |
| `add_resist_values+0x14`                    | i32                                            | manufacture_cook_validity_time                 | `20` on client 3482                                                                                                                                          |
| `add_resist_values+0x18`                    | i32                                            | manufacture_cook_add_exp                       | `20` on client 3482                                                                                                                                          |
| `add_resist_values+0x1C`                    | i32                                            | item_upgrade_need_count_percent                | `200000` on client 3482                                                                                                                                      |
| `add_resist_values+0x20`                    | i32                                            | unknown_add_resist_values_20                   | `100000` on client 3482                                                                                                                                      |
| `add_resist_values+0x24`                    | i32                                            | unknown_add_resist_values_24                   | `180` on client 3482, `600` on client 1784                                                                                                                   |
| `add_resist_values+0x28`                    | i16                                            | unknown_add_resist_values_28                   | `0` on client 3482                                                                                                                                           |
| `add_resist_values+0x2A`                    | i64                                            | keep_random_item_time                          | `900` on client 3482                                                                                                                                         |

### Guild Option (variable: 118 bytes + percents)

| Offset                                   | Type                                        | Field                                        | Notes                                                                                                                                                |
| ---------------------------------------- | ------------------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                  | u64                                         | king_or_lord_tent_attack_message_cycle       | `30000` on client 3482, `60000` on client 1784                                                                                                       |
| `+0x08`                                  | u64                                         | king_or_lord_tent_attack_percent_count       | Number of `king_or_lord_tent_attack_percents`; `2` on client 3482                                                                                    |
| `+0x10`                                  | i32[king_or_lord_tent_attack_percent_count] | king_or_lord_tent_attack_percents            | `300000, 600000` on client 3482                                                                                                                      |
| `king_or_lord_tent_attack_percents+0x00` | i64                                         | guild_first_level_comporate_tax              | `0` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x08` | i64                                         | guild_second_level_comporate_tax             | `100000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x10` | i64                                         | guild_third_level_comporate_tax              | `250000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x18` | i64                                         | guild_fourth_level_comporate_tax             | `500000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x20` | u64                                         | next_guild_joinable_time                     | `86400` on client 3482                                                                                                                               |
| `king_or_lord_tent_attack_percents+0x28` | u64                                         | unknown_king_or_lord_tent_attack_percents_28 | `1` on client 3482; not on client 1784                                                                                                               |
| `king_or_lord_tent_attack_percents+0x30` | i32                                         | guild_tendency_convert_percent_for_explore   | `100000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x34` | i32                                         | guild_tendency_convert_percent_for_player    | `0` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x38` | i32                                         | guild_tendency_convert_percent_for_guild_war | `0` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x3C` | i32                                         | consume_guild_tendency_for_guild_war         | `100000` on client 3482                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x40` | i64                                         | increase_exp_member_level_up                 | `1` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x48` | i16                                         | increase_activity_member_level_up            | `3` on client 3482                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x4A` | u32[5]                                      | cheer_guild_buffs                            | `4262264833, 4262330369, 4262395905, 4262461441, 4262526977` on client 3482; buff keys `65037` to `65041`, each stored as the key times 65536 plus 1 |
| `king_or_lord_tent_attack_percents+0x5E` | i64                                         | reservation_arsha_price                      | `10000000` on client 3482                                                                                                                            |

### Byte Int Pair (5 bytes)

| Offset  | Type | Field      | Notes                           |
| ------- | ---- | ---------- | ------------------------------- |
| `+0x00` | u8   | unknown_00 | `1` to `85` on client 3482      |
| `+0x01` | u32  | unknown_01 | `3`, `6` or `12` on client 3482 |

### Item Market (83 bytes)

| Offset  | Type      | Field                                                      | Notes                  |
| ------- | --------- | ---------------------------------------------------------- | ---------------------- |
| `+0x00` | i32       | item_market_trade_fee_percent                              | `0` on client 3482     |
| `+0x04` | i32       | item_market_refund_percent_for_pc_room                     | `0` on client 3482     |
| `+0x08` | i32       | item_market_refund_percent_for_premium_package             | `0` on client 3482     |
| `+0x0C` | i32       | item_market_refund_percent_for_pc_room_and_premium_package | `0` on client 3482     |
| `+0x10` | u64       | item_market_register_waiting_tick                          | `0` on client 3482     |
| `+0x18` | u64       | item_market_register_random_tick                           | `0` on client 3482     |
| `+0x20` | u64       | item_market_display_tick                                   | `0` on client 3482     |
| `+0x28` | i16       | item_market_register_count_per_user                        | `30` on client 3482    |
| `+0x2A` | bytes[41] | unknown_2a                                                 | All `0` on client 3482 |

### Localizing Option (variable: 517 bytes + classes and region groups)

| Offset                               | Type                                   | Field                                     | Notes                                                                                |
| ------------------------------------ | -------------------------------------- | ----------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`                              | i32                                    | item_market_rate                          | `40000` on client 3482                                                               |
| `+0x04`                              | i32                                    | item_market_price                         | `750000` on client 3482                                                              |
| `+0x08`                              | u64                                    | special_stock_tic                         | `600000` on client 3482                                                              |
| `+0x10`                              | i32                                    | special_stock_down_rate                   | `30000` on client 3482                                                               |
| `+0x14`                              | i32                                    | item_market_reservation_rate              | `450000` on client 3482                                                              |
| `+0x18`                              | i32                                    | item_market_reservation_count             | `1` on client 3482                                                                   |
| `+0x1C`                              | u64                                    | item_market_reservation_reset_time        | `43200` on client 3482                                                               |
| `+0x24`                              | i32                                    | item_market_reservation_bonus             | `200000` on client 3482                                                              |
| `+0x28`                              | i32                                    | cash_item_restriction_day                 | `3` on client 3482                                                                   |
| `+0x2C`                              | u8                                     | unknown_2c                                | `0` on client 3482. See `like_name_filter` in Layout 1                               |
| `+0x2D`                              | i16                                    | trade_supply_count_shop                   | `2` on client 3482                                                                   |
| `+0x2F`                              | i32                                    | growth_channel_level_limit                | `62` on client 3482                                                                  |
| `+0x33`                              | i32                                    | skill_free_reset_level_limit              | `57` on client 3482                                                                  |
| `+0x37`                              | u8                                     | unknown_37                                | `0` on client 3482                                                                   |
| `+0x38`                              | u32                                    | possible_class_count                      | Number of `possible_classes`; `32` on client 3482, `23` on client 1784               |
| `+0x3C`                              | u8[possible_class_count]               | possible_classes                          | Class types; 32 on client 3482, the sheet's 23 on client 1784                        |
| `possible_classes+0x00`              | u32                                    | unknown_possible_classes_00               | `0` on client 3482                                                                   |
| `possible_classes+0x04`              | u32                                    | accessible_region_group_key_count         | Number of `accessible_region_group_keys`; `246` on client 3482, `149` on client 1784 |
| `possible_classes+0x08`              | u16[accessible_region_group_key_count] | accessible_region_group_keys              | Region group keys in ascending order; on client 1784 the sheet's 149 keys            |
| `accessible_region_group_keys+0x00`  | u8                                     | use_password                              | `0` on client 3482; the sheet holds `1`                                              |
| `accessible_region_group_keys+0x01`  | u8                                     | use_pc_exchange                           | `1` on client 3482                                                                   |
| `accessible_region_group_keys+0x02`  | u8                                     | use_wp_at_life_activity                   | `0` on client 3482                                                                   |
| `accessible_region_group_keys+0x03`  | u8                                     | use_wp_at_life_activity_manufacture       | `0` on client 3482                                                                   |
| `accessible_region_group_keys+0x04`  | i32                                    | none_decrease_wp_percent_life_level       | `10000` on client 3482                                                               |
| `accessible_region_group_keys+0x08`  | i32                                    | none_decrease_wp_max_percent              | `330000` on client 3482, `300000` on client 1784                                     |
| `accessible_region_group_keys+0x0C`  | u64                                    | pc_loot_authority_time                    | `90000` on client 3482                                                               |
| `accessible_region_group_keys+0x14`  | u8                                     | pop_up_toggle                             | `1` on client 3482                                                                   |
| `accessible_region_group_keys+0x15`  | bytes[90]                              | unknown_accessible_region_group_keys_15   | `76`, `180`, `2`, `600` and `1` among `0` bytes on client 3482; see Open Questions   |
| `accessible_region_group_keys+0x6F`  | i32                                    | awakening_level                           | `47` on client 3482                                                                  |
| `accessible_region_group_keys+0x73`  | i32                                    | reset_awakening_level                     | `49` on client 3482                                                                  |
| `accessible_region_group_keys+0x77`  | u32                                    | pvp_condition_ref                         | Index into `strings`; `0` on client 3482, string `0`                                 |
| `accessible_region_group_keys+0x7B`  | u8                                     | default_character_slot                    | `6` on client 3482                                                                   |
| `accessible_region_group_keys+0x7C`  | u8                                     | character_slot_limit                      | `47` on client 3482, `26` on client 1784                                             |
| `accessible_region_group_keys+0x7D`  | u8                                     | default_special_character_slot            | `3` on client 3482                                                                   |
| `accessible_region_group_keys+0x7E`  | u8                                     | special_character_slot_limit              | `5` on client 3482                                                                   |
| `accessible_region_group_keys+0x7F`  | u8[3]                                  | unknown_accessible_region_group_keys_7f   | `1, 1, 1` on client 3482, `1` on client 1784                                         |
| `accessible_region_group_keys+0x82`  | i32                                    | penalty_index                             | `3` on client 3482                                                                   |
| `accessible_region_group_keys+0x86`  | i32                                    | penalty_index_in_desert                   | `2` on client 3482                                                                   |
| `accessible_region_group_keys+0x8A`  | i32                                    | preemptive_attack_tendency                | `-3000` on client 3482; the sheet holds `0`                                          |
| `accessible_region_group_keys+0x8E`  | i32                                    | preemptive_attack_ocean_tendency          | `-50000` on client 3482                                                              |
| `accessible_region_group_keys+0x92`  | i32                                    | pk_tendency_penalty                       | `-1000` on client 3482                                                               |
| `accessible_region_group_keys+0x96`  | u64                                    | preemptive_strike_keeping_time            | `30000` on client 3482                                                               |
| `accessible_region_group_keys+0x9E`  | i64                                    | consume_guild_money_for_guild_war         | `0` on client 3482, `150000` on client 1784                                          |
| `accessible_region_group_keys+0xA6`  | i64                                    | penalty_time_for_guild_war                | `0` on client 3482                                                                   |
| `accessible_region_group_keys+0xAE`  | i64                                    | absence_time_for_change_guild_master      | `1296000` on client 3482                                                             |
| `accessible_region_group_keys+0xB6`  | i32                                    | commission_rate_for_guild_duel            | `200000` on client 3482                                                              |
| `accessible_region_group_keys+0xBA`  | u16                                    | daily_available_count_for_guild_duel      | `1` on client 3482                                                                   |
| `accessible_region_group_keys+0xBC`  | bytes[135]                             | unknown_accessible_region_group_keys_bc   | See Open Questions                                                                   |
| `accessible_region_group_keys+0x143` | i16                                    | chat_consume_wp                           | `1` on client 3537                                                                   |
| `accessible_region_group_keys+0x145` | i16                                    | chat_guild_advertising                    | `50` on client 3537                                                                  |
| `accessible_region_group_keys+0x147` | f32                                    | installable_siege_tent_range_limit        | `20000` on client 3537                                                               |
| `accessible_region_group_keys+0x14B` | i32                                    | installable_minor_siege_tent_limit_count  | `100` on client 3537                                                                 |
| `accessible_region_group_keys+0x14F` | bytes[82]                              | unknown_accessible_region_group_keys_14f  | See Open Questions                                                                   |
| `accessible_region_group_keys+0x1A1` | i16                                    | chat_block_by_user_consume_wp             | `999` on client 3537                                                                 |
| `accessible_region_group_keys+0x1A3` | i16                                    | chat_block_wp_rate                        | `1` on client 3537                                                                   |
| `accessible_region_group_keys+0x1A5` | i64                                    | chat_block_wp_rate_reset_time             | `0` on client 3537                                                                   |
| `accessible_region_group_keys+0x1AD` | i16                                    | chat_block_by_user_point                  | `0` on client 3537. This and the next are server-only columns                        |
| `accessible_region_group_keys+0x1AF` | i16                                    | chat_block_by_user_second                 | `0` on client 3537                                                                   |
| `accessible_region_group_keys+0x1B1` | i16                                    | chat_block_by_guild_master_second         | `1800` on client 3537                                                                |
| `accessible_region_group_keys+0x1B3` | i64                                    | chat_block_by_guild_money                 | `10000000` on client 3537                                                            |
| `accessible_region_group_keys+0x1BB` | i32                                    | max_pet_skill_rate                        | `500000` on client 3537                                                              |
| `accessible_region_group_keys+0x1BF` | i16                                    | siege_tent_installable_guild_member_count | `10` on client 3537                                                                  |

### Inventory Slots (12 bytes)

The inventory columns of `LocalizingOption`. Weights are LT times 10000.

| Offset  | Type | Field                           | Notes                     |
| ------- | ---- | ------------------------------- | ------------------------- |
| `+0x00` | u8   | inventory_slot_default          | `18` on client 3537       |
| `+0x01` | u8   | storage_slot_default            | `9` on client 3537        |
| `+0x02` | u8   | family_inventory_slot_default   | `2` on client 3537        |
| `+0x03` | i32  | family_inventory_weight_default | `1000000` on client 3537  |
| `+0x07` | u8   | family_inventory_slot_max       | `194` on client 3537      |
| `+0x08` | i32  | family_inventory_weight_max     | `20000000` on client 3537 |

### Arena (variable: 68 bytes + region keys)

| Offset                                    | Type                                         | Field                                   | Notes                                                                                    |
| ----------------------------------------- | -------------------------------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`                                   | i16                                          | pve_arena_limited_quest_group           | `3722` on client 3482                                                                    |
| `+0x02`                                   | i16                                          | pve_arena_limited_quest_id              | `26` on client 3482                                                                      |
| `+0x04`                                   | u32                                          | pve_arena_can_teleport_region_key_count | Number of `pve_arena_can_teleport_region_keys`; `19` on client 3482, `11` on client 1784 |
| `+0x08`                                   | u16[pve_arena_can_teleport_region_key_count] | pve_arena_can_teleport_region_keys      | Region keys, `5` to `1444` on client 3482; the sheet's 11 keys on client 1784            |
| `pve_arena_can_teleport_region_keys+0x00` | u32                                          | pve_arena_region_key_count              | Number of `pve_arena_region_keys`; `2` on client 3482                                    |
| `pve_arena_can_teleport_region_keys+0x04` | u16[pve_arena_region_key_count]              | pve_arena_region_keys                   | `950, 1070` on client 3482; region keys                                                  |
| `pve_arena_region_keys+0x00`              | f32[3]                                       | pvp_arena_return_position               | `140974, -763, 347416` on client 3482                                                    |
| `pve_arena_region_keys+0x0C`              | u64                                          | pvp_arena_battle_time                   | `180000` on client 3482                                                                  |
| `pve_arena_region_keys+0x14`              | f32[3]                                       | play_ground_enter_position              | `138476, 357, 337361` on client 3482                                                     |
| `pve_arena_region_keys+0x20`              | f32[3]                                       | pvp_arena_champion_position             | `137989, -1003, 345971` on client 3482                                                   |
| `pve_arena_region_keys+0x2C`              | f32[3]                                       | pvp_arena_challenger_position           | `137800, -1000, 347949` on client 3482                                                   |

### Character Value (6 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u32  | character_key | `55205` to `55240` on client 3561, all of them characters named 테이 |
| `+0x04` | u16  | unknown_04    | One value per name: `0` 명랑한 테이, `1` 차분한 테이, `2` 새침한 테이, `3` 차가운 테이 and `4` plain 테이 (client 3561) |

### Key List (variable: 8 bytes + values)

| Offset  | Type            | Field      | Notes                                                                                |
| ------- | --------------- | ---------- | ------------------------------------------------------------------------------------ |
| `+0x00` | u32             | unknown_00 | Character key, unique in the list; see Open Questions |
| `+0x04` | u32             | unknown_02 | Number of `unknown_06`; `1` to `8` on client 3537                                    |
| `+0x08` | u32[unknown_02] | unknown_06 | `1, 4, 7, 10, 11` on the first entry of client 3537, `1000` alone on most later ones |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                         |
| ------- | ------------------ | ------------ | ------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `21` on client 3482, `1579` on client 1784 |
| `+0x04` | pstr[string_count] | strings      | Every `*_ref` field is an index into `strings`                |

## Layout 7

The character keys are u16. `unknown_localizing_option_199` holds the 20 keys of
the Character Value list at its byte `36854`, each followed by its u16 value.

### File Layout

| Offset                           | Type                                   | Field                                    | Notes                                                                                        |
| -------------------------------- | -------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| `+0x00`                          | char[4]                                | magic | |
| `+0x04`                          | bytes[36]                              | unknown_04 | |
| `+0x28`                          | i64                                    | inn_rental_time | |
| `+0x30`                          | i16                                    | inn_room_service_time | |
| `+0x32`                          | bytes[10]                              | unknown_32 | |
| `+0x3C`                          | u32                                    | summon_monster_count_limit | |
| `+0x40`                          | f32                                    | max_decreasable_hp_by_damage_rate_module | |
| `+0x44`                          | i32                                    | max_decreasable_mp_by_damage_rate_module | |
| `+0x48`                          | bytes[13]                              | unknown_48 | |
| `+0x55`                          | u64                                    | saving_buff_time | |
| `+0x5D`                          | u64                                    | saving_cool_time | |
| `+0x65`                          | bytes[24]                              | unknown_65 | |
| `+0x7D`                          | u8                                     | authentic_password_limit | |
| `+0x7E`                          | u8                                     | password_length_min | |
| `+0x7F`                          | u8                                     | password_length_max | |
| `+0x80`                          | u32                                    | revival_product_no | |
| `+0x84`                          | u64                                    | rescue_cool_time | |
| `+0x8C`                          | u32                                    | final_level_up_condition_ref | |
| `+0x90`                          | u64                                    | mail_remain_time | |
| `+0x98`                          | u64                                    | unknown_98 | |
| `+0xA0`                          | i64                                    | reset_awakening_need_exp | |
| `+0xA8`                          | u8                                     | expired_tent_check_day | |
| `+0xA9`                          | bytes[20]                              | unknown_a9 | |
| `+0xBD`                          | i32                                    | attack_to_servant_rate | |
| `+0xC1`                          | u32                                    | re_awakening_item_key | |
| `+0xC5`                          | bytes[48000]                           | unknown_c5 | |
| `+0xBC45`                        | Unknown Lists                          | unknown_bc45 | |
| `unknown_bc45+0x00`              | Servant Option                         | servant_option | |
| `servant_option+0x00`            | Movement Verify Option                 | movement_verify_option | |
| `servant_option+0x72`            | Etc Option                             | etc_option | |
| `etc_option+0x00`                | bytes[2800]                            | unknown_etc_option_00 | |
| `etc_option+0xAF0`               | Guild Option                           | guild_option | |
| `guild_option+0x00`              | u32                                    | unknown_guild_option_00 | |
| `guild_option+0x04`              | Byte Int Pair[unknown_guild_option_00] | unknown_guild_option_04 | |
| `unknown_guild_option_04+0x00`   | Item Market                            | item_market | |
| `unknown_guild_option_04+0x53`   | bytes[26618]                           | unknown_guild_option_04_53 | |
| `unknown_guild_option_04+0x684D` | Localizing Option                      | localizing_option | |
| `localizing_option+0x00`         | bytes[397]                             | unknown_localizing_option_00 | |
| `localizing_option+0x18D`        | Inventory Slots                        | inventory_slots | |
| `localizing_option+0x199`        | bytes[37516]                           | unknown_localizing_option_199 | |
| `localizing_option+0x9425`       | Arena                                  | arena | |
| `arena+0x00`                     | bytes[318]                             | unknown_arena_00 | |
| `arena+0x13E`                    | u32                                    | unknown_arena_13e | |
| `arena+0x142`                    | Key List[unknown_arena_13e]            | unknown_arena_142 | |
| `unknown_arena_142+0x00`         | bytes[900]                             | unknown_arena_142_00 | |
| `unknown_arena_142+0x384`        | String Table                           | string_table | |
| `EOF-0x08`                       | u32                                    | table_start | |
| `EOF-0x04`                       | u32                                    | zero | |

### Etc Option (variable: 459 bytes + keys and values)

| Offset                                      | Type                                           | Field                                          | Notes                                                                                                                                                        |
| ------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00`                                     | u64                                            | house_auction_sale_time | |
| `+0x08`                                     | u32                                            | tutorial_condition_ref | |
| `+0x0C`                                     | i32                                            | delivery_price_per_distance | |
| `+0x10`                                     | i32                                            | delivery_link_node_penalty | |
| `+0x14`                                     | i32                                            | delivery_trade_penalty | |
| `+0x18`                                     | i32                                            | delivery_packing_weight | |
| `+0x1C`                                     | f32                                            | trade_distance_vehicle | |
| `+0x20`                                     | f32                                            | trade_distance_ship | |
| `+0x24`                                     | i32                                            | working_base_work_time | |
| `+0x28`                                     | i32                                            | working_base_work_time_for_house | |
| `+0x2C`                                     | i32                                            | npc_upgrade_time | |
| `+0x30`                                     | i32                                            | npc_house_party_time | |
| `+0x34`                                     | i64                                            | npc_working_exp | |
| `+0x3C`                                     | i64                                            | npc_working_time_exp | |
| `+0x44`                                     | i64                                            | npc_working_time_rate | |
| `+0x4C`                                     | i64                                            | npc_working_harvesting_exp | |
| `+0x54`                                     | i32                                            | npc_worker_min_max_price_percent | |
| `+0x58`                                     | i64                                            | npc_worker_upgrade_point_price | |
| `+0x60`                                     | u64                                            | npc_worker_auction_expire_time | |
| `+0x68`                                     | i32                                            | guild_house_craft_max_working_count | |
| `+0x6C`                                     | u32                                            | unknown_6c | |
| `+0x70`                                     | i32                                            | unknown_70 | |
| `+0x74`                                     | i64                                            | detect_player_price | |
| `+0x7C`                                     | i32                                            | tendency_from_seal | |
| `+0x80`                                     | i32                                            | tendency_from_trade | |
| `+0x84`                                     | u8                                             | is_check_for_operation | |
| `+0x85`                                     | u8                                             | is_calculate_interior_point_all | |
| `+0x86`                                     | i16                                            | limited_bid_count_for_house_auction | |
| `+0x88`                                     | f32                                            | add_hit_by_knowledge | |
| `+0x8C`                                     | f32                                            | guard_pvp_rate | |
| `+0x90`                                     | f32                                            | guard_rate | |
| `+0x94`                                     | f32                                            | guard_pvp_rate_in_battle_royal | |
| `+0x98`                                     | i16                                            | collect_consume_wp | |
| `+0x9A`                                     | f32                                            | quote_view_consume_wp | |
| `+0x9E`                                     | i32                                            | unknown_9e | |
| `+0xA2`                                     | i32                                            | unknown_a2 | |
| `+0xA6`                                     | i32                                            | world_chat_condition | |
| `+0xAA`                                     | i32                                            | max_endurance_increase_rate | |
| `+0xAE`                                     | i32                                            | trade_bonus_exp_percent | |
| `+0xB2`                                     | i32                                            | trade_bonus_gold_percent | |
| `+0xB6`                                     | i32                                            | max_distance_bonus | |
| `+0xBA`                                     | u64                                            | catch_resistance_time | |
| `+0xC2`                                     | i32                                            | catch_resistance_rate | |
| `+0xC6`                                     | i32                                            | catch_resistance_extra_rate | |
| `+0xCA`                                     | i32                                            | reduce_repair_price_for_seal | |
| `+0xCE`                                     | i32                                            | endurance_decrease_percent_equip_item_for_seal | |
| `+0xD2`                                     | u16                                            | worker_shop_consume_wp | |
| `+0xD4`                                     | u16                                            | world_item_market_consume_wp | |
| `+0xD6`                                     | i32                                            | trade_game_bonus_percent | |
| `+0xDA`                                     | u16                                            | trade_game_consume_wp | |
| `+0xDC`                                     | i32                                            | trade_game_try_count | |
| `+0xE0`                                     | i32                                            | trade_game_goal_interval | |
| `+0xE4`                                     | u16                                            | other_region_trade_graph_show_wp | |
| `+0xE6`                                     | i32                                            | territory_supply_max_sell_rate | |
| `+0xEA`                                     | i32                                            | trade_supply_max_sell_rate | |
| `+0xEE`                                     | u32                                            | dyeing_combine_item | |
| `+0xF2`                                     | f32                                            | unknown_f2 | |
| `+0xF6`                                     | f32                                            | unknown_f6 | |
| `+0xFA`                                     | f32                                            | unknown_fa | |
| `+0xFE`                                     | f32                                            | unknown_fe | |
| `+0x102`                                    | u16                                            | day_random_shop_consume_wp | |
| `+0x104`                                    | i32                                            | free_revival_level | |
| `+0x108`                                    | f32                                            | fishing_add_rate | |
| `+0x10C`                                    | i32                                            | fishing_decrease_endurance_rate | |
| `+0x110`                                    | i32                                            | fishing_decrease_endurance_rate_add_per_level | |
| `+0x114`                                    | i32                                            | fishing_minimum_decrease_endurance_rate | |
| `+0x118`                                    | u32                                            | alchemy_residue_item_key | |
| `+0x11C`                                    | i32                                            | alchemy_residue_error_count | |
| `+0x120`                                    | u32                                            | cook_residue_item_key | |
| `+0x124`                                    | i32                                            | cook_residue_error_count | |
| `+0x128`                                    | i32                                            | node_increase_item_drop_percent | |
| `+0x12C`                                    | i32                                            | unknown_12c | |
| `+0x130`                                    | i32                                            | unknown_130 | |
| `+0x134`                                    | i16                                            | supply_shop_interval | |
| `+0x136`                                    | i32                                            | supply_shop_refresh_percent | |
| `+0x13A`                                    | i16                                            | territory_supply_shop_interval | |
| `+0x13C`                                    | i32[8]                                         | alchemy_stone_up_grade_rate | |
| `+0x15C`                                    | u32                                            | pruning | |
| `+0x160`                                    | u32                                            | catchbug | |
| `+0x164`                                    | u32                                            | prevent_downgrade_item_key | |
| `+0x168`                                    | u32                                            | promotion_enchant_item_key | |
| `+0x16C`                                    | i32                                            | accessory_broken_rate | |
| `+0x170`                                    | i32                                            | min_random_price | |
| `+0x174`                                    | i32                                            | added_pet_collect_drop_rate | |
| `+0x178`                                    | u8                                             | commerce_type_for_trade_game | |
| `+0x179`                                    | i32                                            | commerce_type_for_trade_game_percent | |
| `+0x17D`                                    | u64                                            | world_chat_item_key_count | |
| `+0x185`                                    | u32[world_chat_item_key_count]                 | world_chat_item_keys | |
| `world_chat_item_keys+0x00`                 | u64                                            | desert_storm_shielder_character_key_count | |
| `world_chat_item_keys+0x08`                 | u16[desert_storm_shielder_character_key_count] | desert_storm_shielder_character_keys | |
| `desert_storm_shielder_character_keys+0x00` | u32                                            | resist_desert_count | |
| `desert_storm_shielder_character_keys+0x04` | u32[resist_desert_count]                       | resist_desert | |
| `resist_desert+0x00`                        | u64                                            | add_resist_value_count | |
| `resist_desert+0x08`                        | i32[add_resist_value_count]                    | add_resist_values | |
| `add_resist_values+0x00`                    | u64                                            | keep_resist_time | |
| `add_resist_values+0x08`                    | u64                                            | ignore_resist_overlap_time | |
| `add_resist_values+0x10`                    | i32                                            | comeback_standard_time | |
| `add_resist_values+0x14`                    | i32                                            | manufacture_cook_validity_time | |
| `add_resist_values+0x18`                    | i32                                            | manufacture_cook_add_exp | |
| `add_resist_values+0x1C`                    | i32                                            | item_upgrade_need_count_percent | |
| `add_resist_values+0x20`                    | i32                                            | unknown_add_resist_values_20 | |
| `add_resist_values+0x24`                    | i32                                            | unknown_add_resist_values_24 | |
| `add_resist_values+0x28`                    | i16                                            | unknown_add_resist_values_28 | |
| `add_resist_values+0x2A`                    | i64                                            | keep_random_item_time | |

### Key List (variable: 6 bytes + values)

| Offset  | Type            | Field      | Notes                                                                                |
| ------- | --------------- | ---------- | ------------------------------------------------------------------------------------ |
| `+0x00` | u16             | unknown_00 | |
| `+0x02` | u32             | unknown_02 | |
| `+0x06` | u32[unknown_02] | unknown_06 | |

## Layout 6

Layout 7 with one more counted list, of u16, after the Key List. It is on
clients 3464 to 3483. Client 3537 is the first one I have without it.

### File Layout

| Offset                           | Type                                   | Field                                    | Notes                                                                                        |
| -------------------------------- | -------------------------------------- | ---------------------------------------- | -------------------------------------------------------------------------------------------- |
| `+0x00`                          | char[4]                                | magic                                    | ASCII `PABR`                                                                                 |
| `+0x04`                          | bytes[36]                              | unknown_04                               | All `0` on client 3482; see Open Questions                                                   |
| `+0x28`                          | i64                                    | inn_rental_time                          | `216000` on client 3482: the sheet's `3600` times 60                                         |
| `+0x30`                          | i16                                    | inn_room_service_time                    | `1` on client 3482                                                                           |
| `+0x32`                          | bytes[10]                              | unknown_32                               | All `0` on client 3482; see Open Questions                                                   |
| `+0x3C`                          | u32                                    | summon_monster_count_limit               | `10` on client 3482                                                                          |
| `+0x40`                          | f32                                    | max_decreasable_hp_by_damage_rate_module | `2000` on client 3482                                                                        |
| `+0x44`                          | i32                                    | max_decreasable_mp_by_damage_rate_module | `1500` on client 3482                                                                        |
| `+0x48`                          | bytes[13]                              | unknown_48                               | A u32 `0`, a u32 `1500000`, a u32 `100000` and a u8 `0` on client 3482 if read in that order |
| `+0x55`                          | u64                                    | saving_buff_time                         | `10000` on client 3482                                                                       |
| `+0x5D`                          | u64                                    | saving_cool_time                         | `60000` on client 3482                                                                       |
| `+0x65`                          | bytes[24]                              | unknown_65                               | All `0` on client 3482                                                                       |
| `+0x7D`                          | u8                                     | authentic_password_limit                 | `3` on client 3482                                                                           |
| `+0x7E`                          | u8                                     | password_length_min                      | `6` on client 3482                                                                           |
| `+0x7F`                          | u8                                     | password_length_max                      | `12` on client 3482                                                                          |
| `+0x80`                          | u32                                    | revival_product_no                       | `5017` on client 3482                                                                        |
| `+0x84`                          | u64                                    | rescue_cool_time                         | `1800000` on client 3482                                                                     |
| `+0x8C`                          | u32                                    | final_level_up_condition_ref             | Index into `strings`; string `0` (`"0"`) on client 3482                                      |
| `+0x90`                          | u64                                    | mail_remain_time                         | `864000` on client 3482                                                                      |
| `+0x98`                          | u64                                    | unknown_98                               | `259200` on client 3482; see Open Questions                                                  |
| `+0xA0`                          | i64                                    | reset_awakening_need_exp                 | `31000000` on client 3482                                                                    |
| `+0xA8`                          | u8                                     | expired_tent_check_day                   | `28` on client 3482, `14` on client 3283                                                     |
| `+0xA9`                          | bytes[20]                              | unknown_a9                               | All `0` on client 3482                                                                       |
| `+0xBD`                          | i32                                    | attack_to_servant_rate                   | `100000` on client 3482                                                                      |
| `+0xC1`                          | u32                                    | re_awakening_item_key                    | Item key; `44195` (Memory Fragment) on client 3482                                           |
| `+0xC5`                          | bytes[48000]                           | unknown_c5                               | Twelve arrays of 1000 4-byte values; see Notes                                               |
| `+0xBC45`                        | Unknown Lists                          | unknown_bc45                             | See Unknown Lists                                                                            |
| `unknown_bc45+0x00`              | Servant Option                         | servant_option                           | The `ServantOption` run; at `0xBCC9` on client 3482                                          |
| `servant_option+0x00`            | Movement Verify Option                 | movement_verify_option                   | The `MovementVerifyOption` run                                                               |
| `servant_option+0x72`            | Etc Option                             | etc_option                               | The first `EtcOption` run                                                                    |
| `etc_option+0x00`                | bytes[2800]                            | unknown_etc_option_00                    | Seven arrays of 100 i32; see Notes                                                           |
| `etc_option+0xAF0`               | Guild Option                           | guild_option                             | The `GuildOption` run; at `0xCBDE` on client 3482                                            |
| `guild_option+0x00`              | u32                                    | unknown_guild_option_00                  | Number of `unknown_guild_option_04`; `18` on client 3482                                     |
| `guild_option+0x04`              | Byte Int Pair[unknown_guild_option_00] | unknown_guild_option_04                  | See Byte Int Pair                                                                            |
| `unknown_guild_option_04+0x00`   | Item Market                            | item_market                              | The `ItemMarket` run                                                                         |
| `unknown_guild_option_04+0x53`   | bytes[26618]                           | unknown_guild_option_04_53               | See Open Questions                                                                           |
| `unknown_guild_option_04+0x684D` | Localizing Option                      | localizing_option                        | Part of the `LocalizingOption` run; at `0x13507` on client 3482                              |
| `localizing_option+0x00`         | bytes[397]                             | unknown_localizing_option_00             | See Open Questions                                                                           |
| `localizing_option+0x18D`        | Inventory Slots                        | inventory_slots                          | At `0x13AA5` on client 3482                                                                  |
| `localizing_option+0x199`        | bytes[37516]                           | unknown_localizing_option_199            | See Open Questions                                                                           |
| `localizing_option+0x9425`       | Arena                                  | arena                                    | The arena values; at `0x1CD3D` on client 3482                                                |
| `arena+0x00`                     | bytes[318]                             | unknown_arena_00                         | See Open Questions                                                                           |
| `arena+0x13E`                    | u32                                    | unknown_arena_13e                        | Number of `unknown_arena_142`; `212` on client 3482                                          |
| `arena+0x142`                    | Key List[unknown_arena_13e]            | unknown_arena_142                        | See Key List                                                                                 |
| `unknown_arena_142+0x00`         | bytes[634]                             | unknown_arena_142_00                     | See Open Questions                                                                           |
| `unknown_arena_142+0x27A`        | u32                                    | unknown_arena_142_27a                    | Number of `unknown_arena_142_27e`; `29` on client 3482                                       |
| `unknown_arena_142+0x27E`        | u16[unknown_arena_142_27a]             | unknown_arena_142_27e                    | `433`, `436`, `437`, `949`, `1077` and on, in ascending order, on client 3482                |
| `unknown_arena_142_27e+0x00`     | bytes[266]                             | unknown_arena_142_27e_00                 | The rest of the record up to the string table                                                |
| `unknown_arena_142_27e+0x10A`    | String Table                           | string_table                             | See String Table                                                                             |
| `EOF-0x08`                       | u32                                    | table_start                              | Offset of the string table                                                                   |
| `EOF-0x04`                       | u32                                    | zero                                     | Always `0`                                                                                   |

## Layout 5

The Layout 7 head and runs without the Unknown Lists block. The record past
the `MovementVerifyOption` run is one byte run here.

### File Layout

| Offset                   | Type                   | Field                                    | Notes                                                                 |
| ------------------------ | ---------------------- | ---------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                  | char[4]                | magic                                    | ASCII `PABR`                                                          |
| `+0x04`                  | bytes[36]              | unknown_04                               | All `0` on client 3454                                                |
| `+0x28`                  | i64                    | inn_rental_time                          | `216000` on client 3454                                               |
| `+0x30`                  | i16                    | inn_room_service_time                    | `1` on client 3454                                                    |
| `+0x32`                  | bytes[10]              | unknown_32                               | All `0` on client 3454                                                |
| `+0x3C`                  | u32                    | summon_monster_count_limit               | `10` on client 3454                                                   |
| `+0x40`                  | f32                    | max_decreasable_hp_by_damage_rate_module | `2000` on client 3454                                                 |
| `+0x44`                  | i32                    | max_decreasable_mp_by_damage_rate_module | `1500` on client 3454                                                 |
| `+0x48`                  | bytes[13]              | unknown_48                               | As in Layout 7                                                        |
| `+0x55`                  | u64                    | saving_buff_time                         | `10000` on client 3454                                                |
| `+0x5D`                  | u64                    | saving_cool_time                         | `60000` on client 3454                                                |
| `+0x65`                  | bytes[24]              | unknown_65                               | All `0` on client 3454                                                |
| `+0x7D`                  | u8                     | authentic_password_limit                 | `3` on client 3454                                                    |
| `+0x7E`                  | u8                     | password_length_min                      | `6` on client 3454                                                    |
| `+0x7F`                  | u8                     | password_length_max                      | `12` on client 3454                                                   |
| `+0x80`                  | u32                    | revival_product_no                       | `5017` on client 3454                                                 |
| `+0x84`                  | u64                    | rescue_cool_time                         | `1800000` on client 3454                                              |
| `+0x8C`                  | u32                    | final_level_up_condition_ref             | Index into `strings`                                                  |
| `+0x90`                  | u64                    | mail_remain_time                         | `864000` on client 3454                                               |
| `+0x98`                  | u64                    | unknown_98                               | `259200` on client 3454                                               |
| `+0xA0`                  | i64                    | reset_awakening_need_exp                 | `31000000` on client 3454                                             |
| `+0xA8`                  | u8                     | expired_tent_check_day                   | `28` on client 3454                                                   |
| `+0xA9`                  | bytes[20]              | unknown_a9                               | All `0` on client 3454                                                |
| `+0xBD`                  | i32                    | attack_to_servant_rate                   | `100000` on client 3454                                               |
| `+0xC1`                  | u32                    | re_awakening_item_key                    | Item key; `44195` on client 3454                                      |
| `+0xC5`                  | bytes[48000]           | unknown_c5                               | As in Layout 7                                                        |
| `+0xBC45`                | Servant Option         | servant_option                           | The `ServantOption` run                                               |
| `servant_option+0x00`    | Movement Verify Option | movement_verify_option                   | The `MovementVerifyOption` run                                        |
| `servant_option+0x72`    | bytes[73814]           | unknown_servant_option_72                | The rest of the record up to the string table; see Runs Past the Head |
| `servant_option+0x120C8` | String Table           | string_table                             | See String Table                                                      |
| `EOF-0x08`               | u32                    | table_start                              | Offset of the string table                                            |
| `EOF-0x04`               | u32                    | zero                                     | Always `0`                                                            |

## Layout 4

The Layout 5 head with `percent_damage_pv_rate` after
`summon_monster_count_limit`, and twenty-six arrays in `unknown_c5`.

### File Layout

| Offset                   | Type                   | Field                                    | Notes                                                                 |
| ------------------------ | ---------------------- | ---------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                  | char[4]                | magic                                    | ASCII `PABR`                                                          |
| `+0x04`                  | bytes[36]              | unknown_04                               | All `0` on client 3002                                                |
| `+0x28`                  | i64                    | inn_rental_time                          | `216000` on client 3002                                               |
| `+0x30`                  | i16                    | inn_room_service_time                    | `1` on client 3002                                                    |
| `+0x32`                  | bytes[10]              | unknown_32                               | All `0` on client 3002                                                |
| `+0x3C`                  | u32                    | summon_monster_count_limit               | `10` on client 3002                                                   |
| `+0x40`                  | i32                    | percent_damage_pv_rate                   | `3200` on client 3002                                                 |
| `+0x44`                  | f32                    | max_decreasable_hp_by_damage_rate_module | `2000` on client 3002                                                 |
| `+0x48`                  | i32                    | max_decreasable_mp_by_damage_rate_module | `1500` on client 3002                                                 |
| `+0x4C`                  | bytes[13]              | unknown_48                               | A u32 `100000` among `0` bytes on client 3002                         |
| `+0x59`                  | u64                    | saving_buff_time                         | `10000` on client 3002                                                |
| `+0x61`                  | u64                    | saving_cool_time                         | `60000` on client 3002                                                |
| `+0x69`                  | bytes[24]              | unknown_65                               | All `0` on client 3002                                                |
| `+0x81`                  | u8                     | authentic_password_limit                 | `3` on client 3002                                                    |
| `+0x82`                  | u8                     | password_length_min                      | `6` on client 3002                                                    |
| `+0x83`                  | u8                     | password_length_max                      | `12` on client 3002                                                   |
| `+0x84`                  | u32                    | revival_product_no                       | `5017` on client 3002                                                 |
| `+0x88`                  | u64                    | rescue_cool_time                         | `1800000` on client 3002                                              |
| `+0x90`                  | u32                    | final_level_up_condition_ref             | Index into `strings`                                                  |
| `+0x94`                  | u64                    | mail_remain_time                         | `864000` on client 3002                                               |
| `+0x9C`                  | u64                    | unknown_98                               | `259200` on client 3002                                               |
| `+0xA4`                  | i64                    | reset_awakening_need_exp                 | `31000000` on client 3002                                             |
| `+0xAC`                  | u8                     | expired_tent_check_day                   | `14` on client 3002                                                   |
| `+0xAD`                  | bytes[20]              | unknown_a9                               | All `0` on client 3002                                                |
| `+0xC1`                  | i32                    | attack_to_servant_rate                   | `100000` on client 3002                                               |
| `+0xC5`                  | u32                    | re_awakening_item_key                    | Item key; `44195` on client 3002                                      |
| `+0xC9`                  | bytes[104000]          | unknown_c5                               | Twenty-six arrays of 1000 4-byte values                               |
| `+0x19709`               | Servant Option         | servant_option                           | The `ServantOption` run                                               |
| `servant_option+0x00`    | Movement Verify Option | movement_verify_option                   | The `MovementVerifyOption` run                                        |
| `servant_option+0x72`    | bytes[105233]          | unknown_servant_option_72                | The rest of the record up to the string table; see Runs Past the Head |
| `servant_option+0x19B83` | String Table           | string_table                             | See String Table                                                      |
| `EOF-0x08`               | u32                    | table_start                              | Offset of the string table                                            |
| `EOF-0x04`               | u32                    | zero                                     | Always `0`                                                            |

## Layout 3

The Layout 1 head with `unknown_98` after `mail_remain_time` and the Layout
7 tail from `expired_tent_check_day` on. The `ServantOption` run has
`taming_item_key`.

### File Layout

| Offset                   | Type                   | Field                                    | Notes                                                                 |
| ------------------------ | ---------------------- | ---------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                  | char[4]                | magic                                    | ASCII `PABR`                                                          |
| `+0x04`                  | bytes[28]              | unknown_04                               | All `0` on client 2736                                                |
| `+0x20`                  | i64                    | inn_rental_time                          | `216000` on client 2736                                               |
| `+0x28`                  | i16                    | inn_room_service_time                    | `1` on client 2736                                                    |
| `+0x2A`                  | bytes[12]              | unknown_32                               | A u64 `1` and a u32 `0` on client 2736                                |
| `+0x36`                  | u32                    | summon_monster_count_limit               | `10` on client 2736                                                   |
| `+0x3A`                  | i32                    | percent_damage_pv_rate                   | `3200` on client 2736                                                 |
| `+0x3E`                  | f32                    | max_decreasable_hp_by_damage_rate_module | `2000` on client 2736                                                 |
| `+0x42`                  | i32                    | max_decreasable_mp_by_damage_rate_module | `1500` on client 2736                                                 |
| `+0x46`                  | i32                    | max_local_war_player                     | `30` on client 2736                                                   |
| `+0x4A`                  | bytes[13]              | unknown_48                               | A u32 `100000` among `0` bytes on client 2736                         |
| `+0x57`                  | u64                    | saving_buff_time                         | `10000` on client 2736                                                |
| `+0x5F`                  | u64                    | saving_cool_time                         | `60000` on client 2736                                                |
| `+0x67`                  | bytes[24]              | unknown_65                               | All `0` on client 2736                                                |
| `+0x7F`                  | u8                     | authentic_password_limit                 | `3` on client 2736                                                    |
| `+0x80`                  | u8                     | password_length_min                      | `6` on client 2736                                                    |
| `+0x81`                  | u8                     | password_length_max                      | `12` on client 2736                                                   |
| `+0x82`                  | u32                    | revival_product_no                       | `5017` on client 2736                                                 |
| `+0x86`                  | u64                    | rescue_cool_time                         | `1800000` on client 2736                                              |
| `+0x8E`                  | u32                    | final_level_up_condition_ref             | Index into `strings`                                                  |
| `+0x92`                  | u64                    | mail_remain_time                         | `864000` on client 2736                                               |
| `+0x9A`                  | u64                    | unknown_98                               | `259200` on client 2736                                               |
| `+0xA2`                  | i64                    | reset_awakening_need_exp                 | `31000000` on client 2736                                             |
| `+0xAA`                  | bytes[4]               | unknown_after_reset_awakening_need_exp   | All `0` on client 2736                                                |
| `+0xAE`                  | u8                     | expired_tent_check_day                   | `14` on client 2736                                                   |
| `+0xAF`                  | bytes[20]              | unknown_a9                               | All `0` on client 2736                                                |
| `+0xC3`                  | i32                    | attack_to_servant_rate                   | `100000` on client 2736                                               |
| `+0xC7`                  | u32                    | re_awakening_item_key                    | Item key; `44195` on client 2736                                      |
| `+0xCB`                  | bytes[56000]           | unknown_c5                               | Fourteen arrays of 1000 4-byte values                                 |
| `+0xDB8B`                | Servant Option         | servant_option                           | The `ServantOption` run                                               |
| `servant_option+0x00`    | Movement Verify Option | movement_verify_option                   | The `MovementVerifyOption` run                                        |
| `servant_option+0x72`    | bytes[261605]          | unknown_servant_option_72                | The rest of the record up to the string table; see Runs Past the Head |
| `servant_option+0x3FE57` | String Table           | string_table                             | See String Table                                                      |
| `EOF-0x08`               | u32                    | table_start                              | Offset of the string table                                            |
| `EOF-0x04`               | u32                    | zero                                     | Always `0`                                                            |

### Servant Option (variable: 354 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         | `8640` on client 2736; the sheet's `8640000` divided by 1000                         |
| `+0x08`             | u64                    | mating_regist_time                                  | `43200000` on client 2736                                                            |
| `+0x10`             | i32                    | taming_rate                                         | `300000` on client 2736                                                              |
| `+0x14`             | i32                    | taming_value                                        | `1000000` on client 2736                                                             |
| `+0x18`             | u32                    | taming_item_key                                     | Item key; `54003` (Lump of Raw Sugar) on client 2736                                 |
| `+0x1C`             | u32                    | elephant_taming_item_key                            | Item key; `54019` ([Guild] Desert Peanut) on client 2736                             |
| `+0x20`             | i32                    | elephant_taming_value                               | `100000` on client 2736                                                              |
| `+0x24`             | i32                    | elephant_taming_rate                                | `50000` on client 2736                                                               |
| `+0x28`             | i32                    | elephant_taming_fail_rate                           | `150000` on client 2736                                                              |
| `+0x2C`             | i32                    | taming_max_level                                    | `10` on client 2736                                                                  |
| `+0x30`             | u64                    | market_regist_time                                  | `0` on client 2736                                                                   |
| `+0x38`             | i64                    | vehicle_seal_cost                                   | `1000` on client 2736                                                                |
| `+0x40`             | i64                    | vehicle_recovery_cost                               | `500` on client 2736                                                                 |
| `+0x48`             | i32                    | vehicle_mating_mp                                   | `1000000` on client 2736                                                             |
| `+0x4C`             | i64                    | vehicle_sell_cost                                   | `20` on client 2736                                                                  |
| `+0x54`             | i64                    | vehicle_emission_experience                         | `255` on client 2736                                                                 |
| `+0x5C`             | i16                    | stable_slot_limit                                   | `3` on client 2736                                                                   |
| `+0x5E`             | i32                    | discount_percent_for_servant_mating_place           | `700000` on client 2736                                                              |
| `+0x62`             | i32                    | discount_percent_for_servant_imprint                | `300000` on client 2736                                                              |
| `+0x66`             | i64                    | taming_life_experience                              | `15300` on client 2736                                                               |
| `+0x6E`             | i64                    | vehicle_level_up_life_experience                    | `17` on client 2736                                                                  |
| `+0x76`             | i64                    | register_delay_from_mating                          | `0` on client 2736                                                                   |
| `+0x7E`             | i64                    | register_delay_from_market                          | `0` on client 2736                                                                   |
| `+0x86`             | i64                    | vehicle_self_mating_price                           | `35000` on client 2736                                                               |
| `+0x8E`             | f32                    | vehicle_add_exp_by_training                         | `1.5` on client 2736                                                                 |
| `+0x92`             | i32                    | vehicle_add_taming_by_training                      | `3000` on client 2736                                                                |
| `+0x96`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           | `100000` on client 2736                                                              |
| `+0x9A`             | f32                    | vehicle_seal_distance                               | `3000` on client 2736                                                                |
| `+0x9E`             | f32                    | idle_vehicle_seal_distance                          | `4000` on client 2736                                                                |
| `+0xA2`             | i64                    | idle_vehicle_seal_time                              | `3600` on client 2736                                                                |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_count               | `250000` on client 2736                                                              |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_mating_clear               | `150000` on client 2736                                                              |
| `+0xB2`             | i32                    | vehicle_decrease_cost_by_dead_clear                 | `50000` on client 2736                                                               |
| `+0xB6`             | i32                    | vehicle_learn_skill_by_level                        | `0` on client 2736                                                                   |
| `+0xBA`             | i32                    | vehicle_skill_change_value                          | `250000` on client 2736                                                              |
| `+0xBE`             | i32                    | vehicle_min_price                                   | `0` on client 2736                                                                   |
| `+0xC2`             | i32                    | vehicle_max_price                                   | `0` on client 2736                                                                   |
| `+0xC6`             | i32                    | vehicle_change_form_with_skill_rate                 | `300000` on client 2736                                                              |
| `+0xCA`             | i64                    | vehicle_change_form_with_skill_vary_experience      | `200000` on client 2736                                                              |
| `+0xD2`             | i32                    | vehicle_register_price_rate                         | `300000` on client 2736                                                              |
| `+0xD6`             | i64                    | skill_exp_training_time                             | `3600` on client 2736 (the sheet's `3600000` divided by 1000)                        |
| `+0xDE`             | i64                    | stallion_skill_exp_training_time                    | `0` on client 2736                                                                   |
| `+0xE6`             | u32                    | exchange_elephant_item                              | Item key; `9916` ([Guild] Baby Elephant) on client 2736                              |
| `+0xEA`             | i32                    | down_grade_from_dead_count                          | `5000` on client 2736                                                                |
| `+0xEE`             | u64                    | unseal_delay_time                                   | `300000` on client 2736                                                              |
| `+0xF6`             | f32                    | pc_room_whistle_distance                            | `30000` on client 2736                                                               |
| `+0xFA`             | i32                    | pc_room_whistle_type                                | `15` on client 2736                                                                  |
| `+0xFE`             | i32                    | add_percent_for_stallion_market_price               | `1700000` on client 2736                                                             |
| `+0x102`            | i32                    | add_percent_for_stallion_mating_market_price        | `1700000` on client 2736                                                             |
| `+0x106`            | i32                    | stallion_child_base_skill_add_rate                  | `500000` on client 2736                                                              |
| `+0x10A`            | i32                    | stallion_training_complete_required_experience      | `60000` on client 2736                                                               |
| `+0x10E`            | i32                    | nine_tier_horse_acquisition_rate                    | `0` on client 2736                                                                   |
| `+0x112`            | i32                    | stallion_training_skill_default_rate                | `300000` on client 2736                                                              |
| `+0x116`            | i32                    | stallion_training_skill_add_rate                    | `100000` on client 2736                                                              |
| `+0x11A`            | u32                    | stallion_training_complete_required_item            | Item key; `50801` (Krogdalo's Origin Stone) on client 2736                           |
| `+0x11E`            | i64                    | stallion_training_complete_required_item_count      | `1` on client 2736                                                                   |
| `+0x126`            | u32                    | prevent_stallion_training_skill_exp_down_item       | Item key; `16080` (Cron Stone) on client 2736                                        |
| `+0x12A`            | i64                    | prevent_stallion_training_skill_exp_down_item_count | `100` on client 2736                                                                 |
| `+0x132`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  | `500000` on client 2736                                                              |
| `+0x136`            | u64                    | revive_cost_count                                   | Number of `revive_costs`; `10` on client 2736                                        |
| `+0x13E`            | i64[revive_cost_count] | revive_costs                                        | `100000, 2000, 4000, 7000, 10000, 15000, 20000, 25000, 35000, 100000` on client 2736 |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 | `100000000` on client 2736                                                           |
| `revive_costs+0x08` | u64                    | unknown_revive_costs_08                             | `300000000` on client 2736                                                           |
| `revive_costs+0x10` | u32                    | fantasy_upgrade_need_item_key                       | Item key; `757008` (Mythical Censer) on client 2736                                  |
| `revive_costs+0x14` | i64                    | fantasy_upgrade_item_max_count                      | `1` on client 2736                                                                   |
| `revive_costs+0x1C` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 2736                                                                   |
| `revive_costs+0x20` | i32                    | fantasy_upgrade_max_success_rate                    | `30000` on client 2736                                                               |

## Layout 2

The Layout 3 head with `siege_bonus_damage_rate` still between
`expired_tent_check_day` and `attack_to_servant_rate`, as in Layout 1.

### File Layout

| Offset                   | Type                   | Field                                    | Notes                                                                 |
| ------------------------ | ---------------------- | ---------------------------------------- | --------------------------------------------------------------------- |
| `+0x00`                  | char[4]                | magic                                    | ASCII `PABR`                                                          |
| `+0x04`                  | bytes[28]              | unknown_04                               | All `0` on client 2414                                                |
| `+0x20`                  | i64                    | inn_rental_time                          | `216000` on client 2414                                               |
| `+0x28`                  | i16                    | inn_room_service_time                    | `1` on client 2414                                                    |
| `+0x2A`                  | bytes[12]              | unknown_32                               | A u64 `1` and a u32 `0` on client 2414                                |
| `+0x36`                  | u32                    | summon_monster_count_limit               | `10` on client 2414                                                   |
| `+0x3A`                  | i32                    | percent_damage_pv_rate                   | `3200` on client 2414                                                 |
| `+0x3E`                  | f32                    | max_decreasable_hp_by_damage_rate_module | `2000` on client 2414                                                 |
| `+0x42`                  | i32                    | max_decreasable_mp_by_damage_rate_module | `1500` on client 2414                                                 |
| `+0x46`                  | i32                    | max_local_war_player                     | `30` on client 2414                                                   |
| `+0x4A`                  | bytes[13]              | unknown_48                               | A u32 `100000` among `0` bytes on client 2414                         |
| `+0x57`                  | u64                    | saving_buff_time                         | `10000` on client 2414                                                |
| `+0x5F`                  | u64                    | saving_cool_time                         | `60000` on client 2414                                                |
| `+0x67`                  | bytes[24]              | unknown_65                               | All `0` on client 2414                                                |
| `+0x7F`                  | u8                     | authentic_password_limit                 | `3` on client 2414                                                    |
| `+0x80`                  | u8                     | password_length_min                      | `6` on client 2414                                                    |
| `+0x81`                  | u8                     | password_length_max                      | `12` on client 2414                                                   |
| `+0x82`                  | u32                    | revival_product_no                       | `5017` on client 2414                                                 |
| `+0x86`                  | u64                    | rescue_cool_time                         | `1800000` on client 2414                                              |
| `+0x8E`                  | u32                    | final_level_up_condition_ref             | Index into `strings`                                                  |
| `+0x92`                  | u64                    | mail_remain_time                         | `864000` on client 2414                                               |
| `+0x9A`                  | u64                    | unknown_98                               | `259200` on client 2414                                               |
| `+0xA2`                  | i64                    | reset_awakening_need_exp                 | `31000000` on client 2414                                             |
| `+0xAA`                  | bytes[4]               | unknown_after_reset_awakening_need_exp   | All `0` on client 2414                                                |
| `+0xAE`                  | u8                     | expired_tent_check_day                   | `14` on client 2414                                                   |
| `+0xAF`                  | bytes[12]              | unknown_a9                               | All `0` on client 2414                                                |
| `+0xBB`                  | i32                    | siege_bonus_damage_rate                  | `500000` on client 2414                                               |
| `+0xBF`                  | bytes[8]               | unknown_after_siege_bonus_damage_rate    | All `0` on client 2414                                                |
| `+0xC7`                  | i32                    | attack_to_servant_rate                   | `100000` on client 2414                                               |
| `+0xCB`                  | u32                    | re_awakening_item_key                    | Item key; `44195` on client 2414                                      |
| `+0xCF`                  | bytes[56000]           | unknown_c5                               | Fourteen arrays of 1000 4-byte values                                 |
| `+0xDB8F`                | Servant Option         | servant_option                           | The `ServantOption` run                                               |
| `servant_option+0x00`    | Movement Verify Option | movement_verify_option                   | The `MovementVerifyOption` run                                        |
| `servant_option+0x72`    | bytes[260286]          | unknown_servant_option_72                | The rest of the record up to the string table; see Runs Past the Head |
| `servant_option+0x3F930` | String Table           | string_table                             | See String Table                                                      |
| `EOF-0x08`               | u32                    | table_start                              | Offset of the string table                                            |
| `EOF-0x04`               | u32                    | zero                                     | Always `0`                                                            |

## Layout 1

The head of client 1784: `unknown_04` is 28 bytes, `unknown_32` 12 bytes,
`percent_damage_pv_rate`, `max_local_war_player` and
`siege_bonus_damage_rate` are still in it, `unknown_98` is not, and 4 bytes
sit between `reset_awakening_need_exp` and `expired_tent_check_day`. The
`ServantOption` run has `taming_item_key` and no
`unknown_revive_costs_08`. The `EtcOption`, `GuildOption` and
`LocalizingOption` runs have their own tables below.

### File Layout

| Offset                                  | Type                                   | Field                                     | Notes                                                            |
| --------------------------------------- | -------------------------------------- | ----------------------------------------- | ---------------------------------------------------------------- |
| `+0x00`                                 | char[4]                                | magic                                     | ASCII `PABR`                                                     |
| `+0x04`                                 | bytes[28]                              | unknown_04                                | All `0` on client 1784                                           |
| `+0x20`                                 | i64                                    | inn_rental_time                           | `216000` on client 1784                                          |
| `+0x28`                                 | i16                                    | inn_room_service_time                     | `1` on client 1784                                               |
| `+0x2A`                                 | bytes[12]                              | unknown_32                                | A u64 `1` and a u32 `0` on client 1784; see Open Questions       |
| `+0x36`                                 | u32                                    | summon_monster_count_limit                | `10` on client 1784                                              |
| `+0x3A`                                 | i32                                    | percent_damage_pv_rate                    | `3200` on client 1784                                            |
| `+0x3E`                                 | f32                                    | max_decreasable_hp_by_damage_rate_module  | `2000` on client 1784                                            |
| `+0x42`                                 | i32                                    | max_decreasable_mp_by_damage_rate_module  | `1500` on client 1784                                            |
| `+0x46`                                 | i32                                    | max_local_war_player                      | `30` on client 1784                                              |
| `+0x4A`                                 | bytes[13]                              | unknown_48                                | All `0` on client 1784                                           |
| `+0x57`                                 | u64                                    | saving_buff_time                          | `10000` on client 1784                                           |
| `+0x5F`                                 | u64                                    | saving_cool_time                          | `60000` on client 1784                                           |
| `+0x67`                                 | bytes[24]                              | unknown_65                                | All `0` on client 1784                                           |
| `+0x7F`                                 | u8                                     | authentic_password_limit                  | `3` on client 1784                                               |
| `+0x80`                                 | u8                                     | password_length_min                       | `6` on client 1784                                               |
| `+0x81`                                 | u8                                     | password_length_max                       | `12` on client 1784                                              |
| `+0x82`                                 | u32                                    | revival_product_no                        | `5017` on client 1784                                            |
| `+0x86`                                 | u64                                    | rescue_cool_time                          | `1800000` on client 1784                                         |
| `+0x8E`                                 | u32                                    | final_level_up_condition_ref              | String `0` (`"0"`) on client 1784                                |
| `+0x92`                                 | u64                                    | mail_remain_time                          | `864000` on client 1784                                          |
| `+0x9A`                                 | i64                                    | reset_awakening_need_exp                  | `31000000` on client 1784                                        |
| `+0xA2`                                 | bytes[4]                               | unknown_after_reset_awakening_need_exp    | All `0` on client 1784                                           |
| `+0xA6`                                 | u8                                     | expired_tent_check_day                    | `7` on client 1784                                               |
| `+0xA7`                                 | bytes[12]                              | unknown_a9                                | All `0` on client 1784                                           |
| `+0xB3`                                 | i32                                    | siege_bonus_damage_rate                   | `500000` on client 1784                                          |
| `+0xB7`                                 | bytes[8]                               | unknown_after_siege_bonus_damage_rate     | All `0` on client 1784                                           |
| `+0xBF`                                 | i32                                    | attack_to_servant_rate                    | `100000` on client 1784                                          |
| `+0xC3`                                 | u32                                    | re_awakening_item_key                     | `44195` on client 1784                                           |
| `+0xC7`                                 | bytes[56000]                           | unknown_c5                                | Fourteen arrays of 1000 4-byte values                            |
| `+0xDB87`                               | Servant Option                         | servant_option                            | The `ServantOption` run                                          |
| `servant_option+0x00`                   | Movement Verify Option                 | movement_verify_option                    | The `MovementVerifyOption` run                                   |
| `servant_option+0x72`                   | Etc Option                             | etc_option                                | The first `EtcOption` run; at `0xDDA3` on client 1784            |
| `etc_option+0x00`                       | bytes[166896]                          | unknown_etc_option_00                     | See Open Questions                                               |
| `etc_option+0x28BF0`                    | Guild Option                           | guild_option                              | The `GuildOption` run; at `0x36BAE` on client 1784               |
| `guild_option+0x00`                     | u32[18]                                | unknown_guild_option_00                   | `1` in all 18 on client 1784. Gone from client 1804 on           |
| `guild_option+0x48`                     | u32                                    | unknown_guild_option_48                   | Number of `unknown_guild_option_4c`; `17` on client 1784         |
| `guild_option+0x4C`                     | Byte Int Pair[unknown_guild_option_48] | unknown_guild_option_4c                   | See Byte Int Pair                                                |
| `unknown_guild_option_4c+0x00`          | Item Market                            | item_market                               | The `ItemMarket` run                                             |
| `unknown_guild_option_4c+0x53`          | bytes[26328]                           | unknown_guild_option_4c_53                | See Open Questions                                               |
| `unknown_guild_option_4c+0x672B`        | Localizing Option                      | localizing_option                         | Part of the `LocalizingOption` run; at `0x3D3F0` on client 1784  |
| `localizing_option+0x00`                | bytes[210]                             | unknown_localizing_option_00              | See Open Questions                                               |
| `localizing_option+0xD2`                | u32                                    | contents_group_count                      | Number of `contents_groups`, `1561` on client 1784, at `0x3D8A4` |
| `localizing_option+0xD6`                | Contents Group[contents_group_count]   | contents_groups                           | See Contents Group                                               |
| `contents_groups+0x00`                  | u32                                    | open_contents_group_count                 | Number of `open_contents_group_key_hashes`, `979` on client 1784 |
| `contents_groups+0x04`                  | u32[open_contents_group_count]         | open_contents_group_key_hashes            | `key_hash` of each open group, ascending. See Contents Groups    |
| `open_contents_group_key_hashes+0x00`   | bytes[244]                             | unknown_open_contents_group_key_hashes_00 | See Open Questions                                               |
| `open_contents_group_key_hashes+0xF4`   | Inventory Slots                        | inventory_slots                           | `18, 9, 2, 1000000, 54, 10000000` on client 1784, at `0x419B4`   |
| `open_contents_group_key_hashes+0x100`  | bytes[37918]                           | unknown_localizing_option_41ee            | See Open Questions                                               |
| `open_contents_group_key_hashes+0x951E` | Arena                                  | arena                                     | The arena values; at `0x4ADDE` on client 1784                    |
| `arena+0x00`                            | bytes[2866]                            | unknown_arena_00                          | The rest of the record up to the string table                    |
| `arena+0xB32`                           | String Table                           | string_table                              | See String Table                                                 |
| `EOF-0x08`                              | u32                                    | table_start                               | Offset of the string table                                       |
| `EOF-0x04`                              | u32                                    | zero                                      | Always `0`                                                       |

### Servant Option (variable: 346 bytes + revive costs)

| Offset              | Type                   | Field                                               | Notes                                                                                |
| ------------------- | ---------------------- | --------------------------------------------------- | ------------------------------------------------------------------------------------ |
| `+0x00`             | u64                    | mating_time                                         | `8640` on client 1784; the sheet's `8640000` divided by 1000                         |
| `+0x08`             | u64                    | mating_regist_time                                  | `43200000` on client 1784                                                            |
| `+0x10`             | i32                    | taming_rate                                         | `300000` on client 1784                                                              |
| `+0x14`             | i32                    | taming_value                                        | `200000` on client 1784                                                              |
| `+0x18`             | u32                    | taming_item_key                                     | Item key; `54003` (Lump of Raw Sugar) on client 1784                                 |
| `+0x1C`             | u32                    | elephant_taming_item_key                            | Item key; `54019` ([Guild] Desert Peanut) on client 1784                             |
| `+0x20`             | i32                    | elephant_taming_value                               | `100000` on client 1784                                                              |
| `+0x24`             | i32                    | elephant_taming_rate                                | `50000` on client 1784                                                               |
| `+0x28`             | i32                    | elephant_taming_fail_rate                           | `150000` on client 1784                                                              |
| `+0x2C`             | i32                    | taming_max_level                                    | `10` on client 1784                                                                  |
| `+0x30`             | u64                    | market_regist_time                                  | `0` on client 1784                                                                   |
| `+0x38`             | i64                    | vehicle_seal_cost                                   | `1000` on client 1784                                                                |
| `+0x40`             | i64                    | vehicle_recovery_cost                               | `500` on client 1784                                                                 |
| `+0x48`             | i32                    | vehicle_mating_mp                                   | `1000000` on client 1784                                                             |
| `+0x4C`             | i64                    | vehicle_sell_cost                                   | `20` on client 1784                                                                  |
| `+0x54`             | i64                    | vehicle_emission_experience                         | `255` on client 1784                                                                 |
| `+0x5C`             | i16                    | stable_slot_limit                                   | `3` on client 1784                                                                   |
| `+0x5E`             | i32                    | discount_percent_for_servant_mating_place           | `700000` on client 1784                                                              |
| `+0x62`             | i32                    | discount_percent_for_servant_imprint                | `300000` on client 1784                                                              |
| `+0x66`             | i64                    | taming_life_experience                              | `15300` on client 1784                                                               |
| `+0x6E`             | i64                    | vehicle_level_up_life_experience                    | `17` on client 1784                                                                  |
| `+0x76`             | i64                    | register_delay_from_mating                          | `0` on client 1784                                                                   |
| `+0x7E`             | i64                    | register_delay_from_market                          | `0` on client 1784                                                                   |
| `+0x86`             | i64                    | vehicle_self_mating_price                           | `35000` on client 1784                                                               |
| `+0x8E`             | f32                    | vehicle_add_exp_by_training                         | `1.5` on client 1784                                                                 |
| `+0x92`             | i32                    | vehicle_add_taming_by_training                      | `3000` on client 1784                                                                |
| `+0x96`             | i32                    | vehicle_learn_skill_add_rate_from_imprint           | `100000` on client 1784                                                              |
| `+0x9A`             | f32                    | vehicle_seal_distance                               | `3000` on client 1784                                                                |
| `+0x9E`             | f32                    | idle_vehicle_seal_distance                          | `4000` on client 1784                                                                |
| `+0xA2`             | i64                    | idle_vehicle_seal_time                              | `7200` on client 1784                                                                |
| `+0xAA`             | i32                    | vehicle_decrease_cost_by_mating_count               | `250000` on client 1784                                                              |
| `+0xAE`             | i32                    | vehicle_decrease_cost_by_mating_clear               | `150000` on client 1784                                                              |
| `+0xB2`             | i32                    | vehicle_decrease_cost_by_dead_clear                 | `50000` on client 1784                                                               |
| `+0xB6`             | i32                    | vehicle_learn_skill_by_level                        | `50000` on client 1784                                                               |
| `+0xBA`             | i32                    | vehicle_skill_change_value                          | `250000` on client 1784                                                              |
| `+0xBE`             | i32                    | vehicle_min_price                                   | `0` on client 1784                                                                   |
| `+0xC2`             | i32                    | vehicle_max_price                                   | `0` on client 1784                                                                   |
| `+0xC6`             | i32                    | vehicle_change_form_with_skill_rate                 | `300000` on client 1784                                                              |
| `+0xCA`             | i64                    | vehicle_change_form_with_skill_vary_experience      | `200000` on client 1784                                                              |
| `+0xD2`             | i32                    | vehicle_register_price_rate                         | `300000` on client 1784                                                              |
| `+0xD6`             | i64                    | skill_exp_training_time                             | `3600` on client 1784 (the sheet's `3600000` divided by 1000)                        |
| `+0xDE`             | i64                    | stallion_skill_exp_training_time                    | `0` on client 1784                                                                   |
| `+0xE6`             | u32                    | exchange_elephant_item                              | Item key; `9916` ([Guild] Baby Elephant) on client 1784                              |
| `+0xEA`             | i32                    | down_grade_from_dead_count                          | `5000` on client 1784                                                                |
| `+0xEE`             | u64                    | unseal_delay_time                                   | `300000` on client 1784                                                              |
| `+0xF6`             | f32                    | pc_room_whistle_distance                            | `30000` on client 1784                                                               |
| `+0xFA`             | i32                    | pc_room_whistle_type                                | `15` on client 1784                                                                  |
| `+0xFE`             | i32                    | add_percent_for_stallion_market_price               | `2600000` on client 1784                                                             |
| `+0x102`            | i32                    | add_percent_for_stallion_mating_market_price        | `2600000` on client 1784                                                             |
| `+0x106`            | i32                    | stallion_child_base_skill_add_rate                  | `500000` on client 1784                                                              |
| `+0x10A`            | i32                    | stallion_training_complete_required_experience      | `60000` on client 1784                                                               |
| `+0x10E`            | i32                    | nine_tier_horse_acquisition_rate                    | `0` on client 1784                                                                   |
| `+0x112`            | i32                    | stallion_training_skill_default_rate                | `300000` on client 1784                                                              |
| `+0x116`            | i32                    | stallion_training_skill_add_rate                    | `100000` on client 1784                                                              |
| `+0x11A`            | u32                    | stallion_training_complete_required_item            | Item key; `50801` (Krogdalo's Origin Stone) on client 1784                           |
| `+0x11E`            | i64                    | stallion_training_complete_required_item_count      | `1` on client 1784                                                                   |
| `+0x126`            | u32                    | prevent_stallion_training_skill_exp_down_item       | Item key; `16080` (Cron Stone) on client 1784                                        |
| `+0x12A`            | i64                    | prevent_stallion_training_skill_exp_down_item_count | `100` on client 1784                                                                 |
| `+0x132`            | i32                    | prevent_stallion_training_skill_exp_down_item_rate  | `500000` on client 1784                                                              |
| `+0x136`            | u64                    | revive_cost_count                                   | Number of `revive_costs`; `10` on client 1784                                        |
| `+0x13E`            | i64[revive_cost_count] | revive_costs                                        | `100000, 2000, 4000, 7000, 10000, 15000, 20000, 25000, 35000, 100000` on client 1784 |
| `revive_costs+0x00` | i64                    | clear_guild_servant_dead_count_cost                 | `100000000` on client 1784                                                           |
| `revive_costs+0x08` | u32                    | fantasy_upgrade_need_item_key                       | Item key; `757008` (Mythical Censer) on client 1784                                  |
| `revive_costs+0x0C` | i64                    | fantasy_upgrade_item_max_count                      | `1` on client 1784                                                                   |
| `revive_costs+0x14` | i32                    | fantasy_upgrade_item_success_rate                   | `3` on client 1784                                                                   |
| `revive_costs+0x18` | i32                    | fantasy_upgrade_max_success_rate                    | `30000` on client 1784                                                               |

### Etc Option (variable: 485 bytes + keys and values)

| Offset                                      | Type                                           | Field                                          | Notes                                                                |
| ------------------------------------------- | ---------------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------- |
| `+0x00`                                     | u64                                            | house_auction_sale_time                        | `86400000` on client 1784                                            |
| `+0x08`                                     | u32                                            | tutorial_condition_ref                         | Index into `strings`; `1` on client 1784, string `getLevel()<5`      |
| `+0x0C`                                     | i32                                            | delivery_price_per_distance                    | `100` on client 1784                                                 |
| `+0x10`                                     | i32                                            | delivery_link_node_penalty                     | `3000000` on client 1784                                             |
| `+0x14`                                     | i32                                            | delivery_trade_penalty                         | `3` on client 1784                                                   |
| `+0x18`                                     | i32                                            | delivery_packing_weight                        | `500000` on client 1784                                              |
| `+0x1C`                                     | f32                                            | trade_distance_vehicle                         | `3000` on client 1784                                                |
| `+0x20`                                     | f32                                            | trade_distance_ship                            | `30000` on client 1784                                               |
| `+0x24`                                     | i32                                            | working_base_work_time                         | `600000` on client 1784                                              |
| `+0x28`                                     | i32                                            | working_base_work_time_for_house               | `300000` on client 1784                                              |
| `+0x2C`                                     | i32                                            | npc_upgrade_time                               | `86400000` on client 1784                                            |
| `+0x30`                                     | i32                                            | npc_house_party_time                           | `600000` on client 1784                                              |
| `+0x34`                                     | i64                                            | npc_working_exp                                | `0` on client 1784                                                   |
| `+0x3C`                                     | i64                                            | npc_working_time_exp                           | `0` on client 1784                                                   |
| `+0x44`                                     | i64                                            | npc_working_time_rate                          | `0` on client 1784                                                   |
| `+0x4C`                                     | i64                                            | npc_working_harvesting_exp                     | `0` on client 1784                                                   |
| `+0x54`                                     | i32                                            | npc_worker_min_max_price_percent               | `0` on client 1784                                                   |
| `+0x58`                                     | i64                                            | npc_worker_upgrade_point_price                 | `300000` on client 1784                                              |
| `+0x60`                                     | u64                                            | npc_worker_auction_expire_time                 | `86400000` on client 1784                                            |
| `+0x68`                                     | i32                                            | guild_house_craft_max_working_count            | `200` on client 1784                                                 |
| `+0x6C`                                     | u32                                            | unknown_6c                                     | `0` on client 1784                                                   |
| `+0x70`                                     | i32                                            | unknown_70                                     | `0` on client 1784                                                   |
| `+0x74`                                     | i64                                            | detect_player_price                            | `10000` on client 1784                                               |
| `+0x7C`                                     | i32                                            | tendency_from_seal                             | `-2000` on client 1784                                               |
| `+0x80`                                     | i32                                            | tendency_from_trade                            | `-5000` on client 1784                                               |
| `+0x84`                                     | u64                                            | territory_trade_authority_auction_sale_time    | `86400000` on client 1784                                            |
| `+0x8C`                                     | u8                                             | is_check_for_operation                         | `0` on client 1784                                                   |
| `+0x8D`                                     | u8                                             | is_calculate_interior_point_all                | `0` on client 1784                                                   |
| `+0x8E`                                     | i16                                            | limited_bid_count_for_house_auction            | `3` on client 1784                                                   |
| `+0x90`                                     | f32                                            | add_hit_by_knowledge                           | `0` on client 1784                                                   |
| `+0x94`                                     | f32                                            | guard_pvp_rate                                 | `0` on client 1784                                                   |
| `+0x98`                                     | f32                                            | guard_rate                                     | `0` on client 1784                                                   |
| `+0x9C`                                     | f32                                            | guard_pvp_rate_in_battle_royal                 | `0` on client 1784                                                   |
| `+0xA0`                                     | i16                                            | collect_consume_wp                             | `1` on client 1784                                                   |
| `+0xA2`                                     | f32                                            | quote_view_consume_wp                          | `1.5e+06` on client 1784                                             |
| `+0xA6`                                     | i32                                            | normal_trade_drop_rate                         | `0` on client 1784                                                   |
| `+0xAA`                                     | i32                                            | smuggling_trade_drop_rate                      | `0` on client 1784                                                   |
| `+0xAE`                                     | i32                                            | territory_trade_drop_rate                      | `0` on client 1784                                                   |
| `+0xB2`                                     | i16                                            | territory_trade_authority_bidder_count         | `0` on client 1784                                                   |
| `+0xB4`                                     | i32                                            | world_chat_condition                           | `99` on client 1784                                                  |
| `+0xB8`                                     | i32                                            | max_endurance_increase_rate                    | `0` on client 1784                                                   |
| `+0xBC`                                     | i32                                            | trade_bonus_exp_percent                        | `200` on client 1784                                                 |
| `+0xC0`                                     | i32                                            | trade_bonus_gold_percent                       | `68` on client 1784                                                  |
| `+0xC4`                                     | i32                                            | max_distance_bonus                             | `1500000` on client 1784                                             |
| `+0xC8`                                     | u64                                            | catch_resistance_time                          | `12000` on client 1784                                               |
| `+0xD0`                                     | i32                                            | catch_resistance_rate                          | `30000` on client 1784                                               |
| `+0xD4`                                     | i32                                            | catch_resistance_extra_rate                    | `5000000` on client 1784                                             |
| `+0xD8`                                     | i32                                            | reduce_repair_price_for_seal                   | `670000` on client 1784                                              |
| `+0xDC`                                     | i32                                            | endurance_decrease_percent_equip_item_for_seal | `500000` on client 1784                                              |
| `+0xE0`                                     | u16                                            | worker_shop_consume_wp                         | `5` on client 1784                                                   |
| `+0xE2`                                     | u16                                            | world_item_market_consume_wp                   | `1` on client 1784                                                   |
| `+0xE4`                                     | i32                                            | trade_game_bonus_percent                       | `50000` on client 1784                                               |
| `+0xE8`                                     | u16                                            | trade_game_consume_wp                          | `5` on client 1784                                                   |
| `+0xEA`                                     | i32                                            | trade_game_try_count                           | `3` on client 1784                                                   |
| `+0xEE`                                     | i32                                            | trade_game_goal_interval                       | `3` on client 1784                                                   |
| `+0xF2`                                     | u16                                            | other_region_trade_graph_show_wp               | `1` on client 1784                                                   |
| `+0xF4`                                     | i32                                            | territory_supply_max_sell_rate                 | `2500000` on client 1784                                             |
| `+0xF8`                                     | i32                                            | trade_supply_max_sell_rate                     | `2500000` on client 1784                                             |
| `+0xFC`                                     | u32                                            | dyeing_combine_item                            | Item key; `17030` (Unknown Dye Box) on client 1784                   |
| `+0x100`                                    | f32                                            | unknown_f2                                     | `-0.4` on client 1784; see Open Questions                            |
| `+0x104`                                    | f32                                            | unknown_f6                                     | `120` on client 1784; see Open Questions                             |
| `+0x108`                                    | f32                                            | unknown_fa                                     | `1.8` on client 1784; see Open Questions                             |
| `+0x10C`                                    | u16                                            | day_random_shop_consume_wp                     | `10` on client 1784                                                  |
| `+0x10E`                                    | i32                                            | free_revival_level                             | `20` on client 1784                                                  |
| `+0x112`                                    | f32                                            | fishing_add_rate                               | `2.5` on client 1784                                                 |
| `+0x116`                                    | i32                                            | fishing_decrease_endurance_rate                | `900000` on client 1784                                              |
| `+0x11A`                                    | i32                                            | fishing_decrease_endurance_rate_add_per_level  | `5000` on client 1784                                                |
| `+0x11E`                                    | i32                                            | fishing_minimum_decrease_endurance_rate        | `400000` on client 1784                                              |
| `+0x122`                                    | u32                                            | alchemy_residue_item_key                       | Item key; `9725` (Burnt Reagent) on client 1784                      |
| `+0x126`                                    | i32                                            | alchemy_residue_error_count                    | `3` on client 1784                                                   |
| `+0x12A`                                    | u32                                            | cook_residue_item_key                          | Item key; `9724` (Failed Dish) on client 1784                        |
| `+0x12E`                                    | i32                                            | cook_residue_error_count                       | `3` on client 1784                                                   |
| `+0x132`                                    | i32                                            | node_increase_item_drop_percent                | `50000` on client 1784                                               |
| `+0x136`                                    | i16                                            | supply_shop_interval                           | `3` on client 1784                                                   |
| `+0x138`                                    | i32                                            | supply_shop_refresh_percent                    | `100` on client 1784                                                 |
| `+0x13C`                                    | i16                                            | territory_supply_shop_interval                 | `4` on client 1784                                                   |
| `+0x13E`                                    | i32[8]                                         | alchemy_stone_up_grade_rate                    | `3000, 1000, 750, 250, 65, 13, 2, 0` on client 1784                  |
| `+0x15E`                                    | u16                                            | pruning                                        | `57965` on client 1784                                               |
| `+0x160`                                    | u16                                            | catchbug                                       | `57966` on client 1784                                               |
| `+0x162`                                    | i32                                            | localwar_item_rate                             | `750000` on client 1784                                              |
| `+0x166`                                    | u32                                            | localwar_item_key                              | Item key; `450` (Red Seal) on client 1784                            |
| `+0x16A`                                    | u32                                            | horserace_item_key                             | Item key; `1001` (Horse Race Seal) on client 1784                    |
| `+0x16E`                                    | u32                                            | prevent_downgrade_item_key                     | Item key; `16080` (Cron Stone) on client 1784                        |
| `+0x172`                                    | u32                                            | promotion_enchant_item_key                     | Item key; `721003` (Caphras Stone) on client 1784                    |
| `+0x176`                                    | i32                                            | accessory_broken_rate                          | `400000` on client 1784                                              |
| `+0x17A`                                    | i32                                            | min_random_price                               | `1000000` on client 1784                                             |
| `+0x17E`                                    | i32                                            | added_pet_collect_drop_rate                    | `-700000` on client 1784                                             |
| `+0x182`                                    | u8                                             | commerce_type_for_trade_game                   | `7` on client 1784                                                   |
| `+0x183`                                    | i32                                            | commerce_type_for_trade_game_percent           | `2000000` on client 1784                                             |
| `+0x187`                                    | u64                                            | world_chat_item_key_count                      | Number of `world_chat_item_keys`; `2` on client 1784                 |
| `+0x18F`                                    | u32[world_chat_item_key_count]                 | world_chat_item_keys                           | Item keys; `17645, 18851` on client 1784                             |
| `world_chat_item_keys+0x00`                 | u32                                            | user_chat_block_with_item                      | Item key; `65208` (Deputy Token) on client 1784                      |
| `world_chat_item_keys+0x04`                 | u64                                            | desert_storm_shielder_character_key_count      | Number of `desert_storm_shielder_character_keys`; `1` on client 1784 |
| `world_chat_item_keys+0x0C`                 | u16[desert_storm_shielder_character_key_count] | desert_storm_shielder_character_keys           | `910` on client 1784                                                 |
| `desert_storm_shielder_character_keys+0x00` | u32                                            | resist_desert_count                            | Number of `resist_desert`; `5` on client 1784                        |
| `desert_storm_shielder_character_keys+0x04` | u32[resist_desert_count]                       | resist_desert                                  | Item keys; `16012, 16016, 18858, 750567, 751503` on client 1784      |
| `resist_desert+0x00`                        | u64                                            | add_resist_value_count                         | Number of `add_resist_values`; `6` on client 1784                    |
| `resist_desert+0x08`                        | i32[add_resist_value_count]                    | add_resist_values                              | `1, 1, 1, 1, 1, 1` on client 1784                                    |
| `add_resist_values+0x00`                    | u64                                            | keep_resist_time                               | `5000` on client 1784                                                |
| `add_resist_values+0x08`                    | u64                                            | ignore_resist_overlap_time                     | `1000` on client 1784                                                |
| `add_resist_values+0x10`                    | i32                                            | defence_pose_decrease_guard_rate               | `500000` on client 1784                                              |
| `add_resist_values+0x14`                    | i32                                            | defence_pose_decrease_damage_rate              | `800000` on client 1784                                              |
| `add_resist_values+0x18`                    | i32                                            | balance_channel_decrease_damage_rate           | `1000000` on client 1784                                             |
| `add_resist_values+0x1C`                    | i32                                            | comeback_standard_time                         | `0` on client 1784                                                   |
| `add_resist_values+0x20`                    | i32                                            | manufacture_cook_validity_time                 | `20` on client 1784                                                  |
| `add_resist_values+0x24`                    | i32                                            | manufacture_cook_add_exp                       | `20` on client 1784                                                  |
| `add_resist_values+0x28`                    | i32                                            | item_upgrade_need_count_percent                | `200000` on client 1784                                              |
| `add_resist_values+0x2C`                    | i32                                            | unknown_add_resist_values_20                   | `100000` on client 1784                                              |
| `add_resist_values+0x30`                    | i32                                            | unknown_add_resist_values_24                   | `600` on client 1784                                                 |
| `add_resist_values+0x34`                    | i16                                            | unknown_add_resist_values_28                   | `0` on client 1784                                                   |
| `add_resist_values+0x36`                    | i64                                            | keep_random_item_time                          | `900` on client 1784                                                 |

### Guild Option (variable: 110 bytes + percents)

| Offset                                   | Type                                        | Field                                        | Notes                                                                                                                                                |
| ---------------------------------------- | ------------------------------------------- | -------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00`                                  | u64                                         | king_or_lord_tent_attack_message_cycle       | `60000` on client 1784                                                                                                                               |
| `+0x08`                                  | u64                                         | king_or_lord_tent_attack_percent_count       | Number of `king_or_lord_tent_attack_percents`; `2` on client 1784                                                                                    |
| `+0x10`                                  | i32[king_or_lord_tent_attack_percent_count] | king_or_lord_tent_attack_percents            | `300000, 600000` on client 1784                                                                                                                      |
| `king_or_lord_tent_attack_percents+0x00` | i64                                         | guild_first_level_comporate_tax              | `0` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x08` | i64                                         | guild_second_level_comporate_tax             | `100000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x10` | i64                                         | guild_third_level_comporate_tax              | `250000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x18` | i64                                         | guild_fourth_level_comporate_tax             | `500000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x20` | u64                                         | next_guild_joinable_time                     | `86400` on client 1784                                                                                                                               |
| `king_or_lord_tent_attack_percents+0x28` | i32                                         | guild_tendency_convert_percent_for_explore   | `100000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x2C` | i32                                         | guild_tendency_convert_percent_for_player    | `0` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x30` | i32                                         | guild_tendency_convert_percent_for_guild_war | `0` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x34` | i32                                         | consume_guild_tendency_for_guild_war         | `100000` on client 1784                                                                                                                              |
| `king_or_lord_tent_attack_percents+0x38` | i64                                         | increase_exp_member_level_up                 | `1` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x40` | i16                                         | increase_activity_member_level_up            | `3` on client 1784                                                                                                                                   |
| `king_or_lord_tent_attack_percents+0x42` | u32[5]                                      | cheer_guild_buffs                            | `4262264833, 4262330369, 4262395905, 4262461441, 4262526977` on client 1784; buff keys `65037` to `65041`, each stored as the key times 65536 plus 1 |
| `king_or_lord_tent_attack_percents+0x56` | i64                                         | reservation_arsha_price                      | `10000000` on client 1784                                                                                                                            |

### Localizing Option (variable: 673 bytes + classes and region groups)

| Offset                               | Type                                   | Field                                          | Notes                                                                |
| ------------------------------------ | -------------------------------------- | ---------------------------------------------- | -------------------------------------------------------------------- |
| `+0x00`                              | i32                                    | item_market_rate                               | `40000` on client 1784                                               |
| `+0x04`                              | i32                                    | item_market_price                              | `750000` on client 1784                                              |
| `+0x08`                              | u64                                    | special_stock_tic                              | `600000` on client 1784                                              |
| `+0x10`                              | i32                                    | special_stock_down_rate                        | `30000` on client 1784                                               |
| `+0x14`                              | i32                                    | item_market_reservation_rate                   | `450000` on client 1784                                              |
| `+0x18`                              | i32                                    | item_market_reservation_count                  | `1` on client 1784                                                   |
| `+0x1C`                              | u64                                    | item_market_reservation_reset_time             | `43200` on client 1784                                               |
| `+0x24`                              | i32                                    | item_market_reservation_bonus                  | `200000` on client 1784                                              |
| `+0x28`                              | i32                                    | cash_item_restriction_day                      | `3` on client 1784                                                   |
| `+0x2C`                              | u8                                     | like_name_filter                               | `0` on client 1784                                                   |
| `+0x2D`                              | i32                                    | bonus_dd_type                                  | `1` on client 1784                                                   |
| `+0x31`                              | i16                                    | trade_supply_count_shop                        | `2` on client 1784                                                   |
| `+0x33`                              | i32                                    | growth_channel_level_limit                     | `62` on client 1784                                                  |
| `+0x37`                              | i32                                    | skill_free_reset_level_limit                   | `57` on client 1784                                                  |
| `+0x3B`                              | u8                                     | unknown_37                                     | `0` on client 1784                                                   |
| `+0x3C`                              | u32                                    | possible_class_count                           | Number of `possible_classes`; `23` on client 1784                    |
| `+0x40`                              | u8[possible_class_count]               | possible_classes                               | The sheet's 23 class types on client 1784                            |
| `possible_classes+0x00`              | u32                                    | unknown_possible_classes_00                    | `0` on client 1784                                                   |
| `possible_classes+0x04`              | u32                                    | accessible_region_group_key_count              | Number of `accessible_region_group_keys`; `149` on client 1784       |
| `possible_classes+0x08`              | u16[accessible_region_group_key_count] | accessible_region_group_keys                   | The sheet's 149 region group keys on client 1784, in ascending order |
| `accessible_region_group_keys+0x00`  | u8                                     | use_password                                   | `0` on client 1784                                                   |
| `accessible_region_group_keys+0x01`  | u8                                     | use_pc_exchange                                | `1` on client 1784                                                   |
| `accessible_region_group_keys+0x02`  | u8                                     | use_wp_at_life_activity                        | `0` on client 1784                                                   |
| `accessible_region_group_keys+0x03`  | u8                                     | use_wp_at_life_activity_manufacture            | `0` on client 1784                                                   |
| `accessible_region_group_keys+0x04`  | i32                                    | none_decrease_wp_percent_life_level            | `10000` on client 1784                                               |
| `accessible_region_group_keys+0x08`  | i32                                    | none_decrease_wp_max_percent                   | `300000` on client 1784                                              |
| `accessible_region_group_keys+0x0C`  | u64                                    | pc_loot_authority_time                         | `90000` on client 1784                                               |
| `accessible_region_group_keys+0x14`  | u8                                     | pop_up_toggle                                  | `1` on client 1784                                                   |
| `accessible_region_group_keys+0x15`  | bytes[86]                              | unknown_accessible_region_group_keys_15        | See Open Questions                                                   |
| `accessible_region_group_keys+0x6B`  | i32                                    | awakening_level                                | `47` on client 1784                                                  |
| `accessible_region_group_keys+0x6F`  | i32                                    | reset_awakening_level                          | `49` on client 1784                                                  |
| `accessible_region_group_keys+0x73`  | u32                                    | pvp_condition_ref                              | `0` on client 1784                                                   |
| `accessible_region_group_keys+0x77`  | u8                                     | default_character_slot                         | `6` on client 1784                                                   |
| `accessible_region_group_keys+0x78`  | u8                                     | character_slot_limit                           | `26` on client 1784                                                  |
| `accessible_region_group_keys+0x79`  | u8                                     | default_special_character_slot                 | `3` on client 1784                                                   |
| `accessible_region_group_keys+0x7A`  | u8                                     | special_character_slot_limit                   | `5` on client 1784                                                   |
| `accessible_region_group_keys+0x7B`  | u8                                     | unknown_accessible_region_group_keys_7f        | `1` on client 1784                                                   |
| `accessible_region_group_keys+0x7C`  | i32                                    | penalty_index                                  | `3` on client 1784                                                   |
| `accessible_region_group_keys+0x80`  | i32                                    | penalty_index_in_desert                        | `2` on client 1784                                                   |
| `accessible_region_group_keys+0x84`  | i32                                    | preemptive_attack_tendency                     | `-3000` on client 1784                                               |
| `accessible_region_group_keys+0x88`  | i32                                    | preemptive_attack_ocean_tendency               | `-50000` on client 1784                                              |
| `accessible_region_group_keys+0x8C`  | i32                                    | pk_tendency_penalty                            | `-1000` on client 1784                                               |
| `accessible_region_group_keys+0x90`  | u64                                    | preemptive_strike_keeping_time                 | `30000` on client 1784                                               |
| `accessible_region_group_keys+0x98`  | i64                                    | consume_guild_money_for_guild_war              | `150000` on client 1784                                              |
| `accessible_region_group_keys+0xA0`  | i64                                    | penalty_time_for_guild_war                     | `0` on client 1784                                                   |
| `accessible_region_group_keys+0xA8`  | i64                                    | absence_time_for_change_guild_master           | `1296000` on client 1784                                             |
| `accessible_region_group_keys+0xB0`  | i32                                    | commission_rate_for_guild_duel                 | `200000` on client 1784                                              |
| `accessible_region_group_keys+0xB4`  | u16                                    | daily_available_count_for_guild_duel           | `1` on client 1784                                                   |
| `accessible_region_group_keys+0xB6`  | bytes[10]                              | unknown_accessible_region_group_keys_b6        | All `0` on client 1784                                               |
| `accessible_region_group_keys+0xC0`  | i32                                    | percent_guild_money_for_guild_war_continue     | `5000` on client 1784                                                |
| `accessible_region_group_keys+0xC4`  | i32                                    | max_percent_guild_money_for_guild_war_continue | `30000` on client 1784                                               |
| `accessible_region_group_keys+0xC8`  | i64                                    | percent_penalty_time_for_guild_war             | `86400` on client 1784                                               |
| `accessible_region_group_keys+0xD0`  | i64                                    | guild_war_retry_time                           | `259200` on client 1784                                              |
| `accessible_region_group_keys+0xD8`  | bytes[121]                             | unknown_accessible_region_group_keys_d8        | See Open Questions                                                   |
| `accessible_region_group_keys+0x151` | i16                                    | chat_consume_wp                                | `1` on client 1784                                                   |
| `accessible_region_group_keys+0x153` | i16                                    | chat_guild_advertising                         | `50` on client 1784                                                  |
| `accessible_region_group_keys+0x155` | f32                                    | installable_siege_tent_range_limit             | `20000` on client 1784                                               |
| `accessible_region_group_keys+0x159` | i32                                    | installable_minor_siege_tent_limit_count       | `100` on client 1784                                                 |
| `accessible_region_group_keys+0x15D` | bytes[220]                             | unknown_accessible_region_group_keys_15d       | See Open Questions                                                   |
| `accessible_region_group_keys+0x239` | i16                                    | chat_block_by_user_consume_wp                  | `999` on client 1784                                                 |
| `accessible_region_group_keys+0x23B` | i16                                    | chat_block_wp_rate                             | `1` on client 1784                                                   |
| `accessible_region_group_keys+0x23D` | i64                                    | chat_block_wp_rate_reset_time                  | `0` on client 1784                                                   |
| `accessible_region_group_keys+0x245` | i16                                    | chat_block_by_user_point                       | `0` on client 1784. This and the next are server-only columns        |
| `accessible_region_group_keys+0x247` | i16                                    | chat_block_by_user_second                      | `0` on client 1784                                                   |
| `accessible_region_group_keys+0x249` | i16                                    | chat_block_by_guild_master_second              | `1800` on client 1784                                                |
| `accessible_region_group_keys+0x24B` | i64                                    | chat_block_by_guild_money                      | `10000000` on client 1784                                            |
| `accessible_region_group_keys+0x253` | i32                                    | max_pet_skill_rate                             | `500000` on client 1784                                              |
| `accessible_region_group_keys+0x257` | i16                                    | siege_tent_installable_guild_member_count      | `10` on client 1784                                                  |

### Contents Group (8 bytes)

| Offset  | Type | Field                  | Notes                                                                      |
| ------- | ---- | ---------------------- | -------------------------------------------------------------------------- |
| `+0x00` | u32  | key_hash               | Hash of the string `contents_group_key_ref` points at, see Contents Groups |
| `+0x04` | u32  | contents_group_key_ref | Index into `strings`: the decimal group key (`"49"` first on client 1784)  |

## Runs Past the Head

Where each structure starts on clients 3537 and 1784. The starts of client
3537 hold on clients 3464 to 3483 too.

| Structure              | Sheet                       | Client 3537 | Client 1784 |
| ---------------------- | --------------------------- | ----------- | ----------- |
| Unknown Lists          | -                           | `0xBC45`    | -           |
| Servant Option         | `ServantOption`             | `0xBCC9`    | `0xDB87`    |
| Movement Verify Option | `MovementVerifyOption`      | `0xBE77`    | `0xDD31`    |
| Etc Option             | `EtcOption`                 | `0xBEE9`    | `0xDDA3`    |
| Guild Option           | `GuildOption`               | `0xCBDE`    | `0x36BAE`   |
| Item Market            | `ItemMarket`                | `0xCCBA`    | `0x36CC5`   |
| Localizing Option      | `LocalizingOption`          | `0x13507`   | `0x3D3F0`   |
| Contents Groups        | -                           | -           | `0x3D8A4`   |
| Inventory Slots        | `LocalizingOption`          | `0x13AA5`   | `0x419B4`   |
| Arena                  | `EtcOption`, `BattleOption` | `0x1CD3D`   | `0x4ADDE`   |

Layout 1 reads clients 1474 to 1980 up to the end of the Item Market run,
with one difference: the 18 u32 of `unknown_guild_option_00` are gone from
client 1804 on. The bytes between the later runs change size with most
patches, so the Localizing Option starts at `0x3D3F0` on client 1774 as well
but at other offsets on most others. Only clients 1784 and 1790 fit Layout 1
to the end: client 1790 has 3 more contents groups, and the counted lists
take them up. Client 3002 still has the three `defence_pose_*` and
`balance_channel_*` rates of Layout 1.

## Contents Groups

Up to client 3062 two lists follow the `LocalizingOption` run, checked in the
game code of client 1784. The client's `gameoption.bss` reader reads
`contents_group_count` pairs of a hash and a string into a map from hash to
group key, then `open_contents_group_count` hashes into a sorted set.
`ToClient_IsContentsGroupOpen("<key>")` hashes its argument and returns
whether that set holds the hash. On later clients
`contentsgroupoptionstaticstatusmanager.bss` holds the same two lists.

- `key_hash` is the client's string-key hash (`_common/string_hash.py`):
  lookup3 `hashlittle` over the UTF-16LE bytes of the decimal key, without a
  terminator, with seed `0xC5EDE`. Key `"203"` hashes to `0x9C275B47`, which
  client 1784 holds at `0x41270`, and key `"84"` to `0x4957EC9B`.
- `contents_group_key_ref` is an index into `strings`. On client 1784 each of
  the 1,561 groups points at a decimal string whose `key_hash` is the
  group's `key_hash`, and each of the 979 open hashes is the `key_hash` of
  one group.
- `open_contents_group_key_hashes` is sorted ascending, so a lookup can
  binary-search it. The groups are in neither key nor hash order.

Which clients hold the lists in this file:

| Layout | Clients      | Where the lists are                               |
| ------ | ------------ | ------------------------------------------------- |
| 1      | 1474 to 1980 | `gameoption.bss`, at `0x3D8A4` on client 1784     |
| 2      | 2384 to 2560 | `gameoption.bss`, at `0x3E7E3` on client 2414     |
| 3      | 2567 to 2794 | `gameoption.bss`, at `0x3E74E` on client 2736     |
| 4      | 2978 to 3021 | `gameoption.bss`, at `0x22F80` on client 3002     |
| 5      | 3037 to 3062 | `gameoption.bss`, at `0x154B0` on client 3037     |
| 5      | 3072 to 3454 | `contentsgroupoptionstaticstatusmanager.bss` only |
| 6, 7   | 3464 and on  | `contentsgroupoptionstaticstatusmanager.bss` only |

Layout 1 places the lists as they sit on client 1784. In Layouts 2 to 5 they
are inside `unknown_servant_option_72`. The test clients from 805 to 1466
whose file has a readable string table hold them too. The runs before the
lists change size with most patches, so the handler finds them by their
shape: the first count followed by that many groups whose `key_hash` is the
hash of the decimal string they point at, then an ascending open list. It
finds them on each test client from 805 to 3062 with a readable string
table, where every open hash names a group, and on no client from 3072 on.
It shows one row per open group with its key, in file order, and an open
hash no group has as hex.

Client 3062 is the one test client with both files, and their open lists
differ: on client 3062, 1,356 groups are open in both, 27 only in
`gameoption.bss` and 30 only in `contentsgroupoptionstaticstatusmanager.bss`.

## Field Names

The names come from the one-row option sheets of a private server's
`DataSheets.bexcel` on client 1784 (`BattleOption`, `ServantOption`,
`MovementVerifyOption`, `EtcOption`, `GuildOption`, `ItemMarket`) and the
`LocalizingOption` rows with `PA_GAME_SERVICE_TYPE` `8` and `12` (`NA_REAL`),
matched by value against the client 1784 file, and from the loaders of that private server's
game server build on client 1784, which read the columns in the order the
file stores them. The private server's values are edited, so only the column
names carry over.

A field takes its column's name when its value on client 1784 equals the
sheet's. A field between two such fields takes the loader's column in read
order when the widths the loader reads fill the bytes between them exactly;
most of these hold `0` on client 1784, as the sheet does. Two of them hold
other values: `use_password` (`0`, the sheet `1`) and
`preemptive_attack_tendency` (`-3000`, the sheet `0`). Bytes where neither
rule holds are `unknown_<offset>`. Some values differ from the sheet's in a
fixed way:

- `mating_time` and `skill_exp_training_time` hold the sheet's milliseconds
  divided by 1000 (`8640000` and `3600000` on client 1784).
- `cheer_guild_buffs` holds each buff key times 65536 plus 1, as the loader
  stores it.
- `resist_desert` and `accessible_region_group_keys` hold the sheet's keys
  in ascending order.
- `alchemy_stone_up_grade_rate` holds the sheet's seven numbers of
  `AlchemyStoneUpGradeRate_1` and a `0`.
- The loader reads `keep_resist_time` from a column it picks at run time;
  the sheet's `KeepResistTime` and `KeepResistTime_GT` both hold `5000`, the
  file's value.
- `possible_classes` and the PVE arena region keys hold the sheet's lists
  on client 1784, `pve_arena_limited_quest_group` the sheet's `3722`.

The `LocalizingOption` fields from `chat_consume_wp` on and the Inventory
Slots hold the same values on clients 1774, 1784 and 1838:

- `penalty_index` (`3`) and `chat_block_by_user_consume_wp` (`999`) are the
  values of row `12`. Row `8` holds `1` and `20`.
- `chat_consume_wp` (`1`), `siege_tent_installable_guild_member_count`
  (`10`), `family_inventory_slot_max` (`54`) and
  `family_inventory_weight_max` (`10000000`) are the values of row `8`. Row
  `12` is edited there (`0`, `5`, `192`, `20000000`).
- `chat_block_by_user_point` and `chat_block_by_user_second` have their place
  from the loader's read order. The sheet marks both columns as server-only,
  and the file holds `0`.
- On client 3537 the 32 bytes from `chat_block_by_user_consume_wp` to
  `siege_tent_installable_guild_member_count` and the 12 bytes from
  `chat_consume_wp` to `installable_minor_siege_tent_limit_count` are equal to
  client 1784's. In the Inventory Slots the two maximum values went up.

The fields keep their name on client 3482 where the bytes around them line
up with the client 1784 file. `comeback_standard_time` lines up through
client 3002, which still has the three rates before it and holds `720`
there, as client 3482 does.

The named head fields follow the `BattleOption` loader's read order:
`InnRentalTime`, `InnRoomServiceTime`, `DecreaseDropRate`,
`SummonMonsterCountLimit`, `PersentDamegePvRate`,
`MaxDecreasableHpByDamageRateModule`, `MaxDecreasableMpByDamageRateModule`,
`MaxLocalWarPlayer`, then (after `GuildWareHouseSlotDefault`,
`MonsterPowerInNight`, `MonsterExperienceInNight` and `UseChannelInstance`)
`SavingBuffTime`, `SavingCoolTime`, `TradeSummaryInterval`,
`CollectSpawnPercentInServerBeginning`, `CollectAwakeDelay`,
`CollectSpawnPercentForDelay`, `AuthenticPasswordLimit`,
`PasswordLengthMin`, `PasswordLengthMax`, `RevivalProductNo`,
`RescueCoolTime`, `FinalLevelUpCondition`, `MailRemainTime`,
`ResetAwakeningNeedExp`, `SuperSkillBaseRate`, `ExpiredTentCheckDay`, six
rate columns with `SiegeBonusDamageRate` fourth, `AttackToServantRate` and
`ReAwakeningItemKey`. The loader multiplies `InnRentalTime` by 60 and
stores it as an i64, which is why the file holds `216000` for the sheet's
`3600`. The client 1784 file matches the sheet for every named head field:
`3600` (times 60), `1`, `10`, `3200`, `2000`, `1500`, `30`, `10000`,
`60000`, `3`, `6`, `12`, `5017`, `1800000`, `"0"`, `864000`, `31000000`,
`7`, `500000`, `100000` and `44195`. The 28 bytes of `unknown_04` on
client 1784 are as long as the five i32 and the u64 the loader reads before
`InnRentalTime` (`BackAttackDamageRate` to `SpeedAttackDamageRate`, then
`ActionRestrictionRemainTick`), all `0` in the sheet; on client 3482 the
block is 36 bytes, so the head keeps them unknown. `percent_damage_pv_rate`
is the column `PersentDamegePvRate`.

The arena values are the `EtcOption` columns `PVEArenaLimitedQuestGroup`,
`PVEArenaLimitedQuestID`, `PVEArenaCanTeleportRegionKey` and
`PVEArenaRegionKey`, then the `BattleOption` columns
`PvpArenaReturnPosition`, `PvpArenaBattleTime`, `PlayGroundEnterPosition`,
`PvpArenaChampionPosition` and `PvpArenaChallengerPosition`. In the loaders
they are far apart; the file keeps them together.

## Notes

- `unknown_c5` is arrays of 1000 4-byte values: twelve on clients 3454 and
  3482, fourteen on clients 1784 to 2736 and twenty-six on client 3002. On
  client 3482 the first array is f32 `0`, then `5` 40 times, `10` 30 times
  and on up; the last holds `300000` 1000 times. `unknown_etc_option_00` is
  seven arrays of 100 i32 (`50000`, `90000`, `120000`, `150000`, then
  `200000` and on).
- Each layout gives its unknown runs the sizes of the client it was written
  from: Layout 8 client 3561, Layout 7 client 3537, Layout 6 client 3482, Layout 5 client 3454, Layout 4 client 3002,
  Layout 3 client 2736, Layout 2 client 2414 and Layout 1 client 1784. The
  last run changes size with most patches, so a layout fits few clients. A
  last run up to `table_start` instead walks the zero bytes of other
  clients' records: with it the doc check put clients 805 to 3454 in the
  newest layouts, whatever their head.
- The handler (`_bss/gameoption/`) shows one row per named head and run
  field, with the sheet each comes from, item names for item keys, the strings
  of the `*_ref` fields and the cheer buff keys, then one row per open
  contents group (see Contents Groups), then one row per string. Count
  fields, `unknown_*` fields, the contents group list and the rest of the
  record are only counted. It reads Layouts 1, 6, 7 and 8 up to the end of the Item Market run
  and Layouts 2 to 5 up to the end of the Movement Verify Option run.
- Nothing in the file names its layout, and a wrong one can walk to its end:
  Layout 7 walks clients 805 to 2970 and 3030 and gives wrong values. The handler
  takes a layout only when the values make sense (`checks.py`): `unknown_04`
  is all `0`, `inn_rental_time`, `re_awakening_item_key`, `mating_time` and
  four other fields are not `0`, flags are `0` or `1`, and floats have a
  plausible size. Each of the 415 test clients from 805 to 3537 passes under
  one layout at most. The clients that pass are 1474 to 1980, 2384 to 2794,
  2978 to 3021, 3037 to 3454, and 3464 and later.
- On clients 1985 to 2378, 3030 and 3458 only the head fits a layout. The
  handler shows the head and says where the walk stopped. On clients 805 to
  1466 and 2803 to 2970 the head does not fit either, and the handler shows
  an error.
- On client 3482, string `1` is `getLevel()<5`, the text of
  `EtcOption.TutorialCondition` (`tutorial_condition_ref`), and strings `18`
  and `19` are `checkPeriod(...)` conditions; the fields that point at them
  are in the unknown runs.

## Open Questions

### The Fields Client 3561 Added

A u32 `2000000` right before the Arena and a u64 `25000000` 24 bytes before the
string table. Client 3537 has neither. The u64 before the first one went from
`500000` to `1000000`.

### The Unknown Runs

`unknown_c5` and `unknown_etc_option_00` are arrays none of the loaders named
here fills (see Notes). Unknown Lists, first on client 3464, holds two lists of
the numbers `70` to `75` with the f32 `3` to `18`, the f32 `9`, `6`, `3`, `0`,
then `-3` and `0`. The Byte Int Pair list after the Guild Option run pairs
a number from `1` to `85` with `3`, `6` or `12`. `unknown_guild_option_04_53`
starts with a list of 11 i32 pairs (`1000000, 1000000` down to
`0, 300000`) and ends with 22 i32 where the `LocalizingOption` loader reads
its 22 experience and drop rate columns (`AquireItemDropRate` to
`TradingExpRateForQuest`): `1000000` 7 times, `0` 8 times and `1000000` 7
times on clients 1784 and 3482, where every sheet row holds `0`.
`unknown_localizing_option_00`,
`unknown_open_contents_group_key_hashes_00`, the bytes after the Inventory
Slots and `unknown_arena_00` hold the rest of the `LocalizingOption` and `EtcOption`
loaders and other blocks. On client 1784
the `EtcOption` values from `TPitemKey` (`16001`, just before the arena
values) back to `SpecialCharacterLevel` do not line up with the loader.

### The Key List

`unknown_arena_142` is a list of unique character keys, each with its own list
of u32. On client 3561, 211 of the 222 keys are `charactersimply.bss`
characters: classes (`1` Warrior, `4` Giant), mounts (`9113` Donkey) and
summons. What the numbers of each character mean is open. The u16 list that clients 3464 to 3483 hold after it
(`433` to `1103`) is gone on client 3537.

### The Four f32 After `dyeing_combine_item`

`unknown_f2`, `unknown_f6` and `unknown_fa` hold `-0.4`, `120` and `1.8` on
clients 1784 and 3482, and `unknown_fe` `100` on client 3482. The
`EtcOption` sheet's `CampBottomScale`, `CampSlopeLimit`, `CampAreaScale` and
`CampSlopeLimitRelieve` hold `-0.2`, `120`, `1.3` and `80`, which the loader
reads much later; only `120` matches.

### Fields Added After Client 1784

Client 3482 holds fields client 1784 does not have: `unknown_revive_costs_08`
(`300000000`, from client 2384 on; client 2378 does not have it),
`unknown_king_or_lord_tent_attack_percents_28` (`1`), `unknown_9e` and
`unknown_a2` (`1000000`, `500000`), `unknown_12c` and `unknown_130` (`5000`,
`2000000`) and `unknown_fe`. No column of the private server's sheets holds
these values next to the fields around them.

### The Unknown Fields Inside the Runs

`unknown_6c` and `unknown_70` sit where the `EtcOption` loader reads
`WorkingTrashExchangeKeyList` (a list of 12 keys in the sheet) and
`WeakenItemRateInSiege`; client 1784 holds 8 `0` bytes there, so the list's
form is open. `unknown_add_resist_values_20` to `_28` sit where the loader
reads only `DecreaseMaxEnduranceToUpgradeItem` (i16). In the Localizing
Option run, `unknown_37` sits where the loader reads `ContentsServiceType`
(an i32), `unknown_possible_classes_00` is a count of `0` where the sheet
has `PossibleSpecialCharacterClass` filled and `CustomizeOnlyClass` empty,
and `unknown_accessible_region_group_keys_7f` sits where the loader reads
`DeathPenaltyType` (an i32): the file has a u8 `1` there on client 1784 and
three on client 3537. `unknown_accessible_region_group_keys_b6` of Layout 1
sits where the loader reads `InstallableSiegeTentCount` and
`ConsumeGuildMoneyForGuildWarContinue`, both `0` on client 1784, so nothing
tells their widths.

### The Zero Blocks of the Head

`unknown_04`, `unknown_48`, `unknown_65` and `unknown_a9` sit where the
`BattleOption` loader reads columns that are `0` in the sheet, so no value
confirms them. `unknown_04` grows from 28 bytes (client 1784) to 36 (client
3482), so 8 bytes were inserted in it. `unknown_32` sits where the loader
reads `DecreaseDropRate`: on client 1784 a u64 `1` and a u32 `0`, which
reads as a counted list holding the sheet's one value `0`; on client 3482
it is 10 zero bytes, which a u64 count of `0` and two more bytes would
explain. On client 3482 `unknown_48` holds `1500000` and `100000`, where
client 1784 has zero bytes.

### The Two Open Lists of Client 3062

Client 3062 holds the contents group lists in `gameoption.bss` and in
`contentsgroupoptionstaticstatusmanager.bss`, with 57 groups open in only one
of them (see Contents Groups). Which list that client's
`ToClient_IsContentsGroupOpen` reads is open.

### `unknown_98`

A u64 `259200` between `mail_remain_time` and `reset_awakening_need_exp`,
from Layout 2 on. No `BattleOption` or `EtcOption` column holds that value;
`LocalizingOption.GuildWarRetryTime` does (`259200` on client 1784), which
the `LocalizingOption` run of client 1784 also holds.
