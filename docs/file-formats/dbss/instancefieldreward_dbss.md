# `instancefieldreward.dbss` Format

## Purpose

The rewards of an instance dungeon: per dungeon number a skill to learn,
five reward item groups (`itemmaingroup.bss` keys, one per grade), three
push item slots and a list of related regions. On client 3474 the file has
2 rows, dungeons `199` and `291`, both with the item groups `56001` to
`56005`; `291` lists the regions Moretti Plantation (`62`), Lynch Farm
Ruins (`63`) and Glish Swamp (`37`). Companion
`instancefieldrewardoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                             | Bytes | Records            | Row bytes |
| ------ | -------------- | -------------------------------- | ----- | ------------------ | --------- |
| 2      | 2726 and later | `instancefieldreward.dbss`       | 154   | 2 Row, 6 Push Item | 12        |
| 2      | 2726 and later | `instancefieldrewardoffset.dbss` | 24    | 2 Offset Row       | 10        |
| 1      | 1346 to 2717   | `instancefieldreward.dbss`       | 134   | 6 Push Item, 2 Row | 12        |
| 1      | 1346 to 2717   | `instancefieldrewardoffset.dbss` | 24    | 2 Offset Row       | 10        |

| Layout | File                             | Known          | Unknown    |
| ------ | -------------------------------- | -------------- | ---------- |
| 2      | `instancefieldreward.dbss`       | 154 B (100.0%) | 0 B (0.0%) |
| 2      | `instancefieldrewardoffset.dbss` | 24 B (100.0%)  | 0 B (0.0%) |
| 1      | `instancefieldreward.dbss`       | 134 B (100.0%) | 0 B (0.0%) |
| 1      | `instancefieldrewardoffset.dbss` | 24 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `f7d550d7769d`  |
| 3561   | Layout 2             | `f7d550d7769d`  |
| 3537   | Layout 2             | `f7d550d7769d`  |
| 3483   | Layout 2             | `f7d550d7769d`  |
| 3482   | Layout 2             | `f7d550d7769d`  |
| 3474   | Layout 2             | `f7d550d7769d`  |
| 3473   | Layout 2             | `f7d550d7769d`  |
| 3464   | Layout 2             | `f7d550d7769d`  |
| 3458   | Layout 2             | `f7d550d7769d`  |
| 3454   | Layout 2             | `f7d550d7769d`  |
| 3444   | Layout 2             | `f7d550d7769d`  |
| 3435   | Layout 2             | `f7d550d7769d`  |
| 3426   | Layout 2             | `f7d550d7769d`  |
| 3418   | Layout 2             | `f7d550d7769d`  |
| 3412   | Layout 2             | `f7d550d7769d`  |
| 3402   | Layout 2             | `f7d550d7769d`  |
| 3396   | Layout 2             | `f7d550d7769d`  |
| 3387   | Layout 2             | `f7d550d7769d`  |
| 3381   | Layout 2             | `f7d550d7769d`  |
| 3373   | Layout 2             | `f7d550d7769d`  |
| 3364   | Layout 2             | `f7d550d7769d`  |
| 3356   | Layout 2             | `f7d550d7769d`  |
| 3349   | Layout 2             | `f7d550d7769d`  |
| 3342   | Layout 2             | `f7d550d7769d`  |
| 3335   | Layout 2             | `f7d550d7769d`  |
| 3326   | Layout 2             | `f7d550d7769d`  |
| 3321   | Layout 2             | `f7d550d7769d`  |
| 3314   | Layout 2             | `f7d550d7769d`  |
| 3303   | Layout 2             | `f7d550d7769d`  |
| 3302   | Layout 2             | `f7d550d7769d`  |
| 3293   | Layout 2             | `f7d550d7769d`  |
| 3283   | Layout 2             | `f7d550d7769d`  |
| 3275   | Layout 2             | `f7d550d7769d`  |
| 3267   | Layout 2             | `f7d550d7769d`  |
| 3258   | Layout 2             | `f7d550d7769d`  |
| 3251   | Layout 2             | `f7d550d7769d`  |
| 3242   | Layout 2             | `f7d550d7769d`  |
| 3235   | Layout 2             | `f7d550d7769d`  |
| 3229   | Layout 2             | `f7d550d7769d`  |
| 3212   | Layout 2             | `f7d550d7769d`  |
| 3203   | Layout 2             | `f7d550d7769d`  |
| 3193   | Layout 2             | `f7d550d7769d`  |
| 3186   | Layout 2             | `f7d550d7769d`  |
| 3177   | Layout 2             | `f7d550d7769d`  |
| 3169   | Layout 2             | `f7d550d7769d`  |
| 3158   | Layout 2             | `f7d550d7769d`  |
| 3151   | Layout 2             | `f7d550d7769d`  |
| 3144   | Layout 2             | `f7d550d7769d`  |
| 3133   | Layout 2             | `f7d550d7769d`  |
| 3125   | Layout 2             | `f7d550d7769d`  |
| 3118   | Layout 2             | `f7d550d7769d`  |
| 3111   | Layout 2             | `f7d550d7769d`  |
| 3103   | Layout 2             | `f7d550d7769d`  |
| 3095   | Layout 2             | `f7d550d7769d`  |
| 3086   | Layout 2             | `f7d550d7769d`  |
| 3072   | Layout 2             | `f7d550d7769d`  |
| 3062   | Layout 2             | `f7d550d7769d`  |
| 3052   | Layout 2             | `f7d550d7769d`  |
| 3045   | Layout 2             | `f7d550d7769d`  |
| 3037   | Layout 2             | `f7d550d7769d`  |
| 3030   | Layout 2             | `f7d550d7769d`  |
| 3021   | Layout 2             | `f7d550d7769d`  |
| 3012   | Layout 2             | `f7d550d7769d`  |
| 3002   | Layout 2             | `f7d550d7769d`  |
| 2995   | Layout 2             | `f7d550d7769d`  |
| 2987   | Layout 2             | `f7d550d7769d`  |
| 2978   | Layout 2             | `f7d550d7769d`  |
| 2970   | Layout 2             | `f7d550d7769d`  |
| 2959   | Layout 2             | `f7d550d7769d`  |
| 2951   | Layout 2             | `f7d550d7769d`  |
| 2942   | Layout 2             | `f7d550d7769d`  |
| 2935   | Layout 2             | `f7d550d7769d`  |
| 2932   | Layout 2             | `f7d550d7769d`  |
| 2923   | Layout 2             | `f7d550d7769d`  |
| 2919   | Layout 2             | `f7d550d7769d`  |
| 2907   | Layout 2             | `f7d550d7769d`  |
| 2900   | Layout 2             | `f7d550d7769d`  |
| 2891   | Layout 2             | `f7d550d7769d`  |
| 2882   | Layout 2             | `f7d550d7769d`  |
| 2872   | Layout 2             | `f7d550d7769d`  |
| 2863   | Layout 2             | `f7d550d7769d`  |
| 2855   | Layout 2             | `f7d550d7769d`  |
| 2849   | Layout 2             | `f7d550d7769d`  |
| 2844   | Layout 2             | `f7d550d7769d`  |
| 2834   | Layout 2             | `f7d550d7769d`  |
| 2825   | Layout 2             | `f7d550d7769d`  |
| 2819   | Layout 2             | `f7d550d7769d`  |
| 2811   | Layout 2             | `f7d550d7769d`  |
| 2803   | Layout 2             | `f7d550d7769d`  |
| 2794   | Layout 2             | `f7d550d7769d`  |
| 2783   | Layout 2             | `f7d550d7769d`  |
| 2774   | Layout 2             | `f7d550d7769d`  |
| 2765   | Layout 2             | `f7d550d7769d`  |
| 2756   | Layout 2             | `f7d550d7769d`  |
| 2750   | Layout 2             | `f7d550d7769d`  |
| 2743   | Layout 2             | `f7d550d7769d`  |
| 2736   | Layout 2             | `f7d550d7769d`  |
| 2726   | Layout 2             | `f7d550d7769d`  |
| 2717   | Layout 1             | `f7d550d7769d`  |
| 2709   | Layout 1             | `f7d550d7769d`  |
| 2703   | Layout 1             | `f7d550d7769d`  |
| 2695   | Layout 1             | `f7d550d7769d`  |
| 2684   | Layout 1             | `f7d550d7769d`  |
| 2672   | Layout 1             | `f7d550d7769d`  |
| 2665   | Layout 1             | `f7d550d7769d`  |
| 2657   | Layout 1             | `f7d550d7769d`  |
| 2649   | Layout 1             | `f7d550d7769d`  |
| 2644   | Layout 1             | `f7d550d7769d`  |
| 2637   | Layout 1             | `f7d550d7769d`  |
| 2629   | Layout 1             | `f7d550d7769d`  |
| 2619   | Layout 1             | `f7d550d7769d`  |
| 2612   | Layout 1             | `f7d550d7769d`  |
| 2606   | Layout 1             | `f7d550d7769d`  |
| 2602   | Layout 1             | `f7d550d7769d`  |
| 2601   | Layout 1             | `f7d550d7769d`  |
| 2592   | Layout 1             | `f7d550d7769d`  |
| 2583   | Layout 1             | `f7d550d7769d`  |
| 2575   | Layout 1             | `f7d550d7769d`  |
| 2567   | Layout 1             | `f7d550d7769d`  |
| 2560   | Layout 1             | `f7d550d7769d`  |
| 2553   | Layout 1             | `f7d550d7769d`  |
| 2545   | Layout 1             | `f7d550d7769d`  |
| 2538   | Layout 1             | `f7d550d7769d`  |
| 2529   | Layout 1             | `f7d550d7769d`  |
| 2519   | Layout 1             | `f7d550d7769d`  |
| 2513   | Layout 1             | `f7d550d7769d`  |
| 2510   | Layout 1             | `f7d550d7769d`  |
| 2507   | Layout 1             | `f7d550d7769d`  |
| 2503   | Layout 1             | `f7d550d7769d`  |
| 2498   | Layout 1             | `f7d550d7769d`  |
| 2492   | Layout 1             | `f7d550d7769d`  |
| 2487   | Layout 1             | `f7d550d7769d`  |
| 2480   | Layout 1             | `f7d550d7769d`  |
| 2474   | Layout 1             | `f7d550d7769d`  |
| 2468   | Layout 1             | `f7d550d7769d`  |
| 2460   | Layout 1             | `f7d550d7769d`  |
| 2453   | Layout 1             | `f7d550d7769d`  |
| 2444   | Layout 1             | `f7d550d7769d`  |
| 2438   | Layout 1             | `f7d550d7769d`  |
| 2434   | Layout 1             | `f7d550d7769d`  |
| 2429   | Layout 1             | `f7d550d7769d`  |
| 2421   | Layout 1             | `f7d550d7769d`  |
| 2414   | Layout 1             | `f7d550d7769d`  |
| 2407   | Layout 1             | `f7d550d7769d`  |
| 2401   | Layout 1             | `f7d550d7769d`  |
| 2397   | Layout 1             | `f7d550d7769d`  |
| 2393   | Layout 1             | `f7d550d7769d`  |
| 2384   | Layout 1             | `f7d550d7769d`  |
| 2378   | Layout 1             | `f7d550d7769d`  |
| 2372   | Layout 1             | `f7d550d7769d`  |
| 2358   | Layout 1             | `f7d550d7769d`  |
| 2352   | Layout 1             | `f7d550d7769d`  |
| 2347   | Layout 1             | `f7d550d7769d`  |
| 2343   | Layout 1             | `f7d550d7769d`  |
| 2335   | Layout 1             | `f7d550d7769d`  |
| 2327   | Layout 1             | `f7d550d7769d`  |
| 2324   | Layout 1             | `f7d550d7769d`  |
| 2319   | Layout 1             | `f7d550d7769d`  |
| 2313   | Layout 1             | `f7d550d7769d`  |
| 2308   | Layout 1             | `f7d550d7769d`  |
| 2302   | Layout 1             | `f7d550d7769d`  |
| 2295   | Layout 1             | `f7d550d7769d`  |
| 2290   | Layout 1             | `f7d550d7769d`  |
| 2284   | Layout 1             | `f7d550d7769d`  |
| 2276   | Layout 1             | `f7d550d7769d`  |
| 2269   | Layout 1             | `f7d550d7769d`  |
| 2259   | Layout 1             | `f7d550d7769d`  |
| 2250   | Layout 1             | `f7d550d7769d`  |
| 2243   | Layout 1             | `f7d550d7769d`  |
| 2235   | Layout 1             | `f7d550d7769d`  |
| 2229   | Layout 1             | `f7d550d7769d`  |
| 2224   | Layout 1             | `f7d550d7769d`  |
| 2218   | Layout 1             | `f7d550d7769d`  |
| 2215   | Layout 1             | `f7d550d7769d`  |
| 2207   | Layout 1             | `f7d550d7769d`  |
| 2203   | Layout 1             | `f7d550d7769d`  |
| 2196   | Layout 1             | `f7d550d7769d`  |
| 2192   | Layout 1             | `f7d550d7769d`  |
| 2189   | Layout 1             | `f7d550d7769d`  |
| 2183   | Layout 1             | `f7d550d7769d`  |
| 2179   | Layout 1             | `f7d550d7769d`  |
| 2171   | Layout 1             | `f7d550d7769d`  |
| 2163   | Layout 1             | `f7d550d7769d`  |
| 2156   | Layout 1             | `f7d550d7769d`  |
| 2151   | Layout 1             | `f7d550d7769d`  |
| 2147   | Layout 1             | `f7d550d7769d`  |
| 2142   | Layout 1             | `f7d550d7769d`  |
| 2138   | Layout 1             | `f7d550d7769d`  |
| 2134   | Layout 1             | `f7d550d7769d`  |
| 2130   | Layout 1             | `f7d550d7769d`  |
| 2122   | Layout 1             | `f7d550d7769d`  |
| 2107   | Layout 1             | `f7d550d7769d`  |
| 2098   | Layout 1             | `f7d550d7769d`  |
| 2089   | Layout 1             | `f7d550d7769d`  |
| 2081   | Layout 1             | `f7d550d7769d`  |
| 2073   | Layout 1             | `f7d550d7769d`  |
| 2067   | Layout 1             | `f7d550d7769d`  |
| 2063   | Layout 1             | `f7d550d7769d`  |
| 2059   | Layout 1             | `f7d550d7769d`  |
| 2052   | Layout 1             | `f7d550d7769d`  |
| 2044   | Layout 1             | `f7d550d7769d`  |
| 2039   | Layout 1             | `f7d550d7769d`  |
| 2032   | Layout 1             | `f7d550d7769d`  |
| 2025   | Layout 1             | `f7d550d7769d`  |
| 2011   | Layout 1             | `f7d550d7769d`  |
| 2005   | Layout 1             | `f7d550d7769d`  |
| 2000   | Layout 1             | `f7d550d7769d`  |
| 1996   | Layout 1             | `f7d550d7769d`  |
| 1991   | Layout 1             | `f7d550d7769d`  |
| 1985   | Layout 1             | `f7d550d7769d`  |
| 1980   | Layout 1             | `f7d550d7769d`  |
| 1969   | Layout 1             | `f7d550d7769d`  |
| 1964   | Layout 1             | `f7d550d7769d`  |
| 1958   | Layout 1             | `f7d550d7769d`  |
| 1950   | Layout 1             | `f7d550d7769d`  |
| 1945   | Layout 1             | `f7d550d7769d`  |
| 1937   | Layout 1             | `f7d550d7769d`  |
| 1933   | Layout 1             | `f7d550d7769d`  |
| 1927   | Layout 1             | `f7d550d7769d`  |
| 1921   | Layout 1             | `f7d550d7769d`  |
| 1914   | Layout 1             | `f7d550d7769d`  |
| 1908   | Layout 1             | `f7d550d7769d`  |
| 1897   | Layout 1             | `f7d550d7769d`  |
| 1892   | Layout 1             | `f7d550d7769d`  |
| 1886   | Layout 1             | `f7d550d7769d`  |
| 1881   | Layout 1             | `f7d550d7769d`  |
| 1871   | Layout 1             | `f7d550d7769d`  |
| 1866   | Layout 1             | `f7d550d7769d`  |
| 1862   | Layout 1             | `f7d550d7769d`  |
| 1854   | Layout 1             | `f7d550d7769d`  |
| 1846   | Layout 1             | `f7d550d7769d`  |
| 1838   | Layout 1             | `f7d550d7769d`  |
| 1832   | Layout 1             | `f7d550d7769d`  |
| 1826   | Layout 1             | `f7d550d7769d`  |
| 1822   | Layout 1             | `f7d550d7769d`  |
| 1818   | Layout 1             | `f7d550d7769d`  |
| 1804   | Layout 1             | `f7d550d7769d`  |
| 1794   | Layout 1             | `f7d550d7769d`  |
| 1790   | Layout 1             | `f7d550d7769d`  |
| 1784   | Layout 1             | `f7d550d7769d`  |
| 1774   | Layout 1             | `f7d550d7769d`  |
| 1771   | Layout 1             | `f7d550d7769d`  |
| 1762   | Layout 1             | `f7d550d7769d`  |
| 1759   | Layout 1             | `f7d550d7769d`  |
| 1754   | Layout 1             | `f7d550d7769d`  |
| 1749   | Layout 1             | `f7d550d7769d`  |
| 1743   | Layout 1             | `f7d550d7769d`  |
| 1737   | Layout 1             | `f7d550d7769d`  |
| 1731   | Layout 1             | `f7d550d7769d`  |
| 1725   | Layout 1             | `f7d550d7769d`  |
| 1717   | Layout 1             | `f7d550d7769d`  |
| 1710   | Layout 1             | `f7d550d7769d`  |
| 1704   | Layout 1             | `f7d550d7769d`  |
| 1698   | Layout 1             | `f7d550d7769d`  |
| 1690   | Layout 1             | `f7d550d7769d`  |
| 1685   | Layout 1             | `f7d550d7769d`  |
| 1680   | Layout 1             | `f7d550d7769d`  |
| 1674   | Layout 1             | `f7d550d7769d`  |
| 1668   | Layout 1             | `f7d550d7769d`  |
| 1659   | Layout 1             | `f7d550d7769d`  |
| 1649   | Layout 1             | `f7d550d7769d`  |
| 1642   | Layout 1             | `f7d550d7769d`  |
| 1636   | Layout 1             | `f7d550d7769d`  |
| 1628   | Layout 1             | `f7d550d7769d`  |
| 1622   | Layout 1             | `f7d550d7769d`  |
| 1614   | Layout 1             | `f7d550d7769d`  |
| 1608   | Layout 1             | `f7d550d7769d`  |
| 1602   | Layout 1             | `f7d550d7769d`  |
| 1598   | Layout 1             | `f7d550d7769d`  |
| 1594   | Layout 1             | `f7d550d7769d`  |
| 1590   | Layout 1             | `f7d550d7769d`  |
| 1587   | Layout 1             | `f7d550d7769d`  |
| 1584   | Layout 1             | `f7d550d7769d`  |
| 1579   | Layout 1             | `f7d550d7769d`  |
| 1572   | Layout 1             | `f7d550d7769d`  |
| 1565   | Layout 1             | `f7d550d7769d`  |
| 1559   | Layout 1             | `f7d550d7769d`  |
| 1554   | Layout 1             | `f7d550d7769d`  |
| 1547   | Layout 1             | `f7d550d7769d`  |
| 1537   | Layout 1             | `f7d550d7769d`  |
| 1529   | Layout 1             | `f7d550d7769d`  |
| 1524   | Layout 1             | `f7d550d7769d`  |
| 1519   | Layout 1             | `f7d550d7769d`  |
| 1509   | Layout 1             | `f7d550d7769d`  |
| 1506   | Layout 1             | `f7d550d7769d`  |
| 1504   | Layout 1             | `f7d550d7769d`  |
| 1500   | Layout 1             | `f7d550d7769d`  |
| 1493   | Layout 1             | `f7d550d7769d`  |
| 1489   | Layout 1             | `f7d550d7769d`  |
| 1485   | Layout 1             | `f7d550d7769d`  |
| 1481   | Layout 1             | `f7d550d7769d`  |
| 1474   | Layout 1             | `f7d550d7769d`  |
| 1466   | Layout 1             | `f7d550d7769d`  |
| 1462   | Layout 1             | `f7d550d7769d`  |
| 1459   | Layout 1             | `f7d550d7769d`  |
| 1453   | Layout 1             | `f7d550d7769d`  |
| 1450   | Layout 1             | `f7d550d7769d`  |
| 1445   | Layout 1             | `f7d550d7769d`  |
| 1439   | Layout 1             | `f7d550d7769d`  |
| 1433   | Layout 1             | `f7d550d7769d`  |
| 1430   | Layout 1             | `f7d550d7769d`  |
| 1426   | Layout 1             | `f7d550d7769d`  |
| 1421   | Layout 1             | `f7d550d7769d`  |
| 1417   | Layout 1             | `f7d550d7769d`  |
| 1416   | Layout 1             | `f7d550d7769d`  |
| 1409   | Layout 1             | `f7d550d7769d`  |
| 1405   | Layout 1             | `f7d550d7769d`  |
| 1401   | Layout 1             | `f7d550d7769d`  |
| 1396   | Layout 1             | `f7d550d7769d`  |
| 1391   | Layout 1             | `f7d550d7769d`  |
| 1390   | Layout 1             | `f7d550d7769d`  |
| 1386   | Layout 1             | `f7d550d7769d`  |
| 1381   | Layout 1             | `f7d550d7769d`  |
| 1379   | Layout 1             | `f7d550d7769d`  |
| 1372   | Layout 1             | `f7d550d7769d`  |
| 1366   | Layout 1             | `f7d550d7769d`  |
| 1364   | Layout 1             | `f7d550d7769d`  |
| 1363   | Layout 1             | `f7d550d7769d`  |
| 1360   | Layout 1             | `f7d550d7769d`  |
| 1358   | Layout 1             | `f7d550d7769d`  |
| 1355   | Layout 1             | `f7d550d7769d`  |
| 1351   | Layout 1             | `f7d550d7769d`  |
| 1348   | Layout 1             | `f7d550d7769d`  |
| 1346   | Layout 1             | `f7d550d7769d`  |
| 1341   | No documented layout | `f7d550d7769d`  |
| 1340   | No documented layout | `f7d550d7769d`  |
| 1338   | No documented layout | `f7d550d7769d`  |
| 1335   | No documented layout | `f7d550d7769d`  |
| 1333   | No documented layout | `f7d550d7769d`  |
| 1329   | No documented layout | `f7d550d7769d`  |
| 1327   | No documented layout | `f7d550d7769d`  |
| 1324   | No documented layout | `f7d550d7769d`  |
| 1321   | No documented layout | `f7d550d7769d`  |
| 1319   | No documented layout | `f7d550d7769d`  |
| 1318   | No documented layout | `f7d550d7769d`  |
| 1316   | No documented layout | `f7d550d7769d`  |
| 1313   | No documented layout | `f7d550d7769d`  |
| 1311   | No documented layout | `f7d550d7769d`  |
| 1309   | No documented layout | `f7d550d7769d`  |
| 1304   | No documented layout | `f7d550d7769d`  |
| 1292   | No documented layout | `f7d550d7769d`  |
| 1286   | No documented layout | `f7d550d7769d`  |
| 1280   | No documented layout | `f7d550d7769d`  |
| 1276   | No documented layout | `f7d550d7769d`  |
| 1267   | No file              | `f7d550d7769d`  |
| 1261   | No file              | `f7d550d7769d`  |
| 1256   | No file              | `f7d550d7769d`  |
| 1250   | No file              | `f7d550d7769d`  |
| 1246   | No file              | `f7d550d7769d`  |
| 1239   | No file              | `f7d550d7769d`  |
| 1230   | No file              | `f7d550d7769d`  |
| 1226   | No file              | `f7d550d7769d`  |
| 1220   | No file              | `f7d550d7769d`  |
| 1217   | No file              | `f7d550d7769d`  |
| 1211   | No file              | `f7d550d7769d`  |
| 1210   | No file              | `f7d550d7769d`  |
| 1208   | No file              | `f7d550d7769d`  |
| 1203   | No file              | `f7d550d7769d`  |
| 1197   | No file              | `f7d550d7769d`  |
| 1194   | No file              | `f7d550d7769d`  |
| 1192   | No file              | `f7d550d7769d`  |
| 1187   | No file              | `f7d550d7769d`  |
| 1183   | No file              | `f7d550d7769d`  |
| 1177   | No file              | `f7d550d7769d`  |
| 1173   | No file              | `f7d550d7769d`  |
| 1167   | No file              | `f7d550d7769d`  |
| 1164   | No file              | `f7d550d7769d`  |
| 1156   | No file              | `f7d550d7769d`  |
| 1149   | No file              | `f7d550d7769d`  |
| 1144   | No file              | `f7d550d7769d`  |
| 1137   | No file              | `f7d550d7769d`  |
| 1132   | No file              | `f7d550d7769d`  |
| 1127   | No file              | `f7d550d7769d`  |
| 1122   | No file              | `f7d550d7769d`  |
| 1118   | No file              | `f7d550d7769d`  |
| 1114   | No file              | `f7d550d7769d`  |
| 1109   | No file              | `f7d550d7769d`  |
| 1102   | No file              | `f7d550d7769d`  |
| 1096   | No file              | `f7d550d7769d`  |
| 1088   | No file              | `f7d550d7769d`  |
| 1081   | No file              | `f7d550d7769d`  |
| 1076   | No file              | `f7d550d7769d`  |
| 1069   | No file              | `f7d550d7769d`  |
| 1064   | No file              | `f7d550d7769d`  |
| 1058   | No file              | `f7d550d7769d`  |
| 1051   | No file              | `f7d550d7769d`  |
| 1044   | No file              | `f7d550d7769d`  |
| 1036   | No file              | `f7d550d7769d`  |
| 1026   | No file              | `f7d550d7769d`  |
| 1016   | No file              | `f7d550d7769d`  |
| 1009   | No file              | `f7d550d7769d`  |
| 1005   | No file              | `f7d550d7769d`  |
| 1000   | No file              | `f7d550d7769d`  |
| 998    | No file              | `f7d550d7769d`  |
| 990    | No file              | `f7d550d7769d`  |
| 979    | No file              | `f7d550d7769d`  |
| 972    | No file              | `f7d550d7769d`  |
| 963    | No file              | `f7d550d7769d`  |
| 955    | No file              | `f7d550d7769d`  |
| 946    | No file              | `f7d550d7769d`  |
| 938    | No file              | `f7d550d7769d`  |
| 927    | No file              | `f7d550d7769d`  |
| 911    | No file              | `f7d550d7769d`  |
| 904    | No file              | `f7d550d7769d`  |
| 899    | No file              | `f7d550d7769d`  |
| 894    | No file              | `f7d550d7769d`  |
| 885    | No file              | `f7d550d7769d`  |
| 879    | No file              | `f7d550d7769d`  |
| 872    | No file              | `f7d550d7769d`  |
| 864    | No file              | `f7d550d7769d`  |
| 855    | No file              | `f7d550d7769d`  |
| 853    | No file              | `f7d550d7769d`  |
| 845    | No file              | `f7d550d7769d`  |
| 837    | No file              | `f7d550d7769d`  |
| 829    | No file              | `f7d550d7769d`  |
| 822    | No file              | `f7d550d7769d`  |
| 814    | No file              | `f7d550d7769d`  |
| 805    | No file              | `f7d550d7769d`  |
| 794    | No file              | `f7d550d7769d`  |
| 787    | No file              | `f7d550d7769d`  |
| 780    | No file              | `f7d550d7769d`  |
| 771    | No file              | `f7d550d7769d`  |
| 760    | No file              | `f7d550d7769d`  |
| 748    | No file              | `f7d550d7769d`  |
| 741    | No file              | `f7d550d7769d`  |
| 736    | No file              | `f7d550d7769d`  |
| 731    | No file              | `f7d550d7769d`  |
| 723    | No file              | `f7d550d7769d`  |
| 711    | No file              | `f7d550d7769d`  |
| 707    | No file              | `f7d550d7769d`  |
| 697    | No file              | `f7d550d7769d`  |
| 689    | No file              | `f7d550d7769d`  |
| 683    | No file              | `f7d550d7769d`  |
| 678    | No file              | `f7d550d7769d`  |
| 670    | No file              | `f7d550d7769d`  |
| 661    | No file              | `f7d550d7769d`  |
| 656    | No file              | `f7d550d7769d`  |
| 652    | No file              | `f7d550d7769d`  |
| 643    | No file              | `f7d550d7769d`  |
| 637    | No file              | `f7d550d7769d`  |
| 630    | No file              | `f7d550d7769d`  |
| 627    | No file              | `f7d550d7769d`  |
| 621    | No file              | `f7d550d7769d`  |
| 617    | No file              | `f7d550d7769d`  |
| 615    | No file              | `f7d550d7769d`  |
| 606    | No file              | `f7d550d7769d`  |
| 599    | No file              | `f7d550d7769d`  |
| 592    | No file              | `f7d550d7769d`  |
| 586    | No file              | `f7d550d7769d`  |
| 577    | No file              | `f7d550d7769d`  |
| 569    | No file              | `f7d550d7769d`  |
| 561    | No file              | `f7d550d7769d`  |
| 554    | No file              | `f7d550d7769d`  |
| 542    | No file              | `f7d550d7769d`  |
| 532    | No file              | `f7d550d7769d`  |
| 531    | No file              | `f7d550d7769d`  |
| 526    | No file              | `f7d550d7769d`  |
| 521    | No file              | `f7d550d7769d`  |
| 517    | No file              | `f7d550d7769d`  |
| 510    | No file              | `f7d550d7769d`  |
| 508    | No file              | `f7d550d7769d`  |
| 504    | No file              | `f7d550d7769d`  |
| 497    | No file              | `f7d550d7769d`  |
| 491    | No file              | `f7d550d7769d`  |
| 485    | No file              | `f7d550d7769d`  |
| 478    | No file              | `f7d550d7769d`  |
| 472    | No file              | `f7d550d7769d`  |
| 466    | No file              | `f7d550d7769d`  |
| 457    | No file              | `f7d550d7769d`  |
| 452    | No file              | `f7d550d7769d`  |
| 449    | No file              | `f7d550d7769d`  |
| 435    | No file              | `f7d550d7769d`  |

<!-- versions:end -->

## Companion Files

| File                             | Required | Role                                                                     |
| -------------------------------- | -------- | ------------------------------------------------------------------------ |
| `instancefieldrewardoffset.dbss` | Optional | `instance_dungeon_no -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`            | Optional | Region names (LOC type 17)                                               |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 36 bytes + push items and regions)

| Offset                 | Type                        | Field                   | Notes                                                       |
| ---------------------- | --------------------------- | ----------------------- | ----------------------------------------------------------- |
| `+0x00`                | u16                         | instance_dungeon_no     | Row key                                                     |
| `+0x02`                | u16                         | instance_dungeon_no_dup | Equal to `instance_dungeon_no`; the offset file points here |
| `+0x04`                | u32                         | learn_skill             | Skill key `skill_no << 16 \| level`, level `1`; `0` (no skill) on both rows of clients 1784 and 3474 |
| `+0x08`                | u32[5]                      | item_groups             | `itemmaingroup.bss` keys, the sheet's `Grade1` to `Grade5`   |
| `+0x1C`                | u32                         | push_item_count         | `3` on both rows                                            |
| `+0x20`                | Push Item[push_item_count]  | push_items              | See Push Item                                               |
| `push_items+0x00`      | u32                         | related_region_count    | Number of regions                                           |
| `push_items+0x04`      | u16[related_region_count]   | related_regions         | `regioninfo.bss` region keys, the sheet's `RegionNo`        |

### Push Item (12 bytes)

| Offset  | Type | Field      | Notes                                       |
| ------- | ---- | ---------- | ------------------------------------------- |
| `+0x00` | u32  | item_key   | `enchant << 24 \| item_id`; `0` in every slot of clients 1784 and 3474 |
| `+0x04` | i64  | item_count | `0` in every slot of clients 1784 and 3474  |

### `instancefieldrewardoffset.dbss`

Bare offset table into `instancefieldreward.dbss` (no PABR magic, no
trailer).

| Offset  | Type              | Field | Notes                                        |
| ------- | ----------------- | ----- | -------------------------------------------- |
| `+0x00` | u32               | count | Equals the `instancefieldreward.dbss` count  |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                               |

### Offset Row (10 bytes)

| Offset  | Type | Field               | Notes                                                         |
| ------- | ---- | ------------------- | ------------------------------------------------------------- |
| `+0x00` | u16  | instance_dungeon_no | Key of the row it points at                                   |
| `+0x02` | u32  | data_offset         | Row start + 2, at `instance_dungeon_no_dup`                   |
| `+0x06` | u32  | data_size           | The row without its leading `instance_dungeon_no`             |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. On clients
1784 and 3474 every index row points at the row with its key.

## Layout 1

Client 1784 stores the five item groups as u16.

### Row (variable: 26 bytes + push items and regions)

| Offset            | Type                       | Field                   | Notes |
| ----------------- | -------------------------- | ----------------------- | ----- |
| `+0x00`           | u16                        | instance_dungeon_no     |       |
| `+0x02`           | u16                        | instance_dungeon_no_dup |       |
| `+0x04`           | u32                        | learn_skill             |       |
| `+0x08`           | u16[5]                     | item_groups             |       |
| `+0x12`           | u32                        | push_item_count         |       |
| `+0x16`           | Push Item[push_item_count] | push_items              |       |
| `push_items+0x00` | u32                        | related_region_count    |       |
| `push_items+0x04` | u16[related_region_count]  | related_regions         |       |

## Field Names

The 2016 client's debug symbols have `gc::InstanceFieldRewardStaticStatus`
as `_fieldNo` (short), `_itemGroupList` (5 u16 keys), resolved pointers, a
`_pushItemStaticList` of 3 `gc::ItemStaticInformation`, `_learnSkillKey` and
`_relatedRegion` (a vector of u16 region keys). The `Instance_Reward` sheet
of the version 1784 server datasheets has the columns `InstanceDundeonNo`
(sic), `LearnSkill`, `RegionNo`, `PushItem1` to `PushItem3` and `Grade1` to
`Grade5`. Its 2 rows match the client 1784 file on both keys: `LearnSkill`
and the push items are empty (`0`), `Grade1` to `Grade5` are `56001` to
`56005`, and `RegionNo` of `291` is `62, 63, 37`. The u32 before the item
groups is `LearnSkill` by the 2016 member list, and the decompiled version
1784 server code confirms it: its sheet loader stores the column as
`LearnSkill << 16 | 1`. The file moves it ahead of the groups.

The same loader splits each `PushItem1` to `PushItem3` cell at the commas
into an item, an enchantment level and a count. It keeps 16 bits of the item
ID, packs the level into the top byte, stores the count as an i64 and stops at
the first empty cell. The names `item_key` and `item_count` rest on that code
alone, since every stored slot is `0`.

## Notes

- `199` and `291` are not keys of `instancefield.dbss`,
  `instancefieldmapinfo.bss` or `fieldinfo.bss` on client 3474.

## Open Questions

### What the Dungeon Number Keys

`InstanceDundeonNo` `199` and `291` match no key of the instance field,
instance field map or field tables. Which content the two reward rows
belong to is open.
