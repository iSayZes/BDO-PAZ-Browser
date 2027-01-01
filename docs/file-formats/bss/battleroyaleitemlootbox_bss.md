# `battleroyaleitemlootbox.bss` Format

## Purpose

What a dropped item turns into in the battle royale (Shadow Arena): per item
the loot box item that lies on the ground, and the one for a drop from a
player. Clients 1774 to 2538 ship the file with no rows, and it is gone from
client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records        | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | -------------- | --------- |
| 2      | 1381 and later | `battleroyaleitemlootbox.bss` | 20    | 1 String Table | 4         |
| 1      | 1316 to 1379   | `battleroyaleitemlootbox.bss` | 4,052 | 504 Row        | 8         |

| Layout | File                          | Known            | Unknown    |
| ------ | ----------------------------- | ---------------- | ---------- |
| 2      | `battleroyaleitemlootbox.bss` | 20 B (100.0%)    | 0 B (0.0%) |
| 1      | `battleroyaleitemlootbox.bss` | 4,052 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `736ea417981f`  |
| 3561   | No file  | `736ea417981f`  |
| 3537   | No file  | `736ea417981f`  |
| 3483   | No file  | `736ea417981f`  |
| 3482   | No file  | `736ea417981f`  |
| 3474   | No file  | `736ea417981f`  |
| 3473   | No file  | `736ea417981f`  |
| 3464   | No file  | `736ea417981f`  |
| 3458   | No file  | `736ea417981f`  |
| 3454   | No file  | `736ea417981f`  |
| 3444   | No file  | `736ea417981f`  |
| 3435   | No file  | `736ea417981f`  |
| 3426   | No file  | `736ea417981f`  |
| 3418   | No file  | `736ea417981f`  |
| 3412   | No file  | `736ea417981f`  |
| 3402   | No file  | `736ea417981f`  |
| 3396   | No file  | `736ea417981f`  |
| 3387   | No file  | `736ea417981f`  |
| 3381   | No file  | `736ea417981f`  |
| 3373   | No file  | `736ea417981f`  |
| 3364   | No file  | `736ea417981f`  |
| 3356   | No file  | `736ea417981f`  |
| 3349   | No file  | `736ea417981f`  |
| 3342   | No file  | `736ea417981f`  |
| 3335   | No file  | `736ea417981f`  |
| 3326   | No file  | `736ea417981f`  |
| 3321   | No file  | `736ea417981f`  |
| 3314   | No file  | `736ea417981f`  |
| 3303   | No file  | `736ea417981f`  |
| 3302   | No file  | `736ea417981f`  |
| 3293   | No file  | `736ea417981f`  |
| 3283   | No file  | `736ea417981f`  |
| 3275   | No file  | `736ea417981f`  |
| 3267   | No file  | `736ea417981f`  |
| 3258   | No file  | `736ea417981f`  |
| 3251   | No file  | `736ea417981f`  |
| 3242   | No file  | `736ea417981f`  |
| 3235   | No file  | `736ea417981f`  |
| 3229   | No file  | `736ea417981f`  |
| 3212   | No file  | `736ea417981f`  |
| 3203   | No file  | `736ea417981f`  |
| 3193   | No file  | `736ea417981f`  |
| 3186   | No file  | `736ea417981f`  |
| 3177   | No file  | `736ea417981f`  |
| 3169   | No file  | `736ea417981f`  |
| 3158   | No file  | `736ea417981f`  |
| 3151   | No file  | `736ea417981f`  |
| 3144   | No file  | `736ea417981f`  |
| 3133   | No file  | `736ea417981f`  |
| 3125   | No file  | `736ea417981f`  |
| 3118   | No file  | `736ea417981f`  |
| 3111   | No file  | `736ea417981f`  |
| 3103   | No file  | `736ea417981f`  |
| 3095   | No file  | `736ea417981f`  |
| 3086   | No file  | `736ea417981f`  |
| 3072   | No file  | `736ea417981f`  |
| 3062   | No file  | `736ea417981f`  |
| 3052   | No file  | `736ea417981f`  |
| 3045   | No file  | `736ea417981f`  |
| 3037   | No file  | `736ea417981f`  |
| 3030   | No file  | `736ea417981f`  |
| 3021   | No file  | `736ea417981f`  |
| 3012   | No file  | `736ea417981f`  |
| 3002   | No file  | `736ea417981f`  |
| 2995   | No file  | `736ea417981f`  |
| 2987   | No file  | `736ea417981f`  |
| 2978   | No file  | `736ea417981f`  |
| 2970   | No file  | `736ea417981f`  |
| 2959   | No file  | `736ea417981f`  |
| 2951   | No file  | `736ea417981f`  |
| 2942   | No file  | `736ea417981f`  |
| 2935   | No file  | `736ea417981f`  |
| 2932   | No file  | `736ea417981f`  |
| 2923   | No file  | `736ea417981f`  |
| 2919   | No file  | `736ea417981f`  |
| 2907   | No file  | `736ea417981f`  |
| 2900   | No file  | `736ea417981f`  |
| 2891   | No file  | `736ea417981f`  |
| 2882   | No file  | `736ea417981f`  |
| 2872   | No file  | `736ea417981f`  |
| 2863   | No file  | `736ea417981f`  |
| 2855   | No file  | `736ea417981f`  |
| 2849   | No file  | `736ea417981f`  |
| 2844   | No file  | `736ea417981f`  |
| 2834   | No file  | `736ea417981f`  |
| 2825   | No file  | `736ea417981f`  |
| 2819   | No file  | `736ea417981f`  |
| 2811   | No file  | `736ea417981f`  |
| 2803   | No file  | `736ea417981f`  |
| 2794   | No file  | `736ea417981f`  |
| 2783   | No file  | `736ea417981f`  |
| 2774   | No file  | `736ea417981f`  |
| 2765   | No file  | `736ea417981f`  |
| 2756   | No file  | `736ea417981f`  |
| 2750   | No file  | `736ea417981f`  |
| 2743   | No file  | `736ea417981f`  |
| 2736   | No file  | `736ea417981f`  |
| 2726   | No file  | `736ea417981f`  |
| 2717   | No file  | `736ea417981f`  |
| 2709   | No file  | `736ea417981f`  |
| 2703   | No file  | `736ea417981f`  |
| 2695   | No file  | `736ea417981f`  |
| 2684   | No file  | `736ea417981f`  |
| 2672   | No file  | `736ea417981f`  |
| 2665   | No file  | `736ea417981f`  |
| 2657   | No file  | `736ea417981f`  |
| 2649   | No file  | `736ea417981f`  |
| 2644   | No file  | `736ea417981f`  |
| 2637   | No file  | `736ea417981f`  |
| 2629   | No file  | `736ea417981f`  |
| 2619   | No file  | `736ea417981f`  |
| 2612   | No file  | `736ea417981f`  |
| 2606   | No file  | `736ea417981f`  |
| 2602   | No file  | `736ea417981f`  |
| 2601   | No file  | `736ea417981f`  |
| 2592   | No file  | `736ea417981f`  |
| 2583   | No file  | `736ea417981f`  |
| 2575   | No file  | `736ea417981f`  |
| 2567   | No file  | `736ea417981f`  |
| 2560   | No file  | `736ea417981f`  |
| 2553   | No file  | `736ea417981f`  |
| 2545   | No file  | `736ea417981f`  |
| 2538   | Layout 2 | `736ea417981f`  |
| 2529   | Layout 2 | `736ea417981f`  |
| 2519   | Layout 2 | `736ea417981f`  |
| 2513   | Layout 2 | `736ea417981f`  |
| 2510   | Layout 2 | `736ea417981f`  |
| 2507   | Layout 2 | `736ea417981f`  |
| 2503   | Layout 2 | `736ea417981f`  |
| 2498   | Layout 2 | `736ea417981f`  |
| 2492   | Layout 2 | `736ea417981f`  |
| 2487   | Layout 2 | `736ea417981f`  |
| 2480   | Layout 2 | `736ea417981f`  |
| 2474   | Layout 2 | `736ea417981f`  |
| 2468   | Layout 2 | `736ea417981f`  |
| 2460   | Layout 2 | `736ea417981f`  |
| 2453   | Layout 2 | `736ea417981f`  |
| 2444   | Layout 2 | `736ea417981f`  |
| 2438   | Layout 2 | `736ea417981f`  |
| 2434   | Layout 2 | `736ea417981f`  |
| 2429   | Layout 2 | `736ea417981f`  |
| 2421   | Layout 2 | `736ea417981f`  |
| 2414   | Layout 2 | `736ea417981f`  |
| 2407   | Layout 2 | `736ea417981f`  |
| 2401   | Layout 2 | `736ea417981f`  |
| 2397   | Layout 2 | `736ea417981f`  |
| 2393   | Layout 2 | `736ea417981f`  |
| 2384   | Layout 2 | `736ea417981f`  |
| 2378   | Layout 2 | `736ea417981f`  |
| 2372   | Layout 2 | `736ea417981f`  |
| 2358   | Layout 2 | `736ea417981f`  |
| 2352   | Layout 2 | `736ea417981f`  |
| 2347   | Layout 2 | `736ea417981f`  |
| 2343   | Layout 2 | `736ea417981f`  |
| 2335   | Layout 2 | `736ea417981f`  |
| 2327   | Layout 2 | `736ea417981f`  |
| 2324   | Layout 2 | `736ea417981f`  |
| 2319   | Layout 2 | `736ea417981f`  |
| 2313   | Layout 2 | `736ea417981f`  |
| 2308   | Layout 2 | `736ea417981f`  |
| 2302   | Layout 2 | `736ea417981f`  |
| 2295   | Layout 2 | `736ea417981f`  |
| 2290   | Layout 2 | `736ea417981f`  |
| 2284   | Layout 2 | `736ea417981f`  |
| 2276   | Layout 2 | `736ea417981f`  |
| 2269   | Layout 2 | `736ea417981f`  |
| 2259   | Layout 2 | `736ea417981f`  |
| 2250   | Layout 2 | `736ea417981f`  |
| 2243   | Layout 2 | `736ea417981f`  |
| 2235   | Layout 2 | `736ea417981f`  |
| 2229   | Layout 2 | `736ea417981f`  |
| 2224   | Layout 2 | `736ea417981f`  |
| 2218   | Layout 2 | `736ea417981f`  |
| 2215   | Layout 2 | `736ea417981f`  |
| 2207   | Layout 2 | `736ea417981f`  |
| 2203   | Layout 2 | `736ea417981f`  |
| 2196   | Layout 2 | `736ea417981f`  |
| 2192   | Layout 2 | `736ea417981f`  |
| 2189   | Layout 2 | `736ea417981f`  |
| 2183   | Layout 2 | `736ea417981f`  |
| 2179   | Layout 2 | `736ea417981f`  |
| 2171   | Layout 2 | `736ea417981f`  |
| 2163   | Layout 2 | `736ea417981f`  |
| 2156   | Layout 2 | `736ea417981f`  |
| 2151   | Layout 2 | `736ea417981f`  |
| 2147   | Layout 2 | `736ea417981f`  |
| 2142   | Layout 2 | `736ea417981f`  |
| 2138   | Layout 2 | `736ea417981f`  |
| 2134   | Layout 2 | `736ea417981f`  |
| 2130   | Layout 2 | `736ea417981f`  |
| 2122   | Layout 2 | `736ea417981f`  |
| 2107   | Layout 2 | `736ea417981f`  |
| 2098   | Layout 2 | `736ea417981f`  |
| 2089   | Layout 2 | `736ea417981f`  |
| 2081   | Layout 2 | `736ea417981f`  |
| 2073   | Layout 2 | `736ea417981f`  |
| 2067   | Layout 2 | `736ea417981f`  |
| 2063   | Layout 2 | `736ea417981f`  |
| 2059   | Layout 2 | `736ea417981f`  |
| 2052   | Layout 2 | `736ea417981f`  |
| 2044   | Layout 2 | `736ea417981f`  |
| 2039   | Layout 2 | `736ea417981f`  |
| 2032   | Layout 2 | `736ea417981f`  |
| 2025   | Layout 2 | `736ea417981f`  |
| 2011   | Layout 2 | `736ea417981f`  |
| 2005   | Layout 2 | `736ea417981f`  |
| 2000   | Layout 2 | `736ea417981f`  |
| 1996   | Layout 2 | `736ea417981f`  |
| 1991   | Layout 2 | `736ea417981f`  |
| 1985   | Layout 2 | `736ea417981f`  |
| 1980   | Layout 2 | `736ea417981f`  |
| 1969   | Layout 2 | `736ea417981f`  |
| 1964   | Layout 2 | `736ea417981f`  |
| 1958   | Layout 2 | `736ea417981f`  |
| 1950   | Layout 2 | `736ea417981f`  |
| 1945   | Layout 2 | `736ea417981f`  |
| 1937   | Layout 2 | `736ea417981f`  |
| 1933   | Layout 2 | `736ea417981f`  |
| 1927   | Layout 2 | `736ea417981f`  |
| 1921   | Layout 2 | `736ea417981f`  |
| 1914   | Layout 2 | `736ea417981f`  |
| 1908   | Layout 2 | `736ea417981f`  |
| 1897   | Layout 2 | `736ea417981f`  |
| 1892   | Layout 2 | `736ea417981f`  |
| 1886   | Layout 2 | `736ea417981f`  |
| 1881   | Layout 2 | `736ea417981f`  |
| 1871   | Layout 2 | `736ea417981f`  |
| 1866   | Layout 2 | `736ea417981f`  |
| 1862   | Layout 2 | `736ea417981f`  |
| 1854   | Layout 2 | `736ea417981f`  |
| 1846   | Layout 2 | `736ea417981f`  |
| 1838   | Layout 2 | `736ea417981f`  |
| 1832   | Layout 2 | `736ea417981f`  |
| 1826   | Layout 2 | `736ea417981f`  |
| 1822   | Layout 2 | `736ea417981f`  |
| 1818   | Layout 2 | `736ea417981f`  |
| 1804   | Layout 2 | `736ea417981f`  |
| 1794   | Layout 2 | `736ea417981f`  |
| 1790   | Layout 2 | `736ea417981f`  |
| 1784   | Layout 2 | `736ea417981f`  |
| 1774   | Layout 2 | `736ea417981f`  |
| 1771   | Layout 2 | `736ea417981f`  |
| 1762   | Layout 2 | `736ea417981f`  |
| 1759   | Layout 2 | `736ea417981f`  |
| 1754   | Layout 2 | `736ea417981f`  |
| 1749   | Layout 2 | `736ea417981f`  |
| 1743   | Layout 2 | `736ea417981f`  |
| 1737   | Layout 2 | `736ea417981f`  |
| 1731   | Layout 2 | `736ea417981f`  |
| 1725   | Layout 2 | `736ea417981f`  |
| 1717   | Layout 2 | `736ea417981f`  |
| 1710   | Layout 2 | `736ea417981f`  |
| 1704   | Layout 2 | `736ea417981f`  |
| 1698   | Layout 2 | `736ea417981f`  |
| 1690   | Layout 2 | `736ea417981f`  |
| 1685   | Layout 2 | `736ea417981f`  |
| 1680   | Layout 2 | `736ea417981f`  |
| 1674   | Layout 2 | `736ea417981f`  |
| 1668   | Layout 2 | `736ea417981f`  |
| 1659   | Layout 2 | `736ea417981f`  |
| 1649   | Layout 2 | `736ea417981f`  |
| 1642   | Layout 2 | `736ea417981f`  |
| 1636   | Layout 2 | `736ea417981f`  |
| 1628   | Layout 2 | `736ea417981f`  |
| 1622   | Layout 2 | `736ea417981f`  |
| 1614   | Layout 2 | `736ea417981f`  |
| 1608   | Layout 2 | `736ea417981f`  |
| 1602   | Layout 2 | `736ea417981f`  |
| 1598   | Layout 2 | `736ea417981f`  |
| 1594   | Layout 2 | `736ea417981f`  |
| 1590   | Layout 2 | `736ea417981f`  |
| 1587   | Layout 2 | `736ea417981f`  |
| 1584   | Layout 2 | `736ea417981f`  |
| 1579   | Layout 2 | `736ea417981f`  |
| 1572   | Layout 2 | `736ea417981f`  |
| 1565   | Layout 2 | `736ea417981f`  |
| 1559   | Layout 2 | `736ea417981f`  |
| 1554   | Layout 2 | `736ea417981f`  |
| 1547   | Layout 2 | `736ea417981f`  |
| 1537   | Layout 2 | `736ea417981f`  |
| 1529   | Layout 2 | `736ea417981f`  |
| 1524   | Layout 2 | `736ea417981f`  |
| 1519   | Layout 2 | `736ea417981f`  |
| 1509   | Layout 2 | `736ea417981f`  |
| 1506   | Layout 2 | `736ea417981f`  |
| 1504   | Layout 2 | `736ea417981f`  |
| 1500   | Layout 2 | `736ea417981f`  |
| 1493   | Layout 2 | `736ea417981f`  |
| 1489   | Layout 2 | `736ea417981f`  |
| 1485   | Layout 2 | `736ea417981f`  |
| 1481   | Layout 2 | `736ea417981f`  |
| 1474   | Layout 2 | `736ea417981f`  |
| 1466   | Layout 2 | `736ea417981f`  |
| 1462   | Layout 2 | `736ea417981f`  |
| 1459   | Layout 2 | `736ea417981f`  |
| 1453   | Layout 2 | `736ea417981f`  |
| 1450   | Layout 2 | `736ea417981f`  |
| 1445   | Layout 2 | `736ea417981f`  |
| 1439   | Layout 2 | `736ea417981f`  |
| 1433   | Layout 2 | `736ea417981f`  |
| 1430   | Layout 2 | `736ea417981f`  |
| 1426   | Layout 2 | `736ea417981f`  |
| 1421   | Layout 2 | `736ea417981f`  |
| 1417   | Layout 2 | `736ea417981f`  |
| 1416   | Layout 2 | `736ea417981f`  |
| 1409   | Layout 2 | `736ea417981f`  |
| 1405   | Layout 2 | `736ea417981f`  |
| 1401   | Layout 2 | `736ea417981f`  |
| 1396   | Layout 2 | `736ea417981f`  |
| 1391   | Layout 2 | `736ea417981f`  |
| 1390   | Layout 2 | `736ea417981f`  |
| 1386   | Layout 2 | `736ea417981f`  |
| 1381   | Layout 2 | `736ea417981f`  |
| 1379   | Layout 1 | `736ea417981f`  |
| 1372   | Layout 1 | `736ea417981f`  |
| 1366   | Layout 1 | `736ea417981f`  |
| 1364   | Layout 1 | `736ea417981f`  |
| 1363   | Layout 1 | `736ea417981f`  |
| 1360   | Layout 1 | `736ea417981f`  |
| 1358   | Layout 1 | `736ea417981f`  |
| 1355   | Layout 1 | `736ea417981f`  |
| 1351   | Layout 1 | `736ea417981f`  |
| 1348   | Layout 1 | `736ea417981f`  |
| 1346   | Layout 1 | `736ea417981f`  |
| 1341   | Layout 1 | `736ea417981f`  |
| 1340   | Layout 1 | `736ea417981f`  |
| 1338   | Layout 1 | `736ea417981f`  |
| 1335   | Layout 1 | `736ea417981f`  |
| 1333   | Layout 1 | `736ea417981f`  |
| 1329   | Layout 1 | `736ea417981f`  |
| 1327   | Layout 1 | `736ea417981f`  |
| 1324   | Layout 1 | `736ea417981f`  |
| 1321   | Layout 1 | `736ea417981f`  |
| 1319   | Layout 1 | `736ea417981f`  |
| 1318   | Layout 1 | `736ea417981f`  |
| 1316   | Layout 1 | `736ea417981f`  |
| 1313   | No file  | `736ea417981f`  |
| 1311   | No file  | `736ea417981f`  |
| 1309   | No file  | `736ea417981f`  |
| 1304   | No file  | `736ea417981f`  |
| 1292   | No file  | `736ea417981f`  |
| 1286   | No file  | `736ea417981f`  |
| 1280   | No file  | `736ea417981f`  |
| 1276   | No file  | `736ea417981f`  |
| 1267   | No file  | `736ea417981f`  |
| 1261   | No file  | `736ea417981f`  |
| 1256   | No file  | `736ea417981f`  |
| 1250   | No file  | `736ea417981f`  |
| 1246   | No file  | `736ea417981f`  |
| 1239   | No file  | `736ea417981f`  |
| 1230   | No file  | `736ea417981f`  |
| 1226   | No file  | `736ea417981f`  |
| 1220   | No file  | `736ea417981f`  |
| 1217   | No file  | `736ea417981f`  |
| 1211   | No file  | `736ea417981f`  |
| 1210   | No file  | `736ea417981f`  |
| 1208   | No file  | `736ea417981f`  |
| 1203   | No file  | `736ea417981f`  |
| 1197   | No file  | `736ea417981f`  |
| 1194   | No file  | `736ea417981f`  |
| 1192   | No file  | `736ea417981f`  |
| 1187   | No file  | `736ea417981f`  |
| 1183   | No file  | `736ea417981f`  |
| 1177   | No file  | `736ea417981f`  |
| 1173   | No file  | `736ea417981f`  |
| 1167   | No file  | `736ea417981f`  |
| 1164   | No file  | `736ea417981f`  |
| 1156   | No file  | `736ea417981f`  |
| 1149   | No file  | `736ea417981f`  |
| 1144   | No file  | `736ea417981f`  |
| 1137   | No file  | `736ea417981f`  |
| 1132   | No file  | `736ea417981f`  |
| 1127   | No file  | `736ea417981f`  |
| 1122   | No file  | `736ea417981f`  |
| 1118   | No file  | `736ea417981f`  |
| 1114   | No file  | `736ea417981f`  |
| 1109   | No file  | `736ea417981f`  |
| 1102   | No file  | `736ea417981f`  |
| 1096   | No file  | `736ea417981f`  |
| 1088   | No file  | `736ea417981f`  |
| 1081   | No file  | `736ea417981f`  |
| 1076   | No file  | `736ea417981f`  |
| 1069   | No file  | `736ea417981f`  |
| 1064   | No file  | `736ea417981f`  |
| 1058   | No file  | `736ea417981f`  |
| 1051   | No file  | `736ea417981f`  |
| 1044   | No file  | `736ea417981f`  |
| 1036   | No file  | `736ea417981f`  |
| 1026   | No file  | `736ea417981f`  |
| 1016   | No file  | `736ea417981f`  |
| 1009   | No file  | `736ea417981f`  |
| 1005   | No file  | `736ea417981f`  |
| 1000   | No file  | `736ea417981f`  |
| 998    | No file  | `736ea417981f`  |
| 990    | No file  | `736ea417981f`  |
| 979    | No file  | `736ea417981f`  |
| 972    | No file  | `736ea417981f`  |
| 963    | No file  | `736ea417981f`  |
| 955    | No file  | `736ea417981f`  |
| 946    | No file  | `736ea417981f`  |
| 938    | No file  | `736ea417981f`  |
| 927    | No file  | `736ea417981f`  |
| 911    | No file  | `736ea417981f`  |
| 904    | No file  | `736ea417981f`  |
| 899    | No file  | `736ea417981f`  |
| 894    | No file  | `736ea417981f`  |
| 885    | No file  | `736ea417981f`  |
| 879    | No file  | `736ea417981f`  |
| 872    | No file  | `736ea417981f`  |
| 864    | No file  | `736ea417981f`  |
| 855    | No file  | `736ea417981f`  |
| 853    | No file  | `736ea417981f`  |
| 845    | No file  | `736ea417981f`  |
| 837    | No file  | `736ea417981f`  |
| 829    | No file  | `736ea417981f`  |
| 822    | No file  | `736ea417981f`  |
| 814    | No file  | `736ea417981f`  |
| 805    | No file  | `736ea417981f`  |
| 794    | No file  | `736ea417981f`  |
| 787    | No file  | `736ea417981f`  |
| 780    | No file  | `736ea417981f`  |
| 771    | No file  | `736ea417981f`  |
| 760    | No file  | `736ea417981f`  |
| 748    | No file  | `736ea417981f`  |
| 741    | No file  | `736ea417981f`  |
| 736    | No file  | `736ea417981f`  |
| 731    | No file  | `736ea417981f`  |
| 723    | No file  | `736ea417981f`  |
| 711    | No file  | `736ea417981f`  |
| 707    | No file  | `736ea417981f`  |
| 697    | No file  | `736ea417981f`  |
| 689    | No file  | `736ea417981f`  |
| 683    | No file  | `736ea417981f`  |
| 678    | No file  | `736ea417981f`  |
| 670    | No file  | `736ea417981f`  |
| 661    | No file  | `736ea417981f`  |
| 656    | No file  | `736ea417981f`  |
| 652    | No file  | `736ea417981f`  |
| 643    | No file  | `736ea417981f`  |
| 637    | No file  | `736ea417981f`  |
| 630    | No file  | `736ea417981f`  |
| 627    | No file  | `736ea417981f`  |
| 621    | No file  | `736ea417981f`  |
| 617    | No file  | `736ea417981f`  |
| 615    | No file  | `736ea417981f`  |
| 606    | No file  | `736ea417981f`  |
| 599    | No file  | `736ea417981f`  |
| 592    | No file  | `736ea417981f`  |
| 586    | No file  | `736ea417981f`  |
| 577    | No file  | `736ea417981f`  |
| 569    | No file  | `736ea417981f`  |
| 561    | No file  | `736ea417981f`  |
| 554    | No file  | `736ea417981f`  |
| 542    | No file  | `736ea417981f`  |
| 532    | No file  | `736ea417981f`  |
| 531    | No file  | `736ea417981f`  |
| 526    | No file  | `736ea417981f`  |
| 521    | No file  | `736ea417981f`  |
| 517    | No file  | `736ea417981f`  |
| 510    | No file  | `736ea417981f`  |
| 508    | No file  | `736ea417981f`  |
| 504    | No file  | `736ea417981f`  |
| 497    | No file  | `736ea417981f`  |
| 491    | No file  | `736ea417981f`  |
| 485    | No file  | `736ea417981f`  |
| 478    | No file  | `736ea417981f`  |
| 472    | No file  | `736ea417981f`  |
| 466    | No file  | `736ea417981f`  |
| 457    | No file  | `736ea417981f`  |
| 452    | No file  | `736ea417981f`  |
| 449    | No file  | `736ea417981f`  |
| 435    | No file  | `736ea417981f`  |

<!-- versions:end -->

## Companion Files

None. The handler names the items with LOC type 0 from `languagedata_*.loc`
when it is loaded.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                                         |
| ------------------- | -------------- | ------------ | ------------------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                                  |
| `+0x04`             | u32            | row_count    | Number of rows: `504` up to client 1771, `0` from client 1774 |
| `+0x08`             | Row[row_count] | rows         | See Row                                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends                 |
| `string_table+0x04` | u32            | zero         | Always `0`                                                    |

### Row (12 bytes)

| Offset  | Type | Field                            | Notes                                                         |
| ------- | ---- | -------------------------------- | ------------------------------------------------------------- |
| `+0x00` | u32  | drop_item_key                    | `DropItemKey`, unique                                         |
| `+0x04` | u32  | change_item_key                  | `ChangeItemKey`: `723001` (Weapon Box) for drop item `770001` |
| `+0x08` | u32  | change_item_key_from_player_drop | `ChangeItemKeyFromPlayerDrop`                                 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 1

No item for a drop from a player.

### Row (8 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | drop_item_key   |       |
| `+0x04` | u32  | change_item_key |       |

## Field Names

The names are the columns of the `Itemchange_Table` sheet of the version 1784
server datasheets. All 504 rows of client 1771 equal the sheet in every
column.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 2.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_bss/pabr_values/battleroyale_tables.py`.
