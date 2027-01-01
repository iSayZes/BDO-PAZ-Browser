# `encyclopedia.bss` Format

## Purpose

The entries of the Fishing Encyclopedia (`panel_window_fishencyclopedia_renewal_all`):
one fixed 104-byte row per fish with its item, category tab, rareness, base
size, Korean description and artwork path. The window reads a row through
`ToClient_GetFishEncyclopedia(index)` (`getKey()`, `getName()`,
`getImagePath()`, `getDesc()`, `getGradeType()`, `getAverageValue()`) and lists a tab with
`ToClient_GetFishCountByCategory(category)`. The source sheet is
`Encyclopedia_Table`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes   | Records             | Row bytes |
| ------ | -------------- | ------------------ | ------- | ------------------- | --------- |
| 3      | 2849 and later | `encyclopedia.bss` | 129,560 | 302 Row, 1,510 Dice | 12        |
| 2      | 1280 to 2844   | `encyclopedia.bss` | 102,675 | 1,390 Dice, 278 Row | 12        |
| 1      | 805 to 1276    | `encyclopedia.bss` | 66,080  | 945 Dice, 189 Row   | 12        |

| Layout | File               | Known              | Unknown        |
| ------ | ------------------ | ------------------ | -------------- |
| 3      | `encyclopedia.bss` | 128,352 B (99.1%)  | 1,208 B (0.9%) |
| 2      | `encyclopedia.bss` | 102,675 B (100.0%) | 0 B (0.0%)     |
| 1      | `encyclopedia.bss` | 66,080 B (100.0%)  | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `056b136b671a`  |
| 3561   | Layout 3             | `056b136b671a`  |
| 3537   | Layout 3             | `056b136b671a`  |
| 3483   | Layout 3             | `056b136b671a`  |
| 3482   | Layout 3             | `056b136b671a`  |
| 3474   | Layout 3             | `056b136b671a`  |
| 3473   | Layout 3             | `056b136b671a`  |
| 3464   | Layout 3             | `056b136b671a`  |
| 3458   | Layout 3             | `056b136b671a`  |
| 3454   | Layout 3             | `056b136b671a`  |
| 3444   | Layout 3             | `056b136b671a`  |
| 3435   | Layout 3             | `056b136b671a`  |
| 3426   | Layout 3             | `056b136b671a`  |
| 3418   | Layout 3             | `056b136b671a`  |
| 3412   | Layout 3             | `056b136b671a`  |
| 3402   | Layout 3             | `056b136b671a`  |
| 3396   | Layout 3             | `056b136b671a`  |
| 3387   | Layout 3             | `056b136b671a`  |
| 3381   | Layout 3             | `056b136b671a`  |
| 3373   | Layout 3             | `056b136b671a`  |
| 3364   | Layout 3             | `056b136b671a`  |
| 3356   | Layout 3             | `056b136b671a`  |
| 3349   | Layout 3             | `056b136b671a`  |
| 3342   | Layout 3             | `056b136b671a`  |
| 3335   | Layout 3             | `056b136b671a`  |
| 3326   | Layout 3             | `056b136b671a`  |
| 3321   | Layout 3             | `056b136b671a`  |
| 3314   | Layout 3             | `056b136b671a`  |
| 3303   | Layout 3             | `056b136b671a`  |
| 3302   | Layout 3             | `056b136b671a`  |
| 3293   | Layout 3             | `056b136b671a`  |
| 3283   | Layout 3             | `056b136b671a`  |
| 3275   | Layout 3             | `056b136b671a`  |
| 3267   | Layout 3             | `056b136b671a`  |
| 3258   | Layout 3             | `056b136b671a`  |
| 3251   | Layout 3             | `056b136b671a`  |
| 3242   | Layout 3             | `056b136b671a`  |
| 3235   | Layout 3             | `056b136b671a`  |
| 3229   | Layout 3             | `056b136b671a`  |
| 3212   | Layout 3             | `056b136b671a`  |
| 3203   | Layout 3             | `056b136b671a`  |
| 3193   | Layout 3             | `056b136b671a`  |
| 3186   | Layout 3             | `056b136b671a`  |
| 3177   | Layout 3             | `056b136b671a`  |
| 3169   | Layout 3             | `056b136b671a`  |
| 3158   | Layout 3             | `056b136b671a`  |
| 3151   | Layout 3             | `056b136b671a`  |
| 3144   | Layout 3             | `056b136b671a`  |
| 3133   | Layout 3             | `056b136b671a`  |
| 3125   | Layout 3             | `056b136b671a`  |
| 3118   | Layout 3             | `056b136b671a`  |
| 3111   | Layout 3             | `056b136b671a`  |
| 3103   | Layout 3             | `056b136b671a`  |
| 3095   | Layout 3             | `056b136b671a`  |
| 3086   | Layout 3             | `056b136b671a`  |
| 3072   | Layout 3             | `056b136b671a`  |
| 3062   | Layout 3             | `056b136b671a`  |
| 3052   | Layout 3             | `056b136b671a`  |
| 3045   | Layout 3             | `056b136b671a`  |
| 3037   | Layout 3             | `056b136b671a`  |
| 3030   | Layout 3             | `056b136b671a`  |
| 3021   | Layout 3             | `056b136b671a`  |
| 3012   | Layout 3             | `056b136b671a`  |
| 3002   | Layout 3             | `056b136b671a`  |
| 2995   | Layout 3             | `056b136b671a`  |
| 2987   | Layout 3             | `056b136b671a`  |
| 2978   | Layout 3             | `056b136b671a`  |
| 2970   | Layout 3             | `056b136b671a`  |
| 2959   | Layout 3             | `056b136b671a`  |
| 2951   | Layout 3             | `056b136b671a`  |
| 2942   | Layout 3             | `056b136b671a`  |
| 2935   | Layout 3             | `056b136b671a`  |
| 2932   | Layout 3             | `056b136b671a`  |
| 2923   | Layout 3             | `056b136b671a`  |
| 2919   | Layout 3             | `056b136b671a`  |
| 2907   | Layout 3             | `056b136b671a`  |
| 2900   | Layout 3             | `056b136b671a`  |
| 2891   | Layout 3             | `056b136b671a`  |
| 2882   | Layout 3             | `056b136b671a`  |
| 2872   | Layout 3             | `056b136b671a`  |
| 2863   | Layout 3             | `056b136b671a`  |
| 2855   | Layout 3             | `056b136b671a`  |
| 2849   | Layout 3             | `056b136b671a`  |
| 2844   | Layout 2             | `056b136b671a`  |
| 2834   | Layout 2             | `056b136b671a`  |
| 2825   | Layout 2             | `056b136b671a`  |
| 2819   | Layout 2             | `056b136b671a`  |
| 2811   | Layout 2             | `056b136b671a`  |
| 2803   | Layout 2             | `056b136b671a`  |
| 2794   | Layout 2             | `056b136b671a`  |
| 2783   | Layout 2             | `056b136b671a`  |
| 2774   | Layout 2             | `056b136b671a`  |
| 2765   | Layout 2             | `056b136b671a`  |
| 2756   | Layout 2             | `056b136b671a`  |
| 2750   | Layout 2             | `056b136b671a`  |
| 2743   | Layout 2             | `056b136b671a`  |
| 2736   | Layout 2             | `056b136b671a`  |
| 2726   | Layout 2             | `056b136b671a`  |
| 2717   | Layout 2             | `056b136b671a`  |
| 2709   | Layout 2             | `056b136b671a`  |
| 2703   | Layout 2             | `056b136b671a`  |
| 2695   | Layout 2             | `056b136b671a`  |
| 2684   | Layout 2             | `056b136b671a`  |
| 2672   | Layout 2             | `056b136b671a`  |
| 2665   | Layout 2             | `056b136b671a`  |
| 2657   | Layout 2             | `056b136b671a`  |
| 2649   | Layout 2             | `056b136b671a`  |
| 2644   | Layout 2             | `056b136b671a`  |
| 2637   | Layout 2             | `056b136b671a`  |
| 2629   | Layout 2             | `056b136b671a`  |
| 2619   | Layout 2             | `056b136b671a`  |
| 2612   | Layout 2             | `056b136b671a`  |
| 2606   | Layout 2             | `056b136b671a`  |
| 2602   | Layout 2             | `056b136b671a`  |
| 2601   | Layout 2             | `056b136b671a`  |
| 2592   | Layout 2             | `056b136b671a`  |
| 2583   | Layout 2             | `056b136b671a`  |
| 2575   | Layout 2             | `056b136b671a`  |
| 2567   | Layout 2             | `056b136b671a`  |
| 2560   | Layout 2             | `056b136b671a`  |
| 2553   | Layout 2             | `056b136b671a`  |
| 2545   | Layout 2             | `056b136b671a`  |
| 2538   | Layout 2             | `056b136b671a`  |
| 2529   | Layout 2             | `056b136b671a`  |
| 2519   | Layout 2             | `056b136b671a`  |
| 2513   | Layout 2             | `056b136b671a`  |
| 2510   | Layout 2             | `056b136b671a`  |
| 2507   | Layout 2             | `056b136b671a`  |
| 2503   | Layout 2             | `056b136b671a`  |
| 2498   | Layout 2             | `056b136b671a`  |
| 2492   | Layout 2             | `056b136b671a`  |
| 2487   | Layout 2             | `056b136b671a`  |
| 2480   | Layout 2             | `056b136b671a`  |
| 2474   | Layout 2             | `056b136b671a`  |
| 2468   | Layout 2             | `056b136b671a`  |
| 2460   | Layout 2             | `056b136b671a`  |
| 2453   | Layout 2             | `056b136b671a`  |
| 2444   | Layout 2             | `056b136b671a`  |
| 2438   | Layout 2             | `056b136b671a`  |
| 2434   | Layout 2             | `056b136b671a`  |
| 2429   | Layout 2             | `056b136b671a`  |
| 2421   | Layout 2             | `056b136b671a`  |
| 2414   | Layout 2             | `056b136b671a`  |
| 2407   | Layout 2             | `056b136b671a`  |
| 2401   | Layout 2             | `056b136b671a`  |
| 2397   | Layout 2             | `056b136b671a`  |
| 2393   | Layout 2             | `056b136b671a`  |
| 2384   | Layout 2             | `056b136b671a`  |
| 2378   | Layout 2             | `056b136b671a`  |
| 2372   | Layout 2             | `056b136b671a`  |
| 2358   | Layout 2             | `056b136b671a`  |
| 2352   | Layout 2             | `056b136b671a`  |
| 2347   | Layout 2             | `056b136b671a`  |
| 2343   | Layout 2             | `056b136b671a`  |
| 2335   | Layout 2             | `056b136b671a`  |
| 2327   | Layout 2             | `056b136b671a`  |
| 2324   | Layout 2             | `056b136b671a`  |
| 2319   | Layout 2             | `056b136b671a`  |
| 2313   | Layout 2             | `056b136b671a`  |
| 2308   | Layout 2             | `056b136b671a`  |
| 2302   | Layout 2             | `056b136b671a`  |
| 2295   | Layout 2             | `056b136b671a`  |
| 2290   | Layout 2             | `056b136b671a`  |
| 2284   | Layout 2             | `056b136b671a`  |
| 2276   | Layout 2             | `056b136b671a`  |
| 2269   | Layout 2             | `056b136b671a`  |
| 2259   | Layout 2             | `056b136b671a`  |
| 2250   | Layout 2             | `056b136b671a`  |
| 2243   | Layout 2             | `056b136b671a`  |
| 2235   | Layout 2             | `056b136b671a`  |
| 2229   | Layout 2             | `056b136b671a`  |
| 2224   | Layout 2             | `056b136b671a`  |
| 2218   | Layout 2             | `056b136b671a`  |
| 2215   | Layout 2             | `056b136b671a`  |
| 2207   | Layout 2             | `056b136b671a`  |
| 2203   | Layout 2             | `056b136b671a`  |
| 2196   | Layout 2             | `056b136b671a`  |
| 2192   | Layout 2             | `056b136b671a`  |
| 2189   | Layout 2             | `056b136b671a`  |
| 2183   | Layout 2             | `056b136b671a`  |
| 2179   | Layout 2             | `056b136b671a`  |
| 2171   | Layout 2             | `056b136b671a`  |
| 2163   | Layout 2             | `056b136b671a`  |
| 2156   | Layout 2             | `056b136b671a`  |
| 2151   | Layout 2             | `056b136b671a`  |
| 2147   | Layout 2             | `056b136b671a`  |
| 2142   | Layout 2             | `056b136b671a`  |
| 2138   | Layout 2             | `056b136b671a`  |
| 2134   | Layout 2             | `056b136b671a`  |
| 2130   | Layout 2             | `056b136b671a`  |
| 2122   | Layout 2             | `056b136b671a`  |
| 2107   | Layout 2             | `056b136b671a`  |
| 2098   | Layout 2             | `056b136b671a`  |
| 2089   | Layout 2             | `056b136b671a`  |
| 2081   | Layout 2             | `056b136b671a`  |
| 2073   | Layout 2             | `056b136b671a`  |
| 2067   | Layout 2             | `056b136b671a`  |
| 2063   | Layout 2             | `056b136b671a`  |
| 2059   | Layout 2             | `056b136b671a`  |
| 2052   | Layout 2             | `056b136b671a`  |
| 2044   | Layout 2             | `056b136b671a`  |
| 2039   | Layout 2             | `056b136b671a`  |
| 2032   | Layout 2             | `056b136b671a`  |
| 2025   | Layout 2             | `056b136b671a`  |
| 2011   | Layout 2             | `056b136b671a`  |
| 2005   | Layout 2             | `056b136b671a`  |
| 2000   | Layout 2             | `056b136b671a`  |
| 1996   | Layout 2             | `056b136b671a`  |
| 1991   | Layout 2             | `056b136b671a`  |
| 1985   | Layout 2             | `056b136b671a`  |
| 1980   | Layout 2             | `056b136b671a`  |
| 1969   | Layout 2             | `056b136b671a`  |
| 1964   | Layout 2             | `056b136b671a`  |
| 1958   | Layout 2             | `056b136b671a`  |
| 1950   | Layout 2             | `056b136b671a`  |
| 1945   | Layout 2             | `056b136b671a`  |
| 1937   | Layout 2             | `056b136b671a`  |
| 1933   | Layout 2             | `056b136b671a`  |
| 1927   | Layout 2             | `056b136b671a`  |
| 1921   | Layout 2             | `056b136b671a`  |
| 1914   | Layout 2             | `056b136b671a`  |
| 1908   | Layout 2             | `056b136b671a`  |
| 1897   | Layout 2             | `056b136b671a`  |
| 1892   | Layout 2             | `056b136b671a`  |
| 1886   | Layout 2             | `056b136b671a`  |
| 1881   | Layout 2             | `056b136b671a`  |
| 1871   | Layout 2             | `056b136b671a`  |
| 1866   | Layout 2             | `056b136b671a`  |
| 1862   | Layout 2             | `056b136b671a`  |
| 1854   | Layout 2             | `056b136b671a`  |
| 1846   | Layout 2             | `056b136b671a`  |
| 1838   | Layout 2             | `056b136b671a`  |
| 1832   | Layout 2             | `056b136b671a`  |
| 1826   | Layout 2             | `056b136b671a`  |
| 1822   | Layout 2             | `056b136b671a`  |
| 1818   | Layout 2             | `056b136b671a`  |
| 1804   | Layout 2             | `056b136b671a`  |
| 1794   | Layout 2             | `056b136b671a`  |
| 1790   | Layout 2             | `056b136b671a`  |
| 1784   | Layout 2             | `056b136b671a`  |
| 1774   | Layout 2             | `056b136b671a`  |
| 1771   | Layout 2             | `056b136b671a`  |
| 1762   | Layout 2             | `056b136b671a`  |
| 1759   | Layout 2             | `056b136b671a`  |
| 1754   | Layout 2             | `056b136b671a`  |
| 1749   | Layout 2             | `056b136b671a`  |
| 1743   | Layout 2             | `056b136b671a`  |
| 1737   | Layout 2             | `056b136b671a`  |
| 1731   | Layout 2             | `056b136b671a`  |
| 1725   | Layout 2             | `056b136b671a`  |
| 1717   | Layout 2             | `056b136b671a`  |
| 1710   | Layout 2             | `056b136b671a`  |
| 1704   | Layout 2             | `056b136b671a`  |
| 1698   | Layout 2             | `056b136b671a`  |
| 1690   | Layout 2             | `056b136b671a`  |
| 1685   | Layout 2             | `056b136b671a`  |
| 1680   | Layout 2             | `056b136b671a`  |
| 1674   | Layout 2             | `056b136b671a`  |
| 1668   | Layout 2             | `056b136b671a`  |
| 1659   | Layout 2             | `056b136b671a`  |
| 1649   | Layout 2             | `056b136b671a`  |
| 1642   | Layout 2             | `056b136b671a`  |
| 1636   | Layout 2             | `056b136b671a`  |
| 1628   | Layout 2             | `056b136b671a`  |
| 1622   | Layout 2             | `056b136b671a`  |
| 1614   | Layout 2             | `056b136b671a`  |
| 1608   | Layout 2             | `056b136b671a`  |
| 1602   | Layout 2             | `056b136b671a`  |
| 1598   | Layout 2             | `056b136b671a`  |
| 1594   | Layout 2             | `056b136b671a`  |
| 1590   | Layout 2             | `056b136b671a`  |
| 1587   | Layout 2             | `056b136b671a`  |
| 1584   | Layout 2             | `056b136b671a`  |
| 1579   | Layout 2             | `056b136b671a`  |
| 1572   | Layout 2             | `056b136b671a`  |
| 1565   | Layout 2             | `056b136b671a`  |
| 1559   | Layout 2             | `056b136b671a`  |
| 1554   | Layout 2             | `056b136b671a`  |
| 1547   | Layout 2             | `056b136b671a`  |
| 1537   | Layout 2             | `056b136b671a`  |
| 1529   | Layout 2             | `056b136b671a`  |
| 1524   | Layout 2             | `056b136b671a`  |
| 1519   | Layout 2             | `056b136b671a`  |
| 1509   | Layout 2             | `056b136b671a`  |
| 1506   | Layout 2             | `056b136b671a`  |
| 1504   | Layout 2             | `056b136b671a`  |
| 1500   | Layout 2             | `056b136b671a`  |
| 1493   | Layout 2             | `056b136b671a`  |
| 1489   | Layout 2             | `056b136b671a`  |
| 1485   | Layout 2             | `056b136b671a`  |
| 1481   | Layout 2             | `056b136b671a`  |
| 1474   | Layout 2             | `056b136b671a`  |
| 1466   | Layout 2             | `056b136b671a`  |
| 1462   | Layout 2             | `056b136b671a`  |
| 1459   | Layout 2             | `056b136b671a`  |
| 1453   | Layout 2             | `056b136b671a`  |
| 1450   | Layout 2             | `056b136b671a`  |
| 1445   | Layout 2             | `056b136b671a`  |
| 1439   | Layout 2             | `056b136b671a`  |
| 1433   | Layout 2             | `056b136b671a`  |
| 1430   | Layout 2             | `056b136b671a`  |
| 1426   | Layout 2             | `056b136b671a`  |
| 1421   | Layout 2             | `056b136b671a`  |
| 1417   | Layout 2             | `056b136b671a`  |
| 1416   | Layout 2             | `056b136b671a`  |
| 1409   | Layout 2             | `056b136b671a`  |
| 1405   | Layout 2             | `056b136b671a`  |
| 1401   | Layout 2             | `056b136b671a`  |
| 1396   | Layout 2             | `056b136b671a`  |
| 1391   | Layout 2             | `056b136b671a`  |
| 1390   | Layout 2             | `056b136b671a`  |
| 1386   | Layout 2             | `056b136b671a`  |
| 1381   | Layout 2             | `056b136b671a`  |
| 1379   | Layout 2             | `056b136b671a`  |
| 1372   | Layout 2             | `056b136b671a`  |
| 1366   | Layout 2             | `056b136b671a`  |
| 1364   | Layout 2             | `056b136b671a`  |
| 1363   | Layout 2             | `056b136b671a`  |
| 1360   | Layout 2             | `056b136b671a`  |
| 1358   | Layout 2             | `056b136b671a`  |
| 1355   | Layout 2             | `056b136b671a`  |
| 1351   | Layout 2             | `056b136b671a`  |
| 1348   | Layout 2             | `056b136b671a`  |
| 1346   | Layout 2             | `056b136b671a`  |
| 1341   | Layout 2             | `056b136b671a`  |
| 1340   | Layout 2             | `056b136b671a`  |
| 1338   | Layout 2             | `056b136b671a`  |
| 1335   | Layout 2             | `056b136b671a`  |
| 1333   | Layout 2             | `056b136b671a`  |
| 1329   | Layout 2             | `056b136b671a`  |
| 1327   | Layout 2             | `056b136b671a`  |
| 1324   | Layout 2             | `056b136b671a`  |
| 1321   | Layout 2             | `056b136b671a`  |
| 1319   | Layout 2             | `056b136b671a`  |
| 1318   | Layout 2             | `056b136b671a`  |
| 1316   | Layout 2             | `056b136b671a`  |
| 1313   | Layout 2             | `056b136b671a`  |
| 1311   | Layout 2             | `056b136b671a`  |
| 1309   | Layout 2             | `056b136b671a`  |
| 1304   | Layout 2             | `056b136b671a`  |
| 1292   | Layout 2             | `056b136b671a`  |
| 1286   | Layout 2             | `056b136b671a`  |
| 1280   | Layout 2             | `056b136b671a`  |
| 1276   | Layout 1             | `056b136b671a`  |
| 1267   | Layout 1             | `056b136b671a`  |
| 1261   | Layout 1             | `056b136b671a`  |
| 1256   | Layout 1             | `056b136b671a`  |
| 1250   | Layout 1             | `056b136b671a`  |
| 1246   | Layout 1             | `056b136b671a`  |
| 1239   | Layout 1             | `056b136b671a`  |
| 1230   | Layout 1             | `056b136b671a`  |
| 1226   | Layout 1             | `056b136b671a`  |
| 1220   | Layout 1             | `056b136b671a`  |
| 1217   | Layout 1             | `056b136b671a`  |
| 1211   | Layout 1             | `056b136b671a`  |
| 1210   | Layout 1             | `056b136b671a`  |
| 1208   | Layout 1             | `056b136b671a`  |
| 1203   | Layout 1             | `056b136b671a`  |
| 1197   | Layout 1             | `056b136b671a`  |
| 1194   | Layout 1             | `056b136b671a`  |
| 1192   | Layout 1             | `056b136b671a`  |
| 1187   | Layout 1             | `056b136b671a`  |
| 1183   | Layout 1             | `056b136b671a`  |
| 1177   | Layout 1             | `056b136b671a`  |
| 1173   | Layout 1             | `056b136b671a`  |
| 1167   | Layout 1             | `056b136b671a`  |
| 1164   | Layout 1             | `056b136b671a`  |
| 1156   | Layout 1             | `056b136b671a`  |
| 1149   | Layout 1             | `056b136b671a`  |
| 1144   | Layout 1             | `056b136b671a`  |
| 1137   | Layout 1             | `056b136b671a`  |
| 1132   | Layout 1             | `056b136b671a`  |
| 1127   | Layout 1             | `056b136b671a`  |
| 1122   | Layout 1             | `056b136b671a`  |
| 1118   | Layout 1             | `056b136b671a`  |
| 1114   | Layout 1             | `056b136b671a`  |
| 1109   | Layout 1             | `056b136b671a`  |
| 1102   | Layout 1             | `056b136b671a`  |
| 1096   | Layout 1             | `056b136b671a`  |
| 1088   | Layout 1             | `056b136b671a`  |
| 1081   | Layout 1             | `056b136b671a`  |
| 1076   | Layout 1             | `056b136b671a`  |
| 1069   | Layout 1             | `056b136b671a`  |
| 1064   | Layout 1             | `056b136b671a`  |
| 1058   | Layout 1             | `056b136b671a`  |
| 1051   | Layout 1             | `056b136b671a`  |
| 1044   | Layout 1             | `056b136b671a`  |
| 1036   | Layout 1             | `056b136b671a`  |
| 1026   | Layout 1             | `056b136b671a`  |
| 1016   | Layout 1             | `056b136b671a`  |
| 1009   | Layout 1             | `056b136b671a`  |
| 1005   | Layout 1             | `056b136b671a`  |
| 1000   | Layout 1             | `056b136b671a`  |
| 998    | Layout 1             | `056b136b671a`  |
| 990    | Layout 1             | `056b136b671a`  |
| 979    | Layout 1             | `056b136b671a`  |
| 972    | Layout 1             | `056b136b671a`  |
| 963    | Layout 1             | `056b136b671a`  |
| 955    | Layout 1             | `056b136b671a`  |
| 946    | Layout 1             | `056b136b671a`  |
| 938    | Layout 1             | `056b136b671a`  |
| 927    | Layout 1             | `056b136b671a`  |
| 911    | Layout 1             | `056b136b671a`  |
| 904    | Layout 1             | `056b136b671a`  |
| 899    | Layout 1             | `056b136b671a`  |
| 894    | Layout 1             | `056b136b671a`  |
| 885    | Layout 1             | `056b136b671a`  |
| 879    | Layout 1             | `056b136b671a`  |
| 872    | Layout 1             | `056b136b671a`  |
| 864    | Layout 1             | `056b136b671a`  |
| 855    | Layout 1             | `056b136b671a`  |
| 853    | Layout 1             | `056b136b671a`  |
| 845    | Layout 1             | `056b136b671a`  |
| 837    | Layout 1             | `056b136b671a`  |
| 829    | Layout 1             | `056b136b671a`  |
| 822    | Layout 1             | `056b136b671a`  |
| 814    | Layout 1             | `056b136b671a`  |
| 805    | Layout 1             | `056b136b671a`  |
| 794    | No documented layout | `056b136b671a`  |
| 787    | No documented layout | `056b136b671a`  |
| 780    | No documented layout | `056b136b671a`  |
| 771    | No documented layout | `056b136b671a`  |
| 760    | No documented layout | `056b136b671a`  |
| 748    | No documented layout | `056b136b671a`  |
| 741    | No documented layout | `056b136b671a`  |
| 736    | No documented layout | `056b136b671a`  |
| 731    | No documented layout | `056b136b671a`  |
| 723    | No documented layout | `056b136b671a`  |
| 711    | No documented layout | `056b136b671a`  |
| 707    | No documented layout | `056b136b671a`  |
| 697    | No documented layout | `056b136b671a`  |
| 689    | No documented layout | `056b136b671a`  |
| 683    | No documented layout | `056b136b671a`  |
| 678    | No documented layout | `056b136b671a`  |
| 670    | No documented layout | `056b136b671a`  |
| 661    | No documented layout | `056b136b671a`  |
| 656    | No documented layout | `056b136b671a`  |
| 652    | No documented layout | `056b136b671a`  |
| 643    | No documented layout | `056b136b671a`  |
| 637    | No documented layout | `056b136b671a`  |
| 630    | No documented layout | `056b136b671a`  |
| 627    | No documented layout | `056b136b671a`  |
| 621    | No documented layout | `056b136b671a`  |
| 617    | No documented layout | `056b136b671a`  |
| 615    | No documented layout | `056b136b671a`  |
| 606    | No documented layout | `056b136b671a`  |
| 599    | No documented layout | `056b136b671a`  |
| 592    | No documented layout | `056b136b671a`  |
| 586    | No documented layout | `056b136b671a`  |
| 577    | No documented layout | `056b136b671a`  |
| 569    | No documented layout | `056b136b671a`  |
| 561    | No documented layout | `056b136b671a`  |
| 554    | No documented layout | `056b136b671a`  |
| 542    | No documented layout | `056b136b671a`  |
| 532    | No documented layout | `056b136b671a`  |
| 531    | No documented layout | `056b136b671a`  |
| 526    | No documented layout | `056b136b671a`  |
| 521    | No documented layout | `056b136b671a`  |
| 517    | No documented layout | `056b136b671a`  |
| 510    | No documented layout | `056b136b671a`  |
| 508    | No documented layout | `056b136b671a`  |
| 504    | No documented layout | `056b136b671a`  |
| 497    | No documented layout | `056b136b671a`  |
| 491    | No documented layout | `056b136b671a`  |
| 485    | No documented layout | `056b136b671a`  |
| 478    | No documented layout | `056b136b671a`  |
| 472    | No documented layout | `056b136b671a`  |
| 466    | No documented layout | `056b136b671a`  |
| 457    | No documented layout | `056b136b671a`  |
| 452    | No documented layout | `056b136b671a`  |
| 449    | No documented layout | `056b136b671a`  |
| 435    | No documented layout | `056b136b671a`  |

<!-- versions:end -->

## Companion Files

None. LOC type 30 holds the description by `key` (`str_id1`, `str_id4` 0),
and LOC type 0 names the item of `item_id`.

All multi-byte values are little-endian.

## Layout 3

### File Layout

PABR block of fixed rows, followed by the same counted string table and
8-byte trailer as [`npcsimply.bss`](npcsimply_bss.md#string-table-variable-4-bytes--strings)
(`_common/pabr_strings.py`). The string table holds two strings per row, the
description and the artwork path.

| Offset              | Type         | Field              | Notes                              |
| ------------------- | ------------ | ------------------ | ---------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                       |
| `+0x04`             | u32          | count              | Number of rows; 302 on client 3473 |
| `+0x08`             | Row[count]   | rows               | See Row                            |
| `rows+0x00`         | String Table | string_table       | 604 wide strings on client 3473    |
| `string_table+0x00` | u32          | string_table_start | Where the rows end                 |
| `string_table+0x04` | u32          | zero               | Always `0`                         |

Rows are sorted by key. On client 3473 the keys run from 1 to 305 with 3
gaps.

### Row (104 bytes)

| Offset  | Type    | Field         | Notes                                                                                   |
| ------- | ------- | ------------- | --------------------------------------------------------------------------------------- |
| `+0x00` | u16     | key           | Entry key (`Key`, `getKey()`); LOC type 30 `str_id1` of the description                  |
| `+0x02` | u32     | item_id       | The fish item (`TypeKey`), an `Item_Table` key; LOC type 0 names it                      |
| `+0x06` | u32     | type          | Encyclopedia kind (`Type`): `0` fish on every row                                        |
| `+0x0A` | u8      | category      | Tab of the window (`Category`); see Categories                                          |
| `+0x0B` | u8      | rareness      | `1` to `10` (`Rareness`); see Rareness                                                  |
| `+0x0C` | f32     | base_size     | Smallest size in cm (`BaseSize`)                                                        |
| `+0x10` | f32     | unknown_10    | Whole numbers, 9 to 169 on client 3473; see Average Size                                |
| `+0x14` | u64     | fish_exp_rate | `0` on every row (`FishExpRate`, server only)                                            |
| `+0x1C` | u32     | fish_exp_type | `0` on every row (`FishExpType`, server only)                                            |
| `+0x20` | u32     | desc_ref      | String table index of the Korean description (`Desc`)                                   |
| `+0x24` | u32     | image_ref     | String table index of the artwork path (`Image`), relative to `ui_texture/`             |
| `+0x28` | Dice[5] | vary_sizes    | `VarySize_0` to `VarySize_4`, server only: `1D1+0` on every row                          |
| `+0x64` | u32     | text_no       | `0` on every row of clients 1280 to 3561. The row of the texts (LOC type `30`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |

### Dice (12 bytes)

A size roll written `<count>D<sides>+<bonus>` in the sheet (`1D2+2` rolls
one two-sided die and adds 2).

| Offset  | Type | Field  | Notes                                          |
| ------- | ---- | ------ | ---------------------------------------------- |
| `+0x00` | u32  | count  | Number of dice; `1` on every row of the client |
| `+0x04` | u32  | sides  | Sides per die; `1` on every row of the client  |
| `+0x08` | i32  | bonus  | Added to the roll; `0` on every row of the client |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                       |
| ------- | ------------------ | ------------ | ------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                           |
| `+0x04` | pstr[string_count] | strings      | `desc_ref` and `image_ref` index this list  |

## Layout 2

On client 1784 `base_size` is a u16 and there is no `unknown_10`, so the row
is 98 bytes. Only the Row differs from Layout 3.

### Row (98 bytes)

| Offset  | Type    | Field         | Notes                       |
| ------- | ------- | ------------- | --------------------------- |
| `+0x00` | u16     | key           |                             |
| `+0x02` | u32     | item_id       |                             |
| `+0x06` | u32     | type          |                             |
| `+0x0A` | u8      | category      |                             |
| `+0x0B` | u8      | rareness      |                             |
| `+0x0C` | u16     | base_size     | `0` on every row (server only on client 1784) |
| `+0x0E` | u64     | fish_exp_rate |                             |
| `+0x16` | u32     | fish_exp_type |                             |
| `+0x1A` | u32     | desc_ref      |                             |
| `+0x1E` | u32     | image_ref     |                             |
| `+0x22` | Dice[5] | vary_sizes    |                             |
| `+0x5E` | u32     | text_no       |                             |

Client 1784 has 202 rows, keys 1 to 202.

## Layout 1

There is no `text_no`, so the row is 94 bytes. Only the Row differs from
Layout 2.

### Row (94 bytes)

| Offset  | Type    | Field         | Notes                 |
| ------- | ------- | ------------- | --------------------- |
| `+0x00` | u16     | key           |                       |
| `+0x02` | u32     | item_id       |                       |
| `+0x06` | u32     | type          |                       |
| `+0x0A` | u8      | category      |                       |
| `+0x0B` | u8      | rareness      |                       |
| `+0x0C` | u16     | base_size     |                       |
| `+0x0E` | u64     | fish_exp_rate |                       |
| `+0x16` | u32     | fish_exp_type |                       |
| `+0x1A` | u32     | desc_ref      |                       |
| `+0x1E` | u32     | image_ref     |                       |
| `+0x22` | Dice[5] | vary_sizes    | The row ends here     |

## Categories

`category` selects the tab. The window maps its four tabs to the values
`1`, `2`, `3`, `0` (`_categoryMapping` in
`panel_window_fishencyclopedia_renewal_all.lua`) and labels them with
`PANEL_FISH_RADIO_1` to `_4`. The source workbook's `#참조` sheet lists the
same names.

| Value | Tab                | Rows (client 3473) |
| ----- | ------------------ | ------------------ |
| 0     | 기타 (Others)       | 23                 |
| 1     | 민물고기 (Freshwater) | 106                |
| 2     | 바다물고기 (Saltwater) | 163                |
| 3     | 갑각류 (Crustacean)  | 10                 |

The workbook comment reserves 6 to 12 (herbs, stone, wood, mushrooms, sap,
hide, meat) for a gathering encyclopedia (`type` 1) that no row of this
file uses.

## Rareness

`rareness` is the workbook's rarity grade, 1 to 10, higher is harder to get.
The workbook comment ties it to which `VarySize_N` roll a catch uses by the
number of that fish caught so far (grade 1: 1 to 150 catches use
`VarySize_0`, 151 to 300 `VarySize_1`, and so on). The old encyclopedia
window (`panel_window_fishencyclopedia_all`) drew up to five stars from
`getRareness()`; the current window colours the name by `getGradeType()`,
which is not a field of this file.

## Average Size

The window prints Average Size from `getAverageValue()` of the entry
(`panel_window_fishencyclopedia_renewal_all.lua`), for caught and uncaught
fish alike. On client 3474 it matched `(base_size + unknown_10) / 2` on four
fish, two of them with `unknown_10` below `base_size`:

| Fish       | base_size | unknown_10 | Average Size |
| ---------- | --------- | ---------- | ------------ |
| Mudskipper | 7         | 9          | 8.000        |
| Tuna       | 40        | 169        | 104.500      |
| Sunfish    | 280       | 99         | 189.500      |
| Notch Jaw  | 25        | 9          | 17.000       |

The handler shows that value as the Average Size column. The older layouts
have no `unknown_10`, so the column stays empty for them. What `unknown_10`
is on its own stays open; see Open Questions.

## Field Names

The fields are the columns of the `Encyclopedia_Table` sheet of the version
1784 server datasheets, also in the developer workbook
`DataSheet_Encyclopedia.xlsm`. Against client 3473 the workbook shares 202
keys:

| Field       | Column     | Matches (client 3473) |
| ----------- | ---------- | --------------------- |
| `item_id`   | `TypeKey`  | 202 of 202            |
| `type`      | `Type`     | 202 of 202 (all `0`)  |
| `category`  | `Category` | 180 of 202            |
| `rareness`  | `Rareness` | 202 of 202            |
| `base_size` | `BaseSize` | 202 of 202            |
| `desc_ref`  | `Desc`     | 183 of 202 by text    |
| `image_ref` | `Image`    | 114 of 202 by path    |

The 22 `category` misses are entries moved to another tab since. 13 of
them (keys 177 to 202, among them the sharks) are `0` in the workbook and
`2` now, and the octopus and squid rows (12, 133, 141, 151) went from `2`
to `0`. The description misses are rewritten texts. All 88 image misses are
rows whose workbook path is the `Fish_unknown.dds` placeholder; the other
114 differ only in the `Encyclopedia/` folder the client path adds.

The workbook marks `BaseSize`, `VarySize_0` to `_4`, `FishExpType` and
`FishExpRate` with `%`, server only: the client 1784 file writes `0` in
`base_size` and the default roll `1D1+0` in each `vary_sizes`. Client 3473
fills `base_size` again (7 for the Mudskipper, 40 for the Tuna, the workbook
values) and keeps the other server-only columns empty.

A private server's own `encyclopedia.bss` built from that sheet is
byte-identical to the client 1784 file. The field widths and their order
come from the game code of client 1784: its `Encyclopedia_Table` loader
reads `TypeKey` and `Type` as u32, `Category` and `Rareness` as u8,
`BaseSize` as u16, `FishExpRate` as 8 bytes and `FishExpType` as u32, and
stores them in that order, the order of the client row. That fixes the 14
bytes at `+0x0C` of client 1784 (2 + 8 + 4) and so the `fish_exp_rate` and
`fish_exp_type` slots, which are `0` in both clients. The same loader parses
each `VarySize_N` string with the pattern `(d)|(D)|(\+)|(\-)` into three
4-byte values in text order (count, sides, bonus, negated after a `-`), and
turns the string `0` into `1, 1, 0`: the `1D1+0` of every client row.

Neither the 2016 client with debug symbols nor the code of the version 519
server emulator has an encyclopedia type; that server's `Encyclopedia_Table`
holds 189 rows with `0` in every server-only column.

## Notes

- `text_no` is the row the client opens when it runs with split language
  files. Its text replaces the Korean description. Checked in the game code
  of client 1784.
- The Korean descriptions in the string table use real line breaks. LOC type
  30 has an entry for each of the 302 keys on client 3473, the translated
  description (key 1: "Mudskippers are known for their strong obsession with
  food. ...").
- Each `image_ref` path (`UI_Artwork/Encyclopedia/IC_08501.dds`) is a whole
  texture under `ui_texture/`, lower-cased:
  `ui_texture/ui_artwork/encyclopedia/ic_08501.dds`. All 302 exist on client
  3473. An empty slot of the window shows `fish_undiscover.dds`, which the
  Lua sets itself.
- The window search (`ToClient_SetFishListByKeyword(keyword, category)`),
  the size ranking (`ToClient_RequestFishTopRankingBody(key)`) and My
  Information's Max Size (`getMaxValue()`) and Capture Count (`getCount()`)
  come from the server; no field of this file holds a caught size. Average
  Size (`getAverageValue()`) is a value of the entry, set for caught and
  uncaught fish alike; see Average Size.
- bdo-data-extractor's FORMATS.md lists this file as 300 rows of 104 bytes
  with `id`, `knowledgeCode`, a two-f32 `sizeRange` and two string
  references. There is no knowledge field; the two f32s are `base_size` and
  `unknown_10`.

## Open Questions

### unknown_10

`unknown_10` is a whole-number f32 from 9 to 169 on client 3473, new since
client 1784. On all 202 keys the workbook shares it equals the dice count
times the sides of `VarySize_4` (`3D3+7` gives 9, `13D13+92` gives 169), the
largest roll without its bonus. No sheet column has that value, and the
only client use found is Average Size. The windows of four fish rule out
two readings:

- A size range from `base_size` to `base_size + unknown_10`: the ranking's
  top Mudskipper is 28.507 and its top Tuna 326.866, above 16 and 209.
- An upper bound: `unknown_10` is below `base_size` on 176 of 302 rows
  (client 3474), the Sunfish has 280 and 99.
