# `itemmeshstaticstatus.bss` Format

## Purpose

The item mesh table: per mesh key the `.pac` model an equipped item shows,
with its weapon and armor material, its age rating and whether
[`itemeffectchange.dbss`](../dbss/itemeffectchange_dbss.md) switches the model by
enhancement level. The mesh keys are the `item_mesh_key` values of the
[`itemenchant.dbss`](../dbss/itemenchant_dbss.md) Class Entry list, which name one
mesh per class type for each item.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes     | Records    | Row bytes                |
| ------ | -------------- | -------------------------- | --------- | ---------- | ------------------------ |
| 3      | 3569 and later | `itemmeshstaticstatus.bss` | 1,918,830 | 26,032 Row | 63 to 100, 74 on average |
| 2      | 3387 to 3561   | `itemmeshstaticstatus.bss` | 2,127,086 | 26,032 Row | 71 to 108, 82 on average |
| 1      | 3052 to 3381   | `itemmeshstaticstatus.bss` | 1,951,696 | 24,466 Row | 69 to 106, 80 on average |

| Layout | File                       | Known                | Unknown    |
| ------ | -------------------------- | -------------------- | ---------- |
| 3      | `itemmeshstaticstatus.bss` | 1,918,830 B (100.0%) | 0 B (0.0%) |
| 2      | `itemmeshstaticstatus.bss` | 2,127,086 B (100.0%) | 0 B (0.0%) |
| 1      | `itemmeshstaticstatus.bss` | 1,951,696 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `29199738da73`  |
| 3561   | Layout 2 | `29199738da73`  |
| 3537   | Layout 2 | `29199738da73`  |
| 3483   | Layout 2 | `29199738da73`  |
| 3482   | Layout 2 | `29199738da73`  |
| 3474   | Layout 2 | `29199738da73`  |
| 3473   | Layout 2 | `29199738da73`  |
| 3464   | Layout 2 | `29199738da73`  |
| 3458   | Layout 2 | `29199738da73`  |
| 3454   | Layout 2 | `29199738da73`  |
| 3444   | Layout 2 | `29199738da73`  |
| 3435   | Layout 2 | `29199738da73`  |
| 3426   | Layout 2 | `29199738da73`  |
| 3418   | Layout 2 | `29199738da73`  |
| 3412   | Layout 2 | `29199738da73`  |
| 3402   | Layout 2 | `29199738da73`  |
| 3396   | Layout 2 | `29199738da73`  |
| 3387   | Layout 2 | `29199738da73`  |
| 3381   | Layout 1 | `29199738da73`  |
| 3373   | Layout 1 | `29199738da73`  |
| 3364   | Layout 1 | `29199738da73`  |
| 3356   | Layout 1 | `29199738da73`  |
| 3349   | Layout 1 | `29199738da73`  |
| 3342   | Layout 1 | `29199738da73`  |
| 3335   | Layout 1 | `29199738da73`  |
| 3326   | Layout 1 | `29199738da73`  |
| 3321   | Layout 1 | `29199738da73`  |
| 3314   | Layout 1 | `29199738da73`  |
| 3303   | Layout 1 | `29199738da73`  |
| 3302   | Layout 1 | `29199738da73`  |
| 3293   | Layout 1 | `29199738da73`  |
| 3283   | Layout 1 | `29199738da73`  |
| 3275   | Layout 1 | `29199738da73`  |
| 3267   | Layout 1 | `29199738da73`  |
| 3258   | Layout 1 | `29199738da73`  |
| 3251   | Layout 1 | `29199738da73`  |
| 3242   | Layout 1 | `29199738da73`  |
| 3235   | Layout 1 | `29199738da73`  |
| 3229   | Layout 1 | `29199738da73`  |
| 3212   | Layout 1 | `29199738da73`  |
| 3203   | Layout 1 | `29199738da73`  |
| 3193   | Layout 1 | `29199738da73`  |
| 3186   | Layout 1 | `29199738da73`  |
| 3177   | Layout 1 | `29199738da73`  |
| 3169   | Layout 1 | `29199738da73`  |
| 3158   | Layout 1 | `29199738da73`  |
| 3151   | Layout 1 | `29199738da73`  |
| 3144   | Layout 1 | `29199738da73`  |
| 3133   | Layout 1 | `29199738da73`  |
| 3125   | Layout 1 | `29199738da73`  |
| 3118   | Layout 1 | `29199738da73`  |
| 3111   | Layout 1 | `29199738da73`  |
| 3103   | Layout 1 | `29199738da73`  |
| 3095   | Layout 1 | `29199738da73`  |
| 3086   | Layout 1 | `29199738da73`  |
| 3072   | Layout 1 | `29199738da73`  |
| 3062   | Layout 1 | `29199738da73`  |
| 3052   | Layout 1 | `29199738da73`  |
| 3045   | No file  | `29199738da73`  |
| 3037   | No file  | `29199738da73`  |
| 3030   | No file  | `29199738da73`  |
| 3021   | No file  | `29199738da73`  |
| 3012   | No file  | `29199738da73`  |
| 3002   | No file  | `29199738da73`  |
| 2995   | No file  | `29199738da73`  |
| 2987   | No file  | `29199738da73`  |
| 2978   | No file  | `29199738da73`  |
| 2970   | No file  | `29199738da73`  |
| 2959   | No file  | `29199738da73`  |
| 2951   | No file  | `29199738da73`  |
| 2942   | No file  | `29199738da73`  |
| 2935   | No file  | `29199738da73`  |
| 2932   | No file  | `29199738da73`  |
| 2923   | No file  | `29199738da73`  |
| 2919   | No file  | `29199738da73`  |
| 2907   | No file  | `29199738da73`  |
| 2900   | No file  | `29199738da73`  |
| 2891   | No file  | `29199738da73`  |
| 2882   | No file  | `29199738da73`  |
| 2872   | No file  | `29199738da73`  |
| 2863   | No file  | `29199738da73`  |
| 2855   | No file  | `29199738da73`  |
| 2849   | No file  | `29199738da73`  |
| 2844   | No file  | `29199738da73`  |
| 2834   | No file  | `29199738da73`  |
| 2825   | No file  | `29199738da73`  |
| 2819   | No file  | `29199738da73`  |
| 2811   | No file  | `29199738da73`  |
| 2803   | No file  | `29199738da73`  |
| 2794   | No file  | `29199738da73`  |
| 2783   | No file  | `29199738da73`  |
| 2774   | No file  | `29199738da73`  |
| 2765   | No file  | `29199738da73`  |
| 2756   | No file  | `29199738da73`  |
| 2750   | No file  | `29199738da73`  |
| 2743   | No file  | `29199738da73`  |
| 2736   | No file  | `29199738da73`  |
| 2726   | No file  | `29199738da73`  |
| 2717   | No file  | `29199738da73`  |
| 2709   | No file  | `29199738da73`  |
| 2703   | No file  | `29199738da73`  |
| 2695   | No file  | `29199738da73`  |
| 2684   | No file  | `29199738da73`  |
| 2672   | No file  | `29199738da73`  |
| 2665   | No file  | `29199738da73`  |
| 2657   | No file  | `29199738da73`  |
| 2649   | No file  | `29199738da73`  |
| 2644   | No file  | `29199738da73`  |
| 2637   | No file  | `29199738da73`  |
| 2629   | No file  | `29199738da73`  |
| 2619   | No file  | `29199738da73`  |
| 2612   | No file  | `29199738da73`  |
| 2606   | No file  | `29199738da73`  |
| 2602   | No file  | `29199738da73`  |
| 2601   | No file  | `29199738da73`  |
| 2592   | No file  | `29199738da73`  |
| 2583   | No file  | `29199738da73`  |
| 2575   | No file  | `29199738da73`  |
| 2567   | No file  | `29199738da73`  |
| 2560   | No file  | `29199738da73`  |
| 2553   | No file  | `29199738da73`  |
| 2545   | No file  | `29199738da73`  |
| 2538   | No file  | `29199738da73`  |
| 2529   | No file  | `29199738da73`  |
| 2519   | No file  | `29199738da73`  |
| 2513   | No file  | `29199738da73`  |
| 2510   | No file  | `29199738da73`  |
| 2507   | No file  | `29199738da73`  |
| 2503   | No file  | `29199738da73`  |
| 2498   | No file  | `29199738da73`  |
| 2492   | No file  | `29199738da73`  |
| 2487   | No file  | `29199738da73`  |
| 2480   | No file  | `29199738da73`  |
| 2474   | No file  | `29199738da73`  |
| 2468   | No file  | `29199738da73`  |
| 2460   | No file  | `29199738da73`  |
| 2453   | No file  | `29199738da73`  |
| 2444   | No file  | `29199738da73`  |
| 2438   | No file  | `29199738da73`  |
| 2434   | No file  | `29199738da73`  |
| 2429   | No file  | `29199738da73`  |
| 2421   | No file  | `29199738da73`  |
| 2414   | No file  | `29199738da73`  |
| 2407   | No file  | `29199738da73`  |
| 2401   | No file  | `29199738da73`  |
| 2397   | No file  | `29199738da73`  |
| 2393   | No file  | `29199738da73`  |
| 2384   | No file  | `29199738da73`  |
| 2378   | No file  | `29199738da73`  |
| 2372   | No file  | `29199738da73`  |
| 2358   | No file  | `29199738da73`  |
| 2352   | No file  | `29199738da73`  |
| 2347   | No file  | `29199738da73`  |
| 2343   | No file  | `29199738da73`  |
| 2335   | No file  | `29199738da73`  |
| 2327   | No file  | `29199738da73`  |
| 2324   | No file  | `29199738da73`  |
| 2319   | No file  | `29199738da73`  |
| 2313   | No file  | `29199738da73`  |
| 2308   | No file  | `29199738da73`  |
| 2302   | No file  | `29199738da73`  |
| 2295   | No file  | `29199738da73`  |
| 2290   | No file  | `29199738da73`  |
| 2284   | No file  | `29199738da73`  |
| 2276   | No file  | `29199738da73`  |
| 2269   | No file  | `29199738da73`  |
| 2259   | No file  | `29199738da73`  |
| 2250   | No file  | `29199738da73`  |
| 2243   | No file  | `29199738da73`  |
| 2235   | No file  | `29199738da73`  |
| 2229   | No file  | `29199738da73`  |
| 2224   | No file  | `29199738da73`  |
| 2218   | No file  | `29199738da73`  |
| 2215   | No file  | `29199738da73`  |
| 2207   | No file  | `29199738da73`  |
| 2203   | No file  | `29199738da73`  |
| 2196   | No file  | `29199738da73`  |
| 2192   | No file  | `29199738da73`  |
| 2189   | No file  | `29199738da73`  |
| 2183   | No file  | `29199738da73`  |
| 2179   | No file  | `29199738da73`  |
| 2171   | No file  | `29199738da73`  |
| 2163   | No file  | `29199738da73`  |
| 2156   | No file  | `29199738da73`  |
| 2151   | No file  | `29199738da73`  |
| 2147   | No file  | `29199738da73`  |
| 2142   | No file  | `29199738da73`  |
| 2138   | No file  | `29199738da73`  |
| 2134   | No file  | `29199738da73`  |
| 2130   | No file  | `29199738da73`  |
| 2122   | No file  | `29199738da73`  |
| 2107   | No file  | `29199738da73`  |
| 2098   | No file  | `29199738da73`  |
| 2089   | No file  | `29199738da73`  |
| 2081   | No file  | `29199738da73`  |
| 2073   | No file  | `29199738da73`  |
| 2067   | No file  | `29199738da73`  |
| 2063   | No file  | `29199738da73`  |
| 2059   | No file  | `29199738da73`  |
| 2052   | No file  | `29199738da73`  |
| 2044   | No file  | `29199738da73`  |
| 2039   | No file  | `29199738da73`  |
| 2032   | No file  | `29199738da73`  |
| 2025   | No file  | `29199738da73`  |
| 2011   | No file  | `29199738da73`  |
| 2005   | No file  | `29199738da73`  |
| 2000   | No file  | `29199738da73`  |
| 1996   | No file  | `29199738da73`  |
| 1991   | No file  | `29199738da73`  |
| 1985   | No file  | `29199738da73`  |
| 1980   | No file  | `29199738da73`  |
| 1969   | No file  | `29199738da73`  |
| 1964   | No file  | `29199738da73`  |
| 1958   | No file  | `29199738da73`  |
| 1950   | No file  | `29199738da73`  |
| 1945   | No file  | `29199738da73`  |
| 1937   | No file  | `29199738da73`  |
| 1933   | No file  | `29199738da73`  |
| 1927   | No file  | `29199738da73`  |
| 1921   | No file  | `29199738da73`  |
| 1914   | No file  | `29199738da73`  |
| 1908   | No file  | `29199738da73`  |
| 1897   | No file  | `29199738da73`  |
| 1892   | No file  | `29199738da73`  |
| 1886   | No file  | `29199738da73`  |
| 1881   | No file  | `29199738da73`  |
| 1871   | No file  | `29199738da73`  |
| 1866   | No file  | `29199738da73`  |
| 1862   | No file  | `29199738da73`  |
| 1854   | No file  | `29199738da73`  |
| 1846   | No file  | `29199738da73`  |
| 1838   | No file  | `29199738da73`  |
| 1832   | No file  | `29199738da73`  |
| 1826   | No file  | `29199738da73`  |
| 1822   | No file  | `29199738da73`  |
| 1818   | No file  | `29199738da73`  |
| 1804   | No file  | `29199738da73`  |
| 1794   | No file  | `29199738da73`  |
| 1790   | No file  | `29199738da73`  |
| 1784   | No file  | `29199738da73`  |
| 1774   | No file  | `29199738da73`  |
| 1771   | No file  | `29199738da73`  |
| 1762   | No file  | `29199738da73`  |
| 1759   | No file  | `29199738da73`  |
| 1754   | No file  | `29199738da73`  |
| 1749   | No file  | `29199738da73`  |
| 1743   | No file  | `29199738da73`  |
| 1737   | No file  | `29199738da73`  |
| 1731   | No file  | `29199738da73`  |
| 1725   | No file  | `29199738da73`  |
| 1717   | No file  | `29199738da73`  |
| 1710   | No file  | `29199738da73`  |
| 1704   | No file  | `29199738da73`  |
| 1698   | No file  | `29199738da73`  |
| 1690   | No file  | `29199738da73`  |
| 1685   | No file  | `29199738da73`  |
| 1680   | No file  | `29199738da73`  |
| 1674   | No file  | `29199738da73`  |
| 1668   | No file  | `29199738da73`  |
| 1659   | No file  | `29199738da73`  |
| 1649   | No file  | `29199738da73`  |
| 1642   | No file  | `29199738da73`  |
| 1636   | No file  | `29199738da73`  |
| 1628   | No file  | `29199738da73`  |
| 1622   | No file  | `29199738da73`  |
| 1614   | No file  | `29199738da73`  |
| 1608   | No file  | `29199738da73`  |
| 1602   | No file  | `29199738da73`  |
| 1598   | No file  | `29199738da73`  |
| 1594   | No file  | `29199738da73`  |
| 1590   | No file  | `29199738da73`  |
| 1587   | No file  | `29199738da73`  |
| 1584   | No file  | `29199738da73`  |
| 1579   | No file  | `29199738da73`  |
| 1572   | No file  | `29199738da73`  |
| 1565   | No file  | `29199738da73`  |
| 1559   | No file  | `29199738da73`  |
| 1554   | No file  | `29199738da73`  |
| 1547   | No file  | `29199738da73`  |
| 1537   | No file  | `29199738da73`  |
| 1529   | No file  | `29199738da73`  |
| 1524   | No file  | `29199738da73`  |
| 1519   | No file  | `29199738da73`  |
| 1509   | No file  | `29199738da73`  |
| 1506   | No file  | `29199738da73`  |
| 1504   | No file  | `29199738da73`  |
| 1500   | No file  | `29199738da73`  |
| 1493   | No file  | `29199738da73`  |
| 1489   | No file  | `29199738da73`  |
| 1485   | No file  | `29199738da73`  |
| 1481   | No file  | `29199738da73`  |
| 1474   | No file  | `29199738da73`  |
| 1466   | No file  | `29199738da73`  |
| 1462   | No file  | `29199738da73`  |
| 1459   | No file  | `29199738da73`  |
| 1453   | No file  | `29199738da73`  |
| 1450   | No file  | `29199738da73`  |
| 1445   | No file  | `29199738da73`  |
| 1439   | No file  | `29199738da73`  |
| 1433   | No file  | `29199738da73`  |
| 1430   | No file  | `29199738da73`  |
| 1426   | No file  | `29199738da73`  |
| 1421   | No file  | `29199738da73`  |
| 1417   | No file  | `29199738da73`  |
| 1416   | No file  | `29199738da73`  |
| 1409   | No file  | `29199738da73`  |
| 1405   | No file  | `29199738da73`  |
| 1401   | No file  | `29199738da73`  |
| 1396   | No file  | `29199738da73`  |
| 1391   | No file  | `29199738da73`  |
| 1390   | No file  | `29199738da73`  |
| 1386   | No file  | `29199738da73`  |
| 1381   | No file  | `29199738da73`  |
| 1379   | No file  | `29199738da73`  |
| 1372   | No file  | `29199738da73`  |
| 1366   | No file  | `29199738da73`  |
| 1364   | No file  | `29199738da73`  |
| 1363   | No file  | `29199738da73`  |
| 1360   | No file  | `29199738da73`  |
| 1358   | No file  | `29199738da73`  |
| 1355   | No file  | `29199738da73`  |
| 1351   | No file  | `29199738da73`  |
| 1348   | No file  | `29199738da73`  |
| 1346   | No file  | `29199738da73`  |
| 1341   | No file  | `29199738da73`  |
| 1340   | No file  | `29199738da73`  |
| 1338   | No file  | `29199738da73`  |
| 1335   | No file  | `29199738da73`  |
| 1333   | No file  | `29199738da73`  |
| 1329   | No file  | `29199738da73`  |
| 1327   | No file  | `29199738da73`  |
| 1324   | No file  | `29199738da73`  |
| 1321   | No file  | `29199738da73`  |
| 1319   | No file  | `29199738da73`  |
| 1318   | No file  | `29199738da73`  |
| 1316   | No file  | `29199738da73`  |
| 1313   | No file  | `29199738da73`  |
| 1311   | No file  | `29199738da73`  |
| 1309   | No file  | `29199738da73`  |
| 1304   | No file  | `29199738da73`  |
| 1292   | No file  | `29199738da73`  |
| 1286   | No file  | `29199738da73`  |
| 1280   | No file  | `29199738da73`  |
| 1276   | No file  | `29199738da73`  |
| 1267   | No file  | `29199738da73`  |
| 1261   | No file  | `29199738da73`  |
| 1256   | No file  | `29199738da73`  |
| 1250   | No file  | `29199738da73`  |
| 1246   | No file  | `29199738da73`  |
| 1239   | No file  | `29199738da73`  |
| 1230   | No file  | `29199738da73`  |
| 1226   | No file  | `29199738da73`  |
| 1220   | No file  | `29199738da73`  |
| 1217   | No file  | `29199738da73`  |
| 1211   | No file  | `29199738da73`  |
| 1210   | No file  | `29199738da73`  |
| 1208   | No file  | `29199738da73`  |
| 1203   | No file  | `29199738da73`  |
| 1197   | No file  | `29199738da73`  |
| 1194   | No file  | `29199738da73`  |
| 1192   | No file  | `29199738da73`  |
| 1187   | No file  | `29199738da73`  |
| 1183   | No file  | `29199738da73`  |
| 1177   | No file  | `29199738da73`  |
| 1173   | No file  | `29199738da73`  |
| 1167   | No file  | `29199738da73`  |
| 1164   | No file  | `29199738da73`  |
| 1156   | No file  | `29199738da73`  |
| 1149   | No file  | `29199738da73`  |
| 1144   | No file  | `29199738da73`  |
| 1137   | No file  | `29199738da73`  |
| 1132   | No file  | `29199738da73`  |
| 1127   | No file  | `29199738da73`  |
| 1122   | No file  | `29199738da73`  |
| 1118   | No file  | `29199738da73`  |
| 1114   | No file  | `29199738da73`  |
| 1109   | No file  | `29199738da73`  |
| 1102   | No file  | `29199738da73`  |
| 1096   | No file  | `29199738da73`  |
| 1088   | No file  | `29199738da73`  |
| 1081   | No file  | `29199738da73`  |
| 1076   | No file  | `29199738da73`  |
| 1069   | No file  | `29199738da73`  |
| 1064   | No file  | `29199738da73`  |
| 1058   | No file  | `29199738da73`  |
| 1051   | No file  | `29199738da73`  |
| 1044   | No file  | `29199738da73`  |
| 1036   | No file  | `29199738da73`  |
| 1026   | No file  | `29199738da73`  |
| 1016   | No file  | `29199738da73`  |
| 1009   | No file  | `29199738da73`  |
| 1005   | No file  | `29199738da73`  |
| 1000   | No file  | `29199738da73`  |
| 998    | No file  | `29199738da73`  |
| 990    | No file  | `29199738da73`  |
| 979    | No file  | `29199738da73`  |
| 972    | No file  | `29199738da73`  |
| 963    | No file  | `29199738da73`  |
| 955    | No file  | `29199738da73`  |
| 946    | No file  | `29199738da73`  |
| 938    | No file  | `29199738da73`  |
| 927    | No file  | `29199738da73`  |
| 911    | No file  | `29199738da73`  |
| 904    | No file  | `29199738da73`  |
| 899    | No file  | `29199738da73`  |
| 894    | No file  | `29199738da73`  |
| 885    | No file  | `29199738da73`  |
| 879    | No file  | `29199738da73`  |
| 872    | No file  | `29199738da73`  |
| 864    | No file  | `29199738da73`  |
| 855    | No file  | `29199738da73`  |
| 853    | No file  | `29199738da73`  |
| 845    | No file  | `29199738da73`  |
| 837    | No file  | `29199738da73`  |
| 829    | No file  | `29199738da73`  |
| 822    | No file  | `29199738da73`  |
| 814    | No file  | `29199738da73`  |
| 805    | No file  | `29199738da73`  |
| 794    | No file  | `29199738da73`  |
| 787    | No file  | `29199738da73`  |
| 780    | No file  | `29199738da73`  |
| 771    | No file  | `29199738da73`  |
| 760    | No file  | `29199738da73`  |
| 748    | No file  | `29199738da73`  |
| 741    | No file  | `29199738da73`  |
| 736    | No file  | `29199738da73`  |
| 731    | No file  | `29199738da73`  |
| 723    | No file  | `29199738da73`  |
| 711    | No file  | `29199738da73`  |
| 707    | No file  | `29199738da73`  |
| 697    | No file  | `29199738da73`  |
| 689    | No file  | `29199738da73`  |
| 683    | No file  | `29199738da73`  |
| 678    | No file  | `29199738da73`  |
| 670    | No file  | `29199738da73`  |
| 661    | No file  | `29199738da73`  |
| 656    | No file  | `29199738da73`  |
| 652    | No file  | `29199738da73`  |
| 643    | No file  | `29199738da73`  |
| 637    | No file  | `29199738da73`  |
| 630    | No file  | `29199738da73`  |
| 627    | No file  | `29199738da73`  |
| 621    | No file  | `29199738da73`  |
| 617    | No file  | `29199738da73`  |
| 615    | No file  | `29199738da73`  |
| 606    | No file  | `29199738da73`  |
| 599    | No file  | `29199738da73`  |
| 592    | No file  | `29199738da73`  |
| 586    | No file  | `29199738da73`  |
| 577    | No file  | `29199738da73`  |
| 569    | No file  | `29199738da73`  |
| 561    | No file  | `29199738da73`  |
| 554    | No file  | `29199738da73`  |
| 542    | No file  | `29199738da73`  |
| 532    | No file  | `29199738da73`  |
| 531    | No file  | `29199738da73`  |
| 526    | No file  | `29199738da73`  |
| 521    | No file  | `29199738da73`  |
| 517    | No file  | `29199738da73`  |
| 510    | No file  | `29199738da73`  |
| 508    | No file  | `29199738da73`  |
| 504    | No file  | `29199738da73`  |
| 497    | No file  | `29199738da73`  |
| 491    | No file  | `29199738da73`  |
| 485    | No file  | `29199738da73`  |
| 478    | No file  | `29199738da73`  |
| 472    | No file  | `29199738da73`  |
| 466    | No file  | `29199738da73`  |
| 457    | No file  | `29199738da73`  |
| 452    | No file  | `29199738da73`  |
| 449    | No file  | `29199738da73`  |
| 435    | No file  | `29199738da73`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the `MESH_KEY_ITEMS` lookup index, built from
`itemenchant.dbss` and `itemenchantoffset.dbss`, for the items that wear
each mesh.

All multi-byte values are little-endian.

## Layout 3

Client 3569 dropped the u64 `last_used_tick` in front of `mesh_key`.

### File Layout

| Offset  | Type           | Field     | Notes                                               |
| ------- | -------------- | --------- | --------------------------------------------------- |
| `+0x00` | u32            | row_count | Number of meshes; no PABR magic, no string table    |
| `+0x04` | Row[row_count] | rows      | See Row; in no key order, the last row ends the file |

### Row (variable: 25 bytes + mesh and effect file text)

| Offset                 | Type | Field                  | Notes                                                                                     |
| ---------------------- | ---- | ---------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00`                | str8 | mesh_file              | Lowercase `.pac` path under `character/model/`, e.g. `1_pc/1_phm/weapon/1_onehandsword/phm_01_ohs_0017_r.pac` |
| `mesh_file+0x00`       | str8 | effect_file            | Empty on most rows; `0` on 542 mount, wagon, ship and tent meshes (`4_riding/`) and 3 others, `O_FishingRod_01A` and similar on 212 fishing rods and floats (`weapon/0_com/`) |
| `effect_file+0x00`     | u32  | mesh_key               | Item mesh key, unique per row; the `item_mesh_key` of `itemenchant.dbss`                  |
| `effect_file+0x04`     | u8   | weapon_material        | Weapon material; set only on `weapon/` meshes (see Materials)                             |
| `effect_file+0x05`     | u8   | weapon_material_convert_key | `1` on 11 rows, `0` on the rest (clients 3483, 3537 and 3569)                        |
| `effect_file+0x06`     | u8   | armor_material         | Armor material; also set on shields (see Materials)                                       |
| `effect_file+0x07`     | u8   | adult                  | Age rating: `0` all ages, `1` age 19 and over (see Field Names)                           |
| `effect_file+0x08`     | u8   | effects_change_type    | `1` when `itemeffectchange.dbss` has a model per enhancement level for the mesh, else `0` |

## Layout 2

The row has `last_used_tick` between `effect_file` and `mesh_key`. Only the
Row differs from Layout 3.

### Row (variable: 33 bytes + mesh and effect file text)

| Offset             | Type | Field                       | Notes |
| ------------------ | ---- | --------------------------- | ----- |
| `+0x00`            | str8 | mesh_file                   |       |
| `mesh_file+0x00`   | str8 | effect_file                 |       |
| `effect_file+0x00` | u64  | last_used_tick              | When the client last looked the mesh up, set while it runs. `0` on every row (clients 3483, 3537 and 3561), see Field Names |
| `effect_file+0x08` | u32  | mesh_key                    |       |
| `effect_file+0x0C` | u8   | weapon_material             |       |
| `effect_file+0x0D` | u8   | weapon_material_convert_key |       |
| `effect_file+0x0E` | u8   | armor_material              |       |
| `effect_file+0x0F` | u8   | adult                       |       |
| `effect_file+0x10` | u8   | effects_change_type         |       |

## Layout 1

The row has no `weapon_material` and no `weapon_material_convert_key`. Only the
Row differs from Layout 2.

### Row (variable: 31 bytes + mesh and effect file text)

| Offset             | Type | Field                  | Notes |
| ------------------ | ---- | ---------------------- | ----- |
| `+0x00`            | str8 | mesh_file              |       |
| `mesh_file+0x00`   | str8 | effect_file            |       |
| `effect_file+0x00` | u64  | last_used_tick         | When the client last looked the mesh up, set while it runs. `0` on every row (clients 3052 and 3381), see Field Names |
| `effect_file+0x08` | u32  | mesh_key               |       |
| `effect_file+0x0C` | u8   | armor_material         |       |
| `effect_file+0x0D` | u8   | adult                  |       |
| `effect_file+0x0E` | u8   | effects_change_type    |       |

## Field Names

The names come from the `Item_Mesh_Table` sheet of the version 1784 server
datasheets, matched by `Index` against `mesh_key`. The sheet shares 14,593
of its 14,599 keys with the 25,749 rows of client 3483:

| Field                 | Column              | Same value on                    |
| --------------------- | ------------------- | -------------------------------- |
| `mesh_key`            | `Index`             | 14,593 shared keys               |
| `mesh_file`           | `UseMeshFile`       | 14,093 (compared in lower case)  |
| `effect_file`         | `UseEffectFile`     | 14,587 (`<null>` read as empty)  |
| `weapon_material`     | `WeaponMaterial`    | 14,517                           |
| `armor_material`      | `ArmorMaterial`     | 14,396                           |
| `adult`               | `Adult`             | 14,563                           |
| `effects_change_type` | `EffectsChangeType` | 14,462                           |

Most misses are reworked rows: all 76 `weapon_material` misses and 174 of
the 197 `armor_material` misses sit on rows whose `mesh_file` changed
since the sheet (`phm_02_hand_0012.pac` became `phm_02_hand_0013.pac`
on key 48035). The 2016 `gc::ItemMeshStaticStatus` has the members
`_key`, `_useMeshFile`, `_weaponMaterial`, `_armorMaterial` and
`_useEffectFile`, which fit the same names.

The developer comments on the sheet give the meanings: `Adult` is `0` for
all ages, `1` for age 19 and over, `2` for 15 to under 19 and `3` for 15
and over; client 3483 uses `0` and `1` only, with `1` on 842 rows, all
under `armor/38_underwear/`. `EffectsChangeType` says whether the mesh
gets an effect per enhancement level, which then needs a row in the
`EffectsChange` sheet, the source of `itemeffectchange.dbss`. On client
3483 `effects_change_type` is `1` on 617 rows: the 596 mesh keys of
`itemeffectchange.dbss` and 21 more.

The sheet has two more string columns, `BoneName` and `BoneFileName`
(`Bip_Weapon_R_Attach_In` and `1_PC/0_Item/Bip_Weapon.pab` on weapons),
and two more numbers, `WeaponMaterialConvertKey` and
`IsDevelopingContents`, both `0` on every sheet row. Neither bone column
has a non-empty match in the file.

The values cannot place `weapon_material_convert_key`, so its name comes from
the game code of client 1784: the loader of the sheet stores
`WeaponMaterialConvertKey` between `WeaponMaterial` and `ArmorMaterial`, and
the reader of `itemmesh.dbss` fills the same place from the byte between the
two materials. The byte sits between them here too. The developer comment
calls it the key of the weapon draw sound. It is `1` on the 11 upper-body
meshes with keys `44622`, `44625`, `44628`, `44631`, `44635`, `44639`,
`44643`, `44649`, `44653`, `44657` and `44661` (client 3537).

`last_used_tick` has no column either. The mesh struct in the game code of
client 1784 holds, in this order, the mesh file, the effect file, a u64, the
key, the weapon material, its convert key, the armor material, the age rating
and the effect flag. That is the order of the row in Layout 2, where client
1784's `itemmesh.dbss` and Layout 3 leave the u64 out. The client sets the u64 to `0` when it loads
a mesh and to the milliseconds since the PC started (`GetTickCount64`) each time
it looks the mesh up, so the file has nothing to store in it. Earlier versions of
this doc called it `unknown_effect_file_00`.

## Materials

The values of client 3483, with the model folders that hold most of each.
No 2016 enum names them.

| `weapon_material` | Rows | Folders                                                         |
| ----------------- | ---- | --------------------------------------------------------------- |
| 2                 | 288  | `32_dagger`, `55_shuriken`, `99_dagger`, `56_darts`             |
| 3                 | 665  | `30_elblade`, `1_onehandsword`, `35_blade`, `80_ironmace`       |
| 8                 | 153  | `36_shotbow`, `31_onehandbow`, `77_crossbow`                    |
| 13                | 182  | `8_shield`, `93_ncl`, `81_towershield`, `96_cos`                |
| 14                | 106  | `28_enchantarm`, `66_armlet`, `65_gauntlet`                     |
| 15                | 446  | `6_staff`, `98_staff`, `59_orb`, `65_gauntlet`, `77_crossbow`   |
| 18                | 136  | `29_doubleax`, `89_onehandaxe`, `90_polearm`, `86_shamshir`     |
| 21                | 132  | `38_scythe`, `57_chakram`, `94_czo`, `100_kjm`                  |
| 29                | 73   | `43_twinsword`, `58_katana`, `64_darksword`                     |
| 36                | 129  | `69_kusarigama`, `70_shotblade`, `86_shamshir`, `87_vajra`      |

Values `11`, `12`, `17`, `22`, `23`, `30` to `33` and `57` hold fewer
than 50 rows each. `0` holds the other 23,204 rows: every armor, costume
and `4_riding/` mesh and 1,746 of the 4,291 `weapon/` meshes.

| `armor_material` | Rows  | Folders                                                    |
| ---------------- | ----- | ---------------------------------------------------------- |
| 1                | 3,433 | `armor/9_upperbody`, `armor/39_earring`, `armor/40_glasses`, `armor/13_hel` |
| 2                | 856   | `armor/9_upperbody`, `event_costume`                       |
| 4                | 799   | `armor/9_upperbody`, `armor/10_lowerbody`, `armor/12_foot` |
| 18 to 20         | 212   | `weapon/8_shield`, `weapon/93_ncl`, `weapon/81_towershield` |
| 46 to 48         | 59    | `armor/9_upperbody`                                        |

`0` holds the other 20,390 rows.

## Notes

- 25,125 of the 25,749 `mesh_file` paths are files under
  `character/model/` in the client 3483 PAZ; the other 624 (617 under
  `1_pc/`, 7 under `4_riding/`) are not. 1,350 rows repeat a path another
  row holds.
- `mesh_key` runs from `101` to `336075`. All 22,859 distinct
  `item_mesh_key` values of `itemenchant.dbss` on client 3483 are keys
  here; 2,890 keys are worn by no item.
- Clients 3561 and 3569 hold the same 26,032 rows in the same order, with the
  same value in every field both layouts have. Client 3569's file is 208,256
  bytes smaller, the 8 bytes of `last_used_tick` per row.
- Layout 1 and Layout 2 agree on every shared key: on the 19,935 keys
  clients 3381 and 3483 share, `mesh_file`, `effect_file`,
  `armor_material`, `adult` and `effects_change_type` are the same. 4,531
  keys of client 3381 are gone on client 3483, and each of their paths is
  there under another key (`4465` became `70001`); client 3381 keys run up
  to `16821877`.
- Clients up to 3045 have no `itemmeshstaticstatus.bss`. They hold the table
  as [`itemmesh.dbss`](../dbss/itemmesh_dbss.md) with the index
  `itemmeshoffset.dbss`, without `last_used_tick`.
- The handler (`_bss/itemmeshstaticstatus/`) shows one row per mesh: the
  key, the items that wear it (from the `MESH_KEY_ITEMS` lookup index), the
  model path, the effect file and the five numbers.
