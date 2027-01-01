# `dropuihuntinggroundinfo.bss` Format

## Purpose

The hunting grounds of the drop item window (Monster Zone Info): one
variable-length row per zone with its region tab, filter categories, Korean
name, monsters, repeat and sudden quests, drop items, tags, regions, titles,
navigation position, recommended and Total Stat AP / DP, node and the Max AP
Limit. LOC type 116 names the zones by key.

`worldmapmonster.dbss` points at these keys from its hunting zone markers (see
[`worldmapmonster_dbss.md`](../dbss/worldmapmonster_dbss.md) Notes).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes  | Records                | Row bytes                  |
| ------ | -------------- | ----------------------------- | ------ | ---------------------- | -------------------------- |
| 2      | 3561 and later | `dropuihuntinggroundinfo.bss` | 30,078 | 112 Hunting Ground Row | 105 to 343, 234 on average |
| 1      | 3321 to 3537   | `dropuihuntinggroundinfo.bss` | 28,350 | 112 Hunting Ground Row | 103 to 325, 218 on average |

| Layout | File                          | Known             | Unknown    |
| ------ | ----------------------------- | ----------------- | ---------- |
| 2      | `dropuihuntinggroundinfo.bss` | 30,078 B (100.0%) | 0 B (0.0%) |
| 1      | `dropuihuntinggroundinfo.bss` | 28,350 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `d4a1e42e808f`  |
| 3561   | Layout 2             | `d4a1e42e808f`  |
| 3537   | Layout 1             | `d4a1e42e808f`  |
| 3483   | Layout 1             | `d4a1e42e808f`  |
| 3482   | Layout 1             | `d4a1e42e808f`  |
| 3474   | Layout 1             | `d4a1e42e808f`  |
| 3473   | Layout 1             | `d4a1e42e808f`  |
| 3464   | Layout 1             | `d4a1e42e808f`  |
| 3458   | Layout 1             | `d4a1e42e808f`  |
| 3454   | Layout 1             | `d4a1e42e808f`  |
| 3444   | Layout 1             | `d4a1e42e808f`  |
| 3435   | Layout 1             | `d4a1e42e808f`  |
| 3426   | Layout 1             | `d4a1e42e808f`  |
| 3418   | Layout 1             | `d4a1e42e808f`  |
| 3412   | Layout 1             | `d4a1e42e808f`  |
| 3402   | Layout 1             | `d4a1e42e808f`  |
| 3396   | Layout 1             | `d4a1e42e808f`  |
| 3387   | Layout 1             | `d4a1e42e808f`  |
| 3381   | Layout 1             | `d4a1e42e808f`  |
| 3373   | Layout 1             | `d4a1e42e808f`  |
| 3364   | Layout 1             | `d4a1e42e808f`  |
| 3356   | Layout 1             | `d4a1e42e808f`  |
| 3349   | Layout 1             | `d4a1e42e808f`  |
| 3342   | Layout 1             | `d4a1e42e808f`  |
| 3335   | Layout 1             | `d4a1e42e808f`  |
| 3326   | Layout 1             | `d4a1e42e808f`  |
| 3321   | Layout 1             | `d4a1e42e808f`  |
| 3314   | No documented layout | `d4a1e42e808f`  |
| 3303   | No documented layout | `d4a1e42e808f`  |
| 3302   | No documented layout | `d4a1e42e808f`  |
| 3293   | No documented layout | `d4a1e42e808f`  |
| 3283   | No documented layout | `d4a1e42e808f`  |
| 3275   | No documented layout | `d4a1e42e808f`  |
| 3267   | No documented layout | `d4a1e42e808f`  |
| 3258   | No documented layout | `d4a1e42e808f`  |
| 3251   | No documented layout | `d4a1e42e808f`  |
| 3242   | No documented layout | `d4a1e42e808f`  |
| 3235   | No documented layout | `d4a1e42e808f`  |
| 3229   | No documented layout | `d4a1e42e808f`  |
| 3212   | No documented layout | `d4a1e42e808f`  |
| 3203   | No documented layout | `d4a1e42e808f`  |
| 3193   | No documented layout | `d4a1e42e808f`  |
| 3186   | No documented layout | `d4a1e42e808f`  |
| 3177   | No documented layout | `d4a1e42e808f`  |
| 3169   | No documented layout | `d4a1e42e808f`  |
| 3158   | No documented layout | `d4a1e42e808f`  |
| 3151   | No documented layout | `d4a1e42e808f`  |
| 3144   | No documented layout | `d4a1e42e808f`  |
| 3133   | No documented layout | `d4a1e42e808f`  |
| 3125   | No documented layout | `d4a1e42e808f`  |
| 3118   | No documented layout | `d4a1e42e808f`  |
| 3111   | No documented layout | `d4a1e42e808f`  |
| 3103   | No documented layout | `d4a1e42e808f`  |
| 3095   | No documented layout | `d4a1e42e808f`  |
| 3086   | No documented layout | `d4a1e42e808f`  |
| 3072   | No documented layout | `d4a1e42e808f`  |
| 3062   | No documented layout | `d4a1e42e808f`  |
| 3052   | No documented layout | `d4a1e42e808f`  |
| 3045   | No documented layout | `d4a1e42e808f`  |
| 3037   | No documented layout | `d4a1e42e808f`  |
| 3030   | No documented layout | `d4a1e42e808f`  |
| 3021   | No documented layout | `d4a1e42e808f`  |
| 3012   | No documented layout | `d4a1e42e808f`  |
| 3002   | No documented layout | `d4a1e42e808f`  |
| 2995   | No documented layout | `d4a1e42e808f`  |
| 2987   | No documented layout | `d4a1e42e808f`  |
| 2978   | No documented layout | `d4a1e42e808f`  |
| 2970   | No documented layout | `d4a1e42e808f`  |
| 2959   | No documented layout | `d4a1e42e808f`  |
| 2951   | No documented layout | `d4a1e42e808f`  |
| 2942   | No documented layout | `d4a1e42e808f`  |
| 2935   | No documented layout | `d4a1e42e808f`  |
| 2932   | No documented layout | `d4a1e42e808f`  |
| 2923   | No documented layout | `d4a1e42e808f`  |
| 2919   | No documented layout | `d4a1e42e808f`  |
| 2907   | No documented layout | `d4a1e42e808f`  |
| 2900   | No documented layout | `d4a1e42e808f`  |
| 2891   | No documented layout | `d4a1e42e808f`  |
| 2882   | No documented layout | `d4a1e42e808f`  |
| 2872   | No documented layout | `d4a1e42e808f`  |
| 2863   | No documented layout | `d4a1e42e808f`  |
| 2855   | No documented layout | `d4a1e42e808f`  |
| 2849   | No documented layout | `d4a1e42e808f`  |
| 2844   | No documented layout | `d4a1e42e808f`  |
| 2834   | No documented layout | `d4a1e42e808f`  |
| 2825   | No documented layout | `d4a1e42e808f`  |
| 2819   | No documented layout | `d4a1e42e808f`  |
| 2811   | No documented layout | `d4a1e42e808f`  |
| 2803   | No documented layout | `d4a1e42e808f`  |
| 2794   | No documented layout | `d4a1e42e808f`  |
| 2783   | No documented layout | `d4a1e42e808f`  |
| 2774   | No documented layout | `d4a1e42e808f`  |
| 2765   | No documented layout | `d4a1e42e808f`  |
| 2756   | No documented layout | `d4a1e42e808f`  |
| 2750   | No documented layout | `d4a1e42e808f`  |
| 2743   | No documented layout | `d4a1e42e808f`  |
| 2736   | No documented layout | `d4a1e42e808f`  |
| 2726   | No documented layout | `d4a1e42e808f`  |
| 2717   | No documented layout | `d4a1e42e808f`  |
| 2709   | No documented layout | `d4a1e42e808f`  |
| 2703   | No documented layout | `d4a1e42e808f`  |
| 2695   | No documented layout | `d4a1e42e808f`  |
| 2684   | No documented layout | `d4a1e42e808f`  |
| 2672   | No documented layout | `d4a1e42e808f`  |
| 2665   | No documented layout | `d4a1e42e808f`  |
| 2657   | No documented layout | `d4a1e42e808f`  |
| 2649   | No documented layout | `d4a1e42e808f`  |
| 2644   | No documented layout | `d4a1e42e808f`  |
| 2637   | No documented layout | `d4a1e42e808f`  |
| 2629   | No documented layout | `d4a1e42e808f`  |
| 2619   | No documented layout | `d4a1e42e808f`  |
| 2612   | No documented layout | `d4a1e42e808f`  |
| 2606   | No documented layout | `d4a1e42e808f`  |
| 2602   | No documented layout | `d4a1e42e808f`  |
| 2601   | No documented layout | `d4a1e42e808f`  |
| 2592   | No documented layout | `d4a1e42e808f`  |
| 2583   | No documented layout | `d4a1e42e808f`  |
| 2575   | No documented layout | `d4a1e42e808f`  |
| 2567   | No documented layout | `d4a1e42e808f`  |
| 2560   | No documented layout | `d4a1e42e808f`  |
| 2553   | No documented layout | `d4a1e42e808f`  |
| 2545   | No documented layout | `d4a1e42e808f`  |
| 2538   | No documented layout | `d4a1e42e808f`  |
| 2529   | No documented layout | `d4a1e42e808f`  |
| 2519   | No documented layout | `d4a1e42e808f`  |
| 2513   | No documented layout | `d4a1e42e808f`  |
| 2510   | No documented layout | `d4a1e42e808f`  |
| 2507   | No documented layout | `d4a1e42e808f`  |
| 2503   | No documented layout | `d4a1e42e808f`  |
| 2498   | No documented layout | `d4a1e42e808f`  |
| 2492   | No documented layout | `d4a1e42e808f`  |
| 2487   | No documented layout | `d4a1e42e808f`  |
| 2480   | No documented layout | `d4a1e42e808f`  |
| 2474   | No documented layout | `d4a1e42e808f`  |
| 2468   | No documented layout | `d4a1e42e808f`  |
| 2460   | No documented layout | `d4a1e42e808f`  |
| 2453   | No documented layout | `d4a1e42e808f`  |
| 2444   | No documented layout | `d4a1e42e808f`  |
| 2438   | No documented layout | `d4a1e42e808f`  |
| 2434   | No documented layout | `d4a1e42e808f`  |
| 2429   | No documented layout | `d4a1e42e808f`  |
| 2421   | No documented layout | `d4a1e42e808f`  |
| 2414   | No documented layout | `d4a1e42e808f`  |
| 2407   | No documented layout | `d4a1e42e808f`  |
| 2401   | No documented layout | `d4a1e42e808f`  |
| 2397   | No documented layout | `d4a1e42e808f`  |
| 2393   | No documented layout | `d4a1e42e808f`  |
| 2384   | No documented layout | `d4a1e42e808f`  |
| 2378   | No documented layout | `d4a1e42e808f`  |
| 2372   | No documented layout | `d4a1e42e808f`  |
| 2358   | No documented layout | `d4a1e42e808f`  |
| 2352   | No documented layout | `d4a1e42e808f`  |
| 2347   | No documented layout | `d4a1e42e808f`  |
| 2343   | No documented layout | `d4a1e42e808f`  |
| 2335   | No documented layout | `d4a1e42e808f`  |
| 2327   | No documented layout | `d4a1e42e808f`  |
| 2324   | No documented layout | `d4a1e42e808f`  |
| 2319   | No documented layout | `d4a1e42e808f`  |
| 2313   | No documented layout | `d4a1e42e808f`  |
| 2308   | No documented layout | `d4a1e42e808f`  |
| 2302   | No documented layout | `d4a1e42e808f`  |
| 2295   | No documented layout | `d4a1e42e808f`  |
| 2290   | No documented layout | `d4a1e42e808f`  |
| 2284   | No documented layout | `d4a1e42e808f`  |
| 2276   | No documented layout | `d4a1e42e808f`  |
| 2269   | No documented layout | `d4a1e42e808f`  |
| 2259   | No documented layout | `d4a1e42e808f`  |
| 2250   | No documented layout | `d4a1e42e808f`  |
| 2243   | No documented layout | `d4a1e42e808f`  |
| 2235   | No documented layout | `d4a1e42e808f`  |
| 2229   | No documented layout | `d4a1e42e808f`  |
| 2224   | No documented layout | `d4a1e42e808f`  |
| 2218   | No documented layout | `d4a1e42e808f`  |
| 2215   | No documented layout | `d4a1e42e808f`  |
| 2207   | No documented layout | `d4a1e42e808f`  |
| 2203   | No documented layout | `d4a1e42e808f`  |
| 2196   | No documented layout | `d4a1e42e808f`  |
| 2192   | No documented layout | `d4a1e42e808f`  |
| 2189   | No documented layout | `d4a1e42e808f`  |
| 2183   | No documented layout | `d4a1e42e808f`  |
| 2179   | No documented layout | `d4a1e42e808f`  |
| 2171   | No documented layout | `d4a1e42e808f`  |
| 2163   | No documented layout | `d4a1e42e808f`  |
| 2156   | No documented layout | `d4a1e42e808f`  |
| 2151   | No documented layout | `d4a1e42e808f`  |
| 2147   | No documented layout | `d4a1e42e808f`  |
| 2142   | No documented layout | `d4a1e42e808f`  |
| 2138   | No documented layout | `d4a1e42e808f`  |
| 2134   | No documented layout | `d4a1e42e808f`  |
| 2130   | No documented layout | `d4a1e42e808f`  |
| 2122   | No documented layout | `d4a1e42e808f`  |
| 2107   | No documented layout | `d4a1e42e808f`  |
| 2098   | No documented layout | `d4a1e42e808f`  |
| 2089   | No documented layout | `d4a1e42e808f`  |
| 2081   | No documented layout | `d4a1e42e808f`  |
| 2073   | No documented layout | `d4a1e42e808f`  |
| 2067   | No documented layout | `d4a1e42e808f`  |
| 2063   | No documented layout | `d4a1e42e808f`  |
| 2059   | No documented layout | `d4a1e42e808f`  |
| 2052   | No documented layout | `d4a1e42e808f`  |
| 2044   | No documented layout | `d4a1e42e808f`  |
| 2039   | No documented layout | `d4a1e42e808f`  |
| 2032   | No documented layout | `d4a1e42e808f`  |
| 2025   | No documented layout | `d4a1e42e808f`  |
| 2011   | No documented layout | `d4a1e42e808f`  |
| 2005   | No documented layout | `d4a1e42e808f`  |
| 2000   | No documented layout | `d4a1e42e808f`  |
| 1996   | No documented layout | `d4a1e42e808f`  |
| 1991   | No documented layout | `d4a1e42e808f`  |
| 1985   | No documented layout | `d4a1e42e808f`  |
| 1980   | No documented layout | `d4a1e42e808f`  |
| 1969   | No documented layout | `d4a1e42e808f`  |
| 1964   | No documented layout | `d4a1e42e808f`  |
| 1958   | No documented layout | `d4a1e42e808f`  |
| 1950   | No documented layout | `d4a1e42e808f`  |
| 1945   | No documented layout | `d4a1e42e808f`  |
| 1937   | No documented layout | `d4a1e42e808f`  |
| 1933   | No documented layout | `d4a1e42e808f`  |
| 1927   | No documented layout | `d4a1e42e808f`  |
| 1921   | No documented layout | `d4a1e42e808f`  |
| 1914   | No documented layout | `d4a1e42e808f`  |
| 1908   | No file              | `d4a1e42e808f`  |
| 1897   | No file              | `d4a1e42e808f`  |
| 1892   | No file              | `d4a1e42e808f`  |
| 1886   | No file              | `d4a1e42e808f`  |
| 1881   | No file              | `d4a1e42e808f`  |
| 1871   | No file              | `d4a1e42e808f`  |
| 1866   | No file              | `d4a1e42e808f`  |
| 1862   | No file              | `d4a1e42e808f`  |
| 1854   | No file              | `d4a1e42e808f`  |
| 1846   | No file              | `d4a1e42e808f`  |
| 1838   | No file              | `d4a1e42e808f`  |
| 1832   | No file              | `d4a1e42e808f`  |
| 1826   | No file              | `d4a1e42e808f`  |
| 1822   | No file              | `d4a1e42e808f`  |
| 1818   | No file              | `d4a1e42e808f`  |
| 1804   | No file              | `d4a1e42e808f`  |
| 1794   | No file              | `d4a1e42e808f`  |
| 1790   | No file              | `d4a1e42e808f`  |
| 1784   | No file              | `d4a1e42e808f`  |
| 1774   | No file              | `d4a1e42e808f`  |
| 1771   | No file              | `d4a1e42e808f`  |
| 1762   | No file              | `d4a1e42e808f`  |
| 1759   | No file              | `d4a1e42e808f`  |
| 1754   | No file              | `d4a1e42e808f`  |
| 1749   | No file              | `d4a1e42e808f`  |
| 1743   | No file              | `d4a1e42e808f`  |
| 1737   | No file              | `d4a1e42e808f`  |
| 1731   | No file              | `d4a1e42e808f`  |
| 1725   | No file              | `d4a1e42e808f`  |
| 1717   | No file              | `d4a1e42e808f`  |
| 1710   | No file              | `d4a1e42e808f`  |
| 1704   | No file              | `d4a1e42e808f`  |
| 1698   | No file              | `d4a1e42e808f`  |
| 1690   | No file              | `d4a1e42e808f`  |
| 1685   | No file              | `d4a1e42e808f`  |
| 1680   | No file              | `d4a1e42e808f`  |
| 1674   | No file              | `d4a1e42e808f`  |
| 1668   | No file              | `d4a1e42e808f`  |
| 1659   | No file              | `d4a1e42e808f`  |
| 1649   | No file              | `d4a1e42e808f`  |
| 1642   | No file              | `d4a1e42e808f`  |
| 1636   | No file              | `d4a1e42e808f`  |
| 1628   | No file              | `d4a1e42e808f`  |
| 1622   | No file              | `d4a1e42e808f`  |
| 1614   | No file              | `d4a1e42e808f`  |
| 1608   | No file              | `d4a1e42e808f`  |
| 1602   | No file              | `d4a1e42e808f`  |
| 1598   | No file              | `d4a1e42e808f`  |
| 1594   | No file              | `d4a1e42e808f`  |
| 1590   | No file              | `d4a1e42e808f`  |
| 1587   | No file              | `d4a1e42e808f`  |
| 1584   | No file              | `d4a1e42e808f`  |
| 1579   | No file              | `d4a1e42e808f`  |
| 1572   | No file              | `d4a1e42e808f`  |
| 1565   | No file              | `d4a1e42e808f`  |
| 1559   | No file              | `d4a1e42e808f`  |
| 1554   | No file              | `d4a1e42e808f`  |
| 1547   | No file              | `d4a1e42e808f`  |
| 1537   | No file              | `d4a1e42e808f`  |
| 1529   | No file              | `d4a1e42e808f`  |
| 1524   | No file              | `d4a1e42e808f`  |
| 1519   | No file              | `d4a1e42e808f`  |
| 1509   | No file              | `d4a1e42e808f`  |
| 1506   | No file              | `d4a1e42e808f`  |
| 1504   | No file              | `d4a1e42e808f`  |
| 1500   | No file              | `d4a1e42e808f`  |
| 1493   | No file              | `d4a1e42e808f`  |
| 1489   | No file              | `d4a1e42e808f`  |
| 1485   | No file              | `d4a1e42e808f`  |
| 1481   | No file              | `d4a1e42e808f`  |
| 1474   | No file              | `d4a1e42e808f`  |
| 1466   | No file              | `d4a1e42e808f`  |
| 1462   | No file              | `d4a1e42e808f`  |
| 1459   | No file              | `d4a1e42e808f`  |
| 1453   | No file              | `d4a1e42e808f`  |
| 1450   | No file              | `d4a1e42e808f`  |
| 1445   | No file              | `d4a1e42e808f`  |
| 1439   | No file              | `d4a1e42e808f`  |
| 1433   | No file              | `d4a1e42e808f`  |
| 1430   | No file              | `d4a1e42e808f`  |
| 1426   | No file              | `d4a1e42e808f`  |
| 1421   | No file              | `d4a1e42e808f`  |
| 1417   | No file              | `d4a1e42e808f`  |
| 1416   | No file              | `d4a1e42e808f`  |
| 1409   | No file              | `d4a1e42e808f`  |
| 1405   | No file              | `d4a1e42e808f`  |
| 1401   | No file              | `d4a1e42e808f`  |
| 1396   | No file              | `d4a1e42e808f`  |
| 1391   | No file              | `d4a1e42e808f`  |
| 1390   | No file              | `d4a1e42e808f`  |
| 1386   | No file              | `d4a1e42e808f`  |
| 1381   | No file              | `d4a1e42e808f`  |
| 1379   | No file              | `d4a1e42e808f`  |
| 1372   | No file              | `d4a1e42e808f`  |
| 1366   | No file              | `d4a1e42e808f`  |
| 1364   | No file              | `d4a1e42e808f`  |
| 1363   | No file              | `d4a1e42e808f`  |
| 1360   | No file              | `d4a1e42e808f`  |
| 1358   | No file              | `d4a1e42e808f`  |
| 1355   | No file              | `d4a1e42e808f`  |
| 1351   | No file              | `d4a1e42e808f`  |
| 1348   | No file              | `d4a1e42e808f`  |
| 1346   | No file              | `d4a1e42e808f`  |
| 1341   | No file              | `d4a1e42e808f`  |
| 1340   | No file              | `d4a1e42e808f`  |
| 1338   | No file              | `d4a1e42e808f`  |
| 1335   | No file              | `d4a1e42e808f`  |
| 1333   | No file              | `d4a1e42e808f`  |
| 1329   | No file              | `d4a1e42e808f`  |
| 1327   | No file              | `d4a1e42e808f`  |
| 1324   | No file              | `d4a1e42e808f`  |
| 1321   | No file              | `d4a1e42e808f`  |
| 1319   | No file              | `d4a1e42e808f`  |
| 1318   | No file              | `d4a1e42e808f`  |
| 1316   | No file              | `d4a1e42e808f`  |
| 1313   | No file              | `d4a1e42e808f`  |
| 1311   | No file              | `d4a1e42e808f`  |
| 1309   | No file              | `d4a1e42e808f`  |
| 1304   | No file              | `d4a1e42e808f`  |
| 1292   | No file              | `d4a1e42e808f`  |
| 1286   | No file              | `d4a1e42e808f`  |
| 1280   | No file              | `d4a1e42e808f`  |
| 1276   | No file              | `d4a1e42e808f`  |
| 1267   | No file              | `d4a1e42e808f`  |
| 1261   | No file              | `d4a1e42e808f`  |
| 1256   | No file              | `d4a1e42e808f`  |
| 1250   | No file              | `d4a1e42e808f`  |
| 1246   | No file              | `d4a1e42e808f`  |
| 1239   | No file              | `d4a1e42e808f`  |
| 1230   | No file              | `d4a1e42e808f`  |
| 1226   | No file              | `d4a1e42e808f`  |
| 1220   | No file              | `d4a1e42e808f`  |
| 1217   | No file              | `d4a1e42e808f`  |
| 1211   | No file              | `d4a1e42e808f`  |
| 1210   | No file              | `d4a1e42e808f`  |
| 1208   | No file              | `d4a1e42e808f`  |
| 1203   | No file              | `d4a1e42e808f`  |
| 1197   | No file              | `d4a1e42e808f`  |
| 1194   | No file              | `d4a1e42e808f`  |
| 1192   | No file              | `d4a1e42e808f`  |
| 1187   | No file              | `d4a1e42e808f`  |
| 1183   | No file              | `d4a1e42e808f`  |
| 1177   | No file              | `d4a1e42e808f`  |
| 1173   | No file              | `d4a1e42e808f`  |
| 1167   | No file              | `d4a1e42e808f`  |
| 1164   | No file              | `d4a1e42e808f`  |
| 1156   | No file              | `d4a1e42e808f`  |
| 1149   | No file              | `d4a1e42e808f`  |
| 1144   | No file              | `d4a1e42e808f`  |
| 1137   | No file              | `d4a1e42e808f`  |
| 1132   | No file              | `d4a1e42e808f`  |
| 1127   | No file              | `d4a1e42e808f`  |
| 1122   | No file              | `d4a1e42e808f`  |
| 1118   | No file              | `d4a1e42e808f`  |
| 1114   | No file              | `d4a1e42e808f`  |
| 1109   | No file              | `d4a1e42e808f`  |
| 1102   | No file              | `d4a1e42e808f`  |
| 1096   | No file              | `d4a1e42e808f`  |
| 1088   | No file              | `d4a1e42e808f`  |
| 1081   | No file              | `d4a1e42e808f`  |
| 1076   | No file              | `d4a1e42e808f`  |
| 1069   | No file              | `d4a1e42e808f`  |
| 1064   | No file              | `d4a1e42e808f`  |
| 1058   | No file              | `d4a1e42e808f`  |
| 1051   | No file              | `d4a1e42e808f`  |
| 1044   | No file              | `d4a1e42e808f`  |
| 1036   | No file              | `d4a1e42e808f`  |
| 1026   | No file              | `d4a1e42e808f`  |
| 1016   | No file              | `d4a1e42e808f`  |
| 1009   | No file              | `d4a1e42e808f`  |
| 1005   | No file              | `d4a1e42e808f`  |
| 1000   | No file              | `d4a1e42e808f`  |
| 998    | No file              | `d4a1e42e808f`  |
| 990    | No file              | `d4a1e42e808f`  |
| 979    | No file              | `d4a1e42e808f`  |
| 972    | No file              | `d4a1e42e808f`  |
| 963    | No file              | `d4a1e42e808f`  |
| 955    | No file              | `d4a1e42e808f`  |
| 946    | No file              | `d4a1e42e808f`  |
| 938    | No file              | `d4a1e42e808f`  |
| 927    | No file              | `d4a1e42e808f`  |
| 911    | No file              | `d4a1e42e808f`  |
| 904    | No file              | `d4a1e42e808f`  |
| 899    | No file              | `d4a1e42e808f`  |
| 894    | No file              | `d4a1e42e808f`  |
| 885    | No file              | `d4a1e42e808f`  |
| 879    | No file              | `d4a1e42e808f`  |
| 872    | No file              | `d4a1e42e808f`  |
| 864    | No file              | `d4a1e42e808f`  |
| 855    | No file              | `d4a1e42e808f`  |
| 853    | No file              | `d4a1e42e808f`  |
| 845    | No file              | `d4a1e42e808f`  |
| 837    | No file              | `d4a1e42e808f`  |
| 829    | No file              | `d4a1e42e808f`  |
| 822    | No file              | `d4a1e42e808f`  |
| 814    | No file              | `d4a1e42e808f`  |
| 805    | No file              | `d4a1e42e808f`  |
| 794    | No file              | `d4a1e42e808f`  |
| 787    | No file              | `d4a1e42e808f`  |
| 780    | No file              | `d4a1e42e808f`  |
| 771    | No file              | `d4a1e42e808f`  |
| 760    | No file              | `d4a1e42e808f`  |
| 748    | No file              | `d4a1e42e808f`  |
| 741    | No file              | `d4a1e42e808f`  |
| 736    | No file              | `d4a1e42e808f`  |
| 731    | No file              | `d4a1e42e808f`  |
| 723    | No file              | `d4a1e42e808f`  |
| 711    | No file              | `d4a1e42e808f`  |
| 707    | No file              | `d4a1e42e808f`  |
| 697    | No file              | `d4a1e42e808f`  |
| 689    | No file              | `d4a1e42e808f`  |
| 683    | No file              | `d4a1e42e808f`  |
| 678    | No file              | `d4a1e42e808f`  |
| 670    | No file              | `d4a1e42e808f`  |
| 661    | No file              | `d4a1e42e808f`  |
| 656    | No file              | `d4a1e42e808f`  |
| 652    | No file              | `d4a1e42e808f`  |
| 643    | No file              | `d4a1e42e808f`  |
| 637    | No file              | `d4a1e42e808f`  |
| 630    | No file              | `d4a1e42e808f`  |
| 627    | No file              | `d4a1e42e808f`  |
| 621    | No file              | `d4a1e42e808f`  |
| 617    | No file              | `d4a1e42e808f`  |
| 615    | No file              | `d4a1e42e808f`  |
| 606    | No file              | `d4a1e42e808f`  |
| 599    | No file              | `d4a1e42e808f`  |
| 592    | No file              | `d4a1e42e808f`  |
| 586    | No file              | `d4a1e42e808f`  |
| 577    | No file              | `d4a1e42e808f`  |
| 569    | No file              | `d4a1e42e808f`  |
| 561    | No file              | `d4a1e42e808f`  |
| 554    | No file              | `d4a1e42e808f`  |
| 542    | No file              | `d4a1e42e808f`  |
| 532    | No file              | `d4a1e42e808f`  |
| 531    | No file              | `d4a1e42e808f`  |
| 526    | No file              | `d4a1e42e808f`  |
| 521    | No file              | `d4a1e42e808f`  |
| 517    | No file              | `d4a1e42e808f`  |
| 510    | No file              | `d4a1e42e808f`  |
| 508    | No file              | `d4a1e42e808f`  |
| 504    | No file              | `d4a1e42e808f`  |
| 497    | No file              | `d4a1e42e808f`  |
| 491    | No file              | `d4a1e42e808f`  |
| 485    | No file              | `d4a1e42e808f`  |
| 478    | No file              | `d4a1e42e808f`  |
| 472    | No file              | `d4a1e42e808f`  |
| 466    | No file              | `d4a1e42e808f`  |
| 457    | No file              | `d4a1e42e808f`  |
| 452    | No file              | `d4a1e42e808f`  |
| 449    | No file              | `d4a1e42e808f`  |
| 435    | No file              | `d4a1e42e808f`  |

<!-- versions:end -->

## Companion Files

| File                                                          | Required | Role                                                      |
| ------------------------------------------------------------- | -------- | --------------------------------------------------------- |
| [`dropuimaincategoryinfo.bss`](dropuimaincategoryinfo_bss.md) | Optional | Region tabs: tab key -> territory, for the Region column  |
| [`dropuitaginfo.bss`](dropuitaginfo_bss.md)                   | Optional | Tag pill colours for the Tags column                      |
| `languagedata_en.loc`                                         | Optional | Zone names (116), categories (115), tags (117), territories (12), monsters (6), items (0), quests (18), regions (17), titles (1), nodes (29) |

[`dropuisubcategoryinfo.bss`](dropuisubcategoryinfo_bss.md) holds the filter
categories of `sub_category_keys`; the handler names them from LOC type 115
alone.

`dropuiurlinfo.bss` (20 bytes) is an empty PABR table on client 3458 (count
0); see [empty](empty_bss.md).

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys in `monster_ids` to u32.

### File Layout

PABR block with variable-length rows, followed by the same counted string
table and 8-byte trailer as [`npcsimply.bss`](npcsimply_bss.md#string-table-variable-4-bytes--strings)
(`_common/pabr_strings.py`).

| Offset              | Type                      | Field              | Notes                                        |
| ------------------- | ------------------------- | ------------------ | -------------------------------------------- |
| `+0x00`             | char[4]                   | magic              | ASCII `PABR`                                 |
| `+0x04`             | u32                       | count              | Number of rows; 112 on client 3458           |
| `+0x08`             | Hunting Ground Row[count] | rows               | Variable-length rows, read in order          |
| `rows+0x00`         | String Table              | string_table       | 112 wide strings, one Korean name per row    |
| `string_table+0x00` | u32                       | string_table_start | Where the rows end |
| `string_table+0x04` | u32                       | zero               | Always `0`                                   |

Rows are sorted by key, which runs from 0 to 119 with gaps (2, 4, 7, 8, 14,
15, 16 and 49 are missing).

### Hunting Ground Row (variable: 85 bytes + lists)

A list is a u32 count followed by that many values.

| Offset                   | Type                        | Field                    | Notes                                                                 |
| ------------------------ | --------------------------- | ------------------------ | --------------------------------------------------------------------- |
| `+0x00`                  | u32                         | key                      | Hunting ground key; LOC type 116 `str_id1`                            |
| `+0x04`                  | u32                         | main_category_key        | Region tab, 1 to 13, a `dropuimaincategoryinfo.bss` key               |
| `+0x08`                  | u32                         | sub_category_key_count   | Number of `sub_category_keys`                                         |
| `+0x0C`                  | u32[sub_category_key_count] | sub_category_keys        | Filter categories (`dropuisubcategoryinfo.bss` keys, LOC type 115); empty on 13 rows |
| `sub_category_keys+0x00` | u32                         | name_ref                 | String table index of the Korean name; unique per row                 |
| `sub_category_keys+0x04` | u32                         | monster_id_count         | Number of `monster_ids`                                               |
| `sub_category_keys+0x08` | u32[monster_id_count]       | monster_ids              | Character IDs (LOC type 6), 1 to 17 per row                           |
| `monster_ids+0x00`       | u32                         | repeat_quest_key_count   | Number of `repeat_quest_keys`                                         |
| `monster_ids+0x04`       | u32[repeat_quest_key_count] | repeat_quest_keys        | Packed quest keys: low u16 quest chain, high u16 quest (LOC type 18 `str_id1` / `str_id2`), as in `allquestlist.bss`; repeat, daily and weekly quests |
| `repeat_quest_keys+0x00` | u32                         | sudden_quest_key_count   | Number of `sudden_quest_keys`                                         |
| `repeat_quest_keys+0x04` | u32[sudden_quest_key_count] | sudden_quest_keys        | Packed like `repeat_quest_keys`; subjugation and season quests, on 27 rows (13 of them in Valencia) |
| `sudden_quest_keys+0x00` | u32                         | drop_item_count          | Number of `drop_item_ids`                                             |
| `sudden_quest_keys+0x04` | u32[drop_item_count]        | drop_item_ids            | Item IDs (LOC type 0), plain IDs with no enchant level, in the window's display order |
| `drop_item_ids+0x00`     | u32                         | tag_key_count            | Number of `tag_keys`                                                  |
| `drop_item_ids+0x04`     | u32[tag_key_count]          | tag_keys                 | Tag keys, LOC type 117 (`#LotsOfMobs`, `#CombatEXP`)                  |
| `tag_keys+0x00`          | u32                         | region_key_count         | Number of `region_keys`                                               |
| `tag_keys+0x04`          | u16[region_key_count]       | region_keys              | Region keys, LOC type 17; a zone can span several regions (Mansha Forest: 289 and 523) |
| `region_keys+0x00`       | u32                         | title_key_count          | Number of `title_keys`                                                |
| `region_keys+0x04`       | u32[title_key_count]        | title_keys               | Titles earned in the zone, LOC type 1 (`Mansha Slayer`)               |
| `title_keys+0x00`        | f32[3]                      | position                 | World position for the navigation guide; `0, 0, 0` on 21 rows         |
| `title_keys+0x0C`        | f32                         | recommended_ap           | The "Recommended AP" of the worldmap marker label                     |
| `title_keys+0x10`        | f32                         | recommended_dp           | Recommended DP                                                        |
| `title_keys+0x14`        | u32                         | node_key                 | `exploration.bss` node key (LOC type 29); `0` on 6 rows               |
| `title_keys+0x18`        | f32                         | total_ap                 | The "AP (Total Stat)" of the worldmap marker label                    |
| `title_keys+0x1C`        | f32                         | total_dp                 | Recommended DP (Total Stat)                                           |
| `title_keys+0x20`        | u32                         | limited_ap               | Max AP Limit                                                          |
| `title_keys+0x24`        | u32                         | limited_ap_apply_percent | Percent of the AP above `limited_ap` that still applies; `0` on 13 rows |
| `title_keys+0x28`        | u8                          | tribe_type               | Monster species, 0 to 4; see `tribe_type` Values                      |

All 112 rows walk to exactly `string_table_start` with the u16 `monster_ids` of Layout 1 on client
3458, and with this layout on client 3561.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                      |
| ------- | ------------------ | ------------ | ------------------------------------------ |
| `+0x00` | u32                | string_count | 112 on client 3458                         |
| `+0x04` | pstr[string_count] | strings      | Korean zone names; `name_ref` indexes them |

## Layout 1

`monster_ids` holds u16 character keys.

### Hunting Ground Row (variable: 85 bytes + lists)

| Offset                   | Type                        | Field                    | Notes                                                                 |
| ------------------------ | --------------------------- | ------------------------ | --------------------------------------------------------------------- |
| `+0x00`                  | u32                         | key | |
| `+0x04`                  | u32                         | main_category_key | |
| `+0x08`                  | u32                         | sub_category_key_count | |
| `+0x0C`                  | u32[sub_category_key_count] | sub_category_keys | |
| `sub_category_keys+0x00` | u32                         | name_ref | |
| `sub_category_keys+0x04` | u32                         | monster_id_count | |
| `sub_category_keys+0x08` | u16[monster_id_count]       | monster_ids | |
| `monster_ids+0x00`       | u32                         | repeat_quest_key_count | |
| `monster_ids+0x04`       | u32[repeat_quest_key_count] | repeat_quest_keys | |
| `repeat_quest_keys+0x00` | u32                         | sudden_quest_key_count | |
| `repeat_quest_keys+0x04` | u32[sudden_quest_key_count] | sudden_quest_keys | |
| `sudden_quest_keys+0x00` | u32                         | drop_item_count | |
| `sudden_quest_keys+0x04` | u32[drop_item_count]        | drop_item_ids | |
| `drop_item_ids+0x00`     | u32                         | tag_key_count | |
| `drop_item_ids+0x04`     | u32[tag_key_count]          | tag_keys | |
| `tag_keys+0x00`          | u32                         | region_key_count | |
| `tag_keys+0x04`          | u16[region_key_count]       | region_keys | |
| `region_keys+0x00`       | u32                         | title_key_count | |
| `region_keys+0x04`       | u32[title_key_count]        | title_keys | |
| `title_keys+0x00`        | f32[3]                      | position | |
| `title_keys+0x0C`        | f32                         | recommended_ap | |
| `title_keys+0x10`        | f32                         | recommended_dp | |
| `title_keys+0x14`        | u32                         | node_key | |
| `title_keys+0x18`        | f32                         | total_ap | |
| `title_keys+0x1C`        | f32                         | total_dp | |
| `title_keys+0x20`        | u32                         | limited_ap | |
| `title_keys+0x24`        | u32                         | limited_ap_apply_percent | |
| `title_keys+0x28`        | u8                          | tribe_type | |

## `tribe_type` Values

The client enum `__eNewTribeType_*`; the drop window labels each value with a
`GAME` sheet string (LOC type 37) and says which Extra AP applies
(`LUA_DROPITEM_<X>_TOOLTIP_DESC`).

| Value | Enum         | Label key                              | Label                 | Rows | Extra AP that applies             |
| ----- | ------------ | -------------------------------------- | --------------------- | ---- | --------------------------------- |
| 0     | `Human`      | `LUA_DROPITEM_HUMAN_TOOLTIP_NAME`      | Humans                | 21   | Extra AP Against Humans           |
| 1     | `NonHuman`   | `LUA_DROPITEM_AIN_TOOLTIP_NAME`        | Demihumans            | 34   | Extra AP Against Demihumans       |
| 2     | `Others`     | `LUA_DROPITEM_NORMAL_TOOLTIP_NAME`     | Normal                | 22   | Extra AP Against Monsters         |
| 3     | `Kamasilvia` | `LUA_DROPITEM_KAMASILVIA_TOOLTIP_NAME` | Kamasylvian Monsters  | 21   | Extra AP Against Kamasylvian Monsters |
| 4     | `Edania`     | `LUA_DROPITEM_EDANIA_TOOLTIP_NAME`     | Edanian Monsters      | 14   | Extra AP Against Edanian Monsters |

The Lua lists the five enum names with their label keys in this order, and the
zones match: `0` bandits, pirates, Abandoned Monastery and the Elvia human
zones; `1` Mansha Forest, Catfishman Camp, Rhutum Outstation; `2` Hexe
Sanctuary, Soldier's Grave, Cyclops Land; `3` Polly's Forest, Navarn Steppe,
Ash Forest, Olun's Valley; `4` Aetherion Castle to Scales of Judgment.

## Notes

- Since client 3464 every one of the 112 names opens with a level, in the
  Korean string table (`Lv.74 아레시온 신전`) and in LOC type 116
  (`Lv. 74 Aresion Temple`). The node names (LOC type 29) carry none. The
  handler shows the names as stored.
- The drop item window Lua (`window/dropitem/panel_window_renewdropitem_all_1`)
  reads the row through `ToClient_getDropUIHuntingGroundStaticStatusWrapper`;
  its getters match the fields: `getMainCategoryKey`,
  `getSubCategoryKeyByIndex`, `getName`, `getRepeatQuestNoByIndex`,
  `getSuddenQuestNoByIndex`, `getDropItemStaticStatusWrapper`,
  `getTagKeyByIndex`, `getRegionKeyRawByIndex`,
  `getDropTitleStaticStatusWrapper`, `getWayPointKey`, `getLimitedAP`,
  `getLAPApplyPercent` and `getTribeType`.
- The Max AP Limit text is `LUA_DROPINFO_MAXAP` (`{appoint}({appercent}%)`)
  or, when the percent is 0, `LUA_DROPINFO_MAXAP_NONE_PERCENT` (`{appoint}
  effective limit`); `LUA_DROPINFO_MAXAP_DESC` explains that only that share of
  the AP above the limit applies.
- The AP values equal the worldmap marker labels of the same zone: Aresion
  Temple stores 415 and 2455, and its marker reads "Recommended AP: 415" and
  "AP (Total Stat): 2455". `limited_ap` sits 30 above `total_ap` on 67 rows
  (2455 -> 2485, 2570 -> 2600).
- LOC type 116 names all 112 rows and has one more key, 49, with no row.
  Every monster, item, tag, region, title, node and quest ID in the file has
  LOC text on client 3458.
- The `CHARACTER_HUNTING_GROUNDS` lookup index inverts `monster_ids`
  (character key -> the keys of the rows that list it), and
  `HUNTING_GROUND_NAME_KR` holds `name_kr` by key, the fallback when LOC type
  116 has no name. The [`monstergroup.dbss`](../dbss/monstergroup_dbss.md) Hunting
  Grounds column reads both and links each zone to its row here.
- `drop_item_ids` holds plain item IDs (`28` Prognyl Silver Bar, `721002`
  Ancient Spirit Dust), not the packed `itemenchant.dbss` key.
- bdo-viewer (built on bdo-data-extractor) counts 105 zones; the file holds
  112 rows.
