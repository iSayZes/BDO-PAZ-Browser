# `groupcameradata.bss` Format

## Purpose

The summaries shown when a story cutscene is skipped: one fixed 28-byte row per
cutscene with its title, a short recap, a quoted line and a region symbol icon,
all as indices into a shared string table. The Korean text is the source; LOC
type 97 holds the translations.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes  | Records                                 | Row bytes |
| ------ | -------------- | --------------------- | ------ | --------------------------------------- | --------- |
| 4      | 2142 and later | `groupcameradata.bss` | 24,830 | 91 Cutscene Row                         | 28        |
| 3      | 1886 to 2138   | `groupcameradata.bss` | 26,369 | 102 Cutscene Row                        | 24        |
| 2      | 1790 to 1881   | `groupcameradata.bss` | 15,272 | 58 Cutscene Row                         | 20        |
| 1      | 1579 to 1784   | `groupcameradata.bss` | 12,760 | 6 Cutscene Row, 170 Line, 12 Line Group | 16        |

| Layout | File                  | Known             | Unknown      |
| ------ | --------------------- | ----------------- | ------------ |
| 4      | `groupcameradata.bss` | 24,102 B (97.1%)  | 728 B (2.9%) |
| 3      | `groupcameradata.bss` | 25,961 B (98.5%)  | 408 B (1.5%) |
| 2      | `groupcameradata.bss` | 15,272 B (100.0%) | 0 B (0.0%)   |
| 1      | `groupcameradata.bss` | 12,760 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `982ae89784b9`  |
| 3561   | Layout 4 | `982ae89784b9`  |
| 3537   | Layout 4 | `982ae89784b9`  |
| 3483   | Layout 4 | `982ae89784b9`  |
| 3482   | Layout 4 | `982ae89784b9`  |
| 3474   | Layout 4 | `982ae89784b9`  |
| 3473   | Layout 4 | `982ae89784b9`  |
| 3464   | Layout 4 | `982ae89784b9`  |
| 3458   | Layout 4 | `982ae89784b9`  |
| 3454   | Layout 4 | `982ae89784b9`  |
| 3444   | Layout 4 | `982ae89784b9`  |
| 3435   | Layout 4 | `982ae89784b9`  |
| 3426   | Layout 4 | `982ae89784b9`  |
| 3418   | Layout 4 | `982ae89784b9`  |
| 3412   | Layout 4 | `982ae89784b9`  |
| 3402   | Layout 4 | `982ae89784b9`  |
| 3396   | Layout 4 | `982ae89784b9`  |
| 3387   | Layout 4 | `982ae89784b9`  |
| 3381   | Layout 4 | `982ae89784b9`  |
| 3373   | Layout 4 | `982ae89784b9`  |
| 3364   | Layout 4 | `982ae89784b9`  |
| 3356   | Layout 4 | `982ae89784b9`  |
| 3349   | Layout 4 | `982ae89784b9`  |
| 3342   | Layout 4 | `982ae89784b9`  |
| 3335   | Layout 4 | `982ae89784b9`  |
| 3326   | Layout 4 | `982ae89784b9`  |
| 3321   | Layout 4 | `982ae89784b9`  |
| 3314   | Layout 4 | `982ae89784b9`  |
| 3303   | Layout 4 | `982ae89784b9`  |
| 3302   | Layout 4 | `982ae89784b9`  |
| 3293   | Layout 4 | `982ae89784b9`  |
| 3283   | Layout 4 | `982ae89784b9`  |
| 3275   | Layout 4 | `982ae89784b9`  |
| 3267   | Layout 4 | `982ae89784b9`  |
| 3258   | Layout 4 | `982ae89784b9`  |
| 3251   | Layout 4 | `982ae89784b9`  |
| 3242   | Layout 4 | `982ae89784b9`  |
| 3235   | Layout 4 | `982ae89784b9`  |
| 3229   | Layout 4 | `982ae89784b9`  |
| 3212   | Layout 4 | `982ae89784b9`  |
| 3203   | Layout 4 | `982ae89784b9`  |
| 3193   | Layout 4 | `982ae89784b9`  |
| 3186   | Layout 4 | `982ae89784b9`  |
| 3177   | Layout 4 | `982ae89784b9`  |
| 3169   | Layout 4 | `982ae89784b9`  |
| 3158   | Layout 4 | `982ae89784b9`  |
| 3151   | Layout 4 | `982ae89784b9`  |
| 3144   | Layout 4 | `982ae89784b9`  |
| 3133   | Layout 4 | `982ae89784b9`  |
| 3125   | Layout 4 | `982ae89784b9`  |
| 3118   | Layout 4 | `982ae89784b9`  |
| 3111   | Layout 4 | `982ae89784b9`  |
| 3103   | Layout 4 | `982ae89784b9`  |
| 3095   | Layout 4 | `982ae89784b9`  |
| 3086   | Layout 4 | `982ae89784b9`  |
| 3072   | Layout 4 | `982ae89784b9`  |
| 3062   | Layout 4 | `982ae89784b9`  |
| 3052   | Layout 4 | `982ae89784b9`  |
| 3045   | Layout 4 | `982ae89784b9`  |
| 3037   | Layout 4 | `982ae89784b9`  |
| 3030   | Layout 4 | `982ae89784b9`  |
| 3021   | Layout 4 | `982ae89784b9`  |
| 3012   | Layout 4 | `982ae89784b9`  |
| 3002   | Layout 4 | `982ae89784b9`  |
| 2995   | Layout 4 | `982ae89784b9`  |
| 2987   | Layout 4 | `982ae89784b9`  |
| 2978   | Layout 4 | `982ae89784b9`  |
| 2970   | Layout 4 | `982ae89784b9`  |
| 2959   | Layout 4 | `982ae89784b9`  |
| 2951   | Layout 4 | `982ae89784b9`  |
| 2942   | Layout 4 | `982ae89784b9`  |
| 2935   | Layout 4 | `982ae89784b9`  |
| 2932   | Layout 4 | `982ae89784b9`  |
| 2923   | Layout 4 | `982ae89784b9`  |
| 2919   | Layout 4 | `982ae89784b9`  |
| 2907   | Layout 4 | `982ae89784b9`  |
| 2900   | Layout 4 | `982ae89784b9`  |
| 2891   | Layout 4 | `982ae89784b9`  |
| 2882   | Layout 4 | `982ae89784b9`  |
| 2872   | Layout 4 | `982ae89784b9`  |
| 2863   | Layout 4 | `982ae89784b9`  |
| 2855   | Layout 4 | `982ae89784b9`  |
| 2849   | Layout 4 | `982ae89784b9`  |
| 2844   | Layout 4 | `982ae89784b9`  |
| 2834   | Layout 4 | `982ae89784b9`  |
| 2825   | Layout 4 | `982ae89784b9`  |
| 2819   | Layout 4 | `982ae89784b9`  |
| 2811   | Layout 4 | `982ae89784b9`  |
| 2803   | Layout 4 | `982ae89784b9`  |
| 2794   | Layout 4 | `982ae89784b9`  |
| 2783   | Layout 4 | `982ae89784b9`  |
| 2774   | Layout 4 | `982ae89784b9`  |
| 2765   | Layout 4 | `982ae89784b9`  |
| 2756   | Layout 4 | `982ae89784b9`  |
| 2750   | Layout 4 | `982ae89784b9`  |
| 2743   | Layout 4 | `982ae89784b9`  |
| 2736   | Layout 4 | `982ae89784b9`  |
| 2726   | Layout 4 | `982ae89784b9`  |
| 2717   | Layout 4 | `982ae89784b9`  |
| 2709   | Layout 4 | `982ae89784b9`  |
| 2703   | Layout 4 | `982ae89784b9`  |
| 2695   | Layout 4 | `982ae89784b9`  |
| 2684   | Layout 4 | `982ae89784b9`  |
| 2672   | Layout 4 | `982ae89784b9`  |
| 2665   | Layout 4 | `982ae89784b9`  |
| 2657   | Layout 4 | `982ae89784b9`  |
| 2649   | Layout 4 | `982ae89784b9`  |
| 2644   | Layout 4 | `982ae89784b9`  |
| 2637   | Layout 4 | `982ae89784b9`  |
| 2629   | Layout 4 | `982ae89784b9`  |
| 2619   | Layout 4 | `982ae89784b9`  |
| 2612   | Layout 4 | `982ae89784b9`  |
| 2606   | Layout 4 | `982ae89784b9`  |
| 2602   | Layout 4 | `982ae89784b9`  |
| 2601   | Layout 4 | `982ae89784b9`  |
| 2592   | Layout 4 | `982ae89784b9`  |
| 2583   | Layout 4 | `982ae89784b9`  |
| 2575   | Layout 4 | `982ae89784b9`  |
| 2567   | Layout 4 | `982ae89784b9`  |
| 2560   | Layout 4 | `982ae89784b9`  |
| 2553   | Layout 4 | `982ae89784b9`  |
| 2545   | Layout 4 | `982ae89784b9`  |
| 2538   | Layout 4 | `982ae89784b9`  |
| 2529   | Layout 4 | `982ae89784b9`  |
| 2519   | Layout 4 | `982ae89784b9`  |
| 2513   | Layout 4 | `982ae89784b9`  |
| 2510   | Layout 4 | `982ae89784b9`  |
| 2507   | Layout 4 | `982ae89784b9`  |
| 2503   | Layout 4 | `982ae89784b9`  |
| 2498   | Layout 4 | `982ae89784b9`  |
| 2492   | Layout 4 | `982ae89784b9`  |
| 2487   | Layout 4 | `982ae89784b9`  |
| 2480   | Layout 4 | `982ae89784b9`  |
| 2474   | Layout 4 | `982ae89784b9`  |
| 2468   | Layout 4 | `982ae89784b9`  |
| 2460   | Layout 4 | `982ae89784b9`  |
| 2453   | Layout 4 | `982ae89784b9`  |
| 2444   | Layout 4 | `982ae89784b9`  |
| 2438   | Layout 4 | `982ae89784b9`  |
| 2434   | Layout 4 | `982ae89784b9`  |
| 2429   | Layout 4 | `982ae89784b9`  |
| 2421   | Layout 4 | `982ae89784b9`  |
| 2414   | Layout 4 | `982ae89784b9`  |
| 2407   | Layout 4 | `982ae89784b9`  |
| 2401   | Layout 4 | `982ae89784b9`  |
| 2397   | Layout 4 | `982ae89784b9`  |
| 2393   | Layout 4 | `982ae89784b9`  |
| 2384   | Layout 4 | `982ae89784b9`  |
| 2378   | Layout 4 | `982ae89784b9`  |
| 2372   | Layout 4 | `982ae89784b9`  |
| 2358   | Layout 4 | `982ae89784b9`  |
| 2352   | Layout 4 | `982ae89784b9`  |
| 2347   | Layout 4 | `982ae89784b9`  |
| 2343   | Layout 4 | `982ae89784b9`  |
| 2335   | Layout 4 | `982ae89784b9`  |
| 2327   | Layout 4 | `982ae89784b9`  |
| 2324   | Layout 4 | `982ae89784b9`  |
| 2319   | Layout 4 | `982ae89784b9`  |
| 2313   | Layout 4 | `982ae89784b9`  |
| 2308   | Layout 4 | `982ae89784b9`  |
| 2302   | Layout 4 | `982ae89784b9`  |
| 2295   | Layout 4 | `982ae89784b9`  |
| 2290   | Layout 4 | `982ae89784b9`  |
| 2284   | Layout 4 | `982ae89784b9`  |
| 2276   | Layout 4 | `982ae89784b9`  |
| 2269   | Layout 4 | `982ae89784b9`  |
| 2259   | Layout 4 | `982ae89784b9`  |
| 2250   | Layout 4 | `982ae89784b9`  |
| 2243   | Layout 4 | `982ae89784b9`  |
| 2235   | Layout 4 | `982ae89784b9`  |
| 2229   | Layout 4 | `982ae89784b9`  |
| 2224   | Layout 4 | `982ae89784b9`  |
| 2218   | Layout 4 | `982ae89784b9`  |
| 2215   | Layout 4 | `982ae89784b9`  |
| 2207   | Layout 4 | `982ae89784b9`  |
| 2203   | Layout 4 | `982ae89784b9`  |
| 2196   | Layout 4 | `982ae89784b9`  |
| 2192   | Layout 4 | `982ae89784b9`  |
| 2189   | Layout 4 | `982ae89784b9`  |
| 2183   | Layout 4 | `982ae89784b9`  |
| 2179   | Layout 4 | `982ae89784b9`  |
| 2171   | Layout 4 | `982ae89784b9`  |
| 2163   | Layout 4 | `982ae89784b9`  |
| 2156   | Layout 4 | `982ae89784b9`  |
| 2151   | Layout 4 | `982ae89784b9`  |
| 2147   | Layout 4 | `982ae89784b9`  |
| 2142   | Layout 4 | `982ae89784b9`  |
| 2138   | Layout 3 | `982ae89784b9`  |
| 2134   | Layout 3 | `982ae89784b9`  |
| 2130   | Layout 3 | `982ae89784b9`  |
| 2122   | Layout 3 | `982ae89784b9`  |
| 2107   | Layout 3 | `982ae89784b9`  |
| 2098   | Layout 3 | `982ae89784b9`  |
| 2089   | Layout 3 | `982ae89784b9`  |
| 2081   | Layout 3 | `982ae89784b9`  |
| 2073   | Layout 3 | `982ae89784b9`  |
| 2067   | Layout 3 | `982ae89784b9`  |
| 2063   | Layout 3 | `982ae89784b9`  |
| 2059   | Layout 3 | `982ae89784b9`  |
| 2052   | Layout 3 | `982ae89784b9`  |
| 2044   | Layout 3 | `982ae89784b9`  |
| 2039   | Layout 3 | `982ae89784b9`  |
| 2032   | Layout 3 | `982ae89784b9`  |
| 2025   | Layout 3 | `982ae89784b9`  |
| 2011   | Layout 3 | `982ae89784b9`  |
| 2005   | Layout 3 | `982ae89784b9`  |
| 2000   | Layout 3 | `982ae89784b9`  |
| 1996   | Layout 3 | `982ae89784b9`  |
| 1991   | Layout 3 | `982ae89784b9`  |
| 1985   | Layout 3 | `982ae89784b9`  |
| 1980   | Layout 3 | `982ae89784b9`  |
| 1969   | Layout 3 | `982ae89784b9`  |
| 1964   | Layout 3 | `982ae89784b9`  |
| 1958   | Layout 3 | `982ae89784b9`  |
| 1950   | Layout 3 | `982ae89784b9`  |
| 1945   | Layout 3 | `982ae89784b9`  |
| 1937   | Layout 3 | `982ae89784b9`  |
| 1933   | Layout 3 | `982ae89784b9`  |
| 1927   | Layout 3 | `982ae89784b9`  |
| 1921   | Layout 3 | `982ae89784b9`  |
| 1914   | Layout 3 | `982ae89784b9`  |
| 1908   | Layout 3 | `982ae89784b9`  |
| 1897   | Layout 3 | `982ae89784b9`  |
| 1892   | Layout 3 | `982ae89784b9`  |
| 1886   | Layout 3 | `982ae89784b9`  |
| 1881   | Layout 2 | `982ae89784b9`  |
| 1871   | Layout 2 | `982ae89784b9`  |
| 1866   | Layout 2 | `982ae89784b9`  |
| 1862   | Layout 2 | `982ae89784b9`  |
| 1854   | Layout 2 | `982ae89784b9`  |
| 1846   | Layout 2 | `982ae89784b9`  |
| 1838   | Layout 2 | `982ae89784b9`  |
| 1832   | Layout 2 | `982ae89784b9`  |
| 1826   | Layout 2 | `982ae89784b9`  |
| 1822   | Layout 2 | `982ae89784b9`  |
| 1818   | Layout 2 | `982ae89784b9`  |
| 1804   | Layout 2 | `982ae89784b9`  |
| 1794   | Layout 2 | `982ae89784b9`  |
| 1790   | Layout 2 | `982ae89784b9`  |
| 1784   | Layout 1 | `982ae89784b9`  |
| 1774   | Layout 1 | `982ae89784b9`  |
| 1771   | Layout 1 | `982ae89784b9`  |
| 1762   | Layout 1 | `982ae89784b9`  |
| 1759   | Layout 1 | `982ae89784b9`  |
| 1754   | Layout 1 | `982ae89784b9`  |
| 1749   | Layout 1 | `982ae89784b9`  |
| 1743   | Layout 1 | `982ae89784b9`  |
| 1737   | Layout 1 | `982ae89784b9`  |
| 1731   | Layout 1 | `982ae89784b9`  |
| 1725   | Layout 1 | `982ae89784b9`  |
| 1717   | Layout 1 | `982ae89784b9`  |
| 1710   | Layout 1 | `982ae89784b9`  |
| 1704   | Layout 1 | `982ae89784b9`  |
| 1698   | Layout 1 | `982ae89784b9`  |
| 1690   | Layout 1 | `982ae89784b9`  |
| 1685   | Layout 1 | `982ae89784b9`  |
| 1680   | Layout 1 | `982ae89784b9`  |
| 1674   | Layout 1 | `982ae89784b9`  |
| 1668   | Layout 1 | `982ae89784b9`  |
| 1659   | Layout 1 | `982ae89784b9`  |
| 1649   | Layout 1 | `982ae89784b9`  |
| 1642   | Layout 1 | `982ae89784b9`  |
| 1636   | Layout 1 | `982ae89784b9`  |
| 1628   | Layout 1 | `982ae89784b9`  |
| 1622   | Layout 1 | `982ae89784b9`  |
| 1614   | Layout 1 | `982ae89784b9`  |
| 1608   | Layout 1 | `982ae89784b9`  |
| 1602   | Layout 1 | `982ae89784b9`  |
| 1598   | Layout 1 | `982ae89784b9`  |
| 1594   | Layout 1 | `982ae89784b9`  |
| 1590   | Layout 1 | `982ae89784b9`  |
| 1587   | Layout 1 | `982ae89784b9`  |
| 1584   | Layout 1 | `982ae89784b9`  |
| 1579   | Layout 1 | `982ae89784b9`  |
| 1572   | No file  | `982ae89784b9`  |
| 1565   | No file  | `982ae89784b9`  |
| 1559   | No file  | `982ae89784b9`  |
| 1554   | No file  | `982ae89784b9`  |
| 1547   | No file  | `982ae89784b9`  |
| 1537   | No file  | `982ae89784b9`  |
| 1529   | No file  | `982ae89784b9`  |
| 1524   | No file  | `982ae89784b9`  |
| 1519   | No file  | `982ae89784b9`  |
| 1509   | No file  | `982ae89784b9`  |
| 1506   | No file  | `982ae89784b9`  |
| 1504   | No file  | `982ae89784b9`  |
| 1500   | No file  | `982ae89784b9`  |
| 1493   | No file  | `982ae89784b9`  |
| 1489   | No file  | `982ae89784b9`  |
| 1485   | No file  | `982ae89784b9`  |
| 1481   | No file  | `982ae89784b9`  |
| 1474   | No file  | `982ae89784b9`  |
| 1466   | No file  | `982ae89784b9`  |
| 1462   | No file  | `982ae89784b9`  |
| 1459   | No file  | `982ae89784b9`  |
| 1453   | No file  | `982ae89784b9`  |
| 1450   | No file  | `982ae89784b9`  |
| 1445   | No file  | `982ae89784b9`  |
| 1439   | No file  | `982ae89784b9`  |
| 1433   | No file  | `982ae89784b9`  |
| 1430   | No file  | `982ae89784b9`  |
| 1426   | No file  | `982ae89784b9`  |
| 1421   | No file  | `982ae89784b9`  |
| 1417   | No file  | `982ae89784b9`  |
| 1416   | No file  | `982ae89784b9`  |
| 1409   | No file  | `982ae89784b9`  |
| 1405   | No file  | `982ae89784b9`  |
| 1401   | No file  | `982ae89784b9`  |
| 1396   | No file  | `982ae89784b9`  |
| 1391   | No file  | `982ae89784b9`  |
| 1390   | No file  | `982ae89784b9`  |
| 1386   | No file  | `982ae89784b9`  |
| 1381   | No file  | `982ae89784b9`  |
| 1379   | No file  | `982ae89784b9`  |
| 1372   | No file  | `982ae89784b9`  |
| 1366   | No file  | `982ae89784b9`  |
| 1364   | No file  | `982ae89784b9`  |
| 1363   | No file  | `982ae89784b9`  |
| 1360   | No file  | `982ae89784b9`  |
| 1358   | No file  | `982ae89784b9`  |
| 1355   | No file  | `982ae89784b9`  |
| 1351   | No file  | `982ae89784b9`  |
| 1348   | No file  | `982ae89784b9`  |
| 1346   | No file  | `982ae89784b9`  |
| 1341   | No file  | `982ae89784b9`  |
| 1340   | No file  | `982ae89784b9`  |
| 1338   | No file  | `982ae89784b9`  |
| 1335   | No file  | `982ae89784b9`  |
| 1333   | No file  | `982ae89784b9`  |
| 1329   | No file  | `982ae89784b9`  |
| 1327   | No file  | `982ae89784b9`  |
| 1324   | No file  | `982ae89784b9`  |
| 1321   | No file  | `982ae89784b9`  |
| 1319   | No file  | `982ae89784b9`  |
| 1318   | No file  | `982ae89784b9`  |
| 1316   | No file  | `982ae89784b9`  |
| 1313   | No file  | `982ae89784b9`  |
| 1311   | No file  | `982ae89784b9`  |
| 1309   | No file  | `982ae89784b9`  |
| 1304   | No file  | `982ae89784b9`  |
| 1292   | No file  | `982ae89784b9`  |
| 1286   | No file  | `982ae89784b9`  |
| 1280   | No file  | `982ae89784b9`  |
| 1276   | No file  | `982ae89784b9`  |
| 1267   | No file  | `982ae89784b9`  |
| 1261   | No file  | `982ae89784b9`  |
| 1256   | No file  | `982ae89784b9`  |
| 1250   | No file  | `982ae89784b9`  |
| 1246   | No file  | `982ae89784b9`  |
| 1239   | No file  | `982ae89784b9`  |
| 1230   | No file  | `982ae89784b9`  |
| 1226   | No file  | `982ae89784b9`  |
| 1220   | No file  | `982ae89784b9`  |
| 1217   | No file  | `982ae89784b9`  |
| 1211   | No file  | `982ae89784b9`  |
| 1210   | No file  | `982ae89784b9`  |
| 1208   | No file  | `982ae89784b9`  |
| 1203   | No file  | `982ae89784b9`  |
| 1197   | No file  | `982ae89784b9`  |
| 1194   | No file  | `982ae89784b9`  |
| 1192   | No file  | `982ae89784b9`  |
| 1187   | No file  | `982ae89784b9`  |
| 1183   | No file  | `982ae89784b9`  |
| 1177   | No file  | `982ae89784b9`  |
| 1173   | No file  | `982ae89784b9`  |
| 1167   | No file  | `982ae89784b9`  |
| 1164   | No file  | `982ae89784b9`  |
| 1156   | No file  | `982ae89784b9`  |
| 1149   | No file  | `982ae89784b9`  |
| 1144   | No file  | `982ae89784b9`  |
| 1137   | No file  | `982ae89784b9`  |
| 1132   | No file  | `982ae89784b9`  |
| 1127   | No file  | `982ae89784b9`  |
| 1122   | No file  | `982ae89784b9`  |
| 1118   | No file  | `982ae89784b9`  |
| 1114   | No file  | `982ae89784b9`  |
| 1109   | No file  | `982ae89784b9`  |
| 1102   | No file  | `982ae89784b9`  |
| 1096   | No file  | `982ae89784b9`  |
| 1088   | No file  | `982ae89784b9`  |
| 1081   | No file  | `982ae89784b9`  |
| 1076   | No file  | `982ae89784b9`  |
| 1069   | No file  | `982ae89784b9`  |
| 1064   | No file  | `982ae89784b9`  |
| 1058   | No file  | `982ae89784b9`  |
| 1051   | No file  | `982ae89784b9`  |
| 1044   | No file  | `982ae89784b9`  |
| 1036   | No file  | `982ae89784b9`  |
| 1026   | No file  | `982ae89784b9`  |
| 1016   | No file  | `982ae89784b9`  |
| 1009   | No file  | `982ae89784b9`  |
| 1005   | No file  | `982ae89784b9`  |
| 1000   | No file  | `982ae89784b9`  |
| 998    | No file  | `982ae89784b9`  |
| 990    | No file  | `982ae89784b9`  |
| 979    | No file  | `982ae89784b9`  |
| 972    | No file  | `982ae89784b9`  |
| 963    | No file  | `982ae89784b9`  |
| 955    | No file  | `982ae89784b9`  |
| 946    | No file  | `982ae89784b9`  |
| 938    | No file  | `982ae89784b9`  |
| 927    | No file  | `982ae89784b9`  |
| 911    | No file  | `982ae89784b9`  |
| 904    | No file  | `982ae89784b9`  |
| 899    | No file  | `982ae89784b9`  |
| 894    | No file  | `982ae89784b9`  |
| 885    | No file  | `982ae89784b9`  |
| 879    | No file  | `982ae89784b9`  |
| 872    | No file  | `982ae89784b9`  |
| 864    | No file  | `982ae89784b9`  |
| 855    | No file  | `982ae89784b9`  |
| 853    | No file  | `982ae89784b9`  |
| 845    | No file  | `982ae89784b9`  |
| 837    | No file  | `982ae89784b9`  |
| 829    | No file  | `982ae89784b9`  |
| 822    | No file  | `982ae89784b9`  |
| 814    | No file  | `982ae89784b9`  |
| 805    | No file  | `982ae89784b9`  |
| 794    | No file  | `982ae89784b9`  |
| 787    | No file  | `982ae89784b9`  |
| 780    | No file  | `982ae89784b9`  |
| 771    | No file  | `982ae89784b9`  |
| 760    | No file  | `982ae89784b9`  |
| 748    | No file  | `982ae89784b9`  |
| 741    | No file  | `982ae89784b9`  |
| 736    | No file  | `982ae89784b9`  |
| 731    | No file  | `982ae89784b9`  |
| 723    | No file  | `982ae89784b9`  |
| 711    | No file  | `982ae89784b9`  |
| 707    | No file  | `982ae89784b9`  |
| 697    | No file  | `982ae89784b9`  |
| 689    | No file  | `982ae89784b9`  |
| 683    | No file  | `982ae89784b9`  |
| 678    | No file  | `982ae89784b9`  |
| 670    | No file  | `982ae89784b9`  |
| 661    | No file  | `982ae89784b9`  |
| 656    | No file  | `982ae89784b9`  |
| 652    | No file  | `982ae89784b9`  |
| 643    | No file  | `982ae89784b9`  |
| 637    | No file  | `982ae89784b9`  |
| 630    | No file  | `982ae89784b9`  |
| 627    | No file  | `982ae89784b9`  |
| 621    | No file  | `982ae89784b9`  |
| 617    | No file  | `982ae89784b9`  |
| 615    | No file  | `982ae89784b9`  |
| 606    | No file  | `982ae89784b9`  |
| 599    | No file  | `982ae89784b9`  |
| 592    | No file  | `982ae89784b9`  |
| 586    | No file  | `982ae89784b9`  |
| 577    | No file  | `982ae89784b9`  |
| 569    | No file  | `982ae89784b9`  |
| 561    | No file  | `982ae89784b9`  |
| 554    | No file  | `982ae89784b9`  |
| 542    | No file  | `982ae89784b9`  |
| 532    | No file  | `982ae89784b9`  |
| 531    | No file  | `982ae89784b9`  |
| 526    | No file  | `982ae89784b9`  |
| 521    | No file  | `982ae89784b9`  |
| 517    | No file  | `982ae89784b9`  |
| 510    | No file  | `982ae89784b9`  |
| 508    | No file  | `982ae89784b9`  |
| 504    | No file  | `982ae89784b9`  |
| 497    | No file  | `982ae89784b9`  |
| 491    | No file  | `982ae89784b9`  |
| 485    | No file  | `982ae89784b9`  |
| 478    | No file  | `982ae89784b9`  |
| 472    | No file  | `982ae89784b9`  |
| 466    | No file  | `982ae89784b9`  |
| 457    | No file  | `982ae89784b9`  |
| 452    | No file  | `982ae89784b9`  |
| 449    | No file  | `982ae89784b9`  |
| 435    | No file  | `982ae89784b9`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                   |
| --------------------- | -------- | ---------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | LOC type 97, `str_id1` = `scene_id`, `str_id4` 0 / 1 / 2 = title / description / quote |

All multi-byte values are little-endian.

## Layout 4

### File Layout

The shared PABR string table layout of `buffsimply.bss` and
`specialenchantitem.bss` (`_common/pabr_strings.py`).

| Offset              | Type                | Field        | Notes                                          |
| ------------------- | ------------------- | ------------ | ---------------------------------------------- |
| `+0x00`             | char[4]             | magic        | ASCII `PABR`                                   |
| `+0x04`             | u32                 | count        | Number of rows; 92 on client 3458              |
| `+0x08`             | Cutscene Row[count] | rows         | See Cutscene Row                               |
| `rows+0x00`         | String Table        | string_table | See String Table                               |
| `string_table+0x00` | u32                 | table_start  | Offset of the string table, where the rows end |
| `string_table+0x04` | u32                 | zero         | Always 0                                       |

Rows are not sorted by ID (the first three are 65, 66 and 2).

### Cutscene Row (28 bytes)

| Offset  | Type | Field           | Notes                                                             |
| ------- | ---- | --------------- | ----------------------------------------------------------------- |
| `+0x00` | u32  | scene_id        | Unique; 2 to 260 on client 3458, with gaps                        |
| `+0x04` | u32  | title_ref       | String table index of the Korean title                            |
| `+0x08` | u32  | description_ref | String table index of the Korean recap, with stored line breaks   |
| `+0x0C` | u32  | quote_ref       | String table index of the Korean quoted line                      |
| `+0x10` | u32  | icon_ref        | String table index of the region symbol, relative to `ui_texture/` |
| `+0x14` | u32  | unknown_14      | `0` on every row of client 3537; see Open Questions               |
| `+0x18` | u32  | unknown_18      | `0` on every row of client 3537; see Open Questions               |

### String Table (variable: 4 bytes + strings)

251 strings on client 3458, all referenced. Scenes that repeat a summary
share its entries: 43 to 47, 197 and 198, and 253 to 256 share their title,
recap and quote, 248 and 249 their title and quote, and 257 to 260 their
title. The four icons are stored once each.

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | 251 on client 3458  |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries |

## Layout 3

The row has no `unknown_14`. Its `unknown_18` sits at `+0x14`. Only the
Cutscene Row differs from Layout 4.

### Cutscene Row (24 bytes)

| Offset  | Type | Field           | Notes                                                       |
| ------- | ---- | --------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | scene_id        |                                                             |
| `+0x04` | u32  | title_ref       |                                                             |
| `+0x08` | u32  | description_ref |                                                             |
| `+0x0C` | u32  | quote_ref       |                                                             |
| `+0x10` | u32  | icon_ref        |                                                             |
| `+0x14` | u32  | unknown_14      | Holds the Layout 4 `unknown_18` values of the same scenes (client 2138 against 2142) |

## Layout 2

The row ends with `icon_ref`. Only the Cutscene Row differs from Layout 3.

### Cutscene Row (20 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | scene_id        |       |
| `+0x04` | u32  | title_ref       |       |
| `+0x08` | u32  | description_ref |       |
| `+0x0C` | u32  | quote_ref       |       |
| `+0x10` | u32  | icon_ref        |       |

## Layout 1

A table of timed voice lines follows the rows, before the string table.
Only the File Layout differs from Layout 2. Line Group and Line exist only
here.

### File Layout

| Offset             | Type                         | Field            | Notes                                                 |
| ------------------ | ---------------------------- | ---------------- | ----------------------------------------------------- |
| `+0x00`            | char[4]                      | magic            | ASCII `PABR`                                          |
| `+0x04`            | u32                          | count            | Number of rows; 6 on client 1784                      |
| `+0x08`            | Cutscene Row[count]          | rows             | See Cutscene Row                                      |
| `rows+0x00`        | u32                          | line_group_count | 12 on client 1784                                     |
| `rows+0x04`        | Line Group[line_group_count] | line_groups      | See Line Group                                        |
| `line_groups+0x00` | String Table                 | string_table     | See String Table                                      |
| `EOF-0x08`         | u32                          | table_start      | Offset of the string table, where the line groups end |
| `EOF-0x04`         | u32                          | zero             | Always 0                                              |

On client 1784 `icon_ref` also points at quest icons (`Icon/Quest/405_1.dds`).

### Line Group (variable: 4 bytes + lines)

2 to 36 lines per group on client 1784.

| Offset  | Type             | Field      | Notes            |
| ------- | ---------------- | ---------- | ---------------- |
| `+0x00` | u32              | line_count | Number of lines  |
| `+0x04` | Line[line_count] | lines      | See Line         |

### Line (16 bytes)

| Offset  | Type | Field      | Notes                                                                                           |
| ------- | ---- | ---------- | ----------------------------------------------------------------------------------------------- |
| `+0x00` | u32  | script_key | 1 to 15 on client 1784, the same value in every line of a group and unique per group; 1 to 5 and 14 are also `scene_id` values of the rows |
| `+0x04` | u32  | tick       | Rises within a group in steps of thousands (0 to 165000), a time in milliseconds by its values  |
| `+0x08` | u32  | voice_ref  | String table index of a voice key (`QUEST_VCE_NEW_9027_43_1_Illezra`, `NPC_VCE_NEW_0_0_Mute_1`) |
| `+0x0C` | u32  | line_ref   | String table index of the Korean line spoken                                                    |

The parser checks that the line groups end at the string table and keeps
only the rows.

## Field Names

The version 1784 server datasheets hold the source sheets. `CameraSkipInfo`
has the columns `SkipKey`, `MainTitle`, `SubDialog`, `NPCDialog`, `BoxIcon`
and `DoNotTranslate`, 6 rows. `CameraScriptInfo` has `ScriptKey`, `Tick`,
`Audio`, `Dialog` and `DoNotTranslate`, 170 rows. On client 1784:

| Field           | Column       | Same value |
| --------------- | ------------ | ---------- |
| scene_id        | `SkipKey`    | 6 of 6     |
| title_ref       | `MainTitle`  | 6 of 6     |
| description_ref | `SubDialog`  | 6 of 6     |
| quote_ref       | `NPCDialog`  | 6 of 6     |
| icon_ref        | `BoxIcon`    | 6 of 6     |
| script_key      | `ScriptKey`  | 170 of 170 |
| tick            | `Tick`       | 170 of 170 |
| voice_ref       | `Audio`      | 170 of 170 |
| line_ref        | `Dialog`     | 170 of 170 |

The lines match as a set: the file groups them by `script_key` in another
order than the sheet rows. Three sheet rows with an empty `Dialog` cell
point at an empty string. `DoNotTranslate` is not in the file.

## Notes

- The cutscene skip panel (`window/cutscene/panel_window_cutsceneskip_1`)
  opens in `eRenderMode_GroupCamera` and fills its title, main text, sub text
  and territory icon from `getTitle`, `getMainDescription`,
  `getSubDescription` and `getIconPath`, the four strings of a row.
- The icons mark the story region. On client 3458:
  `SymbolIcon_SnowMountain.dds` (Drieghan, 40 scenes),
  `SymbolIcon_AbyssOne.dds` (The Magnus, 19), `SymbolIcon_Valenos.dds`
  (Balenos, 18) and `SymbolIcon_Feather.dds` (Atoraxxion, 15). All four
  exist under `ui_texture/combine/icon/symbolicon/`.
- The app indexes the region icons by scene ID (`IndexKind.CUTSCENE_ICON`,
  read through `IconKind.CUTSCENE`).

## Open Questions

### The Two Fields After the Icon

`unknown_14` and `unknown_18` of Layout 4 are `0` on every row of client
3537. On client 2142, 10 of the 102 rows hold one of three pairs: `10988`
and `9772364` (3 Drieghan scenes), `11138` and `7361157` (5 Balenos scenes)
and `11543` and `210610` (2 Valencia scenes). No sheet of client 1784 has a
column for them, since its rows end with `BoxIcon`.
