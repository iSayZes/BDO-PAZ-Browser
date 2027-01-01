# `fevertimeskill.bss` Format

## Purpose

The Agris Fever drop skills: one 10-byte row per step with the skill that
Agris Fever applies and the item drop amount bonus it gives. On client 3474
the file lists five rows, index `1` to `5`, for the skills `Item Drop
Quantity Effect +100% (On)` (58988) and `+150% (On)` to `+300% (On)` (59042
to 59045), with `description` `1000000` to `3000000` on the client's
1,000,000 = 100% scale. The plain PABR file holds the highest index after the row count,
the rows, then an empty string table. The quests that spend Agris Fever
points are in [`feverquestdatatable.bss`](feverquestdatatable_bss.md), next
to this file in the same PAZ.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records           | Row bytes |
| ------ | -------------- | -------------------- | ----- | ----------------- | --------- |
| 1      | 1324 and later | `fevertimeskill.bss` | 72    | 5 Fever Skill Row | 10        |

| Layout | File                 | Known         | Unknown    |
| ------ | -------------------- | ------------- | ---------- |
| 1      | `fevertimeskill.bss` | 72 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `bf578c694883`  |
| 3561   | Layout 1 | `bf578c694883`  |
| 3537   | Layout 1 | `bf578c694883`  |
| 3483   | Layout 1 | `bf578c694883`  |
| 3482   | Layout 1 | `bf578c694883`  |
| 3474   | Layout 1 | `bf578c694883`  |
| 3473   | Layout 1 | `bf578c694883`  |
| 3464   | Layout 1 | `bf578c694883`  |
| 3458   | Layout 1 | `bf578c694883`  |
| 3454   | Layout 1 | `bf578c694883`  |
| 3444   | Layout 1 | `bf578c694883`  |
| 3435   | Layout 1 | `bf578c694883`  |
| 3426   | Layout 1 | `bf578c694883`  |
| 3418   | Layout 1 | `bf578c694883`  |
| 3412   | Layout 1 | `bf578c694883`  |
| 3402   | Layout 1 | `bf578c694883`  |
| 3396   | Layout 1 | `bf578c694883`  |
| 3387   | Layout 1 | `bf578c694883`  |
| 3381   | Layout 1 | `bf578c694883`  |
| 3373   | Layout 1 | `bf578c694883`  |
| 3364   | Layout 1 | `bf578c694883`  |
| 3356   | Layout 1 | `bf578c694883`  |
| 3349   | Layout 1 | `bf578c694883`  |
| 3342   | Layout 1 | `bf578c694883`  |
| 3335   | Layout 1 | `bf578c694883`  |
| 3326   | Layout 1 | `bf578c694883`  |
| 3321   | Layout 1 | `bf578c694883`  |
| 3314   | Layout 1 | `bf578c694883`  |
| 3303   | Layout 1 | `bf578c694883`  |
| 3302   | Layout 1 | `bf578c694883`  |
| 3293   | Layout 1 | `bf578c694883`  |
| 3283   | Layout 1 | `bf578c694883`  |
| 3275   | Layout 1 | `bf578c694883`  |
| 3267   | Layout 1 | `bf578c694883`  |
| 3258   | Layout 1 | `bf578c694883`  |
| 3251   | Layout 1 | `bf578c694883`  |
| 3242   | Layout 1 | `bf578c694883`  |
| 3235   | Layout 1 | `bf578c694883`  |
| 3229   | Layout 1 | `bf578c694883`  |
| 3212   | Layout 1 | `bf578c694883`  |
| 3203   | Layout 1 | `bf578c694883`  |
| 3193   | Layout 1 | `bf578c694883`  |
| 3186   | Layout 1 | `bf578c694883`  |
| 3177   | Layout 1 | `bf578c694883`  |
| 3169   | Layout 1 | `bf578c694883`  |
| 3158   | Layout 1 | `bf578c694883`  |
| 3151   | Layout 1 | `bf578c694883`  |
| 3144   | Layout 1 | `bf578c694883`  |
| 3133   | Layout 1 | `bf578c694883`  |
| 3125   | Layout 1 | `bf578c694883`  |
| 3118   | Layout 1 | `bf578c694883`  |
| 3111   | Layout 1 | `bf578c694883`  |
| 3103   | Layout 1 | `bf578c694883`  |
| 3095   | Layout 1 | `bf578c694883`  |
| 3086   | Layout 1 | `bf578c694883`  |
| 3072   | Layout 1 | `bf578c694883`  |
| 3062   | Layout 1 | `bf578c694883`  |
| 3052   | Layout 1 | `bf578c694883`  |
| 3045   | Layout 1 | `bf578c694883`  |
| 3037   | Layout 1 | `bf578c694883`  |
| 3030   | Layout 1 | `bf578c694883`  |
| 3021   | Layout 1 | `bf578c694883`  |
| 3012   | Layout 1 | `bf578c694883`  |
| 3002   | Layout 1 | `bf578c694883`  |
| 2995   | Layout 1 | `bf578c694883`  |
| 2987   | Layout 1 | `bf578c694883`  |
| 2978   | Layout 1 | `bf578c694883`  |
| 2970   | Layout 1 | `bf578c694883`  |
| 2959   | Layout 1 | `bf578c694883`  |
| 2951   | Layout 1 | `bf578c694883`  |
| 2942   | Layout 1 | `bf578c694883`  |
| 2935   | Layout 1 | `bf578c694883`  |
| 2932   | Layout 1 | `bf578c694883`  |
| 2923   | Layout 1 | `bf578c694883`  |
| 2919   | Layout 1 | `bf578c694883`  |
| 2907   | Layout 1 | `bf578c694883`  |
| 2900   | Layout 1 | `bf578c694883`  |
| 2891   | Layout 1 | `bf578c694883`  |
| 2882   | Layout 1 | `bf578c694883`  |
| 2872   | Layout 1 | `bf578c694883`  |
| 2863   | Layout 1 | `bf578c694883`  |
| 2855   | Layout 1 | `bf578c694883`  |
| 2849   | Layout 1 | `bf578c694883`  |
| 2844   | Layout 1 | `bf578c694883`  |
| 2834   | Layout 1 | `bf578c694883`  |
| 2825   | Layout 1 | `bf578c694883`  |
| 2819   | Layout 1 | `bf578c694883`  |
| 2811   | Layout 1 | `bf578c694883`  |
| 2803   | Layout 1 | `bf578c694883`  |
| 2794   | Layout 1 | `bf578c694883`  |
| 2783   | Layout 1 | `bf578c694883`  |
| 2774   | Layout 1 | `bf578c694883`  |
| 2765   | Layout 1 | `bf578c694883`  |
| 2756   | Layout 1 | `bf578c694883`  |
| 2750   | Layout 1 | `bf578c694883`  |
| 2743   | Layout 1 | `bf578c694883`  |
| 2736   | Layout 1 | `bf578c694883`  |
| 2726   | Layout 1 | `bf578c694883`  |
| 2717   | Layout 1 | `bf578c694883`  |
| 2709   | Layout 1 | `bf578c694883`  |
| 2703   | Layout 1 | `bf578c694883`  |
| 2695   | Layout 1 | `bf578c694883`  |
| 2684   | Layout 1 | `bf578c694883`  |
| 2672   | Layout 1 | `bf578c694883`  |
| 2665   | Layout 1 | `bf578c694883`  |
| 2657   | Layout 1 | `bf578c694883`  |
| 2649   | Layout 1 | `bf578c694883`  |
| 2644   | Layout 1 | `bf578c694883`  |
| 2637   | Layout 1 | `bf578c694883`  |
| 2629   | Layout 1 | `bf578c694883`  |
| 2619   | Layout 1 | `bf578c694883`  |
| 2612   | Layout 1 | `bf578c694883`  |
| 2606   | Layout 1 | `bf578c694883`  |
| 2602   | Layout 1 | `bf578c694883`  |
| 2601   | Layout 1 | `bf578c694883`  |
| 2592   | Layout 1 | `bf578c694883`  |
| 2583   | Layout 1 | `bf578c694883`  |
| 2575   | Layout 1 | `bf578c694883`  |
| 2567   | Layout 1 | `bf578c694883`  |
| 2560   | Layout 1 | `bf578c694883`  |
| 2553   | Layout 1 | `bf578c694883`  |
| 2545   | Layout 1 | `bf578c694883`  |
| 2538   | Layout 1 | `bf578c694883`  |
| 2529   | Layout 1 | `bf578c694883`  |
| 2519   | Layout 1 | `bf578c694883`  |
| 2513   | Layout 1 | `bf578c694883`  |
| 2510   | Layout 1 | `bf578c694883`  |
| 2507   | Layout 1 | `bf578c694883`  |
| 2503   | Layout 1 | `bf578c694883`  |
| 2498   | Layout 1 | `bf578c694883`  |
| 2492   | Layout 1 | `bf578c694883`  |
| 2487   | Layout 1 | `bf578c694883`  |
| 2480   | Layout 1 | `bf578c694883`  |
| 2474   | Layout 1 | `bf578c694883`  |
| 2468   | Layout 1 | `bf578c694883`  |
| 2460   | Layout 1 | `bf578c694883`  |
| 2453   | Layout 1 | `bf578c694883`  |
| 2444   | Layout 1 | `bf578c694883`  |
| 2438   | Layout 1 | `bf578c694883`  |
| 2434   | Layout 1 | `bf578c694883`  |
| 2429   | Layout 1 | `bf578c694883`  |
| 2421   | Layout 1 | `bf578c694883`  |
| 2414   | Layout 1 | `bf578c694883`  |
| 2407   | Layout 1 | `bf578c694883`  |
| 2401   | Layout 1 | `bf578c694883`  |
| 2397   | Layout 1 | `bf578c694883`  |
| 2393   | Layout 1 | `bf578c694883`  |
| 2384   | Layout 1 | `bf578c694883`  |
| 2378   | Layout 1 | `bf578c694883`  |
| 2372   | Layout 1 | `bf578c694883`  |
| 2358   | Layout 1 | `bf578c694883`  |
| 2352   | Layout 1 | `bf578c694883`  |
| 2347   | Layout 1 | `bf578c694883`  |
| 2343   | Layout 1 | `bf578c694883`  |
| 2335   | Layout 1 | `bf578c694883`  |
| 2327   | Layout 1 | `bf578c694883`  |
| 2324   | Layout 1 | `bf578c694883`  |
| 2319   | Layout 1 | `bf578c694883`  |
| 2313   | Layout 1 | `bf578c694883`  |
| 2308   | Layout 1 | `bf578c694883`  |
| 2302   | Layout 1 | `bf578c694883`  |
| 2295   | Layout 1 | `bf578c694883`  |
| 2290   | Layout 1 | `bf578c694883`  |
| 2284   | Layout 1 | `bf578c694883`  |
| 2276   | Layout 1 | `bf578c694883`  |
| 2269   | Layout 1 | `bf578c694883`  |
| 2259   | Layout 1 | `bf578c694883`  |
| 2250   | Layout 1 | `bf578c694883`  |
| 2243   | Layout 1 | `bf578c694883`  |
| 2235   | Layout 1 | `bf578c694883`  |
| 2229   | Layout 1 | `bf578c694883`  |
| 2224   | Layout 1 | `bf578c694883`  |
| 2218   | Layout 1 | `bf578c694883`  |
| 2215   | Layout 1 | `bf578c694883`  |
| 2207   | Layout 1 | `bf578c694883`  |
| 2203   | Layout 1 | `bf578c694883`  |
| 2196   | Layout 1 | `bf578c694883`  |
| 2192   | Layout 1 | `bf578c694883`  |
| 2189   | Layout 1 | `bf578c694883`  |
| 2183   | Layout 1 | `bf578c694883`  |
| 2179   | Layout 1 | `bf578c694883`  |
| 2171   | Layout 1 | `bf578c694883`  |
| 2163   | Layout 1 | `bf578c694883`  |
| 2156   | Layout 1 | `bf578c694883`  |
| 2151   | Layout 1 | `bf578c694883`  |
| 2147   | Layout 1 | `bf578c694883`  |
| 2142   | Layout 1 | `bf578c694883`  |
| 2138   | Layout 1 | `bf578c694883`  |
| 2134   | Layout 1 | `bf578c694883`  |
| 2130   | Layout 1 | `bf578c694883`  |
| 2122   | Layout 1 | `bf578c694883`  |
| 2107   | Layout 1 | `bf578c694883`  |
| 2098   | Layout 1 | `bf578c694883`  |
| 2089   | Layout 1 | `bf578c694883`  |
| 2081   | Layout 1 | `bf578c694883`  |
| 2073   | Layout 1 | `bf578c694883`  |
| 2067   | Layout 1 | `bf578c694883`  |
| 2063   | Layout 1 | `bf578c694883`  |
| 2059   | Layout 1 | `bf578c694883`  |
| 2052   | Layout 1 | `bf578c694883`  |
| 2044   | Layout 1 | `bf578c694883`  |
| 2039   | Layout 1 | `bf578c694883`  |
| 2032   | Layout 1 | `bf578c694883`  |
| 2025   | Layout 1 | `bf578c694883`  |
| 2011   | Layout 1 | `bf578c694883`  |
| 2005   | Layout 1 | `bf578c694883`  |
| 2000   | Layout 1 | `bf578c694883`  |
| 1996   | Layout 1 | `bf578c694883`  |
| 1991   | Layout 1 | `bf578c694883`  |
| 1985   | Layout 1 | `bf578c694883`  |
| 1980   | Layout 1 | `bf578c694883`  |
| 1969   | Layout 1 | `bf578c694883`  |
| 1964   | Layout 1 | `bf578c694883`  |
| 1958   | Layout 1 | `bf578c694883`  |
| 1950   | Layout 1 | `bf578c694883`  |
| 1945   | Layout 1 | `bf578c694883`  |
| 1937   | Layout 1 | `bf578c694883`  |
| 1933   | Layout 1 | `bf578c694883`  |
| 1927   | Layout 1 | `bf578c694883`  |
| 1921   | Layout 1 | `bf578c694883`  |
| 1914   | Layout 1 | `bf578c694883`  |
| 1908   | Layout 1 | `bf578c694883`  |
| 1897   | Layout 1 | `bf578c694883`  |
| 1892   | Layout 1 | `bf578c694883`  |
| 1886   | Layout 1 | `bf578c694883`  |
| 1881   | Layout 1 | `bf578c694883`  |
| 1871   | Layout 1 | `bf578c694883`  |
| 1866   | Layout 1 | `bf578c694883`  |
| 1862   | Layout 1 | `bf578c694883`  |
| 1854   | Layout 1 | `bf578c694883`  |
| 1846   | Layout 1 | `bf578c694883`  |
| 1838   | Layout 1 | `bf578c694883`  |
| 1832   | Layout 1 | `bf578c694883`  |
| 1826   | Layout 1 | `bf578c694883`  |
| 1822   | Layout 1 | `bf578c694883`  |
| 1818   | Layout 1 | `bf578c694883`  |
| 1804   | Layout 1 | `bf578c694883`  |
| 1794   | Layout 1 | `bf578c694883`  |
| 1790   | Layout 1 | `bf578c694883`  |
| 1784   | Layout 1 | `bf578c694883`  |
| 1774   | Layout 1 | `bf578c694883`  |
| 1771   | Layout 1 | `bf578c694883`  |
| 1762   | Layout 1 | `bf578c694883`  |
| 1759   | Layout 1 | `bf578c694883`  |
| 1754   | Layout 1 | `bf578c694883`  |
| 1749   | Layout 1 | `bf578c694883`  |
| 1743   | Layout 1 | `bf578c694883`  |
| 1737   | Layout 1 | `bf578c694883`  |
| 1731   | Layout 1 | `bf578c694883`  |
| 1725   | Layout 1 | `bf578c694883`  |
| 1717   | Layout 1 | `bf578c694883`  |
| 1710   | Layout 1 | `bf578c694883`  |
| 1704   | Layout 1 | `bf578c694883`  |
| 1698   | Layout 1 | `bf578c694883`  |
| 1690   | Layout 1 | `bf578c694883`  |
| 1685   | Layout 1 | `bf578c694883`  |
| 1680   | Layout 1 | `bf578c694883`  |
| 1674   | Layout 1 | `bf578c694883`  |
| 1668   | Layout 1 | `bf578c694883`  |
| 1659   | Layout 1 | `bf578c694883`  |
| 1649   | Layout 1 | `bf578c694883`  |
| 1642   | Layout 1 | `bf578c694883`  |
| 1636   | Layout 1 | `bf578c694883`  |
| 1628   | Layout 1 | `bf578c694883`  |
| 1622   | Layout 1 | `bf578c694883`  |
| 1614   | Layout 1 | `bf578c694883`  |
| 1608   | Layout 1 | `bf578c694883`  |
| 1602   | Layout 1 | `bf578c694883`  |
| 1598   | Layout 1 | `bf578c694883`  |
| 1594   | Layout 1 | `bf578c694883`  |
| 1590   | Layout 1 | `bf578c694883`  |
| 1587   | Layout 1 | `bf578c694883`  |
| 1584   | Layout 1 | `bf578c694883`  |
| 1579   | Layout 1 | `bf578c694883`  |
| 1572   | Layout 1 | `bf578c694883`  |
| 1565   | Layout 1 | `bf578c694883`  |
| 1559   | Layout 1 | `bf578c694883`  |
| 1554   | Layout 1 | `bf578c694883`  |
| 1547   | Layout 1 | `bf578c694883`  |
| 1537   | Layout 1 | `bf578c694883`  |
| 1529   | Layout 1 | `bf578c694883`  |
| 1524   | Layout 1 | `bf578c694883`  |
| 1519   | Layout 1 | `bf578c694883`  |
| 1509   | Layout 1 | `bf578c694883`  |
| 1506   | Layout 1 | `bf578c694883`  |
| 1504   | Layout 1 | `bf578c694883`  |
| 1500   | Layout 1 | `bf578c694883`  |
| 1493   | Layout 1 | `bf578c694883`  |
| 1489   | Layout 1 | `bf578c694883`  |
| 1485   | Layout 1 | `bf578c694883`  |
| 1481   | Layout 1 | `bf578c694883`  |
| 1474   | Layout 1 | `bf578c694883`  |
| 1466   | Layout 1 | `bf578c694883`  |
| 1462   | Layout 1 | `bf578c694883`  |
| 1459   | Layout 1 | `bf578c694883`  |
| 1453   | Layout 1 | `bf578c694883`  |
| 1450   | Layout 1 | `bf578c694883`  |
| 1445   | Layout 1 | `bf578c694883`  |
| 1439   | Layout 1 | `bf578c694883`  |
| 1433   | Layout 1 | `bf578c694883`  |
| 1430   | Layout 1 | `bf578c694883`  |
| 1426   | Layout 1 | `bf578c694883`  |
| 1421   | Layout 1 | `bf578c694883`  |
| 1417   | Layout 1 | `bf578c694883`  |
| 1416   | Layout 1 | `bf578c694883`  |
| 1409   | Layout 1 | `bf578c694883`  |
| 1405   | Layout 1 | `bf578c694883`  |
| 1401   | Layout 1 | `bf578c694883`  |
| 1396   | Layout 1 | `bf578c694883`  |
| 1391   | Layout 1 | `bf578c694883`  |
| 1390   | Layout 1 | `bf578c694883`  |
| 1386   | Layout 1 | `bf578c694883`  |
| 1381   | Layout 1 | `bf578c694883`  |
| 1379   | Layout 1 | `bf578c694883`  |
| 1372   | Layout 1 | `bf578c694883`  |
| 1366   | Layout 1 | `bf578c694883`  |
| 1364   | Layout 1 | `bf578c694883`  |
| 1363   | Layout 1 | `bf578c694883`  |
| 1360   | Layout 1 | `bf578c694883`  |
| 1358   | Layout 1 | `bf578c694883`  |
| 1355   | Layout 1 | `bf578c694883`  |
| 1351   | Layout 1 | `bf578c694883`  |
| 1348   | Layout 1 | `bf578c694883`  |
| 1346   | Layout 1 | `bf578c694883`  |
| 1341   | Layout 1 | `bf578c694883`  |
| 1340   | Layout 1 | `bf578c694883`  |
| 1338   | Layout 1 | `bf578c694883`  |
| 1335   | Layout 1 | `bf578c694883`  |
| 1333   | Layout 1 | `bf578c694883`  |
| 1329   | Layout 1 | `bf578c694883`  |
| 1327   | Layout 1 | `bf578c694883`  |
| 1324   | Layout 1 | `bf578c694883`  |
| 1321   | No file  | `bf578c694883`  |
| 1319   | No file  | `bf578c694883`  |
| 1318   | No file  | `bf578c694883`  |
| 1316   | No file  | `bf578c694883`  |
| 1313   | No file  | `bf578c694883`  |
| 1311   | No file  | `bf578c694883`  |
| 1309   | No file  | `bf578c694883`  |
| 1304   | No file  | `bf578c694883`  |
| 1292   | No file  | `bf578c694883`  |
| 1286   | No file  | `bf578c694883`  |
| 1280   | No file  | `bf578c694883`  |
| 1276   | No file  | `bf578c694883`  |
| 1267   | No file  | `bf578c694883`  |
| 1261   | No file  | `bf578c694883`  |
| 1256   | No file  | `bf578c694883`  |
| 1250   | No file  | `bf578c694883`  |
| 1246   | No file  | `bf578c694883`  |
| 1239   | No file  | `bf578c694883`  |
| 1230   | No file  | `bf578c694883`  |
| 1226   | No file  | `bf578c694883`  |
| 1220   | No file  | `bf578c694883`  |
| 1217   | No file  | `bf578c694883`  |
| 1211   | No file  | `bf578c694883`  |
| 1210   | No file  | `bf578c694883`  |
| 1208   | No file  | `bf578c694883`  |
| 1203   | No file  | `bf578c694883`  |
| 1197   | No file  | `bf578c694883`  |
| 1194   | No file  | `bf578c694883`  |
| 1192   | No file  | `bf578c694883`  |
| 1187   | No file  | `bf578c694883`  |
| 1183   | No file  | `bf578c694883`  |
| 1177   | No file  | `bf578c694883`  |
| 1173   | No file  | `bf578c694883`  |
| 1167   | No file  | `bf578c694883`  |
| 1164   | No file  | `bf578c694883`  |
| 1156   | No file  | `bf578c694883`  |
| 1149   | No file  | `bf578c694883`  |
| 1144   | No file  | `bf578c694883`  |
| 1137   | No file  | `bf578c694883`  |
| 1132   | No file  | `bf578c694883`  |
| 1127   | No file  | `bf578c694883`  |
| 1122   | No file  | `bf578c694883`  |
| 1118   | No file  | `bf578c694883`  |
| 1114   | No file  | `bf578c694883`  |
| 1109   | No file  | `bf578c694883`  |
| 1102   | No file  | `bf578c694883`  |
| 1096   | No file  | `bf578c694883`  |
| 1088   | No file  | `bf578c694883`  |
| 1081   | No file  | `bf578c694883`  |
| 1076   | No file  | `bf578c694883`  |
| 1069   | No file  | `bf578c694883`  |
| 1064   | No file  | `bf578c694883`  |
| 1058   | No file  | `bf578c694883`  |
| 1051   | No file  | `bf578c694883`  |
| 1044   | No file  | `bf578c694883`  |
| 1036   | No file  | `bf578c694883`  |
| 1026   | No file  | `bf578c694883`  |
| 1016   | No file  | `bf578c694883`  |
| 1009   | No file  | `bf578c694883`  |
| 1005   | No file  | `bf578c694883`  |
| 1000   | No file  | `bf578c694883`  |
| 998    | No file  | `bf578c694883`  |
| 990    | No file  | `bf578c694883`  |
| 979    | No file  | `bf578c694883`  |
| 972    | No file  | `bf578c694883`  |
| 963    | No file  | `bf578c694883`  |
| 955    | No file  | `bf578c694883`  |
| 946    | No file  | `bf578c694883`  |
| 938    | No file  | `bf578c694883`  |
| 927    | No file  | `bf578c694883`  |
| 911    | No file  | `bf578c694883`  |
| 904    | No file  | `bf578c694883`  |
| 899    | No file  | `bf578c694883`  |
| 894    | No file  | `bf578c694883`  |
| 885    | No file  | `bf578c694883`  |
| 879    | No file  | `bf578c694883`  |
| 872    | No file  | `bf578c694883`  |
| 864    | No file  | `bf578c694883`  |
| 855    | No file  | `bf578c694883`  |
| 853    | No file  | `bf578c694883`  |
| 845    | No file  | `bf578c694883`  |
| 837    | No file  | `bf578c694883`  |
| 829    | No file  | `bf578c694883`  |
| 822    | No file  | `bf578c694883`  |
| 814    | No file  | `bf578c694883`  |
| 805    | No file  | `bf578c694883`  |
| 794    | No file  | `bf578c694883`  |
| 787    | No file  | `bf578c694883`  |
| 780    | No file  | `bf578c694883`  |
| 771    | No file  | `bf578c694883`  |
| 760    | No file  | `bf578c694883`  |
| 748    | No file  | `bf578c694883`  |
| 741    | No file  | `bf578c694883`  |
| 736    | No file  | `bf578c694883`  |
| 731    | No file  | `bf578c694883`  |
| 723    | No file  | `bf578c694883`  |
| 711    | No file  | `bf578c694883`  |
| 707    | No file  | `bf578c694883`  |
| 697    | No file  | `bf578c694883`  |
| 689    | No file  | `bf578c694883`  |
| 683    | No file  | `bf578c694883`  |
| 678    | No file  | `bf578c694883`  |
| 670    | No file  | `bf578c694883`  |
| 661    | No file  | `bf578c694883`  |
| 656    | No file  | `bf578c694883`  |
| 652    | No file  | `bf578c694883`  |
| 643    | No file  | `bf578c694883`  |
| 637    | No file  | `bf578c694883`  |
| 630    | No file  | `bf578c694883`  |
| 627    | No file  | `bf578c694883`  |
| 621    | No file  | `bf578c694883`  |
| 617    | No file  | `bf578c694883`  |
| 615    | No file  | `bf578c694883`  |
| 606    | No file  | `bf578c694883`  |
| 599    | No file  | `bf578c694883`  |
| 592    | No file  | `bf578c694883`  |
| 586    | No file  | `bf578c694883`  |
| 577    | No file  | `bf578c694883`  |
| 569    | No file  | `bf578c694883`  |
| 561    | No file  | `bf578c694883`  |
| 554    | No file  | `bf578c694883`  |
| 542    | No file  | `bf578c694883`  |
| 532    | No file  | `bf578c694883`  |
| 531    | No file  | `bf578c694883`  |
| 526    | No file  | `bf578c694883`  |
| 521    | No file  | `bf578c694883`  |
| 517    | No file  | `bf578c694883`  |
| 510    | No file  | `bf578c694883`  |
| 508    | No file  | `bf578c694883`  |
| 504    | No file  | `bf578c694883`  |
| 497    | No file  | `bf578c694883`  |
| 491    | No file  | `bf578c694883`  |
| 485    | No file  | `bf578c694883`  |
| 478    | No file  | `bf578c694883`  |
| 472    | No file  | `bf578c694883`  |
| 466    | No file  | `bf578c694883`  |
| 457    | No file  | `bf578c694883`  |
| 452    | No file  | `bf578c694883`  |
| 449    | No file  | `bf578c694883`  |
| 435    | No file  | `bf578c694883`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                              |
| --------------------- | -------- | ------------------------------------------------- |
| `languagedata_en.loc` | Optional | Skill names, LOC type 10 at `str_id1=skill_no`    |

Without LOC the handler shows the Korean skill name from `skilltype.dbss`
through the skill name lookup index.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type                   | Field              | Notes                                        |
| ------------------- | ---------------------- | ------------------ | -------------------------------------------- |
| `+0x00`             | char[4]                | magic              | ASCII `PABR`                                 |
| `+0x04`             | u32                    | count              | Number of rows                               |
| `+0x08`             | u16                    | max_index          | Highest `index` of the rows, `5` on client 3561, see Notes |
| `+0x0A`             | Fever Skill Row[count] | rows               | 10-byte rows repeated `count` times          |
| `rows+0x00`         | String Table           | string_table       | See String Table                             |
| `string_table+0x00` | u32                    | string_table_start | Offset of `string_count`, where the rows end (`10 + 10 * count`) |
| `string_table+0x04` | u32                    | zero               | Always `0`                                   |

The string table has the shape
[`feverquestdatatable.bss`](feverquestdatatable_bss.md) and
`specialquestinfo.bss` use (`_common/pabr_strings.py`). The rows run from
index `5` down to `1`.

### Fever Skill Row (10 bytes)

| Offset  | Type | Field       | Notes                                                                     |
| ------- | ---- | ----------- | ------------------------------------------------------------------------- |
| `+0x00` | u16  | index       | Step, `1` to `5` on client 3474; unique                                   |
| `+0x02` | u16  | skill_level | Skill level of the `gc::SkillKey`; always `1`                             |
| `+0x04` | u16  | skill_no    | Skill number (`SkillNo`); keys the LOC type 10 name; `skill_no << 16 \| skill_level` is the `skill_key` of a `skill.dbss` record |
| `+0x06` | u32  | description | Item drop amount bonus of the skill; 1,000,000 = 100%                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No row reads a string                          |

## Field Names

The `FeverTimeSkill` sheet of the version 1784 server datasheets has three
columns: `Index` (`index`), `SkillNo` (`skill_no`) and `Description`
(`description`). Its 5 rows match the client 1784 file in all 5 rows, and
the client 3474 file is byte for byte the same as the client 1784 one. The
sheet has no level column; every row stores `skill_level` `1`, the level the
version 1784 server's `FeverTime` loader also gives its `ClearBuffSkill` key
(`SkillNo << 16 | 1`). The decompiled version 1784 server code names the record
type `FeverTimeSkillStaticStatus` and its manager
`FeverTimeSkillStaticStatusManager`, which reports a missing row as
`FeverTimeSkillStaticStatusManager SkillKey(%#)`, so it looks rows up by
skill key. The 2016 PDB has no `Fever` symbol.

`description` is the drop bonus. The client Lua reads
`player:getUseFeverSkillDropDesc()`, divides it by 10000 and fills it into
`{feverDropRate}` of `LUA_AGRISSPOINT_ICON_TOOLTIP` ("Item Drop Amount for
loot or basic resources +{feverDropRate}% by consuming points ...") in
`panel_widget_agrisgaugetooltip_1.luac` and
`panel_characterinfo_cashbuff_all_1.luac`. The values `1000000` to
`3000000` give the `+100%` to `+300%` in the skill names of their rows.

## Notes

- Raw rows on client 3474, in file order: index `5` / skill 59045 /
  `3000000`, `4` / 59044 / `2500000`, `3` / 59043 / `2000000`, `2` / 59042 /
  `1500000`, `1` / 58988 / `1000000`. Clients 1485, 1784, 2107, 2519, 3002
  and 3251 ship the same 72 bytes; clients 794 and 1230 have no
  `fevertimeskill.bss`.
- Client 3561 doubles two bonuses: skill 59042 goes from `1500000` to
  `3000000` and 58988 from `1000000` to `2000000`. The files of clients 1327
  to 1335 have no rows and `max_index` `0`.
- `max_index` is not a second row count. Checked in the game code of client
  1784: adding a row raises it to the row's `index` when that is higher, and
  the player's fever skill index is limited to it before the row is looked
  up. No checked file has a gap in its indexes.
- Each skill has one `skill.dbss` record, level `1`, and that record applies
  one buff: 58988 buff 58941, 59042 to 59045 buffs 59467 to 59470.
- The `FeverTime` sheet of the same `DataSheets.bexcel` (one row:
  `MaxPointOfFeverTime` `500000`, `MaxPointLimit`, `MaxPointPerDay`
  `150000`, `MaxPointLimitPerDay`, `SkillNo1` 58988, `SkillNo2` 58989,
  `AcceptConditions` `834,1`, `ClearBuffSkill` 58989, `Description`
  `500000`) is not in this file. `Load_FeverTime` in the decompiled version 1784 server code reads
  it into one server parameter block. Skill 58989 is `Item Drop Quantity Effect (Off)` (buff 58942).
- The Lua toggles the buff icon through `getIsUseFeverSkill()` and the
  `FromClient_FeverSkillToggle` event (`panel_personalicon_left_remaster.luac`,
  `panel_widget_agrisgauge_2.luac`). No Lua file names this table or reads
  an index.

## Open Questions

### What Picks the Index

The file does not say which row is active for a family. The Agris tooltip
(LOC type 37, `LUA_AGRISSPOINT_ICON_TOOLTIP`) says completing the "Book of
Margahan" adventure logs Volumes 1 and 2 enhances Agris Fever. BDFoundry's
Book of Margahan guide gives a 100% junk drop increase without the logs
and "Junk item drop amount +50% (When consuming Agris Fever points)" as the
last reward of Book 1, for 150%; Book 2 adds points and daily recovery only
and stays at 150%. In game I started at 100% and had 150% after both
books. That fits index `1` (`1000000`) and index `2` (`1500000`). What
reaches indexes `3` to `5` (200% to 300%) is unknown.
None of the 3,073 client Lua files of client 3474 holds the skill numbers
58988 or 59042 to 59045 as a constant, so the Lua does not show the rule.
