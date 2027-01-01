# `actionchartheader.paach` Format

## Purpose

`character/binaryactionchart/actionchartheader.paach` holds a few flag bytes
for every action chart, so the client can read them without loading the
`.paac` itself. Each entry is keyed by the chart's path hash: lookup3
`hashlittle` with seed `810718` (`0xC5EDE`, the seed of
`_common/string_hash.py`) over the chart path relative to
`character/binaryactionchart/`, lower case, without `.paac`
(`pc/3_pew/elfaction_noweapon`). The charts are described in
[`*.paac`](actionchart_paac.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                      | Bytes   | Records     | Row bytes                 |
| ------ | ------------- | ------------------------- | ------- | ----------- | ------------------------- |
| 1      | 805 and later | `actionchartheader.paach` | 392,707 | 8,158 Entry | 7 to 2,507, 48 on average |

| Layout | File                      | Known            | Unknown           |
| ------ | ------------------------- | ---------------- | ----------------- |
| 1      | `actionchartheader.paach` | 48,974 B (12.5%) | 343,733 B (87.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `c8d4818193aa`  |
| 3561   | Layout 1             | `c8d4818193aa`  |
| 3537   | Layout 1             | `c8d4818193aa`  |
| 3483   | Layout 1             | `c8d4818193aa`  |
| 3482   | Layout 1             | `c8d4818193aa`  |
| 3474   | Layout 1             | `c8d4818193aa`  |
| 3473   | Layout 1             | `c8d4818193aa`  |
| 3464   | Layout 1             | `c8d4818193aa`  |
| 3458   | Layout 1             | `c8d4818193aa`  |
| 3454   | Layout 1             | `c8d4818193aa`  |
| 3444   | Layout 1             | `c8d4818193aa`  |
| 3435   | Layout 1             | `c8d4818193aa`  |
| 3426   | Layout 1             | `c8d4818193aa`  |
| 3418   | Layout 1             | `c8d4818193aa`  |
| 3412   | Layout 1             | `c8d4818193aa`  |
| 3402   | Layout 1             | `c8d4818193aa`  |
| 3396   | Layout 1             | `c8d4818193aa`  |
| 3387   | Layout 1             | `c8d4818193aa`  |
| 3381   | Layout 1             | `c8d4818193aa`  |
| 3373   | Layout 1             | `c8d4818193aa`  |
| 3364   | Layout 1             | `c8d4818193aa`  |
| 3356   | Layout 1             | `c8d4818193aa`  |
| 3349   | Layout 1             | `c8d4818193aa`  |
| 3342   | Layout 1             | `c8d4818193aa`  |
| 3335   | Layout 1             | `c8d4818193aa`  |
| 3326   | Layout 1             | `c8d4818193aa`  |
| 3321   | Layout 1             | `c8d4818193aa`  |
| 3314   | Layout 1             | `c8d4818193aa`  |
| 3303   | Layout 1             | `c8d4818193aa`  |
| 3302   | Layout 1             | `c8d4818193aa`  |
| 3293   | Layout 1             | `c8d4818193aa`  |
| 3283   | Layout 1             | `c8d4818193aa`  |
| 3275   | Layout 1             | `c8d4818193aa`  |
| 3267   | Layout 1             | `c8d4818193aa`  |
| 3258   | Layout 1             | `c8d4818193aa`  |
| 3251   | Layout 1             | `c8d4818193aa`  |
| 3242   | Layout 1             | `c8d4818193aa`  |
| 3235   | Layout 1             | `c8d4818193aa`  |
| 3229   | Layout 1             | `c8d4818193aa`  |
| 3212   | Layout 1             | `c8d4818193aa`  |
| 3203   | Layout 1             | `c8d4818193aa`  |
| 3193   | Layout 1             | `c8d4818193aa`  |
| 3186   | Layout 1             | `c8d4818193aa`  |
| 3177   | Layout 1             | `c8d4818193aa`  |
| 3169   | Layout 1             | `c8d4818193aa`  |
| 3158   | Layout 1             | `c8d4818193aa`  |
| 3151   | Layout 1             | `c8d4818193aa`  |
| 3144   | Layout 1             | `c8d4818193aa`  |
| 3133   | Layout 1             | `c8d4818193aa`  |
| 3125   | Layout 1             | `c8d4818193aa`  |
| 3118   | Layout 1             | `c8d4818193aa`  |
| 3111   | Layout 1             | `c8d4818193aa`  |
| 3103   | Layout 1             | `c8d4818193aa`  |
| 3095   | Layout 1             | `c8d4818193aa`  |
| 3086   | Layout 1             | `c8d4818193aa`  |
| 3072   | Layout 1             | `c8d4818193aa`  |
| 3062   | Layout 1             | `c8d4818193aa`  |
| 3052   | Layout 1             | `c8d4818193aa`  |
| 3045   | Layout 1             | `c8d4818193aa`  |
| 3037   | Layout 1             | `c8d4818193aa`  |
| 3030   | Layout 1             | `c8d4818193aa`  |
| 3021   | Layout 1             | `c8d4818193aa`  |
| 3012   | Layout 1             | `c8d4818193aa`  |
| 3002   | Layout 1             | `c8d4818193aa`  |
| 2995   | Layout 1             | `c8d4818193aa`  |
| 2987   | Layout 1             | `c8d4818193aa`  |
| 2978   | Layout 1             | `c8d4818193aa`  |
| 2970   | Layout 1             | `c8d4818193aa`  |
| 2959   | Layout 1             | `c8d4818193aa`  |
| 2951   | Layout 1             | `c8d4818193aa`  |
| 2942   | Layout 1             | `c8d4818193aa`  |
| 2935   | Layout 1             | `c8d4818193aa`  |
| 2932   | Layout 1             | `c8d4818193aa`  |
| 2923   | Layout 1             | `c8d4818193aa`  |
| 2919   | Layout 1             | `c8d4818193aa`  |
| 2907   | Layout 1             | `c8d4818193aa`  |
| 2900   | Layout 1             | `c8d4818193aa`  |
| 2891   | Layout 1             | `c8d4818193aa`  |
| 2882   | Layout 1             | `c8d4818193aa`  |
| 2872   | Layout 1             | `c8d4818193aa`  |
| 2863   | Layout 1             | `c8d4818193aa`  |
| 2855   | Layout 1             | `c8d4818193aa`  |
| 2849   | Layout 1             | `c8d4818193aa`  |
| 2844   | Layout 1             | `c8d4818193aa`  |
| 2834   | Layout 1             | `c8d4818193aa`  |
| 2825   | Layout 1             | `c8d4818193aa`  |
| 2819   | Layout 1             | `c8d4818193aa`  |
| 2811   | Layout 1             | `c8d4818193aa`  |
| 2803   | Layout 1             | `c8d4818193aa`  |
| 2794   | Layout 1             | `c8d4818193aa`  |
| 2783   | Layout 1             | `c8d4818193aa`  |
| 2774   | Layout 1             | `c8d4818193aa`  |
| 2765   | Layout 1             | `c8d4818193aa`  |
| 2756   | Layout 1             | `c8d4818193aa`  |
| 2750   | Layout 1             | `c8d4818193aa`  |
| 2743   | Layout 1             | `c8d4818193aa`  |
| 2736   | Layout 1             | `c8d4818193aa`  |
| 2726   | Layout 1             | `c8d4818193aa`  |
| 2717   | Layout 1             | `c8d4818193aa`  |
| 2709   | Layout 1             | `c8d4818193aa`  |
| 2703   | Layout 1             | `c8d4818193aa`  |
| 2695   | Layout 1             | `c8d4818193aa`  |
| 2684   | Layout 1             | `c8d4818193aa`  |
| 2672   | Layout 1             | `c8d4818193aa`  |
| 2665   | Layout 1             | `c8d4818193aa`  |
| 2657   | Layout 1             | `c8d4818193aa`  |
| 2649   | Layout 1             | `c8d4818193aa`  |
| 2644   | Layout 1             | `c8d4818193aa`  |
| 2637   | Layout 1             | `c8d4818193aa`  |
| 2629   | Layout 1             | `c8d4818193aa`  |
| 2619   | Layout 1             | `c8d4818193aa`  |
| 2612   | Layout 1             | `c8d4818193aa`  |
| 2606   | Layout 1             | `c8d4818193aa`  |
| 2602   | Layout 1             | `c8d4818193aa`  |
| 2601   | Layout 1             | `c8d4818193aa`  |
| 2592   | Layout 1             | `c8d4818193aa`  |
| 2583   | Layout 1             | `c8d4818193aa`  |
| 2575   | Layout 1             | `c8d4818193aa`  |
| 2567   | Layout 1             | `c8d4818193aa`  |
| 2560   | Layout 1             | `c8d4818193aa`  |
| 2553   | Layout 1             | `c8d4818193aa`  |
| 2545   | Layout 1             | `c8d4818193aa`  |
| 2538   | Layout 1             | `c8d4818193aa`  |
| 2529   | Layout 1             | `c8d4818193aa`  |
| 2519   | Layout 1             | `c8d4818193aa`  |
| 2513   | Layout 1             | `c8d4818193aa`  |
| 2510   | Layout 1             | `c8d4818193aa`  |
| 2507   | Layout 1             | `c8d4818193aa`  |
| 2503   | Layout 1             | `c8d4818193aa`  |
| 2498   | Layout 1             | `c8d4818193aa`  |
| 2492   | Layout 1             | `c8d4818193aa`  |
| 2487   | Layout 1             | `c8d4818193aa`  |
| 2480   | Layout 1             | `c8d4818193aa`  |
| 2474   | Layout 1             | `c8d4818193aa`  |
| 2468   | Layout 1             | `c8d4818193aa`  |
| 2460   | Layout 1             | `c8d4818193aa`  |
| 2453   | Layout 1             | `c8d4818193aa`  |
| 2444   | Layout 1             | `c8d4818193aa`  |
| 2438   | Layout 1             | `c8d4818193aa`  |
| 2434   | Layout 1             | `c8d4818193aa`  |
| 2429   | Layout 1             | `c8d4818193aa`  |
| 2421   | Layout 1             | `c8d4818193aa`  |
| 2414   | Layout 1             | `c8d4818193aa`  |
| 2407   | Layout 1             | `c8d4818193aa`  |
| 2401   | Layout 1             | `c8d4818193aa`  |
| 2397   | Layout 1             | `c8d4818193aa`  |
| 2393   | Layout 1             | `c8d4818193aa`  |
| 2384   | Layout 1             | `c8d4818193aa`  |
| 2378   | Layout 1             | `c8d4818193aa`  |
| 2372   | Layout 1             | `c8d4818193aa`  |
| 2358   | Layout 1             | `c8d4818193aa`  |
| 2352   | Layout 1             | `c8d4818193aa`  |
| 2347   | Layout 1             | `c8d4818193aa`  |
| 2343   | Layout 1             | `c8d4818193aa`  |
| 2335   | Layout 1             | `c8d4818193aa`  |
| 2327   | Layout 1             | `c8d4818193aa`  |
| 2324   | Layout 1             | `c8d4818193aa`  |
| 2319   | Layout 1             | `c8d4818193aa`  |
| 2313   | Layout 1             | `c8d4818193aa`  |
| 2308   | Layout 1             | `c8d4818193aa`  |
| 2302   | Layout 1             | `c8d4818193aa`  |
| 2295   | Layout 1             | `c8d4818193aa`  |
| 2290   | Layout 1             | `c8d4818193aa`  |
| 2284   | Layout 1             | `c8d4818193aa`  |
| 2276   | Layout 1             | `c8d4818193aa`  |
| 2269   | Layout 1             | `c8d4818193aa`  |
| 2259   | Layout 1             | `c8d4818193aa`  |
| 2250   | Layout 1             | `c8d4818193aa`  |
| 2243   | Layout 1             | `c8d4818193aa`  |
| 2235   | Layout 1             | `c8d4818193aa`  |
| 2229   | Layout 1             | `c8d4818193aa`  |
| 2224   | Layout 1             | `c8d4818193aa`  |
| 2218   | Layout 1             | `c8d4818193aa`  |
| 2215   | Layout 1             | `c8d4818193aa`  |
| 2207   | Layout 1             | `c8d4818193aa`  |
| 2203   | Layout 1             | `c8d4818193aa`  |
| 2196   | Layout 1             | `c8d4818193aa`  |
| 2192   | Layout 1             | `c8d4818193aa`  |
| 2189   | Layout 1             | `c8d4818193aa`  |
| 2183   | Layout 1             | `c8d4818193aa`  |
| 2179   | Layout 1             | `c8d4818193aa`  |
| 2171   | Layout 1             | `c8d4818193aa`  |
| 2163   | Layout 1             | `c8d4818193aa`  |
| 2156   | Layout 1             | `c8d4818193aa`  |
| 2151   | Layout 1             | `c8d4818193aa`  |
| 2147   | Layout 1             | `c8d4818193aa`  |
| 2142   | Layout 1             | `c8d4818193aa`  |
| 2138   | Layout 1             | `c8d4818193aa`  |
| 2134   | Layout 1             | `c8d4818193aa`  |
| 2130   | Layout 1             | `c8d4818193aa`  |
| 2122   | Layout 1             | `c8d4818193aa`  |
| 2107   | Layout 1             | `c8d4818193aa`  |
| 2098   | Layout 1             | `c8d4818193aa`  |
| 2089   | Layout 1             | `c8d4818193aa`  |
| 2081   | Layout 1             | `c8d4818193aa`  |
| 2073   | Layout 1             | `c8d4818193aa`  |
| 2067   | Layout 1             | `c8d4818193aa`  |
| 2063   | Layout 1             | `c8d4818193aa`  |
| 2059   | Layout 1             | `c8d4818193aa`  |
| 2052   | Layout 1             | `c8d4818193aa`  |
| 2044   | Layout 1             | `c8d4818193aa`  |
| 2039   | Layout 1             | `c8d4818193aa`  |
| 2032   | Layout 1             | `c8d4818193aa`  |
| 2025   | Layout 1             | `c8d4818193aa`  |
| 2011   | Layout 1             | `c8d4818193aa`  |
| 2005   | Layout 1             | `c8d4818193aa`  |
| 2000   | Layout 1             | `c8d4818193aa`  |
| 1996   | Layout 1             | `c8d4818193aa`  |
| 1991   | Layout 1             | `c8d4818193aa`  |
| 1985   | Layout 1             | `c8d4818193aa`  |
| 1980   | Layout 1             | `c8d4818193aa`  |
| 1969   | Layout 1             | `c8d4818193aa`  |
| 1964   | Layout 1             | `c8d4818193aa`  |
| 1958   | Layout 1             | `c8d4818193aa`  |
| 1950   | Layout 1             | `c8d4818193aa`  |
| 1945   | Layout 1             | `c8d4818193aa`  |
| 1937   | Layout 1             | `c8d4818193aa`  |
| 1933   | Layout 1             | `c8d4818193aa`  |
| 1927   | Layout 1             | `c8d4818193aa`  |
| 1921   | Layout 1             | `c8d4818193aa`  |
| 1914   | Layout 1             | `c8d4818193aa`  |
| 1908   | Layout 1             | `c8d4818193aa`  |
| 1897   | Layout 1             | `c8d4818193aa`  |
| 1892   | Layout 1             | `c8d4818193aa`  |
| 1886   | Layout 1             | `c8d4818193aa`  |
| 1881   | Layout 1             | `c8d4818193aa`  |
| 1871   | Layout 1             | `c8d4818193aa`  |
| 1866   | Layout 1             | `c8d4818193aa`  |
| 1862   | Layout 1             | `c8d4818193aa`  |
| 1854   | Layout 1             | `c8d4818193aa`  |
| 1846   | Layout 1             | `c8d4818193aa`  |
| 1838   | Layout 1             | `c8d4818193aa`  |
| 1832   | Layout 1             | `c8d4818193aa`  |
| 1826   | Layout 1             | `c8d4818193aa`  |
| 1822   | Layout 1             | `c8d4818193aa`  |
| 1818   | Layout 1             | `c8d4818193aa`  |
| 1804   | Layout 1             | `c8d4818193aa`  |
| 1794   | Layout 1             | `c8d4818193aa`  |
| 1790   | Layout 1             | `c8d4818193aa`  |
| 1784   | Layout 1             | `c8d4818193aa`  |
| 1774   | Layout 1             | `c8d4818193aa`  |
| 1771   | Layout 1             | `c8d4818193aa`  |
| 1762   | Layout 1             | `c8d4818193aa`  |
| 1759   | Layout 1             | `c8d4818193aa`  |
| 1754   | Layout 1             | `c8d4818193aa`  |
| 1749   | Layout 1             | `c8d4818193aa`  |
| 1743   | Layout 1             | `c8d4818193aa`  |
| 1737   | Layout 1             | `c8d4818193aa`  |
| 1731   | Layout 1             | `c8d4818193aa`  |
| 1725   | Layout 1             | `c8d4818193aa`  |
| 1717   | Layout 1             | `c8d4818193aa`  |
| 1710   | Layout 1             | `c8d4818193aa`  |
| 1704   | Layout 1             | `c8d4818193aa`  |
| 1698   | Layout 1             | `c8d4818193aa`  |
| 1690   | Layout 1             | `c8d4818193aa`  |
| 1685   | Layout 1             | `c8d4818193aa`  |
| 1680   | Layout 1             | `c8d4818193aa`  |
| 1674   | Layout 1             | `c8d4818193aa`  |
| 1668   | Layout 1             | `c8d4818193aa`  |
| 1659   | Layout 1             | `c8d4818193aa`  |
| 1649   | Layout 1             | `c8d4818193aa`  |
| 1642   | Layout 1             | `c8d4818193aa`  |
| 1636   | Layout 1             | `c8d4818193aa`  |
| 1628   | Layout 1             | `c8d4818193aa`  |
| 1622   | Layout 1             | `c8d4818193aa`  |
| 1614   | Layout 1             | `c8d4818193aa`  |
| 1608   | Layout 1             | `c8d4818193aa`  |
| 1602   | Layout 1             | `c8d4818193aa`  |
| 1598   | Layout 1             | `c8d4818193aa`  |
| 1594   | Layout 1             | `c8d4818193aa`  |
| 1590   | Layout 1             | `c8d4818193aa`  |
| 1587   | Layout 1             | `c8d4818193aa`  |
| 1584   | Layout 1             | `c8d4818193aa`  |
| 1579   | Layout 1             | `c8d4818193aa`  |
| 1572   | Layout 1             | `c8d4818193aa`  |
| 1565   | Layout 1             | `c8d4818193aa`  |
| 1559   | Layout 1             | `c8d4818193aa`  |
| 1554   | Layout 1             | `c8d4818193aa`  |
| 1547   | Layout 1             | `c8d4818193aa`  |
| 1537   | Layout 1             | `c8d4818193aa`  |
| 1529   | Layout 1             | `c8d4818193aa`  |
| 1524   | Layout 1             | `c8d4818193aa`  |
| 1519   | Layout 1             | `c8d4818193aa`  |
| 1509   | Layout 1             | `c8d4818193aa`  |
| 1506   | Layout 1             | `c8d4818193aa`  |
| 1504   | Layout 1             | `c8d4818193aa`  |
| 1500   | Layout 1             | `c8d4818193aa`  |
| 1493   | Layout 1             | `c8d4818193aa`  |
| 1489   | Layout 1             | `c8d4818193aa`  |
| 1485   | Layout 1             | `c8d4818193aa`  |
| 1481   | Layout 1             | `c8d4818193aa`  |
| 1474   | Layout 1             | `c8d4818193aa`  |
| 1466   | Layout 1             | `c8d4818193aa`  |
| 1462   | Layout 1             | `c8d4818193aa`  |
| 1459   | Layout 1             | `c8d4818193aa`  |
| 1453   | Layout 1             | `c8d4818193aa`  |
| 1450   | Layout 1             | `c8d4818193aa`  |
| 1445   | Layout 1             | `c8d4818193aa`  |
| 1439   | Layout 1             | `c8d4818193aa`  |
| 1433   | Layout 1             | `c8d4818193aa`  |
| 1430   | Layout 1             | `c8d4818193aa`  |
| 1426   | Layout 1             | `c8d4818193aa`  |
| 1421   | Layout 1             | `c8d4818193aa`  |
| 1417   | Layout 1             | `c8d4818193aa`  |
| 1416   | Layout 1             | `c8d4818193aa`  |
| 1409   | Layout 1             | `c8d4818193aa`  |
| 1405   | Layout 1             | `c8d4818193aa`  |
| 1401   | Layout 1             | `c8d4818193aa`  |
| 1396   | Layout 1             | `c8d4818193aa`  |
| 1391   | Layout 1             | `c8d4818193aa`  |
| 1390   | Layout 1             | `c8d4818193aa`  |
| 1386   | Layout 1             | `c8d4818193aa`  |
| 1381   | Layout 1             | `c8d4818193aa`  |
| 1379   | Layout 1             | `c8d4818193aa`  |
| 1372   | Layout 1             | `c8d4818193aa`  |
| 1366   | Layout 1             | `c8d4818193aa`  |
| 1364   | Layout 1             | `c8d4818193aa`  |
| 1363   | Layout 1             | `c8d4818193aa`  |
| 1360   | Layout 1             | `c8d4818193aa`  |
| 1358   | Layout 1             | `c8d4818193aa`  |
| 1355   | Layout 1             | `c8d4818193aa`  |
| 1351   | Layout 1             | `c8d4818193aa`  |
| 1348   | Layout 1             | `c8d4818193aa`  |
| 1346   | Layout 1             | `c8d4818193aa`  |
| 1341   | Layout 1             | `c8d4818193aa`  |
| 1340   | Layout 1             | `c8d4818193aa`  |
| 1338   | Layout 1             | `c8d4818193aa`  |
| 1335   | Layout 1             | `c8d4818193aa`  |
| 1333   | Layout 1             | `c8d4818193aa`  |
| 1329   | Layout 1             | `c8d4818193aa`  |
| 1327   | Layout 1             | `c8d4818193aa`  |
| 1324   | Layout 1             | `c8d4818193aa`  |
| 1321   | Layout 1             | `c8d4818193aa`  |
| 1319   | Layout 1             | `c8d4818193aa`  |
| 1318   | Layout 1             | `c8d4818193aa`  |
| 1316   | Layout 1             | `c8d4818193aa`  |
| 1313   | Layout 1             | `c8d4818193aa`  |
| 1311   | Layout 1             | `c8d4818193aa`  |
| 1309   | Layout 1             | `c8d4818193aa`  |
| 1304   | Layout 1             | `c8d4818193aa`  |
| 1292   | Layout 1             | `c8d4818193aa`  |
| 1286   | Layout 1             | `c8d4818193aa`  |
| 1280   | Layout 1             | `c8d4818193aa`  |
| 1276   | Layout 1             | `c8d4818193aa`  |
| 1267   | Layout 1             | `c8d4818193aa`  |
| 1261   | Layout 1             | `c8d4818193aa`  |
| 1256   | Layout 1             | `c8d4818193aa`  |
| 1250   | Layout 1             | `c8d4818193aa`  |
| 1246   | Layout 1             | `c8d4818193aa`  |
| 1239   | Layout 1             | `c8d4818193aa`  |
| 1230   | Layout 1             | `c8d4818193aa`  |
| 1226   | Layout 1             | `c8d4818193aa`  |
| 1220   | Layout 1             | `c8d4818193aa`  |
| 1217   | Layout 1             | `c8d4818193aa`  |
| 1211   | Layout 1             | `c8d4818193aa`  |
| 1210   | Layout 1             | `c8d4818193aa`  |
| 1208   | Layout 1             | `c8d4818193aa`  |
| 1203   | Layout 1             | `c8d4818193aa`  |
| 1197   | Layout 1             | `c8d4818193aa`  |
| 1194   | Layout 1             | `c8d4818193aa`  |
| 1192   | Layout 1             | `c8d4818193aa`  |
| 1187   | Layout 1             | `c8d4818193aa`  |
| 1183   | Layout 1             | `c8d4818193aa`  |
| 1177   | Layout 1             | `c8d4818193aa`  |
| 1173   | Layout 1             | `c8d4818193aa`  |
| 1167   | Layout 1             | `c8d4818193aa`  |
| 1164   | Layout 1             | `c8d4818193aa`  |
| 1156   | Layout 1             | `c8d4818193aa`  |
| 1149   | Layout 1             | `c8d4818193aa`  |
| 1144   | Layout 1             | `c8d4818193aa`  |
| 1137   | Layout 1             | `c8d4818193aa`  |
| 1132   | Layout 1             | `c8d4818193aa`  |
| 1127   | Layout 1             | `c8d4818193aa`  |
| 1122   | Layout 1             | `c8d4818193aa`  |
| 1118   | Layout 1             | `c8d4818193aa`  |
| 1114   | Layout 1             | `c8d4818193aa`  |
| 1109   | Layout 1             | `c8d4818193aa`  |
| 1102   | Layout 1             | `c8d4818193aa`  |
| 1096   | Layout 1             | `c8d4818193aa`  |
| 1088   | Layout 1             | `c8d4818193aa`  |
| 1081   | Layout 1             | `c8d4818193aa`  |
| 1076   | Layout 1             | `c8d4818193aa`  |
| 1069   | Layout 1             | `c8d4818193aa`  |
| 1064   | Layout 1             | `c8d4818193aa`  |
| 1058   | Layout 1             | `c8d4818193aa`  |
| 1051   | Layout 1             | `c8d4818193aa`  |
| 1044   | Layout 1             | `c8d4818193aa`  |
| 1036   | Layout 1             | `c8d4818193aa`  |
| 1026   | Layout 1             | `c8d4818193aa`  |
| 1016   | Layout 1             | `c8d4818193aa`  |
| 1009   | Layout 1             | `c8d4818193aa`  |
| 1005   | Layout 1             | `c8d4818193aa`  |
| 1000   | Layout 1             | `c8d4818193aa`  |
| 998    | Layout 1             | `c8d4818193aa`  |
| 990    | Layout 1             | `c8d4818193aa`  |
| 979    | Layout 1             | `c8d4818193aa`  |
| 972    | Layout 1             | `c8d4818193aa`  |
| 963    | Layout 1             | `c8d4818193aa`  |
| 955    | Layout 1             | `c8d4818193aa`  |
| 946    | Layout 1             | `c8d4818193aa`  |
| 938    | Layout 1             | `c8d4818193aa`  |
| 927    | Layout 1             | `c8d4818193aa`  |
| 911    | Layout 1             | `c8d4818193aa`  |
| 904    | Layout 1             | `c8d4818193aa`  |
| 899    | Layout 1             | `c8d4818193aa`  |
| 894    | Layout 1             | `c8d4818193aa`  |
| 885    | Layout 1             | `c8d4818193aa`  |
| 879    | Layout 1             | `c8d4818193aa`  |
| 872    | Layout 1             | `c8d4818193aa`  |
| 864    | Layout 1             | `c8d4818193aa`  |
| 855    | Layout 1             | `c8d4818193aa`  |
| 853    | Layout 1             | `c8d4818193aa`  |
| 845    | Layout 1             | `c8d4818193aa`  |
| 837    | Layout 1             | `c8d4818193aa`  |
| 829    | Layout 1             | `c8d4818193aa`  |
| 822    | Layout 1             | `c8d4818193aa`  |
| 814    | Layout 1             | `c8d4818193aa`  |
| 805    | Layout 1             | `c8d4818193aa`  |
| 794    | No documented layout | `c8d4818193aa`  |
| 787    | No documented layout | `c8d4818193aa`  |
| 780    | No documented layout | `c8d4818193aa`  |
| 771    | No file              | `c8d4818193aa`  |
| 760    | No file              | `c8d4818193aa`  |
| 748    | No file              | `c8d4818193aa`  |
| 741    | No file              | `c8d4818193aa`  |
| 736    | No file              | `c8d4818193aa`  |
| 731    | No file              | `c8d4818193aa`  |
| 723    | No file              | `c8d4818193aa`  |
| 711    | No file              | `c8d4818193aa`  |
| 707    | No file              | `c8d4818193aa`  |
| 697    | No file              | `c8d4818193aa`  |
| 689    | No file              | `c8d4818193aa`  |
| 683    | No file              | `c8d4818193aa`  |
| 678    | No file              | `c8d4818193aa`  |
| 670    | No file              | `c8d4818193aa`  |
| 661    | No file              | `c8d4818193aa`  |
| 656    | No file              | `c8d4818193aa`  |
| 652    | No file              | `c8d4818193aa`  |
| 643    | No file              | `c8d4818193aa`  |
| 637    | No file              | `c8d4818193aa`  |
| 630    | No file              | `c8d4818193aa`  |
| 627    | No file              | `c8d4818193aa`  |
| 621    | No file              | `c8d4818193aa`  |
| 617    | No file              | `c8d4818193aa`  |
| 615    | No file              | `c8d4818193aa`  |
| 606    | No file              | `c8d4818193aa`  |
| 599    | No file              | `c8d4818193aa`  |
| 592    | No file              | `c8d4818193aa`  |
| 586    | No file              | `c8d4818193aa`  |
| 577    | No file              | `c8d4818193aa`  |
| 569    | No file              | `c8d4818193aa`  |
| 561    | No file              | `c8d4818193aa`  |
| 554    | No file              | `c8d4818193aa`  |
| 542    | No file              | `c8d4818193aa`  |
| 532    | No file              | `c8d4818193aa`  |
| 531    | No file              | `c8d4818193aa`  |
| 526    | No file              | `c8d4818193aa`  |
| 521    | No file              | `c8d4818193aa`  |
| 517    | No file              | `c8d4818193aa`  |
| 510    | No file              | `c8d4818193aa`  |
| 508    | No file              | `c8d4818193aa`  |
| 504    | No file              | `c8d4818193aa`  |
| 497    | No file              | `c8d4818193aa`  |
| 491    | No file              | `c8d4818193aa`  |
| 485    | No file              | `c8d4818193aa`  |
| 478    | No file              | `c8d4818193aa`  |
| 472    | No file              | `c8d4818193aa`  |
| 466    | No file              | `c8d4818193aa`  |
| 457    | No file              | `c8d4818193aa`  |
| 452    | No file              | `c8d4818193aa`  |
| 449    | No file              | `c8d4818193aa`  |
| 435    | No file              | `c8d4818193aa`  |

<!-- versions:end -->

## Companion Files

None. The keys point at the [`*.paac`](actionchart_paac.md) charts by path
hash.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset                | Type                | Field         | Notes |
| --------------------- | ------------------- | ------------- | ----- |
| `+0x00`               | char[4]             | magic         | ASCII `PABR` |
| `+0x04`               | u32                 | version       | `1`; the 1784 client loader skips it without a check |
| `+0x08`               | u16                 | entry_count   | `8,071` on client 3483 |
| `+0x0A`               | Entry[entry_count]  | entries       | See Entry |
| `entries+0x00`        | u32                 | version_end   | `1`, skipped like `version` |
| `entries+0x04`        | String Table        | string_table  | See String Table; no strings |
| `EOF-0x08`            | u32                 | table_start   | Offset of the string table |
| `EOF-0x04`            | u32                 | zero          | Always `0` |

### Entry (variable: 6 bytes + flags)

| Offset  | Type             | Field         | Notes |
| ------- | ---------------- | ------------- | ----- |
| `+0x00` | u32              | chart_hash    | Path hash of a `.paac`, see Purpose. On client 3483, 8,002 of the 8,071 keys match a live chart path; the other 69 name no chart |
| `+0x04` | u16              | flag_count    | Number of flag bytes; `1` on 5,022 entries, `101` on 609, `11` on 576 (client 3483) |
| `+0x06` | u8[flag_count]   | unknown_flags | One byte per index; see Flag Bytes |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0` |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Flag Bytes

The 1784 client looks up the chart's key, takes byte `[index]` (byte `0` when
the index is past the end of the list) and falls back to byte `+0x185` of the
loaded chart object when the header has no entry. It then splits the byte: bit 0
and bit 6 each go into a flag of their own, and a third flag is set when bit 0
is clear, bits 6 and 7 are not both set and bits 4 and 5 are not both set. What
the flags do is not known.

Byte values on client 3483, over every entry: `16` (174,784 bytes), `255`
(149,504), `1` (7,481), `17` (4,729), `144` (1,967), `208` (1,130), `64`
(750), `80` (288), and 13 more values below 50 bytes each.

## Notes

- The 1784 loader reads an entry's `flag_count` and bytes only for a key it
  has not seen yet, so a repeated key would shift every later entry. Client
  3483 has no repeated key.
- Every chart of the 33 class folders under `pc/` has a 1-byte entry on
  client 3483. The 29 charts without an entry include
  `pc/pc_actionchartpackagepcraw.paac`, 12 `npc/` and 4 `summon/` charts.

## Open Questions

### What the Flags Mean

The three flags the 1784 client derives from a flag byte (see Flag Bytes)
have no known use yet, and what the byte index counts (actions, packages or
something else) is not tied to the chart contents: the class charts have
one byte for 139 packages and over 20,000 actions.
