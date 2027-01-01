# `restrictcontentsregion.dbss` Format

## Purpose

The functions a region turns off: per region key one flag each for the
maid, the world map, character change, muster, camp, compass, item map,
minimap and gather up. The client Lua asks for them by region with
`ToClient_RestrictContentsByRegion(__eRestrictContentsType_WorldMap)` (the
world map, minimap and family character list) and
`__eRestrictContentsType_Maid` (the maid list). On client 3474 the 48 rows
are regions such as Orze's Garden (`1550`), Syca's Garden (`1102`) and
Vaha's Cradle (`1078`). Companion `restrictcontentsregionoffset.dbss` lists
where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records       | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | ------------- | --------- |
| 2      | 1794 and later | `restrictcontentsregion.dbss`       | 628   | 48 Row        | 13        |
| 2      | 1794 and later | `restrictcontentsregionoffset.dbss` | 484   | 48 Offset Row | 10        |
| 1      | 1602 to 1790   | `restrictcontentsregion.dbss`       | 292   | 24 Row        | 12        |
| 1      | 1602 to 1790   | `restrictcontentsregionoffset.dbss` | 244   | 24 Offset Row | 10        |

| Layout | File                                | Known          | Unknown    |
| ------ | ----------------------------------- | -------------- | ---------- |
| 2      | `restrictcontentsregion.dbss`       | 628 B (100.0%) | 0 B (0.0%) |
| 2      | `restrictcontentsregionoffset.dbss` | 484 B (100.0%) | 0 B (0.0%) |
| 1      | `restrictcontentsregion.dbss`       | 292 B (100.0%) | 0 B (0.0%) |
| 1      | `restrictcontentsregionoffset.dbss` | 244 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `a0f6e81fe155`  |
| 3561   | Layout 2             | `a0f6e81fe155`  |
| 3537   | Layout 2             | `a0f6e81fe155`  |
| 3483   | Layout 2             | `a0f6e81fe155`  |
| 3482   | Layout 2             | `a0f6e81fe155`  |
| 3474   | Layout 2             | `a0f6e81fe155`  |
| 3473   | Layout 2             | `a0f6e81fe155`  |
| 3464   | Layout 2             | `a0f6e81fe155`  |
| 3458   | Layout 2             | `a0f6e81fe155`  |
| 3454   | Layout 2             | `a0f6e81fe155`  |
| 3444   | Layout 2             | `a0f6e81fe155`  |
| 3435   | Layout 2             | `a0f6e81fe155`  |
| 3426   | Layout 2             | `a0f6e81fe155`  |
| 3418   | Layout 2             | `a0f6e81fe155`  |
| 3412   | Layout 2             | `a0f6e81fe155`  |
| 3402   | Layout 2             | `a0f6e81fe155`  |
| 3396   | Layout 2             | `a0f6e81fe155`  |
| 3387   | Layout 2             | `a0f6e81fe155`  |
| 3381   | Layout 2             | `a0f6e81fe155`  |
| 3373   | Layout 2             | `a0f6e81fe155`  |
| 3364   | Layout 2             | `a0f6e81fe155`  |
| 3356   | Layout 2             | `a0f6e81fe155`  |
| 3349   | Layout 2             | `a0f6e81fe155`  |
| 3342   | Layout 2             | `a0f6e81fe155`  |
| 3335   | Layout 2             | `a0f6e81fe155`  |
| 3326   | Layout 2             | `a0f6e81fe155`  |
| 3321   | Layout 2             | `a0f6e81fe155`  |
| 3314   | Layout 2             | `a0f6e81fe155`  |
| 3303   | Layout 2             | `a0f6e81fe155`  |
| 3302   | Layout 2             | `a0f6e81fe155`  |
| 3293   | Layout 2             | `a0f6e81fe155`  |
| 3283   | Layout 2             | `a0f6e81fe155`  |
| 3275   | Layout 2             | `a0f6e81fe155`  |
| 3267   | Layout 2             | `a0f6e81fe155`  |
| 3258   | Layout 2             | `a0f6e81fe155`  |
| 3251   | Layout 2             | `a0f6e81fe155`  |
| 3242   | Layout 2             | `a0f6e81fe155`  |
| 3235   | Layout 2             | `a0f6e81fe155`  |
| 3229   | Layout 2             | `a0f6e81fe155`  |
| 3212   | Layout 2             | `a0f6e81fe155`  |
| 3203   | Layout 2             | `a0f6e81fe155`  |
| 3193   | Layout 2             | `a0f6e81fe155`  |
| 3186   | Layout 2             | `a0f6e81fe155`  |
| 3177   | Layout 2             | `a0f6e81fe155`  |
| 3169   | Layout 2             | `a0f6e81fe155`  |
| 3158   | Layout 2             | `a0f6e81fe155`  |
| 3151   | Layout 2             | `a0f6e81fe155`  |
| 3144   | Layout 2             | `a0f6e81fe155`  |
| 3133   | Layout 2             | `a0f6e81fe155`  |
| 3125   | Layout 2             | `a0f6e81fe155`  |
| 3118   | Layout 2             | `a0f6e81fe155`  |
| 3111   | Layout 2             | `a0f6e81fe155`  |
| 3103   | Layout 2             | `a0f6e81fe155`  |
| 3095   | Layout 2             | `a0f6e81fe155`  |
| 3086   | Layout 2             | `a0f6e81fe155`  |
| 3072   | Layout 2             | `a0f6e81fe155`  |
| 3062   | Layout 2             | `a0f6e81fe155`  |
| 3052   | Layout 2             | `a0f6e81fe155`  |
| 3045   | Layout 2             | `a0f6e81fe155`  |
| 3037   | Layout 2             | `a0f6e81fe155`  |
| 3030   | Layout 2             | `a0f6e81fe155`  |
| 3021   | Layout 2             | `a0f6e81fe155`  |
| 3012   | Layout 2             | `a0f6e81fe155`  |
| 3002   | Layout 2             | `a0f6e81fe155`  |
| 2995   | Layout 2             | `a0f6e81fe155`  |
| 2987   | Layout 2             | `a0f6e81fe155`  |
| 2978   | Layout 2             | `a0f6e81fe155`  |
| 2970   | Layout 2             | `a0f6e81fe155`  |
| 2959   | Layout 2             | `a0f6e81fe155`  |
| 2951   | Layout 2             | `a0f6e81fe155`  |
| 2942   | Layout 2             | `a0f6e81fe155`  |
| 2935   | Layout 2             | `a0f6e81fe155`  |
| 2932   | Layout 2             | `a0f6e81fe155`  |
| 2923   | Layout 2             | `a0f6e81fe155`  |
| 2919   | Layout 2             | `a0f6e81fe155`  |
| 2907   | Layout 2             | `a0f6e81fe155`  |
| 2900   | Layout 2             | `a0f6e81fe155`  |
| 2891   | Layout 2             | `a0f6e81fe155`  |
| 2882   | Layout 2             | `a0f6e81fe155`  |
| 2872   | Layout 2             | `a0f6e81fe155`  |
| 2863   | Layout 2             | `a0f6e81fe155`  |
| 2855   | Layout 2             | `a0f6e81fe155`  |
| 2849   | Layout 2             | `a0f6e81fe155`  |
| 2844   | Layout 2             | `a0f6e81fe155`  |
| 2834   | Layout 2             | `a0f6e81fe155`  |
| 2825   | Layout 2             | `a0f6e81fe155`  |
| 2819   | Layout 2             | `a0f6e81fe155`  |
| 2811   | Layout 2             | `a0f6e81fe155`  |
| 2803   | Layout 2             | `a0f6e81fe155`  |
| 2794   | Layout 2             | `a0f6e81fe155`  |
| 2783   | Layout 2             | `a0f6e81fe155`  |
| 2774   | Layout 2             | `a0f6e81fe155`  |
| 2765   | Layout 2             | `a0f6e81fe155`  |
| 2756   | Layout 2             | `a0f6e81fe155`  |
| 2750   | Layout 2             | `a0f6e81fe155`  |
| 2743   | Layout 2             | `a0f6e81fe155`  |
| 2736   | Layout 2             | `a0f6e81fe155`  |
| 2726   | Layout 2             | `a0f6e81fe155`  |
| 2717   | Layout 2             | `a0f6e81fe155`  |
| 2709   | Layout 2             | `a0f6e81fe155`  |
| 2703   | Layout 2             | `a0f6e81fe155`  |
| 2695   | Layout 2             | `a0f6e81fe155`  |
| 2684   | Layout 2             | `a0f6e81fe155`  |
| 2672   | Layout 2             | `a0f6e81fe155`  |
| 2665   | Layout 2             | `a0f6e81fe155`  |
| 2657   | Layout 2             | `a0f6e81fe155`  |
| 2649   | Layout 2             | `a0f6e81fe155`  |
| 2644   | Layout 2             | `a0f6e81fe155`  |
| 2637   | Layout 2             | `a0f6e81fe155`  |
| 2629   | Layout 2             | `a0f6e81fe155`  |
| 2619   | Layout 2             | `a0f6e81fe155`  |
| 2612   | Layout 2             | `a0f6e81fe155`  |
| 2606   | Layout 2             | `a0f6e81fe155`  |
| 2602   | Layout 2             | `a0f6e81fe155`  |
| 2601   | Layout 2             | `a0f6e81fe155`  |
| 2592   | Layout 2             | `a0f6e81fe155`  |
| 2583   | Layout 2             | `a0f6e81fe155`  |
| 2575   | Layout 2             | `a0f6e81fe155`  |
| 2567   | Layout 2             | `a0f6e81fe155`  |
| 2560   | Layout 2             | `a0f6e81fe155`  |
| 2553   | Layout 2             | `a0f6e81fe155`  |
| 2545   | Layout 2             | `a0f6e81fe155`  |
| 2538   | Layout 2             | `a0f6e81fe155`  |
| 2529   | Layout 2             | `a0f6e81fe155`  |
| 2519   | Layout 2             | `a0f6e81fe155`  |
| 2513   | Layout 2             | `a0f6e81fe155`  |
| 2510   | Layout 2             | `a0f6e81fe155`  |
| 2507   | Layout 2             | `a0f6e81fe155`  |
| 2503   | Layout 2             | `a0f6e81fe155`  |
| 2498   | Layout 2             | `a0f6e81fe155`  |
| 2492   | Layout 2             | `a0f6e81fe155`  |
| 2487   | Layout 2             | `a0f6e81fe155`  |
| 2480   | Layout 2             | `a0f6e81fe155`  |
| 2474   | Layout 2             | `a0f6e81fe155`  |
| 2468   | Layout 2             | `a0f6e81fe155`  |
| 2460   | Layout 2             | `a0f6e81fe155`  |
| 2453   | Layout 2             | `a0f6e81fe155`  |
| 2444   | Layout 2             | `a0f6e81fe155`  |
| 2438   | Layout 2             | `a0f6e81fe155`  |
| 2434   | Layout 2             | `a0f6e81fe155`  |
| 2429   | Layout 2             | `a0f6e81fe155`  |
| 2421   | Layout 2             | `a0f6e81fe155`  |
| 2414   | Layout 2             | `a0f6e81fe155`  |
| 2407   | Layout 2             | `a0f6e81fe155`  |
| 2401   | Layout 2             | `a0f6e81fe155`  |
| 2397   | Layout 2             | `a0f6e81fe155`  |
| 2393   | Layout 2             | `a0f6e81fe155`  |
| 2384   | Layout 2             | `a0f6e81fe155`  |
| 2378   | Layout 2             | `a0f6e81fe155`  |
| 2372   | Layout 2             | `a0f6e81fe155`  |
| 2358   | Layout 2             | `a0f6e81fe155`  |
| 2352   | Layout 2             | `a0f6e81fe155`  |
| 2347   | Layout 2             | `a0f6e81fe155`  |
| 2343   | Layout 2             | `a0f6e81fe155`  |
| 2335   | Layout 2             | `a0f6e81fe155`  |
| 2327   | Layout 2             | `a0f6e81fe155`  |
| 2324   | Layout 2             | `a0f6e81fe155`  |
| 2319   | Layout 2             | `a0f6e81fe155`  |
| 2313   | Layout 2             | `a0f6e81fe155`  |
| 2308   | Layout 2             | `a0f6e81fe155`  |
| 2302   | Layout 2             | `a0f6e81fe155`  |
| 2295   | Layout 2             | `a0f6e81fe155`  |
| 2290   | Layout 2             | `a0f6e81fe155`  |
| 2284   | Layout 2             | `a0f6e81fe155`  |
| 2276   | Layout 2             | `a0f6e81fe155`  |
| 2269   | Layout 2             | `a0f6e81fe155`  |
| 2259   | Layout 2             | `a0f6e81fe155`  |
| 2250   | Layout 2             | `a0f6e81fe155`  |
| 2243   | Layout 2             | `a0f6e81fe155`  |
| 2235   | Layout 2             | `a0f6e81fe155`  |
| 2229   | Layout 2             | `a0f6e81fe155`  |
| 2224   | Layout 2             | `a0f6e81fe155`  |
| 2218   | Layout 2             | `a0f6e81fe155`  |
| 2215   | Layout 2             | `a0f6e81fe155`  |
| 2207   | Layout 2             | `a0f6e81fe155`  |
| 2203   | Layout 2             | `a0f6e81fe155`  |
| 2196   | Layout 2             | `a0f6e81fe155`  |
| 2192   | Layout 2             | `a0f6e81fe155`  |
| 2189   | Layout 2             | `a0f6e81fe155`  |
| 2183   | Layout 2             | `a0f6e81fe155`  |
| 2179   | Layout 2             | `a0f6e81fe155`  |
| 2171   | Layout 2             | `a0f6e81fe155`  |
| 2163   | Layout 2             | `a0f6e81fe155`  |
| 2156   | Layout 2             | `a0f6e81fe155`  |
| 2151   | Layout 2             | `a0f6e81fe155`  |
| 2147   | Layout 2             | `a0f6e81fe155`  |
| 2142   | Layout 2             | `a0f6e81fe155`  |
| 2138   | Layout 2             | `a0f6e81fe155`  |
| 2134   | Layout 2             | `a0f6e81fe155`  |
| 2130   | Layout 2             | `a0f6e81fe155`  |
| 2122   | Layout 2             | `a0f6e81fe155`  |
| 2107   | Layout 2             | `a0f6e81fe155`  |
| 2098   | Layout 2             | `a0f6e81fe155`  |
| 2089   | Layout 2             | `a0f6e81fe155`  |
| 2081   | Layout 2             | `a0f6e81fe155`  |
| 2073   | Layout 2             | `a0f6e81fe155`  |
| 2067   | Layout 2             | `a0f6e81fe155`  |
| 2063   | Layout 2             | `a0f6e81fe155`  |
| 2059   | Layout 2             | `a0f6e81fe155`  |
| 2052   | Layout 2             | `a0f6e81fe155`  |
| 2044   | Layout 2             | `a0f6e81fe155`  |
| 2039   | Layout 2             | `a0f6e81fe155`  |
| 2032   | Layout 2             | `a0f6e81fe155`  |
| 2025   | Layout 2             | `a0f6e81fe155`  |
| 2011   | Layout 2             | `a0f6e81fe155`  |
| 2005   | Layout 2             | `a0f6e81fe155`  |
| 2000   | Layout 2             | `a0f6e81fe155`  |
| 1996   | Layout 2             | `a0f6e81fe155`  |
| 1991   | Layout 2             | `a0f6e81fe155`  |
| 1985   | Layout 2             | `a0f6e81fe155`  |
| 1980   | Layout 2             | `a0f6e81fe155`  |
| 1969   | Layout 2             | `a0f6e81fe155`  |
| 1964   | Layout 2             | `a0f6e81fe155`  |
| 1958   | Layout 2             | `a0f6e81fe155`  |
| 1950   | Layout 2             | `a0f6e81fe155`  |
| 1945   | Layout 2             | `a0f6e81fe155`  |
| 1937   | Layout 2             | `a0f6e81fe155`  |
| 1933   | Layout 2             | `a0f6e81fe155`  |
| 1927   | Layout 2             | `a0f6e81fe155`  |
| 1921   | Layout 2             | `a0f6e81fe155`  |
| 1914   | Layout 2             | `a0f6e81fe155`  |
| 1908   | Layout 2             | `a0f6e81fe155`  |
| 1897   | Layout 2             | `a0f6e81fe155`  |
| 1892   | Layout 2             | `a0f6e81fe155`  |
| 1886   | Layout 2             | `a0f6e81fe155`  |
| 1881   | Layout 2             | `a0f6e81fe155`  |
| 1871   | Layout 2             | `a0f6e81fe155`  |
| 1866   | Layout 2             | `a0f6e81fe155`  |
| 1862   | Layout 2             | `a0f6e81fe155`  |
| 1854   | Layout 2             | `a0f6e81fe155`  |
| 1846   | Layout 2             | `a0f6e81fe155`  |
| 1838   | Layout 2             | `a0f6e81fe155`  |
| 1832   | Layout 2             | `a0f6e81fe155`  |
| 1826   | Layout 2             | `a0f6e81fe155`  |
| 1822   | Layout 2             | `a0f6e81fe155`  |
| 1818   | Layout 2             | `a0f6e81fe155`  |
| 1804   | Layout 2             | `a0f6e81fe155`  |
| 1794   | Layout 2             | `a0f6e81fe155`  |
| 1790   | Layout 1             | `a0f6e81fe155`  |
| 1784   | Layout 1             | `a0f6e81fe155`  |
| 1774   | Layout 1             | `a0f6e81fe155`  |
| 1771   | Layout 1             | `a0f6e81fe155`  |
| 1762   | Layout 1             | `a0f6e81fe155`  |
| 1759   | Layout 1             | `a0f6e81fe155`  |
| 1754   | Layout 1             | `a0f6e81fe155`  |
| 1749   | Layout 1             | `a0f6e81fe155`  |
| 1743   | Layout 1             | `a0f6e81fe155`  |
| 1737   | Layout 1             | `a0f6e81fe155`  |
| 1731   | Layout 1             | `a0f6e81fe155`  |
| 1725   | Layout 1             | `a0f6e81fe155`  |
| 1717   | Layout 1             | `a0f6e81fe155`  |
| 1710   | Layout 1             | `a0f6e81fe155`  |
| 1704   | Layout 1             | `a0f6e81fe155`  |
| 1698   | Layout 1             | `a0f6e81fe155`  |
| 1690   | Layout 1             | `a0f6e81fe155`  |
| 1685   | Layout 1             | `a0f6e81fe155`  |
| 1680   | Layout 1             | `a0f6e81fe155`  |
| 1674   | Layout 1             | `a0f6e81fe155`  |
| 1668   | Layout 1             | `a0f6e81fe155`  |
| 1659   | Layout 1             | `a0f6e81fe155`  |
| 1649   | Layout 1             | `a0f6e81fe155`  |
| 1642   | Layout 1             | `a0f6e81fe155`  |
| 1636   | Layout 1             | `a0f6e81fe155`  |
| 1628   | Layout 1             | `a0f6e81fe155`  |
| 1622   | Layout 1             | `a0f6e81fe155`  |
| 1614   | Layout 1             | `a0f6e81fe155`  |
| 1608   | Layout 1             | `a0f6e81fe155`  |
| 1602   | Layout 1             | `a0f6e81fe155`  |
| 1598   | No documented layout | `a0f6e81fe155`  |
| 1594   | No documented layout | `a0f6e81fe155`  |
| 1590   | No documented layout | `a0f6e81fe155`  |
| 1587   | No documented layout | `a0f6e81fe155`  |
| 1584   | No file              | `a0f6e81fe155`  |
| 1579   | No file              | `a0f6e81fe155`  |
| 1572   | No file              | `a0f6e81fe155`  |
| 1565   | No file              | `a0f6e81fe155`  |
| 1559   | No file              | `a0f6e81fe155`  |
| 1554   | No file              | `a0f6e81fe155`  |
| 1547   | No file              | `a0f6e81fe155`  |
| 1537   | No file              | `a0f6e81fe155`  |
| 1529   | No file              | `a0f6e81fe155`  |
| 1524   | No file              | `a0f6e81fe155`  |
| 1519   | No file              | `a0f6e81fe155`  |
| 1509   | No file              | `a0f6e81fe155`  |
| 1506   | No file              | `a0f6e81fe155`  |
| 1504   | No file              | `a0f6e81fe155`  |
| 1500   | No file              | `a0f6e81fe155`  |
| 1493   | No file              | `a0f6e81fe155`  |
| 1489   | No file              | `a0f6e81fe155`  |
| 1485   | No file              | `a0f6e81fe155`  |
| 1481   | No file              | `a0f6e81fe155`  |
| 1474   | No file              | `a0f6e81fe155`  |
| 1466   | No file              | `a0f6e81fe155`  |
| 1462   | No file              | `a0f6e81fe155`  |
| 1459   | No file              | `a0f6e81fe155`  |
| 1453   | No file              | `a0f6e81fe155`  |
| 1450   | No file              | `a0f6e81fe155`  |
| 1445   | No file              | `a0f6e81fe155`  |
| 1439   | No file              | `a0f6e81fe155`  |
| 1433   | No file              | `a0f6e81fe155`  |
| 1430   | No file              | `a0f6e81fe155`  |
| 1426   | No file              | `a0f6e81fe155`  |
| 1421   | No file              | `a0f6e81fe155`  |
| 1417   | No file              | `a0f6e81fe155`  |
| 1416   | No file              | `a0f6e81fe155`  |
| 1409   | No file              | `a0f6e81fe155`  |
| 1405   | No file              | `a0f6e81fe155`  |
| 1401   | No file              | `a0f6e81fe155`  |
| 1396   | No file              | `a0f6e81fe155`  |
| 1391   | No file              | `a0f6e81fe155`  |
| 1390   | No file              | `a0f6e81fe155`  |
| 1386   | No file              | `a0f6e81fe155`  |
| 1381   | No file              | `a0f6e81fe155`  |
| 1379   | No file              | `a0f6e81fe155`  |
| 1372   | No file              | `a0f6e81fe155`  |
| 1366   | No file              | `a0f6e81fe155`  |
| 1364   | No file              | `a0f6e81fe155`  |
| 1363   | No file              | `a0f6e81fe155`  |
| 1360   | No file              | `a0f6e81fe155`  |
| 1358   | No file              | `a0f6e81fe155`  |
| 1355   | No file              | `a0f6e81fe155`  |
| 1351   | No file              | `a0f6e81fe155`  |
| 1348   | No file              | `a0f6e81fe155`  |
| 1346   | No file              | `a0f6e81fe155`  |
| 1341   | No file              | `a0f6e81fe155`  |
| 1340   | No file              | `a0f6e81fe155`  |
| 1338   | No file              | `a0f6e81fe155`  |
| 1335   | No file              | `a0f6e81fe155`  |
| 1333   | No file              | `a0f6e81fe155`  |
| 1329   | No file              | `a0f6e81fe155`  |
| 1327   | No file              | `a0f6e81fe155`  |
| 1324   | No file              | `a0f6e81fe155`  |
| 1321   | No file              | `a0f6e81fe155`  |
| 1319   | No file              | `a0f6e81fe155`  |
| 1318   | No file              | `a0f6e81fe155`  |
| 1316   | No file              | `a0f6e81fe155`  |
| 1313   | No file              | `a0f6e81fe155`  |
| 1311   | No file              | `a0f6e81fe155`  |
| 1309   | No file              | `a0f6e81fe155`  |
| 1304   | No file              | `a0f6e81fe155`  |
| 1292   | No file              | `a0f6e81fe155`  |
| 1286   | No file              | `a0f6e81fe155`  |
| 1280   | No file              | `a0f6e81fe155`  |
| 1276   | No file              | `a0f6e81fe155`  |
| 1267   | No file              | `a0f6e81fe155`  |
| 1261   | No file              | `a0f6e81fe155`  |
| 1256   | No file              | `a0f6e81fe155`  |
| 1250   | No file              | `a0f6e81fe155`  |
| 1246   | No file              | `a0f6e81fe155`  |
| 1239   | No file              | `a0f6e81fe155`  |
| 1230   | No file              | `a0f6e81fe155`  |
| 1226   | No file              | `a0f6e81fe155`  |
| 1220   | No file              | `a0f6e81fe155`  |
| 1217   | No file              | `a0f6e81fe155`  |
| 1211   | No file              | `a0f6e81fe155`  |
| 1210   | No file              | `a0f6e81fe155`  |
| 1208   | No file              | `a0f6e81fe155`  |
| 1203   | No file              | `a0f6e81fe155`  |
| 1197   | No file              | `a0f6e81fe155`  |
| 1194   | No file              | `a0f6e81fe155`  |
| 1192   | No file              | `a0f6e81fe155`  |
| 1187   | No file              | `a0f6e81fe155`  |
| 1183   | No file              | `a0f6e81fe155`  |
| 1177   | No file              | `a0f6e81fe155`  |
| 1173   | No file              | `a0f6e81fe155`  |
| 1167   | No file              | `a0f6e81fe155`  |
| 1164   | No file              | `a0f6e81fe155`  |
| 1156   | No file              | `a0f6e81fe155`  |
| 1149   | No file              | `a0f6e81fe155`  |
| 1144   | No file              | `a0f6e81fe155`  |
| 1137   | No file              | `a0f6e81fe155`  |
| 1132   | No file              | `a0f6e81fe155`  |
| 1127   | No file              | `a0f6e81fe155`  |
| 1122   | No file              | `a0f6e81fe155`  |
| 1118   | No file              | `a0f6e81fe155`  |
| 1114   | No file              | `a0f6e81fe155`  |
| 1109   | No file              | `a0f6e81fe155`  |
| 1102   | No file              | `a0f6e81fe155`  |
| 1096   | No file              | `a0f6e81fe155`  |
| 1088   | No file              | `a0f6e81fe155`  |
| 1081   | No file              | `a0f6e81fe155`  |
| 1076   | No file              | `a0f6e81fe155`  |
| 1069   | No file              | `a0f6e81fe155`  |
| 1064   | No file              | `a0f6e81fe155`  |
| 1058   | No file              | `a0f6e81fe155`  |
| 1051   | No file              | `a0f6e81fe155`  |
| 1044   | No file              | `a0f6e81fe155`  |
| 1036   | No file              | `a0f6e81fe155`  |
| 1026   | No file              | `a0f6e81fe155`  |
| 1016   | No file              | `a0f6e81fe155`  |
| 1009   | No file              | `a0f6e81fe155`  |
| 1005   | No file              | `a0f6e81fe155`  |
| 1000   | No file              | `a0f6e81fe155`  |
| 998    | No file              | `a0f6e81fe155`  |
| 990    | No file              | `a0f6e81fe155`  |
| 979    | No file              | `a0f6e81fe155`  |
| 972    | No file              | `a0f6e81fe155`  |
| 963    | No file              | `a0f6e81fe155`  |
| 955    | No file              | `a0f6e81fe155`  |
| 946    | No file              | `a0f6e81fe155`  |
| 938    | No file              | `a0f6e81fe155`  |
| 927    | No file              | `a0f6e81fe155`  |
| 911    | No file              | `a0f6e81fe155`  |
| 904    | No file              | `a0f6e81fe155`  |
| 899    | No file              | `a0f6e81fe155`  |
| 894    | No file              | `a0f6e81fe155`  |
| 885    | No file              | `a0f6e81fe155`  |
| 879    | No file              | `a0f6e81fe155`  |
| 872    | No file              | `a0f6e81fe155`  |
| 864    | No file              | `a0f6e81fe155`  |
| 855    | No file              | `a0f6e81fe155`  |
| 853    | No file              | `a0f6e81fe155`  |
| 845    | No file              | `a0f6e81fe155`  |
| 837    | No file              | `a0f6e81fe155`  |
| 829    | No file              | `a0f6e81fe155`  |
| 822    | No file              | `a0f6e81fe155`  |
| 814    | No file              | `a0f6e81fe155`  |
| 805    | No file              | `a0f6e81fe155`  |
| 794    | No file              | `a0f6e81fe155`  |
| 787    | No file              | `a0f6e81fe155`  |
| 780    | No file              | `a0f6e81fe155`  |
| 771    | No file              | `a0f6e81fe155`  |
| 760    | No file              | `a0f6e81fe155`  |
| 748    | No file              | `a0f6e81fe155`  |
| 741    | No file              | `a0f6e81fe155`  |
| 736    | No file              | `a0f6e81fe155`  |
| 731    | No file              | `a0f6e81fe155`  |
| 723    | No file              | `a0f6e81fe155`  |
| 711    | No file              | `a0f6e81fe155`  |
| 707    | No file              | `a0f6e81fe155`  |
| 697    | No file              | `a0f6e81fe155`  |
| 689    | No file              | `a0f6e81fe155`  |
| 683    | No file              | `a0f6e81fe155`  |
| 678    | No file              | `a0f6e81fe155`  |
| 670    | No file              | `a0f6e81fe155`  |
| 661    | No file              | `a0f6e81fe155`  |
| 656    | No file              | `a0f6e81fe155`  |
| 652    | No file              | `a0f6e81fe155`  |
| 643    | No file              | `a0f6e81fe155`  |
| 637    | No file              | `a0f6e81fe155`  |
| 630    | No file              | `a0f6e81fe155`  |
| 627    | No file              | `a0f6e81fe155`  |
| 621    | No file              | `a0f6e81fe155`  |
| 617    | No file              | `a0f6e81fe155`  |
| 615    | No file              | `a0f6e81fe155`  |
| 606    | No file              | `a0f6e81fe155`  |
| 599    | No file              | `a0f6e81fe155`  |
| 592    | No file              | `a0f6e81fe155`  |
| 586    | No file              | `a0f6e81fe155`  |
| 577    | No file              | `a0f6e81fe155`  |
| 569    | No file              | `a0f6e81fe155`  |
| 561    | No file              | `a0f6e81fe155`  |
| 554    | No file              | `a0f6e81fe155`  |
| 542    | No file              | `a0f6e81fe155`  |
| 532    | No file              | `a0f6e81fe155`  |
| 531    | No file              | `a0f6e81fe155`  |
| 526    | No file              | `a0f6e81fe155`  |
| 521    | No file              | `a0f6e81fe155`  |
| 517    | No file              | `a0f6e81fe155`  |
| 510    | No file              | `a0f6e81fe155`  |
| 508    | No file              | `a0f6e81fe155`  |
| 504    | No file              | `a0f6e81fe155`  |
| 497    | No file              | `a0f6e81fe155`  |
| 491    | No file              | `a0f6e81fe155`  |
| 485    | No file              | `a0f6e81fe155`  |
| 478    | No file              | `a0f6e81fe155`  |
| 472    | No file              | `a0f6e81fe155`  |
| 466    | No file              | `a0f6e81fe155`  |
| 457    | No file              | `a0f6e81fe155`  |
| 452    | No file              | `a0f6e81fe155`  |
| 449    | No file              | `a0f6e81fe155`  |
| 435    | No file              | `a0f6e81fe155`  |

<!-- versions:end -->

## Companion Files

| File                                | Required | Role                                                                     |
| ----------------------------------- | -------- | ------------------------------------------------------------------------ |
| `restrictcontentsregionoffset.dbss` | Optional | `region_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`               | Optional | Region names (LOC type 17)                                               |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (13 bytes)

| Offset  | Type | Field                | Notes                                                        |
| ------- | ---- | -------------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | region_key           | A `regioninfo.bss` region; LOC type 17 names every key of client 3474 |
| `+0x02` | u16  | region_key_dup       | Equal to `region_key`; the offset file points here           |
| `+0x04` | u8   | ban_maid             | `1`: no maid here; `0` on every row of client 3474           |
| `+0x05` | u8   | ban_world_map        | `1`: no world map                                            |
| `+0x06` | u8   | ban_character_change | `1`: no character change                                     |
| `+0x07` | u8   | ban_muster           | `1`: no muster                                               |
| `+0x08` | u8   | ban_camp             | `1`: no camp; `0` on every row of clients 1784 and 3474      |
| `+0x09` | u8   | ban_compass          | `1`: no compass                                              |
| `+0x0A` | u8   | ban_item_map         | `1`: no item map                                             |
| `+0x0B` | u8   | ban_mini_map         | `1`: no minimap                                              |
| `+0x0C` | u8   | ban_gather_up        | `1`: no gather up. `0` on every row of client 3474           |

The rows are not sorted by key.

### `restrictcontentsregionoffset.dbss`

Bare offset table into `restrictcontentsregion.dbss` (no PABR magic, no
trailer).

| Offset  | Type              | Field | Notes                                         |
| ------- | ----------------- | ----- | --------------------------------------------- |
| `+0x00` | u32               | count | Equals the `restrictcontentsregion.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                                |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                        |
| ------- | ---- | ----------- | ------------------------------------------------------------ |
| `+0x00` | u16  | region_key  | Key of the row it points at                                  |
| `+0x02` | u32  | data_offset | Row start + 2, at `region_key_dup`                           |
| `+0x06` | u32  | data_size   | The row without its leading `region_key`: `11` on client 3474 |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in another order than the file; on clients 1784 and 3474 every
index row points at the row with its key.

## Layout 1

Client 1784 rows have no `ban_gather_up`. The offset rows have the same
layout, with `data_size` `10`.

### Row (12 bytes)

| Offset  | Type | Field                | Notes                                  |
| ------- | ---- | -------------------- | -------------------------------------- |
| `+0x00` | u16  | region_key           |                                        |
| `+0x02` | u16  | region_key_dup       |                                        |
| `+0x04` | u8   | ban_maid             | `1` on every row of client 1784        |
| `+0x05` | u8   | ban_world_map        |                                        |
| `+0x06` | u8   | ban_character_change |                                        |
| `+0x07` | u8   | ban_muster           |                                        |
| `+0x08` | u8   | ban_camp             |                                        |
| `+0x09` | u8   | ban_compass          |                                        |
| `+0x0A` | u8   | ban_item_map         |                                        |
| `+0x0B` | u8   | ban_mini_map         | `1` on `1078` and `1081` only           |

## Field Names

The flags are the `Ban_Function` sheet of the version 1784 server
datasheets: `RegionGroupKey`, then `Ban_Maid`, `Ban_WorldMap`,
`Ban_CharacterChange`, `Ban_Muster`, `Ban_Camp`, `Ban_Compass`,
`Ban_ItemMap` and `Ban_MiniMap`. Its 24 rows match the client 1784 file on
all 24 keys and all eight flags (an empty `Ban_Camp` cell is `0`). The
decompiled version 1784 server code reads the eight columns with its bool reader
into consecutive bytes of the row in this order. Its check messages name the key
`_regionKey` and log "존재하지 않는 지역입니다" ("a region that does not exist") for an
unknown key, so the key is a region key, not a region group key.

Client 3474 keeps the 24 keys of client 1784 and adds 24, and its flags
differ: `ban_maid` is `0` on every row, `ban_world_map` `1` on every row,
and character change, muster, compass and item map are banned together on
7 rows (`1084`, `1542`, `1546` to `1550`). Rows `1078` and `1081`, the two
with `Ban_MiniMap` on client 1784, still ban the minimap (11 rows do),
which places the flags at the same offsets and the new byte at the end.

`ban_gather_up` is `Ban_GatherUp` of the `BanFunction` sheet of a set of server
sheets from about client 2052, equal on all 42 rows of that client: `1` on 8
regions. It came with client 1794. From client 2849 on it is `0` on every row,
also on regions that had `1` before.

## Notes

- The Lua names three of the flags: `__eRestrictContentsType_Maid`,
  `__eRestrictContentsType_WorldMap` and `__eRestrictContentsType_MiniMap`
  (`panel_window_maidlist_all_1.luac`, `new_worldmap.luac`,
  `worldminimap.luac`, `radar.luac`). The enum values are set by the
  client, not the Lua.
- `ToClient_RestrictContentsByRegionWithKey` takes a region key as well, and
  the symbol `eErrNoRestrictContentsByRegion` is the message the Lua shows
  when a function is blocked.
