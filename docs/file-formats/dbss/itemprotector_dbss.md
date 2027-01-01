# `itemprotector.dbss` Format

## Purpose

The items that protect an enhancement: one 5-byte row per item with its
protect type. On client 3483 the 13 rows are hammers (J's Hammer of
Loyalty and of Precision, Primordial, Obsidian, Ancient and Causality
Hammer) and crystals (Crystals of Origin, Crystals of Fate). The file is a
plain PABR table after decoding and has no `itemprotectoroffset.dbss`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 1      | 1466 and later | `itemprotector.dbss` | 100   | 16 Row  | 5         |

| Layout | File                 | Known          | Unknown    |
| ------ | -------------------- | -------------- | ---------- |
| 1      | `itemprotector.dbss` | 100 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `093981321696`  |
| 3561   | Layout 1 | `093981321696`  |
| 3537   | Layout 1 | `093981321696`  |
| 3483   | Layout 1 | `093981321696`  |
| 3482   | Layout 1 | `093981321696`  |
| 3474   | Layout 1 | `093981321696`  |
| 3473   | Layout 1 | `093981321696`  |
| 3464   | Layout 1 | `093981321696`  |
| 3458   | Layout 1 | `093981321696`  |
| 3454   | Layout 1 | `093981321696`  |
| 3444   | Layout 1 | `093981321696`  |
| 3435   | Layout 1 | `093981321696`  |
| 3426   | Layout 1 | `093981321696`  |
| 3418   | Layout 1 | `093981321696`  |
| 3412   | Layout 1 | `093981321696`  |
| 3402   | Layout 1 | `093981321696`  |
| 3396   | Layout 1 | `093981321696`  |
| 3387   | Layout 1 | `093981321696`  |
| 3381   | Layout 1 | `093981321696`  |
| 3373   | Layout 1 | `093981321696`  |
| 3364   | Layout 1 | `093981321696`  |
| 3356   | Layout 1 | `093981321696`  |
| 3349   | Layout 1 | `093981321696`  |
| 3342   | Layout 1 | `093981321696`  |
| 3335   | Layout 1 | `093981321696`  |
| 3326   | Layout 1 | `093981321696`  |
| 3321   | Layout 1 | `093981321696`  |
| 3314   | Layout 1 | `093981321696`  |
| 3303   | Layout 1 | `093981321696`  |
| 3302   | Layout 1 | `093981321696`  |
| 3293   | Layout 1 | `093981321696`  |
| 3283   | Layout 1 | `093981321696`  |
| 3275   | Layout 1 | `093981321696`  |
| 3267   | Layout 1 | `093981321696`  |
| 3258   | Layout 1 | `093981321696`  |
| 3251   | Layout 1 | `093981321696`  |
| 3242   | Layout 1 | `093981321696`  |
| 3235   | Layout 1 | `093981321696`  |
| 3229   | Layout 1 | `093981321696`  |
| 3212   | Layout 1 | `093981321696`  |
| 3203   | Layout 1 | `093981321696`  |
| 3193   | Layout 1 | `093981321696`  |
| 3186   | Layout 1 | `093981321696`  |
| 3177   | Layout 1 | `093981321696`  |
| 3169   | Layout 1 | `093981321696`  |
| 3158   | Layout 1 | `093981321696`  |
| 3151   | Layout 1 | `093981321696`  |
| 3144   | Layout 1 | `093981321696`  |
| 3133   | Layout 1 | `093981321696`  |
| 3125   | Layout 1 | `093981321696`  |
| 3118   | Layout 1 | `093981321696`  |
| 3111   | Layout 1 | `093981321696`  |
| 3103   | Layout 1 | `093981321696`  |
| 3095   | Layout 1 | `093981321696`  |
| 3086   | Layout 1 | `093981321696`  |
| 3072   | Layout 1 | `093981321696`  |
| 3062   | Layout 1 | `093981321696`  |
| 3052   | Layout 1 | `093981321696`  |
| 3045   | Layout 1 | `093981321696`  |
| 3037   | Layout 1 | `093981321696`  |
| 3030   | Layout 1 | `093981321696`  |
| 3021   | Layout 1 | `093981321696`  |
| 3012   | Layout 1 | `093981321696`  |
| 3002   | Layout 1 | `093981321696`  |
| 2995   | Layout 1 | `093981321696`  |
| 2987   | Layout 1 | `093981321696`  |
| 2978   | Layout 1 | `093981321696`  |
| 2970   | Layout 1 | `093981321696`  |
| 2959   | Layout 1 | `093981321696`  |
| 2951   | Layout 1 | `093981321696`  |
| 2942   | Layout 1 | `093981321696`  |
| 2935   | Layout 1 | `093981321696`  |
| 2932   | Layout 1 | `093981321696`  |
| 2923   | Layout 1 | `093981321696`  |
| 2919   | Layout 1 | `093981321696`  |
| 2907   | Layout 1 | `093981321696`  |
| 2900   | Layout 1 | `093981321696`  |
| 2891   | Layout 1 | `093981321696`  |
| 2882   | Layout 1 | `093981321696`  |
| 2872   | Layout 1 | `093981321696`  |
| 2863   | Layout 1 | `093981321696`  |
| 2855   | Layout 1 | `093981321696`  |
| 2849   | Layout 1 | `093981321696`  |
| 2844   | Layout 1 | `093981321696`  |
| 2834   | Layout 1 | `093981321696`  |
| 2825   | Layout 1 | `093981321696`  |
| 2819   | Layout 1 | `093981321696`  |
| 2811   | Layout 1 | `093981321696`  |
| 2803   | Layout 1 | `093981321696`  |
| 2794   | Layout 1 | `093981321696`  |
| 2783   | Layout 1 | `093981321696`  |
| 2774   | Layout 1 | `093981321696`  |
| 2765   | Layout 1 | `093981321696`  |
| 2756   | Layout 1 | `093981321696`  |
| 2750   | Layout 1 | `093981321696`  |
| 2743   | Layout 1 | `093981321696`  |
| 2736   | Layout 1 | `093981321696`  |
| 2726   | Layout 1 | `093981321696`  |
| 2717   | Layout 1 | `093981321696`  |
| 2709   | Layout 1 | `093981321696`  |
| 2703   | Layout 1 | `093981321696`  |
| 2695   | Layout 1 | `093981321696`  |
| 2684   | Layout 1 | `093981321696`  |
| 2672   | Layout 1 | `093981321696`  |
| 2665   | Layout 1 | `093981321696`  |
| 2657   | Layout 1 | `093981321696`  |
| 2649   | Layout 1 | `093981321696`  |
| 2644   | Layout 1 | `093981321696`  |
| 2637   | Layout 1 | `093981321696`  |
| 2629   | Layout 1 | `093981321696`  |
| 2619   | Layout 1 | `093981321696`  |
| 2612   | Layout 1 | `093981321696`  |
| 2606   | Layout 1 | `093981321696`  |
| 2602   | Layout 1 | `093981321696`  |
| 2601   | Layout 1 | `093981321696`  |
| 2592   | Layout 1 | `093981321696`  |
| 2583   | Layout 1 | `093981321696`  |
| 2575   | Layout 1 | `093981321696`  |
| 2567   | Layout 1 | `093981321696`  |
| 2560   | Layout 1 | `093981321696`  |
| 2553   | Layout 1 | `093981321696`  |
| 2545   | Layout 1 | `093981321696`  |
| 2538   | Layout 1 | `093981321696`  |
| 2529   | Layout 1 | `093981321696`  |
| 2519   | Layout 1 | `093981321696`  |
| 2513   | Layout 1 | `093981321696`  |
| 2510   | Layout 1 | `093981321696`  |
| 2507   | Layout 1 | `093981321696`  |
| 2503   | Layout 1 | `093981321696`  |
| 2498   | Layout 1 | `093981321696`  |
| 2492   | Layout 1 | `093981321696`  |
| 2487   | Layout 1 | `093981321696`  |
| 2480   | Layout 1 | `093981321696`  |
| 2474   | Layout 1 | `093981321696`  |
| 2468   | Layout 1 | `093981321696`  |
| 2460   | Layout 1 | `093981321696`  |
| 2453   | Layout 1 | `093981321696`  |
| 2444   | Layout 1 | `093981321696`  |
| 2438   | Layout 1 | `093981321696`  |
| 2434   | Layout 1 | `093981321696`  |
| 2429   | Layout 1 | `093981321696`  |
| 2421   | Layout 1 | `093981321696`  |
| 2414   | Layout 1 | `093981321696`  |
| 2407   | Layout 1 | `093981321696`  |
| 2401   | Layout 1 | `093981321696`  |
| 2397   | Layout 1 | `093981321696`  |
| 2393   | Layout 1 | `093981321696`  |
| 2384   | Layout 1 | `093981321696`  |
| 2378   | Layout 1 | `093981321696`  |
| 2372   | Layout 1 | `093981321696`  |
| 2358   | Layout 1 | `093981321696`  |
| 2352   | Layout 1 | `093981321696`  |
| 2347   | Layout 1 | `093981321696`  |
| 2343   | Layout 1 | `093981321696`  |
| 2335   | Layout 1 | `093981321696`  |
| 2327   | Layout 1 | `093981321696`  |
| 2324   | Layout 1 | `093981321696`  |
| 2319   | Layout 1 | `093981321696`  |
| 2313   | Layout 1 | `093981321696`  |
| 2308   | Layout 1 | `093981321696`  |
| 2302   | Layout 1 | `093981321696`  |
| 2295   | Layout 1 | `093981321696`  |
| 2290   | Layout 1 | `093981321696`  |
| 2284   | Layout 1 | `093981321696`  |
| 2276   | Layout 1 | `093981321696`  |
| 2269   | Layout 1 | `093981321696`  |
| 2259   | Layout 1 | `093981321696`  |
| 2250   | Layout 1 | `093981321696`  |
| 2243   | Layout 1 | `093981321696`  |
| 2235   | Layout 1 | `093981321696`  |
| 2229   | Layout 1 | `093981321696`  |
| 2224   | Layout 1 | `093981321696`  |
| 2218   | Layout 1 | `093981321696`  |
| 2215   | Layout 1 | `093981321696`  |
| 2207   | Layout 1 | `093981321696`  |
| 2203   | Layout 1 | `093981321696`  |
| 2196   | Layout 1 | `093981321696`  |
| 2192   | Layout 1 | `093981321696`  |
| 2189   | Layout 1 | `093981321696`  |
| 2183   | Layout 1 | `093981321696`  |
| 2179   | Layout 1 | `093981321696`  |
| 2171   | Layout 1 | `093981321696`  |
| 2163   | Layout 1 | `093981321696`  |
| 2156   | Layout 1 | `093981321696`  |
| 2151   | Layout 1 | `093981321696`  |
| 2147   | Layout 1 | `093981321696`  |
| 2142   | Layout 1 | `093981321696`  |
| 2138   | Layout 1 | `093981321696`  |
| 2134   | Layout 1 | `093981321696`  |
| 2130   | Layout 1 | `093981321696`  |
| 2122   | Layout 1 | `093981321696`  |
| 2107   | Layout 1 | `093981321696`  |
| 2098   | Layout 1 | `093981321696`  |
| 2089   | Layout 1 | `093981321696`  |
| 2081   | Layout 1 | `093981321696`  |
| 2073   | Layout 1 | `093981321696`  |
| 2067   | Layout 1 | `093981321696`  |
| 2063   | Layout 1 | `093981321696`  |
| 2059   | Layout 1 | `093981321696`  |
| 2052   | Layout 1 | `093981321696`  |
| 2044   | Layout 1 | `093981321696`  |
| 2039   | Layout 1 | `093981321696`  |
| 2032   | Layout 1 | `093981321696`  |
| 2025   | Layout 1 | `093981321696`  |
| 2011   | Layout 1 | `093981321696`  |
| 2005   | Layout 1 | `093981321696`  |
| 2000   | Layout 1 | `093981321696`  |
| 1996   | Layout 1 | `093981321696`  |
| 1991   | Layout 1 | `093981321696`  |
| 1985   | Layout 1 | `093981321696`  |
| 1980   | Layout 1 | `093981321696`  |
| 1969   | Layout 1 | `093981321696`  |
| 1964   | Layout 1 | `093981321696`  |
| 1958   | Layout 1 | `093981321696`  |
| 1950   | Layout 1 | `093981321696`  |
| 1945   | Layout 1 | `093981321696`  |
| 1937   | Layout 1 | `093981321696`  |
| 1933   | Layout 1 | `093981321696`  |
| 1927   | Layout 1 | `093981321696`  |
| 1921   | Layout 1 | `093981321696`  |
| 1914   | Layout 1 | `093981321696`  |
| 1908   | Layout 1 | `093981321696`  |
| 1897   | Layout 1 | `093981321696`  |
| 1892   | Layout 1 | `093981321696`  |
| 1886   | Layout 1 | `093981321696`  |
| 1881   | Layout 1 | `093981321696`  |
| 1871   | Layout 1 | `093981321696`  |
| 1866   | Layout 1 | `093981321696`  |
| 1862   | Layout 1 | `093981321696`  |
| 1854   | Layout 1 | `093981321696`  |
| 1846   | Layout 1 | `093981321696`  |
| 1838   | Layout 1 | `093981321696`  |
| 1832   | Layout 1 | `093981321696`  |
| 1826   | Layout 1 | `093981321696`  |
| 1822   | Layout 1 | `093981321696`  |
| 1818   | Layout 1 | `093981321696`  |
| 1804   | Layout 1 | `093981321696`  |
| 1794   | Layout 1 | `093981321696`  |
| 1790   | Layout 1 | `093981321696`  |
| 1784   | Layout 1 | `093981321696`  |
| 1774   | Layout 1 | `093981321696`  |
| 1771   | Layout 1 | `093981321696`  |
| 1762   | Layout 1 | `093981321696`  |
| 1759   | Layout 1 | `093981321696`  |
| 1754   | Layout 1 | `093981321696`  |
| 1749   | Layout 1 | `093981321696`  |
| 1743   | Layout 1 | `093981321696`  |
| 1737   | Layout 1 | `093981321696`  |
| 1731   | Layout 1 | `093981321696`  |
| 1725   | Layout 1 | `093981321696`  |
| 1717   | Layout 1 | `093981321696`  |
| 1710   | Layout 1 | `093981321696`  |
| 1704   | Layout 1 | `093981321696`  |
| 1698   | Layout 1 | `093981321696`  |
| 1690   | Layout 1 | `093981321696`  |
| 1685   | Layout 1 | `093981321696`  |
| 1680   | Layout 1 | `093981321696`  |
| 1674   | Layout 1 | `093981321696`  |
| 1668   | Layout 1 | `093981321696`  |
| 1659   | Layout 1 | `093981321696`  |
| 1649   | Layout 1 | `093981321696`  |
| 1642   | Layout 1 | `093981321696`  |
| 1636   | Layout 1 | `093981321696`  |
| 1628   | Layout 1 | `093981321696`  |
| 1622   | Layout 1 | `093981321696`  |
| 1614   | Layout 1 | `093981321696`  |
| 1608   | Layout 1 | `093981321696`  |
| 1602   | Layout 1 | `093981321696`  |
| 1598   | Layout 1 | `093981321696`  |
| 1594   | Layout 1 | `093981321696`  |
| 1590   | Layout 1 | `093981321696`  |
| 1587   | Layout 1 | `093981321696`  |
| 1584   | Layout 1 | `093981321696`  |
| 1579   | Layout 1 | `093981321696`  |
| 1572   | Layout 1 | `093981321696`  |
| 1565   | Layout 1 | `093981321696`  |
| 1559   | Layout 1 | `093981321696`  |
| 1554   | Layout 1 | `093981321696`  |
| 1547   | Layout 1 | `093981321696`  |
| 1537   | Layout 1 | `093981321696`  |
| 1529   | Layout 1 | `093981321696`  |
| 1524   | Layout 1 | `093981321696`  |
| 1519   | Layout 1 | `093981321696`  |
| 1509   | Layout 1 | `093981321696`  |
| 1506   | Layout 1 | `093981321696`  |
| 1504   | Layout 1 | `093981321696`  |
| 1500   | Layout 1 | `093981321696`  |
| 1493   | Layout 1 | `093981321696`  |
| 1489   | Layout 1 | `093981321696`  |
| 1485   | Layout 1 | `093981321696`  |
| 1481   | Layout 1 | `093981321696`  |
| 1474   | Layout 1 | `093981321696`  |
| 1466   | Layout 1 | `093981321696`  |
| 1462   | No file  | `093981321696`  |
| 1459   | No file  | `093981321696`  |
| 1453   | No file  | `093981321696`  |
| 1450   | No file  | `093981321696`  |
| 1445   | No file  | `093981321696`  |
| 1439   | No file  | `093981321696`  |
| 1433   | No file  | `093981321696`  |
| 1430   | No file  | `093981321696`  |
| 1426   | No file  | `093981321696`  |
| 1421   | No file  | `093981321696`  |
| 1417   | No file  | `093981321696`  |
| 1416   | No file  | `093981321696`  |
| 1409   | No file  | `093981321696`  |
| 1405   | No file  | `093981321696`  |
| 1401   | No file  | `093981321696`  |
| 1396   | No file  | `093981321696`  |
| 1391   | No file  | `093981321696`  |
| 1390   | No file  | `093981321696`  |
| 1386   | No file  | `093981321696`  |
| 1381   | No file  | `093981321696`  |
| 1379   | No file  | `093981321696`  |
| 1372   | No file  | `093981321696`  |
| 1366   | No file  | `093981321696`  |
| 1364   | No file  | `093981321696`  |
| 1363   | No file  | `093981321696`  |
| 1360   | No file  | `093981321696`  |
| 1358   | No file  | `093981321696`  |
| 1355   | No file  | `093981321696`  |
| 1351   | No file  | `093981321696`  |
| 1348   | No file  | `093981321696`  |
| 1346   | No file  | `093981321696`  |
| 1341   | No file  | `093981321696`  |
| 1340   | No file  | `093981321696`  |
| 1338   | No file  | `093981321696`  |
| 1335   | No file  | `093981321696`  |
| 1333   | No file  | `093981321696`  |
| 1329   | No file  | `093981321696`  |
| 1327   | No file  | `093981321696`  |
| 1324   | No file  | `093981321696`  |
| 1321   | No file  | `093981321696`  |
| 1319   | No file  | `093981321696`  |
| 1318   | No file  | `093981321696`  |
| 1316   | No file  | `093981321696`  |
| 1313   | No file  | `093981321696`  |
| 1311   | No file  | `093981321696`  |
| 1309   | No file  | `093981321696`  |
| 1304   | No file  | `093981321696`  |
| 1292   | No file  | `093981321696`  |
| 1286   | No file  | `093981321696`  |
| 1280   | No file  | `093981321696`  |
| 1276   | No file  | `093981321696`  |
| 1267   | No file  | `093981321696`  |
| 1261   | No file  | `093981321696`  |
| 1256   | No file  | `093981321696`  |
| 1250   | No file  | `093981321696`  |
| 1246   | No file  | `093981321696`  |
| 1239   | No file  | `093981321696`  |
| 1230   | No file  | `093981321696`  |
| 1226   | No file  | `093981321696`  |
| 1220   | No file  | `093981321696`  |
| 1217   | No file  | `093981321696`  |
| 1211   | No file  | `093981321696`  |
| 1210   | No file  | `093981321696`  |
| 1208   | No file  | `093981321696`  |
| 1203   | No file  | `093981321696`  |
| 1197   | No file  | `093981321696`  |
| 1194   | No file  | `093981321696`  |
| 1192   | No file  | `093981321696`  |
| 1187   | No file  | `093981321696`  |
| 1183   | No file  | `093981321696`  |
| 1177   | No file  | `093981321696`  |
| 1173   | No file  | `093981321696`  |
| 1167   | No file  | `093981321696`  |
| 1164   | No file  | `093981321696`  |
| 1156   | No file  | `093981321696`  |
| 1149   | No file  | `093981321696`  |
| 1144   | No file  | `093981321696`  |
| 1137   | No file  | `093981321696`  |
| 1132   | No file  | `093981321696`  |
| 1127   | No file  | `093981321696`  |
| 1122   | No file  | `093981321696`  |
| 1118   | No file  | `093981321696`  |
| 1114   | No file  | `093981321696`  |
| 1109   | No file  | `093981321696`  |
| 1102   | No file  | `093981321696`  |
| 1096   | No file  | `093981321696`  |
| 1088   | No file  | `093981321696`  |
| 1081   | No file  | `093981321696`  |
| 1076   | No file  | `093981321696`  |
| 1069   | No file  | `093981321696`  |
| 1064   | No file  | `093981321696`  |
| 1058   | No file  | `093981321696`  |
| 1051   | No file  | `093981321696`  |
| 1044   | No file  | `093981321696`  |
| 1036   | No file  | `093981321696`  |
| 1026   | No file  | `093981321696`  |
| 1016   | No file  | `093981321696`  |
| 1009   | No file  | `093981321696`  |
| 1005   | No file  | `093981321696`  |
| 1000   | No file  | `093981321696`  |
| 998    | No file  | `093981321696`  |
| 990    | No file  | `093981321696`  |
| 979    | No file  | `093981321696`  |
| 972    | No file  | `093981321696`  |
| 963    | No file  | `093981321696`  |
| 955    | No file  | `093981321696`  |
| 946    | No file  | `093981321696`  |
| 938    | No file  | `093981321696`  |
| 927    | No file  | `093981321696`  |
| 911    | No file  | `093981321696`  |
| 904    | No file  | `093981321696`  |
| 899    | No file  | `093981321696`  |
| 894    | No file  | `093981321696`  |
| 885    | No file  | `093981321696`  |
| 879    | No file  | `093981321696`  |
| 872    | No file  | `093981321696`  |
| 864    | No file  | `093981321696`  |
| 855    | No file  | `093981321696`  |
| 853    | No file  | `093981321696`  |
| 845    | No file  | `093981321696`  |
| 837    | No file  | `093981321696`  |
| 829    | No file  | `093981321696`  |
| 822    | No file  | `093981321696`  |
| 814    | No file  | `093981321696`  |
| 805    | No file  | `093981321696`  |
| 794    | No file  | `093981321696`  |
| 787    | No file  | `093981321696`  |
| 780    | No file  | `093981321696`  |
| 771    | No file  | `093981321696`  |
| 760    | No file  | `093981321696`  |
| 748    | No file  | `093981321696`  |
| 741    | No file  | `093981321696`  |
| 736    | No file  | `093981321696`  |
| 731    | No file  | `093981321696`  |
| 723    | No file  | `093981321696`  |
| 711    | No file  | `093981321696`  |
| 707    | No file  | `093981321696`  |
| 697    | No file  | `093981321696`  |
| 689    | No file  | `093981321696`  |
| 683    | No file  | `093981321696`  |
| 678    | No file  | `093981321696`  |
| 670    | No file  | `093981321696`  |
| 661    | No file  | `093981321696`  |
| 656    | No file  | `093981321696`  |
| 652    | No file  | `093981321696`  |
| 643    | No file  | `093981321696`  |
| 637    | No file  | `093981321696`  |
| 630    | No file  | `093981321696`  |
| 627    | No file  | `093981321696`  |
| 621    | No file  | `093981321696`  |
| 617    | No file  | `093981321696`  |
| 615    | No file  | `093981321696`  |
| 606    | No file  | `093981321696`  |
| 599    | No file  | `093981321696`  |
| 592    | No file  | `093981321696`  |
| 586    | No file  | `093981321696`  |
| 577    | No file  | `093981321696`  |
| 569    | No file  | `093981321696`  |
| 561    | No file  | `093981321696`  |
| 554    | No file  | `093981321696`  |
| 542    | No file  | `093981321696`  |
| 532    | No file  | `093981321696`  |
| 531    | No file  | `093981321696`  |
| 526    | No file  | `093981321696`  |
| 521    | No file  | `093981321696`  |
| 517    | No file  | `093981321696`  |
| 510    | No file  | `093981321696`  |
| 508    | No file  | `093981321696`  |
| 504    | No file  | `093981321696`  |
| 497    | No file  | `093981321696`  |
| 491    | No file  | `093981321696`  |
| 485    | No file  | `093981321696`  |
| 478    | No file  | `093981321696`  |
| 472    | No file  | `093981321696`  |
| 466    | No file  | `093981321696`  |
| 457    | No file  | `093981321696`  |
| 452    | No file  | `093981321696`  |
| 449    | No file  | `093981321696`  |
| 435    | No file  | `093981321696`  |

<!-- versions:end -->

## Companion Files

None. The handler names each item with LOC type 0 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of items                               |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (5 bytes)

| Offset  | Type | Field        | Notes                                                      |
| ------- | ---- | ------------ | ---------------------------------------------------------- |
| `+0x00` | u32  | item_key     | The protector item (LOC type 0 name); unique per file      |
| `+0x04` | u8   | protect_type | `0` or `1`; see Items and Open Questions                   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                   |
| ------- | ------------------ | ------------ | ----------------------- |
| `+0x00` | u32                | string_count | Number of strings       |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Items

The 13 rows of client 3483, in file order. The gear each hammer is for comes
from its LOC type 0 description (`str_id4` 1); the crystals have none.

| `item_key` | Item                            | `protect_type` | For                                      |
| ---------- | ------------------------------- | -------------- | ---------------------------------------- |
| 790876     | Causality Hammer                | 0              | Ekleta and Apeiron accessories, PRI (I) or higher |
| 790872     | Ancient Hammer - HEX (VI)       | 0              | Kharazad accessories at HEX (VI)         |
| 790871     | Ancient Hammer - PEN (V)        | 0              | Kharazad accessories at PEN (V)          |
| 767177     | [Event] Frozen Crystal of Fate  | 0              |                                          |
| 767176     | [Event] Fiery Crystal of Fate   | 1              |                                          |
| 767131     | Ancient Hammer                  | 0              | Kharazad accessories, TRI (III) or higher |
| 767130     | Primordial Hammer               | 1              | Sovereign weapons, TRI (III) or higher   |
| 767291     | Obsidian Hammer                 | 1              | Blackstar weapons at TET (IV)            |
| 761803     | Silent Crystal of Origin        | 1              |                                          |
| 761802     | Distorted Crystal of Origin     | 1              |                                          |
| 761801     | Desperate Crystal of Origin     | 1              |                                          |
| 45078      | J's Hammer of Precision         | 0              |                                          |
| 45077      | J's Hammer of Loyalty           | 1              |                                          |

Client 1784 has the last two rows only.

## Field Names

The names follow the `Enchant_Protect` sheet of the version 1784 server
datasheets, also in that server's `datasheet_enchantdatatable_new.xlsm`:
columns `ItemKey` and `ProtectType`, 6 rows. Both rows of the client 1784
file match a sheet row on both columns (2 of 2: `45077` with `1`, `45078`
with `0`). The other 4 sheet rows (`994457` to `994460`, each named `J의 정밀한
망치` in the xlsm's `#ItemName` column, which is not compiled) are not in the
client 1784 file.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/item_tables.py`: the item
  key, its icon and LOC name, and the protect type.

## Open Questions

### What `protect_type` Selects

On client 3483 every hammer for accessories stores `0` (Ancient Hammer and
its PEN and HEX versions, Causality Hammer) and every hammer for weapons
stores `1` (Primordial, Obsidian), so the value may pick the gear kind the
protector applies to. J's Hammer of Precision (`0`) and of Loyalty (`1`)
and the crystals have no gear list in their LOC text to test it against.
