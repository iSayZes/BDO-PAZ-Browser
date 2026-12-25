# `houseinfo.bss` Format

## Purpose

The node houses of the world map: one variable-length row per house with
the house's character key, the contribution points it costs, its town and
worldmap node, its house group and floor, the houses that must be bought
before it, and its uses ("crafts": a `houseinforeceipe.dbss` receipe and the
highest level the house reaches with it). After the rows comes a product
list that maps each item to the houses whose uses make it. The client Lua
reads a row through `ToClient_GetHouseInfoStaticStatusWrapper(houseKey)`.

On client 3474 the 823 rows cover 32 towns and 78 nodes; the product list
holds 2,521 items.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File            | Bytes   | Records                                   | Row bytes |
| ------ | -------------- | --------------- | ------- | ----------------------------------------- | --------- |
| 3      | 3561 and later | `houseinfo.bss` | 264,157 | 3,056 Craft, 823 House Row, 2,523 Product | 8         |
| 2      | 2429 to 3537   | `houseinfo.bss` | 172,181 | 3,056 Craft, 823 House Row, 2,521 Product | 8         |
| 1      | 805 to 2163    | `houseinfo.bss` | 48,608  | 2,866 Craft, 766 House Row                | 8         |

| Layout | File            | Known             | Unknown        |
| ------ | --------------- | ----------------- | -------------- |
| 3      | `houseinfo.bss` | 261,688 B (99.1%) | 2,469 B (0.9%) |
| 2      | `houseinfo.bss` | 169,712 B (98.6%) | 2,469 B (1.4%) |
| 1      | `houseinfo.bss` | 47,076 B (96.8%)  | 1,532 B (3.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `d49fbec8209f`  |
| 3537   | Layout 2             | `d49fbec8209f`  |
| 3483   | Layout 2             | `d49fbec8209f`  |
| 3482   | Layout 2             | `d49fbec8209f`  |
| 3474   | Layout 2             | `d49fbec8209f`  |
| 3473   | Layout 2             | `d49fbec8209f`  |
| 3464   | Layout 2             | `d49fbec8209f`  |
| 3458   | Layout 2             | `d49fbec8209f`  |
| 3454   | Layout 2             | `d49fbec8209f`  |
| 3444   | Layout 2             | `d49fbec8209f`  |
| 3435   | Layout 2             | `d49fbec8209f`  |
| 3426   | Layout 2             | `d49fbec8209f`  |
| 3418   | Layout 2             | `d49fbec8209f`  |
| 3412   | Layout 2             | `d49fbec8209f`  |
| 3402   | Layout 2             | `d49fbec8209f`  |
| 3396   | Layout 2             | `d49fbec8209f`  |
| 3387   | Layout 2             | `d49fbec8209f`  |
| 3381   | Layout 2             | `d49fbec8209f`  |
| 3373   | Layout 2             | `d49fbec8209f`  |
| 3364   | Layout 2             | `d49fbec8209f`  |
| 3356   | Layout 2             | `d49fbec8209f`  |
| 3349   | Layout 2             | `d49fbec8209f`  |
| 3342   | Layout 2             | `d49fbec8209f`  |
| 3335   | Layout 2             | `d49fbec8209f`  |
| 3326   | Layout 2             | `d49fbec8209f`  |
| 3321   | Layout 2             | `d49fbec8209f`  |
| 3314   | Layout 2             | `d49fbec8209f`  |
| 3303   | Layout 2             | `d49fbec8209f`  |
| 3302   | Layout 2             | `d49fbec8209f`  |
| 3293   | Layout 2             | `d49fbec8209f`  |
| 3283   | Layout 2             | `d49fbec8209f`  |
| 3275   | Layout 2             | `d49fbec8209f`  |
| 3267   | Layout 2             | `d49fbec8209f`  |
| 3258   | Layout 2             | `d49fbec8209f`  |
| 3251   | Layout 2             | `d49fbec8209f`  |
| 3242   | Layout 2             | `d49fbec8209f`  |
| 3235   | Layout 2             | `d49fbec8209f`  |
| 3229   | Layout 2             | `d49fbec8209f`  |
| 3212   | Layout 2             | `d49fbec8209f`  |
| 3203   | Layout 2             | `d49fbec8209f`  |
| 3193   | Layout 2             | `d49fbec8209f`  |
| 3186   | Layout 2             | `d49fbec8209f`  |
| 3177   | Layout 2             | `d49fbec8209f`  |
| 3169   | Layout 2             | `d49fbec8209f`  |
| 3158   | Layout 2             | `d49fbec8209f`  |
| 3151   | Layout 2             | `d49fbec8209f`  |
| 3144   | Layout 2             | `d49fbec8209f`  |
| 3133   | Layout 2             | `d49fbec8209f`  |
| 3125   | Layout 2             | `d49fbec8209f`  |
| 3118   | Layout 2             | `d49fbec8209f`  |
| 3111   | Layout 2             | `d49fbec8209f`  |
| 3103   | Layout 2             | `d49fbec8209f`  |
| 3095   | Layout 2             | `d49fbec8209f`  |
| 3086   | Layout 2             | `d49fbec8209f`  |
| 3072   | Layout 2             | `d49fbec8209f`  |
| 3062   | Layout 2             | `d49fbec8209f`  |
| 3052   | Layout 2             | `d49fbec8209f`  |
| 3045   | Layout 2             | `d49fbec8209f`  |
| 3037   | Layout 2             | `d49fbec8209f`  |
| 3030   | Layout 2             | `d49fbec8209f`  |
| 3021   | Layout 2             | `d49fbec8209f`  |
| 3012   | Layout 2             | `d49fbec8209f`  |
| 3002   | Layout 2             | `d49fbec8209f`  |
| 2995   | Layout 2             | `d49fbec8209f`  |
| 2987   | Layout 2             | `d49fbec8209f`  |
| 2978   | Layout 2             | `d49fbec8209f`  |
| 2970   | Layout 2             | `d49fbec8209f`  |
| 2959   | Layout 2             | `d49fbec8209f`  |
| 2951   | Layout 2             | `d49fbec8209f`  |
| 2942   | Layout 2             | `d49fbec8209f`  |
| 2935   | Layout 2             | `d49fbec8209f`  |
| 2932   | Layout 2             | `d49fbec8209f`  |
| 2923   | Layout 2             | `d49fbec8209f`  |
| 2919   | Layout 2             | `d49fbec8209f`  |
| 2907   | Layout 2             | `d49fbec8209f`  |
| 2900   | Layout 2             | `d49fbec8209f`  |
| 2891   | Layout 2             | `d49fbec8209f`  |
| 2882   | Layout 2             | `d49fbec8209f`  |
| 2872   | Layout 2             | `d49fbec8209f`  |
| 2863   | Layout 2             | `d49fbec8209f`  |
| 2855   | Layout 2             | `d49fbec8209f`  |
| 2849   | Layout 2             | `d49fbec8209f`  |
| 2844   | Layout 2             | `d49fbec8209f`  |
| 2834   | Layout 2             | `d49fbec8209f`  |
| 2825   | Layout 2             | `d49fbec8209f`  |
| 2819   | Layout 2             | `d49fbec8209f`  |
| 2811   | Layout 2             | `d49fbec8209f`  |
| 2803   | Layout 2             | `d49fbec8209f`  |
| 2794   | Layout 2             | `d49fbec8209f`  |
| 2783   | Layout 2             | `d49fbec8209f`  |
| 2774   | Layout 2             | `d49fbec8209f`  |
| 2765   | Layout 2             | `d49fbec8209f`  |
| 2756   | Layout 2             | `d49fbec8209f`  |
| 2750   | Layout 2             | `d49fbec8209f`  |
| 2743   | Layout 2             | `d49fbec8209f`  |
| 2736   | Layout 2             | `d49fbec8209f`  |
| 2726   | Layout 2             | `d49fbec8209f`  |
| 2717   | Layout 2             | `d49fbec8209f`  |
| 2709   | Layout 2             | `d49fbec8209f`  |
| 2703   | Layout 2             | `d49fbec8209f`  |
| 2695   | Layout 2             | `d49fbec8209f`  |
| 2684   | Layout 2             | `d49fbec8209f`  |
| 2672   | Layout 2             | `d49fbec8209f`  |
| 2665   | Layout 2             | `d49fbec8209f`  |
| 2657   | Layout 2             | `d49fbec8209f`  |
| 2649   | Layout 2             | `d49fbec8209f`  |
| 2644   | Layout 2             | `d49fbec8209f`  |
| 2637   | Layout 2             | `d49fbec8209f`  |
| 2629   | Layout 2             | `d49fbec8209f`  |
| 2619   | Layout 2             | `d49fbec8209f`  |
| 2612   | Layout 2             | `d49fbec8209f`  |
| 2606   | Layout 2             | `d49fbec8209f`  |
| 2602   | Layout 2             | `d49fbec8209f`  |
| 2601   | Layout 2             | `d49fbec8209f`  |
| 2592   | Layout 2             | `d49fbec8209f`  |
| 2583   | Layout 2             | `d49fbec8209f`  |
| 2575   | Layout 2             | `d49fbec8209f`  |
| 2567   | Layout 2             | `d49fbec8209f`  |
| 2560   | Layout 2             | `d49fbec8209f`  |
| 2553   | Layout 2             | `d49fbec8209f`  |
| 2545   | Layout 2             | `d49fbec8209f`  |
| 2538   | Layout 2             | `d49fbec8209f`  |
| 2529   | Layout 2             | `d49fbec8209f`  |
| 2519   | Layout 2             | `d49fbec8209f`  |
| 2513   | Layout 2             | `d49fbec8209f`  |
| 2510   | Layout 2             | `d49fbec8209f`  |
| 2507   | Layout 2             | `d49fbec8209f`  |
| 2503   | Layout 2             | `d49fbec8209f`  |
| 2498   | Layout 2             | `d49fbec8209f`  |
| 2492   | Layout 2             | `d49fbec8209f`  |
| 2487   | Layout 2             | `d49fbec8209f`  |
| 2480   | Layout 2             | `d49fbec8209f`  |
| 2474   | Layout 2             | `d49fbec8209f`  |
| 2468   | Layout 2             | `d49fbec8209f`  |
| 2460   | Layout 2             | `d49fbec8209f`  |
| 2453   | Layout 2             | `d49fbec8209f`  |
| 2444   | Layout 2             | `d49fbec8209f`  |
| 2438   | Layout 2             | `d49fbec8209f`  |
| 2434   | Layout 2             | `d49fbec8209f`  |
| 2429   | Layout 2             | `d49fbec8209f`  |
| 2421   | No documented layout | `d49fbec8209f`  |
| 2414   | No documented layout | `d49fbec8209f`  |
| 2407   | No documented layout | `d49fbec8209f`  |
| 2401   | No documented layout | `d49fbec8209f`  |
| 2397   | No documented layout | `d49fbec8209f`  |
| 2393   | No documented layout | `d49fbec8209f`  |
| 2384   | No documented layout | `d49fbec8209f`  |
| 2378   | No documented layout | `d49fbec8209f`  |
| 2372   | No documented layout | `d49fbec8209f`  |
| 2358   | No documented layout | `d49fbec8209f`  |
| 2352   | No documented layout | `d49fbec8209f`  |
| 2347   | No documented layout | `d49fbec8209f`  |
| 2343   | No documented layout | `d49fbec8209f`  |
| 2335   | No documented layout | `d49fbec8209f`  |
| 2327   | No documented layout | `d49fbec8209f`  |
| 2324   | No documented layout | `d49fbec8209f`  |
| 2319   | No documented layout | `d49fbec8209f`  |
| 2313   | No documented layout | `d49fbec8209f`  |
| 2308   | No documented layout | `d49fbec8209f`  |
| 2302   | No documented layout | `d49fbec8209f`  |
| 2295   | No documented layout | `d49fbec8209f`  |
| 2290   | No documented layout | `d49fbec8209f`  |
| 2284   | No documented layout | `d49fbec8209f`  |
| 2276   | No documented layout | `d49fbec8209f`  |
| 2269   | No documented layout | `d49fbec8209f`  |
| 2259   | No documented layout | `d49fbec8209f`  |
| 2250   | No documented layout | `d49fbec8209f`  |
| 2243   | No documented layout | `d49fbec8209f`  |
| 2235   | No documented layout | `d49fbec8209f`  |
| 2229   | No documented layout | `d49fbec8209f`  |
| 2224   | No documented layout | `d49fbec8209f`  |
| 2218   | No documented layout | `d49fbec8209f`  |
| 2215   | No documented layout | `d49fbec8209f`  |
| 2207   | No documented layout | `d49fbec8209f`  |
| 2203   | No documented layout | `d49fbec8209f`  |
| 2196   | No documented layout | `d49fbec8209f`  |
| 2192   | No documented layout | `d49fbec8209f`  |
| 2189   | No documented layout | `d49fbec8209f`  |
| 2183   | No documented layout | `d49fbec8209f`  |
| 2179   | No documented layout | `d49fbec8209f`  |
| 2171   | No documented layout | `d49fbec8209f`  |
| 2163   | Layout 1             | `d49fbec8209f`  |
| 2156   | Layout 1             | `d49fbec8209f`  |
| 2151   | Layout 1             | `d49fbec8209f`  |
| 2147   | Layout 1             | `d49fbec8209f`  |
| 2142   | Layout 1             | `d49fbec8209f`  |
| 2138   | Layout 1             | `d49fbec8209f`  |
| 2134   | Layout 1             | `d49fbec8209f`  |
| 2130   | Layout 1             | `d49fbec8209f`  |
| 2122   | Layout 1             | `d49fbec8209f`  |
| 2107   | Layout 1             | `d49fbec8209f`  |
| 2098   | Layout 1             | `d49fbec8209f`  |
| 2089   | Layout 1             | `d49fbec8209f`  |
| 2081   | Layout 1             | `d49fbec8209f`  |
| 2073   | Layout 1             | `d49fbec8209f`  |
| 2067   | Layout 1             | `d49fbec8209f`  |
| 2063   | Layout 1             | `d49fbec8209f`  |
| 2059   | Layout 1             | `d49fbec8209f`  |
| 2052   | Layout 1             | `d49fbec8209f`  |
| 2044   | Layout 1             | `d49fbec8209f`  |
| 2039   | Layout 1             | `d49fbec8209f`  |
| 2032   | Layout 1             | `d49fbec8209f`  |
| 2025   | Layout 1             | `d49fbec8209f`  |
| 2011   | Layout 1             | `d49fbec8209f`  |
| 2005   | Layout 1             | `d49fbec8209f`  |
| 2000   | Layout 1             | `d49fbec8209f`  |
| 1996   | Layout 1             | `d49fbec8209f`  |
| 1991   | Layout 1             | `d49fbec8209f`  |
| 1985   | Layout 1             | `d49fbec8209f`  |
| 1980   | Layout 1             | `d49fbec8209f`  |
| 1969   | Layout 1             | `d49fbec8209f`  |
| 1964   | Layout 1             | `d49fbec8209f`  |
| 1958   | Layout 1             | `d49fbec8209f`  |
| 1950   | Layout 1             | `d49fbec8209f`  |
| 1945   | Layout 1             | `d49fbec8209f`  |
| 1937   | Layout 1             | `d49fbec8209f`  |
| 1933   | Layout 1             | `d49fbec8209f`  |
| 1927   | Layout 1             | `d49fbec8209f`  |
| 1921   | Layout 1             | `d49fbec8209f`  |
| 1914   | Layout 1             | `d49fbec8209f`  |
| 1908   | Layout 1             | `d49fbec8209f`  |
| 1897   | Layout 1             | `d49fbec8209f`  |
| 1892   | Layout 1             | `d49fbec8209f`  |
| 1886   | Layout 1             | `d49fbec8209f`  |
| 1881   | Layout 1             | `d49fbec8209f`  |
| 1871   | Layout 1             | `d49fbec8209f`  |
| 1866   | Layout 1             | `d49fbec8209f`  |
| 1862   | Layout 1             | `d49fbec8209f`  |
| 1854   | Layout 1             | `d49fbec8209f`  |
| 1846   | Layout 1             | `d49fbec8209f`  |
| 1838   | Layout 1             | `d49fbec8209f`  |
| 1832   | Layout 1             | `d49fbec8209f`  |
| 1826   | Layout 1             | `d49fbec8209f`  |
| 1822   | Layout 1             | `d49fbec8209f`  |
| 1818   | Layout 1             | `d49fbec8209f`  |
| 1804   | Layout 1             | `d49fbec8209f`  |
| 1794   | Layout 1             | `d49fbec8209f`  |
| 1790   | Layout 1             | `d49fbec8209f`  |
| 1784   | Layout 1             | `d49fbec8209f`  |
| 1774   | Layout 1             | `d49fbec8209f`  |
| 1771   | Layout 1             | `d49fbec8209f`  |
| 1762   | Layout 1             | `d49fbec8209f`  |
| 1759   | Layout 1             | `d49fbec8209f`  |
| 1754   | Layout 1             | `d49fbec8209f`  |
| 1749   | Layout 1             | `d49fbec8209f`  |
| 1743   | Layout 1             | `d49fbec8209f`  |
| 1737   | Layout 1             | `d49fbec8209f`  |
| 1731   | Layout 1             | `d49fbec8209f`  |
| 1725   | Layout 1             | `d49fbec8209f`  |
| 1717   | Layout 1             | `d49fbec8209f`  |
| 1710   | Layout 1             | `d49fbec8209f`  |
| 1704   | Layout 1             | `d49fbec8209f`  |
| 1698   | Layout 1             | `d49fbec8209f`  |
| 1690   | Layout 1             | `d49fbec8209f`  |
| 1685   | Layout 1             | `d49fbec8209f`  |
| 1680   | Layout 1             | `d49fbec8209f`  |
| 1674   | Layout 1             | `d49fbec8209f`  |
| 1668   | Layout 1             | `d49fbec8209f`  |
| 1659   | Layout 1             | `d49fbec8209f`  |
| 1649   | Layout 1             | `d49fbec8209f`  |
| 1642   | Layout 1             | `d49fbec8209f`  |
| 1636   | Layout 1             | `d49fbec8209f`  |
| 1628   | Layout 1             | `d49fbec8209f`  |
| 1622   | Layout 1             | `d49fbec8209f`  |
| 1614   | Layout 1             | `d49fbec8209f`  |
| 1608   | Layout 1             | `d49fbec8209f`  |
| 1602   | Layout 1             | `d49fbec8209f`  |
| 1598   | Layout 1             | `d49fbec8209f`  |
| 1594   | Layout 1             | `d49fbec8209f`  |
| 1590   | Layout 1             | `d49fbec8209f`  |
| 1587   | Layout 1             | `d49fbec8209f`  |
| 1584   | Layout 1             | `d49fbec8209f`  |
| 1579   | Layout 1             | `d49fbec8209f`  |
| 1572   | Layout 1             | `d49fbec8209f`  |
| 1565   | Layout 1             | `d49fbec8209f`  |
| 1559   | Layout 1             | `d49fbec8209f`  |
| 1554   | Layout 1             | `d49fbec8209f`  |
| 1547   | Layout 1             | `d49fbec8209f`  |
| 1537   | Layout 1             | `d49fbec8209f`  |
| 1529   | Layout 1             | `d49fbec8209f`  |
| 1524   | Layout 1             | `d49fbec8209f`  |
| 1519   | Layout 1             | `d49fbec8209f`  |
| 1509   | Layout 1             | `d49fbec8209f`  |
| 1506   | Layout 1             | `d49fbec8209f`  |
| 1504   | Layout 1             | `d49fbec8209f`  |
| 1500   | Layout 1             | `d49fbec8209f`  |
| 1493   | Layout 1             | `d49fbec8209f`  |
| 1489   | Layout 1             | `d49fbec8209f`  |
| 1485   | Layout 1             | `d49fbec8209f`  |
| 1481   | Layout 1             | `d49fbec8209f`  |
| 1474   | Layout 1             | `d49fbec8209f`  |
| 1466   | Layout 1             | `d49fbec8209f`  |
| 1462   | Layout 1             | `d49fbec8209f`  |
| 1459   | Layout 1             | `d49fbec8209f`  |
| 1453   | Layout 1             | `d49fbec8209f`  |
| 1450   | Layout 1             | `d49fbec8209f`  |
| 1445   | Layout 1             | `d49fbec8209f`  |
| 1439   | Layout 1             | `d49fbec8209f`  |
| 1433   | Layout 1             | `d49fbec8209f`  |
| 1430   | Layout 1             | `d49fbec8209f`  |
| 1426   | Layout 1             | `d49fbec8209f`  |
| 1421   | Layout 1             | `d49fbec8209f`  |
| 1417   | Layout 1             | `d49fbec8209f`  |
| 1416   | Layout 1             | `d49fbec8209f`  |
| 1409   | Layout 1             | `d49fbec8209f`  |
| 1405   | Layout 1             | `d49fbec8209f`  |
| 1401   | Layout 1             | `d49fbec8209f`  |
| 1396   | Layout 1             | `d49fbec8209f`  |
| 1391   | Layout 1             | `d49fbec8209f`  |
| 1390   | Layout 1             | `d49fbec8209f`  |
| 1386   | Layout 1             | `d49fbec8209f`  |
| 1381   | Layout 1             | `d49fbec8209f`  |
| 1379   | Layout 1             | `d49fbec8209f`  |
| 1372   | Layout 1             | `d49fbec8209f`  |
| 1366   | Layout 1             | `d49fbec8209f`  |
| 1364   | Layout 1             | `d49fbec8209f`  |
| 1363   | Layout 1             | `d49fbec8209f`  |
| 1360   | Layout 1             | `d49fbec8209f`  |
| 1358   | Layout 1             | `d49fbec8209f`  |
| 1355   | Layout 1             | `d49fbec8209f`  |
| 1351   | Layout 1             | `d49fbec8209f`  |
| 1348   | Layout 1             | `d49fbec8209f`  |
| 1346   | Layout 1             | `d49fbec8209f`  |
| 1341   | Layout 1             | `d49fbec8209f`  |
| 1340   | Layout 1             | `d49fbec8209f`  |
| 1338   | Layout 1             | `d49fbec8209f`  |
| 1335   | Layout 1             | `d49fbec8209f`  |
| 1333   | Layout 1             | `d49fbec8209f`  |
| 1329   | Layout 1             | `d49fbec8209f`  |
| 1327   | Layout 1             | `d49fbec8209f`  |
| 1324   | Layout 1             | `d49fbec8209f`  |
| 1321   | Layout 1             | `d49fbec8209f`  |
| 1319   | Layout 1             | `d49fbec8209f`  |
| 1318   | Layout 1             | `d49fbec8209f`  |
| 1316   | Layout 1             | `d49fbec8209f`  |
| 1313   | Layout 1             | `d49fbec8209f`  |
| 1311   | Layout 1             | `d49fbec8209f`  |
| 1309   | Layout 1             | `d49fbec8209f`  |
| 1304   | Layout 1             | `d49fbec8209f`  |
| 1292   | Layout 1             | `d49fbec8209f`  |
| 1286   | Layout 1             | `d49fbec8209f`  |
| 1280   | Layout 1             | `d49fbec8209f`  |
| 1276   | Layout 1             | `d49fbec8209f`  |
| 1267   | Layout 1             | `d49fbec8209f`  |
| 1261   | Layout 1             | `d49fbec8209f`  |
| 1256   | Layout 1             | `d49fbec8209f`  |
| 1250   | Layout 1             | `d49fbec8209f`  |
| 1246   | Layout 1             | `d49fbec8209f`  |
| 1239   | Layout 1             | `d49fbec8209f`  |
| 1230   | Layout 1             | `d49fbec8209f`  |
| 1226   | Layout 1             | `d49fbec8209f`  |
| 1220   | Layout 1             | `d49fbec8209f`  |
| 1217   | Layout 1             | `d49fbec8209f`  |
| 1211   | Layout 1             | `d49fbec8209f`  |
| 1210   | Layout 1             | `d49fbec8209f`  |
| 1208   | Layout 1             | `d49fbec8209f`  |
| 1203   | Layout 1             | `d49fbec8209f`  |
| 1197   | Layout 1             | `d49fbec8209f`  |
| 1194   | Layout 1             | `d49fbec8209f`  |
| 1192   | Layout 1             | `d49fbec8209f`  |
| 1187   | Layout 1             | `d49fbec8209f`  |
| 1183   | Layout 1             | `d49fbec8209f`  |
| 1177   | Layout 1             | `d49fbec8209f`  |
| 1173   | Layout 1             | `d49fbec8209f`  |
| 1167   | Layout 1             | `d49fbec8209f`  |
| 1164   | Layout 1             | `d49fbec8209f`  |
| 1156   | Layout 1             | `d49fbec8209f`  |
| 1149   | Layout 1             | `d49fbec8209f`  |
| 1144   | Layout 1             | `d49fbec8209f`  |
| 1137   | Layout 1             | `d49fbec8209f`  |
| 1132   | Layout 1             | `d49fbec8209f`  |
| 1127   | Layout 1             | `d49fbec8209f`  |
| 1122   | Layout 1             | `d49fbec8209f`  |
| 1118   | Layout 1             | `d49fbec8209f`  |
| 1114   | Layout 1             | `d49fbec8209f`  |
| 1109   | Layout 1             | `d49fbec8209f`  |
| 1102   | Layout 1             | `d49fbec8209f`  |
| 1096   | Layout 1             | `d49fbec8209f`  |
| 1088   | Layout 1             | `d49fbec8209f`  |
| 1081   | Layout 1             | `d49fbec8209f`  |
| 1076   | Layout 1             | `d49fbec8209f`  |
| 1069   | Layout 1             | `d49fbec8209f`  |
| 1064   | Layout 1             | `d49fbec8209f`  |
| 1058   | Layout 1             | `d49fbec8209f`  |
| 1051   | Layout 1             | `d49fbec8209f`  |
| 1044   | Layout 1             | `d49fbec8209f`  |
| 1036   | Layout 1             | `d49fbec8209f`  |
| 1026   | Layout 1             | `d49fbec8209f`  |
| 1016   | Layout 1             | `d49fbec8209f`  |
| 1009   | Layout 1             | `d49fbec8209f`  |
| 1005   | Layout 1             | `d49fbec8209f`  |
| 1000   | Layout 1             | `d49fbec8209f`  |
| 998    | Layout 1             | `d49fbec8209f`  |
| 990    | Layout 1             | `d49fbec8209f`  |
| 979    | Layout 1             | `d49fbec8209f`  |
| 972    | Layout 1             | `d49fbec8209f`  |
| 963    | Layout 1             | `d49fbec8209f`  |
| 955    | Layout 1             | `d49fbec8209f`  |
| 946    | Layout 1             | `d49fbec8209f`  |
| 938    | Layout 1             | `d49fbec8209f`  |
| 927    | Layout 1             | `d49fbec8209f`  |
| 911    | Layout 1             | `d49fbec8209f`  |
| 904    | Layout 1             | `d49fbec8209f`  |
| 899    | Layout 1             | `d49fbec8209f`  |
| 894    | Layout 1             | `d49fbec8209f`  |
| 885    | Layout 1             | `d49fbec8209f`  |
| 879    | Layout 1             | `d49fbec8209f`  |
| 872    | Layout 1             | `d49fbec8209f`  |
| 864    | Layout 1             | `d49fbec8209f`  |
| 855    | Layout 1             | `d49fbec8209f`  |
| 853    | Layout 1             | `d49fbec8209f`  |
| 845    | Layout 1             | `d49fbec8209f`  |
| 837    | Layout 1             | `d49fbec8209f`  |
| 829    | Layout 1             | `d49fbec8209f`  |
| 822    | Layout 1             | `d49fbec8209f`  |
| 814    | Layout 1             | `d49fbec8209f`  |
| 805    | Layout 1             | `d49fbec8209f`  |
| 794    | No documented layout | `d49fbec8209f`  |
| 787    | No documented layout | `d49fbec8209f`  |
| 780    | No documented layout | `d49fbec8209f`  |
| 771    | No documented layout | `d49fbec8209f`  |
| 760    | No documented layout | `d49fbec8209f`  |
| 748    | No documented layout | `d49fbec8209f`  |
| 741    | No documented layout | `d49fbec8209f`  |
| 736    | No documented layout | `d49fbec8209f`  |
| 731    | No documented layout | `d49fbec8209f`  |
| 723    | No documented layout | `d49fbec8209f`  |
| 711    | No documented layout | `d49fbec8209f`  |
| 707    | No documented layout | `d49fbec8209f`  |
| 697    | No documented layout | `d49fbec8209f`  |
| 689    | No documented layout | `d49fbec8209f`  |
| 683    | No documented layout | `d49fbec8209f`  |
| 678    | No documented layout | `d49fbec8209f`  |
| 670    | No documented layout | `d49fbec8209f`  |
| 661    | No documented layout | `d49fbec8209f`  |
| 656    | No documented layout | `d49fbec8209f`  |
| 652    | No documented layout | `d49fbec8209f`  |
| 643    | No documented layout | `d49fbec8209f`  |
| 637    | No documented layout | `d49fbec8209f`  |
| 630    | No documented layout | `d49fbec8209f`  |
| 627    | No documented layout | `d49fbec8209f`  |
| 621    | No documented layout | `d49fbec8209f`  |
| 617    | No documented layout | `d49fbec8209f`  |
| 615    | No documented layout | `d49fbec8209f`  |
| 606    | No documented layout | `d49fbec8209f`  |
| 599    | No documented layout | `d49fbec8209f`  |
| 592    | No documented layout | `d49fbec8209f`  |
| 586    | No documented layout | `d49fbec8209f`  |
| 577    | No documented layout | `d49fbec8209f`  |
| 569    | No documented layout | `d49fbec8209f`  |
| 561    | No documented layout | `d49fbec8209f`  |
| 554    | No documented layout | `d49fbec8209f`  |
| 542    | No documented layout | `d49fbec8209f`  |
| 532    | No documented layout | `d49fbec8209f`  |
| 531    | No documented layout | `d49fbec8209f`  |
| 526    | No documented layout | `d49fbec8209f`  |
| 521    | No documented layout | `d49fbec8209f`  |
| 517    | No documented layout | `d49fbec8209f`  |
| 510    | No documented layout | `d49fbec8209f`  |
| 508    | No documented layout | `d49fbec8209f`  |
| 504    | No documented layout | `d49fbec8209f`  |
| 497    | No documented layout | `d49fbec8209f`  |
| 491    | No documented layout | `d49fbec8209f`  |
| 485    | No documented layout | `d49fbec8209f`  |
| 478    | No documented layout | `d49fbec8209f`  |
| 472    | No documented layout | `d49fbec8209f`  |
| 466    | No documented layout | `d49fbec8209f`  |
| 457    | No documented layout | `d49fbec8209f`  |
| 452    | No documented layout | `d49fbec8209f`  |
| 449    | No documented layout | `d49fbec8209f`  |
| 435    | No documented layout | `d49fbec8209f`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                             |
| ---------------------------- | -------- | ------------------------------------------------------------------------------------------------ |
| `houseinforeceipe.dbss`      | Optional | Korean receipe names for the uses when LOC has none; see [`houseinforeceipe.dbss`](../dbss/houseinforeceipe_dbss.md) |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a house key without a row shows as plain text                |
| `languagedata_en.loc`        | Optional | House names (type 6), town names (type 17), node names (type 29), receipe names (type 16), item names (type 0) |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened the house keys, which are character keys, to u32. The hex in
an `unknown_<hex>` name is the offset in Layout 2.

### File Layout

The PABR frame of `buffsimply.bss`: magic, row count, rows, string table and
an 8-byte trailer. The string table is empty; between the rows and the
string table sits the product list.

| Offset              | Type                    | Field         | Notes                                                    |
| ------------------- | ----------------------- | ------------- | -------------------------------------------------------- |
| `+0x00`             | char[4]                 | magic         | ASCII `PABR`                                             |
| `+0x04`             | u32                     | count         | Number of house rows; 823 on client 3474                 |
| `+0x08`             | House Row[count]        | rows          | See House Row                                            |
| `rows+0x00`         | u32                     | product_count | Number of product entries; 2,521 on client 3474          |
| `rows+0x04`         | Product[product_count]  | products      | See Product                                              |
| `products+0x00`     | String Table            | string_table  | See String Table                                         |
| `string_table+0x00` | u32                     | table_start   | Offset of the string table, where the product list ends  |
| `string_table+0x04` | u32                     | zero          | Always 0                                                 |

The rows are not sorted by key; client 3474 opens with 3823, 3822, 3821.

### House Row (variable: 35 bytes + need house keys and crafts)

| Offset                 | Type                    | Field                | Notes                                                                                   |
| ---------------------- | ----------------------- | -------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`                | i16                     | need_explore_point   | Contribution points to buy the house; `getNeedExplorePoint()`, `1` to `3` on client 3474 |
| `+0x02`                | u16                     | affiliated_town      | Town the house belongs to, a `regioninfo.bss` region key (LOC type 17: `5` Velia, `32` Heidel) |
| `+0x04`                | u32                     | parent_node_key      | Worldmap node of the house (LOC type 29); `getParentNodeKey()`                          |
| `+0x08`                | u32                     | character_key        | Row key: the house's `characterstatic.dbss` character; `getHouseKey()`                  |
| `+0x0C`                | u16                     | unknown_0a           | `0xFFFF` on every row (clients 1784 and 3474); see Field Names                          |
| `+0x0E`                | u32                     | house_group          | Building the house is a floor of, `0` for a house of its own; see House Groups          |
| `+0x12`                | i32                     | house_floor          | Floor in the building, `1` up, `-1` on 3 rows; `0` when `house_group` is `0`            |
| `+0x16`                | u64                     | need_house_count     | Number of `need_house_keys`; `0` or `1` on every row (client 3474)                      |
| `+0x1E`                | u32[need_house_count]   | need_house_keys      | Houses to own before this one can be bought, keys of other rows                         |
| `need_house_keys+0x00` | u32                     | craft_count          | Number of `crafts`                                                                      |
| `need_house_keys+0x04` | Craft[craft_count]      | crafts               | The uses the house can be set to; see Craft                                             |
| `crafts+0x00`          | u8                      | unknown_after_crafts | `1` on the four Dokkebi Jar houses (3837 to 3840), `0` on every other row (client 3474) |

### Craft (8 bytes)

| Offset  | Type | Field       | Notes                                                                                      |
| ------- | ---- | ----------- | ------------------------------------------------------------------------------------------ |
| `+0x00` | u32  | receipe_key | [`houseinforeceipe.dbss`](../dbss/houseinforeceipe_dbss.md) receipe key; all 106 keys used have a row (client 3474) |
| `+0x04` | u32  | level       | Highest level of the use in this house, `1` to `5`                                         |

The first craft of every row (client 3474) is receipe `2` (Storage); 777 of
the 823 rows hold receipe `0` (Residence) at level `1`, as their last craft.

### Product (variable: 12 bytes + house keys)

| Offset  | Type               | Field       | Notes                                                                  |
| ------- | ------------------ | ----------- | ---------------------------------------------------------------------- |
| `+0x00` | u32                | item_key    | Item the houses make; entries sorted by `item_key`, unique            |
| `+0x04` | u64                | house_count | Number of `house_keys`                                                 |
| `+0x0C` | u32[house_count]   | house_keys  | `character_key` of a house row, once per exchange that makes the item |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                 |
| ------- | ------------------ | ------------ | ------------------------------------- |
| `+0x00` | u32                | string_count | `0` on clients 1784 and 3474          |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries; none in the file |

## Layout 2

The house keys are u16.

### House Row (variable: 33 bytes + need house keys and crafts)

| Offset                 | Type                    | Field                | Notes                                                                                   |
| ---------------------- | ----------------------- | -------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`                | i16                     | need_explore_point | |
| `+0x02`                | u16                     | affiliated_town | |
| `+0x04`                | u32                     | parent_node_key | |
| `+0x08`                | u16                     | character_key | |
| `+0x0A`                | u16                     | unknown_0a | |
| `+0x0C`                | u32                     | house_group | |
| `+0x10`                | i32                     | house_floor | |
| `+0x14`                | u64                     | need_house_count | |
| `+0x1C`                | u16[need_house_count]   | need_house_keys | |
| `need_house_keys+0x00` | u32                     | craft_count | |
| `need_house_keys+0x04` | Craft[craft_count]      | crafts | |
| `crafts+0x00`          | u8                      | unknown_after_crafts | |

### Product (variable: 12 bytes + house keys)

| Offset  | Type               | Field       | Notes                                                                  |
| ------- | ------------------ | ----------- | ---------------------------------------------------------------------- |
| `+0x00` | u32                | item_key | |
| `+0x04` | u64                | house_count | |
| `+0x0C` | u16[house_count]   | house_keys | |

## Layout 1

Clients 805 to 2163 have no product list: the string table follows the
rows. The House Row ends after `crafts`, with no `unknown_after_crafts`.
Only the File Layout and the House Row differ from Layout 2.

### File Layout

| Offset              | Type             | Field        | Notes                                           |
| ------------------- | ---------------- | ------------ | ----------------------------------------------- |
| `+0x00`             | char[4]          | magic        | ASCII `PABR`                                    |
| `+0x04`             | u32              | count        | 759 on client 1784                              |
| `+0x08`             | House Row[count] | rows         | See House Row                                   |
| `rows+0x00`         | String Table     | string_table | See String Table                                |
| `string_table+0x00` | u32              | table_start  | Offset of the string table, where the rows end  |
| `string_table+0x04` | u32              | zero         | Always 0                                        |

### House Row (variable: 32 bytes + need house keys and crafts)

| Offset                 | Type                  | Field              | Notes                                   |
| ---------------------- | --------------------- | ------------------ | --------------------------------------- |
| `+0x00`                | i16                   | need_explore_point | `1` to `15` on client 1784              |
| `+0x02`                | u16                   | affiliated_town    |                                         |
| `+0x04`                | u32                   | parent_node_key    |                                         |
| `+0x08`                | u16                   | character_key      |                                         |
| `+0x0A`                | u16                   | unknown_0a         |                                         |
| `+0x0C`                | u32                   | house_group        |                                         |
| `+0x10`                | i32                   | house_floor        |                                         |
| `+0x14`                | u64                   | need_house_count   |                                         |
| `+0x1C`                | u16[need_house_count] | need_house_keys    |                                         |
| `need_house_keys+0x00` | u32                   | craft_count        |                                         |
| `need_house_keys+0x04` | Craft[craft_count]    | crafts             |                                         |

## House Groups

`house_group` joins the floors of one building, each floor a house row of
its own with `house_floor` `1`, `2` and up. On client 3474, 375 rows sit in
179 groups (162 of two floors, 17 of three) and 448 rows have group `0`.
The second floor of group 1, house 2109, needs 2108, the first floor. The
three rows with floor `-1` are 2190 (group 64), 2612 (group 126) and 2696
(group 101); the private server sheet holds `-1` for the same three keys.

## Field Names

The `HouseInfo_New` sheet of a private server's `DataSheets.bexcel` on
client 1784 has the columns `CharacterKey`, `HouseGroup`, `HouseFloor`,
`NeedExplorePoint`, `NeedHouseKey`, `AffiliatedTown`, `ParentNode` and
`CraftList` (`2:5, 1:3, 1556:2, 0:1`, receipe and level pairs). Matched by
`CharacterKey`:

| Field                                  | Client 1784  | Client 3474 | Misses                                                              |
| -------------------------------------- | ------------ | ----------- | ------------------------------------------------------------------- |
| `need_explore_point`                   | 759 of 759   | 306 of 766  | Client 3474 lowers the points to `1` to `3`; the sheet holds up to `15` |
| `affiliated_town`, `parent_node_key`   | 759 of 759   | 766 of 766  |                                                                     |
| `house_group`, `house_floor`           | 759 of 759   | 766 of 766  | The sheet's `<null>` reads as `0`                                   |
| `need_house_keys`                      | 759 of 759   | 766 of 766  | The sheet's single `NeedHouseKey`, `<null>` for an empty list       |
| `crafts`                               | 758 of 759   | 745 of 766  | 1784: house 3133 holds receipe 1207 at level 3, the sheet 4; 3474: rebalanced uses |

The sheet has 766 keys; the client 1784 file holds 759 of them, the client
3474 file all 766 and 57 more.

The 2016 `gc::HouseInfoStaticStatus` declares `_needExplorePoint` (short),
`_affiliatedTown`, `_parentNodeKey` (int), `_needHouseKeyList`,
`_nextHouseList`, `_houseCraftList`, `_key`, `_isBlockedNpcWork` (bool),
`_territoryKey` (`KeyType<short,-1>`), `_houseGroup` (unsigned int) and
`_houseFloor` (int); `gc::HouseInfoCraft` holds `_receipeKey` and `_level`.
The file keeps that order for the fields it stores, with the two lists
moved to the end. The client Lua calls `getNeedExplorePoint()`,
`getParentNodeKey()`, `getHouseKey()`, `getNextHouseCount()`,
`getReceipeCount()` and `getReceipeByIndex()` on the row. `unknown_0a`
sits where the 2016 struct puts `_territoryKey` after `_key`, and `-1` is
that key's unset value; with `0xFFFF` on every row nothing confirms it.

`products` is in neither the sheet nor the 2016 struct. On client 3474 the
`house_keys` of each of the 2,521 entries equal, as a multiset, the houses
reached by walking every craft of every row through the
`houseinforeceipe.dbss` level lists up to the craft's `level` and taking
the `product_item_keys` of each [`itemexchangesource.bss`](itemexchangesource_bss.md)
exchange there. A house is listed once per such exchange, so 142 entries
repeat a house. 110 rows have no entry.

## Notes

- `need_house_keys` and `products` name only keys of house rows in the same
  file (580 and 44,569 keys, client 3474).
- The four manor lands and buildings of
  [`mansionlandinfo.bss`](mansionlandinfo_bss.md) are house rows here, each
  with Storage and Residence at level 1 only. The client Lua shows a manor
  land's contribution cost from `ToClient_getNeenPointMansion()` in place
  of `getNeedExplorePoint()` (`panel_window_explorepoint_usinginfo_1.luac`).
- `unknown_after_crafts` and the product list are in the client 2429 file
  and not in the client 2163 file. Clients 2171 to 2421 fit neither layout.

## Open Questions

### What does `unknown_after_crafts` hold?

The byte is `1` on the four Dokkebi Jar houses of Dokkebi Forest (3837 to
3840, town 1210 Dalbeol Village, node 1788) and `0` on the other 819 rows
(client 3474). One of them holds receipe 2002 (Dokkebi Tool Workshop). The
2016 struct's `_isBlockedNpcWork` bool is a lead only; no Lua getter reads a
per-house flag that fits these four houses.
