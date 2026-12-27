# `growthpasstotalreward.dbss` Format

## Purpose

The rewards of the Growth Pass window for the quests completed over all its
categories: one row per step, with the number of cleared quests it takes and
the item it gives. `panel_window_growthpass_1.luac` draws one icon per row.
Client 3412 is the last one with the file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes | Records                 | Row bytes |
| ------ | -------------- | ---------------------------- | ----- | ----------------------- | --------- |
| 4      | 2923 and later | `growthpasstotalreward.dbss` | 3,110 | 15 Reward Entry, 15 Row | 178       |
| 3      | 2583 to 2919   | `growthpasstotalreward.dbss` | 3,170 | 15 Reward Entry, 15 Row | 182       |
| 2      | 2553 to 2575   | `growthpasstotalreward.dbss` | 3,230 | 15 Reward Entry, 15 Row | 186       |
| 1      | 1717 to 2545   | `growthpasstotalreward.dbss` | 3,260 | 15 Reward Entry, 15 Row | 188       |

| Layout | File                         | Known            | Unknown     |
| ------ | ---------------------------- | ---------------- | ----------- |
| 4      | `growthpasstotalreward.dbss` | 3,050 B (98.1%)  | 60 B (1.9%) |
| 3      | `growthpasstotalreward.dbss` | 3,110 B (98.1%)  | 60 B (1.9%) |
| 2      | `growthpasstotalreward.dbss` | 3,230 B (100.0%) | 0 B (0.0%)  |
| 1      | `growthpasstotalreward.dbss` | 3,260 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | No file  | `cf24041d788a`  |
| 3537   | No file  | `cf24041d788a`  |
| 3483   | No file  | `cf24041d788a`  |
| 3482   | No file  | `cf24041d788a`  |
| 3474   | No file  | `cf24041d788a`  |
| 3473   | No file  | `cf24041d788a`  |
| 3464   | No file  | `cf24041d788a`  |
| 3458   | No file  | `cf24041d788a`  |
| 3454   | No file  | `cf24041d788a`  |
| 3444   | No file  | `cf24041d788a`  |
| 3435   | No file  | `cf24041d788a`  |
| 3426   | No file  | `cf24041d788a`  |
| 3418   | No file  | `cf24041d788a`  |
| 3412   | Layout 4 | `cf24041d788a`  |
| 3402   | Layout 4 | `cf24041d788a`  |
| 3396   | Layout 4 | `cf24041d788a`  |
| 3387   | Layout 4 | `cf24041d788a`  |
| 3381   | Layout 4 | `cf24041d788a`  |
| 3373   | Layout 4 | `cf24041d788a`  |
| 3364   | Layout 4 | `cf24041d788a`  |
| 3356   | Layout 4 | `cf24041d788a`  |
| 3349   | Layout 4 | `cf24041d788a`  |
| 3342   | Layout 4 | `cf24041d788a`  |
| 3335   | Layout 4 | `cf24041d788a`  |
| 3326   | Layout 4 | `cf24041d788a`  |
| 3321   | Layout 4 | `cf24041d788a`  |
| 3314   | Layout 4 | `cf24041d788a`  |
| 3303   | Layout 4 | `cf24041d788a`  |
| 3302   | Layout 4 | `cf24041d788a`  |
| 3293   | Layout 4 | `cf24041d788a`  |
| 3283   | Layout 4 | `cf24041d788a`  |
| 3275   | Layout 4 | `cf24041d788a`  |
| 3267   | Layout 4 | `cf24041d788a`  |
| 3258   | Layout 4 | `cf24041d788a`  |
| 3251   | Layout 4 | `cf24041d788a`  |
| 3242   | Layout 4 | `cf24041d788a`  |
| 3235   | Layout 4 | `cf24041d788a`  |
| 3229   | Layout 4 | `cf24041d788a`  |
| 3212   | Layout 4 | `cf24041d788a`  |
| 3203   | Layout 4 | `cf24041d788a`  |
| 3193   | Layout 4 | `cf24041d788a`  |
| 3186   | Layout 4 | `cf24041d788a`  |
| 3177   | Layout 4 | `cf24041d788a`  |
| 3169   | Layout 4 | `cf24041d788a`  |
| 3158   | Layout 4 | `cf24041d788a`  |
| 3151   | Layout 4 | `cf24041d788a`  |
| 3144   | Layout 4 | `cf24041d788a`  |
| 3133   | Layout 4 | `cf24041d788a`  |
| 3125   | Layout 4 | `cf24041d788a`  |
| 3118   | Layout 4 | `cf24041d788a`  |
| 3111   | Layout 4 | `cf24041d788a`  |
| 3103   | Layout 4 | `cf24041d788a`  |
| 3095   | Layout 4 | `cf24041d788a`  |
| 3086   | Layout 4 | `cf24041d788a`  |
| 3072   | Layout 4 | `cf24041d788a`  |
| 3062   | Layout 4 | `cf24041d788a`  |
| 3052   | Layout 4 | `cf24041d788a`  |
| 3045   | Layout 4 | `cf24041d788a`  |
| 3037   | Layout 4 | `cf24041d788a`  |
| 3030   | Layout 4 | `cf24041d788a`  |
| 3021   | Layout 4 | `cf24041d788a`  |
| 3012   | Layout 4 | `cf24041d788a`  |
| 3002   | Layout 4 | `cf24041d788a`  |
| 2995   | Layout 4 | `cf24041d788a`  |
| 2987   | Layout 4 | `cf24041d788a`  |
| 2978   | Layout 4 | `cf24041d788a`  |
| 2970   | Layout 4 | `cf24041d788a`  |
| 2959   | Layout 4 | `cf24041d788a`  |
| 2951   | Layout 4 | `cf24041d788a`  |
| 2942   | Layout 4 | `cf24041d788a`  |
| 2935   | Layout 4 | `cf24041d788a`  |
| 2932   | Layout 4 | `cf24041d788a`  |
| 2923   | Layout 4 | `cf24041d788a`  |
| 2919   | Layout 3 | `cf24041d788a`  |
| 2907   | Layout 3 | `cf24041d788a`  |
| 2900   | Layout 3 | `cf24041d788a`  |
| 2891   | Layout 3 | `cf24041d788a`  |
| 2882   | Layout 3 | `cf24041d788a`  |
| 2872   | Layout 3 | `cf24041d788a`  |
| 2863   | Layout 3 | `cf24041d788a`  |
| 2855   | Layout 3 | `cf24041d788a`  |
| 2849   | Layout 3 | `cf24041d788a`  |
| 2844   | Layout 3 | `cf24041d788a`  |
| 2834   | Layout 3 | `cf24041d788a`  |
| 2825   | Layout 3 | `cf24041d788a`  |
| 2819   | Layout 3 | `cf24041d788a`  |
| 2811   | Layout 3 | `cf24041d788a`  |
| 2803   | Layout 3 | `cf24041d788a`  |
| 2794   | Layout 3 | `cf24041d788a`  |
| 2783   | Layout 3 | `cf24041d788a`  |
| 2774   | Layout 3 | `cf24041d788a`  |
| 2765   | Layout 3 | `cf24041d788a`  |
| 2756   | Layout 3 | `cf24041d788a`  |
| 2750   | Layout 3 | `cf24041d788a`  |
| 2743   | Layout 3 | `cf24041d788a`  |
| 2736   | Layout 3 | `cf24041d788a`  |
| 2726   | Layout 3 | `cf24041d788a`  |
| 2717   | Layout 3 | `cf24041d788a`  |
| 2709   | Layout 3 | `cf24041d788a`  |
| 2703   | Layout 3 | `cf24041d788a`  |
| 2695   | Layout 3 | `cf24041d788a`  |
| 2684   | Layout 3 | `cf24041d788a`  |
| 2672   | Layout 3 | `cf24041d788a`  |
| 2665   | Layout 3 | `cf24041d788a`  |
| 2657   | Layout 3 | `cf24041d788a`  |
| 2649   | Layout 3 | `cf24041d788a`  |
| 2644   | Layout 3 | `cf24041d788a`  |
| 2637   | Layout 3 | `cf24041d788a`  |
| 2629   | Layout 3 | `cf24041d788a`  |
| 2619   | Layout 3 | `cf24041d788a`  |
| 2612   | Layout 3 | `cf24041d788a`  |
| 2606   | Layout 3 | `cf24041d788a`  |
| 2602   | Layout 3 | `cf24041d788a`  |
| 2601   | Layout 3 | `cf24041d788a`  |
| 2592   | Layout 3 | `cf24041d788a`  |
| 2583   | Layout 3 | `cf24041d788a`  |
| 2575   | Layout 2 | `cf24041d788a`  |
| 2567   | Layout 2 | `cf24041d788a`  |
| 2560   | Layout 2 | `cf24041d788a`  |
| 2553   | Layout 2 | `cf24041d788a`  |
| 2545   | Layout 1 | `cf24041d788a`  |
| 2538   | Layout 1 | `cf24041d788a`  |
| 2529   | Layout 1 | `cf24041d788a`  |
| 2519   | Layout 1 | `cf24041d788a`  |
| 2513   | Layout 1 | `cf24041d788a`  |
| 2510   | Layout 1 | `cf24041d788a`  |
| 2507   | Layout 1 | `cf24041d788a`  |
| 2503   | Layout 1 | `cf24041d788a`  |
| 2498   | Layout 1 | `cf24041d788a`  |
| 2492   | Layout 1 | `cf24041d788a`  |
| 2487   | Layout 1 | `cf24041d788a`  |
| 2480   | Layout 1 | `cf24041d788a`  |
| 2474   | Layout 1 | `cf24041d788a`  |
| 2468   | Layout 1 | `cf24041d788a`  |
| 2460   | Layout 1 | `cf24041d788a`  |
| 2453   | Layout 1 | `cf24041d788a`  |
| 2444   | Layout 1 | `cf24041d788a`  |
| 2438   | Layout 1 | `cf24041d788a`  |
| 2434   | Layout 1 | `cf24041d788a`  |
| 2429   | Layout 1 | `cf24041d788a`  |
| 2421   | Layout 1 | `cf24041d788a`  |
| 2414   | Layout 1 | `cf24041d788a`  |
| 2407   | Layout 1 | `cf24041d788a`  |
| 2401   | Layout 1 | `cf24041d788a`  |
| 2397   | Layout 1 | `cf24041d788a`  |
| 2393   | Layout 1 | `cf24041d788a`  |
| 2384   | Layout 1 | `cf24041d788a`  |
| 2378   | Layout 1 | `cf24041d788a`  |
| 2372   | Layout 1 | `cf24041d788a`  |
| 2358   | Layout 1 | `cf24041d788a`  |
| 2352   | Layout 1 | `cf24041d788a`  |
| 2347   | Layout 1 | `cf24041d788a`  |
| 2343   | Layout 1 | `cf24041d788a`  |
| 2335   | Layout 1 | `cf24041d788a`  |
| 2327   | Layout 1 | `cf24041d788a`  |
| 2324   | Layout 1 | `cf24041d788a`  |
| 2319   | Layout 1 | `cf24041d788a`  |
| 2313   | Layout 1 | `cf24041d788a`  |
| 2308   | Layout 1 | `cf24041d788a`  |
| 2302   | Layout 1 | `cf24041d788a`  |
| 2295   | Layout 1 | `cf24041d788a`  |
| 2290   | Layout 1 | `cf24041d788a`  |
| 2284   | Layout 1 | `cf24041d788a`  |
| 2276   | Layout 1 | `cf24041d788a`  |
| 2269   | Layout 1 | `cf24041d788a`  |
| 2259   | Layout 1 | `cf24041d788a`  |
| 2250   | Layout 1 | `cf24041d788a`  |
| 2243   | Layout 1 | `cf24041d788a`  |
| 2235   | Layout 1 | `cf24041d788a`  |
| 2229   | Layout 1 | `cf24041d788a`  |
| 2224   | Layout 1 | `cf24041d788a`  |
| 2218   | Layout 1 | `cf24041d788a`  |
| 2215   | Layout 1 | `cf24041d788a`  |
| 2207   | Layout 1 | `cf24041d788a`  |
| 2203   | Layout 1 | `cf24041d788a`  |
| 2196   | Layout 1 | `cf24041d788a`  |
| 2192   | Layout 1 | `cf24041d788a`  |
| 2189   | Layout 1 | `cf24041d788a`  |
| 2183   | Layout 1 | `cf24041d788a`  |
| 2179   | Layout 1 | `cf24041d788a`  |
| 2171   | Layout 1 | `cf24041d788a`  |
| 2163   | Layout 1 | `cf24041d788a`  |
| 2156   | Layout 1 | `cf24041d788a`  |
| 2151   | Layout 1 | `cf24041d788a`  |
| 2147   | Layout 1 | `cf24041d788a`  |
| 2142   | Layout 1 | `cf24041d788a`  |
| 2138   | Layout 1 | `cf24041d788a`  |
| 2134   | Layout 1 | `cf24041d788a`  |
| 2130   | Layout 1 | `cf24041d788a`  |
| 2122   | Layout 1 | `cf24041d788a`  |
| 2107   | Layout 1 | `cf24041d788a`  |
| 2098   | Layout 1 | `cf24041d788a`  |
| 2089   | Layout 1 | `cf24041d788a`  |
| 2081   | Layout 1 | `cf24041d788a`  |
| 2073   | Layout 1 | `cf24041d788a`  |
| 2067   | Layout 1 | `cf24041d788a`  |
| 2063   | Layout 1 | `cf24041d788a`  |
| 2059   | Layout 1 | `cf24041d788a`  |
| 2052   | Layout 1 | `cf24041d788a`  |
| 2044   | Layout 1 | `cf24041d788a`  |
| 2039   | Layout 1 | `cf24041d788a`  |
| 2032   | Layout 1 | `cf24041d788a`  |
| 2025   | Layout 1 | `cf24041d788a`  |
| 2011   | Layout 1 | `cf24041d788a`  |
| 2005   | Layout 1 | `cf24041d788a`  |
| 2000   | Layout 1 | `cf24041d788a`  |
| 1996   | Layout 1 | `cf24041d788a`  |
| 1991   | Layout 1 | `cf24041d788a`  |
| 1985   | Layout 1 | `cf24041d788a`  |
| 1980   | Layout 1 | `cf24041d788a`  |
| 1969   | Layout 1 | `cf24041d788a`  |
| 1964   | Layout 1 | `cf24041d788a`  |
| 1958   | Layout 1 | `cf24041d788a`  |
| 1950   | Layout 1 | `cf24041d788a`  |
| 1945   | Layout 1 | `cf24041d788a`  |
| 1937   | Layout 1 | `cf24041d788a`  |
| 1933   | Layout 1 | `cf24041d788a`  |
| 1927   | Layout 1 | `cf24041d788a`  |
| 1921   | Layout 1 | `cf24041d788a`  |
| 1914   | Layout 1 | `cf24041d788a`  |
| 1908   | Layout 1 | `cf24041d788a`  |
| 1897   | Layout 1 | `cf24041d788a`  |
| 1892   | Layout 1 | `cf24041d788a`  |
| 1886   | Layout 1 | `cf24041d788a`  |
| 1881   | Layout 1 | `cf24041d788a`  |
| 1871   | Layout 1 | `cf24041d788a`  |
| 1866   | Layout 1 | `cf24041d788a`  |
| 1862   | Layout 1 | `cf24041d788a`  |
| 1854   | Layout 1 | `cf24041d788a`  |
| 1846   | Layout 1 | `cf24041d788a`  |
| 1838   | Layout 1 | `cf24041d788a`  |
| 1832   | Layout 1 | `cf24041d788a`  |
| 1826   | Layout 1 | `cf24041d788a`  |
| 1822   | Layout 1 | `cf24041d788a`  |
| 1818   | Layout 1 | `cf24041d788a`  |
| 1804   | Layout 1 | `cf24041d788a`  |
| 1794   | Layout 1 | `cf24041d788a`  |
| 1790   | Layout 1 | `cf24041d788a`  |
| 1784   | Layout 1 | `cf24041d788a`  |
| 1774   | Layout 1 | `cf24041d788a`  |
| 1771   | Layout 1 | `cf24041d788a`  |
| 1762   | Layout 1 | `cf24041d788a`  |
| 1759   | Layout 1 | `cf24041d788a`  |
| 1754   | Layout 1 | `cf24041d788a`  |
| 1749   | Layout 1 | `cf24041d788a`  |
| 1743   | Layout 1 | `cf24041d788a`  |
| 1737   | Layout 1 | `cf24041d788a`  |
| 1731   | Layout 1 | `cf24041d788a`  |
| 1725   | Layout 1 | `cf24041d788a`  |
| 1717   | Layout 1 | `cf24041d788a`  |
| 1710   | No file  | `cf24041d788a`  |
| 1704   | No file  | `cf24041d788a`  |
| 1698   | No file  | `cf24041d788a`  |
| 1690   | No file  | `cf24041d788a`  |
| 1685   | No file  | `cf24041d788a`  |
| 1680   | No file  | `cf24041d788a`  |
| 1674   | No file  | `cf24041d788a`  |
| 1668   | No file  | `cf24041d788a`  |
| 1659   | No file  | `cf24041d788a`  |
| 1649   | No file  | `cf24041d788a`  |
| 1642   | No file  | `cf24041d788a`  |
| 1636   | No file  | `cf24041d788a`  |
| 1628   | No file  | `cf24041d788a`  |
| 1622   | No file  | `cf24041d788a`  |
| 1614   | No file  | `cf24041d788a`  |
| 1608   | No file  | `cf24041d788a`  |
| 1602   | No file  | `cf24041d788a`  |
| 1598   | No file  | `cf24041d788a`  |
| 1594   | No file  | `cf24041d788a`  |
| 1590   | No file  | `cf24041d788a`  |
| 1587   | No file  | `cf24041d788a`  |
| 1584   | No file  | `cf24041d788a`  |
| 1579   | No file  | `cf24041d788a`  |
| 1572   | No file  | `cf24041d788a`  |
| 1565   | No file  | `cf24041d788a`  |
| 1559   | No file  | `cf24041d788a`  |
| 1554   | No file  | `cf24041d788a`  |
| 1547   | No file  | `cf24041d788a`  |
| 1537   | No file  | `cf24041d788a`  |
| 1529   | No file  | `cf24041d788a`  |
| 1524   | No file  | `cf24041d788a`  |
| 1519   | No file  | `cf24041d788a`  |
| 1509   | No file  | `cf24041d788a`  |
| 1506   | No file  | `cf24041d788a`  |
| 1504   | No file  | `cf24041d788a`  |
| 1500   | No file  | `cf24041d788a`  |
| 1493   | No file  | `cf24041d788a`  |
| 1489   | No file  | `cf24041d788a`  |
| 1485   | No file  | `cf24041d788a`  |
| 1481   | No file  | `cf24041d788a`  |
| 1474   | No file  | `cf24041d788a`  |
| 1466   | No file  | `cf24041d788a`  |
| 1462   | No file  | `cf24041d788a`  |
| 1459   | No file  | `cf24041d788a`  |
| 1453   | No file  | `cf24041d788a`  |
| 1450   | No file  | `cf24041d788a`  |
| 1445   | No file  | `cf24041d788a`  |
| 1439   | No file  | `cf24041d788a`  |
| 1433   | No file  | `cf24041d788a`  |
| 1430   | No file  | `cf24041d788a`  |
| 1426   | No file  | `cf24041d788a`  |
| 1421   | No file  | `cf24041d788a`  |
| 1417   | No file  | `cf24041d788a`  |
| 1416   | No file  | `cf24041d788a`  |
| 1409   | No file  | `cf24041d788a`  |
| 1405   | No file  | `cf24041d788a`  |
| 1401   | No file  | `cf24041d788a`  |
| 1396   | No file  | `cf24041d788a`  |
| 1391   | No file  | `cf24041d788a`  |
| 1390   | No file  | `cf24041d788a`  |
| 1386   | No file  | `cf24041d788a`  |
| 1381   | No file  | `cf24041d788a`  |
| 1379   | No file  | `cf24041d788a`  |
| 1372   | No file  | `cf24041d788a`  |
| 1366   | No file  | `cf24041d788a`  |
| 1364   | No file  | `cf24041d788a`  |
| 1363   | No file  | `cf24041d788a`  |
| 1360   | No file  | `cf24041d788a`  |
| 1358   | No file  | `cf24041d788a`  |
| 1355   | No file  | `cf24041d788a`  |
| 1351   | No file  | `cf24041d788a`  |
| 1348   | No file  | `cf24041d788a`  |
| 1346   | No file  | `cf24041d788a`  |
| 1341   | No file  | `cf24041d788a`  |
| 1340   | No file  | `cf24041d788a`  |
| 1338   | No file  | `cf24041d788a`  |
| 1335   | No file  | `cf24041d788a`  |
| 1333   | No file  | `cf24041d788a`  |
| 1329   | No file  | `cf24041d788a`  |
| 1327   | No file  | `cf24041d788a`  |
| 1324   | No file  | `cf24041d788a`  |
| 1321   | No file  | `cf24041d788a`  |
| 1319   | No file  | `cf24041d788a`  |
| 1318   | No file  | `cf24041d788a`  |
| 1316   | No file  | `cf24041d788a`  |
| 1313   | No file  | `cf24041d788a`  |
| 1311   | No file  | `cf24041d788a`  |
| 1309   | No file  | `cf24041d788a`  |
| 1304   | No file  | `cf24041d788a`  |
| 1292   | No file  | `cf24041d788a`  |
| 1286   | No file  | `cf24041d788a`  |
| 1280   | No file  | `cf24041d788a`  |
| 1276   | No file  | `cf24041d788a`  |
| 1267   | No file  | `cf24041d788a`  |
| 1261   | No file  | `cf24041d788a`  |
| 1256   | No file  | `cf24041d788a`  |
| 1250   | No file  | `cf24041d788a`  |
| 1246   | No file  | `cf24041d788a`  |
| 1239   | No file  | `cf24041d788a`  |
| 1230   | No file  | `cf24041d788a`  |
| 1226   | No file  | `cf24041d788a`  |
| 1220   | No file  | `cf24041d788a`  |
| 1217   | No file  | `cf24041d788a`  |
| 1211   | No file  | `cf24041d788a`  |
| 1210   | No file  | `cf24041d788a`  |
| 1208   | No file  | `cf24041d788a`  |
| 1203   | No file  | `cf24041d788a`  |
| 1197   | No file  | `cf24041d788a`  |
| 1194   | No file  | `cf24041d788a`  |
| 1192   | No file  | `cf24041d788a`  |
| 1187   | No file  | `cf24041d788a`  |
| 1183   | No file  | `cf24041d788a`  |
| 1177   | No file  | `cf24041d788a`  |
| 1173   | No file  | `cf24041d788a`  |
| 1167   | No file  | `cf24041d788a`  |
| 1164   | No file  | `cf24041d788a`  |
| 1156   | No file  | `cf24041d788a`  |
| 1149   | No file  | `cf24041d788a`  |
| 1144   | No file  | `cf24041d788a`  |
| 1137   | No file  | `cf24041d788a`  |
| 1132   | No file  | `cf24041d788a`  |
| 1127   | No file  | `cf24041d788a`  |
| 1122   | No file  | `cf24041d788a`  |
| 1118   | No file  | `cf24041d788a`  |
| 1114   | No file  | `cf24041d788a`  |
| 1109   | No file  | `cf24041d788a`  |
| 1102   | No file  | `cf24041d788a`  |
| 1096   | No file  | `cf24041d788a`  |
| 1088   | No file  | `cf24041d788a`  |
| 1081   | No file  | `cf24041d788a`  |
| 1076   | No file  | `cf24041d788a`  |
| 1069   | No file  | `cf24041d788a`  |
| 1064   | No file  | `cf24041d788a`  |
| 1058   | No file  | `cf24041d788a`  |
| 1051   | No file  | `cf24041d788a`  |
| 1044   | No file  | `cf24041d788a`  |
| 1036   | No file  | `cf24041d788a`  |
| 1026   | No file  | `cf24041d788a`  |
| 1016   | No file  | `cf24041d788a`  |
| 1009   | No file  | `cf24041d788a`  |
| 1005   | No file  | `cf24041d788a`  |
| 1000   | No file  | `cf24041d788a`  |
| 998    | No file  | `cf24041d788a`  |
| 990    | No file  | `cf24041d788a`  |
| 979    | No file  | `cf24041d788a`  |
| 972    | No file  | `cf24041d788a`  |
| 963    | No file  | `cf24041d788a`  |
| 955    | No file  | `cf24041d788a`  |
| 946    | No file  | `cf24041d788a`  |
| 938    | No file  | `cf24041d788a`  |
| 927    | No file  | `cf24041d788a`  |
| 911    | No file  | `cf24041d788a`  |
| 904    | No file  | `cf24041d788a`  |
| 899    | No file  | `cf24041d788a`  |
| 894    | No file  | `cf24041d788a`  |
| 885    | No file  | `cf24041d788a`  |
| 879    | No file  | `cf24041d788a`  |
| 872    | No file  | `cf24041d788a`  |
| 864    | No file  | `cf24041d788a`  |
| 855    | No file  | `cf24041d788a`  |
| 853    | No file  | `cf24041d788a`  |
| 845    | No file  | `cf24041d788a`  |
| 837    | No file  | `cf24041d788a`  |
| 829    | No file  | `cf24041d788a`  |
| 822    | No file  | `cf24041d788a`  |
| 814    | No file  | `cf24041d788a`  |
| 805    | No file  | `cf24041d788a`  |
| 794    | No file  | `cf24041d788a`  |
| 787    | No file  | `cf24041d788a`  |
| 780    | No file  | `cf24041d788a`  |
| 771    | No file  | `cf24041d788a`  |
| 760    | No file  | `cf24041d788a`  |
| 748    | No file  | `cf24041d788a`  |
| 741    | No file  | `cf24041d788a`  |
| 736    | No file  | `cf24041d788a`  |
| 731    | No file  | `cf24041d788a`  |
| 723    | No file  | `cf24041d788a`  |
| 711    | No file  | `cf24041d788a`  |
| 707    | No file  | `cf24041d788a`  |
| 697    | No file  | `cf24041d788a`  |
| 689    | No file  | `cf24041d788a`  |
| 683    | No file  | `cf24041d788a`  |
| 678    | No file  | `cf24041d788a`  |
| 670    | No file  | `cf24041d788a`  |
| 661    | No file  | `cf24041d788a`  |
| 656    | No file  | `cf24041d788a`  |
| 652    | No file  | `cf24041d788a`  |
| 643    | No file  | `cf24041d788a`  |
| 637    | No file  | `cf24041d788a`  |
| 630    | No file  | `cf24041d788a`  |
| 627    | No file  | `cf24041d788a`  |
| 621    | No file  | `cf24041d788a`  |
| 617    | No file  | `cf24041d788a`  |
| 615    | No file  | `cf24041d788a`  |
| 606    | No file  | `cf24041d788a`  |
| 599    | No file  | `cf24041d788a`  |
| 592    | No file  | `cf24041d788a`  |
| 586    | No file  | `cf24041d788a`  |
| 577    | No file  | `cf24041d788a`  |
| 569    | No file  | `cf24041d788a`  |
| 561    | No file  | `cf24041d788a`  |
| 554    | No file  | `cf24041d788a`  |
| 542    | No file  | `cf24041d788a`  |
| 532    | No file  | `cf24041d788a`  |
| 531    | No file  | `cf24041d788a`  |
| 526    | No file  | `cf24041d788a`  |
| 521    | No file  | `cf24041d788a`  |
| 517    | No file  | `cf24041d788a`  |
| 510    | No file  | `cf24041d788a`  |
| 508    | No file  | `cf24041d788a`  |
| 504    | No file  | `cf24041d788a`  |
| 497    | No file  | `cf24041d788a`  |
| 491    | No file  | `cf24041d788a`  |
| 485    | No file  | `cf24041d788a`  |
| 478    | No file  | `cf24041d788a`  |
| 472    | No file  | `cf24041d788a`  |
| 466    | No file  | `cf24041d788a`  |
| 457    | No file  | `cf24041d788a`  |
| 452    | No file  | `cf24041d788a`  |
| 449    | No file  | `cf24041d788a`  |
| 435    | No file  | `cf24041d788a`  |

<!-- versions:end -->

## Companion Files

None. The file has no `growthpasstotalrewardoffset.dbss`. The rewards of a
single category are in [`growthpasscategory.dbss`](growthpasscategory_dbss.md).

All multi-byte values are little-endian.

## Layout 4

### File Layout

The file has the `PABR` container of a `.bss`.

| Offset              | Type           | Field              | Notes                                       |
| ------------------- | -------------- | ------------------ | ------------------------------------------- |
| `+0x00`             | char[4]        | magic              | `PABR` (ASCII)                              |
| `+0x04`             | u32            | row_count          | Number of rows                              |
| `+0x08`             | Row[row_count] | rows               | See Row                                     |
| `rows+0x00`         | String Table   | string_table       | The PABR string table, here with no strings |
| `string_table+0x00` | u32            | string_table_start | File offset of `string_table`               |
| `string_table+0x04` | u32            | zero               | Always `0`                                  |

### Row (variable: 28 bytes + rewards)

| Offset                | Type                              | Field               | Notes                                                                                          |
| --------------------- | --------------------------------- | ------------------- | ---------------------------------------------------------------------------------------------- |
| `+0x00`               | u32                               | total_reward_key    | `TotalRewardKey` in the sheet, `1` to `15` (clients 1784 and 3412)                             |
| `+0x04`               | u32                               | base_reward_count   | `1` on every row                                                                               |
| `+0x08`               | Reward Entry[base_reward_count]   | base_rewards        | `BaseReward` in the sheet, one item                                                            |
| `base_rewards+0x00`   | u32                               | select_reward_count | `0` on every row                                                                               |
| `base_rewards+0x04`   | Reward Entry[select_reward_count] | select_rewards      | Empty on every row                                                                             |
| `select_rewards+0x00` | u32                               | season_reward_count | `0` on every row                                                                               |
| `select_rewards+0x04` | Reward Entry[season_reward_count] | season_rewards      | Empty on every row                                                                             |
| `season_rewards+0x00` | i64                               | reward_sell_price   | What a vendor pays for the rewards, see [Reward Group Value](quest_dbss.md#reward-group-value) |
| `season_rewards+0x08` | u32                               | total_clear_count   | `TotalClearCount` in the sheet: quests to complete, `10` to `150` in steps of 10 (client 1784) |

### Reward Entry (178 bytes)

The entry of [`quest.dbss`](quest_dbss.md#reward-entry-178-bytes).

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             |       |
| `+0x04` | i64       | experience              |       |
| `+0x0C` | i32       | skill_experience        |       |
| `+0x10` | i32       | product_experience      |       |
| `+0x14` | u8        | life_experience_type    |       |
| `+0x15` | i32       | life_experience         |       |
| `+0x19` | u32       | item_key                |       |
| `+0x1D` | i64       | item_count              |       |
| `+0x25` | u16       | intimacy_character      |       |
| `+0x27` | i32       | intimacy_value          |       |
| `+0x2B` | i32       | mental_card_key         |       |
| `+0x2F` | u16       | coupon                  |       |
| `+0x31` | u8        | exp_grade               |       |
| `+0x32` | u32       | instance_contents_point |       |
| `+0x36` | bytes[49] | character_stat          |       |
| `+0x67` | bytes[53] | family_stat             |       |
| `+0x9C` | i32       | unknown_9c              |       |
| `+0xA0` | u32       | max_fever_point         |       |
| `+0xA4` | u32       | add_fever_point         |       |
| `+0xA8` | u8        | has_add_fever_drop_rate |       |
| `+0xA9` | u8        | season_no               |       |
| `+0xAA` | i64       | explore_exp             |       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 3

The Reward Entry is 182 bytes: `battle_pass_point` follows `season_no`.

### Reward Entry (182 bytes)

| Offset  | Type      | Field                   | Notes                                                                                                                              |
| ------- | --------- | ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32       | reward_type             |                                                                                                                                    |
| `+0x04` | i64       | experience              |                                                                                                                                    |
| `+0x0C` | i32       | skill_experience        |                                                                                                                                    |
| `+0x10` | i32       | product_experience      |                                                                                                                                    |
| `+0x14` | u8        | life_experience_type    |                                                                                                                                    |
| `+0x15` | i32       | life_experience         |                                                                                                                                    |
| `+0x19` | u32       | item_key                |                                                                                                                                    |
| `+0x1D` | i64       | item_count              |                                                                                                                                    |
| `+0x25` | u16       | intimacy_character      |                                                                                                                                    |
| `+0x27` | i32       | intimacy_value          |                                                                                                                                    |
| `+0x2B` | i32       | mental_card_key         |                                                                                                                                    |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward                                                                                                 |
| `+0x31` | u8        | exp_grade               |                                                                                                                                    |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward                                                                                                       |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes)                                                                  |
| `+0x9C` | i32       | unknown_9c              | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open                                                 |
| `+0xA0` | u32       | max_fever_point         |                                                                                                                                    |
| `+0xA4` | u32       | add_fever_point         |                                                                                                                                    |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0                                                        |
| `+0xA9` | u8        | season_no               |                                                                                                                                    |
| `+0xAA` | i32       | battle_pass_point       | Points of a type `19` reward                                                                                                       |
| `+0xAE` | i64       | explore_exp             |                                                                                                                                    |

## Layout 2

The Reward Entry is 186 bytes: it has `family_stat_point` and `bonus_money_rate`
in place of `unknown_9c`.

### Reward Entry (186 bytes)

| Offset  | Type      | Field                   | Notes                                                                                                                              |
| ------- | --------- | ----------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32       | reward_type             |                                                                                                                                    |
| `+0x04` | i64       | experience              |                                                                                                                                    |
| `+0x0C` | i32       | skill_experience        |                                                                                                                                    |
| `+0x10` | i32       | product_experience      |                                                                                                                                    |
| `+0x14` | u8        | life_experience_type    |                                                                                                                                    |
| `+0x15` | i32       | life_experience         |                                                                                                                                    |
| `+0x19` | u32       | item_key                |                                                                                                                                    |
| `+0x1D` | i64       | item_count              |                                                                                                                                    |
| `+0x25` | u16       | intimacy_character      |                                                                                                                                    |
| `+0x27` | i32       | intimacy_value          |                                                                                                                                    |
| `+0x2B` | i32       | mental_card_key         |                                                                                                                                    |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward                                                                                                 |
| `+0x31` | u8        | exp_grade               |                                                                                                                                    |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward                                                                                                       |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes)                                                                  |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward                                                                                                       |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward                                                                                                         |
| `+0xA4` | u32       | max_fever_point         |                                                                                                                                    |
| `+0xA8` | u32       | add_fever_point         |                                                                                                                                    |
| `+0xAC` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0                                                        |
| `+0xAD` | u8        | season_no               |                                                                                                                                    |
| `+0xAE` | i32       | battle_pass_point       | Points of a type `19` reward                                                                                                       |
| `+0xB2` | i64       | explore_exp             |                                                                                                                                    |

## Layout 1

The Reward Entry is 188 bytes: `edan_pass_open` follows `bonus_money_rate`.

### Reward Entry (188 bytes)

| Offset  | Type      | Field                   | Notes                                                                                                                                                  |
| ------- | --------- | ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------ |
| `+0x00` | u32       | reward_type             | `3` on every entry                                                                                                                                     |
| `+0x04` | i64       | experience              |                                                                                                                                                        |
| `+0x0C` | i32       | skill_experience        |                                                                                                                                                        |
| `+0x10` | i32       | product_experience      |                                                                                                                                                        |
| `+0x14` | u8        | life_experience_type    | `15` on every entry                                                                                                                                    |
| `+0x15` | i32       | life_experience         |                                                                                                                                                        |
| `+0x19` | u32       | item_key                |                                                                                                                                                        |
| `+0x1D` | i64       | item_count              |                                                                                                                                                        |
| `+0x25` | u16       | intimacy_character      |                                                                                                                                                        |
| `+0x27` | i32       | intimacy_value          |                                                                                                                                                        |
| `+0x2B` | i32       | mental_card_key         |                                                                                                                                                        |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward                                                                                                                     |
| `+0x31` | u8        | exp_grade               |                                                                                                                                                        |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward                                                                                                                           |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `0` on every entry |
| `+0x67` | bytes[53] | family_stat             | `family_stat_type` `16` on every entry                                                                                                                 |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward. `0` on every entry                                                                                                       |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward. `0` on every entry                                                                                                         |
| `+0xA4` | u16       | edan_pass_open          | Argument of a type `16` reward. `0` on every entry                                                                                                     |
| `+0xA6` | u32       | max_fever_point         |                                                                                                                                                        |
| `+0xAA` | u32       | add_fever_point         |                                                                                                                                                        |
| `+0xAE` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0                                                                            |
| `+0xAF` | u8        | season_no               |                                                                                                                                                        |
| `+0xB0` | i32       | battle_pass_point       | Points of a type `19` reward. `0` on every entry                                                                                                       |
| `+0xB4` | i64       | explore_exp             |                                                                                                                                                        |

## Notes

- The item, its count and `total_clear_count` equal the
  `GrowthPass_TotalReward` sheet of the version 1784 server datasheets on all
  15 rows. The sheet's second reward column `CS_BaseReward` differs from
  `BaseReward` on keys 2, 7 and 13, and the file has `BaseReward` there.
- The window reads the item with `getRewardItemWrapper()` and its count with
  `getRewardItemCount()` and `total_clear_count` with `getRewardClearCount()` from
  `ToClient_getGrowthPassTotalRewardStaticStatusWrapper(totalRewardKey)`, and
  claims it with `ToClient_requestTotalRewardItem` in
  `panel_window_growthpass_2.luac` (client 3412).
