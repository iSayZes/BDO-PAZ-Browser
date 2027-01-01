# `rosewarinfo.bss` Format

## Purpose

The two colours of the Rose War region map
(`ui_texture/minimap/area/elfwar_siegemap.bmp`; the Rose War is `ElfWar` in
the client's file names), one 9-byte row each. A u32 count follows the PABR
magic. Each row has the shape of an
[`edaniaregioninfo.bss`](edaniaregioninfo_bss.md) row: the colour twice, each a
u32, then a u8. On client 3474 the rows are `100d10` with `0` and `181be8`
with `1`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File              | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------- | ----- | ------- | --------- |
| 1      | 2612 and later | `rosewarinfo.bss` | 38    | 2 Row   | 9         |

| Layout | File              | Known        | Unknown    |
| ------ | ----------------- | ------------ | ---------- |
| 1      | `rosewarinfo.bss` | 36 B (94.7%) | 2 B (5.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `617c331e8208`  |
| 3561   | Layout 1 | `617c331e8208`  |
| 3537   | Layout 1 | `617c331e8208`  |
| 3483   | Layout 1 | `617c331e8208`  |
| 3482   | Layout 1 | `617c331e8208`  |
| 3474   | Layout 1 | `617c331e8208`  |
| 3473   | Layout 1 | `617c331e8208`  |
| 3464   | Layout 1 | `617c331e8208`  |
| 3458   | Layout 1 | `617c331e8208`  |
| 3454   | Layout 1 | `617c331e8208`  |
| 3444   | Layout 1 | `617c331e8208`  |
| 3435   | Layout 1 | `617c331e8208`  |
| 3426   | Layout 1 | `617c331e8208`  |
| 3418   | Layout 1 | `617c331e8208`  |
| 3412   | Layout 1 | `617c331e8208`  |
| 3402   | Layout 1 | `617c331e8208`  |
| 3396   | Layout 1 | `617c331e8208`  |
| 3387   | Layout 1 | `617c331e8208`  |
| 3381   | Layout 1 | `617c331e8208`  |
| 3373   | Layout 1 | `617c331e8208`  |
| 3364   | Layout 1 | `617c331e8208`  |
| 3356   | Layout 1 | `617c331e8208`  |
| 3349   | Layout 1 | `617c331e8208`  |
| 3342   | Layout 1 | `617c331e8208`  |
| 3335   | Layout 1 | `617c331e8208`  |
| 3326   | Layout 1 | `617c331e8208`  |
| 3321   | Layout 1 | `617c331e8208`  |
| 3314   | Layout 1 | `617c331e8208`  |
| 3303   | Layout 1 | `617c331e8208`  |
| 3302   | Layout 1 | `617c331e8208`  |
| 3293   | Layout 1 | `617c331e8208`  |
| 3283   | Layout 1 | `617c331e8208`  |
| 3275   | Layout 1 | `617c331e8208`  |
| 3267   | Layout 1 | `617c331e8208`  |
| 3258   | Layout 1 | `617c331e8208`  |
| 3251   | Layout 1 | `617c331e8208`  |
| 3242   | Layout 1 | `617c331e8208`  |
| 3235   | Layout 1 | `617c331e8208`  |
| 3229   | Layout 1 | `617c331e8208`  |
| 3212   | Layout 1 | `617c331e8208`  |
| 3203   | Layout 1 | `617c331e8208`  |
| 3193   | Layout 1 | `617c331e8208`  |
| 3186   | Layout 1 | `617c331e8208`  |
| 3177   | Layout 1 | `617c331e8208`  |
| 3169   | Layout 1 | `617c331e8208`  |
| 3158   | Layout 1 | `617c331e8208`  |
| 3151   | Layout 1 | `617c331e8208`  |
| 3144   | Layout 1 | `617c331e8208`  |
| 3133   | Layout 1 | `617c331e8208`  |
| 3125   | Layout 1 | `617c331e8208`  |
| 3118   | Layout 1 | `617c331e8208`  |
| 3111   | Layout 1 | `617c331e8208`  |
| 3103   | Layout 1 | `617c331e8208`  |
| 3095   | Layout 1 | `617c331e8208`  |
| 3086   | Layout 1 | `617c331e8208`  |
| 3072   | Layout 1 | `617c331e8208`  |
| 3062   | Layout 1 | `617c331e8208`  |
| 3052   | Layout 1 | `617c331e8208`  |
| 3045   | Layout 1 | `617c331e8208`  |
| 3037   | Layout 1 | `617c331e8208`  |
| 3030   | Layout 1 | `617c331e8208`  |
| 3021   | Layout 1 | `617c331e8208`  |
| 3012   | Layout 1 | `617c331e8208`  |
| 3002   | Layout 1 | `617c331e8208`  |
| 2995   | Layout 1 | `617c331e8208`  |
| 2987   | Layout 1 | `617c331e8208`  |
| 2978   | Layout 1 | `617c331e8208`  |
| 2970   | Layout 1 | `617c331e8208`  |
| 2959   | Layout 1 | `617c331e8208`  |
| 2951   | Layout 1 | `617c331e8208`  |
| 2942   | Layout 1 | `617c331e8208`  |
| 2935   | Layout 1 | `617c331e8208`  |
| 2932   | Layout 1 | `617c331e8208`  |
| 2923   | Layout 1 | `617c331e8208`  |
| 2919   | Layout 1 | `617c331e8208`  |
| 2907   | Layout 1 | `617c331e8208`  |
| 2900   | Layout 1 | `617c331e8208`  |
| 2891   | Layout 1 | `617c331e8208`  |
| 2882   | Layout 1 | `617c331e8208`  |
| 2872   | Layout 1 | `617c331e8208`  |
| 2863   | Layout 1 | `617c331e8208`  |
| 2855   | Layout 1 | `617c331e8208`  |
| 2849   | Layout 1 | `617c331e8208`  |
| 2844   | Layout 1 | `617c331e8208`  |
| 2834   | Layout 1 | `617c331e8208`  |
| 2825   | Layout 1 | `617c331e8208`  |
| 2819   | Layout 1 | `617c331e8208`  |
| 2811   | Layout 1 | `617c331e8208`  |
| 2803   | Layout 1 | `617c331e8208`  |
| 2794   | Layout 1 | `617c331e8208`  |
| 2783   | Layout 1 | `617c331e8208`  |
| 2774   | Layout 1 | `617c331e8208`  |
| 2765   | Layout 1 | `617c331e8208`  |
| 2756   | Layout 1 | `617c331e8208`  |
| 2750   | Layout 1 | `617c331e8208`  |
| 2743   | Layout 1 | `617c331e8208`  |
| 2736   | Layout 1 | `617c331e8208`  |
| 2726   | Layout 1 | `617c331e8208`  |
| 2717   | Layout 1 | `617c331e8208`  |
| 2709   | Layout 1 | `617c331e8208`  |
| 2703   | Layout 1 | `617c331e8208`  |
| 2695   | Layout 1 | `617c331e8208`  |
| 2684   | Layout 1 | `617c331e8208`  |
| 2672   | Layout 1 | `617c331e8208`  |
| 2665   | Layout 1 | `617c331e8208`  |
| 2657   | Layout 1 | `617c331e8208`  |
| 2649   | Layout 1 | `617c331e8208`  |
| 2644   | Layout 1 | `617c331e8208`  |
| 2637   | Layout 1 | `617c331e8208`  |
| 2629   | Layout 1 | `617c331e8208`  |
| 2619   | Layout 1 | `617c331e8208`  |
| 2612   | Layout 1 | `617c331e8208`  |
| 2606   | No file  | `617c331e8208`  |
| 2602   | No file  | `617c331e8208`  |
| 2601   | No file  | `617c331e8208`  |
| 2592   | No file  | `617c331e8208`  |
| 2583   | No file  | `617c331e8208`  |
| 2575   | No file  | `617c331e8208`  |
| 2567   | No file  | `617c331e8208`  |
| 2560   | No file  | `617c331e8208`  |
| 2553   | No file  | `617c331e8208`  |
| 2545   | No file  | `617c331e8208`  |
| 2538   | No file  | `617c331e8208`  |
| 2529   | No file  | `617c331e8208`  |
| 2519   | No file  | `617c331e8208`  |
| 2513   | No file  | `617c331e8208`  |
| 2510   | No file  | `617c331e8208`  |
| 2507   | No file  | `617c331e8208`  |
| 2503   | No file  | `617c331e8208`  |
| 2498   | No file  | `617c331e8208`  |
| 2492   | No file  | `617c331e8208`  |
| 2487   | No file  | `617c331e8208`  |
| 2480   | No file  | `617c331e8208`  |
| 2474   | No file  | `617c331e8208`  |
| 2468   | No file  | `617c331e8208`  |
| 2460   | No file  | `617c331e8208`  |
| 2453   | No file  | `617c331e8208`  |
| 2444   | No file  | `617c331e8208`  |
| 2438   | No file  | `617c331e8208`  |
| 2434   | No file  | `617c331e8208`  |
| 2429   | No file  | `617c331e8208`  |
| 2421   | No file  | `617c331e8208`  |
| 2414   | No file  | `617c331e8208`  |
| 2407   | No file  | `617c331e8208`  |
| 2401   | No file  | `617c331e8208`  |
| 2397   | No file  | `617c331e8208`  |
| 2393   | No file  | `617c331e8208`  |
| 2384   | No file  | `617c331e8208`  |
| 2378   | No file  | `617c331e8208`  |
| 2372   | No file  | `617c331e8208`  |
| 2358   | No file  | `617c331e8208`  |
| 2352   | No file  | `617c331e8208`  |
| 2347   | No file  | `617c331e8208`  |
| 2343   | No file  | `617c331e8208`  |
| 2335   | No file  | `617c331e8208`  |
| 2327   | No file  | `617c331e8208`  |
| 2324   | No file  | `617c331e8208`  |
| 2319   | No file  | `617c331e8208`  |
| 2313   | No file  | `617c331e8208`  |
| 2308   | No file  | `617c331e8208`  |
| 2302   | No file  | `617c331e8208`  |
| 2295   | No file  | `617c331e8208`  |
| 2290   | No file  | `617c331e8208`  |
| 2284   | No file  | `617c331e8208`  |
| 2276   | No file  | `617c331e8208`  |
| 2269   | No file  | `617c331e8208`  |
| 2259   | No file  | `617c331e8208`  |
| 2250   | No file  | `617c331e8208`  |
| 2243   | No file  | `617c331e8208`  |
| 2235   | No file  | `617c331e8208`  |
| 2229   | No file  | `617c331e8208`  |
| 2224   | No file  | `617c331e8208`  |
| 2218   | No file  | `617c331e8208`  |
| 2215   | No file  | `617c331e8208`  |
| 2207   | No file  | `617c331e8208`  |
| 2203   | No file  | `617c331e8208`  |
| 2196   | No file  | `617c331e8208`  |
| 2192   | No file  | `617c331e8208`  |
| 2189   | No file  | `617c331e8208`  |
| 2183   | No file  | `617c331e8208`  |
| 2179   | No file  | `617c331e8208`  |
| 2171   | No file  | `617c331e8208`  |
| 2163   | No file  | `617c331e8208`  |
| 2156   | No file  | `617c331e8208`  |
| 2151   | No file  | `617c331e8208`  |
| 2147   | No file  | `617c331e8208`  |
| 2142   | No file  | `617c331e8208`  |
| 2138   | No file  | `617c331e8208`  |
| 2134   | No file  | `617c331e8208`  |
| 2130   | No file  | `617c331e8208`  |
| 2122   | No file  | `617c331e8208`  |
| 2107   | No file  | `617c331e8208`  |
| 2098   | No file  | `617c331e8208`  |
| 2089   | No file  | `617c331e8208`  |
| 2081   | No file  | `617c331e8208`  |
| 2073   | No file  | `617c331e8208`  |
| 2067   | No file  | `617c331e8208`  |
| 2063   | No file  | `617c331e8208`  |
| 2059   | No file  | `617c331e8208`  |
| 2052   | No file  | `617c331e8208`  |
| 2044   | No file  | `617c331e8208`  |
| 2039   | No file  | `617c331e8208`  |
| 2032   | No file  | `617c331e8208`  |
| 2025   | No file  | `617c331e8208`  |
| 2011   | No file  | `617c331e8208`  |
| 2005   | No file  | `617c331e8208`  |
| 2000   | No file  | `617c331e8208`  |
| 1996   | No file  | `617c331e8208`  |
| 1991   | No file  | `617c331e8208`  |
| 1985   | No file  | `617c331e8208`  |
| 1980   | No file  | `617c331e8208`  |
| 1969   | No file  | `617c331e8208`  |
| 1964   | No file  | `617c331e8208`  |
| 1958   | No file  | `617c331e8208`  |
| 1950   | No file  | `617c331e8208`  |
| 1945   | No file  | `617c331e8208`  |
| 1937   | No file  | `617c331e8208`  |
| 1933   | No file  | `617c331e8208`  |
| 1927   | No file  | `617c331e8208`  |
| 1921   | No file  | `617c331e8208`  |
| 1914   | No file  | `617c331e8208`  |
| 1908   | No file  | `617c331e8208`  |
| 1897   | No file  | `617c331e8208`  |
| 1892   | No file  | `617c331e8208`  |
| 1886   | No file  | `617c331e8208`  |
| 1881   | No file  | `617c331e8208`  |
| 1871   | No file  | `617c331e8208`  |
| 1866   | No file  | `617c331e8208`  |
| 1862   | No file  | `617c331e8208`  |
| 1854   | No file  | `617c331e8208`  |
| 1846   | No file  | `617c331e8208`  |
| 1838   | No file  | `617c331e8208`  |
| 1832   | No file  | `617c331e8208`  |
| 1826   | No file  | `617c331e8208`  |
| 1822   | No file  | `617c331e8208`  |
| 1818   | No file  | `617c331e8208`  |
| 1804   | No file  | `617c331e8208`  |
| 1794   | No file  | `617c331e8208`  |
| 1790   | No file  | `617c331e8208`  |
| 1784   | No file  | `617c331e8208`  |
| 1774   | No file  | `617c331e8208`  |
| 1771   | No file  | `617c331e8208`  |
| 1762   | No file  | `617c331e8208`  |
| 1759   | No file  | `617c331e8208`  |
| 1754   | No file  | `617c331e8208`  |
| 1749   | No file  | `617c331e8208`  |
| 1743   | No file  | `617c331e8208`  |
| 1737   | No file  | `617c331e8208`  |
| 1731   | No file  | `617c331e8208`  |
| 1725   | No file  | `617c331e8208`  |
| 1717   | No file  | `617c331e8208`  |
| 1710   | No file  | `617c331e8208`  |
| 1704   | No file  | `617c331e8208`  |
| 1698   | No file  | `617c331e8208`  |
| 1690   | No file  | `617c331e8208`  |
| 1685   | No file  | `617c331e8208`  |
| 1680   | No file  | `617c331e8208`  |
| 1674   | No file  | `617c331e8208`  |
| 1668   | No file  | `617c331e8208`  |
| 1659   | No file  | `617c331e8208`  |
| 1649   | No file  | `617c331e8208`  |
| 1642   | No file  | `617c331e8208`  |
| 1636   | No file  | `617c331e8208`  |
| 1628   | No file  | `617c331e8208`  |
| 1622   | No file  | `617c331e8208`  |
| 1614   | No file  | `617c331e8208`  |
| 1608   | No file  | `617c331e8208`  |
| 1602   | No file  | `617c331e8208`  |
| 1598   | No file  | `617c331e8208`  |
| 1594   | No file  | `617c331e8208`  |
| 1590   | No file  | `617c331e8208`  |
| 1587   | No file  | `617c331e8208`  |
| 1584   | No file  | `617c331e8208`  |
| 1579   | No file  | `617c331e8208`  |
| 1572   | No file  | `617c331e8208`  |
| 1565   | No file  | `617c331e8208`  |
| 1559   | No file  | `617c331e8208`  |
| 1554   | No file  | `617c331e8208`  |
| 1547   | No file  | `617c331e8208`  |
| 1537   | No file  | `617c331e8208`  |
| 1529   | No file  | `617c331e8208`  |
| 1524   | No file  | `617c331e8208`  |
| 1519   | No file  | `617c331e8208`  |
| 1509   | No file  | `617c331e8208`  |
| 1506   | No file  | `617c331e8208`  |
| 1504   | No file  | `617c331e8208`  |
| 1500   | No file  | `617c331e8208`  |
| 1493   | No file  | `617c331e8208`  |
| 1489   | No file  | `617c331e8208`  |
| 1485   | No file  | `617c331e8208`  |
| 1481   | No file  | `617c331e8208`  |
| 1474   | No file  | `617c331e8208`  |
| 1466   | No file  | `617c331e8208`  |
| 1462   | No file  | `617c331e8208`  |
| 1459   | No file  | `617c331e8208`  |
| 1453   | No file  | `617c331e8208`  |
| 1450   | No file  | `617c331e8208`  |
| 1445   | No file  | `617c331e8208`  |
| 1439   | No file  | `617c331e8208`  |
| 1433   | No file  | `617c331e8208`  |
| 1430   | No file  | `617c331e8208`  |
| 1426   | No file  | `617c331e8208`  |
| 1421   | No file  | `617c331e8208`  |
| 1417   | No file  | `617c331e8208`  |
| 1416   | No file  | `617c331e8208`  |
| 1409   | No file  | `617c331e8208`  |
| 1405   | No file  | `617c331e8208`  |
| 1401   | No file  | `617c331e8208`  |
| 1396   | No file  | `617c331e8208`  |
| 1391   | No file  | `617c331e8208`  |
| 1390   | No file  | `617c331e8208`  |
| 1386   | No file  | `617c331e8208`  |
| 1381   | No file  | `617c331e8208`  |
| 1379   | No file  | `617c331e8208`  |
| 1372   | No file  | `617c331e8208`  |
| 1366   | No file  | `617c331e8208`  |
| 1364   | No file  | `617c331e8208`  |
| 1363   | No file  | `617c331e8208`  |
| 1360   | No file  | `617c331e8208`  |
| 1358   | No file  | `617c331e8208`  |
| 1355   | No file  | `617c331e8208`  |
| 1351   | No file  | `617c331e8208`  |
| 1348   | No file  | `617c331e8208`  |
| 1346   | No file  | `617c331e8208`  |
| 1341   | No file  | `617c331e8208`  |
| 1340   | No file  | `617c331e8208`  |
| 1338   | No file  | `617c331e8208`  |
| 1335   | No file  | `617c331e8208`  |
| 1333   | No file  | `617c331e8208`  |
| 1329   | No file  | `617c331e8208`  |
| 1327   | No file  | `617c331e8208`  |
| 1324   | No file  | `617c331e8208`  |
| 1321   | No file  | `617c331e8208`  |
| 1319   | No file  | `617c331e8208`  |
| 1318   | No file  | `617c331e8208`  |
| 1316   | No file  | `617c331e8208`  |
| 1313   | No file  | `617c331e8208`  |
| 1311   | No file  | `617c331e8208`  |
| 1309   | No file  | `617c331e8208`  |
| 1304   | No file  | `617c331e8208`  |
| 1292   | No file  | `617c331e8208`  |
| 1286   | No file  | `617c331e8208`  |
| 1280   | No file  | `617c331e8208`  |
| 1276   | No file  | `617c331e8208`  |
| 1267   | No file  | `617c331e8208`  |
| 1261   | No file  | `617c331e8208`  |
| 1256   | No file  | `617c331e8208`  |
| 1250   | No file  | `617c331e8208`  |
| 1246   | No file  | `617c331e8208`  |
| 1239   | No file  | `617c331e8208`  |
| 1230   | No file  | `617c331e8208`  |
| 1226   | No file  | `617c331e8208`  |
| 1220   | No file  | `617c331e8208`  |
| 1217   | No file  | `617c331e8208`  |
| 1211   | No file  | `617c331e8208`  |
| 1210   | No file  | `617c331e8208`  |
| 1208   | No file  | `617c331e8208`  |
| 1203   | No file  | `617c331e8208`  |
| 1197   | No file  | `617c331e8208`  |
| 1194   | No file  | `617c331e8208`  |
| 1192   | No file  | `617c331e8208`  |
| 1187   | No file  | `617c331e8208`  |
| 1183   | No file  | `617c331e8208`  |
| 1177   | No file  | `617c331e8208`  |
| 1173   | No file  | `617c331e8208`  |
| 1167   | No file  | `617c331e8208`  |
| 1164   | No file  | `617c331e8208`  |
| 1156   | No file  | `617c331e8208`  |
| 1149   | No file  | `617c331e8208`  |
| 1144   | No file  | `617c331e8208`  |
| 1137   | No file  | `617c331e8208`  |
| 1132   | No file  | `617c331e8208`  |
| 1127   | No file  | `617c331e8208`  |
| 1122   | No file  | `617c331e8208`  |
| 1118   | No file  | `617c331e8208`  |
| 1114   | No file  | `617c331e8208`  |
| 1109   | No file  | `617c331e8208`  |
| 1102   | No file  | `617c331e8208`  |
| 1096   | No file  | `617c331e8208`  |
| 1088   | No file  | `617c331e8208`  |
| 1081   | No file  | `617c331e8208`  |
| 1076   | No file  | `617c331e8208`  |
| 1069   | No file  | `617c331e8208`  |
| 1064   | No file  | `617c331e8208`  |
| 1058   | No file  | `617c331e8208`  |
| 1051   | No file  | `617c331e8208`  |
| 1044   | No file  | `617c331e8208`  |
| 1036   | No file  | `617c331e8208`  |
| 1026   | No file  | `617c331e8208`  |
| 1016   | No file  | `617c331e8208`  |
| 1009   | No file  | `617c331e8208`  |
| 1005   | No file  | `617c331e8208`  |
| 1000   | No file  | `617c331e8208`  |
| 998    | No file  | `617c331e8208`  |
| 990    | No file  | `617c331e8208`  |
| 979    | No file  | `617c331e8208`  |
| 972    | No file  | `617c331e8208`  |
| 963    | No file  | `617c331e8208`  |
| 955    | No file  | `617c331e8208`  |
| 946    | No file  | `617c331e8208`  |
| 938    | No file  | `617c331e8208`  |
| 927    | No file  | `617c331e8208`  |
| 911    | No file  | `617c331e8208`  |
| 904    | No file  | `617c331e8208`  |
| 899    | No file  | `617c331e8208`  |
| 894    | No file  | `617c331e8208`  |
| 885    | No file  | `617c331e8208`  |
| 879    | No file  | `617c331e8208`  |
| 872    | No file  | `617c331e8208`  |
| 864    | No file  | `617c331e8208`  |
| 855    | No file  | `617c331e8208`  |
| 853    | No file  | `617c331e8208`  |
| 845    | No file  | `617c331e8208`  |
| 837    | No file  | `617c331e8208`  |
| 829    | No file  | `617c331e8208`  |
| 822    | No file  | `617c331e8208`  |
| 814    | No file  | `617c331e8208`  |
| 805    | No file  | `617c331e8208`  |
| 794    | No file  | `617c331e8208`  |
| 787    | No file  | `617c331e8208`  |
| 780    | No file  | `617c331e8208`  |
| 771    | No file  | `617c331e8208`  |
| 760    | No file  | `617c331e8208`  |
| 748    | No file  | `617c331e8208`  |
| 741    | No file  | `617c331e8208`  |
| 736    | No file  | `617c331e8208`  |
| 731    | No file  | `617c331e8208`  |
| 723    | No file  | `617c331e8208`  |
| 711    | No file  | `617c331e8208`  |
| 707    | No file  | `617c331e8208`  |
| 697    | No file  | `617c331e8208`  |
| 689    | No file  | `617c331e8208`  |
| 683    | No file  | `617c331e8208`  |
| 678    | No file  | `617c331e8208`  |
| 670    | No file  | `617c331e8208`  |
| 661    | No file  | `617c331e8208`  |
| 656    | No file  | `617c331e8208`  |
| 652    | No file  | `617c331e8208`  |
| 643    | No file  | `617c331e8208`  |
| 637    | No file  | `617c331e8208`  |
| 630    | No file  | `617c331e8208`  |
| 627    | No file  | `617c331e8208`  |
| 621    | No file  | `617c331e8208`  |
| 617    | No file  | `617c331e8208`  |
| 615    | No file  | `617c331e8208`  |
| 606    | No file  | `617c331e8208`  |
| 599    | No file  | `617c331e8208`  |
| 592    | No file  | `617c331e8208`  |
| 586    | No file  | `617c331e8208`  |
| 577    | No file  | `617c331e8208`  |
| 569    | No file  | `617c331e8208`  |
| 561    | No file  | `617c331e8208`  |
| 554    | No file  | `617c331e8208`  |
| 542    | No file  | `617c331e8208`  |
| 532    | No file  | `617c331e8208`  |
| 531    | No file  | `617c331e8208`  |
| 526    | No file  | `617c331e8208`  |
| 521    | No file  | `617c331e8208`  |
| 517    | No file  | `617c331e8208`  |
| 510    | No file  | `617c331e8208`  |
| 508    | No file  | `617c331e8208`  |
| 504    | No file  | `617c331e8208`  |
| 497    | No file  | `617c331e8208`  |
| 491    | No file  | `617c331e8208`  |
| 485    | No file  | `617c331e8208`  |
| 478    | No file  | `617c331e8208`  |
| 472    | No file  | `617c331e8208`  |
| 466    | No file  | `617c331e8208`  |
| 457    | No file  | `617c331e8208`  |
| 452    | No file  | `617c331e8208`  |
| 449    | No file  | `617c331e8208`  |
| 435    | No file  | `617c331e8208`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (9 bytes)

| Offset  | Type | Field         | Notes                                                                   |
| ------- | ---- | ------------- | ----------------------------------------------------------------------- |
| `+0x00` | u32  | map_color     | Region map colour as `0x00rrggbb`. `100d10` and `181be8` on client 3474 |
| `+0x04` | u32  | map_color_dup | Equals `map_color` on every row. See Field Names                        |
| `+0x08` | u8   | unknown_08    | `0` and `1`, one per row                                                |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The file has the row shape of [`siegeinfo.bss`](siegeinfo_bss.md), where the
colour is there twice because the file stores a map: first the key, then the
record, and the record starts with the same colour. The top byte is `0` on
every row.

## Notes

- Raw bytes on clients 3002 to 3474:
  `50 41 42 52 02 00 00 00 10 0D 10 00 10 0D 10 00 00 E8 1B 18 00 E8 1B 18 00 01 00 00 00 00 1A 00 00 00 00 00 00 00`
  (38 bytes). The file is not in the archives of clients 794 to 2519.
- The same two rows close `hardcorechannelinfo.bss` on client 3474, a
  15-row file of this row shape: `E8 1B 18` with `1`, then `10 0D 10`
  with `0`. `10 0D 10` is also the colour of the `_Count` row of
  `edaniaregioninfo.bss`.
- `map_color` follows `ui_texture/minimap/area/elfwar_siegemap.bmp.rid`, the
  palette of the Rose War region map, which lists exactly these two colours
  (`100d10` first) on client 3474; the same holds for the region maps of
  three other tables of this row shape
  ([`hardcorechannelinfo.bss`](hardcorechannelinfo_bss.md#field-names)
  Field Names). Read as `rrggbb` the rows are `100d10` (near black) and
  `181be8` (blue).
- The file is newer than client 1784: no sheet of the version 1784 server
  datasheets and no string of the decompiled version 1784 server code has
  `RoseWar` in the name.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/rosewar_tables.py`:
  `map_color` as `rrggbb`.

## Open Questions

### The Value of Each Colour

What `unknown_08` stands for. The Rose War region map has one colour besides the `100d10` that
every region map palette lists first, so `unknown_08` (`1` for it, `0` for
`100d10`) marks the one area and does not pick between the Kamasylvia and
O'dyllita teams of
[`rosewarteamnostaticstatus.bss`](rosewarteamnostaticstatus_bss.md). The
client 3474 Lua has `getRoseWarTeamNo` and the two `__eRoseWarTeam_*`
names, and no call that returns a colour.
