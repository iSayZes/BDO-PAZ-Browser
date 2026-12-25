# `hardcorecharacterstatstaticstatus.bss` Format

## Purpose

One stat body per class type, in the layout of the
[experience.bss](experience_bss.md) level records. The name ties it to the
Hardcore server (`ToClient_isHardCoreCharacter` in the client Lua), which LOC
type 37 says needs a level 60+ character on a normal server. On client 3464
every row equals the `experience.bss` level 60 body: AP `+1` and DP `+1`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes  | Records              | Row bytes |
| ------ | -------------- | --------------------------------------- | ------ | -------------------- | --------- |
| 2      | 3561 and later | `hardcorecharacterstatstaticstatus.bss` | 10,226 | 47 Stat Body, 47 Row | 216       |
| 1      | 3326 to 3537   | `hardcorecharacterstatstaticstatus.bss` | 9,474  | 47 Stat Body, 47 Row | 200       |

| Layout | File                                    | Known           | Unknown         |
| ------ | --------------------------------------- | --------------- | --------------- |
| 2      | `hardcorecharacterstatstaticstatus.bss` | 2,142 B (20.9%) | 8,084 B (79.1%) |
| 1      | `hardcorecharacterstatstaticstatus.bss` | 2,142 B (22.6%) | 7,332 B (77.4%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `736efffbdf44`  |
| 3537   | Layout 1             | `736efffbdf44`  |
| 3483   | Layout 1             | `03a03d9d9946`  |
| 3482   | Layout 1             | `736efffbdf44`  |
| 3474   | Layout 1             | `736efffbdf44`  |
| 3473   | Layout 1             | `736efffbdf44`  |
| 3464   | Layout 1             | `736efffbdf44`  |
| 3458   | Layout 1             | `736efffbdf44`  |
| 3454   | Layout 1             | `736efffbdf44`  |
| 3444   | Layout 1             | `736efffbdf44`  |
| 3435   | Layout 1             | `736efffbdf44`  |
| 3426   | Layout 1             | `736efffbdf44`  |
| 3418   | Layout 1             | `736efffbdf44`  |
| 3412   | Layout 1             | `736efffbdf44`  |
| 3402   | Layout 1             | `736efffbdf44`  |
| 3396   | Layout 1             | `736efffbdf44`  |
| 3387   | Layout 1             | `736efffbdf44`  |
| 3381   | Layout 1             | `736efffbdf44`  |
| 3373   | Layout 1             | `736efffbdf44`  |
| 3364   | Layout 1             | `736efffbdf44`  |
| 3356   | Layout 1             | `736efffbdf44`  |
| 3349   | Layout 1             | `736efffbdf44`  |
| 3342   | Layout 1             | `736efffbdf44`  |
| 3335   | Layout 1             | `736efffbdf44`  |
| 3326   | Layout 1             | `736efffbdf44`  |
| 3321   | No documented layout | `736efffbdf44`  |
| 3314   | No documented layout | `736efffbdf44`  |
| 3303   | No documented layout | `736efffbdf44`  |
| 3302   | No documented layout | `736efffbdf44`  |
| 3293   | No documented layout | `736efffbdf44`  |
| 3283   | No documented layout | `736efffbdf44`  |
| 3275   | No documented layout | `736efffbdf44`  |
| 3267   | No documented layout | `736efffbdf44`  |
| 3258   | No documented layout | `736efffbdf44`  |
| 3251   | No documented layout | `736efffbdf44`  |
| 3242   | No documented layout | `736efffbdf44`  |
| 3235   | No documented layout | `736efffbdf44`  |
| 3229   | No documented layout | `736efffbdf44`  |
| 3212   | No documented layout | `736efffbdf44`  |
| 3203   | No documented layout | `736efffbdf44`  |
| 3193   | No documented layout | `736efffbdf44`  |
| 3186   | No documented layout | `736efffbdf44`  |
| 3177   | No documented layout | `736efffbdf44`  |
| 3169   | No documented layout | `736efffbdf44`  |
| 3158   | No documented layout | `736efffbdf44`  |
| 3151   | No documented layout | `736efffbdf44`  |
| 3144   | No documented layout | `736efffbdf44`  |
| 3133   | No documented layout | `736efffbdf44`  |
| 3125   | No documented layout | `736efffbdf44`  |
| 3118   | No documented layout | `736efffbdf44`  |
| 3111   | No documented layout | `736efffbdf44`  |
| 3103   | No documented layout | `736efffbdf44`  |
| 3095   | No documented layout | `736efffbdf44`  |
| 3086   | No documented layout | `736efffbdf44`  |
| 3072   | No documented layout | `736efffbdf44`  |
| 3062   | No documented layout | `736efffbdf44`  |
| 3052   | No documented layout | `736efffbdf44`  |
| 3045   | No documented layout | `736efffbdf44`  |
| 3037   | No documented layout | `736efffbdf44`  |
| 3030   | No documented layout | `736efffbdf44`  |
| 3021   | No documented layout | `736efffbdf44`  |
| 3012   | No documented layout | `736efffbdf44`  |
| 3002   | No documented layout | `736efffbdf44`  |
| 2995   | No documented layout | `736efffbdf44`  |
| 2987   | No documented layout | `736efffbdf44`  |
| 2978   | No documented layout | `736efffbdf44`  |
| 2970   | No documented layout | `736efffbdf44`  |
| 2959   | No documented layout | `736efffbdf44`  |
| 2951   | No documented layout | `736efffbdf44`  |
| 2942   | No documented layout | `736efffbdf44`  |
| 2935   | No documented layout | `736efffbdf44`  |
| 2932   | No documented layout | `736efffbdf44`  |
| 2923   | No documented layout | `736efffbdf44`  |
| 2919   | No documented layout | `736efffbdf44`  |
| 2907   | No documented layout | `736efffbdf44`  |
| 2900   | No documented layout | `736efffbdf44`  |
| 2891   | No documented layout | `736efffbdf44`  |
| 2882   | No documented layout | `736efffbdf44`  |
| 2872   | No documented layout | `736efffbdf44`  |
| 2863   | No documented layout | `736efffbdf44`  |
| 2855   | No documented layout | `736efffbdf44`  |
| 2849   | No documented layout | `736efffbdf44`  |
| 2844   | No documented layout | `736efffbdf44`  |
| 2834   | No documented layout | `736efffbdf44`  |
| 2825   | No file              | `736efffbdf44`  |
| 2819   | No file              | `736efffbdf44`  |
| 2811   | No file              | `736efffbdf44`  |
| 2803   | No file              | `736efffbdf44`  |
| 2794   | No file              | `736efffbdf44`  |
| 2783   | No file              | `736efffbdf44`  |
| 2774   | No file              | `736efffbdf44`  |
| 2765   | No file              | `736efffbdf44`  |
| 2756   | No file              | `736efffbdf44`  |
| 2750   | No file              | `736efffbdf44`  |
| 2743   | No file              | `736efffbdf44`  |
| 2736   | No file              | `736efffbdf44`  |
| 2726   | No file              | `736efffbdf44`  |
| 2717   | No file              | `736efffbdf44`  |
| 2709   | No file              | `736efffbdf44`  |
| 2703   | No file              | `736efffbdf44`  |
| 2695   | No file              | `736efffbdf44`  |
| 2684   | No file              | `736efffbdf44`  |
| 2672   | No file              | `736efffbdf44`  |
| 2665   | No file              | `736efffbdf44`  |
| 2657   | No file              | `736efffbdf44`  |
| 2649   | No file              | `736efffbdf44`  |
| 2644   | No file              | `736efffbdf44`  |
| 2637   | No file              | `736efffbdf44`  |
| 2629   | No file              | `736efffbdf44`  |
| 2619   | No file              | `736efffbdf44`  |
| 2612   | No file              | `736efffbdf44`  |
| 2606   | No file              | `736efffbdf44`  |
| 2602   | No file              | `736efffbdf44`  |
| 2601   | No file              | `736efffbdf44`  |
| 2592   | No file              | `736efffbdf44`  |
| 2583   | No file              | `736efffbdf44`  |
| 2575   | No file              | `736efffbdf44`  |
| 2567   | No file              | `736efffbdf44`  |
| 2560   | No file              | `736efffbdf44`  |
| 2553   | No file              | `736efffbdf44`  |
| 2545   | No file              | `736efffbdf44`  |
| 2538   | No file              | `736efffbdf44`  |
| 2529   | No file              | `736efffbdf44`  |
| 2519   | No file              | `736efffbdf44`  |
| 2513   | No file              | `736efffbdf44`  |
| 2510   | No file              | `736efffbdf44`  |
| 2507   | No file              | `736efffbdf44`  |
| 2503   | No file              | `736efffbdf44`  |
| 2498   | No file              | `736efffbdf44`  |
| 2492   | No file              | `736efffbdf44`  |
| 2487   | No file              | `736efffbdf44`  |
| 2480   | No file              | `736efffbdf44`  |
| 2474   | No file              | `736efffbdf44`  |
| 2468   | No file              | `736efffbdf44`  |
| 2460   | No file              | `736efffbdf44`  |
| 2453   | No file              | `736efffbdf44`  |
| 2444   | No file              | `736efffbdf44`  |
| 2438   | No file              | `736efffbdf44`  |
| 2434   | No file              | `736efffbdf44`  |
| 2429   | No file              | `736efffbdf44`  |
| 2421   | No file              | `736efffbdf44`  |
| 2414   | No file              | `736efffbdf44`  |
| 2407   | No file              | `736efffbdf44`  |
| 2401   | No file              | `736efffbdf44`  |
| 2397   | No file              | `736efffbdf44`  |
| 2393   | No file              | `736efffbdf44`  |
| 2384   | No file              | `736efffbdf44`  |
| 2378   | No file              | `736efffbdf44`  |
| 2372   | No file              | `736efffbdf44`  |
| 2358   | No file              | `736efffbdf44`  |
| 2352   | No file              | `736efffbdf44`  |
| 2347   | No file              | `736efffbdf44`  |
| 2343   | No file              | `736efffbdf44`  |
| 2335   | No file              | `736efffbdf44`  |
| 2327   | No file              | `736efffbdf44`  |
| 2324   | No file              | `736efffbdf44`  |
| 2319   | No file              | `736efffbdf44`  |
| 2313   | No file              | `736efffbdf44`  |
| 2308   | No file              | `736efffbdf44`  |
| 2302   | No file              | `736efffbdf44`  |
| 2295   | No file              | `736efffbdf44`  |
| 2290   | No file              | `736efffbdf44`  |
| 2284   | No file              | `736efffbdf44`  |
| 2276   | No file              | `736efffbdf44`  |
| 2269   | No file              | `736efffbdf44`  |
| 2259   | No file              | `736efffbdf44`  |
| 2250   | No file              | `736efffbdf44`  |
| 2243   | No file              | `736efffbdf44`  |
| 2235   | No file              | `736efffbdf44`  |
| 2229   | No file              | `736efffbdf44`  |
| 2224   | No file              | `736efffbdf44`  |
| 2218   | No file              | `736efffbdf44`  |
| 2215   | No file              | `736efffbdf44`  |
| 2207   | No file              | `736efffbdf44`  |
| 2203   | No file              | `736efffbdf44`  |
| 2196   | No file              | `736efffbdf44`  |
| 2192   | No file              | `736efffbdf44`  |
| 2189   | No file              | `736efffbdf44`  |
| 2183   | No file              | `736efffbdf44`  |
| 2179   | No file              | `736efffbdf44`  |
| 2171   | No file              | `736efffbdf44`  |
| 2163   | No file              | `736efffbdf44`  |
| 2156   | No file              | `736efffbdf44`  |
| 2151   | No file              | `736efffbdf44`  |
| 2147   | No file              | `736efffbdf44`  |
| 2142   | No file              | `736efffbdf44`  |
| 2138   | No file              | `736efffbdf44`  |
| 2134   | No file              | `736efffbdf44`  |
| 2130   | No file              | `736efffbdf44`  |
| 2122   | No file              | `736efffbdf44`  |
| 2107   | No file              | `736efffbdf44`  |
| 2098   | No file              | `736efffbdf44`  |
| 2089   | No file              | `736efffbdf44`  |
| 2081   | No file              | `736efffbdf44`  |
| 2073   | No file              | `736efffbdf44`  |
| 2067   | No file              | `736efffbdf44`  |
| 2063   | No file              | `736efffbdf44`  |
| 2059   | No file              | `736efffbdf44`  |
| 2052   | No file              | `736efffbdf44`  |
| 2044   | No file              | `736efffbdf44`  |
| 2039   | No file              | `736efffbdf44`  |
| 2032   | No file              | `736efffbdf44`  |
| 2025   | No file              | `736efffbdf44`  |
| 2011   | No file              | `736efffbdf44`  |
| 2005   | No file              | `736efffbdf44`  |
| 2000   | No file              | `736efffbdf44`  |
| 1996   | No file              | `736efffbdf44`  |
| 1991   | No file              | `736efffbdf44`  |
| 1985   | No file              | `736efffbdf44`  |
| 1980   | No file              | `736efffbdf44`  |
| 1969   | No file              | `736efffbdf44`  |
| 1964   | No file              | `736efffbdf44`  |
| 1958   | No file              | `736efffbdf44`  |
| 1950   | No file              | `736efffbdf44`  |
| 1945   | No file              | `736efffbdf44`  |
| 1937   | No file              | `736efffbdf44`  |
| 1933   | No file              | `736efffbdf44`  |
| 1927   | No file              | `736efffbdf44`  |
| 1921   | No file              | `736efffbdf44`  |
| 1914   | No file              | `736efffbdf44`  |
| 1908   | No file              | `736efffbdf44`  |
| 1897   | No file              | `736efffbdf44`  |
| 1892   | No file              | `736efffbdf44`  |
| 1886   | No file              | `736efffbdf44`  |
| 1881   | No file              | `736efffbdf44`  |
| 1871   | No file              | `736efffbdf44`  |
| 1866   | No file              | `736efffbdf44`  |
| 1862   | No file              | `736efffbdf44`  |
| 1854   | No file              | `736efffbdf44`  |
| 1846   | No file              | `736efffbdf44`  |
| 1838   | No file              | `736efffbdf44`  |
| 1832   | No file              | `736efffbdf44`  |
| 1826   | No file              | `736efffbdf44`  |
| 1822   | No file              | `736efffbdf44`  |
| 1818   | No file              | `736efffbdf44`  |
| 1804   | No file              | `736efffbdf44`  |
| 1794   | No file              | `736efffbdf44`  |
| 1790   | No file              | `736efffbdf44`  |
| 1784   | No file              | `736efffbdf44`  |
| 1774   | No file              | `736efffbdf44`  |
| 1771   | No file              | `736efffbdf44`  |
| 1762   | No file              | `736efffbdf44`  |
| 1759   | No file              | `736efffbdf44`  |
| 1754   | No file              | `736efffbdf44`  |
| 1749   | No file              | `736efffbdf44`  |
| 1743   | No file              | `736efffbdf44`  |
| 1737   | No file              | `736efffbdf44`  |
| 1731   | No file              | `736efffbdf44`  |
| 1725   | No file              | `736efffbdf44`  |
| 1717   | No file              | `736efffbdf44`  |
| 1710   | No file              | `736efffbdf44`  |
| 1704   | No file              | `736efffbdf44`  |
| 1698   | No file              | `736efffbdf44`  |
| 1690   | No file              | `736efffbdf44`  |
| 1685   | No file              | `736efffbdf44`  |
| 1680   | No file              | `736efffbdf44`  |
| 1674   | No file              | `736efffbdf44`  |
| 1668   | No file              | `736efffbdf44`  |
| 1659   | No file              | `736efffbdf44`  |
| 1649   | No file              | `736efffbdf44`  |
| 1642   | No file              | `736efffbdf44`  |
| 1636   | No file              | `736efffbdf44`  |
| 1628   | No file              | `736efffbdf44`  |
| 1622   | No file              | `736efffbdf44`  |
| 1614   | No file              | `736efffbdf44`  |
| 1608   | No file              | `736efffbdf44`  |
| 1602   | No file              | `736efffbdf44`  |
| 1598   | No file              | `736efffbdf44`  |
| 1594   | No file              | `736efffbdf44`  |
| 1590   | No file              | `736efffbdf44`  |
| 1587   | No file              | `736efffbdf44`  |
| 1584   | No file              | `736efffbdf44`  |
| 1579   | No file              | `736efffbdf44`  |
| 1572   | No file              | `736efffbdf44`  |
| 1565   | No file              | `736efffbdf44`  |
| 1559   | No file              | `736efffbdf44`  |
| 1554   | No file              | `736efffbdf44`  |
| 1547   | No file              | `736efffbdf44`  |
| 1537   | No file              | `736efffbdf44`  |
| 1529   | No file              | `736efffbdf44`  |
| 1524   | No file              | `736efffbdf44`  |
| 1519   | No file              | `736efffbdf44`  |
| 1509   | No file              | `736efffbdf44`  |
| 1506   | No file              | `736efffbdf44`  |
| 1504   | No file              | `736efffbdf44`  |
| 1500   | No file              | `736efffbdf44`  |
| 1493   | No file              | `736efffbdf44`  |
| 1489   | No file              | `736efffbdf44`  |
| 1485   | No file              | `736efffbdf44`  |
| 1481   | No file              | `736efffbdf44`  |
| 1474   | No file              | `736efffbdf44`  |
| 1466   | No file              | `736efffbdf44`  |
| 1462   | No file              | `736efffbdf44`  |
| 1459   | No file              | `736efffbdf44`  |
| 1453   | No file              | `736efffbdf44`  |
| 1450   | No file              | `736efffbdf44`  |
| 1445   | No file              | `736efffbdf44`  |
| 1439   | No file              | `736efffbdf44`  |
| 1433   | No file              | `736efffbdf44`  |
| 1430   | No file              | `736efffbdf44`  |
| 1426   | No file              | `736efffbdf44`  |
| 1421   | No file              | `736efffbdf44`  |
| 1417   | No file              | `736efffbdf44`  |
| 1416   | No file              | `736efffbdf44`  |
| 1409   | No file              | `736efffbdf44`  |
| 1405   | No file              | `736efffbdf44`  |
| 1401   | No file              | `736efffbdf44`  |
| 1396   | No file              | `736efffbdf44`  |
| 1391   | No file              | `736efffbdf44`  |
| 1390   | No file              | `736efffbdf44`  |
| 1386   | No file              | `736efffbdf44`  |
| 1381   | No file              | `736efffbdf44`  |
| 1379   | No file              | `736efffbdf44`  |
| 1372   | No file              | `736efffbdf44`  |
| 1366   | No file              | `736efffbdf44`  |
| 1364   | No file              | `736efffbdf44`  |
| 1363   | No file              | `736efffbdf44`  |
| 1360   | No file              | `736efffbdf44`  |
| 1358   | No file              | `736efffbdf44`  |
| 1355   | No file              | `736efffbdf44`  |
| 1351   | No file              | `736efffbdf44`  |
| 1348   | No file              | `736efffbdf44`  |
| 1346   | No file              | `736efffbdf44`  |
| 1341   | No file              | `736efffbdf44`  |
| 1340   | No file              | `736efffbdf44`  |
| 1338   | No file              | `736efffbdf44`  |
| 1335   | No file              | `736efffbdf44`  |
| 1333   | No file              | `736efffbdf44`  |
| 1329   | No file              | `736efffbdf44`  |
| 1327   | No file              | `736efffbdf44`  |
| 1324   | No file              | `736efffbdf44`  |
| 1321   | No file              | `736efffbdf44`  |
| 1319   | No file              | `736efffbdf44`  |
| 1318   | No file              | `736efffbdf44`  |
| 1316   | No file              | `736efffbdf44`  |
| 1313   | No file              | `736efffbdf44`  |
| 1311   | No file              | `736efffbdf44`  |
| 1309   | No file              | `736efffbdf44`  |
| 1304   | No file              | `736efffbdf44`  |
| 1292   | No file              | `736efffbdf44`  |
| 1286   | No file              | `736efffbdf44`  |
| 1280   | No file              | `736efffbdf44`  |
| 1276   | No file              | `736efffbdf44`  |
| 1267   | No file              | `736efffbdf44`  |
| 1261   | No file              | `736efffbdf44`  |
| 1256   | No file              | `736efffbdf44`  |
| 1250   | No file              | `736efffbdf44`  |
| 1246   | No file              | `736efffbdf44`  |
| 1239   | No file              | `736efffbdf44`  |
| 1230   | No file              | `736efffbdf44`  |
| 1226   | No file              | `736efffbdf44`  |
| 1220   | No file              | `736efffbdf44`  |
| 1217   | No file              | `736efffbdf44`  |
| 1211   | No file              | `736efffbdf44`  |
| 1210   | No file              | `736efffbdf44`  |
| 1208   | No file              | `736efffbdf44`  |
| 1203   | No file              | `736efffbdf44`  |
| 1197   | No file              | `736efffbdf44`  |
| 1194   | No file              | `736efffbdf44`  |
| 1192   | No file              | `736efffbdf44`  |
| 1187   | No file              | `736efffbdf44`  |
| 1183   | No file              | `736efffbdf44`  |
| 1177   | No file              | `736efffbdf44`  |
| 1173   | No file              | `736efffbdf44`  |
| 1167   | No file              | `736efffbdf44`  |
| 1164   | No file              | `736efffbdf44`  |
| 1156   | No file              | `736efffbdf44`  |
| 1149   | No file              | `736efffbdf44`  |
| 1144   | No file              | `736efffbdf44`  |
| 1137   | No file              | `736efffbdf44`  |
| 1132   | No file              | `736efffbdf44`  |
| 1127   | No file              | `736efffbdf44`  |
| 1122   | No file              | `736efffbdf44`  |
| 1118   | No file              | `736efffbdf44`  |
| 1114   | No file              | `736efffbdf44`  |
| 1109   | No file              | `736efffbdf44`  |
| 1102   | No file              | `736efffbdf44`  |
| 1096   | No file              | `736efffbdf44`  |
| 1088   | No file              | `736efffbdf44`  |
| 1081   | No file              | `736efffbdf44`  |
| 1076   | No file              | `736efffbdf44`  |
| 1069   | No file              | `736efffbdf44`  |
| 1064   | No file              | `736efffbdf44`  |
| 1058   | No file              | `736efffbdf44`  |
| 1051   | No file              | `736efffbdf44`  |
| 1044   | No file              | `736efffbdf44`  |
| 1036   | No file              | `736efffbdf44`  |
| 1026   | No file              | `736efffbdf44`  |
| 1016   | No file              | `736efffbdf44`  |
| 1009   | No file              | `736efffbdf44`  |
| 1005   | No file              | `736efffbdf44`  |
| 1000   | No file              | `736efffbdf44`  |
| 998    | No file              | `736efffbdf44`  |
| 990    | No file              | `736efffbdf44`  |
| 979    | No file              | `736efffbdf44`  |
| 972    | No file              | `736efffbdf44`  |
| 963    | No file              | `736efffbdf44`  |
| 955    | No file              | `736efffbdf44`  |
| 946    | No file              | `736efffbdf44`  |
| 938    | No file              | `736efffbdf44`  |
| 927    | No file              | `736efffbdf44`  |
| 911    | No file              | `736efffbdf44`  |
| 904    | No file              | `736efffbdf44`  |
| 899    | No file              | `736efffbdf44`  |
| 894    | No file              | `736efffbdf44`  |
| 885    | No file              | `736efffbdf44`  |
| 879    | No file              | `736efffbdf44`  |
| 872    | No file              | `736efffbdf44`  |
| 864    | No file              | `736efffbdf44`  |
| 855    | No file              | `736efffbdf44`  |
| 853    | No file              | `736efffbdf44`  |
| 845    | No file              | `736efffbdf44`  |
| 837    | No file              | `736efffbdf44`  |
| 829    | No file              | `736efffbdf44`  |
| 822    | No file              | `736efffbdf44`  |
| 814    | No file              | `736efffbdf44`  |
| 805    | No file              | `736efffbdf44`  |
| 794    | No file              | `736efffbdf44`  |
| 787    | No file              | `736efffbdf44`  |
| 780    | No file              | `736efffbdf44`  |
| 771    | No file              | `736efffbdf44`  |
| 760    | No file              | `736efffbdf44`  |
| 748    | No file              | `736efffbdf44`  |
| 741    | No file              | `736efffbdf44`  |
| 736    | No file              | `736efffbdf44`  |
| 731    | No file              | `736efffbdf44`  |
| 723    | No file              | `736efffbdf44`  |
| 711    | No file              | `736efffbdf44`  |
| 707    | No file              | `736efffbdf44`  |
| 697    | No file              | `736efffbdf44`  |
| 689    | No file              | `736efffbdf44`  |
| 683    | No file              | `736efffbdf44`  |
| 678    | No file              | `736efffbdf44`  |
| 670    | No file              | `736efffbdf44`  |
| 661    | No file              | `736efffbdf44`  |
| 656    | No file              | `736efffbdf44`  |
| 652    | No file              | `736efffbdf44`  |
| 643    | No file              | `736efffbdf44`  |
| 637    | No file              | `736efffbdf44`  |
| 630    | No file              | `736efffbdf44`  |
| 627    | No file              | `736efffbdf44`  |
| 621    | No file              | `736efffbdf44`  |
| 617    | No file              | `736efffbdf44`  |
| 615    | No file              | `736efffbdf44`  |
| 606    | No file              | `736efffbdf44`  |
| 599    | No file              | `736efffbdf44`  |
| 592    | No file              | `736efffbdf44`  |
| 586    | No file              | `736efffbdf44`  |
| 577    | No file              | `736efffbdf44`  |
| 569    | No file              | `736efffbdf44`  |
| 561    | No file              | `736efffbdf44`  |
| 554    | No file              | `736efffbdf44`  |
| 542    | No file              | `736efffbdf44`  |
| 532    | No file              | `736efffbdf44`  |
| 531    | No file              | `736efffbdf44`  |
| 526    | No file              | `736efffbdf44`  |
| 521    | No file              | `736efffbdf44`  |
| 517    | No file              | `736efffbdf44`  |
| 510    | No file              | `736efffbdf44`  |
| 508    | No file              | `736efffbdf44`  |
| 504    | No file              | `736efffbdf44`  |
| 497    | No file              | `736efffbdf44`  |
| 491    | No file              | `736efffbdf44`  |
| 485    | No file              | `736efffbdf44`  |
| 478    | No file              | `736efffbdf44`  |
| 472    | No file              | `736efffbdf44`  |
| 466    | No file              | `736efffbdf44`  |
| 457    | No file              | `736efffbdf44`  |
| 452    | No file              | `736efffbdf44`  |
| 449    | No file              | `736efffbdf44`  |
| 435    | No file              | `736efffbdf44`  |

<!-- versions:end -->

## Companion Files

The file is self-contained. The handler reads class names through the shared
LOC lookup:

| File                  | Required | Role                                              |
| --------------------- | -------- | ------------------------------------------------- |
| `languagedata_en.loc` | Optional | Class names (LOC type 21, `str_id1` = class type) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 added 16 bytes to the Stat Body: 8 zero bytes before
`max_varied_speed` and 8 after it. Without them, all 47 rows are the same on
clients 3537 and 3561. The hex in an `unknown_<hex>` name is the offset in
Layout 1, and `unknown_layout_3_78` has its name from the `experience.bss`
layouts.

### File Layout

A PABR file with no row count after the magic: the rows start at `+0x04`
and fill the space up to the string table.

| Offset              | Type               | Field        | Notes                                                  |
| ------------------- | ------------------ | ------------ | ------------------------------------------------------ |
| `+0x00`             | char[4]            | magic        | ASCII `PABR`                                           |
| `+0x04`             | Row[..table_start] | rows         | 47 rows (class types 0 to 46) on client 3464; see Row  |
| `rows+0x00`         | String Table       | string_table | See String Table                                       |
| `EOF-0x08`          | u32                | table_start  | Offset of the string table, where the rows end         |
| `EOF-0x04`          | u32                | zero         | Always 0                                               |

The
string table holds one wide string, `1D1`, as in `experience.bss`.

### Row (217 bytes)

Fields are unaligned.

| Offset  | Type      | Field      | Notes                                                        |
| ------- | --------- | ---------- | ------------------------------------------------------------ |
| `+0x00` | u8        | class_type | Equals the row index; the class type `getClassType()` returns |
| `+0x01` | Stat Body | stats      | The [experience.bss](experience_bss.md) Stat Body            |

The body fields (`max_hp`, `max_mp`, the luck and speed limits, the
`unknown_*` fields, `ap_bonus` and `dp_bonus`) keep the names and the body-relative offsets of the
`experience.bss` Stat Body table; `max_hp` and `max_mp` hold the `1.0` and `1`
placeholders here too.

### Stat Body (216 bytes)

The [experience.bss](experience_bss.md) Stat Body, read by
`_bss/experience/stat_body.py`. Offsets are from the start of the body, `+0x01`
in a row.

| Offset  | Type      | Field               | Notes                                     |
| ------- | --------- | ------------------- | ----------------------------------------- |
| `+0x00` | bytes[4]  | unknown_00          | Always `0` (client 3464)                  |
| `+0x04` | f32       | max_hp              | `1.0` placeholder                         |
| `+0x08` | u32       | max_mp              | `1` placeholder                           |
| `+0x0C` | bytes[20] | unknown_0c          | Always `0` (client 3464)                  |
| `+0x20` | f32       | unknown_20          | `1.0` on every row (client 3464)          |
| `+0x24` | bytes[20] | unknown_24          | Always `0` (client 3464)                  |
| `+0x38` | u32       | max_critical_rate   | `0` on every row (client 3464)            |
| `+0x3C` | u32       | max_drop_item_luck  | `5` on every row (client 3464)            |
| `+0x40` | u32       | max_fishing_luck    | `5` on every row (client 3464)            |
| `+0x44` | u32       | max_collection_luck | `5` on every row (client 3464)            |
| `+0x48` | bytes[8]  | unknown_48          | Always `0` (client 3464)                  |
| `+0x50` | f32       | unknown_50          | `1.0` on every row (client 3464)          |
| `+0x54` | bytes[24] | unknown_54          | Always `0` (client 3464)                  |
| `+0x6C` | u32[3]    | max_varied_speed    | Attack, movement and casting speed limits; `5, 5, 5` on every row (client 3464) |
| `+0x78` | bytes[8] | unknown_layout_3_78 | Always `0` (client 3561) |
| `+0x80` | f32       | unknown_70          | `1.0` on every row (client 3464)          |
| `+0x84` | f32       | ap_bonus            | AP `+1` on every row (client 3464)        |
| `+0x88` | f32       | dp_bonus            | DP `+1` on every row (client 3464)        |
| `+0x8C` | bytes[76] | unknown_7c          | Always `0` (client 3464)                  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                      |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries                    |

## Layout 1

The Stat Body is 200 bytes, so a row is 201 bytes. The file has no row count.
The parser tells the layouts apart by `class_type`, which counts up from `0`.

### Row (201 bytes)

| Offset  | Type      | Field      | Notes                                                        |
| ------- | --------- | ---------- | ------------------------------------------------------------ |
| `+0x00` | u8        | class_type | |
| `+0x01` | Stat Body | stats | |

### Stat Body (200 bytes)

| Offset  | Type      | Field               | Notes                                     |
| ------- | --------- | ------------------- | ----------------------------------------- |
| `+0x00` | bytes[4]  | unknown_00 | |
| `+0x04` | f32       | max_hp | |
| `+0x08` | u32       | max_mp | |
| `+0x0C` | bytes[20] | unknown_0c | |
| `+0x20` | f32       | unknown_20 | |
| `+0x24` | bytes[20] | unknown_24 | |
| `+0x38` | u32       | max_critical_rate | |
| `+0x3C` | u32       | max_drop_item_luck | |
| `+0x40` | u32       | max_fishing_luck | |
| `+0x44` | u32       | max_collection_luck | |
| `+0x48` | bytes[8]  | unknown_48 | |
| `+0x50` | f32       | unknown_50 | |
| `+0x54` | bytes[16] | unknown_54 | |
| `+0x64` | u32[3]    | max_varied_speed | |
| `+0x70` | f32       | unknown_70 | |
| `+0x74` | f32       | ap_bonus | |
| `+0x78` | f32       | dp_bonus | |
| `+0x7C` | bytes[76] | unknown_7c | |

## Notes

- On client 3464 all 47 bodies are byte-identical and equal the
  `experience.bss` level 60 to 130 body, the one with both bonuses.
- The table has a row for every class type, while the LOC type 37 server
  text (id `970407542`) opens Hardcore characters to four classes: Warrior,
  Ranger, Sorceress and Berserker. The class list that
  `ToClient_getHardCorePossbieClassFromIndex()` returns in
  `panel_lobby_classselect_renew.lua` is the `possible_class_types` list of
  [`hardcorechanneletcoptionstaticstatus.bss`](hardcorechanneletcoptionstaticstatus_bss.md),
  29 class types on client 3474.
- The two `5, 5, 5` triads are the drop item, fishing and collection luck
  limits and `max_varied_speed`, named in the
  [experience.bss](experience_bss.md#field-names) Field Names.
- bdo-data-extractor describes the same 201-byte rows and the level 60
  match.
- The parser is `_bss/hardcorecharacterstatstaticstatus/parser.py`; it reads
  the body through `_bss/experience/stat_body.py`.

## Open Questions

### What Reads the Table

No client Lua names the file or a function that returns its values. The
Hardcore basic info panel (`panel_characterinfo_hardcore_basic_all_3.lua`,
`FromClient_CharInfoBasic_HardCore_All_BattleStatUpdate`) shows total AP and
DP through `ToClient_getOffence()` and `ToClient_getDefence()`, the same
getters the normal panel calls, so a Hardcore character's totals do not show
whether the server adds this row in place of the `experience.bss` record.
Garmoth's Hardcore PvP Server guide (pre-season, March 2025) lists a level 63
start and Combat EXP as unavailable. Level 63 falls in the `experience.bss`
level 60 to 130 range, whose body equals every row here, so both readings give
the same AP and DP. The client data holds no starting level: the lobby reads
the entry level from `ToClient_isHardCoreChannelEnterPossibleLevel()`.
