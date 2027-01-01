# `stringtable.bss` Format

## Purpose

The Korean source of the client's keyed UI strings. Each row pairs a string key
(`LUA_WIDGET_TOWNNPCNAVI_NPCTYPETEXT_6`) with its Korean text and a 32-bit key
hash. The hash is the LOC type `37` `str_id1`, so this file is how a key the
client scripts use turns into the translated text in `languagedata_*.loc`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes     | Records                    | Row bytes                   |
| ------ | -------------- | ----------------- | --------- | -------------------------- | --------------------------- |
| 3      | 1286 and later | `stringtable.bss` | 7,392,118 | 8 Sheet, 51,461 String Row | 16                          |
| 2      | 805 to 1280    | `stringtable.bss` | 3,486,767 | 25,408 String Row, 7 Sheet | 12                          |
| 1      | 435 to 794     | `stringtable.bss` | 3,496,300 | 20,210 String Row, 7 Sheet | 44 to 2,742, 173 on average |

| Layout | File              | Known                | Unknown    |
| ------ | ----------------- | -------------------- | ---------- |
| 3      | `stringtable.bss` | 7,392,118 B (100.0%) | 0 B (0.0%) |
| 2      | `stringtable.bss` | 3,486,767 B (100.0%) | 0 B (0.0%) |
| 1      | `stringtable.bss` | 3,496,300 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `e85534125870`  |
| 3561   | Layout 3 | `e85534125870`  |
| 3537   | Layout 3 | `e85534125870`  |
| 3483   | Layout 3 | `e85534125870`  |
| 3482   | Layout 3 | `e85534125870`  |
| 3474   | Layout 3 | `e85534125870`  |
| 3473   | Layout 3 | `e85534125870`  |
| 3464   | Layout 3 | `e85534125870`  |
| 3458   | Layout 3 | `e85534125870`  |
| 3454   | Layout 3 | `e85534125870`  |
| 3444   | Layout 3 | `e85534125870`  |
| 3435   | Layout 3 | `e85534125870`  |
| 3426   | Layout 3 | `e85534125870`  |
| 3418   | Layout 3 | `e85534125870`  |
| 3412   | Layout 3 | `e85534125870`  |
| 3402   | Layout 3 | `e85534125870`  |
| 3396   | Layout 3 | `e85534125870`  |
| 3387   | Layout 3 | `e85534125870`  |
| 3381   | Layout 3 | `e85534125870`  |
| 3373   | Layout 3 | `e85534125870`  |
| 3364   | Layout 3 | `e85534125870`  |
| 3356   | Layout 3 | `e85534125870`  |
| 3349   | Layout 3 | `e85534125870`  |
| 3342   | Layout 3 | `e85534125870`  |
| 3335   | Layout 3 | `e85534125870`  |
| 3326   | Layout 3 | `e85534125870`  |
| 3321   | Layout 3 | `e85534125870`  |
| 3314   | Layout 3 | `e85534125870`  |
| 3303   | Layout 3 | `e85534125870`  |
| 3302   | Layout 3 | `e85534125870`  |
| 3293   | Layout 3 | `e85534125870`  |
| 3283   | Layout 3 | `e85534125870`  |
| 3275   | Layout 3 | `e85534125870`  |
| 3267   | Layout 3 | `e85534125870`  |
| 3258   | Layout 3 | `e85534125870`  |
| 3251   | Layout 3 | `e85534125870`  |
| 3242   | Layout 3 | `e85534125870`  |
| 3235   | Layout 3 | `e85534125870`  |
| 3229   | Layout 3 | `e85534125870`  |
| 3212   | Layout 3 | `e85534125870`  |
| 3203   | Layout 3 | `e85534125870`  |
| 3193   | Layout 3 | `e85534125870`  |
| 3186   | Layout 3 | `e85534125870`  |
| 3177   | Layout 3 | `e85534125870`  |
| 3169   | Layout 3 | `e85534125870`  |
| 3158   | Layout 3 | `e85534125870`  |
| 3151   | Layout 3 | `e85534125870`  |
| 3144   | Layout 3 | `e85534125870`  |
| 3133   | Layout 3 | `e85534125870`  |
| 3125   | Layout 3 | `e85534125870`  |
| 3118   | Layout 3 | `e85534125870`  |
| 3111   | Layout 3 | `e85534125870`  |
| 3103   | Layout 3 | `e85534125870`  |
| 3095   | Layout 3 | `e85534125870`  |
| 3086   | Layout 3 | `e85534125870`  |
| 3072   | Layout 3 | `e85534125870`  |
| 3062   | Layout 3 | `e85534125870`  |
| 3052   | Layout 3 | `e85534125870`  |
| 3045   | Layout 3 | `e85534125870`  |
| 3037   | Layout 3 | `e85534125870`  |
| 3030   | Layout 3 | `e85534125870`  |
| 3021   | Layout 3 | `e85534125870`  |
| 3012   | Layout 3 | `e85534125870`  |
| 3002   | Layout 3 | `e85534125870`  |
| 2995   | Layout 3 | `e85534125870`  |
| 2987   | Layout 3 | `e85534125870`  |
| 2978   | Layout 3 | `e85534125870`  |
| 2970   | Layout 3 | `e85534125870`  |
| 2959   | Layout 3 | `e85534125870`  |
| 2951   | Layout 3 | `e85534125870`  |
| 2942   | Layout 3 | `e85534125870`  |
| 2935   | Layout 3 | `e85534125870`  |
| 2932   | Layout 3 | `e85534125870`  |
| 2923   | Layout 3 | `e85534125870`  |
| 2919   | Layout 3 | `e85534125870`  |
| 2907   | Layout 3 | `e85534125870`  |
| 2900   | Layout 3 | `e85534125870`  |
| 2891   | Layout 3 | `e85534125870`  |
| 2882   | Layout 3 | `e85534125870`  |
| 2872   | Layout 3 | `e85534125870`  |
| 2863   | Layout 3 | `e85534125870`  |
| 2855   | Layout 3 | `e85534125870`  |
| 2849   | Layout 3 | `e85534125870`  |
| 2844   | Layout 3 | `e85534125870`  |
| 2834   | Layout 3 | `e85534125870`  |
| 2825   | Layout 3 | `e85534125870`  |
| 2819   | Layout 3 | `e85534125870`  |
| 2811   | Layout 3 | `e85534125870`  |
| 2803   | Layout 3 | `e85534125870`  |
| 2794   | Layout 3 | `e85534125870`  |
| 2783   | Layout 3 | `e85534125870`  |
| 2774   | Layout 3 | `e85534125870`  |
| 2765   | Layout 3 | `e85534125870`  |
| 2756   | Layout 3 | `e85534125870`  |
| 2750   | Layout 3 | `e85534125870`  |
| 2743   | Layout 3 | `e85534125870`  |
| 2736   | Layout 3 | `e85534125870`  |
| 2726   | Layout 3 | `e85534125870`  |
| 2717   | Layout 3 | `e85534125870`  |
| 2709   | Layout 3 | `e85534125870`  |
| 2703   | Layout 3 | `e85534125870`  |
| 2695   | Layout 3 | `e85534125870`  |
| 2684   | Layout 3 | `e85534125870`  |
| 2672   | Layout 3 | `e85534125870`  |
| 2665   | Layout 3 | `e85534125870`  |
| 2657   | Layout 3 | `e85534125870`  |
| 2649   | Layout 3 | `e85534125870`  |
| 2644   | Layout 3 | `e85534125870`  |
| 2637   | Layout 3 | `e85534125870`  |
| 2629   | Layout 3 | `e85534125870`  |
| 2619   | Layout 3 | `e85534125870`  |
| 2612   | Layout 3 | `e85534125870`  |
| 2606   | Layout 3 | `e85534125870`  |
| 2602   | Layout 3 | `e85534125870`  |
| 2601   | Layout 3 | `e85534125870`  |
| 2592   | Layout 3 | `e85534125870`  |
| 2583   | Layout 3 | `e85534125870`  |
| 2575   | Layout 3 | `e85534125870`  |
| 2567   | Layout 3 | `e85534125870`  |
| 2560   | Layout 3 | `e85534125870`  |
| 2553   | Layout 3 | `e85534125870`  |
| 2545   | Layout 3 | `e85534125870`  |
| 2538   | Layout 3 | `e85534125870`  |
| 2529   | Layout 3 | `e85534125870`  |
| 2519   | Layout 3 | `e85534125870`  |
| 2513   | Layout 3 | `e85534125870`  |
| 2510   | Layout 3 | `e85534125870`  |
| 2507   | Layout 3 | `e85534125870`  |
| 2503   | Layout 3 | `e85534125870`  |
| 2498   | Layout 3 | `e85534125870`  |
| 2492   | Layout 3 | `e85534125870`  |
| 2487   | Layout 3 | `e85534125870`  |
| 2480   | Layout 3 | `e85534125870`  |
| 2474   | Layout 3 | `e85534125870`  |
| 2468   | Layout 3 | `e85534125870`  |
| 2460   | Layout 3 | `e85534125870`  |
| 2453   | Layout 3 | `e85534125870`  |
| 2444   | Layout 3 | `e85534125870`  |
| 2438   | Layout 3 | `e85534125870`  |
| 2434   | Layout 3 | `e85534125870`  |
| 2429   | Layout 3 | `e85534125870`  |
| 2421   | Layout 3 | `e85534125870`  |
| 2414   | Layout 3 | `e85534125870`  |
| 2407   | Layout 3 | `e85534125870`  |
| 2401   | Layout 3 | `e85534125870`  |
| 2397   | Layout 3 | `e85534125870`  |
| 2393   | Layout 3 | `e85534125870`  |
| 2384   | Layout 3 | `e85534125870`  |
| 2378   | Layout 3 | `e85534125870`  |
| 2372   | Layout 3 | `e85534125870`  |
| 2358   | Layout 3 | `e85534125870`  |
| 2352   | Layout 3 | `e85534125870`  |
| 2347   | Layout 3 | `e85534125870`  |
| 2343   | Layout 3 | `e85534125870`  |
| 2335   | Layout 3 | `e85534125870`  |
| 2327   | Layout 3 | `e85534125870`  |
| 2324   | Layout 3 | `e85534125870`  |
| 2319   | Layout 3 | `e85534125870`  |
| 2313   | Layout 3 | `e85534125870`  |
| 2308   | Layout 3 | `e85534125870`  |
| 2302   | Layout 3 | `e85534125870`  |
| 2295   | Layout 3 | `e85534125870`  |
| 2290   | Layout 3 | `e85534125870`  |
| 2284   | Layout 3 | `e85534125870`  |
| 2276   | Layout 3 | `e85534125870`  |
| 2269   | Layout 3 | `e85534125870`  |
| 2259   | Layout 3 | `e85534125870`  |
| 2250   | Layout 3 | `e85534125870`  |
| 2243   | Layout 3 | `e85534125870`  |
| 2235   | Layout 3 | `e85534125870`  |
| 2229   | Layout 3 | `e85534125870`  |
| 2224   | Layout 3 | `e85534125870`  |
| 2218   | Layout 3 | `e85534125870`  |
| 2215   | Layout 3 | `e85534125870`  |
| 2207   | Layout 3 | `e85534125870`  |
| 2203   | Layout 3 | `e85534125870`  |
| 2196   | Layout 3 | `e85534125870`  |
| 2192   | Layout 3 | `e85534125870`  |
| 2189   | Layout 3 | `e85534125870`  |
| 2183   | Layout 3 | `e85534125870`  |
| 2179   | Layout 3 | `e85534125870`  |
| 2171   | Layout 3 | `e85534125870`  |
| 2163   | Layout 3 | `e85534125870`  |
| 2156   | Layout 3 | `e85534125870`  |
| 2151   | Layout 3 | `e85534125870`  |
| 2147   | Layout 3 | `e85534125870`  |
| 2142   | Layout 3 | `e85534125870`  |
| 2138   | Layout 3 | `e85534125870`  |
| 2134   | Layout 3 | `e85534125870`  |
| 2130   | Layout 3 | `e85534125870`  |
| 2122   | Layout 3 | `e85534125870`  |
| 2107   | Layout 3 | `e85534125870`  |
| 2098   | Layout 3 | `e85534125870`  |
| 2089   | Layout 3 | `e85534125870`  |
| 2081   | Layout 3 | `e85534125870`  |
| 2073   | Layout 3 | `e85534125870`  |
| 2067   | Layout 3 | `e85534125870`  |
| 2063   | Layout 3 | `e85534125870`  |
| 2059   | Layout 3 | `e85534125870`  |
| 2052   | Layout 3 | `e85534125870`  |
| 2044   | Layout 3 | `e85534125870`  |
| 2039   | Layout 3 | `e85534125870`  |
| 2032   | Layout 3 | `e85534125870`  |
| 2025   | Layout 3 | `e85534125870`  |
| 2011   | Layout 3 | `e85534125870`  |
| 2005   | Layout 3 | `e85534125870`  |
| 2000   | Layout 3 | `e85534125870`  |
| 1996   | Layout 3 | `e85534125870`  |
| 1991   | Layout 3 | `e85534125870`  |
| 1985   | Layout 3 | `e85534125870`  |
| 1980   | Layout 3 | `e85534125870`  |
| 1969   | Layout 3 | `e85534125870`  |
| 1964   | Layout 3 | `e85534125870`  |
| 1958   | Layout 3 | `e85534125870`  |
| 1950   | Layout 3 | `e85534125870`  |
| 1945   | Layout 3 | `e85534125870`  |
| 1937   | Layout 3 | `e85534125870`  |
| 1933   | Layout 3 | `e85534125870`  |
| 1927   | Layout 3 | `e85534125870`  |
| 1921   | Layout 3 | `e85534125870`  |
| 1914   | Layout 3 | `e85534125870`  |
| 1908   | Layout 3 | `e85534125870`  |
| 1897   | Layout 3 | `e85534125870`  |
| 1892   | Layout 3 | `e85534125870`  |
| 1886   | Layout 3 | `e85534125870`  |
| 1881   | Layout 3 | `e85534125870`  |
| 1871   | Layout 3 | `e85534125870`  |
| 1866   | Layout 3 | `e85534125870`  |
| 1862   | Layout 3 | `e85534125870`  |
| 1854   | Layout 3 | `e85534125870`  |
| 1846   | Layout 3 | `e85534125870`  |
| 1838   | Layout 3 | `e85534125870`  |
| 1832   | Layout 3 | `e85534125870`  |
| 1826   | Layout 3 | `e85534125870`  |
| 1822   | Layout 3 | `e85534125870`  |
| 1818   | Layout 3 | `e85534125870`  |
| 1804   | Layout 3 | `e85534125870`  |
| 1794   | Layout 3 | `e85534125870`  |
| 1790   | Layout 3 | `e85534125870`  |
| 1784   | Layout 3 | `e85534125870`  |
| 1774   | Layout 3 | `e85534125870`  |
| 1771   | Layout 3 | `e85534125870`  |
| 1762   | Layout 3 | `e85534125870`  |
| 1759   | Layout 3 | `e85534125870`  |
| 1754   | Layout 3 | `e85534125870`  |
| 1749   | Layout 3 | `e85534125870`  |
| 1743   | Layout 3 | `e85534125870`  |
| 1737   | Layout 3 | `e85534125870`  |
| 1731   | Layout 3 | `e85534125870`  |
| 1725   | Layout 3 | `e85534125870`  |
| 1717   | Layout 3 | `e85534125870`  |
| 1710   | Layout 3 | `e85534125870`  |
| 1704   | Layout 3 | `e85534125870`  |
| 1698   | Layout 3 | `e85534125870`  |
| 1690   | Layout 3 | `e85534125870`  |
| 1685   | Layout 3 | `e85534125870`  |
| 1680   | Layout 3 | `e85534125870`  |
| 1674   | Layout 3 | `e85534125870`  |
| 1668   | Layout 3 | `e85534125870`  |
| 1659   | Layout 3 | `e85534125870`  |
| 1649   | Layout 3 | `e85534125870`  |
| 1642   | Layout 3 | `e85534125870`  |
| 1636   | Layout 3 | `e85534125870`  |
| 1628   | Layout 3 | `e85534125870`  |
| 1622   | Layout 3 | `e85534125870`  |
| 1614   | Layout 3 | `e85534125870`  |
| 1608   | Layout 3 | `e85534125870`  |
| 1602   | Layout 3 | `e85534125870`  |
| 1598   | Layout 3 | `e85534125870`  |
| 1594   | Layout 3 | `e85534125870`  |
| 1590   | Layout 3 | `e85534125870`  |
| 1587   | Layout 3 | `e85534125870`  |
| 1584   | Layout 3 | `e85534125870`  |
| 1579   | Layout 3 | `e85534125870`  |
| 1572   | Layout 3 | `e85534125870`  |
| 1565   | Layout 3 | `e85534125870`  |
| 1559   | Layout 3 | `e85534125870`  |
| 1554   | Layout 3 | `e85534125870`  |
| 1547   | Layout 3 | `e85534125870`  |
| 1537   | Layout 3 | `e85534125870`  |
| 1529   | Layout 3 | `e85534125870`  |
| 1524   | Layout 3 | `e85534125870`  |
| 1519   | Layout 3 | `e85534125870`  |
| 1509   | Layout 3 | `e85534125870`  |
| 1506   | Layout 3 | `e85534125870`  |
| 1504   | Layout 3 | `e85534125870`  |
| 1500   | Layout 3 | `e85534125870`  |
| 1493   | Layout 3 | `e85534125870`  |
| 1489   | Layout 3 | `e85534125870`  |
| 1485   | Layout 3 | `e85534125870`  |
| 1481   | Layout 3 | `e85534125870`  |
| 1474   | Layout 3 | `e85534125870`  |
| 1466   | Layout 3 | `e85534125870`  |
| 1462   | Layout 3 | `e85534125870`  |
| 1459   | Layout 3 | `e85534125870`  |
| 1453   | Layout 3 | `e85534125870`  |
| 1450   | Layout 3 | `e85534125870`  |
| 1445   | Layout 3 | `e85534125870`  |
| 1439   | Layout 3 | `e85534125870`  |
| 1433   | Layout 3 | `e85534125870`  |
| 1430   | Layout 3 | `e85534125870`  |
| 1426   | Layout 3 | `e85534125870`  |
| 1421   | Layout 3 | `e85534125870`  |
| 1417   | Layout 3 | `e85534125870`  |
| 1416   | Layout 3 | `e85534125870`  |
| 1409   | Layout 3 | `e85534125870`  |
| 1405   | Layout 3 | `e85534125870`  |
| 1401   | Layout 3 | `e85534125870`  |
| 1396   | Layout 3 | `e85534125870`  |
| 1391   | Layout 3 | `e85534125870`  |
| 1390   | Layout 3 | `e85534125870`  |
| 1386   | Layout 3 | `e85534125870`  |
| 1381   | Layout 3 | `e85534125870`  |
| 1379   | Layout 3 | `e85534125870`  |
| 1372   | Layout 3 | `e85534125870`  |
| 1366   | Layout 3 | `e85534125870`  |
| 1364   | Layout 3 | `e85534125870`  |
| 1363   | Layout 3 | `e85534125870`  |
| 1360   | Layout 3 | `e85534125870`  |
| 1358   | Layout 3 | `e85534125870`  |
| 1355   | Layout 3 | `e85534125870`  |
| 1351   | Layout 3 | `e85534125870`  |
| 1348   | Layout 3 | `e85534125870`  |
| 1346   | Layout 3 | `e85534125870`  |
| 1341   | Layout 3 | `e85534125870`  |
| 1340   | Layout 3 | `e85534125870`  |
| 1338   | Layout 3 | `e85534125870`  |
| 1335   | Layout 3 | `e85534125870`  |
| 1333   | Layout 3 | `e85534125870`  |
| 1329   | Layout 3 | `e85534125870`  |
| 1327   | Layout 3 | `e85534125870`  |
| 1324   | Layout 3 | `e85534125870`  |
| 1321   | Layout 3 | `e85534125870`  |
| 1319   | Layout 3 | `e85534125870`  |
| 1318   | Layout 3 | `e85534125870`  |
| 1316   | Layout 3 | `e85534125870`  |
| 1313   | Layout 3 | `e85534125870`  |
| 1311   | Layout 3 | `e85534125870`  |
| 1309   | Layout 3 | `e85534125870`  |
| 1304   | Layout 3 | `e85534125870`  |
| 1292   | Layout 3 | `e85534125870`  |
| 1286   | Layout 3 | `e85534125870`  |
| 1280   | Layout 2 | `e85534125870`  |
| 1276   | Layout 2 | `e85534125870`  |
| 1267   | Layout 2 | `e85534125870`  |
| 1261   | Layout 2 | `e85534125870`  |
| 1256   | Layout 2 | `e85534125870`  |
| 1250   | Layout 2 | `e85534125870`  |
| 1246   | Layout 2 | `e85534125870`  |
| 1239   | Layout 2 | `e85534125870`  |
| 1230   | Layout 2 | `e85534125870`  |
| 1226   | Layout 2 | `e85534125870`  |
| 1220   | Layout 2 | `e85534125870`  |
| 1217   | Layout 2 | `e85534125870`  |
| 1211   | Layout 2 | `e85534125870`  |
| 1210   | Layout 2 | `e85534125870`  |
| 1208   | Layout 2 | `e85534125870`  |
| 1203   | Layout 2 | `e85534125870`  |
| 1197   | Layout 2 | `e85534125870`  |
| 1194   | Layout 2 | `e85534125870`  |
| 1192   | Layout 2 | `e85534125870`  |
| 1187   | Layout 2 | `e85534125870`  |
| 1183   | Layout 2 | `e85534125870`  |
| 1177   | Layout 2 | `e85534125870`  |
| 1173   | Layout 2 | `e85534125870`  |
| 1167   | Layout 2 | `e85534125870`  |
| 1164   | Layout 2 | `e85534125870`  |
| 1156   | Layout 2 | `e85534125870`  |
| 1149   | Layout 2 | `e85534125870`  |
| 1144   | Layout 2 | `e85534125870`  |
| 1137   | Layout 2 | `e85534125870`  |
| 1132   | Layout 2 | `e85534125870`  |
| 1127   | Layout 2 | `e85534125870`  |
| 1122   | Layout 2 | `e85534125870`  |
| 1118   | Layout 2 | `e85534125870`  |
| 1114   | Layout 2 | `e85534125870`  |
| 1109   | Layout 2 | `e85534125870`  |
| 1102   | Layout 2 | `e85534125870`  |
| 1096   | Layout 2 | `e85534125870`  |
| 1088   | Layout 2 | `e85534125870`  |
| 1081   | Layout 2 | `e85534125870`  |
| 1076   | Layout 2 | `e85534125870`  |
| 1069   | Layout 2 | `e85534125870`  |
| 1064   | Layout 2 | `e85534125870`  |
| 1058   | Layout 2 | `e85534125870`  |
| 1051   | Layout 2 | `e85534125870`  |
| 1044   | Layout 2 | `e85534125870`  |
| 1036   | Layout 2 | `e85534125870`  |
| 1026   | Layout 2 | `e85534125870`  |
| 1016   | Layout 2 | `e85534125870`  |
| 1009   | Layout 2 | `e85534125870`  |
| 1005   | Layout 2 | `e85534125870`  |
| 1000   | Layout 2 | `e85534125870`  |
| 998    | Layout 2 | `e85534125870`  |
| 990    | Layout 2 | `e85534125870`  |
| 979    | Layout 2 | `e85534125870`  |
| 972    | Layout 2 | `e85534125870`  |
| 963    | Layout 2 | `e85534125870`  |
| 955    | Layout 2 | `e85534125870`  |
| 946    | Layout 2 | `e85534125870`  |
| 938    | Layout 2 | `e85534125870`  |
| 927    | Layout 2 | `e85534125870`  |
| 911    | Layout 2 | `e85534125870`  |
| 904    | Layout 2 | `e85534125870`  |
| 899    | Layout 2 | `e85534125870`  |
| 894    | Layout 2 | `e85534125870`  |
| 885    | Layout 2 | `e85534125870`  |
| 879    | Layout 2 | `e85534125870`  |
| 872    | Layout 2 | `e85534125870`  |
| 864    | Layout 2 | `e85534125870`  |
| 855    | Layout 2 | `e85534125870`  |
| 853    | Layout 2 | `e85534125870`  |
| 845    | Layout 2 | `e85534125870`  |
| 837    | Layout 2 | `e85534125870`  |
| 829    | Layout 2 | `e85534125870`  |
| 822    | Layout 2 | `e85534125870`  |
| 814    | Layout 2 | `e85534125870`  |
| 805    | Layout 2 | `e85534125870`  |
| 794    | Layout 1 | `e85534125870`  |
| 787    | Layout 1 | `e85534125870`  |
| 780    | Layout 1 | `e85534125870`  |
| 771    | Layout 1 | `e85534125870`  |
| 760    | Layout 1 | `e85534125870`  |
| 748    | Layout 1 | `e85534125870`  |
| 741    | Layout 1 | `e85534125870`  |
| 736    | Layout 1 | `e85534125870`  |
| 731    | Layout 1 | `e85534125870`  |
| 723    | Layout 1 | `e85534125870`  |
| 711    | Layout 1 | `e85534125870`  |
| 707    | Layout 1 | `e85534125870`  |
| 697    | Layout 1 | `e85534125870`  |
| 689    | Layout 1 | `e85534125870`  |
| 683    | Layout 1 | `e85534125870`  |
| 678    | Layout 1 | `e85534125870`  |
| 670    | Layout 1 | `e85534125870`  |
| 661    | Layout 1 | `e85534125870`  |
| 656    | Layout 1 | `e85534125870`  |
| 652    | Layout 1 | `e85534125870`  |
| 643    | Layout 1 | `e85534125870`  |
| 637    | Layout 1 | `e85534125870`  |
| 630    | Layout 1 | `e85534125870`  |
| 627    | Layout 1 | `e85534125870`  |
| 621    | Layout 1 | `e85534125870`  |
| 617    | Layout 1 | `e85534125870`  |
| 615    | Layout 1 | `e85534125870`  |
| 606    | Layout 1 | `e85534125870`  |
| 599    | Layout 1 | `e85534125870`  |
| 592    | Layout 1 | `e85534125870`  |
| 586    | Layout 1 | `e85534125870`  |
| 577    | Layout 1 | `e85534125870`  |
| 569    | Layout 1 | `e85534125870`  |
| 561    | Layout 1 | `e85534125870`  |
| 554    | Layout 1 | `e85534125870`  |
| 542    | Layout 1 | `e85534125870`  |
| 532    | Layout 1 | `e85534125870`  |
| 531    | Layout 1 | `e85534125870`  |
| 526    | Layout 1 | `e85534125870`  |
| 521    | Layout 1 | `e85534125870`  |
| 517    | Layout 1 | `e85534125870`  |
| 510    | Layout 1 | `e85534125870`  |
| 508    | Layout 1 | `e85534125870`  |
| 504    | Layout 1 | `e85534125870`  |
| 497    | Layout 1 | `e85534125870`  |
| 491    | Layout 1 | `e85534125870`  |
| 485    | Layout 1 | `e85534125870`  |
| 478    | Layout 1 | `e85534125870`  |
| 472    | Layout 1 | `e85534125870`  |
| 466    | Layout 1 | `e85534125870`  |
| 457    | Layout 1 | `e85534125870`  |
| 452    | Layout 1 | `e85534125870`  |
| 449    | Layout 1 | `e85534125870`  |
| 435    | Layout 1 | `e85534125870`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                       |
| --------------------- | -------- | ---------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Translated text, type `37` keyed by the row hash and sheet |

All multi-byte values are little-endian unless noted otherwise.

## Layout 3

### File Layout

A PABR file of eight sheets, followed by the same counted string table and
8-byte trailer as [`npcsimply.bss`](npcsimply_bss.md#string-table-variable-4-bytes--strings). Every
string in the table is UTF-16LE (`is_wide=1`).

| Offset              | Type               | Field              | Notes                                                |
| ------------------- | ------------------ | ------------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]            | magic              | ASCII `PABR`                                         |
| `+0x04`             | u32                | sheet_count        | `8` on client 3458                                   |
| `+0x08`             | Sheet[sheet_count] | sheets             | Sheets back to back, see Sheet                       |
| `sheets+0x00`       | String Table       | string_table       | See String Table                                     |
| `string_table+0x00` | u32                | string_table_start | Where the last sheet ends (`0xC6DD8` on client 3458) |
| `string_table+0x04` | u32                | zero               | Always `0`                                           |

### Sheet (variable: 12 bytes + rows)

A 12-byte sheet header, then the sheet's rows.

| Offset  | Type                  | Field      | Notes                                                          |
| ------- | --------------------- | ---------- | -------------------------------------------------------------- |
| `+0x00` | u32                   | sheet_hash | Key hash of the sheet name (see Key Hash)                      |
| `+0x04` | u32                   | name_ref   | String table index of the sheet name (`GAME`, `RESOURCE`, ...) |
| `+0x08` | u32                   | row_count  | Number of 16-byte rows that follow                             |
| `+0x0C` | String Row[row_count] | rows       | See String Row                                                 |

### String Row (16 bytes)

| Offset  | Type | Field      | Notes                                                                  |
| ------- | ---- | ---------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | key_hash   | Key hash of the key string (see Key Hash); the LOC type `37` `str_id1` |
| `+0x04` | u32  | key_ref    | String table index of the key, e.g. `NPCSHOP_BUY`                      |
| `+0x08` | u32  | value_ref  | String table index of the Korean text; never empty, 7 are one space    |
| `+0x0C` | u32  | text_no    | The row of the text in the split language file `Head_LanguageData_*.dbss`, `0` for none. `0` on every row, see Field Names |

Rows are not sorted by hash or key. The string table is interned: each string
is stored once, in the order the sheets first use it (sheet name, then key
and value of each row), and later uses point back. No key repeats within a
sheet; 6,553 values reuse an earlier text such as `"확인"`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                 |
| ------- | ------------------ | ------------ | ------------------------------------- |
| `+0x00` | u32                | string_count | `95,195` strings on client 3458       |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries, all UTF-16LE     |

## Layout 2

### String Row (12 bytes)

| Offset  | Type | Field     | Notes                                       |
| ------- | ---- | --------- | ------------------------------------------- |
| `+0x00` | u32  | key_hash  | See Layout 3                                |
| `+0x04` | u32  | key_ref   | See Layout 3                                |
| `+0x08` | u32  | value_ref | See Layout 3. The row has no `text_no` yet |

## Layout 1

A file without the PABR magic, string table and trailer. Every string is
stored where it is used.

### File Layout

| Offset  | Type               | Field       | Notes                          |
| ------- | ------------------ | ----------- | ------------------------------ |
| `+0x00` | u32                | sheet_count | `7` on clients 435 to 794      |
| `+0x04` | Sheet[sheet_count] | sheets      | Back to back, to the file's end |

### Sheet (variable: 16 bytes + name + rows)

| Offset      | Type                  | Field      | Notes                                 |
| ----------- | --------------------- | ---------- | ------------------------------------- |
| `+0x00`     | u32                   | sheet_hash | Key hash of the sheet name            |
| `+0x04`     | str16                 | name       | The sheet name (`GAME`)               |
| `name+0x00` | u32                   | row_count  | Number of rows that follow            |
| `name+0x04` | String Row[row_count] | rows       | See String Row                        |

### String Row (variable: 20 bytes + strings)

| Offset     | Type  | Field    | Notes                                                              |
| ---------- | ----- | -------- | ------------------------------------------------------------------ |
| `+0x00`    | u32   | key_hash | Key hash of the key string, as in Layout 3                         |
| `+0x04`    | str16 | key      | The key, e.g. `LUA_CHARACTERINFO_TXT_DESC_1`                       |
| `key+0x00` | str16 | value    | The text, English or Korean in the NA files of these clients      |

## Key Hash

`key_hash` and `sheet_hash` are Bob Jenkins' lookup3 `hashlittle()` over the
UTF-16LE string without a terminator, seed `0xC5EDE`:
`LUA_GROWTHPASS_WIDGET_ICON_NOTICE_NEW_DESC` -> `1517777731`, `GAME` ->
`3183609639`. It matches all 50,992 key hashes and all 8 sheet hashes on
client 3464 (`test_every_key_hash_is_the_key_hash_of_its_key` and
`test_every_sheet_hash_is_the_key_hash_of_its_name`). The same function keys
the LOC type 59 TextBind texts (see `languagedata_loc.md`, Type 59). The
browser computes it with `key_hash()` in `_common/string_hash.py`.

## Sheets

The sheet order is fixed on client 3458. `loc str_id2` is the LOC type `37`
`str_id2` that every LOC row of that sheet's keys carries.

| # | Name          | Hash         | Rows   | `loc str_id2` | Holds                                                      |
| - | ------------- | ------------ | ------ | ------------- | ---------------------------------------------------------- |
| 0 | `GAME`        | `0xBDC20727` | 22,936 | `1`           | Lua UI strings (`LUA_*`, `WEBHELPER_*`), labels and tooltips |
| 1 | `SymbolNo`    | `0xA9B8EA3C` | 4,529  | `6`           | Server error and result messages (`eErrNo*`)               |
| 2 | `IMAGESLIDE`  | `0x8AD0A01B` | 204    | `7`           | Image slide subtitles (`SEQUENCE_SUBTITLE_IMAGE_SLIDE_*`)  |
| 3 | `ACTIONCHART` | `0x138A8C63` | 2,000  | `3`           | Speech bubbles and action lines (`Bubble_*`, `Trade_*`)     |
| 4 | `RESOURCE`    | `0x9C44332D` | 9,525  | `2`           | UI panel resources (`PANEL_*`)                             |
| 5 | `CUTSCENE`    | `0x08342431` | 8,564  | `0`           | Cutscene subtitles (`CS_*`)                                |
| 6 | `TOOL`        | `0xE09F9402` | 785    | `4`           | Enum labels (`eSymNo*`), e.g. chat types, log reasons      |
| 7 | `WEB`         | `0xA5AA1B9E` | 2,360  | `5`           | In-game web page strings (`WEB_*`)                         |

This settles which LOC type `37` `str_id2` is which sheet (the old
"Type 37 sheet names" question in
[`languagedata_loc.md`](../other/languagedata_loc.md)).

## Field Names

`text_no` belongs to a client that reads its translations from split language
files. The game code of client 1784 opens the file of text type `37` at the row
`text_no` and puts the text found there in place of the Korean one. Its error log
prints the value as `textNo`. Earlier versions of this doc called it
`unknown_0c`.

## LOC Join

Look up a key's translated text as LOC type `37`, `str_id1 = key_hash`,
`str_id2 = ` the sheet's `loc str_id2`, `str_id3 = 0`, `str_id4 = 0`.

- 50,779 of the 50,903 rows have a LOC row on client 3458. The other 124
  (62 `GAME`, 33 `CUTSCENE`, 17 `RESOURCE`, 12 `SymbolNo`) have Korean text
  only; they read like newer content not yet translated, so fall back to
  the Korean `value_ref` text.
- 44 keys sit in two sheets (`NPCSHOP_BUY` in `GAME` and `RESOURCE`). Both
  rows carry the same hash and share the key string, and LOC keeps them
  apart by `str_id2`, which can hold different text (`ALCHEMY_MANUFACTURE_BTN_MANUFACTURE`:
  `GAME` "Start", `RESOURCE` "Start Crafting"). So the hash depends on the
  key alone, not on the sheet.
- 3,027 LOC type `37` `str_id1` values have no row here; keys dropped from
  the client whose translations LOC still carries.
- 352 LOC rows use `str_id3 = 1` as a second variant of a key, mostly
  regional URLs (`WEBHELPER_*_EN`) and date lines (`*_GMT`, `*_UTC`). 164 keys
  have only the `str_id3 = 1` row, so a lookup should try `str_id3 = 0` first
  and then `1`. `str_id4` is always `0`.

### Town NPC Navigation Types

The `GAME` sheet holds the town NPC navigation labels as
`LUA_WIDGET_TOWNNPCNAVI_NPCTYPETEXT_1` to `_39`, one per number with no gaps.
The client picks them by `SpawnType`, and the suffix is not always the
`SpawnType` value; the full mapping is the Navi label column of
[`characterspawntype.dbss` SpawnType](../dbss/characterspawntype_dbss.md#spawntype).
A few, as the English LOC text:

| Key suffix | Korean        | English (LOC)              | SpawnType          |
| ---------- | ------------- | -------------------------- | ------------------ |
| `_1`       | 기술 교관     | Skill Instructor           | `SkillTrainer` (1) |
| `_6`       | 창고          | Storage                    | `WareHouse` (6)    |
| `_25`      | 아이템 거래소 | Central Market             | `ItemMarket` (25)  |
| `_35`      | 악기 상인     | Instruments                | `Instrument` (40)  |
| `_39`      | 황실제작 납품 | Imperial Crafting Delivery | `SupplyShop` (33)  |

The client reads these through `PAGetString(Defines.StringSheet_GAME, key)`,
so a script's `StringSheet_<name>` picks the sheet and with it the LOC
`str_id2`.

## Notes

- Seven `GAME` values are a single space (`LUA_JOIN_LOCALWAR_RULE7`,
  `LUA_LOCALWARINFO_DESC_RULETEXT_9` and others on client 3458), unused rule
  and condition lines; the table shows them as a dash when LOC has no text.
- Some values forward to another text rather than holding it, e.g.
  `ALCHEMY_COOK_TEXT_DESCRPITION` = `{TextBind:TEXTBIND_ALCHEMY_COOK_TEXT_DESCRPITION}`,
  and the LOC text keeps the same placeholder. The text it names is LOC type
  59, keyed by the key hash of the name (`languagedata_loc.md`, Type 59), or
  the Korean `textbind.dbss` record of that key. The Text column shows it
  filled; the Korean column keeps the value as stored. 460 values hold a
  placeholder on client 3464. Values also carry `<PAColor...>` tags and
  `{name}` placeholders.
- bdo-data-extractor names the sheets `GAME`, `RESOURCE`, `ACTIONCHART` and
  others; the names are stored in this file, so that part is now confirmed.

## Open Questions

### `str_id3 = 1` Variants

352 LOC type `37` rows use `str_id3 = 1`. Most look like a second,
region-specific text of the key (a newer URL, a UTC instead of GMT date line),
but some keys have only the `str_id3 = 1` row. Which condition makes the client
pick variant `1` is not known.
