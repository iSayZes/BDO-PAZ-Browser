# `base_dialog.dbss` Format

## Purpose

Stores a short base record for every NPC dialog in `detail_dialog.dbss`: the Korean display name the dialog shows for the character, and a list of short Korean lines. The lines are ambient chatter that the client shows in a speech bubble over the NPC's head (a pilgrim saying `아이고. 배야.` ("Ouch, my stomach.")).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes     | Records            | Row bytes                |
| ------ | -------------- | ------------------------ | --------- | ------------------ | ------------------------ |
| 2      | 3561 and later | `base_dialog.dbss`       | 2,326,310 | 60,028 Base Record | 25 to 523, 39 on average |
| 2      | 3561 and later | `base_dialogoffset.dbss` | 960,468   | 60,028 Index Row   | 16                       |
| 1      | 1504 to 3537   | `base_dialog.dbss`       | 2,085,871 | 60,017 Base Record | 21 to 519, 35 on average |
| 1      | 1504 to 3537   | `base_dialogoffset.dbss` | 720,224   | 60,017 Index Row   | 12                       |

| Layout | File                     | Known               | Unknown           |
| ------ | ------------------------ | ------------------- | ----------------- |
| 2      | `base_dialog.dbss`       | 2,026,170 B (87.1%) | 300,140 B (12.9%) |
| 2      | `base_dialogoffset.dbss` | 960,468 B (100.0%)  | 0 B (0.0%)        |
| 1      | `base_dialog.dbss`       | 1,785,786 B (85.6%) | 300,085 B (14.4%) |
| 1      | `base_dialogoffset.dbss` | 720,224 B (100.0%)  | 0 B (0.0%)        |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `55b501e821ba`  |
| 3537   | Layout 1             | `55b501e821ba`  |
| 3483   | Layout 1             | `55b501e821ba`  |
| 3482   | Layout 1             | `55b501e821ba`  |
| 3474   | Layout 1             | `55b501e821ba`  |
| 3473   | Layout 1             | `55b501e821ba`  |
| 3464   | Layout 1             | `55b501e821ba`  |
| 3458   | Layout 1             | `55b501e821ba`  |
| 3454   | Layout 1             | `55b501e821ba`  |
| 3444   | Layout 1             | `55b501e821ba`  |
| 3435   | Layout 1             | `55b501e821ba`  |
| 3426   | Layout 1             | `55b501e821ba`  |
| 3418   | Layout 1             | `55b501e821ba`  |
| 3412   | Layout 1             | `55b501e821ba`  |
| 3402   | Layout 1             | `55b501e821ba`  |
| 3396   | Layout 1             | `55b501e821ba`  |
| 3387   | Layout 1             | `55b501e821ba`  |
| 3381   | Layout 1             | `55b501e821ba`  |
| 3373   | Layout 1             | `55b501e821ba`  |
| 3364   | Layout 1             | `55b501e821ba`  |
| 3356   | Layout 1             | `55b501e821ba`  |
| 3349   | Layout 1             | `55b501e821ba`  |
| 3342   | Layout 1             | `55b501e821ba`  |
| 3335   | Layout 1             | `55b501e821ba`  |
| 3326   | Layout 1             | `55b501e821ba`  |
| 3321   | Layout 1             | `55b501e821ba`  |
| 3314   | Layout 1             | `55b501e821ba`  |
| 3303   | Layout 1             | `55b501e821ba`  |
| 3302   | Layout 1             | `55b501e821ba`  |
| 3293   | Layout 1             | `55b501e821ba`  |
| 3283   | Layout 1             | `55b501e821ba`  |
| 3275   | Layout 1             | `55b501e821ba`  |
| 3267   | Layout 1             | `55b501e821ba`  |
| 3258   | Layout 1             | `55b501e821ba`  |
| 3251   | Layout 1             | `55b501e821ba`  |
| 3242   | Layout 1             | `55b501e821ba`  |
| 3235   | Layout 1             | `55b501e821ba`  |
| 3229   | Layout 1             | `55b501e821ba`  |
| 3212   | Layout 1             | `55b501e821ba`  |
| 3203   | Layout 1             | `55b501e821ba`  |
| 3193   | Layout 1             | `55b501e821ba`  |
| 3186   | Layout 1             | `55b501e821ba`  |
| 3177   | Layout 1             | `55b501e821ba`  |
| 3169   | Layout 1             | `55b501e821ba`  |
| 3158   | Layout 1             | `55b501e821ba`  |
| 3151   | Layout 1             | `55b501e821ba`  |
| 3144   | Layout 1             | `55b501e821ba`  |
| 3133   | Layout 1             | `55b501e821ba`  |
| 3125   | Layout 1             | `55b501e821ba`  |
| 3118   | Layout 1             | `55b501e821ba`  |
| 3111   | Layout 1             | `55b501e821ba`  |
| 3103   | Layout 1             | `55b501e821ba`  |
| 3095   | Layout 1             | `55b501e821ba`  |
| 3086   | Layout 1             | `55b501e821ba`  |
| 3072   | Layout 1             | `55b501e821ba`  |
| 3062   | Layout 1             | `55b501e821ba`  |
| 3052   | Layout 1             | `55b501e821ba`  |
| 3045   | Layout 1             | `55b501e821ba`  |
| 3037   | Layout 1             | `55b501e821ba`  |
| 3030   | Layout 1             | `55b501e821ba`  |
| 3021   | Layout 1             | `55b501e821ba`  |
| 3012   | Layout 1             | `55b501e821ba`  |
| 3002   | Layout 1             | `55b501e821ba`  |
| 2995   | Layout 1             | `55b501e821ba`  |
| 2987   | Layout 1             | `55b501e821ba`  |
| 2978   | Layout 1             | `55b501e821ba`  |
| 2970   | Layout 1             | `55b501e821ba`  |
| 2959   | Layout 1             | `55b501e821ba`  |
| 2951   | Layout 1             | `55b501e821ba`  |
| 2942   | Layout 1             | `55b501e821ba`  |
| 2935   | Layout 1             | `55b501e821ba`  |
| 2932   | Layout 1             | `55b501e821ba`  |
| 2923   | Layout 1             | `55b501e821ba`  |
| 2919   | Layout 1             | `55b501e821ba`  |
| 2907   | Layout 1             | `55b501e821ba`  |
| 2900   | Layout 1             | `55b501e821ba`  |
| 2891   | Layout 1             | `55b501e821ba`  |
| 2882   | Layout 1             | `55b501e821ba`  |
| 2872   | Layout 1             | `55b501e821ba`  |
| 2863   | Layout 1             | `55b501e821ba`  |
| 2855   | Layout 1             | `55b501e821ba`  |
| 2849   | Layout 1             | `55b501e821ba`  |
| 2844   | Layout 1             | `55b501e821ba`  |
| 2834   | Layout 1             | `55b501e821ba`  |
| 2825   | Layout 1             | `55b501e821ba`  |
| 2819   | Layout 1             | `55b501e821ba`  |
| 2811   | Layout 1             | `55b501e821ba`  |
| 2803   | Layout 1             | `55b501e821ba`  |
| 2794   | Layout 1             | `55b501e821ba`  |
| 2783   | Layout 1             | `55b501e821ba`  |
| 2774   | Layout 1             | `55b501e821ba`  |
| 2765   | Layout 1             | `55b501e821ba`  |
| 2756   | Layout 1             | `55b501e821ba`  |
| 2750   | Layout 1             | `55b501e821ba`  |
| 2743   | Layout 1             | `55b501e821ba`  |
| 2736   | Layout 1             | `55b501e821ba`  |
| 2726   | Layout 1             | `55b501e821ba`  |
| 2717   | Layout 1             | `55b501e821ba`  |
| 2709   | Layout 1             | `55b501e821ba`  |
| 2703   | Layout 1             | `55b501e821ba`  |
| 2695   | Layout 1             | `55b501e821ba`  |
| 2684   | Layout 1             | `55b501e821ba`  |
| 2672   | Layout 1             | `55b501e821ba`  |
| 2665   | Layout 1             | `55b501e821ba`  |
| 2657   | Layout 1             | `55b501e821ba`  |
| 2649   | Layout 1             | `55b501e821ba`  |
| 2644   | Layout 1             | `55b501e821ba`  |
| 2637   | Layout 1             | `55b501e821ba`  |
| 2629   | Layout 1             | `55b501e821ba`  |
| 2619   | Layout 1             | `55b501e821ba`  |
| 2612   | Layout 1             | `55b501e821ba`  |
| 2606   | Layout 1             | `55b501e821ba`  |
| 2602   | Layout 1             | `55b501e821ba`  |
| 2601   | Layout 1             | `55b501e821ba`  |
| 2592   | Layout 1             | `55b501e821ba`  |
| 2583   | Layout 1             | `55b501e821ba`  |
| 2575   | Layout 1             | `55b501e821ba`  |
| 2567   | Layout 1             | `55b501e821ba`  |
| 2560   | Layout 1             | `55b501e821ba`  |
| 2553   | Layout 1             | `55b501e821ba`  |
| 2545   | Layout 1             | `55b501e821ba`  |
| 2538   | Layout 1             | `55b501e821ba`  |
| 2529   | Layout 1             | `55b501e821ba`  |
| 2519   | Layout 1             | `55b501e821ba`  |
| 2513   | Layout 1             | `55b501e821ba`  |
| 2510   | Layout 1             | `55b501e821ba`  |
| 2507   | Layout 1             | `55b501e821ba`  |
| 2503   | Layout 1             | `55b501e821ba`  |
| 2498   | Layout 1             | `55b501e821ba`  |
| 2492   | Layout 1             | `55b501e821ba`  |
| 2487   | Layout 1             | `55b501e821ba`  |
| 2480   | Layout 1             | `55b501e821ba`  |
| 2474   | Layout 1             | `55b501e821ba`  |
| 2468   | Layout 1             | `55b501e821ba`  |
| 2460   | Layout 1             | `55b501e821ba`  |
| 2453   | Layout 1             | `55b501e821ba`  |
| 2444   | Layout 1             | `55b501e821ba`  |
| 2438   | Layout 1             | `55b501e821ba`  |
| 2434   | Layout 1             | `55b501e821ba`  |
| 2429   | Layout 1             | `55b501e821ba`  |
| 2421   | Layout 1             | `55b501e821ba`  |
| 2414   | Layout 1             | `55b501e821ba`  |
| 2407   | Layout 1             | `55b501e821ba`  |
| 2401   | Layout 1             | `55b501e821ba`  |
| 2397   | Layout 1             | `55b501e821ba`  |
| 2393   | Layout 1             | `55b501e821ba`  |
| 2384   | Layout 1             | `55b501e821ba`  |
| 2378   | Layout 1             | `55b501e821ba`  |
| 2372   | Layout 1             | `55b501e821ba`  |
| 2358   | Layout 1             | `55b501e821ba`  |
| 2352   | Layout 1             | `55b501e821ba`  |
| 2347   | Layout 1             | `55b501e821ba`  |
| 2343   | Layout 1             | `55b501e821ba`  |
| 2335   | Layout 1             | `55b501e821ba`  |
| 2327   | Layout 1             | `55b501e821ba`  |
| 2324   | Layout 1             | `55b501e821ba`  |
| 2319   | Layout 1             | `55b501e821ba`  |
| 2313   | Layout 1             | `55b501e821ba`  |
| 2308   | Layout 1             | `55b501e821ba`  |
| 2302   | Layout 1             | `55b501e821ba`  |
| 2295   | Layout 1             | `55b501e821ba`  |
| 2290   | Layout 1             | `55b501e821ba`  |
| 2284   | Layout 1             | `55b501e821ba`  |
| 2276   | Layout 1             | `55b501e821ba`  |
| 2269   | Layout 1             | `55b501e821ba`  |
| 2259   | Layout 1             | `55b501e821ba`  |
| 2250   | Layout 1             | `55b501e821ba`  |
| 2243   | Layout 1             | `55b501e821ba`  |
| 2235   | Layout 1             | `55b501e821ba`  |
| 2229   | Layout 1             | `55b501e821ba`  |
| 2224   | Layout 1             | `55b501e821ba`  |
| 2218   | Layout 1             | `55b501e821ba`  |
| 2215   | Layout 1             | `55b501e821ba`  |
| 2207   | Layout 1             | `55b501e821ba`  |
| 2203   | Layout 1             | `55b501e821ba`  |
| 2196   | Layout 1             | `55b501e821ba`  |
| 2192   | Layout 1             | `55b501e821ba`  |
| 2189   | Layout 1             | `55b501e821ba`  |
| 2183   | Layout 1             | `55b501e821ba`  |
| 2179   | Layout 1             | `55b501e821ba`  |
| 2171   | Layout 1             | `55b501e821ba`  |
| 2163   | Layout 1             | `55b501e821ba`  |
| 2156   | Layout 1             | `55b501e821ba`  |
| 2151   | Layout 1             | `55b501e821ba`  |
| 2147   | Layout 1             | `55b501e821ba`  |
| 2142   | Layout 1             | `55b501e821ba`  |
| 2138   | Layout 1             | `55b501e821ba`  |
| 2134   | Layout 1             | `55b501e821ba`  |
| 2130   | Layout 1             | `55b501e821ba`  |
| 2122   | Layout 1             | `55b501e821ba`  |
| 2107   | Layout 1             | `55b501e821ba`  |
| 2098   | Layout 1             | `55b501e821ba`  |
| 2089   | Layout 1             | `55b501e821ba`  |
| 2081   | Layout 1             | `55b501e821ba`  |
| 2073   | Layout 1             | `55b501e821ba`  |
| 2067   | Layout 1             | `55b501e821ba`  |
| 2063   | Layout 1             | `55b501e821ba`  |
| 2059   | Layout 1             | `55b501e821ba`  |
| 2052   | Layout 1             | `55b501e821ba`  |
| 2044   | Layout 1             | `55b501e821ba`  |
| 2039   | Layout 1             | `55b501e821ba`  |
| 2032   | Layout 1             | `55b501e821ba`  |
| 2025   | Layout 1             | `55b501e821ba`  |
| 2011   | Layout 1             | `55b501e821ba`  |
| 2005   | Layout 1             | `55b501e821ba`  |
| 2000   | Layout 1             | `55b501e821ba`  |
| 1996   | Layout 1             | `55b501e821ba`  |
| 1991   | Layout 1             | `55b501e821ba`  |
| 1985   | Layout 1             | `55b501e821ba`  |
| 1980   | Layout 1             | `55b501e821ba`  |
| 1969   | Layout 1             | `55b501e821ba`  |
| 1964   | Layout 1             | `55b501e821ba`  |
| 1958   | Layout 1             | `55b501e821ba`  |
| 1950   | Layout 1             | `55b501e821ba`  |
| 1945   | Layout 1             | `55b501e821ba`  |
| 1937   | Layout 1             | `55b501e821ba`  |
| 1933   | Layout 1             | `55b501e821ba`  |
| 1927   | Layout 1             | `55b501e821ba`  |
| 1921   | Layout 1             | `55b501e821ba`  |
| 1914   | Layout 1             | `55b501e821ba`  |
| 1908   | Layout 1             | `55b501e821ba`  |
| 1897   | Layout 1             | `55b501e821ba`  |
| 1892   | Layout 1             | `55b501e821ba`  |
| 1886   | Layout 1             | `55b501e821ba`  |
| 1881   | Layout 1             | `55b501e821ba`  |
| 1871   | Layout 1             | `55b501e821ba`  |
| 1866   | Layout 1             | `55b501e821ba`  |
| 1862   | Layout 1             | `55b501e821ba`  |
| 1854   | Layout 1             | `55b501e821ba`  |
| 1846   | Layout 1             | `55b501e821ba`  |
| 1838   | Layout 1             | `55b501e821ba`  |
| 1832   | Layout 1             | `55b501e821ba`  |
| 1826   | Layout 1             | `55b501e821ba`  |
| 1822   | Layout 1             | `55b501e821ba`  |
| 1818   | Layout 1             | `55b501e821ba`  |
| 1804   | Layout 1             | `55b501e821ba`  |
| 1794   | Layout 1             | `55b501e821ba`  |
| 1790   | Layout 1             | `55b501e821ba`  |
| 1784   | Layout 1             | `55b501e821ba`  |
| 1774   | Layout 1             | `55b501e821ba`  |
| 1771   | Layout 1             | `55b501e821ba`  |
| 1762   | Layout 1             | `55b501e821ba`  |
| 1759   | Layout 1             | `55b501e821ba`  |
| 1754   | Layout 1             | `55b501e821ba`  |
| 1749   | Layout 1             | `55b501e821ba`  |
| 1743   | Layout 1             | `55b501e821ba`  |
| 1737   | Layout 1             | `55b501e821ba`  |
| 1731   | Layout 1             | `55b501e821ba`  |
| 1725   | Layout 1             | `55b501e821ba`  |
| 1717   | Layout 1             | `55b501e821ba`  |
| 1710   | Layout 1             | `55b501e821ba`  |
| 1704   | Layout 1             | `55b501e821ba`  |
| 1698   | Layout 1             | `55b501e821ba`  |
| 1690   | Layout 1             | `55b501e821ba`  |
| 1685   | Layout 1             | `55b501e821ba`  |
| 1680   | Layout 1             | `55b501e821ba`  |
| 1674   | Layout 1             | `55b501e821ba`  |
| 1668   | Layout 1             | `55b501e821ba`  |
| 1659   | Layout 1             | `55b501e821ba`  |
| 1649   | Layout 1             | `55b501e821ba`  |
| 1642   | Layout 1             | `55b501e821ba`  |
| 1636   | Layout 1             | `55b501e821ba`  |
| 1628   | Layout 1             | `55b501e821ba`  |
| 1622   | Layout 1             | `55b501e821ba`  |
| 1614   | Layout 1             | `55b501e821ba`  |
| 1608   | Layout 1             | `55b501e821ba`  |
| 1602   | Layout 1             | `55b501e821ba`  |
| 1598   | Layout 1             | `55b501e821ba`  |
| 1594   | Layout 1             | `55b501e821ba`  |
| 1590   | Layout 1             | `55b501e821ba`  |
| 1587   | Layout 1             | `55b501e821ba`  |
| 1584   | Layout 1             | `55b501e821ba`  |
| 1579   | Layout 1             | `55b501e821ba`  |
| 1572   | Layout 1             | `55b501e821ba`  |
| 1565   | Layout 1             | `55b501e821ba`  |
| 1559   | Layout 1             | `55b501e821ba`  |
| 1554   | Layout 1             | `55b501e821ba`  |
| 1547   | Layout 1             | `55b501e821ba`  |
| 1537   | Layout 1             | `55b501e821ba`  |
| 1529   | Layout 1             | `55b501e821ba`  |
| 1524   | Layout 1             | `55b501e821ba`  |
| 1519   | Layout 1             | `55b501e821ba`  |
| 1509   | Layout 1             | `55b501e821ba`  |
| 1506   | Layout 1             | `55b501e821ba`  |
| 1504   | Layout 1             | `55b501e821ba`  |
| 1500   | No documented layout | `55b501e821ba`  |
| 1493   | No documented layout | `55b501e821ba`  |
| 1489   | No documented layout | `55b501e821ba`  |
| 1485   | No documented layout | `55b501e821ba`  |
| 1481   | No documented layout | `55b501e821ba`  |
| 1474   | No documented layout | `55b501e821ba`  |
| 1466   | No documented layout | `55b501e821ba`  |
| 1462   | No documented layout | `55b501e821ba`  |
| 1459   | No documented layout | `55b501e821ba`  |
| 1453   | No documented layout | `55b501e821ba`  |
| 1450   | No documented layout | `55b501e821ba`  |
| 1445   | No documented layout | `55b501e821ba`  |
| 1439   | No documented layout | `55b501e821ba`  |
| 1433   | No documented layout | `55b501e821ba`  |
| 1430   | No documented layout | `55b501e821ba`  |
| 1426   | No documented layout | `55b501e821ba`  |
| 1421   | No documented layout | `55b501e821ba`  |
| 1417   | No documented layout | `55b501e821ba`  |
| 1416   | No documented layout | `55b501e821ba`  |
| 1409   | No documented layout | `55b501e821ba`  |
| 1405   | No documented layout | `55b501e821ba`  |
| 1401   | No documented layout | `55b501e821ba`  |
| 1396   | No documented layout | `55b501e821ba`  |
| 1391   | No documented layout | `55b501e821ba`  |
| 1390   | No documented layout | `55b501e821ba`  |
| 1386   | No documented layout | `55b501e821ba`  |
| 1381   | No documented layout | `55b501e821ba`  |
| 1379   | No documented layout | `55b501e821ba`  |
| 1372   | No documented layout | `55b501e821ba`  |
| 1366   | No documented layout | `55b501e821ba`  |
| 1364   | No documented layout | `55b501e821ba`  |
| 1363   | No documented layout | `55b501e821ba`  |
| 1360   | No documented layout | `55b501e821ba`  |
| 1358   | No documented layout | `55b501e821ba`  |
| 1355   | No documented layout | `55b501e821ba`  |
| 1351   | No documented layout | `55b501e821ba`  |
| 1348   | No documented layout | `55b501e821ba`  |
| 1346   | No documented layout | `55b501e821ba`  |
| 1341   | No documented layout | `55b501e821ba`  |
| 1340   | No documented layout | `55b501e821ba`  |
| 1338   | No documented layout | `55b501e821ba`  |
| 1335   | No documented layout | `55b501e821ba`  |
| 1333   | No documented layout | `55b501e821ba`  |
| 1329   | No documented layout | `55b501e821ba`  |
| 1327   | No documented layout | `55b501e821ba`  |
| 1324   | No documented layout | `55b501e821ba`  |
| 1321   | No documented layout | `55b501e821ba`  |
| 1319   | No documented layout | `55b501e821ba`  |
| 1318   | No documented layout | `55b501e821ba`  |
| 1316   | No documented layout | `55b501e821ba`  |
| 1313   | No documented layout | `55b501e821ba`  |
| 1311   | No documented layout | `55b501e821ba`  |
| 1309   | No documented layout | `55b501e821ba`  |
| 1304   | No documented layout | `55b501e821ba`  |
| 1292   | No documented layout | `55b501e821ba`  |
| 1286   | No documented layout | `55b501e821ba`  |
| 1280   | No documented layout | `55b501e821ba`  |
| 1276   | No documented layout | `55b501e821ba`  |
| 1267   | No documented layout | `55b501e821ba`  |
| 1261   | No documented layout | `55b501e821ba`  |
| 1256   | No documented layout | `55b501e821ba`  |
| 1250   | No documented layout | `55b501e821ba`  |
| 1246   | No documented layout | `55b501e821ba`  |
| 1239   | No documented layout | `55b501e821ba`  |
| 1230   | No documented layout | `55b501e821ba`  |
| 1226   | No file              | `55b501e821ba`  |
| 1220   | No file              | `55b501e821ba`  |
| 1217   | No file              | `55b501e821ba`  |
| 1211   | No file              | `55b501e821ba`  |
| 1210   | No file              | `55b501e821ba`  |
| 1208   | No file              | `55b501e821ba`  |
| 1203   | No file              | `55b501e821ba`  |
| 1197   | No file              | `55b501e821ba`  |
| 1194   | No file              | `55b501e821ba`  |
| 1192   | No file              | `55b501e821ba`  |
| 1187   | No file              | `55b501e821ba`  |
| 1183   | No file              | `55b501e821ba`  |
| 1177   | No file              | `55b501e821ba`  |
| 1173   | No file              | `55b501e821ba`  |
| 1167   | No file              | `55b501e821ba`  |
| 1164   | No file              | `55b501e821ba`  |
| 1156   | No file              | `55b501e821ba`  |
| 1149   | No file              | `55b501e821ba`  |
| 1144   | No file              | `55b501e821ba`  |
| 1137   | No file              | `55b501e821ba`  |
| 1132   | No file              | `55b501e821ba`  |
| 1127   | No file              | `55b501e821ba`  |
| 1122   | No file              | `55b501e821ba`  |
| 1118   | No file              | `55b501e821ba`  |
| 1114   | No file              | `55b501e821ba`  |
| 1109   | No file              | `55b501e821ba`  |
| 1102   | No file              | `55b501e821ba`  |
| 1096   | No file              | `55b501e821ba`  |
| 1088   | No file              | `55b501e821ba`  |
| 1081   | No file              | `55b501e821ba`  |
| 1076   | No file              | `55b501e821ba`  |
| 1069   | No file              | `55b501e821ba`  |
| 1064   | No file              | `55b501e821ba`  |
| 1058   | No file              | `55b501e821ba`  |
| 1051   | No file              | `55b501e821ba`  |
| 1044   | No file              | `55b501e821ba`  |
| 1036   | No file              | `55b501e821ba`  |
| 1026   | No file              | `55b501e821ba`  |
| 1016   | No file              | `55b501e821ba`  |
| 1009   | No file              | `55b501e821ba`  |
| 1005   | No file              | `55b501e821ba`  |
| 1000   | No file              | `55b501e821ba`  |
| 998    | No file              | `55b501e821ba`  |
| 990    | No file              | `55b501e821ba`  |
| 979    | No file              | `55b501e821ba`  |
| 972    | No file              | `55b501e821ba`  |
| 963    | No file              | `55b501e821ba`  |
| 955    | No file              | `55b501e821ba`  |
| 946    | No file              | `55b501e821ba`  |
| 938    | No file              | `55b501e821ba`  |
| 927    | No file              | `55b501e821ba`  |
| 911    | No file              | `55b501e821ba`  |
| 904    | No file              | `55b501e821ba`  |
| 899    | No file              | `55b501e821ba`  |
| 894    | No file              | `55b501e821ba`  |
| 885    | No file              | `55b501e821ba`  |
| 879    | No file              | `55b501e821ba`  |
| 872    | No file              | `55b501e821ba`  |
| 864    | No file              | `55b501e821ba`  |
| 855    | No file              | `55b501e821ba`  |
| 853    | No file              | `55b501e821ba`  |
| 845    | No file              | `55b501e821ba`  |
| 837    | No file              | `55b501e821ba`  |
| 829    | No file              | `55b501e821ba`  |
| 822    | No file              | `55b501e821ba`  |
| 814    | No file              | `55b501e821ba`  |
| 805    | No file              | `55b501e821ba`  |
| 794    | No file              | `55b501e821ba`  |
| 787    | No file              | `55b501e821ba`  |
| 780    | No file              | `55b501e821ba`  |
| 771    | No file              | `55b501e821ba`  |
| 760    | No file              | `55b501e821ba`  |
| 748    | No file              | `55b501e821ba`  |
| 741    | No file              | `55b501e821ba`  |
| 736    | No file              | `55b501e821ba`  |
| 731    | No file              | `55b501e821ba`  |
| 723    | No file              | `55b501e821ba`  |
| 711    | No file              | `55b501e821ba`  |
| 707    | No file              | `55b501e821ba`  |
| 697    | No file              | `55b501e821ba`  |
| 689    | No file              | `55b501e821ba`  |
| 683    | No file              | `55b501e821ba`  |
| 678    | No file              | `55b501e821ba`  |
| 670    | No file              | `55b501e821ba`  |
| 661    | No file              | `55b501e821ba`  |
| 656    | No file              | `55b501e821ba`  |
| 652    | No file              | `55b501e821ba`  |
| 643    | No file              | `55b501e821ba`  |
| 637    | No file              | `55b501e821ba`  |
| 630    | No file              | `55b501e821ba`  |
| 627    | No file              | `55b501e821ba`  |
| 621    | No file              | `55b501e821ba`  |
| 617    | No file              | `55b501e821ba`  |
| 615    | No file              | `55b501e821ba`  |
| 606    | No file              | `55b501e821ba`  |
| 599    | No file              | `55b501e821ba`  |
| 592    | No file              | `55b501e821ba`  |
| 586    | No file              | `55b501e821ba`  |
| 577    | No file              | `55b501e821ba`  |
| 569    | No file              | `55b501e821ba`  |
| 561    | No file              | `55b501e821ba`  |
| 554    | No file              | `55b501e821ba`  |
| 542    | No file              | `55b501e821ba`  |
| 532    | No file              | `55b501e821ba`  |
| 531    | No file              | `55b501e821ba`  |
| 526    | No file              | `55b501e821ba`  |
| 521    | No file              | `55b501e821ba`  |
| 517    | No file              | `55b501e821ba`  |
| 510    | No file              | `55b501e821ba`  |
| 508    | No file              | `55b501e821ba`  |
| 504    | No file              | `55b501e821ba`  |
| 497    | No file              | `55b501e821ba`  |
| 491    | No file              | `55b501e821ba`  |
| 485    | No file              | `55b501e821ba`  |
| 478    | No file              | `55b501e821ba`  |
| 472    | No file              | `55b501e821ba`  |
| 466    | No file              | `55b501e821ba`  |
| 457    | No file              | `55b501e821ba`  |
| 452    | No file              | `55b501e821ba`  |
| 449    | No file              | `55b501e821ba`  |
| 435    | No file              | `55b501e821ba`  |

<!-- versions:end -->

## Companion Files

| File                     | Required | Role                                               |
| ------------------------ | -------- | -------------------------------------------------- |
| `base_dialogoffset.dbss` | Required | Maps each dialog key to its record offset and size |
| `languagedata_*.loc`     | Optional | The name and lines in the user's language (type `38`), character names (type `6`) |

All multi-byte values are little-endian. The keys are the same 59,776 keys as `detail_dialog.dbss`, in the same order (`dialog_index << 16 | character_id`, see [detail_dialog.dbss](detail_dialog_dbss.md)).

## Layout 2

A dialog key is a u32 character ID and a u32 dialog index in the offset file and
in the record. The parser packs the two into `dialog_index << 16 |
character_id`, which LOC type 38 of client 3561 still uses.

### File Layout

| Offset  | Type               | Field   | Notes                                      |
| ------- | ------------------ | ------- | ------------------------------------------ |
| `+0x00` | u32                | count   | Number of records; matches the offset file |
| `+0x04` | Base Record[count] | records | Back to back; the first starts at `4`      |

Unlike `detail_dialog.dbss`, records are not preceded by a copy of their key: they tile the file from byte `4` to its end with no gap.

### Base Record (variable: 25 bytes + name and line text)

Each record sits at `offset` and is `size` bytes long, from its index row.

| Offset           | Type               | Field       | Notes                                                        |
| ---------------- | ------------------ | ----------- | ------------------------------------------------------------ |
| `+0x00`          | u32                | character_id | Same as in the index row |
| `+0x04` | u32 | dialog_index | Same as in the index row |
| `+0x08`          | str16              | name_kr     | Korean display name, e.g. `마티나 핀토`, `순례자` (pilgrim) |
| `name_kr+0x00`   | u32                | line_count  | `0` on 55,850 of 59,776 records, up to `10`                  |
| `name_kr+0x04`   | str16[line_count]  | lines       | Short Korean lines                                           |
| `lines+0x00`     | bytes[5]           | unknown_end | Always zero                                                  |

Every record of client 3561 walks with this layout and ends exactly at its index size.

### `base_dialogoffset.dbss`

The same layout as `detail_dialogoffset.dbss`: `PABR`, a u32 count, 16-byte rows and a 12-byte trailer (an empty PABR string table, the end offset of the rows, `u32 0`).

| Offset              | Type             | Field        | Notes                                    |
| ------------------- | ---------------- | ------------ | ---------------------------------------- |
| `+0x00`             | char[4]          | magic        | `PABR`                                   |
| `+0x04`             | u32              | count        | Number of index rows                     |
| `+0x08`             | Index Row[count] | rows         | See Index Row                            |
| `rows+0x00`         | String Table     | string_table | See String Table                         |
| `string_table+0x00` | u32              | rows_end     | End offset of the rows (`8 + 16 * count`) |
| `string_table+0x04` | u32              | zero         | Always `0`                               |

### Index Row (16 bytes)

| Offset  | Type | Field  | Notes                                            |
| ------- | ---- | ------ | ------------------------------------------------ |
| `+0x00` | u32  | character_id | Character ID, a `characterstatic.dbss` key |
| `+0x04` | u32 | dialog_index | The dialog of that character |
| `+0x08` | u32  | offset | Byte offset of the record in `base_dialog.dbss`  |
| `+0x0C` | u32  | size   | Record size in bytes                             |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes       |
| ------- | ------------------ | ------------ | ----------- |
| `+0x00` | u32                | string_count | Always `0`  |
| `+0x04` | pstr[string_count] | strings      | Empty       |

## Layout 1

The key is one u32, `dialog_index << 16 | character_id`, in both files. Every
record of client 3458 ends exactly at its index size.

### Base Record (variable: 21 bytes + name and line text)

| Offset           | Type               | Field       | Notes                                                        |
| ---------------- | ------------------ | ----------- | ------------------------------------------------------------ |
| `+0x00`          | u32                | key | |
| `+0x04`          | str16              | name_kr | |
| `name_kr+0x00`   | u32                | line_count | |
| `name_kr+0x04`   | str16[line_count]  | lines | |
| `lines+0x00`     | bytes[5]           | unknown_end | |

### Index Row (12 bytes)

| Offset  | Type | Field  | Notes                                            |
| ------- | ---- | ------ | ------------------------------------------------ |
| `+0x00` | u32  | key | |
| `+0x04` | u32  | offset | |
| `+0x08` | u32  | size | |

## Notes

- The name and lines are localized in LOC type `38`: `str_id1 = character_id`, `str_id2 = dialog_index`, `str_id3 = 0`, and `str_id4` `0` for the name and `1`, `2`, ... for the lines in order. In client 3458 all 10,165 lines and 59,686 of the 59,776 names have a row; Martina Finto's first line reads "Oh David... Maybe I should open up a restaurant here at the farm...".
- `name_kr` is the dialog's own name: copies of a generic NPC such as `순례자` (pilgrim) share it, and it may differ from the LOC type `6` name of the character ID.
- The lines are the speech bubbles over the NPC's head, checked in game 2026-09-29: Martina Finto showed "Oh David... Maybe I should open up a restaurant here at the farm..." in a bubble, and a villager beside her "The commander said I was the best!" (character `506`, dialog `210`, line `2`). The bubble is `UI_Data/Actor/UI_Actor_BubbleBox.XML` (`OverheadUIType_BubbleBox`, a `bubble.dds` frame around a 120 px auto-wrapping text box), which is why the lines carry hand-placed `\n` breaks. The Lua only creates the bubble panel pool (`ToClient_InitializeBubbleBoxPanelPool`); the client code picks and sets the text.
- The lines never show in the dialog window: that opens with the `detail_dialog.dbss` greeting (Martina: "It's so lonely here, all by myself... David doesn't seem to know.").
