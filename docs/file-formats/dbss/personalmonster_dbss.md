# `personalmonster.dbss` Format

## Purpose

The Dark Rift bosses (`어둠의 틈`, `panel_window_personalmonster_all`):
per boss character a Korean description, a difficulty, a world map image
and the items it drops. On client 3474 the file has 6 rows, Red Nose,
Dastard Bheg, Ahib Griffon, Muskan, Dim Tree Spirit and Ferrid, all with
the same 13 drop items. The spawn points are in
[`personalmonsterposition.dbss`](personalmonsterposition_dbss.md) and the
world map icon settings in
[`personalmonsteretc.bss`](../bss/personalmonsteretc_bss.md). Companion
`personalmonsteroffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                         | Bytes | Records      | Row bytes                  |
| ------ | -------------- | ---------------------------- | ----- | ------------ | -------------------------- |
| 2      | 3561 and later | `personalmonster.dbss`       | 1,132 | 6 Row        | 181 to 199, 188 on average |
| 2      | 3561 and later | `personalmonsteroffset.dbss` | 76    | 6 Offset Row | 12                         |
| 1      | 1280 to 3537   | `personalmonster.dbss`       | 1,120 | 6 Row        | 179 to 197, 186 on average |
| 1      | 1280 to 3537   | `personalmonsteroffset.dbss` | 64    | 6 Offset Row | 10                         |

| Layout | File                         | Known            | Unknown    |
| ------ | ---------------------------- | ---------------- | ---------- |
| 2      | `personalmonster.dbss`       | 1,132 B (100.0%) | 0 B (0.0%) |
| 2      | `personalmonsteroffset.dbss` | 76 B (100.0%)    | 0 B (0.0%) |
| 1      | `personalmonster.dbss`       | 1,120 B (100.0%) | 0 B (0.0%) |
| 1      | `personalmonsteroffset.dbss` | 64 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `d4362a062275`  |
| 3561   | Layout 2 | `d4362a062275`  |
| 3537   | Layout 1 | `d4362a062275`  |
| 3483   | Layout 1 | `d4362a062275`  |
| 3482   | Layout 1 | `d4362a062275`  |
| 3474   | Layout 1 | `d4362a062275`  |
| 3473   | Layout 1 | `d4362a062275`  |
| 3464   | Layout 1 | `d4362a062275`  |
| 3458   | Layout 1 | `d4362a062275`  |
| 3454   | Layout 1 | `d4362a062275`  |
| 3444   | Layout 1 | `d4362a062275`  |
| 3435   | Layout 1 | `d4362a062275`  |
| 3426   | Layout 1 | `d4362a062275`  |
| 3418   | Layout 1 | `d4362a062275`  |
| 3412   | Layout 1 | `d4362a062275`  |
| 3402   | Layout 1 | `d4362a062275`  |
| 3396   | Layout 1 | `d4362a062275`  |
| 3387   | Layout 1 | `d4362a062275`  |
| 3381   | Layout 1 | `d4362a062275`  |
| 3373   | Layout 1 | `d4362a062275`  |
| 3364   | Layout 1 | `d4362a062275`  |
| 3356   | Layout 1 | `d4362a062275`  |
| 3349   | Layout 1 | `d4362a062275`  |
| 3342   | Layout 1 | `d4362a062275`  |
| 3335   | Layout 1 | `d4362a062275`  |
| 3326   | Layout 1 | `d4362a062275`  |
| 3321   | Layout 1 | `d4362a062275`  |
| 3314   | Layout 1 | `d4362a062275`  |
| 3303   | Layout 1 | `d4362a062275`  |
| 3302   | Layout 1 | `d4362a062275`  |
| 3293   | Layout 1 | `d4362a062275`  |
| 3283   | Layout 1 | `d4362a062275`  |
| 3275   | Layout 1 | `d4362a062275`  |
| 3267   | Layout 1 | `d4362a062275`  |
| 3258   | Layout 1 | `d4362a062275`  |
| 3251   | Layout 1 | `d4362a062275`  |
| 3242   | Layout 1 | `d4362a062275`  |
| 3235   | Layout 1 | `d4362a062275`  |
| 3229   | Layout 1 | `d4362a062275`  |
| 3212   | Layout 1 | `d4362a062275`  |
| 3203   | Layout 1 | `d4362a062275`  |
| 3193   | Layout 1 | `d4362a062275`  |
| 3186   | Layout 1 | `d4362a062275`  |
| 3177   | Layout 1 | `d4362a062275`  |
| 3169   | Layout 1 | `d4362a062275`  |
| 3158   | Layout 1 | `d4362a062275`  |
| 3151   | Layout 1 | `d4362a062275`  |
| 3144   | Layout 1 | `d4362a062275`  |
| 3133   | Layout 1 | `d4362a062275`  |
| 3125   | Layout 1 | `d4362a062275`  |
| 3118   | Layout 1 | `d4362a062275`  |
| 3111   | Layout 1 | `d4362a062275`  |
| 3103   | Layout 1 | `d4362a062275`  |
| 3095   | Layout 1 | `d4362a062275`  |
| 3086   | Layout 1 | `d4362a062275`  |
| 3072   | Layout 1 | `d4362a062275`  |
| 3062   | Layout 1 | `d4362a062275`  |
| 3052   | Layout 1 | `d4362a062275`  |
| 3045   | Layout 1 | `d4362a062275`  |
| 3037   | Layout 1 | `d4362a062275`  |
| 3030   | Layout 1 | `d4362a062275`  |
| 3021   | Layout 1 | `d4362a062275`  |
| 3012   | Layout 1 | `d4362a062275`  |
| 3002   | Layout 1 | `d4362a062275`  |
| 2995   | Layout 1 | `d4362a062275`  |
| 2987   | Layout 1 | `d4362a062275`  |
| 2978   | Layout 1 | `d4362a062275`  |
| 2970   | Layout 1 | `d4362a062275`  |
| 2959   | Layout 1 | `d4362a062275`  |
| 2951   | Layout 1 | `d4362a062275`  |
| 2942   | Layout 1 | `d4362a062275`  |
| 2935   | Layout 1 | `d4362a062275`  |
| 2932   | Layout 1 | `d4362a062275`  |
| 2923   | Layout 1 | `d4362a062275`  |
| 2919   | Layout 1 | `d4362a062275`  |
| 2907   | Layout 1 | `d4362a062275`  |
| 2900   | Layout 1 | `d4362a062275`  |
| 2891   | Layout 1 | `d4362a062275`  |
| 2882   | Layout 1 | `d4362a062275`  |
| 2872   | Layout 1 | `d4362a062275`  |
| 2863   | Layout 1 | `d4362a062275`  |
| 2855   | Layout 1 | `d4362a062275`  |
| 2849   | Layout 1 | `d4362a062275`  |
| 2844   | Layout 1 | `d4362a062275`  |
| 2834   | Layout 1 | `d4362a062275`  |
| 2825   | Layout 1 | `d4362a062275`  |
| 2819   | Layout 1 | `d4362a062275`  |
| 2811   | Layout 1 | `d4362a062275`  |
| 2803   | Layout 1 | `d4362a062275`  |
| 2794   | Layout 1 | `d4362a062275`  |
| 2783   | Layout 1 | `d4362a062275`  |
| 2774   | Layout 1 | `d4362a062275`  |
| 2765   | Layout 1 | `d4362a062275`  |
| 2756   | Layout 1 | `d4362a062275`  |
| 2750   | Layout 1 | `d4362a062275`  |
| 2743   | Layout 1 | `d4362a062275`  |
| 2736   | Layout 1 | `d4362a062275`  |
| 2726   | Layout 1 | `d4362a062275`  |
| 2717   | Layout 1 | `d4362a062275`  |
| 2709   | Layout 1 | `d4362a062275`  |
| 2703   | Layout 1 | `d4362a062275`  |
| 2695   | Layout 1 | `d4362a062275`  |
| 2684   | Layout 1 | `d4362a062275`  |
| 2672   | Layout 1 | `d4362a062275`  |
| 2665   | Layout 1 | `d4362a062275`  |
| 2657   | Layout 1 | `d4362a062275`  |
| 2649   | Layout 1 | `d4362a062275`  |
| 2644   | Layout 1 | `d4362a062275`  |
| 2637   | Layout 1 | `d4362a062275`  |
| 2629   | Layout 1 | `d4362a062275`  |
| 2619   | Layout 1 | `d4362a062275`  |
| 2612   | Layout 1 | `d4362a062275`  |
| 2606   | Layout 1 | `d4362a062275`  |
| 2602   | Layout 1 | `d4362a062275`  |
| 2601   | Layout 1 | `d4362a062275`  |
| 2592   | Layout 1 | `d4362a062275`  |
| 2583   | Layout 1 | `d4362a062275`  |
| 2575   | Layout 1 | `d4362a062275`  |
| 2567   | Layout 1 | `d4362a062275`  |
| 2560   | Layout 1 | `d4362a062275`  |
| 2553   | Layout 1 | `d4362a062275`  |
| 2545   | Layout 1 | `d4362a062275`  |
| 2538   | Layout 1 | `d4362a062275`  |
| 2529   | Layout 1 | `d4362a062275`  |
| 2519   | Layout 1 | `d4362a062275`  |
| 2513   | Layout 1 | `d4362a062275`  |
| 2510   | Layout 1 | `d4362a062275`  |
| 2507   | Layout 1 | `d4362a062275`  |
| 2503   | Layout 1 | `d4362a062275`  |
| 2498   | Layout 1 | `d4362a062275`  |
| 2492   | Layout 1 | `d4362a062275`  |
| 2487   | Layout 1 | `d4362a062275`  |
| 2480   | Layout 1 | `d4362a062275`  |
| 2474   | Layout 1 | `d4362a062275`  |
| 2468   | Layout 1 | `d4362a062275`  |
| 2460   | Layout 1 | `d4362a062275`  |
| 2453   | Layout 1 | `d4362a062275`  |
| 2444   | Layout 1 | `d4362a062275`  |
| 2438   | Layout 1 | `d4362a062275`  |
| 2434   | Layout 1 | `d4362a062275`  |
| 2429   | Layout 1 | `d4362a062275`  |
| 2421   | Layout 1 | `d4362a062275`  |
| 2414   | Layout 1 | `d4362a062275`  |
| 2407   | Layout 1 | `d4362a062275`  |
| 2401   | Layout 1 | `d4362a062275`  |
| 2397   | Layout 1 | `d4362a062275`  |
| 2393   | Layout 1 | `d4362a062275`  |
| 2384   | Layout 1 | `d4362a062275`  |
| 2378   | Layout 1 | `d4362a062275`  |
| 2372   | Layout 1 | `d4362a062275`  |
| 2358   | Layout 1 | `d4362a062275`  |
| 2352   | Layout 1 | `d4362a062275`  |
| 2347   | Layout 1 | `d4362a062275`  |
| 2343   | Layout 1 | `d4362a062275`  |
| 2335   | Layout 1 | `d4362a062275`  |
| 2327   | Layout 1 | `d4362a062275`  |
| 2324   | Layout 1 | `d4362a062275`  |
| 2319   | Layout 1 | `d4362a062275`  |
| 2313   | Layout 1 | `d4362a062275`  |
| 2308   | Layout 1 | `d4362a062275`  |
| 2302   | Layout 1 | `d4362a062275`  |
| 2295   | Layout 1 | `d4362a062275`  |
| 2290   | Layout 1 | `d4362a062275`  |
| 2284   | Layout 1 | `d4362a062275`  |
| 2276   | Layout 1 | `d4362a062275`  |
| 2269   | Layout 1 | `d4362a062275`  |
| 2259   | Layout 1 | `d4362a062275`  |
| 2250   | Layout 1 | `d4362a062275`  |
| 2243   | Layout 1 | `d4362a062275`  |
| 2235   | Layout 1 | `d4362a062275`  |
| 2229   | Layout 1 | `d4362a062275`  |
| 2224   | Layout 1 | `d4362a062275`  |
| 2218   | Layout 1 | `d4362a062275`  |
| 2215   | Layout 1 | `d4362a062275`  |
| 2207   | Layout 1 | `d4362a062275`  |
| 2203   | Layout 1 | `d4362a062275`  |
| 2196   | Layout 1 | `d4362a062275`  |
| 2192   | Layout 1 | `d4362a062275`  |
| 2189   | Layout 1 | `d4362a062275`  |
| 2183   | Layout 1 | `d4362a062275`  |
| 2179   | Layout 1 | `d4362a062275`  |
| 2171   | Layout 1 | `d4362a062275`  |
| 2163   | Layout 1 | `d4362a062275`  |
| 2156   | Layout 1 | `d4362a062275`  |
| 2151   | Layout 1 | `d4362a062275`  |
| 2147   | Layout 1 | `d4362a062275`  |
| 2142   | Layout 1 | `d4362a062275`  |
| 2138   | Layout 1 | `d4362a062275`  |
| 2134   | Layout 1 | `d4362a062275`  |
| 2130   | Layout 1 | `d4362a062275`  |
| 2122   | Layout 1 | `d4362a062275`  |
| 2107   | Layout 1 | `d4362a062275`  |
| 2098   | Layout 1 | `d4362a062275`  |
| 2089   | Layout 1 | `d4362a062275`  |
| 2081   | Layout 1 | `d4362a062275`  |
| 2073   | Layout 1 | `d4362a062275`  |
| 2067   | Layout 1 | `d4362a062275`  |
| 2063   | Layout 1 | `d4362a062275`  |
| 2059   | Layout 1 | `d4362a062275`  |
| 2052   | Layout 1 | `d4362a062275`  |
| 2044   | Layout 1 | `d4362a062275`  |
| 2039   | Layout 1 | `d4362a062275`  |
| 2032   | Layout 1 | `d4362a062275`  |
| 2025   | Layout 1 | `d4362a062275`  |
| 2011   | Layout 1 | `d4362a062275`  |
| 2005   | Layout 1 | `d4362a062275`  |
| 2000   | Layout 1 | `d4362a062275`  |
| 1996   | Layout 1 | `d4362a062275`  |
| 1991   | Layout 1 | `d4362a062275`  |
| 1985   | Layout 1 | `d4362a062275`  |
| 1980   | Layout 1 | `d4362a062275`  |
| 1969   | Layout 1 | `d4362a062275`  |
| 1964   | Layout 1 | `d4362a062275`  |
| 1958   | Layout 1 | `d4362a062275`  |
| 1950   | Layout 1 | `d4362a062275`  |
| 1945   | Layout 1 | `d4362a062275`  |
| 1937   | Layout 1 | `d4362a062275`  |
| 1933   | Layout 1 | `d4362a062275`  |
| 1927   | Layout 1 | `d4362a062275`  |
| 1921   | Layout 1 | `d4362a062275`  |
| 1914   | Layout 1 | `d4362a062275`  |
| 1908   | Layout 1 | `d4362a062275`  |
| 1897   | Layout 1 | `d4362a062275`  |
| 1892   | Layout 1 | `d4362a062275`  |
| 1886   | Layout 1 | `d4362a062275`  |
| 1881   | Layout 1 | `d4362a062275`  |
| 1871   | Layout 1 | `d4362a062275`  |
| 1866   | Layout 1 | `d4362a062275`  |
| 1862   | Layout 1 | `d4362a062275`  |
| 1854   | Layout 1 | `d4362a062275`  |
| 1846   | Layout 1 | `d4362a062275`  |
| 1838   | Layout 1 | `d4362a062275`  |
| 1832   | Layout 1 | `d4362a062275`  |
| 1826   | Layout 1 | `d4362a062275`  |
| 1822   | Layout 1 | `d4362a062275`  |
| 1818   | Layout 1 | `d4362a062275`  |
| 1804   | Layout 1 | `d4362a062275`  |
| 1794   | Layout 1 | `d4362a062275`  |
| 1790   | Layout 1 | `d4362a062275`  |
| 1784   | Layout 1 | `d4362a062275`  |
| 1774   | Layout 1 | `d4362a062275`  |
| 1771   | Layout 1 | `d4362a062275`  |
| 1762   | Layout 1 | `d4362a062275`  |
| 1759   | Layout 1 | `d4362a062275`  |
| 1754   | Layout 1 | `d4362a062275`  |
| 1749   | Layout 1 | `d4362a062275`  |
| 1743   | Layout 1 | `d4362a062275`  |
| 1737   | Layout 1 | `d4362a062275`  |
| 1731   | Layout 1 | `d4362a062275`  |
| 1725   | Layout 1 | `d4362a062275`  |
| 1717   | Layout 1 | `d4362a062275`  |
| 1710   | Layout 1 | `d4362a062275`  |
| 1704   | Layout 1 | `d4362a062275`  |
| 1698   | Layout 1 | `d4362a062275`  |
| 1690   | Layout 1 | `d4362a062275`  |
| 1685   | Layout 1 | `d4362a062275`  |
| 1680   | Layout 1 | `d4362a062275`  |
| 1674   | Layout 1 | `d4362a062275`  |
| 1668   | Layout 1 | `d4362a062275`  |
| 1659   | Layout 1 | `d4362a062275`  |
| 1649   | Layout 1 | `d4362a062275`  |
| 1642   | Layout 1 | `d4362a062275`  |
| 1636   | Layout 1 | `d4362a062275`  |
| 1628   | Layout 1 | `d4362a062275`  |
| 1622   | Layout 1 | `d4362a062275`  |
| 1614   | Layout 1 | `d4362a062275`  |
| 1608   | Layout 1 | `d4362a062275`  |
| 1602   | Layout 1 | `d4362a062275`  |
| 1598   | Layout 1 | `d4362a062275`  |
| 1594   | Layout 1 | `d4362a062275`  |
| 1590   | Layout 1 | `d4362a062275`  |
| 1587   | Layout 1 | `d4362a062275`  |
| 1584   | Layout 1 | `d4362a062275`  |
| 1579   | Layout 1 | `d4362a062275`  |
| 1572   | Layout 1 | `d4362a062275`  |
| 1565   | Layout 1 | `d4362a062275`  |
| 1559   | Layout 1 | `d4362a062275`  |
| 1554   | Layout 1 | `d4362a062275`  |
| 1547   | Layout 1 | `d4362a062275`  |
| 1537   | Layout 1 | `d4362a062275`  |
| 1529   | Layout 1 | `d4362a062275`  |
| 1524   | Layout 1 | `d4362a062275`  |
| 1519   | Layout 1 | `d4362a062275`  |
| 1509   | Layout 1 | `d4362a062275`  |
| 1506   | Layout 1 | `d4362a062275`  |
| 1504   | Layout 1 | `d4362a062275`  |
| 1500   | Layout 1 | `d4362a062275`  |
| 1493   | Layout 1 | `d4362a062275`  |
| 1489   | Layout 1 | `d4362a062275`  |
| 1485   | Layout 1 | `d4362a062275`  |
| 1481   | Layout 1 | `d4362a062275`  |
| 1474   | Layout 1 | `d4362a062275`  |
| 1466   | Layout 1 | `d4362a062275`  |
| 1462   | Layout 1 | `d4362a062275`  |
| 1459   | Layout 1 | `d4362a062275`  |
| 1453   | Layout 1 | `d4362a062275`  |
| 1450   | Layout 1 | `d4362a062275`  |
| 1445   | Layout 1 | `d4362a062275`  |
| 1439   | Layout 1 | `d4362a062275`  |
| 1433   | Layout 1 | `d4362a062275`  |
| 1430   | Layout 1 | `d4362a062275`  |
| 1426   | Layout 1 | `d4362a062275`  |
| 1421   | Layout 1 | `d4362a062275`  |
| 1417   | Layout 1 | `d4362a062275`  |
| 1416   | Layout 1 | `d4362a062275`  |
| 1409   | Layout 1 | `d4362a062275`  |
| 1405   | Layout 1 | `d4362a062275`  |
| 1401   | Layout 1 | `d4362a062275`  |
| 1396   | Layout 1 | `d4362a062275`  |
| 1391   | Layout 1 | `d4362a062275`  |
| 1390   | Layout 1 | `d4362a062275`  |
| 1386   | Layout 1 | `d4362a062275`  |
| 1381   | Layout 1 | `d4362a062275`  |
| 1379   | Layout 1 | `d4362a062275`  |
| 1372   | Layout 1 | `d4362a062275`  |
| 1366   | Layout 1 | `d4362a062275`  |
| 1364   | Layout 1 | `d4362a062275`  |
| 1363   | Layout 1 | `d4362a062275`  |
| 1360   | Layout 1 | `d4362a062275`  |
| 1358   | Layout 1 | `d4362a062275`  |
| 1355   | Layout 1 | `d4362a062275`  |
| 1351   | Layout 1 | `d4362a062275`  |
| 1348   | Layout 1 | `d4362a062275`  |
| 1346   | Layout 1 | `d4362a062275`  |
| 1341   | Layout 1 | `d4362a062275`  |
| 1340   | Layout 1 | `d4362a062275`  |
| 1338   | Layout 1 | `d4362a062275`  |
| 1335   | Layout 1 | `d4362a062275`  |
| 1333   | Layout 1 | `d4362a062275`  |
| 1329   | Layout 1 | `d4362a062275`  |
| 1327   | Layout 1 | `d4362a062275`  |
| 1324   | Layout 1 | `d4362a062275`  |
| 1321   | Layout 1 | `d4362a062275`  |
| 1319   | Layout 1 | `d4362a062275`  |
| 1318   | Layout 1 | `d4362a062275`  |
| 1316   | Layout 1 | `d4362a062275`  |
| 1313   | Layout 1 | `d4362a062275`  |
| 1311   | Layout 1 | `d4362a062275`  |
| 1309   | Layout 1 | `d4362a062275`  |
| 1304   | Layout 1 | `d4362a062275`  |
| 1292   | Layout 1 | `d4362a062275`  |
| 1286   | Layout 1 | `d4362a062275`  |
| 1280   | Layout 1 | `d4362a062275`  |
| 1276   | No file  | `d4362a062275`  |
| 1267   | No file  | `d4362a062275`  |
| 1261   | No file  | `d4362a062275`  |
| 1256   | No file  | `d4362a062275`  |
| 1250   | No file  | `d4362a062275`  |
| 1246   | No file  | `d4362a062275`  |
| 1239   | No file  | `d4362a062275`  |
| 1230   | No file  | `d4362a062275`  |
| 1226   | No file  | `d4362a062275`  |
| 1220   | No file  | `d4362a062275`  |
| 1217   | No file  | `d4362a062275`  |
| 1211   | No file  | `d4362a062275`  |
| 1210   | No file  | `d4362a062275`  |
| 1208   | No file  | `d4362a062275`  |
| 1203   | No file  | `d4362a062275`  |
| 1197   | No file  | `d4362a062275`  |
| 1194   | No file  | `d4362a062275`  |
| 1192   | No file  | `d4362a062275`  |
| 1187   | No file  | `d4362a062275`  |
| 1183   | No file  | `d4362a062275`  |
| 1177   | No file  | `d4362a062275`  |
| 1173   | No file  | `d4362a062275`  |
| 1167   | No file  | `d4362a062275`  |
| 1164   | No file  | `d4362a062275`  |
| 1156   | No file  | `d4362a062275`  |
| 1149   | No file  | `d4362a062275`  |
| 1144   | No file  | `d4362a062275`  |
| 1137   | No file  | `d4362a062275`  |
| 1132   | No file  | `d4362a062275`  |
| 1127   | No file  | `d4362a062275`  |
| 1122   | No file  | `d4362a062275`  |
| 1118   | No file  | `d4362a062275`  |
| 1114   | No file  | `d4362a062275`  |
| 1109   | No file  | `d4362a062275`  |
| 1102   | No file  | `d4362a062275`  |
| 1096   | No file  | `d4362a062275`  |
| 1088   | No file  | `d4362a062275`  |
| 1081   | No file  | `d4362a062275`  |
| 1076   | No file  | `d4362a062275`  |
| 1069   | No file  | `d4362a062275`  |
| 1064   | No file  | `d4362a062275`  |
| 1058   | No file  | `d4362a062275`  |
| 1051   | No file  | `d4362a062275`  |
| 1044   | No file  | `d4362a062275`  |
| 1036   | No file  | `d4362a062275`  |
| 1026   | No file  | `d4362a062275`  |
| 1016   | No file  | `d4362a062275`  |
| 1009   | No file  | `d4362a062275`  |
| 1005   | No file  | `d4362a062275`  |
| 1000   | No file  | `d4362a062275`  |
| 998    | No file  | `d4362a062275`  |
| 990    | No file  | `d4362a062275`  |
| 979    | No file  | `d4362a062275`  |
| 972    | No file  | `d4362a062275`  |
| 963    | No file  | `d4362a062275`  |
| 955    | No file  | `d4362a062275`  |
| 946    | No file  | `d4362a062275`  |
| 938    | No file  | `d4362a062275`  |
| 927    | No file  | `d4362a062275`  |
| 911    | No file  | `d4362a062275`  |
| 904    | No file  | `d4362a062275`  |
| 899    | No file  | `d4362a062275`  |
| 894    | No file  | `d4362a062275`  |
| 885    | No file  | `d4362a062275`  |
| 879    | No file  | `d4362a062275`  |
| 872    | No file  | `d4362a062275`  |
| 864    | No file  | `d4362a062275`  |
| 855    | No file  | `d4362a062275`  |
| 853    | No file  | `d4362a062275`  |
| 845    | No file  | `d4362a062275`  |
| 837    | No file  | `d4362a062275`  |
| 829    | No file  | `d4362a062275`  |
| 822    | No file  | `d4362a062275`  |
| 814    | No file  | `d4362a062275`  |
| 805    | No file  | `d4362a062275`  |
| 794    | No file  | `d4362a062275`  |
| 787    | No file  | `d4362a062275`  |
| 780    | No file  | `d4362a062275`  |
| 771    | No file  | `d4362a062275`  |
| 760    | No file  | `d4362a062275`  |
| 748    | No file  | `d4362a062275`  |
| 741    | No file  | `d4362a062275`  |
| 736    | No file  | `d4362a062275`  |
| 731    | No file  | `d4362a062275`  |
| 723    | No file  | `d4362a062275`  |
| 711    | No file  | `d4362a062275`  |
| 707    | No file  | `d4362a062275`  |
| 697    | No file  | `d4362a062275`  |
| 689    | No file  | `d4362a062275`  |
| 683    | No file  | `d4362a062275`  |
| 678    | No file  | `d4362a062275`  |
| 670    | No file  | `d4362a062275`  |
| 661    | No file  | `d4362a062275`  |
| 656    | No file  | `d4362a062275`  |
| 652    | No file  | `d4362a062275`  |
| 643    | No file  | `d4362a062275`  |
| 637    | No file  | `d4362a062275`  |
| 630    | No file  | `d4362a062275`  |
| 627    | No file  | `d4362a062275`  |
| 621    | No file  | `d4362a062275`  |
| 617    | No file  | `d4362a062275`  |
| 615    | No file  | `d4362a062275`  |
| 606    | No file  | `d4362a062275`  |
| 599    | No file  | `d4362a062275`  |
| 592    | No file  | `d4362a062275`  |
| 586    | No file  | `d4362a062275`  |
| 577    | No file  | `d4362a062275`  |
| 569    | No file  | `d4362a062275`  |
| 561    | No file  | `d4362a062275`  |
| 554    | No file  | `d4362a062275`  |
| 542    | No file  | `d4362a062275`  |
| 532    | No file  | `d4362a062275`  |
| 531    | No file  | `d4362a062275`  |
| 526    | No file  | `d4362a062275`  |
| 521    | No file  | `d4362a062275`  |
| 517    | No file  | `d4362a062275`  |
| 510    | No file  | `d4362a062275`  |
| 508    | No file  | `d4362a062275`  |
| 504    | No file  | `d4362a062275`  |
| 497    | No file  | `d4362a062275`  |
| 491    | No file  | `d4362a062275`  |
| 485    | No file  | `d4362a062275`  |
| 478    | No file  | `d4362a062275`  |
| 472    | No file  | `d4362a062275`  |
| 466    | No file  | `d4362a062275`  |
| 457    | No file  | `d4362a062275`  |
| 452    | No file  | `d4362a062275`  |
| 449    | No file  | `d4362a062275`  |
| 435    | No file  | `d4362a062275`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                     |
| ---------------------------- | -------- | ------------------------------------------------------------------------ |
| `personalmonsteroffset.dbss` | Optional | `character_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `characterstaticoffset.dbss` | Optional | Which character keys have a `characterstatic.dbss` row, for the key link |
| `languagedata_en.loc`        | Optional | Boss names (type `6`), descriptions (type `61`), item names (type `0`) and the difficulty labels (type `37`) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key` and the key of the offset file to u32.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 32 bytes + description, image path and drop items)

| Offset                | Type                    | Field                     | Notes                                                                      |
| --------------------- | ----------------------- | ------------------------- | -------------------------------------------------------------------------- |
| `+0x00`               | u32                     | character_key             | The boss, a `characterstatic.dbss` key                                     |
| `+0x04`               | str16                   | description_kr            | Korean description; LOC type `61` holds it under `character_key`           |
| `description_kr+0x00` | u32                     | difficulty                | `1` to `3`; see Difficulty                                                 |
| `description_kr+0x04` | str8                    | monster_image             | Image path under `ui_texture/` (`UI_Artwork/IC_04013.dds`), or empty       |
| `monster_image+0x00`  | u32                     | drop_item_count           | Number of `drop_item_keys`                                                 |
| `monster_image+0x04`  | u32[drop_item_count]    | drop_item_keys            | Item enchant keys (`enchant_level << 24 \| item_id`); every level is `0` on clients 1784 and 3474 |
| `drop_item_keys+0x00` | u32                     | text_no                   | Row number of the description in the split language file `Head_LanguageData_61.dbss` (LOC type `61`), `0` for none. `0` on every row of every client |

The rows are not sorted by key.

### `personalmonsteroffset.dbss`

Bare offset table into `personalmonster.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                  |
| ------- | ----------------- | ----- | -------------------------------------- |
| `+0x00` | u32               | count | Equals the `personalmonster.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                         |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | character_key | Key of the row it points at                                  |
| `+0x04` | u32  | data_offset   | Absolute offset of the row in `personalmonster.dbss`, at its `character_key` |
| `+0x08` | u32  | data_size     | The whole row                                                |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in another order than the file; on clients 1784 and 3474 every
index row points at the row with its key, and the rows fill the file.

## Layout 1

`character_key` is a u16 in both files.

### Row (variable: 30 bytes + description, image path and drop items)

| Offset                | Type                    | Field                     | Notes                                                                      |
| --------------------- | ----------------------- | ------------------------- | -------------------------------------------------------------------------- |
| `+0x00`               | u16                     | character_key | |
| `+0x02`               | str16                   | description_kr | |
| `description_kr+0x00` | u32                     | difficulty | |
| `description_kr+0x04` | str8                    | monster_image | |
| `monster_image+0x00`  | u32                     | drop_item_count | |
| `monster_image+0x04`  | u32[drop_item_count]    | drop_item_keys | |
| `drop_item_keys+0x00` | u32                     | text_no | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Difficulty

`panel_window_personalmonster_all_1.luac` shows `difficulty` through the
`_difficultyText` table of `panel_window_personalmonster_all.luac`, which
reads the GAME sheet keys `LUA_PERSONALMONSTER_DIFFICULTY_1` to `_3`;
difficulty `3` also turns on the special background of the list row.

| Value | GAME key                           | LOC English    | Rows (client 3474) |
| ----- | ---------------------------------- | -------------- | ------------------ |
| 1     | `LUA_PERSONALMONSTER_DIFFICULTY_1` | Normal         | 2                  |
| 2     | `LUA_PERSONALMONSTER_DIFFICULTY_2` | Difficult      | 2                  |
| 3     | `LUA_PERSONALMONSTER_DIFFICULTY_3` | Very Difficult | 2                  |

## Field Names

The `PersonalMonster_Table` sheet of the version 1784 server datasheets has
the columns `CharacterKey`, `Difficulty`, `Description`, `MonsterImage` and
`DropItemList`, and the server-only (`%`) columns `FirstSpawnTime`,
`FirstVariableTime`, `SpawnCoolTime`, `SpawnVariableTime`, `PositionIndex`
and `AcceptCondition`, which the file does not hold. The client 1784 file
has 12 rows, and the sheet matches it on all 12 keys for `Difficulty`,
`Description`, `MonsterImage` (empty where the sheet has none) and
`DropItemList` in order. On client 3474 the 6 rows still match on
`Difficulty`, `Description` and `MonsterImage`; every drop list changed. The
sheet's developer notes call the columns the monster key, the difficulty
(`1` easy, `2` normal, `3` hard), the description and image shown on world
map mouse-over, and the item keys the monster drops.

`text_no` is checked in the game code of client 1784: when it is not `0`, the
client replaces the Korean description with that row of the language file.

The client Lua of client 3474 reads the row through
`ToClient_GetPersonalMonsterWrapper(characterKey)`: `getDescription()`,
`getDifficult()`, `getDropItemCount()` and `getDropItemKey(index)`, which
it passes to `getItemEnchantStaticStatus(ItemEnchantKey(itemKey))`. The
boss name comes from `ToClient_GetCharacterStaticStatusWrapper`. The 2016
client's debug symbols have no personal monster type.

## Notes

- The sheet on client 1784 has 30 rows; the client file holds the 12 whose
  `ContentsGroupKey` list contains `585` (`585`, `234, 585` or
  `585, 722`), and none of the 18 without it.
- On client 3474 all 6 rows drop the same 13 items, Dawn Black Stone
  (`820984`) to Gold Bar 1,000G (`5`) and Gold Bar 100G (`4`). Every one
  has a LOC type `0` name.
- LOC type `61` has an English description for each of the 6 keys of
  client 3474; it is the text `getDescription()` shows in the loaded
  language.
- The 6 keys of client 3474 all have a `characterstatic.dbss` row and a
  LOC type `6` name.
- `drop_item_count` is a u32 and `difficulty` a u32 by the byte count of
  the row; no value on clients 1784 and 3474 needs more than one byte.
