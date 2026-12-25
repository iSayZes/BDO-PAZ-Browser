# `mansiondata.dbss` Format

## Purpose

The furniture characters that belong to the manor: one row per
installation character. On client 3482 the file lists 498 characters (304
on client 1784): 234 named `[Manor] ...` ("[Manor] Starspun Chandelier",
`4398`) or `[Event] [Manor] ...` in LOC type 6, 216 development objects
named `Dev ...` ("Dev Plant13- AfricanIron", `4454`), 4 more with a name and
44 keys (`6956` to `15993`) with no `characterstatic.dbss` row. Companion
`mansiondataoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------ | ----- | -------------- | --------- |
| 2      | 3561 and later | `mansiondata.dbss`       | 4,984 | 498 Row        | 10        |
| 2      | 3561 and later | `mansiondataoffset.dbss` | 5,980 | 498 Offset Row | 12        |
| 1      | 1537 to 3537   | `mansiondata.dbss`       | 2,992 | 498 Row        | 6         |
| 1      | 1537 to 3537   | `mansiondataoffset.dbss` | 4,984 | 498 Offset Row | 10        |

| Layout | File                     | Known            | Unknown       |
| ------ | ------------------------ | ---------------- | ------------- |
| 2      | `mansiondata.dbss`       | 3,988 B (80.0%)  | 996 B (20.0%) |
| 2      | `mansiondataoffset.dbss` | 5,980 B (100.0%) | 0 B (0.0%)    |
| 1      | `mansiondata.dbss`       | 1,996 B (66.7%)  | 996 B (33.3%) |
| 1      | `mansiondataoffset.dbss` | 4,984 B (100.0%) | 0 B (0.0%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `c071ce396777`  |
| 3537   | Layout 1 | `c071ce396777`  |
| 3483   | Layout 1 | `e4efd28cf73f`  |
| 3482   | Layout 1 | `c071ce396777`  |
| 3474   | Layout 1 | `c071ce396777`  |
| 3473   | Layout 1 | `c071ce396777`  |
| 3464   | Layout 1 | `c071ce396777`  |
| 3458   | Layout 1 | `c071ce396777`  |
| 3454   | Layout 1 | `c071ce396777`  |
| 3444   | Layout 1 | `c071ce396777`  |
| 3435   | Layout 1 | `c071ce396777`  |
| 3426   | Layout 1 | `c071ce396777`  |
| 3418   | Layout 1 | `c071ce396777`  |
| 3412   | Layout 1 | `c071ce396777`  |
| 3402   | Layout 1 | `c071ce396777`  |
| 3396   | Layout 1 | `c071ce396777`  |
| 3387   | Layout 1 | `c071ce396777`  |
| 3381   | Layout 1 | `c071ce396777`  |
| 3373   | Layout 1 | `c071ce396777`  |
| 3364   | Layout 1 | `c071ce396777`  |
| 3356   | Layout 1 | `c071ce396777`  |
| 3349   | Layout 1 | `c071ce396777`  |
| 3342   | Layout 1 | `c071ce396777`  |
| 3335   | Layout 1 | `c071ce396777`  |
| 3326   | Layout 1 | `c071ce396777`  |
| 3321   | Layout 1 | `c071ce396777`  |
| 3314   | Layout 1 | `c071ce396777`  |
| 3303   | Layout 1 | `c071ce396777`  |
| 3302   | Layout 1 | `c071ce396777`  |
| 3293   | Layout 1 | `c071ce396777`  |
| 3283   | Layout 1 | `c071ce396777`  |
| 3275   | Layout 1 | `c071ce396777`  |
| 3267   | Layout 1 | `c071ce396777`  |
| 3258   | Layout 1 | `c071ce396777`  |
| 3251   | Layout 1 | `c071ce396777`  |
| 3242   | Layout 1 | `c071ce396777`  |
| 3235   | Layout 1 | `c071ce396777`  |
| 3229   | Layout 1 | `c071ce396777`  |
| 3212   | Layout 1 | `c071ce396777`  |
| 3203   | Layout 1 | `c071ce396777`  |
| 3193   | Layout 1 | `c071ce396777`  |
| 3186   | Layout 1 | `c071ce396777`  |
| 3177   | Layout 1 | `c071ce396777`  |
| 3169   | Layout 1 | `c071ce396777`  |
| 3158   | Layout 1 | `c071ce396777`  |
| 3151   | Layout 1 | `c071ce396777`  |
| 3144   | Layout 1 | `c071ce396777`  |
| 3133   | Layout 1 | `c071ce396777`  |
| 3125   | Layout 1 | `c071ce396777`  |
| 3118   | Layout 1 | `c071ce396777`  |
| 3111   | Layout 1 | `c071ce396777`  |
| 3103   | Layout 1 | `c071ce396777`  |
| 3095   | Layout 1 | `c071ce396777`  |
| 3086   | Layout 1 | `c071ce396777`  |
| 3072   | Layout 1 | `c071ce396777`  |
| 3062   | Layout 1 | `c071ce396777`  |
| 3052   | Layout 1 | `c071ce396777`  |
| 3045   | Layout 1 | `c071ce396777`  |
| 3037   | Layout 1 | `c071ce396777`  |
| 3030   | Layout 1 | `c071ce396777`  |
| 3021   | Layout 1 | `c071ce396777`  |
| 3012   | Layout 1 | `c071ce396777`  |
| 3002   | Layout 1 | `c071ce396777`  |
| 2995   | Layout 1 | `c071ce396777`  |
| 2987   | Layout 1 | `c071ce396777`  |
| 2978   | Layout 1 | `c071ce396777`  |
| 2970   | Layout 1 | `c071ce396777`  |
| 2959   | Layout 1 | `c071ce396777`  |
| 2951   | Layout 1 | `c071ce396777`  |
| 2942   | Layout 1 | `c071ce396777`  |
| 2935   | Layout 1 | `c071ce396777`  |
| 2932   | Layout 1 | `c071ce396777`  |
| 2923   | Layout 1 | `c071ce396777`  |
| 2919   | Layout 1 | `c071ce396777`  |
| 2907   | Layout 1 | `c071ce396777`  |
| 2900   | Layout 1 | `c071ce396777`  |
| 2891   | Layout 1 | `c071ce396777`  |
| 2882   | Layout 1 | `c071ce396777`  |
| 2872   | Layout 1 | `c071ce396777`  |
| 2863   | Layout 1 | `c071ce396777`  |
| 2855   | Layout 1 | `c071ce396777`  |
| 2849   | Layout 1 | `c071ce396777`  |
| 2844   | Layout 1 | `c071ce396777`  |
| 2834   | Layout 1 | `c071ce396777`  |
| 2825   | Layout 1 | `c071ce396777`  |
| 2819   | Layout 1 | `c071ce396777`  |
| 2811   | Layout 1 | `c071ce396777`  |
| 2803   | Layout 1 | `c071ce396777`  |
| 2794   | Layout 1 | `c071ce396777`  |
| 2783   | Layout 1 | `c071ce396777`  |
| 2774   | Layout 1 | `c071ce396777`  |
| 2765   | Layout 1 | `c071ce396777`  |
| 2756   | Layout 1 | `c071ce396777`  |
| 2750   | Layout 1 | `c071ce396777`  |
| 2743   | Layout 1 | `c071ce396777`  |
| 2736   | Layout 1 | `c071ce396777`  |
| 2726   | Layout 1 | `c071ce396777`  |
| 2717   | Layout 1 | `c071ce396777`  |
| 2709   | Layout 1 | `c071ce396777`  |
| 2703   | Layout 1 | `c071ce396777`  |
| 2695   | Layout 1 | `c071ce396777`  |
| 2684   | Layout 1 | `c071ce396777`  |
| 2672   | Layout 1 | `c071ce396777`  |
| 2665   | Layout 1 | `c071ce396777`  |
| 2657   | Layout 1 | `c071ce396777`  |
| 2649   | Layout 1 | `c071ce396777`  |
| 2644   | Layout 1 | `c071ce396777`  |
| 2637   | Layout 1 | `c071ce396777`  |
| 2629   | Layout 1 | `c071ce396777`  |
| 2619   | Layout 1 | `c071ce396777`  |
| 2612   | Layout 1 | `c071ce396777`  |
| 2606   | Layout 1 | `c071ce396777`  |
| 2602   | Layout 1 | `c071ce396777`  |
| 2601   | Layout 1 | `c071ce396777`  |
| 2592   | Layout 1 | `c071ce396777`  |
| 2583   | Layout 1 | `c071ce396777`  |
| 2575   | Layout 1 | `c071ce396777`  |
| 2567   | Layout 1 | `c071ce396777`  |
| 2560   | Layout 1 | `c071ce396777`  |
| 2553   | Layout 1 | `c071ce396777`  |
| 2545   | Layout 1 | `c071ce396777`  |
| 2538   | Layout 1 | `c071ce396777`  |
| 2529   | Layout 1 | `c071ce396777`  |
| 2519   | Layout 1 | `c071ce396777`  |
| 2513   | Layout 1 | `c071ce396777`  |
| 2510   | Layout 1 | `c071ce396777`  |
| 2507   | Layout 1 | `c071ce396777`  |
| 2503   | Layout 1 | `c071ce396777`  |
| 2498   | Layout 1 | `c071ce396777`  |
| 2492   | Layout 1 | `c071ce396777`  |
| 2487   | Layout 1 | `c071ce396777`  |
| 2480   | Layout 1 | `c071ce396777`  |
| 2474   | Layout 1 | `c071ce396777`  |
| 2468   | Layout 1 | `c071ce396777`  |
| 2460   | Layout 1 | `c071ce396777`  |
| 2453   | Layout 1 | `c071ce396777`  |
| 2444   | Layout 1 | `c071ce396777`  |
| 2438   | Layout 1 | `c071ce396777`  |
| 2434   | Layout 1 | `c071ce396777`  |
| 2429   | Layout 1 | `c071ce396777`  |
| 2421   | Layout 1 | `c071ce396777`  |
| 2414   | Layout 1 | `c071ce396777`  |
| 2407   | Layout 1 | `c071ce396777`  |
| 2401   | Layout 1 | `c071ce396777`  |
| 2397   | Layout 1 | `c071ce396777`  |
| 2393   | Layout 1 | `c071ce396777`  |
| 2384   | Layout 1 | `c071ce396777`  |
| 2378   | Layout 1 | `c071ce396777`  |
| 2372   | Layout 1 | `c071ce396777`  |
| 2358   | Layout 1 | `c071ce396777`  |
| 2352   | Layout 1 | `c071ce396777`  |
| 2347   | Layout 1 | `c071ce396777`  |
| 2343   | Layout 1 | `c071ce396777`  |
| 2335   | Layout 1 | `c071ce396777`  |
| 2327   | Layout 1 | `c071ce396777`  |
| 2324   | Layout 1 | `c071ce396777`  |
| 2319   | Layout 1 | `c071ce396777`  |
| 2313   | Layout 1 | `c071ce396777`  |
| 2308   | Layout 1 | `c071ce396777`  |
| 2302   | Layout 1 | `c071ce396777`  |
| 2295   | Layout 1 | `c071ce396777`  |
| 2290   | Layout 1 | `c071ce396777`  |
| 2284   | Layout 1 | `c071ce396777`  |
| 2276   | Layout 1 | `c071ce396777`  |
| 2269   | Layout 1 | `c071ce396777`  |
| 2259   | Layout 1 | `c071ce396777`  |
| 2250   | Layout 1 | `c071ce396777`  |
| 2243   | Layout 1 | `c071ce396777`  |
| 2235   | Layout 1 | `c071ce396777`  |
| 2229   | Layout 1 | `c071ce396777`  |
| 2224   | Layout 1 | `c071ce396777`  |
| 2218   | Layout 1 | `c071ce396777`  |
| 2215   | Layout 1 | `c071ce396777`  |
| 2207   | Layout 1 | `c071ce396777`  |
| 2203   | Layout 1 | `c071ce396777`  |
| 2196   | Layout 1 | `c071ce396777`  |
| 2192   | Layout 1 | `c071ce396777`  |
| 2189   | Layout 1 | `c071ce396777`  |
| 2183   | Layout 1 | `c071ce396777`  |
| 2179   | Layout 1 | `c071ce396777`  |
| 2171   | Layout 1 | `c071ce396777`  |
| 2163   | Layout 1 | `c071ce396777`  |
| 2156   | Layout 1 | `c071ce396777`  |
| 2151   | Layout 1 | `c071ce396777`  |
| 2147   | Layout 1 | `c071ce396777`  |
| 2142   | Layout 1 | `c071ce396777`  |
| 2138   | Layout 1 | `c071ce396777`  |
| 2134   | Layout 1 | `c071ce396777`  |
| 2130   | Layout 1 | `c071ce396777`  |
| 2122   | Layout 1 | `c071ce396777`  |
| 2107   | Layout 1 | `c071ce396777`  |
| 2098   | Layout 1 | `c071ce396777`  |
| 2089   | Layout 1 | `c071ce396777`  |
| 2081   | Layout 1 | `c071ce396777`  |
| 2073   | Layout 1 | `c071ce396777`  |
| 2067   | Layout 1 | `c071ce396777`  |
| 2063   | Layout 1 | `c071ce396777`  |
| 2059   | Layout 1 | `c071ce396777`  |
| 2052   | Layout 1 | `c071ce396777`  |
| 2044   | Layout 1 | `c071ce396777`  |
| 2039   | Layout 1 | `c071ce396777`  |
| 2032   | Layout 1 | `c071ce396777`  |
| 2025   | Layout 1 | `c071ce396777`  |
| 2011   | Layout 1 | `c071ce396777`  |
| 2005   | Layout 1 | `c071ce396777`  |
| 2000   | Layout 1 | `c071ce396777`  |
| 1996   | Layout 1 | `c071ce396777`  |
| 1991   | Layout 1 | `c071ce396777`  |
| 1985   | Layout 1 | `c071ce396777`  |
| 1980   | Layout 1 | `c071ce396777`  |
| 1969   | Layout 1 | `c071ce396777`  |
| 1964   | Layout 1 | `c071ce396777`  |
| 1958   | Layout 1 | `c071ce396777`  |
| 1950   | Layout 1 | `c071ce396777`  |
| 1945   | Layout 1 | `c071ce396777`  |
| 1937   | Layout 1 | `c071ce396777`  |
| 1933   | Layout 1 | `c071ce396777`  |
| 1927   | Layout 1 | `c071ce396777`  |
| 1921   | Layout 1 | `c071ce396777`  |
| 1914   | Layout 1 | `c071ce396777`  |
| 1908   | Layout 1 | `c071ce396777`  |
| 1897   | Layout 1 | `c071ce396777`  |
| 1892   | Layout 1 | `c071ce396777`  |
| 1886   | Layout 1 | `c071ce396777`  |
| 1881   | Layout 1 | `c071ce396777`  |
| 1871   | Layout 1 | `c071ce396777`  |
| 1866   | Layout 1 | `c071ce396777`  |
| 1862   | Layout 1 | `c071ce396777`  |
| 1854   | Layout 1 | `c071ce396777`  |
| 1846   | Layout 1 | `c071ce396777`  |
| 1838   | Layout 1 | `c071ce396777`  |
| 1832   | Layout 1 | `c071ce396777`  |
| 1826   | Layout 1 | `c071ce396777`  |
| 1822   | Layout 1 | `c071ce396777`  |
| 1818   | Layout 1 | `c071ce396777`  |
| 1804   | Layout 1 | `c071ce396777`  |
| 1794   | Layout 1 | `c071ce396777`  |
| 1790   | Layout 1 | `c071ce396777`  |
| 1784   | Layout 1 | `c071ce396777`  |
| 1774   | Layout 1 | `c071ce396777`  |
| 1771   | Layout 1 | `c071ce396777`  |
| 1762   | Layout 1 | `c071ce396777`  |
| 1759   | Layout 1 | `c071ce396777`  |
| 1754   | Layout 1 | `c071ce396777`  |
| 1749   | Layout 1 | `c071ce396777`  |
| 1743   | Layout 1 | `c071ce396777`  |
| 1737   | Layout 1 | `c071ce396777`  |
| 1731   | Layout 1 | `c071ce396777`  |
| 1725   | Layout 1 | `c071ce396777`  |
| 1717   | Layout 1 | `c071ce396777`  |
| 1710   | Layout 1 | `c071ce396777`  |
| 1704   | Layout 1 | `c071ce396777`  |
| 1698   | Layout 1 | `c071ce396777`  |
| 1690   | Layout 1 | `c071ce396777`  |
| 1685   | Layout 1 | `c071ce396777`  |
| 1680   | Layout 1 | `c071ce396777`  |
| 1674   | Layout 1 | `c071ce396777`  |
| 1668   | Layout 1 | `c071ce396777`  |
| 1659   | Layout 1 | `c071ce396777`  |
| 1649   | Layout 1 | `c071ce396777`  |
| 1642   | Layout 1 | `c071ce396777`  |
| 1636   | Layout 1 | `c071ce396777`  |
| 1628   | Layout 1 | `c071ce396777`  |
| 1622   | Layout 1 | `c071ce396777`  |
| 1614   | Layout 1 | `c071ce396777`  |
| 1608   | Layout 1 | `c071ce396777`  |
| 1602   | Layout 1 | `c071ce396777`  |
| 1598   | Layout 1 | `c071ce396777`  |
| 1594   | Layout 1 | `c071ce396777`  |
| 1590   | Layout 1 | `c071ce396777`  |
| 1587   | Layout 1 | `c071ce396777`  |
| 1584   | Layout 1 | `c071ce396777`  |
| 1579   | Layout 1 | `c071ce396777`  |
| 1572   | Layout 1 | `c071ce396777`  |
| 1565   | Layout 1 | `c071ce396777`  |
| 1559   | Layout 1 | `c071ce396777`  |
| 1554   | Layout 1 | `c071ce396777`  |
| 1547   | Layout 1 | `c071ce396777`  |
| 1537   | Layout 1 | `c071ce396777`  |
| 1529   | No file  | `c071ce396777`  |
| 1524   | No file  | `c071ce396777`  |
| 1519   | No file  | `c071ce396777`  |
| 1509   | No file  | `c071ce396777`  |
| 1506   | No file  | `c071ce396777`  |
| 1504   | No file  | `c071ce396777`  |
| 1500   | No file  | `c071ce396777`  |
| 1493   | No file  | `c071ce396777`  |
| 1489   | No file  | `c071ce396777`  |
| 1485   | No file  | `c071ce396777`  |
| 1481   | No file  | `c071ce396777`  |
| 1474   | No file  | `c071ce396777`  |
| 1466   | No file  | `c071ce396777`  |
| 1462   | No file  | `c071ce396777`  |
| 1459   | No file  | `c071ce396777`  |
| 1453   | No file  | `c071ce396777`  |
| 1450   | No file  | `c071ce396777`  |
| 1445   | No file  | `c071ce396777`  |
| 1439   | No file  | `c071ce396777`  |
| 1433   | No file  | `c071ce396777`  |
| 1430   | No file  | `c071ce396777`  |
| 1426   | No file  | `c071ce396777`  |
| 1421   | No file  | `c071ce396777`  |
| 1417   | No file  | `c071ce396777`  |
| 1416   | No file  | `c071ce396777`  |
| 1409   | No file  | `c071ce396777`  |
| 1405   | No file  | `c071ce396777`  |
| 1401   | No file  | `c071ce396777`  |
| 1396   | No file  | `c071ce396777`  |
| 1391   | No file  | `c071ce396777`  |
| 1390   | No file  | `c071ce396777`  |
| 1386   | No file  | `c071ce396777`  |
| 1381   | No file  | `c071ce396777`  |
| 1379   | No file  | `c071ce396777`  |
| 1372   | No file  | `c071ce396777`  |
| 1366   | No file  | `c071ce396777`  |
| 1364   | No file  | `c071ce396777`  |
| 1363   | No file  | `c071ce396777`  |
| 1360   | No file  | `c071ce396777`  |
| 1358   | No file  | `c071ce396777`  |
| 1355   | No file  | `c071ce396777`  |
| 1351   | No file  | `c071ce396777`  |
| 1348   | No file  | `c071ce396777`  |
| 1346   | No file  | `c071ce396777`  |
| 1341   | No file  | `c071ce396777`  |
| 1340   | No file  | `c071ce396777`  |
| 1338   | No file  | `c071ce396777`  |
| 1335   | No file  | `c071ce396777`  |
| 1333   | No file  | `c071ce396777`  |
| 1329   | No file  | `c071ce396777`  |
| 1327   | No file  | `c071ce396777`  |
| 1324   | No file  | `c071ce396777`  |
| 1321   | No file  | `c071ce396777`  |
| 1319   | No file  | `c071ce396777`  |
| 1318   | No file  | `c071ce396777`  |
| 1316   | No file  | `c071ce396777`  |
| 1313   | No file  | `c071ce396777`  |
| 1311   | No file  | `c071ce396777`  |
| 1309   | No file  | `c071ce396777`  |
| 1304   | No file  | `c071ce396777`  |
| 1292   | No file  | `c071ce396777`  |
| 1286   | No file  | `c071ce396777`  |
| 1280   | No file  | `c071ce396777`  |
| 1276   | No file  | `c071ce396777`  |
| 1267   | No file  | `c071ce396777`  |
| 1261   | No file  | `c071ce396777`  |
| 1256   | No file  | `c071ce396777`  |
| 1250   | No file  | `c071ce396777`  |
| 1246   | No file  | `c071ce396777`  |
| 1239   | No file  | `c071ce396777`  |
| 1230   | No file  | `c071ce396777`  |
| 1226   | No file  | `c071ce396777`  |
| 1220   | No file  | `c071ce396777`  |
| 1217   | No file  | `c071ce396777`  |
| 1211   | No file  | `c071ce396777`  |
| 1210   | No file  | `c071ce396777`  |
| 1208   | No file  | `c071ce396777`  |
| 1203   | No file  | `c071ce396777`  |
| 1197   | No file  | `c071ce396777`  |
| 1194   | No file  | `c071ce396777`  |
| 1192   | No file  | `c071ce396777`  |
| 1187   | No file  | `c071ce396777`  |
| 1183   | No file  | `c071ce396777`  |
| 1177   | No file  | `c071ce396777`  |
| 1173   | No file  | `c071ce396777`  |
| 1167   | No file  | `c071ce396777`  |
| 1164   | No file  | `c071ce396777`  |
| 1156   | No file  | `c071ce396777`  |
| 1149   | No file  | `c071ce396777`  |
| 1144   | No file  | `c071ce396777`  |
| 1137   | No file  | `c071ce396777`  |
| 1132   | No file  | `c071ce396777`  |
| 1127   | No file  | `c071ce396777`  |
| 1122   | No file  | `c071ce396777`  |
| 1118   | No file  | `c071ce396777`  |
| 1114   | No file  | `c071ce396777`  |
| 1109   | No file  | `c071ce396777`  |
| 1102   | No file  | `c071ce396777`  |
| 1096   | No file  | `c071ce396777`  |
| 1088   | No file  | `c071ce396777`  |
| 1081   | No file  | `c071ce396777`  |
| 1076   | No file  | `c071ce396777`  |
| 1069   | No file  | `c071ce396777`  |
| 1064   | No file  | `c071ce396777`  |
| 1058   | No file  | `c071ce396777`  |
| 1051   | No file  | `c071ce396777`  |
| 1044   | No file  | `c071ce396777`  |
| 1036   | No file  | `c071ce396777`  |
| 1026   | No file  | `c071ce396777`  |
| 1016   | No file  | `c071ce396777`  |
| 1009   | No file  | `c071ce396777`  |
| 1005   | No file  | `c071ce396777`  |
| 1000   | No file  | `c071ce396777`  |
| 998    | No file  | `c071ce396777`  |
| 990    | No file  | `c071ce396777`  |
| 979    | No file  | `c071ce396777`  |
| 972    | No file  | `c071ce396777`  |
| 963    | No file  | `c071ce396777`  |
| 955    | No file  | `c071ce396777`  |
| 946    | No file  | `c071ce396777`  |
| 938    | No file  | `c071ce396777`  |
| 927    | No file  | `c071ce396777`  |
| 911    | No file  | `c071ce396777`  |
| 904    | No file  | `c071ce396777`  |
| 899    | No file  | `c071ce396777`  |
| 894    | No file  | `c071ce396777`  |
| 885    | No file  | `c071ce396777`  |
| 879    | No file  | `c071ce396777`  |
| 872    | No file  | `c071ce396777`  |
| 864    | No file  | `c071ce396777`  |
| 855    | No file  | `c071ce396777`  |
| 853    | No file  | `c071ce396777`  |
| 845    | No file  | `c071ce396777`  |
| 837    | No file  | `c071ce396777`  |
| 829    | No file  | `c071ce396777`  |
| 822    | No file  | `c071ce396777`  |
| 814    | No file  | `c071ce396777`  |
| 805    | No file  | `c071ce396777`  |
| 794    | No file  | `c071ce396777`  |
| 787    | No file  | `c071ce396777`  |
| 780    | No file  | `c071ce396777`  |
| 771    | No file  | `c071ce396777`  |
| 760    | No file  | `c071ce396777`  |
| 748    | No file  | `c071ce396777`  |
| 741    | No file  | `c071ce396777`  |
| 736    | No file  | `c071ce396777`  |
| 731    | No file  | `c071ce396777`  |
| 723    | No file  | `c071ce396777`  |
| 711    | No file  | `c071ce396777`  |
| 707    | No file  | `c071ce396777`  |
| 697    | No file  | `c071ce396777`  |
| 689    | No file  | `c071ce396777`  |
| 683    | No file  | `c071ce396777`  |
| 678    | No file  | `c071ce396777`  |
| 670    | No file  | `c071ce396777`  |
| 661    | No file  | `c071ce396777`  |
| 656    | No file  | `c071ce396777`  |
| 652    | No file  | `c071ce396777`  |
| 643    | No file  | `c071ce396777`  |
| 637    | No file  | `c071ce396777`  |
| 630    | No file  | `c071ce396777`  |
| 627    | No file  | `c071ce396777`  |
| 621    | No file  | `c071ce396777`  |
| 617    | No file  | `c071ce396777`  |
| 615    | No file  | `c071ce396777`  |
| 606    | No file  | `c071ce396777`  |
| 599    | No file  | `c071ce396777`  |
| 592    | No file  | `c071ce396777`  |
| 586    | No file  | `c071ce396777`  |
| 577    | No file  | `c071ce396777`  |
| 569    | No file  | `c071ce396777`  |
| 561    | No file  | `c071ce396777`  |
| 554    | No file  | `c071ce396777`  |
| 542    | No file  | `c071ce396777`  |
| 532    | No file  | `c071ce396777`  |
| 531    | No file  | `c071ce396777`  |
| 526    | No file  | `c071ce396777`  |
| 521    | No file  | `c071ce396777`  |
| 517    | No file  | `c071ce396777`  |
| 510    | No file  | `c071ce396777`  |
| 508    | No file  | `c071ce396777`  |
| 504    | No file  | `c071ce396777`  |
| 497    | No file  | `c071ce396777`  |
| 491    | No file  | `c071ce396777`  |
| 485    | No file  | `c071ce396777`  |
| 478    | No file  | `c071ce396777`  |
| 472    | No file  | `c071ce396777`  |
| 466    | No file  | `c071ce396777`  |
| 457    | No file  | `c071ce396777`  |
| 452    | No file  | `c071ce396777`  |
| 449    | No file  | `c071ce396777`  |
| 435    | No file  | `c071ce396777`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                    |
| ---------------------------- | -------- | --------------------------------------------------------------------------------------- |
| `mansiondataoffset.dbss`     | Optional | `character_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a key without a row shows as plain text              |
| `languagedata_en.loc`        | Optional | Furniture names, LOC type 6                                                              |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, its copy and the key of the offset file to
u32. The hex in an `unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

The file is 4 + 10 x `count` bytes.

### Row (10 bytes)

| Offset  | Type | Field             | Notes                                                               |
| ------- | ---- | ----------------- | ------------------------------------------------------------------- |
| `+0x00` | u32  | character_key     | Row key: the furniture installation, a `characterstatic.dbss` character |
| `+0x04` | u32  | character_key_dup | Equal to `character_key` on every row; the offset index points here |
| `+0x08` | u8   | unknown_04        | `1` on every row (clients 1784 and 3482); see Open Questions        |
| `+0x09` | u8   | unknown_05        | `0` on every row (clients 1784 and 3482); see Open Questions        |

The rows are in no key order; client 3482 opens with 4398, 4454, 4390.

### `mansiondataoffset.dbss`

Bare offset table into `mansiondata.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                               |
| ------- | ----------------- | ----- | ----------------------------------- |
| `+0x00` | u32               | count | Equals the `mansiondata.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                      |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                                 |
| ------- | ---- | ------------- | ----------------------------------------------------- |
| `+0x00` | u32  | character_key | Key of the row it points at                           |
| `+0x04` | u32  | data_offset   | Row start + 4, at `character_key_dup`                 |
| `+0x08` | u32  | data_size     | `6` on every row: the row less its key                |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in another order than the file; on clients 1784 and 3482 every
index row points at the row with its key.

## Layout 1

The character keys are u16, so a row is 6 bytes. An offset row's `data_offset`
points 2 bytes into its row.

### Row (6 bytes)

| Offset  | Type | Field             | Notes                                                               |
| ------- | ---- | ----------------- | ------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u16  | character_key_dup | |
| `+0x04` | u8   | unknown_04 | |
| `+0x05` | u8   | unknown_05 | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                 |
| ------- | ---- | ------------- | ----------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Field Names

The `MansionData_Table` sheet of a private server's `DataSheets.bexcel` on
client 1784 has the columns `CharacterKey`, `Type`, `Kind` and
`ContentsGroupKey`, 304 rows: `character_key` matches `CharacterKey` on 304
of 304. Every row of the sheet holds `Type` `1`, `Kind` `2` and
`ContentsGroupKey` `1622`. The 2016 client's debug symbols have no struct
for the table.

## Notes

- The client Lua asks whether an item is manor furniture through
  `ToClient_isMansionInstallationItem()`; no Lua call reads a field of this
  table.

## Open Questions

### What the Two u8 Fields Hold

`unknown_04` is `1` and `unknown_05` is `0` on every row of clients 1784
and 3482. The sheet's `Type` (`1` on every row) is a lead for
`unknown_04`, but a match on one constant value does not fix the column,
and `Kind` (`2` on every row) matches neither field.
