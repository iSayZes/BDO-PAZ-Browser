# `siegerewarddata.bss` Format

## Purpose

The siege reward items by tier and the Conquest War medals, in two
blocks with no row count. Each block opens with a medal item ID and a
u16 tier count and ends with the same 64-byte Major Rewards structure:
the Conquest War victory, defeat, liberation and score place items.
The first block (Grid Block) holds per tier the medal counts and a plus
item, in a 48-byte grid that is stored four times. The second (Tier
Block) holds per tier a victory, defeat and liberation item with counts.
On client 3482 the Tier Block's tiers give the Fervent, Determined, Kindling and
Blazing Triumph and Resolve Rewards, and its Major Rewards the Tier 1
Conquest War boxes; the Grid Block's Major Rewards hold the older boxes
of the same names.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records                                                | Row bytes |
| ------ | -------------- | --------------------- | ----- | ------------------------------------------------------ | --------- |
| 1      | 2560 and later | `siegerewarddata.bss` | 444   | 4 Tier Grid, 2 Major Rewards, 4 Tier, 10 Release Medal | 6         |

| Layout | File                  | Known          | Unknown    |
| ------ | --------------------- | -------------- | ---------- |
| 1      | `siegerewarddata.bss` | 444 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `3ec2efdf7ca4`  |
| 3561   | Layout 1 | `3ec2efdf7ca4`  |
| 3537   | Layout 1 | `3ec2efdf7ca4`  |
| 3483   | Layout 1 | `3ec2efdf7ca4`  |
| 3482   | Layout 1 | `3ec2efdf7ca4`  |
| 3474   | Layout 1 | `3ec2efdf7ca4`  |
| 3473   | Layout 1 | `3ec2efdf7ca4`  |
| 3464   | Layout 1 | `3ec2efdf7ca4`  |
| 3458   | Layout 1 | `3ec2efdf7ca4`  |
| 3454   | Layout 1 | `3ec2efdf7ca4`  |
| 3444   | Layout 1 | `3ec2efdf7ca4`  |
| 3435   | Layout 1 | `3ec2efdf7ca4`  |
| 3426   | Layout 1 | `3ec2efdf7ca4`  |
| 3418   | Layout 1 | `3ec2efdf7ca4`  |
| 3412   | Layout 1 | `3ec2efdf7ca4`  |
| 3402   | Layout 1 | `3ec2efdf7ca4`  |
| 3396   | Layout 1 | `3ec2efdf7ca4`  |
| 3387   | Layout 1 | `3ec2efdf7ca4`  |
| 3381   | Layout 1 | `3ec2efdf7ca4`  |
| 3373   | Layout 1 | `3ec2efdf7ca4`  |
| 3364   | Layout 1 | `3ec2efdf7ca4`  |
| 3356   | Layout 1 | `3ec2efdf7ca4`  |
| 3349   | Layout 1 | `3ec2efdf7ca4`  |
| 3342   | Layout 1 | `3ec2efdf7ca4`  |
| 3335   | Layout 1 | `3ec2efdf7ca4`  |
| 3326   | Layout 1 | `3ec2efdf7ca4`  |
| 3321   | Layout 1 | `3ec2efdf7ca4`  |
| 3314   | Layout 1 | `3ec2efdf7ca4`  |
| 3303   | Layout 1 | `3ec2efdf7ca4`  |
| 3302   | Layout 1 | `3ec2efdf7ca4`  |
| 3293   | Layout 1 | `3ec2efdf7ca4`  |
| 3283   | Layout 1 | `3ec2efdf7ca4`  |
| 3275   | Layout 1 | `3ec2efdf7ca4`  |
| 3267   | Layout 1 | `3ec2efdf7ca4`  |
| 3258   | Layout 1 | `3ec2efdf7ca4`  |
| 3251   | Layout 1 | `3ec2efdf7ca4`  |
| 3242   | Layout 1 | `3ec2efdf7ca4`  |
| 3235   | Layout 1 | `3ec2efdf7ca4`  |
| 3229   | Layout 1 | `3ec2efdf7ca4`  |
| 3212   | Layout 1 | `3ec2efdf7ca4`  |
| 3203   | Layout 1 | `3ec2efdf7ca4`  |
| 3193   | Layout 1 | `3ec2efdf7ca4`  |
| 3186   | Layout 1 | `3ec2efdf7ca4`  |
| 3177   | Layout 1 | `3ec2efdf7ca4`  |
| 3169   | Layout 1 | `3ec2efdf7ca4`  |
| 3158   | Layout 1 | `3ec2efdf7ca4`  |
| 3151   | Layout 1 | `3ec2efdf7ca4`  |
| 3144   | Layout 1 | `3ec2efdf7ca4`  |
| 3133   | Layout 1 | `3ec2efdf7ca4`  |
| 3125   | Layout 1 | `3ec2efdf7ca4`  |
| 3118   | Layout 1 | `3ec2efdf7ca4`  |
| 3111   | Layout 1 | `3ec2efdf7ca4`  |
| 3103   | Layout 1 | `3ec2efdf7ca4`  |
| 3095   | Layout 1 | `3ec2efdf7ca4`  |
| 3086   | Layout 1 | `3ec2efdf7ca4`  |
| 3072   | Layout 1 | `3ec2efdf7ca4`  |
| 3062   | Layout 1 | `3ec2efdf7ca4`  |
| 3052   | Layout 1 | `3ec2efdf7ca4`  |
| 3045   | Layout 1 | `3ec2efdf7ca4`  |
| 3037   | Layout 1 | `3ec2efdf7ca4`  |
| 3030   | Layout 1 | `3ec2efdf7ca4`  |
| 3021   | Layout 1 | `3ec2efdf7ca4`  |
| 3012   | Layout 1 | `3ec2efdf7ca4`  |
| 3002   | Layout 1 | `3ec2efdf7ca4`  |
| 2995   | Layout 1 | `3ec2efdf7ca4`  |
| 2987   | Layout 1 | `3ec2efdf7ca4`  |
| 2978   | Layout 1 | `3ec2efdf7ca4`  |
| 2970   | Layout 1 | `3ec2efdf7ca4`  |
| 2959   | Layout 1 | `3ec2efdf7ca4`  |
| 2951   | Layout 1 | `3ec2efdf7ca4`  |
| 2942   | Layout 1 | `3ec2efdf7ca4`  |
| 2935   | Layout 1 | `3ec2efdf7ca4`  |
| 2932   | Layout 1 | `3ec2efdf7ca4`  |
| 2923   | Layout 1 | `3ec2efdf7ca4`  |
| 2919   | Layout 1 | `3ec2efdf7ca4`  |
| 2907   | Layout 1 | `3ec2efdf7ca4`  |
| 2900   | Layout 1 | `3ec2efdf7ca4`  |
| 2891   | Layout 1 | `3ec2efdf7ca4`  |
| 2882   | Layout 1 | `3ec2efdf7ca4`  |
| 2872   | Layout 1 | `3ec2efdf7ca4`  |
| 2863   | Layout 1 | `3ec2efdf7ca4`  |
| 2855   | Layout 1 | `3ec2efdf7ca4`  |
| 2849   | Layout 1 | `3ec2efdf7ca4`  |
| 2844   | Layout 1 | `3ec2efdf7ca4`  |
| 2834   | Layout 1 | `3ec2efdf7ca4`  |
| 2825   | Layout 1 | `3ec2efdf7ca4`  |
| 2819   | Layout 1 | `3ec2efdf7ca4`  |
| 2811   | Layout 1 | `3ec2efdf7ca4`  |
| 2803   | Layout 1 | `3ec2efdf7ca4`  |
| 2794   | Layout 1 | `3ec2efdf7ca4`  |
| 2783   | Layout 1 | `3ec2efdf7ca4`  |
| 2774   | Layout 1 | `3ec2efdf7ca4`  |
| 2765   | Layout 1 | `3ec2efdf7ca4`  |
| 2756   | Layout 1 | `3ec2efdf7ca4`  |
| 2750   | Layout 1 | `3ec2efdf7ca4`  |
| 2743   | Layout 1 | `3ec2efdf7ca4`  |
| 2736   | Layout 1 | `3ec2efdf7ca4`  |
| 2726   | Layout 1 | `3ec2efdf7ca4`  |
| 2717   | Layout 1 | `3ec2efdf7ca4`  |
| 2709   | Layout 1 | `3ec2efdf7ca4`  |
| 2703   | Layout 1 | `3ec2efdf7ca4`  |
| 2695   | Layout 1 | `3ec2efdf7ca4`  |
| 2684   | Layout 1 | `3ec2efdf7ca4`  |
| 2672   | Layout 1 | `3ec2efdf7ca4`  |
| 2665   | Layout 1 | `3ec2efdf7ca4`  |
| 2657   | Layout 1 | `3ec2efdf7ca4`  |
| 2649   | Layout 1 | `3ec2efdf7ca4`  |
| 2644   | Layout 1 | `3ec2efdf7ca4`  |
| 2637   | Layout 1 | `3ec2efdf7ca4`  |
| 2629   | Layout 1 | `3ec2efdf7ca4`  |
| 2619   | Layout 1 | `3ec2efdf7ca4`  |
| 2612   | Layout 1 | `3ec2efdf7ca4`  |
| 2606   | Layout 1 | `3ec2efdf7ca4`  |
| 2602   | Layout 1 | `3ec2efdf7ca4`  |
| 2601   | Layout 1 | `3ec2efdf7ca4`  |
| 2592   | Layout 1 | `3ec2efdf7ca4`  |
| 2583   | Layout 1 | `3ec2efdf7ca4`  |
| 2575   | Layout 1 | `3ec2efdf7ca4`  |
| 2567   | Layout 1 | `3ec2efdf7ca4`  |
| 2560   | Layout 1 | `3ec2efdf7ca4`  |
| 2553   | No file  | `3ec2efdf7ca4`  |
| 2545   | No file  | `3ec2efdf7ca4`  |
| 2538   | No file  | `3ec2efdf7ca4`  |
| 2529   | No file  | `3ec2efdf7ca4`  |
| 2519   | No file  | `3ec2efdf7ca4`  |
| 2513   | No file  | `3ec2efdf7ca4`  |
| 2510   | No file  | `3ec2efdf7ca4`  |
| 2507   | No file  | `3ec2efdf7ca4`  |
| 2503   | No file  | `3ec2efdf7ca4`  |
| 2498   | No file  | `3ec2efdf7ca4`  |
| 2492   | No file  | `3ec2efdf7ca4`  |
| 2487   | No file  | `3ec2efdf7ca4`  |
| 2480   | No file  | `3ec2efdf7ca4`  |
| 2474   | No file  | `3ec2efdf7ca4`  |
| 2468   | No file  | `3ec2efdf7ca4`  |
| 2460   | No file  | `3ec2efdf7ca4`  |
| 2453   | No file  | `3ec2efdf7ca4`  |
| 2444   | No file  | `3ec2efdf7ca4`  |
| 2438   | No file  | `3ec2efdf7ca4`  |
| 2434   | No file  | `3ec2efdf7ca4`  |
| 2429   | No file  | `3ec2efdf7ca4`  |
| 2421   | No file  | `3ec2efdf7ca4`  |
| 2414   | No file  | `3ec2efdf7ca4`  |
| 2407   | No file  | `3ec2efdf7ca4`  |
| 2401   | No file  | `3ec2efdf7ca4`  |
| 2397   | No file  | `3ec2efdf7ca4`  |
| 2393   | No file  | `3ec2efdf7ca4`  |
| 2384   | No file  | `3ec2efdf7ca4`  |
| 2378   | No file  | `3ec2efdf7ca4`  |
| 2372   | No file  | `3ec2efdf7ca4`  |
| 2358   | No file  | `3ec2efdf7ca4`  |
| 2352   | No file  | `3ec2efdf7ca4`  |
| 2347   | No file  | `3ec2efdf7ca4`  |
| 2343   | No file  | `3ec2efdf7ca4`  |
| 2335   | No file  | `3ec2efdf7ca4`  |
| 2327   | No file  | `3ec2efdf7ca4`  |
| 2324   | No file  | `3ec2efdf7ca4`  |
| 2319   | No file  | `3ec2efdf7ca4`  |
| 2313   | No file  | `3ec2efdf7ca4`  |
| 2308   | No file  | `3ec2efdf7ca4`  |
| 2302   | No file  | `3ec2efdf7ca4`  |
| 2295   | No file  | `3ec2efdf7ca4`  |
| 2290   | No file  | `3ec2efdf7ca4`  |
| 2284   | No file  | `3ec2efdf7ca4`  |
| 2276   | No file  | `3ec2efdf7ca4`  |
| 2269   | No file  | `3ec2efdf7ca4`  |
| 2259   | No file  | `3ec2efdf7ca4`  |
| 2250   | No file  | `3ec2efdf7ca4`  |
| 2243   | No file  | `3ec2efdf7ca4`  |
| 2235   | No file  | `3ec2efdf7ca4`  |
| 2229   | No file  | `3ec2efdf7ca4`  |
| 2224   | No file  | `3ec2efdf7ca4`  |
| 2218   | No file  | `3ec2efdf7ca4`  |
| 2215   | No file  | `3ec2efdf7ca4`  |
| 2207   | No file  | `3ec2efdf7ca4`  |
| 2203   | No file  | `3ec2efdf7ca4`  |
| 2196   | No file  | `3ec2efdf7ca4`  |
| 2192   | No file  | `3ec2efdf7ca4`  |
| 2189   | No file  | `3ec2efdf7ca4`  |
| 2183   | No file  | `3ec2efdf7ca4`  |
| 2179   | No file  | `3ec2efdf7ca4`  |
| 2171   | No file  | `3ec2efdf7ca4`  |
| 2163   | No file  | `3ec2efdf7ca4`  |
| 2156   | No file  | `3ec2efdf7ca4`  |
| 2151   | No file  | `3ec2efdf7ca4`  |
| 2147   | No file  | `3ec2efdf7ca4`  |
| 2142   | No file  | `3ec2efdf7ca4`  |
| 2138   | No file  | `3ec2efdf7ca4`  |
| 2134   | No file  | `3ec2efdf7ca4`  |
| 2130   | No file  | `3ec2efdf7ca4`  |
| 2122   | No file  | `3ec2efdf7ca4`  |
| 2107   | No file  | `3ec2efdf7ca4`  |
| 2098   | No file  | `3ec2efdf7ca4`  |
| 2089   | No file  | `3ec2efdf7ca4`  |
| 2081   | No file  | `3ec2efdf7ca4`  |
| 2073   | No file  | `3ec2efdf7ca4`  |
| 2067   | No file  | `3ec2efdf7ca4`  |
| 2063   | No file  | `3ec2efdf7ca4`  |
| 2059   | No file  | `3ec2efdf7ca4`  |
| 2052   | No file  | `3ec2efdf7ca4`  |
| 2044   | No file  | `3ec2efdf7ca4`  |
| 2039   | No file  | `3ec2efdf7ca4`  |
| 2032   | No file  | `3ec2efdf7ca4`  |
| 2025   | No file  | `3ec2efdf7ca4`  |
| 2011   | No file  | `3ec2efdf7ca4`  |
| 2005   | No file  | `3ec2efdf7ca4`  |
| 2000   | No file  | `3ec2efdf7ca4`  |
| 1996   | No file  | `3ec2efdf7ca4`  |
| 1991   | No file  | `3ec2efdf7ca4`  |
| 1985   | No file  | `3ec2efdf7ca4`  |
| 1980   | No file  | `3ec2efdf7ca4`  |
| 1969   | No file  | `3ec2efdf7ca4`  |
| 1964   | No file  | `3ec2efdf7ca4`  |
| 1958   | No file  | `3ec2efdf7ca4`  |
| 1950   | No file  | `3ec2efdf7ca4`  |
| 1945   | No file  | `3ec2efdf7ca4`  |
| 1937   | No file  | `3ec2efdf7ca4`  |
| 1933   | No file  | `3ec2efdf7ca4`  |
| 1927   | No file  | `3ec2efdf7ca4`  |
| 1921   | No file  | `3ec2efdf7ca4`  |
| 1914   | No file  | `3ec2efdf7ca4`  |
| 1908   | No file  | `3ec2efdf7ca4`  |
| 1897   | No file  | `3ec2efdf7ca4`  |
| 1892   | No file  | `3ec2efdf7ca4`  |
| 1886   | No file  | `3ec2efdf7ca4`  |
| 1881   | No file  | `3ec2efdf7ca4`  |
| 1871   | No file  | `3ec2efdf7ca4`  |
| 1866   | No file  | `3ec2efdf7ca4`  |
| 1862   | No file  | `3ec2efdf7ca4`  |
| 1854   | No file  | `3ec2efdf7ca4`  |
| 1846   | No file  | `3ec2efdf7ca4`  |
| 1838   | No file  | `3ec2efdf7ca4`  |
| 1832   | No file  | `3ec2efdf7ca4`  |
| 1826   | No file  | `3ec2efdf7ca4`  |
| 1822   | No file  | `3ec2efdf7ca4`  |
| 1818   | No file  | `3ec2efdf7ca4`  |
| 1804   | No file  | `3ec2efdf7ca4`  |
| 1794   | No file  | `3ec2efdf7ca4`  |
| 1790   | No file  | `3ec2efdf7ca4`  |
| 1784   | No file  | `3ec2efdf7ca4`  |
| 1774   | No file  | `3ec2efdf7ca4`  |
| 1771   | No file  | `3ec2efdf7ca4`  |
| 1762   | No file  | `3ec2efdf7ca4`  |
| 1759   | No file  | `3ec2efdf7ca4`  |
| 1754   | No file  | `3ec2efdf7ca4`  |
| 1749   | No file  | `3ec2efdf7ca4`  |
| 1743   | No file  | `3ec2efdf7ca4`  |
| 1737   | No file  | `3ec2efdf7ca4`  |
| 1731   | No file  | `3ec2efdf7ca4`  |
| 1725   | No file  | `3ec2efdf7ca4`  |
| 1717   | No file  | `3ec2efdf7ca4`  |
| 1710   | No file  | `3ec2efdf7ca4`  |
| 1704   | No file  | `3ec2efdf7ca4`  |
| 1698   | No file  | `3ec2efdf7ca4`  |
| 1690   | No file  | `3ec2efdf7ca4`  |
| 1685   | No file  | `3ec2efdf7ca4`  |
| 1680   | No file  | `3ec2efdf7ca4`  |
| 1674   | No file  | `3ec2efdf7ca4`  |
| 1668   | No file  | `3ec2efdf7ca4`  |
| 1659   | No file  | `3ec2efdf7ca4`  |
| 1649   | No file  | `3ec2efdf7ca4`  |
| 1642   | No file  | `3ec2efdf7ca4`  |
| 1636   | No file  | `3ec2efdf7ca4`  |
| 1628   | No file  | `3ec2efdf7ca4`  |
| 1622   | No file  | `3ec2efdf7ca4`  |
| 1614   | No file  | `3ec2efdf7ca4`  |
| 1608   | No file  | `3ec2efdf7ca4`  |
| 1602   | No file  | `3ec2efdf7ca4`  |
| 1598   | No file  | `3ec2efdf7ca4`  |
| 1594   | No file  | `3ec2efdf7ca4`  |
| 1590   | No file  | `3ec2efdf7ca4`  |
| 1587   | No file  | `3ec2efdf7ca4`  |
| 1584   | No file  | `3ec2efdf7ca4`  |
| 1579   | No file  | `3ec2efdf7ca4`  |
| 1572   | No file  | `3ec2efdf7ca4`  |
| 1565   | No file  | `3ec2efdf7ca4`  |
| 1559   | No file  | `3ec2efdf7ca4`  |
| 1554   | No file  | `3ec2efdf7ca4`  |
| 1547   | No file  | `3ec2efdf7ca4`  |
| 1537   | No file  | `3ec2efdf7ca4`  |
| 1529   | No file  | `3ec2efdf7ca4`  |
| 1524   | No file  | `3ec2efdf7ca4`  |
| 1519   | No file  | `3ec2efdf7ca4`  |
| 1509   | No file  | `3ec2efdf7ca4`  |
| 1506   | No file  | `3ec2efdf7ca4`  |
| 1504   | No file  | `3ec2efdf7ca4`  |
| 1500   | No file  | `3ec2efdf7ca4`  |
| 1493   | No file  | `3ec2efdf7ca4`  |
| 1489   | No file  | `3ec2efdf7ca4`  |
| 1485   | No file  | `3ec2efdf7ca4`  |
| 1481   | No file  | `3ec2efdf7ca4`  |
| 1474   | No file  | `3ec2efdf7ca4`  |
| 1466   | No file  | `3ec2efdf7ca4`  |
| 1462   | No file  | `3ec2efdf7ca4`  |
| 1459   | No file  | `3ec2efdf7ca4`  |
| 1453   | No file  | `3ec2efdf7ca4`  |
| 1450   | No file  | `3ec2efdf7ca4`  |
| 1445   | No file  | `3ec2efdf7ca4`  |
| 1439   | No file  | `3ec2efdf7ca4`  |
| 1433   | No file  | `3ec2efdf7ca4`  |
| 1430   | No file  | `3ec2efdf7ca4`  |
| 1426   | No file  | `3ec2efdf7ca4`  |
| 1421   | No file  | `3ec2efdf7ca4`  |
| 1417   | No file  | `3ec2efdf7ca4`  |
| 1416   | No file  | `3ec2efdf7ca4`  |
| 1409   | No file  | `3ec2efdf7ca4`  |
| 1405   | No file  | `3ec2efdf7ca4`  |
| 1401   | No file  | `3ec2efdf7ca4`  |
| 1396   | No file  | `3ec2efdf7ca4`  |
| 1391   | No file  | `3ec2efdf7ca4`  |
| 1390   | No file  | `3ec2efdf7ca4`  |
| 1386   | No file  | `3ec2efdf7ca4`  |
| 1381   | No file  | `3ec2efdf7ca4`  |
| 1379   | No file  | `3ec2efdf7ca4`  |
| 1372   | No file  | `3ec2efdf7ca4`  |
| 1366   | No file  | `3ec2efdf7ca4`  |
| 1364   | No file  | `3ec2efdf7ca4`  |
| 1363   | No file  | `3ec2efdf7ca4`  |
| 1360   | No file  | `3ec2efdf7ca4`  |
| 1358   | No file  | `3ec2efdf7ca4`  |
| 1355   | No file  | `3ec2efdf7ca4`  |
| 1351   | No file  | `3ec2efdf7ca4`  |
| 1348   | No file  | `3ec2efdf7ca4`  |
| 1346   | No file  | `3ec2efdf7ca4`  |
| 1341   | No file  | `3ec2efdf7ca4`  |
| 1340   | No file  | `3ec2efdf7ca4`  |
| 1338   | No file  | `3ec2efdf7ca4`  |
| 1335   | No file  | `3ec2efdf7ca4`  |
| 1333   | No file  | `3ec2efdf7ca4`  |
| 1329   | No file  | `3ec2efdf7ca4`  |
| 1327   | No file  | `3ec2efdf7ca4`  |
| 1324   | No file  | `3ec2efdf7ca4`  |
| 1321   | No file  | `3ec2efdf7ca4`  |
| 1319   | No file  | `3ec2efdf7ca4`  |
| 1318   | No file  | `3ec2efdf7ca4`  |
| 1316   | No file  | `3ec2efdf7ca4`  |
| 1313   | No file  | `3ec2efdf7ca4`  |
| 1311   | No file  | `3ec2efdf7ca4`  |
| 1309   | No file  | `3ec2efdf7ca4`  |
| 1304   | No file  | `3ec2efdf7ca4`  |
| 1292   | No file  | `3ec2efdf7ca4`  |
| 1286   | No file  | `3ec2efdf7ca4`  |
| 1280   | No file  | `3ec2efdf7ca4`  |
| 1276   | No file  | `3ec2efdf7ca4`  |
| 1267   | No file  | `3ec2efdf7ca4`  |
| 1261   | No file  | `3ec2efdf7ca4`  |
| 1256   | No file  | `3ec2efdf7ca4`  |
| 1250   | No file  | `3ec2efdf7ca4`  |
| 1246   | No file  | `3ec2efdf7ca4`  |
| 1239   | No file  | `3ec2efdf7ca4`  |
| 1230   | No file  | `3ec2efdf7ca4`  |
| 1226   | No file  | `3ec2efdf7ca4`  |
| 1220   | No file  | `3ec2efdf7ca4`  |
| 1217   | No file  | `3ec2efdf7ca4`  |
| 1211   | No file  | `3ec2efdf7ca4`  |
| 1210   | No file  | `3ec2efdf7ca4`  |
| 1208   | No file  | `3ec2efdf7ca4`  |
| 1203   | No file  | `3ec2efdf7ca4`  |
| 1197   | No file  | `3ec2efdf7ca4`  |
| 1194   | No file  | `3ec2efdf7ca4`  |
| 1192   | No file  | `3ec2efdf7ca4`  |
| 1187   | No file  | `3ec2efdf7ca4`  |
| 1183   | No file  | `3ec2efdf7ca4`  |
| 1177   | No file  | `3ec2efdf7ca4`  |
| 1173   | No file  | `3ec2efdf7ca4`  |
| 1167   | No file  | `3ec2efdf7ca4`  |
| 1164   | No file  | `3ec2efdf7ca4`  |
| 1156   | No file  | `3ec2efdf7ca4`  |
| 1149   | No file  | `3ec2efdf7ca4`  |
| 1144   | No file  | `3ec2efdf7ca4`  |
| 1137   | No file  | `3ec2efdf7ca4`  |
| 1132   | No file  | `3ec2efdf7ca4`  |
| 1127   | No file  | `3ec2efdf7ca4`  |
| 1122   | No file  | `3ec2efdf7ca4`  |
| 1118   | No file  | `3ec2efdf7ca4`  |
| 1114   | No file  | `3ec2efdf7ca4`  |
| 1109   | No file  | `3ec2efdf7ca4`  |
| 1102   | No file  | `3ec2efdf7ca4`  |
| 1096   | No file  | `3ec2efdf7ca4`  |
| 1088   | No file  | `3ec2efdf7ca4`  |
| 1081   | No file  | `3ec2efdf7ca4`  |
| 1076   | No file  | `3ec2efdf7ca4`  |
| 1069   | No file  | `3ec2efdf7ca4`  |
| 1064   | No file  | `3ec2efdf7ca4`  |
| 1058   | No file  | `3ec2efdf7ca4`  |
| 1051   | No file  | `3ec2efdf7ca4`  |
| 1044   | No file  | `3ec2efdf7ca4`  |
| 1036   | No file  | `3ec2efdf7ca4`  |
| 1026   | No file  | `3ec2efdf7ca4`  |
| 1016   | No file  | `3ec2efdf7ca4`  |
| 1009   | No file  | `3ec2efdf7ca4`  |
| 1005   | No file  | `3ec2efdf7ca4`  |
| 1000   | No file  | `3ec2efdf7ca4`  |
| 998    | No file  | `3ec2efdf7ca4`  |
| 990    | No file  | `3ec2efdf7ca4`  |
| 979    | No file  | `3ec2efdf7ca4`  |
| 972    | No file  | `3ec2efdf7ca4`  |
| 963    | No file  | `3ec2efdf7ca4`  |
| 955    | No file  | `3ec2efdf7ca4`  |
| 946    | No file  | `3ec2efdf7ca4`  |
| 938    | No file  | `3ec2efdf7ca4`  |
| 927    | No file  | `3ec2efdf7ca4`  |
| 911    | No file  | `3ec2efdf7ca4`  |
| 904    | No file  | `3ec2efdf7ca4`  |
| 899    | No file  | `3ec2efdf7ca4`  |
| 894    | No file  | `3ec2efdf7ca4`  |
| 885    | No file  | `3ec2efdf7ca4`  |
| 879    | No file  | `3ec2efdf7ca4`  |
| 872    | No file  | `3ec2efdf7ca4`  |
| 864    | No file  | `3ec2efdf7ca4`  |
| 855    | No file  | `3ec2efdf7ca4`  |
| 853    | No file  | `3ec2efdf7ca4`  |
| 845    | No file  | `3ec2efdf7ca4`  |
| 837    | No file  | `3ec2efdf7ca4`  |
| 829    | No file  | `3ec2efdf7ca4`  |
| 822    | No file  | `3ec2efdf7ca4`  |
| 814    | No file  | `3ec2efdf7ca4`  |
| 805    | No file  | `3ec2efdf7ca4`  |
| 794    | No file  | `3ec2efdf7ca4`  |
| 787    | No file  | `3ec2efdf7ca4`  |
| 780    | No file  | `3ec2efdf7ca4`  |
| 771    | No file  | `3ec2efdf7ca4`  |
| 760    | No file  | `3ec2efdf7ca4`  |
| 748    | No file  | `3ec2efdf7ca4`  |
| 741    | No file  | `3ec2efdf7ca4`  |
| 736    | No file  | `3ec2efdf7ca4`  |
| 731    | No file  | `3ec2efdf7ca4`  |
| 723    | No file  | `3ec2efdf7ca4`  |
| 711    | No file  | `3ec2efdf7ca4`  |
| 707    | No file  | `3ec2efdf7ca4`  |
| 697    | No file  | `3ec2efdf7ca4`  |
| 689    | No file  | `3ec2efdf7ca4`  |
| 683    | No file  | `3ec2efdf7ca4`  |
| 678    | No file  | `3ec2efdf7ca4`  |
| 670    | No file  | `3ec2efdf7ca4`  |
| 661    | No file  | `3ec2efdf7ca4`  |
| 656    | No file  | `3ec2efdf7ca4`  |
| 652    | No file  | `3ec2efdf7ca4`  |
| 643    | No file  | `3ec2efdf7ca4`  |
| 637    | No file  | `3ec2efdf7ca4`  |
| 630    | No file  | `3ec2efdf7ca4`  |
| 627    | No file  | `3ec2efdf7ca4`  |
| 621    | No file  | `3ec2efdf7ca4`  |
| 617    | No file  | `3ec2efdf7ca4`  |
| 615    | No file  | `3ec2efdf7ca4`  |
| 606    | No file  | `3ec2efdf7ca4`  |
| 599    | No file  | `3ec2efdf7ca4`  |
| 592    | No file  | `3ec2efdf7ca4`  |
| 586    | No file  | `3ec2efdf7ca4`  |
| 577    | No file  | `3ec2efdf7ca4`  |
| 569    | No file  | `3ec2efdf7ca4`  |
| 561    | No file  | `3ec2efdf7ca4`  |
| 554    | No file  | `3ec2efdf7ca4`  |
| 542    | No file  | `3ec2efdf7ca4`  |
| 532    | No file  | `3ec2efdf7ca4`  |
| 531    | No file  | `3ec2efdf7ca4`  |
| 526    | No file  | `3ec2efdf7ca4`  |
| 521    | No file  | `3ec2efdf7ca4`  |
| 517    | No file  | `3ec2efdf7ca4`  |
| 510    | No file  | `3ec2efdf7ca4`  |
| 508    | No file  | `3ec2efdf7ca4`  |
| 504    | No file  | `3ec2efdf7ca4`  |
| 497    | No file  | `3ec2efdf7ca4`  |
| 491    | No file  | `3ec2efdf7ca4`  |
| 485    | No file  | `3ec2efdf7ca4`  |
| 478    | No file  | `3ec2efdf7ca4`  |
| 472    | No file  | `3ec2efdf7ca4`  |
| 466    | No file  | `3ec2efdf7ca4`  |
| 457    | No file  | `3ec2efdf7ca4`  |
| 452    | No file  | `3ec2efdf7ca4`  |
| 449    | No file  | `3ec2efdf7ca4`  |
| 435    | No file  | `3ec2efdf7ca4`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                    |
| --------------------- | -------- | ----------------------- |
| `languagedata_en.loc` | Optional | Item names, LOC type 0  |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type         | Field        | Notes                                               |
| ------------------- | ------------ | ------------ | --------------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                        |
| `+0x04`             | Grid Block   | grid_block   | See Grid Block                                      |
| `grid_block+0x00`   | Tier Block   | tier_block   | See Tier Block                                      |
| `tier_block+0x00`   | String Table | string_table | See String Table                                    |
| `string_table+0x00` | u32          | table_start  | Offset of the string table, where `tier_block` ends |
| `string_table+0x04` | u32          | zero         | Always `0`                                          |

### Grid Block (variable: 70 bytes + tier grids)

| Offset             | Type                       | Field           | Notes                                              |
| ------------------ | -------------------------- | --------------- | -------------------------------------------------- |
| `+0x00`            | u32                        | medal_item_id   | Item ID of the medals the `plus_medal_counts` give; `2` (Gold Bar 1G) on client 3482 |
| `+0x04`            | u16                        | tier_grid_count | Number of `tier_grids`; `4` on every client checked |
| `+0x06`            | Tier Grid[tier_grid_count] | tier_grids      | See Tier Grid, the same bytes every time          |
| `tier_grids+0x00`  | Major Rewards              | major_rewards   | See Major Rewards                                  |

### Tier Grid (48 bytes)

One Tier Grid holds the values of all four tiers. The file repeats it once
per tier, and the repeats hold nothing new.

| Offset  | Type   | Field             | Notes                                                    |
| ------- | ------ | ----------------- | -------------------------------------------------------- |
| `+0x00` | u16[4] | win_medal_counts     | Medals per tier for a victory: `12, 16, 20, 24` on client 3482 |
| `+0x08` | u16[4] | lose_medal_counts    | For a defeat: `12, 16, 20, 24`                           |
| `+0x10` | u16[4] | release_medal_counts | For a liberation: `12, 16, 20, 24`                       |
| `+0x18` | u16[4] | plus_medal_counts | Medals per tier: `5, 5, 5, 5`                            |
| `+0x20` | u32[4] | plus_item_ids     | Plus item per tier: `44392, 44392, 44391, 44391` (Battlefield Honor, Battlefield Glory) |

### Tier Block (variable: 70 bytes + tiers)

| Offset        | Type             | Field         | Notes                                               |
| ------------- | ---------------- | ------------- | --------------------------------------------------- |
| `+0x00`       | u32              | medal_item_id | As in the Grid Block; `2` on client 3482            |
| `+0x04`       | u16              | tier_count    | Number of `tiers`; `4` on every client checked      |
| `+0x06`       | Tier[tier_count] | tiers         | See Tier                                            |
| `tiers+0x00`  | Major Rewards    | major_rewards | See Major Rewards                                   |

### Tier (24 bytes)

| Offset  | Type | Field                  | Notes                                                        |
| ------- | ---- | ---------------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | win_reward_count       | `1` on every tier of client 3482                             |
| `+0x02` | u16  | lose_reward_count      | `1`                                                          |
| `+0x04` | u16  | release_reward_count   | `1`                                                          |
| `+0x06` | u16  | plus_medal_count       | Medals of `medal_item_id`; `5`                               |
| `+0x08` | u32  | win_reward_item_id     | A Triumph Reward: Fervent, Determined, Kindling, Blazing      |
| `+0x0C` | u32  | lose_reward_item_id    | The Resolve Reward of the same name                          |
| `+0x10` | u32  | release_reward_item_id | The same item as `lose_reward_item_id` on client 3482        |
| `+0x14` | u32  | plus_item_id           | `44392, 44392, 44391, 44391` by tier                         |

### Major Rewards (64 bytes)

| Offset  | Type             | Field                     | Notes                                                    |
| ------- | ---------------- | ------------------------- | -------------------------------------------------------- |
| `+0x00` | u16              | win_medal_count           | `1` in both blocks on client 3482                        |
| `+0x02` | u16              | lose_medal_count          | `1`                                                      |
| `+0x04` | u16              | release_medal_count       | `1`                                                      |
| `+0x06` | u16              | plus_medal_count          | `5`                                                      |
| `+0x08` | u32              | plus_item_id              | `44391` Battlefield Glory                                |
| `+0x0C` | u32              | win_medal_item_id         | Glorious Victor Reward: `45964`, `761591` (Tier Block)   |
| `+0x10` | u32              | lose_medal_item_id        | Fighting Spirit Reward: `45971`, `761598`                |
| `+0x14` | u32              | release_medal_item_id     | Burning Inspiration Reward: `45970`, `761597`            |
| `+0x18` | u32              | plus_medal_item_id        | The same as the block's `medal_item_id`                  |
| `+0x1C` | Release Medal[5] | release_medals            | Score 2nd to 6th: Burning Spirit Reward (V) to (I)       |
| `+0x3A` | u32              | release_win_medal_item_id | Score 1st: Burning Spirit Victor Reward, `59796`, `761590` |
| `+0x3E` | u16              | release_win_medal_count   | `1`                                                      |

### Release Medal (6 bytes)

| Offset  | Type | Field   | Notes                                                  |
| ------- | ---- | ------- | ------------------------------------------------------ |
| `+0x00` | u16  | count   | `1` on client 3482                                     |
| `+0x02` | u32  | item_id | `45965` to `45969` (Grid Block), `761592` to `761596` (Tier Block) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Field Names

The names come from the `SiegeReward` sheet of the version 1784 server
datasheets (keyed by `PA_GAME_SERVICE_TYPE`; the file is not in that
client's archives). The Grid Block's Major Rewards match its Conquest War
columns by value, 21 of 21 on client 3002, where the medal was still the
sheet's `15692`: `WinMedal_Major`, `LoseMedal_Major`, `ReleaseMedal_Major`
and `PlusMedal_Major` (`1, 1, 1, 5`), `PlusItem_Major` (`44391`),
`MajorWinMedal_ItemKey` (`45964`), `MajorLoseMedal_ItemKey` (`45971`),
`MajorReleaseMedal_ItemKey` (`45970`), `MajorPlusMedal_ItemKey` (`15692`),
the five `ReleaseMedal_Major_N` and `MajorReleaseMedal_ItemKey_N` pairs
(`1`, `45965` to `45969`), `MajorReleaseWinMedal_ItemKey` (`59796`) and
`ReleaseWinMedal_Major` (`1`). `medal_item_id` is `MedalItemKey` (`15692` on
clients 2765 and 3002, `2` from client 3251). The LOC type 0 text of the
Tier Block's Conquest War items gives the roles: "How to Obtain: Tier 1
Conquest War victory", "defeat", "liberation", "Score 1st" to "Score 6th",
the same as the lists of
[`majorsiegerewardstaticstatus.bss`](majorsiegerewardstaticstatus_bss.md).

A Tier holds the sheet's per-tier columns `WinRewardCount_N`,
`LoseRewardCount_N`, `ReleaseRewardCount_N`, `PlusMedal_N`,
`WinRewardItem_N`, `LoseRewardItem_N`, `ReleaseRewardItem_N` and
`PlusItem_N`: the counts (`1, 1, 1, 5`) and the plus items (`44392,
44392, 44391, 44391`) match for all four tiers; the reward items differ
(the sheet's `45185` to `45196` are older boxes), and the LOC text of the
client 3482 items fits the roles: a Triumph Reward is "issued to those
who achieve glorious victory", a Resolve Reward "to those whose resolve
remained determined". The Tier Grid's `plus_medal_counts` and
`plus_item_ids` match `PlusMedal_0` to `_3` and `PlusItem_0` to `_3`
(8 of 8 per grid).

`win_medal_counts`, `lose_medal_counts` and `release_medal_counts` are
`WinMedal_N`, `LoseMedal_N` and `ReleaseMedal_N` of the `MedalTable` sheet in
the same `DataSheets.bexcel`. Up to client 2553 the Grid Block is part of
[`siegeupgradedata.bss`](siegeupgradedata_bss.md), and on client 1784 its
values are those of the sheet: `12, 16, 20, 24`, `1, 1, 1, 1` and `4, 6, 8,
10`. The later files hold `12, 16, 20, 24` in all three.

## Notes

- Every client checked has 444 bytes. Clients 3002 to 3482 differ only
  in the four medal item IDs (`medal_item_id` and `plus_medal_item_id`
  of both blocks): `15692` (Resplendent Medal of Honor) on client 3002,
  `2` (Gold Bar 1G) from client 3251. Client 2765 also has the medal
  `15692`, and the Tier Block's Major Rewards hold other boxes of the
  same names and roles: `65309` Glorious Victor Reward ("Tier 1 Conquest
  War victory"), `65316` Fighting Spirit Reward, `65308` Burning Spirit
  Victor Reward and so on. Client 2637 has the bytes of client 2765.
- The struct packs the four u16 counts of the Major Rewards before the
  item IDs they count, and the release win medal's item ID before its
  count.
- Client 2560 is the first test client with the file. Up to client 2553 the
  blocks stand at the end of
  [`siegeupgradedata.bss`](siegeupgradedata_bss.md), the Grid Block from
  client 885 on and the Tier Block from client 2122 on.
- The handler (`_bss/siegerewarddata/`) shows one row per reward slot:
  the item, its count, the reward it is, the tier and the block. Per tier
  the Grid Block gives the victory, defeat and liberation medals, the plus
  medals and the plus item, and the Tier Block the victory, defeat and
  liberation items, the plus medals and the plus item. Each block ends with
  its eleven Conquest War slots. A plus item has no count.

## Open Questions

### Which Block Is in Use

The Tier Block's items are the current boxes (the Conquest War boxes'
LOC text names Tier 1), while the Grid Block's Major Rewards still hold
the client 1784 items `45964` to `45971` and `59796`, which carry no
"How to Obtain" line. Which block the server reads for which siege is
open.
