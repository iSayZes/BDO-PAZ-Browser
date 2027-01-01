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

| Layout | File                     | Known            | Unknown    |
| ------ | ------------------------ | ---------------- | ---------- |
| 2      | `mansiondata.dbss`       | 4,984 B (100.0%) | 0 B (0.0%) |
| 2      | `mansiondataoffset.dbss` | 5,980 B (100.0%) | 0 B (0.0%) |
| 1      | `mansiondata.dbss`       | 2,992 B (100.0%) | 0 B (0.0%) |
| 1      | `mansiondataoffset.dbss` | 4,984 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `faed9265c88a`  |
| 3561   | Layout 2 | `faed9265c88a`  |
| 3537   | Layout 1 | `faed9265c88a`  |
| 3483   | Layout 1 | `faed9265c88a`  |
| 3482   | Layout 1 | `faed9265c88a`  |
| 3474   | Layout 1 | `faed9265c88a`  |
| 3473   | Layout 1 | `faed9265c88a`  |
| 3464   | Layout 1 | `faed9265c88a`  |
| 3458   | Layout 1 | `faed9265c88a`  |
| 3454   | Layout 1 | `faed9265c88a`  |
| 3444   | Layout 1 | `faed9265c88a`  |
| 3435   | Layout 1 | `faed9265c88a`  |
| 3426   | Layout 1 | `faed9265c88a`  |
| 3418   | Layout 1 | `faed9265c88a`  |
| 3412   | Layout 1 | `faed9265c88a`  |
| 3402   | Layout 1 | `faed9265c88a`  |
| 3396   | Layout 1 | `faed9265c88a`  |
| 3387   | Layout 1 | `faed9265c88a`  |
| 3381   | Layout 1 | `faed9265c88a`  |
| 3373   | Layout 1 | `faed9265c88a`  |
| 3364   | Layout 1 | `faed9265c88a`  |
| 3356   | Layout 1 | `faed9265c88a`  |
| 3349   | Layout 1 | `faed9265c88a`  |
| 3342   | Layout 1 | `faed9265c88a`  |
| 3335   | Layout 1 | `faed9265c88a`  |
| 3326   | Layout 1 | `faed9265c88a`  |
| 3321   | Layout 1 | `faed9265c88a`  |
| 3314   | Layout 1 | `faed9265c88a`  |
| 3303   | Layout 1 | `faed9265c88a`  |
| 3302   | Layout 1 | `faed9265c88a`  |
| 3293   | Layout 1 | `faed9265c88a`  |
| 3283   | Layout 1 | `faed9265c88a`  |
| 3275   | Layout 1 | `faed9265c88a`  |
| 3267   | Layout 1 | `faed9265c88a`  |
| 3258   | Layout 1 | `faed9265c88a`  |
| 3251   | Layout 1 | `faed9265c88a`  |
| 3242   | Layout 1 | `faed9265c88a`  |
| 3235   | Layout 1 | `faed9265c88a`  |
| 3229   | Layout 1 | `faed9265c88a`  |
| 3212   | Layout 1 | `faed9265c88a`  |
| 3203   | Layout 1 | `faed9265c88a`  |
| 3193   | Layout 1 | `faed9265c88a`  |
| 3186   | Layout 1 | `faed9265c88a`  |
| 3177   | Layout 1 | `faed9265c88a`  |
| 3169   | Layout 1 | `faed9265c88a`  |
| 3158   | Layout 1 | `faed9265c88a`  |
| 3151   | Layout 1 | `faed9265c88a`  |
| 3144   | Layout 1 | `faed9265c88a`  |
| 3133   | Layout 1 | `faed9265c88a`  |
| 3125   | Layout 1 | `faed9265c88a`  |
| 3118   | Layout 1 | `faed9265c88a`  |
| 3111   | Layout 1 | `faed9265c88a`  |
| 3103   | Layout 1 | `faed9265c88a`  |
| 3095   | Layout 1 | `faed9265c88a`  |
| 3086   | Layout 1 | `faed9265c88a`  |
| 3072   | Layout 1 | `faed9265c88a`  |
| 3062   | Layout 1 | `faed9265c88a`  |
| 3052   | Layout 1 | `faed9265c88a`  |
| 3045   | Layout 1 | `faed9265c88a`  |
| 3037   | Layout 1 | `faed9265c88a`  |
| 3030   | Layout 1 | `faed9265c88a`  |
| 3021   | Layout 1 | `faed9265c88a`  |
| 3012   | Layout 1 | `faed9265c88a`  |
| 3002   | Layout 1 | `faed9265c88a`  |
| 2995   | Layout 1 | `faed9265c88a`  |
| 2987   | Layout 1 | `faed9265c88a`  |
| 2978   | Layout 1 | `faed9265c88a`  |
| 2970   | Layout 1 | `faed9265c88a`  |
| 2959   | Layout 1 | `faed9265c88a`  |
| 2951   | Layout 1 | `faed9265c88a`  |
| 2942   | Layout 1 | `faed9265c88a`  |
| 2935   | Layout 1 | `faed9265c88a`  |
| 2932   | Layout 1 | `faed9265c88a`  |
| 2923   | Layout 1 | `faed9265c88a`  |
| 2919   | Layout 1 | `faed9265c88a`  |
| 2907   | Layout 1 | `faed9265c88a`  |
| 2900   | Layout 1 | `faed9265c88a`  |
| 2891   | Layout 1 | `faed9265c88a`  |
| 2882   | Layout 1 | `faed9265c88a`  |
| 2872   | Layout 1 | `faed9265c88a`  |
| 2863   | Layout 1 | `faed9265c88a`  |
| 2855   | Layout 1 | `faed9265c88a`  |
| 2849   | Layout 1 | `faed9265c88a`  |
| 2844   | Layout 1 | `faed9265c88a`  |
| 2834   | Layout 1 | `faed9265c88a`  |
| 2825   | Layout 1 | `faed9265c88a`  |
| 2819   | Layout 1 | `faed9265c88a`  |
| 2811   | Layout 1 | `faed9265c88a`  |
| 2803   | Layout 1 | `faed9265c88a`  |
| 2794   | Layout 1 | `faed9265c88a`  |
| 2783   | Layout 1 | `faed9265c88a`  |
| 2774   | Layout 1 | `faed9265c88a`  |
| 2765   | Layout 1 | `faed9265c88a`  |
| 2756   | Layout 1 | `faed9265c88a`  |
| 2750   | Layout 1 | `faed9265c88a`  |
| 2743   | Layout 1 | `faed9265c88a`  |
| 2736   | Layout 1 | `faed9265c88a`  |
| 2726   | Layout 1 | `faed9265c88a`  |
| 2717   | Layout 1 | `faed9265c88a`  |
| 2709   | Layout 1 | `faed9265c88a`  |
| 2703   | Layout 1 | `faed9265c88a`  |
| 2695   | Layout 1 | `faed9265c88a`  |
| 2684   | Layout 1 | `faed9265c88a`  |
| 2672   | Layout 1 | `faed9265c88a`  |
| 2665   | Layout 1 | `faed9265c88a`  |
| 2657   | Layout 1 | `faed9265c88a`  |
| 2649   | Layout 1 | `faed9265c88a`  |
| 2644   | Layout 1 | `faed9265c88a`  |
| 2637   | Layout 1 | `faed9265c88a`  |
| 2629   | Layout 1 | `faed9265c88a`  |
| 2619   | Layout 1 | `faed9265c88a`  |
| 2612   | Layout 1 | `faed9265c88a`  |
| 2606   | Layout 1 | `faed9265c88a`  |
| 2602   | Layout 1 | `faed9265c88a`  |
| 2601   | Layout 1 | `faed9265c88a`  |
| 2592   | Layout 1 | `faed9265c88a`  |
| 2583   | Layout 1 | `faed9265c88a`  |
| 2575   | Layout 1 | `faed9265c88a`  |
| 2567   | Layout 1 | `faed9265c88a`  |
| 2560   | Layout 1 | `faed9265c88a`  |
| 2553   | Layout 1 | `faed9265c88a`  |
| 2545   | Layout 1 | `faed9265c88a`  |
| 2538   | Layout 1 | `faed9265c88a`  |
| 2529   | Layout 1 | `faed9265c88a`  |
| 2519   | Layout 1 | `faed9265c88a`  |
| 2513   | Layout 1 | `faed9265c88a`  |
| 2510   | Layout 1 | `faed9265c88a`  |
| 2507   | Layout 1 | `faed9265c88a`  |
| 2503   | Layout 1 | `faed9265c88a`  |
| 2498   | Layout 1 | `faed9265c88a`  |
| 2492   | Layout 1 | `faed9265c88a`  |
| 2487   | Layout 1 | `faed9265c88a`  |
| 2480   | Layout 1 | `faed9265c88a`  |
| 2474   | Layout 1 | `faed9265c88a`  |
| 2468   | Layout 1 | `faed9265c88a`  |
| 2460   | Layout 1 | `faed9265c88a`  |
| 2453   | Layout 1 | `faed9265c88a`  |
| 2444   | Layout 1 | `faed9265c88a`  |
| 2438   | Layout 1 | `faed9265c88a`  |
| 2434   | Layout 1 | `faed9265c88a`  |
| 2429   | Layout 1 | `faed9265c88a`  |
| 2421   | Layout 1 | `faed9265c88a`  |
| 2414   | Layout 1 | `faed9265c88a`  |
| 2407   | Layout 1 | `faed9265c88a`  |
| 2401   | Layout 1 | `faed9265c88a`  |
| 2397   | Layout 1 | `faed9265c88a`  |
| 2393   | Layout 1 | `faed9265c88a`  |
| 2384   | Layout 1 | `faed9265c88a`  |
| 2378   | Layout 1 | `faed9265c88a`  |
| 2372   | Layout 1 | `faed9265c88a`  |
| 2358   | Layout 1 | `faed9265c88a`  |
| 2352   | Layout 1 | `faed9265c88a`  |
| 2347   | Layout 1 | `faed9265c88a`  |
| 2343   | Layout 1 | `faed9265c88a`  |
| 2335   | Layout 1 | `faed9265c88a`  |
| 2327   | Layout 1 | `faed9265c88a`  |
| 2324   | Layout 1 | `faed9265c88a`  |
| 2319   | Layout 1 | `faed9265c88a`  |
| 2313   | Layout 1 | `faed9265c88a`  |
| 2308   | Layout 1 | `faed9265c88a`  |
| 2302   | Layout 1 | `faed9265c88a`  |
| 2295   | Layout 1 | `faed9265c88a`  |
| 2290   | Layout 1 | `faed9265c88a`  |
| 2284   | Layout 1 | `faed9265c88a`  |
| 2276   | Layout 1 | `faed9265c88a`  |
| 2269   | Layout 1 | `faed9265c88a`  |
| 2259   | Layout 1 | `faed9265c88a`  |
| 2250   | Layout 1 | `faed9265c88a`  |
| 2243   | Layout 1 | `faed9265c88a`  |
| 2235   | Layout 1 | `faed9265c88a`  |
| 2229   | Layout 1 | `faed9265c88a`  |
| 2224   | Layout 1 | `faed9265c88a`  |
| 2218   | Layout 1 | `faed9265c88a`  |
| 2215   | Layout 1 | `faed9265c88a`  |
| 2207   | Layout 1 | `faed9265c88a`  |
| 2203   | Layout 1 | `faed9265c88a`  |
| 2196   | Layout 1 | `faed9265c88a`  |
| 2192   | Layout 1 | `faed9265c88a`  |
| 2189   | Layout 1 | `faed9265c88a`  |
| 2183   | Layout 1 | `faed9265c88a`  |
| 2179   | Layout 1 | `faed9265c88a`  |
| 2171   | Layout 1 | `faed9265c88a`  |
| 2163   | Layout 1 | `faed9265c88a`  |
| 2156   | Layout 1 | `faed9265c88a`  |
| 2151   | Layout 1 | `faed9265c88a`  |
| 2147   | Layout 1 | `faed9265c88a`  |
| 2142   | Layout 1 | `faed9265c88a`  |
| 2138   | Layout 1 | `faed9265c88a`  |
| 2134   | Layout 1 | `faed9265c88a`  |
| 2130   | Layout 1 | `faed9265c88a`  |
| 2122   | Layout 1 | `faed9265c88a`  |
| 2107   | Layout 1 | `faed9265c88a`  |
| 2098   | Layout 1 | `faed9265c88a`  |
| 2089   | Layout 1 | `faed9265c88a`  |
| 2081   | Layout 1 | `faed9265c88a`  |
| 2073   | Layout 1 | `faed9265c88a`  |
| 2067   | Layout 1 | `faed9265c88a`  |
| 2063   | Layout 1 | `faed9265c88a`  |
| 2059   | Layout 1 | `faed9265c88a`  |
| 2052   | Layout 1 | `faed9265c88a`  |
| 2044   | Layout 1 | `faed9265c88a`  |
| 2039   | Layout 1 | `faed9265c88a`  |
| 2032   | Layout 1 | `faed9265c88a`  |
| 2025   | Layout 1 | `faed9265c88a`  |
| 2011   | Layout 1 | `faed9265c88a`  |
| 2005   | Layout 1 | `faed9265c88a`  |
| 2000   | Layout 1 | `faed9265c88a`  |
| 1996   | Layout 1 | `faed9265c88a`  |
| 1991   | Layout 1 | `faed9265c88a`  |
| 1985   | Layout 1 | `faed9265c88a`  |
| 1980   | Layout 1 | `faed9265c88a`  |
| 1969   | Layout 1 | `faed9265c88a`  |
| 1964   | Layout 1 | `faed9265c88a`  |
| 1958   | Layout 1 | `faed9265c88a`  |
| 1950   | Layout 1 | `faed9265c88a`  |
| 1945   | Layout 1 | `faed9265c88a`  |
| 1937   | Layout 1 | `faed9265c88a`  |
| 1933   | Layout 1 | `faed9265c88a`  |
| 1927   | Layout 1 | `faed9265c88a`  |
| 1921   | Layout 1 | `faed9265c88a`  |
| 1914   | Layout 1 | `faed9265c88a`  |
| 1908   | Layout 1 | `faed9265c88a`  |
| 1897   | Layout 1 | `faed9265c88a`  |
| 1892   | Layout 1 | `faed9265c88a`  |
| 1886   | Layout 1 | `faed9265c88a`  |
| 1881   | Layout 1 | `faed9265c88a`  |
| 1871   | Layout 1 | `faed9265c88a`  |
| 1866   | Layout 1 | `faed9265c88a`  |
| 1862   | Layout 1 | `faed9265c88a`  |
| 1854   | Layout 1 | `faed9265c88a`  |
| 1846   | Layout 1 | `faed9265c88a`  |
| 1838   | Layout 1 | `faed9265c88a`  |
| 1832   | Layout 1 | `faed9265c88a`  |
| 1826   | Layout 1 | `faed9265c88a`  |
| 1822   | Layout 1 | `faed9265c88a`  |
| 1818   | Layout 1 | `faed9265c88a`  |
| 1804   | Layout 1 | `faed9265c88a`  |
| 1794   | Layout 1 | `faed9265c88a`  |
| 1790   | Layout 1 | `faed9265c88a`  |
| 1784   | Layout 1 | `faed9265c88a`  |
| 1774   | Layout 1 | `faed9265c88a`  |
| 1771   | Layout 1 | `faed9265c88a`  |
| 1762   | Layout 1 | `faed9265c88a`  |
| 1759   | Layout 1 | `faed9265c88a`  |
| 1754   | Layout 1 | `faed9265c88a`  |
| 1749   | Layout 1 | `faed9265c88a`  |
| 1743   | Layout 1 | `faed9265c88a`  |
| 1737   | Layout 1 | `faed9265c88a`  |
| 1731   | Layout 1 | `faed9265c88a`  |
| 1725   | Layout 1 | `faed9265c88a`  |
| 1717   | Layout 1 | `faed9265c88a`  |
| 1710   | Layout 1 | `faed9265c88a`  |
| 1704   | Layout 1 | `faed9265c88a`  |
| 1698   | Layout 1 | `faed9265c88a`  |
| 1690   | Layout 1 | `faed9265c88a`  |
| 1685   | Layout 1 | `faed9265c88a`  |
| 1680   | Layout 1 | `faed9265c88a`  |
| 1674   | Layout 1 | `faed9265c88a`  |
| 1668   | Layout 1 | `faed9265c88a`  |
| 1659   | Layout 1 | `faed9265c88a`  |
| 1649   | Layout 1 | `faed9265c88a`  |
| 1642   | Layout 1 | `faed9265c88a`  |
| 1636   | Layout 1 | `faed9265c88a`  |
| 1628   | Layout 1 | `faed9265c88a`  |
| 1622   | Layout 1 | `faed9265c88a`  |
| 1614   | Layout 1 | `faed9265c88a`  |
| 1608   | Layout 1 | `faed9265c88a`  |
| 1602   | Layout 1 | `faed9265c88a`  |
| 1598   | Layout 1 | `faed9265c88a`  |
| 1594   | Layout 1 | `faed9265c88a`  |
| 1590   | Layout 1 | `faed9265c88a`  |
| 1587   | Layout 1 | `faed9265c88a`  |
| 1584   | Layout 1 | `faed9265c88a`  |
| 1579   | Layout 1 | `faed9265c88a`  |
| 1572   | Layout 1 | `faed9265c88a`  |
| 1565   | Layout 1 | `faed9265c88a`  |
| 1559   | Layout 1 | `faed9265c88a`  |
| 1554   | Layout 1 | `faed9265c88a`  |
| 1547   | Layout 1 | `faed9265c88a`  |
| 1537   | Layout 1 | `faed9265c88a`  |
| 1529   | No file  | `faed9265c88a`  |
| 1524   | No file  | `faed9265c88a`  |
| 1519   | No file  | `faed9265c88a`  |
| 1509   | No file  | `faed9265c88a`  |
| 1506   | No file  | `faed9265c88a`  |
| 1504   | No file  | `faed9265c88a`  |
| 1500   | No file  | `faed9265c88a`  |
| 1493   | No file  | `faed9265c88a`  |
| 1489   | No file  | `faed9265c88a`  |
| 1485   | No file  | `faed9265c88a`  |
| 1481   | No file  | `faed9265c88a`  |
| 1474   | No file  | `faed9265c88a`  |
| 1466   | No file  | `faed9265c88a`  |
| 1462   | No file  | `faed9265c88a`  |
| 1459   | No file  | `faed9265c88a`  |
| 1453   | No file  | `faed9265c88a`  |
| 1450   | No file  | `faed9265c88a`  |
| 1445   | No file  | `faed9265c88a`  |
| 1439   | No file  | `faed9265c88a`  |
| 1433   | No file  | `faed9265c88a`  |
| 1430   | No file  | `faed9265c88a`  |
| 1426   | No file  | `faed9265c88a`  |
| 1421   | No file  | `faed9265c88a`  |
| 1417   | No file  | `faed9265c88a`  |
| 1416   | No file  | `faed9265c88a`  |
| 1409   | No file  | `faed9265c88a`  |
| 1405   | No file  | `faed9265c88a`  |
| 1401   | No file  | `faed9265c88a`  |
| 1396   | No file  | `faed9265c88a`  |
| 1391   | No file  | `faed9265c88a`  |
| 1390   | No file  | `faed9265c88a`  |
| 1386   | No file  | `faed9265c88a`  |
| 1381   | No file  | `faed9265c88a`  |
| 1379   | No file  | `faed9265c88a`  |
| 1372   | No file  | `faed9265c88a`  |
| 1366   | No file  | `faed9265c88a`  |
| 1364   | No file  | `faed9265c88a`  |
| 1363   | No file  | `faed9265c88a`  |
| 1360   | No file  | `faed9265c88a`  |
| 1358   | No file  | `faed9265c88a`  |
| 1355   | No file  | `faed9265c88a`  |
| 1351   | No file  | `faed9265c88a`  |
| 1348   | No file  | `faed9265c88a`  |
| 1346   | No file  | `faed9265c88a`  |
| 1341   | No file  | `faed9265c88a`  |
| 1340   | No file  | `faed9265c88a`  |
| 1338   | No file  | `faed9265c88a`  |
| 1335   | No file  | `faed9265c88a`  |
| 1333   | No file  | `faed9265c88a`  |
| 1329   | No file  | `faed9265c88a`  |
| 1327   | No file  | `faed9265c88a`  |
| 1324   | No file  | `faed9265c88a`  |
| 1321   | No file  | `faed9265c88a`  |
| 1319   | No file  | `faed9265c88a`  |
| 1318   | No file  | `faed9265c88a`  |
| 1316   | No file  | `faed9265c88a`  |
| 1313   | No file  | `faed9265c88a`  |
| 1311   | No file  | `faed9265c88a`  |
| 1309   | No file  | `faed9265c88a`  |
| 1304   | No file  | `faed9265c88a`  |
| 1292   | No file  | `faed9265c88a`  |
| 1286   | No file  | `faed9265c88a`  |
| 1280   | No file  | `faed9265c88a`  |
| 1276   | No file  | `faed9265c88a`  |
| 1267   | No file  | `faed9265c88a`  |
| 1261   | No file  | `faed9265c88a`  |
| 1256   | No file  | `faed9265c88a`  |
| 1250   | No file  | `faed9265c88a`  |
| 1246   | No file  | `faed9265c88a`  |
| 1239   | No file  | `faed9265c88a`  |
| 1230   | No file  | `faed9265c88a`  |
| 1226   | No file  | `faed9265c88a`  |
| 1220   | No file  | `faed9265c88a`  |
| 1217   | No file  | `faed9265c88a`  |
| 1211   | No file  | `faed9265c88a`  |
| 1210   | No file  | `faed9265c88a`  |
| 1208   | No file  | `faed9265c88a`  |
| 1203   | No file  | `faed9265c88a`  |
| 1197   | No file  | `faed9265c88a`  |
| 1194   | No file  | `faed9265c88a`  |
| 1192   | No file  | `faed9265c88a`  |
| 1187   | No file  | `faed9265c88a`  |
| 1183   | No file  | `faed9265c88a`  |
| 1177   | No file  | `faed9265c88a`  |
| 1173   | No file  | `faed9265c88a`  |
| 1167   | No file  | `faed9265c88a`  |
| 1164   | No file  | `faed9265c88a`  |
| 1156   | No file  | `faed9265c88a`  |
| 1149   | No file  | `faed9265c88a`  |
| 1144   | No file  | `faed9265c88a`  |
| 1137   | No file  | `faed9265c88a`  |
| 1132   | No file  | `faed9265c88a`  |
| 1127   | No file  | `faed9265c88a`  |
| 1122   | No file  | `faed9265c88a`  |
| 1118   | No file  | `faed9265c88a`  |
| 1114   | No file  | `faed9265c88a`  |
| 1109   | No file  | `faed9265c88a`  |
| 1102   | No file  | `faed9265c88a`  |
| 1096   | No file  | `faed9265c88a`  |
| 1088   | No file  | `faed9265c88a`  |
| 1081   | No file  | `faed9265c88a`  |
| 1076   | No file  | `faed9265c88a`  |
| 1069   | No file  | `faed9265c88a`  |
| 1064   | No file  | `faed9265c88a`  |
| 1058   | No file  | `faed9265c88a`  |
| 1051   | No file  | `faed9265c88a`  |
| 1044   | No file  | `faed9265c88a`  |
| 1036   | No file  | `faed9265c88a`  |
| 1026   | No file  | `faed9265c88a`  |
| 1016   | No file  | `faed9265c88a`  |
| 1009   | No file  | `faed9265c88a`  |
| 1005   | No file  | `faed9265c88a`  |
| 1000   | No file  | `faed9265c88a`  |
| 998    | No file  | `faed9265c88a`  |
| 990    | No file  | `faed9265c88a`  |
| 979    | No file  | `faed9265c88a`  |
| 972    | No file  | `faed9265c88a`  |
| 963    | No file  | `faed9265c88a`  |
| 955    | No file  | `faed9265c88a`  |
| 946    | No file  | `faed9265c88a`  |
| 938    | No file  | `faed9265c88a`  |
| 927    | No file  | `faed9265c88a`  |
| 911    | No file  | `faed9265c88a`  |
| 904    | No file  | `faed9265c88a`  |
| 899    | No file  | `faed9265c88a`  |
| 894    | No file  | `faed9265c88a`  |
| 885    | No file  | `faed9265c88a`  |
| 879    | No file  | `faed9265c88a`  |
| 872    | No file  | `faed9265c88a`  |
| 864    | No file  | `faed9265c88a`  |
| 855    | No file  | `faed9265c88a`  |
| 853    | No file  | `faed9265c88a`  |
| 845    | No file  | `faed9265c88a`  |
| 837    | No file  | `faed9265c88a`  |
| 829    | No file  | `faed9265c88a`  |
| 822    | No file  | `faed9265c88a`  |
| 814    | No file  | `faed9265c88a`  |
| 805    | No file  | `faed9265c88a`  |
| 794    | No file  | `faed9265c88a`  |
| 787    | No file  | `faed9265c88a`  |
| 780    | No file  | `faed9265c88a`  |
| 771    | No file  | `faed9265c88a`  |
| 760    | No file  | `faed9265c88a`  |
| 748    | No file  | `faed9265c88a`  |
| 741    | No file  | `faed9265c88a`  |
| 736    | No file  | `faed9265c88a`  |
| 731    | No file  | `faed9265c88a`  |
| 723    | No file  | `faed9265c88a`  |
| 711    | No file  | `faed9265c88a`  |
| 707    | No file  | `faed9265c88a`  |
| 697    | No file  | `faed9265c88a`  |
| 689    | No file  | `faed9265c88a`  |
| 683    | No file  | `faed9265c88a`  |
| 678    | No file  | `faed9265c88a`  |
| 670    | No file  | `faed9265c88a`  |
| 661    | No file  | `faed9265c88a`  |
| 656    | No file  | `faed9265c88a`  |
| 652    | No file  | `faed9265c88a`  |
| 643    | No file  | `faed9265c88a`  |
| 637    | No file  | `faed9265c88a`  |
| 630    | No file  | `faed9265c88a`  |
| 627    | No file  | `faed9265c88a`  |
| 621    | No file  | `faed9265c88a`  |
| 617    | No file  | `faed9265c88a`  |
| 615    | No file  | `faed9265c88a`  |
| 606    | No file  | `faed9265c88a`  |
| 599    | No file  | `faed9265c88a`  |
| 592    | No file  | `faed9265c88a`  |
| 586    | No file  | `faed9265c88a`  |
| 577    | No file  | `faed9265c88a`  |
| 569    | No file  | `faed9265c88a`  |
| 561    | No file  | `faed9265c88a`  |
| 554    | No file  | `faed9265c88a`  |
| 542    | No file  | `faed9265c88a`  |
| 532    | No file  | `faed9265c88a`  |
| 531    | No file  | `faed9265c88a`  |
| 526    | No file  | `faed9265c88a`  |
| 521    | No file  | `faed9265c88a`  |
| 517    | No file  | `faed9265c88a`  |
| 510    | No file  | `faed9265c88a`  |
| 508    | No file  | `faed9265c88a`  |
| 504    | No file  | `faed9265c88a`  |
| 497    | No file  | `faed9265c88a`  |
| 491    | No file  | `faed9265c88a`  |
| 485    | No file  | `faed9265c88a`  |
| 478    | No file  | `faed9265c88a`  |
| 472    | No file  | `faed9265c88a`  |
| 466    | No file  | `faed9265c88a`  |
| 457    | No file  | `faed9265c88a`  |
| 452    | No file  | `faed9265c88a`  |
| 449    | No file  | `faed9265c88a`  |
| 435    | No file  | `faed9265c88a`  |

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
u32.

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
| `+0x08` | u16  | type              | Sheet column `Type`, `1` on every row                               |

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
| `+0x04` | u16  | type | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                 |
| ------- | ---- | ------------- | ----------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Field Names

The `MansionData_Table` sheet of the version 1784 server datasheets has the
columns `CharacterKey`, `Type`, `Kind` and `ContentsGroupKey`, 304 rows:
`character_key` matches `CharacterKey` on 304 of 304. Every row of the sheet
holds `Type` `1`, `Kind` `2` and `ContentsGroupKey` `1622`. One constant value
does not tell the columns apart, so I checked in the game code of client 1784
that the u16 after the key is `Type`. `Kind` and `ContentsGroupKey` have no
field in the file. The 2016 client's debug symbols have no struct for the table.

## Notes

- The files of clients 1537 to 1731 hold no rows, so they fit every layout and
  Versions lists them under Layout 2.
- The client Lua asks whether an item is manor furniture through
  `ToClient_isMansionInstallationItem()`; no Lua call reads a field of this
  table.

## Open Questions

### What `type` Selects

It is `1` on every row of every checked client, and no Lua call reads it.
