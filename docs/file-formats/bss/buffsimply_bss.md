# `buffsimply.bss` Format

## Purpose

A compact copy of [`buff.dbss`](../dbss/buff_dbss.md): one fixed row per buff (32 bytes, 30 before client 3464)
with the buff ID, the icon path and `effect_name` as indices into a shared
string table, `is_shown`, `is_debuff`, `remove_on_dead` and the equipment the
buff needs. It holds no name, parameters,
duration or description, so it covers what the buff bar needs to draw a buff
and nothing about its effect.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes     | Records         | Row bytes |
| ------ | -------------- | ---------------- | --------- | --------------- | --------- |
| 2      | 3464 and later | `buffsimply.bss` | 1,494,246 | 44,806 Buff Row | 32        |
| 1      | 1311 to 3458   | `buffsimply.bss` | 1,398,407 | 44,645 Buff Row | 30        |

| Layout | File             | Known                | Unknown    |
| ------ | ---------------- | -------------------- | ---------- |
| 2      | `buffsimply.bss` | 1,494,246 B (100.0%) | 0 B (0.0%) |
| 1      | `buffsimply.bss` | 1,398,407 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `bdb069291968`  |
| 3561   | Layout 2 | `bdb069291968`  |
| 3537   | Layout 2 | `bdb069291968`  |
| 3483   | Layout 2 | `bdb069291968`  |
| 3482   | Layout 2 | `bdb069291968`  |
| 3474   | Layout 2 | `bdb069291968`  |
| 3473   | Layout 2 | `bdb069291968`  |
| 3464   | Layout 2 | `bdb069291968`  |
| 3458   | Layout 1 | `bdb069291968`  |
| 3454   | Layout 1 | `bdb069291968`  |
| 3444   | Layout 1 | `bdb069291968`  |
| 3435   | Layout 1 | `bdb069291968`  |
| 3426   | Layout 1 | `bdb069291968`  |
| 3418   | Layout 1 | `bdb069291968`  |
| 3412   | Layout 1 | `bdb069291968`  |
| 3402   | Layout 1 | `bdb069291968`  |
| 3396   | Layout 1 | `bdb069291968`  |
| 3387   | Layout 1 | `bdb069291968`  |
| 3381   | Layout 1 | `bdb069291968`  |
| 3373   | Layout 1 | `bdb069291968`  |
| 3364   | Layout 1 | `bdb069291968`  |
| 3356   | Layout 1 | `bdb069291968`  |
| 3349   | Layout 1 | `bdb069291968`  |
| 3342   | Layout 1 | `bdb069291968`  |
| 3335   | Layout 1 | `bdb069291968`  |
| 3326   | Layout 1 | `bdb069291968`  |
| 3321   | Layout 1 | `bdb069291968`  |
| 3314   | Layout 1 | `bdb069291968`  |
| 3303   | Layout 1 | `bdb069291968`  |
| 3302   | Layout 1 | `bdb069291968`  |
| 3293   | Layout 1 | `bdb069291968`  |
| 3283   | Layout 1 | `bdb069291968`  |
| 3275   | Layout 1 | `bdb069291968`  |
| 3267   | Layout 1 | `bdb069291968`  |
| 3258   | Layout 1 | `bdb069291968`  |
| 3251   | Layout 1 | `bdb069291968`  |
| 3242   | Layout 1 | `bdb069291968`  |
| 3235   | Layout 1 | `bdb069291968`  |
| 3229   | Layout 1 | `bdb069291968`  |
| 3212   | Layout 1 | `bdb069291968`  |
| 3203   | Layout 1 | `bdb069291968`  |
| 3193   | Layout 1 | `bdb069291968`  |
| 3186   | Layout 1 | `bdb069291968`  |
| 3177   | Layout 1 | `bdb069291968`  |
| 3169   | Layout 1 | `bdb069291968`  |
| 3158   | Layout 1 | `bdb069291968`  |
| 3151   | Layout 1 | `bdb069291968`  |
| 3144   | Layout 1 | `bdb069291968`  |
| 3133   | Layout 1 | `bdb069291968`  |
| 3125   | Layout 1 | `bdb069291968`  |
| 3118   | Layout 1 | `bdb069291968`  |
| 3111   | Layout 1 | `bdb069291968`  |
| 3103   | Layout 1 | `bdb069291968`  |
| 3095   | Layout 1 | `bdb069291968`  |
| 3086   | Layout 1 | `bdb069291968`  |
| 3072   | Layout 1 | `bdb069291968`  |
| 3062   | Layout 1 | `bdb069291968`  |
| 3052   | Layout 1 | `bdb069291968`  |
| 3045   | Layout 1 | `bdb069291968`  |
| 3037   | Layout 1 | `bdb069291968`  |
| 3030   | Layout 1 | `bdb069291968`  |
| 3021   | Layout 1 | `bdb069291968`  |
| 3012   | Layout 1 | `bdb069291968`  |
| 3002   | Layout 1 | `bdb069291968`  |
| 2995   | Layout 1 | `bdb069291968`  |
| 2987   | Layout 1 | `bdb069291968`  |
| 2978   | Layout 1 | `bdb069291968`  |
| 2970   | Layout 1 | `bdb069291968`  |
| 2959   | Layout 1 | `bdb069291968`  |
| 2951   | Layout 1 | `bdb069291968`  |
| 2942   | Layout 1 | `bdb069291968`  |
| 2935   | Layout 1 | `bdb069291968`  |
| 2932   | Layout 1 | `bdb069291968`  |
| 2923   | Layout 1 | `bdb069291968`  |
| 2919   | Layout 1 | `bdb069291968`  |
| 2907   | Layout 1 | `bdb069291968`  |
| 2900   | Layout 1 | `bdb069291968`  |
| 2891   | Layout 1 | `bdb069291968`  |
| 2882   | Layout 1 | `bdb069291968`  |
| 2872   | Layout 1 | `bdb069291968`  |
| 2863   | Layout 1 | `bdb069291968`  |
| 2855   | Layout 1 | `bdb069291968`  |
| 2849   | Layout 1 | `bdb069291968`  |
| 2844   | Layout 1 | `bdb069291968`  |
| 2834   | Layout 1 | `bdb069291968`  |
| 2825   | Layout 1 | `bdb069291968`  |
| 2819   | Layout 1 | `bdb069291968`  |
| 2811   | Layout 1 | `bdb069291968`  |
| 2803   | Layout 1 | `bdb069291968`  |
| 2794   | Layout 1 | `bdb069291968`  |
| 2783   | Layout 1 | `bdb069291968`  |
| 2774   | Layout 1 | `bdb069291968`  |
| 2765   | Layout 1 | `bdb069291968`  |
| 2756   | Layout 1 | `bdb069291968`  |
| 2750   | Layout 1 | `bdb069291968`  |
| 2743   | Layout 1 | `bdb069291968`  |
| 2736   | Layout 1 | `bdb069291968`  |
| 2726   | Layout 1 | `bdb069291968`  |
| 2717   | Layout 1 | `bdb069291968`  |
| 2709   | Layout 1 | `bdb069291968`  |
| 2703   | Layout 1 | `bdb069291968`  |
| 2695   | Layout 1 | `bdb069291968`  |
| 2684   | Layout 1 | `bdb069291968`  |
| 2672   | Layout 1 | `bdb069291968`  |
| 2665   | Layout 1 | `bdb069291968`  |
| 2657   | Layout 1 | `bdb069291968`  |
| 2649   | Layout 1 | `bdb069291968`  |
| 2644   | Layout 1 | `bdb069291968`  |
| 2637   | Layout 1 | `bdb069291968`  |
| 2629   | Layout 1 | `bdb069291968`  |
| 2619   | Layout 1 | `bdb069291968`  |
| 2612   | Layout 1 | `bdb069291968`  |
| 2606   | Layout 1 | `bdb069291968`  |
| 2602   | Layout 1 | `bdb069291968`  |
| 2601   | Layout 1 | `bdb069291968`  |
| 2592   | Layout 1 | `bdb069291968`  |
| 2583   | Layout 1 | `bdb069291968`  |
| 2575   | Layout 1 | `bdb069291968`  |
| 2567   | Layout 1 | `bdb069291968`  |
| 2560   | Layout 1 | `bdb069291968`  |
| 2553   | Layout 1 | `bdb069291968`  |
| 2545   | Layout 1 | `bdb069291968`  |
| 2538   | Layout 1 | `bdb069291968`  |
| 2529   | Layout 1 | `bdb069291968`  |
| 2519   | Layout 1 | `bdb069291968`  |
| 2513   | Layout 1 | `bdb069291968`  |
| 2510   | Layout 1 | `bdb069291968`  |
| 2507   | Layout 1 | `bdb069291968`  |
| 2503   | Layout 1 | `bdb069291968`  |
| 2498   | Layout 1 | `bdb069291968`  |
| 2492   | Layout 1 | `bdb069291968`  |
| 2487   | Layout 1 | `bdb069291968`  |
| 2480   | Layout 1 | `bdb069291968`  |
| 2474   | Layout 1 | `bdb069291968`  |
| 2468   | Layout 1 | `bdb069291968`  |
| 2460   | Layout 1 | `bdb069291968`  |
| 2453   | Layout 1 | `bdb069291968`  |
| 2444   | Layout 1 | `bdb069291968`  |
| 2438   | Layout 1 | `bdb069291968`  |
| 2434   | Layout 1 | `bdb069291968`  |
| 2429   | Layout 1 | `bdb069291968`  |
| 2421   | Layout 1 | `bdb069291968`  |
| 2414   | Layout 1 | `bdb069291968`  |
| 2407   | Layout 1 | `bdb069291968`  |
| 2401   | Layout 1 | `bdb069291968`  |
| 2397   | Layout 1 | `bdb069291968`  |
| 2393   | Layout 1 | `bdb069291968`  |
| 2384   | Layout 1 | `bdb069291968`  |
| 2378   | Layout 1 | `bdb069291968`  |
| 2372   | Layout 1 | `bdb069291968`  |
| 2358   | Layout 1 | `bdb069291968`  |
| 2352   | Layout 1 | `bdb069291968`  |
| 2347   | Layout 1 | `bdb069291968`  |
| 2343   | Layout 1 | `bdb069291968`  |
| 2335   | Layout 1 | `bdb069291968`  |
| 2327   | Layout 1 | `bdb069291968`  |
| 2324   | Layout 1 | `bdb069291968`  |
| 2319   | Layout 1 | `bdb069291968`  |
| 2313   | Layout 1 | `bdb069291968`  |
| 2308   | Layout 1 | `bdb069291968`  |
| 2302   | Layout 1 | `bdb069291968`  |
| 2295   | Layout 1 | `bdb069291968`  |
| 2290   | Layout 1 | `bdb069291968`  |
| 2284   | Layout 1 | `bdb069291968`  |
| 2276   | Layout 1 | `bdb069291968`  |
| 2269   | Layout 1 | `bdb069291968`  |
| 2259   | Layout 1 | `bdb069291968`  |
| 2250   | Layout 1 | `bdb069291968`  |
| 2243   | Layout 1 | `bdb069291968`  |
| 2235   | Layout 1 | `bdb069291968`  |
| 2229   | Layout 1 | `bdb069291968`  |
| 2224   | Layout 1 | `bdb069291968`  |
| 2218   | Layout 1 | `bdb069291968`  |
| 2215   | Layout 1 | `bdb069291968`  |
| 2207   | Layout 1 | `bdb069291968`  |
| 2203   | Layout 1 | `bdb069291968`  |
| 2196   | Layout 1 | `bdb069291968`  |
| 2192   | Layout 1 | `bdb069291968`  |
| 2189   | Layout 1 | `bdb069291968`  |
| 2183   | Layout 1 | `bdb069291968`  |
| 2179   | Layout 1 | `bdb069291968`  |
| 2171   | Layout 1 | `bdb069291968`  |
| 2163   | Layout 1 | `bdb069291968`  |
| 2156   | Layout 1 | `bdb069291968`  |
| 2151   | Layout 1 | `bdb069291968`  |
| 2147   | Layout 1 | `bdb069291968`  |
| 2142   | Layout 1 | `bdb069291968`  |
| 2138   | Layout 1 | `bdb069291968`  |
| 2134   | Layout 1 | `bdb069291968`  |
| 2130   | Layout 1 | `bdb069291968`  |
| 2122   | Layout 1 | `bdb069291968`  |
| 2107   | Layout 1 | `bdb069291968`  |
| 2098   | Layout 1 | `bdb069291968`  |
| 2089   | Layout 1 | `bdb069291968`  |
| 2081   | Layout 1 | `bdb069291968`  |
| 2073   | Layout 1 | `bdb069291968`  |
| 2067   | Layout 1 | `bdb069291968`  |
| 2063   | Layout 1 | `bdb069291968`  |
| 2059   | Layout 1 | `bdb069291968`  |
| 2052   | Layout 1 | `bdb069291968`  |
| 2044   | Layout 1 | `bdb069291968`  |
| 2039   | Layout 1 | `bdb069291968`  |
| 2032   | Layout 1 | `bdb069291968`  |
| 2025   | Layout 1 | `bdb069291968`  |
| 2011   | Layout 1 | `bdb069291968`  |
| 2005   | Layout 1 | `bdb069291968`  |
| 2000   | Layout 1 | `bdb069291968`  |
| 1996   | Layout 1 | `bdb069291968`  |
| 1991   | Layout 1 | `bdb069291968`  |
| 1985   | Layout 1 | `bdb069291968`  |
| 1980   | Layout 1 | `bdb069291968`  |
| 1969   | Layout 1 | `bdb069291968`  |
| 1964   | Layout 1 | `bdb069291968`  |
| 1958   | Layout 1 | `bdb069291968`  |
| 1950   | Layout 1 | `bdb069291968`  |
| 1945   | Layout 1 | `bdb069291968`  |
| 1937   | Layout 1 | `bdb069291968`  |
| 1933   | Layout 1 | `bdb069291968`  |
| 1927   | Layout 1 | `bdb069291968`  |
| 1921   | Layout 1 | `bdb069291968`  |
| 1914   | Layout 1 | `bdb069291968`  |
| 1908   | Layout 1 | `bdb069291968`  |
| 1897   | Layout 1 | `bdb069291968`  |
| 1892   | Layout 1 | `bdb069291968`  |
| 1886   | Layout 1 | `bdb069291968`  |
| 1881   | Layout 1 | `bdb069291968`  |
| 1871   | Layout 1 | `bdb069291968`  |
| 1866   | Layout 1 | `bdb069291968`  |
| 1862   | Layout 1 | `bdb069291968`  |
| 1854   | Layout 1 | `bdb069291968`  |
| 1846   | Layout 1 | `bdb069291968`  |
| 1838   | Layout 1 | `bdb069291968`  |
| 1832   | Layout 1 | `bdb069291968`  |
| 1826   | Layout 1 | `bdb069291968`  |
| 1822   | Layout 1 | `bdb069291968`  |
| 1818   | Layout 1 | `bdb069291968`  |
| 1804   | Layout 1 | `bdb069291968`  |
| 1794   | Layout 1 | `bdb069291968`  |
| 1790   | Layout 1 | `bdb069291968`  |
| 1784   | Layout 1 | `bdb069291968`  |
| 1774   | Layout 1 | `bdb069291968`  |
| 1771   | Layout 1 | `bdb069291968`  |
| 1762   | Layout 1 | `bdb069291968`  |
| 1759   | Layout 1 | `bdb069291968`  |
| 1754   | Layout 1 | `bdb069291968`  |
| 1749   | Layout 1 | `bdb069291968`  |
| 1743   | Layout 1 | `bdb069291968`  |
| 1737   | Layout 1 | `bdb069291968`  |
| 1731   | Layout 1 | `bdb069291968`  |
| 1725   | Layout 1 | `bdb069291968`  |
| 1717   | Layout 1 | `bdb069291968`  |
| 1710   | Layout 1 | `bdb069291968`  |
| 1704   | Layout 1 | `bdb069291968`  |
| 1698   | Layout 1 | `bdb069291968`  |
| 1690   | Layout 1 | `bdb069291968`  |
| 1685   | Layout 1 | `bdb069291968`  |
| 1680   | Layout 1 | `bdb069291968`  |
| 1674   | Layout 1 | `bdb069291968`  |
| 1668   | Layout 1 | `bdb069291968`  |
| 1659   | Layout 1 | `bdb069291968`  |
| 1649   | Layout 1 | `bdb069291968`  |
| 1642   | Layout 1 | `bdb069291968`  |
| 1636   | Layout 1 | `bdb069291968`  |
| 1628   | Layout 1 | `bdb069291968`  |
| 1622   | Layout 1 | `bdb069291968`  |
| 1614   | Layout 1 | `bdb069291968`  |
| 1608   | Layout 1 | `bdb069291968`  |
| 1602   | Layout 1 | `bdb069291968`  |
| 1598   | Layout 1 | `bdb069291968`  |
| 1594   | Layout 1 | `bdb069291968`  |
| 1590   | Layout 1 | `bdb069291968`  |
| 1587   | Layout 1 | `bdb069291968`  |
| 1584   | Layout 1 | `bdb069291968`  |
| 1579   | Layout 1 | `bdb069291968`  |
| 1572   | Layout 1 | `bdb069291968`  |
| 1565   | Layout 1 | `bdb069291968`  |
| 1559   | Layout 1 | `bdb069291968`  |
| 1554   | Layout 1 | `bdb069291968`  |
| 1547   | Layout 1 | `bdb069291968`  |
| 1537   | Layout 1 | `bdb069291968`  |
| 1529   | Layout 1 | `bdb069291968`  |
| 1524   | Layout 1 | `bdb069291968`  |
| 1519   | Layout 1 | `bdb069291968`  |
| 1509   | Layout 1 | `bdb069291968`  |
| 1506   | Layout 1 | `bdb069291968`  |
| 1504   | Layout 1 | `bdb069291968`  |
| 1500   | Layout 1 | `bdb069291968`  |
| 1493   | Layout 1 | `bdb069291968`  |
| 1489   | Layout 1 | `bdb069291968`  |
| 1485   | Layout 1 | `bdb069291968`  |
| 1481   | Layout 1 | `bdb069291968`  |
| 1474   | Layout 1 | `bdb069291968`  |
| 1466   | Layout 1 | `bdb069291968`  |
| 1462   | Layout 1 | `bdb069291968`  |
| 1459   | Layout 1 | `bdb069291968`  |
| 1453   | Layout 1 | `bdb069291968`  |
| 1450   | Layout 1 | `bdb069291968`  |
| 1445   | Layout 1 | `bdb069291968`  |
| 1439   | Layout 1 | `bdb069291968`  |
| 1433   | Layout 1 | `bdb069291968`  |
| 1430   | Layout 1 | `bdb069291968`  |
| 1426   | Layout 1 | `bdb069291968`  |
| 1421   | Layout 1 | `bdb069291968`  |
| 1417   | Layout 1 | `bdb069291968`  |
| 1416   | Layout 1 | `bdb069291968`  |
| 1409   | Layout 1 | `bdb069291968`  |
| 1405   | Layout 1 | `bdb069291968`  |
| 1401   | Layout 1 | `bdb069291968`  |
| 1396   | Layout 1 | `bdb069291968`  |
| 1391   | Layout 1 | `bdb069291968`  |
| 1390   | Layout 1 | `bdb069291968`  |
| 1386   | Layout 1 | `bdb069291968`  |
| 1381   | Layout 1 | `bdb069291968`  |
| 1379   | Layout 1 | `bdb069291968`  |
| 1372   | Layout 1 | `bdb069291968`  |
| 1366   | Layout 1 | `bdb069291968`  |
| 1364   | Layout 1 | `bdb069291968`  |
| 1363   | Layout 1 | `bdb069291968`  |
| 1360   | Layout 1 | `bdb069291968`  |
| 1358   | Layout 1 | `bdb069291968`  |
| 1355   | Layout 1 | `bdb069291968`  |
| 1351   | Layout 1 | `bdb069291968`  |
| 1348   | Layout 1 | `bdb069291968`  |
| 1346   | Layout 1 | `bdb069291968`  |
| 1341   | Layout 1 | `bdb069291968`  |
| 1340   | Layout 1 | `bdb069291968`  |
| 1338   | Layout 1 | `bdb069291968`  |
| 1335   | Layout 1 | `bdb069291968`  |
| 1333   | Layout 1 | `bdb069291968`  |
| 1329   | Layout 1 | `bdb069291968`  |
| 1327   | Layout 1 | `bdb069291968`  |
| 1324   | Layout 1 | `bdb069291968`  |
| 1321   | Layout 1 | `bdb069291968`  |
| 1319   | Layout 1 | `bdb069291968`  |
| 1318   | Layout 1 | `bdb069291968`  |
| 1316   | Layout 1 | `bdb069291968`  |
| 1313   | Layout 1 | `bdb069291968`  |
| 1311   | Layout 1 | `bdb069291968`  |
| 1309   | No file  | `bdb069291968`  |
| 1304   | No file  | `bdb069291968`  |
| 1292   | No file  | `bdb069291968`  |
| 1286   | No file  | `bdb069291968`  |
| 1280   | No file  | `bdb069291968`  |
| 1276   | No file  | `bdb069291968`  |
| 1267   | No file  | `bdb069291968`  |
| 1261   | No file  | `bdb069291968`  |
| 1256   | No file  | `bdb069291968`  |
| 1250   | No file  | `bdb069291968`  |
| 1246   | No file  | `bdb069291968`  |
| 1239   | No file  | `bdb069291968`  |
| 1230   | No file  | `bdb069291968`  |
| 1226   | No file  | `bdb069291968`  |
| 1220   | No file  | `bdb069291968`  |
| 1217   | No file  | `bdb069291968`  |
| 1211   | No file  | `bdb069291968`  |
| 1210   | No file  | `bdb069291968`  |
| 1208   | No file  | `bdb069291968`  |
| 1203   | No file  | `bdb069291968`  |
| 1197   | No file  | `bdb069291968`  |
| 1194   | No file  | `bdb069291968`  |
| 1192   | No file  | `bdb069291968`  |
| 1187   | No file  | `bdb069291968`  |
| 1183   | No file  | `bdb069291968`  |
| 1177   | No file  | `bdb069291968`  |
| 1173   | No file  | `bdb069291968`  |
| 1167   | No file  | `bdb069291968`  |
| 1164   | No file  | `bdb069291968`  |
| 1156   | No file  | `bdb069291968`  |
| 1149   | No file  | `bdb069291968`  |
| 1144   | No file  | `bdb069291968`  |
| 1137   | No file  | `bdb069291968`  |
| 1132   | No file  | `bdb069291968`  |
| 1127   | No file  | `bdb069291968`  |
| 1122   | No file  | `bdb069291968`  |
| 1118   | No file  | `bdb069291968`  |
| 1114   | No file  | `bdb069291968`  |
| 1109   | No file  | `bdb069291968`  |
| 1102   | No file  | `bdb069291968`  |
| 1096   | No file  | `bdb069291968`  |
| 1088   | No file  | `bdb069291968`  |
| 1081   | No file  | `bdb069291968`  |
| 1076   | No file  | `bdb069291968`  |
| 1069   | No file  | `bdb069291968`  |
| 1064   | No file  | `bdb069291968`  |
| 1058   | No file  | `bdb069291968`  |
| 1051   | No file  | `bdb069291968`  |
| 1044   | No file  | `bdb069291968`  |
| 1036   | No file  | `bdb069291968`  |
| 1026   | No file  | `bdb069291968`  |
| 1016   | No file  | `bdb069291968`  |
| 1009   | No file  | `bdb069291968`  |
| 1005   | No file  | `bdb069291968`  |
| 1000   | No file  | `bdb069291968`  |
| 998    | No file  | `bdb069291968`  |
| 990    | No file  | `bdb069291968`  |
| 979    | No file  | `bdb069291968`  |
| 972    | No file  | `bdb069291968`  |
| 963    | No file  | `bdb069291968`  |
| 955    | No file  | `bdb069291968`  |
| 946    | No file  | `bdb069291968`  |
| 938    | No file  | `bdb069291968`  |
| 927    | No file  | `bdb069291968`  |
| 911    | No file  | `bdb069291968`  |
| 904    | No file  | `bdb069291968`  |
| 899    | No file  | `bdb069291968`  |
| 894    | No file  | `bdb069291968`  |
| 885    | No file  | `bdb069291968`  |
| 879    | No file  | `bdb069291968`  |
| 872    | No file  | `bdb069291968`  |
| 864    | No file  | `bdb069291968`  |
| 855    | No file  | `bdb069291968`  |
| 853    | No file  | `bdb069291968`  |
| 845    | No file  | `bdb069291968`  |
| 837    | No file  | `bdb069291968`  |
| 829    | No file  | `bdb069291968`  |
| 822    | No file  | `bdb069291968`  |
| 814    | No file  | `bdb069291968`  |
| 805    | No file  | `bdb069291968`  |
| 794    | No file  | `bdb069291968`  |
| 787    | No file  | `bdb069291968`  |
| 780    | No file  | `bdb069291968`  |
| 771    | No file  | `bdb069291968`  |
| 760    | No file  | `bdb069291968`  |
| 748    | No file  | `bdb069291968`  |
| 741    | No file  | `bdb069291968`  |
| 736    | No file  | `bdb069291968`  |
| 731    | No file  | `bdb069291968`  |
| 723    | No file  | `bdb069291968`  |
| 711    | No file  | `bdb069291968`  |
| 707    | No file  | `bdb069291968`  |
| 697    | No file  | `bdb069291968`  |
| 689    | No file  | `bdb069291968`  |
| 683    | No file  | `bdb069291968`  |
| 678    | No file  | `bdb069291968`  |
| 670    | No file  | `bdb069291968`  |
| 661    | No file  | `bdb069291968`  |
| 656    | No file  | `bdb069291968`  |
| 652    | No file  | `bdb069291968`  |
| 643    | No file  | `bdb069291968`  |
| 637    | No file  | `bdb069291968`  |
| 630    | No file  | `bdb069291968`  |
| 627    | No file  | `bdb069291968`  |
| 621    | No file  | `bdb069291968`  |
| 617    | No file  | `bdb069291968`  |
| 615    | No file  | `bdb069291968`  |
| 606    | No file  | `bdb069291968`  |
| 599    | No file  | `bdb069291968`  |
| 592    | No file  | `bdb069291968`  |
| 586    | No file  | `bdb069291968`  |
| 577    | No file  | `bdb069291968`  |
| 569    | No file  | `bdb069291968`  |
| 561    | No file  | `bdb069291968`  |
| 554    | No file  | `bdb069291968`  |
| 542    | No file  | `bdb069291968`  |
| 532    | No file  | `bdb069291968`  |
| 531    | No file  | `bdb069291968`  |
| 526    | No file  | `bdb069291968`  |
| 521    | No file  | `bdb069291968`  |
| 517    | No file  | `bdb069291968`  |
| 510    | No file  | `bdb069291968`  |
| 508    | No file  | `bdb069291968`  |
| 504    | No file  | `bdb069291968`  |
| 497    | No file  | `bdb069291968`  |
| 491    | No file  | `bdb069291968`  |
| 485    | No file  | `bdb069291968`  |
| 478    | No file  | `bdb069291968`  |
| 472    | No file  | `bdb069291968`  |
| 466    | No file  | `bdb069291968`  |
| 457    | No file  | `bdb069291968`  |
| 452    | No file  | `bdb069291968`  |
| 449    | No file  | `bdb069291968`  |
| 435    | No file  | `bdb069291968`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                        |
| --------------------- | -------- | ----------------------------------------------------------- |
| `buff.dbss`           | Optional | Full buff records; every row here has a record there        |
| `languagedata_en.loc` | Optional | English descriptions, LOC type 5 keyed by `buff_id`         |

All multi-byte values are little-endian.

## Layout 2

### File Layout

The shared PABR string table layout of `npcsimply.bss` and
`plantexchangegroup.bss` (`_common/pabr_strings.py`).

| Offset              | Type            | Field        | Notes                                                        |
| ------------------- | --------------- | ------------ | ------------------------------------------------------------ |
| `+0x00`             | char[4]         | magic        | ASCII `PABR`                                                 |
| `+0x04`             | u32             | count        | Number of rows; 44,683 on client 3464, equal to the `buff.dbss` count |
| `+0x08`             | Buff Row[count] | rows         | See Buff Row                                                 |
| `rows+0x00`         | String Table    | string_table | See String Table                                             |
| `string_table+0x00` | u32             | table_start  | Offset of the string table, where the rows end               |
| `string_table+0x04` | u32             | zero         | Always 0                                                     |

The rows follow `buffoffset.dbss` order exactly, which is neither ascending nor
descending by ID (the first row is buff 4100000000 on client 3464, 48879 on
3458).

### Buff Row (32 bytes)

Fields are unaligned. The Source column names the `buff.dbss` field that holds
the same value in every row, when one does.

| Offset  | Type | Field              | Source (`buff.dbss`)      | Notes                                                        |
| ------- | ---- | ------------------ | ------------------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | buff_id            | `buff_id`                 | Unique; 43 to 65,528 and five IDs from 700,000 to 4,100,000,000 |
| `+0x04` | u8   | need_equip_type    | stats `need_equip_type`   | `0` in every row but buff 2078 (`13`)                        |
| `+0x05` | u8   | is_weapon          | stats `is_weapon`         | Always `0`                                                   |
| `+0x06` | u8   | is_sub_weapon      | stats `is_sub_weapon`     | Always `0`                                                   |
| `+0x07` | u8   | is_extractable     | stats `is_extractable`    | `0` in every row but buff 2078 (`1`)                         |
| `+0x08` | u8   | is_use_avatar_mesh |                           | `0` in every row but buff 2078 (`1`). `buff.dbss` holds a leftover value there, see Notes |
| `+0x09` | u8   | range_type         | stats `range_type`        | Always `2`                                                   |
| `+0x0A` | u8   | is_two_handed      | stats `is_two_handed`     | Always `0`                                                   |
| `+0x0B` | u8   | equip_slot         | stats `equip_slot`        | The slot count for none (`46`, `47` from client 3561 on) in every row but buff 2078 (`6`) |
| `+0x0C` | u8   | enchant_fail_type  | stats `enchant_fail_type` | `2` in every row but buff 2078 (`1`)                         |
| `+0x0D` | u32  | effect_name_ref    | `effect_name`             | String table index; 187 distinct, `0` (`"0"`) in 39,527 rows, `1` (`""`) in 52. The text is a [Buff Effect Row](../dbss/buff_dbss.md#buff-effect-rows) number |
| `+0x11` | u8   | is_debuff          | stats `is_debuff`         | `1` in 14,432 rows                                           |
| `+0x12` | u32  | ui_effect_ref      | tail `ui_effect`          | String table index; `1` (`""`) in every row, see Field Names |
| `+0x16` | u8   | remove_on_dead     | stats `remove_on_dead`    | `1` in 33,944 rows                                           |
| `+0x17` | u8   | is_shown           | `is_shown`                | `1` in 12,766 rows                                           |
| `+0x18` | u32  | display_order      | tail `display_order`      | Kind of buff: `0` in 25,701 rows, `1` in 14,420, `2` in 4,562. See `buff.dbss` |
| `+0x1C` | u32  | icon_ref           | `icon_path`               | String table index; `1` (the empty string) in 29,357 rows    |

### String Table (variable: 4 bytes + strings)

1,235 strings on client 3464, all distinct and all referenced. `effect_name_ref`,
`ui_effect_ref` and `icon_ref` index the same table and share only the empty
string: index 0 is `"0"`, index 1 is `""`, and every other entry is either an
`effect_name` value or an icon path.

| Offset  | Type               | Field        | Notes                |
| ------- | ------------------ | ------------ | -------------------- |
| `+0x00` | u32                | string_count | 1,235 on client 3464 |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries  |

## Layout 1

Before client 3464 `buff_id` was a u16 and every later field sat 2 bytes
earlier. Only the Buff Row differs from Layout 2.

The file holds no layout number; the parser reads it with the layout whose
rows end where the string table starts, trying the one whose Versions clients
cover the loaded client first.

### Buff Row (30 bytes)

| Offset  | Type | Field              | Notes |
| ------- | ---- | ------------------ | ----- |
| `+0x00` | u16  | buff_id            |       |
| `+0x02` | u8   | need_equip_type    |       |
| `+0x03` | u8   | is_weapon          |       |
| `+0x04` | u8   | is_sub_weapon      |       |
| `+0x05` | u8   | is_extractable     |       |
| `+0x06` | u8   | is_use_avatar_mesh |       |
| `+0x07` | u8   | range_type         |       |
| `+0x08` | u8   | is_two_handed      |       |
| `+0x09` | u8   | equip_slot         |       |
| `+0x0A` | u8   | enchant_fail_type  |       |
| `+0x0B` | u32  | effect_name_ref    |       |
| `+0x0F` | u8   | is_debuff          |       |
| `+0x10` | u32  | ui_effect_ref      |       |
| `+0x14` | u8   | remove_on_dead     |       |
| `+0x15` | u8   | is_shown           |       |
| `+0x16` | u32  | display_order      |       |
| `+0x1A` | u32  | icon_ref           |       |

## Notes

- Checked against `buff.dbss` on client 3464: all 44,683 IDs have a record
  there, and `effect_name_ref`, `icon_ref`, `is_shown` and every field with a
  Source match the record in all 44,683 rows.
- On clients 1945, 2052, 2250, 2510, 2756 and 2923 both files hold the same
  IDs in the same order, and `effect_name_ref`, `icon_ref`, `ui_effect_ref`,
  `is_shown`, `is_debuff`, `remove_on_dead`, `need_equip_type`, `equip_slot`
  and `display_order` match the `buff.dbss` record in every row.
- The app builds its buff icon lookup index (`IndexKind.BUFF_ICON`, read
  through `IconKind.BUFF`) from this file: it gives the same paths as
  `buff.dbss` from a 1.4 MB fixed-row file, without walking the 12 MB of
  variable-length records.
- Icon paths follow the `buff.dbss` conventions: 15,282 rows set one, over
  1,043 stored strings that become 1,017 paths once lowercased with `\`
  turned into `/` (35 stored strings use backslashes). 206 rows store the
  placeholder `UNKNOWN`, and three double a separator
  (`04_PC_Skill//04_Debuff`); collapsing it finds their file. Resolve under
  `ui_texture/icon/`, as for `buff.dbss`. On client 3458, 14,884 of the
  15,076 real icons exist; the other 192 rows point at 22 paths the client
  does not ship.
- The icon is not unique to a headline buff: the hidden effects that follow
  one often store the same path (all of 48717 to 48734, the three Adventure's
  Boon runs, store `SilverBless.dds`), while only the headline has `is_shown`.
- Buff 2078 (`[장착용] 두건 효과 : 정체 감추기`, "equip: hood effect, hide
  identity") is the only row where `+0x04` to `+0x0C` differ from the
  values of equip type `0`, and its stats bytes `+0x7A` to `+0x82` read
  `0d 00 00 01 01 02 00 06 01`, the same nine bytes as this row. They are an
  item equip type, see
  [Equip Type Bytes](../dbss/itemenchant_dbss.md#equip-type-bytes). On other
  buffs `is_use_avatar_mesh` is `0` here and a leftover `0` or `1` in
  `buff.dbss`.
- `display_order` equals the `buff.dbss` tail field on all 37,030 buffs of
  client 1784, 43,962 of 3242 and 44,768 of 3561.
- `buff.dbss` fields with no copy here: `name`, `buff_level`, `group`,
  `condition_type`, `effect_type`, the parameters, `duration_ms`,
  `apply_rate`, `description` and `stacking_category`.
- [iDevelopThings/bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor)
  mentions the file only as a 30-byte PABR projection over the buff keys (the
  pre-3464 row size) with
  an icon string-table reference; it gives no row layout.

## Field Names

The named fields take the names of the `buff.dbss` fields they copy, which come from the 2016 `gc::BuffStaticStatus` and the `Buff_Table` of the version 519 server emulator ([buff.dbss Field Names](../dbss/buff_dbss.md#field-names)). In the game code of client 1784 the reader copies `+0x02` to `+0x0A` of a Layout 1 row in one 9-byte read, the item equip type. `display_order` is the `DisplayOrder` column of `Buff_Table`: the client's loader of that table reads it into the member this file and `buff.dbss` fill.

`ui_effect_ref` is the `UIEffect` column of `Buff_Table`. The client 1784 reader puts its string into struct `+0x20`, between `effect_name` (`+0x00`) and the icon (`+0x40`). The same game code can also build that struct from a full `buff.dbss` record, and then copies `ui_effect` to `+0x20`, next to `effect_name` and `icon_path` at the offsets above. No row holds a string to compare.
