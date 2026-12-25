# `servantfantasymix.bss` Format

## Purpose

The horse pairs of the Mythical horse exchange: per pair a male and a
female horse character, how many horses the exchange makes, the Mythical
horse character it makes and the rate for that character. The exchange
window (`panel_dialog_servantexchange_fantasy_all_1.luac`, client 3482)
takes the two horses and calls `ToClient_fantasyMix(leftServantNo,
rightServantNo, ...)`; it is behind `_ContentsGroup_ServantFantasyMix`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `servantfantasymix.bss` | 360   | 17 Row  | 20        |
| 1      | 1433 to 3537   | `servantfantasymix.bss` | 258   | 17 Row  | 14        |

| Layout | File                    | Known          | Unknown    |
| ------ | ----------------------- | -------------- | ---------- |
| 2      | `servantfantasymix.bss` | 360 B (100.0%) | 0 B (0.0%) |
| 1      | `servantfantasymix.bss` | 258 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `77b4d185c421`  |
| 3537   | Layout 1 | `77b4d185c421`  |
| 3483   | Layout 1 | `77b4d185c421`  |
| 3482   | Layout 1 | `77b4d185c421`  |
| 3474   | Layout 1 | `77b4d185c421`  |
| 3473   | Layout 1 | `77b4d185c421`  |
| 3464   | Layout 1 | `77b4d185c421`  |
| 3458   | Layout 1 | `77b4d185c421`  |
| 3454   | Layout 1 | `77b4d185c421`  |
| 3444   | Layout 1 | `77b4d185c421`  |
| 3435   | Layout 1 | `77b4d185c421`  |
| 3426   | Layout 1 | `77b4d185c421`  |
| 3418   | Layout 1 | `77b4d185c421`  |
| 3412   | Layout 1 | `77b4d185c421`  |
| 3402   | Layout 1 | `77b4d185c421`  |
| 3396   | Layout 1 | `77b4d185c421`  |
| 3387   | Layout 1 | `77b4d185c421`  |
| 3381   | Layout 1 | `77b4d185c421`  |
| 3373   | Layout 1 | `77b4d185c421`  |
| 3364   | Layout 1 | `77b4d185c421`  |
| 3356   | Layout 1 | `77b4d185c421`  |
| 3349   | Layout 1 | `77b4d185c421`  |
| 3342   | Layout 1 | `77b4d185c421`  |
| 3335   | Layout 1 | `77b4d185c421`  |
| 3326   | Layout 1 | `77b4d185c421`  |
| 3321   | Layout 1 | `77b4d185c421`  |
| 3314   | Layout 1 | `77b4d185c421`  |
| 3303   | Layout 1 | `77b4d185c421`  |
| 3302   | Layout 1 | `77b4d185c421`  |
| 3293   | Layout 1 | `77b4d185c421`  |
| 3283   | Layout 1 | `77b4d185c421`  |
| 3275   | Layout 1 | `77b4d185c421`  |
| 3267   | Layout 1 | `77b4d185c421`  |
| 3258   | Layout 1 | `77b4d185c421`  |
| 3251   | Layout 1 | `77b4d185c421`  |
| 3242   | Layout 1 | `77b4d185c421`  |
| 3235   | Layout 1 | `77b4d185c421`  |
| 3229   | Layout 1 | `77b4d185c421`  |
| 3212   | Layout 1 | `77b4d185c421`  |
| 3203   | Layout 1 | `77b4d185c421`  |
| 3193   | Layout 1 | `77b4d185c421`  |
| 3186   | Layout 1 | `77b4d185c421`  |
| 3177   | Layout 1 | `77b4d185c421`  |
| 3169   | Layout 1 | `77b4d185c421`  |
| 3158   | Layout 1 | `77b4d185c421`  |
| 3151   | Layout 1 | `77b4d185c421`  |
| 3144   | Layout 1 | `77b4d185c421`  |
| 3133   | Layout 1 | `77b4d185c421`  |
| 3125   | Layout 1 | `77b4d185c421`  |
| 3118   | Layout 1 | `77b4d185c421`  |
| 3111   | Layout 1 | `77b4d185c421`  |
| 3103   | Layout 1 | `77b4d185c421`  |
| 3095   | Layout 1 | `77b4d185c421`  |
| 3086   | Layout 1 | `77b4d185c421`  |
| 3072   | Layout 1 | `77b4d185c421`  |
| 3062   | Layout 1 | `77b4d185c421`  |
| 3052   | Layout 1 | `77b4d185c421`  |
| 3045   | Layout 1 | `77b4d185c421`  |
| 3037   | Layout 1 | `77b4d185c421`  |
| 3030   | Layout 1 | `77b4d185c421`  |
| 3021   | Layout 1 | `77b4d185c421`  |
| 3012   | Layout 1 | `77b4d185c421`  |
| 3002   | Layout 1 | `77b4d185c421`  |
| 2995   | Layout 1 | `77b4d185c421`  |
| 2987   | Layout 1 | `77b4d185c421`  |
| 2978   | Layout 1 | `77b4d185c421`  |
| 2970   | Layout 1 | `77b4d185c421`  |
| 2959   | Layout 1 | `77b4d185c421`  |
| 2951   | Layout 1 | `77b4d185c421`  |
| 2942   | Layout 1 | `77b4d185c421`  |
| 2935   | Layout 1 | `77b4d185c421`  |
| 2932   | Layout 1 | `77b4d185c421`  |
| 2923   | Layout 1 | `77b4d185c421`  |
| 2919   | Layout 1 | `77b4d185c421`  |
| 2907   | Layout 1 | `77b4d185c421`  |
| 2900   | Layout 1 | `77b4d185c421`  |
| 2891   | Layout 1 | `77b4d185c421`  |
| 2882   | Layout 1 | `77b4d185c421`  |
| 2872   | Layout 1 | `77b4d185c421`  |
| 2863   | Layout 1 | `77b4d185c421`  |
| 2855   | Layout 1 | `77b4d185c421`  |
| 2849   | Layout 1 | `77b4d185c421`  |
| 2844   | Layout 1 | `77b4d185c421`  |
| 2834   | Layout 1 | `77b4d185c421`  |
| 2825   | Layout 1 | `77b4d185c421`  |
| 2819   | Layout 1 | `77b4d185c421`  |
| 2811   | Layout 1 | `77b4d185c421`  |
| 2803   | Layout 1 | `77b4d185c421`  |
| 2794   | Layout 1 | `77b4d185c421`  |
| 2783   | Layout 1 | `77b4d185c421`  |
| 2774   | Layout 1 | `77b4d185c421`  |
| 2765   | Layout 1 | `77b4d185c421`  |
| 2756   | Layout 1 | `77b4d185c421`  |
| 2750   | Layout 1 | `77b4d185c421`  |
| 2743   | Layout 1 | `77b4d185c421`  |
| 2736   | Layout 1 | `77b4d185c421`  |
| 2726   | Layout 1 | `77b4d185c421`  |
| 2717   | Layout 1 | `77b4d185c421`  |
| 2709   | Layout 1 | `77b4d185c421`  |
| 2703   | Layout 1 | `77b4d185c421`  |
| 2695   | Layout 1 | `77b4d185c421`  |
| 2684   | Layout 1 | `77b4d185c421`  |
| 2672   | Layout 1 | `77b4d185c421`  |
| 2665   | Layout 1 | `77b4d185c421`  |
| 2657   | Layout 1 | `77b4d185c421`  |
| 2649   | Layout 1 | `77b4d185c421`  |
| 2644   | Layout 1 | `77b4d185c421`  |
| 2637   | Layout 1 | `77b4d185c421`  |
| 2629   | Layout 1 | `77b4d185c421`  |
| 2619   | Layout 1 | `77b4d185c421`  |
| 2612   | Layout 1 | `77b4d185c421`  |
| 2606   | Layout 1 | `77b4d185c421`  |
| 2602   | Layout 1 | `77b4d185c421`  |
| 2601   | Layout 1 | `77b4d185c421`  |
| 2592   | Layout 1 | `77b4d185c421`  |
| 2583   | Layout 1 | `77b4d185c421`  |
| 2575   | Layout 1 | `77b4d185c421`  |
| 2567   | Layout 1 | `77b4d185c421`  |
| 2560   | Layout 1 | `77b4d185c421`  |
| 2553   | Layout 1 | `77b4d185c421`  |
| 2545   | Layout 1 | `77b4d185c421`  |
| 2538   | Layout 1 | `77b4d185c421`  |
| 2529   | Layout 1 | `77b4d185c421`  |
| 2519   | Layout 1 | `77b4d185c421`  |
| 2513   | Layout 1 | `77b4d185c421`  |
| 2510   | Layout 1 | `77b4d185c421`  |
| 2507   | Layout 1 | `77b4d185c421`  |
| 2503   | Layout 1 | `77b4d185c421`  |
| 2498   | Layout 1 | `77b4d185c421`  |
| 2492   | Layout 1 | `77b4d185c421`  |
| 2487   | Layout 1 | `77b4d185c421`  |
| 2480   | Layout 1 | `77b4d185c421`  |
| 2474   | Layout 1 | `77b4d185c421`  |
| 2468   | Layout 1 | `77b4d185c421`  |
| 2460   | Layout 1 | `77b4d185c421`  |
| 2453   | Layout 1 | `77b4d185c421`  |
| 2444   | Layout 1 | `77b4d185c421`  |
| 2438   | Layout 1 | `77b4d185c421`  |
| 2434   | Layout 1 | `77b4d185c421`  |
| 2429   | Layout 1 | `77b4d185c421`  |
| 2421   | Layout 1 | `77b4d185c421`  |
| 2414   | Layout 1 | `77b4d185c421`  |
| 2407   | Layout 1 | `77b4d185c421`  |
| 2401   | Layout 1 | `77b4d185c421`  |
| 2397   | Layout 1 | `77b4d185c421`  |
| 2393   | Layout 1 | `77b4d185c421`  |
| 2384   | Layout 1 | `77b4d185c421`  |
| 2378   | Layout 1 | `77b4d185c421`  |
| 2372   | Layout 1 | `77b4d185c421`  |
| 2358   | Layout 1 | `77b4d185c421`  |
| 2352   | Layout 1 | `77b4d185c421`  |
| 2347   | Layout 1 | `77b4d185c421`  |
| 2343   | Layout 1 | `77b4d185c421`  |
| 2335   | Layout 1 | `77b4d185c421`  |
| 2327   | Layout 1 | `77b4d185c421`  |
| 2324   | Layout 1 | `77b4d185c421`  |
| 2319   | Layout 1 | `77b4d185c421`  |
| 2313   | Layout 1 | `77b4d185c421`  |
| 2308   | Layout 1 | `77b4d185c421`  |
| 2302   | Layout 1 | `77b4d185c421`  |
| 2295   | Layout 1 | `77b4d185c421`  |
| 2290   | Layout 1 | `77b4d185c421`  |
| 2284   | Layout 1 | `77b4d185c421`  |
| 2276   | Layout 1 | `77b4d185c421`  |
| 2269   | Layout 1 | `77b4d185c421`  |
| 2259   | Layout 1 | `77b4d185c421`  |
| 2250   | Layout 1 | `77b4d185c421`  |
| 2243   | Layout 1 | `77b4d185c421`  |
| 2235   | Layout 1 | `77b4d185c421`  |
| 2229   | Layout 1 | `77b4d185c421`  |
| 2224   | Layout 1 | `77b4d185c421`  |
| 2218   | Layout 1 | `77b4d185c421`  |
| 2215   | Layout 1 | `77b4d185c421`  |
| 2207   | Layout 1 | `77b4d185c421`  |
| 2203   | Layout 1 | `77b4d185c421`  |
| 2196   | Layout 1 | `77b4d185c421`  |
| 2192   | Layout 1 | `77b4d185c421`  |
| 2189   | Layout 1 | `77b4d185c421`  |
| 2183   | Layout 1 | `77b4d185c421`  |
| 2179   | Layout 1 | `77b4d185c421`  |
| 2171   | Layout 1 | `77b4d185c421`  |
| 2163   | Layout 1 | `77b4d185c421`  |
| 2156   | Layout 1 | `77b4d185c421`  |
| 2151   | Layout 1 | `77b4d185c421`  |
| 2147   | Layout 1 | `77b4d185c421`  |
| 2142   | Layout 1 | `77b4d185c421`  |
| 2138   | Layout 1 | `77b4d185c421`  |
| 2134   | Layout 1 | `77b4d185c421`  |
| 2130   | Layout 1 | `77b4d185c421`  |
| 2122   | Layout 1 | `77b4d185c421`  |
| 2107   | Layout 1 | `77b4d185c421`  |
| 2098   | Layout 1 | `77b4d185c421`  |
| 2089   | Layout 1 | `77b4d185c421`  |
| 2081   | Layout 1 | `77b4d185c421`  |
| 2073   | Layout 1 | `77b4d185c421`  |
| 2067   | Layout 1 | `77b4d185c421`  |
| 2063   | Layout 1 | `77b4d185c421`  |
| 2059   | Layout 1 | `77b4d185c421`  |
| 2052   | Layout 1 | `77b4d185c421`  |
| 2044   | Layout 1 | `77b4d185c421`  |
| 2039   | Layout 1 | `77b4d185c421`  |
| 2032   | Layout 1 | `77b4d185c421`  |
| 2025   | Layout 1 | `77b4d185c421`  |
| 2011   | Layout 1 | `77b4d185c421`  |
| 2005   | Layout 1 | `77b4d185c421`  |
| 2000   | Layout 1 | `77b4d185c421`  |
| 1996   | Layout 1 | `77b4d185c421`  |
| 1991   | Layout 1 | `77b4d185c421`  |
| 1985   | Layout 1 | `77b4d185c421`  |
| 1980   | Layout 1 | `77b4d185c421`  |
| 1969   | Layout 1 | `77b4d185c421`  |
| 1964   | Layout 1 | `77b4d185c421`  |
| 1958   | Layout 1 | `77b4d185c421`  |
| 1950   | Layout 1 | `77b4d185c421`  |
| 1945   | Layout 1 | `77b4d185c421`  |
| 1937   | Layout 1 | `77b4d185c421`  |
| 1933   | Layout 1 | `77b4d185c421`  |
| 1927   | Layout 1 | `77b4d185c421`  |
| 1921   | Layout 1 | `77b4d185c421`  |
| 1914   | Layout 1 | `77b4d185c421`  |
| 1908   | Layout 1 | `77b4d185c421`  |
| 1897   | Layout 1 | `77b4d185c421`  |
| 1892   | Layout 1 | `77b4d185c421`  |
| 1886   | Layout 1 | `77b4d185c421`  |
| 1881   | Layout 1 | `77b4d185c421`  |
| 1871   | Layout 1 | `77b4d185c421`  |
| 1866   | Layout 1 | `77b4d185c421`  |
| 1862   | Layout 1 | `77b4d185c421`  |
| 1854   | Layout 1 | `77b4d185c421`  |
| 1846   | Layout 1 | `77b4d185c421`  |
| 1838   | Layout 1 | `77b4d185c421`  |
| 1832   | Layout 1 | `77b4d185c421`  |
| 1826   | Layout 1 | `77b4d185c421`  |
| 1822   | Layout 1 | `77b4d185c421`  |
| 1818   | Layout 1 | `77b4d185c421`  |
| 1804   | Layout 1 | `77b4d185c421`  |
| 1794   | Layout 1 | `77b4d185c421`  |
| 1790   | Layout 1 | `77b4d185c421`  |
| 1784   | Layout 1 | `77b4d185c421`  |
| 1774   | Layout 1 | `77b4d185c421`  |
| 1771   | Layout 1 | `77b4d185c421`  |
| 1762   | Layout 1 | `77b4d185c421`  |
| 1759   | Layout 1 | `77b4d185c421`  |
| 1754   | Layout 1 | `77b4d185c421`  |
| 1749   | Layout 1 | `77b4d185c421`  |
| 1743   | Layout 1 | `77b4d185c421`  |
| 1737   | Layout 1 | `77b4d185c421`  |
| 1731   | Layout 1 | `77b4d185c421`  |
| 1725   | Layout 1 | `77b4d185c421`  |
| 1717   | Layout 1 | `77b4d185c421`  |
| 1710   | Layout 1 | `77b4d185c421`  |
| 1704   | Layout 1 | `77b4d185c421`  |
| 1698   | Layout 1 | `77b4d185c421`  |
| 1690   | Layout 1 | `77b4d185c421`  |
| 1685   | Layout 1 | `77b4d185c421`  |
| 1680   | Layout 1 | `77b4d185c421`  |
| 1674   | Layout 1 | `77b4d185c421`  |
| 1668   | Layout 1 | `77b4d185c421`  |
| 1659   | Layout 1 | `77b4d185c421`  |
| 1649   | Layout 1 | `77b4d185c421`  |
| 1642   | Layout 1 | `77b4d185c421`  |
| 1636   | Layout 1 | `77b4d185c421`  |
| 1628   | Layout 1 | `77b4d185c421`  |
| 1622   | Layout 1 | `77b4d185c421`  |
| 1614   | Layout 1 | `77b4d185c421`  |
| 1608   | Layout 1 | `77b4d185c421`  |
| 1602   | Layout 1 | `77b4d185c421`  |
| 1598   | Layout 1 | `77b4d185c421`  |
| 1594   | Layout 1 | `77b4d185c421`  |
| 1590   | Layout 1 | `77b4d185c421`  |
| 1587   | Layout 1 | `77b4d185c421`  |
| 1584   | Layout 1 | `77b4d185c421`  |
| 1579   | Layout 1 | `77b4d185c421`  |
| 1572   | Layout 1 | `77b4d185c421`  |
| 1565   | Layout 1 | `77b4d185c421`  |
| 1559   | Layout 1 | `77b4d185c421`  |
| 1554   | Layout 1 | `77b4d185c421`  |
| 1547   | Layout 1 | `77b4d185c421`  |
| 1537   | Layout 1 | `77b4d185c421`  |
| 1529   | Layout 1 | `77b4d185c421`  |
| 1524   | Layout 1 | `77b4d185c421`  |
| 1519   | Layout 1 | `77b4d185c421`  |
| 1509   | Layout 1 | `77b4d185c421`  |
| 1506   | Layout 1 | `77b4d185c421`  |
| 1504   | Layout 1 | `77b4d185c421`  |
| 1500   | Layout 1 | `77b4d185c421`  |
| 1493   | Layout 1 | `77b4d185c421`  |
| 1489   | Layout 1 | `77b4d185c421`  |
| 1485   | Layout 1 | `77b4d185c421`  |
| 1481   | Layout 1 | `77b4d185c421`  |
| 1474   | Layout 1 | `77b4d185c421`  |
| 1466   | Layout 1 | `77b4d185c421`  |
| 1462   | Layout 1 | `77b4d185c421`  |
| 1459   | Layout 1 | `77b4d185c421`  |
| 1453   | Layout 1 | `77b4d185c421`  |
| 1450   | Layout 1 | `77b4d185c421`  |
| 1445   | Layout 1 | `77b4d185c421`  |
| 1439   | Layout 1 | `77b4d185c421`  |
| 1433   | Layout 1 | `77b4d185c421`  |
| 1430   | No file  | `77b4d185c421`  |
| 1426   | No file  | `77b4d185c421`  |
| 1421   | No file  | `77b4d185c421`  |
| 1417   | No file  | `77b4d185c421`  |
| 1416   | No file  | `77b4d185c421`  |
| 1409   | No file  | `77b4d185c421`  |
| 1405   | No file  | `77b4d185c421`  |
| 1401   | No file  | `77b4d185c421`  |
| 1396   | No file  | `77b4d185c421`  |
| 1391   | No file  | `77b4d185c421`  |
| 1390   | No file  | `77b4d185c421`  |
| 1386   | No file  | `77b4d185c421`  |
| 1381   | No file  | `77b4d185c421`  |
| 1379   | No file  | `77b4d185c421`  |
| 1372   | No file  | `77b4d185c421`  |
| 1366   | No file  | `77b4d185c421`  |
| 1364   | No file  | `77b4d185c421`  |
| 1363   | No file  | `77b4d185c421`  |
| 1360   | No file  | `77b4d185c421`  |
| 1358   | No file  | `77b4d185c421`  |
| 1355   | No file  | `77b4d185c421`  |
| 1351   | No file  | `77b4d185c421`  |
| 1348   | No file  | `77b4d185c421`  |
| 1346   | No file  | `77b4d185c421`  |
| 1341   | No file  | `77b4d185c421`  |
| 1340   | No file  | `77b4d185c421`  |
| 1338   | No file  | `77b4d185c421`  |
| 1335   | No file  | `77b4d185c421`  |
| 1333   | No file  | `77b4d185c421`  |
| 1329   | No file  | `77b4d185c421`  |
| 1327   | No file  | `77b4d185c421`  |
| 1324   | No file  | `77b4d185c421`  |
| 1321   | No file  | `77b4d185c421`  |
| 1319   | No file  | `77b4d185c421`  |
| 1318   | No file  | `77b4d185c421`  |
| 1316   | No file  | `77b4d185c421`  |
| 1313   | No file  | `77b4d185c421`  |
| 1311   | No file  | `77b4d185c421`  |
| 1309   | No file  | `77b4d185c421`  |
| 1304   | No file  | `77b4d185c421`  |
| 1292   | No file  | `77b4d185c421`  |
| 1286   | No file  | `77b4d185c421`  |
| 1280   | No file  | `77b4d185c421`  |
| 1276   | No file  | `77b4d185c421`  |
| 1267   | No file  | `77b4d185c421`  |
| 1261   | No file  | `77b4d185c421`  |
| 1256   | No file  | `77b4d185c421`  |
| 1250   | No file  | `77b4d185c421`  |
| 1246   | No file  | `77b4d185c421`  |
| 1239   | No file  | `77b4d185c421`  |
| 1230   | No file  | `77b4d185c421`  |
| 1226   | No file  | `77b4d185c421`  |
| 1220   | No file  | `77b4d185c421`  |
| 1217   | No file  | `77b4d185c421`  |
| 1211   | No file  | `77b4d185c421`  |
| 1210   | No file  | `77b4d185c421`  |
| 1208   | No file  | `77b4d185c421`  |
| 1203   | No file  | `77b4d185c421`  |
| 1197   | No file  | `77b4d185c421`  |
| 1194   | No file  | `77b4d185c421`  |
| 1192   | No file  | `77b4d185c421`  |
| 1187   | No file  | `77b4d185c421`  |
| 1183   | No file  | `77b4d185c421`  |
| 1177   | No file  | `77b4d185c421`  |
| 1173   | No file  | `77b4d185c421`  |
| 1167   | No file  | `77b4d185c421`  |
| 1164   | No file  | `77b4d185c421`  |
| 1156   | No file  | `77b4d185c421`  |
| 1149   | No file  | `77b4d185c421`  |
| 1144   | No file  | `77b4d185c421`  |
| 1137   | No file  | `77b4d185c421`  |
| 1132   | No file  | `77b4d185c421`  |
| 1127   | No file  | `77b4d185c421`  |
| 1122   | No file  | `77b4d185c421`  |
| 1118   | No file  | `77b4d185c421`  |
| 1114   | No file  | `77b4d185c421`  |
| 1109   | No file  | `77b4d185c421`  |
| 1102   | No file  | `77b4d185c421`  |
| 1096   | No file  | `77b4d185c421`  |
| 1088   | No file  | `77b4d185c421`  |
| 1081   | No file  | `77b4d185c421`  |
| 1076   | No file  | `77b4d185c421`  |
| 1069   | No file  | `77b4d185c421`  |
| 1064   | No file  | `77b4d185c421`  |
| 1058   | No file  | `77b4d185c421`  |
| 1051   | No file  | `77b4d185c421`  |
| 1044   | No file  | `77b4d185c421`  |
| 1036   | No file  | `77b4d185c421`  |
| 1026   | No file  | `77b4d185c421`  |
| 1016   | No file  | `77b4d185c421`  |
| 1009   | No file  | `77b4d185c421`  |
| 1005   | No file  | `77b4d185c421`  |
| 1000   | No file  | `77b4d185c421`  |
| 998    | No file  | `77b4d185c421`  |
| 990    | No file  | `77b4d185c421`  |
| 979    | No file  | `77b4d185c421`  |
| 972    | No file  | `77b4d185c421`  |
| 963    | No file  | `77b4d185c421`  |
| 955    | No file  | `77b4d185c421`  |
| 946    | No file  | `77b4d185c421`  |
| 938    | No file  | `77b4d185c421`  |
| 927    | No file  | `77b4d185c421`  |
| 911    | No file  | `77b4d185c421`  |
| 904    | No file  | `77b4d185c421`  |
| 899    | No file  | `77b4d185c421`  |
| 894    | No file  | `77b4d185c421`  |
| 885    | No file  | `77b4d185c421`  |
| 879    | No file  | `77b4d185c421`  |
| 872    | No file  | `77b4d185c421`  |
| 864    | No file  | `77b4d185c421`  |
| 855    | No file  | `77b4d185c421`  |
| 853    | No file  | `77b4d185c421`  |
| 845    | No file  | `77b4d185c421`  |
| 837    | No file  | `77b4d185c421`  |
| 829    | No file  | `77b4d185c421`  |
| 822    | No file  | `77b4d185c421`  |
| 814    | No file  | `77b4d185c421`  |
| 805    | No file  | `77b4d185c421`  |
| 794    | No file  | `77b4d185c421`  |
| 787    | No file  | `77b4d185c421`  |
| 780    | No file  | `77b4d185c421`  |
| 771    | No file  | `77b4d185c421`  |
| 760    | No file  | `77b4d185c421`  |
| 748    | No file  | `77b4d185c421`  |
| 741    | No file  | `77b4d185c421`  |
| 736    | No file  | `77b4d185c421`  |
| 731    | No file  | `77b4d185c421`  |
| 723    | No file  | `77b4d185c421`  |
| 711    | No file  | `77b4d185c421`  |
| 707    | No file  | `77b4d185c421`  |
| 697    | No file  | `77b4d185c421`  |
| 689    | No file  | `77b4d185c421`  |
| 683    | No file  | `77b4d185c421`  |
| 678    | No file  | `77b4d185c421`  |
| 670    | No file  | `77b4d185c421`  |
| 661    | No file  | `77b4d185c421`  |
| 656    | No file  | `77b4d185c421`  |
| 652    | No file  | `77b4d185c421`  |
| 643    | No file  | `77b4d185c421`  |
| 637    | No file  | `77b4d185c421`  |
| 630    | No file  | `77b4d185c421`  |
| 627    | No file  | `77b4d185c421`  |
| 621    | No file  | `77b4d185c421`  |
| 617    | No file  | `77b4d185c421`  |
| 615    | No file  | `77b4d185c421`  |
| 606    | No file  | `77b4d185c421`  |
| 599    | No file  | `77b4d185c421`  |
| 592    | No file  | `77b4d185c421`  |
| 586    | No file  | `77b4d185c421`  |
| 577    | No file  | `77b4d185c421`  |
| 569    | No file  | `77b4d185c421`  |
| 561    | No file  | `77b4d185c421`  |
| 554    | No file  | `77b4d185c421`  |
| 542    | No file  | `77b4d185c421`  |
| 532    | No file  | `77b4d185c421`  |
| 531    | No file  | `77b4d185c421`  |
| 526    | No file  | `77b4d185c421`  |
| 521    | No file  | `77b4d185c421`  |
| 517    | No file  | `77b4d185c421`  |
| 510    | No file  | `77b4d185c421`  |
| 508    | No file  | `77b4d185c421`  |
| 504    | No file  | `77b4d185c421`  |
| 497    | No file  | `77b4d185c421`  |
| 491    | No file  | `77b4d185c421`  |
| 485    | No file  | `77b4d185c421`  |
| 478    | No file  | `77b4d185c421`  |
| 472    | No file  | `77b4d185c421`  |
| 466    | No file  | `77b4d185c421`  |
| 457    | No file  | `77b4d185c421`  |
| 452    | No file  | `77b4d185c421`  |
| 449    | No file  | `77b4d185c421`  |
| 435    | No file  | `77b4d185c421`  |

<!-- versions:end -->

## Companion Files

None. The handler names each character with LOC type 6 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys `male_character_key`,
`female_character_key` and `upgrade_character_key` to u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of pairs                               |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (20 bytes)

| Offset  | Type | Field                  | Notes                                                       |
| ------- | ---- | ---------------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | male_character_key     | Male horse character; LOC type 6 names it                   |
| `+0x04` | u32  | female_character_key   | Female horse character                                      |
| `+0x08` | u32  | result_character_count | Number of Mythical horses the exchange makes; `1` on every row (clients 1784 and 3482) |
| `+0x0C` | u32  | upgrade_character_key  | Mythical horse character the exchange makes                 |
| `+0x10` | u32  | upgrade_rate           | Rate of `upgrade_character_key`, per million; `1000000` on every row (clients 1784 and 3482) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`male_character_key`, `female_character_key` and `upgrade_character_key` are
u16.

### Row (14 bytes)

| Offset  | Type | Field                  | Notes                                                       |
| ------- | ---- | ---------------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | male_character_key | |
| `+0x02` | u16  | female_character_key | |
| `+0x04` | u32  | result_character_count | |
| `+0x08` | u16  | upgrade_character_key | |
| `+0x0A` | u32  | upgrade_rate | |

## Pairs

Client 1784 has one row, `9989` Arduanatt with `9889` Arduanatt to
`31539` Mythical Arduanatt. On client 3482 the 17 rows pair every male
with every female character of one breed:

| Breed     | Male characters         | Female characters       | `upgrade_character_key`   |
| --------- | ----------------------- | ----------------------- | ------------------------- |
| Arduanatt | `9989`, `31583`, `31632` | `9889`, `31580`, `31631` | `31539` Mythical Arduanatt |
| Diné      | `9988`, `31582`          | `9888`, `31579`          | `31557` Mythical Diné      |
| Doom      | `9987`, `31581`          | `9887`, `31578`          | `31575` Mythical Doom      |

That is 9 Arduanatt rows and 4 rows each for Diné and Doom. The exchange
window draws the left horse's portrait for the same male keys (`9989`,
`31583` and `31632` the Arduanatt image).

## Field Names

The names follow the `ServantFantasy_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784, also in that server's
`datasheet_servantdatatable.xlsm`: columns `MaleCharacterKey`,
`FemaleCharacterKey`, `ResultCharacterCount`, `UpgradeCharacterKey` and
`UpgradeRate`, one row (`9989`, `9889`, `1`, `31539`, `1000000`). It
matches the client 1784 file's row value for value (1 of 1). The xlsm
notes `ResultCharacterCount` as "환상마 업그레이드 성공 시 나올 환상마
캐릭터키 개수 설정" (how many Mythical horse character keys a successful
upgrade gives), `UpgradeCharacterKey` as "업그레이드 시 캐릭터키 종류" (the
character key of the upgrade) and `UpgradeRate` as "업그레이드 시 나올
캐릭터키 확률" (the chance of that character key). Its two `#` columns hold
the Korean names (`아두아나트`) and are not compiled.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/servant_tables.py`: each
  character key next to its LOC name, the rate as a percentage.
- The exchange's success rate is not in this file: the window reads
  `ToClient_getFantasyMixMaxRate()`, `ToClient_getFantasyMixStackCount()`
  and `ToClient_getFantasyMixNeedItem()`.
