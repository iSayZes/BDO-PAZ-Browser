# `siegegovernorcarriagespawn.bss` Format

## Purpose

The Conquest War supply wagon spawns per territory: rows of the wagon's
character key, the territory key, a start time, an action index, a u32,
a maximum term and a list of spawn position indexes into
[`siegegovernorcarriagespawnposition.bss`](siegegovernorcarriagespawnposition_bss.md).
On client 3482 the three rows are Calpheon, Mediah and Valencia, each
with the Military Supply Wagon (`59670`) and three positions.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `siegegovernorcarriagespawn.bss` | 158   | 3 Row   | 46        |
| 1      | 1743 to 3537   | `siegegovernorcarriagespawn.bss` | 152   | 3 Row   | 44        |

| Layout | File                             | Known         | Unknown     |
| ------ | -------------------------------- | ------------- | ----------- |
| 2      | `siegegovernorcarriagespawn.bss` | 146 B (92.4%) | 12 B (7.6%) |
| 1      | `siegegovernorcarriagespawn.bss` | 140 B (92.1%) | 12 B (7.9%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `24952229700a`  |
| 3537   | Layout 1 | `24952229700a`  |
| 3483   | Layout 1 | `24952229700a`  |
| 3482   | Layout 1 | `24952229700a`  |
| 3474   | Layout 1 | `24952229700a`  |
| 3473   | Layout 1 | `24952229700a`  |
| 3464   | Layout 1 | `24952229700a`  |
| 3458   | Layout 1 | `24952229700a`  |
| 3454   | Layout 1 | `24952229700a`  |
| 3444   | Layout 1 | `24952229700a`  |
| 3435   | Layout 1 | `24952229700a`  |
| 3426   | Layout 1 | `24952229700a`  |
| 3418   | Layout 1 | `24952229700a`  |
| 3412   | Layout 1 | `24952229700a`  |
| 3402   | Layout 1 | `24952229700a`  |
| 3396   | Layout 1 | `24952229700a`  |
| 3387   | Layout 1 | `24952229700a`  |
| 3381   | Layout 1 | `24952229700a`  |
| 3373   | Layout 1 | `24952229700a`  |
| 3364   | Layout 1 | `24952229700a`  |
| 3356   | Layout 1 | `24952229700a`  |
| 3349   | Layout 1 | `24952229700a`  |
| 3342   | Layout 1 | `24952229700a`  |
| 3335   | Layout 1 | `24952229700a`  |
| 3326   | Layout 1 | `24952229700a`  |
| 3321   | Layout 1 | `24952229700a`  |
| 3314   | Layout 1 | `24952229700a`  |
| 3303   | Layout 1 | `24952229700a`  |
| 3302   | Layout 1 | `24952229700a`  |
| 3293   | Layout 1 | `24952229700a`  |
| 3283   | Layout 1 | `24952229700a`  |
| 3275   | Layout 1 | `24952229700a`  |
| 3267   | Layout 1 | `24952229700a`  |
| 3258   | Layout 1 | `24952229700a`  |
| 3251   | Layout 1 | `24952229700a`  |
| 3242   | Layout 1 | `24952229700a`  |
| 3235   | Layout 1 | `24952229700a`  |
| 3229   | Layout 1 | `24952229700a`  |
| 3212   | Layout 1 | `24952229700a`  |
| 3203   | Layout 1 | `24952229700a`  |
| 3193   | Layout 1 | `24952229700a`  |
| 3186   | Layout 1 | `24952229700a`  |
| 3177   | Layout 1 | `24952229700a`  |
| 3169   | Layout 1 | `24952229700a`  |
| 3158   | Layout 1 | `24952229700a`  |
| 3151   | Layout 1 | `24952229700a`  |
| 3144   | Layout 1 | `24952229700a`  |
| 3133   | Layout 1 | `24952229700a`  |
| 3125   | Layout 1 | `24952229700a`  |
| 3118   | Layout 1 | `24952229700a`  |
| 3111   | Layout 1 | `24952229700a`  |
| 3103   | Layout 1 | `24952229700a`  |
| 3095   | Layout 1 | `24952229700a`  |
| 3086   | Layout 1 | `24952229700a`  |
| 3072   | Layout 1 | `24952229700a`  |
| 3062   | Layout 1 | `24952229700a`  |
| 3052   | Layout 1 | `24952229700a`  |
| 3045   | Layout 1 | `24952229700a`  |
| 3037   | Layout 1 | `24952229700a`  |
| 3030   | Layout 1 | `24952229700a`  |
| 3021   | Layout 1 | `24952229700a`  |
| 3012   | Layout 1 | `24952229700a`  |
| 3002   | Layout 1 | `24952229700a`  |
| 2995   | Layout 1 | `24952229700a`  |
| 2987   | Layout 1 | `24952229700a`  |
| 2978   | Layout 1 | `24952229700a`  |
| 2970   | Layout 1 | `24952229700a`  |
| 2959   | Layout 1 | `24952229700a`  |
| 2951   | Layout 1 | `24952229700a`  |
| 2942   | Layout 1 | `24952229700a`  |
| 2935   | Layout 1 | `24952229700a`  |
| 2932   | Layout 1 | `24952229700a`  |
| 2923   | Layout 1 | `24952229700a`  |
| 2919   | Layout 1 | `24952229700a`  |
| 2907   | Layout 1 | `24952229700a`  |
| 2900   | Layout 1 | `24952229700a`  |
| 2891   | Layout 1 | `24952229700a`  |
| 2882   | Layout 1 | `24952229700a`  |
| 2872   | Layout 1 | `24952229700a`  |
| 2863   | Layout 1 | `24952229700a`  |
| 2855   | Layout 1 | `24952229700a`  |
| 2849   | Layout 1 | `24952229700a`  |
| 2844   | Layout 1 | `24952229700a`  |
| 2834   | Layout 1 | `24952229700a`  |
| 2825   | Layout 1 | `24952229700a`  |
| 2819   | Layout 1 | `24952229700a`  |
| 2811   | Layout 1 | `24952229700a`  |
| 2803   | Layout 1 | `24952229700a`  |
| 2794   | Layout 1 | `24952229700a`  |
| 2783   | Layout 1 | `24952229700a`  |
| 2774   | Layout 1 | `24952229700a`  |
| 2765   | Layout 1 | `24952229700a`  |
| 2756   | Layout 1 | `24952229700a`  |
| 2750   | Layout 1 | `24952229700a`  |
| 2743   | Layout 1 | `24952229700a`  |
| 2736   | Layout 1 | `24952229700a`  |
| 2726   | Layout 1 | `24952229700a`  |
| 2717   | Layout 1 | `24952229700a`  |
| 2709   | Layout 1 | `24952229700a`  |
| 2703   | Layout 1 | `24952229700a`  |
| 2695   | Layout 1 | `24952229700a`  |
| 2684   | Layout 1 | `24952229700a`  |
| 2672   | Layout 1 | `24952229700a`  |
| 2665   | Layout 1 | `24952229700a`  |
| 2657   | Layout 1 | `24952229700a`  |
| 2649   | Layout 1 | `24952229700a`  |
| 2644   | Layout 1 | `24952229700a`  |
| 2637   | Layout 1 | `24952229700a`  |
| 2629   | Layout 1 | `24952229700a`  |
| 2619   | Layout 1 | `24952229700a`  |
| 2612   | Layout 1 | `24952229700a`  |
| 2606   | Layout 1 | `24952229700a`  |
| 2602   | Layout 1 | `24952229700a`  |
| 2601   | Layout 1 | `24952229700a`  |
| 2592   | Layout 1 | `24952229700a`  |
| 2583   | Layout 1 | `24952229700a`  |
| 2575   | Layout 1 | `24952229700a`  |
| 2567   | Layout 1 | `24952229700a`  |
| 2560   | Layout 1 | `24952229700a`  |
| 2553   | Layout 1 | `24952229700a`  |
| 2545   | Layout 1 | `24952229700a`  |
| 2538   | Layout 1 | `24952229700a`  |
| 2529   | Layout 1 | `24952229700a`  |
| 2519   | Layout 1 | `24952229700a`  |
| 2513   | Layout 1 | `24952229700a`  |
| 2510   | Layout 1 | `24952229700a`  |
| 2507   | Layout 1 | `24952229700a`  |
| 2503   | Layout 1 | `24952229700a`  |
| 2498   | Layout 1 | `24952229700a`  |
| 2492   | Layout 1 | `24952229700a`  |
| 2487   | Layout 1 | `24952229700a`  |
| 2480   | Layout 1 | `24952229700a`  |
| 2474   | Layout 1 | `24952229700a`  |
| 2468   | Layout 1 | `24952229700a`  |
| 2460   | Layout 1 | `24952229700a`  |
| 2453   | Layout 1 | `24952229700a`  |
| 2444   | Layout 1 | `24952229700a`  |
| 2438   | Layout 1 | `24952229700a`  |
| 2434   | Layout 1 | `24952229700a`  |
| 2429   | Layout 1 | `24952229700a`  |
| 2421   | Layout 1 | `24952229700a`  |
| 2414   | Layout 1 | `24952229700a`  |
| 2407   | Layout 1 | `24952229700a`  |
| 2401   | Layout 1 | `24952229700a`  |
| 2397   | Layout 1 | `24952229700a`  |
| 2393   | Layout 1 | `24952229700a`  |
| 2384   | Layout 1 | `24952229700a`  |
| 2378   | Layout 1 | `24952229700a`  |
| 2372   | Layout 1 | `24952229700a`  |
| 2358   | Layout 1 | `24952229700a`  |
| 2352   | Layout 1 | `24952229700a`  |
| 2347   | Layout 1 | `24952229700a`  |
| 2343   | Layout 1 | `24952229700a`  |
| 2335   | Layout 1 | `24952229700a`  |
| 2327   | Layout 1 | `24952229700a`  |
| 2324   | Layout 1 | `24952229700a`  |
| 2319   | Layout 1 | `24952229700a`  |
| 2313   | Layout 1 | `24952229700a`  |
| 2308   | Layout 1 | `24952229700a`  |
| 2302   | Layout 1 | `24952229700a`  |
| 2295   | Layout 1 | `24952229700a`  |
| 2290   | Layout 1 | `24952229700a`  |
| 2284   | Layout 1 | `24952229700a`  |
| 2276   | Layout 1 | `24952229700a`  |
| 2269   | Layout 1 | `24952229700a`  |
| 2259   | Layout 1 | `24952229700a`  |
| 2250   | Layout 1 | `24952229700a`  |
| 2243   | Layout 1 | `24952229700a`  |
| 2235   | Layout 1 | `24952229700a`  |
| 2229   | Layout 1 | `24952229700a`  |
| 2224   | Layout 1 | `24952229700a`  |
| 2218   | Layout 1 | `24952229700a`  |
| 2215   | Layout 1 | `24952229700a`  |
| 2207   | Layout 1 | `24952229700a`  |
| 2203   | Layout 1 | `24952229700a`  |
| 2196   | Layout 1 | `24952229700a`  |
| 2192   | Layout 1 | `24952229700a`  |
| 2189   | Layout 1 | `24952229700a`  |
| 2183   | Layout 1 | `24952229700a`  |
| 2179   | Layout 1 | `24952229700a`  |
| 2171   | Layout 1 | `24952229700a`  |
| 2163   | Layout 1 | `24952229700a`  |
| 2156   | Layout 1 | `24952229700a`  |
| 2151   | Layout 1 | `24952229700a`  |
| 2147   | Layout 1 | `24952229700a`  |
| 2142   | Layout 1 | `24952229700a`  |
| 2138   | Layout 1 | `24952229700a`  |
| 2134   | Layout 1 | `24952229700a`  |
| 2130   | Layout 1 | `24952229700a`  |
| 2122   | Layout 1 | `24952229700a`  |
| 2107   | Layout 1 | `24952229700a`  |
| 2098   | Layout 1 | `24952229700a`  |
| 2089   | Layout 1 | `24952229700a`  |
| 2081   | Layout 1 | `24952229700a`  |
| 2073   | Layout 1 | `24952229700a`  |
| 2067   | Layout 1 | `24952229700a`  |
| 2063   | Layout 1 | `24952229700a`  |
| 2059   | Layout 1 | `24952229700a`  |
| 2052   | Layout 1 | `24952229700a`  |
| 2044   | Layout 1 | `24952229700a`  |
| 2039   | Layout 1 | `24952229700a`  |
| 2032   | Layout 1 | `24952229700a`  |
| 2025   | Layout 1 | `24952229700a`  |
| 2011   | Layout 1 | `24952229700a`  |
| 2005   | Layout 1 | `24952229700a`  |
| 2000   | Layout 1 | `24952229700a`  |
| 1996   | Layout 1 | `24952229700a`  |
| 1991   | Layout 1 | `24952229700a`  |
| 1985   | Layout 1 | `24952229700a`  |
| 1980   | Layout 1 | `24952229700a`  |
| 1969   | Layout 1 | `24952229700a`  |
| 1964   | Layout 1 | `24952229700a`  |
| 1958   | Layout 1 | `24952229700a`  |
| 1950   | Layout 1 | `24952229700a`  |
| 1945   | Layout 1 | `24952229700a`  |
| 1937   | Layout 1 | `24952229700a`  |
| 1933   | Layout 1 | `24952229700a`  |
| 1927   | Layout 1 | `24952229700a`  |
| 1921   | Layout 1 | `24952229700a`  |
| 1914   | Layout 1 | `24952229700a`  |
| 1908   | Layout 1 | `24952229700a`  |
| 1897   | Layout 1 | `24952229700a`  |
| 1892   | Layout 1 | `24952229700a`  |
| 1886   | Layout 1 | `24952229700a`  |
| 1881   | Layout 1 | `24952229700a`  |
| 1871   | Layout 1 | `24952229700a`  |
| 1866   | Layout 1 | `24952229700a`  |
| 1862   | Layout 1 | `24952229700a`  |
| 1854   | Layout 1 | `24952229700a`  |
| 1846   | Layout 1 | `24952229700a`  |
| 1838   | Layout 1 | `24952229700a`  |
| 1832   | Layout 1 | `24952229700a`  |
| 1826   | Layout 1 | `24952229700a`  |
| 1822   | Layout 1 | `24952229700a`  |
| 1818   | Layout 1 | `24952229700a`  |
| 1804   | Layout 1 | `24952229700a`  |
| 1794   | Layout 1 | `24952229700a`  |
| 1790   | Layout 1 | `24952229700a`  |
| 1784   | Layout 1 | `24952229700a`  |
| 1774   | Layout 1 | `24952229700a`  |
| 1771   | Layout 1 | `24952229700a`  |
| 1762   | Layout 1 | `24952229700a`  |
| 1759   | Layout 1 | `24952229700a`  |
| 1754   | Layout 1 | `24952229700a`  |
| 1749   | Layout 1 | `24952229700a`  |
| 1743   | Layout 1 | `24952229700a`  |
| 1737   | No file  | `24952229700a`  |
| 1731   | No file  | `24952229700a`  |
| 1725   | No file  | `24952229700a`  |
| 1717   | No file  | `24952229700a`  |
| 1710   | No file  | `24952229700a`  |
| 1704   | No file  | `24952229700a`  |
| 1698   | No file  | `24952229700a`  |
| 1690   | No file  | `24952229700a`  |
| 1685   | No file  | `24952229700a`  |
| 1680   | No file  | `24952229700a`  |
| 1674   | No file  | `24952229700a`  |
| 1668   | No file  | `24952229700a`  |
| 1659   | No file  | `24952229700a`  |
| 1649   | No file  | `24952229700a`  |
| 1642   | No file  | `24952229700a`  |
| 1636   | No file  | `24952229700a`  |
| 1628   | No file  | `24952229700a`  |
| 1622   | No file  | `24952229700a`  |
| 1614   | No file  | `24952229700a`  |
| 1608   | No file  | `24952229700a`  |
| 1602   | No file  | `24952229700a`  |
| 1598   | No file  | `24952229700a`  |
| 1594   | No file  | `24952229700a`  |
| 1590   | No file  | `24952229700a`  |
| 1587   | No file  | `24952229700a`  |
| 1584   | No file  | `24952229700a`  |
| 1579   | No file  | `24952229700a`  |
| 1572   | No file  | `24952229700a`  |
| 1565   | No file  | `24952229700a`  |
| 1559   | No file  | `24952229700a`  |
| 1554   | No file  | `24952229700a`  |
| 1547   | No file  | `24952229700a`  |
| 1537   | No file  | `24952229700a`  |
| 1529   | No file  | `24952229700a`  |
| 1524   | No file  | `24952229700a`  |
| 1519   | No file  | `24952229700a`  |
| 1509   | No file  | `24952229700a`  |
| 1506   | No file  | `24952229700a`  |
| 1504   | No file  | `24952229700a`  |
| 1500   | No file  | `24952229700a`  |
| 1493   | No file  | `24952229700a`  |
| 1489   | No file  | `24952229700a`  |
| 1485   | No file  | `24952229700a`  |
| 1481   | No file  | `24952229700a`  |
| 1474   | No file  | `24952229700a`  |
| 1466   | No file  | `24952229700a`  |
| 1462   | No file  | `24952229700a`  |
| 1459   | No file  | `24952229700a`  |
| 1453   | No file  | `24952229700a`  |
| 1450   | No file  | `24952229700a`  |
| 1445   | No file  | `24952229700a`  |
| 1439   | No file  | `24952229700a`  |
| 1433   | No file  | `24952229700a`  |
| 1430   | No file  | `24952229700a`  |
| 1426   | No file  | `24952229700a`  |
| 1421   | No file  | `24952229700a`  |
| 1417   | No file  | `24952229700a`  |
| 1416   | No file  | `24952229700a`  |
| 1409   | No file  | `24952229700a`  |
| 1405   | No file  | `24952229700a`  |
| 1401   | No file  | `24952229700a`  |
| 1396   | No file  | `24952229700a`  |
| 1391   | No file  | `24952229700a`  |
| 1390   | No file  | `24952229700a`  |
| 1386   | No file  | `24952229700a`  |
| 1381   | No file  | `24952229700a`  |
| 1379   | No file  | `24952229700a`  |
| 1372   | No file  | `24952229700a`  |
| 1366   | No file  | `24952229700a`  |
| 1364   | No file  | `24952229700a`  |
| 1363   | No file  | `24952229700a`  |
| 1360   | No file  | `24952229700a`  |
| 1358   | No file  | `24952229700a`  |
| 1355   | No file  | `24952229700a`  |
| 1351   | No file  | `24952229700a`  |
| 1348   | No file  | `24952229700a`  |
| 1346   | No file  | `24952229700a`  |
| 1341   | No file  | `24952229700a`  |
| 1340   | No file  | `24952229700a`  |
| 1338   | No file  | `24952229700a`  |
| 1335   | No file  | `24952229700a`  |
| 1333   | No file  | `24952229700a`  |
| 1329   | No file  | `24952229700a`  |
| 1327   | No file  | `24952229700a`  |
| 1324   | No file  | `24952229700a`  |
| 1321   | No file  | `24952229700a`  |
| 1319   | No file  | `24952229700a`  |
| 1318   | No file  | `24952229700a`  |
| 1316   | No file  | `24952229700a`  |
| 1313   | No file  | `24952229700a`  |
| 1311   | No file  | `24952229700a`  |
| 1309   | No file  | `24952229700a`  |
| 1304   | No file  | `24952229700a`  |
| 1292   | No file  | `24952229700a`  |
| 1286   | No file  | `24952229700a`  |
| 1280   | No file  | `24952229700a`  |
| 1276   | No file  | `24952229700a`  |
| 1267   | No file  | `24952229700a`  |
| 1261   | No file  | `24952229700a`  |
| 1256   | No file  | `24952229700a`  |
| 1250   | No file  | `24952229700a`  |
| 1246   | No file  | `24952229700a`  |
| 1239   | No file  | `24952229700a`  |
| 1230   | No file  | `24952229700a`  |
| 1226   | No file  | `24952229700a`  |
| 1220   | No file  | `24952229700a`  |
| 1217   | No file  | `24952229700a`  |
| 1211   | No file  | `24952229700a`  |
| 1210   | No file  | `24952229700a`  |
| 1208   | No file  | `24952229700a`  |
| 1203   | No file  | `24952229700a`  |
| 1197   | No file  | `24952229700a`  |
| 1194   | No file  | `24952229700a`  |
| 1192   | No file  | `24952229700a`  |
| 1187   | No file  | `24952229700a`  |
| 1183   | No file  | `24952229700a`  |
| 1177   | No file  | `24952229700a`  |
| 1173   | No file  | `24952229700a`  |
| 1167   | No file  | `24952229700a`  |
| 1164   | No file  | `24952229700a`  |
| 1156   | No file  | `24952229700a`  |
| 1149   | No file  | `24952229700a`  |
| 1144   | No file  | `24952229700a`  |
| 1137   | No file  | `24952229700a`  |
| 1132   | No file  | `24952229700a`  |
| 1127   | No file  | `24952229700a`  |
| 1122   | No file  | `24952229700a`  |
| 1118   | No file  | `24952229700a`  |
| 1114   | No file  | `24952229700a`  |
| 1109   | No file  | `24952229700a`  |
| 1102   | No file  | `24952229700a`  |
| 1096   | No file  | `24952229700a`  |
| 1088   | No file  | `24952229700a`  |
| 1081   | No file  | `24952229700a`  |
| 1076   | No file  | `24952229700a`  |
| 1069   | No file  | `24952229700a`  |
| 1064   | No file  | `24952229700a`  |
| 1058   | No file  | `24952229700a`  |
| 1051   | No file  | `24952229700a`  |
| 1044   | No file  | `24952229700a`  |
| 1036   | No file  | `24952229700a`  |
| 1026   | No file  | `24952229700a`  |
| 1016   | No file  | `24952229700a`  |
| 1009   | No file  | `24952229700a`  |
| 1005   | No file  | `24952229700a`  |
| 1000   | No file  | `24952229700a`  |
| 998    | No file  | `24952229700a`  |
| 990    | No file  | `24952229700a`  |
| 979    | No file  | `24952229700a`  |
| 972    | No file  | `24952229700a`  |
| 963    | No file  | `24952229700a`  |
| 955    | No file  | `24952229700a`  |
| 946    | No file  | `24952229700a`  |
| 938    | No file  | `24952229700a`  |
| 927    | No file  | `24952229700a`  |
| 911    | No file  | `24952229700a`  |
| 904    | No file  | `24952229700a`  |
| 899    | No file  | `24952229700a`  |
| 894    | No file  | `24952229700a`  |
| 885    | No file  | `24952229700a`  |
| 879    | No file  | `24952229700a`  |
| 872    | No file  | `24952229700a`  |
| 864    | No file  | `24952229700a`  |
| 855    | No file  | `24952229700a`  |
| 853    | No file  | `24952229700a`  |
| 845    | No file  | `24952229700a`  |
| 837    | No file  | `24952229700a`  |
| 829    | No file  | `24952229700a`  |
| 822    | No file  | `24952229700a`  |
| 814    | No file  | `24952229700a`  |
| 805    | No file  | `24952229700a`  |
| 794    | No file  | `24952229700a`  |
| 787    | No file  | `24952229700a`  |
| 780    | No file  | `24952229700a`  |
| 771    | No file  | `24952229700a`  |
| 760    | No file  | `24952229700a`  |
| 748    | No file  | `24952229700a`  |
| 741    | No file  | `24952229700a`  |
| 736    | No file  | `24952229700a`  |
| 731    | No file  | `24952229700a`  |
| 723    | No file  | `24952229700a`  |
| 711    | No file  | `24952229700a`  |
| 707    | No file  | `24952229700a`  |
| 697    | No file  | `24952229700a`  |
| 689    | No file  | `24952229700a`  |
| 683    | No file  | `24952229700a`  |
| 678    | No file  | `24952229700a`  |
| 670    | No file  | `24952229700a`  |
| 661    | No file  | `24952229700a`  |
| 656    | No file  | `24952229700a`  |
| 652    | No file  | `24952229700a`  |
| 643    | No file  | `24952229700a`  |
| 637    | No file  | `24952229700a`  |
| 630    | No file  | `24952229700a`  |
| 627    | No file  | `24952229700a`  |
| 621    | No file  | `24952229700a`  |
| 617    | No file  | `24952229700a`  |
| 615    | No file  | `24952229700a`  |
| 606    | No file  | `24952229700a`  |
| 599    | No file  | `24952229700a`  |
| 592    | No file  | `24952229700a`  |
| 586    | No file  | `24952229700a`  |
| 577    | No file  | `24952229700a`  |
| 569    | No file  | `24952229700a`  |
| 561    | No file  | `24952229700a`  |
| 554    | No file  | `24952229700a`  |
| 542    | No file  | `24952229700a`  |
| 532    | No file  | `24952229700a`  |
| 531    | No file  | `24952229700a`  |
| 526    | No file  | `24952229700a`  |
| 521    | No file  | `24952229700a`  |
| 517    | No file  | `24952229700a`  |
| 510    | No file  | `24952229700a`  |
| 508    | No file  | `24952229700a`  |
| 504    | No file  | `24952229700a`  |
| 497    | No file  | `24952229700a`  |
| 491    | No file  | `24952229700a`  |
| 485    | No file  | `24952229700a`  |
| 478    | No file  | `24952229700a`  |
| 472    | No file  | `24952229700a`  |
| 466    | No file  | `24952229700a`  |
| 457    | No file  | `24952229700a`  |
| 452    | No file  | `24952229700a`  |
| 449    | No file  | `24952229700a`  |
| 435    | No file  | `24952229700a`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                       |
| --------------------- | -------- | ------------------------------------------ |
| `languagedata_en.loc` | Optional | Character names (LOC type 6) and territory names (LOC type 12) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows; `0` on clients that ship the file empty |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 34 bytes + positions)

| Offset  | Type                          | Field                     | Notes                                                                 |
| ------- | ----------------------------- | ------------------------- | --------------------------------------------------------------------- |
| `+0x00` | u32                           | character_key             | `characterstatic.dbss` key of the wagon; `59670` on every row         |
| `+0x04` | u16                           | territory_key             | `territoryinfo.bss` key (LOC type 12); one row each                   |
| `+0x06` | u64                           | start_time                | `1800` on every row of client 3482                                    |
| `+0x0E` | u32                           | action_index              | `0`, `1`, `2`: the row's place in file order                          |
| `+0x12` | u32                           | unknown_10                | `1` on every row of client 3482                                       |
| `+0x16` | u64                           | max_term                  | `3600` on every row of client 3482                                    |
| `+0x1E` | u32                           | spawn_position_count      | Number of spawn positions; `3` on every row of client 3482            |
| `+0x22` | u32[spawn_position_count]     | spawn_position_list       | `index` values of `siegegovernorcarriagespawnposition.bss`            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (variable: 32 bytes + positions)

| Offset  | Type                          | Field                     | Notes                                                                 |
| ------- | ----------------------------- | ------------------------- | --------------------------------------------------------------------- |
| `+0x00` | u16                           | character_key | |
| `+0x02` | u16                           | territory_key | |
| `+0x04` | u64                           | start_time | |
| `+0x0C` | u32                           | action_index | |
| `+0x10` | u32                           | unknown_10 | |
| `+0x14` | u64                           | max_term | |
| `+0x1C` | u32                           | spawn_position_count | |
| `+0x20` | u32[spawn_position_count]     | spawn_position_list | |

## Rows

Client 3482, in file order. Every row has `character_key` `59670`
(Military Supply Wagon), `start_time` `1800`, `unknown_10` `1` and
`max_term` `3600`.

| `territory_key` | Territory | `action_index` | `spawn_position_list` |
| --------------- | --------- | -------------- | --------------------- |
| 2               | Calpheon  | 0              | 0, 1, 2               |
| 3               | Mediah    | 1              | 3, 4, 5               |
| 4               | Valencia  | 2              | 6, 7, 8               |

## Field Names

The `MajorSiegeTankSpawn` sheet of a private server's `DataSheets.bexcel`
on client 1784 has the columns `MajorSiegeRegion`, `CharacterKey`,
`ActionIndex`, `StartTime`, `MaxTerm` and `IndexPosition` and three rows.
Client 1784 ships the file empty, so the sheet is checked against client
3482: `CharacterKey` (`59670`), `MajorSiegeRegion` (`2`, `3`, `4`),
`ActionIndex` (`0`, `1`, `2`), `MaxTerm` (`3600`) and `IndexPosition`
(`0,1,2`, `3,4,5`, `6,7,8`) match all three rows; `StartTime` is `7200`
in the sheet and `1800` in the file. That server's dump (client 1784)
names the members `MajorSiegeTankSpawnStaticStatus _territoryKey`,
`_characterKey`, `_startTime` and `_spawnPositionList`. The u64 at
`+0x04` is the only field left for `StartTime`; `start_time` and the
other names follow the members, `action_index` and `max_term` the sheet.
The server calls the wagon a tank (`MajorSiegeTank`); the client file
name calls it the governor's carriage.

## Notes

- Clients 1784 to 2765 ship the file with `row_count` `0`; client 3002
  and later hold the three rows.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/siegeobject_tables.py`:
  the territory with its name first, then the wagon with its name and the
  other fields.

## Open Questions

### The u32 After the Action Index

`unknown_10` is `1` on every row of client 3482 and has no sheet column on
client 1784.

### The Units of start_time and max_term

The Pearl Abyss console notice
([board 13255](https://blackdesert.pearlabyss.com/Console/en-us/News/Notice/Detail?_boardNo=13255))
says the Military Supply Wagon spawns at a random time between 1 hour and
1 hour 30 minutes after the start of the Conquest War. In seconds, that is
`max_term` `3600` plus up to `start_time` `1800`. Which field is the fixed
delay and which the random window, and whether the PC client uses the same
times, is not confirmed.
