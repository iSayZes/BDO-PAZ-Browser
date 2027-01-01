# `petchangelook.dbss` Format

## Purpose

The looks a pet can change to, per look key: each record holds the looks of
one `change_look_key` of [`pet.dbss`](pet_dbss.md), each look with its
action index (the look the client asks the server for), its icons, a skill
and, from client 3458 on, a Korean skin name. Fairies use the same table (look
key `25001`) for their skins. Companion `petchangelookoffset.dbss` lists
where every record's payload sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes  | Records                           | Row bytes                 |
| ------ | -------------- | -------------------------- | ------ | --------------------------------- | ------------------------- |
| 5      | 3458 and later | `petchangelook.dbss`       | 70,196 | 149 Record, 149 Payload, 653 Look | 99 to 211, 106 on average |
| 5      | 3458 and later | `petchangelookoffset.dbss` | 1,494  | 149 Offset Row                    | 10                        |
| 4      | 3418 to 3454   | `petchangelook.dbss`       | 62,320 | 653 Look, 149 Payload, 149 Record | 87 to 225, 94 on average  |
| 4      | 3418 to 3454   | `petchangelookoffset.dbss` | 1,494  | 149 Offset Row                    | 10                        |
| 3      | 1433 to 3412   | `petchangelook.dbss`       | 61,219 | 651 Look, 149 Payload, 149 Record | 86 to 184, 92 on average  |
| 3      | 1433 to 3412   | `petchangelookoffset.dbss` | 1,494  | 149 Offset Row                    | 10                        |
| 2      | 1346 to 1430   | `petchangelook.dbss`       | 49,259 | 556 Look, 128 Payload, 128 Record | 83 to 180, 87 on average  |
| 2      | 1346 to 1430   | `petchangelookoffset.dbss` | 1,284  | 128 Offset Row                    | 10                        |
| 1      | 1261 to 1341   | `petchangelook.dbss`       | 48,022 | 546 Look, 125 Payload             | 83 to 169, 87 on average  |
| 1      | 1261 to 1341   | `petchangelookoffset.dbss` | 1,254  | 125 Offset Row                    | 10                        |

| Layout | File                       | Known             | Unknown        |
| ------ | -------------------------- | ----------------- | -------------- |
| 5      | `petchangelook.dbss`       | 66,931 B (95.3%)  | 3,265 B (4.7%) |
| 5      | `petchangelookoffset.dbss` | 1,494 B (100.0%)  | 0 B (0.0%)     |
| 4      | `petchangelook.dbss`       | 61,667 B (99.0%)  | 653 B (1.0%)   |
| 4      | `petchangelookoffset.dbss` | 1,494 B (100.0%)  | 0 B (0.0%)     |
| 3      | `petchangelook.dbss`       | 61,219 B (100.0%) | 0 B (0.0%)     |
| 3      | `petchangelookoffset.dbss` | 1,494 B (100.0%)  | 0 B (0.0%)     |
| 2      | `petchangelook.dbss`       | 49,259 B (100.0%) | 0 B (0.0%)     |
| 2      | `petchangelookoffset.dbss` | 1,284 B (100.0%)  | 0 B (0.0%)     |
| 1      | `petchangelook.dbss`       | 48,022 B (100.0%) | 0 B (0.0%)     |
| 1      | `petchangelookoffset.dbss` | 1,254 B (100.0%)  | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 5 | `78112812d288`  |
| 3561   | Layout 5 | `78112812d288`  |
| 3537   | Layout 5 | `78112812d288`  |
| 3483   | Layout 5 | `78112812d288`  |
| 3482   | Layout 5 | `78112812d288`  |
| 3474   | Layout 5 | `78112812d288`  |
| 3473   | Layout 5 | `78112812d288`  |
| 3464   | Layout 5 | `78112812d288`  |
| 3458   | Layout 5 | `78112812d288`  |
| 3454   | Layout 4 | `78112812d288`  |
| 3444   | Layout 4 | `78112812d288`  |
| 3435   | Layout 4 | `78112812d288`  |
| 3426   | Layout 4 | `78112812d288`  |
| 3418   | Layout 4 | `78112812d288`  |
| 3412   | Layout 3 | `78112812d288`  |
| 3402   | Layout 3 | `78112812d288`  |
| 3396   | Layout 3 | `78112812d288`  |
| 3387   | Layout 3 | `78112812d288`  |
| 3381   | Layout 3 | `78112812d288`  |
| 3373   | Layout 3 | `78112812d288`  |
| 3364   | Layout 3 | `78112812d288`  |
| 3356   | Layout 3 | `78112812d288`  |
| 3349   | Layout 3 | `78112812d288`  |
| 3342   | Layout 3 | `78112812d288`  |
| 3335   | Layout 3 | `78112812d288`  |
| 3326   | Layout 3 | `78112812d288`  |
| 3321   | Layout 3 | `78112812d288`  |
| 3314   | Layout 3 | `78112812d288`  |
| 3303   | Layout 3 | `78112812d288`  |
| 3302   | Layout 3 | `78112812d288`  |
| 3293   | Layout 3 | `78112812d288`  |
| 3283   | Layout 3 | `78112812d288`  |
| 3275   | Layout 3 | `78112812d288`  |
| 3267   | Layout 3 | `78112812d288`  |
| 3258   | Layout 3 | `78112812d288`  |
| 3251   | Layout 3 | `78112812d288`  |
| 3242   | Layout 3 | `78112812d288`  |
| 3235   | Layout 3 | `78112812d288`  |
| 3229   | Layout 3 | `78112812d288`  |
| 3212   | Layout 3 | `78112812d288`  |
| 3203   | Layout 3 | `78112812d288`  |
| 3193   | Layout 3 | `78112812d288`  |
| 3186   | Layout 3 | `78112812d288`  |
| 3177   | Layout 3 | `78112812d288`  |
| 3169   | Layout 3 | `78112812d288`  |
| 3158   | Layout 3 | `78112812d288`  |
| 3151   | Layout 3 | `78112812d288`  |
| 3144   | Layout 3 | `78112812d288`  |
| 3133   | Layout 3 | `78112812d288`  |
| 3125   | Layout 3 | `78112812d288`  |
| 3118   | Layout 3 | `78112812d288`  |
| 3111   | Layout 3 | `78112812d288`  |
| 3103   | Layout 3 | `78112812d288`  |
| 3095   | Layout 3 | `78112812d288`  |
| 3086   | Layout 3 | `78112812d288`  |
| 3072   | Layout 3 | `78112812d288`  |
| 3062   | Layout 3 | `78112812d288`  |
| 3052   | Layout 3 | `78112812d288`  |
| 3045   | Layout 3 | `78112812d288`  |
| 3037   | Layout 3 | `78112812d288`  |
| 3030   | Layout 3 | `78112812d288`  |
| 3021   | Layout 3 | `78112812d288`  |
| 3012   | Layout 3 | `78112812d288`  |
| 3002   | Layout 3 | `78112812d288`  |
| 2995   | Layout 3 | `78112812d288`  |
| 2987   | Layout 3 | `78112812d288`  |
| 2978   | Layout 3 | `78112812d288`  |
| 2970   | Layout 3 | `78112812d288`  |
| 2959   | Layout 3 | `78112812d288`  |
| 2951   | Layout 3 | `78112812d288`  |
| 2942   | Layout 3 | `78112812d288`  |
| 2935   | Layout 3 | `78112812d288`  |
| 2932   | Layout 3 | `78112812d288`  |
| 2923   | Layout 3 | `78112812d288`  |
| 2919   | Layout 3 | `78112812d288`  |
| 2907   | Layout 3 | `78112812d288`  |
| 2900   | Layout 3 | `78112812d288`  |
| 2891   | Layout 3 | `78112812d288`  |
| 2882   | Layout 3 | `78112812d288`  |
| 2872   | Layout 3 | `78112812d288`  |
| 2863   | Layout 3 | `78112812d288`  |
| 2855   | Layout 3 | `78112812d288`  |
| 2849   | Layout 3 | `78112812d288`  |
| 2844   | Layout 3 | `78112812d288`  |
| 2834   | Layout 3 | `78112812d288`  |
| 2825   | Layout 3 | `78112812d288`  |
| 2819   | Layout 3 | `78112812d288`  |
| 2811   | Layout 3 | `78112812d288`  |
| 2803   | Layout 3 | `78112812d288`  |
| 2794   | Layout 3 | `78112812d288`  |
| 2783   | Layout 3 | `78112812d288`  |
| 2774   | Layout 3 | `78112812d288`  |
| 2765   | Layout 3 | `78112812d288`  |
| 2756   | Layout 3 | `78112812d288`  |
| 2750   | Layout 3 | `78112812d288`  |
| 2743   | Layout 3 | `78112812d288`  |
| 2736   | Layout 3 | `78112812d288`  |
| 2726   | Layout 3 | `78112812d288`  |
| 2717   | Layout 3 | `78112812d288`  |
| 2709   | Layout 3 | `78112812d288`  |
| 2703   | Layout 3 | `78112812d288`  |
| 2695   | Layout 3 | `78112812d288`  |
| 2684   | Layout 3 | `78112812d288`  |
| 2672   | Layout 3 | `78112812d288`  |
| 2665   | Layout 3 | `78112812d288`  |
| 2657   | Layout 3 | `78112812d288`  |
| 2649   | Layout 3 | `78112812d288`  |
| 2644   | Layout 3 | `78112812d288`  |
| 2637   | Layout 3 | `78112812d288`  |
| 2629   | Layout 3 | `78112812d288`  |
| 2619   | Layout 3 | `78112812d288`  |
| 2612   | Layout 3 | `78112812d288`  |
| 2606   | Layout 3 | `78112812d288`  |
| 2602   | Layout 3 | `78112812d288`  |
| 2601   | Layout 3 | `78112812d288`  |
| 2592   | Layout 3 | `78112812d288`  |
| 2583   | Layout 3 | `78112812d288`  |
| 2575   | Layout 3 | `78112812d288`  |
| 2567   | Layout 3 | `78112812d288`  |
| 2560   | Layout 3 | `78112812d288`  |
| 2553   | Layout 3 | `78112812d288`  |
| 2545   | Layout 3 | `78112812d288`  |
| 2538   | Layout 3 | `78112812d288`  |
| 2529   | Layout 3 | `78112812d288`  |
| 2519   | Layout 3 | `78112812d288`  |
| 2513   | Layout 3 | `78112812d288`  |
| 2510   | Layout 3 | `78112812d288`  |
| 2507   | Layout 3 | `78112812d288`  |
| 2503   | Layout 3 | `78112812d288`  |
| 2498   | Layout 3 | `78112812d288`  |
| 2492   | Layout 3 | `78112812d288`  |
| 2487   | Layout 3 | `78112812d288`  |
| 2480   | Layout 3 | `78112812d288`  |
| 2474   | Layout 3 | `78112812d288`  |
| 2468   | Layout 3 | `78112812d288`  |
| 2460   | Layout 3 | `78112812d288`  |
| 2453   | Layout 3 | `78112812d288`  |
| 2444   | Layout 3 | `78112812d288`  |
| 2438   | Layout 3 | `78112812d288`  |
| 2434   | Layout 3 | `78112812d288`  |
| 2429   | Layout 3 | `78112812d288`  |
| 2421   | Layout 3 | `78112812d288`  |
| 2414   | Layout 3 | `78112812d288`  |
| 2407   | Layout 3 | `78112812d288`  |
| 2401   | Layout 3 | `78112812d288`  |
| 2397   | Layout 3 | `78112812d288`  |
| 2393   | Layout 3 | `78112812d288`  |
| 2384   | Layout 3 | `78112812d288`  |
| 2378   | Layout 3 | `78112812d288`  |
| 2372   | Layout 3 | `78112812d288`  |
| 2358   | Layout 3 | `78112812d288`  |
| 2352   | Layout 3 | `78112812d288`  |
| 2347   | Layout 3 | `78112812d288`  |
| 2343   | Layout 3 | `78112812d288`  |
| 2335   | Layout 3 | `78112812d288`  |
| 2327   | Layout 3 | `78112812d288`  |
| 2324   | Layout 3 | `78112812d288`  |
| 2319   | Layout 3 | `78112812d288`  |
| 2313   | Layout 3 | `78112812d288`  |
| 2308   | Layout 3 | `78112812d288`  |
| 2302   | Layout 3 | `78112812d288`  |
| 2295   | Layout 3 | `78112812d288`  |
| 2290   | Layout 3 | `78112812d288`  |
| 2284   | Layout 3 | `78112812d288`  |
| 2276   | Layout 3 | `78112812d288`  |
| 2269   | Layout 3 | `78112812d288`  |
| 2259   | Layout 3 | `78112812d288`  |
| 2250   | Layout 3 | `78112812d288`  |
| 2243   | Layout 3 | `78112812d288`  |
| 2235   | Layout 3 | `78112812d288`  |
| 2229   | Layout 3 | `78112812d288`  |
| 2224   | Layout 3 | `78112812d288`  |
| 2218   | Layout 3 | `78112812d288`  |
| 2215   | Layout 3 | `78112812d288`  |
| 2207   | Layout 3 | `78112812d288`  |
| 2203   | Layout 3 | `78112812d288`  |
| 2196   | Layout 3 | `78112812d288`  |
| 2192   | Layout 3 | `78112812d288`  |
| 2189   | Layout 3 | `78112812d288`  |
| 2183   | Layout 3 | `78112812d288`  |
| 2179   | Layout 3 | `78112812d288`  |
| 2171   | Layout 3 | `78112812d288`  |
| 2163   | Layout 3 | `78112812d288`  |
| 2156   | Layout 3 | `78112812d288`  |
| 2151   | Layout 3 | `78112812d288`  |
| 2147   | Layout 3 | `78112812d288`  |
| 2142   | Layout 3 | `78112812d288`  |
| 2138   | Layout 3 | `78112812d288`  |
| 2134   | Layout 3 | `78112812d288`  |
| 2130   | Layout 3 | `78112812d288`  |
| 2122   | Layout 3 | `78112812d288`  |
| 2107   | Layout 3 | `78112812d288`  |
| 2098   | Layout 3 | `78112812d288`  |
| 2089   | Layout 3 | `78112812d288`  |
| 2081   | Layout 3 | `78112812d288`  |
| 2073   | Layout 3 | `78112812d288`  |
| 2067   | Layout 3 | `78112812d288`  |
| 2063   | Layout 3 | `78112812d288`  |
| 2059   | Layout 3 | `78112812d288`  |
| 2052   | Layout 3 | `78112812d288`  |
| 2044   | Layout 3 | `78112812d288`  |
| 2039   | Layout 3 | `78112812d288`  |
| 2032   | Layout 3 | `78112812d288`  |
| 2025   | Layout 3 | `78112812d288`  |
| 2011   | Layout 3 | `78112812d288`  |
| 2005   | Layout 3 | `78112812d288`  |
| 2000   | Layout 3 | `78112812d288`  |
| 1996   | Layout 3 | `78112812d288`  |
| 1991   | Layout 3 | `78112812d288`  |
| 1985   | Layout 3 | `78112812d288`  |
| 1980   | Layout 3 | `78112812d288`  |
| 1969   | Layout 3 | `78112812d288`  |
| 1964   | Layout 3 | `78112812d288`  |
| 1958   | Layout 3 | `78112812d288`  |
| 1950   | Layout 3 | `78112812d288`  |
| 1945   | Layout 3 | `78112812d288`  |
| 1937   | Layout 3 | `78112812d288`  |
| 1933   | Layout 3 | `78112812d288`  |
| 1927   | Layout 3 | `78112812d288`  |
| 1921   | Layout 3 | `78112812d288`  |
| 1914   | Layout 3 | `78112812d288`  |
| 1908   | Layout 3 | `78112812d288`  |
| 1897   | Layout 3 | `78112812d288`  |
| 1892   | Layout 3 | `78112812d288`  |
| 1886   | Layout 3 | `78112812d288`  |
| 1881   | Layout 3 | `78112812d288`  |
| 1871   | Layout 3 | `78112812d288`  |
| 1866   | Layout 3 | `78112812d288`  |
| 1862   | Layout 3 | `78112812d288`  |
| 1854   | Layout 3 | `78112812d288`  |
| 1846   | Layout 3 | `78112812d288`  |
| 1838   | Layout 3 | `78112812d288`  |
| 1832   | Layout 3 | `78112812d288`  |
| 1826   | Layout 3 | `78112812d288`  |
| 1822   | Layout 3 | `78112812d288`  |
| 1818   | Layout 3 | `78112812d288`  |
| 1804   | Layout 3 | `78112812d288`  |
| 1794   | Layout 3 | `78112812d288`  |
| 1790   | Layout 3 | `78112812d288`  |
| 1784   | Layout 3 | `78112812d288`  |
| 1774   | Layout 3 | `78112812d288`  |
| 1771   | Layout 3 | `78112812d288`  |
| 1762   | Layout 3 | `78112812d288`  |
| 1759   | Layout 3 | `78112812d288`  |
| 1754   | Layout 3 | `78112812d288`  |
| 1749   | Layout 3 | `78112812d288`  |
| 1743   | Layout 3 | `78112812d288`  |
| 1737   | Layout 3 | `78112812d288`  |
| 1731   | Layout 3 | `78112812d288`  |
| 1725   | Layout 3 | `78112812d288`  |
| 1717   | Layout 3 | `78112812d288`  |
| 1710   | Layout 3 | `78112812d288`  |
| 1704   | Layout 3 | `78112812d288`  |
| 1698   | Layout 3 | `78112812d288`  |
| 1690   | Layout 3 | `78112812d288`  |
| 1685   | Layout 3 | `78112812d288`  |
| 1680   | Layout 3 | `78112812d288`  |
| 1674   | Layout 3 | `78112812d288`  |
| 1668   | Layout 3 | `78112812d288`  |
| 1659   | Layout 3 | `78112812d288`  |
| 1649   | Layout 3 | `78112812d288`  |
| 1642   | Layout 3 | `78112812d288`  |
| 1636   | Layout 3 | `78112812d288`  |
| 1628   | Layout 3 | `78112812d288`  |
| 1622   | Layout 3 | `78112812d288`  |
| 1614   | Layout 3 | `78112812d288`  |
| 1608   | Layout 3 | `78112812d288`  |
| 1602   | Layout 3 | `78112812d288`  |
| 1598   | Layout 3 | `78112812d288`  |
| 1594   | Layout 3 | `78112812d288`  |
| 1590   | Layout 3 | `78112812d288`  |
| 1587   | Layout 3 | `78112812d288`  |
| 1584   | Layout 3 | `78112812d288`  |
| 1579   | Layout 3 | `78112812d288`  |
| 1572   | Layout 3 | `78112812d288`  |
| 1565   | Layout 3 | `78112812d288`  |
| 1559   | Layout 3 | `78112812d288`  |
| 1554   | Layout 3 | `78112812d288`  |
| 1547   | Layout 3 | `78112812d288`  |
| 1537   | Layout 3 | `78112812d288`  |
| 1529   | Layout 3 | `78112812d288`  |
| 1524   | Layout 3 | `78112812d288`  |
| 1519   | Layout 3 | `78112812d288`  |
| 1509   | Layout 3 | `78112812d288`  |
| 1506   | Layout 3 | `78112812d288`  |
| 1504   | Layout 3 | `78112812d288`  |
| 1500   | Layout 3 | `78112812d288`  |
| 1493   | Layout 3 | `78112812d288`  |
| 1489   | Layout 3 | `78112812d288`  |
| 1485   | Layout 3 | `78112812d288`  |
| 1481   | Layout 3 | `78112812d288`  |
| 1474   | Layout 3 | `78112812d288`  |
| 1466   | Layout 3 | `78112812d288`  |
| 1462   | Layout 3 | `78112812d288`  |
| 1459   | Layout 3 | `78112812d288`  |
| 1453   | Layout 3 | `78112812d288`  |
| 1450   | Layout 3 | `78112812d288`  |
| 1445   | Layout 3 | `78112812d288`  |
| 1439   | Layout 3 | `78112812d288`  |
| 1433   | Layout 3 | `78112812d288`  |
| 1430   | Layout 2 | `78112812d288`  |
| 1426   | Layout 2 | `78112812d288`  |
| 1421   | Layout 2 | `78112812d288`  |
| 1417   | Layout 2 | `78112812d288`  |
| 1416   | Layout 2 | `78112812d288`  |
| 1409   | Layout 2 | `78112812d288`  |
| 1405   | Layout 2 | `78112812d288`  |
| 1401   | Layout 2 | `78112812d288`  |
| 1396   | Layout 2 | `78112812d288`  |
| 1391   | Layout 2 | `78112812d288`  |
| 1390   | Layout 2 | `78112812d288`  |
| 1386   | Layout 2 | `78112812d288`  |
| 1381   | Layout 2 | `78112812d288`  |
| 1379   | Layout 2 | `78112812d288`  |
| 1372   | Layout 2 | `78112812d288`  |
| 1366   | Layout 2 | `78112812d288`  |
| 1364   | Layout 2 | `78112812d288`  |
| 1363   | Layout 2 | `78112812d288`  |
| 1360   | Layout 2 | `78112812d288`  |
| 1358   | Layout 2 | `78112812d288`  |
| 1355   | Layout 2 | `78112812d288`  |
| 1351   | Layout 2 | `78112812d288`  |
| 1348   | Layout 2 | `78112812d288`  |
| 1346   | Layout 2 | `78112812d288`  |
| 1341   | Layout 1 | `78112812d288`  |
| 1340   | Layout 1 | `78112812d288`  |
| 1338   | Layout 1 | `78112812d288`  |
| 1335   | Layout 1 | `78112812d288`  |
| 1333   | Layout 1 | `78112812d288`  |
| 1329   | Layout 1 | `78112812d288`  |
| 1327   | Layout 1 | `78112812d288`  |
| 1324   | Layout 1 | `78112812d288`  |
| 1321   | Layout 1 | `78112812d288`  |
| 1319   | Layout 1 | `78112812d288`  |
| 1318   | Layout 1 | `78112812d288`  |
| 1316   | Layout 1 | `78112812d288`  |
| 1313   | Layout 1 | `78112812d288`  |
| 1311   | Layout 1 | `78112812d288`  |
| 1309   | Layout 1 | `78112812d288`  |
| 1304   | Layout 1 | `78112812d288`  |
| 1292   | Layout 1 | `78112812d288`  |
| 1286   | Layout 1 | `78112812d288`  |
| 1280   | No file  | `78112812d288`  |
| 1276   | No file  | `78112812d288`  |
| 1267   | Layout 1 | `78112812d288`  |
| 1261   | Layout 1 | `78112812d288`  |
| 1256   | No file  | `78112812d288`  |
| 1250   | No file  | `78112812d288`  |
| 1246   | No file  | `78112812d288`  |
| 1239   | No file  | `78112812d288`  |
| 1230   | No file  | `78112812d288`  |
| 1226   | No file  | `78112812d288`  |
| 1220   | No file  | `78112812d288`  |
| 1217   | No file  | `78112812d288`  |
| 1211   | No file  | `78112812d288`  |
| 1210   | No file  | `78112812d288`  |
| 1208   | No file  | `78112812d288`  |
| 1203   | No file  | `78112812d288`  |
| 1197   | No file  | `78112812d288`  |
| 1194   | No file  | `78112812d288`  |
| 1192   | No file  | `78112812d288`  |
| 1187   | No file  | `78112812d288`  |
| 1183   | No file  | `78112812d288`  |
| 1177   | No file  | `78112812d288`  |
| 1173   | No file  | `78112812d288`  |
| 1167   | No file  | `78112812d288`  |
| 1164   | No file  | `78112812d288`  |
| 1156   | No file  | `78112812d288`  |
| 1149   | No file  | `78112812d288`  |
| 1144   | No file  | `78112812d288`  |
| 1137   | No file  | `78112812d288`  |
| 1132   | No file  | `78112812d288`  |
| 1127   | No file  | `78112812d288`  |
| 1122   | No file  | `78112812d288`  |
| 1118   | No file  | `78112812d288`  |
| 1114   | No file  | `78112812d288`  |
| 1109   | No file  | `78112812d288`  |
| 1102   | No file  | `78112812d288`  |
| 1096   | No file  | `78112812d288`  |
| 1088   | No file  | `78112812d288`  |
| 1081   | No file  | `78112812d288`  |
| 1076   | No file  | `78112812d288`  |
| 1069   | No file  | `78112812d288`  |
| 1064   | No file  | `78112812d288`  |
| 1058   | No file  | `78112812d288`  |
| 1051   | No file  | `78112812d288`  |
| 1044   | No file  | `78112812d288`  |
| 1036   | No file  | `78112812d288`  |
| 1026   | No file  | `78112812d288`  |
| 1016   | No file  | `78112812d288`  |
| 1009   | No file  | `78112812d288`  |
| 1005   | No file  | `78112812d288`  |
| 1000   | No file  | `78112812d288`  |
| 998    | No file  | `78112812d288`  |
| 990    | No file  | `78112812d288`  |
| 979    | No file  | `78112812d288`  |
| 972    | No file  | `78112812d288`  |
| 963    | No file  | `78112812d288`  |
| 955    | No file  | `78112812d288`  |
| 946    | No file  | `78112812d288`  |
| 938    | No file  | `78112812d288`  |
| 927    | No file  | `78112812d288`  |
| 911    | No file  | `78112812d288`  |
| 904    | No file  | `78112812d288`  |
| 899    | No file  | `78112812d288`  |
| 894    | No file  | `78112812d288`  |
| 885    | No file  | `78112812d288`  |
| 879    | No file  | `78112812d288`  |
| 872    | No file  | `78112812d288`  |
| 864    | No file  | `78112812d288`  |
| 855    | No file  | `78112812d288`  |
| 853    | No file  | `78112812d288`  |
| 845    | No file  | `78112812d288`  |
| 837    | No file  | `78112812d288`  |
| 829    | No file  | `78112812d288`  |
| 822    | No file  | `78112812d288`  |
| 814    | No file  | `78112812d288`  |
| 805    | No file  | `78112812d288`  |
| 794    | No file  | `78112812d288`  |
| 787    | No file  | `78112812d288`  |
| 780    | No file  | `78112812d288`  |
| 771    | No file  | `78112812d288`  |
| 760    | No file  | `78112812d288`  |
| 748    | No file  | `78112812d288`  |
| 741    | No file  | `78112812d288`  |
| 736    | No file  | `78112812d288`  |
| 731    | No file  | `78112812d288`  |
| 723    | No file  | `78112812d288`  |
| 711    | No file  | `78112812d288`  |
| 707    | No file  | `78112812d288`  |
| 697    | No file  | `78112812d288`  |
| 689    | No file  | `78112812d288`  |
| 683    | No file  | `78112812d288`  |
| 678    | No file  | `78112812d288`  |
| 670    | No file  | `78112812d288`  |
| 661    | No file  | `78112812d288`  |
| 656    | No file  | `78112812d288`  |
| 652    | No file  | `78112812d288`  |
| 643    | No file  | `78112812d288`  |
| 637    | No file  | `78112812d288`  |
| 630    | No file  | `78112812d288`  |
| 627    | No file  | `78112812d288`  |
| 621    | No file  | `78112812d288`  |
| 617    | No file  | `78112812d288`  |
| 615    | No file  | `78112812d288`  |
| 606    | No file  | `78112812d288`  |
| 599    | No file  | `78112812d288`  |
| 592    | No file  | `78112812d288`  |
| 586    | No file  | `78112812d288`  |
| 577    | No file  | `78112812d288`  |
| 569    | No file  | `78112812d288`  |
| 561    | No file  | `78112812d288`  |
| 554    | No file  | `78112812d288`  |
| 542    | No file  | `78112812d288`  |
| 532    | No file  | `78112812d288`  |
| 531    | No file  | `78112812d288`  |
| 526    | No file  | `78112812d288`  |
| 521    | No file  | `78112812d288`  |
| 517    | No file  | `78112812d288`  |
| 510    | No file  | `78112812d288`  |
| 508    | No file  | `78112812d288`  |
| 504    | No file  | `78112812d288`  |
| 497    | No file  | `78112812d288`  |
| 491    | No file  | `78112812d288`  |
| 485    | No file  | `78112812d288`  |
| 478    | No file  | `78112812d288`  |
| 472    | No file  | `78112812d288`  |
| 466    | No file  | `78112812d288`  |
| 457    | No file  | `78112812d288`  |
| 452    | No file  | `78112812d288`  |
| 449    | No file  | `78112812d288`  |
| 435    | No file  | `78112812d288`  |

<!-- versions:end -->

## Companion Files

| File                        | Required | Role                                                                          |
| --------------------------- | -------- | ----------------------------------------------------------------------------- |
| `petchangelookoffset.dbss`  | Optional | `change_look_key -> (offset, size)` of every payload; the parser walks the main file without it |
| `pet.dbss` + `petoffset.dbss` | Optional | The LOC names of the pets whose `change_look_key` is the record's key       |

The handler names a look's skill by its LOC type 10 name (`skill_no`).

All multi-byte values are little-endian.

## Layout 5

### File Layout

A record count, then the records back to back. Each record is a 2-byte key
prefix and the payload that `petchangelookoffset.dbss` addresses.

| Offset  | Type          | Field   | Notes             |
| ------- | ------------- | ------- | ----------------- |
| `+0x00` | u32           | count   | Number of records |
| `+0x04` | Record[count] | records | See Record        |

### Record (variable: 2 bytes + payload)

| Offset  | Type    | Field      | Notes                                                 |
| ------- | ------- | ---------- | ----------------------------------------------------- |
| `+0x00` | u16     | key_prefix | Equals `change_look_key`                              |
| `+0x02` | Payload | payload    | `size` bytes; the offset row points at this field     |

### Payload (variable: 6 bytes + looks, size from `petchangelookoffset.dbss`)

| Offset  | Type             | Field           | Notes                                                                 |
| ------- | ---------------- | --------------- | --------------------------------------------------------------------- |
| `+0x00` | u16              | change_look_key | The `change_look_key` of [`pet.dbss`](pet_dbss.md); equals the key prefix |
| `+0x02` | u32              | look_count      | Number of looks; 1 to 16 on client 3474                               |
| `+0x06` | Look[look_count] | looks           | See Look                                                              |

### Look (variable: 45 bytes + icon paths and skin name)

| Offset               | Type     | Field                   | Notes                                                                       |
| -------------------- | -------- | ----------------------- | --------------------------------------------------------------------------- |
| `+0x00`              | u32      | action_index            | The look's index, unique within its record                                  |
| `+0x04`              | str8     | icon_path               | Pet window icon (`New_UI_Common_forLua\Window\Stable\Pet\...`)              |
| `icon_path+0x00`     | str8     | icon_path_1             | Fairy skin slot icon; empty except on look key `25001` (fairy skins)        |
| `icon_path_1+0x00`   | str8     | icon_path_2             | Fairy window title image; empty except on look key `25001`                  |
| `icon_path_2+0x00`   | u16      | skill_level             | Level of the look's `gc::SkillKey`; `1` with a skill, else `0`              |
| `icon_path_2+0x02`   | u16      | skill_no                | Skill number of the look's skill (LOC type 10 names it); `0` for none      |
| `icon_path_2+0x04`   | u8       | unknown_icon_path_2_04  | `1` on the six looks with a skill, `0` on the rest (client 3474)           |
| `icon_path_2+0x05`   | str16    | skin_name_kr            | Korean skin name; empty except on ten looks of key `25001`                  |
| `skin_name_kr+0x00`  | u8       | unknown_skin_name_kr_00 | `0` on every look (client 3474)                                             |
| `skin_name_kr+0x01`  | bytes[3] | unknown_skin_name_kr_01 | `63 4F 37` on every look (client 3474)                                      |

### `petchangelookoffset.dbss`

Bare offset table into `petchangelook.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                 |
| ------- | ----------------- | ----- | ------------------------------------- |
| `+0x00` | u32               | count | Equals the `petchangelook.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                        |

### Offset Row (10 bytes)

| Offset  | Type | Field           | Notes                                                                       |
| ------- | ---- | --------------- | --------------------------------------------------------------------------- |
| `+0x00` | u16  | change_look_key | Key of the record it points at                                              |
| `+0x02` | u32  | offset          | Absolute byte offset in `petchangelook.dbss` of the payload, past the key prefix |
| `+0x06` | u32  | size            | Payload size in bytes, without the key prefix                               |

The offset rows are not in file order; read in offset order they cover the
main file from `+0x04` to its end, each record's key prefix included.

## Layout 4

### Look (variable: 33 bytes + icon paths)

Clients 3418 to 3454 end the look after `unknown_icon_path_2_04`: no skin
name or tail bytes.

| Offset             | Type | Field                  | Notes                                                    |
| ------------------ | ---- | ---------------------- | -------------------------------------------------------- |
| `+0x00`            | u32  | action_index           |                                                          |
| `+0x04`            | str8 | icon_path              |                                                          |
| `icon_path+0x00`   | str8 | icon_path_1            |                                                          |
| `icon_path_1+0x00` | str8 | icon_path_2            |                                                          |
| `icon_path_2+0x00` | u16  | skill_level            |                                                          |
| `icon_path_2+0x02` | u16  | skill_no               |                                                          |
| `icon_path_2+0x04` | u8   | unknown_icon_path_2_04 | `1` on the four looks with a skill, `0` on the rest (client 3454) |

## Layout 3

### Look (variable: 32 bytes + icon paths)

Clients 1433 to 3412 end the look after the skill: no
`unknown_icon_path_2_04`, skin name or tail bytes.

| Offset             | Type | Field        | Notes                                              |
| ------------------ | ---- | ------------ | -------------------------------------------------- |
| `+0x00`            | u32  | action_index |                                                    |
| `+0x04`            | str8 | icon_path    |                                                    |
| `icon_path+0x00`   | str8 | icon_path_1  |                                                    |
| `icon_path_1+0x00` | str8 | icon_path_2  |                                                    |
| `icon_path_2+0x00` | u16  | skill_level  | `1` on the one look with a skill (client 1784)     |
| `icon_path_2+0x02` | u16  | skill_no     | `49166` on look key `25001`, action index `6`      |

## Layout 2

### Look (variable: 28 bytes + icon paths)

Clients 1346 to 1430 end the look after the icon paths: no skill.

| Offset             | Type | Field        | Notes |
| ------------------ | ---- | ------------ | ----- |
| `+0x00`            | u32  | action_index |       |
| `+0x04`            | str8 | icon_path    |       |
| `icon_path+0x00`   | str8 | icon_path_1  |       |
| `icon_path_1+0x00` | str8 | icon_path_2  |       |

## Layout 1

Clients 1261 to 1341 have no key prefix in front of the payloads. The offset
rows point at the same field, `change_look_key`. The looks are those of
Layout 2.

### File Layout

| Offset  | Type                | Field   | Notes |
| ------- | ------------------- | ------- | ----- |
| `+0x00` | u32                 | count   |       |
| `+0x04` | Payload[count] | records |       |

## Fairy Skins

On client 3474 look key `25001` holds the fairy skins. Ten of its looks
store a skin name and both extra icons (`Combine\Etc\...`), six of them a
skill:

| `action_index` | `skin_name_kr`  | `skill_no` | Skill (LOC type 10) |
| -------------- | --------------- | ---------- | ------------------- |
| 5              | 파크 요정       | 0          |                     |
| 6              | 똑딱똑딱 요정   | 49166      | Skill EXP +10%      |
| 7              | 월향화 요정     | 49182      | Death Penalty Resistance +5% |
| 8              | 베네실 요정     | 49183      | Processing EXP +10% |
| 9              | 키벨리우스 요정 | 49182      | Death Penalty Resistance +5% |
| 10             | 흑정령 요정     | 0          |                     |
| 11             | 진혼 요정       | 0          |                     |
| 12             | 명혼 요정       | 0          |                     |
| 18             | 새싹 꼬마 요정  | 49185      | Fishing EXP +20%    |
| 19             | 새벽 꼬마 요정  | 49184      | Combat EXP +200%    |

## Field Names

The `Pet_ChangeLook_Table` sheet of the version 1784 server datasheets has the
columns `PetChangeLookKey`, `ActionIndex`, `IconPath`, `IconPath1`, `IconPath2`
and `SkillNo`, and its 560 rows match the file by (`PetChangeLookKey`,
`ActionIndex`) on all 560 looks and all four value columns, on client 1784 and
on client 3474 (653 looks). Empty cells (`<null>`) are the empty strings and the
zero `skill_no` of the file. The 2016 client's debug symbols have
`gc::PetChangeLookStaticStatus` with a u16 `_petChangeLookKey` and a map from a
u32 to `_PET_LOOK_DATA` (`_iconPath` only), the `action_index` to `icon_path`
part of the record. `skill_level` and `skill_no` are one `gc::SkillKey`, level
first, as in [`petequipskill.bss`](../bss/petequipskill_bss.md); `skill_level`
is `1` exactly where `SkillNo` is set.

The client Lua of client 3474 reads the table through
`ToClient_getPetChangeLookCount(petStaticStatus)`,
`ToClient_getPetChangeLook_IconPath(petStaticStatus, lookIndex)` and
`ToClient_getPetChangeLook_ActionIndex(petStaticStatus, lookIndex)` in the
pet look change window (`panel_window_petlookchange_all_1.luac`), which
lists a pet only when it has more than one look and requests the change by
action index. The fairy skin window
(`panel_window_fairyskinchange_all_new_1.luac`) reads a look's
`getIconPath1()`, `getSkinName()`, `getShowSkinList()` and
`getChangeLookSkillKey()`. `skin_name_kr` is the only text field besides
the paths, so it is the skin name; which of the two u8 fields is
`getShowSkinList()` is open.

## Notes

- The looks two neighbouring clients share hold the same values across a
  layout change: all 546 on clients 1341 and 1346, all 556 on 1430 and 1433,
  all 651 on 3412 and 3418, and 651 of 653 on 3454 and 3458. The other two are
  the fairy skins `18` and `19`, which got their skill and new icons with
  client 3458.
- On client 3474 the 653 looks are 149 records, on client 1784 the 560 looks
  are 130.
- The pet whose `change_look_key` is `23061` has no record, and nine
  records (`35001`, `49007`, `49009` to `49014`, `49017`) belong to no pet
  of `pet.dbss` (client 3474).
- `unknown_skin_name_kr_01` holds the same three bytes on every look, which
  reads as the unset upper bytes of a 4-byte member whose low byte is
  `unknown_skin_name_kr_00`, like the alignment bytes of
  [`petfusionnew.dbss`](petfusionnew_dbss.md); no source names it.
- The fairy info window (`panel_window_fairy_all_2.luac`) shows the
  current skin's `getIconPath2()` as its title image; the fairy skin window
  shows `getIconPath1()` in each skin slot.

## Open Questions

### The Two u8 Fields of Layout 5

`unknown_icon_path_2_04` is `1` on the six looks with a skill (client 3474).
It came with client 3418, before the skin name, and turned from `0` to `1` on
the two looks that got a skill with client 3458, so it may mark the skill as
present. `unknown_skin_name_kr_00` is `0` on every look. The fairy skin window
reads `getShowSkinList()` (show a skin the player does not own yet) for each
look. One of the two bytes may be that flag, but the client data does not tell
which.
