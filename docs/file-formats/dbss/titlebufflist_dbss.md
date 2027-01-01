# `titlebufflist.dbss` Format

## Purpose

Stores the title collection bonus/effect list shown in-game under **Title Effects**. Each record maps a required title count threshold to the bonus effects unlocked at that tier. This file is **not** responsible for individual title name colors.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records       | Row bytes                  |
| ------ | -------------- | -------------------------- | ----- | ------------- | -------------------------- |
| 1      | 1230 and later | `titlebufflist.dbss`       | 5,972 | 18 Block      | 140 to 410, 332 on average |
| 1      | 1230 and later | `titlebufflistoffset.dbss` | 220   | 18 Offset Row | 12                         |

| Layout | File                       | Known           | Unknown     |
| ------ | -------------------------- | --------------- | ----------- |
| 1      | `titlebufflist.dbss`       | 5,900 B (98.8%) | 72 B (1.2%) |
| 1      | `titlebufflistoffset.dbss` | 220 B (100.0%)  | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `ab490837a20e`  |
| 3561   | Layout 1 | `ab490837a20e`  |
| 3537   | Layout 1 | `ab490837a20e`  |
| 3483   | Layout 1 | `ab490837a20e`  |
| 3482   | Layout 1 | `ab490837a20e`  |
| 3474   | Layout 1 | `ab490837a20e`  |
| 3473   | Layout 1 | `ab490837a20e`  |
| 3464   | Layout 1 | `ab490837a20e`  |
| 3458   | Layout 1 | `ab490837a20e`  |
| 3454   | Layout 1 | `ab490837a20e`  |
| 3444   | Layout 1 | `ab490837a20e`  |
| 3435   | Layout 1 | `ab490837a20e`  |
| 3426   | Layout 1 | `ab490837a20e`  |
| 3418   | Layout 1 | `ab490837a20e`  |
| 3412   | Layout 1 | `ab490837a20e`  |
| 3402   | Layout 1 | `ab490837a20e`  |
| 3396   | Layout 1 | `ab490837a20e`  |
| 3387   | Layout 1 | `ab490837a20e`  |
| 3381   | Layout 1 | `ab490837a20e`  |
| 3373   | Layout 1 | `ab490837a20e`  |
| 3364   | Layout 1 | `ab490837a20e`  |
| 3356   | Layout 1 | `ab490837a20e`  |
| 3349   | Layout 1 | `ab490837a20e`  |
| 3342   | Layout 1 | `ab490837a20e`  |
| 3335   | Layout 1 | `ab490837a20e`  |
| 3326   | Layout 1 | `ab490837a20e`  |
| 3321   | Layout 1 | `ab490837a20e`  |
| 3314   | Layout 1 | `ab490837a20e`  |
| 3303   | Layout 1 | `ab490837a20e`  |
| 3302   | Layout 1 | `ab490837a20e`  |
| 3293   | Layout 1 | `ab490837a20e`  |
| 3283   | Layout 1 | `ab490837a20e`  |
| 3275   | Layout 1 | `ab490837a20e`  |
| 3267   | Layout 1 | `ab490837a20e`  |
| 3258   | Layout 1 | `ab490837a20e`  |
| 3251   | Layout 1 | `ab490837a20e`  |
| 3242   | Layout 1 | `ab490837a20e`  |
| 3235   | Layout 1 | `ab490837a20e`  |
| 3229   | Layout 1 | `ab490837a20e`  |
| 3212   | Layout 1 | `ab490837a20e`  |
| 3203   | Layout 1 | `ab490837a20e`  |
| 3193   | Layout 1 | `ab490837a20e`  |
| 3186   | Layout 1 | `ab490837a20e`  |
| 3177   | Layout 1 | `ab490837a20e`  |
| 3169   | Layout 1 | `ab490837a20e`  |
| 3158   | Layout 1 | `ab490837a20e`  |
| 3151   | Layout 1 | `ab490837a20e`  |
| 3144   | Layout 1 | `ab490837a20e`  |
| 3133   | Layout 1 | `ab490837a20e`  |
| 3125   | Layout 1 | `ab490837a20e`  |
| 3118   | Layout 1 | `ab490837a20e`  |
| 3111   | Layout 1 | `ab490837a20e`  |
| 3103   | Layout 1 | `ab490837a20e`  |
| 3095   | Layout 1 | `ab490837a20e`  |
| 3086   | Layout 1 | `ab490837a20e`  |
| 3072   | Layout 1 | `ab490837a20e`  |
| 3062   | Layout 1 | `ab490837a20e`  |
| 3052   | Layout 1 | `ab490837a20e`  |
| 3045   | Layout 1 | `ab490837a20e`  |
| 3037   | Layout 1 | `ab490837a20e`  |
| 3030   | Layout 1 | `ab490837a20e`  |
| 3021   | Layout 1 | `ab490837a20e`  |
| 3012   | Layout 1 | `ab490837a20e`  |
| 3002   | Layout 1 | `ab490837a20e`  |
| 2995   | Layout 1 | `ab490837a20e`  |
| 2987   | Layout 1 | `ab490837a20e`  |
| 2978   | Layout 1 | `ab490837a20e`  |
| 2970   | Layout 1 | `ab490837a20e`  |
| 2959   | Layout 1 | `ab490837a20e`  |
| 2951   | Layout 1 | `ab490837a20e`  |
| 2942   | Layout 1 | `ab490837a20e`  |
| 2935   | Layout 1 | `ab490837a20e`  |
| 2932   | Layout 1 | `ab490837a20e`  |
| 2923   | Layout 1 | `ab490837a20e`  |
| 2919   | Layout 1 | `ab490837a20e`  |
| 2907   | Layout 1 | `ab490837a20e`  |
| 2900   | Layout 1 | `ab490837a20e`  |
| 2891   | Layout 1 | `ab490837a20e`  |
| 2882   | Layout 1 | `ab490837a20e`  |
| 2872   | Layout 1 | `ab490837a20e`  |
| 2863   | Layout 1 | `ab490837a20e`  |
| 2855   | Layout 1 | `ab490837a20e`  |
| 2849   | Layout 1 | `ab490837a20e`  |
| 2844   | Layout 1 | `ab490837a20e`  |
| 2834   | Layout 1 | `ab490837a20e`  |
| 2825   | Layout 1 | `ab490837a20e`  |
| 2819   | Layout 1 | `ab490837a20e`  |
| 2811   | Layout 1 | `ab490837a20e`  |
| 2803   | Layout 1 | `ab490837a20e`  |
| 2794   | Layout 1 | `ab490837a20e`  |
| 2783   | Layout 1 | `ab490837a20e`  |
| 2774   | Layout 1 | `ab490837a20e`  |
| 2765   | Layout 1 | `ab490837a20e`  |
| 2756   | Layout 1 | `ab490837a20e`  |
| 2750   | Layout 1 | `ab490837a20e`  |
| 2743   | Layout 1 | `ab490837a20e`  |
| 2736   | Layout 1 | `ab490837a20e`  |
| 2726   | Layout 1 | `ab490837a20e`  |
| 2717   | Layout 1 | `ab490837a20e`  |
| 2709   | Layout 1 | `ab490837a20e`  |
| 2703   | Layout 1 | `ab490837a20e`  |
| 2695   | Layout 1 | `ab490837a20e`  |
| 2684   | Layout 1 | `ab490837a20e`  |
| 2672   | Layout 1 | `ab490837a20e`  |
| 2665   | Layout 1 | `ab490837a20e`  |
| 2657   | Layout 1 | `ab490837a20e`  |
| 2649   | Layout 1 | `ab490837a20e`  |
| 2644   | Layout 1 | `ab490837a20e`  |
| 2637   | Layout 1 | `ab490837a20e`  |
| 2629   | Layout 1 | `ab490837a20e`  |
| 2619   | Layout 1 | `ab490837a20e`  |
| 2612   | Layout 1 | `ab490837a20e`  |
| 2606   | Layout 1 | `ab490837a20e`  |
| 2602   | Layout 1 | `ab490837a20e`  |
| 2601   | Layout 1 | `ab490837a20e`  |
| 2592   | Layout 1 | `ab490837a20e`  |
| 2583   | Layout 1 | `ab490837a20e`  |
| 2575   | Layout 1 | `ab490837a20e`  |
| 2567   | Layout 1 | `ab490837a20e`  |
| 2560   | Layout 1 | `ab490837a20e`  |
| 2553   | Layout 1 | `ab490837a20e`  |
| 2545   | Layout 1 | `ab490837a20e`  |
| 2538   | Layout 1 | `ab490837a20e`  |
| 2529   | Layout 1 | `ab490837a20e`  |
| 2519   | Layout 1 | `ab490837a20e`  |
| 2513   | Layout 1 | `ab490837a20e`  |
| 2510   | Layout 1 | `ab490837a20e`  |
| 2507   | Layout 1 | `ab490837a20e`  |
| 2503   | Layout 1 | `ab490837a20e`  |
| 2498   | Layout 1 | `ab490837a20e`  |
| 2492   | Layout 1 | `ab490837a20e`  |
| 2487   | Layout 1 | `ab490837a20e`  |
| 2480   | Layout 1 | `ab490837a20e`  |
| 2474   | Layout 1 | `ab490837a20e`  |
| 2468   | Layout 1 | `ab490837a20e`  |
| 2460   | Layout 1 | `ab490837a20e`  |
| 2453   | Layout 1 | `ab490837a20e`  |
| 2444   | Layout 1 | `ab490837a20e`  |
| 2438   | Layout 1 | `ab490837a20e`  |
| 2434   | Layout 1 | `ab490837a20e`  |
| 2429   | Layout 1 | `ab490837a20e`  |
| 2421   | Layout 1 | `ab490837a20e`  |
| 2414   | Layout 1 | `ab490837a20e`  |
| 2407   | Layout 1 | `ab490837a20e`  |
| 2401   | Layout 1 | `ab490837a20e`  |
| 2397   | Layout 1 | `ab490837a20e`  |
| 2393   | Layout 1 | `ab490837a20e`  |
| 2384   | Layout 1 | `ab490837a20e`  |
| 2378   | Layout 1 | `ab490837a20e`  |
| 2372   | Layout 1 | `ab490837a20e`  |
| 2358   | Layout 1 | `ab490837a20e`  |
| 2352   | Layout 1 | `ab490837a20e`  |
| 2347   | Layout 1 | `ab490837a20e`  |
| 2343   | Layout 1 | `ab490837a20e`  |
| 2335   | Layout 1 | `ab490837a20e`  |
| 2327   | Layout 1 | `ab490837a20e`  |
| 2324   | Layout 1 | `ab490837a20e`  |
| 2319   | Layout 1 | `ab490837a20e`  |
| 2313   | Layout 1 | `ab490837a20e`  |
| 2308   | Layout 1 | `ab490837a20e`  |
| 2302   | Layout 1 | `ab490837a20e`  |
| 2295   | Layout 1 | `ab490837a20e`  |
| 2290   | Layout 1 | `ab490837a20e`  |
| 2284   | Layout 1 | `ab490837a20e`  |
| 2276   | Layout 1 | `ab490837a20e`  |
| 2269   | Layout 1 | `ab490837a20e`  |
| 2259   | Layout 1 | `ab490837a20e`  |
| 2250   | Layout 1 | `ab490837a20e`  |
| 2243   | Layout 1 | `ab490837a20e`  |
| 2235   | Layout 1 | `ab490837a20e`  |
| 2229   | Layout 1 | `ab490837a20e`  |
| 2224   | Layout 1 | `ab490837a20e`  |
| 2218   | Layout 1 | `ab490837a20e`  |
| 2215   | Layout 1 | `ab490837a20e`  |
| 2207   | Layout 1 | `ab490837a20e`  |
| 2203   | Layout 1 | `ab490837a20e`  |
| 2196   | Layout 1 | `ab490837a20e`  |
| 2192   | Layout 1 | `ab490837a20e`  |
| 2189   | Layout 1 | `ab490837a20e`  |
| 2183   | Layout 1 | `ab490837a20e`  |
| 2179   | Layout 1 | `ab490837a20e`  |
| 2171   | Layout 1 | `ab490837a20e`  |
| 2163   | Layout 1 | `ab490837a20e`  |
| 2156   | Layout 1 | `ab490837a20e`  |
| 2151   | Layout 1 | `ab490837a20e`  |
| 2147   | Layout 1 | `ab490837a20e`  |
| 2142   | Layout 1 | `ab490837a20e`  |
| 2138   | Layout 1 | `ab490837a20e`  |
| 2134   | Layout 1 | `ab490837a20e`  |
| 2130   | Layout 1 | `ab490837a20e`  |
| 2122   | Layout 1 | `ab490837a20e`  |
| 2107   | Layout 1 | `ab490837a20e`  |
| 2098   | Layout 1 | `ab490837a20e`  |
| 2089   | Layout 1 | `ab490837a20e`  |
| 2081   | Layout 1 | `ab490837a20e`  |
| 2073   | Layout 1 | `ab490837a20e`  |
| 2067   | Layout 1 | `ab490837a20e`  |
| 2063   | Layout 1 | `ab490837a20e`  |
| 2059   | Layout 1 | `ab490837a20e`  |
| 2052   | Layout 1 | `ab490837a20e`  |
| 2044   | Layout 1 | `ab490837a20e`  |
| 2039   | Layout 1 | `ab490837a20e`  |
| 2032   | Layout 1 | `ab490837a20e`  |
| 2025   | Layout 1 | `ab490837a20e`  |
| 2011   | Layout 1 | `ab490837a20e`  |
| 2005   | Layout 1 | `ab490837a20e`  |
| 2000   | Layout 1 | `ab490837a20e`  |
| 1996   | Layout 1 | `ab490837a20e`  |
| 1991   | Layout 1 | `ab490837a20e`  |
| 1985   | Layout 1 | `ab490837a20e`  |
| 1980   | Layout 1 | `ab490837a20e`  |
| 1969   | Layout 1 | `ab490837a20e`  |
| 1964   | Layout 1 | `ab490837a20e`  |
| 1958   | Layout 1 | `ab490837a20e`  |
| 1950   | Layout 1 | `ab490837a20e`  |
| 1945   | Layout 1 | `ab490837a20e`  |
| 1937   | Layout 1 | `ab490837a20e`  |
| 1933   | Layout 1 | `ab490837a20e`  |
| 1927   | Layout 1 | `ab490837a20e`  |
| 1921   | Layout 1 | `ab490837a20e`  |
| 1914   | Layout 1 | `ab490837a20e`  |
| 1908   | Layout 1 | `ab490837a20e`  |
| 1897   | Layout 1 | `ab490837a20e`  |
| 1892   | Layout 1 | `ab490837a20e`  |
| 1886   | Layout 1 | `ab490837a20e`  |
| 1881   | Layout 1 | `ab490837a20e`  |
| 1871   | Layout 1 | `ab490837a20e`  |
| 1866   | Layout 1 | `ab490837a20e`  |
| 1862   | Layout 1 | `ab490837a20e`  |
| 1854   | Layout 1 | `ab490837a20e`  |
| 1846   | Layout 1 | `ab490837a20e`  |
| 1838   | Layout 1 | `ab490837a20e`  |
| 1832   | Layout 1 | `ab490837a20e`  |
| 1826   | Layout 1 | `ab490837a20e`  |
| 1822   | Layout 1 | `ab490837a20e`  |
| 1818   | Layout 1 | `ab490837a20e`  |
| 1804   | Layout 1 | `ab490837a20e`  |
| 1794   | Layout 1 | `ab490837a20e`  |
| 1790   | Layout 1 | `ab490837a20e`  |
| 1784   | Layout 1 | `ab490837a20e`  |
| 1774   | Layout 1 | `ab490837a20e`  |
| 1771   | Layout 1 | `ab490837a20e`  |
| 1762   | Layout 1 | `ab490837a20e`  |
| 1759   | Layout 1 | `ab490837a20e`  |
| 1754   | Layout 1 | `ab490837a20e`  |
| 1749   | Layout 1 | `ab490837a20e`  |
| 1743   | Layout 1 | `ab490837a20e`  |
| 1737   | Layout 1 | `ab490837a20e`  |
| 1731   | Layout 1 | `ab490837a20e`  |
| 1725   | Layout 1 | `ab490837a20e`  |
| 1717   | Layout 1 | `ab490837a20e`  |
| 1710   | Layout 1 | `ab490837a20e`  |
| 1704   | Layout 1 | `ab490837a20e`  |
| 1698   | Layout 1 | `ab490837a20e`  |
| 1690   | Layout 1 | `ab490837a20e`  |
| 1685   | Layout 1 | `ab490837a20e`  |
| 1680   | Layout 1 | `ab490837a20e`  |
| 1674   | Layout 1 | `ab490837a20e`  |
| 1668   | Layout 1 | `ab490837a20e`  |
| 1659   | Layout 1 | `ab490837a20e`  |
| 1649   | Layout 1 | `ab490837a20e`  |
| 1642   | Layout 1 | `ab490837a20e`  |
| 1636   | Layout 1 | `ab490837a20e`  |
| 1628   | Layout 1 | `ab490837a20e`  |
| 1622   | Layout 1 | `ab490837a20e`  |
| 1614   | Layout 1 | `ab490837a20e`  |
| 1608   | Layout 1 | `ab490837a20e`  |
| 1602   | Layout 1 | `ab490837a20e`  |
| 1598   | Layout 1 | `ab490837a20e`  |
| 1594   | Layout 1 | `ab490837a20e`  |
| 1590   | Layout 1 | `ab490837a20e`  |
| 1587   | Layout 1 | `ab490837a20e`  |
| 1584   | Layout 1 | `ab490837a20e`  |
| 1579   | Layout 1 | `ab490837a20e`  |
| 1572   | Layout 1 | `ab490837a20e`  |
| 1565   | Layout 1 | `ab490837a20e`  |
| 1559   | Layout 1 | `ab490837a20e`  |
| 1554   | Layout 1 | `ab490837a20e`  |
| 1547   | Layout 1 | `ab490837a20e`  |
| 1537   | Layout 1 | `ab490837a20e`  |
| 1529   | Layout 1 | `ab490837a20e`  |
| 1524   | Layout 1 | `ab490837a20e`  |
| 1519   | Layout 1 | `ab490837a20e`  |
| 1509   | Layout 1 | `ab490837a20e`  |
| 1506   | Layout 1 | `ab490837a20e`  |
| 1504   | Layout 1 | `ab490837a20e`  |
| 1500   | Layout 1 | `ab490837a20e`  |
| 1493   | Layout 1 | `ab490837a20e`  |
| 1489   | Layout 1 | `ab490837a20e`  |
| 1485   | Layout 1 | `ab490837a20e`  |
| 1481   | Layout 1 | `ab490837a20e`  |
| 1474   | Layout 1 | `ab490837a20e`  |
| 1466   | Layout 1 | `ab490837a20e`  |
| 1462   | Layout 1 | `ab490837a20e`  |
| 1459   | Layout 1 | `ab490837a20e`  |
| 1453   | Layout 1 | `ab490837a20e`  |
| 1450   | Layout 1 | `ab490837a20e`  |
| 1445   | Layout 1 | `ab490837a20e`  |
| 1439   | Layout 1 | `ab490837a20e`  |
| 1433   | Layout 1 | `ab490837a20e`  |
| 1430   | Layout 1 | `ab490837a20e`  |
| 1426   | Layout 1 | `ab490837a20e`  |
| 1421   | Layout 1 | `ab490837a20e`  |
| 1417   | Layout 1 | `ab490837a20e`  |
| 1416   | Layout 1 | `ab490837a20e`  |
| 1409   | Layout 1 | `ab490837a20e`  |
| 1405   | Layout 1 | `ab490837a20e`  |
| 1401   | Layout 1 | `ab490837a20e`  |
| 1396   | Layout 1 | `ab490837a20e`  |
| 1391   | Layout 1 | `ab490837a20e`  |
| 1390   | Layout 1 | `ab490837a20e`  |
| 1386   | Layout 1 | `ab490837a20e`  |
| 1381   | Layout 1 | `ab490837a20e`  |
| 1379   | Layout 1 | `ab490837a20e`  |
| 1372   | Layout 1 | `ab490837a20e`  |
| 1366   | Layout 1 | `ab490837a20e`  |
| 1364   | Layout 1 | `ab490837a20e`  |
| 1363   | Layout 1 | `ab490837a20e`  |
| 1360   | Layout 1 | `ab490837a20e`  |
| 1358   | Layout 1 | `ab490837a20e`  |
| 1355   | Layout 1 | `ab490837a20e`  |
| 1351   | Layout 1 | `ab490837a20e`  |
| 1348   | Layout 1 | `ab490837a20e`  |
| 1346   | Layout 1 | `ab490837a20e`  |
| 1341   | Layout 1 | `ab490837a20e`  |
| 1340   | Layout 1 | `ab490837a20e`  |
| 1338   | Layout 1 | `ab490837a20e`  |
| 1335   | Layout 1 | `ab490837a20e`  |
| 1333   | Layout 1 | `ab490837a20e`  |
| 1329   | Layout 1 | `ab490837a20e`  |
| 1327   | Layout 1 | `ab490837a20e`  |
| 1324   | Layout 1 | `ab490837a20e`  |
| 1321   | Layout 1 | `ab490837a20e`  |
| 1319   | Layout 1 | `ab490837a20e`  |
| 1318   | Layout 1 | `ab490837a20e`  |
| 1316   | Layout 1 | `ab490837a20e`  |
| 1313   | Layout 1 | `ab490837a20e`  |
| 1311   | Layout 1 | `ab490837a20e`  |
| 1309   | Layout 1 | `ab490837a20e`  |
| 1304   | Layout 1 | `ab490837a20e`  |
| 1292   | Layout 1 | `ab490837a20e`  |
| 1286   | Layout 1 | `ab490837a20e`  |
| 1280   | Layout 1 | `ab490837a20e`  |
| 1276   | Layout 1 | `ab490837a20e`  |
| 1267   | Layout 1 | `ab490837a20e`  |
| 1261   | Layout 1 | `ab490837a20e`  |
| 1256   | Layout 1 | `ab490837a20e`  |
| 1250   | Layout 1 | `ab490837a20e`  |
| 1246   | Layout 1 | `ab490837a20e`  |
| 1239   | Layout 1 | `ab490837a20e`  |
| 1230   | Layout 1 | `ab490837a20e`  |
| 1226   | No file  | `ab490837a20e`  |
| 1220   | No file  | `ab490837a20e`  |
| 1217   | No file  | `ab490837a20e`  |
| 1211   | No file  | `ab490837a20e`  |
| 1210   | No file  | `ab490837a20e`  |
| 1208   | No file  | `ab490837a20e`  |
| 1203   | No file  | `ab490837a20e`  |
| 1197   | No file  | `ab490837a20e`  |
| 1194   | No file  | `ab490837a20e`  |
| 1192   | No file  | `ab490837a20e`  |
| 1187   | No file  | `ab490837a20e`  |
| 1183   | No file  | `ab490837a20e`  |
| 1177   | No file  | `ab490837a20e`  |
| 1173   | No file  | `ab490837a20e`  |
| 1167   | No file  | `ab490837a20e`  |
| 1164   | No file  | `ab490837a20e`  |
| 1156   | No file  | `ab490837a20e`  |
| 1149   | No file  | `ab490837a20e`  |
| 1144   | No file  | `ab490837a20e`  |
| 1137   | No file  | `ab490837a20e`  |
| 1132   | No file  | `ab490837a20e`  |
| 1127   | No file  | `ab490837a20e`  |
| 1122   | No file  | `ab490837a20e`  |
| 1118   | No file  | `ab490837a20e`  |
| 1114   | No file  | `ab490837a20e`  |
| 1109   | No file  | `ab490837a20e`  |
| 1102   | No file  | `ab490837a20e`  |
| 1096   | No file  | `ab490837a20e`  |
| 1088   | No file  | `ab490837a20e`  |
| 1081   | No file  | `ab490837a20e`  |
| 1076   | No file  | `ab490837a20e`  |
| 1069   | No file  | `ab490837a20e`  |
| 1064   | No file  | `ab490837a20e`  |
| 1058   | No file  | `ab490837a20e`  |
| 1051   | No file  | `ab490837a20e`  |
| 1044   | No file  | `ab490837a20e`  |
| 1036   | No file  | `ab490837a20e`  |
| 1026   | No file  | `ab490837a20e`  |
| 1016   | No file  | `ab490837a20e`  |
| 1009   | No file  | `ab490837a20e`  |
| 1005   | No file  | `ab490837a20e`  |
| 1000   | No file  | `ab490837a20e`  |
| 998    | No file  | `ab490837a20e`  |
| 990    | No file  | `ab490837a20e`  |
| 979    | No file  | `ab490837a20e`  |
| 972    | No file  | `ab490837a20e`  |
| 963    | No file  | `ab490837a20e`  |
| 955    | No file  | `ab490837a20e`  |
| 946    | No file  | `ab490837a20e`  |
| 938    | No file  | `ab490837a20e`  |
| 927    | No file  | `ab490837a20e`  |
| 911    | No file  | `ab490837a20e`  |
| 904    | No file  | `ab490837a20e`  |
| 899    | No file  | `ab490837a20e`  |
| 894    | No file  | `ab490837a20e`  |
| 885    | No file  | `ab490837a20e`  |
| 879    | No file  | `ab490837a20e`  |
| 872    | No file  | `ab490837a20e`  |
| 864    | No file  | `ab490837a20e`  |
| 855    | No file  | `ab490837a20e`  |
| 853    | No file  | `ab490837a20e`  |
| 845    | No file  | `ab490837a20e`  |
| 837    | No file  | `ab490837a20e`  |
| 829    | No file  | `ab490837a20e`  |
| 822    | No file  | `ab490837a20e`  |
| 814    | No file  | `ab490837a20e`  |
| 805    | No file  | `ab490837a20e`  |
| 794    | No file  | `ab490837a20e`  |
| 787    | No file  | `ab490837a20e`  |
| 780    | No file  | `ab490837a20e`  |
| 771    | No file  | `ab490837a20e`  |
| 760    | No file  | `ab490837a20e`  |
| 748    | No file  | `ab490837a20e`  |
| 741    | No file  | `ab490837a20e`  |
| 736    | No file  | `ab490837a20e`  |
| 731    | No file  | `ab490837a20e`  |
| 723    | No file  | `ab490837a20e`  |
| 711    | No file  | `ab490837a20e`  |
| 707    | No file  | `ab490837a20e`  |
| 697    | No file  | `ab490837a20e`  |
| 689    | No file  | `ab490837a20e`  |
| 683    | No file  | `ab490837a20e`  |
| 678    | No file  | `ab490837a20e`  |
| 670    | No file  | `ab490837a20e`  |
| 661    | No file  | `ab490837a20e`  |
| 656    | No file  | `ab490837a20e`  |
| 652    | No file  | `ab490837a20e`  |
| 643    | No file  | `ab490837a20e`  |
| 637    | No file  | `ab490837a20e`  |
| 630    | No file  | `ab490837a20e`  |
| 627    | No file  | `ab490837a20e`  |
| 621    | No file  | `ab490837a20e`  |
| 617    | No file  | `ab490837a20e`  |
| 615    | No file  | `ab490837a20e`  |
| 606    | No file  | `ab490837a20e`  |
| 599    | No file  | `ab490837a20e`  |
| 592    | No file  | `ab490837a20e`  |
| 586    | No file  | `ab490837a20e`  |
| 577    | No file  | `ab490837a20e`  |
| 569    | No file  | `ab490837a20e`  |
| 561    | No file  | `ab490837a20e`  |
| 554    | No file  | `ab490837a20e`  |
| 542    | No file  | `ab490837a20e`  |
| 532    | No file  | `ab490837a20e`  |
| 531    | No file  | `ab490837a20e`  |
| 526    | No file  | `ab490837a20e`  |
| 521    | No file  | `ab490837a20e`  |
| 517    | No file  | `ab490837a20e`  |
| 510    | No file  | `ab490837a20e`  |
| 508    | No file  | `ab490837a20e`  |
| 504    | No file  | `ab490837a20e`  |
| 497    | No file  | `ab490837a20e`  |
| 491    | No file  | `ab490837a20e`  |
| 485    | No file  | `ab490837a20e`  |
| 478    | No file  | `ab490837a20e`  |
| 472    | No file  | `ab490837a20e`  |
| 466    | No file  | `ab490837a20e`  |
| 457    | No file  | `ab490837a20e`  |
| 452    | No file  | `ab490837a20e`  |
| 449    | No file  | `ab490837a20e`  |
| 435    | No file  | `ab490837a20e`  |

<!-- versions:end -->

## Companion Files

| File                       | Required | Role                               |
| -------------------------- | -------- | ---------------------------------- |
| `titlebufflistoffset.dbss` | Required | Provides block offsets and sizes   |
| `stringtable.bss`          | Optional | Key hash of the tooltip text in LOC, see Localised Text |

All multi-byte values are little-endian.

## Layout 1

### File Layout

A block count, then the blocks back to back.

| Offset  | Type         | Field  | Notes                                |
| ------- | ------------ | ------ | ------------------------------------ |
| `+0x00` | u32          | count  | Number of blocks, 18 on client 3458  |
| `+0x04` | Block[count] | blocks | See Block                            |

### Block (variable: 32 bytes + texts)

| Offset             | Type  | Field           | Confidence | Notes                                                                                             |
| ------------------ | ----- | --------------- | ---------- | ------------------------------------------------------------------------------------------------- |
| `+0x00`            | u32   | internal_id     | High       | Zero-based buff/effect row ID, same as the offset file entry_id                                   |
| `+0x04`            | u32   | required_titles | High       | Title count to unlock this tier                                                                   |
| `+0x08`            | u16   | skill_level     | High       | Level of the tier's skill, `1` on every tier                                                      |
| `+0x0A`            | u16   | skill_no        | High       | Skill number of the tier, `58501 + internal_id` on every client. With `skill_level` it is one skill key |
| `+0x0C`            | str16 | label_kr        | High       | Korean tier label, `칭호 50개 습득 : ` ("50 titles acquired: "); the u64 counts UTF-16 code units |
| `label_kr+0x00`    | str16 | effect_kr       | High       | Korean effects with PAColor markup, `행운 잠재력 <PAColor0xFF00BAFF>+1단계<PAOldColor>`           |
| `effect_kr+0x00`   | u32   | unknown_end     | High       | `0` on all 18 tiers; the block ends here                                                          |

Checked on all 18 blocks of client 3458: each one ends exactly after `unknown_end`. An earlier version of this doc left everything after `required_titles` as one text payload, and the parser read only from the first PAColor tag, so the Korean fallback showed just `+1단계`.

#### internal_id / Display Level

The offset file's `entry_id` and block `internal_id` identify the same row. Display level is usually `internal_id + 1`:

| Display Level | internal_id |
| ------------- | ----------- |
| 1             | 0           |
| 2             | 1           |
| 3             | 2           |

#### required_titles Examples

| internal_id | required_titles | Meaning            |
| ----------- | --------------- | ------------------ |
| 0           | 50              | Acquire x50 titles |
| 1           | 60              | Acquire x60 titles |
| 2           | 70              | Acquire x70 titles |

### `titlebufflistoffset.dbss`

| Offset  | Type              | Field | Notes          |
| ------- | ----------------- | ----- | -------------- |
| `+0x00` | u32               | count | Entry count    |
| `+0x04` | Offset Row[count] | rows  | See Offset Row |

Observed entry IDs are zero-based and align with `internal_id` inside each block.

Observed entries: 18 in the pre-2026-09-27 test fixture and in the 2026-09-27 client.

### Offset Row (12 bytes)

| Offset  | Type | Field    | Notes                                 |
| ------- | ---- | -------- | ------------------------------------- |
| `+0x00` | u32  | entry_id | Zero-based buff/effect row ID         |
| `+0x04` | u32  | offset   | Byte offset into `titlebufflist.dbss` |
| `+0x08` | u32  | size     | Block size in bytes                   |

## Embedded Korean Text

The DBSS block contains Korean text directly, `label_kr` followed by `effect_kr`:

```text
칭호 50개 습득 : 행운 잠재력 <PAColor0xFF00BAFF>+1단계<PAOldColor>
```

### PAColor Tags

Effect values use PA color markup:

```text
<PAColor0xFF00BAFF>+1단계<PAOldColor>
```

| Color      | Meaning                                           |
| ---------- | ------------------------------------------------- |
| `FF00BAFF` | Blue/cyan highlight used for numeric bonus values |

These tags color the bonus numbers in the Title Effects tooltip, not individual title name colors.

## Localised Text

The tooltip in the user's language is one multiline UI string, `GAME` sheet key `LUA_CHARACTERINFO_TITLE_TOOLTIP_DESC` (key hash `3723587620`, LOC `str_type=37`, `str_id1=3723587620`, `str_id2=1`). `stringtable.bss` gives the hash and keeps the same Korean text; `RESOURCE` key `PANEL_CHARACTERINFO_TITLE_TOOLTIP_DESC` holds a copy. Each line is one tier, in `internal_id` order (18 lines, 18 tiers):

```text
Acquire x50: Luck <PAColor0xff00baff>+1<PAOldColor>
Acquire x60: Luck <PAColor0xff00baff>+2<PAOldColor>
Acquire x70: Luck <PAColor0xff00baff>+2<PAOldColor> / Max Energy <PAColor0xff00baff>+1<PAOldColor>
```

Pick the line by `internal_id`, not by matching the `Acquire x50:` prefix, since other languages word the prefix differently.

## Reference Data

### Known Effect Progression

| Required Titles | Effects                                               |
| --------------- | ----------------------------------------------------- |
| 50              | Luck +1                                               |
| 60              | Luck +2                                               |
| 70              | Luck +2 / Max Energy +1                               |
| 80              | Luck +2 / Max Energy +2                               |
| 90              | Luck +2 / Max Energy +3                               |
| 100             | Luck +2 / Max Energy +3 / EXP +3%                     |
| 150             | Luck +3 / Max Energy +3 / EXP +3%                     |
| 200             | Luck +3 / Max Energy +4 / EXP +3%                     |
| 300             | Luck +3 / Max Energy +4 / EXP +6% / Max Stamina +50   |
| 400             | Luck +3 / Max Energy +5 / EXP +6% / Max Stamina +50   |
| 500             | Luck +3 / Max Energy +5 / EXP +9% / Max Stamina +50   |
| 600             | Luck +3 / Max Energy +5 / EXP +9% / Max Stamina +100  |
| 700             | Luck +3 / Max Energy +6 / EXP +9% / Max Stamina +100  |
| 800             | Luck +3 / Max Energy +6 / EXP +9% / Max Stamina +150  |
| 900             | Luck +3 / Max Energy +6 / EXP +12% / Max Stamina +150 |
| 1,000           | Luck +3 / Max Energy +7 / EXP +12% / Max Stamina +150 |
| 1,500           | Luck +3 / Max Energy +8 / EXP +12% / Max Stamina +150 |
| 2,000           | Luck +3 / Max Energy +8 / EXP +12% / Max Stamina +200 |

## Field Names

`skill_no` is the `SkillNo` column of the `TitleBuff_Table` sheet of the
version 1784 server datasheets, equal on 18 of 18 tiers. The two u16 are one
skill key, `skill_no << 16 | skill_level`, checked in the game code of
client 1784. `58501` to `58503` are also `buff.dbss` keys (the title Luck buffs).
They are not what the tier points at: tier 3 gives Luck +2 / Max Energy +1.
