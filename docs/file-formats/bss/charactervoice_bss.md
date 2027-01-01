# `charactervoice.bss` Format

## Purpose

The voices a player character can pick in character customization: per
character key, one list of voice names for each of two appearance types
and a voice count for each. The names (`PC_VCE_1Warrior_1`,
`PC_VCE_MN_T01_JP_Warrior_1`) sit in the PABR string table and the rows
point at them by index. On client 3482 the file holds 76 characters and 64
voice names (45 and 55 on client 1784); only Wizard (`29`) and `39859`
fill the second list.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes  | Records                | Row bytes                |
| ------ | -------------- | -------------------- | ------ | ---------------------- | ------------------------ |
| 3      | 3561 and later | `charactervoice.bss` | 4,953  | 76 Row, 152 Voice List | 4 to 60, 16 on average   |
| 2      | 805 to 3537    | `charactervoice.bss` | 4,801  | 152 Voice List, 76 Row | 4 to 60, 16 on average   |
| 1      | 435 to 794     | `charactervoice.bss` | 10,952 | 36 Voice List, 18 Row  | 4 to 604, 299 on average |

| Layout | File                 | Known             | Unknown    |
| ------ | -------------------- | ----------------- | ---------- |
| 3      | `charactervoice.bss` | 4,953 B (100.0%)  | 0 B (0.0%) |
| 2      | `charactervoice.bss` | 4,801 B (100.0%)  | 0 B (0.0%) |
| 1      | `charactervoice.bss` | 10,952 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `d025264c52a3`  |
| 3561   | Layout 3 | `d025264c52a3`  |
| 3537   | Layout 2 | `d025264c52a3`  |
| 3483   | Layout 2 | `d025264c52a3`  |
| 3482   | Layout 2 | `d025264c52a3`  |
| 3474   | Layout 2 | `d025264c52a3`  |
| 3473   | Layout 2 | `d025264c52a3`  |
| 3464   | Layout 2 | `d025264c52a3`  |
| 3458   | Layout 2 | `d025264c52a3`  |
| 3454   | Layout 2 | `d025264c52a3`  |
| 3444   | Layout 2 | `d025264c52a3`  |
| 3435   | Layout 2 | `d025264c52a3`  |
| 3426   | Layout 2 | `d025264c52a3`  |
| 3418   | Layout 2 | `d025264c52a3`  |
| 3412   | Layout 2 | `d025264c52a3`  |
| 3402   | Layout 2 | `d025264c52a3`  |
| 3396   | Layout 2 | `d025264c52a3`  |
| 3387   | Layout 2 | `d025264c52a3`  |
| 3381   | Layout 2 | `d025264c52a3`  |
| 3373   | Layout 2 | `d025264c52a3`  |
| 3364   | Layout 2 | `d025264c52a3`  |
| 3356   | Layout 2 | `d025264c52a3`  |
| 3349   | Layout 2 | `d025264c52a3`  |
| 3342   | Layout 2 | `d025264c52a3`  |
| 3335   | Layout 2 | `d025264c52a3`  |
| 3326   | Layout 2 | `d025264c52a3`  |
| 3321   | Layout 2 | `d025264c52a3`  |
| 3314   | Layout 2 | `d025264c52a3`  |
| 3303   | Layout 2 | `d025264c52a3`  |
| 3302   | Layout 2 | `d025264c52a3`  |
| 3293   | Layout 2 | `d025264c52a3`  |
| 3283   | Layout 2 | `d025264c52a3`  |
| 3275   | Layout 2 | `d025264c52a3`  |
| 3267   | Layout 2 | `d025264c52a3`  |
| 3258   | Layout 2 | `d025264c52a3`  |
| 3251   | Layout 2 | `d025264c52a3`  |
| 3242   | Layout 2 | `d025264c52a3`  |
| 3235   | Layout 2 | `d025264c52a3`  |
| 3229   | Layout 2 | `d025264c52a3`  |
| 3212   | Layout 2 | `d025264c52a3`  |
| 3203   | Layout 2 | `d025264c52a3`  |
| 3193   | Layout 2 | `d025264c52a3`  |
| 3186   | Layout 2 | `d025264c52a3`  |
| 3177   | Layout 2 | `d025264c52a3`  |
| 3169   | Layout 2 | `d025264c52a3`  |
| 3158   | Layout 2 | `d025264c52a3`  |
| 3151   | Layout 2 | `d025264c52a3`  |
| 3144   | Layout 2 | `d025264c52a3`  |
| 3133   | Layout 2 | `d025264c52a3`  |
| 3125   | Layout 2 | `d025264c52a3`  |
| 3118   | Layout 2 | `d025264c52a3`  |
| 3111   | Layout 2 | `d025264c52a3`  |
| 3103   | Layout 2 | `d025264c52a3`  |
| 3095   | Layout 2 | `d025264c52a3`  |
| 3086   | Layout 2 | `d025264c52a3`  |
| 3072   | Layout 2 | `d025264c52a3`  |
| 3062   | Layout 2 | `d025264c52a3`  |
| 3052   | Layout 2 | `d025264c52a3`  |
| 3045   | Layout 2 | `d025264c52a3`  |
| 3037   | Layout 2 | `d025264c52a3`  |
| 3030   | Layout 2 | `d025264c52a3`  |
| 3021   | Layout 2 | `d025264c52a3`  |
| 3012   | Layout 2 | `d025264c52a3`  |
| 3002   | Layout 2 | `d025264c52a3`  |
| 2995   | Layout 2 | `d025264c52a3`  |
| 2987   | Layout 2 | `d025264c52a3`  |
| 2978   | Layout 2 | `d025264c52a3`  |
| 2970   | Layout 2 | `d025264c52a3`  |
| 2959   | Layout 2 | `d025264c52a3`  |
| 2951   | Layout 2 | `d025264c52a3`  |
| 2942   | Layout 2 | `d025264c52a3`  |
| 2935   | Layout 2 | `d025264c52a3`  |
| 2932   | Layout 2 | `d025264c52a3`  |
| 2923   | Layout 2 | `d025264c52a3`  |
| 2919   | Layout 2 | `d025264c52a3`  |
| 2907   | Layout 2 | `d025264c52a3`  |
| 2900   | Layout 2 | `d025264c52a3`  |
| 2891   | Layout 2 | `d025264c52a3`  |
| 2882   | Layout 2 | `d025264c52a3`  |
| 2872   | Layout 2 | `d025264c52a3`  |
| 2863   | Layout 2 | `d025264c52a3`  |
| 2855   | Layout 2 | `d025264c52a3`  |
| 2849   | Layout 2 | `d025264c52a3`  |
| 2844   | Layout 2 | `d025264c52a3`  |
| 2834   | Layout 2 | `d025264c52a3`  |
| 2825   | Layout 2 | `d025264c52a3`  |
| 2819   | Layout 2 | `d025264c52a3`  |
| 2811   | Layout 2 | `d025264c52a3`  |
| 2803   | Layout 2 | `d025264c52a3`  |
| 2794   | Layout 2 | `d025264c52a3`  |
| 2783   | Layout 2 | `d025264c52a3`  |
| 2774   | Layout 2 | `d025264c52a3`  |
| 2765   | Layout 2 | `d025264c52a3`  |
| 2756   | Layout 2 | `d025264c52a3`  |
| 2750   | Layout 2 | `d025264c52a3`  |
| 2743   | Layout 2 | `d025264c52a3`  |
| 2736   | Layout 2 | `d025264c52a3`  |
| 2726   | Layout 2 | `d025264c52a3`  |
| 2717   | Layout 2 | `d025264c52a3`  |
| 2709   | Layout 2 | `d025264c52a3`  |
| 2703   | Layout 2 | `d025264c52a3`  |
| 2695   | Layout 2 | `d025264c52a3`  |
| 2684   | Layout 2 | `d025264c52a3`  |
| 2672   | Layout 2 | `d025264c52a3`  |
| 2665   | Layout 2 | `d025264c52a3`  |
| 2657   | Layout 2 | `d025264c52a3`  |
| 2649   | Layout 2 | `d025264c52a3`  |
| 2644   | Layout 2 | `d025264c52a3`  |
| 2637   | Layout 2 | `d025264c52a3`  |
| 2629   | Layout 2 | `d025264c52a3`  |
| 2619   | Layout 2 | `d025264c52a3`  |
| 2612   | Layout 2 | `d025264c52a3`  |
| 2606   | Layout 2 | `d025264c52a3`  |
| 2602   | Layout 2 | `d025264c52a3`  |
| 2601   | Layout 2 | `d025264c52a3`  |
| 2592   | Layout 2 | `d025264c52a3`  |
| 2583   | Layout 2 | `d025264c52a3`  |
| 2575   | Layout 2 | `d025264c52a3`  |
| 2567   | Layout 2 | `d025264c52a3`  |
| 2560   | Layout 2 | `d025264c52a3`  |
| 2553   | Layout 2 | `d025264c52a3`  |
| 2545   | Layout 2 | `d025264c52a3`  |
| 2538   | Layout 2 | `d025264c52a3`  |
| 2529   | Layout 2 | `d025264c52a3`  |
| 2519   | Layout 2 | `d025264c52a3`  |
| 2513   | Layout 2 | `d025264c52a3`  |
| 2510   | Layout 2 | `d025264c52a3`  |
| 2507   | Layout 2 | `d025264c52a3`  |
| 2503   | Layout 2 | `d025264c52a3`  |
| 2498   | Layout 2 | `d025264c52a3`  |
| 2492   | Layout 2 | `d025264c52a3`  |
| 2487   | Layout 2 | `d025264c52a3`  |
| 2480   | Layout 2 | `d025264c52a3`  |
| 2474   | Layout 2 | `d025264c52a3`  |
| 2468   | Layout 2 | `d025264c52a3`  |
| 2460   | Layout 2 | `d025264c52a3`  |
| 2453   | Layout 2 | `d025264c52a3`  |
| 2444   | Layout 2 | `d025264c52a3`  |
| 2438   | Layout 2 | `d025264c52a3`  |
| 2434   | Layout 2 | `d025264c52a3`  |
| 2429   | Layout 2 | `d025264c52a3`  |
| 2421   | Layout 2 | `d025264c52a3`  |
| 2414   | Layout 2 | `d025264c52a3`  |
| 2407   | Layout 2 | `d025264c52a3`  |
| 2401   | Layout 2 | `d025264c52a3`  |
| 2397   | Layout 2 | `d025264c52a3`  |
| 2393   | Layout 2 | `d025264c52a3`  |
| 2384   | Layout 2 | `d025264c52a3`  |
| 2378   | Layout 2 | `d025264c52a3`  |
| 2372   | Layout 2 | `d025264c52a3`  |
| 2358   | Layout 2 | `d025264c52a3`  |
| 2352   | Layout 2 | `d025264c52a3`  |
| 2347   | Layout 2 | `d025264c52a3`  |
| 2343   | Layout 2 | `d025264c52a3`  |
| 2335   | Layout 2 | `d025264c52a3`  |
| 2327   | Layout 2 | `d025264c52a3`  |
| 2324   | Layout 2 | `d025264c52a3`  |
| 2319   | Layout 2 | `d025264c52a3`  |
| 2313   | Layout 2 | `d025264c52a3`  |
| 2308   | Layout 2 | `d025264c52a3`  |
| 2302   | Layout 2 | `d025264c52a3`  |
| 2295   | Layout 2 | `d025264c52a3`  |
| 2290   | Layout 2 | `d025264c52a3`  |
| 2284   | Layout 2 | `d025264c52a3`  |
| 2276   | Layout 2 | `d025264c52a3`  |
| 2269   | Layout 2 | `d025264c52a3`  |
| 2259   | Layout 2 | `d025264c52a3`  |
| 2250   | Layout 2 | `d025264c52a3`  |
| 2243   | Layout 2 | `d025264c52a3`  |
| 2235   | Layout 2 | `d025264c52a3`  |
| 2229   | Layout 2 | `d025264c52a3`  |
| 2224   | Layout 2 | `d025264c52a3`  |
| 2218   | Layout 2 | `d025264c52a3`  |
| 2215   | Layout 2 | `d025264c52a3`  |
| 2207   | Layout 2 | `d025264c52a3`  |
| 2203   | Layout 2 | `d025264c52a3`  |
| 2196   | Layout 2 | `d025264c52a3`  |
| 2192   | Layout 2 | `d025264c52a3`  |
| 2189   | Layout 2 | `d025264c52a3`  |
| 2183   | Layout 2 | `d025264c52a3`  |
| 2179   | Layout 2 | `d025264c52a3`  |
| 2171   | Layout 2 | `d025264c52a3`  |
| 2163   | Layout 2 | `d025264c52a3`  |
| 2156   | Layout 2 | `d025264c52a3`  |
| 2151   | Layout 2 | `d025264c52a3`  |
| 2147   | Layout 2 | `d025264c52a3`  |
| 2142   | Layout 2 | `d025264c52a3`  |
| 2138   | Layout 2 | `d025264c52a3`  |
| 2134   | Layout 2 | `d025264c52a3`  |
| 2130   | Layout 2 | `d025264c52a3`  |
| 2122   | Layout 2 | `d025264c52a3`  |
| 2107   | Layout 2 | `d025264c52a3`  |
| 2098   | Layout 2 | `d025264c52a3`  |
| 2089   | Layout 2 | `d025264c52a3`  |
| 2081   | Layout 2 | `d025264c52a3`  |
| 2073   | Layout 2 | `d025264c52a3`  |
| 2067   | Layout 2 | `d025264c52a3`  |
| 2063   | Layout 2 | `d025264c52a3`  |
| 2059   | Layout 2 | `d025264c52a3`  |
| 2052   | Layout 2 | `d025264c52a3`  |
| 2044   | Layout 2 | `d025264c52a3`  |
| 2039   | Layout 2 | `d025264c52a3`  |
| 2032   | Layout 2 | `d025264c52a3`  |
| 2025   | Layout 2 | `d025264c52a3`  |
| 2011   | Layout 2 | `d025264c52a3`  |
| 2005   | Layout 2 | `d025264c52a3`  |
| 2000   | Layout 2 | `d025264c52a3`  |
| 1996   | Layout 2 | `d025264c52a3`  |
| 1991   | Layout 2 | `d025264c52a3`  |
| 1985   | Layout 2 | `d025264c52a3`  |
| 1980   | Layout 2 | `d025264c52a3`  |
| 1969   | Layout 2 | `d025264c52a3`  |
| 1964   | Layout 2 | `d025264c52a3`  |
| 1958   | Layout 2 | `d025264c52a3`  |
| 1950   | Layout 2 | `d025264c52a3`  |
| 1945   | Layout 2 | `d025264c52a3`  |
| 1937   | Layout 2 | `d025264c52a3`  |
| 1933   | Layout 2 | `d025264c52a3`  |
| 1927   | Layout 2 | `d025264c52a3`  |
| 1921   | Layout 2 | `d025264c52a3`  |
| 1914   | Layout 2 | `d025264c52a3`  |
| 1908   | Layout 2 | `d025264c52a3`  |
| 1897   | Layout 2 | `d025264c52a3`  |
| 1892   | Layout 2 | `d025264c52a3`  |
| 1886   | Layout 2 | `d025264c52a3`  |
| 1881   | Layout 2 | `d025264c52a3`  |
| 1871   | Layout 2 | `d025264c52a3`  |
| 1866   | Layout 2 | `d025264c52a3`  |
| 1862   | Layout 2 | `d025264c52a3`  |
| 1854   | Layout 2 | `d025264c52a3`  |
| 1846   | Layout 2 | `d025264c52a3`  |
| 1838   | Layout 2 | `d025264c52a3`  |
| 1832   | Layout 2 | `d025264c52a3`  |
| 1826   | Layout 2 | `d025264c52a3`  |
| 1822   | Layout 2 | `d025264c52a3`  |
| 1818   | Layout 2 | `d025264c52a3`  |
| 1804   | Layout 2 | `d025264c52a3`  |
| 1794   | Layout 2 | `d025264c52a3`  |
| 1790   | Layout 2 | `d025264c52a3`  |
| 1784   | Layout 2 | `d025264c52a3`  |
| 1774   | Layout 2 | `d025264c52a3`  |
| 1771   | Layout 2 | `d025264c52a3`  |
| 1762   | Layout 2 | `d025264c52a3`  |
| 1759   | Layout 2 | `d025264c52a3`  |
| 1754   | Layout 2 | `d025264c52a3`  |
| 1749   | Layout 2 | `d025264c52a3`  |
| 1743   | Layout 2 | `d025264c52a3`  |
| 1737   | Layout 2 | `d025264c52a3`  |
| 1731   | Layout 2 | `d025264c52a3`  |
| 1725   | Layout 2 | `d025264c52a3`  |
| 1717   | Layout 2 | `d025264c52a3`  |
| 1710   | Layout 2 | `d025264c52a3`  |
| 1704   | Layout 2 | `d025264c52a3`  |
| 1698   | Layout 2 | `d025264c52a3`  |
| 1690   | Layout 2 | `d025264c52a3`  |
| 1685   | Layout 2 | `d025264c52a3`  |
| 1680   | Layout 2 | `d025264c52a3`  |
| 1674   | Layout 2 | `d025264c52a3`  |
| 1668   | Layout 2 | `d025264c52a3`  |
| 1659   | Layout 2 | `d025264c52a3`  |
| 1649   | Layout 2 | `d025264c52a3`  |
| 1642   | Layout 2 | `d025264c52a3`  |
| 1636   | Layout 2 | `d025264c52a3`  |
| 1628   | Layout 2 | `d025264c52a3`  |
| 1622   | Layout 2 | `d025264c52a3`  |
| 1614   | Layout 2 | `d025264c52a3`  |
| 1608   | Layout 2 | `d025264c52a3`  |
| 1602   | Layout 2 | `d025264c52a3`  |
| 1598   | Layout 2 | `d025264c52a3`  |
| 1594   | Layout 2 | `d025264c52a3`  |
| 1590   | Layout 2 | `d025264c52a3`  |
| 1587   | Layout 2 | `d025264c52a3`  |
| 1584   | Layout 2 | `d025264c52a3`  |
| 1579   | Layout 2 | `d025264c52a3`  |
| 1572   | Layout 2 | `d025264c52a3`  |
| 1565   | Layout 2 | `d025264c52a3`  |
| 1559   | Layout 2 | `d025264c52a3`  |
| 1554   | Layout 2 | `d025264c52a3`  |
| 1547   | Layout 2 | `d025264c52a3`  |
| 1537   | Layout 2 | `d025264c52a3`  |
| 1529   | Layout 2 | `d025264c52a3`  |
| 1524   | Layout 2 | `d025264c52a3`  |
| 1519   | Layout 2 | `d025264c52a3`  |
| 1509   | Layout 2 | `d025264c52a3`  |
| 1506   | Layout 2 | `d025264c52a3`  |
| 1504   | Layout 2 | `d025264c52a3`  |
| 1500   | Layout 2 | `d025264c52a3`  |
| 1493   | Layout 2 | `d025264c52a3`  |
| 1489   | Layout 2 | `d025264c52a3`  |
| 1485   | Layout 2 | `d025264c52a3`  |
| 1481   | Layout 2 | `d025264c52a3`  |
| 1474   | Layout 2 | `d025264c52a3`  |
| 1466   | Layout 2 | `d025264c52a3`  |
| 1462   | Layout 2 | `d025264c52a3`  |
| 1459   | Layout 2 | `d025264c52a3`  |
| 1453   | Layout 2 | `d025264c52a3`  |
| 1450   | Layout 2 | `d025264c52a3`  |
| 1445   | Layout 2 | `d025264c52a3`  |
| 1439   | Layout 2 | `d025264c52a3`  |
| 1433   | Layout 2 | `d025264c52a3`  |
| 1430   | Layout 2 | `d025264c52a3`  |
| 1426   | Layout 2 | `d025264c52a3`  |
| 1421   | Layout 2 | `d025264c52a3`  |
| 1417   | Layout 2 | `d025264c52a3`  |
| 1416   | Layout 2 | `d025264c52a3`  |
| 1409   | Layout 2 | `d025264c52a3`  |
| 1405   | Layout 2 | `d025264c52a3`  |
| 1401   | Layout 2 | `d025264c52a3`  |
| 1396   | Layout 2 | `d025264c52a3`  |
| 1391   | Layout 2 | `d025264c52a3`  |
| 1390   | Layout 2 | `d025264c52a3`  |
| 1386   | Layout 2 | `d025264c52a3`  |
| 1381   | Layout 2 | `d025264c52a3`  |
| 1379   | Layout 2 | `d025264c52a3`  |
| 1372   | Layout 2 | `d025264c52a3`  |
| 1366   | Layout 2 | `d025264c52a3`  |
| 1364   | Layout 2 | `d025264c52a3`  |
| 1363   | Layout 2 | `d025264c52a3`  |
| 1360   | Layout 2 | `d025264c52a3`  |
| 1358   | Layout 2 | `d025264c52a3`  |
| 1355   | Layout 2 | `d025264c52a3`  |
| 1351   | Layout 2 | `d025264c52a3`  |
| 1348   | Layout 2 | `d025264c52a3`  |
| 1346   | Layout 2 | `d025264c52a3`  |
| 1341   | Layout 2 | `d025264c52a3`  |
| 1340   | Layout 2 | `d025264c52a3`  |
| 1338   | Layout 2 | `d025264c52a3`  |
| 1335   | Layout 2 | `d025264c52a3`  |
| 1333   | Layout 2 | `d025264c52a3`  |
| 1329   | Layout 2 | `d025264c52a3`  |
| 1327   | Layout 2 | `d025264c52a3`  |
| 1324   | Layout 2 | `d025264c52a3`  |
| 1321   | Layout 2 | `d025264c52a3`  |
| 1319   | Layout 2 | `d025264c52a3`  |
| 1318   | Layout 2 | `d025264c52a3`  |
| 1316   | Layout 2 | `d025264c52a3`  |
| 1313   | Layout 2 | `d025264c52a3`  |
| 1311   | Layout 2 | `d025264c52a3`  |
| 1309   | Layout 2 | `d025264c52a3`  |
| 1304   | Layout 2 | `d025264c52a3`  |
| 1292   | Layout 2 | `d025264c52a3`  |
| 1286   | Layout 2 | `d025264c52a3`  |
| 1280   | Layout 2 | `d025264c52a3`  |
| 1276   | Layout 2 | `d025264c52a3`  |
| 1267   | Layout 2 | `d025264c52a3`  |
| 1261   | Layout 2 | `d025264c52a3`  |
| 1256   | Layout 2 | `d025264c52a3`  |
| 1250   | Layout 2 | `d025264c52a3`  |
| 1246   | Layout 2 | `d025264c52a3`  |
| 1239   | Layout 2 | `d025264c52a3`  |
| 1230   | Layout 2 | `d025264c52a3`  |
| 1226   | Layout 2 | `d025264c52a3`  |
| 1220   | Layout 2 | `d025264c52a3`  |
| 1217   | Layout 2 | `d025264c52a3`  |
| 1211   | Layout 2 | `d025264c52a3`  |
| 1210   | Layout 2 | `d025264c52a3`  |
| 1208   | Layout 2 | `d025264c52a3`  |
| 1203   | Layout 2 | `d025264c52a3`  |
| 1197   | Layout 2 | `d025264c52a3`  |
| 1194   | Layout 2 | `d025264c52a3`  |
| 1192   | Layout 2 | `d025264c52a3`  |
| 1187   | Layout 2 | `d025264c52a3`  |
| 1183   | Layout 2 | `d025264c52a3`  |
| 1177   | Layout 2 | `d025264c52a3`  |
| 1173   | Layout 2 | `d025264c52a3`  |
| 1167   | Layout 2 | `d025264c52a3`  |
| 1164   | Layout 2 | `d025264c52a3`  |
| 1156   | Layout 2 | `d025264c52a3`  |
| 1149   | Layout 2 | `d025264c52a3`  |
| 1144   | Layout 2 | `d025264c52a3`  |
| 1137   | Layout 2 | `d025264c52a3`  |
| 1132   | Layout 2 | `d025264c52a3`  |
| 1127   | Layout 2 | `d025264c52a3`  |
| 1122   | Layout 2 | `d025264c52a3`  |
| 1118   | Layout 2 | `d025264c52a3`  |
| 1114   | Layout 2 | `d025264c52a3`  |
| 1109   | Layout 2 | `d025264c52a3`  |
| 1102   | Layout 2 | `d025264c52a3`  |
| 1096   | Layout 2 | `d025264c52a3`  |
| 1088   | Layout 2 | `d025264c52a3`  |
| 1081   | Layout 2 | `d025264c52a3`  |
| 1076   | Layout 2 | `d025264c52a3`  |
| 1069   | Layout 2 | `d025264c52a3`  |
| 1064   | Layout 2 | `d025264c52a3`  |
| 1058   | Layout 2 | `d025264c52a3`  |
| 1051   | Layout 2 | `d025264c52a3`  |
| 1044   | Layout 2 | `d025264c52a3`  |
| 1036   | Layout 2 | `d025264c52a3`  |
| 1026   | Layout 2 | `d025264c52a3`  |
| 1016   | Layout 2 | `d025264c52a3`  |
| 1009   | Layout 2 | `d025264c52a3`  |
| 1005   | Layout 2 | `d025264c52a3`  |
| 1000   | Layout 2 | `d025264c52a3`  |
| 998    | Layout 2 | `d025264c52a3`  |
| 990    | Layout 2 | `d025264c52a3`  |
| 979    | Layout 2 | `d025264c52a3`  |
| 972    | Layout 2 | `d025264c52a3`  |
| 963    | Layout 2 | `d025264c52a3`  |
| 955    | Layout 2 | `d025264c52a3`  |
| 946    | Layout 2 | `d025264c52a3`  |
| 938    | Layout 2 | `d025264c52a3`  |
| 927    | Layout 2 | `d025264c52a3`  |
| 911    | Layout 2 | `d025264c52a3`  |
| 904    | Layout 2 | `d025264c52a3`  |
| 899    | Layout 2 | `d025264c52a3`  |
| 894    | Layout 2 | `d025264c52a3`  |
| 885    | Layout 2 | `d025264c52a3`  |
| 879    | Layout 2 | `d025264c52a3`  |
| 872    | Layout 2 | `d025264c52a3`  |
| 864    | Layout 2 | `d025264c52a3`  |
| 855    | Layout 2 | `d025264c52a3`  |
| 853    | Layout 2 | `d025264c52a3`  |
| 845    | Layout 2 | `d025264c52a3`  |
| 837    | Layout 2 | `d025264c52a3`  |
| 829    | Layout 2 | `d025264c52a3`  |
| 822    | Layout 2 | `d025264c52a3`  |
| 814    | Layout 2 | `d025264c52a3`  |
| 805    | Layout 2 | `d025264c52a3`  |
| 794    | Layout 1 | `d025264c52a3`  |
| 787    | Layout 1 | `d025264c52a3`  |
| 780    | Layout 1 | `d025264c52a3`  |
| 771    | Layout 1 | `d025264c52a3`  |
| 760    | Layout 1 | `d025264c52a3`  |
| 748    | Layout 1 | `d025264c52a3`  |
| 741    | Layout 1 | `d025264c52a3`  |
| 736    | Layout 1 | `d025264c52a3`  |
| 731    | Layout 1 | `d025264c52a3`  |
| 723    | Layout 1 | `d025264c52a3`  |
| 711    | Layout 1 | `d025264c52a3`  |
| 707    | Layout 1 | `d025264c52a3`  |
| 697    | Layout 1 | `d025264c52a3`  |
| 689    | Layout 1 | `d025264c52a3`  |
| 683    | Layout 1 | `d025264c52a3`  |
| 678    | Layout 1 | `d025264c52a3`  |
| 670    | Layout 1 | `d025264c52a3`  |
| 661    | Layout 1 | `d025264c52a3`  |
| 656    | Layout 1 | `d025264c52a3`  |
| 652    | Layout 1 | `d025264c52a3`  |
| 643    | Layout 1 | `d025264c52a3`  |
| 637    | Layout 1 | `d025264c52a3`  |
| 630    | Layout 1 | `d025264c52a3`  |
| 627    | Layout 1 | `d025264c52a3`  |
| 621    | Layout 1 | `d025264c52a3`  |
| 617    | Layout 1 | `d025264c52a3`  |
| 615    | Layout 1 | `d025264c52a3`  |
| 606    | Layout 1 | `d025264c52a3`  |
| 599    | Layout 1 | `d025264c52a3`  |
| 592    | Layout 1 | `d025264c52a3`  |
| 586    | Layout 1 | `d025264c52a3`  |
| 577    | Layout 1 | `d025264c52a3`  |
| 569    | Layout 1 | `d025264c52a3`  |
| 561    | Layout 1 | `d025264c52a3`  |
| 554    | Layout 1 | `d025264c52a3`  |
| 542    | Layout 1 | `d025264c52a3`  |
| 532    | Layout 1 | `d025264c52a3`  |
| 531    | Layout 1 | `d025264c52a3`  |
| 526    | Layout 1 | `d025264c52a3`  |
| 521    | Layout 1 | `d025264c52a3`  |
| 517    | Layout 1 | `d025264c52a3`  |
| 510    | Layout 1 | `d025264c52a3`  |
| 508    | Layout 1 | `d025264c52a3`  |
| 504    | Layout 1 | `d025264c52a3`  |
| 497    | Layout 1 | `d025264c52a3`  |
| 491    | Layout 1 | `d025264c52a3`  |
| 485    | Layout 1 | `d025264c52a3`  |
| 478    | Layout 1 | `d025264c52a3`  |
| 472    | Layout 1 | `d025264c52a3`  |
| 466    | Layout 1 | `d025264c52a3`  |
| 457    | Layout 1 | `d025264c52a3`  |
| 452    | Layout 1 | `d025264c52a3`  |
| 449    | Layout 1 | `d025264c52a3`  |
| 435    | Layout 1 | `d025264c52a3`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                        |
| ---------------------------- | -------- | --------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a key without a row shows as plain text |
| `languagedata_en.loc`        | Optional | Character names, LOC type 6                                                 |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type              | Field              | Notes                                  |
| ------------------- | ----------------- | ------------------ | -------------------------------------- |
| `+0x00`             | char[4]           | magic              | ASCII `PABR`                           |
| `+0x04`             | u32               | record_count       | Number of rows                         |
| `+0x08`             | Row[record_count] | records            | See Row                                |
| `records+0x00`      | String Table      | string_table       | The voice names                        |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`      |
| `string_table+0x04` | u32               | zero               | `0`                                    |

### Row (variable: 12 bytes + voice lists)

| Offset         | Type          | Field         | Notes                                                                        |
| -------------- | ------------- | ------------- | ---------------------------------------------------------------------------- |
| `+0x00`        | u32           | character_key | Row key: a `characterstatic.dbss` character; each key once                   |
| `+0x04`        | Voice List[2] | voices        | Appearance type 0, then appearance type 1; see Voice List                    |
| `voices+0x00`  | u32[2]        | voice_count   | Voice count of appearance type 0, then 1; see Notes                          |

The rows are in no key order; client 3482 opens with 1, 2, 3, 4, 6, 5.

### Voice List (variable: 4 bytes + voice types)

| Offset  | Type                  | Field            | Notes                                         |
| ------- | --------------------- | ---------------- | --------------------------------------------- |
| `+0x00` | u32                   | voice_type_count | Number of `voice_types`; `0` for an unused appearance type |
| `+0x04` | u32[voice_type_count] | voice_types      | Index into `strings`, in the sheet's `VoiceType1` to `VoiceType20` order |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                      |
| ------- | ------------------ | ------------ | ---------------------------------------------------------- |
| `+0x00` | u32                | string_count | 64 on client 3482                                          |
| `+0x04` | pstr[string_count] | strings      | Voice names, UTF-8 (`is_wide` `0`); every string has an index pointing at it (clients 1784 and 3482) |

## Layout 2

`character_key` is a u16.

### Row (variable: 10 bytes + voice lists)

| Offset         | Type          | Field         | Notes                                                                        |
| -------------- | ------------- | ------------- | ---------------------------------------------------------------------------- |
| `+0x00`        | u16           | character_key | |
| `+0x02`        | Voice List[2] | voices | |
| `voices+0x00`  | u32[2]        | voice_count | |

## Layout 1

No PABR magic and no string table: the file opens with the row count and
each list holds the voice names inline. The Row is the same as in Layout 2.

### File Layout

| Offset  | Type              | Field        | Notes          |
| ------- | ----------------- | ------------ | -------------- |
| `+0x00` | u32               | record_count | Number of rows |
| `+0x04` | Row[record_count] | records      | See Row        |

### Voice List (variable: 4 bytes + voice types)

| Offset  | Type                   | Field            | Notes                                          |
| ------- | ---------------------- | ---------------- | ---------------------------------------------- |
| `+0x00` | u32                    | voice_type_count | Number of `voice_types`                        |
| `+0x04` | str8[voice_type_count] | voice_types      | Voice names inline (`PC_VCE_1Warrior_1`)        |

Client 794 stores the file as `gamecommondata/binary/en/charactervoice.bss`
with 18 rows: 7 lists hold 17 names with a `voice_count` of 8 and 11 hold
19 names with a count of 12.

## Field Names

The `CharacterVoice_Table` sheet of the version 1784 server datasheets has
the columns `CharacterKey`, `CharName`, `AppearanceType`, `VoiceCount` and
`VoiceType1` to `VoiceType20`, one row per character and appearance type: 46
rows, 45 of type `0` and one of type `1` (character `29`). Each row matches
one list of the client file.

| Field         | Column                         | Same value (client 1784) | Same value (client 3482) |
| ------------- | ------------------------------ | ------------------------ | ------------------------ |
| character_key | `CharacterKey`                 | 45 of 45                 | 25 of 45                 |
| voice_types   | `VoiceType1` to `VoiceType20`  | 46 of 46 lists           | 24 of 26 lists           |
| voice_count   | `VoiceCount`                   | 46 of 46                 | 25 of 26                 |

`AppearanceType` picks the list (`voices` entry `0` or `1`); `CharName` is
a note (`PC-워리어`) the client file does not hold. On client 3482 the 20
sheet keys `65001` to `65020` are gone; the file lists 33 keys from
`39831` to `39866` in their place. Character `8` (Wukong) holds one voice where the sheet has
`PC_VCE_6Blader_1`, and character `10` (Scholar) one where the sheet lists
eight.

## Notes

- `voice_count` equals the list length on 73 of 76 rows (client 3482). The
  three others (`30` Archer, `39860` and `39863`) list 8, 8 and 1 voices
  with a count of `2`; client 1784 has the same for `30`.
- The client Lua (`panel_customization_voice_renew.luac`, client 3482)
  fills the voice list from `getClassVoiceCount()` and picks a voice with
  `applyVoice(index, ...)`; no Lua call names a field of this table.
- The 33 keys from `39831` to `39866` (client 3482) are named
  `집사 PC-<class>` in `characterstatic.dbss`, with no LOC name; `39859` is
  `집사 PC-위자드`.
