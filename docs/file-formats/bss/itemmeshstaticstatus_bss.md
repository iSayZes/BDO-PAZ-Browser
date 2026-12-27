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

| Layout | File                       | Known               | Unknown           |
| ------ | -------------------------- | ------------------- | ----------------- |
| 2      | `itemmeshstaticstatus.bss` | 1,918,830 B (90.2%) | 208,256 B (9.8%)  |
| 1      | `itemmeshstaticstatus.bss` | 1,755,968 B (90.0%) | 195,728 B (10.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `fef844ec7ef7`  |
| 3537   | Layout 2 | `fef844ec7ef7`  |
| 3483   | Layout 2 | `fef844ec7ef7`  |
| 3482   | Layout 2 | `fef844ec7ef7`  |
| 3474   | Layout 2 | `fef844ec7ef7`  |
| 3473   | Layout 2 | `fef844ec7ef7`  |
| 3464   | Layout 2 | `fef844ec7ef7`  |
| 3458   | Layout 2 | `fef844ec7ef7`  |
| 3454   | Layout 2 | `fef844ec7ef7`  |
| 3444   | Layout 2 | `fef844ec7ef7`  |
| 3435   | Layout 2 | `fef844ec7ef7`  |
| 3426   | Layout 2 | `fef844ec7ef7`  |
| 3418   | Layout 2 | `fef844ec7ef7`  |
| 3412   | Layout 2 | `fef844ec7ef7`  |
| 3402   | Layout 2 | `fef844ec7ef7`  |
| 3396   | Layout 2 | `fef844ec7ef7`  |
| 3387   | Layout 2 | `fef844ec7ef7`  |
| 3381   | Layout 1 | `fef844ec7ef7`  |
| 3373   | Layout 1 | `fef844ec7ef7`  |
| 3364   | Layout 1 | `fef844ec7ef7`  |
| 3356   | Layout 1 | `fef844ec7ef7`  |
| 3349   | Layout 1 | `fef844ec7ef7`  |
| 3342   | Layout 1 | `fef844ec7ef7`  |
| 3335   | Layout 1 | `fef844ec7ef7`  |
| 3326   | Layout 1 | `fef844ec7ef7`  |
| 3321   | Layout 1 | `fef844ec7ef7`  |
| 3314   | Layout 1 | `fef844ec7ef7`  |
| 3303   | Layout 1 | `fef844ec7ef7`  |
| 3302   | Layout 1 | `fef844ec7ef7`  |
| 3293   | Layout 1 | `fef844ec7ef7`  |
| 3283   | Layout 1 | `fef844ec7ef7`  |
| 3275   | Layout 1 | `fef844ec7ef7`  |
| 3267   | Layout 1 | `fef844ec7ef7`  |
| 3258   | Layout 1 | `fef844ec7ef7`  |
| 3251   | Layout 1 | `fef844ec7ef7`  |
| 3242   | Layout 1 | `fef844ec7ef7`  |
| 3235   | Layout 1 | `fef844ec7ef7`  |
| 3229   | Layout 1 | `fef844ec7ef7`  |
| 3212   | Layout 1 | `fef844ec7ef7`  |
| 3203   | Layout 1 | `fef844ec7ef7`  |
| 3193   | Layout 1 | `fef844ec7ef7`  |
| 3186   | Layout 1 | `fef844ec7ef7`  |
| 3177   | Layout 1 | `fef844ec7ef7`  |
| 3169   | Layout 1 | `fef844ec7ef7`  |
| 3158   | Layout 1 | `fef844ec7ef7`  |
| 3151   | Layout 1 | `fef844ec7ef7`  |
| 3144   | Layout 1 | `fef844ec7ef7`  |
| 3133   | Layout 1 | `fef844ec7ef7`  |
| 3125   | Layout 1 | `fef844ec7ef7`  |
| 3118   | Layout 1 | `fef844ec7ef7`  |
| 3111   | Layout 1 | `fef844ec7ef7`  |
| 3103   | Layout 1 | `fef844ec7ef7`  |
| 3095   | Layout 1 | `fef844ec7ef7`  |
| 3086   | Layout 1 | `fef844ec7ef7`  |
| 3072   | Layout 1 | `fef844ec7ef7`  |
| 3062   | Layout 1 | `fef844ec7ef7`  |
| 3052   | Layout 1 | `fef844ec7ef7`  |
| 3045   | No file  | `fef844ec7ef7`  |
| 3037   | No file  | `fef844ec7ef7`  |
| 3030   | No file  | `fef844ec7ef7`  |
| 3021   | No file  | `fef844ec7ef7`  |
| 3012   | No file  | `fef844ec7ef7`  |
| 3002   | No file  | `fef844ec7ef7`  |
| 2995   | No file  | `fef844ec7ef7`  |
| 2987   | No file  | `fef844ec7ef7`  |
| 2978   | No file  | `fef844ec7ef7`  |
| 2970   | No file  | `fef844ec7ef7`  |
| 2959   | No file  | `fef844ec7ef7`  |
| 2951   | No file  | `fef844ec7ef7`  |
| 2942   | No file  | `fef844ec7ef7`  |
| 2935   | No file  | `fef844ec7ef7`  |
| 2932   | No file  | `fef844ec7ef7`  |
| 2923   | No file  | `fef844ec7ef7`  |
| 2919   | No file  | `fef844ec7ef7`  |
| 2907   | No file  | `fef844ec7ef7`  |
| 2900   | No file  | `fef844ec7ef7`  |
| 2891   | No file  | `fef844ec7ef7`  |
| 2882   | No file  | `fef844ec7ef7`  |
| 2872   | No file  | `fef844ec7ef7`  |
| 2863   | No file  | `fef844ec7ef7`  |
| 2855   | No file  | `fef844ec7ef7`  |
| 2849   | No file  | `fef844ec7ef7`  |
| 2844   | No file  | `fef844ec7ef7`  |
| 2834   | No file  | `fef844ec7ef7`  |
| 2825   | No file  | `fef844ec7ef7`  |
| 2819   | No file  | `fef844ec7ef7`  |
| 2811   | No file  | `fef844ec7ef7`  |
| 2803   | No file  | `fef844ec7ef7`  |
| 2794   | No file  | `fef844ec7ef7`  |
| 2783   | No file  | `fef844ec7ef7`  |
| 2774   | No file  | `fef844ec7ef7`  |
| 2765   | No file  | `fef844ec7ef7`  |
| 2756   | No file  | `fef844ec7ef7`  |
| 2750   | No file  | `fef844ec7ef7`  |
| 2743   | No file  | `fef844ec7ef7`  |
| 2736   | No file  | `fef844ec7ef7`  |
| 2726   | No file  | `fef844ec7ef7`  |
| 2717   | No file  | `fef844ec7ef7`  |
| 2709   | No file  | `fef844ec7ef7`  |
| 2703   | No file  | `fef844ec7ef7`  |
| 2695   | No file  | `fef844ec7ef7`  |
| 2684   | No file  | `fef844ec7ef7`  |
| 2672   | No file  | `fef844ec7ef7`  |
| 2665   | No file  | `fef844ec7ef7`  |
| 2657   | No file  | `fef844ec7ef7`  |
| 2649   | No file  | `fef844ec7ef7`  |
| 2644   | No file  | `fef844ec7ef7`  |
| 2637   | No file  | `fef844ec7ef7`  |
| 2629   | No file  | `fef844ec7ef7`  |
| 2619   | No file  | `fef844ec7ef7`  |
| 2612   | No file  | `fef844ec7ef7`  |
| 2606   | No file  | `fef844ec7ef7`  |
| 2602   | No file  | `fef844ec7ef7`  |
| 2601   | No file  | `fef844ec7ef7`  |
| 2592   | No file  | `fef844ec7ef7`  |
| 2583   | No file  | `fef844ec7ef7`  |
| 2575   | No file  | `fef844ec7ef7`  |
| 2567   | No file  | `fef844ec7ef7`  |
| 2560   | No file  | `fef844ec7ef7`  |
| 2553   | No file  | `fef844ec7ef7`  |
| 2545   | No file  | `fef844ec7ef7`  |
| 2538   | No file  | `fef844ec7ef7`  |
| 2529   | No file  | `fef844ec7ef7`  |
| 2519   | No file  | `fef844ec7ef7`  |
| 2513   | No file  | `fef844ec7ef7`  |
| 2510   | No file  | `fef844ec7ef7`  |
| 2507   | No file  | `fef844ec7ef7`  |
| 2503   | No file  | `fef844ec7ef7`  |
| 2498   | No file  | `fef844ec7ef7`  |
| 2492   | No file  | `fef844ec7ef7`  |
| 2487   | No file  | `fef844ec7ef7`  |
| 2480   | No file  | `fef844ec7ef7`  |
| 2474   | No file  | `fef844ec7ef7`  |
| 2468   | No file  | `fef844ec7ef7`  |
| 2460   | No file  | `fef844ec7ef7`  |
| 2453   | No file  | `fef844ec7ef7`  |
| 2444   | No file  | `fef844ec7ef7`  |
| 2438   | No file  | `fef844ec7ef7`  |
| 2434   | No file  | `fef844ec7ef7`  |
| 2429   | No file  | `fef844ec7ef7`  |
| 2421   | No file  | `fef844ec7ef7`  |
| 2414   | No file  | `fef844ec7ef7`  |
| 2407   | No file  | `fef844ec7ef7`  |
| 2401   | No file  | `fef844ec7ef7`  |
| 2397   | No file  | `fef844ec7ef7`  |
| 2393   | No file  | `fef844ec7ef7`  |
| 2384   | No file  | `fef844ec7ef7`  |
| 2378   | No file  | `fef844ec7ef7`  |
| 2372   | No file  | `fef844ec7ef7`  |
| 2358   | No file  | `fef844ec7ef7`  |
| 2352   | No file  | `fef844ec7ef7`  |
| 2347   | No file  | `fef844ec7ef7`  |
| 2343   | No file  | `fef844ec7ef7`  |
| 2335   | No file  | `fef844ec7ef7`  |
| 2327   | No file  | `fef844ec7ef7`  |
| 2324   | No file  | `fef844ec7ef7`  |
| 2319   | No file  | `fef844ec7ef7`  |
| 2313   | No file  | `fef844ec7ef7`  |
| 2308   | No file  | `fef844ec7ef7`  |
| 2302   | No file  | `fef844ec7ef7`  |
| 2295   | No file  | `fef844ec7ef7`  |
| 2290   | No file  | `fef844ec7ef7`  |
| 2284   | No file  | `fef844ec7ef7`  |
| 2276   | No file  | `fef844ec7ef7`  |
| 2269   | No file  | `fef844ec7ef7`  |
| 2259   | No file  | `fef844ec7ef7`  |
| 2250   | No file  | `fef844ec7ef7`  |
| 2243   | No file  | `fef844ec7ef7`  |
| 2235   | No file  | `fef844ec7ef7`  |
| 2229   | No file  | `fef844ec7ef7`  |
| 2224   | No file  | `fef844ec7ef7`  |
| 2218   | No file  | `fef844ec7ef7`  |
| 2215   | No file  | `fef844ec7ef7`  |
| 2207   | No file  | `fef844ec7ef7`  |
| 2203   | No file  | `fef844ec7ef7`  |
| 2196   | No file  | `fef844ec7ef7`  |
| 2192   | No file  | `fef844ec7ef7`  |
| 2189   | No file  | `fef844ec7ef7`  |
| 2183   | No file  | `fef844ec7ef7`  |
| 2179   | No file  | `fef844ec7ef7`  |
| 2171   | No file  | `fef844ec7ef7`  |
| 2163   | No file  | `fef844ec7ef7`  |
| 2156   | No file  | `fef844ec7ef7`  |
| 2151   | No file  | `fef844ec7ef7`  |
| 2147   | No file  | `fef844ec7ef7`  |
| 2142   | No file  | `fef844ec7ef7`  |
| 2138   | No file  | `fef844ec7ef7`  |
| 2134   | No file  | `fef844ec7ef7`  |
| 2130   | No file  | `fef844ec7ef7`  |
| 2122   | No file  | `fef844ec7ef7`  |
| 2107   | No file  | `fef844ec7ef7`  |
| 2098   | No file  | `fef844ec7ef7`  |
| 2089   | No file  | `fef844ec7ef7`  |
| 2081   | No file  | `fef844ec7ef7`  |
| 2073   | No file  | `fef844ec7ef7`  |
| 2067   | No file  | `fef844ec7ef7`  |
| 2063   | No file  | `fef844ec7ef7`  |
| 2059   | No file  | `fef844ec7ef7`  |
| 2052   | No file  | `fef844ec7ef7`  |
| 2044   | No file  | `fef844ec7ef7`  |
| 2039   | No file  | `fef844ec7ef7`  |
| 2032   | No file  | `fef844ec7ef7`  |
| 2025   | No file  | `fef844ec7ef7`  |
| 2011   | No file  | `fef844ec7ef7`  |
| 2005   | No file  | `fef844ec7ef7`  |
| 2000   | No file  | `fef844ec7ef7`  |
| 1996   | No file  | `fef844ec7ef7`  |
| 1991   | No file  | `fef844ec7ef7`  |
| 1985   | No file  | `fef844ec7ef7`  |
| 1980   | No file  | `fef844ec7ef7`  |
| 1969   | No file  | `fef844ec7ef7`  |
| 1964   | No file  | `fef844ec7ef7`  |
| 1958   | No file  | `fef844ec7ef7`  |
| 1950   | No file  | `fef844ec7ef7`  |
| 1945   | No file  | `fef844ec7ef7`  |
| 1937   | No file  | `fef844ec7ef7`  |
| 1933   | No file  | `fef844ec7ef7`  |
| 1927   | No file  | `fef844ec7ef7`  |
| 1921   | No file  | `fef844ec7ef7`  |
| 1914   | No file  | `fef844ec7ef7`  |
| 1908   | No file  | `fef844ec7ef7`  |
| 1897   | No file  | `fef844ec7ef7`  |
| 1892   | No file  | `fef844ec7ef7`  |
| 1886   | No file  | `fef844ec7ef7`  |
| 1881   | No file  | `fef844ec7ef7`  |
| 1871   | No file  | `fef844ec7ef7`  |
| 1866   | No file  | `fef844ec7ef7`  |
| 1862   | No file  | `fef844ec7ef7`  |
| 1854   | No file  | `fef844ec7ef7`  |
| 1846   | No file  | `fef844ec7ef7`  |
| 1838   | No file  | `fef844ec7ef7`  |
| 1832   | No file  | `fef844ec7ef7`  |
| 1826   | No file  | `fef844ec7ef7`  |
| 1822   | No file  | `fef844ec7ef7`  |
| 1818   | No file  | `fef844ec7ef7`  |
| 1804   | No file  | `fef844ec7ef7`  |
| 1794   | No file  | `fef844ec7ef7`  |
| 1790   | No file  | `fef844ec7ef7`  |
| 1784   | No file  | `fef844ec7ef7`  |
| 1774   | No file  | `fef844ec7ef7`  |
| 1771   | No file  | `fef844ec7ef7`  |
| 1762   | No file  | `fef844ec7ef7`  |
| 1759   | No file  | `fef844ec7ef7`  |
| 1754   | No file  | `fef844ec7ef7`  |
| 1749   | No file  | `fef844ec7ef7`  |
| 1743   | No file  | `fef844ec7ef7`  |
| 1737   | No file  | `fef844ec7ef7`  |
| 1731   | No file  | `fef844ec7ef7`  |
| 1725   | No file  | `fef844ec7ef7`  |
| 1717   | No file  | `fef844ec7ef7`  |
| 1710   | No file  | `fef844ec7ef7`  |
| 1704   | No file  | `fef844ec7ef7`  |
| 1698   | No file  | `fef844ec7ef7`  |
| 1690   | No file  | `fef844ec7ef7`  |
| 1685   | No file  | `fef844ec7ef7`  |
| 1680   | No file  | `fef844ec7ef7`  |
| 1674   | No file  | `fef844ec7ef7`  |
| 1668   | No file  | `fef844ec7ef7`  |
| 1659   | No file  | `fef844ec7ef7`  |
| 1649   | No file  | `fef844ec7ef7`  |
| 1642   | No file  | `fef844ec7ef7`  |
| 1636   | No file  | `fef844ec7ef7`  |
| 1628   | No file  | `fef844ec7ef7`  |
| 1622   | No file  | `fef844ec7ef7`  |
| 1614   | No file  | `fef844ec7ef7`  |
| 1608   | No file  | `fef844ec7ef7`  |
| 1602   | No file  | `fef844ec7ef7`  |
| 1598   | No file  | `fef844ec7ef7`  |
| 1594   | No file  | `fef844ec7ef7`  |
| 1590   | No file  | `fef844ec7ef7`  |
| 1587   | No file  | `fef844ec7ef7`  |
| 1584   | No file  | `fef844ec7ef7`  |
| 1579   | No file  | `fef844ec7ef7`  |
| 1572   | No file  | `fef844ec7ef7`  |
| 1565   | No file  | `fef844ec7ef7`  |
| 1559   | No file  | `fef844ec7ef7`  |
| 1554   | No file  | `fef844ec7ef7`  |
| 1547   | No file  | `fef844ec7ef7`  |
| 1537   | No file  | `fef844ec7ef7`  |
| 1529   | No file  | `fef844ec7ef7`  |
| 1524   | No file  | `fef844ec7ef7`  |
| 1519   | No file  | `fef844ec7ef7`  |
| 1509   | No file  | `fef844ec7ef7`  |
| 1506   | No file  | `fef844ec7ef7`  |
| 1504   | No file  | `fef844ec7ef7`  |
| 1500   | No file  | `fef844ec7ef7`  |
| 1493   | No file  | `fef844ec7ef7`  |
| 1489   | No file  | `fef844ec7ef7`  |
| 1485   | No file  | `fef844ec7ef7`  |
| 1481   | No file  | `fef844ec7ef7`  |
| 1474   | No file  | `fef844ec7ef7`  |
| 1466   | No file  | `fef844ec7ef7`  |
| 1462   | No file  | `fef844ec7ef7`  |
| 1459   | No file  | `fef844ec7ef7`  |
| 1453   | No file  | `fef844ec7ef7`  |
| 1450   | No file  | `fef844ec7ef7`  |
| 1445   | No file  | `fef844ec7ef7`  |
| 1439   | No file  | `fef844ec7ef7`  |
| 1433   | No file  | `fef844ec7ef7`  |
| 1430   | No file  | `fef844ec7ef7`  |
| 1426   | No file  | `fef844ec7ef7`  |
| 1421   | No file  | `fef844ec7ef7`  |
| 1417   | No file  | `fef844ec7ef7`  |
| 1416   | No file  | `fef844ec7ef7`  |
| 1409   | No file  | `fef844ec7ef7`  |
| 1405   | No file  | `fef844ec7ef7`  |
| 1401   | No file  | `fef844ec7ef7`  |
| 1396   | No file  | `fef844ec7ef7`  |
| 1391   | No file  | `fef844ec7ef7`  |
| 1390   | No file  | `fef844ec7ef7`  |
| 1386   | No file  | `fef844ec7ef7`  |
| 1381   | No file  | `fef844ec7ef7`  |
| 1379   | No file  | `fef844ec7ef7`  |
| 1372   | No file  | `fef844ec7ef7`  |
| 1366   | No file  | `fef844ec7ef7`  |
| 1364   | No file  | `fef844ec7ef7`  |
| 1363   | No file  | `fef844ec7ef7`  |
| 1360   | No file  | `fef844ec7ef7`  |
| 1358   | No file  | `fef844ec7ef7`  |
| 1355   | No file  | `fef844ec7ef7`  |
| 1351   | No file  | `fef844ec7ef7`  |
| 1348   | No file  | `fef844ec7ef7`  |
| 1346   | No file  | `fef844ec7ef7`  |
| 1341   | No file  | `fef844ec7ef7`  |
| 1340   | No file  | `fef844ec7ef7`  |
| 1338   | No file  | `fef844ec7ef7`  |
| 1335   | No file  | `fef844ec7ef7`  |
| 1333   | No file  | `fef844ec7ef7`  |
| 1329   | No file  | `fef844ec7ef7`  |
| 1327   | No file  | `fef844ec7ef7`  |
| 1324   | No file  | `fef844ec7ef7`  |
| 1321   | No file  | `fef844ec7ef7`  |
| 1319   | No file  | `fef844ec7ef7`  |
| 1318   | No file  | `fef844ec7ef7`  |
| 1316   | No file  | `fef844ec7ef7`  |
| 1313   | No file  | `fef844ec7ef7`  |
| 1311   | No file  | `fef844ec7ef7`  |
| 1309   | No file  | `fef844ec7ef7`  |
| 1304   | No file  | `fef844ec7ef7`  |
| 1292   | No file  | `fef844ec7ef7`  |
| 1286   | No file  | `fef844ec7ef7`  |
| 1280   | No file  | `fef844ec7ef7`  |
| 1276   | No file  | `fef844ec7ef7`  |
| 1267   | No file  | `fef844ec7ef7`  |
| 1261   | No file  | `fef844ec7ef7`  |
| 1256   | No file  | `fef844ec7ef7`  |
| 1250   | No file  | `fef844ec7ef7`  |
| 1246   | No file  | `fef844ec7ef7`  |
| 1239   | No file  | `fef844ec7ef7`  |
| 1230   | No file  | `fef844ec7ef7`  |
| 1226   | No file  | `fef844ec7ef7`  |
| 1220   | No file  | `fef844ec7ef7`  |
| 1217   | No file  | `fef844ec7ef7`  |
| 1211   | No file  | `fef844ec7ef7`  |
| 1210   | No file  | `fef844ec7ef7`  |
| 1208   | No file  | `fef844ec7ef7`  |
| 1203   | No file  | `fef844ec7ef7`  |
| 1197   | No file  | `fef844ec7ef7`  |
| 1194   | No file  | `fef844ec7ef7`  |
| 1192   | No file  | `fef844ec7ef7`  |
| 1187   | No file  | `fef844ec7ef7`  |
| 1183   | No file  | `fef844ec7ef7`  |
| 1177   | No file  | `fef844ec7ef7`  |
| 1173   | No file  | `fef844ec7ef7`  |
| 1167   | No file  | `fef844ec7ef7`  |
| 1164   | No file  | `fef844ec7ef7`  |
| 1156   | No file  | `fef844ec7ef7`  |
| 1149   | No file  | `fef844ec7ef7`  |
| 1144   | No file  | `fef844ec7ef7`  |
| 1137   | No file  | `fef844ec7ef7`  |
| 1132   | No file  | `fef844ec7ef7`  |
| 1127   | No file  | `fef844ec7ef7`  |
| 1122   | No file  | `fef844ec7ef7`  |
| 1118   | No file  | `fef844ec7ef7`  |
| 1114   | No file  | `fef844ec7ef7`  |
| 1109   | No file  | `fef844ec7ef7`  |
| 1102   | No file  | `fef844ec7ef7`  |
| 1096   | No file  | `fef844ec7ef7`  |
| 1088   | No file  | `fef844ec7ef7`  |
| 1081   | No file  | `fef844ec7ef7`  |
| 1076   | No file  | `fef844ec7ef7`  |
| 1069   | No file  | `fef844ec7ef7`  |
| 1064   | No file  | `fef844ec7ef7`  |
| 1058   | No file  | `fef844ec7ef7`  |
| 1051   | No file  | `fef844ec7ef7`  |
| 1044   | No file  | `fef844ec7ef7`  |
| 1036   | No file  | `fef844ec7ef7`  |
| 1026   | No file  | `fef844ec7ef7`  |
| 1016   | No file  | `fef844ec7ef7`  |
| 1009   | No file  | `fef844ec7ef7`  |
| 1005   | No file  | `fef844ec7ef7`  |
| 1000   | No file  | `fef844ec7ef7`  |
| 998    | No file  | `fef844ec7ef7`  |
| 990    | No file  | `fef844ec7ef7`  |
| 979    | No file  | `fef844ec7ef7`  |
| 972    | No file  | `fef844ec7ef7`  |
| 963    | No file  | `fef844ec7ef7`  |
| 955    | No file  | `fef844ec7ef7`  |
| 946    | No file  | `fef844ec7ef7`  |
| 938    | No file  | `fef844ec7ef7`  |
| 927    | No file  | `fef844ec7ef7`  |
| 911    | No file  | `fef844ec7ef7`  |
| 904    | No file  | `fef844ec7ef7`  |
| 899    | No file  | `fef844ec7ef7`  |
| 894    | No file  | `fef844ec7ef7`  |
| 885    | No file  | `fef844ec7ef7`  |
| 879    | No file  | `fef844ec7ef7`  |
| 872    | No file  | `fef844ec7ef7`  |
| 864    | No file  | `fef844ec7ef7`  |
| 855    | No file  | `fef844ec7ef7`  |
| 853    | No file  | `fef844ec7ef7`  |
| 845    | No file  | `fef844ec7ef7`  |
| 837    | No file  | `fef844ec7ef7`  |
| 829    | No file  | `fef844ec7ef7`  |
| 822    | No file  | `fef844ec7ef7`  |
| 814    | No file  | `fef844ec7ef7`  |
| 805    | No file  | `fef844ec7ef7`  |
| 794    | No file  | `fef844ec7ef7`  |
| 787    | No file  | `fef844ec7ef7`  |
| 780    | No file  | `fef844ec7ef7`  |
| 771    | No file  | `fef844ec7ef7`  |
| 760    | No file  | `fef844ec7ef7`  |
| 748    | No file  | `fef844ec7ef7`  |
| 741    | No file  | `fef844ec7ef7`  |
| 736    | No file  | `fef844ec7ef7`  |
| 731    | No file  | `fef844ec7ef7`  |
| 723    | No file  | `fef844ec7ef7`  |
| 711    | No file  | `fef844ec7ef7`  |
| 707    | No file  | `fef844ec7ef7`  |
| 697    | No file  | `fef844ec7ef7`  |
| 689    | No file  | `fef844ec7ef7`  |
| 683    | No file  | `fef844ec7ef7`  |
| 678    | No file  | `fef844ec7ef7`  |
| 670    | No file  | `fef844ec7ef7`  |
| 661    | No file  | `fef844ec7ef7`  |
| 656    | No file  | `fef844ec7ef7`  |
| 652    | No file  | `fef844ec7ef7`  |
| 643    | No file  | `fef844ec7ef7`  |
| 637    | No file  | `fef844ec7ef7`  |
| 630    | No file  | `fef844ec7ef7`  |
| 627    | No file  | `fef844ec7ef7`  |
| 621    | No file  | `fef844ec7ef7`  |
| 617    | No file  | `fef844ec7ef7`  |
| 615    | No file  | `fef844ec7ef7`  |
| 606    | No file  | `fef844ec7ef7`  |
| 599    | No file  | `fef844ec7ef7`  |
| 592    | No file  | `fef844ec7ef7`  |
| 586    | No file  | `fef844ec7ef7`  |
| 577    | No file  | `fef844ec7ef7`  |
| 569    | No file  | `fef844ec7ef7`  |
| 561    | No file  | `fef844ec7ef7`  |
| 554    | No file  | `fef844ec7ef7`  |
| 542    | No file  | `fef844ec7ef7`  |
| 532    | No file  | `fef844ec7ef7`  |
| 531    | No file  | `fef844ec7ef7`  |
| 526    | No file  | `fef844ec7ef7`  |
| 521    | No file  | `fef844ec7ef7`  |
| 517    | No file  | `fef844ec7ef7`  |
| 510    | No file  | `fef844ec7ef7`  |
| 508    | No file  | `fef844ec7ef7`  |
| 504    | No file  | `fef844ec7ef7`  |
| 497    | No file  | `fef844ec7ef7`  |
| 491    | No file  | `fef844ec7ef7`  |
| 485    | No file  | `fef844ec7ef7`  |
| 478    | No file  | `fef844ec7ef7`  |
| 472    | No file  | `fef844ec7ef7`  |
| 466    | No file  | `fef844ec7ef7`  |
| 457    | No file  | `fef844ec7ef7`  |
| 452    | No file  | `fef844ec7ef7`  |
| 449    | No file  | `fef844ec7ef7`  |
| 435    | No file  | `fef844ec7ef7`  |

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
| `effect_file+0x00`     | u64  | unknown_effect_file_00 | `0` on every row (client 3483)                                                            |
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
| `effect_file+0x00` | u64  | unknown_effect_file_00 | `0` on every row of clients 3052 and 3381 |
| `effect_file+0x08` | u32  | mesh_key               |       |
| `effect_file+0x0C` | u8   | armor_material         |       |
| `effect_file+0x0D` | u8   | adult                  |       |
| `effect_file+0x0E` | u8   | effects_change_type    |       |

## Field Names

The names come from the `Item_Mesh_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784, matched by `Index` against
`mesh_key`. The sheet shares 14,593 of its 14,599 keys with the 25,749
rows of client 3483:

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
  `itemmeshoffset.dbss`, without `unknown_effect_file_00`.
- The handler (`_bss/itemmeshstaticstatus/`) shows one row per mesh: the
  key, the items that wear it (from the `MESH_KEY_ITEMS` lookup index), the
  model path, the effect file and the five numbers.

## Open Questions

### What `unknown_effect_file_00` Holds

The eight bytes after `effect_file` are `0` on every row of clients 3052,
3381, 3483 and 3537, and client 1784's `itemmesh.dbss` has nothing in their
place. They are most likely one u64 and not the count of a third string: in
the game code of client 1784 the mesh record has a u64 right after the effect
file string, which the code only sets to `0`, and no third string there. What
the u64 is for is open.
