# `mentalcard.dbss` Format

## Purpose

Defines every knowledge entry (card). Each record holds the card ID, its owning knowledge category (theme), the amity conversation parameters and combo effect, the Korean source name, description and acquisition text, the icon path, and a world position. Used to build knowledge trees and place entries within the knowledge UI.

Field names `cardKey`, `themeKey`, `minFavor`, `maxFavor` and `interest` follow the notes of [bdo-data-extractor](https://github.com/iDevelopThings/bdo-data-extractor); the layout below was re-checked against our files. The combo field names follow the client Lua getters (`getBuffType`, `getVariedValue`, `getValidTurn`, `getApplyTurn`). `is_general`, `is_developing_contents`, `knowledge_type`, `knowledge_level` and `contents_group_hashes` follow the `Card_Table` sheet of the version 1784 server datasheets; see [Field Names](#field-names).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes     | Records          | Row bytes                    |
| ------ | -------------- | ----------------------- | --------- | ---------------- | ---------------------------- |
| 2      | 2098 and later | `mentalcard.dbss`       | 6,641,846 | 12,875 Card      | 162 to 2,719, 516 on average |
| 2      | 2098 and later | `mentalcardoffset.dbss` | 154,412   | 12,866 Index Row | 12                           |
| 1      | 1220 to 2089   | `mentalcard.dbss`       | 4,291,476 | 8,576 Card       | 161 to 2,248, 500 on average |
| 1      | 1220 to 2089   | `mentalcardoffset.dbss` | 102,932   | 8,576 Index Row  | 12                           |

| Layout | File                    | Known                | Unknown         |
| ------ | ----------------------- | -------------------- | --------------- |
| 2      | `mentalcard.dbss`       | 6,577,471 B (99.0%)  | 64,375 B (1.0%) |
| 2      | `mentalcardoffset.dbss` | 154,412 B (100.0%)   | 0 B (0.0%)      |
| 1      | `mentalcard.dbss`       | 4,291,476 B (100.0%) | 0 B (0.0%)      |
| 1      | `mentalcardoffset.dbss` | 102,932 B (100.0%)   | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `6501de580bfb`  |
| 3561   | Layout 2 | `6501de580bfb`  |
| 3537   | Layout 2 | `6501de580bfb`  |
| 3483   | Layout 2 | `6501de580bfb`  |
| 3482   | Layout 2 | `6501de580bfb`  |
| 3474   | Layout 2 | `6501de580bfb`  |
| 3473   | Layout 2 | `6501de580bfb`  |
| 3464   | Layout 2 | `6501de580bfb`  |
| 3458   | Layout 2 | `6501de580bfb`  |
| 3454   | Layout 2 | `6501de580bfb`  |
| 3444   | Layout 2 | `6501de580bfb`  |
| 3435   | Layout 2 | `6501de580bfb`  |
| 3426   | Layout 2 | `6501de580bfb`  |
| 3418   | Layout 2 | `6501de580bfb`  |
| 3412   | Layout 2 | `6501de580bfb`  |
| 3402   | Layout 2 | `6501de580bfb`  |
| 3396   | Layout 2 | `6501de580bfb`  |
| 3387   | Layout 2 | `6501de580bfb`  |
| 3381   | Layout 2 | `6501de580bfb`  |
| 3373   | Layout 2 | `6501de580bfb`  |
| 3364   | Layout 2 | `6501de580bfb`  |
| 3356   | Layout 2 | `6501de580bfb`  |
| 3349   | Layout 2 | `6501de580bfb`  |
| 3342   | Layout 2 | `6501de580bfb`  |
| 3335   | Layout 2 | `6501de580bfb`  |
| 3326   | Layout 2 | `6501de580bfb`  |
| 3321   | Layout 2 | `6501de580bfb`  |
| 3314   | Layout 2 | `6501de580bfb`  |
| 3303   | Layout 2 | `6501de580bfb`  |
| 3302   | Layout 2 | `6501de580bfb`  |
| 3293   | Layout 2 | `6501de580bfb`  |
| 3283   | Layout 2 | `6501de580bfb`  |
| 3275   | Layout 2 | `6501de580bfb`  |
| 3267   | Layout 2 | `6501de580bfb`  |
| 3258   | Layout 2 | `6501de580bfb`  |
| 3251   | Layout 2 | `6501de580bfb`  |
| 3242   | Layout 2 | `6501de580bfb`  |
| 3235   | Layout 2 | `6501de580bfb`  |
| 3229   | Layout 2 | `6501de580bfb`  |
| 3212   | Layout 2 | `6501de580bfb`  |
| 3203   | Layout 2 | `6501de580bfb`  |
| 3193   | Layout 2 | `6501de580bfb`  |
| 3186   | Layout 2 | `6501de580bfb`  |
| 3177   | Layout 2 | `6501de580bfb`  |
| 3169   | Layout 2 | `6501de580bfb`  |
| 3158   | Layout 2 | `6501de580bfb`  |
| 3151   | Layout 2 | `6501de580bfb`  |
| 3144   | Layout 2 | `6501de580bfb`  |
| 3133   | Layout 2 | `6501de580bfb`  |
| 3125   | Layout 2 | `6501de580bfb`  |
| 3118   | Layout 2 | `6501de580bfb`  |
| 3111   | Layout 2 | `6501de580bfb`  |
| 3103   | Layout 2 | `6501de580bfb`  |
| 3095   | Layout 2 | `6501de580bfb`  |
| 3086   | Layout 2 | `6501de580bfb`  |
| 3072   | Layout 2 | `6501de580bfb`  |
| 3062   | Layout 2 | `6501de580bfb`  |
| 3052   | Layout 2 | `6501de580bfb`  |
| 3045   | Layout 2 | `6501de580bfb`  |
| 3037   | Layout 2 | `6501de580bfb`  |
| 3030   | Layout 2 | `6501de580bfb`  |
| 3021   | Layout 2 | `6501de580bfb`  |
| 3012   | Layout 2 | `6501de580bfb`  |
| 3002   | Layout 2 | `6501de580bfb`  |
| 2995   | Layout 2 | `6501de580bfb`  |
| 2987   | Layout 2 | `6501de580bfb`  |
| 2978   | Layout 2 | `6501de580bfb`  |
| 2970   | Layout 2 | `6501de580bfb`  |
| 2959   | Layout 2 | `6501de580bfb`  |
| 2951   | Layout 2 | `6501de580bfb`  |
| 2942   | Layout 2 | `6501de580bfb`  |
| 2935   | Layout 2 | `6501de580bfb`  |
| 2932   | Layout 2 | `6501de580bfb`  |
| 2923   | Layout 2 | `6501de580bfb`  |
| 2919   | Layout 2 | `6501de580bfb`  |
| 2907   | Layout 2 | `6501de580bfb`  |
| 2900   | Layout 2 | `6501de580bfb`  |
| 2891   | Layout 2 | `6501de580bfb`  |
| 2882   | Layout 2 | `6501de580bfb`  |
| 2872   | Layout 2 | `6501de580bfb`  |
| 2863   | Layout 2 | `6501de580bfb`  |
| 2855   | Layout 2 | `6501de580bfb`  |
| 2849   | Layout 2 | `6501de580bfb`  |
| 2844   | Layout 2 | `6501de580bfb`  |
| 2834   | Layout 2 | `6501de580bfb`  |
| 2825   | Layout 2 | `6501de580bfb`  |
| 2819   | Layout 2 | `6501de580bfb`  |
| 2811   | Layout 2 | `6501de580bfb`  |
| 2803   | Layout 2 | `6501de580bfb`  |
| 2794   | Layout 2 | `6501de580bfb`  |
| 2783   | Layout 2 | `6501de580bfb`  |
| 2774   | Layout 2 | `6501de580bfb`  |
| 2765   | Layout 2 | `6501de580bfb`  |
| 2756   | Layout 2 | `6501de580bfb`  |
| 2750   | Layout 2 | `6501de580bfb`  |
| 2743   | Layout 2 | `6501de580bfb`  |
| 2736   | Layout 2 | `6501de580bfb`  |
| 2726   | Layout 2 | `6501de580bfb`  |
| 2717   | Layout 2 | `6501de580bfb`  |
| 2709   | Layout 2 | `6501de580bfb`  |
| 2703   | Layout 2 | `6501de580bfb`  |
| 2695   | Layout 2 | `6501de580bfb`  |
| 2684   | Layout 2 | `6501de580bfb`  |
| 2672   | Layout 2 | `6501de580bfb`  |
| 2665   | Layout 2 | `6501de580bfb`  |
| 2657   | Layout 2 | `6501de580bfb`  |
| 2649   | Layout 2 | `6501de580bfb`  |
| 2644   | Layout 2 | `6501de580bfb`  |
| 2637   | Layout 2 | `6501de580bfb`  |
| 2629   | Layout 2 | `6501de580bfb`  |
| 2619   | Layout 2 | `6501de580bfb`  |
| 2612   | Layout 2 | `6501de580bfb`  |
| 2606   | Layout 2 | `6501de580bfb`  |
| 2602   | Layout 2 | `6501de580bfb`  |
| 2601   | Layout 2 | `6501de580bfb`  |
| 2592   | Layout 2 | `6501de580bfb`  |
| 2583   | Layout 2 | `6501de580bfb`  |
| 2575   | Layout 2 | `6501de580bfb`  |
| 2567   | Layout 2 | `6501de580bfb`  |
| 2560   | Layout 2 | `6501de580bfb`  |
| 2553   | Layout 2 | `6501de580bfb`  |
| 2545   | Layout 2 | `6501de580bfb`  |
| 2538   | Layout 2 | `6501de580bfb`  |
| 2529   | Layout 2 | `6501de580bfb`  |
| 2519   | Layout 2 | `6501de580bfb`  |
| 2513   | Layout 2 | `6501de580bfb`  |
| 2510   | Layout 2 | `6501de580bfb`  |
| 2507   | Layout 2 | `6501de580bfb`  |
| 2503   | Layout 2 | `6501de580bfb`  |
| 2498   | Layout 2 | `6501de580bfb`  |
| 2492   | Layout 2 | `6501de580bfb`  |
| 2487   | Layout 2 | `6501de580bfb`  |
| 2480   | Layout 2 | `6501de580bfb`  |
| 2474   | Layout 2 | `6501de580bfb`  |
| 2468   | Layout 2 | `6501de580bfb`  |
| 2460   | Layout 2 | `6501de580bfb`  |
| 2453   | Layout 2 | `6501de580bfb`  |
| 2444   | Layout 2 | `6501de580bfb`  |
| 2438   | Layout 2 | `6501de580bfb`  |
| 2434   | Layout 2 | `6501de580bfb`  |
| 2429   | Layout 2 | `6501de580bfb`  |
| 2421   | Layout 2 | `6501de580bfb`  |
| 2414   | Layout 2 | `6501de580bfb`  |
| 2407   | Layout 2 | `6501de580bfb`  |
| 2401   | Layout 2 | `6501de580bfb`  |
| 2397   | Layout 2 | `6501de580bfb`  |
| 2393   | Layout 2 | `6501de580bfb`  |
| 2384   | Layout 2 | `6501de580bfb`  |
| 2378   | Layout 2 | `6501de580bfb`  |
| 2372   | Layout 2 | `6501de580bfb`  |
| 2358   | Layout 2 | `6501de580bfb`  |
| 2352   | Layout 2 | `6501de580bfb`  |
| 2347   | Layout 2 | `6501de580bfb`  |
| 2343   | Layout 2 | `6501de580bfb`  |
| 2335   | Layout 2 | `6501de580bfb`  |
| 2327   | Layout 2 | `6501de580bfb`  |
| 2324   | Layout 2 | `6501de580bfb`  |
| 2319   | Layout 2 | `6501de580bfb`  |
| 2313   | Layout 2 | `6501de580bfb`  |
| 2308   | Layout 2 | `6501de580bfb`  |
| 2302   | Layout 2 | `6501de580bfb`  |
| 2295   | Layout 2 | `6501de580bfb`  |
| 2290   | Layout 2 | `6501de580bfb`  |
| 2284   | Layout 2 | `6501de580bfb`  |
| 2276   | Layout 2 | `6501de580bfb`  |
| 2269   | Layout 2 | `6501de580bfb`  |
| 2259   | Layout 2 | `6501de580bfb`  |
| 2250   | Layout 2 | `6501de580bfb`  |
| 2243   | Layout 2 | `6501de580bfb`  |
| 2235   | Layout 2 | `6501de580bfb`  |
| 2229   | Layout 2 | `6501de580bfb`  |
| 2224   | Layout 2 | `6501de580bfb`  |
| 2218   | Layout 2 | `6501de580bfb`  |
| 2215   | Layout 2 | `6501de580bfb`  |
| 2207   | Layout 2 | `6501de580bfb`  |
| 2203   | Layout 2 | `6501de580bfb`  |
| 2196   | Layout 2 | `6501de580bfb`  |
| 2192   | Layout 2 | `6501de580bfb`  |
| 2189   | Layout 2 | `6501de580bfb`  |
| 2183   | Layout 2 | `6501de580bfb`  |
| 2179   | Layout 2 | `6501de580bfb`  |
| 2171   | Layout 2 | `6501de580bfb`  |
| 2163   | Layout 2 | `6501de580bfb`  |
| 2156   | Layout 2 | `6501de580bfb`  |
| 2151   | Layout 2 | `6501de580bfb`  |
| 2147   | Layout 2 | `6501de580bfb`  |
| 2142   | Layout 2 | `6501de580bfb`  |
| 2138   | Layout 2 | `6501de580bfb`  |
| 2134   | Layout 2 | `6501de580bfb`  |
| 2130   | Layout 2 | `6501de580bfb`  |
| 2122   | Layout 2 | `6501de580bfb`  |
| 2107   | Layout 2 | `6501de580bfb`  |
| 2098   | Layout 2 | `6501de580bfb`  |
| 2089   | Layout 1 | `6501de580bfb`  |
| 2081   | Layout 1 | `6501de580bfb`  |
| 2073   | Layout 1 | `6501de580bfb`  |
| 2067   | Layout 1 | `6501de580bfb`  |
| 2063   | Layout 1 | `6501de580bfb`  |
| 2059   | Layout 1 | `6501de580bfb`  |
| 2052   | Layout 1 | `6501de580bfb`  |
| 2044   | Layout 1 | `6501de580bfb`  |
| 2039   | Layout 1 | `6501de580bfb`  |
| 2032   | Layout 1 | `6501de580bfb`  |
| 2025   | Layout 1 | `6501de580bfb`  |
| 2011   | Layout 1 | `6501de580bfb`  |
| 2005   | Layout 1 | `6501de580bfb`  |
| 2000   | Layout 1 | `6501de580bfb`  |
| 1996   | Layout 1 | `6501de580bfb`  |
| 1991   | Layout 1 | `6501de580bfb`  |
| 1985   | Layout 1 | `6501de580bfb`  |
| 1980   | Layout 1 | `6501de580bfb`  |
| 1969   | Layout 1 | `6501de580bfb`  |
| 1964   | Layout 1 | `6501de580bfb`  |
| 1958   | Layout 1 | `6501de580bfb`  |
| 1950   | Layout 1 | `6501de580bfb`  |
| 1945   | Layout 1 | `6501de580bfb`  |
| 1937   | Layout 1 | `6501de580bfb`  |
| 1933   | Layout 1 | `6501de580bfb`  |
| 1927   | Layout 1 | `6501de580bfb`  |
| 1921   | Layout 1 | `6501de580bfb`  |
| 1914   | Layout 1 | `6501de580bfb`  |
| 1908   | Layout 1 | `6501de580bfb`  |
| 1897   | Layout 1 | `6501de580bfb`  |
| 1892   | Layout 1 | `6501de580bfb`  |
| 1886   | Layout 1 | `6501de580bfb`  |
| 1881   | Layout 1 | `6501de580bfb`  |
| 1871   | Layout 1 | `6501de580bfb`  |
| 1866   | Layout 1 | `6501de580bfb`  |
| 1862   | Layout 1 | `6501de580bfb`  |
| 1854   | Layout 1 | `6501de580bfb`  |
| 1846   | Layout 1 | `6501de580bfb`  |
| 1838   | Layout 1 | `6501de580bfb`  |
| 1832   | Layout 1 | `6501de580bfb`  |
| 1826   | Layout 1 | `6501de580bfb`  |
| 1822   | Layout 1 | `6501de580bfb`  |
| 1818   | Layout 1 | `6501de580bfb`  |
| 1804   | Layout 1 | `6501de580bfb`  |
| 1794   | Layout 1 | `6501de580bfb`  |
| 1790   | Layout 1 | `6501de580bfb`  |
| 1784   | Layout 1 | `6501de580bfb`  |
| 1774   | Layout 1 | `6501de580bfb`  |
| 1771   | Layout 1 | `6501de580bfb`  |
| 1762   | Layout 1 | `6501de580bfb`  |
| 1759   | Layout 1 | `6501de580bfb`  |
| 1754   | Layout 1 | `6501de580bfb`  |
| 1749   | Layout 1 | `6501de580bfb`  |
| 1743   | Layout 1 | `6501de580bfb`  |
| 1737   | Layout 1 | `6501de580bfb`  |
| 1731   | Layout 1 | `6501de580bfb`  |
| 1725   | Layout 1 | `6501de580bfb`  |
| 1717   | Layout 1 | `6501de580bfb`  |
| 1710   | Layout 1 | `6501de580bfb`  |
| 1704   | Layout 1 | `6501de580bfb`  |
| 1698   | Layout 1 | `6501de580bfb`  |
| 1690   | Layout 1 | `6501de580bfb`  |
| 1685   | Layout 1 | `6501de580bfb`  |
| 1680   | Layout 1 | `6501de580bfb`  |
| 1674   | Layout 1 | `6501de580bfb`  |
| 1668   | Layout 1 | `6501de580bfb`  |
| 1659   | Layout 1 | `6501de580bfb`  |
| 1649   | Layout 1 | `6501de580bfb`  |
| 1642   | Layout 1 | `6501de580bfb`  |
| 1636   | Layout 1 | `6501de580bfb`  |
| 1628   | Layout 1 | `6501de580bfb`  |
| 1622   | Layout 1 | `6501de580bfb`  |
| 1614   | Layout 1 | `6501de580bfb`  |
| 1608   | Layout 1 | `6501de580bfb`  |
| 1602   | Layout 1 | `6501de580bfb`  |
| 1598   | Layout 1 | `6501de580bfb`  |
| 1594   | Layout 1 | `6501de580bfb`  |
| 1590   | Layout 1 | `6501de580bfb`  |
| 1587   | Layout 1 | `6501de580bfb`  |
| 1584   | Layout 1 | `6501de580bfb`  |
| 1579   | Layout 1 | `6501de580bfb`  |
| 1572   | Layout 1 | `6501de580bfb`  |
| 1565   | Layout 1 | `6501de580bfb`  |
| 1559   | Layout 1 | `6501de580bfb`  |
| 1554   | Layout 1 | `6501de580bfb`  |
| 1547   | Layout 1 | `6501de580bfb`  |
| 1537   | Layout 1 | `6501de580bfb`  |
| 1529   | Layout 1 | `6501de580bfb`  |
| 1524   | Layout 1 | `6501de580bfb`  |
| 1519   | Layout 1 | `6501de580bfb`  |
| 1509   | Layout 1 | `6501de580bfb`  |
| 1506   | Layout 1 | `6501de580bfb`  |
| 1504   | Layout 1 | `6501de580bfb`  |
| 1500   | Layout 1 | `6501de580bfb`  |
| 1493   | Layout 1 | `6501de580bfb`  |
| 1489   | Layout 1 | `6501de580bfb`  |
| 1485   | Layout 1 | `6501de580bfb`  |
| 1481   | Layout 1 | `6501de580bfb`  |
| 1474   | Layout 1 | `6501de580bfb`  |
| 1466   | Layout 1 | `6501de580bfb`  |
| 1462   | Layout 1 | `6501de580bfb`  |
| 1459   | Layout 1 | `6501de580bfb`  |
| 1453   | Layout 1 | `6501de580bfb`  |
| 1450   | Layout 1 | `6501de580bfb`  |
| 1445   | Layout 1 | `6501de580bfb`  |
| 1439   | Layout 1 | `6501de580bfb`  |
| 1433   | Layout 1 | `6501de580bfb`  |
| 1430   | Layout 1 | `6501de580bfb`  |
| 1426   | Layout 1 | `6501de580bfb`  |
| 1421   | Layout 1 | `6501de580bfb`  |
| 1417   | Layout 1 | `6501de580bfb`  |
| 1416   | Layout 1 | `6501de580bfb`  |
| 1409   | Layout 1 | `6501de580bfb`  |
| 1405   | Layout 1 | `6501de580bfb`  |
| 1401   | Layout 1 | `6501de580bfb`  |
| 1396   | Layout 1 | `6501de580bfb`  |
| 1391   | Layout 1 | `6501de580bfb`  |
| 1390   | Layout 1 | `6501de580bfb`  |
| 1386   | Layout 1 | `6501de580bfb`  |
| 1381   | Layout 1 | `6501de580bfb`  |
| 1379   | Layout 1 | `6501de580bfb`  |
| 1372   | Layout 1 | `6501de580bfb`  |
| 1366   | Layout 1 | `6501de580bfb`  |
| 1364   | Layout 1 | `6501de580bfb`  |
| 1363   | Layout 1 | `6501de580bfb`  |
| 1360   | Layout 1 | `6501de580bfb`  |
| 1358   | Layout 1 | `6501de580bfb`  |
| 1355   | Layout 1 | `6501de580bfb`  |
| 1351   | Layout 1 | `6501de580bfb`  |
| 1348   | Layout 1 | `6501de580bfb`  |
| 1346   | Layout 1 | `6501de580bfb`  |
| 1341   | Layout 1 | `6501de580bfb`  |
| 1340   | Layout 1 | `6501de580bfb`  |
| 1338   | Layout 1 | `6501de580bfb`  |
| 1335   | Layout 1 | `6501de580bfb`  |
| 1333   | Layout 1 | `6501de580bfb`  |
| 1329   | Layout 1 | `6501de580bfb`  |
| 1327   | Layout 1 | `6501de580bfb`  |
| 1324   | Layout 1 | `6501de580bfb`  |
| 1321   | Layout 1 | `6501de580bfb`  |
| 1319   | Layout 1 | `6501de580bfb`  |
| 1318   | Layout 1 | `6501de580bfb`  |
| 1316   | Layout 1 | `6501de580bfb`  |
| 1313   | Layout 1 | `6501de580bfb`  |
| 1311   | Layout 1 | `6501de580bfb`  |
| 1309   | Layout 1 | `6501de580bfb`  |
| 1304   | Layout 1 | `6501de580bfb`  |
| 1292   | Layout 1 | `6501de580bfb`  |
| 1286   | Layout 1 | `6501de580bfb`  |
| 1280   | Layout 1 | `6501de580bfb`  |
| 1276   | Layout 1 | `6501de580bfb`  |
| 1267   | Layout 1 | `6501de580bfb`  |
| 1261   | Layout 1 | `6501de580bfb`  |
| 1256   | Layout 1 | `6501de580bfb`  |
| 1250   | Layout 1 | `6501de580bfb`  |
| 1246   | No file  | `6501de580bfb`  |
| 1239   | No file  | `6501de580bfb`  |
| 1230   | No file  | `6501de580bfb`  |
| 1226   | Layout 1 | `6501de580bfb`  |
| 1220   | Layout 1 | `6501de580bfb`  |
| 1217   | No file  | `6501de580bfb`  |
| 1211   | No file  | `6501de580bfb`  |
| 1210   | No file  | `6501de580bfb`  |
| 1208   | No file  | `6501de580bfb`  |
| 1203   | No file  | `6501de580bfb`  |
| 1197   | No file  | `6501de580bfb`  |
| 1194   | No file  | `6501de580bfb`  |
| 1192   | No file  | `6501de580bfb`  |
| 1187   | No file  | `6501de580bfb`  |
| 1183   | No file  | `6501de580bfb`  |
| 1177   | No file  | `6501de580bfb`  |
| 1173   | No file  | `6501de580bfb`  |
| 1167   | No file  | `6501de580bfb`  |
| 1164   | No file  | `6501de580bfb`  |
| 1156   | No file  | `6501de580bfb`  |
| 1149   | No file  | `6501de580bfb`  |
| 1144   | No file  | `6501de580bfb`  |
| 1137   | No file  | `6501de580bfb`  |
| 1132   | No file  | `6501de580bfb`  |
| 1127   | No file  | `6501de580bfb`  |
| 1122   | No file  | `6501de580bfb`  |
| 1118   | No file  | `6501de580bfb`  |
| 1114   | No file  | `6501de580bfb`  |
| 1109   | No file  | `6501de580bfb`  |
| 1102   | No file  | `6501de580bfb`  |
| 1096   | No file  | `6501de580bfb`  |
| 1088   | No file  | `6501de580bfb`  |
| 1081   | No file  | `6501de580bfb`  |
| 1076   | No file  | `6501de580bfb`  |
| 1069   | No file  | `6501de580bfb`  |
| 1064   | No file  | `6501de580bfb`  |
| 1058   | No file  | `6501de580bfb`  |
| 1051   | No file  | `6501de580bfb`  |
| 1044   | No file  | `6501de580bfb`  |
| 1036   | No file  | `6501de580bfb`  |
| 1026   | No file  | `6501de580bfb`  |
| 1016   | No file  | `6501de580bfb`  |
| 1009   | No file  | `6501de580bfb`  |
| 1005   | No file  | `6501de580bfb`  |
| 1000   | No file  | `6501de580bfb`  |
| 998    | No file  | `6501de580bfb`  |
| 990    | No file  | `6501de580bfb`  |
| 979    | No file  | `6501de580bfb`  |
| 972    | No file  | `6501de580bfb`  |
| 963    | No file  | `6501de580bfb`  |
| 955    | No file  | `6501de580bfb`  |
| 946    | No file  | `6501de580bfb`  |
| 938    | No file  | `6501de580bfb`  |
| 927    | No file  | `6501de580bfb`  |
| 911    | No file  | `6501de580bfb`  |
| 904    | No file  | `6501de580bfb`  |
| 899    | No file  | `6501de580bfb`  |
| 894    | No file  | `6501de580bfb`  |
| 885    | No file  | `6501de580bfb`  |
| 879    | No file  | `6501de580bfb`  |
| 872    | No file  | `6501de580bfb`  |
| 864    | No file  | `6501de580bfb`  |
| 855    | No file  | `6501de580bfb`  |
| 853    | No file  | `6501de580bfb`  |
| 845    | No file  | `6501de580bfb`  |
| 837    | No file  | `6501de580bfb`  |
| 829    | No file  | `6501de580bfb`  |
| 822    | No file  | `6501de580bfb`  |
| 814    | No file  | `6501de580bfb`  |
| 805    | No file  | `6501de580bfb`  |
| 794    | No file  | `6501de580bfb`  |
| 787    | No file  | `6501de580bfb`  |
| 780    | No file  | `6501de580bfb`  |
| 771    | No file  | `6501de580bfb`  |
| 760    | No file  | `6501de580bfb`  |
| 748    | No file  | `6501de580bfb`  |
| 741    | No file  | `6501de580bfb`  |
| 736    | No file  | `6501de580bfb`  |
| 731    | No file  | `6501de580bfb`  |
| 723    | No file  | `6501de580bfb`  |
| 711    | No file  | `6501de580bfb`  |
| 707    | No file  | `6501de580bfb`  |
| 697    | No file  | `6501de580bfb`  |
| 689    | No file  | `6501de580bfb`  |
| 683    | No file  | `6501de580bfb`  |
| 678    | No file  | `6501de580bfb`  |
| 670    | No file  | `6501de580bfb`  |
| 661    | No file  | `6501de580bfb`  |
| 656    | No file  | `6501de580bfb`  |
| 652    | No file  | `6501de580bfb`  |
| 643    | No file  | `6501de580bfb`  |
| 637    | No file  | `6501de580bfb`  |
| 630    | No file  | `6501de580bfb`  |
| 627    | No file  | `6501de580bfb`  |
| 621    | No file  | `6501de580bfb`  |
| 617    | No file  | `6501de580bfb`  |
| 615    | No file  | `6501de580bfb`  |
| 606    | No file  | `6501de580bfb`  |
| 599    | No file  | `6501de580bfb`  |
| 592    | No file  | `6501de580bfb`  |
| 586    | No file  | `6501de580bfb`  |
| 577    | No file  | `6501de580bfb`  |
| 569    | No file  | `6501de580bfb`  |
| 561    | No file  | `6501de580bfb`  |
| 554    | No file  | `6501de580bfb`  |
| 542    | No file  | `6501de580bfb`  |
| 532    | No file  | `6501de580bfb`  |
| 531    | No file  | `6501de580bfb`  |
| 526    | No file  | `6501de580bfb`  |
| 521    | No file  | `6501de580bfb`  |
| 517    | No file  | `6501de580bfb`  |
| 510    | No file  | `6501de580bfb`  |
| 508    | No file  | `6501de580bfb`  |
| 504    | No file  | `6501de580bfb`  |
| 497    | No file  | `6501de580bfb`  |
| 491    | No file  | `6501de580bfb`  |
| 485    | No file  | `6501de580bfb`  |
| 478    | No file  | `6501de580bfb`  |
| 472    | No file  | `6501de580bfb`  |
| 466    | No file  | `6501de580bfb`  |
| 457    | No file  | `6501de580bfb`  |
| 452    | No file  | `6501de580bfb`  |
| 449    | No file  | `6501de580bfb`  |
| 435    | No file  | `6501de580bfb`  |

<!-- versions:end -->

## Companion Files

| File                    | Required | Role                                                 |
| ----------------------- | -------- | ---------------------------------------------------- |
| `mentalcardoffset.dbss` | Required | Provides card ID, byte offset and size for each card |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type        | Field   | Notes                                           |
| ------- | ----------- | ------- | ----------------------------------------------- |
| `+0x00` | u32         | count   | Number of records; matches `mentalcardoffset`   |
| `+0x04` | Card[count] | records | Variable-size card records, back to back; see Card |

Strings are `i64` UTF-16 code-unit counts followed by that many UTF-16LE units, except the icon path, which is an `i64` byte count followed by ASCII.

### Card (variable: 97 bytes + strings and hashes)

A 33-byte header (`+0x00` to `+0x20`), then the body.

| Offset                | Type            | Field                     | Notes                                                                                   |
| --------------------- | --------------- | ------------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`               | u32             | card_id                   | Knowledge entry ID; equals the index key; LOC `str_type=34`, `str_id1`                  |
| `+0x04`               | u16             | theme_id                  | Owning category in `mentaltheme.dbss`; LOC `str_type=9`                                 |
| `+0x06`               | u8              | is_general                | `0` or `1`; `1` on 172 cards, mostly story and adventure-log entries                    |
| `+0x07`               | u8              | is_developing_contents    | `0` or `1`; `1` on 373 cards, almost all under theme `10399` (None)                     |
| `+0x08`               | f32             | min_favor                 | Amity conversation favor, lower bound; whole numbers `0` to `72`                        |
| `+0x0C`               | f32             | max_favor                 | Amity conversation favor, upper bound; whole numbers `0` to `100`                       |
| `+0x10`               | f32             | interest                  | Amity conversation interest; whole numbers `0` to `100`                                 |
| `+0x14`               | u8              | buff_type                 | Combo effect stat: `0` Favor, `1` Interest Level, `4` no combo (9,962 cards)            |
| `+0x15`               | f32             | varied_value              | Combo amount, unaligned; whole numbers `1` to `10` (one card `19`); `0` without a combo |
| `+0x19`               | u32             | valid_turn                | Turn the combo ends on, counted from its card, `1` to `4`; `0` without a combo. The tooltip shows it as the duration, see [Combo Turns](#combo-turns) |
| `+0x1D`               | u32             | apply_turn                | Turn the combo starts after, counted from its card, `1` to `4`; the tooltip shows it plus one; `0` without a combo |
| `+0x21`               | str16           | name_kr                   | Korean card name; English form is LOC `str_type=34`, `str_id4=0`                        |
| `name_kr+0x00`        | str16           | description_kr            | Korean description; English form is LOC `str_type=34`, `str_id4=1`                      |
| `description_kr+0x00` | u16             | knowledge_type            | `0` Normal, `1` Story; `1` on 474 cards, mostly adventure-log themes. See [Knowledge Type](#knowledge-type) |
| `description_kr+0x02` | u32             | knowledge_level           | World map step that shows the card as `?`; `5` (no step) on 10,455 cards, `0` on 1,893, `1` to `4` on the rest. See [Knowledge Level](#knowledge-level) |
| `description_kr+0x06` | str8            | icon_path                 | Always under `UI_Artwork/`, e.g. `UI_Artwork/IC_015879.dds`                             |
| `icon_path+0x00`      | str16           | acquisition_kr            | Korean "how to obtain" text, also the world map hint (`getKeyword()`); English form is LOC `str_type=34`, `str_id4=2`; `UNKNOWN` on exactly the `is_developing_contents` cards |
| `acquisition_kr+0x00` | f32[3]          | position                  | World `x`, `y` (height), `z`; all zero on 9,356 cards                                   |
| `acquisition_kr+0x0C` | u8              | owner_shop_type           | Shop type of the NPC that owns the card, `17` on a card without one. See [Owner Shop Type](#owner-shop-type) |
| `acquisition_kr+0x0D` | u32             | position_source           | Where `position` comes from: `0`, `1` or `3`. See [Position Source](#position-source)   |
| `acquisition_kr+0x11` | u32             | contents_group_count      | `1` to `7`; never `0`                                                                   |
| `acquisition_kr+0x15` | u32[contents_group_count] | contents_group_hashes | One string hash per contents group key, see Notes; 277 distinct, all keys (client 3483) |
| `contents_group_hashes+0x00` | bytes[5] | unknown_end               | Always zero: the `text_no` of Layout 1 and one more u8, in an order the zeros do not show |

Earlier versions of this doc called `is_general` `theme_flag_a` and then `unknown_06`, `is_developing_contents` `theme_flag_b` and then `unknown_07`, `knowledge_type` `body_flag` and then `unknown_description_kr_00`, the upper byte of `knowledge_type` `unknown_after_body_flag` and then `unknown_description_kr_01`, `knowledge_level` `body_value` and then `unknown_description_kr_02`, `owner_shop_type` `tail_kind` and then `unknown_acquisition_kr_0c`, `position_source` `tail_value` and then `unknown_acquisition_kr_0d`, `contents_group_count` `hash_count` and `contents_group_hashes` `hashes` and then `unknown_hashes`. The new names are the `Card_Table` columns where one exists; see [Field Names](#field-names).

The combo fields build the tooltip's "Next combo effect" line: "After `{apply_turn + 1}` turns, `{Favor | Interest Level}` will increase by `{varied_value}` for `{valid_turn}` turns", or "None" when `buff_type` is `4`. Confirmed in game on 2026-09-27 and 2026-09-28 against 19 cards, 10 with a combo and 9 without; see Confirmed Examples. No card stores a decrease or a `buff_type` other than `0`, `1` and `4`. The line is what the client shows. The version 1784 server ends the effect earlier, see [Combo Turns](#combo-turns).

Every one of the 12,502 records parses with this layout and ends exactly at its index `size`. The same layout holds for the older test fixture (12,087 records) and for the 12,604 records after the 2026-09-27 update, which still tile the file from byte `4` to its end.

### `mentalcardoffset.dbss`

`PABR` index with 12-byte rows, the same shape as other `PABR` offset companions but with a u32 key.

| Offset              | Type             | Field        | Notes                                           |
| ------------------- | ---------------- | ------------ | ----------------------------------------------- |
| `+0x00`             | char[4]          | magic        | ASCII `PABR`                                    |
| `+0x04`             | u32              | count        | Number of rows; `12,604` after the 2026-09-27 client update, `12,502` before it, `12,087` in the test fixture |
| `+0x08`             | Index Row[count] | rows         | See Index Row                                   |
| `rows+0x00`         | String Table     | string_table | See String Table                                |
| `string_table+0x00` | u32              | rows_end     | End offset of the index rows (`150032`)         |
| `string_table+0x04` | u32              | zero         | Always `0`                                      |

Rows tile `mentalcard.dbss` exactly: the first record starts at `4`, each next record starts where the previous one ends, and the last ends at the file size.

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                                    |
| ------- | ---- | ----------- | -------------------------------------------------------- |
| `+0x00` | u32  | card_id     | Equals the `card_id` at the start of the record          |
| `+0x04` | u32  | data_offset | Absolute offset of the record in `mentalcard.dbss`       |
| `+0x08` | u32  | size        | Record size in bytes                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 1

A card ends with `text_no`, a u32, so it is one byte
shorter; every other field is as in Layout 2. The file holds no layout number:
the handler reads it with the layout whose cards all end at their index `size`,
trying the one whose Versions clients cover the loaded client first. All 7,635
cards of client 1784 read this way and tile the file from byte `4` to its end.

### Card (variable: 96 bytes + strings and hashes)

| Offset                | Type            | Field                     | Notes                    |
| --------------------- | --------------- | ------------------------- | ------------------------ |
| `+0x00`               | u32             | card_id                   |                          |
| `+0x04`               | u16             | theme_id                  |                          |
| `+0x06`               | u8              | is_general                |                          |
| `+0x07`               | u8              | is_developing_contents    |                          |
| `+0x08`               | f32             | min_favor                 |                          |
| `+0x0C`               | f32             | max_favor                 |                          |
| `+0x10`               | f32             | interest                  |                          |
| `+0x14`               | u8              | buff_type                 |                          |
| `+0x15`               | f32             | varied_value              |                          |
| `+0x19`               | u32             | valid_turn                |                          |
| `+0x1D`               | u32             | apply_turn                |                          |
| `+0x21`               | str16           | name_kr                   |                          |
| `name_kr+0x00`        | str16           | description_kr            |                          |
| `description_kr+0x00` | u16             | knowledge_type            |                          |
| `description_kr+0x02` | u32             | knowledge_level           |                          |
| `description_kr+0x06` | str8            | icon_path                 |                          |
| `icon_path+0x00`      | str16           | acquisition_kr            |                          |
| `acquisition_kr+0x00` | f32[3]          | position                  |                          |
| `acquisition_kr+0x0C` | u8              | owner_shop_type           |                          |
| `acquisition_kr+0x0D` | u32             | position_source           |                          |
| `acquisition_kr+0x11` | u32             | contents_group_count      |                          |
| `acquisition_kr+0x15` | u32[contents_group_count] | contents_group_hashes |                |
| `contents_group_hashes+0x00` | u32      | text_no                   | Row of the record's texts in the client's split translation file `Head_LanguageData_*.dbss` (LOC type 34), `0` = no row. Always `0` |

## Field Names

The `Card_Table` sheet of the version 1784 server datasheets has the columns `Key`, `Name`, `Desc`, `IsDevelopingContents`, `KnowledgeType`, `KnowledgeLevel`, `Picture`, `MainTheme`, `TranslationNote`, `isGeneral`, `MinDd`, `MaxDd`, `Hit`, `BuffType`, `VariedValue`, `ApplyTurn`, `ValidTurn`, `Keyword`, `position` and `ContentsGroupKey`. All 7,635 cards of the official client 1784 file have a sheet row, and 7,992 of the 12,604 cards of client 3483 do. Each field below matches its column by value on those cards; client 3483 differs where cards were changed since.

| Field | Sheet column | Client 1784 | Client 3483 |
| ----- | ------------ | ----------- | ----------- |
| `is_general` | `isGeneral` | 7,635 of 7,635 | 7,992 of 7,992 |
| `is_developing_contents` | `IsDevelopingContents` | 7,635 of 7,635 | 7,990 of 7,992 |
| `knowledge_type` | `KnowledgeType` | 7,635 of 7,635 | 7,980 of 7,992 |
| `knowledge_level` | `KnowledgeLevel`, an empty cell stored as `5` | 7,635 of 7,635 | 7,974 of 7,992 |
| `acquisition_kr` | `Keyword`, except on `UNKNOWN` cards | 7,259 of 7,259 | 6,969 of 7,619 |
| `position` | `position`, where the cell is set | 1,228 of 1,228 | 1,326 of 1,344 |
| `contents_group_hashes` | `ContentsGroupKey`, one hash per key in sheet order | 7,635 of 7,635 | 7,486 of 7,992 |

How the compiler writes a column:

- `acquisition_kr` is `UNKNOWN` on exactly the cards with `is_developing_contents` `1` (376 on client 1784, 373 on client 3483), whatever their `Keyword` cell holds.
- An empty `position` cell is not stored as zero: 1,162 of the 6,407 such cards on client 1784 hold a position, among them the NPC cards Islin Bartali (`1`) and Igor Bartali (`18`). They come from the card's exploration node, and `position_source` is `3` on all 1,162.
- An empty `ContentsGroupKey` cell is stored as the hash of key `0` alone, as in `characterstatic.dbss`, so `contents_group_count` is never `0`.
- `MainTheme` equals `theme_id` and `Picture` equals `icon_path` on all 7,635 cards of client 1784. The amity and combo columns hold other numbers than the file, because their cells are random, see [Redrawn Values](#redrawn-values): `Hit`, `MinDd` and `MaxDd` equal `interest`, `min_favor` and `max_favor` on 1,205, 1,754 and 1,558 cards, and `BuffType`, `VariedValue`, `ApplyTurn` and `ValidTurn` equal the combo fields on 6,713, 461, 455 and 478.

## Owner Shop Type

`owner_shop_type` is the `shop_type` of the NPC's
[characterfunction.dbss](characterfunction_dbss.md) record. The build copies it when it
links a card to its exploration node: a node whose condition is the card passes on the shop
type of its NPC (checked in the decompiled version 1784 game code). A card without such an NPC keeps
the client's default: `15` on clients 1250 to 1391, `16`
on 1396 to 1892 and `17` from 1897 on. Every card with `position_source` `0` holds the
default. The browser shows the type as
Shop Type, empty for the default.

## Position Source

The values, checked in the decompiled version 1784 game code and against the sheet:

| Value | Meaning |
| ----- | ------- |
| `0` | No position: exactly the cards whose `position` is all zero |
| `1` | The sheet's `position` cell |
| `2` | The sheet's cell does not match the node, which the build logs as an error. On no card of any client checked |
| `3` | The position of the exploration node, or a sheet cell that matches it |

On client 1784 the 1,228 cards with a `position` cell hold `1` (992) or `3` (236).

## Knowledge Type

The sheet's `KnowledgeType` column comment reads "0 : normal, 1: Story". The client Lua fits it: `FromClient_Widget_Alert_NewKnowledge` (`panel_widget_alertarea_renew.luac`) reads `getMentalCardType()` from the static card and files a new card of type `0` under the New Knowledge alert and one of type `1` under `eALERT_NewStoryKnowledge`, which also opens a bubble. The getter name is not the column name, so the link rests on the two values and the word Story in both. Tungrad's Records #1 to #3 (`11521` to `11523`) are type `1`. The browser shows the type as Normal or Story.

## Knowledge Level

`knowledge_level` is not a grade. The sheet's `KnowledgeLevel` column comment (in English in the sheet) reads "Set the level of knowledge. When the map is illuminated in the order set here, the location is displayed as ? on the entire map.", with these values:

| Value | Sheet comment |
| ----- | ------------- |
| `5` (empty cell) | No step (not shown) |
| `0` | When the map is revealed for the first time |
| `1` to `4` | Local reputation level 1 to 4 |

The files agree: every card with a step of `0` to `4` has a position, 2,049 of 2,049 on client 3483 and 1,342 of 1,342 on client 1784, against 1,099 of the 10,555 cards with `5` on client 3483. The world map draws one knowledge marker per card (`FromClient_CreateKnowledge` in `new_worldmap_knowledge.luac`): a card the player has not learned shows the `?` texture and its `getKeyword()` text, which is `acquisition_kr`; a learned card shows its name. The Lua does not pick which cards get a marker, so the steps themselves are not visible there, and the comment does not say what "local reputation" is in game. The Sausan Scout, Sniper and Assassin (`4665` to `4667`) are steps `2`, `3` and `4`. The browser shows the value as Map Step, empty for `5`.

## Knowledge Grades

The S, A+, A, B and C grade of a monster's knowledge is not in this file. It is the player's level on the card: the target name line (`panel_widget_enemygauge_new.luac`) reads `getMentalKnowledge():getCardByKeyRaw(key):getLevel()` and, with the knowledge grade option (`__eKnowledgeGrade`) on, appends the `stringtable.bss` `GAME` text `MENTAL_OBJECTCARD_<level - 1>`: `[ C ]`, `[ B ]`, `[ A ]`, `[ A+ ]` and `[ S ]` for levels `1` to `5`. The pickup message (`nakmessage_renewel.luac`) shows the same level as one of five icons in `knowledge_01.dds`. Every card under the monster themes `10000` to `10399` (the range `acquire.luac` treats as monster knowledge) stores `knowledge_level` `0` or `5`, so the stored field does not set the grade.

## Conversation Rules

How the amity conversation game uses a card, from the decompiled version 1784 server code. The server rolls and scores every turn and the client shows the result. Three rounds I played on client 3561 fit the scoring, the streak average and all three combo cases, see [Three Rounds on the Live Game](#three-rounds-on-the-live-game). The goals and the amity score are unchecked there. The NPC's Interest Level and Favor come from [`npcpersonality.dbss`](npcpersonality_dbss.md#conversation-values).

Each turn plays the card in the next slot of the sign's order. An empty slot is skipped without counting as a fail, but it still counts as a turn for the combos.

```
average = mean of (interest + interest bonus) over this card and the streak before it
success when random(0..99) < average * 100 / NPC interest

on success: gain = max(1, whole part of (favor + favor bonus - NPC favor))
            streak favor += gain
            total += streak favor
on a fail:  the streak, its favor and its average start over, the total stays
```

- `favor` is a whole number rolled from `min_favor` up to, but not including, `max_favor`.
- The chance depends on the whole streak. After cards of interest 43, 32 and 33, a card of interest 1 has the average 27.25 and cannot fail against an NPC interest of 24. The tooltip shows it as 4%.
- A round has one of five goals, picked at random. `n` is the number of cards the player owns of the theme, at most 5:

  | Goal | Target |
  | --- | --- |
  | Free talk | Reached on the first turn |
  | Successes in a row | `1` to `n` |
  | Total | `10 * n` to `30 * n - 1` |
  | Highest streak favor | `20` to `49` |
  | Fails | `1` to `n` |

- A conversation has up to three rounds, and the next one needs a reached goal. A reached goal adds `total + 1` to a score that runs over the rounds, and `score / 10 + 1` amity, rounded down. A missed goal drops the amity of the earlier rounds too.
- The cards of one round can be used again in the next.

### Combo Turns

A combo starts only when its card succeeds, and several add up. For a card in turn `p`, with every slot filled, the server applies it like this:

| Case | Turns with the bonus | After that |
| --- | --- | --- |
| `valid_turn > apply_turn` | `p + apply_turn + 1` to `p + valid_turn` | Back to no bonus |
| `valid_turn = apply_turn` | `p + apply_turn + 1` | Back to no bonus |
| `valid_turn < apply_turn` | None | `varied_value` is subtracted from turn `p + valid_turn + 1` to the end of the round |

In the third case the server takes the bonus away at its end turn without having added it. On client 3561 that is 1,071 of the 2,872 cards with a combo, against 1,100 of the first case and 701 of the second. The client's tooltip and bonus display use `p + apply_turn + 1` to `p + apply_turn + valid_turn` for every card.

### Three Rounds on the Live Game

I played all three rounds with Amerigo (`41013`) on client 3561 on 2026-12-28. In the first his Interest Level was `21` and his Favor `25`. The cards were Constante (`188`), Siuta (`148`), Melissa Brady (`111`) and Karin (`1074`), and his sign plays slots 2 and 3 again in turns 5 and 6. The window calls the total "Accumulated Favor" and the streak favor "Minimum Favor".

| Turn | Card | Total | Streak favor | Gain | Gain by the rules above | Gain without the combo |
| ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | Constante | 1 | 1 | 1 | 1 | 1 |
| 2 | Siuta | 17 | 16 | 15 | 15 | 15 |
| 3 | Melissa Brady | 47 | 30 | 14 | 13 to 16 | 13 to 16 |
| 4 | Karin | 89 | 42 | 12 | 11 to 16 | 19 to 24 |
| 5 | Siuta | 138 | 49 | 7 | 7 | 15 |
| 6 | Melissa Brady | 195 | 57 | 8 | 5 to 8 | 13 to 16 |

- Constante's combo is Favor `8` with `valid_turn` `2` and `apply_turn` `3`, the third case. It takes 8 off every gain from turn 4 to the end, where the tooltip promises 8 more in turns 5 and 6.
- The gains fit the client's own `min_favor` and `max_favor` of all four cards, so the live server used the same numbers here.

In the second round he had `21` and `26`, and Vangelas (`106`) took Constante's place. This card's combo is Favor `6` with `valid_turn` and `apply_turn` both `2`, the second case. All six turns succeeded and the round ended at a total of `260` and a streak favor of `84`. I tried every roll the cards allow at Favor `26`:

| Vangelas's combo | Rolls that end at `260` and `84` |
| --- | --- |
| Favor `6` in turn 4, the rule above | One, with the gains 1, 14, 15, 28, 14 and 12 |
| Favor `6` in turns 4 and 5, the tooltip | None |
| No effect | None |

Karin has interest `1`, so on her own she succeeds in 1 of 21 tries, and with the streak's average always. She succeeded in both rounds, which luck alone gives once in 441 times.

In the third round he had `21` and `25` again. The cards were Ornella (`102`), Siuta, Olivia (`123`) and Melissa Brady. Ornella's combo is Favor `3` with `valid_turn` `4` and `apply_turn` `2`, the first case, so the rule gives turns 4 and 5 and the tooltip turns 4 to 6:

| Turn | Card | Total | Streak favor | Gain | Gain by the rules above | Gain by the tooltip |
| ---: | --- | ---: | ---: | ---: | --- | --- |
| 1 | Ornella | 11 | 11 | 11 | 5 to 12 | 5 to 12 |
| 2 | Siuta | 37 | 26 | 15 | 15 | 15 |
| 3 | Olivia | 83 | 46 | 20 | 20 | 20 |
| 4 | Melissa Brady | 145 | 62 | 16 | 16 to 19 | 16 to 19 |
| 5 | Siuta | 225 | 80 | 18 | 18 | 18 |
| 6 | Olivia | 325 | 100 | 20 | 20 | 23 |

Olivia gains the same 20 in turns 3 and 6, so the combo is over by turn 6.

## Redrawn Values

`interest`, `min_favor`, `max_favor` and the four combo fields change on nearly every card in most client updates: in 283 of 340 steps between the 341 clients I compared from 1286 to 3561. The NPC ranges in `npcpersonality.dbss` change in the same steps. Whether a card has a combo changed on 19 cards in all, and `theme_id` on 197.

The numbers are random. In the `Card_Table` sheet of the version 1784 server datasheets these cells are `RANDBETWEEN` formulas, with bounds that depend on the card's form (`#카드 형태`), a column that is not in the client file. `apply_turn` and `valid_turn` are drawn from `1` to `4` on every card with a combo, apart from each other. Over the 341 clients Ornella (`102`) stayed at `10` to `15` interest, `30` to `35` `min_favor`, `36` to `40` `max_favor` and a combo amount of `1` to `5`, on either stat.

The server never sends a card's values, only the NPC's rolled ones and the bonuses. The game shows the client's own numbers for a card, so equal numbers in the tooltip do not prove that the server uses them.

## Confirmed Examples

Client 3458:

| card_id | LOC Name                | theme_id | min/max favor | interest | combo (type, value, valid, apply) | position                     |
| ------- | ----------------------- | -------- | ------------- | -------- | --------------------------------- | ---------------------------- |
| `15879` | Despair-Consumed Blader | `10087`  | `1` / `8`     | `45`     | Favor, `6`, `1`, `3`              | `0, 0, 0`                    |
| `3001`  | Velia                   | `5101`   | `45` / `49`   | `20`     | none                              | `152611, -7849, 290383`      |
| `15949` | Ynix Remnant            | `355`    | `35` / `37`   | `22`     | none                              | `1115590, 6865, 651513`      |

Combo text checked in game (Ornella on 2026-09-27, the rest through Oliviero on 2026-09-28). Every card's Attributes (Interest Level, Favor range) also equal the stored values exactly:

| card_id | Name | Stored combo (type, value, valid, apply) | Tooltip "Next combo effect" |
| ---: | --- | --- | --- |
| 102 | Ornella | Favor, 4, 3, 1 | After 2 turns, Favor will increase by 4 for 3 turns |
| 6059 | Al Rhundi's Journal | Favor, 1, 3, 2 | After 3 turns, Favor will increase by 1 for 3 turns |
| 6062 | Lazy Soldiers | Favor, 5, 1, 1 | After 2 turns, Favor will increase by 5 for 1 turns |
| 6063 | Cruhorn's Errand | Interest, 3, 3, 1 | After 2 turns, Interest Level will increase by 3 for 3 turns |
| 6075 | Kite Flying | Interest, 3, 3, 1 | After 2 turns, Interest Level will increase by 3 for 3 turns |
| 6080 | Laborers of the Quarry | Favor, 4, 1, 3 | After 4 turns, Favor will increase by 4 for 1 turns |
| 6090 | Melissa's Heart | Interest, 3, 3, 1 | After 2 turns, Interest Level will increase by 3 for 3 turns |
| 6092 | Secret Mission at the Abandoned Fort Site | Interest, 3, 1, 2 | After 3 turns, Interest Level will increase by 3 for 1 turns |
| 6106 | Broken Wagon | Favor, 8, 2, 1 | After 2 turns, Favor will increase by 8 for 2 turns |
| 6122 | Demibeast and Shai | Favor, 8, 1, 4 | After 5 turns, Favor will increase by 8 for 1 turns |

Stored as no combo and shown as "None": `4024` Lost Lamb, `6066` Heidel Church Belfry, `6079` Cannonball Master, `6086` Mine Imps Gone Berserk, `6087` Bloodstained Letter, `6093` Risk Factors Everywhere, `6095` Broken Cannon, `6096` Ornella's taste, `6105` Orcs and Spirits.

## Notes

- `card_id` → LOC `str_type=34`, `str_id1=card_id`; `str_id4` selects name (0), description (1) and acquisition text (2). 12,485 of 12,502 cards have an English name.
- `theme_id` → LOC `str_type=9`, `str_id1=theme_id` → knowledge category name. Read it as a u16: 524 cards have a non-zero byte at `+0x06` or `+0x07`, and reading `+0x04` as a u32 gives values such as `86040` (`0x15018`) that match no theme. With the u16 read, every card's theme lists that card in its `mentaltheme.dbss` entries.
- The three floats are whole numbers. `min_favor <= max_favor` on 12,484 of 12,604 cards in client 3458. In client 3458 the median favor range is 34 to 39 with interest 22 on cards without a combo, and 20 to 26 with interest 30 on the 2,642 cards with one.
- `acquisition_kr` is empty on 651 cards. Whenever LOC has `str_id4=2` for a card, the card also has a non-empty `acquisition_kr` (11,766 cards).
- `characterstatic.dbss` `getknowledge(<id>)` scripts grant 3,556 of the 12,604 cards on client 3458 (`npcsimply.bss` adds none). Most are granted by one NPC or by copies of one NPC with the same name; card `19` "NPC Pathfind Preventive Knowledge" is granted by 352 characters.
- The monsters, NPCs and gathering nodes in [knowledgelearning.dbss](knowledgelearning_dbss.md) table 0 add 506 character links on client 3458, 177 of them for cards no script grants (card `1643` "Rhyolite" from the Rhyolite node `11982`). Learned From merges both indexes, so card `4678` "Helm Tribe Chief Steel Nux" reads `Helm Tribe Chief, Steel Nux`. Its table 1 items fill Learned From Items (card `8579` "Gurnard" from the Gurnard fish `8279`).
- Non-zero positions are on 3,147 cards in client 3458, mostly NPC, barterer and node-manager entries. They use the same world frame as the `exploration.bss` node positions: town cards sit exactly on their node (Olvia `3032`, Calpheon `3177`, Keplan `3176`), and NPC cards sit where the NPC stands (Igor Bartali `18`, Islin Bartali `1` and Marsella `6` are all within about 35 m of the Velia node at `18588, 76647`).
- The index key is not a separate row identifier: it equals `card_id` on every row.
- `contents_group_hashes` holds the same hash as the `characterstatic.dbss` [Contents Groups](characterstatic_dbss.md#contents-groups): the client's string hash of each key written in decimal (key `0` is `0x6016CFF7`). All 277 distinct hashes of client 3483 and all 173 of client 1784 turn back into keys; 2,129 cards of client 3483 hold key `0` alone.
- How the conversation uses the values, per the [Black Desert Foundry, Story Exchange guide](https://www.blackdesertfoundry.com/story-exchange-guide/): a topic (card) has a fixed Interest Level and a Favor range. The NPC rolls its own Interest Level and Favor each conversation (from its `npcpersonality.dbss` ranges). The window then shows values relative to that NPC: Sparking Interest = topic interest / NPC interest (per the guide the chance of a positive reaction, which holds for the first card of a streak, see Conversation Rules), and Interest gained = topic favor minus NPC favor. So the same card shows different numbers with different NPCs (that is how I see it in game, 2026-09-27), and a reading converts back to base values: `interest ≈ sparking × NPC interest`, `favor = interest gained + NPC favor`.
- The guide's example is close to, but not equal to, the stored values: topic Shiel shows Interest Level `11` and Favor `31`-`39`; card `11` stored `10` and `33`-`38` before the 2026-09-27 update. Its NPC, Lorenzo Murray (`40015`), shows Interest `32` and Favor `15`, both inside his stored ranges (`31`-`34`, `15`-`19`).
- The topic tooltip has two parts: **Attributes**, the card's own Interest Level and Favor range, and **Interaction Effect**, the values relative to the current NPC. For Lost Lamb with Oliviero it shows Attributes `23` / `33` ~ `37` and Interaction Effect Sparking Interest `23 (77%)`, Favor `2-6`, which fits the formulas above exactly with Oliviero at Interest Level `30` (23 / 30 = 77%) and Favor `31` (33 - 31 = 2, 37 - 31 = 6).
- The stored Attributes equal what the game shows. On 2026-09-27 I compared readings through Oliviero (`41091`) with the pre-update fixture and found gaps of up to 2 interest and a few favor, but those readings equal client 3458 exactly (for example Lost Lamb `23` / `33`-`37`, stored `21` / `34`-`36` before the update), and so do all 19 cards read on 2026-09-28. The update redrew the cards (see Redrawn Values): Shiel (`11`) is `14` / `34`-`38` in client 3458, `10` / `33`-`38` before it and `11` / `31`-`39` in the 2024 guide above, so older readings (the guide, the tracker dataset below) differ because they come from older patches. Oliviero's own Interest Level stayed at 30 to 31 over several conversations (stored `30`-`34`), and his Favor stayed at `31` (stored `31`-`35`).
- The tooltip is built by `PaGlobal_MentalGame_All:updateTooltipContext` in `luacscript/x64/widget/dialogue/panel_mentalgame_all_1.luac` (Lua 5.1 bytecode, decompiled with unluac). Attributes come from the live conversation card, not from this record: Interest Level is `card:getHit()`, Favor is `card:getMinDD()` ~ `card:getMaxDD()`. The Interaction Effect is `getHit() / npc:getCurrentDV() * 100` (clamped to 0-100) and `getMinDD() - npc:getCurrentPV()` / `getMaxDD() - npc:getCurrentPV()` (clamped at 0), so the NPC's interest is `CurrentDV` and its favor `CurrentPV`. The static record (`card:getStaticStatus()`, this file) is only used for the card key and the combo text: `getBuffType()`, `getApplyTurn()` (shown plus one, "after N turns"), `getValidTurn()` and `getVariedValue()`. The live values equal the stored `interest`, `min_favor` and `max_favor` on every card checked (see the previous note).
- The 62 cards of an amity tracker dataset I collected by hand are readings from other patches: 60 lie inside the bounds their stored values kept over the 341 clients, and 33 equal client 3293 exactly in interest and favor. The two outside are `111` Melissa Brady and `4333` Calpheon Giant Bee.

## Open Questions

### Which End Byte Is New Since Client 2098

A Layout 2 card ends one byte later than a Layout 1 card. All five end bytes are zero on every
card, so the data shows neither what the new u8 is nor whether it sits before or behind
`text_no`. The Lua of the knowledge windows calls the same card getters on clients
2089 and 2098, so none came with the byte.

### Position Meaning

The position is a world point, but which one is not settled. Town and NPC cards sit on their node or NPC (see Notes). The Iliya Island card (`3030`, `159209, -7831, 292072`) sits about 22 m from the Iliya Island node (`1002`, `157320, 290939`), so it marks the island, the exploration source in its acquisition text, and not Igor Bartali in Velia, its amity source. The Velia card (`3001`, `152611, -7849, 290383`) is the odd one: it also sits on Iliya Island, about 47 m from that node, instead of on the Velia node. Among its sources, only Diega (Amity) is on Iliya Island, but Diega's own card (`387`) sits about 72 m from it. On client 1784 the same card stores `10069.5, -6413.13, 74166.3`, its `Card_Table` `position` cell, about 89 m from the Velia node, so the Iliya Island point came with a later client.
