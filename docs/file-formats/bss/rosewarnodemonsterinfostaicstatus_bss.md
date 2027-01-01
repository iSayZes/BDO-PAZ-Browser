# `rosewarnodemonsterinfostaicstatus.bss` Format

## Purpose

The images of the Rose War sanctum characters: one row per character key
with two string-table indexes, the sanctum image and the tooltip image. On
client 3474 the file has 62 rows, every character of
[`rosewarfiercebattlemonsterstaticstatus.bss`](rosewarfiercebattlemonsterstaticstatus_bss.md):
the 20 neutral Faded Relics, the 40 team guardians and the two Mysterious
Statues.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes | Records | Row bytes |
| ------ | -------------- | --------------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `rosewarnodemonsterinfostaicstatus.bss` | 3,848 | 62 Row  | 12        |
| 1      | 2545 to 3537   | `rosewarnodemonsterinfostaicstatus.bss` | 3,724 | 62 Row  | 10        |

| Layout | File                                    | Known            | Unknown    |
| ------ | --------------------------------------- | ---------------- | ---------- |
| 2      | `rosewarnodemonsterinfostaicstatus.bss` | 3,848 B (100.0%) | 0 B (0.0%) |
| 1      | `rosewarnodemonsterinfostaicstatus.bss` | 3,724 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `d3e6624f2188`  |
| 3561   | Layout 2 | `d3e6624f2188`  |
| 3537   | Layout 1 | `d3e6624f2188`  |
| 3483   | Layout 1 | `d3e6624f2188`  |
| 3482   | Layout 1 | `d3e6624f2188`  |
| 3474   | Layout 1 | `d3e6624f2188`  |
| 3473   | Layout 1 | `d3e6624f2188`  |
| 3464   | Layout 1 | `d3e6624f2188`  |
| 3458   | Layout 1 | `d3e6624f2188`  |
| 3454   | Layout 1 | `d3e6624f2188`  |
| 3444   | Layout 1 | `d3e6624f2188`  |
| 3435   | Layout 1 | `d3e6624f2188`  |
| 3426   | Layout 1 | `d3e6624f2188`  |
| 3418   | Layout 1 | `d3e6624f2188`  |
| 3412   | Layout 1 | `d3e6624f2188`  |
| 3402   | Layout 1 | `d3e6624f2188`  |
| 3396   | Layout 1 | `d3e6624f2188`  |
| 3387   | Layout 1 | `d3e6624f2188`  |
| 3381   | Layout 1 | `d3e6624f2188`  |
| 3373   | Layout 1 | `d3e6624f2188`  |
| 3364   | Layout 1 | `d3e6624f2188`  |
| 3356   | Layout 1 | `d3e6624f2188`  |
| 3349   | Layout 1 | `d3e6624f2188`  |
| 3342   | Layout 1 | `d3e6624f2188`  |
| 3335   | Layout 1 | `d3e6624f2188`  |
| 3326   | Layout 1 | `d3e6624f2188`  |
| 3321   | Layout 1 | `d3e6624f2188`  |
| 3314   | Layout 1 | `d3e6624f2188`  |
| 3303   | Layout 1 | `d3e6624f2188`  |
| 3302   | Layout 1 | `d3e6624f2188`  |
| 3293   | Layout 1 | `d3e6624f2188`  |
| 3283   | Layout 1 | `d3e6624f2188`  |
| 3275   | Layout 1 | `d3e6624f2188`  |
| 3267   | Layout 1 | `d3e6624f2188`  |
| 3258   | Layout 1 | `d3e6624f2188`  |
| 3251   | Layout 1 | `d3e6624f2188`  |
| 3242   | Layout 1 | `d3e6624f2188`  |
| 3235   | Layout 1 | `d3e6624f2188`  |
| 3229   | Layout 1 | `d3e6624f2188`  |
| 3212   | Layout 1 | `d3e6624f2188`  |
| 3203   | Layout 1 | `d3e6624f2188`  |
| 3193   | Layout 1 | `d3e6624f2188`  |
| 3186   | Layout 1 | `d3e6624f2188`  |
| 3177   | Layout 1 | `d3e6624f2188`  |
| 3169   | Layout 1 | `d3e6624f2188`  |
| 3158   | Layout 1 | `d3e6624f2188`  |
| 3151   | Layout 1 | `d3e6624f2188`  |
| 3144   | Layout 1 | `d3e6624f2188`  |
| 3133   | Layout 1 | `d3e6624f2188`  |
| 3125   | Layout 1 | `d3e6624f2188`  |
| 3118   | Layout 1 | `d3e6624f2188`  |
| 3111   | Layout 1 | `d3e6624f2188`  |
| 3103   | Layout 1 | `d3e6624f2188`  |
| 3095   | Layout 1 | `d3e6624f2188`  |
| 3086   | Layout 1 | `d3e6624f2188`  |
| 3072   | Layout 1 | `d3e6624f2188`  |
| 3062   | Layout 1 | `d3e6624f2188`  |
| 3052   | Layout 1 | `d3e6624f2188`  |
| 3045   | Layout 1 | `d3e6624f2188`  |
| 3037   | Layout 1 | `d3e6624f2188`  |
| 3030   | Layout 1 | `d3e6624f2188`  |
| 3021   | Layout 1 | `d3e6624f2188`  |
| 3012   | Layout 1 | `d3e6624f2188`  |
| 3002   | Layout 1 | `d3e6624f2188`  |
| 2995   | Layout 1 | `d3e6624f2188`  |
| 2987   | Layout 1 | `d3e6624f2188`  |
| 2978   | Layout 1 | `d3e6624f2188`  |
| 2970   | Layout 1 | `d3e6624f2188`  |
| 2959   | Layout 1 | `d3e6624f2188`  |
| 2951   | Layout 1 | `d3e6624f2188`  |
| 2942   | Layout 1 | `d3e6624f2188`  |
| 2935   | Layout 1 | `d3e6624f2188`  |
| 2932   | Layout 1 | `d3e6624f2188`  |
| 2923   | Layout 1 | `d3e6624f2188`  |
| 2919   | Layout 1 | `d3e6624f2188`  |
| 2907   | Layout 1 | `d3e6624f2188`  |
| 2900   | Layout 1 | `d3e6624f2188`  |
| 2891   | Layout 1 | `d3e6624f2188`  |
| 2882   | Layout 1 | `d3e6624f2188`  |
| 2872   | Layout 1 | `d3e6624f2188`  |
| 2863   | Layout 1 | `d3e6624f2188`  |
| 2855   | Layout 1 | `d3e6624f2188`  |
| 2849   | Layout 1 | `d3e6624f2188`  |
| 2844   | Layout 1 | `d3e6624f2188`  |
| 2834   | Layout 1 | `d3e6624f2188`  |
| 2825   | Layout 1 | `d3e6624f2188`  |
| 2819   | Layout 1 | `d3e6624f2188`  |
| 2811   | Layout 1 | `d3e6624f2188`  |
| 2803   | Layout 1 | `d3e6624f2188`  |
| 2794   | Layout 1 | `d3e6624f2188`  |
| 2783   | Layout 1 | `d3e6624f2188`  |
| 2774   | Layout 1 | `d3e6624f2188`  |
| 2765   | Layout 1 | `d3e6624f2188`  |
| 2756   | Layout 1 | `d3e6624f2188`  |
| 2750   | Layout 1 | `d3e6624f2188`  |
| 2743   | Layout 1 | `d3e6624f2188`  |
| 2736   | Layout 1 | `d3e6624f2188`  |
| 2726   | Layout 1 | `d3e6624f2188`  |
| 2717   | Layout 1 | `d3e6624f2188`  |
| 2709   | Layout 1 | `d3e6624f2188`  |
| 2703   | Layout 1 | `d3e6624f2188`  |
| 2695   | Layout 1 | `d3e6624f2188`  |
| 2684   | Layout 1 | `d3e6624f2188`  |
| 2672   | Layout 1 | `d3e6624f2188`  |
| 2665   | Layout 1 | `d3e6624f2188`  |
| 2657   | Layout 1 | `d3e6624f2188`  |
| 2649   | Layout 1 | `d3e6624f2188`  |
| 2644   | Layout 1 | `d3e6624f2188`  |
| 2637   | Layout 1 | `d3e6624f2188`  |
| 2629   | Layout 1 | `d3e6624f2188`  |
| 2619   | Layout 1 | `d3e6624f2188`  |
| 2612   | Layout 1 | `d3e6624f2188`  |
| 2606   | Layout 1 | `d3e6624f2188`  |
| 2602   | Layout 1 | `d3e6624f2188`  |
| 2601   | Layout 1 | `d3e6624f2188`  |
| 2592   | Layout 1 | `d3e6624f2188`  |
| 2583   | Layout 1 | `d3e6624f2188`  |
| 2575   | Layout 1 | `d3e6624f2188`  |
| 2567   | Layout 1 | `d3e6624f2188`  |
| 2560   | Layout 1 | `d3e6624f2188`  |
| 2553   | Layout 1 | `d3e6624f2188`  |
| 2545   | Layout 1 | `d3e6624f2188`  |
| 2538   | No file  | `d3e6624f2188`  |
| 2529   | No file  | `d3e6624f2188`  |
| 2519   | No file  | `d3e6624f2188`  |
| 2513   | No file  | `d3e6624f2188`  |
| 2510   | No file  | `d3e6624f2188`  |
| 2507   | No file  | `d3e6624f2188`  |
| 2503   | No file  | `d3e6624f2188`  |
| 2498   | No file  | `d3e6624f2188`  |
| 2492   | No file  | `d3e6624f2188`  |
| 2487   | No file  | `d3e6624f2188`  |
| 2480   | No file  | `d3e6624f2188`  |
| 2474   | No file  | `d3e6624f2188`  |
| 2468   | No file  | `d3e6624f2188`  |
| 2460   | No file  | `d3e6624f2188`  |
| 2453   | No file  | `d3e6624f2188`  |
| 2444   | No file  | `d3e6624f2188`  |
| 2438   | No file  | `d3e6624f2188`  |
| 2434   | No file  | `d3e6624f2188`  |
| 2429   | No file  | `d3e6624f2188`  |
| 2421   | No file  | `d3e6624f2188`  |
| 2414   | No file  | `d3e6624f2188`  |
| 2407   | No file  | `d3e6624f2188`  |
| 2401   | No file  | `d3e6624f2188`  |
| 2397   | No file  | `d3e6624f2188`  |
| 2393   | No file  | `d3e6624f2188`  |
| 2384   | No file  | `d3e6624f2188`  |
| 2378   | No file  | `d3e6624f2188`  |
| 2372   | No file  | `d3e6624f2188`  |
| 2358   | No file  | `d3e6624f2188`  |
| 2352   | No file  | `d3e6624f2188`  |
| 2347   | No file  | `d3e6624f2188`  |
| 2343   | No file  | `d3e6624f2188`  |
| 2335   | No file  | `d3e6624f2188`  |
| 2327   | No file  | `d3e6624f2188`  |
| 2324   | No file  | `d3e6624f2188`  |
| 2319   | No file  | `d3e6624f2188`  |
| 2313   | No file  | `d3e6624f2188`  |
| 2308   | No file  | `d3e6624f2188`  |
| 2302   | No file  | `d3e6624f2188`  |
| 2295   | No file  | `d3e6624f2188`  |
| 2290   | No file  | `d3e6624f2188`  |
| 2284   | No file  | `d3e6624f2188`  |
| 2276   | No file  | `d3e6624f2188`  |
| 2269   | No file  | `d3e6624f2188`  |
| 2259   | No file  | `d3e6624f2188`  |
| 2250   | No file  | `d3e6624f2188`  |
| 2243   | No file  | `d3e6624f2188`  |
| 2235   | No file  | `d3e6624f2188`  |
| 2229   | No file  | `d3e6624f2188`  |
| 2224   | No file  | `d3e6624f2188`  |
| 2218   | No file  | `d3e6624f2188`  |
| 2215   | No file  | `d3e6624f2188`  |
| 2207   | No file  | `d3e6624f2188`  |
| 2203   | No file  | `d3e6624f2188`  |
| 2196   | No file  | `d3e6624f2188`  |
| 2192   | No file  | `d3e6624f2188`  |
| 2189   | No file  | `d3e6624f2188`  |
| 2183   | No file  | `d3e6624f2188`  |
| 2179   | No file  | `d3e6624f2188`  |
| 2171   | No file  | `d3e6624f2188`  |
| 2163   | No file  | `d3e6624f2188`  |
| 2156   | No file  | `d3e6624f2188`  |
| 2151   | No file  | `d3e6624f2188`  |
| 2147   | No file  | `d3e6624f2188`  |
| 2142   | No file  | `d3e6624f2188`  |
| 2138   | No file  | `d3e6624f2188`  |
| 2134   | No file  | `d3e6624f2188`  |
| 2130   | No file  | `d3e6624f2188`  |
| 2122   | No file  | `d3e6624f2188`  |
| 2107   | No file  | `d3e6624f2188`  |
| 2098   | No file  | `d3e6624f2188`  |
| 2089   | No file  | `d3e6624f2188`  |
| 2081   | No file  | `d3e6624f2188`  |
| 2073   | No file  | `d3e6624f2188`  |
| 2067   | No file  | `d3e6624f2188`  |
| 2063   | No file  | `d3e6624f2188`  |
| 2059   | No file  | `d3e6624f2188`  |
| 2052   | No file  | `d3e6624f2188`  |
| 2044   | No file  | `d3e6624f2188`  |
| 2039   | No file  | `d3e6624f2188`  |
| 2032   | No file  | `d3e6624f2188`  |
| 2025   | No file  | `d3e6624f2188`  |
| 2011   | No file  | `d3e6624f2188`  |
| 2005   | No file  | `d3e6624f2188`  |
| 2000   | No file  | `d3e6624f2188`  |
| 1996   | No file  | `d3e6624f2188`  |
| 1991   | No file  | `d3e6624f2188`  |
| 1985   | No file  | `d3e6624f2188`  |
| 1980   | No file  | `d3e6624f2188`  |
| 1969   | No file  | `d3e6624f2188`  |
| 1964   | No file  | `d3e6624f2188`  |
| 1958   | No file  | `d3e6624f2188`  |
| 1950   | No file  | `d3e6624f2188`  |
| 1945   | No file  | `d3e6624f2188`  |
| 1937   | No file  | `d3e6624f2188`  |
| 1933   | No file  | `d3e6624f2188`  |
| 1927   | No file  | `d3e6624f2188`  |
| 1921   | No file  | `d3e6624f2188`  |
| 1914   | No file  | `d3e6624f2188`  |
| 1908   | No file  | `d3e6624f2188`  |
| 1897   | No file  | `d3e6624f2188`  |
| 1892   | No file  | `d3e6624f2188`  |
| 1886   | No file  | `d3e6624f2188`  |
| 1881   | No file  | `d3e6624f2188`  |
| 1871   | No file  | `d3e6624f2188`  |
| 1866   | No file  | `d3e6624f2188`  |
| 1862   | No file  | `d3e6624f2188`  |
| 1854   | No file  | `d3e6624f2188`  |
| 1846   | No file  | `d3e6624f2188`  |
| 1838   | No file  | `d3e6624f2188`  |
| 1832   | No file  | `d3e6624f2188`  |
| 1826   | No file  | `d3e6624f2188`  |
| 1822   | No file  | `d3e6624f2188`  |
| 1818   | No file  | `d3e6624f2188`  |
| 1804   | No file  | `d3e6624f2188`  |
| 1794   | No file  | `d3e6624f2188`  |
| 1790   | No file  | `d3e6624f2188`  |
| 1784   | No file  | `d3e6624f2188`  |
| 1774   | No file  | `d3e6624f2188`  |
| 1771   | No file  | `d3e6624f2188`  |
| 1762   | No file  | `d3e6624f2188`  |
| 1759   | No file  | `d3e6624f2188`  |
| 1754   | No file  | `d3e6624f2188`  |
| 1749   | No file  | `d3e6624f2188`  |
| 1743   | No file  | `d3e6624f2188`  |
| 1737   | No file  | `d3e6624f2188`  |
| 1731   | No file  | `d3e6624f2188`  |
| 1725   | No file  | `d3e6624f2188`  |
| 1717   | No file  | `d3e6624f2188`  |
| 1710   | No file  | `d3e6624f2188`  |
| 1704   | No file  | `d3e6624f2188`  |
| 1698   | No file  | `d3e6624f2188`  |
| 1690   | No file  | `d3e6624f2188`  |
| 1685   | No file  | `d3e6624f2188`  |
| 1680   | No file  | `d3e6624f2188`  |
| 1674   | No file  | `d3e6624f2188`  |
| 1668   | No file  | `d3e6624f2188`  |
| 1659   | No file  | `d3e6624f2188`  |
| 1649   | No file  | `d3e6624f2188`  |
| 1642   | No file  | `d3e6624f2188`  |
| 1636   | No file  | `d3e6624f2188`  |
| 1628   | No file  | `d3e6624f2188`  |
| 1622   | No file  | `d3e6624f2188`  |
| 1614   | No file  | `d3e6624f2188`  |
| 1608   | No file  | `d3e6624f2188`  |
| 1602   | No file  | `d3e6624f2188`  |
| 1598   | No file  | `d3e6624f2188`  |
| 1594   | No file  | `d3e6624f2188`  |
| 1590   | No file  | `d3e6624f2188`  |
| 1587   | No file  | `d3e6624f2188`  |
| 1584   | No file  | `d3e6624f2188`  |
| 1579   | No file  | `d3e6624f2188`  |
| 1572   | No file  | `d3e6624f2188`  |
| 1565   | No file  | `d3e6624f2188`  |
| 1559   | No file  | `d3e6624f2188`  |
| 1554   | No file  | `d3e6624f2188`  |
| 1547   | No file  | `d3e6624f2188`  |
| 1537   | No file  | `d3e6624f2188`  |
| 1529   | No file  | `d3e6624f2188`  |
| 1524   | No file  | `d3e6624f2188`  |
| 1519   | No file  | `d3e6624f2188`  |
| 1509   | No file  | `d3e6624f2188`  |
| 1506   | No file  | `d3e6624f2188`  |
| 1504   | No file  | `d3e6624f2188`  |
| 1500   | No file  | `d3e6624f2188`  |
| 1493   | No file  | `d3e6624f2188`  |
| 1489   | No file  | `d3e6624f2188`  |
| 1485   | No file  | `d3e6624f2188`  |
| 1481   | No file  | `d3e6624f2188`  |
| 1474   | No file  | `d3e6624f2188`  |
| 1466   | No file  | `d3e6624f2188`  |
| 1462   | No file  | `d3e6624f2188`  |
| 1459   | No file  | `d3e6624f2188`  |
| 1453   | No file  | `d3e6624f2188`  |
| 1450   | No file  | `d3e6624f2188`  |
| 1445   | No file  | `d3e6624f2188`  |
| 1439   | No file  | `d3e6624f2188`  |
| 1433   | No file  | `d3e6624f2188`  |
| 1430   | No file  | `d3e6624f2188`  |
| 1426   | No file  | `d3e6624f2188`  |
| 1421   | No file  | `d3e6624f2188`  |
| 1417   | No file  | `d3e6624f2188`  |
| 1416   | No file  | `d3e6624f2188`  |
| 1409   | No file  | `d3e6624f2188`  |
| 1405   | No file  | `d3e6624f2188`  |
| 1401   | No file  | `d3e6624f2188`  |
| 1396   | No file  | `d3e6624f2188`  |
| 1391   | No file  | `d3e6624f2188`  |
| 1390   | No file  | `d3e6624f2188`  |
| 1386   | No file  | `d3e6624f2188`  |
| 1381   | No file  | `d3e6624f2188`  |
| 1379   | No file  | `d3e6624f2188`  |
| 1372   | No file  | `d3e6624f2188`  |
| 1366   | No file  | `d3e6624f2188`  |
| 1364   | No file  | `d3e6624f2188`  |
| 1363   | No file  | `d3e6624f2188`  |
| 1360   | No file  | `d3e6624f2188`  |
| 1358   | No file  | `d3e6624f2188`  |
| 1355   | No file  | `d3e6624f2188`  |
| 1351   | No file  | `d3e6624f2188`  |
| 1348   | No file  | `d3e6624f2188`  |
| 1346   | No file  | `d3e6624f2188`  |
| 1341   | No file  | `d3e6624f2188`  |
| 1340   | No file  | `d3e6624f2188`  |
| 1338   | No file  | `d3e6624f2188`  |
| 1335   | No file  | `d3e6624f2188`  |
| 1333   | No file  | `d3e6624f2188`  |
| 1329   | No file  | `d3e6624f2188`  |
| 1327   | No file  | `d3e6624f2188`  |
| 1324   | No file  | `d3e6624f2188`  |
| 1321   | No file  | `d3e6624f2188`  |
| 1319   | No file  | `d3e6624f2188`  |
| 1318   | No file  | `d3e6624f2188`  |
| 1316   | No file  | `d3e6624f2188`  |
| 1313   | No file  | `d3e6624f2188`  |
| 1311   | No file  | `d3e6624f2188`  |
| 1309   | No file  | `d3e6624f2188`  |
| 1304   | No file  | `d3e6624f2188`  |
| 1292   | No file  | `d3e6624f2188`  |
| 1286   | No file  | `d3e6624f2188`  |
| 1280   | No file  | `d3e6624f2188`  |
| 1276   | No file  | `d3e6624f2188`  |
| 1267   | No file  | `d3e6624f2188`  |
| 1261   | No file  | `d3e6624f2188`  |
| 1256   | No file  | `d3e6624f2188`  |
| 1250   | No file  | `d3e6624f2188`  |
| 1246   | No file  | `d3e6624f2188`  |
| 1239   | No file  | `d3e6624f2188`  |
| 1230   | No file  | `d3e6624f2188`  |
| 1226   | No file  | `d3e6624f2188`  |
| 1220   | No file  | `d3e6624f2188`  |
| 1217   | No file  | `d3e6624f2188`  |
| 1211   | No file  | `d3e6624f2188`  |
| 1210   | No file  | `d3e6624f2188`  |
| 1208   | No file  | `d3e6624f2188`  |
| 1203   | No file  | `d3e6624f2188`  |
| 1197   | No file  | `d3e6624f2188`  |
| 1194   | No file  | `d3e6624f2188`  |
| 1192   | No file  | `d3e6624f2188`  |
| 1187   | No file  | `d3e6624f2188`  |
| 1183   | No file  | `d3e6624f2188`  |
| 1177   | No file  | `d3e6624f2188`  |
| 1173   | No file  | `d3e6624f2188`  |
| 1167   | No file  | `d3e6624f2188`  |
| 1164   | No file  | `d3e6624f2188`  |
| 1156   | No file  | `d3e6624f2188`  |
| 1149   | No file  | `d3e6624f2188`  |
| 1144   | No file  | `d3e6624f2188`  |
| 1137   | No file  | `d3e6624f2188`  |
| 1132   | No file  | `d3e6624f2188`  |
| 1127   | No file  | `d3e6624f2188`  |
| 1122   | No file  | `d3e6624f2188`  |
| 1118   | No file  | `d3e6624f2188`  |
| 1114   | No file  | `d3e6624f2188`  |
| 1109   | No file  | `d3e6624f2188`  |
| 1102   | No file  | `d3e6624f2188`  |
| 1096   | No file  | `d3e6624f2188`  |
| 1088   | No file  | `d3e6624f2188`  |
| 1081   | No file  | `d3e6624f2188`  |
| 1076   | No file  | `d3e6624f2188`  |
| 1069   | No file  | `d3e6624f2188`  |
| 1064   | No file  | `d3e6624f2188`  |
| 1058   | No file  | `d3e6624f2188`  |
| 1051   | No file  | `d3e6624f2188`  |
| 1044   | No file  | `d3e6624f2188`  |
| 1036   | No file  | `d3e6624f2188`  |
| 1026   | No file  | `d3e6624f2188`  |
| 1016   | No file  | `d3e6624f2188`  |
| 1009   | No file  | `d3e6624f2188`  |
| 1005   | No file  | `d3e6624f2188`  |
| 1000   | No file  | `d3e6624f2188`  |
| 998    | No file  | `d3e6624f2188`  |
| 990    | No file  | `d3e6624f2188`  |
| 979    | No file  | `d3e6624f2188`  |
| 972    | No file  | `d3e6624f2188`  |
| 963    | No file  | `d3e6624f2188`  |
| 955    | No file  | `d3e6624f2188`  |
| 946    | No file  | `d3e6624f2188`  |
| 938    | No file  | `d3e6624f2188`  |
| 927    | No file  | `d3e6624f2188`  |
| 911    | No file  | `d3e6624f2188`  |
| 904    | No file  | `d3e6624f2188`  |
| 899    | No file  | `d3e6624f2188`  |
| 894    | No file  | `d3e6624f2188`  |
| 885    | No file  | `d3e6624f2188`  |
| 879    | No file  | `d3e6624f2188`  |
| 872    | No file  | `d3e6624f2188`  |
| 864    | No file  | `d3e6624f2188`  |
| 855    | No file  | `d3e6624f2188`  |
| 853    | No file  | `d3e6624f2188`  |
| 845    | No file  | `d3e6624f2188`  |
| 837    | No file  | `d3e6624f2188`  |
| 829    | No file  | `d3e6624f2188`  |
| 822    | No file  | `d3e6624f2188`  |
| 814    | No file  | `d3e6624f2188`  |
| 805    | No file  | `d3e6624f2188`  |
| 794    | No file  | `d3e6624f2188`  |
| 787    | No file  | `d3e6624f2188`  |
| 780    | No file  | `d3e6624f2188`  |
| 771    | No file  | `d3e6624f2188`  |
| 760    | No file  | `d3e6624f2188`  |
| 748    | No file  | `d3e6624f2188`  |
| 741    | No file  | `d3e6624f2188`  |
| 736    | No file  | `d3e6624f2188`  |
| 731    | No file  | `d3e6624f2188`  |
| 723    | No file  | `d3e6624f2188`  |
| 711    | No file  | `d3e6624f2188`  |
| 707    | No file  | `d3e6624f2188`  |
| 697    | No file  | `d3e6624f2188`  |
| 689    | No file  | `d3e6624f2188`  |
| 683    | No file  | `d3e6624f2188`  |
| 678    | No file  | `d3e6624f2188`  |
| 670    | No file  | `d3e6624f2188`  |
| 661    | No file  | `d3e6624f2188`  |
| 656    | No file  | `d3e6624f2188`  |
| 652    | No file  | `d3e6624f2188`  |
| 643    | No file  | `d3e6624f2188`  |
| 637    | No file  | `d3e6624f2188`  |
| 630    | No file  | `d3e6624f2188`  |
| 627    | No file  | `d3e6624f2188`  |
| 621    | No file  | `d3e6624f2188`  |
| 617    | No file  | `d3e6624f2188`  |
| 615    | No file  | `d3e6624f2188`  |
| 606    | No file  | `d3e6624f2188`  |
| 599    | No file  | `d3e6624f2188`  |
| 592    | No file  | `d3e6624f2188`  |
| 586    | No file  | `d3e6624f2188`  |
| 577    | No file  | `d3e6624f2188`  |
| 569    | No file  | `d3e6624f2188`  |
| 561    | No file  | `d3e6624f2188`  |
| 554    | No file  | `d3e6624f2188`  |
| 542    | No file  | `d3e6624f2188`  |
| 532    | No file  | `d3e6624f2188`  |
| 531    | No file  | `d3e6624f2188`  |
| 526    | No file  | `d3e6624f2188`  |
| 521    | No file  | `d3e6624f2188`  |
| 517    | No file  | `d3e6624f2188`  |
| 510    | No file  | `d3e6624f2188`  |
| 508    | No file  | `d3e6624f2188`  |
| 504    | No file  | `d3e6624f2188`  |
| 497    | No file  | `d3e6624f2188`  |
| 491    | No file  | `d3e6624f2188`  |
| 485    | No file  | `d3e6624f2188`  |
| 478    | No file  | `d3e6624f2188`  |
| 472    | No file  | `d3e6624f2188`  |
| 466    | No file  | `d3e6624f2188`  |
| 457    | No file  | `d3e6624f2188`  |
| 452    | No file  | `d3e6624f2188`  |
| 449    | No file  | `d3e6624f2188`  |
| 435    | No file  | `d3e6624f2188`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                            |
| --------------------- | -------- | ------------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6     |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

| Offset  | Type | Field             | Notes                                                                        |
| ------- | ---- | ----------------- | ---------------------------------------------------------------------------- |
| `+0x00` | u32  | character_key     | `characterstatic.dbss` key; the handler shows its LOC type 6 name            |
| `+0x04` | u32  | image_ref         | String table index of the sanctum image (`UI_Artwork/ElfWar_Kama_N1.dds`)    |
| `+0x08` | u32  | tooltip_image_ref | String table index of the tooltip image (`UI_Artwork/ElfWar_Kama_Neutral_Tooltip.dds`) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                    |
| ------- | ------------------ | ------------ | -------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `40` on client 3474                   |
| `+0x04` | pstr[string_count] | strings      | Wide `.dds` paths, each stored once in first-use order   |

## Layout 1

`character_key` is a u16.

### Row (10 bytes)

| Offset  | Type | Field             | Notes                                                                        |
| ------- | ---- | ----------------- | ---------------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | image_ref | |
| `+0x06` | u32  | tooltip_image_ref | |

## Images

Client 3474. A character shares the sanctum image of the sanctum it
guards, so `image_ref` names the sanctum and `tooltip_image_ref` the
character:

| Characters                                   | `image_path`                           | `tooltip_image_path`                                          |
| -------------------------------------------- | -------------------------------------- | ------------------------------------------------------------- |
| Faded Relic `21811` to `21820`               | `ElfWar_Kama_N1` to `N10`              | `ElfWar_Kama_Neutral_Tooltip`                                 |
| Faded Relic `21821` to `21830`               | `ElfWar_Odyl_S1` to `S10`              | `ElfWar_Odyl_Neutral_Tooltip`                                 |
| Kamasylvia guardians `21831` to `21850`      | the image of the sanctum they guard    | `ElfWar_Kama_Boss_Urugon_Tooltip`, `ElfWar_Kama_Fadus_Bow_Tooltip` and others |
| O'dyllita guardians `21851` to `21870`       | the image of the sanctum they guard    | `ElfWar_Odyl_Salun_Wolf_Tooltip`, `ElfWar_Odyl_Khalk_Tooltip` and others |
| Mysterious Statue `21699`, `21700`           | `IC_00749`                             | `IC_00749_Tooltip`                                            |

All paths start with `UI_Artwork/` and end in `.dds`.

## Field Names

The Rose War is newer than client 1784, so no sheet of the version 1784
server datasheets covers it. Every key resolves to a LOC type 6 character
name, and every key is a character of the monster table. The two index
fields are named by the strings they point to: the second one's paths all
end in `_Tooltip.dds`.

## Notes

- The file is 3,724 bytes on clients 3002, 3251 and 3474. Client 3002
  has the same characters and paths, but three O'dyllita guardians sit on
  other sanctum images: Ulutuka (`21862`) on `S6` in place of `S5`, Turo
  Berserker (`21866`) on `S7` in place of `S6`, and Ahib Salun Wolf
  Spearmaiden (`21869`) on `S5` in place of `S7`. The file is not in the
  archives of client 1784.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews this
  file with the shared layout table in `_bss/pabr_values/rosewar_tables.py`,
  with both paths as text.
