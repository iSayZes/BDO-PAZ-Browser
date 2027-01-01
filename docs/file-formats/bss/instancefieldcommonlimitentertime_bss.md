# `instancefieldcommonlimitentertime.bss` Format

## Purpose

Per game service type (`CppEnums.GameServiceType`: `KOR_REAL`, `NA_REAL`,
`CS_REAL`, ...) a set of entries, each with seven pairs of hour values
(`0` to `23`): when an instance map is open on each weekday. On client 3474
the file has 26 rows and 232 entries. It is a u32 count and variable rows,
with no PABR magic.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes | Records                      | Row bytes |
| ------ | -------------- | --------------------------------------- | ----- | ---------------------------- | --------- |
| 1      | 1969 and later | `instancefieldcommonlimitentertime.bss` | 5,750 | 26 Row, 122 Group, 232 Entry | 20        |

| Layout | File                                    | Known            | Unknown    |
| ------ | --------------------------------------- | ---------------- | ---------- |
| 1      | `instancefieldcommonlimitentertime.bss` | 5,750 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `53d49b44064a`  |
| 3561   | Layout 1 | `53d49b44064a`  |
| 3537   | Layout 1 | `53d49b44064a`  |
| 3483   | Layout 1 | `53d49b44064a`  |
| 3482   | Layout 1 | `53d49b44064a`  |
| 3474   | Layout 1 | `53d49b44064a`  |
| 3473   | Layout 1 | `53d49b44064a`  |
| 3464   | Layout 1 | `53d49b44064a`  |
| 3458   | Layout 1 | `53d49b44064a`  |
| 3454   | Layout 1 | `53d49b44064a`  |
| 3444   | Layout 1 | `53d49b44064a`  |
| 3435   | Layout 1 | `53d49b44064a`  |
| 3426   | Layout 1 | `53d49b44064a`  |
| 3418   | Layout 1 | `53d49b44064a`  |
| 3412   | Layout 1 | `53d49b44064a`  |
| 3402   | Layout 1 | `53d49b44064a`  |
| 3396   | Layout 1 | `53d49b44064a`  |
| 3387   | Layout 1 | `53d49b44064a`  |
| 3381   | Layout 1 | `53d49b44064a`  |
| 3373   | Layout 1 | `53d49b44064a`  |
| 3364   | Layout 1 | `53d49b44064a`  |
| 3356   | Layout 1 | `53d49b44064a`  |
| 3349   | Layout 1 | `53d49b44064a`  |
| 3342   | Layout 1 | `53d49b44064a`  |
| 3335   | Layout 1 | `53d49b44064a`  |
| 3326   | Layout 1 | `53d49b44064a`  |
| 3321   | Layout 1 | `53d49b44064a`  |
| 3314   | Layout 1 | `53d49b44064a`  |
| 3303   | Layout 1 | `53d49b44064a`  |
| 3302   | Layout 1 | `53d49b44064a`  |
| 3293   | Layout 1 | `53d49b44064a`  |
| 3283   | Layout 1 | `53d49b44064a`  |
| 3275   | Layout 1 | `53d49b44064a`  |
| 3267   | Layout 1 | `53d49b44064a`  |
| 3258   | Layout 1 | `53d49b44064a`  |
| 3251   | Layout 1 | `53d49b44064a`  |
| 3242   | Layout 1 | `53d49b44064a`  |
| 3235   | Layout 1 | `53d49b44064a`  |
| 3229   | Layout 1 | `53d49b44064a`  |
| 3212   | Layout 1 | `53d49b44064a`  |
| 3203   | Layout 1 | `53d49b44064a`  |
| 3193   | Layout 1 | `53d49b44064a`  |
| 3186   | Layout 1 | `53d49b44064a`  |
| 3177   | Layout 1 | `53d49b44064a`  |
| 3169   | Layout 1 | `53d49b44064a`  |
| 3158   | Layout 1 | `53d49b44064a`  |
| 3151   | Layout 1 | `53d49b44064a`  |
| 3144   | Layout 1 | `53d49b44064a`  |
| 3133   | Layout 1 | `53d49b44064a`  |
| 3125   | Layout 1 | `53d49b44064a`  |
| 3118   | Layout 1 | `53d49b44064a`  |
| 3111   | Layout 1 | `53d49b44064a`  |
| 3103   | Layout 1 | `53d49b44064a`  |
| 3095   | Layout 1 | `53d49b44064a`  |
| 3086   | Layout 1 | `53d49b44064a`  |
| 3072   | Layout 1 | `53d49b44064a`  |
| 3062   | Layout 1 | `53d49b44064a`  |
| 3052   | Layout 1 | `53d49b44064a`  |
| 3045   | Layout 1 | `53d49b44064a`  |
| 3037   | Layout 1 | `53d49b44064a`  |
| 3030   | Layout 1 | `53d49b44064a`  |
| 3021   | Layout 1 | `53d49b44064a`  |
| 3012   | Layout 1 | `53d49b44064a`  |
| 3002   | Layout 1 | `53d49b44064a`  |
| 2995   | Layout 1 | `53d49b44064a`  |
| 2987   | Layout 1 | `53d49b44064a`  |
| 2978   | Layout 1 | `53d49b44064a`  |
| 2970   | Layout 1 | `53d49b44064a`  |
| 2959   | Layout 1 | `53d49b44064a`  |
| 2951   | Layout 1 | `53d49b44064a`  |
| 2942   | Layout 1 | `53d49b44064a`  |
| 2935   | Layout 1 | `53d49b44064a`  |
| 2932   | Layout 1 | `53d49b44064a`  |
| 2923   | Layout 1 | `53d49b44064a`  |
| 2919   | Layout 1 | `53d49b44064a`  |
| 2907   | Layout 1 | `53d49b44064a`  |
| 2900   | Layout 1 | `53d49b44064a`  |
| 2891   | Layout 1 | `53d49b44064a`  |
| 2882   | Layout 1 | `53d49b44064a`  |
| 2872   | Layout 1 | `53d49b44064a`  |
| 2863   | Layout 1 | `53d49b44064a`  |
| 2855   | Layout 1 | `53d49b44064a`  |
| 2849   | Layout 1 | `53d49b44064a`  |
| 2844   | Layout 1 | `53d49b44064a`  |
| 2834   | Layout 1 | `53d49b44064a`  |
| 2825   | Layout 1 | `53d49b44064a`  |
| 2819   | Layout 1 | `53d49b44064a`  |
| 2811   | Layout 1 | `53d49b44064a`  |
| 2803   | Layout 1 | `53d49b44064a`  |
| 2794   | Layout 1 | `53d49b44064a`  |
| 2783   | Layout 1 | `53d49b44064a`  |
| 2774   | Layout 1 | `53d49b44064a`  |
| 2765   | Layout 1 | `53d49b44064a`  |
| 2756   | Layout 1 | `53d49b44064a`  |
| 2750   | Layout 1 | `53d49b44064a`  |
| 2743   | Layout 1 | `53d49b44064a`  |
| 2736   | Layout 1 | `53d49b44064a`  |
| 2726   | Layout 1 | `53d49b44064a`  |
| 2717   | Layout 1 | `53d49b44064a`  |
| 2709   | Layout 1 | `53d49b44064a`  |
| 2703   | Layout 1 | `53d49b44064a`  |
| 2695   | Layout 1 | `53d49b44064a`  |
| 2684   | Layout 1 | `53d49b44064a`  |
| 2672   | Layout 1 | `53d49b44064a`  |
| 2665   | Layout 1 | `53d49b44064a`  |
| 2657   | Layout 1 | `53d49b44064a`  |
| 2649   | Layout 1 | `53d49b44064a`  |
| 2644   | Layout 1 | `53d49b44064a`  |
| 2637   | Layout 1 | `53d49b44064a`  |
| 2629   | Layout 1 | `53d49b44064a`  |
| 2619   | Layout 1 | `53d49b44064a`  |
| 2612   | Layout 1 | `53d49b44064a`  |
| 2606   | Layout 1 | `53d49b44064a`  |
| 2602   | Layout 1 | `53d49b44064a`  |
| 2601   | Layout 1 | `53d49b44064a`  |
| 2592   | Layout 1 | `53d49b44064a`  |
| 2583   | Layout 1 | `53d49b44064a`  |
| 2575   | Layout 1 | `53d49b44064a`  |
| 2567   | Layout 1 | `53d49b44064a`  |
| 2560   | Layout 1 | `53d49b44064a`  |
| 2553   | Layout 1 | `53d49b44064a`  |
| 2545   | Layout 1 | `53d49b44064a`  |
| 2538   | Layout 1 | `53d49b44064a`  |
| 2529   | Layout 1 | `53d49b44064a`  |
| 2519   | Layout 1 | `53d49b44064a`  |
| 2513   | Layout 1 | `53d49b44064a`  |
| 2510   | Layout 1 | `53d49b44064a`  |
| 2507   | Layout 1 | `53d49b44064a`  |
| 2503   | Layout 1 | `53d49b44064a`  |
| 2498   | Layout 1 | `53d49b44064a`  |
| 2492   | Layout 1 | `53d49b44064a`  |
| 2487   | Layout 1 | `53d49b44064a`  |
| 2480   | Layout 1 | `53d49b44064a`  |
| 2474   | Layout 1 | `53d49b44064a`  |
| 2468   | Layout 1 | `53d49b44064a`  |
| 2460   | Layout 1 | `53d49b44064a`  |
| 2453   | Layout 1 | `53d49b44064a`  |
| 2444   | Layout 1 | `53d49b44064a`  |
| 2438   | Layout 1 | `53d49b44064a`  |
| 2434   | Layout 1 | `53d49b44064a`  |
| 2429   | Layout 1 | `53d49b44064a`  |
| 2421   | Layout 1 | `53d49b44064a`  |
| 2414   | Layout 1 | `53d49b44064a`  |
| 2407   | Layout 1 | `53d49b44064a`  |
| 2401   | Layout 1 | `53d49b44064a`  |
| 2397   | Layout 1 | `53d49b44064a`  |
| 2393   | Layout 1 | `53d49b44064a`  |
| 2384   | Layout 1 | `53d49b44064a`  |
| 2378   | Layout 1 | `53d49b44064a`  |
| 2372   | Layout 1 | `53d49b44064a`  |
| 2358   | Layout 1 | `53d49b44064a`  |
| 2352   | Layout 1 | `53d49b44064a`  |
| 2347   | Layout 1 | `53d49b44064a`  |
| 2343   | Layout 1 | `53d49b44064a`  |
| 2335   | Layout 1 | `53d49b44064a`  |
| 2327   | Layout 1 | `53d49b44064a`  |
| 2324   | Layout 1 | `53d49b44064a`  |
| 2319   | Layout 1 | `53d49b44064a`  |
| 2313   | Layout 1 | `53d49b44064a`  |
| 2308   | Layout 1 | `53d49b44064a`  |
| 2302   | Layout 1 | `53d49b44064a`  |
| 2295   | Layout 1 | `53d49b44064a`  |
| 2290   | Layout 1 | `53d49b44064a`  |
| 2284   | Layout 1 | `53d49b44064a`  |
| 2276   | Layout 1 | `53d49b44064a`  |
| 2269   | Layout 1 | `53d49b44064a`  |
| 2259   | Layout 1 | `53d49b44064a`  |
| 2250   | Layout 1 | `53d49b44064a`  |
| 2243   | Layout 1 | `53d49b44064a`  |
| 2235   | Layout 1 | `53d49b44064a`  |
| 2229   | Layout 1 | `53d49b44064a`  |
| 2224   | Layout 1 | `53d49b44064a`  |
| 2218   | Layout 1 | `53d49b44064a`  |
| 2215   | Layout 1 | `53d49b44064a`  |
| 2207   | Layout 1 | `53d49b44064a`  |
| 2203   | Layout 1 | `53d49b44064a`  |
| 2196   | Layout 1 | `53d49b44064a`  |
| 2192   | Layout 1 | `53d49b44064a`  |
| 2189   | Layout 1 | `53d49b44064a`  |
| 2183   | Layout 1 | `53d49b44064a`  |
| 2179   | Layout 1 | `53d49b44064a`  |
| 2171   | Layout 1 | `53d49b44064a`  |
| 2163   | Layout 1 | `53d49b44064a`  |
| 2156   | Layout 1 | `53d49b44064a`  |
| 2151   | Layout 1 | `53d49b44064a`  |
| 2147   | Layout 1 | `53d49b44064a`  |
| 2142   | Layout 1 | `53d49b44064a`  |
| 2138   | Layout 1 | `53d49b44064a`  |
| 2134   | Layout 1 | `53d49b44064a`  |
| 2130   | Layout 1 | `53d49b44064a`  |
| 2122   | Layout 1 | `53d49b44064a`  |
| 2107   | Layout 1 | `53d49b44064a`  |
| 2098   | Layout 1 | `53d49b44064a`  |
| 2089   | Layout 1 | `53d49b44064a`  |
| 2081   | Layout 1 | `53d49b44064a`  |
| 2073   | Layout 1 | `53d49b44064a`  |
| 2067   | Layout 1 | `53d49b44064a`  |
| 2063   | Layout 1 | `53d49b44064a`  |
| 2059   | Layout 1 | `53d49b44064a`  |
| 2052   | Layout 1 | `53d49b44064a`  |
| 2044   | Layout 1 | `53d49b44064a`  |
| 2039   | Layout 1 | `53d49b44064a`  |
| 2032   | Layout 1 | `53d49b44064a`  |
| 2025   | Layout 1 | `53d49b44064a`  |
| 2011   | Layout 1 | `53d49b44064a`  |
| 2005   | Layout 1 | `53d49b44064a`  |
| 2000   | Layout 1 | `53d49b44064a`  |
| 1996   | Layout 1 | `53d49b44064a`  |
| 1991   | Layout 1 | `53d49b44064a`  |
| 1985   | Layout 1 | `53d49b44064a`  |
| 1980   | Layout 1 | `53d49b44064a`  |
| 1969   | Layout 1 | `53d49b44064a`  |
| 1964   | No file  | `53d49b44064a`  |
| 1958   | No file  | `53d49b44064a`  |
| 1950   | No file  | `53d49b44064a`  |
| 1945   | No file  | `53d49b44064a`  |
| 1937   | No file  | `53d49b44064a`  |
| 1933   | No file  | `53d49b44064a`  |
| 1927   | No file  | `53d49b44064a`  |
| 1921   | No file  | `53d49b44064a`  |
| 1914   | No file  | `53d49b44064a`  |
| 1908   | No file  | `53d49b44064a`  |
| 1897   | No file  | `53d49b44064a`  |
| 1892   | No file  | `53d49b44064a`  |
| 1886   | No file  | `53d49b44064a`  |
| 1881   | No file  | `53d49b44064a`  |
| 1871   | No file  | `53d49b44064a`  |
| 1866   | No file  | `53d49b44064a`  |
| 1862   | No file  | `53d49b44064a`  |
| 1854   | No file  | `53d49b44064a`  |
| 1846   | No file  | `53d49b44064a`  |
| 1838   | No file  | `53d49b44064a`  |
| 1832   | No file  | `53d49b44064a`  |
| 1826   | No file  | `53d49b44064a`  |
| 1822   | No file  | `53d49b44064a`  |
| 1818   | No file  | `53d49b44064a`  |
| 1804   | No file  | `53d49b44064a`  |
| 1794   | No file  | `53d49b44064a`  |
| 1790   | No file  | `53d49b44064a`  |
| 1784   | No file  | `53d49b44064a`  |
| 1774   | No file  | `53d49b44064a`  |
| 1771   | No file  | `53d49b44064a`  |
| 1762   | No file  | `53d49b44064a`  |
| 1759   | No file  | `53d49b44064a`  |
| 1754   | No file  | `53d49b44064a`  |
| 1749   | No file  | `53d49b44064a`  |
| 1743   | No file  | `53d49b44064a`  |
| 1737   | No file  | `53d49b44064a`  |
| 1731   | No file  | `53d49b44064a`  |
| 1725   | No file  | `53d49b44064a`  |
| 1717   | No file  | `53d49b44064a`  |
| 1710   | No file  | `53d49b44064a`  |
| 1704   | No file  | `53d49b44064a`  |
| 1698   | No file  | `53d49b44064a`  |
| 1690   | No file  | `53d49b44064a`  |
| 1685   | No file  | `53d49b44064a`  |
| 1680   | No file  | `53d49b44064a`  |
| 1674   | No file  | `53d49b44064a`  |
| 1668   | No file  | `53d49b44064a`  |
| 1659   | No file  | `53d49b44064a`  |
| 1649   | No file  | `53d49b44064a`  |
| 1642   | No file  | `53d49b44064a`  |
| 1636   | No file  | `53d49b44064a`  |
| 1628   | No file  | `53d49b44064a`  |
| 1622   | No file  | `53d49b44064a`  |
| 1614   | No file  | `53d49b44064a`  |
| 1608   | No file  | `53d49b44064a`  |
| 1602   | No file  | `53d49b44064a`  |
| 1598   | No file  | `53d49b44064a`  |
| 1594   | No file  | `53d49b44064a`  |
| 1590   | No file  | `53d49b44064a`  |
| 1587   | No file  | `53d49b44064a`  |
| 1584   | No file  | `53d49b44064a`  |
| 1579   | No file  | `53d49b44064a`  |
| 1572   | No file  | `53d49b44064a`  |
| 1565   | No file  | `53d49b44064a`  |
| 1559   | No file  | `53d49b44064a`  |
| 1554   | No file  | `53d49b44064a`  |
| 1547   | No file  | `53d49b44064a`  |
| 1537   | No file  | `53d49b44064a`  |
| 1529   | No file  | `53d49b44064a`  |
| 1524   | No file  | `53d49b44064a`  |
| 1519   | No file  | `53d49b44064a`  |
| 1509   | No file  | `53d49b44064a`  |
| 1506   | No file  | `53d49b44064a`  |
| 1504   | No file  | `53d49b44064a`  |
| 1500   | No file  | `53d49b44064a`  |
| 1493   | No file  | `53d49b44064a`  |
| 1489   | No file  | `53d49b44064a`  |
| 1485   | No file  | `53d49b44064a`  |
| 1481   | No file  | `53d49b44064a`  |
| 1474   | No file  | `53d49b44064a`  |
| 1466   | No file  | `53d49b44064a`  |
| 1462   | No file  | `53d49b44064a`  |
| 1459   | No file  | `53d49b44064a`  |
| 1453   | No file  | `53d49b44064a`  |
| 1450   | No file  | `53d49b44064a`  |
| 1445   | No file  | `53d49b44064a`  |
| 1439   | No file  | `53d49b44064a`  |
| 1433   | No file  | `53d49b44064a`  |
| 1430   | No file  | `53d49b44064a`  |
| 1426   | No file  | `53d49b44064a`  |
| 1421   | No file  | `53d49b44064a`  |
| 1417   | No file  | `53d49b44064a`  |
| 1416   | No file  | `53d49b44064a`  |
| 1409   | No file  | `53d49b44064a`  |
| 1405   | No file  | `53d49b44064a`  |
| 1401   | No file  | `53d49b44064a`  |
| 1396   | No file  | `53d49b44064a`  |
| 1391   | No file  | `53d49b44064a`  |
| 1390   | No file  | `53d49b44064a`  |
| 1386   | No file  | `53d49b44064a`  |
| 1381   | No file  | `53d49b44064a`  |
| 1379   | No file  | `53d49b44064a`  |
| 1372   | No file  | `53d49b44064a`  |
| 1366   | No file  | `53d49b44064a`  |
| 1364   | No file  | `53d49b44064a`  |
| 1363   | No file  | `53d49b44064a`  |
| 1360   | No file  | `53d49b44064a`  |
| 1358   | No file  | `53d49b44064a`  |
| 1355   | No file  | `53d49b44064a`  |
| 1351   | No file  | `53d49b44064a`  |
| 1348   | No file  | `53d49b44064a`  |
| 1346   | No file  | `53d49b44064a`  |
| 1341   | No file  | `53d49b44064a`  |
| 1340   | No file  | `53d49b44064a`  |
| 1338   | No file  | `53d49b44064a`  |
| 1335   | No file  | `53d49b44064a`  |
| 1333   | No file  | `53d49b44064a`  |
| 1329   | No file  | `53d49b44064a`  |
| 1327   | No file  | `53d49b44064a`  |
| 1324   | No file  | `53d49b44064a`  |
| 1321   | No file  | `53d49b44064a`  |
| 1319   | No file  | `53d49b44064a`  |
| 1318   | No file  | `53d49b44064a`  |
| 1316   | No file  | `53d49b44064a`  |
| 1313   | No file  | `53d49b44064a`  |
| 1311   | No file  | `53d49b44064a`  |
| 1309   | No file  | `53d49b44064a`  |
| 1304   | No file  | `53d49b44064a`  |
| 1292   | No file  | `53d49b44064a`  |
| 1286   | No file  | `53d49b44064a`  |
| 1280   | No file  | `53d49b44064a`  |
| 1276   | No file  | `53d49b44064a`  |
| 1267   | No file  | `53d49b44064a`  |
| 1261   | No file  | `53d49b44064a`  |
| 1256   | No file  | `53d49b44064a`  |
| 1250   | No file  | `53d49b44064a`  |
| 1246   | No file  | `53d49b44064a`  |
| 1239   | No file  | `53d49b44064a`  |
| 1230   | No file  | `53d49b44064a`  |
| 1226   | No file  | `53d49b44064a`  |
| 1220   | No file  | `53d49b44064a`  |
| 1217   | No file  | `53d49b44064a`  |
| 1211   | No file  | `53d49b44064a`  |
| 1210   | No file  | `53d49b44064a`  |
| 1208   | No file  | `53d49b44064a`  |
| 1203   | No file  | `53d49b44064a`  |
| 1197   | No file  | `53d49b44064a`  |
| 1194   | No file  | `53d49b44064a`  |
| 1192   | No file  | `53d49b44064a`  |
| 1187   | No file  | `53d49b44064a`  |
| 1183   | No file  | `53d49b44064a`  |
| 1177   | No file  | `53d49b44064a`  |
| 1173   | No file  | `53d49b44064a`  |
| 1167   | No file  | `53d49b44064a`  |
| 1164   | No file  | `53d49b44064a`  |
| 1156   | No file  | `53d49b44064a`  |
| 1149   | No file  | `53d49b44064a`  |
| 1144   | No file  | `53d49b44064a`  |
| 1137   | No file  | `53d49b44064a`  |
| 1132   | No file  | `53d49b44064a`  |
| 1127   | No file  | `53d49b44064a`  |
| 1122   | No file  | `53d49b44064a`  |
| 1118   | No file  | `53d49b44064a`  |
| 1114   | No file  | `53d49b44064a`  |
| 1109   | No file  | `53d49b44064a`  |
| 1102   | No file  | `53d49b44064a`  |
| 1096   | No file  | `53d49b44064a`  |
| 1088   | No file  | `53d49b44064a`  |
| 1081   | No file  | `53d49b44064a`  |
| 1076   | No file  | `53d49b44064a`  |
| 1069   | No file  | `53d49b44064a`  |
| 1064   | No file  | `53d49b44064a`  |
| 1058   | No file  | `53d49b44064a`  |
| 1051   | No file  | `53d49b44064a`  |
| 1044   | No file  | `53d49b44064a`  |
| 1036   | No file  | `53d49b44064a`  |
| 1026   | No file  | `53d49b44064a`  |
| 1016   | No file  | `53d49b44064a`  |
| 1009   | No file  | `53d49b44064a`  |
| 1005   | No file  | `53d49b44064a`  |
| 1000   | No file  | `53d49b44064a`  |
| 998    | No file  | `53d49b44064a`  |
| 990    | No file  | `53d49b44064a`  |
| 979    | No file  | `53d49b44064a`  |
| 972    | No file  | `53d49b44064a`  |
| 963    | No file  | `53d49b44064a`  |
| 955    | No file  | `53d49b44064a`  |
| 946    | No file  | `53d49b44064a`  |
| 938    | No file  | `53d49b44064a`  |
| 927    | No file  | `53d49b44064a`  |
| 911    | No file  | `53d49b44064a`  |
| 904    | No file  | `53d49b44064a`  |
| 899    | No file  | `53d49b44064a`  |
| 894    | No file  | `53d49b44064a`  |
| 885    | No file  | `53d49b44064a`  |
| 879    | No file  | `53d49b44064a`  |
| 872    | No file  | `53d49b44064a`  |
| 864    | No file  | `53d49b44064a`  |
| 855    | No file  | `53d49b44064a`  |
| 853    | No file  | `53d49b44064a`  |
| 845    | No file  | `53d49b44064a`  |
| 837    | No file  | `53d49b44064a`  |
| 829    | No file  | `53d49b44064a`  |
| 822    | No file  | `53d49b44064a`  |
| 814    | No file  | `53d49b44064a`  |
| 805    | No file  | `53d49b44064a`  |
| 794    | No file  | `53d49b44064a`  |
| 787    | No file  | `53d49b44064a`  |
| 780    | No file  | `53d49b44064a`  |
| 771    | No file  | `53d49b44064a`  |
| 760    | No file  | `53d49b44064a`  |
| 748    | No file  | `53d49b44064a`  |
| 741    | No file  | `53d49b44064a`  |
| 736    | No file  | `53d49b44064a`  |
| 731    | No file  | `53d49b44064a`  |
| 723    | No file  | `53d49b44064a`  |
| 711    | No file  | `53d49b44064a`  |
| 707    | No file  | `53d49b44064a`  |
| 697    | No file  | `53d49b44064a`  |
| 689    | No file  | `53d49b44064a`  |
| 683    | No file  | `53d49b44064a`  |
| 678    | No file  | `53d49b44064a`  |
| 670    | No file  | `53d49b44064a`  |
| 661    | No file  | `53d49b44064a`  |
| 656    | No file  | `53d49b44064a`  |
| 652    | No file  | `53d49b44064a`  |
| 643    | No file  | `53d49b44064a`  |
| 637    | No file  | `53d49b44064a`  |
| 630    | No file  | `53d49b44064a`  |
| 627    | No file  | `53d49b44064a`  |
| 621    | No file  | `53d49b44064a`  |
| 617    | No file  | `53d49b44064a`  |
| 615    | No file  | `53d49b44064a`  |
| 606    | No file  | `53d49b44064a`  |
| 599    | No file  | `53d49b44064a`  |
| 592    | No file  | `53d49b44064a`  |
| 586    | No file  | `53d49b44064a`  |
| 577    | No file  | `53d49b44064a`  |
| 569    | No file  | `53d49b44064a`  |
| 561    | No file  | `53d49b44064a`  |
| 554    | No file  | `53d49b44064a`  |
| 542    | No file  | `53d49b44064a`  |
| 532    | No file  | `53d49b44064a`  |
| 531    | No file  | `53d49b44064a`  |
| 526    | No file  | `53d49b44064a`  |
| 521    | No file  | `53d49b44064a`  |
| 517    | No file  | `53d49b44064a`  |
| 510    | No file  | `53d49b44064a`  |
| 508    | No file  | `53d49b44064a`  |
| 504    | No file  | `53d49b44064a`  |
| 497    | No file  | `53d49b44064a`  |
| 491    | No file  | `53d49b44064a`  |
| 485    | No file  | `53d49b44064a`  |
| 478    | No file  | `53d49b44064a`  |
| 472    | No file  | `53d49b44064a`  |
| 466    | No file  | `53d49b44064a`  |
| 457    | No file  | `53d49b44064a`  |
| 452    | No file  | `53d49b44064a`  |
| 449    | No file  | `53d49b44064a`  |
| 435    | No file  | `53d49b44064a`  |

<!-- versions:end -->

## Companion Files

None. The service names come from `CppEnums.GameServiceType` in
`global_define_cpp_enum.luac`.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 5 bytes + groups)

| Offset  | Type               | Field        | Notes                                                    |
| ------- | ------------------ | ------------ | -------------------------------------------------------- |
| `+0x00` | u8                 | service_type | `CppEnums.GameServiceType`; one row per value             |
| `+0x01` | u32                | group_count  | Number of groups: `5`, or `1` on `CS_ALPHA` and `CS_REAL` (client 3474) |
| `+0x05` | Group[group_count] | groups       | See Group                                                |

### Group (variable: 8 bytes + entries)

| Offset  | Type               | Field         | Notes                                       |
| ------- | ------------------ | ------------- | ------------------------------------------- |
| `+0x00` | u32                | instance_type | `11`, `16`, `0`, `8` or `22`, in this order |
| `+0x04` | u32                | entry_count   | Number of entries                           |
| `+0x08` | Entry[entry_count] | entries       | See Entry                                   |

### Entry (20 bytes)

| Offset  | Type     | Field               | Notes                                                        |
| ------- | -------- | ------------------- | ------------------------------------------------------------ |
| `+0x00` | u16      | entry_instance_type | Equal to the group's `instance_type`                         |
| `+0x02` | u16      | instance_map_key    | `instancefield.dbss` key: `27` (`Yonggung`) in group `16`, `30` (`PAPUCRIO_ARENA`) in group `0`, else `65535` for none |
| `+0x04` | u8       | entry_service_type  | Equal to the row's `service_type`                            |
| `+0x05` | u8       | nation_type         | `3`, or `0` to `2` on the rows with more entries, see Rows   |
| `+0x06` | u8[7][2] | open_times          | An open and a close hour per weekday, see Open Hours         |

## Rows

On client 3474 the 26 rows are the `ALPHA` and `REAL` values of 13
services; `0`, `1`, `4` and `23` to `26`, `29` to `32` have no row.

| Service types                                                | Groups                     | Entries per group | `nation_type` | Row bytes |
| ------------------------------------------------------------ | -------------------------- | ----------------- | ------------- | --------- |
| 22 rows (`KOR`, `JPN`, `RUS`, `KR2`, `TW`, `SA`, `TH`, `ID`, `TR`, `GT`, `ASIA`) | `11`, `16`, `0`, `8`, `22` | 1, 1, 1, 4, 1     | `3`           | 205       |
| `11` `NA_ALPHA`, `12` `NA_REAL`                              | `11`, `16`, `0`, `8`, `22` | 2, 2, 2, 8, 2     | `0`, `1`      | 365       |
| `33` `CS_ALPHA`, `34` `CS_REAL`                              | `8`                        | 12                | `0`, `1`, `2` | 253       |

On the `NA` and `CS` rows the entries of a group cycle through the
`nation_type` values (`0`, `1`, `0`, `1`, ... or `0`, `1`, `2`, ...).

## Open Hours

`open_times` holds seven pairs per entry. On client 3474 every value is
`0` to `23`. Where the pairs of an entry differ, the first and the
seventh pair differ from the five between them (`13, 1` on the first and
seventh, `17, 1` on the others), the shape of a week with Sunday first and
Saturday last. Examples on the `KOR_REAL` row:

| Group | Pairs (first to seventh)                                  |
| ----- | --------------------------------------------------------- |
| `11`  | `10, 1` on all seven                                      |
| `16`  | `14, 2`, the fifth `10, 2` (also on `KOR_ALPHA` and `KR2`) |
| `0`   | `14, 2` on all seven                                      |
| `8`   | `13, 1` / `17, 1` (weekend / weekdays) and `10, 1`, twice  |
| `22`  | `13, 1` / `17, 1`                                         |

On `NA_REAL` the `nation_type` `0` and `1` entries of a group lie 7 to 9
apart: group `11` is `17, 8` and `10, 1`, group `16` `21, 9` and `12, 0`.
The `CS_REAL` entries of group `8` run `23, 5`, `16, 22` and `10, 16` for
`nation_type` `0` to `2`.

## Field Names

`service_type` takes its name from the value set: the 26 keys are exactly
the `ALPHA` / `REAL` pairs of `CppEnums.GameServiceType` (`2` / `3` `KOR`,
`11` / `12` `NA`, `33` / `34` `CS`, `35` / `36` `ASIA`), and every entry
repeats its row's key.

The other names are the columns of the `InstanceDungeonTime` sheet of a set of
server sheets from about client 2052: `instanceType`, `InstanceMapKey`,
`PA_GAME_SERVICE_TYPE`, `PA_GAME_NATION_TYPE` and `OpenTime_0` to `OpenTime_6`
(`9;2` in a cell). The 66 rows of client 2052 equal its 66 rows in every field.
An empty map cell is `65535` and an empty time cell `0, 0`.

The second hour is when the map closes, no duration: on client 2052 the entry
with `12, 0` on the weekend has `15, 0` on the five days between. The file is not
in client 1784.

## Open Questions

### What Each Instance Type Is

The file only has the numbers `0`, `8`, `11`, `16` and `22`. The Lua knows
contents types such as `__eInstanceContentsType_RedBattleField`, but the client
sets their values.
