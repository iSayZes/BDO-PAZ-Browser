# `questrandomgroup.bss` Format

## Purpose

The random quest groups that the quest condition `checkRandomGroup(group, index)` in [`quest.dbss`](../dbss/quest_dbss.md) reads. Each 32-byte row names a group key, the number of quest slots in the group and the quest chain they belong to. On client 3474 the file holds one group: key `1`, 37 slots, chain 2322, the `[Academy] [Weekly ...]` quests of the Olvia Academy. The plain PABR file holds the rows, then an empty string table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records               | Row bytes |
| ------ | -------------- | ---------------------- | ----- | --------------------- | --------- |
| 1      | 3125 and later | `questrandomgroup.bss` | 52    | 1 Row, 1 String Table | 32        |

| Layout | File                   | Known        | Unknown      |
| ------ | ---------------------- | ------------ | ------------ |
| 1      | `questrandomgroup.bss` | 29 B (55.8%) | 23 B (44.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `d3ad914e4f29`  |
| 3561   | Layout 1             | `d3ad914e4f29`  |
| 3537   | Layout 1             | `d3ad914e4f29`  |
| 3483   | Layout 1             | `d3ad914e4f29`  |
| 3482   | Layout 1             | `d3ad914e4f29`  |
| 3474   | Layout 1             | `d3ad914e4f29`  |
| 3473   | Layout 1             | `d3ad914e4f29`  |
| 3464   | Layout 1             | `d3ad914e4f29`  |
| 3458   | Layout 1             | `d3ad914e4f29`  |
| 3454   | Layout 1             | `d3ad914e4f29`  |
| 3444   | Layout 1             | `d3ad914e4f29`  |
| 3435   | Layout 1             | `d3ad914e4f29`  |
| 3426   | Layout 1             | `d3ad914e4f29`  |
| 3418   | Layout 1             | `d3ad914e4f29`  |
| 3412   | Layout 1             | `d3ad914e4f29`  |
| 3402   | Layout 1             | `d3ad914e4f29`  |
| 3396   | Layout 1             | `d3ad914e4f29`  |
| 3387   | Layout 1             | `d3ad914e4f29`  |
| 3381   | Layout 1             | `d3ad914e4f29`  |
| 3373   | Layout 1             | `d3ad914e4f29`  |
| 3364   | Layout 1             | `d3ad914e4f29`  |
| 3356   | Layout 1             | `d3ad914e4f29`  |
| 3349   | Layout 1             | `d3ad914e4f29`  |
| 3342   | Layout 1             | `d3ad914e4f29`  |
| 3335   | Layout 1             | `d3ad914e4f29`  |
| 3326   | Layout 1             | `d3ad914e4f29`  |
| 3321   | Layout 1             | `d3ad914e4f29`  |
| 3314   | Layout 1             | `d3ad914e4f29`  |
| 3303   | Layout 1             | `d3ad914e4f29`  |
| 3302   | Layout 1             | `d3ad914e4f29`  |
| 3293   | Layout 1             | `d3ad914e4f29`  |
| 3283   | Layout 1             | `d3ad914e4f29`  |
| 3275   | Layout 1             | `d3ad914e4f29`  |
| 3267   | Layout 1             | `d3ad914e4f29`  |
| 3258   | Layout 1             | `d3ad914e4f29`  |
| 3251   | Layout 1             | `d3ad914e4f29`  |
| 3242   | Layout 1             | `d3ad914e4f29`  |
| 3235   | Layout 1             | `d3ad914e4f29`  |
| 3229   | Layout 1             | `d3ad914e4f29`  |
| 3212   | Layout 1             | `d3ad914e4f29`  |
| 3203   | Layout 1             | `d3ad914e4f29`  |
| 3193   | Layout 1             | `d3ad914e4f29`  |
| 3186   | Layout 1             | `d3ad914e4f29`  |
| 3177   | No documented layout | `d3ad914e4f29`  |
| 3169   | No documented layout | `d3ad914e4f29`  |
| 3158   | Layout 1             | `d3ad914e4f29`  |
| 3151   | Layout 1             | `d3ad914e4f29`  |
| 3144   | Layout 1             | `d3ad914e4f29`  |
| 3133   | Layout 1             | `d3ad914e4f29`  |
| 3125   | Layout 1             | `d3ad914e4f29`  |
| 3118   | No file              | `d3ad914e4f29`  |
| 3111   | No file              | `d3ad914e4f29`  |
| 3103   | No file              | `d3ad914e4f29`  |
| 3095   | No file              | `d3ad914e4f29`  |
| 3086   | No file              | `d3ad914e4f29`  |
| 3072   | No file              | `d3ad914e4f29`  |
| 3062   | No file              | `d3ad914e4f29`  |
| 3052   | No file              | `d3ad914e4f29`  |
| 3045   | No file              | `d3ad914e4f29`  |
| 3037   | No file              | `d3ad914e4f29`  |
| 3030   | No file              | `d3ad914e4f29`  |
| 3021   | No file              | `d3ad914e4f29`  |
| 3012   | No file              | `d3ad914e4f29`  |
| 3002   | No file              | `d3ad914e4f29`  |
| 2995   | No file              | `d3ad914e4f29`  |
| 2987   | No file              | `d3ad914e4f29`  |
| 2978   | No file              | `d3ad914e4f29`  |
| 2970   | No file              | `d3ad914e4f29`  |
| 2959   | No file              | `d3ad914e4f29`  |
| 2951   | No file              | `d3ad914e4f29`  |
| 2942   | No file              | `d3ad914e4f29`  |
| 2935   | No file              | `d3ad914e4f29`  |
| 2932   | No file              | `d3ad914e4f29`  |
| 2923   | No file              | `d3ad914e4f29`  |
| 2919   | No file              | `d3ad914e4f29`  |
| 2907   | No file              | `d3ad914e4f29`  |
| 2900   | No file              | `d3ad914e4f29`  |
| 2891   | No file              | `d3ad914e4f29`  |
| 2882   | No file              | `d3ad914e4f29`  |
| 2872   | No file              | `d3ad914e4f29`  |
| 2863   | No file              | `d3ad914e4f29`  |
| 2855   | No file              | `d3ad914e4f29`  |
| 2849   | No file              | `d3ad914e4f29`  |
| 2844   | No file              | `d3ad914e4f29`  |
| 2834   | No file              | `d3ad914e4f29`  |
| 2825   | No file              | `d3ad914e4f29`  |
| 2819   | No file              | `d3ad914e4f29`  |
| 2811   | No file              | `d3ad914e4f29`  |
| 2803   | No file              | `d3ad914e4f29`  |
| 2794   | No file              | `d3ad914e4f29`  |
| 2783   | No file              | `d3ad914e4f29`  |
| 2774   | No file              | `d3ad914e4f29`  |
| 2765   | No file              | `d3ad914e4f29`  |
| 2756   | No file              | `d3ad914e4f29`  |
| 2750   | No file              | `d3ad914e4f29`  |
| 2743   | No file              | `d3ad914e4f29`  |
| 2736   | No file              | `d3ad914e4f29`  |
| 2726   | No file              | `d3ad914e4f29`  |
| 2717   | No file              | `d3ad914e4f29`  |
| 2709   | No file              | `d3ad914e4f29`  |
| 2703   | No file              | `d3ad914e4f29`  |
| 2695   | No file              | `d3ad914e4f29`  |
| 2684   | No file              | `d3ad914e4f29`  |
| 2672   | No file              | `d3ad914e4f29`  |
| 2665   | No file              | `d3ad914e4f29`  |
| 2657   | No file              | `d3ad914e4f29`  |
| 2649   | No file              | `d3ad914e4f29`  |
| 2644   | No file              | `d3ad914e4f29`  |
| 2637   | No file              | `d3ad914e4f29`  |
| 2629   | No file              | `d3ad914e4f29`  |
| 2619   | No file              | `d3ad914e4f29`  |
| 2612   | No file              | `d3ad914e4f29`  |
| 2606   | No file              | `d3ad914e4f29`  |
| 2602   | No file              | `d3ad914e4f29`  |
| 2601   | No file              | `d3ad914e4f29`  |
| 2592   | No file              | `d3ad914e4f29`  |
| 2583   | No file              | `d3ad914e4f29`  |
| 2575   | No file              | `d3ad914e4f29`  |
| 2567   | No file              | `d3ad914e4f29`  |
| 2560   | No file              | `d3ad914e4f29`  |
| 2553   | No file              | `d3ad914e4f29`  |
| 2545   | No file              | `d3ad914e4f29`  |
| 2538   | No file              | `d3ad914e4f29`  |
| 2529   | No file              | `d3ad914e4f29`  |
| 2519   | No file              | `d3ad914e4f29`  |
| 2513   | No file              | `d3ad914e4f29`  |
| 2510   | No file              | `d3ad914e4f29`  |
| 2507   | No file              | `d3ad914e4f29`  |
| 2503   | No file              | `d3ad914e4f29`  |
| 2498   | No file              | `d3ad914e4f29`  |
| 2492   | No file              | `d3ad914e4f29`  |
| 2487   | No file              | `d3ad914e4f29`  |
| 2480   | No file              | `d3ad914e4f29`  |
| 2474   | No file              | `d3ad914e4f29`  |
| 2468   | No file              | `d3ad914e4f29`  |
| 2460   | No file              | `d3ad914e4f29`  |
| 2453   | No file              | `d3ad914e4f29`  |
| 2444   | No file              | `d3ad914e4f29`  |
| 2438   | No file              | `d3ad914e4f29`  |
| 2434   | No file              | `d3ad914e4f29`  |
| 2429   | No file              | `d3ad914e4f29`  |
| 2421   | No file              | `d3ad914e4f29`  |
| 2414   | No file              | `d3ad914e4f29`  |
| 2407   | No file              | `d3ad914e4f29`  |
| 2401   | No file              | `d3ad914e4f29`  |
| 2397   | No file              | `d3ad914e4f29`  |
| 2393   | No file              | `d3ad914e4f29`  |
| 2384   | No file              | `d3ad914e4f29`  |
| 2378   | No file              | `d3ad914e4f29`  |
| 2372   | No file              | `d3ad914e4f29`  |
| 2358   | No file              | `d3ad914e4f29`  |
| 2352   | No file              | `d3ad914e4f29`  |
| 2347   | No file              | `d3ad914e4f29`  |
| 2343   | No file              | `d3ad914e4f29`  |
| 2335   | No file              | `d3ad914e4f29`  |
| 2327   | No file              | `d3ad914e4f29`  |
| 2324   | No file              | `d3ad914e4f29`  |
| 2319   | No file              | `d3ad914e4f29`  |
| 2313   | No file              | `d3ad914e4f29`  |
| 2308   | No file              | `d3ad914e4f29`  |
| 2302   | No file              | `d3ad914e4f29`  |
| 2295   | No file              | `d3ad914e4f29`  |
| 2290   | No file              | `d3ad914e4f29`  |
| 2284   | No file              | `d3ad914e4f29`  |
| 2276   | No file              | `d3ad914e4f29`  |
| 2269   | No file              | `d3ad914e4f29`  |
| 2259   | No file              | `d3ad914e4f29`  |
| 2250   | No file              | `d3ad914e4f29`  |
| 2243   | No file              | `d3ad914e4f29`  |
| 2235   | No file              | `d3ad914e4f29`  |
| 2229   | No file              | `d3ad914e4f29`  |
| 2224   | No file              | `d3ad914e4f29`  |
| 2218   | No file              | `d3ad914e4f29`  |
| 2215   | No file              | `d3ad914e4f29`  |
| 2207   | No file              | `d3ad914e4f29`  |
| 2203   | No file              | `d3ad914e4f29`  |
| 2196   | No file              | `d3ad914e4f29`  |
| 2192   | No file              | `d3ad914e4f29`  |
| 2189   | No file              | `d3ad914e4f29`  |
| 2183   | No file              | `d3ad914e4f29`  |
| 2179   | No file              | `d3ad914e4f29`  |
| 2171   | No file              | `d3ad914e4f29`  |
| 2163   | No file              | `d3ad914e4f29`  |
| 2156   | No file              | `d3ad914e4f29`  |
| 2151   | No file              | `d3ad914e4f29`  |
| 2147   | No file              | `d3ad914e4f29`  |
| 2142   | No file              | `d3ad914e4f29`  |
| 2138   | No file              | `d3ad914e4f29`  |
| 2134   | No file              | `d3ad914e4f29`  |
| 2130   | No file              | `d3ad914e4f29`  |
| 2122   | No file              | `d3ad914e4f29`  |
| 2107   | No file              | `d3ad914e4f29`  |
| 2098   | No file              | `d3ad914e4f29`  |
| 2089   | No file              | `d3ad914e4f29`  |
| 2081   | No file              | `d3ad914e4f29`  |
| 2073   | No file              | `d3ad914e4f29`  |
| 2067   | No file              | `d3ad914e4f29`  |
| 2063   | No file              | `d3ad914e4f29`  |
| 2059   | No file              | `d3ad914e4f29`  |
| 2052   | No file              | `d3ad914e4f29`  |
| 2044   | No file              | `d3ad914e4f29`  |
| 2039   | No file              | `d3ad914e4f29`  |
| 2032   | No file              | `d3ad914e4f29`  |
| 2025   | No file              | `d3ad914e4f29`  |
| 2011   | No file              | `d3ad914e4f29`  |
| 2005   | No file              | `d3ad914e4f29`  |
| 2000   | No file              | `d3ad914e4f29`  |
| 1996   | No file              | `d3ad914e4f29`  |
| 1991   | No file              | `d3ad914e4f29`  |
| 1985   | No file              | `d3ad914e4f29`  |
| 1980   | No file              | `d3ad914e4f29`  |
| 1969   | No file              | `d3ad914e4f29`  |
| 1964   | No file              | `d3ad914e4f29`  |
| 1958   | No file              | `d3ad914e4f29`  |
| 1950   | No file              | `d3ad914e4f29`  |
| 1945   | No file              | `d3ad914e4f29`  |
| 1937   | No file              | `d3ad914e4f29`  |
| 1933   | No file              | `d3ad914e4f29`  |
| 1927   | No file              | `d3ad914e4f29`  |
| 1921   | No file              | `d3ad914e4f29`  |
| 1914   | No file              | `d3ad914e4f29`  |
| 1908   | No file              | `d3ad914e4f29`  |
| 1897   | No file              | `d3ad914e4f29`  |
| 1892   | No file              | `d3ad914e4f29`  |
| 1886   | No file              | `d3ad914e4f29`  |
| 1881   | No file              | `d3ad914e4f29`  |
| 1871   | No file              | `d3ad914e4f29`  |
| 1866   | No file              | `d3ad914e4f29`  |
| 1862   | No file              | `d3ad914e4f29`  |
| 1854   | No file              | `d3ad914e4f29`  |
| 1846   | No file              | `d3ad914e4f29`  |
| 1838   | No file              | `d3ad914e4f29`  |
| 1832   | No file              | `d3ad914e4f29`  |
| 1826   | No file              | `d3ad914e4f29`  |
| 1822   | No file              | `d3ad914e4f29`  |
| 1818   | No file              | `d3ad914e4f29`  |
| 1804   | No file              | `d3ad914e4f29`  |
| 1794   | No file              | `d3ad914e4f29`  |
| 1790   | No file              | `d3ad914e4f29`  |
| 1784   | No file              | `d3ad914e4f29`  |
| 1774   | No file              | `d3ad914e4f29`  |
| 1771   | No file              | `d3ad914e4f29`  |
| 1762   | No file              | `d3ad914e4f29`  |
| 1759   | No file              | `d3ad914e4f29`  |
| 1754   | No file              | `d3ad914e4f29`  |
| 1749   | No file              | `d3ad914e4f29`  |
| 1743   | No file              | `d3ad914e4f29`  |
| 1737   | No file              | `d3ad914e4f29`  |
| 1731   | No file              | `d3ad914e4f29`  |
| 1725   | No file              | `d3ad914e4f29`  |
| 1717   | No file              | `d3ad914e4f29`  |
| 1710   | No file              | `d3ad914e4f29`  |
| 1704   | No file              | `d3ad914e4f29`  |
| 1698   | No file              | `d3ad914e4f29`  |
| 1690   | No file              | `d3ad914e4f29`  |
| 1685   | No file              | `d3ad914e4f29`  |
| 1680   | No file              | `d3ad914e4f29`  |
| 1674   | No file              | `d3ad914e4f29`  |
| 1668   | No file              | `d3ad914e4f29`  |
| 1659   | No file              | `d3ad914e4f29`  |
| 1649   | No file              | `d3ad914e4f29`  |
| 1642   | No file              | `d3ad914e4f29`  |
| 1636   | No file              | `d3ad914e4f29`  |
| 1628   | No file              | `d3ad914e4f29`  |
| 1622   | No file              | `d3ad914e4f29`  |
| 1614   | No file              | `d3ad914e4f29`  |
| 1608   | No file              | `d3ad914e4f29`  |
| 1602   | No file              | `d3ad914e4f29`  |
| 1598   | No file              | `d3ad914e4f29`  |
| 1594   | No file              | `d3ad914e4f29`  |
| 1590   | No file              | `d3ad914e4f29`  |
| 1587   | No file              | `d3ad914e4f29`  |
| 1584   | No file              | `d3ad914e4f29`  |
| 1579   | No file              | `d3ad914e4f29`  |
| 1572   | No file              | `d3ad914e4f29`  |
| 1565   | No file              | `d3ad914e4f29`  |
| 1559   | No file              | `d3ad914e4f29`  |
| 1554   | No file              | `d3ad914e4f29`  |
| 1547   | No file              | `d3ad914e4f29`  |
| 1537   | No file              | `d3ad914e4f29`  |
| 1529   | No file              | `d3ad914e4f29`  |
| 1524   | No file              | `d3ad914e4f29`  |
| 1519   | No file              | `d3ad914e4f29`  |
| 1509   | No file              | `d3ad914e4f29`  |
| 1506   | No file              | `d3ad914e4f29`  |
| 1504   | No file              | `d3ad914e4f29`  |
| 1500   | No file              | `d3ad914e4f29`  |
| 1493   | No file              | `d3ad914e4f29`  |
| 1489   | No file              | `d3ad914e4f29`  |
| 1485   | No file              | `d3ad914e4f29`  |
| 1481   | No file              | `d3ad914e4f29`  |
| 1474   | No file              | `d3ad914e4f29`  |
| 1466   | No file              | `d3ad914e4f29`  |
| 1462   | No file              | `d3ad914e4f29`  |
| 1459   | No file              | `d3ad914e4f29`  |
| 1453   | No file              | `d3ad914e4f29`  |
| 1450   | No file              | `d3ad914e4f29`  |
| 1445   | No file              | `d3ad914e4f29`  |
| 1439   | No file              | `d3ad914e4f29`  |
| 1433   | No file              | `d3ad914e4f29`  |
| 1430   | No file              | `d3ad914e4f29`  |
| 1426   | No file              | `d3ad914e4f29`  |
| 1421   | No file              | `d3ad914e4f29`  |
| 1417   | No file              | `d3ad914e4f29`  |
| 1416   | No file              | `d3ad914e4f29`  |
| 1409   | No file              | `d3ad914e4f29`  |
| 1405   | No file              | `d3ad914e4f29`  |
| 1401   | No file              | `d3ad914e4f29`  |
| 1396   | No file              | `d3ad914e4f29`  |
| 1391   | No file              | `d3ad914e4f29`  |
| 1390   | No file              | `d3ad914e4f29`  |
| 1386   | No file              | `d3ad914e4f29`  |
| 1381   | No file              | `d3ad914e4f29`  |
| 1379   | No file              | `d3ad914e4f29`  |
| 1372   | No file              | `d3ad914e4f29`  |
| 1366   | No file              | `d3ad914e4f29`  |
| 1364   | No file              | `d3ad914e4f29`  |
| 1363   | No file              | `d3ad914e4f29`  |
| 1360   | No file              | `d3ad914e4f29`  |
| 1358   | No file              | `d3ad914e4f29`  |
| 1355   | No file              | `d3ad914e4f29`  |
| 1351   | No file              | `d3ad914e4f29`  |
| 1348   | No file              | `d3ad914e4f29`  |
| 1346   | No file              | `d3ad914e4f29`  |
| 1341   | No file              | `d3ad914e4f29`  |
| 1340   | No file              | `d3ad914e4f29`  |
| 1338   | No file              | `d3ad914e4f29`  |
| 1335   | No file              | `d3ad914e4f29`  |
| 1333   | No file              | `d3ad914e4f29`  |
| 1329   | No file              | `d3ad914e4f29`  |
| 1327   | No file              | `d3ad914e4f29`  |
| 1324   | No file              | `d3ad914e4f29`  |
| 1321   | No file              | `d3ad914e4f29`  |
| 1319   | No file              | `d3ad914e4f29`  |
| 1318   | No file              | `d3ad914e4f29`  |
| 1316   | No file              | `d3ad914e4f29`  |
| 1313   | No file              | `d3ad914e4f29`  |
| 1311   | No file              | `d3ad914e4f29`  |
| 1309   | No file              | `d3ad914e4f29`  |
| 1304   | No file              | `d3ad914e4f29`  |
| 1292   | No file              | `d3ad914e4f29`  |
| 1286   | No file              | `d3ad914e4f29`  |
| 1280   | No file              | `d3ad914e4f29`  |
| 1276   | No file              | `d3ad914e4f29`  |
| 1267   | No file              | `d3ad914e4f29`  |
| 1261   | No file              | `d3ad914e4f29`  |
| 1256   | No file              | `d3ad914e4f29`  |
| 1250   | No file              | `d3ad914e4f29`  |
| 1246   | No file              | `d3ad914e4f29`  |
| 1239   | No file              | `d3ad914e4f29`  |
| 1230   | No file              | `d3ad914e4f29`  |
| 1226   | No file              | `d3ad914e4f29`  |
| 1220   | No file              | `d3ad914e4f29`  |
| 1217   | No file              | `d3ad914e4f29`  |
| 1211   | No file              | `d3ad914e4f29`  |
| 1210   | No file              | `d3ad914e4f29`  |
| 1208   | No file              | `d3ad914e4f29`  |
| 1203   | No file              | `d3ad914e4f29`  |
| 1197   | No file              | `d3ad914e4f29`  |
| 1194   | No file              | `d3ad914e4f29`  |
| 1192   | No file              | `d3ad914e4f29`  |
| 1187   | No file              | `d3ad914e4f29`  |
| 1183   | No file              | `d3ad914e4f29`  |
| 1177   | No file              | `d3ad914e4f29`  |
| 1173   | No file              | `d3ad914e4f29`  |
| 1167   | No file              | `d3ad914e4f29`  |
| 1164   | No file              | `d3ad914e4f29`  |
| 1156   | No file              | `d3ad914e4f29`  |
| 1149   | No file              | `d3ad914e4f29`  |
| 1144   | No file              | `d3ad914e4f29`  |
| 1137   | No file              | `d3ad914e4f29`  |
| 1132   | No file              | `d3ad914e4f29`  |
| 1127   | No file              | `d3ad914e4f29`  |
| 1122   | No file              | `d3ad914e4f29`  |
| 1118   | No file              | `d3ad914e4f29`  |
| 1114   | No file              | `d3ad914e4f29`  |
| 1109   | No file              | `d3ad914e4f29`  |
| 1102   | No file              | `d3ad914e4f29`  |
| 1096   | No file              | `d3ad914e4f29`  |
| 1088   | No file              | `d3ad914e4f29`  |
| 1081   | No file              | `d3ad914e4f29`  |
| 1076   | No file              | `d3ad914e4f29`  |
| 1069   | No file              | `d3ad914e4f29`  |
| 1064   | No file              | `d3ad914e4f29`  |
| 1058   | No file              | `d3ad914e4f29`  |
| 1051   | No file              | `d3ad914e4f29`  |
| 1044   | No file              | `d3ad914e4f29`  |
| 1036   | No file              | `d3ad914e4f29`  |
| 1026   | No file              | `d3ad914e4f29`  |
| 1016   | No file              | `d3ad914e4f29`  |
| 1009   | No file              | `d3ad914e4f29`  |
| 1005   | No file              | `d3ad914e4f29`  |
| 1000   | No file              | `d3ad914e4f29`  |
| 998    | No file              | `d3ad914e4f29`  |
| 990    | No file              | `d3ad914e4f29`  |
| 979    | No file              | `d3ad914e4f29`  |
| 972    | No file              | `d3ad914e4f29`  |
| 963    | No file              | `d3ad914e4f29`  |
| 955    | No file              | `d3ad914e4f29`  |
| 946    | No file              | `d3ad914e4f29`  |
| 938    | No file              | `d3ad914e4f29`  |
| 927    | No file              | `d3ad914e4f29`  |
| 911    | No file              | `d3ad914e4f29`  |
| 904    | No file              | `d3ad914e4f29`  |
| 899    | No file              | `d3ad914e4f29`  |
| 894    | No file              | `d3ad914e4f29`  |
| 885    | No file              | `d3ad914e4f29`  |
| 879    | No file              | `d3ad914e4f29`  |
| 872    | No file              | `d3ad914e4f29`  |
| 864    | No file              | `d3ad914e4f29`  |
| 855    | No file              | `d3ad914e4f29`  |
| 853    | No file              | `d3ad914e4f29`  |
| 845    | No file              | `d3ad914e4f29`  |
| 837    | No file              | `d3ad914e4f29`  |
| 829    | No file              | `d3ad914e4f29`  |
| 822    | No file              | `d3ad914e4f29`  |
| 814    | No file              | `d3ad914e4f29`  |
| 805    | No file              | `d3ad914e4f29`  |
| 794    | No file              | `d3ad914e4f29`  |
| 787    | No file              | `d3ad914e4f29`  |
| 780    | No file              | `d3ad914e4f29`  |
| 771    | No file              | `d3ad914e4f29`  |
| 760    | No file              | `d3ad914e4f29`  |
| 748    | No file              | `d3ad914e4f29`  |
| 741    | No file              | `d3ad914e4f29`  |
| 736    | No file              | `d3ad914e4f29`  |
| 731    | No file              | `d3ad914e4f29`  |
| 723    | No file              | `d3ad914e4f29`  |
| 711    | No file              | `d3ad914e4f29`  |
| 707    | No file              | `d3ad914e4f29`  |
| 697    | No file              | `d3ad914e4f29`  |
| 689    | No file              | `d3ad914e4f29`  |
| 683    | No file              | `d3ad914e4f29`  |
| 678    | No file              | `d3ad914e4f29`  |
| 670    | No file              | `d3ad914e4f29`  |
| 661    | No file              | `d3ad914e4f29`  |
| 656    | No file              | `d3ad914e4f29`  |
| 652    | No file              | `d3ad914e4f29`  |
| 643    | No file              | `d3ad914e4f29`  |
| 637    | No file              | `d3ad914e4f29`  |
| 630    | No file              | `d3ad914e4f29`  |
| 627    | No file              | `d3ad914e4f29`  |
| 621    | No file              | `d3ad914e4f29`  |
| 617    | No file              | `d3ad914e4f29`  |
| 615    | No file              | `d3ad914e4f29`  |
| 606    | No file              | `d3ad914e4f29`  |
| 599    | No file              | `d3ad914e4f29`  |
| 592    | No file              | `d3ad914e4f29`  |
| 586    | No file              | `d3ad914e4f29`  |
| 577    | No file              | `d3ad914e4f29`  |
| 569    | No file              | `d3ad914e4f29`  |
| 561    | No file              | `d3ad914e4f29`  |
| 554    | No file              | `d3ad914e4f29`  |
| 542    | No file              | `d3ad914e4f29`  |
| 532    | No file              | `d3ad914e4f29`  |
| 531    | No file              | `d3ad914e4f29`  |
| 526    | No file              | `d3ad914e4f29`  |
| 521    | No file              | `d3ad914e4f29`  |
| 517    | No file              | `d3ad914e4f29`  |
| 510    | No file              | `d3ad914e4f29`  |
| 508    | No file              | `d3ad914e4f29`  |
| 504    | No file              | `d3ad914e4f29`  |
| 497    | No file              | `d3ad914e4f29`  |
| 491    | No file              | `d3ad914e4f29`  |
| 485    | No file              | `d3ad914e4f29`  |
| 478    | No file              | `d3ad914e4f29`  |
| 472    | No file              | `d3ad914e4f29`  |
| 466    | No file              | `d3ad914e4f29`  |
| 457    | No file              | `d3ad914e4f29`  |
| 452    | No file              | `d3ad914e4f29`  |
| 449    | No file              | `d3ad914e4f29`  |
| 435    | No file              | `d3ad914e4f29`  |

<!-- versions:end -->

## Companion Files

The handler reads no other file, and no field is a LOC key. The quests that call `checkRandomGroup` are in [`quest.dbss`](../dbss/quest_dbss.md).

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field              | Notes                                          |
| ------------------- | ------------ | ------------------ | ---------------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                   |
| `+0x04`             | u32          | count              | Number of rows; `1` on client 3474             |
| `+0x08`             | Row[count]   | rows               | See Row                                        |
| `rows+0x00`         | String Table | string_table       | See String Table                               |
| `string_table+0x00` | u32          | string_table_start | Offset of `string_count`, where the rows end (`8 + 32 * count`) |
| `string_table+0x04` | u32          | zero               | Always `0`                                     |

The string table has the shape [`itemexchangetoclassmapkey.bss`](itemexchangetoclassmapkey_bss.md) and [`questprogressgroup.bss`](questprogressgroup_bss.md) use (`_common/pabr_strings.py`).

### Row (32 bytes)

| Offset  | Type    | Field          | Notes |
| ------- | ------- | -------------- | ----- |
| `+0x00` | u64     | unknown_00     | `0x00007FF79B368530` on client 3474, an address in the range a 64-bit Windows program image loads at; see Notes |
| `+0x08` | u32     | group_key      | The first argument of `checkRandomGroup(group_key, index)` in `quest.dbss`; `1` |
| `+0x0C` | u8      | quest_count    | Number of quest slots, the `index` values `0` to `quest_count - 1`; `37` |
| `+0x0D` | u8      | unknown_0d     | Leftover memory: `116` on client 3537, `0` on client 3561; see Notes |
| `+0x0E` | u16     | quest_chain_id | Quest chain of the slots, LOC type 18 `str_id1`; `2322` |
| `+0x10` | u16     | draw_count     | Quests of the group a student is offered per week; `3` |
| `+0x12` | u16     | unknown_12     | Leftover memory: `115` on client 3474, `110` on client 3537, `95` on client 3561; see Notes |
| `+0x14` | u32     | unknown_14     | `168`; see Open Questions |
| `+0x18` | u16     | unknown_18     | `4`; see Open Questions |
| `+0x1A` | bytes[6] | unknown_1a    | Leftover memory: `50 00 41 00 43 00` on client 3474; see Notes |

The split of `+0x10` to `+0x17` into u16, u16 and u32 follows the zero bytes of the one row; nothing else confirms it.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on client 3474          |
| `+0x04` | pstr[string_count] | strings      | No row reads a string                          |

## Group 1

On client 3474, 37 records of `quest.dbss` call `checkRandomGroup`, all with group `1`: quests 1 to 37 of chain 2322, each with `checkRandomGroup(1, quest_id - 1);checkOlviaAcademyStudent();` as its `condition_script`. No other quest condition or action script calls it.

| Quest IDs (chain 2322) | Title tag                   | Quests |
| ---------------------- | --------------------------- | -----: |
| 1 to 13, 37            | `[Academy] [Weekly Combat]` | 14     |
| 14 to 26               | `[Academy] [Weekly Life]`   | 13     |
| 27 to 36               | `[Academy] [Weekly Visit]`  | 10     |

Every one of the 37 is accepted at `Bulletin Board` (`accept_dialog_key`) and handed in to an NPC (`complete_dialog_key`): Cliff for Combat quests 1 to 13, Justin Bartali for quest 37, and 18 different NPCs for the Life and Visit quests.

Chain 2321 (`[Academy] [Weekly] Bumblin' Buccaneers Brawl`, one quest) has no `checkRandomGroup` call and is not in the group.

## Field Names

The names come from the data. `group_key` is the group argument of `checkRandomGroup` (the only key the scripts use is `1`, the row's key). `quest_count` is `37`, the number of quests that call `checkRandomGroup(1, ...)` and one more than their highest index `36`. `quest_chain_id` is `2322`, the chain all 37 belong to. `draw_count` is `3`, and I checked in game that the Academy bulletin board offers 3 weekly quests per week with mixed tags (not one per Combat, Life and Visit tag). The file is not in the client 1784 archive. The version 1784 server datasheets and `binary/` folder have no sheet or file for it, no `.xlsm` file there has `random` and `quest` in its name, and neither the 2016 PDB nor the decompiled version 1784 server code has a type or text with `RandomGroup` in it outside an instance-field loader message.

calpheonlabs (`questrandomgroup.bss.mdx`) reads the same 32-byte row and keeps it as raw bytes, since it found no count, join or consumer to split it by. The `quest.dbss` conditions above are that join for `+0x08` to `+0x0F`.

## Notes

- Decompressed size on client 3474: `52` bytes, `8 + 1 * 32 + 12`.
- `unknown_00` is not a game value. On client 3474 only two `gamecommondata/binary/` files hold a u64 between `0x00007FF79A000000` and `0x00007FF79BFFFFFF`: this row at `+0x00` (`0x00007FF79B368530`) and `guildhonorsystem.bss` (not documented yet) at file offset `0` (`0x00007FF79B062F88`). Both look like a pointer of the program that wrote the file, stored with the row.
- `unknown_0d`, `unknown_12` and `unknown_1a` sit in the gaps between the other fields and hold other bytes on each of clients 3474, 3537 and 3561, while `group_key`, `quest_count`, `quest_chain_id`, `draw_count`, `unknown_14` and `unknown_18` keep their values. `unknown_1a` decodes as UTF-16 text: `PAC`, `rni` and `/PW`. With the pointer at `+0x00`, this fits leftover memory written out with the row. Read as a u16, `+0x0C` gives 29,733 quests on client 3537, so `quest_count` is a u8.
- None of the 3,073 client Lua files (`luacscript/x64/`, client 3474) names the file or `checkRandomGroup`. `panel_widget_randomquestinfo_all.luac` is the Agris fever quest tooltip (`getQuestFeverPoint()`) and reads no random group.
- `checkRandom(n, ...)` in the conditions of 240 other quests (client 3474) is a different function with no group key.

## Open Questions

### What `unknown_14` and `unknown_18` Hold

`unknown_14` is `168`, the hours of a week (7 x 24), and the group holds the weekly Academy quests, so it may be the draw period in hours. `unknown_18` is `4` on clients 3474, 3537 and 3561 and matches nothing found in `quest.dbss`, LOC or the Lua. Quest 37 (`[Weekly Combat] Resplendently-lit Gemstone`) comes after the Visit quests, which fits a `quest_count` that grew, but the count is `37` on all three clients.
