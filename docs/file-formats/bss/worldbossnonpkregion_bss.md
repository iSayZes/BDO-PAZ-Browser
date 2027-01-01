# `worldbossnonpkregion.bss` Format

## Purpose

The non-PK regions of each world boss: one row per boss character key with
a list of `regioninfo.bss` region keys. On client 3474 the file has 35
rows: the world bosses (Kzarka, Nouver, Karanda, Kutum, Offin, Garmoth,
Vell, Quint, Muraka) and their stronger forms, Black Wings, the Land of the
Morning Light bosses (Golden Pig King, Sangoon, Uturi, Bulgasal and the
four Dark Bonghwang), and event bosses such as Isabella, Targargo, Piku and
Gift Box, each with the regions around its spawn (Serendia Shrine for
Kzarka, Garmoth's Nest for Garmoth, Margoria for Vell).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records | Row bytes               |
| ------ | -------------- | -------------------------- | ----- | ------- | ----------------------- |
| 2      | 3561 and later | `worldbossnonpkregion.bss` | 582   | 37 Row  | 14 to 22, 15 on average |
| 1      | 1421 to 3537   | `worldbossnonpkregion.bss` | 422   | 36 Row  | 10 to 18, 11 on average |

| Layout | File                       | Known          | Unknown    |
| ------ | -------------------------- | -------------- | ---------- |
| 2      | `worldbossnonpkregion.bss` | 582 B (100.0%) | 0 B (0.0%) |
| 1      | `worldbossnonpkregion.bss` | 422 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `fbf754dc8db8`  |
| 3561   | Layout 2 | `fbf754dc8db8`  |
| 3537   | Layout 1 | `fbf754dc8db8`  |
| 3483   | Layout 1 | `fbf754dc8db8`  |
| 3482   | Layout 1 | `fbf754dc8db8`  |
| 3474   | Layout 1 | `fbf754dc8db8`  |
| 3473   | Layout 1 | `fbf754dc8db8`  |
| 3464   | Layout 1 | `fbf754dc8db8`  |
| 3458   | Layout 1 | `fbf754dc8db8`  |
| 3454   | Layout 1 | `fbf754dc8db8`  |
| 3444   | Layout 1 | `fbf754dc8db8`  |
| 3435   | Layout 1 | `fbf754dc8db8`  |
| 3426   | Layout 1 | `fbf754dc8db8`  |
| 3418   | Layout 1 | `fbf754dc8db8`  |
| 3412   | Layout 1 | `fbf754dc8db8`  |
| 3402   | Layout 1 | `fbf754dc8db8`  |
| 3396   | Layout 1 | `fbf754dc8db8`  |
| 3387   | Layout 1 | `fbf754dc8db8`  |
| 3381   | Layout 1 | `fbf754dc8db8`  |
| 3373   | Layout 1 | `fbf754dc8db8`  |
| 3364   | Layout 1 | `fbf754dc8db8`  |
| 3356   | Layout 1 | `fbf754dc8db8`  |
| 3349   | Layout 1 | `fbf754dc8db8`  |
| 3342   | Layout 1 | `fbf754dc8db8`  |
| 3335   | Layout 1 | `fbf754dc8db8`  |
| 3326   | Layout 1 | `fbf754dc8db8`  |
| 3321   | Layout 1 | `fbf754dc8db8`  |
| 3314   | Layout 1 | `fbf754dc8db8`  |
| 3303   | Layout 1 | `fbf754dc8db8`  |
| 3302   | Layout 1 | `fbf754dc8db8`  |
| 3293   | Layout 1 | `fbf754dc8db8`  |
| 3283   | Layout 1 | `fbf754dc8db8`  |
| 3275   | Layout 1 | `fbf754dc8db8`  |
| 3267   | Layout 1 | `fbf754dc8db8`  |
| 3258   | Layout 1 | `fbf754dc8db8`  |
| 3251   | Layout 1 | `fbf754dc8db8`  |
| 3242   | Layout 1 | `fbf754dc8db8`  |
| 3235   | Layout 1 | `fbf754dc8db8`  |
| 3229   | Layout 1 | `fbf754dc8db8`  |
| 3212   | Layout 1 | `fbf754dc8db8`  |
| 3203   | Layout 1 | `fbf754dc8db8`  |
| 3193   | Layout 1 | `fbf754dc8db8`  |
| 3186   | Layout 1 | `fbf754dc8db8`  |
| 3177   | Layout 1 | `fbf754dc8db8`  |
| 3169   | Layout 1 | `fbf754dc8db8`  |
| 3158   | Layout 1 | `fbf754dc8db8`  |
| 3151   | Layout 1 | `fbf754dc8db8`  |
| 3144   | Layout 1 | `fbf754dc8db8`  |
| 3133   | Layout 1 | `fbf754dc8db8`  |
| 3125   | Layout 1 | `fbf754dc8db8`  |
| 3118   | Layout 1 | `fbf754dc8db8`  |
| 3111   | Layout 1 | `fbf754dc8db8`  |
| 3103   | Layout 1 | `fbf754dc8db8`  |
| 3095   | Layout 1 | `fbf754dc8db8`  |
| 3086   | Layout 1 | `fbf754dc8db8`  |
| 3072   | Layout 1 | `fbf754dc8db8`  |
| 3062   | Layout 1 | `fbf754dc8db8`  |
| 3052   | Layout 1 | `fbf754dc8db8`  |
| 3045   | Layout 1 | `fbf754dc8db8`  |
| 3037   | Layout 1 | `fbf754dc8db8`  |
| 3030   | Layout 1 | `fbf754dc8db8`  |
| 3021   | Layout 1 | `fbf754dc8db8`  |
| 3012   | Layout 1 | `fbf754dc8db8`  |
| 3002   | Layout 1 | `fbf754dc8db8`  |
| 2995   | Layout 1 | `fbf754dc8db8`  |
| 2987   | Layout 1 | `fbf754dc8db8`  |
| 2978   | Layout 1 | `fbf754dc8db8`  |
| 2970   | Layout 1 | `fbf754dc8db8`  |
| 2959   | Layout 1 | `fbf754dc8db8`  |
| 2951   | Layout 1 | `fbf754dc8db8`  |
| 2942   | Layout 1 | `fbf754dc8db8`  |
| 2935   | Layout 1 | `fbf754dc8db8`  |
| 2932   | Layout 1 | `fbf754dc8db8`  |
| 2923   | Layout 1 | `fbf754dc8db8`  |
| 2919   | Layout 1 | `fbf754dc8db8`  |
| 2907   | Layout 1 | `fbf754dc8db8`  |
| 2900   | Layout 1 | `fbf754dc8db8`  |
| 2891   | Layout 1 | `fbf754dc8db8`  |
| 2882   | Layout 1 | `fbf754dc8db8`  |
| 2872   | Layout 1 | `fbf754dc8db8`  |
| 2863   | Layout 1 | `fbf754dc8db8`  |
| 2855   | Layout 1 | `fbf754dc8db8`  |
| 2849   | Layout 1 | `fbf754dc8db8`  |
| 2844   | Layout 1 | `fbf754dc8db8`  |
| 2834   | Layout 1 | `fbf754dc8db8`  |
| 2825   | Layout 1 | `fbf754dc8db8`  |
| 2819   | Layout 1 | `fbf754dc8db8`  |
| 2811   | Layout 1 | `fbf754dc8db8`  |
| 2803   | Layout 1 | `fbf754dc8db8`  |
| 2794   | Layout 1 | `fbf754dc8db8`  |
| 2783   | Layout 1 | `fbf754dc8db8`  |
| 2774   | Layout 1 | `fbf754dc8db8`  |
| 2765   | Layout 1 | `fbf754dc8db8`  |
| 2756   | Layout 1 | `fbf754dc8db8`  |
| 2750   | Layout 1 | `fbf754dc8db8`  |
| 2743   | Layout 1 | `fbf754dc8db8`  |
| 2736   | Layout 1 | `fbf754dc8db8`  |
| 2726   | Layout 1 | `fbf754dc8db8`  |
| 2717   | Layout 1 | `fbf754dc8db8`  |
| 2709   | Layout 1 | `fbf754dc8db8`  |
| 2703   | Layout 1 | `fbf754dc8db8`  |
| 2695   | Layout 1 | `fbf754dc8db8`  |
| 2684   | Layout 1 | `fbf754dc8db8`  |
| 2672   | Layout 1 | `fbf754dc8db8`  |
| 2665   | Layout 1 | `fbf754dc8db8`  |
| 2657   | Layout 1 | `fbf754dc8db8`  |
| 2649   | Layout 1 | `fbf754dc8db8`  |
| 2644   | Layout 1 | `fbf754dc8db8`  |
| 2637   | Layout 1 | `fbf754dc8db8`  |
| 2629   | Layout 1 | `fbf754dc8db8`  |
| 2619   | Layout 1 | `fbf754dc8db8`  |
| 2612   | Layout 1 | `fbf754dc8db8`  |
| 2606   | Layout 1 | `fbf754dc8db8`  |
| 2602   | Layout 1 | `fbf754dc8db8`  |
| 2601   | Layout 1 | `fbf754dc8db8`  |
| 2592   | Layout 1 | `fbf754dc8db8`  |
| 2583   | Layout 1 | `fbf754dc8db8`  |
| 2575   | Layout 1 | `fbf754dc8db8`  |
| 2567   | Layout 1 | `fbf754dc8db8`  |
| 2560   | Layout 1 | `fbf754dc8db8`  |
| 2553   | Layout 1 | `fbf754dc8db8`  |
| 2545   | Layout 1 | `fbf754dc8db8`  |
| 2538   | Layout 1 | `fbf754dc8db8`  |
| 2529   | Layout 1 | `fbf754dc8db8`  |
| 2519   | Layout 1 | `fbf754dc8db8`  |
| 2513   | Layout 1 | `fbf754dc8db8`  |
| 2510   | Layout 1 | `fbf754dc8db8`  |
| 2507   | Layout 1 | `fbf754dc8db8`  |
| 2503   | Layout 1 | `fbf754dc8db8`  |
| 2498   | Layout 1 | `fbf754dc8db8`  |
| 2492   | Layout 1 | `fbf754dc8db8`  |
| 2487   | Layout 1 | `fbf754dc8db8`  |
| 2480   | Layout 1 | `fbf754dc8db8`  |
| 2474   | Layout 1 | `fbf754dc8db8`  |
| 2468   | Layout 1 | `fbf754dc8db8`  |
| 2460   | Layout 1 | `fbf754dc8db8`  |
| 2453   | Layout 1 | `fbf754dc8db8`  |
| 2444   | Layout 1 | `fbf754dc8db8`  |
| 2438   | Layout 1 | `fbf754dc8db8`  |
| 2434   | Layout 1 | `fbf754dc8db8`  |
| 2429   | Layout 1 | `fbf754dc8db8`  |
| 2421   | Layout 1 | `fbf754dc8db8`  |
| 2414   | Layout 1 | `fbf754dc8db8`  |
| 2407   | Layout 1 | `fbf754dc8db8`  |
| 2401   | Layout 1 | `fbf754dc8db8`  |
| 2397   | Layout 1 | `fbf754dc8db8`  |
| 2393   | Layout 1 | `fbf754dc8db8`  |
| 2384   | Layout 1 | `fbf754dc8db8`  |
| 2378   | Layout 1 | `fbf754dc8db8`  |
| 2372   | Layout 1 | `fbf754dc8db8`  |
| 2358   | Layout 1 | `fbf754dc8db8`  |
| 2352   | Layout 1 | `fbf754dc8db8`  |
| 2347   | Layout 1 | `fbf754dc8db8`  |
| 2343   | Layout 1 | `fbf754dc8db8`  |
| 2335   | Layout 1 | `fbf754dc8db8`  |
| 2327   | Layout 1 | `fbf754dc8db8`  |
| 2324   | Layout 1 | `fbf754dc8db8`  |
| 2319   | Layout 1 | `fbf754dc8db8`  |
| 2313   | Layout 1 | `fbf754dc8db8`  |
| 2308   | Layout 1 | `fbf754dc8db8`  |
| 2302   | Layout 1 | `fbf754dc8db8`  |
| 2295   | Layout 1 | `fbf754dc8db8`  |
| 2290   | Layout 1 | `fbf754dc8db8`  |
| 2284   | Layout 1 | `fbf754dc8db8`  |
| 2276   | Layout 1 | `fbf754dc8db8`  |
| 2269   | Layout 1 | `fbf754dc8db8`  |
| 2259   | Layout 1 | `fbf754dc8db8`  |
| 2250   | Layout 1 | `fbf754dc8db8`  |
| 2243   | Layout 1 | `fbf754dc8db8`  |
| 2235   | Layout 1 | `fbf754dc8db8`  |
| 2229   | Layout 1 | `fbf754dc8db8`  |
| 2224   | Layout 1 | `fbf754dc8db8`  |
| 2218   | Layout 1 | `fbf754dc8db8`  |
| 2215   | Layout 1 | `fbf754dc8db8`  |
| 2207   | Layout 1 | `fbf754dc8db8`  |
| 2203   | Layout 1 | `fbf754dc8db8`  |
| 2196   | Layout 1 | `fbf754dc8db8`  |
| 2192   | Layout 1 | `fbf754dc8db8`  |
| 2189   | Layout 1 | `fbf754dc8db8`  |
| 2183   | Layout 1 | `fbf754dc8db8`  |
| 2179   | Layout 1 | `fbf754dc8db8`  |
| 2171   | Layout 1 | `fbf754dc8db8`  |
| 2163   | Layout 1 | `fbf754dc8db8`  |
| 2156   | Layout 1 | `fbf754dc8db8`  |
| 2151   | Layout 1 | `fbf754dc8db8`  |
| 2147   | Layout 1 | `fbf754dc8db8`  |
| 2142   | Layout 1 | `fbf754dc8db8`  |
| 2138   | Layout 1 | `fbf754dc8db8`  |
| 2134   | Layout 1 | `fbf754dc8db8`  |
| 2130   | Layout 1 | `fbf754dc8db8`  |
| 2122   | Layout 1 | `fbf754dc8db8`  |
| 2107   | Layout 1 | `fbf754dc8db8`  |
| 2098   | Layout 1 | `fbf754dc8db8`  |
| 2089   | Layout 1 | `fbf754dc8db8`  |
| 2081   | Layout 1 | `fbf754dc8db8`  |
| 2073   | Layout 1 | `fbf754dc8db8`  |
| 2067   | Layout 1 | `fbf754dc8db8`  |
| 2063   | Layout 1 | `fbf754dc8db8`  |
| 2059   | Layout 1 | `fbf754dc8db8`  |
| 2052   | Layout 1 | `fbf754dc8db8`  |
| 2044   | Layout 1 | `fbf754dc8db8`  |
| 2039   | Layout 1 | `fbf754dc8db8`  |
| 2032   | Layout 1 | `fbf754dc8db8`  |
| 2025   | Layout 1 | `fbf754dc8db8`  |
| 2011   | Layout 1 | `fbf754dc8db8`  |
| 2005   | Layout 1 | `fbf754dc8db8`  |
| 2000   | Layout 1 | `fbf754dc8db8`  |
| 1996   | Layout 1 | `fbf754dc8db8`  |
| 1991   | Layout 1 | `fbf754dc8db8`  |
| 1985   | Layout 1 | `fbf754dc8db8`  |
| 1980   | Layout 1 | `fbf754dc8db8`  |
| 1969   | Layout 1 | `fbf754dc8db8`  |
| 1964   | Layout 1 | `fbf754dc8db8`  |
| 1958   | Layout 1 | `fbf754dc8db8`  |
| 1950   | Layout 1 | `fbf754dc8db8`  |
| 1945   | Layout 1 | `fbf754dc8db8`  |
| 1937   | Layout 1 | `fbf754dc8db8`  |
| 1933   | Layout 1 | `fbf754dc8db8`  |
| 1927   | Layout 1 | `fbf754dc8db8`  |
| 1921   | Layout 1 | `fbf754dc8db8`  |
| 1914   | Layout 1 | `fbf754dc8db8`  |
| 1908   | Layout 1 | `fbf754dc8db8`  |
| 1897   | Layout 1 | `fbf754dc8db8`  |
| 1892   | Layout 1 | `fbf754dc8db8`  |
| 1886   | Layout 1 | `fbf754dc8db8`  |
| 1881   | Layout 1 | `fbf754dc8db8`  |
| 1871   | Layout 1 | `fbf754dc8db8`  |
| 1866   | Layout 1 | `fbf754dc8db8`  |
| 1862   | Layout 1 | `fbf754dc8db8`  |
| 1854   | Layout 1 | `fbf754dc8db8`  |
| 1846   | Layout 1 | `fbf754dc8db8`  |
| 1838   | Layout 1 | `fbf754dc8db8`  |
| 1832   | Layout 1 | `fbf754dc8db8`  |
| 1826   | Layout 1 | `fbf754dc8db8`  |
| 1822   | Layout 1 | `fbf754dc8db8`  |
| 1818   | Layout 1 | `fbf754dc8db8`  |
| 1804   | Layout 1 | `fbf754dc8db8`  |
| 1794   | Layout 1 | `fbf754dc8db8`  |
| 1790   | Layout 1 | `fbf754dc8db8`  |
| 1784   | Layout 1 | `fbf754dc8db8`  |
| 1774   | Layout 1 | `fbf754dc8db8`  |
| 1771   | Layout 1 | `fbf754dc8db8`  |
| 1762   | Layout 1 | `fbf754dc8db8`  |
| 1759   | Layout 1 | `fbf754dc8db8`  |
| 1754   | Layout 1 | `fbf754dc8db8`  |
| 1749   | Layout 1 | `fbf754dc8db8`  |
| 1743   | Layout 1 | `fbf754dc8db8`  |
| 1737   | Layout 1 | `fbf754dc8db8`  |
| 1731   | Layout 1 | `fbf754dc8db8`  |
| 1725   | Layout 1 | `fbf754dc8db8`  |
| 1717   | Layout 1 | `fbf754dc8db8`  |
| 1710   | Layout 1 | `fbf754dc8db8`  |
| 1704   | Layout 1 | `fbf754dc8db8`  |
| 1698   | Layout 1 | `fbf754dc8db8`  |
| 1690   | Layout 1 | `fbf754dc8db8`  |
| 1685   | Layout 1 | `fbf754dc8db8`  |
| 1680   | Layout 1 | `fbf754dc8db8`  |
| 1674   | Layout 1 | `fbf754dc8db8`  |
| 1668   | Layout 1 | `fbf754dc8db8`  |
| 1659   | Layout 1 | `fbf754dc8db8`  |
| 1649   | Layout 1 | `fbf754dc8db8`  |
| 1642   | Layout 1 | `fbf754dc8db8`  |
| 1636   | Layout 1 | `fbf754dc8db8`  |
| 1628   | Layout 1 | `fbf754dc8db8`  |
| 1622   | Layout 1 | `fbf754dc8db8`  |
| 1614   | Layout 1 | `fbf754dc8db8`  |
| 1608   | Layout 1 | `fbf754dc8db8`  |
| 1602   | Layout 1 | `fbf754dc8db8`  |
| 1598   | Layout 1 | `fbf754dc8db8`  |
| 1594   | Layout 1 | `fbf754dc8db8`  |
| 1590   | Layout 1 | `fbf754dc8db8`  |
| 1587   | Layout 1 | `fbf754dc8db8`  |
| 1584   | Layout 1 | `fbf754dc8db8`  |
| 1579   | Layout 1 | `fbf754dc8db8`  |
| 1572   | Layout 1 | `fbf754dc8db8`  |
| 1565   | Layout 1 | `fbf754dc8db8`  |
| 1559   | Layout 1 | `fbf754dc8db8`  |
| 1554   | Layout 1 | `fbf754dc8db8`  |
| 1547   | Layout 1 | `fbf754dc8db8`  |
| 1537   | Layout 1 | `fbf754dc8db8`  |
| 1529   | Layout 1 | `fbf754dc8db8`  |
| 1524   | Layout 1 | `fbf754dc8db8`  |
| 1519   | Layout 1 | `fbf754dc8db8`  |
| 1509   | Layout 1 | `fbf754dc8db8`  |
| 1506   | Layout 1 | `fbf754dc8db8`  |
| 1504   | Layout 1 | `fbf754dc8db8`  |
| 1500   | Layout 1 | `fbf754dc8db8`  |
| 1493   | Layout 1 | `fbf754dc8db8`  |
| 1489   | Layout 1 | `fbf754dc8db8`  |
| 1485   | Layout 1 | `fbf754dc8db8`  |
| 1481   | Layout 1 | `fbf754dc8db8`  |
| 1474   | Layout 1 | `fbf754dc8db8`  |
| 1466   | Layout 1 | `fbf754dc8db8`  |
| 1462   | Layout 1 | `fbf754dc8db8`  |
| 1459   | Layout 1 | `fbf754dc8db8`  |
| 1453   | Layout 1 | `fbf754dc8db8`  |
| 1450   | Layout 1 | `fbf754dc8db8`  |
| 1445   | Layout 1 | `fbf754dc8db8`  |
| 1439   | Layout 1 | `fbf754dc8db8`  |
| 1433   | Layout 1 | `fbf754dc8db8`  |
| 1430   | Layout 1 | `fbf754dc8db8`  |
| 1426   | Layout 1 | `fbf754dc8db8`  |
| 1421   | Layout 1 | `fbf754dc8db8`  |
| 1417   | No file  | `fbf754dc8db8`  |
| 1416   | No file  | `fbf754dc8db8`  |
| 1409   | No file  | `fbf754dc8db8`  |
| 1405   | No file  | `fbf754dc8db8`  |
| 1401   | No file  | `fbf754dc8db8`  |
| 1396   | No file  | `fbf754dc8db8`  |
| 1391   | No file  | `fbf754dc8db8`  |
| 1390   | No file  | `fbf754dc8db8`  |
| 1386   | No file  | `fbf754dc8db8`  |
| 1381   | No file  | `fbf754dc8db8`  |
| 1379   | No file  | `fbf754dc8db8`  |
| 1372   | No file  | `fbf754dc8db8`  |
| 1366   | No file  | `fbf754dc8db8`  |
| 1364   | No file  | `fbf754dc8db8`  |
| 1363   | No file  | `fbf754dc8db8`  |
| 1360   | No file  | `fbf754dc8db8`  |
| 1358   | No file  | `fbf754dc8db8`  |
| 1355   | No file  | `fbf754dc8db8`  |
| 1351   | No file  | `fbf754dc8db8`  |
| 1348   | No file  | `fbf754dc8db8`  |
| 1346   | No file  | `fbf754dc8db8`  |
| 1341   | No file  | `fbf754dc8db8`  |
| 1340   | No file  | `fbf754dc8db8`  |
| 1338   | No file  | `fbf754dc8db8`  |
| 1335   | No file  | `fbf754dc8db8`  |
| 1333   | No file  | `fbf754dc8db8`  |
| 1329   | No file  | `fbf754dc8db8`  |
| 1327   | No file  | `fbf754dc8db8`  |
| 1324   | No file  | `fbf754dc8db8`  |
| 1321   | No file  | `fbf754dc8db8`  |
| 1319   | No file  | `fbf754dc8db8`  |
| 1318   | No file  | `fbf754dc8db8`  |
| 1316   | No file  | `fbf754dc8db8`  |
| 1313   | No file  | `fbf754dc8db8`  |
| 1311   | No file  | `fbf754dc8db8`  |
| 1309   | No file  | `fbf754dc8db8`  |
| 1304   | No file  | `fbf754dc8db8`  |
| 1292   | No file  | `fbf754dc8db8`  |
| 1286   | No file  | `fbf754dc8db8`  |
| 1280   | No file  | `fbf754dc8db8`  |
| 1276   | No file  | `fbf754dc8db8`  |
| 1267   | No file  | `fbf754dc8db8`  |
| 1261   | No file  | `fbf754dc8db8`  |
| 1256   | No file  | `fbf754dc8db8`  |
| 1250   | No file  | `fbf754dc8db8`  |
| 1246   | No file  | `fbf754dc8db8`  |
| 1239   | No file  | `fbf754dc8db8`  |
| 1230   | No file  | `fbf754dc8db8`  |
| 1226   | No file  | `fbf754dc8db8`  |
| 1220   | No file  | `fbf754dc8db8`  |
| 1217   | No file  | `fbf754dc8db8`  |
| 1211   | No file  | `fbf754dc8db8`  |
| 1210   | No file  | `fbf754dc8db8`  |
| 1208   | No file  | `fbf754dc8db8`  |
| 1203   | No file  | `fbf754dc8db8`  |
| 1197   | No file  | `fbf754dc8db8`  |
| 1194   | No file  | `fbf754dc8db8`  |
| 1192   | No file  | `fbf754dc8db8`  |
| 1187   | No file  | `fbf754dc8db8`  |
| 1183   | No file  | `fbf754dc8db8`  |
| 1177   | No file  | `fbf754dc8db8`  |
| 1173   | No file  | `fbf754dc8db8`  |
| 1167   | No file  | `fbf754dc8db8`  |
| 1164   | No file  | `fbf754dc8db8`  |
| 1156   | No file  | `fbf754dc8db8`  |
| 1149   | No file  | `fbf754dc8db8`  |
| 1144   | No file  | `fbf754dc8db8`  |
| 1137   | No file  | `fbf754dc8db8`  |
| 1132   | No file  | `fbf754dc8db8`  |
| 1127   | No file  | `fbf754dc8db8`  |
| 1122   | No file  | `fbf754dc8db8`  |
| 1118   | No file  | `fbf754dc8db8`  |
| 1114   | No file  | `fbf754dc8db8`  |
| 1109   | No file  | `fbf754dc8db8`  |
| 1102   | No file  | `fbf754dc8db8`  |
| 1096   | No file  | `fbf754dc8db8`  |
| 1088   | No file  | `fbf754dc8db8`  |
| 1081   | No file  | `fbf754dc8db8`  |
| 1076   | No file  | `fbf754dc8db8`  |
| 1069   | No file  | `fbf754dc8db8`  |
| 1064   | No file  | `fbf754dc8db8`  |
| 1058   | No file  | `fbf754dc8db8`  |
| 1051   | No file  | `fbf754dc8db8`  |
| 1044   | No file  | `fbf754dc8db8`  |
| 1036   | No file  | `fbf754dc8db8`  |
| 1026   | No file  | `fbf754dc8db8`  |
| 1016   | No file  | `fbf754dc8db8`  |
| 1009   | No file  | `fbf754dc8db8`  |
| 1005   | No file  | `fbf754dc8db8`  |
| 1000   | No file  | `fbf754dc8db8`  |
| 998    | No file  | `fbf754dc8db8`  |
| 990    | No file  | `fbf754dc8db8`  |
| 979    | No file  | `fbf754dc8db8`  |
| 972    | No file  | `fbf754dc8db8`  |
| 963    | No file  | `fbf754dc8db8`  |
| 955    | No file  | `fbf754dc8db8`  |
| 946    | No file  | `fbf754dc8db8`  |
| 938    | No file  | `fbf754dc8db8`  |
| 927    | No file  | `fbf754dc8db8`  |
| 911    | No file  | `fbf754dc8db8`  |
| 904    | No file  | `fbf754dc8db8`  |
| 899    | No file  | `fbf754dc8db8`  |
| 894    | No file  | `fbf754dc8db8`  |
| 885    | No file  | `fbf754dc8db8`  |
| 879    | No file  | `fbf754dc8db8`  |
| 872    | No file  | `fbf754dc8db8`  |
| 864    | No file  | `fbf754dc8db8`  |
| 855    | No file  | `fbf754dc8db8`  |
| 853    | No file  | `fbf754dc8db8`  |
| 845    | No file  | `fbf754dc8db8`  |
| 837    | No file  | `fbf754dc8db8`  |
| 829    | No file  | `fbf754dc8db8`  |
| 822    | No file  | `fbf754dc8db8`  |
| 814    | No file  | `fbf754dc8db8`  |
| 805    | No file  | `fbf754dc8db8`  |
| 794    | No file  | `fbf754dc8db8`  |
| 787    | No file  | `fbf754dc8db8`  |
| 780    | No file  | `fbf754dc8db8`  |
| 771    | No file  | `fbf754dc8db8`  |
| 760    | No file  | `fbf754dc8db8`  |
| 748    | No file  | `fbf754dc8db8`  |
| 741    | No file  | `fbf754dc8db8`  |
| 736    | No file  | `fbf754dc8db8`  |
| 731    | No file  | `fbf754dc8db8`  |
| 723    | No file  | `fbf754dc8db8`  |
| 711    | No file  | `fbf754dc8db8`  |
| 707    | No file  | `fbf754dc8db8`  |
| 697    | No file  | `fbf754dc8db8`  |
| 689    | No file  | `fbf754dc8db8`  |
| 683    | No file  | `fbf754dc8db8`  |
| 678    | No file  | `fbf754dc8db8`  |
| 670    | No file  | `fbf754dc8db8`  |
| 661    | No file  | `fbf754dc8db8`  |
| 656    | No file  | `fbf754dc8db8`  |
| 652    | No file  | `fbf754dc8db8`  |
| 643    | No file  | `fbf754dc8db8`  |
| 637    | No file  | `fbf754dc8db8`  |
| 630    | No file  | `fbf754dc8db8`  |
| 627    | No file  | `fbf754dc8db8`  |
| 621    | No file  | `fbf754dc8db8`  |
| 617    | No file  | `fbf754dc8db8`  |
| 615    | No file  | `fbf754dc8db8`  |
| 606    | No file  | `fbf754dc8db8`  |
| 599    | No file  | `fbf754dc8db8`  |
| 592    | No file  | `fbf754dc8db8`  |
| 586    | No file  | `fbf754dc8db8`  |
| 577    | No file  | `fbf754dc8db8`  |
| 569    | No file  | `fbf754dc8db8`  |
| 561    | No file  | `fbf754dc8db8`  |
| 554    | No file  | `fbf754dc8db8`  |
| 542    | No file  | `fbf754dc8db8`  |
| 532    | No file  | `fbf754dc8db8`  |
| 531    | No file  | `fbf754dc8db8`  |
| 526    | No file  | `fbf754dc8db8`  |
| 521    | No file  | `fbf754dc8db8`  |
| 517    | No file  | `fbf754dc8db8`  |
| 510    | No file  | `fbf754dc8db8`  |
| 508    | No file  | `fbf754dc8db8`  |
| 504    | No file  | `fbf754dc8db8`  |
| 497    | No file  | `fbf754dc8db8`  |
| 491    | No file  | `fbf754dc8db8`  |
| 485    | No file  | `fbf754dc8db8`  |
| 478    | No file  | `fbf754dc8db8`  |
| 472    | No file  | `fbf754dc8db8`  |
| 466    | No file  | `fbf754dc8db8`  |
| 457    | No file  | `fbf754dc8db8`  |
| 452    | No file  | `fbf754dc8db8`  |
| 449    | No file  | `fbf754dc8db8`  |
| 435    | No file  | `fbf754dc8db8`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                     |
| --------------------- | -------- | -------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6; region names, LOC type 17   |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys `key` and `character_key` to u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 12 bytes + region keys)

| Offset  | Type              | Field         | Notes                                                                     |
| ------- | ----------------- | ------------- | ------------------------------------------------------------------------- |
| `+0x00` | u32               | key           | Row key; equals `character_key` on every row                              |
| `+0x04` | u32               | character_key | `characterstatic.dbss` key of the boss; the handler shows its LOC type 6 name |
| `+0x08` | u32               | region_count  | Number of region keys, `1` to `5` (client 3474)                           |
| `+0x0C` | u16[region_count] | region_keys   | `regioninfo.bss` keys, ascending; the handler shows their LOC type 17 names |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`key` and `character_key` are u16.

### Row (variable: 8 bytes + region keys)

| Offset  | Type              | Field         | Notes                                                                     |
| ------- | ----------------- | ------------- | ------------------------------------------------------------------------- |
| `+0x00` | u16               | key | |
| `+0x02` | u16               | character_key | |
| `+0x04` | u32               | region_count | |
| `+0x08` | u16[region_count] | region_keys | |

## Field Names

The `WorldBossNonPkRegion` sheet of the version 1784 server datasheets has
the columns `CharacterKey`, `RegionKey` (a list) and `ContentsGroupKey` (`1`
on every row). Its 17 character keys are the 17 rows of the client 1784
file. Its region lists are the file's lists with region 877 (Garmoth's Nest)
added to each, except Garmoth's own row, which lists 877 alone in both; a
private server's compiled file has the same extra 877, so the sheet was
edited after the client file was built. The file does not store
`ContentsGroupKey`. The decompiled version 1784 server code logs
`WorldBossNonPkRegionStaticStatus::set() _key, key(%#)`, which names `key`.

## Notes

- The file grew from 17 rows (214 bytes, client 1784) to 35 (408 bytes,
  client 3474); clients 2107, 2519, 3002 and 3251 lie between.
- Several bosses share a region list: the three Isabella rows list Naga
  Marsh and Costa Farm, Vell (`23080`, `23162`) lists the three Margoria
  regions, Golden Pig King and Dark Bonghwang `28736` list Golden Pig Cave.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in `_bss/pabr_values/pvp_tables.py`.
  `test_pvp_tables.py` checks that `key` equals `character_key`.

## Open Questions

### Non-PK Rule

What the client does with the list. The sheet and file name say the regions
turn non-PK while the boss is up, but no client Lua reads the file, so the
rule is unconfirmed in game.
