# `siegeobjectkindlistcache.bss` Format

## Purpose

The siege object kinds and one building character for each: rows of a u8
object kind and a `characterstatic.dbss` character key. On client 3482 the
14 rows are the Node War and Conquest War buildings a guild can install,
from the Barricade (kind `3`) to the Ballista Workshop (kind `29`). The
installation mode's war information window lists one line per row.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------------ | ----- | ------- | --------- |
| 2      | 3561 and later | `siegeobjectkindlistcache.bss` | 90    | 14 Row  | 5         |
| 1      | 1118 to 3537   | `siegeobjectkindlistcache.bss` | 62    | 14 Row  | 3         |

| Layout | File                           | Known         | Unknown    |
| ------ | ------------------------------ | ------------- | ---------- |
| 2      | `siegeobjectkindlistcache.bss` | 90 B (100.0%) | 0 B (0.0%) |
| 1      | `siegeobjectkindlistcache.bss` | 62 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `147ae774603e`  |
| 3561   | Layout 2 | `147ae774603e`  |
| 3537   | Layout 1 | `147ae774603e`  |
| 3483   | Layout 1 | `147ae774603e`  |
| 3482   | Layout 1 | `147ae774603e`  |
| 3474   | Layout 1 | `147ae774603e`  |
| 3473   | Layout 1 | `147ae774603e`  |
| 3464   | Layout 1 | `147ae774603e`  |
| 3458   | Layout 1 | `147ae774603e`  |
| 3454   | Layout 1 | `147ae774603e`  |
| 3444   | Layout 1 | `147ae774603e`  |
| 3435   | Layout 1 | `147ae774603e`  |
| 3426   | Layout 1 | `147ae774603e`  |
| 3418   | Layout 1 | `147ae774603e`  |
| 3412   | Layout 1 | `147ae774603e`  |
| 3402   | Layout 1 | `147ae774603e`  |
| 3396   | Layout 1 | `147ae774603e`  |
| 3387   | Layout 1 | `147ae774603e`  |
| 3381   | Layout 1 | `147ae774603e`  |
| 3373   | Layout 1 | `147ae774603e`  |
| 3364   | Layout 1 | `147ae774603e`  |
| 3356   | Layout 1 | `147ae774603e`  |
| 3349   | Layout 1 | `147ae774603e`  |
| 3342   | Layout 1 | `147ae774603e`  |
| 3335   | Layout 1 | `147ae774603e`  |
| 3326   | Layout 1 | `147ae774603e`  |
| 3321   | Layout 1 | `147ae774603e`  |
| 3314   | Layout 1 | `147ae774603e`  |
| 3303   | Layout 1 | `147ae774603e`  |
| 3302   | Layout 1 | `147ae774603e`  |
| 3293   | Layout 1 | `147ae774603e`  |
| 3283   | Layout 1 | `147ae774603e`  |
| 3275   | Layout 1 | `147ae774603e`  |
| 3267   | Layout 1 | `147ae774603e`  |
| 3258   | Layout 1 | `147ae774603e`  |
| 3251   | Layout 1 | `147ae774603e`  |
| 3242   | Layout 1 | `147ae774603e`  |
| 3235   | Layout 1 | `147ae774603e`  |
| 3229   | Layout 1 | `147ae774603e`  |
| 3212   | Layout 1 | `147ae774603e`  |
| 3203   | Layout 1 | `147ae774603e`  |
| 3193   | Layout 1 | `147ae774603e`  |
| 3186   | Layout 1 | `147ae774603e`  |
| 3177   | Layout 1 | `147ae774603e`  |
| 3169   | Layout 1 | `147ae774603e`  |
| 3158   | Layout 1 | `147ae774603e`  |
| 3151   | Layout 1 | `147ae774603e`  |
| 3144   | Layout 1 | `147ae774603e`  |
| 3133   | Layout 1 | `147ae774603e`  |
| 3125   | Layout 1 | `147ae774603e`  |
| 3118   | Layout 1 | `147ae774603e`  |
| 3111   | Layout 1 | `147ae774603e`  |
| 3103   | Layout 1 | `147ae774603e`  |
| 3095   | Layout 1 | `147ae774603e`  |
| 3086   | Layout 1 | `147ae774603e`  |
| 3072   | Layout 1 | `147ae774603e`  |
| 3062   | Layout 1 | `147ae774603e`  |
| 3052   | Layout 1 | `147ae774603e`  |
| 3045   | Layout 1 | `147ae774603e`  |
| 3037   | Layout 1 | `147ae774603e`  |
| 3030   | Layout 1 | `147ae774603e`  |
| 3021   | Layout 1 | `147ae774603e`  |
| 3012   | Layout 1 | `147ae774603e`  |
| 3002   | Layout 1 | `147ae774603e`  |
| 2995   | Layout 1 | `147ae774603e`  |
| 2987   | Layout 1 | `147ae774603e`  |
| 2978   | Layout 1 | `147ae774603e`  |
| 2970   | Layout 1 | `147ae774603e`  |
| 2959   | Layout 1 | `147ae774603e`  |
| 2951   | Layout 1 | `147ae774603e`  |
| 2942   | Layout 1 | `147ae774603e`  |
| 2935   | Layout 1 | `147ae774603e`  |
| 2932   | Layout 1 | `147ae774603e`  |
| 2923   | Layout 1 | `147ae774603e`  |
| 2919   | Layout 1 | `147ae774603e`  |
| 2907   | Layout 1 | `147ae774603e`  |
| 2900   | Layout 1 | `147ae774603e`  |
| 2891   | Layout 1 | `147ae774603e`  |
| 2882   | Layout 1 | `147ae774603e`  |
| 2872   | Layout 1 | `147ae774603e`  |
| 2863   | Layout 1 | `147ae774603e`  |
| 2855   | Layout 1 | `147ae774603e`  |
| 2849   | Layout 1 | `147ae774603e`  |
| 2844   | Layout 1 | `147ae774603e`  |
| 2834   | Layout 1 | `147ae774603e`  |
| 2825   | Layout 1 | `147ae774603e`  |
| 2819   | Layout 1 | `147ae774603e`  |
| 2811   | Layout 1 | `147ae774603e`  |
| 2803   | Layout 1 | `147ae774603e`  |
| 2794   | Layout 1 | `147ae774603e`  |
| 2783   | Layout 1 | `147ae774603e`  |
| 2774   | Layout 1 | `147ae774603e`  |
| 2765   | Layout 1 | `147ae774603e`  |
| 2756   | Layout 1 | `147ae774603e`  |
| 2750   | Layout 1 | `147ae774603e`  |
| 2743   | Layout 1 | `147ae774603e`  |
| 2736   | Layout 1 | `147ae774603e`  |
| 2726   | Layout 1 | `147ae774603e`  |
| 2717   | Layout 1 | `147ae774603e`  |
| 2709   | Layout 1 | `147ae774603e`  |
| 2703   | Layout 1 | `147ae774603e`  |
| 2695   | Layout 1 | `147ae774603e`  |
| 2684   | Layout 1 | `147ae774603e`  |
| 2672   | Layout 1 | `147ae774603e`  |
| 2665   | Layout 1 | `147ae774603e`  |
| 2657   | Layout 1 | `147ae774603e`  |
| 2649   | Layout 1 | `147ae774603e`  |
| 2644   | Layout 1 | `147ae774603e`  |
| 2637   | Layout 1 | `147ae774603e`  |
| 2629   | Layout 1 | `147ae774603e`  |
| 2619   | Layout 1 | `147ae774603e`  |
| 2612   | Layout 1 | `147ae774603e`  |
| 2606   | Layout 1 | `147ae774603e`  |
| 2602   | Layout 1 | `147ae774603e`  |
| 2601   | Layout 1 | `147ae774603e`  |
| 2592   | Layout 1 | `147ae774603e`  |
| 2583   | Layout 1 | `147ae774603e`  |
| 2575   | Layout 1 | `147ae774603e`  |
| 2567   | Layout 1 | `147ae774603e`  |
| 2560   | Layout 1 | `147ae774603e`  |
| 2553   | Layout 1 | `147ae774603e`  |
| 2545   | Layout 1 | `147ae774603e`  |
| 2538   | Layout 1 | `147ae774603e`  |
| 2529   | Layout 1 | `147ae774603e`  |
| 2519   | Layout 1 | `147ae774603e`  |
| 2513   | Layout 1 | `147ae774603e`  |
| 2510   | Layout 1 | `147ae774603e`  |
| 2507   | Layout 1 | `147ae774603e`  |
| 2503   | Layout 1 | `147ae774603e`  |
| 2498   | Layout 1 | `147ae774603e`  |
| 2492   | Layout 1 | `147ae774603e`  |
| 2487   | Layout 1 | `147ae774603e`  |
| 2480   | Layout 1 | `147ae774603e`  |
| 2474   | Layout 1 | `147ae774603e`  |
| 2468   | Layout 1 | `147ae774603e`  |
| 2460   | Layout 1 | `147ae774603e`  |
| 2453   | Layout 1 | `147ae774603e`  |
| 2444   | Layout 1 | `147ae774603e`  |
| 2438   | Layout 1 | `147ae774603e`  |
| 2434   | Layout 1 | `147ae774603e`  |
| 2429   | Layout 1 | `147ae774603e`  |
| 2421   | Layout 1 | `147ae774603e`  |
| 2414   | Layout 1 | `147ae774603e`  |
| 2407   | Layout 1 | `147ae774603e`  |
| 2401   | Layout 1 | `147ae774603e`  |
| 2397   | Layout 1 | `147ae774603e`  |
| 2393   | Layout 1 | `147ae774603e`  |
| 2384   | Layout 1 | `147ae774603e`  |
| 2378   | Layout 1 | `147ae774603e`  |
| 2372   | Layout 1 | `147ae774603e`  |
| 2358   | Layout 1 | `147ae774603e`  |
| 2352   | Layout 1 | `147ae774603e`  |
| 2347   | Layout 1 | `147ae774603e`  |
| 2343   | Layout 1 | `147ae774603e`  |
| 2335   | Layout 1 | `147ae774603e`  |
| 2327   | Layout 1 | `147ae774603e`  |
| 2324   | Layout 1 | `147ae774603e`  |
| 2319   | Layout 1 | `147ae774603e`  |
| 2313   | Layout 1 | `147ae774603e`  |
| 2308   | Layout 1 | `147ae774603e`  |
| 2302   | Layout 1 | `147ae774603e`  |
| 2295   | Layout 1 | `147ae774603e`  |
| 2290   | Layout 1 | `147ae774603e`  |
| 2284   | Layout 1 | `147ae774603e`  |
| 2276   | Layout 1 | `147ae774603e`  |
| 2269   | Layout 1 | `147ae774603e`  |
| 2259   | Layout 1 | `147ae774603e`  |
| 2250   | Layout 1 | `147ae774603e`  |
| 2243   | Layout 1 | `147ae774603e`  |
| 2235   | Layout 1 | `147ae774603e`  |
| 2229   | Layout 1 | `147ae774603e`  |
| 2224   | Layout 1 | `147ae774603e`  |
| 2218   | Layout 1 | `147ae774603e`  |
| 2215   | Layout 1 | `147ae774603e`  |
| 2207   | Layout 1 | `147ae774603e`  |
| 2203   | Layout 1 | `147ae774603e`  |
| 2196   | Layout 1 | `147ae774603e`  |
| 2192   | Layout 1 | `147ae774603e`  |
| 2189   | Layout 1 | `147ae774603e`  |
| 2183   | Layout 1 | `147ae774603e`  |
| 2179   | Layout 1 | `147ae774603e`  |
| 2171   | Layout 1 | `147ae774603e`  |
| 2163   | Layout 1 | `147ae774603e`  |
| 2156   | Layout 1 | `147ae774603e`  |
| 2151   | Layout 1 | `147ae774603e`  |
| 2147   | Layout 1 | `147ae774603e`  |
| 2142   | Layout 1 | `147ae774603e`  |
| 2138   | Layout 1 | `147ae774603e`  |
| 2134   | Layout 1 | `147ae774603e`  |
| 2130   | Layout 1 | `147ae774603e`  |
| 2122   | Layout 1 | `147ae774603e`  |
| 2107   | Layout 1 | `147ae774603e`  |
| 2098   | Layout 1 | `147ae774603e`  |
| 2089   | Layout 1 | `147ae774603e`  |
| 2081   | Layout 1 | `147ae774603e`  |
| 2073   | Layout 1 | `147ae774603e`  |
| 2067   | Layout 1 | `147ae774603e`  |
| 2063   | Layout 1 | `147ae774603e`  |
| 2059   | Layout 1 | `147ae774603e`  |
| 2052   | Layout 1 | `147ae774603e`  |
| 2044   | Layout 1 | `147ae774603e`  |
| 2039   | Layout 1 | `147ae774603e`  |
| 2032   | Layout 1 | `147ae774603e`  |
| 2025   | Layout 1 | `147ae774603e`  |
| 2011   | Layout 1 | `147ae774603e`  |
| 2005   | Layout 1 | `147ae774603e`  |
| 2000   | Layout 1 | `147ae774603e`  |
| 1996   | Layout 1 | `147ae774603e`  |
| 1991   | Layout 1 | `147ae774603e`  |
| 1985   | Layout 1 | `147ae774603e`  |
| 1980   | Layout 1 | `147ae774603e`  |
| 1969   | Layout 1 | `147ae774603e`  |
| 1964   | Layout 1 | `147ae774603e`  |
| 1958   | Layout 1 | `147ae774603e`  |
| 1950   | Layout 1 | `147ae774603e`  |
| 1945   | Layout 1 | `147ae774603e`  |
| 1937   | Layout 1 | `147ae774603e`  |
| 1933   | Layout 1 | `147ae774603e`  |
| 1927   | Layout 1 | `147ae774603e`  |
| 1921   | Layout 1 | `147ae774603e`  |
| 1914   | Layout 1 | `147ae774603e`  |
| 1908   | Layout 1 | `147ae774603e`  |
| 1897   | Layout 1 | `147ae774603e`  |
| 1892   | Layout 1 | `147ae774603e`  |
| 1886   | Layout 1 | `147ae774603e`  |
| 1881   | Layout 1 | `147ae774603e`  |
| 1871   | Layout 1 | `147ae774603e`  |
| 1866   | Layout 1 | `147ae774603e`  |
| 1862   | Layout 1 | `147ae774603e`  |
| 1854   | Layout 1 | `147ae774603e`  |
| 1846   | Layout 1 | `147ae774603e`  |
| 1838   | Layout 1 | `147ae774603e`  |
| 1832   | Layout 1 | `147ae774603e`  |
| 1826   | Layout 1 | `147ae774603e`  |
| 1822   | Layout 1 | `147ae774603e`  |
| 1818   | Layout 1 | `147ae774603e`  |
| 1804   | Layout 1 | `147ae774603e`  |
| 1794   | Layout 1 | `147ae774603e`  |
| 1790   | Layout 1 | `147ae774603e`  |
| 1784   | Layout 1 | `147ae774603e`  |
| 1774   | Layout 1 | `147ae774603e`  |
| 1771   | Layout 1 | `147ae774603e`  |
| 1762   | Layout 1 | `147ae774603e`  |
| 1759   | Layout 1 | `147ae774603e`  |
| 1754   | Layout 1 | `147ae774603e`  |
| 1749   | Layout 1 | `147ae774603e`  |
| 1743   | Layout 1 | `147ae774603e`  |
| 1737   | Layout 1 | `147ae774603e`  |
| 1731   | Layout 1 | `147ae774603e`  |
| 1725   | Layout 1 | `147ae774603e`  |
| 1717   | Layout 1 | `147ae774603e`  |
| 1710   | Layout 1 | `147ae774603e`  |
| 1704   | Layout 1 | `147ae774603e`  |
| 1698   | Layout 1 | `147ae774603e`  |
| 1690   | Layout 1 | `147ae774603e`  |
| 1685   | Layout 1 | `147ae774603e`  |
| 1680   | Layout 1 | `147ae774603e`  |
| 1674   | Layout 1 | `147ae774603e`  |
| 1668   | Layout 1 | `147ae774603e`  |
| 1659   | Layout 1 | `147ae774603e`  |
| 1649   | Layout 1 | `147ae774603e`  |
| 1642   | Layout 1 | `147ae774603e`  |
| 1636   | Layout 1 | `147ae774603e`  |
| 1628   | Layout 1 | `147ae774603e`  |
| 1622   | Layout 1 | `147ae774603e`  |
| 1614   | Layout 1 | `147ae774603e`  |
| 1608   | Layout 1 | `147ae774603e`  |
| 1602   | Layout 1 | `147ae774603e`  |
| 1598   | Layout 1 | `147ae774603e`  |
| 1594   | Layout 1 | `147ae774603e`  |
| 1590   | Layout 1 | `147ae774603e`  |
| 1587   | Layout 1 | `147ae774603e`  |
| 1584   | Layout 1 | `147ae774603e`  |
| 1579   | Layout 1 | `147ae774603e`  |
| 1572   | Layout 1 | `147ae774603e`  |
| 1565   | Layout 1 | `147ae774603e`  |
| 1559   | Layout 1 | `147ae774603e`  |
| 1554   | Layout 1 | `147ae774603e`  |
| 1547   | Layout 1 | `147ae774603e`  |
| 1537   | Layout 1 | `147ae774603e`  |
| 1529   | Layout 1 | `147ae774603e`  |
| 1524   | Layout 1 | `147ae774603e`  |
| 1519   | Layout 1 | `147ae774603e`  |
| 1509   | Layout 1 | `147ae774603e`  |
| 1506   | Layout 1 | `147ae774603e`  |
| 1504   | Layout 1 | `147ae774603e`  |
| 1500   | Layout 1 | `147ae774603e`  |
| 1493   | Layout 1 | `147ae774603e`  |
| 1489   | Layout 1 | `147ae774603e`  |
| 1485   | Layout 1 | `147ae774603e`  |
| 1481   | Layout 1 | `147ae774603e`  |
| 1474   | Layout 1 | `147ae774603e`  |
| 1466   | Layout 1 | `147ae774603e`  |
| 1462   | Layout 1 | `147ae774603e`  |
| 1459   | Layout 1 | `147ae774603e`  |
| 1453   | Layout 1 | `147ae774603e`  |
| 1450   | Layout 1 | `147ae774603e`  |
| 1445   | Layout 1 | `147ae774603e`  |
| 1439   | Layout 1 | `147ae774603e`  |
| 1433   | Layout 1 | `147ae774603e`  |
| 1430   | Layout 1 | `147ae774603e`  |
| 1426   | Layout 1 | `147ae774603e`  |
| 1421   | Layout 1 | `147ae774603e`  |
| 1417   | Layout 1 | `147ae774603e`  |
| 1416   | Layout 1 | `147ae774603e`  |
| 1409   | Layout 1 | `147ae774603e`  |
| 1405   | Layout 1 | `147ae774603e`  |
| 1401   | Layout 1 | `147ae774603e`  |
| 1396   | Layout 1 | `147ae774603e`  |
| 1391   | Layout 1 | `147ae774603e`  |
| 1390   | Layout 1 | `147ae774603e`  |
| 1386   | Layout 1 | `147ae774603e`  |
| 1381   | Layout 1 | `147ae774603e`  |
| 1379   | Layout 1 | `147ae774603e`  |
| 1372   | Layout 1 | `147ae774603e`  |
| 1366   | Layout 1 | `147ae774603e`  |
| 1364   | Layout 1 | `147ae774603e`  |
| 1363   | Layout 1 | `147ae774603e`  |
| 1360   | Layout 1 | `147ae774603e`  |
| 1358   | Layout 1 | `147ae774603e`  |
| 1355   | Layout 1 | `147ae774603e`  |
| 1351   | Layout 1 | `147ae774603e`  |
| 1348   | Layout 1 | `147ae774603e`  |
| 1346   | Layout 1 | `147ae774603e`  |
| 1341   | Layout 1 | `147ae774603e`  |
| 1340   | Layout 1 | `147ae774603e`  |
| 1338   | Layout 1 | `147ae774603e`  |
| 1335   | Layout 1 | `147ae774603e`  |
| 1333   | Layout 1 | `147ae774603e`  |
| 1329   | Layout 1 | `147ae774603e`  |
| 1327   | Layout 1 | `147ae774603e`  |
| 1324   | Layout 1 | `147ae774603e`  |
| 1321   | Layout 1 | `147ae774603e`  |
| 1319   | Layout 1 | `147ae774603e`  |
| 1318   | Layout 1 | `147ae774603e`  |
| 1316   | Layout 1 | `147ae774603e`  |
| 1313   | Layout 1 | `147ae774603e`  |
| 1311   | Layout 1 | `147ae774603e`  |
| 1309   | Layout 1 | `147ae774603e`  |
| 1304   | Layout 1 | `147ae774603e`  |
| 1292   | Layout 1 | `147ae774603e`  |
| 1286   | Layout 1 | `147ae774603e`  |
| 1280   | Layout 1 | `147ae774603e`  |
| 1276   | Layout 1 | `147ae774603e`  |
| 1267   | Layout 1 | `147ae774603e`  |
| 1261   | Layout 1 | `147ae774603e`  |
| 1256   | Layout 1 | `147ae774603e`  |
| 1250   | Layout 1 | `147ae774603e`  |
| 1246   | Layout 1 | `147ae774603e`  |
| 1239   | Layout 1 | `147ae774603e`  |
| 1230   | Layout 1 | `147ae774603e`  |
| 1226   | Layout 1 | `147ae774603e`  |
| 1220   | Layout 1 | `147ae774603e`  |
| 1217   | Layout 1 | `147ae774603e`  |
| 1211   | Layout 1 | `147ae774603e`  |
| 1210   | Layout 1 | `147ae774603e`  |
| 1208   | Layout 1 | `147ae774603e`  |
| 1203   | Layout 1 | `147ae774603e`  |
| 1197   | Layout 1 | `147ae774603e`  |
| 1194   | Layout 1 | `147ae774603e`  |
| 1192   | Layout 1 | `147ae774603e`  |
| 1187   | Layout 1 | `147ae774603e`  |
| 1183   | Layout 1 | `147ae774603e`  |
| 1177   | Layout 1 | `147ae774603e`  |
| 1173   | Layout 1 | `147ae774603e`  |
| 1167   | Layout 1 | `147ae774603e`  |
| 1164   | Layout 1 | `147ae774603e`  |
| 1156   | Layout 1 | `147ae774603e`  |
| 1149   | Layout 1 | `147ae774603e`  |
| 1144   | Layout 1 | `147ae774603e`  |
| 1137   | Layout 1 | `147ae774603e`  |
| 1132   | Layout 1 | `147ae774603e`  |
| 1127   | Layout 1 | `147ae774603e`  |
| 1122   | Layout 1 | `147ae774603e`  |
| 1118   | Layout 1 | `147ae774603e`  |
| 1114   | No file  | `147ae774603e`  |
| 1109   | No file  | `147ae774603e`  |
| 1102   | No file  | `147ae774603e`  |
| 1096   | No file  | `147ae774603e`  |
| 1088   | No file  | `147ae774603e`  |
| 1081   | No file  | `147ae774603e`  |
| 1076   | No file  | `147ae774603e`  |
| 1069   | No file  | `147ae774603e`  |
| 1064   | No file  | `147ae774603e`  |
| 1058   | No file  | `147ae774603e`  |
| 1051   | No file  | `147ae774603e`  |
| 1044   | No file  | `147ae774603e`  |
| 1036   | No file  | `147ae774603e`  |
| 1026   | No file  | `147ae774603e`  |
| 1016   | No file  | `147ae774603e`  |
| 1009   | No file  | `147ae774603e`  |
| 1005   | No file  | `147ae774603e`  |
| 1000   | No file  | `147ae774603e`  |
| 998    | No file  | `147ae774603e`  |
| 990    | No file  | `147ae774603e`  |
| 979    | No file  | `147ae774603e`  |
| 972    | No file  | `147ae774603e`  |
| 963    | No file  | `147ae774603e`  |
| 955    | No file  | `147ae774603e`  |
| 946    | No file  | `147ae774603e`  |
| 938    | No file  | `147ae774603e`  |
| 927    | No file  | `147ae774603e`  |
| 911    | No file  | `147ae774603e`  |
| 904    | No file  | `147ae774603e`  |
| 899    | No file  | `147ae774603e`  |
| 894    | No file  | `147ae774603e`  |
| 885    | No file  | `147ae774603e`  |
| 879    | No file  | `147ae774603e`  |
| 872    | No file  | `147ae774603e`  |
| 864    | No file  | `147ae774603e`  |
| 855    | No file  | `147ae774603e`  |
| 853    | No file  | `147ae774603e`  |
| 845    | No file  | `147ae774603e`  |
| 837    | No file  | `147ae774603e`  |
| 829    | No file  | `147ae774603e`  |
| 822    | No file  | `147ae774603e`  |
| 814    | No file  | `147ae774603e`  |
| 805    | No file  | `147ae774603e`  |
| 794    | No file  | `147ae774603e`  |
| 787    | No file  | `147ae774603e`  |
| 780    | No file  | `147ae774603e`  |
| 771    | No file  | `147ae774603e`  |
| 760    | No file  | `147ae774603e`  |
| 748    | No file  | `147ae774603e`  |
| 741    | No file  | `147ae774603e`  |
| 736    | No file  | `147ae774603e`  |
| 731    | No file  | `147ae774603e`  |
| 723    | No file  | `147ae774603e`  |
| 711    | No file  | `147ae774603e`  |
| 707    | No file  | `147ae774603e`  |
| 697    | No file  | `147ae774603e`  |
| 689    | No file  | `147ae774603e`  |
| 683    | No file  | `147ae774603e`  |
| 678    | No file  | `147ae774603e`  |
| 670    | No file  | `147ae774603e`  |
| 661    | No file  | `147ae774603e`  |
| 656    | No file  | `147ae774603e`  |
| 652    | No file  | `147ae774603e`  |
| 643    | No file  | `147ae774603e`  |
| 637    | No file  | `147ae774603e`  |
| 630    | No file  | `147ae774603e`  |
| 627    | No file  | `147ae774603e`  |
| 621    | No file  | `147ae774603e`  |
| 617    | No file  | `147ae774603e`  |
| 615    | No file  | `147ae774603e`  |
| 606    | No file  | `147ae774603e`  |
| 599    | No file  | `147ae774603e`  |
| 592    | No file  | `147ae774603e`  |
| 586    | No file  | `147ae774603e`  |
| 577    | No file  | `147ae774603e`  |
| 569    | No file  | `147ae774603e`  |
| 561    | No file  | `147ae774603e`  |
| 554    | No file  | `147ae774603e`  |
| 542    | No file  | `147ae774603e`  |
| 532    | No file  | `147ae774603e`  |
| 531    | No file  | `147ae774603e`  |
| 526    | No file  | `147ae774603e`  |
| 521    | No file  | `147ae774603e`  |
| 517    | No file  | `147ae774603e`  |
| 510    | No file  | `147ae774603e`  |
| 508    | No file  | `147ae774603e`  |
| 504    | No file  | `147ae774603e`  |
| 497    | No file  | `147ae774603e`  |
| 491    | No file  | `147ae774603e`  |
| 485    | No file  | `147ae774603e`  |
| 478    | No file  | `147ae774603e`  |
| 472    | No file  | `147ae774603e`  |
| 466    | No file  | `147ae774603e`  |
| 457    | No file  | `147ae774603e`  |
| 452    | No file  | `147ae774603e`  |
| 449    | No file  | `147ae774603e`  |
| 435    | No file  | `147ae774603e`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (5 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u8   | object_kind   | Siege object kind; unique per row, see Object Kinds                |
| `+0x01` | u32  | character_key | `characterstatic.dbss` key of a building of that kind              |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16.

### Row (3 bytes)

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u8   | object_kind | |
| `+0x01` | u16  | character_key | |

## Object Kinds

The rows of client 3482 in file order, with the LOC type 6 name of the
character, and the character key the same kind has on client 1784.

| `object_kind` | `character_key` (client 3482) | Name                       | `character_key` (client 1784) |
| ------------- | ----------------------------- | -------------------------- | ----------------------------- |
| 19            | 12837                         | Supply Depot               | 12650                         |
| 3             | 12605                         | Barricade                  | 12605                         |
| 21            | 2046                          | Wooden Fence               | 2046                          |
| 18            | 12835                         | Enhanced Flame Tower       | 12642                         |
| 26            | 12839                         | Indomitable Flag Factory   | 12660                         |
| 12            | 12832                         | Elephant Nursery           | 12629                         |
| 20            | 12838                         | Wooden Fence Gate          | 12655                         |
| 17            | 12836                         | Big Hwacha                 | 12645                         |
| 11            | 12808                         | Cannon Observatory         | 12623                         |
| 10            | 12807                         | Recovery Center            | 12619                         |
| 24            | 12804                         | Large Siege Tower Factory  | 2050                          |
| 23            | 12803                         | Medium Siege Tower Factory | 2049                          |
| 22            | 12802                         | Defense Tower              | 2047                          |
| 29            | 12800                         | Ballista Workshop          | 2070                          |

## Field Names

The `SiegeObjectType_Name` sheet of the version 1784 server datasheets has
the columns `ObjectKind` and `RepCharacterIndex` (the representative
character) and two rows, `3, 12605` and `21, 2046`; both are rows of the
client 1784 file (2 of 2). The other 12 rows are not in any sheet: the
decompiled version 1784 server code (client 1784) has the error text
`CharacterStaticStatusManager::readFromBinary() siegeObjectKindListCache
Open Failed.`, so the file is read with the character table, as a cache of
one character per object kind.

The client Lua of client 3482 reads the rows with
`ToClient_getSiegeObjectKindCount()` and
`ToClient_getObjectStaticStatusByObjectKindbyIndex(index)`
(`panel_house_installationmode_warinfomation_all_1.luac`), which returns
the row's character; the window skips characters with
`isRoseWarSpawnCharacter()`.

## Notes

- Clients 1784 and 3482 hold the same 14 kinds in another order. The
  character of 12 kinds changed between them; the Barricade and the
  Wooden Fence kept theirs.
- The kinds overlap the `Type` column of the `SiegeObjectTotalLimit` sheet
  on client 1784 (`3`, `10`, `11`, `12`, `17`, `18`, `19`, `20`, `26`).
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/siegeobject_tables.py`:
  the object kind, then the character key with its name.

## Open Questions

### Object Kind Names

The decompiled version 1784 server code holds 24 `SiegeObjectType_*` names
(`SiegeObjectType_Baricade`, `SiegeObjectType_BaricadeDoor`, ...,
`SiegeObjectType_PlayerUpgradeBuilding`) but not their values, the 2016 PDB
has no `SiegeObjectType` enum, and the client Lua of client 3482 has no
`__eSiegeObjectType` constant. Which name belongs to which kind number is
open, so the preview shows the number and the character name.
