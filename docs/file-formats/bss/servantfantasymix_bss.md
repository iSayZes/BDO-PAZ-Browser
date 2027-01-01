# `servantfantasymix.bss` Format

## Purpose

The horse pairs of the Mythical horse exchange: per pair a male and a
female horse character, the item the exchange costs, how many horses it
makes, the Mythical horse character it makes and the rate for that
character. After the pairs comes the portrait the exchange window draws for
each horse character. The window
(`panel_dialog_servantexchange_fantasy_all_1.luac`, clients 3482 and 3569)
takes the two horses and calls `ToClient_fantasyMix(leftServantNo,
rightServantNo, ...)`; it is behind `_ContentsGroup_ServantFantasyMix`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records             | Row bytes |
| ------ | -------------- | ----------------------- | ----- | ------------------- | --------- |
| 3      | 3569 and later | `servantfantasymix.bss` | 927   | 17 Row, 14 Portrait | 32        |
| 2      | 3561           | `servantfantasymix.bss` | 360   | 17 Row              | 20        |
| 1      | 1433 to 3537   | `servantfantasymix.bss` | 258   | 17 Row              | 14        |

| Layout | File                    | Known          | Unknown    |
| ------ | ----------------------- | -------------- | ---------- |
| 3      | `servantfantasymix.bss` | 927 B (100.0%) | 0 B (0.0%) |
| 2      | `servantfantasymix.bss` | 360 B (100.0%) | 0 B (0.0%) |
| 1      | `servantfantasymix.bss` | 258 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `47fe606afe44`  |
| 3561   | Layout 2 | `47fe606afe44`  |
| 3537   | Layout 1 | `47fe606afe44`  |
| 3483   | Layout 1 | `47fe606afe44`  |
| 3482   | Layout 1 | `47fe606afe44`  |
| 3474   | Layout 1 | `47fe606afe44`  |
| 3473   | Layout 1 | `47fe606afe44`  |
| 3464   | Layout 1 | `47fe606afe44`  |
| 3458   | Layout 1 | `47fe606afe44`  |
| 3454   | Layout 1 | `47fe606afe44`  |
| 3444   | Layout 1 | `47fe606afe44`  |
| 3435   | Layout 1 | `47fe606afe44`  |
| 3426   | Layout 1 | `47fe606afe44`  |
| 3418   | Layout 1 | `47fe606afe44`  |
| 3412   | Layout 1 | `47fe606afe44`  |
| 3402   | Layout 1 | `47fe606afe44`  |
| 3396   | Layout 1 | `47fe606afe44`  |
| 3387   | Layout 1 | `47fe606afe44`  |
| 3381   | Layout 1 | `47fe606afe44`  |
| 3373   | Layout 1 | `47fe606afe44`  |
| 3364   | Layout 1 | `47fe606afe44`  |
| 3356   | Layout 1 | `47fe606afe44`  |
| 3349   | Layout 1 | `47fe606afe44`  |
| 3342   | Layout 1 | `47fe606afe44`  |
| 3335   | Layout 1 | `47fe606afe44`  |
| 3326   | Layout 1 | `47fe606afe44`  |
| 3321   | Layout 1 | `47fe606afe44`  |
| 3314   | Layout 1 | `47fe606afe44`  |
| 3303   | Layout 1 | `47fe606afe44`  |
| 3302   | Layout 1 | `47fe606afe44`  |
| 3293   | Layout 1 | `47fe606afe44`  |
| 3283   | Layout 1 | `47fe606afe44`  |
| 3275   | Layout 1 | `47fe606afe44`  |
| 3267   | Layout 1 | `47fe606afe44`  |
| 3258   | Layout 1 | `47fe606afe44`  |
| 3251   | Layout 1 | `47fe606afe44`  |
| 3242   | Layout 1 | `47fe606afe44`  |
| 3235   | Layout 1 | `47fe606afe44`  |
| 3229   | Layout 1 | `47fe606afe44`  |
| 3212   | Layout 1 | `47fe606afe44`  |
| 3203   | Layout 1 | `47fe606afe44`  |
| 3193   | Layout 1 | `47fe606afe44`  |
| 3186   | Layout 1 | `47fe606afe44`  |
| 3177   | Layout 1 | `47fe606afe44`  |
| 3169   | Layout 1 | `47fe606afe44`  |
| 3158   | Layout 1 | `47fe606afe44`  |
| 3151   | Layout 1 | `47fe606afe44`  |
| 3144   | Layout 1 | `47fe606afe44`  |
| 3133   | Layout 1 | `47fe606afe44`  |
| 3125   | Layout 1 | `47fe606afe44`  |
| 3118   | Layout 1 | `47fe606afe44`  |
| 3111   | Layout 1 | `47fe606afe44`  |
| 3103   | Layout 1 | `47fe606afe44`  |
| 3095   | Layout 1 | `47fe606afe44`  |
| 3086   | Layout 1 | `47fe606afe44`  |
| 3072   | Layout 1 | `47fe606afe44`  |
| 3062   | Layout 1 | `47fe606afe44`  |
| 3052   | Layout 1 | `47fe606afe44`  |
| 3045   | Layout 1 | `47fe606afe44`  |
| 3037   | Layout 1 | `47fe606afe44`  |
| 3030   | Layout 1 | `47fe606afe44`  |
| 3021   | Layout 1 | `47fe606afe44`  |
| 3012   | Layout 1 | `47fe606afe44`  |
| 3002   | Layout 1 | `47fe606afe44`  |
| 2995   | Layout 1 | `47fe606afe44`  |
| 2987   | Layout 1 | `47fe606afe44`  |
| 2978   | Layout 1 | `47fe606afe44`  |
| 2970   | Layout 1 | `47fe606afe44`  |
| 2959   | Layout 1 | `47fe606afe44`  |
| 2951   | Layout 1 | `47fe606afe44`  |
| 2942   | Layout 1 | `47fe606afe44`  |
| 2935   | Layout 1 | `47fe606afe44`  |
| 2932   | Layout 1 | `47fe606afe44`  |
| 2923   | Layout 1 | `47fe606afe44`  |
| 2919   | Layout 1 | `47fe606afe44`  |
| 2907   | Layout 1 | `47fe606afe44`  |
| 2900   | Layout 1 | `47fe606afe44`  |
| 2891   | Layout 1 | `47fe606afe44`  |
| 2882   | Layout 1 | `47fe606afe44`  |
| 2872   | Layout 1 | `47fe606afe44`  |
| 2863   | Layout 1 | `47fe606afe44`  |
| 2855   | Layout 1 | `47fe606afe44`  |
| 2849   | Layout 1 | `47fe606afe44`  |
| 2844   | Layout 1 | `47fe606afe44`  |
| 2834   | Layout 1 | `47fe606afe44`  |
| 2825   | Layout 1 | `47fe606afe44`  |
| 2819   | Layout 1 | `47fe606afe44`  |
| 2811   | Layout 1 | `47fe606afe44`  |
| 2803   | Layout 1 | `47fe606afe44`  |
| 2794   | Layout 1 | `47fe606afe44`  |
| 2783   | Layout 1 | `47fe606afe44`  |
| 2774   | Layout 1 | `47fe606afe44`  |
| 2765   | Layout 1 | `47fe606afe44`  |
| 2756   | Layout 1 | `47fe606afe44`  |
| 2750   | Layout 1 | `47fe606afe44`  |
| 2743   | Layout 1 | `47fe606afe44`  |
| 2736   | Layout 1 | `47fe606afe44`  |
| 2726   | Layout 1 | `47fe606afe44`  |
| 2717   | Layout 1 | `47fe606afe44`  |
| 2709   | Layout 1 | `47fe606afe44`  |
| 2703   | Layout 1 | `47fe606afe44`  |
| 2695   | Layout 1 | `47fe606afe44`  |
| 2684   | Layout 1 | `47fe606afe44`  |
| 2672   | Layout 1 | `47fe606afe44`  |
| 2665   | Layout 1 | `47fe606afe44`  |
| 2657   | Layout 1 | `47fe606afe44`  |
| 2649   | Layout 1 | `47fe606afe44`  |
| 2644   | Layout 1 | `47fe606afe44`  |
| 2637   | Layout 1 | `47fe606afe44`  |
| 2629   | Layout 1 | `47fe606afe44`  |
| 2619   | Layout 1 | `47fe606afe44`  |
| 2612   | Layout 1 | `47fe606afe44`  |
| 2606   | Layout 1 | `47fe606afe44`  |
| 2602   | Layout 1 | `47fe606afe44`  |
| 2601   | Layout 1 | `47fe606afe44`  |
| 2592   | Layout 1 | `47fe606afe44`  |
| 2583   | Layout 1 | `47fe606afe44`  |
| 2575   | Layout 1 | `47fe606afe44`  |
| 2567   | Layout 1 | `47fe606afe44`  |
| 2560   | Layout 1 | `47fe606afe44`  |
| 2553   | Layout 1 | `47fe606afe44`  |
| 2545   | Layout 1 | `47fe606afe44`  |
| 2538   | Layout 1 | `47fe606afe44`  |
| 2529   | Layout 1 | `47fe606afe44`  |
| 2519   | Layout 1 | `47fe606afe44`  |
| 2513   | Layout 1 | `47fe606afe44`  |
| 2510   | Layout 1 | `47fe606afe44`  |
| 2507   | Layout 1 | `47fe606afe44`  |
| 2503   | Layout 1 | `47fe606afe44`  |
| 2498   | Layout 1 | `47fe606afe44`  |
| 2492   | Layout 1 | `47fe606afe44`  |
| 2487   | Layout 1 | `47fe606afe44`  |
| 2480   | Layout 1 | `47fe606afe44`  |
| 2474   | Layout 1 | `47fe606afe44`  |
| 2468   | Layout 1 | `47fe606afe44`  |
| 2460   | Layout 1 | `47fe606afe44`  |
| 2453   | Layout 1 | `47fe606afe44`  |
| 2444   | Layout 1 | `47fe606afe44`  |
| 2438   | Layout 1 | `47fe606afe44`  |
| 2434   | Layout 1 | `47fe606afe44`  |
| 2429   | Layout 1 | `47fe606afe44`  |
| 2421   | Layout 1 | `47fe606afe44`  |
| 2414   | Layout 1 | `47fe606afe44`  |
| 2407   | Layout 1 | `47fe606afe44`  |
| 2401   | Layout 1 | `47fe606afe44`  |
| 2397   | Layout 1 | `47fe606afe44`  |
| 2393   | Layout 1 | `47fe606afe44`  |
| 2384   | Layout 1 | `47fe606afe44`  |
| 2378   | Layout 1 | `47fe606afe44`  |
| 2372   | Layout 1 | `47fe606afe44`  |
| 2358   | Layout 1 | `47fe606afe44`  |
| 2352   | Layout 1 | `47fe606afe44`  |
| 2347   | Layout 1 | `47fe606afe44`  |
| 2343   | Layout 1 | `47fe606afe44`  |
| 2335   | Layout 1 | `47fe606afe44`  |
| 2327   | Layout 1 | `47fe606afe44`  |
| 2324   | Layout 1 | `47fe606afe44`  |
| 2319   | Layout 1 | `47fe606afe44`  |
| 2313   | Layout 1 | `47fe606afe44`  |
| 2308   | Layout 1 | `47fe606afe44`  |
| 2302   | Layout 1 | `47fe606afe44`  |
| 2295   | Layout 1 | `47fe606afe44`  |
| 2290   | Layout 1 | `47fe606afe44`  |
| 2284   | Layout 1 | `47fe606afe44`  |
| 2276   | Layout 1 | `47fe606afe44`  |
| 2269   | Layout 1 | `47fe606afe44`  |
| 2259   | Layout 1 | `47fe606afe44`  |
| 2250   | Layout 1 | `47fe606afe44`  |
| 2243   | Layout 1 | `47fe606afe44`  |
| 2235   | Layout 1 | `47fe606afe44`  |
| 2229   | Layout 1 | `47fe606afe44`  |
| 2224   | Layout 1 | `47fe606afe44`  |
| 2218   | Layout 1 | `47fe606afe44`  |
| 2215   | Layout 1 | `47fe606afe44`  |
| 2207   | Layout 1 | `47fe606afe44`  |
| 2203   | Layout 1 | `47fe606afe44`  |
| 2196   | Layout 1 | `47fe606afe44`  |
| 2192   | Layout 1 | `47fe606afe44`  |
| 2189   | Layout 1 | `47fe606afe44`  |
| 2183   | Layout 1 | `47fe606afe44`  |
| 2179   | Layout 1 | `47fe606afe44`  |
| 2171   | Layout 1 | `47fe606afe44`  |
| 2163   | Layout 1 | `47fe606afe44`  |
| 2156   | Layout 1 | `47fe606afe44`  |
| 2151   | Layout 1 | `47fe606afe44`  |
| 2147   | Layout 1 | `47fe606afe44`  |
| 2142   | Layout 1 | `47fe606afe44`  |
| 2138   | Layout 1 | `47fe606afe44`  |
| 2134   | Layout 1 | `47fe606afe44`  |
| 2130   | Layout 1 | `47fe606afe44`  |
| 2122   | Layout 1 | `47fe606afe44`  |
| 2107   | Layout 1 | `47fe606afe44`  |
| 2098   | Layout 1 | `47fe606afe44`  |
| 2089   | Layout 1 | `47fe606afe44`  |
| 2081   | Layout 1 | `47fe606afe44`  |
| 2073   | Layout 1 | `47fe606afe44`  |
| 2067   | Layout 1 | `47fe606afe44`  |
| 2063   | Layout 1 | `47fe606afe44`  |
| 2059   | Layout 1 | `47fe606afe44`  |
| 2052   | Layout 1 | `47fe606afe44`  |
| 2044   | Layout 1 | `47fe606afe44`  |
| 2039   | Layout 1 | `47fe606afe44`  |
| 2032   | Layout 1 | `47fe606afe44`  |
| 2025   | Layout 1 | `47fe606afe44`  |
| 2011   | Layout 1 | `47fe606afe44`  |
| 2005   | Layout 1 | `47fe606afe44`  |
| 2000   | Layout 1 | `47fe606afe44`  |
| 1996   | Layout 1 | `47fe606afe44`  |
| 1991   | Layout 1 | `47fe606afe44`  |
| 1985   | Layout 1 | `47fe606afe44`  |
| 1980   | Layout 1 | `47fe606afe44`  |
| 1969   | Layout 1 | `47fe606afe44`  |
| 1964   | Layout 1 | `47fe606afe44`  |
| 1958   | Layout 1 | `47fe606afe44`  |
| 1950   | Layout 1 | `47fe606afe44`  |
| 1945   | Layout 1 | `47fe606afe44`  |
| 1937   | Layout 1 | `47fe606afe44`  |
| 1933   | Layout 1 | `47fe606afe44`  |
| 1927   | Layout 1 | `47fe606afe44`  |
| 1921   | Layout 1 | `47fe606afe44`  |
| 1914   | Layout 1 | `47fe606afe44`  |
| 1908   | Layout 1 | `47fe606afe44`  |
| 1897   | Layout 1 | `47fe606afe44`  |
| 1892   | Layout 1 | `47fe606afe44`  |
| 1886   | Layout 1 | `47fe606afe44`  |
| 1881   | Layout 1 | `47fe606afe44`  |
| 1871   | Layout 1 | `47fe606afe44`  |
| 1866   | Layout 1 | `47fe606afe44`  |
| 1862   | Layout 1 | `47fe606afe44`  |
| 1854   | Layout 1 | `47fe606afe44`  |
| 1846   | Layout 1 | `47fe606afe44`  |
| 1838   | Layout 1 | `47fe606afe44`  |
| 1832   | Layout 1 | `47fe606afe44`  |
| 1826   | Layout 1 | `47fe606afe44`  |
| 1822   | Layout 1 | `47fe606afe44`  |
| 1818   | Layout 1 | `47fe606afe44`  |
| 1804   | Layout 1 | `47fe606afe44`  |
| 1794   | Layout 1 | `47fe606afe44`  |
| 1790   | Layout 1 | `47fe606afe44`  |
| 1784   | Layout 1 | `47fe606afe44`  |
| 1774   | Layout 1 | `47fe606afe44`  |
| 1771   | Layout 1 | `47fe606afe44`  |
| 1762   | Layout 1 | `47fe606afe44`  |
| 1759   | Layout 1 | `47fe606afe44`  |
| 1754   | Layout 1 | `47fe606afe44`  |
| 1749   | Layout 1 | `47fe606afe44`  |
| 1743   | Layout 1 | `47fe606afe44`  |
| 1737   | Layout 1 | `47fe606afe44`  |
| 1731   | Layout 1 | `47fe606afe44`  |
| 1725   | Layout 1 | `47fe606afe44`  |
| 1717   | Layout 1 | `47fe606afe44`  |
| 1710   | Layout 1 | `47fe606afe44`  |
| 1704   | Layout 1 | `47fe606afe44`  |
| 1698   | Layout 1 | `47fe606afe44`  |
| 1690   | Layout 1 | `47fe606afe44`  |
| 1685   | Layout 1 | `47fe606afe44`  |
| 1680   | Layout 1 | `47fe606afe44`  |
| 1674   | Layout 1 | `47fe606afe44`  |
| 1668   | Layout 1 | `47fe606afe44`  |
| 1659   | Layout 1 | `47fe606afe44`  |
| 1649   | Layout 1 | `47fe606afe44`  |
| 1642   | Layout 1 | `47fe606afe44`  |
| 1636   | Layout 1 | `47fe606afe44`  |
| 1628   | Layout 1 | `47fe606afe44`  |
| 1622   | Layout 1 | `47fe606afe44`  |
| 1614   | Layout 1 | `47fe606afe44`  |
| 1608   | Layout 1 | `47fe606afe44`  |
| 1602   | Layout 1 | `47fe606afe44`  |
| 1598   | Layout 1 | `47fe606afe44`  |
| 1594   | Layout 1 | `47fe606afe44`  |
| 1590   | Layout 1 | `47fe606afe44`  |
| 1587   | Layout 1 | `47fe606afe44`  |
| 1584   | Layout 1 | `47fe606afe44`  |
| 1579   | Layout 1 | `47fe606afe44`  |
| 1572   | Layout 1 | `47fe606afe44`  |
| 1565   | Layout 1 | `47fe606afe44`  |
| 1559   | Layout 1 | `47fe606afe44`  |
| 1554   | Layout 1 | `47fe606afe44`  |
| 1547   | Layout 1 | `47fe606afe44`  |
| 1537   | Layout 1 | `47fe606afe44`  |
| 1529   | Layout 1 | `47fe606afe44`  |
| 1524   | Layout 1 | `47fe606afe44`  |
| 1519   | Layout 1 | `47fe606afe44`  |
| 1509   | Layout 1 | `47fe606afe44`  |
| 1506   | Layout 1 | `47fe606afe44`  |
| 1504   | Layout 1 | `47fe606afe44`  |
| 1500   | Layout 1 | `47fe606afe44`  |
| 1493   | Layout 1 | `47fe606afe44`  |
| 1489   | Layout 1 | `47fe606afe44`  |
| 1485   | Layout 1 | `47fe606afe44`  |
| 1481   | Layout 1 | `47fe606afe44`  |
| 1474   | Layout 1 | `47fe606afe44`  |
| 1466   | Layout 1 | `47fe606afe44`  |
| 1462   | Layout 1 | `47fe606afe44`  |
| 1459   | Layout 1 | `47fe606afe44`  |
| 1453   | Layout 1 | `47fe606afe44`  |
| 1450   | Layout 1 | `47fe606afe44`  |
| 1445   | Layout 1 | `47fe606afe44`  |
| 1439   | Layout 1 | `47fe606afe44`  |
| 1433   | Layout 1 | `47fe606afe44`  |
| 1430   | No file  | `47fe606afe44`  |
| 1426   | No file  | `47fe606afe44`  |
| 1421   | No file  | `47fe606afe44`  |
| 1417   | No file  | `47fe606afe44`  |
| 1416   | No file  | `47fe606afe44`  |
| 1409   | No file  | `47fe606afe44`  |
| 1405   | No file  | `47fe606afe44`  |
| 1401   | No file  | `47fe606afe44`  |
| 1396   | No file  | `47fe606afe44`  |
| 1391   | No file  | `47fe606afe44`  |
| 1390   | No file  | `47fe606afe44`  |
| 1386   | No file  | `47fe606afe44`  |
| 1381   | No file  | `47fe606afe44`  |
| 1379   | No file  | `47fe606afe44`  |
| 1372   | No file  | `47fe606afe44`  |
| 1366   | No file  | `47fe606afe44`  |
| 1364   | No file  | `47fe606afe44`  |
| 1363   | No file  | `47fe606afe44`  |
| 1360   | No file  | `47fe606afe44`  |
| 1358   | No file  | `47fe606afe44`  |
| 1355   | No file  | `47fe606afe44`  |
| 1351   | No file  | `47fe606afe44`  |
| 1348   | No file  | `47fe606afe44`  |
| 1346   | No file  | `47fe606afe44`  |
| 1341   | No file  | `47fe606afe44`  |
| 1340   | No file  | `47fe606afe44`  |
| 1338   | No file  | `47fe606afe44`  |
| 1335   | No file  | `47fe606afe44`  |
| 1333   | No file  | `47fe606afe44`  |
| 1329   | No file  | `47fe606afe44`  |
| 1327   | No file  | `47fe606afe44`  |
| 1324   | No file  | `47fe606afe44`  |
| 1321   | No file  | `47fe606afe44`  |
| 1319   | No file  | `47fe606afe44`  |
| 1318   | No file  | `47fe606afe44`  |
| 1316   | No file  | `47fe606afe44`  |
| 1313   | No file  | `47fe606afe44`  |
| 1311   | No file  | `47fe606afe44`  |
| 1309   | No file  | `47fe606afe44`  |
| 1304   | No file  | `47fe606afe44`  |
| 1292   | No file  | `47fe606afe44`  |
| 1286   | No file  | `47fe606afe44`  |
| 1280   | No file  | `47fe606afe44`  |
| 1276   | No file  | `47fe606afe44`  |
| 1267   | No file  | `47fe606afe44`  |
| 1261   | No file  | `47fe606afe44`  |
| 1256   | No file  | `47fe606afe44`  |
| 1250   | No file  | `47fe606afe44`  |
| 1246   | No file  | `47fe606afe44`  |
| 1239   | No file  | `47fe606afe44`  |
| 1230   | No file  | `47fe606afe44`  |
| 1226   | No file  | `47fe606afe44`  |
| 1220   | No file  | `47fe606afe44`  |
| 1217   | No file  | `47fe606afe44`  |
| 1211   | No file  | `47fe606afe44`  |
| 1210   | No file  | `47fe606afe44`  |
| 1208   | No file  | `47fe606afe44`  |
| 1203   | No file  | `47fe606afe44`  |
| 1197   | No file  | `47fe606afe44`  |
| 1194   | No file  | `47fe606afe44`  |
| 1192   | No file  | `47fe606afe44`  |
| 1187   | No file  | `47fe606afe44`  |
| 1183   | No file  | `47fe606afe44`  |
| 1177   | No file  | `47fe606afe44`  |
| 1173   | No file  | `47fe606afe44`  |
| 1167   | No file  | `47fe606afe44`  |
| 1164   | No file  | `47fe606afe44`  |
| 1156   | No file  | `47fe606afe44`  |
| 1149   | No file  | `47fe606afe44`  |
| 1144   | No file  | `47fe606afe44`  |
| 1137   | No file  | `47fe606afe44`  |
| 1132   | No file  | `47fe606afe44`  |
| 1127   | No file  | `47fe606afe44`  |
| 1122   | No file  | `47fe606afe44`  |
| 1118   | No file  | `47fe606afe44`  |
| 1114   | No file  | `47fe606afe44`  |
| 1109   | No file  | `47fe606afe44`  |
| 1102   | No file  | `47fe606afe44`  |
| 1096   | No file  | `47fe606afe44`  |
| 1088   | No file  | `47fe606afe44`  |
| 1081   | No file  | `47fe606afe44`  |
| 1076   | No file  | `47fe606afe44`  |
| 1069   | No file  | `47fe606afe44`  |
| 1064   | No file  | `47fe606afe44`  |
| 1058   | No file  | `47fe606afe44`  |
| 1051   | No file  | `47fe606afe44`  |
| 1044   | No file  | `47fe606afe44`  |
| 1036   | No file  | `47fe606afe44`  |
| 1026   | No file  | `47fe606afe44`  |
| 1016   | No file  | `47fe606afe44`  |
| 1009   | No file  | `47fe606afe44`  |
| 1005   | No file  | `47fe606afe44`  |
| 1000   | No file  | `47fe606afe44`  |
| 998    | No file  | `47fe606afe44`  |
| 990    | No file  | `47fe606afe44`  |
| 979    | No file  | `47fe606afe44`  |
| 972    | No file  | `47fe606afe44`  |
| 963    | No file  | `47fe606afe44`  |
| 955    | No file  | `47fe606afe44`  |
| 946    | No file  | `47fe606afe44`  |
| 938    | No file  | `47fe606afe44`  |
| 927    | No file  | `47fe606afe44`  |
| 911    | No file  | `47fe606afe44`  |
| 904    | No file  | `47fe606afe44`  |
| 899    | No file  | `47fe606afe44`  |
| 894    | No file  | `47fe606afe44`  |
| 885    | No file  | `47fe606afe44`  |
| 879    | No file  | `47fe606afe44`  |
| 872    | No file  | `47fe606afe44`  |
| 864    | No file  | `47fe606afe44`  |
| 855    | No file  | `47fe606afe44`  |
| 853    | No file  | `47fe606afe44`  |
| 845    | No file  | `47fe606afe44`  |
| 837    | No file  | `47fe606afe44`  |
| 829    | No file  | `47fe606afe44`  |
| 822    | No file  | `47fe606afe44`  |
| 814    | No file  | `47fe606afe44`  |
| 805    | No file  | `47fe606afe44`  |
| 794    | No file  | `47fe606afe44`  |
| 787    | No file  | `47fe606afe44`  |
| 780    | No file  | `47fe606afe44`  |
| 771    | No file  | `47fe606afe44`  |
| 760    | No file  | `47fe606afe44`  |
| 748    | No file  | `47fe606afe44`  |
| 741    | No file  | `47fe606afe44`  |
| 736    | No file  | `47fe606afe44`  |
| 731    | No file  | `47fe606afe44`  |
| 723    | No file  | `47fe606afe44`  |
| 711    | No file  | `47fe606afe44`  |
| 707    | No file  | `47fe606afe44`  |
| 697    | No file  | `47fe606afe44`  |
| 689    | No file  | `47fe606afe44`  |
| 683    | No file  | `47fe606afe44`  |
| 678    | No file  | `47fe606afe44`  |
| 670    | No file  | `47fe606afe44`  |
| 661    | No file  | `47fe606afe44`  |
| 656    | No file  | `47fe606afe44`  |
| 652    | No file  | `47fe606afe44`  |
| 643    | No file  | `47fe606afe44`  |
| 637    | No file  | `47fe606afe44`  |
| 630    | No file  | `47fe606afe44`  |
| 627    | No file  | `47fe606afe44`  |
| 621    | No file  | `47fe606afe44`  |
| 617    | No file  | `47fe606afe44`  |
| 615    | No file  | `47fe606afe44`  |
| 606    | No file  | `47fe606afe44`  |
| 599    | No file  | `47fe606afe44`  |
| 592    | No file  | `47fe606afe44`  |
| 586    | No file  | `47fe606afe44`  |
| 577    | No file  | `47fe606afe44`  |
| 569    | No file  | `47fe606afe44`  |
| 561    | No file  | `47fe606afe44`  |
| 554    | No file  | `47fe606afe44`  |
| 542    | No file  | `47fe606afe44`  |
| 532    | No file  | `47fe606afe44`  |
| 531    | No file  | `47fe606afe44`  |
| 526    | No file  | `47fe606afe44`  |
| 521    | No file  | `47fe606afe44`  |
| 517    | No file  | `47fe606afe44`  |
| 510    | No file  | `47fe606afe44`  |
| 508    | No file  | `47fe606afe44`  |
| 504    | No file  | `47fe606afe44`  |
| 497    | No file  | `47fe606afe44`  |
| 491    | No file  | `47fe606afe44`  |
| 485    | No file  | `47fe606afe44`  |
| 478    | No file  | `47fe606afe44`  |
| 472    | No file  | `47fe606afe44`  |
| 466    | No file  | `47fe606afe44`  |
| 457    | No file  | `47fe606afe44`  |
| 452    | No file  | `47fe606afe44`  |
| 449    | No file  | `47fe606afe44`  |
| 435    | No file  | `47fe606afe44`  |

<!-- versions:end -->

## Companion Files

None. The handler names each character with LOC type 6 and the item with LOC
type 0 from `languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 3

Client 3569 added `need_item_key` and `need_item_max_count` to the row, and the
portrait list after the rows.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of pairs                               |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | u32            | portrait_count | Number of horse characters with a portrait  |
| `rows+0x04`         | Portrait[portrait_count] | portraits | See Portrait                           |
| `portraits+0x00`    | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `portraits` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (32 bytes)

| Offset  | Type | Field                  | Notes                                                       |
| ------- | ---- | ---------------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | male_character_key     | Male horse character; LOC type 6 names it                   |
| `+0x04` | u32  | female_character_key   | Female horse character                                      |
| `+0x08` | u32  | need_item_key          | Item the exchange costs; `757008` (Mythical Censer) on every row (client 3569) |
| `+0x0C` | i64  | need_item_max_count    | How many `need_item_key` the exchange takes at most; `1` on every row (client 3569) |
| `+0x14` | u32  | result_character_count | Number of Mythical horses the exchange makes; `1` on every row (clients 1784, 3482 and 3569) |
| `+0x18` | u32  | upgrade_character_key  | Mythical horse character the exchange makes                 |
| `+0x1C` | u32  | upgrade_rate           | Rate of `upgrade_character_key`, per million; `1000000` on every row (clients 1784, 3482 and 3569) |

### Portrait (8 bytes)

| Offset  | Type | Field          | Notes                                                       |
| ------- | ---- | -------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | character_key  | Horse character, a `male_character_key` or `female_character_key` of the rows |
| `+0x04` | u32  | texture_id_ref | Index into the string table: the UI texture ID of its portrait |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                              |
| `+0x04` | pstr[string_count] | strings      | The texture IDs, each once                     |

## Layout 2

Client 3561 widened the character keys `male_character_key`,
`female_character_key` and `upgrade_character_key` to u32. The row has no item,
and the file no portraits: the string table follows the rows with no string in
it.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | row_count    |       |
| `+0x08`             | Row[row_count] | rows         |       |
| `rows+0x00`         | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         |       |

### Row (20 bytes)

| Offset  | Type | Field                  | Notes |
| ------- | ---- | ---------------------- | ----- |
| `+0x00` | u32  | male_character_key     |       |
| `+0x04` | u32  | female_character_key   |       |
| `+0x08` | u32  | result_character_count |       |
| `+0x0C` | u32  | upgrade_character_key  |       |
| `+0x10` | u32  | upgrade_rate           |       |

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
`31539` Mythical Arduanatt. On clients 3482 and 3569 the 17 rows pair every
male with every female character of one breed:

| Breed     | Male characters         | Female characters       | `upgrade_character_key`   |
| --------- | ----------------------- | ----------------------- | ------------------------- |
| Arduanatt | `9989`, `31583`, `31632` | `9889`, `31580`, `31631` | `31539` Mythical Arduanatt |
| Diné      | `9988`, `31582`          | `9888`, `31579`          | `31557` Mythical Diné      |
| Doom      | `9987`, `31581`          | `9887`, `31578`          | `31575` Mythical Doom      |

That is 9 Arduanatt rows and 4 rows each for Diné and Doom.

## Portraits

Client 3569 lists the 14 characters of the pairs, each once:

| Breed     | `character_key`                                      | Texture ID                                |
| --------- | ---------------------------------------------------- | ----------------------------------------- |
| Arduanatt | `9989`, `9889`, `31580`, `31583`, `31632`, `31631`   | `Combine_Etc_9thGenEnhance_Portrate_Adu`  |
| Diné      | `9988`, `9888`, `31582`, `31579`                     | `Combine_Etc_9thGenEnhance_Portrate_Dine` |
| Doom      | `9987`, `9887`, `31581`, `31578`                     | `Combine_Etc_9thGenEnhance_Portrate_Doom` |

Up to client 3561 the exchange window held this list itself: it compared the
character key with these 14 keys, and with `31657`, `31658`, `31661` and `31662`
of no pair, and cut the breed's portrait out of
`Combine/Etc/Combine_Etc_9thGenEnhance.dds`. On client 3569 it calls
`ToClient_getFantasyServantPortrateTextureID(characterKeyRaw)` for both
horses and mirrors the image of the right one.

## Field Names

The names follow the `ServantFantasy_Table` sheet of the version 1784 server
datasheets, also in that server's `datasheet_servantdatatable.xlsm`: columns
`MaleCharacterKey`, `FemaleCharacterKey`, `ResultCharacterCount`,
`UpgradeCharacterKey` and `UpgradeRate`, one row (`9989`, `9889`, `1`,
`31539`, `1000000`). It matches the client 1784 file's row value for value
(1 of 1). The xlsm notes `ResultCharacterCount` as "환상마 업그레이드 성공 시 나올 환상마
캐릭터키 개수 설정" (how many Mythical horse character keys a successful upgrade
gives), `UpgradeCharacterKey` as "업그레이드 시 캐릭터키 종류" (the character key of the
upgrade) and `UpgradeRate` as "업그레이드 시 나올 캐릭터키 확률" (the chance of that
character key). Its two `#` columns hold the Korean names (`아두아나트`) and are
not compiled.

`need_item_key` and `need_item_max_count` moved here from
[`gameoption.bss`](gameoption_bss.md), whose Servant Option (Layout 25) holds the
same 12 bytes on client 3561 as `fantasy_upgrade_need_item_key` (`757008`) and the i64
`fantasy_upgrade_item_max_count` (`1`). Client 3569's `gameoption.bss` no longer
has them. The exchange window changed with them: `ToClient_getFantasyMixNeedItem()`
and `ToClient_getFantasyMixNeedItemMaxCount()` take no argument on client 3561 and
both horses (`servantNo_Left`, `servantNo_Right`) on client 3569. The window shows
that count on the item slot and grays the slot out while the inventory holds
fewer.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/servant_tables.py`: each
  character key next to its LOC name, the rate as a percentage.
- The table shows no column for the portraits, as they belong to the file and not
  to one pair. Every record holds the list as `portraits`, with the texture IDs in
  `portrait_texture_ids`.
- The exchange's success rate is not in this file: the window reads
  `ToClient_getFantasyMixMaxRate()` (`ToClient_getFantasyMixRate()` on client
  3569), `ToClient_getFantasyMixStackCount()` and
  `ToClient_getFantasyUpgradeFailStackRate()`. Up to client 3561
  [`gameoption.bss`](gameoption_bss.md#open-questions) has a
  `fantasy_upgrade_max_success_rate`.
