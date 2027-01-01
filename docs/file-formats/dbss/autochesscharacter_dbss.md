# `autochesscharacter.dbss` Format

## Purpose

The ten characters of the auto chess minigame, `Crio Protector` (28601) to
`Papu Magician` (28610) on client 1784, with their HP, AP and DP at each of
four grades and what a level adds. Clients 1286 to 1360 ship the file empty,
and it is gone from client 2567.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records                            | Row bytes |
| ------ | -------------- | ------------------------------- | ----- | ---------------------------------- | --------- |
| 1      | 1286 and later | `autochesscharacter.dbss`       | 1,884 | 40 Row, 10 Character               | 46        |
| 1      | 1286 and later | `autochesscharacteroffset.dbss` | 544   | 40 Offset Row, 10 Offset Character | 12        |

| Layout | File                            | Known            | Unknown    |
| ------ | ------------------------------- | ---------------- | ---------- |
| 1      | `autochesscharacter.dbss`       | 1,884 B (100.0%) | 0 B (0.0%) |
| 1      | `autochesscharacteroffset.dbss` | 544 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `2bd5d093ec18`  |
| 3561   | No file  | `2bd5d093ec18`  |
| 3537   | No file  | `2bd5d093ec18`  |
| 3483   | No file  | `2bd5d093ec18`  |
| 3482   | No file  | `2bd5d093ec18`  |
| 3474   | No file  | `2bd5d093ec18`  |
| 3473   | No file  | `2bd5d093ec18`  |
| 3464   | No file  | `2bd5d093ec18`  |
| 3458   | No file  | `2bd5d093ec18`  |
| 3454   | No file  | `2bd5d093ec18`  |
| 3444   | No file  | `2bd5d093ec18`  |
| 3435   | No file  | `2bd5d093ec18`  |
| 3426   | No file  | `2bd5d093ec18`  |
| 3418   | No file  | `2bd5d093ec18`  |
| 3412   | No file  | `2bd5d093ec18`  |
| 3402   | No file  | `2bd5d093ec18`  |
| 3396   | No file  | `2bd5d093ec18`  |
| 3387   | No file  | `2bd5d093ec18`  |
| 3381   | No file  | `2bd5d093ec18`  |
| 3373   | No file  | `2bd5d093ec18`  |
| 3364   | No file  | `2bd5d093ec18`  |
| 3356   | No file  | `2bd5d093ec18`  |
| 3349   | No file  | `2bd5d093ec18`  |
| 3342   | No file  | `2bd5d093ec18`  |
| 3335   | No file  | `2bd5d093ec18`  |
| 3326   | No file  | `2bd5d093ec18`  |
| 3321   | No file  | `2bd5d093ec18`  |
| 3314   | No file  | `2bd5d093ec18`  |
| 3303   | No file  | `2bd5d093ec18`  |
| 3302   | No file  | `2bd5d093ec18`  |
| 3293   | No file  | `2bd5d093ec18`  |
| 3283   | No file  | `2bd5d093ec18`  |
| 3275   | No file  | `2bd5d093ec18`  |
| 3267   | No file  | `2bd5d093ec18`  |
| 3258   | No file  | `2bd5d093ec18`  |
| 3251   | No file  | `2bd5d093ec18`  |
| 3242   | No file  | `2bd5d093ec18`  |
| 3235   | No file  | `2bd5d093ec18`  |
| 3229   | No file  | `2bd5d093ec18`  |
| 3212   | No file  | `2bd5d093ec18`  |
| 3203   | No file  | `2bd5d093ec18`  |
| 3193   | No file  | `2bd5d093ec18`  |
| 3186   | No file  | `2bd5d093ec18`  |
| 3177   | No file  | `2bd5d093ec18`  |
| 3169   | No file  | `2bd5d093ec18`  |
| 3158   | No file  | `2bd5d093ec18`  |
| 3151   | No file  | `2bd5d093ec18`  |
| 3144   | No file  | `2bd5d093ec18`  |
| 3133   | No file  | `2bd5d093ec18`  |
| 3125   | No file  | `2bd5d093ec18`  |
| 3118   | No file  | `2bd5d093ec18`  |
| 3111   | No file  | `2bd5d093ec18`  |
| 3103   | No file  | `2bd5d093ec18`  |
| 3095   | No file  | `2bd5d093ec18`  |
| 3086   | No file  | `2bd5d093ec18`  |
| 3072   | No file  | `2bd5d093ec18`  |
| 3062   | No file  | `2bd5d093ec18`  |
| 3052   | No file  | `2bd5d093ec18`  |
| 3045   | No file  | `2bd5d093ec18`  |
| 3037   | No file  | `2bd5d093ec18`  |
| 3030   | No file  | `2bd5d093ec18`  |
| 3021   | No file  | `2bd5d093ec18`  |
| 3012   | No file  | `2bd5d093ec18`  |
| 3002   | No file  | `2bd5d093ec18`  |
| 2995   | No file  | `2bd5d093ec18`  |
| 2987   | No file  | `2bd5d093ec18`  |
| 2978   | No file  | `2bd5d093ec18`  |
| 2970   | No file  | `2bd5d093ec18`  |
| 2959   | No file  | `2bd5d093ec18`  |
| 2951   | No file  | `2bd5d093ec18`  |
| 2942   | No file  | `2bd5d093ec18`  |
| 2935   | No file  | `2bd5d093ec18`  |
| 2932   | No file  | `2bd5d093ec18`  |
| 2923   | No file  | `2bd5d093ec18`  |
| 2919   | No file  | `2bd5d093ec18`  |
| 2907   | No file  | `2bd5d093ec18`  |
| 2900   | No file  | `2bd5d093ec18`  |
| 2891   | No file  | `2bd5d093ec18`  |
| 2882   | No file  | `2bd5d093ec18`  |
| 2872   | No file  | `2bd5d093ec18`  |
| 2863   | No file  | `2bd5d093ec18`  |
| 2855   | No file  | `2bd5d093ec18`  |
| 2849   | No file  | `2bd5d093ec18`  |
| 2844   | No file  | `2bd5d093ec18`  |
| 2834   | No file  | `2bd5d093ec18`  |
| 2825   | No file  | `2bd5d093ec18`  |
| 2819   | No file  | `2bd5d093ec18`  |
| 2811   | No file  | `2bd5d093ec18`  |
| 2803   | No file  | `2bd5d093ec18`  |
| 2794   | No file  | `2bd5d093ec18`  |
| 2783   | No file  | `2bd5d093ec18`  |
| 2774   | No file  | `2bd5d093ec18`  |
| 2765   | No file  | `2bd5d093ec18`  |
| 2756   | No file  | `2bd5d093ec18`  |
| 2750   | No file  | `2bd5d093ec18`  |
| 2743   | No file  | `2bd5d093ec18`  |
| 2736   | No file  | `2bd5d093ec18`  |
| 2726   | No file  | `2bd5d093ec18`  |
| 2717   | No file  | `2bd5d093ec18`  |
| 2709   | No file  | `2bd5d093ec18`  |
| 2703   | No file  | `2bd5d093ec18`  |
| 2695   | No file  | `2bd5d093ec18`  |
| 2684   | No file  | `2bd5d093ec18`  |
| 2672   | No file  | `2bd5d093ec18`  |
| 2665   | No file  | `2bd5d093ec18`  |
| 2657   | No file  | `2bd5d093ec18`  |
| 2649   | No file  | `2bd5d093ec18`  |
| 2644   | No file  | `2bd5d093ec18`  |
| 2637   | No file  | `2bd5d093ec18`  |
| 2629   | No file  | `2bd5d093ec18`  |
| 2619   | No file  | `2bd5d093ec18`  |
| 2612   | No file  | `2bd5d093ec18`  |
| 2606   | No file  | `2bd5d093ec18`  |
| 2602   | No file  | `2bd5d093ec18`  |
| 2601   | No file  | `2bd5d093ec18`  |
| 2592   | No file  | `2bd5d093ec18`  |
| 2583   | No file  | `2bd5d093ec18`  |
| 2575   | No file  | `2bd5d093ec18`  |
| 2567   | No file  | `2bd5d093ec18`  |
| 2560   | Layout 1 | `2bd5d093ec18`  |
| 2553   | Layout 1 | `2bd5d093ec18`  |
| 2545   | Layout 1 | `2bd5d093ec18`  |
| 2538   | Layout 1 | `2bd5d093ec18`  |
| 2529   | Layout 1 | `2bd5d093ec18`  |
| 2519   | Layout 1 | `2bd5d093ec18`  |
| 2513   | Layout 1 | `2bd5d093ec18`  |
| 2510   | Layout 1 | `2bd5d093ec18`  |
| 2507   | Layout 1 | `2bd5d093ec18`  |
| 2503   | Layout 1 | `2bd5d093ec18`  |
| 2498   | Layout 1 | `2bd5d093ec18`  |
| 2492   | Layout 1 | `2bd5d093ec18`  |
| 2487   | Layout 1 | `2bd5d093ec18`  |
| 2480   | Layout 1 | `2bd5d093ec18`  |
| 2474   | Layout 1 | `2bd5d093ec18`  |
| 2468   | Layout 1 | `2bd5d093ec18`  |
| 2460   | Layout 1 | `2bd5d093ec18`  |
| 2453   | Layout 1 | `2bd5d093ec18`  |
| 2444   | Layout 1 | `2bd5d093ec18`  |
| 2438   | Layout 1 | `2bd5d093ec18`  |
| 2434   | Layout 1 | `2bd5d093ec18`  |
| 2429   | Layout 1 | `2bd5d093ec18`  |
| 2421   | Layout 1 | `2bd5d093ec18`  |
| 2414   | Layout 1 | `2bd5d093ec18`  |
| 2407   | Layout 1 | `2bd5d093ec18`  |
| 2401   | Layout 1 | `2bd5d093ec18`  |
| 2397   | Layout 1 | `2bd5d093ec18`  |
| 2393   | Layout 1 | `2bd5d093ec18`  |
| 2384   | Layout 1 | `2bd5d093ec18`  |
| 2378   | Layout 1 | `2bd5d093ec18`  |
| 2372   | Layout 1 | `2bd5d093ec18`  |
| 2358   | Layout 1 | `2bd5d093ec18`  |
| 2352   | Layout 1 | `2bd5d093ec18`  |
| 2347   | Layout 1 | `2bd5d093ec18`  |
| 2343   | Layout 1 | `2bd5d093ec18`  |
| 2335   | Layout 1 | `2bd5d093ec18`  |
| 2327   | Layout 1 | `2bd5d093ec18`  |
| 2324   | Layout 1 | `2bd5d093ec18`  |
| 2319   | Layout 1 | `2bd5d093ec18`  |
| 2313   | Layout 1 | `2bd5d093ec18`  |
| 2308   | Layout 1 | `2bd5d093ec18`  |
| 2302   | Layout 1 | `2bd5d093ec18`  |
| 2295   | Layout 1 | `2bd5d093ec18`  |
| 2290   | Layout 1 | `2bd5d093ec18`  |
| 2284   | Layout 1 | `2bd5d093ec18`  |
| 2276   | Layout 1 | `2bd5d093ec18`  |
| 2269   | Layout 1 | `2bd5d093ec18`  |
| 2259   | Layout 1 | `2bd5d093ec18`  |
| 2250   | Layout 1 | `2bd5d093ec18`  |
| 2243   | Layout 1 | `2bd5d093ec18`  |
| 2235   | Layout 1 | `2bd5d093ec18`  |
| 2229   | Layout 1 | `2bd5d093ec18`  |
| 2224   | Layout 1 | `2bd5d093ec18`  |
| 2218   | Layout 1 | `2bd5d093ec18`  |
| 2215   | Layout 1 | `2bd5d093ec18`  |
| 2207   | Layout 1 | `2bd5d093ec18`  |
| 2203   | Layout 1 | `2bd5d093ec18`  |
| 2196   | Layout 1 | `2bd5d093ec18`  |
| 2192   | Layout 1 | `2bd5d093ec18`  |
| 2189   | Layout 1 | `2bd5d093ec18`  |
| 2183   | Layout 1 | `2bd5d093ec18`  |
| 2179   | Layout 1 | `2bd5d093ec18`  |
| 2171   | Layout 1 | `2bd5d093ec18`  |
| 2163   | Layout 1 | `2bd5d093ec18`  |
| 2156   | Layout 1 | `2bd5d093ec18`  |
| 2151   | Layout 1 | `2bd5d093ec18`  |
| 2147   | Layout 1 | `2bd5d093ec18`  |
| 2142   | Layout 1 | `2bd5d093ec18`  |
| 2138   | Layout 1 | `2bd5d093ec18`  |
| 2134   | Layout 1 | `2bd5d093ec18`  |
| 2130   | Layout 1 | `2bd5d093ec18`  |
| 2122   | Layout 1 | `2bd5d093ec18`  |
| 2107   | Layout 1 | `2bd5d093ec18`  |
| 2098   | Layout 1 | `2bd5d093ec18`  |
| 2089   | Layout 1 | `2bd5d093ec18`  |
| 2081   | Layout 1 | `2bd5d093ec18`  |
| 2073   | Layout 1 | `2bd5d093ec18`  |
| 2067   | Layout 1 | `2bd5d093ec18`  |
| 2063   | Layout 1 | `2bd5d093ec18`  |
| 2059   | Layout 1 | `2bd5d093ec18`  |
| 2052   | Layout 1 | `2bd5d093ec18`  |
| 2044   | Layout 1 | `2bd5d093ec18`  |
| 2039   | Layout 1 | `2bd5d093ec18`  |
| 2032   | Layout 1 | `2bd5d093ec18`  |
| 2025   | Layout 1 | `2bd5d093ec18`  |
| 2011   | Layout 1 | `2bd5d093ec18`  |
| 2005   | Layout 1 | `2bd5d093ec18`  |
| 2000   | Layout 1 | `2bd5d093ec18`  |
| 1996   | Layout 1 | `2bd5d093ec18`  |
| 1991   | Layout 1 | `2bd5d093ec18`  |
| 1985   | Layout 1 | `2bd5d093ec18`  |
| 1980   | Layout 1 | `2bd5d093ec18`  |
| 1969   | Layout 1 | `2bd5d093ec18`  |
| 1964   | Layout 1 | `2bd5d093ec18`  |
| 1958   | Layout 1 | `2bd5d093ec18`  |
| 1950   | Layout 1 | `2bd5d093ec18`  |
| 1945   | Layout 1 | `2bd5d093ec18`  |
| 1937   | Layout 1 | `2bd5d093ec18`  |
| 1933   | Layout 1 | `2bd5d093ec18`  |
| 1927   | Layout 1 | `2bd5d093ec18`  |
| 1921   | Layout 1 | `2bd5d093ec18`  |
| 1914   | Layout 1 | `2bd5d093ec18`  |
| 1908   | Layout 1 | `2bd5d093ec18`  |
| 1897   | Layout 1 | `2bd5d093ec18`  |
| 1892   | Layout 1 | `2bd5d093ec18`  |
| 1886   | Layout 1 | `2bd5d093ec18`  |
| 1881   | Layout 1 | `2bd5d093ec18`  |
| 1871   | Layout 1 | `2bd5d093ec18`  |
| 1866   | Layout 1 | `2bd5d093ec18`  |
| 1862   | Layout 1 | `2bd5d093ec18`  |
| 1854   | Layout 1 | `2bd5d093ec18`  |
| 1846   | Layout 1 | `2bd5d093ec18`  |
| 1838   | Layout 1 | `2bd5d093ec18`  |
| 1832   | Layout 1 | `2bd5d093ec18`  |
| 1826   | Layout 1 | `2bd5d093ec18`  |
| 1822   | Layout 1 | `2bd5d093ec18`  |
| 1818   | Layout 1 | `2bd5d093ec18`  |
| 1804   | Layout 1 | `2bd5d093ec18`  |
| 1794   | Layout 1 | `2bd5d093ec18`  |
| 1790   | Layout 1 | `2bd5d093ec18`  |
| 1784   | Layout 1 | `2bd5d093ec18`  |
| 1774   | Layout 1 | `2bd5d093ec18`  |
| 1771   | Layout 1 | `2bd5d093ec18`  |
| 1762   | Layout 1 | `2bd5d093ec18`  |
| 1759   | Layout 1 | `2bd5d093ec18`  |
| 1754   | Layout 1 | `2bd5d093ec18`  |
| 1749   | Layout 1 | `2bd5d093ec18`  |
| 1743   | Layout 1 | `2bd5d093ec18`  |
| 1737   | Layout 1 | `2bd5d093ec18`  |
| 1731   | Layout 1 | `2bd5d093ec18`  |
| 1725   | Layout 1 | `2bd5d093ec18`  |
| 1717   | Layout 1 | `2bd5d093ec18`  |
| 1710   | Layout 1 | `2bd5d093ec18`  |
| 1704   | Layout 1 | `2bd5d093ec18`  |
| 1698   | Layout 1 | `2bd5d093ec18`  |
| 1690   | Layout 1 | `2bd5d093ec18`  |
| 1685   | Layout 1 | `2bd5d093ec18`  |
| 1680   | Layout 1 | `2bd5d093ec18`  |
| 1674   | Layout 1 | `2bd5d093ec18`  |
| 1668   | Layout 1 | `2bd5d093ec18`  |
| 1659   | Layout 1 | `2bd5d093ec18`  |
| 1649   | Layout 1 | `2bd5d093ec18`  |
| 1642   | Layout 1 | `2bd5d093ec18`  |
| 1636   | Layout 1 | `2bd5d093ec18`  |
| 1628   | Layout 1 | `2bd5d093ec18`  |
| 1622   | Layout 1 | `2bd5d093ec18`  |
| 1614   | Layout 1 | `2bd5d093ec18`  |
| 1608   | Layout 1 | `2bd5d093ec18`  |
| 1602   | Layout 1 | `2bd5d093ec18`  |
| 1598   | Layout 1 | `2bd5d093ec18`  |
| 1594   | Layout 1 | `2bd5d093ec18`  |
| 1590   | Layout 1 | `2bd5d093ec18`  |
| 1587   | Layout 1 | `2bd5d093ec18`  |
| 1584   | Layout 1 | `2bd5d093ec18`  |
| 1579   | Layout 1 | `2bd5d093ec18`  |
| 1572   | Layout 1 | `2bd5d093ec18`  |
| 1565   | Layout 1 | `2bd5d093ec18`  |
| 1559   | Layout 1 | `2bd5d093ec18`  |
| 1554   | Layout 1 | `2bd5d093ec18`  |
| 1547   | Layout 1 | `2bd5d093ec18`  |
| 1537   | Layout 1 | `2bd5d093ec18`  |
| 1529   | Layout 1 | `2bd5d093ec18`  |
| 1524   | Layout 1 | `2bd5d093ec18`  |
| 1519   | Layout 1 | `2bd5d093ec18`  |
| 1509   | Layout 1 | `2bd5d093ec18`  |
| 1506   | Layout 1 | `2bd5d093ec18`  |
| 1504   | Layout 1 | `2bd5d093ec18`  |
| 1500   | Layout 1 | `2bd5d093ec18`  |
| 1493   | Layout 1 | `2bd5d093ec18`  |
| 1489   | Layout 1 | `2bd5d093ec18`  |
| 1485   | Layout 1 | `2bd5d093ec18`  |
| 1481   | Layout 1 | `2bd5d093ec18`  |
| 1474   | Layout 1 | `2bd5d093ec18`  |
| 1466   | Layout 1 | `2bd5d093ec18`  |
| 1462   | Layout 1 | `2bd5d093ec18`  |
| 1459   | Layout 1 | `2bd5d093ec18`  |
| 1453   | Layout 1 | `2bd5d093ec18`  |
| 1450   | Layout 1 | `2bd5d093ec18`  |
| 1445   | Layout 1 | `2bd5d093ec18`  |
| 1439   | Layout 1 | `2bd5d093ec18`  |
| 1433   | Layout 1 | `2bd5d093ec18`  |
| 1430   | Layout 1 | `2bd5d093ec18`  |
| 1426   | Layout 1 | `2bd5d093ec18`  |
| 1421   | Layout 1 | `2bd5d093ec18`  |
| 1417   | Layout 1 | `2bd5d093ec18`  |
| 1416   | Layout 1 | `2bd5d093ec18`  |
| 1409   | Layout 1 | `2bd5d093ec18`  |
| 1405   | Layout 1 | `2bd5d093ec18`  |
| 1401   | Layout 1 | `2bd5d093ec18`  |
| 1396   | Layout 1 | `2bd5d093ec18`  |
| 1391   | Layout 1 | `2bd5d093ec18`  |
| 1390   | Layout 1 | `2bd5d093ec18`  |
| 1386   | Layout 1 | `2bd5d093ec18`  |
| 1381   | Layout 1 | `2bd5d093ec18`  |
| 1379   | Layout 1 | `2bd5d093ec18`  |
| 1372   | Layout 1 | `2bd5d093ec18`  |
| 1366   | Layout 1 | `2bd5d093ec18`  |
| 1364   | Layout 1 | `2bd5d093ec18`  |
| 1363   | Layout 1 | `2bd5d093ec18`  |
| 1360   | Layout 1 | `2bd5d093ec18`  |
| 1358   | Layout 1 | `2bd5d093ec18`  |
| 1355   | Layout 1 | `2bd5d093ec18`  |
| 1351   | Layout 1 | `2bd5d093ec18`  |
| 1348   | Layout 1 | `2bd5d093ec18`  |
| 1346   | Layout 1 | `2bd5d093ec18`  |
| 1341   | Layout 1 | `2bd5d093ec18`  |
| 1340   | Layout 1 | `2bd5d093ec18`  |
| 1338   | Layout 1 | `2bd5d093ec18`  |
| 1335   | Layout 1 | `2bd5d093ec18`  |
| 1333   | Layout 1 | `2bd5d093ec18`  |
| 1329   | Layout 1 | `2bd5d093ec18`  |
| 1327   | Layout 1 | `2bd5d093ec18`  |
| 1324   | Layout 1 | `2bd5d093ec18`  |
| 1321   | Layout 1 | `2bd5d093ec18`  |
| 1319   | Layout 1 | `2bd5d093ec18`  |
| 1318   | Layout 1 | `2bd5d093ec18`  |
| 1316   | Layout 1 | `2bd5d093ec18`  |
| 1313   | Layout 1 | `2bd5d093ec18`  |
| 1311   | Layout 1 | `2bd5d093ec18`  |
| 1309   | Layout 1 | `2bd5d093ec18`  |
| 1304   | Layout 1 | `2bd5d093ec18`  |
| 1292   | Layout 1 | `2bd5d093ec18`  |
| 1286   | Layout 1 | `2bd5d093ec18`  |
| 1280   | No file  | `2bd5d093ec18`  |
| 1276   | No file  | `2bd5d093ec18`  |
| 1267   | No file  | `2bd5d093ec18`  |
| 1261   | No file  | `2bd5d093ec18`  |
| 1256   | No file  | `2bd5d093ec18`  |
| 1250   | No file  | `2bd5d093ec18`  |
| 1246   | No file  | `2bd5d093ec18`  |
| 1239   | No file  | `2bd5d093ec18`  |
| 1230   | No file  | `2bd5d093ec18`  |
| 1226   | No file  | `2bd5d093ec18`  |
| 1220   | No file  | `2bd5d093ec18`  |
| 1217   | No file  | `2bd5d093ec18`  |
| 1211   | No file  | `2bd5d093ec18`  |
| 1210   | No file  | `2bd5d093ec18`  |
| 1208   | No file  | `2bd5d093ec18`  |
| 1203   | No file  | `2bd5d093ec18`  |
| 1197   | No file  | `2bd5d093ec18`  |
| 1194   | No file  | `2bd5d093ec18`  |
| 1192   | No file  | `2bd5d093ec18`  |
| 1187   | No file  | `2bd5d093ec18`  |
| 1183   | No file  | `2bd5d093ec18`  |
| 1177   | No file  | `2bd5d093ec18`  |
| 1173   | No file  | `2bd5d093ec18`  |
| 1167   | No file  | `2bd5d093ec18`  |
| 1164   | No file  | `2bd5d093ec18`  |
| 1156   | No file  | `2bd5d093ec18`  |
| 1149   | No file  | `2bd5d093ec18`  |
| 1144   | No file  | `2bd5d093ec18`  |
| 1137   | No file  | `2bd5d093ec18`  |
| 1132   | No file  | `2bd5d093ec18`  |
| 1127   | No file  | `2bd5d093ec18`  |
| 1122   | No file  | `2bd5d093ec18`  |
| 1118   | No file  | `2bd5d093ec18`  |
| 1114   | No file  | `2bd5d093ec18`  |
| 1109   | No file  | `2bd5d093ec18`  |
| 1102   | No file  | `2bd5d093ec18`  |
| 1096   | No file  | `2bd5d093ec18`  |
| 1088   | No file  | `2bd5d093ec18`  |
| 1081   | No file  | `2bd5d093ec18`  |
| 1076   | No file  | `2bd5d093ec18`  |
| 1069   | No file  | `2bd5d093ec18`  |
| 1064   | No file  | `2bd5d093ec18`  |
| 1058   | No file  | `2bd5d093ec18`  |
| 1051   | No file  | `2bd5d093ec18`  |
| 1044   | No file  | `2bd5d093ec18`  |
| 1036   | No file  | `2bd5d093ec18`  |
| 1026   | No file  | `2bd5d093ec18`  |
| 1016   | No file  | `2bd5d093ec18`  |
| 1009   | No file  | `2bd5d093ec18`  |
| 1005   | No file  | `2bd5d093ec18`  |
| 1000   | No file  | `2bd5d093ec18`  |
| 998    | No file  | `2bd5d093ec18`  |
| 990    | No file  | `2bd5d093ec18`  |
| 979    | No file  | `2bd5d093ec18`  |
| 972    | No file  | `2bd5d093ec18`  |
| 963    | No file  | `2bd5d093ec18`  |
| 955    | No file  | `2bd5d093ec18`  |
| 946    | No file  | `2bd5d093ec18`  |
| 938    | No file  | `2bd5d093ec18`  |
| 927    | No file  | `2bd5d093ec18`  |
| 911    | No file  | `2bd5d093ec18`  |
| 904    | No file  | `2bd5d093ec18`  |
| 899    | No file  | `2bd5d093ec18`  |
| 894    | No file  | `2bd5d093ec18`  |
| 885    | No file  | `2bd5d093ec18`  |
| 879    | No file  | `2bd5d093ec18`  |
| 872    | No file  | `2bd5d093ec18`  |
| 864    | No file  | `2bd5d093ec18`  |
| 855    | No file  | `2bd5d093ec18`  |
| 853    | No file  | `2bd5d093ec18`  |
| 845    | No file  | `2bd5d093ec18`  |
| 837    | No file  | `2bd5d093ec18`  |
| 829    | No file  | `2bd5d093ec18`  |
| 822    | No file  | `2bd5d093ec18`  |
| 814    | No file  | `2bd5d093ec18`  |
| 805    | No file  | `2bd5d093ec18`  |
| 794    | No file  | `2bd5d093ec18`  |
| 787    | No file  | `2bd5d093ec18`  |
| 780    | No file  | `2bd5d093ec18`  |
| 771    | No file  | `2bd5d093ec18`  |
| 760    | No file  | `2bd5d093ec18`  |
| 748    | No file  | `2bd5d093ec18`  |
| 741    | No file  | `2bd5d093ec18`  |
| 736    | No file  | `2bd5d093ec18`  |
| 731    | No file  | `2bd5d093ec18`  |
| 723    | No file  | `2bd5d093ec18`  |
| 711    | No file  | `2bd5d093ec18`  |
| 707    | No file  | `2bd5d093ec18`  |
| 697    | No file  | `2bd5d093ec18`  |
| 689    | No file  | `2bd5d093ec18`  |
| 683    | No file  | `2bd5d093ec18`  |
| 678    | No file  | `2bd5d093ec18`  |
| 670    | No file  | `2bd5d093ec18`  |
| 661    | No file  | `2bd5d093ec18`  |
| 656    | No file  | `2bd5d093ec18`  |
| 652    | No file  | `2bd5d093ec18`  |
| 643    | No file  | `2bd5d093ec18`  |
| 637    | No file  | `2bd5d093ec18`  |
| 630    | No file  | `2bd5d093ec18`  |
| 627    | No file  | `2bd5d093ec18`  |
| 621    | No file  | `2bd5d093ec18`  |
| 617    | No file  | `2bd5d093ec18`  |
| 615    | No file  | `2bd5d093ec18`  |
| 606    | No file  | `2bd5d093ec18`  |
| 599    | No file  | `2bd5d093ec18`  |
| 592    | No file  | `2bd5d093ec18`  |
| 586    | No file  | `2bd5d093ec18`  |
| 577    | No file  | `2bd5d093ec18`  |
| 569    | No file  | `2bd5d093ec18`  |
| 561    | No file  | `2bd5d093ec18`  |
| 554    | No file  | `2bd5d093ec18`  |
| 542    | No file  | `2bd5d093ec18`  |
| 532    | No file  | `2bd5d093ec18`  |
| 531    | No file  | `2bd5d093ec18`  |
| 526    | No file  | `2bd5d093ec18`  |
| 521    | No file  | `2bd5d093ec18`  |
| 517    | No file  | `2bd5d093ec18`  |
| 510    | No file  | `2bd5d093ec18`  |
| 508    | No file  | `2bd5d093ec18`  |
| 504    | No file  | `2bd5d093ec18`  |
| 497    | No file  | `2bd5d093ec18`  |
| 491    | No file  | `2bd5d093ec18`  |
| 485    | No file  | `2bd5d093ec18`  |
| 478    | No file  | `2bd5d093ec18`  |
| 472    | No file  | `2bd5d093ec18`  |
| 466    | No file  | `2bd5d093ec18`  |
| 457    | No file  | `2bd5d093ec18`  |
| 452    | No file  | `2bd5d093ec18`  |
| 449    | No file  | `2bd5d093ec18`  |
| 435    | No file  | `2bd5d093ec18`  |

<!-- versions:end -->

## Companion Files

| File                            | Required | Role                                                                                                 |
| ------------------------------- | -------- | ---------------------------------------------------------------------------------------------------- |
| `autochesscharacteroffset.dbss` | Optional | `(character_index, grade) -> (offset, size)` of every row. The parser walks the main file without it |
| `characterstaticoffset.dbss`    | Optional | The `characterstatic.dbss` keys, so a character without a row shows as plain text                    |
| `languagedata_en.loc`           | Optional | Character names (type 6)                                                                             |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type                   | Field       | Notes                                     |
| ------- | ---------------------- | ----------- | ----------------------------------------- |
| `+0x00` | u32                    | group_count | Number of characters: `10` on client 1784 |
| `+0x04` | Character[group_count] | characters  | See Character                             |

### Character (variable: 4 bytes + rows)

| Offset  | Type           | Field     | Notes                  |
| ------- | -------------- | --------- | ---------------------- |
| `+0x00` | u32            | row_count | `4`, one row per grade |
| `+0x04` | Row[row_count] | rows      | See Row                |

### Row (46 bytes)

| Offset  | Type | Field           | Notes                                                              |
| ------- | ---- | --------------- | ------------------------------------------------------------------ |
| `+0x00` | u16  | character_index | `CharacterIndex`, a `characterstatic.dbss` key: `28601` to `28610` |
| `+0x02` | u32  | grade           | `Grade`: `0` to `3`                                                |
| `+0x06` | u32  | class_type      | `ClassType`: `0` to `4`. The auto chess class, not a player class  |
| `+0x0A` | f32  | add_hp          | `AddHP`, max HP: `10` to `25` on character 28601                   |
| `+0x0E` | f32  | lvup_add_min_hp | `LVupAddMinHP`, HP gained per level                                |
| `+0x12` | f32  | lvup_add_max_hp | `LVupAddMaxHP`                                                     |
| `+0x16` | u32  | add_dd          | `AddDD`, AP: `5` to `8` on character 28601                         |
| `+0x1A` | u32  | lvup_add_min_dd | `LVupAddMinDD`, AP gained per level                                |
| `+0x1E` | u32  | lvup_add_max_dd | `LVupAddMaxDD`                                                     |
| `+0x22` | u32  | add_pv          | `AddPV`, DP: `5` to `8` on character 28601                         |
| `+0x26` | u32  | lvup_add_min_pv | `LVupAddMinPV`, DP gained per level                                |
| `+0x2A` | u32  | lvup_add_max_pv | `LVupAddMaxPV`                                                     |

### `autochesscharacteroffset.dbss`

The same characters, each with its key in front of the row count.

| Offset  | Type                          | Field       | Notes                                      |
| ------- | ----------------------------- | ----------- | ------------------------------------------ |
| `+0x00` | u32                           | group_count | Equals the `autochesscharacter.dbss` count |
| `+0x04` | Offset Character[group_count] | characters  | See Offset Character                       |

### Offset Character (variable: 6 bytes + rows)

| Offset  | Type                  | Field           | Notes                 |
| ------- | --------------------- | --------------- | --------------------- |
| `+0x00` | u16                   | character_index | Character of the rows |
| `+0x02` | u32                   | row_count       | `4`                   |
| `+0x06` | Offset Row[row_count] | rows            | See Offset Row        |

### Offset Row (12 bytes)

| Offset  | Type | Field  | Notes                                   |
| ------- | ---- | ------ | --------------------------------------- |
| `+0x00` | u32  | grade  | Grade of the row it points at           |
| `+0x04` | u32  | offset | Offset of the row, at `character_index` |
| `+0x08` | u32  | size   | `46`, the row size                      |

## Field Names

The names are the columns of the `CharaterOption` sheet (that spelling) of
the version 1784 server datasheets. All 40 rows equal the sheet in every
column. The sheet has `ClassType` before `Grade`. The preview labels `DD` as
AP and `PV` as DP.

## Notes

- Clients 1363 and 1364 hold the same 40 rows in another order.
- The handler (`_dbss/autochesscharacter/`) shows one row per character and
  grade.
