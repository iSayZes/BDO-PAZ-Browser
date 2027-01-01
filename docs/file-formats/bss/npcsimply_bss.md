# `npcsimply.bss` Format

## Purpose

Stores a compact identity table for service and story NPCs. Each row maps a character ID to its primary NPC service role, its first dialog, inline Korean display strings and, for most rows, a `getknowledge(<id>);` action script that links the NPC to a knowledge ID. Names and roles in the user's language come from LOC type `6`, keyed by the same character ID: `str_id4` 0 is the name and 1 the role.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes   | Records          | Row bytes |
| ------ | -------------- | --------------- | ------- | ---------------- | --------- |
| 2      | 3561 and later | `npcsimply.bss` | 214,957 | 2,239 NPC Record | 35        |
| 1      | 1220 to 3537   | `npcsimply.bss` | 210,479 | 2,239 NPC Record | 33        |

| Layout | File            | Known              | Unknown    |
| ------ | --------------- | ------------------ | ---------- |
| 2      | `npcsimply.bss` | 214,957 B (100.0%) | 0 B (0.0%) |
| 1      | `npcsimply.bss` | 210,479 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `452608a55086`  |
| 3561   | Layout 2             | `452608a55086`  |
| 3537   | Layout 1             | `452608a55086`  |
| 3483   | Layout 1             | `452608a55086`  |
| 3482   | Layout 1             | `452608a55086`  |
| 3474   | Layout 1             | `452608a55086`  |
| 3473   | Layout 1             | `452608a55086`  |
| 3464   | Layout 1             | `452608a55086`  |
| 3458   | Layout 1             | `452608a55086`  |
| 3454   | Layout 1             | `452608a55086`  |
| 3444   | Layout 1             | `452608a55086`  |
| 3435   | Layout 1             | `452608a55086`  |
| 3426   | Layout 1             | `452608a55086`  |
| 3418   | Layout 1             | `452608a55086`  |
| 3412   | Layout 1             | `452608a55086`  |
| 3402   | Layout 1             | `452608a55086`  |
| 3396   | Layout 1             | `452608a55086`  |
| 3387   | Layout 1             | `452608a55086`  |
| 3381   | Layout 1             | `452608a55086`  |
| 3373   | Layout 1             | `452608a55086`  |
| 3364   | Layout 1             | `452608a55086`  |
| 3356   | Layout 1             | `452608a55086`  |
| 3349   | Layout 1             | `452608a55086`  |
| 3342   | Layout 1             | `452608a55086`  |
| 3335   | Layout 1             | `452608a55086`  |
| 3326   | Layout 1             | `452608a55086`  |
| 3321   | Layout 1             | `452608a55086`  |
| 3314   | Layout 1             | `452608a55086`  |
| 3303   | Layout 1             | `452608a55086`  |
| 3302   | Layout 1             | `452608a55086`  |
| 3293   | Layout 1             | `452608a55086`  |
| 3283   | Layout 1             | `452608a55086`  |
| 3275   | Layout 1             | `452608a55086`  |
| 3267   | Layout 1             | `452608a55086`  |
| 3258   | Layout 1             | `452608a55086`  |
| 3251   | Layout 1             | `452608a55086`  |
| 3242   | Layout 1             | `452608a55086`  |
| 3235   | Layout 1             | `452608a55086`  |
| 3229   | Layout 1             | `452608a55086`  |
| 3212   | Layout 1             | `452608a55086`  |
| 3203   | Layout 1             | `452608a55086`  |
| 3193   | Layout 1             | `452608a55086`  |
| 3186   | Layout 1             | `452608a55086`  |
| 3177   | Layout 1             | `452608a55086`  |
| 3169   | Layout 1             | `452608a55086`  |
| 3158   | Layout 1             | `452608a55086`  |
| 3151   | Layout 1             | `452608a55086`  |
| 3144   | Layout 1             | `452608a55086`  |
| 3133   | Layout 1             | `452608a55086`  |
| 3125   | Layout 1             | `452608a55086`  |
| 3118   | Layout 1             | `452608a55086`  |
| 3111   | Layout 1             | `452608a55086`  |
| 3103   | Layout 1             | `452608a55086`  |
| 3095   | Layout 1             | `452608a55086`  |
| 3086   | Layout 1             | `452608a55086`  |
| 3072   | Layout 1             | `452608a55086`  |
| 3062   | Layout 1             | `452608a55086`  |
| 3052   | Layout 1             | `452608a55086`  |
| 3045   | Layout 1             | `452608a55086`  |
| 3037   | Layout 1             | `452608a55086`  |
| 3030   | Layout 1             | `452608a55086`  |
| 3021   | Layout 1             | `452608a55086`  |
| 3012   | Layout 1             | `452608a55086`  |
| 3002   | Layout 1             | `452608a55086`  |
| 2995   | Layout 1             | `452608a55086`  |
| 2987   | Layout 1             | `452608a55086`  |
| 2978   | Layout 1             | `452608a55086`  |
| 2970   | Layout 1             | `452608a55086`  |
| 2959   | Layout 1             | `452608a55086`  |
| 2951   | Layout 1             | `452608a55086`  |
| 2942   | Layout 1             | `452608a55086`  |
| 2935   | Layout 1             | `452608a55086`  |
| 2932   | Layout 1             | `452608a55086`  |
| 2923   | Layout 1             | `452608a55086`  |
| 2919   | Layout 1             | `452608a55086`  |
| 2907   | Layout 1             | `452608a55086`  |
| 2900   | Layout 1             | `452608a55086`  |
| 2891   | Layout 1             | `452608a55086`  |
| 2882   | Layout 1             | `452608a55086`  |
| 2872   | Layout 1             | `452608a55086`  |
| 2863   | Layout 1             | `452608a55086`  |
| 2855   | Layout 1             | `452608a55086`  |
| 2849   | Layout 1             | `452608a55086`  |
| 2844   | Layout 1             | `452608a55086`  |
| 2834   | Layout 1             | `452608a55086`  |
| 2825   | Layout 1             | `452608a55086`  |
| 2819   | Layout 1             | `452608a55086`  |
| 2811   | Layout 1             | `452608a55086`  |
| 2803   | Layout 1             | `452608a55086`  |
| 2794   | Layout 1             | `452608a55086`  |
| 2783   | Layout 1             | `452608a55086`  |
| 2774   | Layout 1             | `452608a55086`  |
| 2765   | Layout 1             | `452608a55086`  |
| 2756   | Layout 1             | `452608a55086`  |
| 2750   | Layout 1             | `452608a55086`  |
| 2743   | Layout 1             | `452608a55086`  |
| 2736   | Layout 1             | `452608a55086`  |
| 2726   | Layout 1             | `452608a55086`  |
| 2717   | Layout 1             | `452608a55086`  |
| 2709   | Layout 1             | `452608a55086`  |
| 2703   | Layout 1             | `452608a55086`  |
| 2695   | Layout 1             | `452608a55086`  |
| 2684   | Layout 1             | `452608a55086`  |
| 2672   | Layout 1             | `452608a55086`  |
| 2665   | Layout 1             | `452608a55086`  |
| 2657   | Layout 1             | `452608a55086`  |
| 2649   | Layout 1             | `452608a55086`  |
| 2644   | Layout 1             | `452608a55086`  |
| 2637   | Layout 1             | `452608a55086`  |
| 2629   | Layout 1             | `452608a55086`  |
| 2619   | Layout 1             | `452608a55086`  |
| 2612   | Layout 1             | `452608a55086`  |
| 2606   | Layout 1             | `452608a55086`  |
| 2602   | Layout 1             | `452608a55086`  |
| 2601   | Layout 1             | `452608a55086`  |
| 2592   | Layout 1             | `452608a55086`  |
| 2583   | Layout 1             | `452608a55086`  |
| 2575   | Layout 1             | `452608a55086`  |
| 2567   | Layout 1             | `452608a55086`  |
| 2560   | Layout 1             | `452608a55086`  |
| 2553   | Layout 1             | `452608a55086`  |
| 2545   | Layout 1             | `452608a55086`  |
| 2538   | Layout 1             | `452608a55086`  |
| 2529   | Layout 1             | `452608a55086`  |
| 2519   | Layout 1             | `452608a55086`  |
| 2513   | Layout 1             | `452608a55086`  |
| 2510   | Layout 1             | `452608a55086`  |
| 2507   | Layout 1             | `452608a55086`  |
| 2503   | Layout 1             | `452608a55086`  |
| 2498   | Layout 1             | `452608a55086`  |
| 2492   | Layout 1             | `452608a55086`  |
| 2487   | Layout 1             | `452608a55086`  |
| 2480   | Layout 1             | `452608a55086`  |
| 2474   | Layout 1             | `452608a55086`  |
| 2468   | Layout 1             | `452608a55086`  |
| 2460   | Layout 1             | `452608a55086`  |
| 2453   | Layout 1             | `452608a55086`  |
| 2444   | Layout 1             | `452608a55086`  |
| 2438   | Layout 1             | `452608a55086`  |
| 2434   | Layout 1             | `452608a55086`  |
| 2429   | Layout 1             | `452608a55086`  |
| 2421   | Layout 1             | `452608a55086`  |
| 2414   | Layout 1             | `452608a55086`  |
| 2407   | Layout 1             | `452608a55086`  |
| 2401   | Layout 1             | `452608a55086`  |
| 2397   | Layout 1             | `452608a55086`  |
| 2393   | Layout 1             | `452608a55086`  |
| 2384   | Layout 1             | `452608a55086`  |
| 2378   | Layout 1             | `452608a55086`  |
| 2372   | Layout 1             | `452608a55086`  |
| 2358   | Layout 1             | `452608a55086`  |
| 2352   | Layout 1             | `452608a55086`  |
| 2347   | Layout 1             | `452608a55086`  |
| 2343   | Layout 1             | `452608a55086`  |
| 2335   | Layout 1             | `452608a55086`  |
| 2327   | Layout 1             | `452608a55086`  |
| 2324   | Layout 1             | `452608a55086`  |
| 2319   | Layout 1             | `452608a55086`  |
| 2313   | Layout 1             | `452608a55086`  |
| 2308   | Layout 1             | `452608a55086`  |
| 2302   | Layout 1             | `452608a55086`  |
| 2295   | Layout 1             | `452608a55086`  |
| 2290   | Layout 1             | `452608a55086`  |
| 2284   | Layout 1             | `452608a55086`  |
| 2276   | Layout 1             | `452608a55086`  |
| 2269   | Layout 1             | `452608a55086`  |
| 2259   | Layout 1             | `452608a55086`  |
| 2250   | Layout 1             | `452608a55086`  |
| 2243   | Layout 1             | `452608a55086`  |
| 2235   | Layout 1             | `452608a55086`  |
| 2229   | Layout 1             | `452608a55086`  |
| 2224   | Layout 1             | `452608a55086`  |
| 2218   | Layout 1             | `452608a55086`  |
| 2215   | Layout 1             | `452608a55086`  |
| 2207   | Layout 1             | `452608a55086`  |
| 2203   | Layout 1             | `452608a55086`  |
| 2196   | Layout 1             | `452608a55086`  |
| 2192   | Layout 1             | `452608a55086`  |
| 2189   | Layout 1             | `452608a55086`  |
| 2183   | Layout 1             | `452608a55086`  |
| 2179   | Layout 1             | `452608a55086`  |
| 2171   | Layout 1             | `452608a55086`  |
| 2163   | Layout 1             | `452608a55086`  |
| 2156   | Layout 1             | `452608a55086`  |
| 2151   | Layout 1             | `452608a55086`  |
| 2147   | Layout 1             | `452608a55086`  |
| 2142   | Layout 1             | `452608a55086`  |
| 2138   | Layout 1             | `452608a55086`  |
| 2134   | Layout 1             | `452608a55086`  |
| 2130   | Layout 1             | `452608a55086`  |
| 2122   | Layout 1             | `452608a55086`  |
| 2107   | Layout 1             | `452608a55086`  |
| 2098   | Layout 1             | `452608a55086`  |
| 2089   | Layout 1             | `452608a55086`  |
| 2081   | Layout 1             | `452608a55086`  |
| 2073   | Layout 1             | `452608a55086`  |
| 2067   | Layout 1             | `452608a55086`  |
| 2063   | Layout 1             | `452608a55086`  |
| 2059   | Layout 1             | `452608a55086`  |
| 2052   | Layout 1             | `452608a55086`  |
| 2044   | Layout 1             | `452608a55086`  |
| 2039   | Layout 1             | `452608a55086`  |
| 2032   | Layout 1             | `452608a55086`  |
| 2025   | Layout 1             | `452608a55086`  |
| 2011   | Layout 1             | `452608a55086`  |
| 2005   | Layout 1             | `452608a55086`  |
| 2000   | Layout 1             | `452608a55086`  |
| 1996   | Layout 1             | `452608a55086`  |
| 1991   | Layout 1             | `452608a55086`  |
| 1985   | Layout 1             | `452608a55086`  |
| 1980   | Layout 1             | `452608a55086`  |
| 1969   | Layout 1             | `452608a55086`  |
| 1964   | Layout 1             | `452608a55086`  |
| 1958   | Layout 1             | `452608a55086`  |
| 1950   | Layout 1             | `452608a55086`  |
| 1945   | Layout 1             | `452608a55086`  |
| 1937   | Layout 1             | `452608a55086`  |
| 1933   | Layout 1             | `452608a55086`  |
| 1927   | Layout 1             | `452608a55086`  |
| 1921   | Layout 1             | `452608a55086`  |
| 1914   | Layout 1             | `452608a55086`  |
| 1908   | Layout 1             | `452608a55086`  |
| 1897   | Layout 1             | `452608a55086`  |
| 1892   | Layout 1             | `452608a55086`  |
| 1886   | Layout 1             | `452608a55086`  |
| 1881   | Layout 1             | `452608a55086`  |
| 1871   | Layout 1             | `452608a55086`  |
| 1866   | Layout 1             | `452608a55086`  |
| 1862   | Layout 1             | `452608a55086`  |
| 1854   | Layout 1             | `452608a55086`  |
| 1846   | Layout 1             | `452608a55086`  |
| 1838   | Layout 1             | `452608a55086`  |
| 1832   | Layout 1             | `452608a55086`  |
| 1826   | Layout 1             | `452608a55086`  |
| 1822   | Layout 1             | `452608a55086`  |
| 1818   | Layout 1             | `452608a55086`  |
| 1804   | Layout 1             | `452608a55086`  |
| 1794   | Layout 1             | `452608a55086`  |
| 1790   | Layout 1             | `452608a55086`  |
| 1784   | Layout 1             | `452608a55086`  |
| 1774   | Layout 1             | `452608a55086`  |
| 1771   | Layout 1             | `452608a55086`  |
| 1762   | Layout 1             | `452608a55086`  |
| 1759   | Layout 1             | `452608a55086`  |
| 1754   | Layout 1             | `452608a55086`  |
| 1749   | Layout 1             | `452608a55086`  |
| 1743   | Layout 1             | `452608a55086`  |
| 1737   | Layout 1             | `452608a55086`  |
| 1731   | Layout 1             | `452608a55086`  |
| 1725   | Layout 1             | `452608a55086`  |
| 1717   | Layout 1             | `452608a55086`  |
| 1710   | Layout 1             | `452608a55086`  |
| 1704   | Layout 1             | `452608a55086`  |
| 1698   | Layout 1             | `452608a55086`  |
| 1690   | Layout 1             | `452608a55086`  |
| 1685   | Layout 1             | `452608a55086`  |
| 1680   | Layout 1             | `452608a55086`  |
| 1674   | Layout 1             | `452608a55086`  |
| 1668   | Layout 1             | `452608a55086`  |
| 1659   | Layout 1             | `452608a55086`  |
| 1649   | Layout 1             | `452608a55086`  |
| 1642   | Layout 1             | `452608a55086`  |
| 1636   | Layout 1             | `452608a55086`  |
| 1628   | Layout 1             | `452608a55086`  |
| 1622   | Layout 1             | `452608a55086`  |
| 1614   | Layout 1             | `452608a55086`  |
| 1608   | Layout 1             | `452608a55086`  |
| 1602   | Layout 1             | `452608a55086`  |
| 1598   | Layout 1             | `452608a55086`  |
| 1594   | Layout 1             | `452608a55086`  |
| 1590   | Layout 1             | `452608a55086`  |
| 1587   | Layout 1             | `452608a55086`  |
| 1584   | Layout 1             | `452608a55086`  |
| 1579   | Layout 1             | `452608a55086`  |
| 1572   | Layout 1             | `452608a55086`  |
| 1565   | Layout 1             | `452608a55086`  |
| 1559   | Layout 1             | `452608a55086`  |
| 1554   | Layout 1             | `452608a55086`  |
| 1547   | Layout 1             | `452608a55086`  |
| 1537   | Layout 1             | `452608a55086`  |
| 1529   | Layout 1             | `452608a55086`  |
| 1524   | Layout 1             | `452608a55086`  |
| 1519   | Layout 1             | `452608a55086`  |
| 1509   | Layout 1             | `452608a55086`  |
| 1506   | Layout 1             | `452608a55086`  |
| 1504   | Layout 1             | `452608a55086`  |
| 1500   | Layout 1             | `452608a55086`  |
| 1493   | Layout 1             | `452608a55086`  |
| 1489   | Layout 1             | `452608a55086`  |
| 1485   | Layout 1             | `452608a55086`  |
| 1481   | Layout 1             | `452608a55086`  |
| 1474   | Layout 1             | `452608a55086`  |
| 1466   | Layout 1             | `452608a55086`  |
| 1462   | Layout 1             | `452608a55086`  |
| 1459   | Layout 1             | `452608a55086`  |
| 1453   | Layout 1             | `452608a55086`  |
| 1450   | Layout 1             | `452608a55086`  |
| 1445   | Layout 1             | `452608a55086`  |
| 1439   | Layout 1             | `452608a55086`  |
| 1433   | Layout 1             | `452608a55086`  |
| 1430   | Layout 1             | `452608a55086`  |
| 1426   | Layout 1             | `452608a55086`  |
| 1421   | Layout 1             | `452608a55086`  |
| 1417   | Layout 1             | `452608a55086`  |
| 1416   | Layout 1             | `452608a55086`  |
| 1409   | Layout 1             | `452608a55086`  |
| 1405   | Layout 1             | `452608a55086`  |
| 1401   | Layout 1             | `452608a55086`  |
| 1396   | Layout 1             | `452608a55086`  |
| 1391   | Layout 1             | `452608a55086`  |
| 1390   | Layout 1             | `452608a55086`  |
| 1386   | Layout 1             | `452608a55086`  |
| 1381   | Layout 1             | `452608a55086`  |
| 1379   | Layout 1             | `452608a55086`  |
| 1372   | Layout 1             | `452608a55086`  |
| 1366   | Layout 1             | `452608a55086`  |
| 1364   | Layout 1             | `452608a55086`  |
| 1363   | Layout 1             | `452608a55086`  |
| 1360   | Layout 1             | `452608a55086`  |
| 1358   | Layout 1             | `452608a55086`  |
| 1355   | Layout 1             | `452608a55086`  |
| 1351   | Layout 1             | `452608a55086`  |
| 1348   | Layout 1             | `452608a55086`  |
| 1346   | Layout 1             | `452608a55086`  |
| 1341   | Layout 1             | `452608a55086`  |
| 1340   | Layout 1             | `452608a55086`  |
| 1338   | Layout 1             | `452608a55086`  |
| 1335   | Layout 1             | `452608a55086`  |
| 1333   | Layout 1             | `452608a55086`  |
| 1329   | Layout 1             | `452608a55086`  |
| 1327   | Layout 1             | `452608a55086`  |
| 1324   | Layout 1             | `452608a55086`  |
| 1321   | Layout 1             | `452608a55086`  |
| 1319   | Layout 1             | `452608a55086`  |
| 1318   | Layout 1             | `452608a55086`  |
| 1316   | Layout 1             | `452608a55086`  |
| 1313   | Layout 1             | `452608a55086`  |
| 1311   | Layout 1             | `452608a55086`  |
| 1309   | Layout 1             | `452608a55086`  |
| 1304   | Layout 1             | `452608a55086`  |
| 1292   | Layout 1             | `452608a55086`  |
| 1286   | Layout 1             | `452608a55086`  |
| 1280   | Layout 1             | `452608a55086`  |
| 1276   | Layout 1             | `452608a55086`  |
| 1267   | Layout 1             | `452608a55086`  |
| 1261   | Layout 1             | `452608a55086`  |
| 1256   | Layout 1             | `452608a55086`  |
| 1250   | Layout 1             | `452608a55086`  |
| 1246   | Layout 1             | `452608a55086`  |
| 1239   | Layout 1             | `452608a55086`  |
| 1230   | Layout 1             | `452608a55086`  |
| 1226   | Layout 1             | `452608a55086`  |
| 1220   | Layout 1             | `452608a55086`  |
| 1217   | No documented layout | `452608a55086`  |
| 1211   | No documented layout | `452608a55086`  |
| 1210   | No documented layout | `452608a55086`  |
| 1208   | No documented layout | `452608a55086`  |
| 1203   | No file              | `452608a55086`  |
| 1197   | No file              | `452608a55086`  |
| 1194   | No file              | `452608a55086`  |
| 1192   | No file              | `452608a55086`  |
| 1187   | No file              | `452608a55086`  |
| 1183   | No file              | `452608a55086`  |
| 1177   | No file              | `452608a55086`  |
| 1173   | No file              | `452608a55086`  |
| 1167   | No file              | `452608a55086`  |
| 1164   | No file              | `452608a55086`  |
| 1156   | No file              | `452608a55086`  |
| 1149   | No file              | `452608a55086`  |
| 1144   | No file              | `452608a55086`  |
| 1137   | No file              | `452608a55086`  |
| 1132   | No file              | `452608a55086`  |
| 1127   | No file              | `452608a55086`  |
| 1122   | No file              | `452608a55086`  |
| 1118   | No file              | `452608a55086`  |
| 1114   | No file              | `452608a55086`  |
| 1109   | No file              | `452608a55086`  |
| 1102   | No file              | `452608a55086`  |
| 1096   | No file              | `452608a55086`  |
| 1088   | No file              | `452608a55086`  |
| 1081   | No file              | `452608a55086`  |
| 1076   | No file              | `452608a55086`  |
| 1069   | No file              | `452608a55086`  |
| 1064   | No file              | `452608a55086`  |
| 1058   | No file              | `452608a55086`  |
| 1051   | No file              | `452608a55086`  |
| 1044   | No file              | `452608a55086`  |
| 1036   | No file              | `452608a55086`  |
| 1026   | No file              | `452608a55086`  |
| 1016   | No file              | `452608a55086`  |
| 1009   | No file              | `452608a55086`  |
| 1005   | No file              | `452608a55086`  |
| 1000   | No file              | `452608a55086`  |
| 998    | No file              | `452608a55086`  |
| 990    | No file              | `452608a55086`  |
| 979    | No file              | `452608a55086`  |
| 972    | No file              | `452608a55086`  |
| 963    | No file              | `452608a55086`  |
| 955    | No file              | `452608a55086`  |
| 946    | No file              | `452608a55086`  |
| 938    | No file              | `452608a55086`  |
| 927    | No file              | `452608a55086`  |
| 911    | No file              | `452608a55086`  |
| 904    | No file              | `452608a55086`  |
| 899    | No file              | `452608a55086`  |
| 894    | No file              | `452608a55086`  |
| 885    | No file              | `452608a55086`  |
| 879    | No file              | `452608a55086`  |
| 872    | No file              | `452608a55086`  |
| 864    | No file              | `452608a55086`  |
| 855    | No file              | `452608a55086`  |
| 853    | No file              | `452608a55086`  |
| 845    | No file              | `452608a55086`  |
| 837    | No file              | `452608a55086`  |
| 829    | No file              | `452608a55086`  |
| 822    | No file              | `452608a55086`  |
| 814    | No file              | `452608a55086`  |
| 805    | No file              | `452608a55086`  |
| 794    | No file              | `452608a55086`  |
| 787    | No file              | `452608a55086`  |
| 780    | No file              | `452608a55086`  |
| 771    | No file              | `452608a55086`  |
| 760    | No file              | `452608a55086`  |
| 748    | No file              | `452608a55086`  |
| 741    | No file              | `452608a55086`  |
| 736    | No file              | `452608a55086`  |
| 731    | No file              | `452608a55086`  |
| 723    | No file              | `452608a55086`  |
| 711    | No file              | `452608a55086`  |
| 707    | No file              | `452608a55086`  |
| 697    | No file              | `452608a55086`  |
| 689    | No file              | `452608a55086`  |
| 683    | No file              | `452608a55086`  |
| 678    | No file              | `452608a55086`  |
| 670    | No file              | `452608a55086`  |
| 661    | No file              | `452608a55086`  |
| 656    | No file              | `452608a55086`  |
| 652    | No file              | `452608a55086`  |
| 643    | No file              | `452608a55086`  |
| 637    | No file              | `452608a55086`  |
| 630    | No file              | `452608a55086`  |
| 627    | No file              | `452608a55086`  |
| 621    | No file              | `452608a55086`  |
| 617    | No file              | `452608a55086`  |
| 615    | No file              | `452608a55086`  |
| 606    | No file              | `452608a55086`  |
| 599    | No file              | `452608a55086`  |
| 592    | No file              | `452608a55086`  |
| 586    | No file              | `452608a55086`  |
| 577    | No file              | `452608a55086`  |
| 569    | No file              | `452608a55086`  |
| 561    | No file              | `452608a55086`  |
| 554    | No file              | `452608a55086`  |
| 542    | No file              | `452608a55086`  |
| 532    | No file              | `452608a55086`  |
| 531    | No file              | `452608a55086`  |
| 526    | No file              | `452608a55086`  |
| 521    | No file              | `452608a55086`  |
| 517    | No file              | `452608a55086`  |
| 510    | No file              | `452608a55086`  |
| 508    | No file              | `452608a55086`  |
| 504    | No file              | `452608a55086`  |
| 497    | No file              | `452608a55086`  |
| 491    | No file              | `452608a55086`  |
| 485    | No file              | `452608a55086`  |
| 478    | No file              | `452608a55086`  |
| 472    | No file              | `452608a55086`  |
| 466    | No file              | `452608a55086`  |
| 457    | No file              | `452608a55086`  |
| 452    | No file              | `452608a55086`  |
| 449    | No file              | `452608a55086`  |
| 435    | No file              | `452608a55086`  |

<!-- versions:end -->

## Companion Files

None to read the table. Names and roles in the user's language come from LOC type `6` (see Purpose). The Spawn Regions and Spawns columns come from [`regionclientdata_en_.xml`](../other/regionclientdata_xml.md).

All multi-byte values are little-endian unless noted otherwise.

## Layout 2

Client 3561 widened `character_id` to a u32. Row counts in the notes are from
client 3561 unless they name another.

### File Layout

Top-level PABR block with a fixed-width record table followed by an inline string table.

| Offset              | Type              | Field              | Notes                                                                  |
| ------------------- | ----------------- | ------------------ | ---------------------------------------------------------------------- |
| `+0x00`             | char[4]           | magic              | ASCII `PABR`                                                           |
| `+0x04`             | u32               | count              | Number of NPC records, `2239` on client 3561 and `1427` on client 1784 |
| `+0x08`             | NPC Record[count] | records            | See NPC Record                                                         |
| `records+0x00`      | String Table      | string_table       | Counted string table referenced by records                             |
| `string_table+0x00` | u32               | string_pool_offset | Equals `0x08 + count * 35`                                             |
| `string_table+0x04` | u32               | zero               | Always 0                                                               |

The last two fields are the 8-byte trailer. This is the same `[string table][u32 rows_end][u32 0]` tail that `playercharacterstatic.bss` and `characterstaticoffset.dbss` carry after their rows.

### NPC Record (35 bytes)

| Offset  | Type | Field               | Notes |
| ------- | ---- | ------------------- | ----- |
| `+0x00` | u32  | character_id        | Character-template key, in `characterstatic.dbss` on every row; all 2,238 have a LOC type `6` name on client 3458, see Notes |
| `+0x04` | u16  | dialog_index        | The NPC's first dialog: `dialog_index << 16 \| character_id` is its `base_dialog.dbss` key. `1` on 2,074 rows, up to `151`. See Dialog Index |
| `+0x06` | u32  | kind                | Primary `SpawnType` role; 23 observed values in the range 1-40 |
| `+0x0A` | u32  | script_ref          | String-pool index of the action script; `getknowledge(...)` on 2,163 rows (one spelled `getKnowledge`), the empty string on 76 |
| `+0x0E` | u32  | lease_item_id       | Usually 0; on 58 rows the item key (LOC type `0`) of the `[CP]` item the NPC leases, see Notes |
| `+0x12` | u16  | lease_cost          | Usually 0; the lease cost in contribution points on the same 58 rows as `lease_item_id` |
| `+0x14` | u16  | territory_key       | `territoryinfo.bss` key whose contribution points the lease uses: `0` on the 58 rows with a `lease_item_id`, `0xFFFF` (none) on every other. See Field Names |
| `+0x16` | u8   | has_lease_condition | `1` when the NPC's lease dialog option has a condition script (32 of the 58 lease rows), see Notes |
| `+0x17` | u32  | name_ref            | String-pool index for the Korean display name |
| `+0x1B` | u32  | role_ref            | String-pool index for Korean role/title text; points at the empty string when absent |
| `+0x1F` | u32  | text_no             | Row number of the NPC's texts in `Head_LanguageData` (LOC type 6), `0` for none. `0` on every row |

`script_ref`, `name_ref`, and `role_ref` are unaligned u32 values inside the row. bdo-data-extractor ([iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor)) reads the same references as aligned u32s at `+0x14` and `+0x18` shifted right by 8 (`packedNameRef`, `packedTitleRef`); both readings give the same index on every row, because the byte after each unaligned reference is always 0. `name_ref` is usually `script_ref + 1` (2045 rows).

The `script_ref` string equals the `characterstatic.dbss` action script of the same character on all 2237 rows.

### String Table (variable: 4 bytes + strings)

The string table begins immediately after the fixed record table, at
`string_pool_offset = 0x08 + count * 33`. Observed `string_pool_offset` is
`0x12065` (older extraction: `0x117A1`).

| Offset  | Type               | Field        | Notes                           |
| ------- | ------------------ | ------------ | ------------------------------- |
| `+0x00` | u32                | string_count | Observed: 4746                  |
| `+0x04` | pstr[string_count] | strings      | Counted entries, indexed from 0 |

Every `pstr` entry has a one-byte encoding flag `is_wide` (`1` for UTF-16LE,
`0` for UTF-8) and a u32 byte length, then the payload. There is no
terminator: the next entry starts right after the payload, and the last one
ends exactly at the trailer.

An earlier version of this doc read the flag as an optional marker and the
next entry's `0` flag as a terminator; both readings split the pool the same
way. `exploration.bss` uses the same entry layout, and the parser shares one
reader for both (`handlers/_common/pabr_strings.py`).

Observed pool contents: 2636 UTF-8 strings and 2110 UTF-16LE strings. The pool is not purely 8-bit: every script entry is UTF-16LE. One entry is the empty string (index 34 in the current file, index 0 in the older extraction); absent scripts and roles point at it.

## Layout 1

`character_id` is a u16.

### NPC Record (33 bytes)

| Offset  | Type | Field               | Notes |
| ------- | ---- | ------------------- | ----- |
| `+0x00` | u16  | character_id        |       |
| `+0x02` | u16  | dialog_index        |       |
| `+0x04` | u32  | kind                |       |
| `+0x08` | u32  | script_ref          |       |
| `+0x0C` | u32  | lease_item_id       |       |
| `+0x10` | u16  | lease_cost          |       |
| `+0x12` | u16  | territory_key       |       |
| `+0x14` | u8   | has_lease_condition |       |
| `+0x15` | u32  | name_ref            |       |
| `+0x19` | u32  | role_ref            |       |
| `+0x1D` | u32  | text_no             |       |

## `kind` Values

`kind` is a `CppEnums.SpawnType` value, the same enum as the 46 role flags in `characterspawntype.dbss`. For all 2237 rows, the `characterspawntype.dbss` flag at index `kind` is set for the same character, so `kind` picks one primary role from that character's flags. Most common values:

| Value | Rows | SpawnType       | Typical role text              |
| ----- | ---- | --------------- | ------------------------------ |
| 4     | 1197 | `ImportantNpc`  | `<탐험 거점 관리>`, `<물물교환원>`, empty |
| 3     | 226  | `ShopMerchant`  | `<창고지기>`, `<약초상인>`             |
| 5     | 121  | `TradeMerchant` | `<무역 관리>`                      |
| 2     | 105  | `ItemRepairer`  | `<대장장이>`, `<무기상인>`             |
| 16    | 97   | `Potion`        | `<잡화상인>`                       |
| 7     | 87   | `Stable`        | `<마구간지기>`                      |
| 20    | 55   | `Collect`       | `<재료상인>`                       |
| 1     | 46   | `SkillTrainer`  | `<기술교관>`                       |
| 8     | 38   | `Wharf`         | `<나루터지기>`                      |
| 25    | 22   | `ItemMarket`    | `<거래소장>`                       |

## Dialog Index

The client builds this table from its own
[`regionclientdata_<code>_.xml`](../other/regionclientdata_xml.md) (checked in
the game code of client 1784): a `<SpawnInfo>` element gives a character `key`
and a `dialogIndex`, and an NPC with several elements takes the first one's.
`dialog_index` equals that value in `regionclientdata_en_.xml` on all 1,427
rows of client 1784 and all 2,239 of clients 3483 and 3561.

`dialog_index << 16 | character_id` is a key of `base_dialog.dbss` on 1,426 of
the 1,427 rows on client 1784 and on 2,219 of the 2,239 on client 3561, where
the 20 others hold `0` (mostly The Magnus entrances). 145 rows of client 3561
have an index above `1`, in numbered runs on the newer NPC groups: the Edania
town NPCs `47742` to `47770` hold `5` to `33` and the Olvia Academy staff
`62480` to `62502` hold `10` to `27`. Those are dialog numbers, so they follow
neither the Knowledge window nor the map search.

## Field Names

The client's NPC navigation script reads these fields on client 1784
([`panel_personalicon_npcnavigation.luac`](../lua/panel_personalicon_npcnavigation_luac.md)):
`dialog_index` through `npcData:getDialogIndex()`, `kind` through
`getNpcSpawnType`, `lease_item_id` through `getNpcItemKey`, `lease_cost`
through `getNpcNeedPoint`, `has_lease_condition` through
`isNeedAdditionalCondition` and `territory_key` through
`getNpcTerritoryKey`. The script passes the territory key to
`ToClient_getExplorePointByTerritoryRaw` and compares the points left there
with the lease cost.

## Notes

- The record table size is exactly `count * 33` bytes; fixed records end at `0x12065` (`0x12086` in the 2026-09-27 client), and the string table parses exactly up to the 8-byte trailer.
- `script_ref` points to a `getknowledge(<id>);` UTF-16LE string for 2161 of 2237 records.
- `name_ref` and `role_ref` point to Korean UTF-8 strings in the same pool. Role strings are often bracketed labels such as `<과일상인>` or `<거점관리인>`. LOC type `6` `str_id4=1` holds the same role in the user's language on all 1998 rows with a role (`<과일상인>` is `<Fruit Vendor>`), and `<null>` on the 240 rows whose `role_ref` is empty (client 3458).
- Every row's character has `npc_kind` `2` (NPC) in `characterstatic.dbss`.
- `lease_item_id` is the `[CP]` item the NPC leases for contribution points. In client 3458 every one of the 58 values resolves through LOC type `0` to a `[CP]` item: `3001` [CP] Container on the Storage Keepers (and Basquean Ljurik, Bank of Hope), `58008` to `58012` the [CP] fences on Material Vendors, node managers and Old Moon Managers, `16142` [CP] Practice Matchlock, `16143` [CP] Flute, and single items such as `23004` [CP] Kaia Longsword on Kanobas, `693901` [CP] Leight's Hoe on Norma Leight and `45601` / `45602` the Licensed / Acknowledged Adventurer's Seal. `lease_cost` is the same for every NPC with the same item: Container `10`, Strong Fence `10`, Plain Fence `6`, Small Fence `3`, Practice Matchlock `2`, Flute `1`, the Kaia and Nesser gear and Leight's Hoe `50`, Licensed Seal `20`, Acknowledged Seal `60`. Checked in game (2026-09-28): Delorence (`47008`, `3001` / `10`) is a Storage Keeper who leases a [CP] Container for 10 CP.
- The lease itself is an NPC dialog option in `detail_dialog.dbss` (records keyed `1 << 16 | character_id`). Each option stores a condition script, a title such as `[대여] 작은 울타리` ("[Lease] Small Fence"), the dialog text and the action `buyItemByPoint(item, 0, 1, 5, cost)`. `lease_item_id` and `lease_cost` repeat the item and cost of the NPC's first lease option: the item matches on all 58 rows and the cost on 57. Merio (`43501`) is the exception, `2` here and `1` in his dialog; in game his Matchlock lease costs 2 (checked 2026-09-28), the same as the other Matchlock NPCs, so the charged cost follows `lease_cost` and the dialog's `1` is stale. NPCs with several lease options keep only the first here (Kanobas `23004` of his 25 Kaia weapons, Basquean Ljurik the Container and not the Excellent Adventurer's Seal `45603` at 100 CP), and Wale (`40605`) has a Small Fence lease in his dialog but no lease item here.
- `has_lease_condition` is `1` exactly when that option has a condition script, on all 58 lease rows (client 3458). The Containers, Flutes and Matchlocks check that you do not own one yet (`!getitemcount(3001,0)>0;`), the Kaia and Nesser gear add a level, quest and class check, and the fences of Martina Finto (`40024`) and Mercianne Moretti (`41085`) are quest-gated: Martina's reads `!iscontentsgroupopen(0,4017);<or>iscontentsgroupopen(0,4017);!clearquest(21125,64);<or>iscontentsgroupopen(0,4017);clearquest(21125,64);clearquest(21125,74);`, which item databases show as "Not finished quest: Tracking Giath, or finished Tracking Giath and Sands of Time". The fence NPCs with `0` (Zaaira `40002` and the others) have an empty condition.
- Every character has a LOC type `6` name in client 3458. Older clients missed 39 (`47623`, `47753`, `47772` to `47807` and `61267`); the handler shows the Korean `name_ref` for such a row.

## Open Questions

### How does the client choose `kind` among several role flags?

`kind` is always one of the character's `characterspawntype.dbss` flags, but characters often have several (for example `Stable` and `Mating`). Whether `kind` drives the map icon, the NPC list filter or something else is not confirmed.
