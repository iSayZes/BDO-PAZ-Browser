# `questgroup.dbss` Format

## Purpose

Quest grouping table. Each record names a quest chain/group in Korean and lists the `quest.dbss` quest IDs that belong to that group. Clients up to 2059 also have `questgroupoffset.dbss`, which lists where every record sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes | Records                                | Row bytes |
| ------ | -------------- | ----------------------- | ----- | -------------------------------------- | --------- |
| 1      | 1220 and later | `questgroup.dbss`       | 5,918 | 110 Quest Group Record, 474 Quest Link | 4         |
| 1      | 1220 and later | `questgroupoffset.dbss` | 1,144 | 114 Offset Row                         | 10        |

| Layout | File                    | Known            | Unknown      |
| ------ | ----------------------- | ---------------- | ------------ |
| 1      | `questgroup.dbss`       | 5,478 B (92.6%)  | 440 B (7.4%) |
| 1      | `questgroupoffset.dbss` | 1,144 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 1 | `a098dc844213`  |
| 3537   | Layout 1 | `a098dc844213`  |
| 3483   | Layout 1 | `a098dc844213`  |
| 3482   | Layout 1 | `a098dc844213`  |
| 3474   | Layout 1 | `a098dc844213`  |
| 3473   | Layout 1 | `a098dc844213`  |
| 3464   | Layout 1 | `a098dc844213`  |
| 3458   | Layout 1 | `a098dc844213`  |
| 3454   | Layout 1 | `a098dc844213`  |
| 3444   | Layout 1 | `a098dc844213`  |
| 3435   | Layout 1 | `a098dc844213`  |
| 3426   | Layout 1 | `a098dc844213`  |
| 3418   | Layout 1 | `a098dc844213`  |
| 3412   | Layout 1 | `a098dc844213`  |
| 3402   | Layout 1 | `a098dc844213`  |
| 3396   | Layout 1 | `a098dc844213`  |
| 3387   | Layout 1 | `a098dc844213`  |
| 3381   | Layout 1 | `a098dc844213`  |
| 3373   | Layout 1 | `a098dc844213`  |
| 3364   | Layout 1 | `a098dc844213`  |
| 3356   | Layout 1 | `a098dc844213`  |
| 3349   | Layout 1 | `a098dc844213`  |
| 3342   | Layout 1 | `a098dc844213`  |
| 3335   | Layout 1 | `a098dc844213`  |
| 3326   | Layout 1 | `a098dc844213`  |
| 3321   | Layout 1 | `a098dc844213`  |
| 3314   | Layout 1 | `a098dc844213`  |
| 3303   | Layout 1 | `a098dc844213`  |
| 3302   | Layout 1 | `a098dc844213`  |
| 3293   | Layout 1 | `a098dc844213`  |
| 3283   | Layout 1 | `a098dc844213`  |
| 3275   | Layout 1 | `a098dc844213`  |
| 3267   | Layout 1 | `a098dc844213`  |
| 3258   | Layout 1 | `a098dc844213`  |
| 3251   | Layout 1 | `a098dc844213`  |
| 3242   | Layout 1 | `a098dc844213`  |
| 3235   | Layout 1 | `a098dc844213`  |
| 3229   | Layout 1 | `a098dc844213`  |
| 3212   | Layout 1 | `a098dc844213`  |
| 3203   | Layout 1 | `a098dc844213`  |
| 3193   | Layout 1 | `a098dc844213`  |
| 3186   | Layout 1 | `a098dc844213`  |
| 3177   | Layout 1 | `a098dc844213`  |
| 3169   | Layout 1 | `a098dc844213`  |
| 3158   | Layout 1 | `a098dc844213`  |
| 3151   | Layout 1 | `a098dc844213`  |
| 3144   | Layout 1 | `a098dc844213`  |
| 3133   | Layout 1 | `a098dc844213`  |
| 3125   | Layout 1 | `a098dc844213`  |
| 3118   | Layout 1 | `a098dc844213`  |
| 3111   | Layout 1 | `a098dc844213`  |
| 3103   | Layout 1 | `a098dc844213`  |
| 3095   | Layout 1 | `a098dc844213`  |
| 3086   | Layout 1 | `a098dc844213`  |
| 3072   | Layout 1 | `a098dc844213`  |
| 3062   | Layout 1 | `a098dc844213`  |
| 3052   | Layout 1 | `a098dc844213`  |
| 3045   | Layout 1 | `a098dc844213`  |
| 3037   | Layout 1 | `a098dc844213`  |
| 3030   | Layout 1 | `a098dc844213`  |
| 3021   | Layout 1 | `a098dc844213`  |
| 3012   | Layout 1 | `a098dc844213`  |
| 3002   | Layout 1 | `a098dc844213`  |
| 2995   | Layout 1 | `a098dc844213`  |
| 2987   | Layout 1 | `a098dc844213`  |
| 2978   | Layout 1 | `a098dc844213`  |
| 2970   | Layout 1 | `a098dc844213`  |
| 2959   | Layout 1 | `a098dc844213`  |
| 2951   | Layout 1 | `a098dc844213`  |
| 2942   | Layout 1 | `a098dc844213`  |
| 2935   | Layout 1 | `a098dc844213`  |
| 2932   | Layout 1 | `a098dc844213`  |
| 2923   | Layout 1 | `a098dc844213`  |
| 2919   | Layout 1 | `a098dc844213`  |
| 2907   | Layout 1 | `a098dc844213`  |
| 2900   | Layout 1 | `a098dc844213`  |
| 2891   | Layout 1 | `a098dc844213`  |
| 2882   | Layout 1 | `a098dc844213`  |
| 2872   | Layout 1 | `a098dc844213`  |
| 2863   | Layout 1 | `a098dc844213`  |
| 2855   | Layout 1 | `a098dc844213`  |
| 2849   | Layout 1 | `a098dc844213`  |
| 2844   | Layout 1 | `a098dc844213`  |
| 2834   | Layout 1 | `a098dc844213`  |
| 2825   | Layout 1 | `a098dc844213`  |
| 2819   | Layout 1 | `a098dc844213`  |
| 2811   | Layout 1 | `a098dc844213`  |
| 2803   | Layout 1 | `a098dc844213`  |
| 2794   | Layout 1 | `a098dc844213`  |
| 2783   | Layout 1 | `a098dc844213`  |
| 2774   | Layout 1 | `a098dc844213`  |
| 2765   | Layout 1 | `a098dc844213`  |
| 2756   | Layout 1 | `a098dc844213`  |
| 2750   | Layout 1 | `a098dc844213`  |
| 2743   | Layout 1 | `a098dc844213`  |
| 2736   | Layout 1 | `a098dc844213`  |
| 2726   | Layout 1 | `a098dc844213`  |
| 2717   | Layout 1 | `a098dc844213`  |
| 2709   | Layout 1 | `a098dc844213`  |
| 2703   | Layout 1 | `a098dc844213`  |
| 2695   | Layout 1 | `a098dc844213`  |
| 2684   | Layout 1 | `a098dc844213`  |
| 2672   | Layout 1 | `a098dc844213`  |
| 2665   | Layout 1 | `a098dc844213`  |
| 2657   | Layout 1 | `a098dc844213`  |
| 2649   | Layout 1 | `a098dc844213`  |
| 2644   | Layout 1 | `a098dc844213`  |
| 2637   | Layout 1 | `a098dc844213`  |
| 2629   | Layout 1 | `a098dc844213`  |
| 2619   | Layout 1 | `a098dc844213`  |
| 2612   | Layout 1 | `a098dc844213`  |
| 2606   | Layout 1 | `a098dc844213`  |
| 2602   | Layout 1 | `a098dc844213`  |
| 2601   | Layout 1 | `a098dc844213`  |
| 2592   | Layout 1 | `a098dc844213`  |
| 2583   | Layout 1 | `a098dc844213`  |
| 2575   | Layout 1 | `a098dc844213`  |
| 2567   | Layout 1 | `a098dc844213`  |
| 2560   | Layout 1 | `a098dc844213`  |
| 2553   | Layout 1 | `a098dc844213`  |
| 2545   | Layout 1 | `a098dc844213`  |
| 2538   | Layout 1 | `a098dc844213`  |
| 2529   | Layout 1 | `a098dc844213`  |
| 2519   | Layout 1 | `a098dc844213`  |
| 2513   | Layout 1 | `a098dc844213`  |
| 2510   | Layout 1 | `a098dc844213`  |
| 2507   | Layout 1 | `a098dc844213`  |
| 2503   | Layout 1 | `a098dc844213`  |
| 2498   | Layout 1 | `a098dc844213`  |
| 2492   | Layout 1 | `a098dc844213`  |
| 2487   | Layout 1 | `a098dc844213`  |
| 2480   | Layout 1 | `a098dc844213`  |
| 2474   | Layout 1 | `a098dc844213`  |
| 2468   | Layout 1 | `a098dc844213`  |
| 2460   | Layout 1 | `a098dc844213`  |
| 2453   | Layout 1 | `a098dc844213`  |
| 2444   | Layout 1 | `a098dc844213`  |
| 2438   | Layout 1 | `a098dc844213`  |
| 2434   | Layout 1 | `a098dc844213`  |
| 2429   | Layout 1 | `a098dc844213`  |
| 2421   | Layout 1 | `a098dc844213`  |
| 2414   | Layout 1 | `a098dc844213`  |
| 2407   | Layout 1 | `a098dc844213`  |
| 2401   | Layout 1 | `a098dc844213`  |
| 2397   | Layout 1 | `a098dc844213`  |
| 2393   | Layout 1 | `a098dc844213`  |
| 2384   | Layout 1 | `a098dc844213`  |
| 2378   | Layout 1 | `a098dc844213`  |
| 2372   | Layout 1 | `a098dc844213`  |
| 2358   | Layout 1 | `a098dc844213`  |
| 2352   | Layout 1 | `a098dc844213`  |
| 2347   | Layout 1 | `a098dc844213`  |
| 2343   | Layout 1 | `a098dc844213`  |
| 2335   | Layout 1 | `a098dc844213`  |
| 2327   | Layout 1 | `a098dc844213`  |
| 2324   | Layout 1 | `a098dc844213`  |
| 2319   | Layout 1 | `a098dc844213`  |
| 2313   | Layout 1 | `a098dc844213`  |
| 2308   | Layout 1 | `a098dc844213`  |
| 2302   | Layout 1 | `a098dc844213`  |
| 2295   | Layout 1 | `a098dc844213`  |
| 2290   | Layout 1 | `a098dc844213`  |
| 2284   | Layout 1 | `a098dc844213`  |
| 2276   | Layout 1 | `a098dc844213`  |
| 2269   | Layout 1 | `a098dc844213`  |
| 2259   | Layout 1 | `a098dc844213`  |
| 2250   | Layout 1 | `a098dc844213`  |
| 2243   | Layout 1 | `a098dc844213`  |
| 2235   | Layout 1 | `a098dc844213`  |
| 2229   | Layout 1 | `a098dc844213`  |
| 2224   | Layout 1 | `a098dc844213`  |
| 2218   | Layout 1 | `a098dc844213`  |
| 2215   | Layout 1 | `a098dc844213`  |
| 2207   | Layout 1 | `a098dc844213`  |
| 2203   | Layout 1 | `a098dc844213`  |
| 2196   | Layout 1 | `a098dc844213`  |
| 2192   | Layout 1 | `a098dc844213`  |
| 2189   | Layout 1 | `a098dc844213`  |
| 2183   | Layout 1 | `a098dc844213`  |
| 2179   | Layout 1 | `a098dc844213`  |
| 2171   | Layout 1 | `a098dc844213`  |
| 2163   | Layout 1 | `a098dc844213`  |
| 2156   | Layout 1 | `a098dc844213`  |
| 2151   | Layout 1 | `a098dc844213`  |
| 2147   | Layout 1 | `a098dc844213`  |
| 2142   | Layout 1 | `a098dc844213`  |
| 2138   | Layout 1 | `a098dc844213`  |
| 2134   | Layout 1 | `a098dc844213`  |
| 2130   | Layout 1 | `a098dc844213`  |
| 2122   | Layout 1 | `a098dc844213`  |
| 2107   | Layout 1 | `a098dc844213`  |
| 2098   | Layout 1 | `a098dc844213`  |
| 2089   | Layout 1 | `a098dc844213`  |
| 2081   | Layout 1 | `a098dc844213`  |
| 2073   | Layout 1 | `a098dc844213`  |
| 2067   | Layout 1 | `a098dc844213`  |
| 2063   | Layout 1 | `a098dc844213`  |
| 2059   | Layout 1 | `a098dc844213`  |
| 2052   | Layout 1 | `a098dc844213`  |
| 2044   | Layout 1 | `a098dc844213`  |
| 2039   | Layout 1 | `a098dc844213`  |
| 2032   | Layout 1 | `a098dc844213`  |
| 2025   | Layout 1 | `a098dc844213`  |
| 2011   | Layout 1 | `a098dc844213`  |
| 2005   | Layout 1 | `a098dc844213`  |
| 2000   | Layout 1 | `a098dc844213`  |
| 1996   | Layout 1 | `a098dc844213`  |
| 1991   | Layout 1 | `a098dc844213`  |
| 1985   | Layout 1 | `a098dc844213`  |
| 1980   | Layout 1 | `a098dc844213`  |
| 1969   | Layout 1 | `a098dc844213`  |
| 1964   | Layout 1 | `a098dc844213`  |
| 1958   | Layout 1 | `a098dc844213`  |
| 1950   | Layout 1 | `a098dc844213`  |
| 1945   | Layout 1 | `a098dc844213`  |
| 1937   | Layout 1 | `a098dc844213`  |
| 1933   | Layout 1 | `a098dc844213`  |
| 1927   | Layout 1 | `a098dc844213`  |
| 1921   | Layout 1 | `a098dc844213`  |
| 1914   | Layout 1 | `a098dc844213`  |
| 1908   | Layout 1 | `a098dc844213`  |
| 1897   | Layout 1 | `a098dc844213`  |
| 1892   | Layout 1 | `a098dc844213`  |
| 1886   | Layout 1 | `a098dc844213`  |
| 1881   | Layout 1 | `a098dc844213`  |
| 1871   | Layout 1 | `a098dc844213`  |
| 1866   | Layout 1 | `a098dc844213`  |
| 1862   | Layout 1 | `a098dc844213`  |
| 1854   | Layout 1 | `a098dc844213`  |
| 1846   | Layout 1 | `a098dc844213`  |
| 1838   | Layout 1 | `a098dc844213`  |
| 1832   | Layout 1 | `a098dc844213`  |
| 1826   | Layout 1 | `a098dc844213`  |
| 1822   | Layout 1 | `a098dc844213`  |
| 1818   | Layout 1 | `a098dc844213`  |
| 1804   | Layout 1 | `a098dc844213`  |
| 1794   | Layout 1 | `a098dc844213`  |
| 1790   | Layout 1 | `a098dc844213`  |
| 1784   | Layout 1 | `a098dc844213`  |
| 1774   | Layout 1 | `a098dc844213`  |
| 1771   | Layout 1 | `a098dc844213`  |
| 1762   | Layout 1 | `a098dc844213`  |
| 1759   | Layout 1 | `a098dc844213`  |
| 1754   | Layout 1 | `a098dc844213`  |
| 1749   | Layout 1 | `a098dc844213`  |
| 1743   | Layout 1 | `a098dc844213`  |
| 1737   | Layout 1 | `a098dc844213`  |
| 1731   | Layout 1 | `a098dc844213`  |
| 1725   | Layout 1 | `a098dc844213`  |
| 1717   | Layout 1 | `a098dc844213`  |
| 1710   | Layout 1 | `a098dc844213`  |
| 1704   | Layout 1 | `a098dc844213`  |
| 1698   | Layout 1 | `a098dc844213`  |
| 1690   | Layout 1 | `a098dc844213`  |
| 1685   | Layout 1 | `a098dc844213`  |
| 1680   | Layout 1 | `a098dc844213`  |
| 1674   | Layout 1 | `a098dc844213`  |
| 1668   | Layout 1 | `a098dc844213`  |
| 1659   | Layout 1 | `a098dc844213`  |
| 1649   | Layout 1 | `a098dc844213`  |
| 1642   | Layout 1 | `a098dc844213`  |
| 1636   | Layout 1 | `a098dc844213`  |
| 1628   | Layout 1 | `a098dc844213`  |
| 1622   | Layout 1 | `a098dc844213`  |
| 1614   | Layout 1 | `a098dc844213`  |
| 1608   | Layout 1 | `a098dc844213`  |
| 1602   | Layout 1 | `a098dc844213`  |
| 1598   | Layout 1 | `a098dc844213`  |
| 1594   | Layout 1 | `a098dc844213`  |
| 1590   | Layout 1 | `a098dc844213`  |
| 1587   | Layout 1 | `a098dc844213`  |
| 1584   | Layout 1 | `a098dc844213`  |
| 1579   | Layout 1 | `a098dc844213`  |
| 1572   | Layout 1 | `a098dc844213`  |
| 1565   | Layout 1 | `a098dc844213`  |
| 1559   | Layout 1 | `a098dc844213`  |
| 1554   | Layout 1 | `a098dc844213`  |
| 1547   | Layout 1 | `a098dc844213`  |
| 1537   | Layout 1 | `a098dc844213`  |
| 1529   | Layout 1 | `a098dc844213`  |
| 1524   | Layout 1 | `a098dc844213`  |
| 1519   | Layout 1 | `a098dc844213`  |
| 1509   | Layout 1 | `a098dc844213`  |
| 1506   | Layout 1 | `a098dc844213`  |
| 1504   | Layout 1 | `a098dc844213`  |
| 1500   | Layout 1 | `a098dc844213`  |
| 1493   | Layout 1 | `a098dc844213`  |
| 1489   | Layout 1 | `a098dc844213`  |
| 1485   | Layout 1 | `a098dc844213`  |
| 1481   | Layout 1 | `a098dc844213`  |
| 1474   | Layout 1 | `a098dc844213`  |
| 1466   | Layout 1 | `a098dc844213`  |
| 1462   | Layout 1 | `a098dc844213`  |
| 1459   | Layout 1 | `a098dc844213`  |
| 1453   | Layout 1 | `a098dc844213`  |
| 1450   | Layout 1 | `a098dc844213`  |
| 1445   | Layout 1 | `a098dc844213`  |
| 1439   | Layout 1 | `a098dc844213`  |
| 1433   | Layout 1 | `a098dc844213`  |
| 1430   | Layout 1 | `a098dc844213`  |
| 1426   | Layout 1 | `a098dc844213`  |
| 1421   | Layout 1 | `a098dc844213`  |
| 1417   | Layout 1 | `a098dc844213`  |
| 1416   | Layout 1 | `a098dc844213`  |
| 1409   | Layout 1 | `a098dc844213`  |
| 1405   | Layout 1 | `a098dc844213`  |
| 1401   | Layout 1 | `a098dc844213`  |
| 1396   | Layout 1 | `a098dc844213`  |
| 1391   | Layout 1 | `a098dc844213`  |
| 1390   | Layout 1 | `a098dc844213`  |
| 1386   | Layout 1 | `a098dc844213`  |
| 1381   | Layout 1 | `a098dc844213`  |
| 1379   | Layout 1 | `a098dc844213`  |
| 1372   | Layout 1 | `a098dc844213`  |
| 1366   | Layout 1 | `a098dc844213`  |
| 1364   | Layout 1 | `a098dc844213`  |
| 1363   | Layout 1 | `a098dc844213`  |
| 1360   | Layout 1 | `a098dc844213`  |
| 1358   | Layout 1 | `a098dc844213`  |
| 1355   | Layout 1 | `a098dc844213`  |
| 1351   | Layout 1 | `a098dc844213`  |
| 1348   | Layout 1 | `a098dc844213`  |
| 1346   | Layout 1 | `a098dc844213`  |
| 1341   | Layout 1 | `a098dc844213`  |
| 1340   | Layout 1 | `a098dc844213`  |
| 1338   | Layout 1 | `a098dc844213`  |
| 1335   | Layout 1 | `a098dc844213`  |
| 1333   | Layout 1 | `a098dc844213`  |
| 1329   | Layout 1 | `a098dc844213`  |
| 1327   | Layout 1 | `a098dc844213`  |
| 1324   | Layout 1 | `a098dc844213`  |
| 1321   | Layout 1 | `a098dc844213`  |
| 1319   | Layout 1 | `a098dc844213`  |
| 1318   | Layout 1 | `a098dc844213`  |
| 1316   | Layout 1 | `a098dc844213`  |
| 1313   | Layout 1 | `a098dc844213`  |
| 1311   | Layout 1 | `a098dc844213`  |
| 1309   | Layout 1 | `a098dc844213`  |
| 1304   | Layout 1 | `a098dc844213`  |
| 1292   | Layout 1 | `a098dc844213`  |
| 1286   | Layout 1 | `a098dc844213`  |
| 1280   | Layout 1 | `a098dc844213`  |
| 1276   | Layout 1 | `a098dc844213`  |
| 1267   | Layout 1 | `a098dc844213`  |
| 1261   | Layout 1 | `a098dc844213`  |
| 1256   | Layout 1 | `a098dc844213`  |
| 1250   | Layout 1 | `a098dc844213`  |
| 1246   | Layout 1 | `a098dc844213`  |
| 1239   | Layout 1 | `a098dc844213`  |
| 1230   | Layout 1 | `a098dc844213`  |
| 1226   | Layout 1 | `a098dc844213`  |
| 1220   | Layout 1 | `a098dc844213`  |
| 1217   | No file  | `a098dc844213`  |
| 1211   | No file  | `a098dc844213`  |
| 1210   | No file  | `a098dc844213`  |
| 1208   | No file  | `a098dc844213`  |
| 1203   | No file  | `a098dc844213`  |
| 1197   | No file  | `a098dc844213`  |
| 1194   | No file  | `a098dc844213`  |
| 1192   | No file  | `a098dc844213`  |
| 1187   | No file  | `a098dc844213`  |
| 1183   | No file  | `a098dc844213`  |
| 1177   | No file  | `a098dc844213`  |
| 1173   | No file  | `a098dc844213`  |
| 1167   | No file  | `a098dc844213`  |
| 1164   | No file  | `a098dc844213`  |
| 1156   | No file  | `a098dc844213`  |
| 1149   | No file  | `a098dc844213`  |
| 1144   | No file  | `a098dc844213`  |
| 1137   | No file  | `a098dc844213`  |
| 1132   | No file  | `a098dc844213`  |
| 1127   | No file  | `a098dc844213`  |
| 1122   | No file  | `a098dc844213`  |
| 1118   | No file  | `a098dc844213`  |
| 1114   | No file  | `a098dc844213`  |
| 1109   | No file  | `a098dc844213`  |
| 1102   | No file  | `a098dc844213`  |
| 1096   | No file  | `a098dc844213`  |
| 1088   | No file  | `a098dc844213`  |
| 1081   | No file  | `a098dc844213`  |
| 1076   | No file  | `a098dc844213`  |
| 1069   | No file  | `a098dc844213`  |
| 1064   | No file  | `a098dc844213`  |
| 1058   | No file  | `a098dc844213`  |
| 1051   | No file  | `a098dc844213`  |
| 1044   | No file  | `a098dc844213`  |
| 1036   | No file  | `a098dc844213`  |
| 1026   | No file  | `a098dc844213`  |
| 1016   | No file  | `a098dc844213`  |
| 1009   | No file  | `a098dc844213`  |
| 1005   | No file  | `a098dc844213`  |
| 1000   | No file  | `a098dc844213`  |
| 998    | No file  | `a098dc844213`  |
| 990    | No file  | `a098dc844213`  |
| 979    | No file  | `a098dc844213`  |
| 972    | No file  | `a098dc844213`  |
| 963    | No file  | `a098dc844213`  |
| 955    | No file  | `a098dc844213`  |
| 946    | No file  | `a098dc844213`  |
| 938    | No file  | `a098dc844213`  |
| 927    | No file  | `a098dc844213`  |
| 911    | No file  | `a098dc844213`  |
| 904    | No file  | `a098dc844213`  |
| 899    | No file  | `a098dc844213`  |
| 894    | No file  | `a098dc844213`  |
| 885    | No file  | `a098dc844213`  |
| 879    | No file  | `a098dc844213`  |
| 872    | No file  | `a098dc844213`  |
| 864    | No file  | `a098dc844213`  |
| 855    | No file  | `a098dc844213`  |
| 853    | No file  | `a098dc844213`  |
| 845    | No file  | `a098dc844213`  |
| 837    | No file  | `a098dc844213`  |
| 829    | No file  | `a098dc844213`  |
| 822    | No file  | `a098dc844213`  |
| 814    | No file  | `a098dc844213`  |
| 805    | No file  | `a098dc844213`  |
| 794    | No file  | `a098dc844213`  |
| 787    | No file  | `a098dc844213`  |
| 780    | No file  | `a098dc844213`  |
| 771    | No file  | `a098dc844213`  |
| 760    | No file  | `a098dc844213`  |
| 748    | No file  | `a098dc844213`  |
| 741    | No file  | `a098dc844213`  |
| 736    | No file  | `a098dc844213`  |
| 731    | No file  | `a098dc844213`  |
| 723    | No file  | `a098dc844213`  |
| 711    | No file  | `a098dc844213`  |
| 707    | No file  | `a098dc844213`  |
| 697    | No file  | `a098dc844213`  |
| 689    | No file  | `a098dc844213`  |
| 683    | No file  | `a098dc844213`  |
| 678    | No file  | `a098dc844213`  |
| 670    | No file  | `a098dc844213`  |
| 661    | No file  | `a098dc844213`  |
| 656    | No file  | `a098dc844213`  |
| 652    | No file  | `a098dc844213`  |
| 643    | No file  | `a098dc844213`  |
| 637    | No file  | `a098dc844213`  |
| 630    | No file  | `a098dc844213`  |
| 627    | No file  | `a098dc844213`  |
| 621    | No file  | `a098dc844213`  |
| 617    | No file  | `a098dc844213`  |
| 615    | No file  | `a098dc844213`  |
| 606    | No file  | `a098dc844213`  |
| 599    | No file  | `a098dc844213`  |
| 592    | No file  | `a098dc844213`  |
| 586    | No file  | `a098dc844213`  |
| 577    | No file  | `a098dc844213`  |
| 569    | No file  | `a098dc844213`  |
| 561    | No file  | `a098dc844213`  |
| 554    | No file  | `a098dc844213`  |
| 542    | No file  | `a098dc844213`  |
| 532    | No file  | `a098dc844213`  |
| 531    | No file  | `a098dc844213`  |
| 526    | No file  | `a098dc844213`  |
| 521    | No file  | `a098dc844213`  |
| 517    | No file  | `a098dc844213`  |
| 510    | No file  | `a098dc844213`  |
| 508    | No file  | `a098dc844213`  |
| 504    | No file  | `a098dc844213`  |
| 497    | No file  | `a098dc844213`  |
| 491    | No file  | `a098dc844213`  |
| 485    | No file  | `a098dc844213`  |
| 478    | No file  | `a098dc844213`  |
| 472    | No file  | `a098dc844213`  |
| 466    | No file  | `a098dc844213`  |
| 457    | No file  | `a098dc844213`  |
| 452    | No file  | `a098dc844213`  |
| 449    | No file  | `a098dc844213`  |
| 435    | No file  | `a098dc844213`  |

<!-- versions:end -->

## Companion Files

| File          | Required | Role                                             |
| ------------- | -------- | ------------------------------------------------ |
| `quest.dbss`  | Optional | Provides full quest records for listed quest IDs |
| `questgroupoffset.dbss` | Optional | `group_id -> (data_offset, data_size)` of every record, on clients up to 2059. The parser walks the main file without it |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type                      | Field   | Notes                                       |
| ------- | ------------------------- | ------- | ------------------------------------------- |
| `+0x00` | u32                       | count   | Number of quest group records; `110` in the pre-2026-09-27 fixture and in the 2026-09-27 client |
| `+0x04` | Quest Group Record[count] | records | See Quest Group Record                      |

Records start immediately after the header at `+0x04`. Records are variable length because each group name and child quest list can have different sizes.

### Quest Group Record (variable: 18 bytes + name and quest links)

| Offset         | Type                    | Field       | Notes                                                              |
| -------------- | ----------------------- | ----------- | ------------------------------------------------------------------ |
| `+0x00`        | u16                     | group_id    | Quest group identifier; also appears in child quest IDs            |
| `+0x02`        | str16                   | name_kr     | Korean quest group title, not NUL-terminated; see Field Names      |
| `name_kr+0x00` | u32                     | quest_count | Number of child quest IDs                                          |
| `name_kr+0x04` | Quest Link[quest_count] | quests      | `quest_count` child quest references                               |
| `quests+0x00`  | u32                     | unknown_end | Observed `0` in all 110 records; see Field Names                   |

### Quest Link (4 bytes)

| Offset  | Type | Field    | Notes                                             |
| ------- | ---- | -------- | ------------------------------------------------- |
| `+0x00` | u16  | group_id | Child quest group ID; normally matches parent     |
| `+0x02` | u16  | quest_no | 1-based quest number within the group             |

The corresponding `quest.dbss` `quest_id` is the same 4 bytes interpreted as a little-endian `u32`:

```text
quest_id = (quest_no << 16) | group_id
```

### `questgroupoffset.dbss`

Bare offset table into `questgroup.dbss` (no PABR magic, no trailer), on clients
up to 2059.

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Equals the `questgroup.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                     |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                      |
| ------- | ---- | ----------- | ---------------------------------------------------------- |
| `+0x00` | u16  | group_id | Key of the record it points at |
| `+0x02` | u32  | data_offset | Absolute offset of the record in `questgroup.dbss`, at its `group_id` |
| `+0x06` | u32  | data_size   | The whole record |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. On clients
1220 to 2059 every index row points at the record of its `group_id`, and the
rows cover the main file from `+0x04` to its end.

## Observed Records

Pre-2026-09-27 fixture:

| File Offset | Group ID | Name KR                  | Quest Count | Quest IDs                         |
| ----------- | -------- | ------------------------ | ----------- | --------------------------------- |
| `0x000004`  | `1022`   | `소서러, 여정의 시작`    | `3`         | `66558`, `132094`, `197630`       |
| `0x000038`  | `1014`   | `워리어, 여정의 시작`    | `3`         | `66550`, `132086`, `197622`       |
| `0x00006C`  | `1055`   | `해적이 숨겨 놓은 보물`  | `6`         | `66591` .. `394271`               |
| `0x0000AE`  | `503`    | `소서러의 기술`          | `4`         | `66039`, `131575`, `197111`, `262647` |
| `0x0000DE`  | `3100`   | `칼페온의 레이트 가문`   | `4`         | `68636`, `134172`, `199708`, `265244` |

## Field Names

The record is the `Group_Quest` sheet of a private server on client 1784
(`QuestGroup`, `GroupName`). That server's dump (`Instance_dumpFull.exe`)
reads the client record (row reader at VA `0x140c18560`) as a u16 group key,
a wide string, a u32 count with that many u32 quest links, and a closing u32,
and rejects a record whose bytes it does not consume exactly. Its string
reader takes a u64 code unit count (VA `0x140510d78`), so `+0x02` to `+0x09`
is one count and the text starts at `+0x0A`. Earlier versions of this doc
read those 8 bytes as a u16 `name_len`, a u32 `unknown_04` and a u16
`unknown_08`; the upper six bytes are `0` because no title has 65,536 code
units. The sheet loader builds each quest list as `(group, 1)`, `(group,
2)`, ... for as long as the quest exists.

`unknown_end` has no sheet column and no member in the 2016 PDB's
`gc::QuestGroupStaticStatus`. The loader sets it to `0`; the only code that
reads it passes it with LOC type 25 to a lookup that skips `0` and otherwise
reads an 8-byte entry at `value * 8` of a `Head_LanguageData_` file, the
same use as the `newquest.bss` group trailer ([`newquest_bss.md`](../bss/newquest_bss.md)
Open Questions). Nothing names it.

The sheet and the private server's own file hold the same 114 groups with
the same names; client 3474 shares 110 of them, all with the same name.

## Notes

- Observed decompressed size is `6,038` bytes in the pre-2026-09-27 fixture and `5,918` in the 2026-09-27 client.
- `(file_size - 4) / count` is not integral, confirming variable-length records.
- All 504 child quest IDs were found as little-endian `u32` values in the extracted `quest.dbss` sample. All are `allquestlist.bss` entries: 504 of 504 in the pre-2026-09-27 fixture, 474 of 474 in the 2026-09-27 client.
- Child links are stored as `(group_id, quest_no)` pairs, not as standalone `u32` fields, but the byte representation is identical to the derived `quest_id`.
- `quest_count` ranges from `0` to `21` in both files. Two groups are empty in the fixture and nine in the 2026-09-27 client, which emptied group `1022` (Sorceress, Beginning of the Journey) among others.
- The `name_kr` count ranges from `3` to `15` UTF-16 code units.

## Open Questions

### Localization

Group names are stored inline as Korean UTF-16 text. LOC type `18` rows keyed by `str_id1=group_id` provide child quest titles, not group names. The handler reads English group names from LOC type `25` keyed by `str_id1=group_id` (group `1022` `소서러, 여정의 시작` is "Sorceress, Beginning of the Journey"); all 110 groups have one in both the pre-2026-09-27 fixture and the 2026-09-27 client.
