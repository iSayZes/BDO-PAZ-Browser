# `remotequestlist.bss` Format

## Purpose

The quests a player can complete from afar, through the remote quest dialog
instead of the quest's NPC. Each row is one quest, by main and sub ID. On
client 3561 the 43 rows are 10 quests of main ID 2324 and 33 of main ID 400.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records | Row bytes |
| ------ | -------------- | --------------------- | ----- | ------- | --------- |
| 1      | 3561 and later | `remotequestlist.bss` | 192   | 43 Row  | 4         |

| Layout | File                  | Known          | Unknown    |
| ------ | --------------------- | -------------- | ---------- |
| 1      | `remotequestlist.bss` | 192 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `10478582cd5c`  |
| 3561   | Layout 1 | `10478582cd5c`  |
| 3537   | No file  | `10478582cd5c`  |
| 3483   | No file  | `10478582cd5c`  |
| 3482   | No file  | `10478582cd5c`  |
| 3474   | No file  | `10478582cd5c`  |
| 3473   | No file  | `10478582cd5c`  |
| 3464   | No file  | `10478582cd5c`  |
| 3458   | No file  | `10478582cd5c`  |
| 3454   | No file  | `10478582cd5c`  |
| 3444   | No file  | `10478582cd5c`  |
| 3435   | No file  | `10478582cd5c`  |
| 3426   | No file  | `10478582cd5c`  |
| 3418   | No file  | `10478582cd5c`  |
| 3412   | No file  | `10478582cd5c`  |
| 3402   | No file  | `10478582cd5c`  |
| 3396   | No file  | `10478582cd5c`  |
| 3387   | No file  | `10478582cd5c`  |
| 3381   | No file  | `10478582cd5c`  |
| 3373   | No file  | `10478582cd5c`  |
| 3364   | No file  | `10478582cd5c`  |
| 3356   | No file  | `10478582cd5c`  |
| 3349   | No file  | `10478582cd5c`  |
| 3342   | No file  | `10478582cd5c`  |
| 3335   | No file  | `10478582cd5c`  |
| 3326   | No file  | `10478582cd5c`  |
| 3321   | No file  | `10478582cd5c`  |
| 3314   | No file  | `10478582cd5c`  |
| 3303   | No file  | `10478582cd5c`  |
| 3302   | No file  | `10478582cd5c`  |
| 3293   | No file  | `10478582cd5c`  |
| 3283   | No file  | `10478582cd5c`  |
| 3275   | No file  | `10478582cd5c`  |
| 3267   | No file  | `10478582cd5c`  |
| 3258   | No file  | `10478582cd5c`  |
| 3251   | No file  | `10478582cd5c`  |
| 3242   | No file  | `10478582cd5c`  |
| 3235   | No file  | `10478582cd5c`  |
| 3229   | No file  | `10478582cd5c`  |
| 3212   | No file  | `10478582cd5c`  |
| 3203   | No file  | `10478582cd5c`  |
| 3193   | No file  | `10478582cd5c`  |
| 3186   | No file  | `10478582cd5c`  |
| 3177   | No file  | `10478582cd5c`  |
| 3169   | No file  | `10478582cd5c`  |
| 3158   | No file  | `10478582cd5c`  |
| 3151   | No file  | `10478582cd5c`  |
| 3144   | No file  | `10478582cd5c`  |
| 3133   | No file  | `10478582cd5c`  |
| 3125   | No file  | `10478582cd5c`  |
| 3118   | No file  | `10478582cd5c`  |
| 3111   | No file  | `10478582cd5c`  |
| 3103   | No file  | `10478582cd5c`  |
| 3095   | No file  | `10478582cd5c`  |
| 3086   | No file  | `10478582cd5c`  |
| 3072   | No file  | `10478582cd5c`  |
| 3062   | No file  | `10478582cd5c`  |
| 3052   | No file  | `10478582cd5c`  |
| 3045   | No file  | `10478582cd5c`  |
| 3037   | No file  | `10478582cd5c`  |
| 3030   | No file  | `10478582cd5c`  |
| 3021   | No file  | `10478582cd5c`  |
| 3012   | No file  | `10478582cd5c`  |
| 3002   | No file  | `10478582cd5c`  |
| 2995   | No file  | `10478582cd5c`  |
| 2987   | No file  | `10478582cd5c`  |
| 2978   | No file  | `10478582cd5c`  |
| 2970   | No file  | `10478582cd5c`  |
| 2959   | No file  | `10478582cd5c`  |
| 2951   | No file  | `10478582cd5c`  |
| 2942   | No file  | `10478582cd5c`  |
| 2935   | No file  | `10478582cd5c`  |
| 2932   | No file  | `10478582cd5c`  |
| 2923   | No file  | `10478582cd5c`  |
| 2919   | No file  | `10478582cd5c`  |
| 2907   | No file  | `10478582cd5c`  |
| 2900   | No file  | `10478582cd5c`  |
| 2891   | No file  | `10478582cd5c`  |
| 2882   | No file  | `10478582cd5c`  |
| 2872   | No file  | `10478582cd5c`  |
| 2863   | No file  | `10478582cd5c`  |
| 2855   | No file  | `10478582cd5c`  |
| 2849   | No file  | `10478582cd5c`  |
| 2844   | No file  | `10478582cd5c`  |
| 2834   | No file  | `10478582cd5c`  |
| 2825   | No file  | `10478582cd5c`  |
| 2819   | No file  | `10478582cd5c`  |
| 2811   | No file  | `10478582cd5c`  |
| 2803   | No file  | `10478582cd5c`  |
| 2794   | No file  | `10478582cd5c`  |
| 2783   | No file  | `10478582cd5c`  |
| 2774   | No file  | `10478582cd5c`  |
| 2765   | No file  | `10478582cd5c`  |
| 2756   | No file  | `10478582cd5c`  |
| 2750   | No file  | `10478582cd5c`  |
| 2743   | No file  | `10478582cd5c`  |
| 2736   | No file  | `10478582cd5c`  |
| 2726   | No file  | `10478582cd5c`  |
| 2717   | No file  | `10478582cd5c`  |
| 2709   | No file  | `10478582cd5c`  |
| 2703   | No file  | `10478582cd5c`  |
| 2695   | No file  | `10478582cd5c`  |
| 2684   | No file  | `10478582cd5c`  |
| 2672   | No file  | `10478582cd5c`  |
| 2665   | No file  | `10478582cd5c`  |
| 2657   | No file  | `10478582cd5c`  |
| 2649   | No file  | `10478582cd5c`  |
| 2644   | No file  | `10478582cd5c`  |
| 2637   | No file  | `10478582cd5c`  |
| 2629   | No file  | `10478582cd5c`  |
| 2619   | No file  | `10478582cd5c`  |
| 2612   | No file  | `10478582cd5c`  |
| 2606   | No file  | `10478582cd5c`  |
| 2602   | No file  | `10478582cd5c`  |
| 2601   | No file  | `10478582cd5c`  |
| 2592   | No file  | `10478582cd5c`  |
| 2583   | No file  | `10478582cd5c`  |
| 2575   | No file  | `10478582cd5c`  |
| 2567   | No file  | `10478582cd5c`  |
| 2560   | No file  | `10478582cd5c`  |
| 2553   | No file  | `10478582cd5c`  |
| 2545   | No file  | `10478582cd5c`  |
| 2538   | No file  | `10478582cd5c`  |
| 2529   | No file  | `10478582cd5c`  |
| 2519   | No file  | `10478582cd5c`  |
| 2513   | No file  | `10478582cd5c`  |
| 2510   | No file  | `10478582cd5c`  |
| 2507   | No file  | `10478582cd5c`  |
| 2503   | No file  | `10478582cd5c`  |
| 2498   | No file  | `10478582cd5c`  |
| 2492   | No file  | `10478582cd5c`  |
| 2487   | No file  | `10478582cd5c`  |
| 2480   | No file  | `10478582cd5c`  |
| 2474   | No file  | `10478582cd5c`  |
| 2468   | No file  | `10478582cd5c`  |
| 2460   | No file  | `10478582cd5c`  |
| 2453   | No file  | `10478582cd5c`  |
| 2444   | No file  | `10478582cd5c`  |
| 2438   | No file  | `10478582cd5c`  |
| 2434   | No file  | `10478582cd5c`  |
| 2429   | No file  | `10478582cd5c`  |
| 2421   | No file  | `10478582cd5c`  |
| 2414   | No file  | `10478582cd5c`  |
| 2407   | No file  | `10478582cd5c`  |
| 2401   | No file  | `10478582cd5c`  |
| 2397   | No file  | `10478582cd5c`  |
| 2393   | No file  | `10478582cd5c`  |
| 2384   | No file  | `10478582cd5c`  |
| 2378   | No file  | `10478582cd5c`  |
| 2372   | No file  | `10478582cd5c`  |
| 2358   | No file  | `10478582cd5c`  |
| 2352   | No file  | `10478582cd5c`  |
| 2347   | No file  | `10478582cd5c`  |
| 2343   | No file  | `10478582cd5c`  |
| 2335   | No file  | `10478582cd5c`  |
| 2327   | No file  | `10478582cd5c`  |
| 2324   | No file  | `10478582cd5c`  |
| 2319   | No file  | `10478582cd5c`  |
| 2313   | No file  | `10478582cd5c`  |
| 2308   | No file  | `10478582cd5c`  |
| 2302   | No file  | `10478582cd5c`  |
| 2295   | No file  | `10478582cd5c`  |
| 2290   | No file  | `10478582cd5c`  |
| 2284   | No file  | `10478582cd5c`  |
| 2276   | No file  | `10478582cd5c`  |
| 2269   | No file  | `10478582cd5c`  |
| 2259   | No file  | `10478582cd5c`  |
| 2250   | No file  | `10478582cd5c`  |
| 2243   | No file  | `10478582cd5c`  |
| 2235   | No file  | `10478582cd5c`  |
| 2229   | No file  | `10478582cd5c`  |
| 2224   | No file  | `10478582cd5c`  |
| 2218   | No file  | `10478582cd5c`  |
| 2215   | No file  | `10478582cd5c`  |
| 2207   | No file  | `10478582cd5c`  |
| 2203   | No file  | `10478582cd5c`  |
| 2196   | No file  | `10478582cd5c`  |
| 2192   | No file  | `10478582cd5c`  |
| 2189   | No file  | `10478582cd5c`  |
| 2183   | No file  | `10478582cd5c`  |
| 2179   | No file  | `10478582cd5c`  |
| 2171   | No file  | `10478582cd5c`  |
| 2163   | No file  | `10478582cd5c`  |
| 2156   | No file  | `10478582cd5c`  |
| 2151   | No file  | `10478582cd5c`  |
| 2147   | No file  | `10478582cd5c`  |
| 2142   | No file  | `10478582cd5c`  |
| 2138   | No file  | `10478582cd5c`  |
| 2134   | No file  | `10478582cd5c`  |
| 2130   | No file  | `10478582cd5c`  |
| 2122   | No file  | `10478582cd5c`  |
| 2107   | No file  | `10478582cd5c`  |
| 2098   | No file  | `10478582cd5c`  |
| 2089   | No file  | `10478582cd5c`  |
| 2081   | No file  | `10478582cd5c`  |
| 2073   | No file  | `10478582cd5c`  |
| 2067   | No file  | `10478582cd5c`  |
| 2063   | No file  | `10478582cd5c`  |
| 2059   | No file  | `10478582cd5c`  |
| 2052   | No file  | `10478582cd5c`  |
| 2044   | No file  | `10478582cd5c`  |
| 2039   | No file  | `10478582cd5c`  |
| 2032   | No file  | `10478582cd5c`  |
| 2025   | No file  | `10478582cd5c`  |
| 2011   | No file  | `10478582cd5c`  |
| 2005   | No file  | `10478582cd5c`  |
| 2000   | No file  | `10478582cd5c`  |
| 1996   | No file  | `10478582cd5c`  |
| 1991   | No file  | `10478582cd5c`  |
| 1985   | No file  | `10478582cd5c`  |
| 1980   | No file  | `10478582cd5c`  |
| 1969   | No file  | `10478582cd5c`  |
| 1964   | No file  | `10478582cd5c`  |
| 1958   | No file  | `10478582cd5c`  |
| 1950   | No file  | `10478582cd5c`  |
| 1945   | No file  | `10478582cd5c`  |
| 1937   | No file  | `10478582cd5c`  |
| 1933   | No file  | `10478582cd5c`  |
| 1927   | No file  | `10478582cd5c`  |
| 1921   | No file  | `10478582cd5c`  |
| 1914   | No file  | `10478582cd5c`  |
| 1908   | No file  | `10478582cd5c`  |
| 1897   | No file  | `10478582cd5c`  |
| 1892   | No file  | `10478582cd5c`  |
| 1886   | No file  | `10478582cd5c`  |
| 1881   | No file  | `10478582cd5c`  |
| 1871   | No file  | `10478582cd5c`  |
| 1866   | No file  | `10478582cd5c`  |
| 1862   | No file  | `10478582cd5c`  |
| 1854   | No file  | `10478582cd5c`  |
| 1846   | No file  | `10478582cd5c`  |
| 1838   | No file  | `10478582cd5c`  |
| 1832   | No file  | `10478582cd5c`  |
| 1826   | No file  | `10478582cd5c`  |
| 1822   | No file  | `10478582cd5c`  |
| 1818   | No file  | `10478582cd5c`  |
| 1804   | No file  | `10478582cd5c`  |
| 1794   | No file  | `10478582cd5c`  |
| 1790   | No file  | `10478582cd5c`  |
| 1784   | No file  | `10478582cd5c`  |
| 1774   | No file  | `10478582cd5c`  |
| 1771   | No file  | `10478582cd5c`  |
| 1762   | No file  | `10478582cd5c`  |
| 1759   | No file  | `10478582cd5c`  |
| 1754   | No file  | `10478582cd5c`  |
| 1749   | No file  | `10478582cd5c`  |
| 1743   | No file  | `10478582cd5c`  |
| 1737   | No file  | `10478582cd5c`  |
| 1731   | No file  | `10478582cd5c`  |
| 1725   | No file  | `10478582cd5c`  |
| 1717   | No file  | `10478582cd5c`  |
| 1710   | No file  | `10478582cd5c`  |
| 1704   | No file  | `10478582cd5c`  |
| 1698   | No file  | `10478582cd5c`  |
| 1690   | No file  | `10478582cd5c`  |
| 1685   | No file  | `10478582cd5c`  |
| 1680   | No file  | `10478582cd5c`  |
| 1674   | No file  | `10478582cd5c`  |
| 1668   | No file  | `10478582cd5c`  |
| 1659   | No file  | `10478582cd5c`  |
| 1649   | No file  | `10478582cd5c`  |
| 1642   | No file  | `10478582cd5c`  |
| 1636   | No file  | `10478582cd5c`  |
| 1628   | No file  | `10478582cd5c`  |
| 1622   | No file  | `10478582cd5c`  |
| 1614   | No file  | `10478582cd5c`  |
| 1608   | No file  | `10478582cd5c`  |
| 1602   | No file  | `10478582cd5c`  |
| 1598   | No file  | `10478582cd5c`  |
| 1594   | No file  | `10478582cd5c`  |
| 1590   | No file  | `10478582cd5c`  |
| 1587   | No file  | `10478582cd5c`  |
| 1584   | No file  | `10478582cd5c`  |
| 1579   | No file  | `10478582cd5c`  |
| 1572   | No file  | `10478582cd5c`  |
| 1565   | No file  | `10478582cd5c`  |
| 1559   | No file  | `10478582cd5c`  |
| 1554   | No file  | `10478582cd5c`  |
| 1547   | No file  | `10478582cd5c`  |
| 1537   | No file  | `10478582cd5c`  |
| 1529   | No file  | `10478582cd5c`  |
| 1524   | No file  | `10478582cd5c`  |
| 1519   | No file  | `10478582cd5c`  |
| 1509   | No file  | `10478582cd5c`  |
| 1506   | No file  | `10478582cd5c`  |
| 1504   | No file  | `10478582cd5c`  |
| 1500   | No file  | `10478582cd5c`  |
| 1493   | No file  | `10478582cd5c`  |
| 1489   | No file  | `10478582cd5c`  |
| 1485   | No file  | `10478582cd5c`  |
| 1481   | No file  | `10478582cd5c`  |
| 1474   | No file  | `10478582cd5c`  |
| 1466   | No file  | `10478582cd5c`  |
| 1462   | No file  | `10478582cd5c`  |
| 1459   | No file  | `10478582cd5c`  |
| 1453   | No file  | `10478582cd5c`  |
| 1450   | No file  | `10478582cd5c`  |
| 1445   | No file  | `10478582cd5c`  |
| 1439   | No file  | `10478582cd5c`  |
| 1433   | No file  | `10478582cd5c`  |
| 1430   | No file  | `10478582cd5c`  |
| 1426   | No file  | `10478582cd5c`  |
| 1421   | No file  | `10478582cd5c`  |
| 1417   | No file  | `10478582cd5c`  |
| 1416   | No file  | `10478582cd5c`  |
| 1409   | No file  | `10478582cd5c`  |
| 1405   | No file  | `10478582cd5c`  |
| 1401   | No file  | `10478582cd5c`  |
| 1396   | No file  | `10478582cd5c`  |
| 1391   | No file  | `10478582cd5c`  |
| 1390   | No file  | `10478582cd5c`  |
| 1386   | No file  | `10478582cd5c`  |
| 1381   | No file  | `10478582cd5c`  |
| 1379   | No file  | `10478582cd5c`  |
| 1372   | No file  | `10478582cd5c`  |
| 1366   | No file  | `10478582cd5c`  |
| 1364   | No file  | `10478582cd5c`  |
| 1363   | No file  | `10478582cd5c`  |
| 1360   | No file  | `10478582cd5c`  |
| 1358   | No file  | `10478582cd5c`  |
| 1355   | No file  | `10478582cd5c`  |
| 1351   | No file  | `10478582cd5c`  |
| 1348   | No file  | `10478582cd5c`  |
| 1346   | No file  | `10478582cd5c`  |
| 1341   | No file  | `10478582cd5c`  |
| 1340   | No file  | `10478582cd5c`  |
| 1338   | No file  | `10478582cd5c`  |
| 1335   | No file  | `10478582cd5c`  |
| 1333   | No file  | `10478582cd5c`  |
| 1329   | No file  | `10478582cd5c`  |
| 1327   | No file  | `10478582cd5c`  |
| 1324   | No file  | `10478582cd5c`  |
| 1321   | No file  | `10478582cd5c`  |
| 1319   | No file  | `10478582cd5c`  |
| 1318   | No file  | `10478582cd5c`  |
| 1316   | No file  | `10478582cd5c`  |
| 1313   | No file  | `10478582cd5c`  |
| 1311   | No file  | `10478582cd5c`  |
| 1309   | No file  | `10478582cd5c`  |
| 1304   | No file  | `10478582cd5c`  |
| 1292   | No file  | `10478582cd5c`  |
| 1286   | No file  | `10478582cd5c`  |
| 1280   | No file  | `10478582cd5c`  |
| 1276   | No file  | `10478582cd5c`  |
| 1267   | No file  | `10478582cd5c`  |
| 1261   | No file  | `10478582cd5c`  |
| 1256   | No file  | `10478582cd5c`  |
| 1250   | No file  | `10478582cd5c`  |
| 1246   | No file  | `10478582cd5c`  |
| 1239   | No file  | `10478582cd5c`  |
| 1230   | No file  | `10478582cd5c`  |
| 1226   | No file  | `10478582cd5c`  |
| 1220   | No file  | `10478582cd5c`  |
| 1217   | No file  | `10478582cd5c`  |
| 1211   | No file  | `10478582cd5c`  |
| 1210   | No file  | `10478582cd5c`  |
| 1208   | No file  | `10478582cd5c`  |
| 1203   | No file  | `10478582cd5c`  |
| 1197   | No file  | `10478582cd5c`  |
| 1194   | No file  | `10478582cd5c`  |
| 1192   | No file  | `10478582cd5c`  |
| 1187   | No file  | `10478582cd5c`  |
| 1183   | No file  | `10478582cd5c`  |
| 1177   | No file  | `10478582cd5c`  |
| 1173   | No file  | `10478582cd5c`  |
| 1167   | No file  | `10478582cd5c`  |
| 1164   | No file  | `10478582cd5c`  |
| 1156   | No file  | `10478582cd5c`  |
| 1149   | No file  | `10478582cd5c`  |
| 1144   | No file  | `10478582cd5c`  |
| 1137   | No file  | `10478582cd5c`  |
| 1132   | No file  | `10478582cd5c`  |
| 1127   | No file  | `10478582cd5c`  |
| 1122   | No file  | `10478582cd5c`  |
| 1118   | No file  | `10478582cd5c`  |
| 1114   | No file  | `10478582cd5c`  |
| 1109   | No file  | `10478582cd5c`  |
| 1102   | No file  | `10478582cd5c`  |
| 1096   | No file  | `10478582cd5c`  |
| 1088   | No file  | `10478582cd5c`  |
| 1081   | No file  | `10478582cd5c`  |
| 1076   | No file  | `10478582cd5c`  |
| 1069   | No file  | `10478582cd5c`  |
| 1064   | No file  | `10478582cd5c`  |
| 1058   | No file  | `10478582cd5c`  |
| 1051   | No file  | `10478582cd5c`  |
| 1044   | No file  | `10478582cd5c`  |
| 1036   | No file  | `10478582cd5c`  |
| 1026   | No file  | `10478582cd5c`  |
| 1016   | No file  | `10478582cd5c`  |
| 1009   | No file  | `10478582cd5c`  |
| 1005   | No file  | `10478582cd5c`  |
| 1000   | No file  | `10478582cd5c`  |
| 998    | No file  | `10478582cd5c`  |
| 990    | No file  | `10478582cd5c`  |
| 979    | No file  | `10478582cd5c`  |
| 972    | No file  | `10478582cd5c`  |
| 963    | No file  | `10478582cd5c`  |
| 955    | No file  | `10478582cd5c`  |
| 946    | No file  | `10478582cd5c`  |
| 938    | No file  | `10478582cd5c`  |
| 927    | No file  | `10478582cd5c`  |
| 911    | No file  | `10478582cd5c`  |
| 904    | No file  | `10478582cd5c`  |
| 899    | No file  | `10478582cd5c`  |
| 894    | No file  | `10478582cd5c`  |
| 885    | No file  | `10478582cd5c`  |
| 879    | No file  | `10478582cd5c`  |
| 872    | No file  | `10478582cd5c`  |
| 864    | No file  | `10478582cd5c`  |
| 855    | No file  | `10478582cd5c`  |
| 853    | No file  | `10478582cd5c`  |
| 845    | No file  | `10478582cd5c`  |
| 837    | No file  | `10478582cd5c`  |
| 829    | No file  | `10478582cd5c`  |
| 822    | No file  | `10478582cd5c`  |
| 814    | No file  | `10478582cd5c`  |
| 805    | No file  | `10478582cd5c`  |
| 794    | No file  | `10478582cd5c`  |
| 787    | No file  | `10478582cd5c`  |
| 780    | No file  | `10478582cd5c`  |
| 771    | No file  | `10478582cd5c`  |
| 760    | No file  | `10478582cd5c`  |
| 748    | No file  | `10478582cd5c`  |
| 741    | No file  | `10478582cd5c`  |
| 736    | No file  | `10478582cd5c`  |
| 731    | No file  | `10478582cd5c`  |
| 723    | No file  | `10478582cd5c`  |
| 711    | No file  | `10478582cd5c`  |
| 707    | No file  | `10478582cd5c`  |
| 697    | No file  | `10478582cd5c`  |
| 689    | No file  | `10478582cd5c`  |
| 683    | No file  | `10478582cd5c`  |
| 678    | No file  | `10478582cd5c`  |
| 670    | No file  | `10478582cd5c`  |
| 661    | No file  | `10478582cd5c`  |
| 656    | No file  | `10478582cd5c`  |
| 652    | No file  | `10478582cd5c`  |
| 643    | No file  | `10478582cd5c`  |
| 637    | No file  | `10478582cd5c`  |
| 630    | No file  | `10478582cd5c`  |
| 627    | No file  | `10478582cd5c`  |
| 621    | No file  | `10478582cd5c`  |
| 617    | No file  | `10478582cd5c`  |
| 615    | No file  | `10478582cd5c`  |
| 606    | No file  | `10478582cd5c`  |
| 599    | No file  | `10478582cd5c`  |
| 592    | No file  | `10478582cd5c`  |
| 586    | No file  | `10478582cd5c`  |
| 577    | No file  | `10478582cd5c`  |
| 569    | No file  | `10478582cd5c`  |
| 561    | No file  | `10478582cd5c`  |
| 554    | No file  | `10478582cd5c`  |
| 542    | No file  | `10478582cd5c`  |
| 532    | No file  | `10478582cd5c`  |
| 531    | No file  | `10478582cd5c`  |
| 526    | No file  | `10478582cd5c`  |
| 521    | No file  | `10478582cd5c`  |
| 517    | No file  | `10478582cd5c`  |
| 510    | No file  | `10478582cd5c`  |
| 508    | No file  | `10478582cd5c`  |
| 504    | No file  | `10478582cd5c`  |
| 497    | No file  | `10478582cd5c`  |
| 491    | No file  | `10478582cd5c`  |
| 485    | No file  | `10478582cd5c`  |
| 478    | No file  | `10478582cd5c`  |
| 472    | No file  | `10478582cd5c`  |
| 466    | No file  | `10478582cd5c`  |
| 457    | No file  | `10478582cd5c`  |
| 452    | No file  | `10478582cd5c`  |
| 449    | No file  | `10478582cd5c`  |
| 435    | No file  | `10478582cd5c`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role |
| --------------------- | -------- | ----- |
| `languagedata_en.loc` | Optional | Quest title, LOC type 18, `str_id1 = quest_chain_id`, `str_id2 = quest_id` |
| `quest.dbss`          | Optional | Quest icon |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field              | Notes |
| ------------------- | -------------- | ------------------ | ----- |
| `+0x00`             | char[4]        | magic              | `PABR` (ASCII) |
| `+0x04`             | u32            | row_count          | Number of rows |
| `+0x08`             | Row[row_count] | rows               | See Row |
| `rows+0x00`         | String Table   | string_table       | See String Table |
| `string_table+0x00` | u32            | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32            | zero               | Always `0` |

### Row (4 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u16  | quest_chain_id | Main quest ID |
| `+0x02` | u16  | quest_id       | Sub quest ID |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Each text is stored once |

## Field Names

[`panel_dialog_simple_all_2.luac`](../lua/panel_dialog_simple_all_2_luac.md) asks `questInfo:isRemoteQuest()` before it
offers the dialog, and the quest windows then start it with
`ToClient_StartRemoteQuestDialog(questGroupId, questId)`. The game turns the
feature on with contents group `1986` (`_ContentsGroup_RemoteQuest`).

## Notes

- All 43 rows are quests of [`quest.dbss`](../dbss/quest_dbss.md) on client 3561, and the same 43 quests have
  `is_remote_quest` `1` there.
- The rows follow no order of main or sub ID.
