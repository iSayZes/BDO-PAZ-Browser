# `pcroommaid.bss` Format

## Purpose

The PC room maids and butlers: a u32 count and the character key of
every [`maid.dbss`](../dbss/maid_dbss.md) row whose `pc_room_type` is set, in
`maid.dbss` row order.
On client 3474 these are the eight keys `18964` to `18967` and `18974` to
`18977`, each a Fairy Chiara or Ethan the Butler with the `[Oasis]` name
prefix (LOC type 6).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `pcroommaid.bss` | 36    | 8 Row   | 4         |
| 1      | 1230 to 3537   | `pcroommaid.bss` | 20    | 8 Row   | 2         |

| Layout | File             | Known         | Unknown    |
| ------ | ---------------- | ------------- | ---------- |
| 2      | `pcroommaid.bss` | 36 B (100.0%) | 0 B (0.0%) |
| 1      | `pcroommaid.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `74298a98841b`  |
| 3561   | Layout 2 | `74298a98841b`  |
| 3537   | Layout 1 | `74298a98841b`  |
| 3483   | Layout 1 | `74298a98841b`  |
| 3482   | Layout 1 | `74298a98841b`  |
| 3474   | Layout 1 | `74298a98841b`  |
| 3473   | Layout 1 | `74298a98841b`  |
| 3464   | Layout 1 | `74298a98841b`  |
| 3458   | Layout 1 | `74298a98841b`  |
| 3454   | Layout 1 | `74298a98841b`  |
| 3444   | Layout 1 | `74298a98841b`  |
| 3435   | Layout 1 | `74298a98841b`  |
| 3426   | Layout 1 | `74298a98841b`  |
| 3418   | Layout 1 | `74298a98841b`  |
| 3412   | Layout 1 | `74298a98841b`  |
| 3402   | Layout 1 | `74298a98841b`  |
| 3396   | Layout 1 | `74298a98841b`  |
| 3387   | Layout 1 | `74298a98841b`  |
| 3381   | Layout 1 | `74298a98841b`  |
| 3373   | Layout 1 | `74298a98841b`  |
| 3364   | Layout 1 | `74298a98841b`  |
| 3356   | Layout 1 | `74298a98841b`  |
| 3349   | Layout 1 | `74298a98841b`  |
| 3342   | Layout 1 | `74298a98841b`  |
| 3335   | Layout 1 | `74298a98841b`  |
| 3326   | Layout 1 | `74298a98841b`  |
| 3321   | Layout 1 | `74298a98841b`  |
| 3314   | Layout 1 | `74298a98841b`  |
| 3303   | Layout 1 | `74298a98841b`  |
| 3302   | Layout 1 | `74298a98841b`  |
| 3293   | Layout 1 | `74298a98841b`  |
| 3283   | Layout 1 | `74298a98841b`  |
| 3275   | Layout 1 | `74298a98841b`  |
| 3267   | Layout 1 | `74298a98841b`  |
| 3258   | Layout 1 | `74298a98841b`  |
| 3251   | Layout 1 | `74298a98841b`  |
| 3242   | Layout 1 | `74298a98841b`  |
| 3235   | Layout 1 | `74298a98841b`  |
| 3229   | Layout 1 | `74298a98841b`  |
| 3212   | Layout 1 | `74298a98841b`  |
| 3203   | Layout 1 | `74298a98841b`  |
| 3193   | Layout 1 | `74298a98841b`  |
| 3186   | Layout 1 | `74298a98841b`  |
| 3177   | Layout 1 | `74298a98841b`  |
| 3169   | Layout 1 | `74298a98841b`  |
| 3158   | Layout 1 | `74298a98841b`  |
| 3151   | Layout 1 | `74298a98841b`  |
| 3144   | Layout 1 | `74298a98841b`  |
| 3133   | Layout 1 | `74298a98841b`  |
| 3125   | Layout 1 | `74298a98841b`  |
| 3118   | Layout 1 | `74298a98841b`  |
| 3111   | Layout 1 | `74298a98841b`  |
| 3103   | Layout 1 | `74298a98841b`  |
| 3095   | Layout 1 | `74298a98841b`  |
| 3086   | Layout 1 | `74298a98841b`  |
| 3072   | Layout 1 | `74298a98841b`  |
| 3062   | Layout 1 | `74298a98841b`  |
| 3052   | Layout 1 | `74298a98841b`  |
| 3045   | Layout 1 | `74298a98841b`  |
| 3037   | Layout 1 | `74298a98841b`  |
| 3030   | Layout 1 | `74298a98841b`  |
| 3021   | Layout 1 | `74298a98841b`  |
| 3012   | Layout 1 | `74298a98841b`  |
| 3002   | Layout 1 | `74298a98841b`  |
| 2995   | Layout 1 | `74298a98841b`  |
| 2987   | Layout 1 | `74298a98841b`  |
| 2978   | Layout 1 | `74298a98841b`  |
| 2970   | Layout 1 | `74298a98841b`  |
| 2959   | Layout 1 | `74298a98841b`  |
| 2951   | Layout 1 | `74298a98841b`  |
| 2942   | Layout 1 | `74298a98841b`  |
| 2935   | Layout 1 | `74298a98841b`  |
| 2932   | Layout 1 | `74298a98841b`  |
| 2923   | Layout 1 | `74298a98841b`  |
| 2919   | Layout 1 | `74298a98841b`  |
| 2907   | Layout 1 | `74298a98841b`  |
| 2900   | Layout 1 | `74298a98841b`  |
| 2891   | Layout 1 | `74298a98841b`  |
| 2882   | Layout 1 | `74298a98841b`  |
| 2872   | Layout 1 | `74298a98841b`  |
| 2863   | Layout 1 | `74298a98841b`  |
| 2855   | Layout 1 | `74298a98841b`  |
| 2849   | Layout 1 | `74298a98841b`  |
| 2844   | Layout 1 | `74298a98841b`  |
| 2834   | Layout 1 | `74298a98841b`  |
| 2825   | Layout 1 | `74298a98841b`  |
| 2819   | Layout 1 | `74298a98841b`  |
| 2811   | Layout 1 | `74298a98841b`  |
| 2803   | Layout 1 | `74298a98841b`  |
| 2794   | Layout 1 | `74298a98841b`  |
| 2783   | Layout 1 | `74298a98841b`  |
| 2774   | Layout 1 | `74298a98841b`  |
| 2765   | Layout 1 | `74298a98841b`  |
| 2756   | Layout 1 | `74298a98841b`  |
| 2750   | Layout 1 | `74298a98841b`  |
| 2743   | Layout 1 | `74298a98841b`  |
| 2736   | Layout 1 | `74298a98841b`  |
| 2726   | Layout 1 | `74298a98841b`  |
| 2717   | Layout 1 | `74298a98841b`  |
| 2709   | Layout 1 | `74298a98841b`  |
| 2703   | Layout 1 | `74298a98841b`  |
| 2695   | Layout 1 | `74298a98841b`  |
| 2684   | Layout 1 | `74298a98841b`  |
| 2672   | Layout 1 | `74298a98841b`  |
| 2665   | Layout 1 | `74298a98841b`  |
| 2657   | Layout 1 | `74298a98841b`  |
| 2649   | Layout 1 | `74298a98841b`  |
| 2644   | Layout 1 | `74298a98841b`  |
| 2637   | Layout 1 | `74298a98841b`  |
| 2629   | Layout 1 | `74298a98841b`  |
| 2619   | Layout 1 | `74298a98841b`  |
| 2612   | Layout 1 | `74298a98841b`  |
| 2606   | Layout 1 | `74298a98841b`  |
| 2602   | Layout 1 | `74298a98841b`  |
| 2601   | Layout 1 | `74298a98841b`  |
| 2592   | Layout 1 | `74298a98841b`  |
| 2583   | Layout 1 | `74298a98841b`  |
| 2575   | Layout 1 | `74298a98841b`  |
| 2567   | Layout 1 | `74298a98841b`  |
| 2560   | Layout 1 | `74298a98841b`  |
| 2553   | Layout 1 | `74298a98841b`  |
| 2545   | Layout 1 | `74298a98841b`  |
| 2538   | Layout 1 | `74298a98841b`  |
| 2529   | Layout 1 | `74298a98841b`  |
| 2519   | Layout 1 | `74298a98841b`  |
| 2513   | Layout 1 | `74298a98841b`  |
| 2510   | Layout 1 | `74298a98841b`  |
| 2507   | Layout 1 | `74298a98841b`  |
| 2503   | Layout 1 | `74298a98841b`  |
| 2498   | Layout 1 | `74298a98841b`  |
| 2492   | Layout 1 | `74298a98841b`  |
| 2487   | Layout 1 | `74298a98841b`  |
| 2480   | Layout 1 | `74298a98841b`  |
| 2474   | Layout 1 | `74298a98841b`  |
| 2468   | Layout 1 | `74298a98841b`  |
| 2460   | Layout 1 | `74298a98841b`  |
| 2453   | Layout 1 | `74298a98841b`  |
| 2444   | Layout 1 | `74298a98841b`  |
| 2438   | Layout 1 | `74298a98841b`  |
| 2434   | Layout 1 | `74298a98841b`  |
| 2429   | Layout 1 | `74298a98841b`  |
| 2421   | Layout 1 | `74298a98841b`  |
| 2414   | Layout 1 | `74298a98841b`  |
| 2407   | Layout 1 | `74298a98841b`  |
| 2401   | Layout 1 | `74298a98841b`  |
| 2397   | Layout 1 | `74298a98841b`  |
| 2393   | Layout 1 | `74298a98841b`  |
| 2384   | Layout 1 | `74298a98841b`  |
| 2378   | Layout 1 | `74298a98841b`  |
| 2372   | Layout 1 | `74298a98841b`  |
| 2358   | Layout 1 | `74298a98841b`  |
| 2352   | Layout 1 | `74298a98841b`  |
| 2347   | Layout 1 | `74298a98841b`  |
| 2343   | Layout 1 | `74298a98841b`  |
| 2335   | Layout 1 | `74298a98841b`  |
| 2327   | Layout 1 | `74298a98841b`  |
| 2324   | Layout 1 | `74298a98841b`  |
| 2319   | Layout 1 | `74298a98841b`  |
| 2313   | Layout 1 | `74298a98841b`  |
| 2308   | Layout 1 | `74298a98841b`  |
| 2302   | Layout 1 | `74298a98841b`  |
| 2295   | Layout 1 | `74298a98841b`  |
| 2290   | Layout 1 | `74298a98841b`  |
| 2284   | Layout 1 | `74298a98841b`  |
| 2276   | Layout 1 | `74298a98841b`  |
| 2269   | Layout 1 | `74298a98841b`  |
| 2259   | Layout 1 | `74298a98841b`  |
| 2250   | Layout 1 | `74298a98841b`  |
| 2243   | Layout 1 | `74298a98841b`  |
| 2235   | Layout 1 | `74298a98841b`  |
| 2229   | Layout 1 | `74298a98841b`  |
| 2224   | Layout 1 | `74298a98841b`  |
| 2218   | Layout 1 | `74298a98841b`  |
| 2215   | Layout 1 | `74298a98841b`  |
| 2207   | Layout 1 | `74298a98841b`  |
| 2203   | Layout 1 | `74298a98841b`  |
| 2196   | Layout 1 | `74298a98841b`  |
| 2192   | Layout 1 | `74298a98841b`  |
| 2189   | Layout 1 | `74298a98841b`  |
| 2183   | Layout 1 | `74298a98841b`  |
| 2179   | Layout 1 | `74298a98841b`  |
| 2171   | Layout 1 | `74298a98841b`  |
| 2163   | Layout 1 | `74298a98841b`  |
| 2156   | Layout 1 | `74298a98841b`  |
| 2151   | Layout 1 | `74298a98841b`  |
| 2147   | Layout 1 | `74298a98841b`  |
| 2142   | Layout 1 | `74298a98841b`  |
| 2138   | Layout 1 | `74298a98841b`  |
| 2134   | Layout 1 | `74298a98841b`  |
| 2130   | Layout 1 | `74298a98841b`  |
| 2122   | Layout 1 | `74298a98841b`  |
| 2107   | Layout 1 | `74298a98841b`  |
| 2098   | Layout 1 | `74298a98841b`  |
| 2089   | Layout 1 | `74298a98841b`  |
| 2081   | Layout 1 | `74298a98841b`  |
| 2073   | Layout 1 | `74298a98841b`  |
| 2067   | Layout 1 | `74298a98841b`  |
| 2063   | Layout 1 | `74298a98841b`  |
| 2059   | Layout 1 | `74298a98841b`  |
| 2052   | Layout 1 | `74298a98841b`  |
| 2044   | Layout 1 | `74298a98841b`  |
| 2039   | Layout 1 | `74298a98841b`  |
| 2032   | Layout 1 | `74298a98841b`  |
| 2025   | Layout 1 | `74298a98841b`  |
| 2011   | Layout 1 | `74298a98841b`  |
| 2005   | Layout 1 | `74298a98841b`  |
| 2000   | Layout 1 | `74298a98841b`  |
| 1996   | Layout 1 | `74298a98841b`  |
| 1991   | Layout 1 | `74298a98841b`  |
| 1985   | Layout 1 | `74298a98841b`  |
| 1980   | Layout 1 | `74298a98841b`  |
| 1969   | Layout 1 | `74298a98841b`  |
| 1964   | Layout 1 | `74298a98841b`  |
| 1958   | Layout 1 | `74298a98841b`  |
| 1950   | Layout 1 | `74298a98841b`  |
| 1945   | Layout 1 | `74298a98841b`  |
| 1937   | Layout 1 | `74298a98841b`  |
| 1933   | Layout 1 | `74298a98841b`  |
| 1927   | Layout 1 | `74298a98841b`  |
| 1921   | Layout 1 | `74298a98841b`  |
| 1914   | Layout 1 | `74298a98841b`  |
| 1908   | Layout 1 | `74298a98841b`  |
| 1897   | Layout 1 | `74298a98841b`  |
| 1892   | Layout 1 | `74298a98841b`  |
| 1886   | Layout 1 | `74298a98841b`  |
| 1881   | Layout 1 | `74298a98841b`  |
| 1871   | Layout 1 | `74298a98841b`  |
| 1866   | Layout 1 | `74298a98841b`  |
| 1862   | Layout 1 | `74298a98841b`  |
| 1854   | Layout 1 | `74298a98841b`  |
| 1846   | Layout 1 | `74298a98841b`  |
| 1838   | Layout 1 | `74298a98841b`  |
| 1832   | Layout 1 | `74298a98841b`  |
| 1826   | Layout 1 | `74298a98841b`  |
| 1822   | Layout 1 | `74298a98841b`  |
| 1818   | Layout 1 | `74298a98841b`  |
| 1804   | Layout 1 | `74298a98841b`  |
| 1794   | Layout 1 | `74298a98841b`  |
| 1790   | Layout 1 | `74298a98841b`  |
| 1784   | Layout 1 | `74298a98841b`  |
| 1774   | Layout 1 | `74298a98841b`  |
| 1771   | Layout 1 | `74298a98841b`  |
| 1762   | Layout 1 | `74298a98841b`  |
| 1759   | Layout 1 | `74298a98841b`  |
| 1754   | Layout 1 | `74298a98841b`  |
| 1749   | Layout 1 | `74298a98841b`  |
| 1743   | Layout 1 | `74298a98841b`  |
| 1737   | Layout 1 | `74298a98841b`  |
| 1731   | Layout 1 | `74298a98841b`  |
| 1725   | Layout 1 | `74298a98841b`  |
| 1717   | Layout 1 | `74298a98841b`  |
| 1710   | Layout 1 | `74298a98841b`  |
| 1704   | Layout 1 | `74298a98841b`  |
| 1698   | Layout 1 | `74298a98841b`  |
| 1690   | Layout 1 | `74298a98841b`  |
| 1685   | Layout 1 | `74298a98841b`  |
| 1680   | Layout 1 | `74298a98841b`  |
| 1674   | Layout 1 | `74298a98841b`  |
| 1668   | Layout 1 | `74298a98841b`  |
| 1659   | Layout 1 | `74298a98841b`  |
| 1649   | Layout 1 | `74298a98841b`  |
| 1642   | Layout 1 | `74298a98841b`  |
| 1636   | Layout 1 | `74298a98841b`  |
| 1628   | Layout 1 | `74298a98841b`  |
| 1622   | Layout 1 | `74298a98841b`  |
| 1614   | Layout 1 | `74298a98841b`  |
| 1608   | Layout 1 | `74298a98841b`  |
| 1602   | Layout 1 | `74298a98841b`  |
| 1598   | Layout 1 | `74298a98841b`  |
| 1594   | Layout 1 | `74298a98841b`  |
| 1590   | Layout 1 | `74298a98841b`  |
| 1587   | Layout 1 | `74298a98841b`  |
| 1584   | Layout 1 | `74298a98841b`  |
| 1579   | Layout 1 | `74298a98841b`  |
| 1572   | Layout 1 | `74298a98841b`  |
| 1565   | Layout 1 | `74298a98841b`  |
| 1559   | Layout 1 | `74298a98841b`  |
| 1554   | Layout 1 | `74298a98841b`  |
| 1547   | Layout 1 | `74298a98841b`  |
| 1537   | Layout 1 | `74298a98841b`  |
| 1529   | Layout 1 | `74298a98841b`  |
| 1524   | Layout 1 | `74298a98841b`  |
| 1519   | Layout 1 | `74298a98841b`  |
| 1509   | Layout 1 | `74298a98841b`  |
| 1506   | Layout 1 | `74298a98841b`  |
| 1504   | Layout 1 | `74298a98841b`  |
| 1500   | Layout 1 | `74298a98841b`  |
| 1493   | Layout 1 | `74298a98841b`  |
| 1489   | Layout 1 | `74298a98841b`  |
| 1485   | Layout 1 | `74298a98841b`  |
| 1481   | Layout 1 | `74298a98841b`  |
| 1474   | Layout 1 | `74298a98841b`  |
| 1466   | Layout 1 | `74298a98841b`  |
| 1462   | Layout 1 | `74298a98841b`  |
| 1459   | Layout 1 | `74298a98841b`  |
| 1453   | Layout 1 | `74298a98841b`  |
| 1450   | Layout 1 | `74298a98841b`  |
| 1445   | Layout 1 | `74298a98841b`  |
| 1439   | Layout 1 | `74298a98841b`  |
| 1433   | Layout 1 | `74298a98841b`  |
| 1430   | Layout 1 | `74298a98841b`  |
| 1426   | Layout 1 | `74298a98841b`  |
| 1421   | Layout 1 | `74298a98841b`  |
| 1417   | Layout 1 | `74298a98841b`  |
| 1416   | Layout 1 | `74298a98841b`  |
| 1409   | Layout 1 | `74298a98841b`  |
| 1405   | Layout 1 | `74298a98841b`  |
| 1401   | Layout 1 | `74298a98841b`  |
| 1396   | Layout 1 | `74298a98841b`  |
| 1391   | Layout 1 | `74298a98841b`  |
| 1390   | Layout 1 | `74298a98841b`  |
| 1386   | Layout 1 | `74298a98841b`  |
| 1381   | Layout 1 | `74298a98841b`  |
| 1379   | Layout 1 | `74298a98841b`  |
| 1372   | Layout 1 | `74298a98841b`  |
| 1366   | Layout 1 | `74298a98841b`  |
| 1364   | Layout 1 | `74298a98841b`  |
| 1363   | Layout 1 | `74298a98841b`  |
| 1360   | Layout 1 | `74298a98841b`  |
| 1358   | Layout 1 | `74298a98841b`  |
| 1355   | Layout 1 | `74298a98841b`  |
| 1351   | Layout 1 | `74298a98841b`  |
| 1348   | Layout 1 | `74298a98841b`  |
| 1346   | Layout 1 | `74298a98841b`  |
| 1341   | Layout 1 | `74298a98841b`  |
| 1340   | Layout 1 | `74298a98841b`  |
| 1338   | Layout 1 | `74298a98841b`  |
| 1335   | Layout 1 | `74298a98841b`  |
| 1333   | Layout 1 | `74298a98841b`  |
| 1329   | Layout 1 | `74298a98841b`  |
| 1327   | Layout 1 | `74298a98841b`  |
| 1324   | Layout 1 | `74298a98841b`  |
| 1321   | Layout 1 | `74298a98841b`  |
| 1319   | Layout 1 | `74298a98841b`  |
| 1318   | Layout 1 | `74298a98841b`  |
| 1316   | Layout 1 | `74298a98841b`  |
| 1313   | Layout 1 | `74298a98841b`  |
| 1311   | Layout 1 | `74298a98841b`  |
| 1309   | Layout 1 | `74298a98841b`  |
| 1304   | Layout 1 | `74298a98841b`  |
| 1292   | Layout 1 | `74298a98841b`  |
| 1286   | Layout 1 | `74298a98841b`  |
| 1280   | Layout 1 | `74298a98841b`  |
| 1276   | Layout 1 | `74298a98841b`  |
| 1267   | Layout 1 | `74298a98841b`  |
| 1261   | Layout 1 | `74298a98841b`  |
| 1256   | Layout 1 | `74298a98841b`  |
| 1250   | Layout 1 | `74298a98841b`  |
| 1246   | Layout 1 | `74298a98841b`  |
| 1239   | Layout 1 | `74298a98841b`  |
| 1230   | Layout 1 | `74298a98841b`  |
| 1226   | No file  | `74298a98841b`  |
| 1220   | No file  | `74298a98841b`  |
| 1217   | No file  | `74298a98841b`  |
| 1211   | No file  | `74298a98841b`  |
| 1210   | No file  | `74298a98841b`  |
| 1208   | No file  | `74298a98841b`  |
| 1203   | No file  | `74298a98841b`  |
| 1197   | No file  | `74298a98841b`  |
| 1194   | No file  | `74298a98841b`  |
| 1192   | No file  | `74298a98841b`  |
| 1187   | No file  | `74298a98841b`  |
| 1183   | No file  | `74298a98841b`  |
| 1177   | No file  | `74298a98841b`  |
| 1173   | No file  | `74298a98841b`  |
| 1167   | No file  | `74298a98841b`  |
| 1164   | No file  | `74298a98841b`  |
| 1156   | No file  | `74298a98841b`  |
| 1149   | No file  | `74298a98841b`  |
| 1144   | No file  | `74298a98841b`  |
| 1137   | No file  | `74298a98841b`  |
| 1132   | No file  | `74298a98841b`  |
| 1127   | No file  | `74298a98841b`  |
| 1122   | No file  | `74298a98841b`  |
| 1118   | No file  | `74298a98841b`  |
| 1114   | No file  | `74298a98841b`  |
| 1109   | No file  | `74298a98841b`  |
| 1102   | No file  | `74298a98841b`  |
| 1096   | No file  | `74298a98841b`  |
| 1088   | No file  | `74298a98841b`  |
| 1081   | No file  | `74298a98841b`  |
| 1076   | No file  | `74298a98841b`  |
| 1069   | No file  | `74298a98841b`  |
| 1064   | No file  | `74298a98841b`  |
| 1058   | No file  | `74298a98841b`  |
| 1051   | No file  | `74298a98841b`  |
| 1044   | No file  | `74298a98841b`  |
| 1036   | No file  | `74298a98841b`  |
| 1026   | No file  | `74298a98841b`  |
| 1016   | No file  | `74298a98841b`  |
| 1009   | No file  | `74298a98841b`  |
| 1005   | No file  | `74298a98841b`  |
| 1000   | No file  | `74298a98841b`  |
| 998    | No file  | `74298a98841b`  |
| 990    | No file  | `74298a98841b`  |
| 979    | No file  | `74298a98841b`  |
| 972    | No file  | `74298a98841b`  |
| 963    | No file  | `74298a98841b`  |
| 955    | No file  | `74298a98841b`  |
| 946    | No file  | `74298a98841b`  |
| 938    | No file  | `74298a98841b`  |
| 927    | No file  | `74298a98841b`  |
| 911    | No file  | `74298a98841b`  |
| 904    | No file  | `74298a98841b`  |
| 899    | No file  | `74298a98841b`  |
| 894    | No file  | `74298a98841b`  |
| 885    | No file  | `74298a98841b`  |
| 879    | No file  | `74298a98841b`  |
| 872    | No file  | `74298a98841b`  |
| 864    | No file  | `74298a98841b`  |
| 855    | No file  | `74298a98841b`  |
| 853    | No file  | `74298a98841b`  |
| 845    | No file  | `74298a98841b`  |
| 837    | No file  | `74298a98841b`  |
| 829    | No file  | `74298a98841b`  |
| 822    | No file  | `74298a98841b`  |
| 814    | No file  | `74298a98841b`  |
| 805    | No file  | `74298a98841b`  |
| 794    | No file  | `74298a98841b`  |
| 787    | No file  | `74298a98841b`  |
| 780    | No file  | `74298a98841b`  |
| 771    | No file  | `74298a98841b`  |
| 760    | No file  | `74298a98841b`  |
| 748    | No file  | `74298a98841b`  |
| 741    | No file  | `74298a98841b`  |
| 736    | No file  | `74298a98841b`  |
| 731    | No file  | `74298a98841b`  |
| 723    | No file  | `74298a98841b`  |
| 711    | No file  | `74298a98841b`  |
| 707    | No file  | `74298a98841b`  |
| 697    | No file  | `74298a98841b`  |
| 689    | No file  | `74298a98841b`  |
| 683    | No file  | `74298a98841b`  |
| 678    | No file  | `74298a98841b`  |
| 670    | No file  | `74298a98841b`  |
| 661    | No file  | `74298a98841b`  |
| 656    | No file  | `74298a98841b`  |
| 652    | No file  | `74298a98841b`  |
| 643    | No file  | `74298a98841b`  |
| 637    | No file  | `74298a98841b`  |
| 630    | No file  | `74298a98841b`  |
| 627    | No file  | `74298a98841b`  |
| 621    | No file  | `74298a98841b`  |
| 617    | No file  | `74298a98841b`  |
| 615    | No file  | `74298a98841b`  |
| 606    | No file  | `74298a98841b`  |
| 599    | No file  | `74298a98841b`  |
| 592    | No file  | `74298a98841b`  |
| 586    | No file  | `74298a98841b`  |
| 577    | No file  | `74298a98841b`  |
| 569    | No file  | `74298a98841b`  |
| 561    | No file  | `74298a98841b`  |
| 554    | No file  | `74298a98841b`  |
| 542    | No file  | `74298a98841b`  |
| 532    | No file  | `74298a98841b`  |
| 531    | No file  | `74298a98841b`  |
| 526    | No file  | `74298a98841b`  |
| 521    | No file  | `74298a98841b`  |
| 517    | No file  | `74298a98841b`  |
| 510    | No file  | `74298a98841b`  |
| 508    | No file  | `74298a98841b`  |
| 504    | No file  | `74298a98841b`  |
| 497    | No file  | `74298a98841b`  |
| 491    | No file  | `74298a98841b`  |
| 485    | No file  | `74298a98841b`  |
| 478    | No file  | `74298a98841b`  |
| 472    | No file  | `74298a98841b`  |
| 466    | No file  | `74298a98841b`  |
| 457    | No file  | `74298a98841b`  |
| 452    | No file  | `74298a98841b`  |
| 449    | No file  | `74298a98841b`  |
| 435    | No file  | `74298a98841b`  |

<!-- versions:end -->

## Companion Files

| File                 | Required | Role                                                                  |
| -------------------- | -------- | --------------------------------------------------------------------- |
| `maidoffset.dbss`    | Optional | Which keys have a [`maid.dbss`](../dbss/maid_dbss.md) row to link to          |
| `languagedata_*.loc` | Optional | Character names, LOC type 6, keyed by `character_key`                 |

The key column links to the `maid.dbss` row, and that row's key links on to
`characterstatic.dbss`, so the view loads no `characterstatic.dbss`
companion. Without `maidoffset.dbss` every key stays a link.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

Plain binary: no `PABR` magic, no offset file and no trailer.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

The rows fill the file exactly: 4 + 8 x 4 = 36 bytes on client 3561.

### Row (4 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | character_key | Key of a `maid.dbss` row and a LOC type 6 character name    |

## Layout 1

`character_key` is a u16.

### Row (2 bytes)

| Offset  | Type | Field         | Notes                                                       |
| ------- | ---- | ------------- | ----------------------------------------------------------- |
| `+0x00` | u16  | character_key | |

## PC Room Maids

| character_key | Name (LOC type 6, client 3474) | Duty in the client 1784 `Maid_Table` |
| ------------- | ------------------------------ | ------------------------------------ |
| `18964`       | [Oasis] Fairy Chiara           | Warehouse                            |
| `18965`       | [Oasis] Fairy Chiara           | Marketplace                          |
| `18966`       | [Oasis] Ethan the Butler       | Warehouse                            |
| `18967`       | [Oasis] Ethan the Butler       | Marketplace                          |
| `18974`       | [Oasis] Fairy Chiara           | Not in the sheet                     |
| `18975`       | [Oasis] Fairy Chiara           | Not in the sheet                     |
| `18976`       | [Oasis] Ethan the Butler       | Not in the sheet                     |
| `18977`       | [Oasis] Ethan the Butler       | Not in the sheet                     |

The duty is the sheet's `IsAbleInWareHouse` (warehouse) or
`IsAbleSubmitMarket` (marketplace) column. On client 3474 the `maid.dbss`
rows of `18974` to `18977` are the bytes of `18964` to `18967` with only
the key changed.

## Field Names

The `Maid_Table` sheet of the version 1784 server datasheets has a
`PcRoomType` column, `1` on `18964` to `18967` and `0` on its other 17 rows;
the file on client 1784 lists exactly those four keys. The sheet names the
key column `CharacterKey`, hence `character_key`. No sheet of that workbook
is named after the file; its only PC room maid data is the `PcRoomType`
column.

## Notes

- The keys match `maid.dbss` by value on both clients checked: the u8 at
  `+0x13` of each `maid.dbss` row (counted from its u16 key, where
  `maidoffset.dbss` points, `+0x15` from client 3561 on) is `1` on exactly the listed keys and `0` on
  the rest (4 of 21 rows on client 1784, 8 of 27 on client 3474), and the
  file lists them in the order `maidoffset.dbss` lists the rows.
- Clients 1230, 1485, 1784 and 2107 hold the 12-byte file with `18967` to
  `18964`; clients 2519, 3002, 3251 and 3474 hold the 20-byte file with
  `18977` to `18974` added in front. Client 794 has no file. A private
  server's own compiled `pcroommaid.bss` (client 1784) is the same 12 bytes
  as the client file.
- The client Lua of the maid list (`panel_window_maidlist_all`) shows a PC
  room button when `_ContentsGroup_KR_Transfer` is on and
  `ToClient_isShowRegistPcRoomMaidButton()` returns true, and the button
  calls `ToClient_RegistPcRoomMaid()`. With the same content group the maid
  list opens in a premium PC room (`isPremiumPcRoom()`) even when the player
  has no maids. The decompiled version 1784 server code has the request
  `eTrRegistPcRoomMaidReq` and `gm::PlayerActor::registPcRoomMaid`. No
  client Lua reads the keys directly.

## Open Questions

### Why Two Sets of PC Room Maids

Client 2519 added `18974` to `18977`, copies of `18964` to `18967` with new
keys and the same names. Whether the server registers one set or both in a
PC room cannot be read from the client data, and neither the LOC nor the
client Lua says what the second set is for.
