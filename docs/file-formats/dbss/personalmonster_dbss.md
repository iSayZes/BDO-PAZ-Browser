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

| Layout | File                         | Known           | Unknown     |
| ------ | ---------------------------- | --------------- | ----------- |
| 2      | `personalmonster.dbss`       | 1,108 B (97.9%) | 24 B (2.1%) |
| 2      | `personalmonsteroffset.dbss` | 76 B (100.0%)   | 0 B (0.0%)  |
| 1      | `personalmonster.dbss`       | 1,096 B (97.9%) | 24 B (2.1%) |
| 1      | `personalmonsteroffset.dbss` | 64 B (100.0%)   | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `01e7d879de05`  |
| 3537   | Layout 1 | `01e7d879de05`  |
| 3483   | Layout 1 | `45866aeee5ee`  |
| 3482   | Layout 1 | `01e7d879de05`  |
| 3474   | Layout 1 | `01e7d879de05`  |
| 3473   | Layout 1 | `01e7d879de05`  |
| 3464   | Layout 1 | `01e7d879de05`  |
| 3458   | Layout 1 | `01e7d879de05`  |
| 3454   | Layout 1 | `01e7d879de05`  |
| 3444   | Layout 1 | `01e7d879de05`  |
| 3435   | Layout 1 | `01e7d879de05`  |
| 3426   | Layout 1 | `01e7d879de05`  |
| 3418   | Layout 1 | `01e7d879de05`  |
| 3412   | Layout 1 | `01e7d879de05`  |
| 3402   | Layout 1 | `01e7d879de05`  |
| 3396   | Layout 1 | `01e7d879de05`  |
| 3387   | Layout 1 | `01e7d879de05`  |
| 3381   | Layout 1 | `01e7d879de05`  |
| 3373   | Layout 1 | `01e7d879de05`  |
| 3364   | Layout 1 | `01e7d879de05`  |
| 3356   | Layout 1 | `01e7d879de05`  |
| 3349   | Layout 1 | `01e7d879de05`  |
| 3342   | Layout 1 | `01e7d879de05`  |
| 3335   | Layout 1 | `01e7d879de05`  |
| 3326   | Layout 1 | `01e7d879de05`  |
| 3321   | Layout 1 | `01e7d879de05`  |
| 3314   | Layout 1 | `01e7d879de05`  |
| 3303   | Layout 1 | `01e7d879de05`  |
| 3302   | Layout 1 | `01e7d879de05`  |
| 3293   | Layout 1 | `01e7d879de05`  |
| 3283   | Layout 1 | `01e7d879de05`  |
| 3275   | Layout 1 | `01e7d879de05`  |
| 3267   | Layout 1 | `01e7d879de05`  |
| 3258   | Layout 1 | `01e7d879de05`  |
| 3251   | Layout 1 | `01e7d879de05`  |
| 3242   | Layout 1 | `01e7d879de05`  |
| 3235   | Layout 1 | `01e7d879de05`  |
| 3229   | Layout 1 | `01e7d879de05`  |
| 3212   | Layout 1 | `01e7d879de05`  |
| 3203   | Layout 1 | `01e7d879de05`  |
| 3193   | Layout 1 | `01e7d879de05`  |
| 3186   | Layout 1 | `01e7d879de05`  |
| 3177   | Layout 1 | `01e7d879de05`  |
| 3169   | Layout 1 | `01e7d879de05`  |
| 3158   | Layout 1 | `01e7d879de05`  |
| 3151   | Layout 1 | `01e7d879de05`  |
| 3144   | Layout 1 | `01e7d879de05`  |
| 3133   | Layout 1 | `01e7d879de05`  |
| 3125   | Layout 1 | `01e7d879de05`  |
| 3118   | Layout 1 | `01e7d879de05`  |
| 3111   | Layout 1 | `01e7d879de05`  |
| 3103   | Layout 1 | `01e7d879de05`  |
| 3095   | Layout 1 | `01e7d879de05`  |
| 3086   | Layout 1 | `01e7d879de05`  |
| 3072   | Layout 1 | `01e7d879de05`  |
| 3062   | Layout 1 | `01e7d879de05`  |
| 3052   | Layout 1 | `01e7d879de05`  |
| 3045   | Layout 1 | `01e7d879de05`  |
| 3037   | Layout 1 | `01e7d879de05`  |
| 3030   | Layout 1 | `01e7d879de05`  |
| 3021   | Layout 1 | `01e7d879de05`  |
| 3012   | Layout 1 | `01e7d879de05`  |
| 3002   | Layout 1 | `01e7d879de05`  |
| 2995   | Layout 1 | `01e7d879de05`  |
| 2987   | Layout 1 | `01e7d879de05`  |
| 2978   | Layout 1 | `01e7d879de05`  |
| 2970   | Layout 1 | `01e7d879de05`  |
| 2959   | Layout 1 | `01e7d879de05`  |
| 2951   | Layout 1 | `01e7d879de05`  |
| 2942   | Layout 1 | `01e7d879de05`  |
| 2935   | Layout 1 | `01e7d879de05`  |
| 2932   | Layout 1 | `01e7d879de05`  |
| 2923   | Layout 1 | `01e7d879de05`  |
| 2919   | Layout 1 | `01e7d879de05`  |
| 2907   | Layout 1 | `01e7d879de05`  |
| 2900   | Layout 1 | `01e7d879de05`  |
| 2891   | Layout 1 | `01e7d879de05`  |
| 2882   | Layout 1 | `01e7d879de05`  |
| 2872   | Layout 1 | `01e7d879de05`  |
| 2863   | Layout 1 | `01e7d879de05`  |
| 2855   | Layout 1 | `01e7d879de05`  |
| 2849   | Layout 1 | `01e7d879de05`  |
| 2844   | Layout 1 | `01e7d879de05`  |
| 2834   | Layout 1 | `01e7d879de05`  |
| 2825   | Layout 1 | `01e7d879de05`  |
| 2819   | Layout 1 | `01e7d879de05`  |
| 2811   | Layout 1 | `01e7d879de05`  |
| 2803   | Layout 1 | `01e7d879de05`  |
| 2794   | Layout 1 | `01e7d879de05`  |
| 2783   | Layout 1 | `01e7d879de05`  |
| 2774   | Layout 1 | `01e7d879de05`  |
| 2765   | Layout 1 | `01e7d879de05`  |
| 2756   | Layout 1 | `01e7d879de05`  |
| 2750   | Layout 1 | `01e7d879de05`  |
| 2743   | Layout 1 | `01e7d879de05`  |
| 2736   | Layout 1 | `01e7d879de05`  |
| 2726   | Layout 1 | `01e7d879de05`  |
| 2717   | Layout 1 | `01e7d879de05`  |
| 2709   | Layout 1 | `01e7d879de05`  |
| 2703   | Layout 1 | `01e7d879de05`  |
| 2695   | Layout 1 | `01e7d879de05`  |
| 2684   | Layout 1 | `01e7d879de05`  |
| 2672   | Layout 1 | `01e7d879de05`  |
| 2665   | Layout 1 | `01e7d879de05`  |
| 2657   | Layout 1 | `01e7d879de05`  |
| 2649   | Layout 1 | `01e7d879de05`  |
| 2644   | Layout 1 | `01e7d879de05`  |
| 2637   | Layout 1 | `01e7d879de05`  |
| 2629   | Layout 1 | `01e7d879de05`  |
| 2619   | Layout 1 | `01e7d879de05`  |
| 2612   | Layout 1 | `01e7d879de05`  |
| 2606   | Layout 1 | `01e7d879de05`  |
| 2602   | Layout 1 | `01e7d879de05`  |
| 2601   | Layout 1 | `01e7d879de05`  |
| 2592   | Layout 1 | `01e7d879de05`  |
| 2583   | Layout 1 | `01e7d879de05`  |
| 2575   | Layout 1 | `01e7d879de05`  |
| 2567   | Layout 1 | `01e7d879de05`  |
| 2560   | Layout 1 | `01e7d879de05`  |
| 2553   | Layout 1 | `01e7d879de05`  |
| 2545   | Layout 1 | `01e7d879de05`  |
| 2538   | Layout 1 | `01e7d879de05`  |
| 2529   | Layout 1 | `01e7d879de05`  |
| 2519   | Layout 1 | `01e7d879de05`  |
| 2513   | Layout 1 | `01e7d879de05`  |
| 2510   | Layout 1 | `01e7d879de05`  |
| 2507   | Layout 1 | `01e7d879de05`  |
| 2503   | Layout 1 | `01e7d879de05`  |
| 2498   | Layout 1 | `01e7d879de05`  |
| 2492   | Layout 1 | `01e7d879de05`  |
| 2487   | Layout 1 | `01e7d879de05`  |
| 2480   | Layout 1 | `01e7d879de05`  |
| 2474   | Layout 1 | `01e7d879de05`  |
| 2468   | Layout 1 | `01e7d879de05`  |
| 2460   | Layout 1 | `01e7d879de05`  |
| 2453   | Layout 1 | `01e7d879de05`  |
| 2444   | Layout 1 | `01e7d879de05`  |
| 2438   | Layout 1 | `01e7d879de05`  |
| 2434   | Layout 1 | `01e7d879de05`  |
| 2429   | Layout 1 | `01e7d879de05`  |
| 2421   | Layout 1 | `01e7d879de05`  |
| 2414   | Layout 1 | `01e7d879de05`  |
| 2407   | Layout 1 | `01e7d879de05`  |
| 2401   | Layout 1 | `01e7d879de05`  |
| 2397   | Layout 1 | `01e7d879de05`  |
| 2393   | Layout 1 | `01e7d879de05`  |
| 2384   | Layout 1 | `01e7d879de05`  |
| 2378   | Layout 1 | `01e7d879de05`  |
| 2372   | Layout 1 | `01e7d879de05`  |
| 2358   | Layout 1 | `01e7d879de05`  |
| 2352   | Layout 1 | `01e7d879de05`  |
| 2347   | Layout 1 | `01e7d879de05`  |
| 2343   | Layout 1 | `01e7d879de05`  |
| 2335   | Layout 1 | `01e7d879de05`  |
| 2327   | Layout 1 | `01e7d879de05`  |
| 2324   | Layout 1 | `01e7d879de05`  |
| 2319   | Layout 1 | `01e7d879de05`  |
| 2313   | Layout 1 | `01e7d879de05`  |
| 2308   | Layout 1 | `01e7d879de05`  |
| 2302   | Layout 1 | `01e7d879de05`  |
| 2295   | Layout 1 | `01e7d879de05`  |
| 2290   | Layout 1 | `01e7d879de05`  |
| 2284   | Layout 1 | `01e7d879de05`  |
| 2276   | Layout 1 | `01e7d879de05`  |
| 2269   | Layout 1 | `01e7d879de05`  |
| 2259   | Layout 1 | `01e7d879de05`  |
| 2250   | Layout 1 | `01e7d879de05`  |
| 2243   | Layout 1 | `01e7d879de05`  |
| 2235   | Layout 1 | `01e7d879de05`  |
| 2229   | Layout 1 | `01e7d879de05`  |
| 2224   | Layout 1 | `01e7d879de05`  |
| 2218   | Layout 1 | `01e7d879de05`  |
| 2215   | Layout 1 | `01e7d879de05`  |
| 2207   | Layout 1 | `01e7d879de05`  |
| 2203   | Layout 1 | `01e7d879de05`  |
| 2196   | Layout 1 | `01e7d879de05`  |
| 2192   | Layout 1 | `01e7d879de05`  |
| 2189   | Layout 1 | `01e7d879de05`  |
| 2183   | Layout 1 | `01e7d879de05`  |
| 2179   | Layout 1 | `01e7d879de05`  |
| 2171   | Layout 1 | `01e7d879de05`  |
| 2163   | Layout 1 | `01e7d879de05`  |
| 2156   | Layout 1 | `01e7d879de05`  |
| 2151   | Layout 1 | `01e7d879de05`  |
| 2147   | Layout 1 | `01e7d879de05`  |
| 2142   | Layout 1 | `01e7d879de05`  |
| 2138   | Layout 1 | `01e7d879de05`  |
| 2134   | Layout 1 | `01e7d879de05`  |
| 2130   | Layout 1 | `01e7d879de05`  |
| 2122   | Layout 1 | `01e7d879de05`  |
| 2107   | Layout 1 | `01e7d879de05`  |
| 2098   | Layout 1 | `01e7d879de05`  |
| 2089   | Layout 1 | `01e7d879de05`  |
| 2081   | Layout 1 | `01e7d879de05`  |
| 2073   | Layout 1 | `01e7d879de05`  |
| 2067   | Layout 1 | `01e7d879de05`  |
| 2063   | Layout 1 | `01e7d879de05`  |
| 2059   | Layout 1 | `01e7d879de05`  |
| 2052   | Layout 1 | `01e7d879de05`  |
| 2044   | Layout 1 | `01e7d879de05`  |
| 2039   | Layout 1 | `01e7d879de05`  |
| 2032   | Layout 1 | `01e7d879de05`  |
| 2025   | Layout 1 | `01e7d879de05`  |
| 2011   | Layout 1 | `01e7d879de05`  |
| 2005   | Layout 1 | `01e7d879de05`  |
| 2000   | Layout 1 | `01e7d879de05`  |
| 1996   | Layout 1 | `01e7d879de05`  |
| 1991   | Layout 1 | `01e7d879de05`  |
| 1985   | Layout 1 | `01e7d879de05`  |
| 1980   | Layout 1 | `01e7d879de05`  |
| 1969   | Layout 1 | `01e7d879de05`  |
| 1964   | Layout 1 | `01e7d879de05`  |
| 1958   | Layout 1 | `01e7d879de05`  |
| 1950   | Layout 1 | `01e7d879de05`  |
| 1945   | Layout 1 | `01e7d879de05`  |
| 1937   | Layout 1 | `01e7d879de05`  |
| 1933   | Layout 1 | `01e7d879de05`  |
| 1927   | Layout 1 | `01e7d879de05`  |
| 1921   | Layout 1 | `01e7d879de05`  |
| 1914   | Layout 1 | `01e7d879de05`  |
| 1908   | Layout 1 | `01e7d879de05`  |
| 1897   | Layout 1 | `01e7d879de05`  |
| 1892   | Layout 1 | `01e7d879de05`  |
| 1886   | Layout 1 | `01e7d879de05`  |
| 1881   | Layout 1 | `01e7d879de05`  |
| 1871   | Layout 1 | `01e7d879de05`  |
| 1866   | Layout 1 | `01e7d879de05`  |
| 1862   | Layout 1 | `01e7d879de05`  |
| 1854   | Layout 1 | `01e7d879de05`  |
| 1846   | Layout 1 | `01e7d879de05`  |
| 1838   | Layout 1 | `01e7d879de05`  |
| 1832   | Layout 1 | `01e7d879de05`  |
| 1826   | Layout 1 | `01e7d879de05`  |
| 1822   | Layout 1 | `01e7d879de05`  |
| 1818   | Layout 1 | `01e7d879de05`  |
| 1804   | Layout 1 | `01e7d879de05`  |
| 1794   | Layout 1 | `01e7d879de05`  |
| 1790   | Layout 1 | `01e7d879de05`  |
| 1784   | Layout 1 | `01e7d879de05`  |
| 1774   | Layout 1 | `01e7d879de05`  |
| 1771   | Layout 1 | `01e7d879de05`  |
| 1762   | Layout 1 | `01e7d879de05`  |
| 1759   | Layout 1 | `01e7d879de05`  |
| 1754   | Layout 1 | `01e7d879de05`  |
| 1749   | Layout 1 | `01e7d879de05`  |
| 1743   | Layout 1 | `01e7d879de05`  |
| 1737   | Layout 1 | `01e7d879de05`  |
| 1731   | Layout 1 | `01e7d879de05`  |
| 1725   | Layout 1 | `01e7d879de05`  |
| 1717   | Layout 1 | `01e7d879de05`  |
| 1710   | Layout 1 | `01e7d879de05`  |
| 1704   | Layout 1 | `01e7d879de05`  |
| 1698   | Layout 1 | `01e7d879de05`  |
| 1690   | Layout 1 | `01e7d879de05`  |
| 1685   | Layout 1 | `01e7d879de05`  |
| 1680   | Layout 1 | `01e7d879de05`  |
| 1674   | Layout 1 | `01e7d879de05`  |
| 1668   | Layout 1 | `01e7d879de05`  |
| 1659   | Layout 1 | `01e7d879de05`  |
| 1649   | Layout 1 | `01e7d879de05`  |
| 1642   | Layout 1 | `01e7d879de05`  |
| 1636   | Layout 1 | `01e7d879de05`  |
| 1628   | Layout 1 | `01e7d879de05`  |
| 1622   | Layout 1 | `01e7d879de05`  |
| 1614   | Layout 1 | `01e7d879de05`  |
| 1608   | Layout 1 | `01e7d879de05`  |
| 1602   | Layout 1 | `01e7d879de05`  |
| 1598   | Layout 1 | `01e7d879de05`  |
| 1594   | Layout 1 | `01e7d879de05`  |
| 1590   | Layout 1 | `01e7d879de05`  |
| 1587   | Layout 1 | `01e7d879de05`  |
| 1584   | Layout 1 | `01e7d879de05`  |
| 1579   | Layout 1 | `01e7d879de05`  |
| 1572   | Layout 1 | `01e7d879de05`  |
| 1565   | Layout 1 | `01e7d879de05`  |
| 1559   | Layout 1 | `01e7d879de05`  |
| 1554   | Layout 1 | `01e7d879de05`  |
| 1547   | Layout 1 | `01e7d879de05`  |
| 1537   | Layout 1 | `01e7d879de05`  |
| 1529   | Layout 1 | `01e7d879de05`  |
| 1524   | Layout 1 | `01e7d879de05`  |
| 1519   | Layout 1 | `01e7d879de05`  |
| 1509   | Layout 1 | `01e7d879de05`  |
| 1506   | Layout 1 | `01e7d879de05`  |
| 1504   | Layout 1 | `01e7d879de05`  |
| 1500   | Layout 1 | `01e7d879de05`  |
| 1493   | Layout 1 | `01e7d879de05`  |
| 1489   | Layout 1 | `01e7d879de05`  |
| 1485   | Layout 1 | `01e7d879de05`  |
| 1481   | Layout 1 | `01e7d879de05`  |
| 1474   | Layout 1 | `01e7d879de05`  |
| 1466   | Layout 1 | `01e7d879de05`  |
| 1462   | Layout 1 | `01e7d879de05`  |
| 1459   | Layout 1 | `01e7d879de05`  |
| 1453   | Layout 1 | `01e7d879de05`  |
| 1450   | Layout 1 | `01e7d879de05`  |
| 1445   | Layout 1 | `01e7d879de05`  |
| 1439   | Layout 1 | `01e7d879de05`  |
| 1433   | Layout 1 | `01e7d879de05`  |
| 1430   | Layout 1 | `01e7d879de05`  |
| 1426   | Layout 1 | `01e7d879de05`  |
| 1421   | Layout 1 | `01e7d879de05`  |
| 1417   | Layout 1 | `01e7d879de05`  |
| 1416   | Layout 1 | `01e7d879de05`  |
| 1409   | Layout 1 | `01e7d879de05`  |
| 1405   | Layout 1 | `01e7d879de05`  |
| 1401   | Layout 1 | `01e7d879de05`  |
| 1396   | Layout 1 | `01e7d879de05`  |
| 1391   | Layout 1 | `01e7d879de05`  |
| 1390   | Layout 1 | `01e7d879de05`  |
| 1386   | Layout 1 | `01e7d879de05`  |
| 1381   | Layout 1 | `01e7d879de05`  |
| 1379   | Layout 1 | `01e7d879de05`  |
| 1372   | Layout 1 | `01e7d879de05`  |
| 1366   | Layout 1 | `01e7d879de05`  |
| 1364   | Layout 1 | `01e7d879de05`  |
| 1363   | Layout 1 | `01e7d879de05`  |
| 1360   | Layout 1 | `01e7d879de05`  |
| 1358   | Layout 1 | `01e7d879de05`  |
| 1355   | Layout 1 | `01e7d879de05`  |
| 1351   | Layout 1 | `01e7d879de05`  |
| 1348   | Layout 1 | `01e7d879de05`  |
| 1346   | Layout 1 | `01e7d879de05`  |
| 1341   | Layout 1 | `01e7d879de05`  |
| 1340   | Layout 1 | `01e7d879de05`  |
| 1338   | Layout 1 | `01e7d879de05`  |
| 1335   | Layout 1 | `01e7d879de05`  |
| 1333   | Layout 1 | `01e7d879de05`  |
| 1329   | Layout 1 | `01e7d879de05`  |
| 1327   | Layout 1 | `01e7d879de05`  |
| 1324   | Layout 1 | `01e7d879de05`  |
| 1321   | Layout 1 | `01e7d879de05`  |
| 1319   | Layout 1 | `01e7d879de05`  |
| 1318   | Layout 1 | `01e7d879de05`  |
| 1316   | Layout 1 | `01e7d879de05`  |
| 1313   | Layout 1 | `01e7d879de05`  |
| 1311   | Layout 1 | `01e7d879de05`  |
| 1309   | Layout 1 | `01e7d879de05`  |
| 1304   | Layout 1 | `01e7d879de05`  |
| 1292   | Layout 1 | `01e7d879de05`  |
| 1286   | Layout 1 | `01e7d879de05`  |
| 1280   | Layout 1 | `01e7d879de05`  |
| 1276   | No file  | `01e7d879de05`  |
| 1267   | No file  | `01e7d879de05`  |
| 1261   | No file  | `01e7d879de05`  |
| 1256   | No file  | `01e7d879de05`  |
| 1250   | No file  | `01e7d879de05`  |
| 1246   | No file  | `01e7d879de05`  |
| 1239   | No file  | `01e7d879de05`  |
| 1230   | No file  | `01e7d879de05`  |
| 1226   | No file  | `01e7d879de05`  |
| 1220   | No file  | `01e7d879de05`  |
| 1217   | No file  | `01e7d879de05`  |
| 1211   | No file  | `01e7d879de05`  |
| 1210   | No file  | `01e7d879de05`  |
| 1208   | No file  | `01e7d879de05`  |
| 1203   | No file  | `01e7d879de05`  |
| 1197   | No file  | `01e7d879de05`  |
| 1194   | No file  | `01e7d879de05`  |
| 1192   | No file  | `01e7d879de05`  |
| 1187   | No file  | `01e7d879de05`  |
| 1183   | No file  | `01e7d879de05`  |
| 1177   | No file  | `01e7d879de05`  |
| 1173   | No file  | `01e7d879de05`  |
| 1167   | No file  | `01e7d879de05`  |
| 1164   | No file  | `01e7d879de05`  |
| 1156   | No file  | `01e7d879de05`  |
| 1149   | No file  | `01e7d879de05`  |
| 1144   | No file  | `01e7d879de05`  |
| 1137   | No file  | `01e7d879de05`  |
| 1132   | No file  | `01e7d879de05`  |
| 1127   | No file  | `01e7d879de05`  |
| 1122   | No file  | `01e7d879de05`  |
| 1118   | No file  | `01e7d879de05`  |
| 1114   | No file  | `01e7d879de05`  |
| 1109   | No file  | `01e7d879de05`  |
| 1102   | No file  | `01e7d879de05`  |
| 1096   | No file  | `01e7d879de05`  |
| 1088   | No file  | `01e7d879de05`  |
| 1081   | No file  | `01e7d879de05`  |
| 1076   | No file  | `01e7d879de05`  |
| 1069   | No file  | `01e7d879de05`  |
| 1064   | No file  | `01e7d879de05`  |
| 1058   | No file  | `01e7d879de05`  |
| 1051   | No file  | `01e7d879de05`  |
| 1044   | No file  | `01e7d879de05`  |
| 1036   | No file  | `01e7d879de05`  |
| 1026   | No file  | `01e7d879de05`  |
| 1016   | No file  | `01e7d879de05`  |
| 1009   | No file  | `01e7d879de05`  |
| 1005   | No file  | `01e7d879de05`  |
| 1000   | No file  | `01e7d879de05`  |
| 998    | No file  | `01e7d879de05`  |
| 990    | No file  | `01e7d879de05`  |
| 979    | No file  | `01e7d879de05`  |
| 972    | No file  | `01e7d879de05`  |
| 963    | No file  | `01e7d879de05`  |
| 955    | No file  | `01e7d879de05`  |
| 946    | No file  | `01e7d879de05`  |
| 938    | No file  | `01e7d879de05`  |
| 927    | No file  | `01e7d879de05`  |
| 911    | No file  | `01e7d879de05`  |
| 904    | No file  | `01e7d879de05`  |
| 899    | No file  | `01e7d879de05`  |
| 894    | No file  | `01e7d879de05`  |
| 885    | No file  | `01e7d879de05`  |
| 879    | No file  | `01e7d879de05`  |
| 872    | No file  | `01e7d879de05`  |
| 864    | No file  | `01e7d879de05`  |
| 855    | No file  | `01e7d879de05`  |
| 853    | No file  | `01e7d879de05`  |
| 845    | No file  | `01e7d879de05`  |
| 837    | No file  | `01e7d879de05`  |
| 829    | No file  | `01e7d879de05`  |
| 822    | No file  | `01e7d879de05`  |
| 814    | No file  | `01e7d879de05`  |
| 805    | No file  | `01e7d879de05`  |
| 794    | No file  | `01e7d879de05`  |
| 787    | No file  | `01e7d879de05`  |
| 780    | No file  | `01e7d879de05`  |
| 771    | No file  | `01e7d879de05`  |
| 760    | No file  | `01e7d879de05`  |
| 748    | No file  | `01e7d879de05`  |
| 741    | No file  | `01e7d879de05`  |
| 736    | No file  | `01e7d879de05`  |
| 731    | No file  | `01e7d879de05`  |
| 723    | No file  | `01e7d879de05`  |
| 711    | No file  | `01e7d879de05`  |
| 707    | No file  | `01e7d879de05`  |
| 697    | No file  | `01e7d879de05`  |
| 689    | No file  | `01e7d879de05`  |
| 683    | No file  | `01e7d879de05`  |
| 678    | No file  | `01e7d879de05`  |
| 670    | No file  | `01e7d879de05`  |
| 661    | No file  | `01e7d879de05`  |
| 656    | No file  | `01e7d879de05`  |
| 652    | No file  | `01e7d879de05`  |
| 643    | No file  | `01e7d879de05`  |
| 637    | No file  | `01e7d879de05`  |
| 630    | No file  | `01e7d879de05`  |
| 627    | No file  | `01e7d879de05`  |
| 621    | No file  | `01e7d879de05`  |
| 617    | No file  | `01e7d879de05`  |
| 615    | No file  | `01e7d879de05`  |
| 606    | No file  | `01e7d879de05`  |
| 599    | No file  | `01e7d879de05`  |
| 592    | No file  | `01e7d879de05`  |
| 586    | No file  | `01e7d879de05`  |
| 577    | No file  | `01e7d879de05`  |
| 569    | No file  | `01e7d879de05`  |
| 561    | No file  | `01e7d879de05`  |
| 554    | No file  | `01e7d879de05`  |
| 542    | No file  | `01e7d879de05`  |
| 532    | No file  | `01e7d879de05`  |
| 531    | No file  | `01e7d879de05`  |
| 526    | No file  | `01e7d879de05`  |
| 521    | No file  | `01e7d879de05`  |
| 517    | No file  | `01e7d879de05`  |
| 510    | No file  | `01e7d879de05`  |
| 508    | No file  | `01e7d879de05`  |
| 504    | No file  | `01e7d879de05`  |
| 497    | No file  | `01e7d879de05`  |
| 491    | No file  | `01e7d879de05`  |
| 485    | No file  | `01e7d879de05`  |
| 478    | No file  | `01e7d879de05`  |
| 472    | No file  | `01e7d879de05`  |
| 466    | No file  | `01e7d879de05`  |
| 457    | No file  | `01e7d879de05`  |
| 452    | No file  | `01e7d879de05`  |
| 449    | No file  | `01e7d879de05`  |
| 435    | No file  | `01e7d879de05`  |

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
| `drop_item_keys+0x00` | u32                     | unknown_drop_item_keys_00 | `0` on every row of clients 1784 and 3474                                  |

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
| `drop_item_keys+0x00` | u32                     | unknown_drop_item_keys_00 | |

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

The `PersonalMonster_Table` sheet of a private server's `DataSheets.bexcel`
on client 1784 has the columns `CharacterKey`, `Difficulty`,
`Description`, `MonsterImage` and `DropItemList`, and the server-only
(`%`) columns `FirstSpawnTime`, `FirstVariableTime`, `SpawnCoolTime`,
`SpawnVariableTime`, `PositionIndex` and `AcceptCondition`, which the file
does not hold. The client 1784 file has 12 rows, and the sheet matches it on
all 12 keys for `Difficulty`, `Description`, `MonsterImage` (empty where
the sheet has none) and `DropItemList` in order. On client 3474 the 6 rows
still match on `Difficulty`, `Description` and `MonsterImage`; every drop
list changed. The sheet's developer notes call the columns the monster key,
the difficulty (`1` easy, `2` normal, `3` hard), the description and image
shown on world map mouse-over, and the item keys the monster drops.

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

## Open Questions

### unknown_drop_item_keys_00

The last u32 of every row is `0` on clients 1784 and 3474. The sheet's
last client column is `ContentsGroupKey` (`585` on every row the file
holds), so the field is not that list unless the build leaves it out; it
could be the count of a list that is always empty. No Lua getter reads a
fifth value.
