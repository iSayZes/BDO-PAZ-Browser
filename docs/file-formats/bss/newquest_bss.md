# `newquest.bss` Format

## Purpose

Defines the new-quest (event) list: quest IDs grouped under events such as `[Event] Mastering Life Skills`, each group with an event period, and per quest a condition line, a visible condition and a hide condition. 232 groups and 1,281 quest references on client 3458. All text sits in a string table at the end of the file (Korean group names, Korean condition lines, scripts, dates); LOC type 58 holds the English names and condition lines.

[`mainquest.bss`](mainquest_bss.md), [`recommendationquest.bss`](recommendationquest_bss.md) and [`repetitionquest.bss`](repetitionquest_bss.md) share this layout, each with its own LOC type; one handler reads all four. This doc is the layout reference for all four.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File           | Bytes   | Records                              | Row bytes |
| ------ | -------------- | -------------- | ------- | ------------------------------------ | --------- |
| 1      | 1304 and later | `newquest.bss` | 798,704 | 240 Group, 1,280 Quest Reference Row | 17        |

| Layout | File           | Known              | Unknown    |
| ------ | -------------- | ------------------ | ---------- |
| 1      | `newquest.bss` | 798,704 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `445fde180473`  |
| 3561   | Layout 1             | `445fde180473`  |
| 3537   | Layout 1             | `445fde180473`  |
| 3483   | Layout 1             | `445fde180473`  |
| 3482   | Layout 1             | `445fde180473`  |
| 3474   | Layout 1             | `445fde180473`  |
| 3473   | Layout 1             | `445fde180473`  |
| 3464   | Layout 1             | `445fde180473`  |
| 3458   | Layout 1             | `445fde180473`  |
| 3454   | Layout 1             | `445fde180473`  |
| 3444   | Layout 1             | `445fde180473`  |
| 3435   | Layout 1             | `445fde180473`  |
| 3426   | Layout 1             | `445fde180473`  |
| 3418   | Layout 1             | `445fde180473`  |
| 3412   | Layout 1             | `445fde180473`  |
| 3402   | Layout 1             | `445fde180473`  |
| 3396   | Layout 1             | `445fde180473`  |
| 3387   | Layout 1             | `445fde180473`  |
| 3381   | Layout 1             | `445fde180473`  |
| 3373   | Layout 1             | `445fde180473`  |
| 3364   | Layout 1             | `445fde180473`  |
| 3356   | Layout 1             | `445fde180473`  |
| 3349   | Layout 1             | `445fde180473`  |
| 3342   | Layout 1             | `445fde180473`  |
| 3335   | Layout 1             | `445fde180473`  |
| 3326   | Layout 1             | `445fde180473`  |
| 3321   | Layout 1             | `445fde180473`  |
| 3314   | Layout 1             | `445fde180473`  |
| 3303   | Layout 1             | `445fde180473`  |
| 3302   | Layout 1             | `445fde180473`  |
| 3293   | Layout 1             | `445fde180473`  |
| 3283   | Layout 1             | `445fde180473`  |
| 3275   | Layout 1             | `445fde180473`  |
| 3267   | Layout 1             | `445fde180473`  |
| 3258   | Layout 1             | `445fde180473`  |
| 3251   | Layout 1             | `445fde180473`  |
| 3242   | Layout 1             | `445fde180473`  |
| 3235   | Layout 1             | `445fde180473`  |
| 3229   | Layout 1             | `445fde180473`  |
| 3212   | Layout 1             | `445fde180473`  |
| 3203   | Layout 1             | `445fde180473`  |
| 3193   | Layout 1             | `445fde180473`  |
| 3186   | Layout 1             | `445fde180473`  |
| 3177   | Layout 1             | `445fde180473`  |
| 3169   | Layout 1             | `445fde180473`  |
| 3158   | Layout 1             | `445fde180473`  |
| 3151   | Layout 1             | `445fde180473`  |
| 3144   | Layout 1             | `445fde180473`  |
| 3133   | Layout 1             | `445fde180473`  |
| 3125   | Layout 1             | `445fde180473`  |
| 3118   | Layout 1             | `445fde180473`  |
| 3111   | Layout 1             | `445fde180473`  |
| 3103   | Layout 1             | `445fde180473`  |
| 3095   | Layout 1             | `445fde180473`  |
| 3086   | Layout 1             | `445fde180473`  |
| 3072   | Layout 1             | `445fde180473`  |
| 3062   | Layout 1             | `445fde180473`  |
| 3052   | Layout 1             | `445fde180473`  |
| 3045   | Layout 1             | `445fde180473`  |
| 3037   | Layout 1             | `445fde180473`  |
| 3030   | Layout 1             | `445fde180473`  |
| 3021   | Layout 1             | `445fde180473`  |
| 3012   | Layout 1             | `445fde180473`  |
| 3002   | Layout 1             | `445fde180473`  |
| 2995   | Layout 1             | `445fde180473`  |
| 2987   | Layout 1             | `445fde180473`  |
| 2978   | Layout 1             | `445fde180473`  |
| 2970   | Layout 1             | `445fde180473`  |
| 2959   | Layout 1             | `445fde180473`  |
| 2951   | Layout 1             | `445fde180473`  |
| 2942   | Layout 1             | `445fde180473`  |
| 2935   | Layout 1             | `445fde180473`  |
| 2932   | Layout 1             | `445fde180473`  |
| 2923   | Layout 1             | `445fde180473`  |
| 2919   | Layout 1             | `445fde180473`  |
| 2907   | Layout 1             | `445fde180473`  |
| 2900   | Layout 1             | `445fde180473`  |
| 2891   | Layout 1             | `445fde180473`  |
| 2882   | Layout 1             | `445fde180473`  |
| 2872   | Layout 1             | `445fde180473`  |
| 2863   | Layout 1             | `445fde180473`  |
| 2855   | Layout 1             | `445fde180473`  |
| 2849   | Layout 1             | `445fde180473`  |
| 2844   | Layout 1             | `445fde180473`  |
| 2834   | Layout 1             | `445fde180473`  |
| 2825   | Layout 1             | `445fde180473`  |
| 2819   | Layout 1             | `445fde180473`  |
| 2811   | Layout 1             | `445fde180473`  |
| 2803   | Layout 1             | `445fde180473`  |
| 2794   | Layout 1             | `445fde180473`  |
| 2783   | Layout 1             | `445fde180473`  |
| 2774   | Layout 1             | `445fde180473`  |
| 2765   | Layout 1             | `445fde180473`  |
| 2756   | Layout 1             | `445fde180473`  |
| 2750   | Layout 1             | `445fde180473`  |
| 2743   | Layout 1             | `445fde180473`  |
| 2736   | Layout 1             | `445fde180473`  |
| 2726   | Layout 1             | `445fde180473`  |
| 2717   | Layout 1             | `445fde180473`  |
| 2709   | Layout 1             | `445fde180473`  |
| 2703   | Layout 1             | `445fde180473`  |
| 2695   | Layout 1             | `445fde180473`  |
| 2684   | Layout 1             | `445fde180473`  |
| 2672   | Layout 1             | `445fde180473`  |
| 2665   | Layout 1             | `445fde180473`  |
| 2657   | Layout 1             | `445fde180473`  |
| 2649   | Layout 1             | `445fde180473`  |
| 2644   | Layout 1             | `445fde180473`  |
| 2637   | Layout 1             | `445fde180473`  |
| 2629   | Layout 1             | `445fde180473`  |
| 2619   | Layout 1             | `445fde180473`  |
| 2612   | Layout 1             | `445fde180473`  |
| 2606   | Layout 1             | `445fde180473`  |
| 2602   | Layout 1             | `445fde180473`  |
| 2601   | Layout 1             | `445fde180473`  |
| 2592   | Layout 1             | `445fde180473`  |
| 2583   | Layout 1             | `445fde180473`  |
| 2575   | Layout 1             | `445fde180473`  |
| 2567   | Layout 1             | `445fde180473`  |
| 2560   | Layout 1             | `445fde180473`  |
| 2553   | Layout 1             | `445fde180473`  |
| 2545   | Layout 1             | `445fde180473`  |
| 2538   | Layout 1             | `445fde180473`  |
| 2529   | Layout 1             | `445fde180473`  |
| 2519   | Layout 1             | `445fde180473`  |
| 2513   | Layout 1             | `445fde180473`  |
| 2510   | Layout 1             | `445fde180473`  |
| 2507   | Layout 1             | `445fde180473`  |
| 2503   | Layout 1             | `445fde180473`  |
| 2498   | Layout 1             | `445fde180473`  |
| 2492   | Layout 1             | `445fde180473`  |
| 2487   | Layout 1             | `445fde180473`  |
| 2480   | Layout 1             | `445fde180473`  |
| 2474   | Layout 1             | `445fde180473`  |
| 2468   | Layout 1             | `445fde180473`  |
| 2460   | Layout 1             | `445fde180473`  |
| 2453   | Layout 1             | `445fde180473`  |
| 2444   | Layout 1             | `445fde180473`  |
| 2438   | Layout 1             | `445fde180473`  |
| 2434   | Layout 1             | `445fde180473`  |
| 2429   | Layout 1             | `445fde180473`  |
| 2421   | Layout 1             | `445fde180473`  |
| 2414   | Layout 1             | `445fde180473`  |
| 2407   | Layout 1             | `445fde180473`  |
| 2401   | Layout 1             | `445fde180473`  |
| 2397   | Layout 1             | `445fde180473`  |
| 2393   | Layout 1             | `445fde180473`  |
| 2384   | Layout 1             | `445fde180473`  |
| 2378   | Layout 1             | `445fde180473`  |
| 2372   | Layout 1             | `445fde180473`  |
| 2358   | Layout 1             | `445fde180473`  |
| 2352   | Layout 1             | `445fde180473`  |
| 2347   | Layout 1             | `445fde180473`  |
| 2343   | Layout 1             | `445fde180473`  |
| 2335   | Layout 1             | `445fde180473`  |
| 2327   | Layout 1             | `445fde180473`  |
| 2324   | Layout 1             | `445fde180473`  |
| 2319   | Layout 1             | `445fde180473`  |
| 2313   | Layout 1             | `445fde180473`  |
| 2308   | Layout 1             | `445fde180473`  |
| 2302   | Layout 1             | `445fde180473`  |
| 2295   | Layout 1             | `445fde180473`  |
| 2290   | Layout 1             | `445fde180473`  |
| 2284   | Layout 1             | `445fde180473`  |
| 2276   | Layout 1             | `445fde180473`  |
| 2269   | Layout 1             | `445fde180473`  |
| 2259   | Layout 1             | `445fde180473`  |
| 2250   | Layout 1             | `445fde180473`  |
| 2243   | Layout 1             | `445fde180473`  |
| 2235   | Layout 1             | `445fde180473`  |
| 2229   | Layout 1             | `445fde180473`  |
| 2224   | Layout 1             | `445fde180473`  |
| 2218   | Layout 1             | `445fde180473`  |
| 2215   | Layout 1             | `445fde180473`  |
| 2207   | Layout 1             | `445fde180473`  |
| 2203   | Layout 1             | `445fde180473`  |
| 2196   | Layout 1             | `445fde180473`  |
| 2192   | Layout 1             | `445fde180473`  |
| 2189   | Layout 1             | `445fde180473`  |
| 2183   | Layout 1             | `445fde180473`  |
| 2179   | Layout 1             | `445fde180473`  |
| 2171   | Layout 1             | `445fde180473`  |
| 2163   | Layout 1             | `445fde180473`  |
| 2156   | Layout 1             | `445fde180473`  |
| 2151   | Layout 1             | `445fde180473`  |
| 2147   | Layout 1             | `445fde180473`  |
| 2142   | Layout 1             | `445fde180473`  |
| 2138   | Layout 1             | `445fde180473`  |
| 2134   | Layout 1             | `445fde180473`  |
| 2130   | Layout 1             | `445fde180473`  |
| 2122   | Layout 1             | `445fde180473`  |
| 2107   | Layout 1             | `445fde180473`  |
| 2098   | Layout 1             | `445fde180473`  |
| 2089   | Layout 1             | `445fde180473`  |
| 2081   | Layout 1             | `445fde180473`  |
| 2073   | Layout 1             | `445fde180473`  |
| 2067   | Layout 1             | `445fde180473`  |
| 2063   | Layout 1             | `445fde180473`  |
| 2059   | Layout 1             | `445fde180473`  |
| 2052   | Layout 1             | `445fde180473`  |
| 2044   | Layout 1             | `445fde180473`  |
| 2039   | Layout 1             | `445fde180473`  |
| 2032   | Layout 1             | `445fde180473`  |
| 2025   | Layout 1             | `445fde180473`  |
| 2011   | Layout 1             | `445fde180473`  |
| 2005   | Layout 1             | `445fde180473`  |
| 2000   | Layout 1             | `445fde180473`  |
| 1996   | Layout 1             | `445fde180473`  |
| 1991   | Layout 1             | `445fde180473`  |
| 1985   | Layout 1             | `445fde180473`  |
| 1980   | Layout 1             | `445fde180473`  |
| 1969   | Layout 1             | `445fde180473`  |
| 1964   | Layout 1             | `445fde180473`  |
| 1958   | Layout 1             | `445fde180473`  |
| 1950   | Layout 1             | `445fde180473`  |
| 1945   | Layout 1             | `445fde180473`  |
| 1937   | Layout 1             | `445fde180473`  |
| 1933   | Layout 1             | `445fde180473`  |
| 1927   | Layout 1             | `445fde180473`  |
| 1921   | Layout 1             | `445fde180473`  |
| 1914   | Layout 1             | `445fde180473`  |
| 1908   | Layout 1             | `445fde180473`  |
| 1897   | Layout 1             | `445fde180473`  |
| 1892   | Layout 1             | `445fde180473`  |
| 1886   | Layout 1             | `445fde180473`  |
| 1881   | Layout 1             | `445fde180473`  |
| 1871   | Layout 1             | `445fde180473`  |
| 1866   | Layout 1             | `445fde180473`  |
| 1862   | Layout 1             | `445fde180473`  |
| 1854   | Layout 1             | `445fde180473`  |
| 1846   | Layout 1             | `445fde180473`  |
| 1838   | Layout 1             | `445fde180473`  |
| 1832   | Layout 1             | `445fde180473`  |
| 1826   | Layout 1             | `445fde180473`  |
| 1822   | Layout 1             | `445fde180473`  |
| 1818   | Layout 1             | `445fde180473`  |
| 1804   | Layout 1             | `445fde180473`  |
| 1794   | Layout 1             | `445fde180473`  |
| 1790   | Layout 1             | `445fde180473`  |
| 1784   | Layout 1             | `445fde180473`  |
| 1774   | Layout 1             | `445fde180473`  |
| 1771   | Layout 1             | `445fde180473`  |
| 1762   | Layout 1             | `445fde180473`  |
| 1759   | Layout 1             | `445fde180473`  |
| 1754   | Layout 1             | `445fde180473`  |
| 1749   | Layout 1             | `445fde180473`  |
| 1743   | Layout 1             | `445fde180473`  |
| 1737   | Layout 1             | `445fde180473`  |
| 1731   | Layout 1             | `445fde180473`  |
| 1725   | Layout 1             | `445fde180473`  |
| 1717   | Layout 1             | `445fde180473`  |
| 1710   | Layout 1             | `445fde180473`  |
| 1704   | Layout 1             | `445fde180473`  |
| 1698   | Layout 1             | `445fde180473`  |
| 1690   | Layout 1             | `445fde180473`  |
| 1685   | Layout 1             | `445fde180473`  |
| 1680   | Layout 1             | `445fde180473`  |
| 1674   | Layout 1             | `445fde180473`  |
| 1668   | Layout 1             | `445fde180473`  |
| 1659   | Layout 1             | `445fde180473`  |
| 1649   | Layout 1             | `445fde180473`  |
| 1642   | Layout 1             | `445fde180473`  |
| 1636   | Layout 1             | `445fde180473`  |
| 1628   | Layout 1             | `445fde180473`  |
| 1622   | Layout 1             | `445fde180473`  |
| 1614   | Layout 1             | `445fde180473`  |
| 1608   | Layout 1             | `445fde180473`  |
| 1602   | Layout 1             | `445fde180473`  |
| 1598   | Layout 1             | `445fde180473`  |
| 1594   | Layout 1             | `445fde180473`  |
| 1590   | Layout 1             | `445fde180473`  |
| 1587   | Layout 1             | `445fde180473`  |
| 1584   | Layout 1             | `445fde180473`  |
| 1579   | Layout 1             | `445fde180473`  |
| 1572   | Layout 1             | `445fde180473`  |
| 1565   | Layout 1             | `445fde180473`  |
| 1559   | Layout 1             | `445fde180473`  |
| 1554   | Layout 1             | `445fde180473`  |
| 1547   | Layout 1             | `445fde180473`  |
| 1537   | Layout 1             | `445fde180473`  |
| 1529   | Layout 1             | `445fde180473`  |
| 1524   | Layout 1             | `445fde180473`  |
| 1519   | Layout 1             | `445fde180473`  |
| 1509   | Layout 1             | `445fde180473`  |
| 1506   | Layout 1             | `445fde180473`  |
| 1504   | Layout 1             | `445fde180473`  |
| 1500   | Layout 1             | `445fde180473`  |
| 1493   | Layout 1             | `445fde180473`  |
| 1489   | Layout 1             | `445fde180473`  |
| 1485   | Layout 1             | `445fde180473`  |
| 1481   | Layout 1             | `445fde180473`  |
| 1474   | Layout 1             | `445fde180473`  |
| 1466   | Layout 1             | `445fde180473`  |
| 1462   | Layout 1             | `445fde180473`  |
| 1459   | Layout 1             | `445fde180473`  |
| 1453   | Layout 1             | `445fde180473`  |
| 1450   | Layout 1             | `445fde180473`  |
| 1445   | Layout 1             | `445fde180473`  |
| 1439   | Layout 1             | `445fde180473`  |
| 1433   | Layout 1             | `445fde180473`  |
| 1430   | Layout 1             | `445fde180473`  |
| 1426   | Layout 1             | `445fde180473`  |
| 1421   | Layout 1             | `445fde180473`  |
| 1417   | Layout 1             | `445fde180473`  |
| 1416   | Layout 1             | `445fde180473`  |
| 1409   | Layout 1             | `445fde180473`  |
| 1405   | Layout 1             | `445fde180473`  |
| 1401   | Layout 1             | `445fde180473`  |
| 1396   | Layout 1             | `445fde180473`  |
| 1391   | Layout 1             | `445fde180473`  |
| 1390   | Layout 1             | `445fde180473`  |
| 1386   | Layout 1             | `445fde180473`  |
| 1381   | Layout 1             | `445fde180473`  |
| 1379   | Layout 1             | `445fde180473`  |
| 1372   | Layout 1             | `445fde180473`  |
| 1366   | Layout 1             | `445fde180473`  |
| 1364   | Layout 1             | `445fde180473`  |
| 1363   | Layout 1             | `445fde180473`  |
| 1360   | Layout 1             | `445fde180473`  |
| 1358   | Layout 1             | `445fde180473`  |
| 1355   | Layout 1             | `445fde180473`  |
| 1351   | Layout 1             | `445fde180473`  |
| 1348   | Layout 1             | `445fde180473`  |
| 1346   | Layout 1             | `445fde180473`  |
| 1341   | Layout 1             | `445fde180473`  |
| 1340   | Layout 1             | `445fde180473`  |
| 1338   | Layout 1             | `445fde180473`  |
| 1335   | Layout 1             | `445fde180473`  |
| 1333   | Layout 1             | `445fde180473`  |
| 1329   | Layout 1             | `445fde180473`  |
| 1327   | Layout 1             | `445fde180473`  |
| 1324   | Layout 1             | `445fde180473`  |
| 1321   | Layout 1             | `445fde180473`  |
| 1319   | Layout 1             | `445fde180473`  |
| 1318   | Layout 1             | `445fde180473`  |
| 1316   | Layout 1             | `445fde180473`  |
| 1313   | Layout 1             | `445fde180473`  |
| 1311   | Layout 1             | `445fde180473`  |
| 1309   | Layout 1             | `445fde180473`  |
| 1304   | Layout 1             | `445fde180473`  |
| 1292   | No documented layout | `445fde180473`  |
| 1286   | No documented layout | `445fde180473`  |
| 1280   | No documented layout | `445fde180473`  |
| 1276   | No documented layout | `445fde180473`  |
| 1267   | No documented layout | `445fde180473`  |
| 1261   | No documented layout | `445fde180473`  |
| 1256   | No documented layout | `445fde180473`  |
| 1250   | No documented layout | `445fde180473`  |
| 1246   | No documented layout | `445fde180473`  |
| 1239   | No documented layout | `445fde180473`  |
| 1230   | No documented layout | `445fde180473`  |
| 1226   | No documented layout | `445fde180473`  |
| 1220   | No documented layout | `445fde180473`  |
| 1217   | No documented layout | `445fde180473`  |
| 1211   | No documented layout | `445fde180473`  |
| 1210   | No documented layout | `445fde180473`  |
| 1208   | No documented layout | `445fde180473`  |
| 1203   | No documented layout | `445fde180473`  |
| 1197   | No documented layout | `445fde180473`  |
| 1194   | No documented layout | `445fde180473`  |
| 1192   | No documented layout | `445fde180473`  |
| 1187   | No documented layout | `445fde180473`  |
| 1183   | No documented layout | `445fde180473`  |
| 1177   | No documented layout | `445fde180473`  |
| 1173   | No documented layout | `445fde180473`  |
| 1167   | No documented layout | `445fde180473`  |
| 1164   | No documented layout | `445fde180473`  |
| 1156   | No documented layout | `445fde180473`  |
| 1149   | No documented layout | `445fde180473`  |
| 1144   | No documented layout | `445fde180473`  |
| 1137   | No documented layout | `445fde180473`  |
| 1132   | No documented layout | `445fde180473`  |
| 1127   | No documented layout | `445fde180473`  |
| 1122   | No documented layout | `445fde180473`  |
| 1118   | No documented layout | `445fde180473`  |
| 1114   | No documented layout | `445fde180473`  |
| 1109   | No documented layout | `445fde180473`  |
| 1102   | No documented layout | `445fde180473`  |
| 1096   | No documented layout | `445fde180473`  |
| 1088   | No documented layout | `445fde180473`  |
| 1081   | No documented layout | `445fde180473`  |
| 1076   | No documented layout | `445fde180473`  |
| 1069   | No documented layout | `445fde180473`  |
| 1064   | No documented layout | `445fde180473`  |
| 1058   | No documented layout | `445fde180473`  |
| 1051   | No documented layout | `445fde180473`  |
| 1044   | No documented layout | `445fde180473`  |
| 1036   | No documented layout | `445fde180473`  |
| 1026   | No documented layout | `445fde180473`  |
| 1016   | No documented layout | `445fde180473`  |
| 1009   | No documented layout | `445fde180473`  |
| 1005   | No documented layout | `445fde180473`  |
| 1000   | No documented layout | `445fde180473`  |
| 998    | No documented layout | `445fde180473`  |
| 990    | No documented layout | `445fde180473`  |
| 979    | No documented layout | `445fde180473`  |
| 972    | No documented layout | `445fde180473`  |
| 963    | No documented layout | `445fde180473`  |
| 955    | No documented layout | `445fde180473`  |
| 946    | No documented layout | `445fde180473`  |
| 938    | No documented layout | `445fde180473`  |
| 927    | No documented layout | `445fde180473`  |
| 911    | No documented layout | `445fde180473`  |
| 904    | No documented layout | `445fde180473`  |
| 899    | No documented layout | `445fde180473`  |
| 894    | No file              | `445fde180473`  |
| 885    | No file              | `445fde180473`  |
| 879    | No file              | `445fde180473`  |
| 872    | No file              | `445fde180473`  |
| 864    | No file              | `445fde180473`  |
| 855    | No file              | `445fde180473`  |
| 853    | No file              | `445fde180473`  |
| 845    | No file              | `445fde180473`  |
| 837    | No file              | `445fde180473`  |
| 829    | No file              | `445fde180473`  |
| 822    | No file              | `445fde180473`  |
| 814    | No file              | `445fde180473`  |
| 805    | No file              | `445fde180473`  |
| 794    | No file              | `445fde180473`  |
| 787    | No file              | `445fde180473`  |
| 780    | No file              | `445fde180473`  |
| 771    | No file              | `445fde180473`  |
| 760    | No file              | `445fde180473`  |
| 748    | No file              | `445fde180473`  |
| 741    | No file              | `445fde180473`  |
| 736    | No file              | `445fde180473`  |
| 731    | No file              | `445fde180473`  |
| 723    | No file              | `445fde180473`  |
| 711    | No file              | `445fde180473`  |
| 707    | No file              | `445fde180473`  |
| 697    | No file              | `445fde180473`  |
| 689    | No file              | `445fde180473`  |
| 683    | No file              | `445fde180473`  |
| 678    | No file              | `445fde180473`  |
| 670    | No file              | `445fde180473`  |
| 661    | No file              | `445fde180473`  |
| 656    | No file              | `445fde180473`  |
| 652    | No file              | `445fde180473`  |
| 643    | No file              | `445fde180473`  |
| 637    | No file              | `445fde180473`  |
| 630    | No file              | `445fde180473`  |
| 627    | No file              | `445fde180473`  |
| 621    | No file              | `445fde180473`  |
| 617    | No file              | `445fde180473`  |
| 615    | No file              | `445fde180473`  |
| 606    | No file              | `445fde180473`  |
| 599    | No file              | `445fde180473`  |
| 592    | No file              | `445fde180473`  |
| 586    | No file              | `445fde180473`  |
| 577    | No file              | `445fde180473`  |
| 569    | No file              | `445fde180473`  |
| 561    | No file              | `445fde180473`  |
| 554    | No file              | `445fde180473`  |
| 542    | No file              | `445fde180473`  |
| 532    | No file              | `445fde180473`  |
| 531    | No file              | `445fde180473`  |
| 526    | No file              | `445fde180473`  |
| 521    | No file              | `445fde180473`  |
| 517    | No file              | `445fde180473`  |
| 510    | No file              | `445fde180473`  |
| 508    | No file              | `445fde180473`  |
| 504    | No file              | `445fde180473`  |
| 497    | No file              | `445fde180473`  |
| 491    | No file              | `445fde180473`  |
| 485    | No file              | `445fde180473`  |
| 478    | No file              | `445fde180473`  |
| 472    | No file              | `445fde180473`  |
| 466    | No file              | `445fde180473`  |
| 457    | No file              | `445fde180473`  |
| 452    | No file              | `445fde180473`  |
| 449    | No file              | `445fde180473`  |
| 435    | No file              | `445fde180473`  |

<!-- versions:end -->

## Companion Files

None. LOC type 58 holds the English group names and condition lines (see Localization).

All multi-byte values are little-endian.

## Layout 1

### File Layout

A header, the groups back to back, the PABR string table and the file trailer.

| Offset              | Type                | Field        | Notes                                                    |
| ------------------- | ------------------- | ------------ | -------------------------------------------------------- |
| `+0x00`             | char[4]             | magic        | `PABR` (ASCII)                                           |
| `+0x04`             | u32                 | group_count  | Number of quest groups; `232` on client 3458             |
| `+0x08`             | Group[group_count]  | groups       | See Group                                                |
| `groups+0x00`       | String Table        | string_table | See String Table                                         |
| `string_table+0x00` | u32                 | table_start  | File offset of the string table's `string_count` (`0x69F1` here) |
| `string_table+0x04` | u32                 | zero         | Observed `0`                                             |

### Group (variable: 23 bytes + quest rows)

An 11-byte group header, `quest_ref_count` quest rows and a 12-byte group trailer.

| Offset      | Type                        | Field             | Notes                                                                   |
| ----------- | --------------------------- | ----------------- | ----------------------------------------------------------------------- |
| `+0x00`     | u16                         | group_key         | The group's key, see Localization; unique per group                     |
| `+0x02`     | u32                         | name_index        | String table index of the Korean group name (`group_name_kr`); `0` for the first group |
| `+0x06`     | u8                          | group_type        | `0` on most groups; the server's `NewQuestType`, see Field Names and Open Questions |
| `+0x07`     | u32                         | quest_ref_count   | Number of following rows                                                |
| `+0x0B`     | Quest Reference Row[quest_ref_count] | rows | See Quest Reference Row                                                      |
| `rows+0x00` | u32                         | event_start_index | String table index of the event start (`event_start`), e.g. `2019-10-16 04:00`; the empty string in the other three lists |
| `rows+0x04` | u32                         | event_end_index   | String table index of the event end (`event_end`), e.g. `2019-11-13 05:59`; always after the start |
| `rows+0x08` | u32                         | text_no           | The row of the group's texts in the split language file `Head_LanguageData_*.dbss`, `0` for none. `0` in every group of the four files on clients 1304 to 3561, see Field Names |

The start of group 1 `[Event] Black Desert 2019 Halloween` is `2019-10-16 04:00`, and its English condition lines read `Oct 16 (after maintenance) - ...`.

The times are stored without zero padding (`2018-10-3 10:00`, `2019-7-24 9:00`). The parser pads month, day and hour (`2018-10-03 10:00`) so they sort as text, and keeps text in any other form as stored. All 464 times on client 3458 have the `YYYY-M-D H:MM` form.

### Quest Reference Row (17 bytes)

| Offset  | Type | Field          | Notes                                                                   |
| ------- | ---- | -------------- | ----------------------------------------------------------------------- |
| `+0x00` | u16  | quest_chain_id | LOC type 18 `str_id1`; combines with `quest_id` to form quest key       |
| `+0x02` | u16  | quest_id       | LOC type 18 `str_id2`; combines with `quest_chain_id` to form quest key |
| `+0x04` | u32  | condition_index | String table index of the Korean condition line (`condition_kr`), the source of the LOC condition line |
| `+0x08` | u32  | hide_conditions_index | String table index of the hide condition script (`hide_conditions`), often the empty string; see String Table |
| `+0x0C` | u32  | visible_conditions_index | String table index of the visible condition script (`visible_conditions`), often the empty string; see String Table |
| `+0x10` | u8   | is_sub_quest   | `0` on every row here; `1` on 7 `mainquest.bss` rows                    |

Derived packed quest ID:

```text
packed_quest_id = (quest_id << 16) | quest_chain_id
```

### String Table (variable: 4 bytes + strings)

Follows the last group: a u32 `string_count`, then `string_count` entries, indexed from `0`. It is the counted string table other PABR `.bss` files end with (`exploration.bss`, `npcsimply.bss`, `menu.bss`), read by `_common/pabr_strings.py`.

| Offset  | Type               | Field        | Notes                                     |
| ------- | ------------------ | ------------ | ----------------------------------------- |
| `+0x00` | u32                | string_count | Number of entries                         |
| `+0x04` | pstr[string_count] | strings      | `is_wide` is `1` on every entry here: UTF-16-LE (`0` would be UTF-8); `length` is the text length in bytes, no terminator |


The table holds each distinct string once, in first-use order: the group name, then each row's condition line, hide condition and visible condition, then the trailer's dates. On client 3458 every entry is used (1,840 here). Index `0` is the first group's name, and the empty string sits where it is first used: index `2` here and in `mainquest.bss` and `recommendationquest.bss`, `31` in `repetitionquest.bss`. That is why the condition indexes repeat one value on so many rows.

The condition lines are the Korean source of the LOC lines and carry the same `<PAColor>` tags. The scripts are client condition calls separated by `;`, with `<or>` between alternatives and `!` for negation: `checkperiodbyGmt(0, 2019/9/4-00:00, 2019/9/25-09:00);`, `clearquest(40022,1);`, `progressquest(...)`, `getLevel()>59;`, `isContentsGroupOpen(0,2177);`, `checkClass(...)`, `getLifeLevel(6)>80;`. Across the four files:

- `visible_conditions` must hold for the quest to be listed: event periods, content groups, level and class checks, prerequisite quests (`mainquest.bss` quest 40022 / 2 needs `clearquest(40022,1);`), and `!clearquest` / `!progressquest` of the quest itself.
- `hide_conditions` takes the quest off the list when it holds: the other branches of a crossroad (7500 / 81 lists 7500 / 82), `do not accept Techthon and Quality Iron` (2001 / 138 lists 2001 / 137), and the other quests of a "once a week per Family" set. No level check ever appears in it.

The quest window (`panel_window_quest_all`) lists a quest of these groups only when `checkHideCondition()` is false and `checkVisibleCondition()` is true.

Calls across the four files on client 3458: `hide_conditions` holds `clearquest` 2,846 times and `progressquest` 1,990 times against 336 negated calls, and never `getLevel` or `checkperiodbyGmt`. `visible_conditions` holds `isContentsGroupOpen` 6,833 times, `checkperiodbyGmt` 5,494, `getLevel` 1,410 and a negated `clearquest` / `progressquest` 4,577 times.

Neither condition holds every check its LOC line names: of 496 `repetitionquest.bss` lines that start `from Lv. N`, 75 have the level check in a script. The rest is likely checked by the quest itself.

## Localization

LOC type `58` holds the English text of this list, keyed by the group's
`group_key`:

| Key                                              | Text                                         |
| ------------------------------------------------ | -------------------------------------------- |
| `str_id1 = group_key`, `str_id4 = 0`             | Group name, e.g. key 1 `[Event] Mastering Life Skills` |
| `str_id1 = packed_quest_id`, `str_id2 = group_key`, `str_id4 = 1` | The quest's condition line, e.g. `From <PAColor0xfff3d900>Lara <PAOldColor>during the event, once per Family` |

On client 3458 all 232 groups have a name (type 58 has 265, so some
belong to groups no longer in the file) and all 1,281 rows have a
condition line. A quest in two groups has a line under each key: quest
11060 / 1 sits in the groups with keys 2 (`[Event] Black Desert 2019
Halloween`) and 62 (`[Event] Black Desert 2020 Halloween`). Condition lines carry `<PAColor>`
tags; group names do not. The Korean names and condition lines in the
string table are the source of both, and the handler shows them where LOC has no row.

## Reference Rows

Client 3458:

| Group | Row | Group Key | Quest Chain ID | Quest ID | condition_index | hide_conditions_index | visible_conditions_index | Example LOC Title |
| ----: | --: | --------: | -------------: | -------: | --------------: | -------------: | -------------: | ----------------- |
| 0     | 0   | `1`       | `11059`        | `9`      | `1`        | `2`        | `2`        | `[Event] Love for Pets` |
| 0     | 1   | `1`       | `11059`        | `10`     | `1`        | `2`        | `2`        | `[Event] Savory Good Feed` |

## Notes

- Decompressed size is `820,905` bytes on client 3458 (`816,761` with 224 groups and 1,255 rows before 2026-09-27).
- 27 quests sit in two groups (29 before 2026-09-27); each copy has its own condition line in LOC.
- The string table indexes shift whenever a string is added earlier in the file, so `condition_index` / `hide_conditions_index` / `visible_conditions_index` are not stable across patches: quest `77129` had `condition_index = 899` before 2026-09-27 and `896` after.
- Earlier versions of this doc and the handler read a 10-byte first group header and a 23-byte later one: the previous group's trailer followed by the next group's header. The rows were the same. They called the row flag `flags`, called `condition_index` / `hide_conditions_index` / `visible_conditions_index` `sequence_a` / `sequence_b` / `sequence_c` and later `unknown_05` / `unknown_09` / `unknown_0d`, and named the header fields `header_flag`, `unknown_a` to `unknown_d`, `group_key_a` and `group_key_b`.
- Until 2026-10-15 the conditions were `script_1` (hide) and `script_2` (visible), shown as Ruled Out When* and Offered When* with the role marked as a guess, and `group_type` and `is_sub_quest` were `unknown_06` and `unknown_10`.
- Until client 3464 this doc and the handler read a u16 `quest_ref_count` plus a padding byte, a row that opened with a u8 `unknown_00`, and a trailer that opened with a zero byte. Group sizes were the same, but each row took the flag byte of the row before it. `mainquest.bss` decides it: the 7 rows with the flag set are 6603 / 2 to 8, the whole run that shares the `hide_conditions` `getknowledge(6392);<or>clearquest(21601,1);<or>!clearquest(351,1);`. The old reading flagged 6603 / 3 to 8 and 6002 / 13, which has another `hide_conditions`. The [calpheonlabs](https://github.com/marceloclp/calpheonlabs) `newquest.bss` page reads the layout the same way.

## Field Names

The 2016 client has no struct or loader for these lists. The server-side tables of the version 519 server emulator name every field: `<List>Quest_Table` (`<List>QuestGroupKey`, `QuestGroup`, `QuestID`, `AcceptConditionText`, `HideConditions`, `VisibleConditions`, `IsSubQuest`) and `Group_<List>Quest` (`<List>QuestGroupKey`, `<List>QuestType`, `<List>QuestGroupName`, `Desc`, and `StartDate` and `EndDate` for the event list), where `<List>` is `New`, `Main`, `Recommendation` or `Repetition`. Rows join on the group key and quest ID with client 3464:

| Field | Column | `newquest` | `mainquest` | `recommendationquest` | `repetitionquest` |
| ----- | ------ | ---------: | ----------: | --------------------: | ----------------: |
| shared rows | | 385 | 536 | 272 | 295 |
| condition_kr | `AcceptConditionText` | 160 | 171 | 156 | 55 |
| hide_conditions | `HideConditions` | 65 of 65 | 137 of 267 | 9 of 11 | 17 of 17 |
| visible_conditions | `VisibleConditions` | 144 of 175 | 131 of 131 | 4 of 211 | none set |
| is_sub_quest | `IsSubQuest` | none set | 7 of 7 | none set | none set |
| shared groups | | 43 | 12 | 24 | 20 |
| group_type | `<List>QuestType` | 3 of 3 | none set | 17 of 19 | none set |
| group_name_kr | `<List>QuestGroupName` | 43 | 8 | 4 | 0 |
| event_start, event_end | `StartDate`, `EndDate` | 38, 37 | - | - | - |

Counts with "of" are the rows where the server column is not empty or `0`. The low counts are text the client changed since: the server's `VisibleConditions` on 207 `recommendationquest` rows still checks levels the client dropped (`getLifeLevel(0)>9;getlevel()>19;` on 2100 / 115 to 118, where the client stores none), its `HideConditions` on 130 `mainquest` rows are longer versions of the client's (`clearquest(21401,1);<or>isContentsGroupOpen(0,110);!clearquest(4001,1);...` where 4001 / 1 to 4 store `!clearquest(4001,1);`), and Korean condition lines and group names were reworded.

The client Lua confirms the two condition roles: the quest window (`panel_window_quest_all`) lists a quest when `checkHideCondition()` is false and `checkVisibleCondition()` is true. `group_type` and `is_sub_quest` rest on the server columns alone; the Lua never calls a getter for either on these lists.

`text_no` belongs to the LOC type of its list: `58` in `newquest.bss`, `28` in `mainquest.bss`, `42` and `43` in the other two. No column of `Group_MainQuest` or `Group_NewQuest` fills it. The game code of client 1784 looks such a row up for every group under the list's LOC type, as it does for `quest.dbss` and `questgroup.dbss`. That the trailer is this row rests on its place at the end of the group and on `0` as its only value.

## Open Questions

### What Does `group_type` Select?

`0` on 227 of 232 groups here, and `1`, `2`, `6` or `8` on the rest (`[Hunting] Sniping, ...` 2, `Krogdalo's Three Seeds` 1, `[Season] Stronger Tuvala Gear` 8). In `recommendationquest.bss` it runs `0` to `8` and groups by theme ([Life] [Leap] gurus at 4 to 7, mounts and outfits at 2), so it may be a category or tab. The server calls it `NewQuestType`, but no Lua getter reads it, so which UI uses it is not confirmed.

### Duplicate Quest References

A quest in two groups has a condition line under both group keys, so a quest can be listed by two events (11060 / 1 in the 2019 and 2020 Halloween groups). Whether the game shows both copies at once is not confirmed.
