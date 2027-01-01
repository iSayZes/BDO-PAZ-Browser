# `nationsiegestatus.dbss` Format

## Purpose

The two sides of the nation siege, Calpheon and Valencia: where the main
character, two more characters and the carrier of each side spawn. Clients
1774 to 2553 ship both files with a count of `0`, and they are gone from
client 2560.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes | Records            | Row bytes |
| ------ | -------------- | ------------------------------ | ----- | ------------------ | --------- |
| 2      | 1346 and later | `nationsiegestatus.dbss`       | 4     | -                  | -         |
| 2      | 1346 and later | `nationsiegestatusoffset.dbss` | 4     | -                  | -         |
| 1      | 1286 to 1341   | `nationsiegestatus.dbss`       | 128   | 4 Sub Spawn, 2 Row | 14        |
| 1      | 1286 to 1341   | `nationsiegestatusoffset.dbss` | 24    | 2 Offset Row       | 10        |

| Layout | File                           | Known          | Unknown    |
| ------ | ------------------------------ | -------------- | ---------- |
| 2      | `nationsiegestatus.dbss`       | 4 B (100.0%)   | 0 B (0.0%) |
| 2      | `nationsiegestatusoffset.dbss` | 4 B (100.0%)   | 0 B (0.0%) |
| 1      | `nationsiegestatus.dbss`       | 128 B (100.0%) | 0 B (0.0%) |
| 1      | `nationsiegestatusoffset.dbss` | 24 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `675dd74a0760`  |
| 3561   | No file  | `675dd74a0760`  |
| 3537   | No file  | `675dd74a0760`  |
| 3483   | No file  | `675dd74a0760`  |
| 3482   | No file  | `675dd74a0760`  |
| 3474   | No file  | `675dd74a0760`  |
| 3473   | No file  | `675dd74a0760`  |
| 3464   | No file  | `675dd74a0760`  |
| 3458   | No file  | `675dd74a0760`  |
| 3454   | No file  | `675dd74a0760`  |
| 3444   | No file  | `675dd74a0760`  |
| 3435   | No file  | `675dd74a0760`  |
| 3426   | No file  | `675dd74a0760`  |
| 3418   | No file  | `675dd74a0760`  |
| 3412   | No file  | `675dd74a0760`  |
| 3402   | No file  | `675dd74a0760`  |
| 3396   | No file  | `675dd74a0760`  |
| 3387   | No file  | `675dd74a0760`  |
| 3381   | No file  | `675dd74a0760`  |
| 3373   | No file  | `675dd74a0760`  |
| 3364   | No file  | `675dd74a0760`  |
| 3356   | No file  | `675dd74a0760`  |
| 3349   | No file  | `675dd74a0760`  |
| 3342   | No file  | `675dd74a0760`  |
| 3335   | No file  | `675dd74a0760`  |
| 3326   | No file  | `675dd74a0760`  |
| 3321   | No file  | `675dd74a0760`  |
| 3314   | No file  | `675dd74a0760`  |
| 3303   | No file  | `675dd74a0760`  |
| 3302   | No file  | `675dd74a0760`  |
| 3293   | No file  | `675dd74a0760`  |
| 3283   | No file  | `675dd74a0760`  |
| 3275   | No file  | `675dd74a0760`  |
| 3267   | No file  | `675dd74a0760`  |
| 3258   | No file  | `675dd74a0760`  |
| 3251   | No file  | `675dd74a0760`  |
| 3242   | No file  | `675dd74a0760`  |
| 3235   | No file  | `675dd74a0760`  |
| 3229   | No file  | `675dd74a0760`  |
| 3212   | No file  | `675dd74a0760`  |
| 3203   | No file  | `675dd74a0760`  |
| 3193   | No file  | `675dd74a0760`  |
| 3186   | No file  | `675dd74a0760`  |
| 3177   | No file  | `675dd74a0760`  |
| 3169   | No file  | `675dd74a0760`  |
| 3158   | No file  | `675dd74a0760`  |
| 3151   | No file  | `675dd74a0760`  |
| 3144   | No file  | `675dd74a0760`  |
| 3133   | No file  | `675dd74a0760`  |
| 3125   | No file  | `675dd74a0760`  |
| 3118   | No file  | `675dd74a0760`  |
| 3111   | No file  | `675dd74a0760`  |
| 3103   | No file  | `675dd74a0760`  |
| 3095   | No file  | `675dd74a0760`  |
| 3086   | No file  | `675dd74a0760`  |
| 3072   | No file  | `675dd74a0760`  |
| 3062   | No file  | `675dd74a0760`  |
| 3052   | No file  | `675dd74a0760`  |
| 3045   | No file  | `675dd74a0760`  |
| 3037   | No file  | `675dd74a0760`  |
| 3030   | No file  | `675dd74a0760`  |
| 3021   | No file  | `675dd74a0760`  |
| 3012   | No file  | `675dd74a0760`  |
| 3002   | No file  | `675dd74a0760`  |
| 2995   | No file  | `675dd74a0760`  |
| 2987   | No file  | `675dd74a0760`  |
| 2978   | No file  | `675dd74a0760`  |
| 2970   | No file  | `675dd74a0760`  |
| 2959   | No file  | `675dd74a0760`  |
| 2951   | No file  | `675dd74a0760`  |
| 2942   | No file  | `675dd74a0760`  |
| 2935   | No file  | `675dd74a0760`  |
| 2932   | No file  | `675dd74a0760`  |
| 2923   | No file  | `675dd74a0760`  |
| 2919   | No file  | `675dd74a0760`  |
| 2907   | No file  | `675dd74a0760`  |
| 2900   | No file  | `675dd74a0760`  |
| 2891   | No file  | `675dd74a0760`  |
| 2882   | No file  | `675dd74a0760`  |
| 2872   | No file  | `675dd74a0760`  |
| 2863   | No file  | `675dd74a0760`  |
| 2855   | No file  | `675dd74a0760`  |
| 2849   | No file  | `675dd74a0760`  |
| 2844   | No file  | `675dd74a0760`  |
| 2834   | No file  | `675dd74a0760`  |
| 2825   | No file  | `675dd74a0760`  |
| 2819   | No file  | `675dd74a0760`  |
| 2811   | No file  | `675dd74a0760`  |
| 2803   | No file  | `675dd74a0760`  |
| 2794   | No file  | `675dd74a0760`  |
| 2783   | No file  | `675dd74a0760`  |
| 2774   | No file  | `675dd74a0760`  |
| 2765   | No file  | `675dd74a0760`  |
| 2756   | No file  | `675dd74a0760`  |
| 2750   | No file  | `675dd74a0760`  |
| 2743   | No file  | `675dd74a0760`  |
| 2736   | No file  | `675dd74a0760`  |
| 2726   | No file  | `675dd74a0760`  |
| 2717   | No file  | `675dd74a0760`  |
| 2709   | No file  | `675dd74a0760`  |
| 2703   | No file  | `675dd74a0760`  |
| 2695   | No file  | `675dd74a0760`  |
| 2684   | No file  | `675dd74a0760`  |
| 2672   | No file  | `675dd74a0760`  |
| 2665   | No file  | `675dd74a0760`  |
| 2657   | No file  | `675dd74a0760`  |
| 2649   | No file  | `675dd74a0760`  |
| 2644   | No file  | `675dd74a0760`  |
| 2637   | No file  | `675dd74a0760`  |
| 2629   | No file  | `675dd74a0760`  |
| 2619   | No file  | `675dd74a0760`  |
| 2612   | No file  | `675dd74a0760`  |
| 2606   | No file  | `675dd74a0760`  |
| 2602   | No file  | `675dd74a0760`  |
| 2601   | No file  | `675dd74a0760`  |
| 2592   | No file  | `675dd74a0760`  |
| 2583   | No file  | `675dd74a0760`  |
| 2575   | No file  | `675dd74a0760`  |
| 2567   | No file  | `675dd74a0760`  |
| 2560   | No file  | `675dd74a0760`  |
| 2553   | Layout 2 | `675dd74a0760`  |
| 2545   | Layout 2 | `675dd74a0760`  |
| 2538   | Layout 2 | `675dd74a0760`  |
| 2529   | Layout 2 | `675dd74a0760`  |
| 2519   | Layout 2 | `675dd74a0760`  |
| 2513   | Layout 2 | `675dd74a0760`  |
| 2510   | Layout 2 | `675dd74a0760`  |
| 2507   | Layout 2 | `675dd74a0760`  |
| 2503   | Layout 2 | `675dd74a0760`  |
| 2498   | Layout 2 | `675dd74a0760`  |
| 2492   | Layout 2 | `675dd74a0760`  |
| 2487   | Layout 2 | `675dd74a0760`  |
| 2480   | Layout 2 | `675dd74a0760`  |
| 2474   | Layout 2 | `675dd74a0760`  |
| 2468   | Layout 2 | `675dd74a0760`  |
| 2460   | Layout 2 | `675dd74a0760`  |
| 2453   | Layout 2 | `675dd74a0760`  |
| 2444   | Layout 2 | `675dd74a0760`  |
| 2438   | Layout 2 | `675dd74a0760`  |
| 2434   | Layout 2 | `675dd74a0760`  |
| 2429   | Layout 2 | `675dd74a0760`  |
| 2421   | Layout 2 | `675dd74a0760`  |
| 2414   | Layout 2 | `675dd74a0760`  |
| 2407   | Layout 2 | `675dd74a0760`  |
| 2401   | Layout 2 | `675dd74a0760`  |
| 2397   | Layout 2 | `675dd74a0760`  |
| 2393   | Layout 2 | `675dd74a0760`  |
| 2384   | Layout 2 | `675dd74a0760`  |
| 2378   | Layout 2 | `675dd74a0760`  |
| 2372   | Layout 2 | `675dd74a0760`  |
| 2358   | Layout 2 | `675dd74a0760`  |
| 2352   | Layout 2 | `675dd74a0760`  |
| 2347   | Layout 2 | `675dd74a0760`  |
| 2343   | Layout 2 | `675dd74a0760`  |
| 2335   | Layout 2 | `675dd74a0760`  |
| 2327   | Layout 2 | `675dd74a0760`  |
| 2324   | Layout 2 | `675dd74a0760`  |
| 2319   | Layout 2 | `675dd74a0760`  |
| 2313   | Layout 2 | `675dd74a0760`  |
| 2308   | Layout 2 | `675dd74a0760`  |
| 2302   | Layout 2 | `675dd74a0760`  |
| 2295   | Layout 2 | `675dd74a0760`  |
| 2290   | Layout 2 | `675dd74a0760`  |
| 2284   | Layout 2 | `675dd74a0760`  |
| 2276   | Layout 2 | `675dd74a0760`  |
| 2269   | Layout 2 | `675dd74a0760`  |
| 2259   | Layout 2 | `675dd74a0760`  |
| 2250   | Layout 2 | `675dd74a0760`  |
| 2243   | Layout 2 | `675dd74a0760`  |
| 2235   | Layout 2 | `675dd74a0760`  |
| 2229   | Layout 2 | `675dd74a0760`  |
| 2224   | Layout 2 | `675dd74a0760`  |
| 2218   | Layout 2 | `675dd74a0760`  |
| 2215   | Layout 2 | `675dd74a0760`  |
| 2207   | Layout 2 | `675dd74a0760`  |
| 2203   | Layout 2 | `675dd74a0760`  |
| 2196   | Layout 2 | `675dd74a0760`  |
| 2192   | Layout 2 | `675dd74a0760`  |
| 2189   | Layout 2 | `675dd74a0760`  |
| 2183   | Layout 2 | `675dd74a0760`  |
| 2179   | Layout 2 | `675dd74a0760`  |
| 2171   | Layout 2 | `675dd74a0760`  |
| 2163   | Layout 2 | `675dd74a0760`  |
| 2156   | Layout 2 | `675dd74a0760`  |
| 2151   | Layout 2 | `675dd74a0760`  |
| 2147   | Layout 2 | `675dd74a0760`  |
| 2142   | Layout 2 | `675dd74a0760`  |
| 2138   | Layout 2 | `675dd74a0760`  |
| 2134   | Layout 2 | `675dd74a0760`  |
| 2130   | Layout 2 | `675dd74a0760`  |
| 2122   | Layout 2 | `675dd74a0760`  |
| 2107   | Layout 2 | `675dd74a0760`  |
| 2098   | Layout 2 | `675dd74a0760`  |
| 2089   | Layout 2 | `675dd74a0760`  |
| 2081   | Layout 2 | `675dd74a0760`  |
| 2073   | Layout 2 | `675dd74a0760`  |
| 2067   | Layout 2 | `675dd74a0760`  |
| 2063   | Layout 2 | `675dd74a0760`  |
| 2059   | Layout 2 | `675dd74a0760`  |
| 2052   | Layout 2 | `675dd74a0760`  |
| 2044   | Layout 2 | `675dd74a0760`  |
| 2039   | Layout 2 | `675dd74a0760`  |
| 2032   | Layout 2 | `675dd74a0760`  |
| 2025   | Layout 2 | `675dd74a0760`  |
| 2011   | Layout 2 | `675dd74a0760`  |
| 2005   | Layout 2 | `675dd74a0760`  |
| 2000   | Layout 2 | `675dd74a0760`  |
| 1996   | Layout 2 | `675dd74a0760`  |
| 1991   | Layout 2 | `675dd74a0760`  |
| 1985   | Layout 2 | `675dd74a0760`  |
| 1980   | Layout 2 | `675dd74a0760`  |
| 1969   | Layout 2 | `675dd74a0760`  |
| 1964   | Layout 2 | `675dd74a0760`  |
| 1958   | Layout 2 | `675dd74a0760`  |
| 1950   | Layout 2 | `675dd74a0760`  |
| 1945   | Layout 2 | `675dd74a0760`  |
| 1937   | Layout 2 | `675dd74a0760`  |
| 1933   | Layout 2 | `675dd74a0760`  |
| 1927   | Layout 2 | `675dd74a0760`  |
| 1921   | Layout 2 | `675dd74a0760`  |
| 1914   | Layout 2 | `675dd74a0760`  |
| 1908   | Layout 2 | `675dd74a0760`  |
| 1897   | Layout 2 | `675dd74a0760`  |
| 1892   | Layout 2 | `675dd74a0760`  |
| 1886   | Layout 2 | `675dd74a0760`  |
| 1881   | Layout 2 | `675dd74a0760`  |
| 1871   | Layout 2 | `675dd74a0760`  |
| 1866   | Layout 2 | `675dd74a0760`  |
| 1862   | Layout 2 | `675dd74a0760`  |
| 1854   | Layout 2 | `675dd74a0760`  |
| 1846   | Layout 2 | `675dd74a0760`  |
| 1838   | Layout 2 | `675dd74a0760`  |
| 1832   | Layout 2 | `675dd74a0760`  |
| 1826   | Layout 2 | `675dd74a0760`  |
| 1822   | Layout 2 | `675dd74a0760`  |
| 1818   | Layout 2 | `675dd74a0760`  |
| 1804   | Layout 2 | `675dd74a0760`  |
| 1794   | Layout 2 | `675dd74a0760`  |
| 1790   | Layout 2 | `675dd74a0760`  |
| 1784   | Layout 2 | `675dd74a0760`  |
| 1774   | Layout 2 | `675dd74a0760`  |
| 1771   | Layout 2 | `675dd74a0760`  |
| 1762   | Layout 2 | `675dd74a0760`  |
| 1759   | Layout 2 | `675dd74a0760`  |
| 1754   | Layout 2 | `675dd74a0760`  |
| 1749   | Layout 2 | `675dd74a0760`  |
| 1743   | Layout 2 | `675dd74a0760`  |
| 1737   | Layout 2 | `675dd74a0760`  |
| 1731   | Layout 2 | `675dd74a0760`  |
| 1725   | Layout 2 | `675dd74a0760`  |
| 1717   | Layout 2 | `675dd74a0760`  |
| 1710   | Layout 2 | `675dd74a0760`  |
| 1704   | Layout 2 | `675dd74a0760`  |
| 1698   | Layout 2 | `675dd74a0760`  |
| 1690   | Layout 2 | `675dd74a0760`  |
| 1685   | Layout 2 | `675dd74a0760`  |
| 1680   | Layout 2 | `675dd74a0760`  |
| 1674   | Layout 2 | `675dd74a0760`  |
| 1668   | Layout 2 | `675dd74a0760`  |
| 1659   | Layout 2 | `675dd74a0760`  |
| 1649   | Layout 2 | `675dd74a0760`  |
| 1642   | Layout 2 | `675dd74a0760`  |
| 1636   | Layout 2 | `675dd74a0760`  |
| 1628   | Layout 2 | `675dd74a0760`  |
| 1622   | Layout 2 | `675dd74a0760`  |
| 1614   | Layout 2 | `675dd74a0760`  |
| 1608   | Layout 2 | `675dd74a0760`  |
| 1602   | Layout 2 | `675dd74a0760`  |
| 1598   | Layout 2 | `675dd74a0760`  |
| 1594   | Layout 2 | `675dd74a0760`  |
| 1590   | Layout 2 | `675dd74a0760`  |
| 1587   | Layout 2 | `675dd74a0760`  |
| 1584   | Layout 2 | `675dd74a0760`  |
| 1579   | Layout 2 | `675dd74a0760`  |
| 1572   | Layout 2 | `675dd74a0760`  |
| 1565   | Layout 2 | `675dd74a0760`  |
| 1559   | Layout 2 | `675dd74a0760`  |
| 1554   | Layout 2 | `675dd74a0760`  |
| 1547   | Layout 2 | `675dd74a0760`  |
| 1537   | Layout 2 | `675dd74a0760`  |
| 1529   | Layout 2 | `675dd74a0760`  |
| 1524   | Layout 2 | `675dd74a0760`  |
| 1519   | Layout 2 | `675dd74a0760`  |
| 1509   | Layout 2 | `675dd74a0760`  |
| 1506   | Layout 2 | `675dd74a0760`  |
| 1504   | Layout 2 | `675dd74a0760`  |
| 1500   | Layout 2 | `675dd74a0760`  |
| 1493   | Layout 2 | `675dd74a0760`  |
| 1489   | Layout 2 | `675dd74a0760`  |
| 1485   | Layout 2 | `675dd74a0760`  |
| 1481   | Layout 2 | `675dd74a0760`  |
| 1474   | Layout 2 | `675dd74a0760`  |
| 1466   | Layout 2 | `675dd74a0760`  |
| 1462   | Layout 2 | `675dd74a0760`  |
| 1459   | Layout 2 | `675dd74a0760`  |
| 1453   | Layout 2 | `675dd74a0760`  |
| 1450   | Layout 2 | `675dd74a0760`  |
| 1445   | Layout 2 | `675dd74a0760`  |
| 1439   | Layout 2 | `675dd74a0760`  |
| 1433   | Layout 2 | `675dd74a0760`  |
| 1430   | Layout 2 | `675dd74a0760`  |
| 1426   | Layout 2 | `675dd74a0760`  |
| 1421   | Layout 2 | `675dd74a0760`  |
| 1417   | Layout 2 | `675dd74a0760`  |
| 1416   | Layout 2 | `675dd74a0760`  |
| 1409   | Layout 2 | `675dd74a0760`  |
| 1405   | Layout 2 | `675dd74a0760`  |
| 1401   | Layout 2 | `675dd74a0760`  |
| 1396   | Layout 2 | `675dd74a0760`  |
| 1391   | Layout 2 | `675dd74a0760`  |
| 1390   | Layout 2 | `675dd74a0760`  |
| 1386   | Layout 2 | `675dd74a0760`  |
| 1381   | Layout 2 | `675dd74a0760`  |
| 1379   | Layout 2 | `675dd74a0760`  |
| 1372   | Layout 2 | `675dd74a0760`  |
| 1366   | Layout 2 | `675dd74a0760`  |
| 1364   | Layout 2 | `675dd74a0760`  |
| 1363   | Layout 2 | `675dd74a0760`  |
| 1360   | Layout 2 | `675dd74a0760`  |
| 1358   | Layout 2 | `675dd74a0760`  |
| 1355   | Layout 2 | `675dd74a0760`  |
| 1351   | Layout 2 | `675dd74a0760`  |
| 1348   | Layout 2 | `675dd74a0760`  |
| 1346   | Layout 2 | `675dd74a0760`  |
| 1341   | Layout 1 | `675dd74a0760`  |
| 1340   | Layout 1 | `675dd74a0760`  |
| 1338   | Layout 1 | `675dd74a0760`  |
| 1335   | Layout 1 | `675dd74a0760`  |
| 1333   | Layout 1 | `675dd74a0760`  |
| 1329   | Layout 1 | `675dd74a0760`  |
| 1327   | Layout 1 | `675dd74a0760`  |
| 1324   | Layout 1 | `675dd74a0760`  |
| 1321   | Layout 1 | `675dd74a0760`  |
| 1319   | Layout 1 | `675dd74a0760`  |
| 1318   | Layout 1 | `675dd74a0760`  |
| 1316   | Layout 1 | `675dd74a0760`  |
| 1313   | Layout 1 | `675dd74a0760`  |
| 1311   | Layout 1 | `675dd74a0760`  |
| 1309   | Layout 1 | `675dd74a0760`  |
| 1304   | Layout 1 | `675dd74a0760`  |
| 1292   | Layout 1 | `675dd74a0760`  |
| 1286   | Layout 1 | `675dd74a0760`  |
| 1280   | No file  | `675dd74a0760`  |
| 1276   | No file  | `675dd74a0760`  |
| 1267   | No file  | `675dd74a0760`  |
| 1261   | No file  | `675dd74a0760`  |
| 1256   | No file  | `675dd74a0760`  |
| 1250   | No file  | `675dd74a0760`  |
| 1246   | No file  | `675dd74a0760`  |
| 1239   | No file  | `675dd74a0760`  |
| 1230   | No file  | `675dd74a0760`  |
| 1226   | No file  | `675dd74a0760`  |
| 1220   | No file  | `675dd74a0760`  |
| 1217   | No file  | `675dd74a0760`  |
| 1211   | No file  | `675dd74a0760`  |
| 1210   | No file  | `675dd74a0760`  |
| 1208   | No file  | `675dd74a0760`  |
| 1203   | No file  | `675dd74a0760`  |
| 1197   | No file  | `675dd74a0760`  |
| 1194   | No file  | `675dd74a0760`  |
| 1192   | No file  | `675dd74a0760`  |
| 1187   | No file  | `675dd74a0760`  |
| 1183   | No file  | `675dd74a0760`  |
| 1177   | No file  | `675dd74a0760`  |
| 1173   | No file  | `675dd74a0760`  |
| 1167   | No file  | `675dd74a0760`  |
| 1164   | No file  | `675dd74a0760`  |
| 1156   | No file  | `675dd74a0760`  |
| 1149   | No file  | `675dd74a0760`  |
| 1144   | No file  | `675dd74a0760`  |
| 1137   | No file  | `675dd74a0760`  |
| 1132   | No file  | `675dd74a0760`  |
| 1127   | No file  | `675dd74a0760`  |
| 1122   | No file  | `675dd74a0760`  |
| 1118   | No file  | `675dd74a0760`  |
| 1114   | No file  | `675dd74a0760`  |
| 1109   | No file  | `675dd74a0760`  |
| 1102   | No file  | `675dd74a0760`  |
| 1096   | No file  | `675dd74a0760`  |
| 1088   | No file  | `675dd74a0760`  |
| 1081   | No file  | `675dd74a0760`  |
| 1076   | No file  | `675dd74a0760`  |
| 1069   | No file  | `675dd74a0760`  |
| 1064   | No file  | `675dd74a0760`  |
| 1058   | No file  | `675dd74a0760`  |
| 1051   | No file  | `675dd74a0760`  |
| 1044   | No file  | `675dd74a0760`  |
| 1036   | No file  | `675dd74a0760`  |
| 1026   | No file  | `675dd74a0760`  |
| 1016   | No file  | `675dd74a0760`  |
| 1009   | No file  | `675dd74a0760`  |
| 1005   | No file  | `675dd74a0760`  |
| 1000   | No file  | `675dd74a0760`  |
| 998    | No file  | `675dd74a0760`  |
| 990    | No file  | `675dd74a0760`  |
| 979    | No file  | `675dd74a0760`  |
| 972    | No file  | `675dd74a0760`  |
| 963    | No file  | `675dd74a0760`  |
| 955    | No file  | `675dd74a0760`  |
| 946    | No file  | `675dd74a0760`  |
| 938    | No file  | `675dd74a0760`  |
| 927    | No file  | `675dd74a0760`  |
| 911    | No file  | `675dd74a0760`  |
| 904    | No file  | `675dd74a0760`  |
| 899    | No file  | `675dd74a0760`  |
| 894    | No file  | `675dd74a0760`  |
| 885    | No file  | `675dd74a0760`  |
| 879    | No file  | `675dd74a0760`  |
| 872    | No file  | `675dd74a0760`  |
| 864    | No file  | `675dd74a0760`  |
| 855    | No file  | `675dd74a0760`  |
| 853    | No file  | `675dd74a0760`  |
| 845    | No file  | `675dd74a0760`  |
| 837    | No file  | `675dd74a0760`  |
| 829    | No file  | `675dd74a0760`  |
| 822    | No file  | `675dd74a0760`  |
| 814    | No file  | `675dd74a0760`  |
| 805    | No file  | `675dd74a0760`  |
| 794    | No file  | `675dd74a0760`  |
| 787    | No file  | `675dd74a0760`  |
| 780    | No file  | `675dd74a0760`  |
| 771    | No file  | `675dd74a0760`  |
| 760    | No file  | `675dd74a0760`  |
| 748    | No file  | `675dd74a0760`  |
| 741    | No file  | `675dd74a0760`  |
| 736    | No file  | `675dd74a0760`  |
| 731    | No file  | `675dd74a0760`  |
| 723    | No file  | `675dd74a0760`  |
| 711    | No file  | `675dd74a0760`  |
| 707    | No file  | `675dd74a0760`  |
| 697    | No file  | `675dd74a0760`  |
| 689    | No file  | `675dd74a0760`  |
| 683    | No file  | `675dd74a0760`  |
| 678    | No file  | `675dd74a0760`  |
| 670    | No file  | `675dd74a0760`  |
| 661    | No file  | `675dd74a0760`  |
| 656    | No file  | `675dd74a0760`  |
| 652    | No file  | `675dd74a0760`  |
| 643    | No file  | `675dd74a0760`  |
| 637    | No file  | `675dd74a0760`  |
| 630    | No file  | `675dd74a0760`  |
| 627    | No file  | `675dd74a0760`  |
| 621    | No file  | `675dd74a0760`  |
| 617    | No file  | `675dd74a0760`  |
| 615    | No file  | `675dd74a0760`  |
| 606    | No file  | `675dd74a0760`  |
| 599    | No file  | `675dd74a0760`  |
| 592    | No file  | `675dd74a0760`  |
| 586    | No file  | `675dd74a0760`  |
| 577    | No file  | `675dd74a0760`  |
| 569    | No file  | `675dd74a0760`  |
| 561    | No file  | `675dd74a0760`  |
| 554    | No file  | `675dd74a0760`  |
| 542    | No file  | `675dd74a0760`  |
| 532    | No file  | `675dd74a0760`  |
| 531    | No file  | `675dd74a0760`  |
| 526    | No file  | `675dd74a0760`  |
| 521    | No file  | `675dd74a0760`  |
| 517    | No file  | `675dd74a0760`  |
| 510    | No file  | `675dd74a0760`  |
| 508    | No file  | `675dd74a0760`  |
| 504    | No file  | `675dd74a0760`  |
| 497    | No file  | `675dd74a0760`  |
| 491    | No file  | `675dd74a0760`  |
| 485    | No file  | `675dd74a0760`  |
| 478    | No file  | `675dd74a0760`  |
| 472    | No file  | `675dd74a0760`  |
| 466    | No file  | `675dd74a0760`  |
| 457    | No file  | `675dd74a0760`  |
| 452    | No file  | `675dd74a0760`  |
| 449    | No file  | `675dd74a0760`  |
| 435    | No file  | `675dd74a0760`  |

<!-- versions:end -->

## Companion Files

| File                           | Required | Role                                                                                       |
| ------------------------------ | -------- | ------------------------------------------------------------------------------------------ |
| `nationsiegestatusoffset.dbss` | Optional | Where each row of `nationsiegestatus.dbss` sits. The parser walks the main file without it |

The handler names the territories (LOC type 12) and characters (type 6) from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes                                                       |
| ------- | ---------- | ----- | ----------------------------------------------------------- |
| `+0x00` | u32        | count | Number of rows: `2` up to client 1771, `0` from client 1774 |
| `+0x04` | Row[count] | rows  | See Row                                                     |

### Row (variable: 36 bytes + sub spawns)

| Offset            | Type                       | Field                       | Notes                                                                       |
| ----------------- | -------------------------- | --------------------------- | --------------------------------------------------------------------------- |
| `+0x00`           | u16                        | territory_key               | `TerritoryKey`: `2` (Calpheon) and `4` (Valencia), LOC type 12 names it     |
| `+0x02`           | u16                        | territory_key_dup           | Equals `territory_key`                                                      |
| `+0x04`           | u16                        | spawn_character_key         | `SpawnCharacterKey`: `28181` (Fridri Dofricson) and `28182` (Barhan Nesser) |
| `+0x06`           | f32[3]                     | spawn_position              | `SpawnPosition`: x, y and z                                                 |
| `+0x12`           | u32                        | sub_spawn_count             | `2` on both rows                                                            |
| `+0x16`           | Sub Spawn[sub_spawn_count] | sub_spawns                  | See Sub Spawn                                                               |
| `sub_spawns+0x00` | u16                        | carrier_spawn_character_key | `CarrierSpawnCharacterKey`: `28196` and `28197`                             |
| `sub_spawns+0x02` | f32[3]                     | carrier_spawn_position      | `CarrierSpawnPosition`: x, y and z                                          |

### Sub Spawn (14 bytes)

| Offset  | Type   | Field         | Notes                                                     |
| ------- | ------ | ------------- | --------------------------------------------------------- |
| `+0x00` | u16    | character_key | `SubSpawnCharacterKey_0` and `SubSpawnCharacterKey_1`     |
| `+0x02` | f32[3] | position      | `SubSpawnPosition_0` and `SubSpawnPosition_1`: x, y and z |

### `nationsiegestatusoffset.dbss`

Bare offset table into `nationsiegestatus.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                     |
| ------- | ----------------- | ----- | ----------------------------------------- |
| `+0x00` | u32               | count | Equals the `nationsiegestatus.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                            |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                            |
| ------- | ---- | ------------- | ------------------------------------------------ |
| `+0x00` | u16  | territory_key | Key of the row it points at                      |
| `+0x02` | u32  | data_offset   | Absolute offset of `territory_key_dup`           |
| `+0x06` | u32  | data_size     | `62` on both rows: the row without the first key |

## Layout 1

No `territory_key_dup`. `data_offset` points at `territory_key`.

### Row (variable: 34 bytes + sub spawns)

| Offset            | Type                       | Field                       | Notes |
| ----------------- | -------------------------- | --------------------------- | ----- |
| `+0x00`           | u16                        | territory_key               |       |
| `+0x02`           | u16                        | spawn_character_key         |       |
| `+0x04`           | f32[3]                     | spawn_position              |       |
| `+0x10`           | u32                        | sub_spawn_count             |       |
| `+0x14`           | Sub Spawn[sub_spawn_count] | sub_spawns                  |       |
| `sub_spawns+0x00` | u16                        | carrier_spawn_character_key |       |
| `sub_spawns+0x02` | f32[3]                     | carrier_spawn_position      |       |

## Field Names

The names are the columns of the `NationSiege` sheet of the version 1784
server datasheets. Both rows of client 1771 equal the sheet in every column.

## Notes

- A file with no rows fits every layout. The doc check and the parser read it
  with Layout 2.
- The handler for the small option tables (`_bss/pabr_values/`) previews this
  file with the layouts in `_dbss/value_tables/tables.py`.
