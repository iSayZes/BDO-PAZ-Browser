# `rosewargimicfiercebattlebuffstaicstatus.bss` Format

## Purpose

The Rose War gimmick sanctums and what they hand out: one row per gimmick
character with five (character key, u32) pairs and a u8. On client 3474
the file has one row, for Mysterious Statue (`21699`), the statue of the
Altar of Spirits sanctum in
[`rosewarfiercebattlemonsterstaticstatus.bss`](rosewarfiercebattlemonsterstaticstatus_bss.md).
Its pairs are Cannon with `4`, Elephant with `3`, Ballista with `1`,
Ancient Chariot with `1`, and an empty pair.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                          | Bytes | Records               | Row bytes |
| ------ | -------------- | --------------------------------------------- | ----- | --------------------- | --------- |
| 2      | 3561 and later | `rosewargimicfiercebattlebuffstaicstatus.bss` | 65    | 1 Row, 1 String Table | 45        |
| 1      | 2545 to 3537   | `rosewargimicfiercebattlebuffstaicstatus.bss` | 63    | 1 Row, 1 String Table | 43        |

| Layout | File                                          | Known        | Unknown      |
| ------ | --------------------------------------------- | ------------ | ------------ |
| 2      | `rosewargimicfiercebattlebuffstaicstatus.bss` | 44 B (67.7%) | 21 B (32.3%) |
| 1      | `rosewargimicfiercebattlebuffstaicstatus.bss` | 42 B (66.7%) | 21 B (33.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `4bb610235135`  |
| 3561   | Layout 2 | `4bb610235135`  |
| 3537   | Layout 1 | `4bb610235135`  |
| 3483   | Layout 1 | `4bb610235135`  |
| 3482   | Layout 1 | `4bb610235135`  |
| 3474   | Layout 1 | `4bb610235135`  |
| 3473   | Layout 1 | `4bb610235135`  |
| 3464   | Layout 1 | `4bb610235135`  |
| 3458   | Layout 1 | `4bb610235135`  |
| 3454   | Layout 1 | `4bb610235135`  |
| 3444   | Layout 1 | `4bb610235135`  |
| 3435   | Layout 1 | `4bb610235135`  |
| 3426   | Layout 1 | `4bb610235135`  |
| 3418   | Layout 1 | `4bb610235135`  |
| 3412   | Layout 1 | `4bb610235135`  |
| 3402   | Layout 1 | `4bb610235135`  |
| 3396   | Layout 1 | `4bb610235135`  |
| 3387   | Layout 1 | `4bb610235135`  |
| 3381   | Layout 1 | `4bb610235135`  |
| 3373   | Layout 1 | `4bb610235135`  |
| 3364   | Layout 1 | `4bb610235135`  |
| 3356   | Layout 1 | `4bb610235135`  |
| 3349   | Layout 1 | `4bb610235135`  |
| 3342   | Layout 1 | `4bb610235135`  |
| 3335   | Layout 1 | `4bb610235135`  |
| 3326   | Layout 1 | `4bb610235135`  |
| 3321   | Layout 1 | `4bb610235135`  |
| 3314   | Layout 1 | `4bb610235135`  |
| 3303   | Layout 1 | `4bb610235135`  |
| 3302   | Layout 1 | `4bb610235135`  |
| 3293   | Layout 1 | `4bb610235135`  |
| 3283   | Layout 1 | `4bb610235135`  |
| 3275   | Layout 1 | `4bb610235135`  |
| 3267   | Layout 1 | `4bb610235135`  |
| 3258   | Layout 1 | `4bb610235135`  |
| 3251   | Layout 1 | `4bb610235135`  |
| 3242   | Layout 1 | `4bb610235135`  |
| 3235   | Layout 1 | `4bb610235135`  |
| 3229   | Layout 1 | `4bb610235135`  |
| 3212   | Layout 1 | `4bb610235135`  |
| 3203   | Layout 1 | `4bb610235135`  |
| 3193   | Layout 1 | `4bb610235135`  |
| 3186   | Layout 1 | `4bb610235135`  |
| 3177   | Layout 1 | `4bb610235135`  |
| 3169   | Layout 1 | `4bb610235135`  |
| 3158   | Layout 1 | `4bb610235135`  |
| 3151   | Layout 1 | `4bb610235135`  |
| 3144   | Layout 1 | `4bb610235135`  |
| 3133   | Layout 1 | `4bb610235135`  |
| 3125   | Layout 1 | `4bb610235135`  |
| 3118   | Layout 1 | `4bb610235135`  |
| 3111   | Layout 1 | `4bb610235135`  |
| 3103   | Layout 1 | `4bb610235135`  |
| 3095   | Layout 1 | `4bb610235135`  |
| 3086   | Layout 1 | `4bb610235135`  |
| 3072   | Layout 1 | `4bb610235135`  |
| 3062   | Layout 1 | `4bb610235135`  |
| 3052   | Layout 1 | `4bb610235135`  |
| 3045   | Layout 1 | `4bb610235135`  |
| 3037   | Layout 1 | `4bb610235135`  |
| 3030   | Layout 1 | `4bb610235135`  |
| 3021   | Layout 1 | `4bb610235135`  |
| 3012   | Layout 1 | `4bb610235135`  |
| 3002   | Layout 1 | `4bb610235135`  |
| 2995   | Layout 1 | `4bb610235135`  |
| 2987   | Layout 1 | `4bb610235135`  |
| 2978   | Layout 1 | `4bb610235135`  |
| 2970   | Layout 1 | `4bb610235135`  |
| 2959   | Layout 1 | `4bb610235135`  |
| 2951   | Layout 1 | `4bb610235135`  |
| 2942   | Layout 1 | `4bb610235135`  |
| 2935   | Layout 1 | `4bb610235135`  |
| 2932   | Layout 1 | `4bb610235135`  |
| 2923   | Layout 1 | `4bb610235135`  |
| 2919   | Layout 1 | `4bb610235135`  |
| 2907   | Layout 1 | `4bb610235135`  |
| 2900   | Layout 1 | `4bb610235135`  |
| 2891   | Layout 1 | `4bb610235135`  |
| 2882   | Layout 1 | `4bb610235135`  |
| 2872   | Layout 1 | `4bb610235135`  |
| 2863   | Layout 1 | `4bb610235135`  |
| 2855   | Layout 1 | `4bb610235135`  |
| 2849   | Layout 1 | `4bb610235135`  |
| 2844   | Layout 1 | `4bb610235135`  |
| 2834   | Layout 1 | `4bb610235135`  |
| 2825   | Layout 1 | `4bb610235135`  |
| 2819   | Layout 1 | `4bb610235135`  |
| 2811   | Layout 1 | `4bb610235135`  |
| 2803   | Layout 1 | `4bb610235135`  |
| 2794   | Layout 1 | `4bb610235135`  |
| 2783   | Layout 1 | `4bb610235135`  |
| 2774   | Layout 1 | `4bb610235135`  |
| 2765   | Layout 1 | `4bb610235135`  |
| 2756   | Layout 1 | `4bb610235135`  |
| 2750   | Layout 1 | `4bb610235135`  |
| 2743   | Layout 1 | `4bb610235135`  |
| 2736   | Layout 1 | `4bb610235135`  |
| 2726   | Layout 1 | `4bb610235135`  |
| 2717   | Layout 1 | `4bb610235135`  |
| 2709   | Layout 1 | `4bb610235135`  |
| 2703   | Layout 1 | `4bb610235135`  |
| 2695   | Layout 1 | `4bb610235135`  |
| 2684   | Layout 1 | `4bb610235135`  |
| 2672   | Layout 1 | `4bb610235135`  |
| 2665   | Layout 1 | `4bb610235135`  |
| 2657   | Layout 1 | `4bb610235135`  |
| 2649   | Layout 1 | `4bb610235135`  |
| 2644   | Layout 1 | `4bb610235135`  |
| 2637   | Layout 1 | `4bb610235135`  |
| 2629   | Layout 1 | `4bb610235135`  |
| 2619   | Layout 1 | `4bb610235135`  |
| 2612   | Layout 1 | `4bb610235135`  |
| 2606   | Layout 1 | `4bb610235135`  |
| 2602   | Layout 1 | `4bb610235135`  |
| 2601   | Layout 1 | `4bb610235135`  |
| 2592   | Layout 1 | `4bb610235135`  |
| 2583   | Layout 1 | `4bb610235135`  |
| 2575   | Layout 1 | `4bb610235135`  |
| 2567   | Layout 1 | `4bb610235135`  |
| 2560   | Layout 1 | `4bb610235135`  |
| 2553   | Layout 1 | `4bb610235135`  |
| 2545   | Layout 1 | `4bb610235135`  |
| 2538   | No file  | `4bb610235135`  |
| 2529   | No file  | `4bb610235135`  |
| 2519   | No file  | `4bb610235135`  |
| 2513   | No file  | `4bb610235135`  |
| 2510   | No file  | `4bb610235135`  |
| 2507   | No file  | `4bb610235135`  |
| 2503   | No file  | `4bb610235135`  |
| 2498   | No file  | `4bb610235135`  |
| 2492   | No file  | `4bb610235135`  |
| 2487   | No file  | `4bb610235135`  |
| 2480   | No file  | `4bb610235135`  |
| 2474   | No file  | `4bb610235135`  |
| 2468   | No file  | `4bb610235135`  |
| 2460   | No file  | `4bb610235135`  |
| 2453   | No file  | `4bb610235135`  |
| 2444   | No file  | `4bb610235135`  |
| 2438   | No file  | `4bb610235135`  |
| 2434   | No file  | `4bb610235135`  |
| 2429   | No file  | `4bb610235135`  |
| 2421   | No file  | `4bb610235135`  |
| 2414   | No file  | `4bb610235135`  |
| 2407   | No file  | `4bb610235135`  |
| 2401   | No file  | `4bb610235135`  |
| 2397   | No file  | `4bb610235135`  |
| 2393   | No file  | `4bb610235135`  |
| 2384   | No file  | `4bb610235135`  |
| 2378   | No file  | `4bb610235135`  |
| 2372   | No file  | `4bb610235135`  |
| 2358   | No file  | `4bb610235135`  |
| 2352   | No file  | `4bb610235135`  |
| 2347   | No file  | `4bb610235135`  |
| 2343   | No file  | `4bb610235135`  |
| 2335   | No file  | `4bb610235135`  |
| 2327   | No file  | `4bb610235135`  |
| 2324   | No file  | `4bb610235135`  |
| 2319   | No file  | `4bb610235135`  |
| 2313   | No file  | `4bb610235135`  |
| 2308   | No file  | `4bb610235135`  |
| 2302   | No file  | `4bb610235135`  |
| 2295   | No file  | `4bb610235135`  |
| 2290   | No file  | `4bb610235135`  |
| 2284   | No file  | `4bb610235135`  |
| 2276   | No file  | `4bb610235135`  |
| 2269   | No file  | `4bb610235135`  |
| 2259   | No file  | `4bb610235135`  |
| 2250   | No file  | `4bb610235135`  |
| 2243   | No file  | `4bb610235135`  |
| 2235   | No file  | `4bb610235135`  |
| 2229   | No file  | `4bb610235135`  |
| 2224   | No file  | `4bb610235135`  |
| 2218   | No file  | `4bb610235135`  |
| 2215   | No file  | `4bb610235135`  |
| 2207   | No file  | `4bb610235135`  |
| 2203   | No file  | `4bb610235135`  |
| 2196   | No file  | `4bb610235135`  |
| 2192   | No file  | `4bb610235135`  |
| 2189   | No file  | `4bb610235135`  |
| 2183   | No file  | `4bb610235135`  |
| 2179   | No file  | `4bb610235135`  |
| 2171   | No file  | `4bb610235135`  |
| 2163   | No file  | `4bb610235135`  |
| 2156   | No file  | `4bb610235135`  |
| 2151   | No file  | `4bb610235135`  |
| 2147   | No file  | `4bb610235135`  |
| 2142   | No file  | `4bb610235135`  |
| 2138   | No file  | `4bb610235135`  |
| 2134   | No file  | `4bb610235135`  |
| 2130   | No file  | `4bb610235135`  |
| 2122   | No file  | `4bb610235135`  |
| 2107   | No file  | `4bb610235135`  |
| 2098   | No file  | `4bb610235135`  |
| 2089   | No file  | `4bb610235135`  |
| 2081   | No file  | `4bb610235135`  |
| 2073   | No file  | `4bb610235135`  |
| 2067   | No file  | `4bb610235135`  |
| 2063   | No file  | `4bb610235135`  |
| 2059   | No file  | `4bb610235135`  |
| 2052   | No file  | `4bb610235135`  |
| 2044   | No file  | `4bb610235135`  |
| 2039   | No file  | `4bb610235135`  |
| 2032   | No file  | `4bb610235135`  |
| 2025   | No file  | `4bb610235135`  |
| 2011   | No file  | `4bb610235135`  |
| 2005   | No file  | `4bb610235135`  |
| 2000   | No file  | `4bb610235135`  |
| 1996   | No file  | `4bb610235135`  |
| 1991   | No file  | `4bb610235135`  |
| 1985   | No file  | `4bb610235135`  |
| 1980   | No file  | `4bb610235135`  |
| 1969   | No file  | `4bb610235135`  |
| 1964   | No file  | `4bb610235135`  |
| 1958   | No file  | `4bb610235135`  |
| 1950   | No file  | `4bb610235135`  |
| 1945   | No file  | `4bb610235135`  |
| 1937   | No file  | `4bb610235135`  |
| 1933   | No file  | `4bb610235135`  |
| 1927   | No file  | `4bb610235135`  |
| 1921   | No file  | `4bb610235135`  |
| 1914   | No file  | `4bb610235135`  |
| 1908   | No file  | `4bb610235135`  |
| 1897   | No file  | `4bb610235135`  |
| 1892   | No file  | `4bb610235135`  |
| 1886   | No file  | `4bb610235135`  |
| 1881   | No file  | `4bb610235135`  |
| 1871   | No file  | `4bb610235135`  |
| 1866   | No file  | `4bb610235135`  |
| 1862   | No file  | `4bb610235135`  |
| 1854   | No file  | `4bb610235135`  |
| 1846   | No file  | `4bb610235135`  |
| 1838   | No file  | `4bb610235135`  |
| 1832   | No file  | `4bb610235135`  |
| 1826   | No file  | `4bb610235135`  |
| 1822   | No file  | `4bb610235135`  |
| 1818   | No file  | `4bb610235135`  |
| 1804   | No file  | `4bb610235135`  |
| 1794   | No file  | `4bb610235135`  |
| 1790   | No file  | `4bb610235135`  |
| 1784   | No file  | `4bb610235135`  |
| 1774   | No file  | `4bb610235135`  |
| 1771   | No file  | `4bb610235135`  |
| 1762   | No file  | `4bb610235135`  |
| 1759   | No file  | `4bb610235135`  |
| 1754   | No file  | `4bb610235135`  |
| 1749   | No file  | `4bb610235135`  |
| 1743   | No file  | `4bb610235135`  |
| 1737   | No file  | `4bb610235135`  |
| 1731   | No file  | `4bb610235135`  |
| 1725   | No file  | `4bb610235135`  |
| 1717   | No file  | `4bb610235135`  |
| 1710   | No file  | `4bb610235135`  |
| 1704   | No file  | `4bb610235135`  |
| 1698   | No file  | `4bb610235135`  |
| 1690   | No file  | `4bb610235135`  |
| 1685   | No file  | `4bb610235135`  |
| 1680   | No file  | `4bb610235135`  |
| 1674   | No file  | `4bb610235135`  |
| 1668   | No file  | `4bb610235135`  |
| 1659   | No file  | `4bb610235135`  |
| 1649   | No file  | `4bb610235135`  |
| 1642   | No file  | `4bb610235135`  |
| 1636   | No file  | `4bb610235135`  |
| 1628   | No file  | `4bb610235135`  |
| 1622   | No file  | `4bb610235135`  |
| 1614   | No file  | `4bb610235135`  |
| 1608   | No file  | `4bb610235135`  |
| 1602   | No file  | `4bb610235135`  |
| 1598   | No file  | `4bb610235135`  |
| 1594   | No file  | `4bb610235135`  |
| 1590   | No file  | `4bb610235135`  |
| 1587   | No file  | `4bb610235135`  |
| 1584   | No file  | `4bb610235135`  |
| 1579   | No file  | `4bb610235135`  |
| 1572   | No file  | `4bb610235135`  |
| 1565   | No file  | `4bb610235135`  |
| 1559   | No file  | `4bb610235135`  |
| 1554   | No file  | `4bb610235135`  |
| 1547   | No file  | `4bb610235135`  |
| 1537   | No file  | `4bb610235135`  |
| 1529   | No file  | `4bb610235135`  |
| 1524   | No file  | `4bb610235135`  |
| 1519   | No file  | `4bb610235135`  |
| 1509   | No file  | `4bb610235135`  |
| 1506   | No file  | `4bb610235135`  |
| 1504   | No file  | `4bb610235135`  |
| 1500   | No file  | `4bb610235135`  |
| 1493   | No file  | `4bb610235135`  |
| 1489   | No file  | `4bb610235135`  |
| 1485   | No file  | `4bb610235135`  |
| 1481   | No file  | `4bb610235135`  |
| 1474   | No file  | `4bb610235135`  |
| 1466   | No file  | `4bb610235135`  |
| 1462   | No file  | `4bb610235135`  |
| 1459   | No file  | `4bb610235135`  |
| 1453   | No file  | `4bb610235135`  |
| 1450   | No file  | `4bb610235135`  |
| 1445   | No file  | `4bb610235135`  |
| 1439   | No file  | `4bb610235135`  |
| 1433   | No file  | `4bb610235135`  |
| 1430   | No file  | `4bb610235135`  |
| 1426   | No file  | `4bb610235135`  |
| 1421   | No file  | `4bb610235135`  |
| 1417   | No file  | `4bb610235135`  |
| 1416   | No file  | `4bb610235135`  |
| 1409   | No file  | `4bb610235135`  |
| 1405   | No file  | `4bb610235135`  |
| 1401   | No file  | `4bb610235135`  |
| 1396   | No file  | `4bb610235135`  |
| 1391   | No file  | `4bb610235135`  |
| 1390   | No file  | `4bb610235135`  |
| 1386   | No file  | `4bb610235135`  |
| 1381   | No file  | `4bb610235135`  |
| 1379   | No file  | `4bb610235135`  |
| 1372   | No file  | `4bb610235135`  |
| 1366   | No file  | `4bb610235135`  |
| 1364   | No file  | `4bb610235135`  |
| 1363   | No file  | `4bb610235135`  |
| 1360   | No file  | `4bb610235135`  |
| 1358   | No file  | `4bb610235135`  |
| 1355   | No file  | `4bb610235135`  |
| 1351   | No file  | `4bb610235135`  |
| 1348   | No file  | `4bb610235135`  |
| 1346   | No file  | `4bb610235135`  |
| 1341   | No file  | `4bb610235135`  |
| 1340   | No file  | `4bb610235135`  |
| 1338   | No file  | `4bb610235135`  |
| 1335   | No file  | `4bb610235135`  |
| 1333   | No file  | `4bb610235135`  |
| 1329   | No file  | `4bb610235135`  |
| 1327   | No file  | `4bb610235135`  |
| 1324   | No file  | `4bb610235135`  |
| 1321   | No file  | `4bb610235135`  |
| 1319   | No file  | `4bb610235135`  |
| 1318   | No file  | `4bb610235135`  |
| 1316   | No file  | `4bb610235135`  |
| 1313   | No file  | `4bb610235135`  |
| 1311   | No file  | `4bb610235135`  |
| 1309   | No file  | `4bb610235135`  |
| 1304   | No file  | `4bb610235135`  |
| 1292   | No file  | `4bb610235135`  |
| 1286   | No file  | `4bb610235135`  |
| 1280   | No file  | `4bb610235135`  |
| 1276   | No file  | `4bb610235135`  |
| 1267   | No file  | `4bb610235135`  |
| 1261   | No file  | `4bb610235135`  |
| 1256   | No file  | `4bb610235135`  |
| 1250   | No file  | `4bb610235135`  |
| 1246   | No file  | `4bb610235135`  |
| 1239   | No file  | `4bb610235135`  |
| 1230   | No file  | `4bb610235135`  |
| 1226   | No file  | `4bb610235135`  |
| 1220   | No file  | `4bb610235135`  |
| 1217   | No file  | `4bb610235135`  |
| 1211   | No file  | `4bb610235135`  |
| 1210   | No file  | `4bb610235135`  |
| 1208   | No file  | `4bb610235135`  |
| 1203   | No file  | `4bb610235135`  |
| 1197   | No file  | `4bb610235135`  |
| 1194   | No file  | `4bb610235135`  |
| 1192   | No file  | `4bb610235135`  |
| 1187   | No file  | `4bb610235135`  |
| 1183   | No file  | `4bb610235135`  |
| 1177   | No file  | `4bb610235135`  |
| 1173   | No file  | `4bb610235135`  |
| 1167   | No file  | `4bb610235135`  |
| 1164   | No file  | `4bb610235135`  |
| 1156   | No file  | `4bb610235135`  |
| 1149   | No file  | `4bb610235135`  |
| 1144   | No file  | `4bb610235135`  |
| 1137   | No file  | `4bb610235135`  |
| 1132   | No file  | `4bb610235135`  |
| 1127   | No file  | `4bb610235135`  |
| 1122   | No file  | `4bb610235135`  |
| 1118   | No file  | `4bb610235135`  |
| 1114   | No file  | `4bb610235135`  |
| 1109   | No file  | `4bb610235135`  |
| 1102   | No file  | `4bb610235135`  |
| 1096   | No file  | `4bb610235135`  |
| 1088   | No file  | `4bb610235135`  |
| 1081   | No file  | `4bb610235135`  |
| 1076   | No file  | `4bb610235135`  |
| 1069   | No file  | `4bb610235135`  |
| 1064   | No file  | `4bb610235135`  |
| 1058   | No file  | `4bb610235135`  |
| 1051   | No file  | `4bb610235135`  |
| 1044   | No file  | `4bb610235135`  |
| 1036   | No file  | `4bb610235135`  |
| 1026   | No file  | `4bb610235135`  |
| 1016   | No file  | `4bb610235135`  |
| 1009   | No file  | `4bb610235135`  |
| 1005   | No file  | `4bb610235135`  |
| 1000   | No file  | `4bb610235135`  |
| 998    | No file  | `4bb610235135`  |
| 990    | No file  | `4bb610235135`  |
| 979    | No file  | `4bb610235135`  |
| 972    | No file  | `4bb610235135`  |
| 963    | No file  | `4bb610235135`  |
| 955    | No file  | `4bb610235135`  |
| 946    | No file  | `4bb610235135`  |
| 938    | No file  | `4bb610235135`  |
| 927    | No file  | `4bb610235135`  |
| 911    | No file  | `4bb610235135`  |
| 904    | No file  | `4bb610235135`  |
| 899    | No file  | `4bb610235135`  |
| 894    | No file  | `4bb610235135`  |
| 885    | No file  | `4bb610235135`  |
| 879    | No file  | `4bb610235135`  |
| 872    | No file  | `4bb610235135`  |
| 864    | No file  | `4bb610235135`  |
| 855    | No file  | `4bb610235135`  |
| 853    | No file  | `4bb610235135`  |
| 845    | No file  | `4bb610235135`  |
| 837    | No file  | `4bb610235135`  |
| 829    | No file  | `4bb610235135`  |
| 822    | No file  | `4bb610235135`  |
| 814    | No file  | `4bb610235135`  |
| 805    | No file  | `4bb610235135`  |
| 794    | No file  | `4bb610235135`  |
| 787    | No file  | `4bb610235135`  |
| 780    | No file  | `4bb610235135`  |
| 771    | No file  | `4bb610235135`  |
| 760    | No file  | `4bb610235135`  |
| 748    | No file  | `4bb610235135`  |
| 741    | No file  | `4bb610235135`  |
| 736    | No file  | `4bb610235135`  |
| 731    | No file  | `4bb610235135`  |
| 723    | No file  | `4bb610235135`  |
| 711    | No file  | `4bb610235135`  |
| 707    | No file  | `4bb610235135`  |
| 697    | No file  | `4bb610235135`  |
| 689    | No file  | `4bb610235135`  |
| 683    | No file  | `4bb610235135`  |
| 678    | No file  | `4bb610235135`  |
| 670    | No file  | `4bb610235135`  |
| 661    | No file  | `4bb610235135`  |
| 656    | No file  | `4bb610235135`  |
| 652    | No file  | `4bb610235135`  |
| 643    | No file  | `4bb610235135`  |
| 637    | No file  | `4bb610235135`  |
| 630    | No file  | `4bb610235135`  |
| 627    | No file  | `4bb610235135`  |
| 621    | No file  | `4bb610235135`  |
| 617    | No file  | `4bb610235135`  |
| 615    | No file  | `4bb610235135`  |
| 606    | No file  | `4bb610235135`  |
| 599    | No file  | `4bb610235135`  |
| 592    | No file  | `4bb610235135`  |
| 586    | No file  | `4bb610235135`  |
| 577    | No file  | `4bb610235135`  |
| 569    | No file  | `4bb610235135`  |
| 561    | No file  | `4bb610235135`  |
| 554    | No file  | `4bb610235135`  |
| 542    | No file  | `4bb610235135`  |
| 532    | No file  | `4bb610235135`  |
| 531    | No file  | `4bb610235135`  |
| 526    | No file  | `4bb610235135`  |
| 521    | No file  | `4bb610235135`  |
| 517    | No file  | `4bb610235135`  |
| 510    | No file  | `4bb610235135`  |
| 508    | No file  | `4bb610235135`  |
| 504    | No file  | `4bb610235135`  |
| 497    | No file  | `4bb610235135`  |
| 491    | No file  | `4bb610235135`  |
| 485    | No file  | `4bb610235135`  |
| 478    | No file  | `4bb610235135`  |
| 472    | No file  | `4bb610235135`  |
| 466    | No file  | `4bb610235135`  |
| 457    | No file  | `4bb610235135`  |
| 452    | No file  | `4bb610235135`  |
| 449    | No file  | `4bb610235135`  |
| 435    | No file  | `4bb610235135`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                            |
| --------------------- | -------- | ------------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6     |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `gimmick_character_key`, a character key, to a u32. The hex
in an `unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (45 bytes)

| Offset  | Type | Field                 | Notes                                                                    |
| ------- | ---- | --------------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32  | character_key_1       | `characterstatic.dbss` key; `31111` Cannon on client 3474                |
| `+0x04` | u32  | unknown_04            | `4` on client 3474; see Open Questions                                   |
| `+0x08` | u32  | character_key_2       | `31116` Elephant                                                         |
| `+0x0C` | u32  | unknown_0c            | `3`                                                                      |
| `+0x10` | u32  | character_key_3       | `31112` Ballista                                                         |
| `+0x14` | u32  | unknown_14            | `1`                                                                      |
| `+0x18` | u32  | character_key_4       | `31113` Ancient Chariot                                                  |
| `+0x1C` | u32  | unknown_1c            | `1`                                                                      |
| `+0x20` | u32  | character_key_5       | `0`, no character                                                        |
| `+0x24` | u32  | unknown_24            | `0`                                                                      |
| `+0x28` | u32  | gimmick_character_key | `21699` Mysterious Statue, a `neutral_character_key` of the monster table |
| `+0x2C` | u8   | unknown_2a            | `1`; see Open Questions                                                  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`gimmick_character_key` is a u16.

### Row (43 bytes)

| Offset  | Type | Field                 | Notes                                                                    |
| ------- | ---- | --------------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32  | character_key_1 | |
| `+0x04` | u32  | unknown_04 | |
| `+0x08` | u32  | character_key_2 | |
| `+0x0C` | u32  | unknown_0c | |
| `+0x10` | u32  | character_key_3 | |
| `+0x14` | u32  | unknown_14 | |
| `+0x18` | u32  | character_key_4 | |
| `+0x1C` | u32  | unknown_1c | |
| `+0x20` | u32  | character_key_5 | |
| `+0x24` | u32  | unknown_24 | |
| `+0x28` | u16  | gimmick_character_key | |
| `+0x2A` | u8   | unknown_2a | |

## Field Names

The Rose War is newer than client 1784, so no sheet of the version 1784 server
datasheets covers it. The five `character_key_*` values and
`gimmick_character_key` resolve to LOC type 6 character names. The minimap Lua
(`panel_rosewar_minimap_*.luac`, client 3474) checks a sanctum with
`ToClient_IsRoseWarGimicFierceBattle(characterKeyRaw)` and reads its buff with
`ToClient_GetRoseWarGimicFierceBattleBuffStaticStatusWrapper(fierceBattleKeyRaw):getBuffType()`,
so the row is keyed by the gimmick sanctum's character. The key sits after the
pairs in the row.

## Notes

- Raw bytes on clients 3002 to 3474:
  `50 41 42 52 01 00 00 00 87 79 00 00 04 00 00 00 8C 79 00 00 03 00 00 00 88 79 00 00 01 00 00 00 89 79 00 00 01 00 00 00 00 00 00 00 00 00 00 00 C3 54 01 00 00 00 00 33 00 00 00 00 00 00 00`
  (63 bytes). The file is not in the archives of client 1784.
- The second gimmick sanctum, Ocean Sanctum (`22` in the monster table,
  Mysterious Statue `21700`), has no row.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/rosewar_tables.py`,
  the gimmick character first.

## Open Questions

### The Buff Type and the Pair Values

The Lua names three gimmick buff types, `__eRoseWarGimicFierceBattleBuffType_Skill`,
`_Spawn` and `_Item`, with the icons `Combine_Etc_RoseWar_Command_Wight_Icon_Buff_1`
to `_3`, but not their values. The pairs name siege objects (Cannon,
Elephant, Ballista, Ancient Chariot), which reads as a Spawn buff with
`unknown_04` to `unknown_24` as how many of each spawn, and `unknown_2a`
(`1`) as the buff type. Neither the type value nor the counts are
confirmed.
