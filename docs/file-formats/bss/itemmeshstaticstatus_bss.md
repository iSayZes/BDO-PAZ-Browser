# `itemmeshstaticstatus.bss` Format

## Purpose

The item mesh table: per mesh key the `.pac` model an equipped item shows,
with its weapon and armor material, its age rating and whether
[`itemeffectchange.dbss`](../dbss/itemeffectchange_dbss.md) switches the model by
enhancement level. The mesh keys are the `item_mesh_key` values of the
[`itemenchant.dbss`](../dbss/itemenchant_dbss.md) Class Entry list, which name one
mesh per class type for each item.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes     | Records    | Row bytes                |
| ------ | -------------- | -------------------------- | --------- | ---------- | ------------------------ |
| 2      | 3387 and later | `itemmeshstaticstatus.bss` | 2,127,086 | 26,032 Row | 71 to 108, 82 on average |
| 1      | 3052 to 3381   | `itemmeshstaticstatus.bss` | 1,951,696 | 24,466 Row | 69 to 106, 80 on average |

| Layout | File                       | Known                | Unknown    |
| ------ | -------------------------- | -------------------- | ---------- |
| 2      | `itemmeshstaticstatus.bss` | 2,127,086 B (100.0%) | 0 B (0.0%) |
| 1      | `itemmeshstaticstatus.bss` | 1,951,696 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `8ee9ec600e20`  |
| 3537   | Layout 2 | `8ee9ec600e20`  |
| 3483   | Layout 2 | `8ee9ec600e20`  |
| 3482   | Layout 2 | `8ee9ec600e20`  |
| 3474   | Layout 2 | `8ee9ec600e20`  |
| 3473   | Layout 2 | `8ee9ec600e20`  |
| 3464   | Layout 2 | `8ee9ec600e20`  |
| 3458   | Layout 2 | `8ee9ec600e20`  |
| 3454   | Layout 2 | `8ee9ec600e20`  |
| 3444   | Layout 2 | `8ee9ec600e20`  |
| 3435   | Layout 2 | `8ee9ec600e20`  |
| 3426   | Layout 2 | `8ee9ec600e20`  |
| 3418   | Layout 2 | `8ee9ec600e20`  |
| 3412   | Layout 2 | `8ee9ec600e20`  |
| 3402   | Layout 2 | `8ee9ec600e20`  |
| 3396   | Layout 2 | `8ee9ec600e20`  |
| 3387   | Layout 2 | `8ee9ec600e20`  |
| 3381   | Layout 1 | `8ee9ec600e20`  |
| 3373   | Layout 1 | `8ee9ec600e20`  |
| 3364   | Layout 1 | `8ee9ec600e20`  |
| 3356   | Layout 1 | `8ee9ec600e20`  |
| 3349   | Layout 1 | `8ee9ec600e20`  |
| 3342   | Layout 1 | `8ee9ec600e20`  |
| 3335   | Layout 1 | `8ee9ec600e20`  |
| 3326   | Layout 1 | `8ee9ec600e20`  |
| 3321   | Layout 1 | `8ee9ec600e20`  |
| 3314   | Layout 1 | `8ee9ec600e20`  |
| 3303   | Layout 1 | `8ee9ec600e20`  |
| 3302   | Layout 1 | `8ee9ec600e20`  |
| 3293   | Layout 1 | `8ee9ec600e20`  |
| 3283   | Layout 1 | `8ee9ec600e20`  |
| 3275   | Layout 1 | `8ee9ec600e20`  |
| 3267   | Layout 1 | `8ee9ec600e20`  |
| 3258   | Layout 1 | `8ee9ec600e20`  |
| 3251   | Layout 1 | `8ee9ec600e20`  |
| 3242   | Layout 1 | `8ee9ec600e20`  |
| 3235   | Layout 1 | `8ee9ec600e20`  |
| 3229   | Layout 1 | `8ee9ec600e20`  |
| 3212   | Layout 1 | `8ee9ec600e20`  |
| 3203   | Layout 1 | `8ee9ec600e20`  |
| 3193   | Layout 1 | `8ee9ec600e20`  |
| 3186   | Layout 1 | `8ee9ec600e20`  |
| 3177   | Layout 1 | `8ee9ec600e20`  |
| 3169   | Layout 1 | `8ee9ec600e20`  |
| 3158   | Layout 1 | `8ee9ec600e20`  |
| 3151   | Layout 1 | `8ee9ec600e20`  |
| 3144   | Layout 1 | `8ee9ec600e20`  |
| 3133   | Layout 1 | `8ee9ec600e20`  |
| 3125   | Layout 1 | `8ee9ec600e20`  |
| 3118   | Layout 1 | `8ee9ec600e20`  |
| 3111   | Layout 1 | `8ee9ec600e20`  |
| 3103   | Layout 1 | `8ee9ec600e20`  |
| 3095   | Layout 1 | `8ee9ec600e20`  |
| 3086   | Layout 1 | `8ee9ec600e20`  |
| 3072   | Layout 1 | `8ee9ec600e20`  |
| 3062   | Layout 1 | `8ee9ec600e20`  |
| 3052   | Layout 1 | `8ee9ec600e20`  |
| 3045   | No file  | `8ee9ec600e20`  |
| 3037   | No file  | `8ee9ec600e20`  |
| 3030   | No file  | `8ee9ec600e20`  |
| 3021   | No file  | `8ee9ec600e20`  |
| 3012   | No file  | `8ee9ec600e20`  |
| 3002   | No file  | `8ee9ec600e20`  |
| 2995   | No file  | `8ee9ec600e20`  |
| 2987   | No file  | `8ee9ec600e20`  |
| 2978   | No file  | `8ee9ec600e20`  |
| 2970   | No file  | `8ee9ec600e20`  |
| 2959   | No file  | `8ee9ec600e20`  |
| 2951   | No file  | `8ee9ec600e20`  |
| 2942   | No file  | `8ee9ec600e20`  |
| 2935   | No file  | `8ee9ec600e20`  |
| 2932   | No file  | `8ee9ec600e20`  |
| 2923   | No file  | `8ee9ec600e20`  |
| 2919   | No file  | `8ee9ec600e20`  |
| 2907   | No file  | `8ee9ec600e20`  |
| 2900   | No file  | `8ee9ec600e20`  |
| 2891   | No file  | `8ee9ec600e20`  |
| 2882   | No file  | `8ee9ec600e20`  |
| 2872   | No file  | `8ee9ec600e20`  |
| 2863   | No file  | `8ee9ec600e20`  |
| 2855   | No file  | `8ee9ec600e20`  |
| 2849   | No file  | `8ee9ec600e20`  |
| 2844   | No file  | `8ee9ec600e20`  |
| 2834   | No file  | `8ee9ec600e20`  |
| 2825   | No file  | `8ee9ec600e20`  |
| 2819   | No file  | `8ee9ec600e20`  |
| 2811   | No file  | `8ee9ec600e20`  |
| 2803   | No file  | `8ee9ec600e20`  |
| 2794   | No file  | `8ee9ec600e20`  |
| 2783   | No file  | `8ee9ec600e20`  |
| 2774   | No file  | `8ee9ec600e20`  |
| 2765   | No file  | `8ee9ec600e20`  |
| 2756   | No file  | `8ee9ec600e20`  |
| 2750   | No file  | `8ee9ec600e20`  |
| 2743   | No file  | `8ee9ec600e20`  |
| 2736   | No file  | `8ee9ec600e20`  |
| 2726   | No file  | `8ee9ec600e20`  |
| 2717   | No file  | `8ee9ec600e20`  |
| 2709   | No file  | `8ee9ec600e20`  |
| 2703   | No file  | `8ee9ec600e20`  |
| 2695   | No file  | `8ee9ec600e20`  |
| 2684   | No file  | `8ee9ec600e20`  |
| 2672   | No file  | `8ee9ec600e20`  |
| 2665   | No file  | `8ee9ec600e20`  |
| 2657   | No file  | `8ee9ec600e20`  |
| 2649   | No file  | `8ee9ec600e20`  |
| 2644   | No file  | `8ee9ec600e20`  |
| 2637   | No file  | `8ee9ec600e20`  |
| 2629   | No file  | `8ee9ec600e20`  |
| 2619   | No file  | `8ee9ec600e20`  |
| 2612   | No file  | `8ee9ec600e20`  |
| 2606   | No file  | `8ee9ec600e20`  |
| 2602   | No file  | `8ee9ec600e20`  |
| 2601   | No file  | `8ee9ec600e20`  |
| 2592   | No file  | `8ee9ec600e20`  |
| 2583   | No file  | `8ee9ec600e20`  |
| 2575   | No file  | `8ee9ec600e20`  |
| 2567   | No file  | `8ee9ec600e20`  |
| 2560   | No file  | `8ee9ec600e20`  |
| 2553   | No file  | `8ee9ec600e20`  |
| 2545   | No file  | `8ee9ec600e20`  |
| 2538   | No file  | `8ee9ec600e20`  |
| 2529   | No file  | `8ee9ec600e20`  |
| 2519   | No file  | `8ee9ec600e20`  |
| 2513   | No file  | `8ee9ec600e20`  |
| 2510   | No file  | `8ee9ec600e20`  |
| 2507   | No file  | `8ee9ec600e20`  |
| 2503   | No file  | `8ee9ec600e20`  |
| 2498   | No file  | `8ee9ec600e20`  |
| 2492   | No file  | `8ee9ec600e20`  |
| 2487   | No file  | `8ee9ec600e20`  |
| 2480   | No file  | `8ee9ec600e20`  |
| 2474   | No file  | `8ee9ec600e20`  |
| 2468   | No file  | `8ee9ec600e20`  |
| 2460   | No file  | `8ee9ec600e20`  |
| 2453   | No file  | `8ee9ec600e20`  |
| 2444   | No file  | `8ee9ec600e20`  |
| 2438   | No file  | `8ee9ec600e20`  |
| 2434   | No file  | `8ee9ec600e20`  |
| 2429   | No file  | `8ee9ec600e20`  |
| 2421   | No file  | `8ee9ec600e20`  |
| 2414   | No file  | `8ee9ec600e20`  |
| 2407   | No file  | `8ee9ec600e20`  |
| 2401   | No file  | `8ee9ec600e20`  |
| 2397   | No file  | `8ee9ec600e20`  |
| 2393   | No file  | `8ee9ec600e20`  |
| 2384   | No file  | `8ee9ec600e20`  |
| 2378   | No file  | `8ee9ec600e20`  |
| 2372   | No file  | `8ee9ec600e20`  |
| 2358   | No file  | `8ee9ec600e20`  |
| 2352   | No file  | `8ee9ec600e20`  |
| 2347   | No file  | `8ee9ec600e20`  |
| 2343   | No file  | `8ee9ec600e20`  |
| 2335   | No file  | `8ee9ec600e20`  |
| 2327   | No file  | `8ee9ec600e20`  |
| 2324   | No file  | `8ee9ec600e20`  |
| 2319   | No file  | `8ee9ec600e20`  |
| 2313   | No file  | `8ee9ec600e20`  |
| 2308   | No file  | `8ee9ec600e20`  |
| 2302   | No file  | `8ee9ec600e20`  |
| 2295   | No file  | `8ee9ec600e20`  |
| 2290   | No file  | `8ee9ec600e20`  |
| 2284   | No file  | `8ee9ec600e20`  |
| 2276   | No file  | `8ee9ec600e20`  |
| 2269   | No file  | `8ee9ec600e20`  |
| 2259   | No file  | `8ee9ec600e20`  |
| 2250   | No file  | `8ee9ec600e20`  |
| 2243   | No file  | `8ee9ec600e20`  |
| 2235   | No file  | `8ee9ec600e20`  |
| 2229   | No file  | `8ee9ec600e20`  |
| 2224   | No file  | `8ee9ec600e20`  |
| 2218   | No file  | `8ee9ec600e20`  |
| 2215   | No file  | `8ee9ec600e20`  |
| 2207   | No file  | `8ee9ec600e20`  |
| 2203   | No file  | `8ee9ec600e20`  |
| 2196   | No file  | `8ee9ec600e20`  |
| 2192   | No file  | `8ee9ec600e20`  |
| 2189   | No file  | `8ee9ec600e20`  |
| 2183   | No file  | `8ee9ec600e20`  |
| 2179   | No file  | `8ee9ec600e20`  |
| 2171   | No file  | `8ee9ec600e20`  |
| 2163   | No file  | `8ee9ec600e20`  |
| 2156   | No file  | `8ee9ec600e20`  |
| 2151   | No file  | `8ee9ec600e20`  |
| 2147   | No file  | `8ee9ec600e20`  |
| 2142   | No file  | `8ee9ec600e20`  |
| 2138   | No file  | `8ee9ec600e20`  |
| 2134   | No file  | `8ee9ec600e20`  |
| 2130   | No file  | `8ee9ec600e20`  |
| 2122   | No file  | `8ee9ec600e20`  |
| 2107   | No file  | `8ee9ec600e20`  |
| 2098   | No file  | `8ee9ec600e20`  |
| 2089   | No file  | `8ee9ec600e20`  |
| 2081   | No file  | `8ee9ec600e20`  |
| 2073   | No file  | `8ee9ec600e20`  |
| 2067   | No file  | `8ee9ec600e20`  |
| 2063   | No file  | `8ee9ec600e20`  |
| 2059   | No file  | `8ee9ec600e20`  |
| 2052   | No file  | `8ee9ec600e20`  |
| 2044   | No file  | `8ee9ec600e20`  |
| 2039   | No file  | `8ee9ec600e20`  |
| 2032   | No file  | `8ee9ec600e20`  |
| 2025   | No file  | `8ee9ec600e20`  |
| 2011   | No file  | `8ee9ec600e20`  |
| 2005   | No file  | `8ee9ec600e20`  |
| 2000   | No file  | `8ee9ec600e20`  |
| 1996   | No file  | `8ee9ec600e20`  |
| 1991   | No file  | `8ee9ec600e20`  |
| 1985   | No file  | `8ee9ec600e20`  |
| 1980   | No file  | `8ee9ec600e20`  |
| 1969   | No file  | `8ee9ec600e20`  |
| 1964   | No file  | `8ee9ec600e20`  |
| 1958   | No file  | `8ee9ec600e20`  |
| 1950   | No file  | `8ee9ec600e20`  |
| 1945   | No file  | `8ee9ec600e20`  |
| 1937   | No file  | `8ee9ec600e20`  |
| 1933   | No file  | `8ee9ec600e20`  |
| 1927   | No file  | `8ee9ec600e20`  |
| 1921   | No file  | `8ee9ec600e20`  |
| 1914   | No file  | `8ee9ec600e20`  |
| 1908   | No file  | `8ee9ec600e20`  |
| 1897   | No file  | `8ee9ec600e20`  |
| 1892   | No file  | `8ee9ec600e20`  |
| 1886   | No file  | `8ee9ec600e20`  |
| 1881   | No file  | `8ee9ec600e20`  |
| 1871   | No file  | `8ee9ec600e20`  |
| 1866   | No file  | `8ee9ec600e20`  |
| 1862   | No file  | `8ee9ec600e20`  |
| 1854   | No file  | `8ee9ec600e20`  |
| 1846   | No file  | `8ee9ec600e20`  |
| 1838   | No file  | `8ee9ec600e20`  |
| 1832   | No file  | `8ee9ec600e20`  |
| 1826   | No file  | `8ee9ec600e20`  |
| 1822   | No file  | `8ee9ec600e20`  |
| 1818   | No file  | `8ee9ec600e20`  |
| 1804   | No file  | `8ee9ec600e20`  |
| 1794   | No file  | `8ee9ec600e20`  |
| 1790   | No file  | `8ee9ec600e20`  |
| 1784   | No file  | `8ee9ec600e20`  |
| 1774   | No file  | `8ee9ec600e20`  |
| 1771   | No file  | `8ee9ec600e20`  |
| 1762   | No file  | `8ee9ec600e20`  |
| 1759   | No file  | `8ee9ec600e20`  |
| 1754   | No file  | `8ee9ec600e20`  |
| 1749   | No file  | `8ee9ec600e20`  |
| 1743   | No file  | `8ee9ec600e20`  |
| 1737   | No file  | `8ee9ec600e20`  |
| 1731   | No file  | `8ee9ec600e20`  |
| 1725   | No file  | `8ee9ec600e20`  |
| 1717   | No file  | `8ee9ec600e20`  |
| 1710   | No file  | `8ee9ec600e20`  |
| 1704   | No file  | `8ee9ec600e20`  |
| 1698   | No file  | `8ee9ec600e20`  |
| 1690   | No file  | `8ee9ec600e20`  |
| 1685   | No file  | `8ee9ec600e20`  |
| 1680   | No file  | `8ee9ec600e20`  |
| 1674   | No file  | `8ee9ec600e20`  |
| 1668   | No file  | `8ee9ec600e20`  |
| 1659   | No file  | `8ee9ec600e20`  |
| 1649   | No file  | `8ee9ec600e20`  |
| 1642   | No file  | `8ee9ec600e20`  |
| 1636   | No file  | `8ee9ec600e20`  |
| 1628   | No file  | `8ee9ec600e20`  |
| 1622   | No file  | `8ee9ec600e20`  |
| 1614   | No file  | `8ee9ec600e20`  |
| 1608   | No file  | `8ee9ec600e20`  |
| 1602   | No file  | `8ee9ec600e20`  |
| 1598   | No file  | `8ee9ec600e20`  |
| 1594   | No file  | `8ee9ec600e20`  |
| 1590   | No file  | `8ee9ec600e20`  |
| 1587   | No file  | `8ee9ec600e20`  |
| 1584   | No file  | `8ee9ec600e20`  |
| 1579   | No file  | `8ee9ec600e20`  |
| 1572   | No file  | `8ee9ec600e20`  |
| 1565   | No file  | `8ee9ec600e20`  |
| 1559   | No file  | `8ee9ec600e20`  |
| 1554   | No file  | `8ee9ec600e20`  |
| 1547   | No file  | `8ee9ec600e20`  |
| 1537   | No file  | `8ee9ec600e20`  |
| 1529   | No file  | `8ee9ec600e20`  |
| 1524   | No file  | `8ee9ec600e20`  |
| 1519   | No file  | `8ee9ec600e20`  |
| 1509   | No file  | `8ee9ec600e20`  |
| 1506   | No file  | `8ee9ec600e20`  |
| 1504   | No file  | `8ee9ec600e20`  |
| 1500   | No file  | `8ee9ec600e20`  |
| 1493   | No file  | `8ee9ec600e20`  |
| 1489   | No file  | `8ee9ec600e20`  |
| 1485   | No file  | `8ee9ec600e20`  |
| 1481   | No file  | `8ee9ec600e20`  |
| 1474   | No file  | `8ee9ec600e20`  |
| 1466   | No file  | `8ee9ec600e20`  |
| 1462   | No file  | `8ee9ec600e20`  |
| 1459   | No file  | `8ee9ec600e20`  |
| 1453   | No file  | `8ee9ec600e20`  |
| 1450   | No file  | `8ee9ec600e20`  |
| 1445   | No file  | `8ee9ec600e20`  |
| 1439   | No file  | `8ee9ec600e20`  |
| 1433   | No file  | `8ee9ec600e20`  |
| 1430   | No file  | `8ee9ec600e20`  |
| 1426   | No file  | `8ee9ec600e20`  |
| 1421   | No file  | `8ee9ec600e20`  |
| 1417   | No file  | `8ee9ec600e20`  |
| 1416   | No file  | `8ee9ec600e20`  |
| 1409   | No file  | `8ee9ec600e20`  |
| 1405   | No file  | `8ee9ec600e20`  |
| 1401   | No file  | `8ee9ec600e20`  |
| 1396   | No file  | `8ee9ec600e20`  |
| 1391   | No file  | `8ee9ec600e20`  |
| 1390   | No file  | `8ee9ec600e20`  |
| 1386   | No file  | `8ee9ec600e20`  |
| 1381   | No file  | `8ee9ec600e20`  |
| 1379   | No file  | `8ee9ec600e20`  |
| 1372   | No file  | `8ee9ec600e20`  |
| 1366   | No file  | `8ee9ec600e20`  |
| 1364   | No file  | `8ee9ec600e20`  |
| 1363   | No file  | `8ee9ec600e20`  |
| 1360   | No file  | `8ee9ec600e20`  |
| 1358   | No file  | `8ee9ec600e20`  |
| 1355   | No file  | `8ee9ec600e20`  |
| 1351   | No file  | `8ee9ec600e20`  |
| 1348   | No file  | `8ee9ec600e20`  |
| 1346   | No file  | `8ee9ec600e20`  |
| 1341   | No file  | `8ee9ec600e20`  |
| 1340   | No file  | `8ee9ec600e20`  |
| 1338   | No file  | `8ee9ec600e20`  |
| 1335   | No file  | `8ee9ec600e20`  |
| 1333   | No file  | `8ee9ec600e20`  |
| 1329   | No file  | `8ee9ec600e20`  |
| 1327   | No file  | `8ee9ec600e20`  |
| 1324   | No file  | `8ee9ec600e20`  |
| 1321   | No file  | `8ee9ec600e20`  |
| 1319   | No file  | `8ee9ec600e20`  |
| 1318   | No file  | `8ee9ec600e20`  |
| 1316   | No file  | `8ee9ec600e20`  |
| 1313   | No file  | `8ee9ec600e20`  |
| 1311   | No file  | `8ee9ec600e20`  |
| 1309   | No file  | `8ee9ec600e20`  |
| 1304   | No file  | `8ee9ec600e20`  |
| 1292   | No file  | `8ee9ec600e20`  |
| 1286   | No file  | `8ee9ec600e20`  |
| 1280   | No file  | `8ee9ec600e20`  |
| 1276   | No file  | `8ee9ec600e20`  |
| 1267   | No file  | `8ee9ec600e20`  |
| 1261   | No file  | `8ee9ec600e20`  |
| 1256   | No file  | `8ee9ec600e20`  |
| 1250   | No file  | `8ee9ec600e20`  |
| 1246   | No file  | `8ee9ec600e20`  |
| 1239   | No file  | `8ee9ec600e20`  |
| 1230   | No file  | `8ee9ec600e20`  |
| 1226   | No file  | `8ee9ec600e20`  |
| 1220   | No file  | `8ee9ec600e20`  |
| 1217   | No file  | `8ee9ec600e20`  |
| 1211   | No file  | `8ee9ec600e20`  |
| 1210   | No file  | `8ee9ec600e20`  |
| 1208   | No file  | `8ee9ec600e20`  |
| 1203   | No file  | `8ee9ec600e20`  |
| 1197   | No file  | `8ee9ec600e20`  |
| 1194   | No file  | `8ee9ec600e20`  |
| 1192   | No file  | `8ee9ec600e20`  |
| 1187   | No file  | `8ee9ec600e20`  |
| 1183   | No file  | `8ee9ec600e20`  |
| 1177   | No file  | `8ee9ec600e20`  |
| 1173   | No file  | `8ee9ec600e20`  |
| 1167   | No file  | `8ee9ec600e20`  |
| 1164   | No file  | `8ee9ec600e20`  |
| 1156   | No file  | `8ee9ec600e20`  |
| 1149   | No file  | `8ee9ec600e20`  |
| 1144   | No file  | `8ee9ec600e20`  |
| 1137   | No file  | `8ee9ec600e20`  |
| 1132   | No file  | `8ee9ec600e20`  |
| 1127   | No file  | `8ee9ec600e20`  |
| 1122   | No file  | `8ee9ec600e20`  |
| 1118   | No file  | `8ee9ec600e20`  |
| 1114   | No file  | `8ee9ec600e20`  |
| 1109   | No file  | `8ee9ec600e20`  |
| 1102   | No file  | `8ee9ec600e20`  |
| 1096   | No file  | `8ee9ec600e20`  |
| 1088   | No file  | `8ee9ec600e20`  |
| 1081   | No file  | `8ee9ec600e20`  |
| 1076   | No file  | `8ee9ec600e20`  |
| 1069   | No file  | `8ee9ec600e20`  |
| 1064   | No file  | `8ee9ec600e20`  |
| 1058   | No file  | `8ee9ec600e20`  |
| 1051   | No file  | `8ee9ec600e20`  |
| 1044   | No file  | `8ee9ec600e20`  |
| 1036   | No file  | `8ee9ec600e20`  |
| 1026   | No file  | `8ee9ec600e20`  |
| 1016   | No file  | `8ee9ec600e20`  |
| 1009   | No file  | `8ee9ec600e20`  |
| 1005   | No file  | `8ee9ec600e20`  |
| 1000   | No file  | `8ee9ec600e20`  |
| 998    | No file  | `8ee9ec600e20`  |
| 990    | No file  | `8ee9ec600e20`  |
| 979    | No file  | `8ee9ec600e20`  |
| 972    | No file  | `8ee9ec600e20`  |
| 963    | No file  | `8ee9ec600e20`  |
| 955    | No file  | `8ee9ec600e20`  |
| 946    | No file  | `8ee9ec600e20`  |
| 938    | No file  | `8ee9ec600e20`  |
| 927    | No file  | `8ee9ec600e20`  |
| 911    | No file  | `8ee9ec600e20`  |
| 904    | No file  | `8ee9ec600e20`  |
| 899    | No file  | `8ee9ec600e20`  |
| 894    | No file  | `8ee9ec600e20`  |
| 885    | No file  | `8ee9ec600e20`  |
| 879    | No file  | `8ee9ec600e20`  |
| 872    | No file  | `8ee9ec600e20`  |
| 864    | No file  | `8ee9ec600e20`  |
| 855    | No file  | `8ee9ec600e20`  |
| 853    | No file  | `8ee9ec600e20`  |
| 845    | No file  | `8ee9ec600e20`  |
| 837    | No file  | `8ee9ec600e20`  |
| 829    | No file  | `8ee9ec600e20`  |
| 822    | No file  | `8ee9ec600e20`  |
| 814    | No file  | `8ee9ec600e20`  |
| 805    | No file  | `8ee9ec600e20`  |
| 794    | No file  | `8ee9ec600e20`  |
| 787    | No file  | `8ee9ec600e20`  |
| 780    | No file  | `8ee9ec600e20`  |
| 771    | No file  | `8ee9ec600e20`  |
| 760    | No file  | `8ee9ec600e20`  |
| 748    | No file  | `8ee9ec600e20`  |
| 741    | No file  | `8ee9ec600e20`  |
| 736    | No file  | `8ee9ec600e20`  |
| 731    | No file  | `8ee9ec600e20`  |
| 723    | No file  | `8ee9ec600e20`  |
| 711    | No file  | `8ee9ec600e20`  |
| 707    | No file  | `8ee9ec600e20`  |
| 697    | No file  | `8ee9ec600e20`  |
| 689    | No file  | `8ee9ec600e20`  |
| 683    | No file  | `8ee9ec600e20`  |
| 678    | No file  | `8ee9ec600e20`  |
| 670    | No file  | `8ee9ec600e20`  |
| 661    | No file  | `8ee9ec600e20`  |
| 656    | No file  | `8ee9ec600e20`  |
| 652    | No file  | `8ee9ec600e20`  |
| 643    | No file  | `8ee9ec600e20`  |
| 637    | No file  | `8ee9ec600e20`  |
| 630    | No file  | `8ee9ec600e20`  |
| 627    | No file  | `8ee9ec600e20`  |
| 621    | No file  | `8ee9ec600e20`  |
| 617    | No file  | `8ee9ec600e20`  |
| 615    | No file  | `8ee9ec600e20`  |
| 606    | No file  | `8ee9ec600e20`  |
| 599    | No file  | `8ee9ec600e20`  |
| 592    | No file  | `8ee9ec600e20`  |
| 586    | No file  | `8ee9ec600e20`  |
| 577    | No file  | `8ee9ec600e20`  |
| 569    | No file  | `8ee9ec600e20`  |
| 561    | No file  | `8ee9ec600e20`  |
| 554    | No file  | `8ee9ec600e20`  |
| 542    | No file  | `8ee9ec600e20`  |
| 532    | No file  | `8ee9ec600e20`  |
| 531    | No file  | `8ee9ec600e20`  |
| 526    | No file  | `8ee9ec600e20`  |
| 521    | No file  | `8ee9ec600e20`  |
| 517    | No file  | `8ee9ec600e20`  |
| 510    | No file  | `8ee9ec600e20`  |
| 508    | No file  | `8ee9ec600e20`  |
| 504    | No file  | `8ee9ec600e20`  |
| 497    | No file  | `8ee9ec600e20`  |
| 491    | No file  | `8ee9ec600e20`  |
| 485    | No file  | `8ee9ec600e20`  |
| 478    | No file  | `8ee9ec600e20`  |
| 472    | No file  | `8ee9ec600e20`  |
| 466    | No file  | `8ee9ec600e20`  |
| 457    | No file  | `8ee9ec600e20`  |
| 452    | No file  | `8ee9ec600e20`  |
| 449    | No file  | `8ee9ec600e20`  |
| 435    | No file  | `8ee9ec600e20`  |

<!-- versions:end -->

## Companion Files

None. The handler reads the `MESH_KEY_ITEMS` lookup index, built from
`itemenchant.dbss` and `itemenchantoffset.dbss`, for the items that wear
each mesh.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type           | Field     | Notes                                               |
| ------- | -------------- | --------- | --------------------------------------------------- |
| `+0x00` | u32            | row_count | Number of meshes; no PABR magic, no string table    |
| `+0x04` | Row[row_count] | rows      | See Row; in no key order, the last row ends the file |

### Row (variable: 33 bytes + mesh and effect file text)

| Offset                 | Type | Field                  | Notes                                                                                     |
| ---------------------- | ---- | ---------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00`                | str8 | mesh_file              | Lowercase `.pac` path under `character/model/`, e.g. `1_pc/1_phm/weapon/1_onehandsword/phm_01_ohs_0017_r.pac` |
| `mesh_file+0x00`       | str8 | effect_file            | Empty on most rows; `0` on 542 mount, wagon, ship and tent meshes (`4_riding/`) and 3 others, `O_FishingRod_01A` and similar on 212 fishing rods and floats (`weapon/0_com/`) |
| `effect_file+0x00`     | u64  | last_used_tick         | When the client last looked the mesh up, set while it runs. `0` on every row (clients 3052, 3381, 3483 and 3537), see Field Names |
| `effect_file+0x08`     | u32  | mesh_key               | Item mesh key, unique per row; the `item_mesh_key` of `itemenchant.dbss`                  |
| `effect_file+0x0C`     | u8   | weapon_material        | Weapon material; set only on `weapon/` meshes (see Materials)                             |
| `effect_file+0x0D`     | u8   | weapon_material_convert_key | `1` on 11 rows, `0` on the rest (clients 3483 and 3537)                              |
| `effect_file+0x0E`     | u8   | armor_material         | Armor material; also set on shields (see Materials)                                       |
| `effect_file+0x0F`     | u8   | adult                  | Age rating: `0` all ages, `1` age 19 and over (see Field Names)                           |
| `effect_file+0x10`     | u8   | effects_change_type    | `1` when `itemeffectchange.dbss` has a model per enhancement level for the mesh, else `0` |

## Layout 1

The row has no `weapon_material` and no `weapon_material_convert_key`. Only the
Row differs from Layout 2.

### Row (variable: 31 bytes + mesh and effect file text)

| Offset             | Type | Field                  | Notes |
| ------------------ | ---- | ---------------------- | ----- |
| `+0x00`            | str8 | mesh_file              |       |
| `mesh_file+0x00`   | str8 | effect_file            |       |
| `effect_file+0x00` | u64  | last_used_tick         | When the client last looked the mesh up, set while it runs. `0` on every row (clients 3052, 3381, 3483 and 3537), see Field Names |
| `effect_file+0x08` | u32  | mesh_key               |       |
| `effect_file+0x0C` | u8   | armor_material         |       |
| `effect_file+0x0D` | u8   | adult                  |       |
| `effect_file+0x0E` | u8   | effects_change_type    |       |

## Field Names

The names come from the `Item_Mesh_Table` sheet of the version 1784 server
datasheets, matched by `Index` against `mesh_key`. The sheet shares 14,593
of its 14,599 keys with the 25,749 rows of client 3483:

| Field                 | Column              | Same value on                    |
| --------------------- | ------------------- | -------------------------------- |
| `mesh_key`            | `Index`             | 14,593 shared keys               |
| `mesh_file`           | `UseMeshFile`       | 14,093 (compared in lower case)  |
| `effect_file`         | `UseEffectFile`     | 14,587 (`<null>` read as empty)  |
| `weapon_material`     | `WeaponMaterial`    | 14,517                           |
| `armor_material`      | `ArmorMaterial`     | 14,396                           |
| `adult`               | `Adult`             | 14,563                           |
| `effects_change_type` | `EffectsChangeType` | 14,462                           |

Most misses are reworked rows: all 76 `weapon_material` misses and 174 of
the 197 `armor_material` misses sit on rows whose `mesh_file` changed
since the sheet (`phm_02_hand_0012.pac` became `phm_02_hand_0013.pac`
on key 48035). The 2016 `gc::ItemMeshStaticStatus` has the members
`_key`, `_useMeshFile`, `_weaponMaterial`, `_armorMaterial` and
`_useEffectFile`, which fit the same names.

The developer comments on the sheet give the meanings: `Adult` is `0` for
all ages, `1` for age 19 and over, `2` for 15 to under 19 and `3` for 15
and over; client 3483 uses `0` and `1` only, with `1` on 842 rows, all
under `armor/38_underwear/`. `EffectsChangeType` says whether the mesh
gets an effect per enhancement level, which then needs a row in the
`EffectsChange` sheet, the source of `itemeffectchange.dbss`. On client
3483 `effects_change_type` is `1` on 617 rows: the 596 mesh keys of
`itemeffectchange.dbss` and 21 more.

The sheet has two more string columns, `BoneName` and `BoneFileName`
(`Bip_Weapon_R_Attach_In` and `1_PC/0_Item/Bip_Weapon.pab` on weapons),
and two more numbers, `WeaponMaterialConvertKey` and
`IsDevelopingContents`, both `0` on every sheet row. Neither bone column
has a non-empty match in the file.

The values cannot place `weapon_material_convert_key`, so its name comes from
the game code of client 1784: the loader of the sheet stores
`WeaponMaterialConvertKey` between `WeaponMaterial` and `ArmorMaterial`, and
the reader of `itemmesh.dbss` fills the same place from the byte between the
two materials. The byte sits between them here too. The developer comment
calls it the key of the weapon draw sound. It is `1` on the 11 upper-body
meshes with keys `44622`, `44625`, `44628`, `44631`, `44635`, `44639`,
`44643`, `44649`, `44653`, `44657` and `44661` (client 3537).

`last_used_tick` has no column either. The mesh struct in the game code of
client 1784 holds, in this order, the mesh file, the effect file, a u64, the
key, the weapon material, its convert key, the armor material, the age rating
and the effect flag. That is the order of the row here, where client 1784's
`itemmesh.dbss` leaves the u64 out. The client sets the u64 to `0` when it loads
a mesh and to the milliseconds since the PC started (`GetTickCount64`) each time
it looks the mesh up, so the file has nothing to store in it. Earlier versions of
this doc called it `unknown_effect_file_00`.

## Materials

The values of client 3483, with the model folders that hold most of each.
No 2016 enum names them.

| `weapon_material` | Rows | Folders                                                         |
| ----------------- | ---- | --------------------------------------------------------------- |
| 2                 | 288  | `32_dagger`, `55_shuriken`, `99_dagger`, `56_darts`             |
| 3                 | 665  | `30_elblade`, `1_onehandsword`, `35_blade`, `80_ironmace`       |
| 8                 | 153  | `36_shotbow`, `31_onehandbow`, `77_crossbow`                    |
| 13                | 182  | `8_shield`, `93_ncl`, `81_towershield`, `96_cos`                |
| 14                | 106  | `28_enchantarm`, `66_armlet`, `65_gauntlet`                     |
| 15                | 446  | `6_staff`, `98_staff`, `59_orb`, `65_gauntlet`, `77_crossbow`   |
| 18                | 136  | `29_doubleax`, `89_onehandaxe`, `90_polearm`, `86_shamshir`     |
| 21                | 132  | `38_scythe`, `57_chakram`, `94_czo`, `100_kjm`                  |
| 29                | 73   | `43_twinsword`, `58_katana`, `64_darksword`                     |
| 36                | 129  | `69_kusarigama`, `70_shotblade`, `86_shamshir`, `87_vajra`      |

Values `11`, `12`, `17`, `22`, `23`, `30` to `33` and `57` hold fewer
than 50 rows each. `0` holds the other 23,204 rows: every armor, costume
and `4_riding/` mesh and 1,746 of the 4,291 `weapon/` meshes.

| `armor_material` | Rows  | Folders                                                    |
| ---------------- | ----- | ---------------------------------------------------------- |
| 1                | 3,433 | `armor/9_upperbody`, `armor/39_earring`, `armor/40_glasses`, `armor/13_hel` |
| 2                | 856   | `armor/9_upperbody`, `event_costume`                       |
| 4                | 799   | `armor/9_upperbody`, `armor/10_lowerbody`, `armor/12_foot` |
| 18 to 20         | 212   | `weapon/8_shield`, `weapon/93_ncl`, `weapon/81_towershield` |
| 46 to 48         | 59    | `armor/9_upperbody`                                        |

`0` holds the other 20,390 rows.

## Notes

- 25,125 of the 25,749 `mesh_file` paths are files under
  `character/model/` in the client 3483 PAZ; the other 624 (617 under
  `1_pc/`, 7 under `4_riding/`) are not. 1,350 rows repeat a path another
  row holds.
- `mesh_key` runs from `101` to `336075`. All 22,859 distinct
  `item_mesh_key` values of `itemenchant.dbss` on client 3483 are keys
  here; 2,890 keys are worn by no item.
- Layout 1 and Layout 2 agree on every shared key: on the 19,935 keys
  clients 3381 and 3483 share, `mesh_file`, `effect_file`,
  `armor_material`, `adult` and `effects_change_type` are the same. 4,531
  keys of client 3381 are gone on client 3483, and each of their paths is
  there under another key (`4465` became `70001`); client 3381 keys run up
  to `16821877`.
- Clients up to 3045 have no `itemmeshstaticstatus.bss`. They hold the table
  as [`itemmesh.dbss`](../dbss/itemmesh_dbss.md) with the index
  `itemmeshoffset.dbss`, without `last_used_tick`.
- The handler (`_bss/itemmeshstaticstatus/`) shows one row per mesh: the
  key, the items that wear it (from the `MESH_KEY_ITEMS` lookup index), the
  model path, the effect file and the five numbers.
