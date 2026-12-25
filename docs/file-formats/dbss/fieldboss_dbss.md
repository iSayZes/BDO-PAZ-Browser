# `fieldboss.dbss` Format

## Purpose

A list of character IDs, one per row, under the name "field boss". On client
3464 the 694 rows are world bosses (Garmoth, Karanda, Vell), field, node and
guild boss variants, event bosses, Atoraxion and Hadum bosses, and a few
characters that are not bosses by name: the GM war summons (`8996` Shadow
Knight, `8997` Ogre, `8998` Muraka) and `59670` Military Supply Wagon. Every
ID exists in `characterstatic.dbss`. Besides the ID, a row holds only two
bytes that are `1` on every row.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes  | Records       | Row bytes |
| ------ | -------------- | ---------------------- | ------ | ------------- | --------- |
| 3      | 3561 and later | `fieldboss.dbss`       | 25,719 | 695 Row       | 37        |
| 3      | 3561 and later | `fieldbossoffset.dbss` | 8,344  | 695 Index Row | 12        |
| 2      | 2726 to 3537   | `fieldboss.dbss`       | 22,906 | 694 Row       | 33        |
| 2      | 2726 to 3537   | `fieldbossoffset.dbss` | 6,944  | 694 Index Row | 10        |
| 1      | 1636 to 2717   | `fieldboss.dbss`       | 20,588 | 664 Row       | 31        |
| 1      | 1636 to 2717   | `fieldbossoffset.dbss` | 6,644  | 664 Index Row | 10        |

| Layout | File                   | Known            | Unknown          |
| ------ | ---------------------- | ---------------- | ---------------- |
| 3      | `fieldboss.dbss`       | 5,564 B (21.6%)  | 20,155 B (78.4%) |
| 3      | `fieldbossoffset.dbss` | 8,344 B (100.0%) | 0 B (0.0%)       |
| 2      | `fieldboss.dbss`       | 2,780 B (12.1%)  | 20,126 B (87.9%) |
| 2      | `fieldbossoffset.dbss` | 6,944 B (100.0%) | 0 B (0.0%)       |
| 1      | `fieldboss.dbss`       | 2,660 B (12.9%)  | 17,928 B (87.1%) |
| 1      | `fieldbossoffset.dbss` | 6,644 B (100.0%) | 0 B (0.0%)       |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `627009a63bcd`  |
| 3537   | Layout 2             | `627009a63bcd`  |
| 3483   | Layout 2             | `627009a63bcd`  |
| 3482   | Layout 2             | `627009a63bcd`  |
| 3474   | Layout 2             | `627009a63bcd`  |
| 3473   | Layout 2             | `627009a63bcd`  |
| 3464   | Layout 2             | `627009a63bcd`  |
| 3458   | Layout 2             | `627009a63bcd`  |
| 3454   | Layout 2             | `627009a63bcd`  |
| 3444   | Layout 2             | `627009a63bcd`  |
| 3435   | Layout 2             | `627009a63bcd`  |
| 3426   | Layout 2             | `627009a63bcd`  |
| 3418   | Layout 2             | `627009a63bcd`  |
| 3412   | Layout 2             | `627009a63bcd`  |
| 3402   | Layout 2             | `627009a63bcd`  |
| 3396   | Layout 2             | `627009a63bcd`  |
| 3387   | Layout 2             | `627009a63bcd`  |
| 3381   | Layout 2             | `627009a63bcd`  |
| 3373   | Layout 2             | `627009a63bcd`  |
| 3364   | Layout 2             | `627009a63bcd`  |
| 3356   | Layout 2             | `627009a63bcd`  |
| 3349   | Layout 2             | `627009a63bcd`  |
| 3342   | Layout 2             | `627009a63bcd`  |
| 3335   | Layout 2             | `627009a63bcd`  |
| 3326   | Layout 2             | `627009a63bcd`  |
| 3321   | Layout 2             | `627009a63bcd`  |
| 3314   | Layout 2             | `627009a63bcd`  |
| 3303   | Layout 2             | `627009a63bcd`  |
| 3302   | Layout 2             | `627009a63bcd`  |
| 3293   | Layout 2             | `627009a63bcd`  |
| 3283   | Layout 2             | `627009a63bcd`  |
| 3275   | Layout 2             | `627009a63bcd`  |
| 3267   | Layout 2             | `627009a63bcd`  |
| 3258   | Layout 2             | `627009a63bcd`  |
| 3251   | Layout 2             | `627009a63bcd`  |
| 3242   | Layout 2             | `627009a63bcd`  |
| 3235   | Layout 2             | `627009a63bcd`  |
| 3229   | Layout 2             | `627009a63bcd`  |
| 3212   | Layout 2             | `627009a63bcd`  |
| 3203   | Layout 2             | `627009a63bcd`  |
| 3193   | Layout 2             | `627009a63bcd`  |
| 3186   | Layout 2             | `627009a63bcd`  |
| 3177   | Layout 2             | `627009a63bcd`  |
| 3169   | Layout 2             | `627009a63bcd`  |
| 3158   | Layout 2             | `627009a63bcd`  |
| 3151   | Layout 2             | `627009a63bcd`  |
| 3144   | Layout 2             | `627009a63bcd`  |
| 3133   | Layout 2             | `627009a63bcd`  |
| 3125   | Layout 2             | `627009a63bcd`  |
| 3118   | Layout 2             | `627009a63bcd`  |
| 3111   | Layout 2             | `627009a63bcd`  |
| 3103   | Layout 2             | `627009a63bcd`  |
| 3095   | Layout 2             | `627009a63bcd`  |
| 3086   | Layout 2             | `627009a63bcd`  |
| 3072   | Layout 2             | `627009a63bcd`  |
| 3062   | Layout 2             | `627009a63bcd`  |
| 3052   | Layout 2             | `627009a63bcd`  |
| 3045   | Layout 2             | `627009a63bcd`  |
| 3037   | Layout 2             | `627009a63bcd`  |
| 3030   | Layout 2             | `627009a63bcd`  |
| 3021   | Layout 2             | `627009a63bcd`  |
| 3012   | Layout 2             | `627009a63bcd`  |
| 3002   | Layout 2             | `627009a63bcd`  |
| 2995   | Layout 2             | `627009a63bcd`  |
| 2987   | Layout 2             | `627009a63bcd`  |
| 2978   | Layout 2             | `627009a63bcd`  |
| 2970   | Layout 2             | `627009a63bcd`  |
| 2959   | Layout 2             | `627009a63bcd`  |
| 2951   | Layout 2             | `627009a63bcd`  |
| 2942   | Layout 2             | `627009a63bcd`  |
| 2935   | Layout 2             | `627009a63bcd`  |
| 2932   | Layout 2             | `627009a63bcd`  |
| 2923   | Layout 2             | `627009a63bcd`  |
| 2919   | Layout 2             | `627009a63bcd`  |
| 2907   | Layout 2             | `627009a63bcd`  |
| 2900   | Layout 2             | `627009a63bcd`  |
| 2891   | Layout 2             | `627009a63bcd`  |
| 2882   | Layout 2             | `627009a63bcd`  |
| 2872   | Layout 2             | `627009a63bcd`  |
| 2863   | Layout 2             | `627009a63bcd`  |
| 2855   | Layout 2             | `627009a63bcd`  |
| 2849   | Layout 2             | `627009a63bcd`  |
| 2844   | Layout 2             | `627009a63bcd`  |
| 2834   | Layout 2             | `627009a63bcd`  |
| 2825   | Layout 2             | `627009a63bcd`  |
| 2819   | Layout 2             | `627009a63bcd`  |
| 2811   | Layout 2             | `627009a63bcd`  |
| 2803   | Layout 2             | `627009a63bcd`  |
| 2794   | Layout 2             | `627009a63bcd`  |
| 2783   | Layout 2             | `627009a63bcd`  |
| 2774   | Layout 2             | `627009a63bcd`  |
| 2765   | Layout 2             | `627009a63bcd`  |
| 2756   | Layout 2             | `627009a63bcd`  |
| 2750   | Layout 2             | `627009a63bcd`  |
| 2743   | Layout 2             | `627009a63bcd`  |
| 2736   | Layout 2             | `627009a63bcd`  |
| 2726   | Layout 2             | `627009a63bcd`  |
| 2717   | Layout 1             | `627009a63bcd`  |
| 2709   | Layout 1             | `627009a63bcd`  |
| 2703   | Layout 1             | `627009a63bcd`  |
| 2695   | Layout 1             | `627009a63bcd`  |
| 2684   | Layout 1             | `627009a63bcd`  |
| 2672   | Layout 1             | `627009a63bcd`  |
| 2665   | Layout 1             | `627009a63bcd`  |
| 2657   | Layout 1             | `627009a63bcd`  |
| 2649   | Layout 1             | `627009a63bcd`  |
| 2644   | Layout 1             | `627009a63bcd`  |
| 2637   | Layout 1             | `627009a63bcd`  |
| 2629   | Layout 1             | `627009a63bcd`  |
| 2619   | Layout 1             | `627009a63bcd`  |
| 2612   | Layout 1             | `627009a63bcd`  |
| 2606   | Layout 1             | `627009a63bcd`  |
| 2602   | Layout 1             | `627009a63bcd`  |
| 2601   | Layout 1             | `627009a63bcd`  |
| 2592   | Layout 1             | `627009a63bcd`  |
| 2583   | Layout 1             | `627009a63bcd`  |
| 2575   | Layout 1             | `627009a63bcd`  |
| 2567   | Layout 1             | `627009a63bcd`  |
| 2560   | Layout 1             | `627009a63bcd`  |
| 2553   | Layout 1             | `627009a63bcd`  |
| 2545   | Layout 1             | `627009a63bcd`  |
| 2538   | Layout 1             | `627009a63bcd`  |
| 2529   | Layout 1             | `627009a63bcd`  |
| 2519   | Layout 1             | `627009a63bcd`  |
| 2513   | Layout 1             | `627009a63bcd`  |
| 2510   | Layout 1             | `627009a63bcd`  |
| 2507   | Layout 1             | `627009a63bcd`  |
| 2503   | Layout 1             | `627009a63bcd`  |
| 2498   | Layout 1             | `627009a63bcd`  |
| 2492   | Layout 1             | `627009a63bcd`  |
| 2487   | Layout 1             | `627009a63bcd`  |
| 2480   | Layout 1             | `627009a63bcd`  |
| 2474   | Layout 1             | `627009a63bcd`  |
| 2468   | Layout 1             | `627009a63bcd`  |
| 2460   | Layout 1             | `627009a63bcd`  |
| 2453   | Layout 1             | `627009a63bcd`  |
| 2444   | Layout 1             | `627009a63bcd`  |
| 2438   | Layout 1             | `627009a63bcd`  |
| 2434   | Layout 1             | `627009a63bcd`  |
| 2429   | Layout 1             | `627009a63bcd`  |
| 2421   | Layout 1             | `627009a63bcd`  |
| 2414   | Layout 1             | `627009a63bcd`  |
| 2407   | Layout 1             | `627009a63bcd`  |
| 2401   | Layout 1             | `627009a63bcd`  |
| 2397   | Layout 1             | `627009a63bcd`  |
| 2393   | Layout 1             | `627009a63bcd`  |
| 2384   | Layout 1             | `627009a63bcd`  |
| 2378   | Layout 1             | `627009a63bcd`  |
| 2372   | Layout 1             | `627009a63bcd`  |
| 2358   | Layout 1             | `627009a63bcd`  |
| 2352   | Layout 1             | `627009a63bcd`  |
| 2347   | Layout 1             | `627009a63bcd`  |
| 2343   | Layout 1             | `627009a63bcd`  |
| 2335   | Layout 1             | `627009a63bcd`  |
| 2327   | Layout 1             | `627009a63bcd`  |
| 2324   | Layout 1             | `627009a63bcd`  |
| 2319   | Layout 1             | `627009a63bcd`  |
| 2313   | Layout 1             | `627009a63bcd`  |
| 2308   | Layout 1             | `627009a63bcd`  |
| 2302   | Layout 1             | `627009a63bcd`  |
| 2295   | Layout 1             | `627009a63bcd`  |
| 2290   | Layout 1             | `627009a63bcd`  |
| 2284   | Layout 1             | `627009a63bcd`  |
| 2276   | Layout 1             | `627009a63bcd`  |
| 2269   | Layout 1             | `627009a63bcd`  |
| 2259   | Layout 1             | `627009a63bcd`  |
| 2250   | Layout 1             | `627009a63bcd`  |
| 2243   | Layout 1             | `627009a63bcd`  |
| 2235   | Layout 1             | `627009a63bcd`  |
| 2229   | Layout 1             | `627009a63bcd`  |
| 2224   | Layout 1             | `627009a63bcd`  |
| 2218   | Layout 1             | `627009a63bcd`  |
| 2215   | Layout 1             | `627009a63bcd`  |
| 2207   | Layout 1             | `627009a63bcd`  |
| 2203   | Layout 1             | `627009a63bcd`  |
| 2196   | Layout 1             | `627009a63bcd`  |
| 2192   | Layout 1             | `627009a63bcd`  |
| 2189   | Layout 1             | `627009a63bcd`  |
| 2183   | Layout 1             | `627009a63bcd`  |
| 2179   | Layout 1             | `627009a63bcd`  |
| 2171   | Layout 1             | `627009a63bcd`  |
| 2163   | Layout 1             | `627009a63bcd`  |
| 2156   | Layout 1             | `627009a63bcd`  |
| 2151   | Layout 1             | `627009a63bcd`  |
| 2147   | Layout 1             | `627009a63bcd`  |
| 2142   | Layout 1             | `627009a63bcd`  |
| 2138   | Layout 1             | `627009a63bcd`  |
| 2134   | Layout 1             | `627009a63bcd`  |
| 2130   | Layout 1             | `627009a63bcd`  |
| 2122   | Layout 1             | `627009a63bcd`  |
| 2107   | Layout 1             | `627009a63bcd`  |
| 2098   | Layout 1             | `627009a63bcd`  |
| 2089   | Layout 1             | `627009a63bcd`  |
| 2081   | Layout 1             | `627009a63bcd`  |
| 2073   | Layout 1             | `627009a63bcd`  |
| 2067   | Layout 1             | `627009a63bcd`  |
| 2063   | Layout 1             | `627009a63bcd`  |
| 2059   | Layout 1             | `627009a63bcd`  |
| 2052   | Layout 1             | `627009a63bcd`  |
| 2044   | Layout 1             | `627009a63bcd`  |
| 2039   | Layout 1             | `627009a63bcd`  |
| 2032   | Layout 1             | `627009a63bcd`  |
| 2025   | Layout 1             | `627009a63bcd`  |
| 2011   | Layout 1             | `627009a63bcd`  |
| 2005   | Layout 1             | `627009a63bcd`  |
| 2000   | Layout 1             | `627009a63bcd`  |
| 1996   | Layout 1             | `627009a63bcd`  |
| 1991   | Layout 1             | `627009a63bcd`  |
| 1985   | Layout 1             | `627009a63bcd`  |
| 1980   | Layout 1             | `627009a63bcd`  |
| 1969   | Layout 1             | `627009a63bcd`  |
| 1964   | Layout 1             | `627009a63bcd`  |
| 1958   | Layout 1             | `627009a63bcd`  |
| 1950   | Layout 1             | `627009a63bcd`  |
| 1945   | Layout 1             | `627009a63bcd`  |
| 1937   | Layout 1             | `627009a63bcd`  |
| 1933   | Layout 1             | `627009a63bcd`  |
| 1927   | Layout 1             | `627009a63bcd`  |
| 1921   | Layout 1             | `627009a63bcd`  |
| 1914   | Layout 1             | `627009a63bcd`  |
| 1908   | Layout 1             | `627009a63bcd`  |
| 1897   | Layout 1             | `627009a63bcd`  |
| 1892   | Layout 1             | `627009a63bcd`  |
| 1886   | Layout 1             | `627009a63bcd`  |
| 1881   | Layout 1             | `627009a63bcd`  |
| 1871   | Layout 1             | `627009a63bcd`  |
| 1866   | Layout 1             | `627009a63bcd`  |
| 1862   | Layout 1             | `627009a63bcd`  |
| 1854   | Layout 1             | `627009a63bcd`  |
| 1846   | Layout 1             | `627009a63bcd`  |
| 1838   | Layout 1             | `627009a63bcd`  |
| 1832   | Layout 1             | `627009a63bcd`  |
| 1826   | Layout 1             | `627009a63bcd`  |
| 1822   | Layout 1             | `627009a63bcd`  |
| 1818   | Layout 1             | `627009a63bcd`  |
| 1804   | Layout 1             | `627009a63bcd`  |
| 1794   | Layout 1             | `627009a63bcd`  |
| 1790   | Layout 1             | `627009a63bcd`  |
| 1784   | Layout 1             | `627009a63bcd`  |
| 1774   | Layout 1             | `627009a63bcd`  |
| 1771   | Layout 1             | `627009a63bcd`  |
| 1762   | Layout 1             | `627009a63bcd`  |
| 1759   | Layout 1             | `627009a63bcd`  |
| 1754   | Layout 1             | `627009a63bcd`  |
| 1749   | Layout 1             | `627009a63bcd`  |
| 1743   | Layout 1             | `627009a63bcd`  |
| 1737   | Layout 1             | `627009a63bcd`  |
| 1731   | Layout 1             | `627009a63bcd`  |
| 1725   | Layout 1             | `627009a63bcd`  |
| 1717   | Layout 1             | `627009a63bcd`  |
| 1710   | Layout 1             | `627009a63bcd`  |
| 1704   | Layout 1             | `627009a63bcd`  |
| 1698   | Layout 1             | `627009a63bcd`  |
| 1690   | Layout 1             | `627009a63bcd`  |
| 1685   | Layout 1             | `627009a63bcd`  |
| 1680   | Layout 1             | `627009a63bcd`  |
| 1674   | Layout 1             | `627009a63bcd`  |
| 1668   | Layout 1             | `627009a63bcd`  |
| 1659   | Layout 1             | `627009a63bcd`  |
| 1649   | Layout 1             | `627009a63bcd`  |
| 1642   | Layout 1             | `627009a63bcd`  |
| 1636   | Layout 1             | `627009a63bcd`  |
| 1628   | No documented layout | `627009a63bcd`  |
| 1622   | No documented layout | `627009a63bcd`  |
| 1614   | No documented layout | `627009a63bcd`  |
| 1608   | No documented layout | `627009a63bcd`  |
| 1602   | No documented layout | `627009a63bcd`  |
| 1598   | No documented layout | `627009a63bcd`  |
| 1594   | No documented layout | `627009a63bcd`  |
| 1590   | No documented layout | `627009a63bcd`  |
| 1587   | No documented layout | `627009a63bcd`  |
| 1584   | No documented layout | `627009a63bcd`  |
| 1579   | No documented layout | `627009a63bcd`  |
| 1572   | No documented layout | `627009a63bcd`  |
| 1565   | No documented layout | `627009a63bcd`  |
| 1559   | No documented layout | `627009a63bcd`  |
| 1554   | No documented layout | `627009a63bcd`  |
| 1547   | No documented layout | `627009a63bcd`  |
| 1537   | No documented layout | `627009a63bcd`  |
| 1529   | No documented layout | `627009a63bcd`  |
| 1524   | No documented layout | `627009a63bcd`  |
| 1519   | No documented layout | `627009a63bcd`  |
| 1509   | No documented layout | `627009a63bcd`  |
| 1506   | No documented layout | `627009a63bcd`  |
| 1504   | No documented layout | `627009a63bcd`  |
| 1500   | No documented layout | `627009a63bcd`  |
| 1493   | No documented layout | `627009a63bcd`  |
| 1489   | No documented layout | `627009a63bcd`  |
| 1485   | No documented layout | `627009a63bcd`  |
| 1481   | No documented layout | `627009a63bcd`  |
| 1474   | No documented layout | `627009a63bcd`  |
| 1466   | No documented layout | `627009a63bcd`  |
| 1462   | No documented layout | `627009a63bcd`  |
| 1459   | No documented layout | `627009a63bcd`  |
| 1453   | No documented layout | `627009a63bcd`  |
| 1450   | No documented layout | `627009a63bcd`  |
| 1445   | No documented layout | `627009a63bcd`  |
| 1439   | No documented layout | `627009a63bcd`  |
| 1433   | No documented layout | `627009a63bcd`  |
| 1430   | No documented layout | `627009a63bcd`  |
| 1426   | No documented layout | `627009a63bcd`  |
| 1421   | No documented layout | `627009a63bcd`  |
| 1417   | No documented layout | `627009a63bcd`  |
| 1416   | No documented layout | `627009a63bcd`  |
| 1409   | No documented layout | `627009a63bcd`  |
| 1405   | No documented layout | `627009a63bcd`  |
| 1401   | No documented layout | `627009a63bcd`  |
| 1396   | No documented layout | `627009a63bcd`  |
| 1391   | No documented layout | `627009a63bcd`  |
| 1390   | No documented layout | `627009a63bcd`  |
| 1386   | No documented layout | `627009a63bcd`  |
| 1381   | No documented layout | `627009a63bcd`  |
| 1379   | No documented layout | `627009a63bcd`  |
| 1372   | No documented layout | `627009a63bcd`  |
| 1366   | No documented layout | `627009a63bcd`  |
| 1364   | No documented layout | `627009a63bcd`  |
| 1363   | No documented layout | `627009a63bcd`  |
| 1360   | No documented layout | `627009a63bcd`  |
| 1358   | No documented layout | `627009a63bcd`  |
| 1355   | No documented layout | `627009a63bcd`  |
| 1351   | No documented layout | `627009a63bcd`  |
| 1348   | No documented layout | `627009a63bcd`  |
| 1346   | No documented layout | `627009a63bcd`  |
| 1341   | No documented layout | `627009a63bcd`  |
| 1340   | No documented layout | `627009a63bcd`  |
| 1338   | No documented layout | `627009a63bcd`  |
| 1335   | No documented layout | `627009a63bcd`  |
| 1333   | No documented layout | `627009a63bcd`  |
| 1329   | No documented layout | `627009a63bcd`  |
| 1327   | No documented layout | `627009a63bcd`  |
| 1324   | No documented layout | `627009a63bcd`  |
| 1321   | No documented layout | `627009a63bcd`  |
| 1319   | No documented layout | `627009a63bcd`  |
| 1318   | No documented layout | `627009a63bcd`  |
| 1316   | No documented layout | `627009a63bcd`  |
| 1313   | No documented layout | `627009a63bcd`  |
| 1311   | No documented layout | `627009a63bcd`  |
| 1309   | No documented layout | `627009a63bcd`  |
| 1304   | No documented layout | `627009a63bcd`  |
| 1292   | No documented layout | `627009a63bcd`  |
| 1286   | No documented layout | `627009a63bcd`  |
| 1280   | No documented layout | `627009a63bcd`  |
| 1276   | No documented layout | `627009a63bcd`  |
| 1267   | No file              | `627009a63bcd`  |
| 1261   | No file              | `627009a63bcd`  |
| 1256   | No file              | `627009a63bcd`  |
| 1250   | No file              | `627009a63bcd`  |
| 1246   | No file              | `627009a63bcd`  |
| 1239   | No file              | `627009a63bcd`  |
| 1230   | No file              | `627009a63bcd`  |
| 1226   | No file              | `627009a63bcd`  |
| 1220   | No file              | `627009a63bcd`  |
| 1217   | No file              | `627009a63bcd`  |
| 1211   | No file              | `627009a63bcd`  |
| 1210   | No file              | `627009a63bcd`  |
| 1208   | No file              | `627009a63bcd`  |
| 1203   | No file              | `627009a63bcd`  |
| 1197   | No file              | `627009a63bcd`  |
| 1194   | No file              | `627009a63bcd`  |
| 1192   | No file              | `627009a63bcd`  |
| 1187   | No file              | `627009a63bcd`  |
| 1183   | No file              | `627009a63bcd`  |
| 1177   | No file              | `627009a63bcd`  |
| 1173   | No file              | `627009a63bcd`  |
| 1167   | No file              | `627009a63bcd`  |
| 1164   | No file              | `627009a63bcd`  |
| 1156   | No file              | `627009a63bcd`  |
| 1149   | No file              | `627009a63bcd`  |
| 1144   | No file              | `627009a63bcd`  |
| 1137   | No file              | `627009a63bcd`  |
| 1132   | No file              | `627009a63bcd`  |
| 1127   | No file              | `627009a63bcd`  |
| 1122   | No file              | `627009a63bcd`  |
| 1118   | No file              | `627009a63bcd`  |
| 1114   | No file              | `627009a63bcd`  |
| 1109   | No file              | `627009a63bcd`  |
| 1102   | No file              | `627009a63bcd`  |
| 1096   | No file              | `627009a63bcd`  |
| 1088   | No file              | `627009a63bcd`  |
| 1081   | No file              | `627009a63bcd`  |
| 1076   | No file              | `627009a63bcd`  |
| 1069   | No file              | `627009a63bcd`  |
| 1064   | No file              | `627009a63bcd`  |
| 1058   | No file              | `627009a63bcd`  |
| 1051   | No file              | `627009a63bcd`  |
| 1044   | No file              | `627009a63bcd`  |
| 1036   | No file              | `627009a63bcd`  |
| 1026   | No file              | `627009a63bcd`  |
| 1016   | No file              | `627009a63bcd`  |
| 1009   | No file              | `627009a63bcd`  |
| 1005   | No file              | `627009a63bcd`  |
| 1000   | No file              | `627009a63bcd`  |
| 998    | No file              | `627009a63bcd`  |
| 990    | No file              | `627009a63bcd`  |
| 979    | No file              | `627009a63bcd`  |
| 972    | No file              | `627009a63bcd`  |
| 963    | No file              | `627009a63bcd`  |
| 955    | No file              | `627009a63bcd`  |
| 946    | No file              | `627009a63bcd`  |
| 938    | No file              | `627009a63bcd`  |
| 927    | No file              | `627009a63bcd`  |
| 911    | No file              | `627009a63bcd`  |
| 904    | No file              | `627009a63bcd`  |
| 899    | No file              | `627009a63bcd`  |
| 894    | No file              | `627009a63bcd`  |
| 885    | No file              | `627009a63bcd`  |
| 879    | No file              | `627009a63bcd`  |
| 872    | No file              | `627009a63bcd`  |
| 864    | No file              | `627009a63bcd`  |
| 855    | No file              | `627009a63bcd`  |
| 853    | No file              | `627009a63bcd`  |
| 845    | No file              | `627009a63bcd`  |
| 837    | No file              | `627009a63bcd`  |
| 829    | No file              | `627009a63bcd`  |
| 822    | No file              | `627009a63bcd`  |
| 814    | No file              | `627009a63bcd`  |
| 805    | No file              | `627009a63bcd`  |
| 794    | No file              | `627009a63bcd`  |
| 787    | No file              | `627009a63bcd`  |
| 780    | No file              | `627009a63bcd`  |
| 771    | No file              | `627009a63bcd`  |
| 760    | No file              | `627009a63bcd`  |
| 748    | No file              | `627009a63bcd`  |
| 741    | No file              | `627009a63bcd`  |
| 736    | No file              | `627009a63bcd`  |
| 731    | No file              | `627009a63bcd`  |
| 723    | No file              | `627009a63bcd`  |
| 711    | No file              | `627009a63bcd`  |
| 707    | No file              | `627009a63bcd`  |
| 697    | No file              | `627009a63bcd`  |
| 689    | No file              | `627009a63bcd`  |
| 683    | No file              | `627009a63bcd`  |
| 678    | No file              | `627009a63bcd`  |
| 670    | No file              | `627009a63bcd`  |
| 661    | No file              | `627009a63bcd`  |
| 656    | No file              | `627009a63bcd`  |
| 652    | No file              | `627009a63bcd`  |
| 643    | No file              | `627009a63bcd`  |
| 637    | No file              | `627009a63bcd`  |
| 630    | No file              | `627009a63bcd`  |
| 627    | No file              | `627009a63bcd`  |
| 621    | No file              | `627009a63bcd`  |
| 617    | No file              | `627009a63bcd`  |
| 615    | No file              | `627009a63bcd`  |
| 606    | No file              | `627009a63bcd`  |
| 599    | No file              | `627009a63bcd`  |
| 592    | No file              | `627009a63bcd`  |
| 586    | No file              | `627009a63bcd`  |
| 577    | No file              | `627009a63bcd`  |
| 569    | No file              | `627009a63bcd`  |
| 561    | No file              | `627009a63bcd`  |
| 554    | No file              | `627009a63bcd`  |
| 542    | No file              | `627009a63bcd`  |
| 532    | No file              | `627009a63bcd`  |
| 531    | No file              | `627009a63bcd`  |
| 526    | No file              | `627009a63bcd`  |
| 521    | No file              | `627009a63bcd`  |
| 517    | No file              | `627009a63bcd`  |
| 510    | No file              | `627009a63bcd`  |
| 508    | No file              | `627009a63bcd`  |
| 504    | No file              | `627009a63bcd`  |
| 497    | No file              | `627009a63bcd`  |
| 491    | No file              | `627009a63bcd`  |
| 485    | No file              | `627009a63bcd`  |
| 478    | No file              | `627009a63bcd`  |
| 472    | No file              | `627009a63bcd`  |
| 466    | No file              | `627009a63bcd`  |
| 457    | No file              | `627009a63bcd`  |
| 452    | No file              | `627009a63bcd`  |
| 449    | No file              | `627009a63bcd`  |
| 435    | No file              | `627009a63bcd`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the rows in file order and does not need
`fieldbossoffset.dbss` (see below). Names and titles come from LOC type 6,
else the Korean `characterstatic.dbss` ones (`_common/character.py`).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `key` and `character_id`, which are character keys, to u32.
The index key grew with them. The hex in an `unknown_<hex>` name is the offset
in Layout 2.

### File Layout

No `PABR` magic and no string table. A row count, then 37-byte rows; the
file ends after the last row.

| Offset  | Type           | Field     | Notes                    |
| ------- | -------------- | --------- | ------------------------ |
| `+0x00` | u32            | row_count | `694` on client 3464     |
| `+0x04` | Row[row_count] | rows      | See Row                  |

### Row (37 bytes)

| Offset  | Type      | Field        | Notes                                              |
| ------- | --------- | ------------ | -------------------------------------------------- |
| `+0x00` | u32       | key          | Row key; equals `character_id` on every row        |
| `+0x04` | u8        | unknown_02   | `1` on every row                                   |
| `+0x05` | u32       | character_id | `characterstatic.dbss` character ID, LOC type 6    |
| `+0x09` | bytes[12] | unknown_05   | Zero on every row                                  |
| `+0x15` | u8        | unknown_11   | `1` on every row                                   |
| `+0x16` | bytes[15] | unknown_12   | Zero on every row                                  |

The `u8, character_id, u16` head has the shape of the block after the
scripts in a `characterstatic.dbss` record (`unknown_p`, `character_id`,
`unknown_p3`), but the values differ: none of the 694 characters has
`unknown_p` set to `1` there.

### `fieldbossoffset.dbss`

A u32 row count (equal to the main file's), then 12-byte rows
(`parse_bare_offset_rows()`).

| Offset  | Type                 | Field     | Notes                              |
| ------- | -------------------- | --------- | ---------------------------------- |
| `+0x00` | u32                  | row_count | Equals the main file's `row_count` |
| `+0x04` | Index Row[row_count] | rows      | See Index Row                      |

Every index row points at the main row with the same key. The index rows are
not in the main file's order (the first one points at main row 0, the second
at main row 596).

### Index Row (12 bytes)

| Offset  | Type | Field        | Notes                                                      |
| ------- | ---- | ------------ | ---------------------------------------------------------- |
| `+0x00` | u32  | character_id | Row key, the main row's `key`                              |
| `+0x04` | u32  | offset       | Start of the row in `fieldboss.dbss` plus 4, at `unknown_02` |
| `+0x08` | u32  | size         | Always `33`, the row size minus the 4-byte `key`           |

## Layout 2

The keys are u16, so a row is 33 bytes. An index row's `offset` points 2 bytes
into its row, and its `size` is `31`.

### Row (33 bytes)

| Offset  | Type      | Field        | Notes                                              |
| ------- | --------- | ------------ | -------------------------------------------------- |
| `+0x00` | u16       | key | |
| `+0x02` | u8        | unknown_02 | |
| `+0x03` | u16       | character_id | |
| `+0x05` | bytes[12] | unknown_05 | |
| `+0x11` | u8        | unknown_11 | |
| `+0x12` | bytes[15] | unknown_12 | |

### Index Row (10 bytes)

| Offset  | Type | Field        | Notes                                                      |
| ------- | ---- | ------------ | ---------------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Layout 1

On client 1784 the zero run at the end of the row is 13 bytes where Layout 2
has 15, so the row is 31 bytes and the index `size` is `29`. Only the Row
differs from Layout 2.

### Row (31 bytes)

| Offset  | Type      | Field        | Notes                          |
| ------- | --------- | ------------ | ------------------------------ |
| `+0x00` | u16       | key          |                                |
| `+0x02` | u8        | unknown_02   | `1` on every row (client 1784) |
| `+0x03` | u16       | character_id |                                |
| `+0x05` | bytes[12] | unknown_05   | Zero on every row (client 1784) |
| `+0x11` | u8        | unknown_11   | `1` on every row (client 1784) |
| `+0x12` | bytes[13] | unknown_12   | Zero on every row (client 1784) |

## Notes

- The client Lua never names this file. Its only field boss reference is the
  chat notice type `CppEnums.EChatNoticeType.FieldBoss = 13`
  (`global_define_cpp_enum`), which `noticealert` turns into a
  `__eNakMessage_FieldBoss` message.
- The list is not what the Boss Info window shows. That window
  (`panel_worldmap_bosslist_all`) reads each boss through
  `ToClient_getBossStaticStatus(index)` (character key, textures, position,
  next spawn time, reward items), which matches the records of
  [`bossinfostaicstatusmanager.bss`](../bss/bossinfostaicstatusmanager_bss.md), not
  this file. The five bosses of its
  Field tab (23069 Dastard Bheg, 23061 Red Nose, 23056 Dim Tree Spirit,
  23055 Giant Mudster, 23144 Katzvariak) are all on this list, but so are
  689 other characters, and 23809 Mirumok Destroyer Offin from the Boss
  Info file is not.
- The list is not every boss: `characterstatic.dbss` has 1,877 characters
  with `boss` in the model path on client 3464, and 319 of them are here.
  375 of the 694 rows have no `boss` in the model path, among them event
  monsters such as `29862` Mischievous Jack.

## Open Questions

### What the List Selects

The client code that reads the file is not in Lua, so it is not known what
being on the list does: a boss HP bar, the field boss chat notice, loot or
contribution rules, or something else. The GM summons and the Military Supply
Wagon rule out "named world and field bosses" as the whole answer, and the
Boss Info window's Field tab comes from another file (see Notes).

### unknown_02 and unknown_11

Both bytes are `1` on every row, so the data cannot tell flags from
constants. A future client with a `0` in either would show which.
