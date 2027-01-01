# `entercondition.bss` Format

## Purpose

What a character needs to enter a level: attack and defense limits, an item
grade check and, in the second group, a crystal check. Each level lists the keys of
its conditions, and a condition is a short script such as
`checkBattleStatCompare(0,>=,350);checkBattleStatCompare(1,>=,427)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records                         | Row bytes               |
| ------ | -------------- | -------------------- | ----- | ------------------------------- | ----------------------- |
| 1      | 3537 and later | `entercondition.bss` | 2,999 | 12 Condition, 2 Group, 22 Level | 21 to 25, 23 on average |

| Layout | File                 | Known           | Unknown      |
| ------ | -------------------- | --------------- | ------------ |
| 1      | `entercondition.bss` | 2,863 B (95.5%) | 136 B (4.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `d27addc505ea`  |
| 3561   | Layout 1 | `d27addc505ea`  |
| 3537   | Layout 1 | `d27addc505ea`  |
| 3483   | No file  | `d27addc505ea`  |
| 3482   | No file  | `d27addc505ea`  |
| 3474   | No file  | `d27addc505ea`  |
| 3473   | No file  | `d27addc505ea`  |
| 3464   | No file  | `d27addc505ea`  |
| 3458   | No file  | `d27addc505ea`  |
| 3454   | No file  | `d27addc505ea`  |
| 3444   | No file  | `d27addc505ea`  |
| 3435   | No file  | `d27addc505ea`  |
| 3426   | No file  | `d27addc505ea`  |
| 3418   | No file  | `d27addc505ea`  |
| 3412   | No file  | `d27addc505ea`  |
| 3402   | No file  | `d27addc505ea`  |
| 3396   | No file  | `d27addc505ea`  |
| 3387   | No file  | `d27addc505ea`  |
| 3381   | No file  | `d27addc505ea`  |
| 3373   | No file  | `d27addc505ea`  |
| 3364   | No file  | `d27addc505ea`  |
| 3356   | No file  | `d27addc505ea`  |
| 3349   | No file  | `d27addc505ea`  |
| 3342   | No file  | `d27addc505ea`  |
| 3335   | No file  | `d27addc505ea`  |
| 3326   | No file  | `d27addc505ea`  |
| 3321   | No file  | `d27addc505ea`  |
| 3314   | No file  | `d27addc505ea`  |
| 3303   | No file  | `d27addc505ea`  |
| 3302   | No file  | `d27addc505ea`  |
| 3293   | No file  | `d27addc505ea`  |
| 3283   | No file  | `d27addc505ea`  |
| 3275   | No file  | `d27addc505ea`  |
| 3267   | No file  | `d27addc505ea`  |
| 3258   | No file  | `d27addc505ea`  |
| 3251   | No file  | `d27addc505ea`  |
| 3242   | No file  | `d27addc505ea`  |
| 3235   | No file  | `d27addc505ea`  |
| 3229   | No file  | `d27addc505ea`  |
| 3212   | No file  | `d27addc505ea`  |
| 3203   | No file  | `d27addc505ea`  |
| 3193   | No file  | `d27addc505ea`  |
| 3186   | No file  | `d27addc505ea`  |
| 3177   | No file  | `d27addc505ea`  |
| 3169   | No file  | `d27addc505ea`  |
| 3158   | No file  | `d27addc505ea`  |
| 3151   | No file  | `d27addc505ea`  |
| 3144   | No file  | `d27addc505ea`  |
| 3133   | No file  | `d27addc505ea`  |
| 3125   | No file  | `d27addc505ea`  |
| 3118   | No file  | `d27addc505ea`  |
| 3111   | No file  | `d27addc505ea`  |
| 3103   | No file  | `d27addc505ea`  |
| 3095   | No file  | `d27addc505ea`  |
| 3086   | No file  | `d27addc505ea`  |
| 3072   | No file  | `d27addc505ea`  |
| 3062   | No file  | `d27addc505ea`  |
| 3052   | No file  | `d27addc505ea`  |
| 3045   | No file  | `d27addc505ea`  |
| 3037   | No file  | `d27addc505ea`  |
| 3030   | No file  | `d27addc505ea`  |
| 3021   | No file  | `d27addc505ea`  |
| 3012   | No file  | `d27addc505ea`  |
| 3002   | No file  | `d27addc505ea`  |
| 2995   | No file  | `d27addc505ea`  |
| 2987   | No file  | `d27addc505ea`  |
| 2978   | No file  | `d27addc505ea`  |
| 2970   | No file  | `d27addc505ea`  |
| 2959   | No file  | `d27addc505ea`  |
| 2951   | No file  | `d27addc505ea`  |
| 2942   | No file  | `d27addc505ea`  |
| 2935   | No file  | `d27addc505ea`  |
| 2932   | No file  | `d27addc505ea`  |
| 2923   | No file  | `d27addc505ea`  |
| 2919   | No file  | `d27addc505ea`  |
| 2907   | No file  | `d27addc505ea`  |
| 2900   | No file  | `d27addc505ea`  |
| 2891   | No file  | `d27addc505ea`  |
| 2882   | No file  | `d27addc505ea`  |
| 2872   | No file  | `d27addc505ea`  |
| 2863   | No file  | `d27addc505ea`  |
| 2855   | No file  | `d27addc505ea`  |
| 2849   | No file  | `d27addc505ea`  |
| 2844   | No file  | `d27addc505ea`  |
| 2834   | No file  | `d27addc505ea`  |
| 2825   | No file  | `d27addc505ea`  |
| 2819   | No file  | `d27addc505ea`  |
| 2811   | No file  | `d27addc505ea`  |
| 2803   | No file  | `d27addc505ea`  |
| 2794   | No file  | `d27addc505ea`  |
| 2783   | No file  | `d27addc505ea`  |
| 2774   | No file  | `d27addc505ea`  |
| 2765   | No file  | `d27addc505ea`  |
| 2756   | No file  | `d27addc505ea`  |
| 2750   | No file  | `d27addc505ea`  |
| 2743   | No file  | `d27addc505ea`  |
| 2736   | No file  | `d27addc505ea`  |
| 2726   | No file  | `d27addc505ea`  |
| 2717   | No file  | `d27addc505ea`  |
| 2709   | No file  | `d27addc505ea`  |
| 2703   | No file  | `d27addc505ea`  |
| 2695   | No file  | `d27addc505ea`  |
| 2684   | No file  | `d27addc505ea`  |
| 2672   | No file  | `d27addc505ea`  |
| 2665   | No file  | `d27addc505ea`  |
| 2657   | No file  | `d27addc505ea`  |
| 2649   | No file  | `d27addc505ea`  |
| 2644   | No file  | `d27addc505ea`  |
| 2637   | No file  | `d27addc505ea`  |
| 2629   | No file  | `d27addc505ea`  |
| 2619   | No file  | `d27addc505ea`  |
| 2612   | No file  | `d27addc505ea`  |
| 2606   | No file  | `d27addc505ea`  |
| 2602   | No file  | `d27addc505ea`  |
| 2601   | No file  | `d27addc505ea`  |
| 2592   | No file  | `d27addc505ea`  |
| 2583   | No file  | `d27addc505ea`  |
| 2575   | No file  | `d27addc505ea`  |
| 2567   | No file  | `d27addc505ea`  |
| 2560   | No file  | `d27addc505ea`  |
| 2553   | No file  | `d27addc505ea`  |
| 2545   | No file  | `d27addc505ea`  |
| 2538   | No file  | `d27addc505ea`  |
| 2529   | No file  | `d27addc505ea`  |
| 2519   | No file  | `d27addc505ea`  |
| 2513   | No file  | `d27addc505ea`  |
| 2510   | No file  | `d27addc505ea`  |
| 2507   | No file  | `d27addc505ea`  |
| 2503   | No file  | `d27addc505ea`  |
| 2498   | No file  | `d27addc505ea`  |
| 2492   | No file  | `d27addc505ea`  |
| 2487   | No file  | `d27addc505ea`  |
| 2480   | No file  | `d27addc505ea`  |
| 2474   | No file  | `d27addc505ea`  |
| 2468   | No file  | `d27addc505ea`  |
| 2460   | No file  | `d27addc505ea`  |
| 2453   | No file  | `d27addc505ea`  |
| 2444   | No file  | `d27addc505ea`  |
| 2438   | No file  | `d27addc505ea`  |
| 2434   | No file  | `d27addc505ea`  |
| 2429   | No file  | `d27addc505ea`  |
| 2421   | No file  | `d27addc505ea`  |
| 2414   | No file  | `d27addc505ea`  |
| 2407   | No file  | `d27addc505ea`  |
| 2401   | No file  | `d27addc505ea`  |
| 2397   | No file  | `d27addc505ea`  |
| 2393   | No file  | `d27addc505ea`  |
| 2384   | No file  | `d27addc505ea`  |
| 2378   | No file  | `d27addc505ea`  |
| 2372   | No file  | `d27addc505ea`  |
| 2358   | No file  | `d27addc505ea`  |
| 2352   | No file  | `d27addc505ea`  |
| 2347   | No file  | `d27addc505ea`  |
| 2343   | No file  | `d27addc505ea`  |
| 2335   | No file  | `d27addc505ea`  |
| 2327   | No file  | `d27addc505ea`  |
| 2324   | No file  | `d27addc505ea`  |
| 2319   | No file  | `d27addc505ea`  |
| 2313   | No file  | `d27addc505ea`  |
| 2308   | No file  | `d27addc505ea`  |
| 2302   | No file  | `d27addc505ea`  |
| 2295   | No file  | `d27addc505ea`  |
| 2290   | No file  | `d27addc505ea`  |
| 2284   | No file  | `d27addc505ea`  |
| 2276   | No file  | `d27addc505ea`  |
| 2269   | No file  | `d27addc505ea`  |
| 2259   | No file  | `d27addc505ea`  |
| 2250   | No file  | `d27addc505ea`  |
| 2243   | No file  | `d27addc505ea`  |
| 2235   | No file  | `d27addc505ea`  |
| 2229   | No file  | `d27addc505ea`  |
| 2224   | No file  | `d27addc505ea`  |
| 2218   | No file  | `d27addc505ea`  |
| 2215   | No file  | `d27addc505ea`  |
| 2207   | No file  | `d27addc505ea`  |
| 2203   | No file  | `d27addc505ea`  |
| 2196   | No file  | `d27addc505ea`  |
| 2192   | No file  | `d27addc505ea`  |
| 2189   | No file  | `d27addc505ea`  |
| 2183   | No file  | `d27addc505ea`  |
| 2179   | No file  | `d27addc505ea`  |
| 2171   | No file  | `d27addc505ea`  |
| 2163   | No file  | `d27addc505ea`  |
| 2156   | No file  | `d27addc505ea`  |
| 2151   | No file  | `d27addc505ea`  |
| 2147   | No file  | `d27addc505ea`  |
| 2142   | No file  | `d27addc505ea`  |
| 2138   | No file  | `d27addc505ea`  |
| 2134   | No file  | `d27addc505ea`  |
| 2130   | No file  | `d27addc505ea`  |
| 2122   | No file  | `d27addc505ea`  |
| 2107   | No file  | `d27addc505ea`  |
| 2098   | No file  | `d27addc505ea`  |
| 2089   | No file  | `d27addc505ea`  |
| 2081   | No file  | `d27addc505ea`  |
| 2073   | No file  | `d27addc505ea`  |
| 2067   | No file  | `d27addc505ea`  |
| 2063   | No file  | `d27addc505ea`  |
| 2059   | No file  | `d27addc505ea`  |
| 2052   | No file  | `d27addc505ea`  |
| 2044   | No file  | `d27addc505ea`  |
| 2039   | No file  | `d27addc505ea`  |
| 2032   | No file  | `d27addc505ea`  |
| 2025   | No file  | `d27addc505ea`  |
| 2011   | No file  | `d27addc505ea`  |
| 2005   | No file  | `d27addc505ea`  |
| 2000   | No file  | `d27addc505ea`  |
| 1996   | No file  | `d27addc505ea`  |
| 1991   | No file  | `d27addc505ea`  |
| 1985   | No file  | `d27addc505ea`  |
| 1980   | No file  | `d27addc505ea`  |
| 1969   | No file  | `d27addc505ea`  |
| 1964   | No file  | `d27addc505ea`  |
| 1958   | No file  | `d27addc505ea`  |
| 1950   | No file  | `d27addc505ea`  |
| 1945   | No file  | `d27addc505ea`  |
| 1937   | No file  | `d27addc505ea`  |
| 1933   | No file  | `d27addc505ea`  |
| 1927   | No file  | `d27addc505ea`  |
| 1921   | No file  | `d27addc505ea`  |
| 1914   | No file  | `d27addc505ea`  |
| 1908   | No file  | `d27addc505ea`  |
| 1897   | No file  | `d27addc505ea`  |
| 1892   | No file  | `d27addc505ea`  |
| 1886   | No file  | `d27addc505ea`  |
| 1881   | No file  | `d27addc505ea`  |
| 1871   | No file  | `d27addc505ea`  |
| 1866   | No file  | `d27addc505ea`  |
| 1862   | No file  | `d27addc505ea`  |
| 1854   | No file  | `d27addc505ea`  |
| 1846   | No file  | `d27addc505ea`  |
| 1838   | No file  | `d27addc505ea`  |
| 1832   | No file  | `d27addc505ea`  |
| 1826   | No file  | `d27addc505ea`  |
| 1822   | No file  | `d27addc505ea`  |
| 1818   | No file  | `d27addc505ea`  |
| 1804   | No file  | `d27addc505ea`  |
| 1794   | No file  | `d27addc505ea`  |
| 1790   | No file  | `d27addc505ea`  |
| 1784   | No file  | `d27addc505ea`  |
| 1774   | No file  | `d27addc505ea`  |
| 1771   | No file  | `d27addc505ea`  |
| 1762   | No file  | `d27addc505ea`  |
| 1759   | No file  | `d27addc505ea`  |
| 1754   | No file  | `d27addc505ea`  |
| 1749   | No file  | `d27addc505ea`  |
| 1743   | No file  | `d27addc505ea`  |
| 1737   | No file  | `d27addc505ea`  |
| 1731   | No file  | `d27addc505ea`  |
| 1725   | No file  | `d27addc505ea`  |
| 1717   | No file  | `d27addc505ea`  |
| 1710   | No file  | `d27addc505ea`  |
| 1704   | No file  | `d27addc505ea`  |
| 1698   | No file  | `d27addc505ea`  |
| 1690   | No file  | `d27addc505ea`  |
| 1685   | No file  | `d27addc505ea`  |
| 1680   | No file  | `d27addc505ea`  |
| 1674   | No file  | `d27addc505ea`  |
| 1668   | No file  | `d27addc505ea`  |
| 1659   | No file  | `d27addc505ea`  |
| 1649   | No file  | `d27addc505ea`  |
| 1642   | No file  | `d27addc505ea`  |
| 1636   | No file  | `d27addc505ea`  |
| 1628   | No file  | `d27addc505ea`  |
| 1622   | No file  | `d27addc505ea`  |
| 1614   | No file  | `d27addc505ea`  |
| 1608   | No file  | `d27addc505ea`  |
| 1602   | No file  | `d27addc505ea`  |
| 1598   | No file  | `d27addc505ea`  |
| 1594   | No file  | `d27addc505ea`  |
| 1590   | No file  | `d27addc505ea`  |
| 1587   | No file  | `d27addc505ea`  |
| 1584   | No file  | `d27addc505ea`  |
| 1579   | No file  | `d27addc505ea`  |
| 1572   | No file  | `d27addc505ea`  |
| 1565   | No file  | `d27addc505ea`  |
| 1559   | No file  | `d27addc505ea`  |
| 1554   | No file  | `d27addc505ea`  |
| 1547   | No file  | `d27addc505ea`  |
| 1537   | No file  | `d27addc505ea`  |
| 1529   | No file  | `d27addc505ea`  |
| 1524   | No file  | `d27addc505ea`  |
| 1519   | No file  | `d27addc505ea`  |
| 1509   | No file  | `d27addc505ea`  |
| 1506   | No file  | `d27addc505ea`  |
| 1504   | No file  | `d27addc505ea`  |
| 1500   | No file  | `d27addc505ea`  |
| 1493   | No file  | `d27addc505ea`  |
| 1489   | No file  | `d27addc505ea`  |
| 1485   | No file  | `d27addc505ea`  |
| 1481   | No file  | `d27addc505ea`  |
| 1474   | No file  | `d27addc505ea`  |
| 1466   | No file  | `d27addc505ea`  |
| 1462   | No file  | `d27addc505ea`  |
| 1459   | No file  | `d27addc505ea`  |
| 1453   | No file  | `d27addc505ea`  |
| 1450   | No file  | `d27addc505ea`  |
| 1445   | No file  | `d27addc505ea`  |
| 1439   | No file  | `d27addc505ea`  |
| 1433   | No file  | `d27addc505ea`  |
| 1430   | No file  | `d27addc505ea`  |
| 1426   | No file  | `d27addc505ea`  |
| 1421   | No file  | `d27addc505ea`  |
| 1417   | No file  | `d27addc505ea`  |
| 1416   | No file  | `d27addc505ea`  |
| 1409   | No file  | `d27addc505ea`  |
| 1405   | No file  | `d27addc505ea`  |
| 1401   | No file  | `d27addc505ea`  |
| 1396   | No file  | `d27addc505ea`  |
| 1391   | No file  | `d27addc505ea`  |
| 1390   | No file  | `d27addc505ea`  |
| 1386   | No file  | `d27addc505ea`  |
| 1381   | No file  | `d27addc505ea`  |
| 1379   | No file  | `d27addc505ea`  |
| 1372   | No file  | `d27addc505ea`  |
| 1366   | No file  | `d27addc505ea`  |
| 1364   | No file  | `d27addc505ea`  |
| 1363   | No file  | `d27addc505ea`  |
| 1360   | No file  | `d27addc505ea`  |
| 1358   | No file  | `d27addc505ea`  |
| 1355   | No file  | `d27addc505ea`  |
| 1351   | No file  | `d27addc505ea`  |
| 1348   | No file  | `d27addc505ea`  |
| 1346   | No file  | `d27addc505ea`  |
| 1341   | No file  | `d27addc505ea`  |
| 1340   | No file  | `d27addc505ea`  |
| 1338   | No file  | `d27addc505ea`  |
| 1335   | No file  | `d27addc505ea`  |
| 1333   | No file  | `d27addc505ea`  |
| 1329   | No file  | `d27addc505ea`  |
| 1327   | No file  | `d27addc505ea`  |
| 1324   | No file  | `d27addc505ea`  |
| 1321   | No file  | `d27addc505ea`  |
| 1319   | No file  | `d27addc505ea`  |
| 1318   | No file  | `d27addc505ea`  |
| 1316   | No file  | `d27addc505ea`  |
| 1313   | No file  | `d27addc505ea`  |
| 1311   | No file  | `d27addc505ea`  |
| 1309   | No file  | `d27addc505ea`  |
| 1304   | No file  | `d27addc505ea`  |
| 1292   | No file  | `d27addc505ea`  |
| 1286   | No file  | `d27addc505ea`  |
| 1280   | No file  | `d27addc505ea`  |
| 1276   | No file  | `d27addc505ea`  |
| 1267   | No file  | `d27addc505ea`  |
| 1261   | No file  | `d27addc505ea`  |
| 1256   | No file  | `d27addc505ea`  |
| 1250   | No file  | `d27addc505ea`  |
| 1246   | No file  | `d27addc505ea`  |
| 1239   | No file  | `d27addc505ea`  |
| 1230   | No file  | `d27addc505ea`  |
| 1226   | No file  | `d27addc505ea`  |
| 1220   | No file  | `d27addc505ea`  |
| 1217   | No file  | `d27addc505ea`  |
| 1211   | No file  | `d27addc505ea`  |
| 1210   | No file  | `d27addc505ea`  |
| 1208   | No file  | `d27addc505ea`  |
| 1203   | No file  | `d27addc505ea`  |
| 1197   | No file  | `d27addc505ea`  |
| 1194   | No file  | `d27addc505ea`  |
| 1192   | No file  | `d27addc505ea`  |
| 1187   | No file  | `d27addc505ea`  |
| 1183   | No file  | `d27addc505ea`  |
| 1177   | No file  | `d27addc505ea`  |
| 1173   | No file  | `d27addc505ea`  |
| 1167   | No file  | `d27addc505ea`  |
| 1164   | No file  | `d27addc505ea`  |
| 1156   | No file  | `d27addc505ea`  |
| 1149   | No file  | `d27addc505ea`  |
| 1144   | No file  | `d27addc505ea`  |
| 1137   | No file  | `d27addc505ea`  |
| 1132   | No file  | `d27addc505ea`  |
| 1127   | No file  | `d27addc505ea`  |
| 1122   | No file  | `d27addc505ea`  |
| 1118   | No file  | `d27addc505ea`  |
| 1114   | No file  | `d27addc505ea`  |
| 1109   | No file  | `d27addc505ea`  |
| 1102   | No file  | `d27addc505ea`  |
| 1096   | No file  | `d27addc505ea`  |
| 1088   | No file  | `d27addc505ea`  |
| 1081   | No file  | `d27addc505ea`  |
| 1076   | No file  | `d27addc505ea`  |
| 1069   | No file  | `d27addc505ea`  |
| 1064   | No file  | `d27addc505ea`  |
| 1058   | No file  | `d27addc505ea`  |
| 1051   | No file  | `d27addc505ea`  |
| 1044   | No file  | `d27addc505ea`  |
| 1036   | No file  | `d27addc505ea`  |
| 1026   | No file  | `d27addc505ea`  |
| 1016   | No file  | `d27addc505ea`  |
| 1009   | No file  | `d27addc505ea`  |
| 1005   | No file  | `d27addc505ea`  |
| 1000   | No file  | `d27addc505ea`  |
| 998    | No file  | `d27addc505ea`  |
| 990    | No file  | `d27addc505ea`  |
| 979    | No file  | `d27addc505ea`  |
| 972    | No file  | `d27addc505ea`  |
| 963    | No file  | `d27addc505ea`  |
| 955    | No file  | `d27addc505ea`  |
| 946    | No file  | `d27addc505ea`  |
| 938    | No file  | `d27addc505ea`  |
| 927    | No file  | `d27addc505ea`  |
| 911    | No file  | `d27addc505ea`  |
| 904    | No file  | `d27addc505ea`  |
| 899    | No file  | `d27addc505ea`  |
| 894    | No file  | `d27addc505ea`  |
| 885    | No file  | `d27addc505ea`  |
| 879    | No file  | `d27addc505ea`  |
| 872    | No file  | `d27addc505ea`  |
| 864    | No file  | `d27addc505ea`  |
| 855    | No file  | `d27addc505ea`  |
| 853    | No file  | `d27addc505ea`  |
| 845    | No file  | `d27addc505ea`  |
| 837    | No file  | `d27addc505ea`  |
| 829    | No file  | `d27addc505ea`  |
| 822    | No file  | `d27addc505ea`  |
| 814    | No file  | `d27addc505ea`  |
| 805    | No file  | `d27addc505ea`  |
| 794    | No file  | `d27addc505ea`  |
| 787    | No file  | `d27addc505ea`  |
| 780    | No file  | `d27addc505ea`  |
| 771    | No file  | `d27addc505ea`  |
| 760    | No file  | `d27addc505ea`  |
| 748    | No file  | `d27addc505ea`  |
| 741    | No file  | `d27addc505ea`  |
| 736    | No file  | `d27addc505ea`  |
| 731    | No file  | `d27addc505ea`  |
| 723    | No file  | `d27addc505ea`  |
| 711    | No file  | `d27addc505ea`  |
| 707    | No file  | `d27addc505ea`  |
| 697    | No file  | `d27addc505ea`  |
| 689    | No file  | `d27addc505ea`  |
| 683    | No file  | `d27addc505ea`  |
| 678    | No file  | `d27addc505ea`  |
| 670    | No file  | `d27addc505ea`  |
| 661    | No file  | `d27addc505ea`  |
| 656    | No file  | `d27addc505ea`  |
| 652    | No file  | `d27addc505ea`  |
| 643    | No file  | `d27addc505ea`  |
| 637    | No file  | `d27addc505ea`  |
| 630    | No file  | `d27addc505ea`  |
| 627    | No file  | `d27addc505ea`  |
| 621    | No file  | `d27addc505ea`  |
| 617    | No file  | `d27addc505ea`  |
| 615    | No file  | `d27addc505ea`  |
| 606    | No file  | `d27addc505ea`  |
| 599    | No file  | `d27addc505ea`  |
| 592    | No file  | `d27addc505ea`  |
| 586    | No file  | `d27addc505ea`  |
| 577    | No file  | `d27addc505ea`  |
| 569    | No file  | `d27addc505ea`  |
| 561    | No file  | `d27addc505ea`  |
| 554    | No file  | `d27addc505ea`  |
| 542    | No file  | `d27addc505ea`  |
| 532    | No file  | `d27addc505ea`  |
| 531    | No file  | `d27addc505ea`  |
| 526    | No file  | `d27addc505ea`  |
| 521    | No file  | `d27addc505ea`  |
| 517    | No file  | `d27addc505ea`  |
| 510    | No file  | `d27addc505ea`  |
| 508    | No file  | `d27addc505ea`  |
| 504    | No file  | `d27addc505ea`  |
| 497    | No file  | `d27addc505ea`  |
| 491    | No file  | `d27addc505ea`  |
| 485    | No file  | `d27addc505ea`  |
| 478    | No file  | `d27addc505ea`  |
| 472    | No file  | `d27addc505ea`  |
| 466    | No file  | `d27addc505ea`  |
| 457    | No file  | `d27addc505ea`  |
| 452    | No file  | `d27addc505ea`  |
| 449    | No file  | `d27addc505ea`  |
| 435    | No file  | `d27addc505ea`  |

<!-- versions:end -->

## Companion Files

The handler reads no companion files.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type                       | Field              | Notes |
| ------------------- | -------------------------- | ------------------ | ----- |
| `+0x00`             | char[4]                    | magic              | `PABR` (ASCII) |
| `+0x04`             | u32                        | condition_count    | Number of conditions, `12` on client 3561 |
| `+0x08`             | Condition[condition_count] | conditions         | See Condition |
| `conditions+0x00`   | u32                        | group_count        | Number of groups, `2` on client 3561 |
| `conditions+0x04`   | Group[group_count]         | groups             | See Group |
| `groups+0x00`       | String Table               | string_table       | See String Table |
| `string_table+0x00` | u32                        | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32                        | zero               | Always `0` |

### Condition (12 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u32  | key        | Condition key: `0` to `9`, `20` and `100` on client 3561 |
| `+0x04` | u32  | unknown_04 | The same on keys `0` to `9`, another value on `20` and on `100`. See Open Questions |
| `+0x08` | u32  | script_ref | Index into `strings`: the condition script |

### Group (variable: 4 bytes + levels)

| Offset  | Type               | Field       | Notes |
| ------- | ------------------ | ----------- | ----- |
| `+0x00` | u32                | level_count | `11` in both groups of client 3561 |
| `+0x04` | Level[level_count] | levels      | See Level |

### Level (variable: 13 bytes + condition keys)

| Offset  | Type                     | Field               | Notes |
| ------- | ------------------------ | ------------------- | ----- |
| `+0x00` | i32                      | level               | `-1` to `9` |
| `+0x04` | u8                       | group               | Index of the group the level is in |
| `+0x05` | u32                      | unknown_05          | `12` on every level of client 3561, also the number of conditions |
| `+0x09` | u32                      | condition_key_count | `2` in group `0`, `3` in group `1` |
| `+0x0D` | u32[condition_key_count] | condition_keys      | `key` of each condition the level asks for |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | Number of strings |
| `+0x04` | pstr[string_count] | strings      | Each text is stored once |

## Conditions

The 12 conditions of client 3561. `checkBattleStatCompare` takes a stat index,
a comparison and a value.

| Key | Script |
| --- | ----- |
| 0   | `checkBattleStatCompare(0,>=,350);checkBattleStatCompare(1,>=,427)` |
| 1   | `checkBattleStatCompare(0,>=,375);checkBattleStatCompare(1,>=,440)` |
| 2   | `checkBattleStatCompare(0,>=,385);checkBattleStatCompare(1,>=,445)` |
| 3   | `checkBattleStatCompare(0,>=,390);checkBattleStatCompare(1,>=,450)` |
| 4   | `checkBattleStatCompare(0,>=,395);checkBattleStatCompare(1,>=,460)` |
| 5   | `checkBattleStatCompare(0,>=,405);checkBattleStatCompare(1,>=,485)` |
| 6   | `checkBattleStatCompare(0,>=,410);checkBattleStatCompare(1,>=,490)` |
| 7   | `checkBattleStatCompare(0,>=,415);checkBattleStatCompare(1,>=,495)` |
| 8   | `checkBattleStatCompare(0,>=,420);checkBattleStatCompare(1,>=,505)` |
| 9   | `checkBattleStatCompare(0,>=,428);checkBattleStatCompare(1,>=,520)` |
| 20  | `checkItemGradeType(4,13)` |
| 100 | A list of `checkEquipJewel(<item key>,==,0)`, from item `15264` on |

Level `k` of group `0` asks for keys `20` and `k`, and the same level of group
`1` also for key `100`. Level `-1` uses key `0`, as level `0` does.

## Open Questions

### What the Levels and Groups Belong To

The file does not name the content it guards. The only script of client 3561
with a matching name is `panel_widget_personalfield_all.luac`, whose window has
a `StaticText_EnterCondition` control, and it does not read this table.

### `unknown_04` of a Condition

The value goes with the function of the script: `0x35060956` on the ten
`checkBattleStatCompare` conditions, `0xB96A222F` on `checkItemGradeType` and
`0x2FC12CEE` on `checkEquipJewel`. It is not the client's string hash of the
function name.
