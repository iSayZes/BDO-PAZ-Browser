# `siegeupgradedata.bss` Format

## Purpose

The upgrades of siege objects and the siege rewards. Each upgrade has three
steps with a stat increase, a resource cost and a time. After them come the
medals and reward items per siege tier and for the Conquest War, in the two
blocks that later clients ship on their own as
[`siegerewarddata.bss`](siegerewarddata_bss.md). Client 2560 is the first
with that file and the first without this one.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records                                                           | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ----------------------------------------------------------------- | --------- |
| 7      | 2122 and later | `siegeupgradedata.bss` | 820   | 6 Upgrade, 4 Tier Grid, 10 Release Medal, 2 Major Rewards, 4 Tier | 6         |
| 6      | 1743 to 2107   | `siegeupgradedata.bss` | 654   | 6 Upgrade, 4 Tier Grid, 5 Release Medal                           | 62        |
| 5      | 1690 to 1737   | `siegeupgradedata.bss` | 648   | 6 Upgrade, 4 Tier Grid, 5 Release Medal                           | 62        |
| 4      | 1659 to 1685   | `siegeupgradedata.bss` | 618   | 6 Upgrade, 4 Tier Grid                                            | 62        |
| 3      | 1594 to 1649   | `siegeupgradedata.bss` | 602   | 6 Upgrade, 4 Tier Grid                                            | 62        |
| 2      | 885 to 1590    | `siegeupgradedata.bss` | 590   | 6 Upgrade, 4 Tier Grid                                            | 62        |
| 1      | 872 to 879     | `siegeupgradedata.bss` | 392   | 6 Upgrade                                                         | 62        |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 7      | `siegeupgradedata.bss` | 820 B (100.0%) | 0 B (0.0%) |
| 6      | `siegeupgradedata.bss` | 654 B (100.0%) | 0 B (0.0%) |
| 5      | `siegeupgradedata.bss` | 648 B (100.0%) | 0 B (0.0%) |
| 4      | `siegeupgradedata.bss` | 618 B (100.0%) | 0 B (0.0%) |
| 3      | `siegeupgradedata.bss` | 602 B (100.0%) | 0 B (0.0%) |
| 2      | `siegeupgradedata.bss` | 590 B (100.0%) | 0 B (0.0%) |
| 1      | `siegeupgradedata.bss` | 392 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `a44fe6451c18`  |
| 3561   | No file  | `a44fe6451c18`  |
| 3537   | No file  | `a44fe6451c18`  |
| 3483   | No file  | `a44fe6451c18`  |
| 3482   | No file  | `a44fe6451c18`  |
| 3474   | No file  | `a44fe6451c18`  |
| 3473   | No file  | `a44fe6451c18`  |
| 3464   | No file  | `a44fe6451c18`  |
| 3458   | No file  | `a44fe6451c18`  |
| 3454   | No file  | `a44fe6451c18`  |
| 3444   | No file  | `a44fe6451c18`  |
| 3435   | No file  | `a44fe6451c18`  |
| 3426   | No file  | `a44fe6451c18`  |
| 3418   | No file  | `a44fe6451c18`  |
| 3412   | No file  | `a44fe6451c18`  |
| 3402   | No file  | `a44fe6451c18`  |
| 3396   | No file  | `a44fe6451c18`  |
| 3387   | No file  | `a44fe6451c18`  |
| 3381   | No file  | `a44fe6451c18`  |
| 3373   | No file  | `a44fe6451c18`  |
| 3364   | No file  | `a44fe6451c18`  |
| 3356   | No file  | `a44fe6451c18`  |
| 3349   | No file  | `a44fe6451c18`  |
| 3342   | No file  | `a44fe6451c18`  |
| 3335   | No file  | `a44fe6451c18`  |
| 3326   | No file  | `a44fe6451c18`  |
| 3321   | No file  | `a44fe6451c18`  |
| 3314   | No file  | `a44fe6451c18`  |
| 3303   | No file  | `a44fe6451c18`  |
| 3302   | No file  | `a44fe6451c18`  |
| 3293   | No file  | `a44fe6451c18`  |
| 3283   | No file  | `a44fe6451c18`  |
| 3275   | No file  | `a44fe6451c18`  |
| 3267   | No file  | `a44fe6451c18`  |
| 3258   | No file  | `a44fe6451c18`  |
| 3251   | No file  | `a44fe6451c18`  |
| 3242   | No file  | `a44fe6451c18`  |
| 3235   | No file  | `a44fe6451c18`  |
| 3229   | No file  | `a44fe6451c18`  |
| 3212   | No file  | `a44fe6451c18`  |
| 3203   | No file  | `a44fe6451c18`  |
| 3193   | No file  | `a44fe6451c18`  |
| 3186   | No file  | `a44fe6451c18`  |
| 3177   | No file  | `a44fe6451c18`  |
| 3169   | No file  | `a44fe6451c18`  |
| 3158   | No file  | `a44fe6451c18`  |
| 3151   | No file  | `a44fe6451c18`  |
| 3144   | No file  | `a44fe6451c18`  |
| 3133   | No file  | `a44fe6451c18`  |
| 3125   | No file  | `a44fe6451c18`  |
| 3118   | No file  | `a44fe6451c18`  |
| 3111   | No file  | `a44fe6451c18`  |
| 3103   | No file  | `a44fe6451c18`  |
| 3095   | No file  | `a44fe6451c18`  |
| 3086   | No file  | `a44fe6451c18`  |
| 3072   | No file  | `a44fe6451c18`  |
| 3062   | No file  | `a44fe6451c18`  |
| 3052   | No file  | `a44fe6451c18`  |
| 3045   | No file  | `a44fe6451c18`  |
| 3037   | No file  | `a44fe6451c18`  |
| 3030   | No file  | `a44fe6451c18`  |
| 3021   | No file  | `a44fe6451c18`  |
| 3012   | No file  | `a44fe6451c18`  |
| 3002   | No file  | `a44fe6451c18`  |
| 2995   | No file  | `a44fe6451c18`  |
| 2987   | No file  | `a44fe6451c18`  |
| 2978   | No file  | `a44fe6451c18`  |
| 2970   | No file  | `a44fe6451c18`  |
| 2959   | No file  | `a44fe6451c18`  |
| 2951   | No file  | `a44fe6451c18`  |
| 2942   | No file  | `a44fe6451c18`  |
| 2935   | No file  | `a44fe6451c18`  |
| 2932   | No file  | `a44fe6451c18`  |
| 2923   | No file  | `a44fe6451c18`  |
| 2919   | No file  | `a44fe6451c18`  |
| 2907   | No file  | `a44fe6451c18`  |
| 2900   | No file  | `a44fe6451c18`  |
| 2891   | No file  | `a44fe6451c18`  |
| 2882   | No file  | `a44fe6451c18`  |
| 2872   | No file  | `a44fe6451c18`  |
| 2863   | No file  | `a44fe6451c18`  |
| 2855   | No file  | `a44fe6451c18`  |
| 2849   | No file  | `a44fe6451c18`  |
| 2844   | No file  | `a44fe6451c18`  |
| 2834   | No file  | `a44fe6451c18`  |
| 2825   | No file  | `a44fe6451c18`  |
| 2819   | No file  | `a44fe6451c18`  |
| 2811   | No file  | `a44fe6451c18`  |
| 2803   | No file  | `a44fe6451c18`  |
| 2794   | No file  | `a44fe6451c18`  |
| 2783   | No file  | `a44fe6451c18`  |
| 2774   | No file  | `a44fe6451c18`  |
| 2765   | No file  | `a44fe6451c18`  |
| 2756   | No file  | `a44fe6451c18`  |
| 2750   | No file  | `a44fe6451c18`  |
| 2743   | No file  | `a44fe6451c18`  |
| 2736   | No file  | `a44fe6451c18`  |
| 2726   | No file  | `a44fe6451c18`  |
| 2717   | No file  | `a44fe6451c18`  |
| 2709   | No file  | `a44fe6451c18`  |
| 2703   | No file  | `a44fe6451c18`  |
| 2695   | No file  | `a44fe6451c18`  |
| 2684   | No file  | `a44fe6451c18`  |
| 2672   | No file  | `a44fe6451c18`  |
| 2665   | No file  | `a44fe6451c18`  |
| 2657   | No file  | `a44fe6451c18`  |
| 2649   | No file  | `a44fe6451c18`  |
| 2644   | No file  | `a44fe6451c18`  |
| 2637   | No file  | `a44fe6451c18`  |
| 2629   | No file  | `a44fe6451c18`  |
| 2619   | No file  | `a44fe6451c18`  |
| 2612   | No file  | `a44fe6451c18`  |
| 2606   | No file  | `a44fe6451c18`  |
| 2602   | No file  | `a44fe6451c18`  |
| 2601   | No file  | `a44fe6451c18`  |
| 2592   | No file  | `a44fe6451c18`  |
| 2583   | No file  | `a44fe6451c18`  |
| 2575   | No file  | `a44fe6451c18`  |
| 2567   | No file  | `a44fe6451c18`  |
| 2560   | No file  | `a44fe6451c18`  |
| 2553   | Layout 7 | `a44fe6451c18`  |
| 2545   | Layout 7 | `a44fe6451c18`  |
| 2538   | Layout 7 | `a44fe6451c18`  |
| 2529   | Layout 7 | `a44fe6451c18`  |
| 2519   | Layout 7 | `a44fe6451c18`  |
| 2513   | Layout 7 | `a44fe6451c18`  |
| 2510   | Layout 7 | `a44fe6451c18`  |
| 2507   | Layout 7 | `a44fe6451c18`  |
| 2503   | Layout 7 | `a44fe6451c18`  |
| 2498   | Layout 7 | `a44fe6451c18`  |
| 2492   | Layout 7 | `a44fe6451c18`  |
| 2487   | Layout 7 | `a44fe6451c18`  |
| 2480   | Layout 7 | `a44fe6451c18`  |
| 2474   | Layout 7 | `a44fe6451c18`  |
| 2468   | Layout 7 | `a44fe6451c18`  |
| 2460   | Layout 7 | `a44fe6451c18`  |
| 2453   | Layout 7 | `a44fe6451c18`  |
| 2444   | Layout 7 | `a44fe6451c18`  |
| 2438   | Layout 7 | `a44fe6451c18`  |
| 2434   | Layout 7 | `a44fe6451c18`  |
| 2429   | Layout 7 | `a44fe6451c18`  |
| 2421   | Layout 7 | `a44fe6451c18`  |
| 2414   | Layout 7 | `a44fe6451c18`  |
| 2407   | Layout 7 | `a44fe6451c18`  |
| 2401   | Layout 7 | `a44fe6451c18`  |
| 2397   | Layout 7 | `a44fe6451c18`  |
| 2393   | Layout 7 | `a44fe6451c18`  |
| 2384   | Layout 7 | `a44fe6451c18`  |
| 2378   | Layout 7 | `a44fe6451c18`  |
| 2372   | Layout 7 | `a44fe6451c18`  |
| 2358   | Layout 7 | `a44fe6451c18`  |
| 2352   | Layout 7 | `a44fe6451c18`  |
| 2347   | Layout 7 | `a44fe6451c18`  |
| 2343   | Layout 7 | `a44fe6451c18`  |
| 2335   | Layout 7 | `a44fe6451c18`  |
| 2327   | Layout 7 | `a44fe6451c18`  |
| 2324   | Layout 7 | `a44fe6451c18`  |
| 2319   | Layout 7 | `a44fe6451c18`  |
| 2313   | Layout 7 | `a44fe6451c18`  |
| 2308   | Layout 7 | `a44fe6451c18`  |
| 2302   | Layout 7 | `a44fe6451c18`  |
| 2295   | Layout 7 | `a44fe6451c18`  |
| 2290   | Layout 7 | `a44fe6451c18`  |
| 2284   | Layout 7 | `a44fe6451c18`  |
| 2276   | Layout 7 | `a44fe6451c18`  |
| 2269   | Layout 7 | `a44fe6451c18`  |
| 2259   | Layout 7 | `a44fe6451c18`  |
| 2250   | Layout 7 | `a44fe6451c18`  |
| 2243   | Layout 7 | `a44fe6451c18`  |
| 2235   | Layout 7 | `a44fe6451c18`  |
| 2229   | Layout 7 | `a44fe6451c18`  |
| 2224   | Layout 7 | `a44fe6451c18`  |
| 2218   | Layout 7 | `a44fe6451c18`  |
| 2215   | Layout 7 | `a44fe6451c18`  |
| 2207   | Layout 7 | `a44fe6451c18`  |
| 2203   | Layout 7 | `a44fe6451c18`  |
| 2196   | Layout 7 | `a44fe6451c18`  |
| 2192   | Layout 7 | `a44fe6451c18`  |
| 2189   | Layout 7 | `a44fe6451c18`  |
| 2183   | Layout 7 | `a44fe6451c18`  |
| 2179   | Layout 7 | `a44fe6451c18`  |
| 2171   | Layout 7 | `a44fe6451c18`  |
| 2163   | Layout 7 | `a44fe6451c18`  |
| 2156   | Layout 7 | `a44fe6451c18`  |
| 2151   | Layout 7 | `a44fe6451c18`  |
| 2147   | Layout 7 | `a44fe6451c18`  |
| 2142   | Layout 7 | `a44fe6451c18`  |
| 2138   | Layout 7 | `a44fe6451c18`  |
| 2134   | Layout 7 | `a44fe6451c18`  |
| 2130   | Layout 7 | `a44fe6451c18`  |
| 2122   | Layout 7 | `a44fe6451c18`  |
| 2107   | Layout 6 | `a44fe6451c18`  |
| 2098   | Layout 6 | `a44fe6451c18`  |
| 2089   | Layout 6 | `a44fe6451c18`  |
| 2081   | Layout 6 | `a44fe6451c18`  |
| 2073   | Layout 6 | `a44fe6451c18`  |
| 2067   | Layout 6 | `a44fe6451c18`  |
| 2063   | Layout 6 | `a44fe6451c18`  |
| 2059   | Layout 6 | `a44fe6451c18`  |
| 2052   | Layout 6 | `a44fe6451c18`  |
| 2044   | Layout 6 | `a44fe6451c18`  |
| 2039   | Layout 6 | `a44fe6451c18`  |
| 2032   | Layout 6 | `a44fe6451c18`  |
| 2025   | Layout 6 | `a44fe6451c18`  |
| 2011   | Layout 6 | `a44fe6451c18`  |
| 2005   | Layout 6 | `a44fe6451c18`  |
| 2000   | Layout 6 | `a44fe6451c18`  |
| 1996   | Layout 6 | `a44fe6451c18`  |
| 1991   | Layout 6 | `a44fe6451c18`  |
| 1985   | Layout 6 | `a44fe6451c18`  |
| 1980   | Layout 6 | `a44fe6451c18`  |
| 1969   | Layout 6 | `a44fe6451c18`  |
| 1964   | Layout 6 | `a44fe6451c18`  |
| 1958   | Layout 6 | `a44fe6451c18`  |
| 1950   | Layout 6 | `a44fe6451c18`  |
| 1945   | Layout 6 | `a44fe6451c18`  |
| 1937   | Layout 6 | `a44fe6451c18`  |
| 1933   | Layout 6 | `a44fe6451c18`  |
| 1927   | Layout 6 | `a44fe6451c18`  |
| 1921   | Layout 6 | `a44fe6451c18`  |
| 1914   | Layout 6 | `a44fe6451c18`  |
| 1908   | Layout 6 | `a44fe6451c18`  |
| 1897   | Layout 6 | `a44fe6451c18`  |
| 1892   | Layout 6 | `a44fe6451c18`  |
| 1886   | Layout 6 | `a44fe6451c18`  |
| 1881   | Layout 6 | `a44fe6451c18`  |
| 1871   | Layout 6 | `a44fe6451c18`  |
| 1866   | Layout 6 | `a44fe6451c18`  |
| 1862   | Layout 6 | `a44fe6451c18`  |
| 1854   | Layout 6 | `a44fe6451c18`  |
| 1846   | Layout 6 | `a44fe6451c18`  |
| 1838   | Layout 6 | `a44fe6451c18`  |
| 1832   | Layout 6 | `a44fe6451c18`  |
| 1826   | Layout 6 | `a44fe6451c18`  |
| 1822   | Layout 6 | `a44fe6451c18`  |
| 1818   | Layout 6 | `a44fe6451c18`  |
| 1804   | Layout 6 | `a44fe6451c18`  |
| 1794   | Layout 6 | `a44fe6451c18`  |
| 1790   | Layout 6 | `a44fe6451c18`  |
| 1784   | Layout 6 | `a44fe6451c18`  |
| 1774   | Layout 6 | `a44fe6451c18`  |
| 1771   | Layout 6 | `a44fe6451c18`  |
| 1762   | Layout 6 | `a44fe6451c18`  |
| 1759   | Layout 6 | `a44fe6451c18`  |
| 1754   | Layout 6 | `a44fe6451c18`  |
| 1749   | Layout 6 | `a44fe6451c18`  |
| 1743   | Layout 6 | `a44fe6451c18`  |
| 1737   | Layout 5 | `a44fe6451c18`  |
| 1731   | Layout 5 | `a44fe6451c18`  |
| 1725   | Layout 5 | `a44fe6451c18`  |
| 1717   | Layout 5 | `a44fe6451c18`  |
| 1710   | Layout 5 | `a44fe6451c18`  |
| 1704   | Layout 5 | `a44fe6451c18`  |
| 1698   | Layout 5 | `a44fe6451c18`  |
| 1690   | Layout 5 | `a44fe6451c18`  |
| 1685   | Layout 4 | `a44fe6451c18`  |
| 1680   | Layout 4 | `a44fe6451c18`  |
| 1674   | Layout 4 | `a44fe6451c18`  |
| 1668   | Layout 4 | `a44fe6451c18`  |
| 1659   | Layout 4 | `a44fe6451c18`  |
| 1649   | Layout 3 | `a44fe6451c18`  |
| 1642   | Layout 3 | `a44fe6451c18`  |
| 1636   | Layout 3 | `a44fe6451c18`  |
| 1628   | Layout 3 | `a44fe6451c18`  |
| 1622   | Layout 3 | `a44fe6451c18`  |
| 1614   | Layout 3 | `a44fe6451c18`  |
| 1608   | Layout 3 | `a44fe6451c18`  |
| 1602   | Layout 3 | `a44fe6451c18`  |
| 1598   | Layout 3 | `a44fe6451c18`  |
| 1594   | Layout 3 | `a44fe6451c18`  |
| 1590   | Layout 2 | `a44fe6451c18`  |
| 1587   | Layout 2 | `a44fe6451c18`  |
| 1584   | Layout 2 | `a44fe6451c18`  |
| 1579   | Layout 2 | `a44fe6451c18`  |
| 1572   | Layout 2 | `a44fe6451c18`  |
| 1565   | Layout 2 | `a44fe6451c18`  |
| 1559   | Layout 2 | `a44fe6451c18`  |
| 1554   | Layout 2 | `a44fe6451c18`  |
| 1547   | Layout 2 | `a44fe6451c18`  |
| 1537   | Layout 2 | `a44fe6451c18`  |
| 1529   | Layout 2 | `a44fe6451c18`  |
| 1524   | Layout 2 | `a44fe6451c18`  |
| 1519   | Layout 2 | `a44fe6451c18`  |
| 1509   | Layout 2 | `a44fe6451c18`  |
| 1506   | Layout 2 | `a44fe6451c18`  |
| 1504   | Layout 2 | `a44fe6451c18`  |
| 1500   | Layout 2 | `a44fe6451c18`  |
| 1493   | Layout 2 | `a44fe6451c18`  |
| 1489   | Layout 2 | `a44fe6451c18`  |
| 1485   | Layout 2 | `a44fe6451c18`  |
| 1481   | Layout 2 | `a44fe6451c18`  |
| 1474   | Layout 2 | `a44fe6451c18`  |
| 1466   | Layout 2 | `a44fe6451c18`  |
| 1462   | Layout 2 | `a44fe6451c18`  |
| 1459   | Layout 2 | `a44fe6451c18`  |
| 1453   | Layout 2 | `a44fe6451c18`  |
| 1450   | Layout 2 | `a44fe6451c18`  |
| 1445   | Layout 2 | `a44fe6451c18`  |
| 1439   | Layout 2 | `a44fe6451c18`  |
| 1433   | Layout 2 | `a44fe6451c18`  |
| 1430   | Layout 2 | `a44fe6451c18`  |
| 1426   | Layout 2 | `a44fe6451c18`  |
| 1421   | Layout 2 | `a44fe6451c18`  |
| 1417   | Layout 2 | `a44fe6451c18`  |
| 1416   | Layout 2 | `a44fe6451c18`  |
| 1409   | Layout 2 | `a44fe6451c18`  |
| 1405   | Layout 2 | `a44fe6451c18`  |
| 1401   | Layout 2 | `a44fe6451c18`  |
| 1396   | Layout 2 | `a44fe6451c18`  |
| 1391   | Layout 2 | `a44fe6451c18`  |
| 1390   | Layout 2 | `a44fe6451c18`  |
| 1386   | Layout 2 | `a44fe6451c18`  |
| 1381   | Layout 2 | `a44fe6451c18`  |
| 1379   | Layout 2 | `a44fe6451c18`  |
| 1372   | Layout 2 | `a44fe6451c18`  |
| 1366   | Layout 2 | `a44fe6451c18`  |
| 1364   | Layout 2 | `a44fe6451c18`  |
| 1363   | Layout 2 | `a44fe6451c18`  |
| 1360   | Layout 2 | `a44fe6451c18`  |
| 1358   | Layout 2 | `a44fe6451c18`  |
| 1355   | Layout 2 | `a44fe6451c18`  |
| 1351   | Layout 2 | `a44fe6451c18`  |
| 1348   | Layout 2 | `a44fe6451c18`  |
| 1346   | Layout 2 | `a44fe6451c18`  |
| 1341   | Layout 2 | `a44fe6451c18`  |
| 1340   | Layout 2 | `a44fe6451c18`  |
| 1338   | Layout 2 | `a44fe6451c18`  |
| 1335   | Layout 2 | `a44fe6451c18`  |
| 1333   | Layout 2 | `a44fe6451c18`  |
| 1329   | Layout 2 | `a44fe6451c18`  |
| 1327   | Layout 2 | `a44fe6451c18`  |
| 1324   | Layout 2 | `a44fe6451c18`  |
| 1321   | Layout 2 | `a44fe6451c18`  |
| 1319   | Layout 2 | `a44fe6451c18`  |
| 1318   | Layout 2 | `a44fe6451c18`  |
| 1316   | Layout 2 | `a44fe6451c18`  |
| 1313   | Layout 2 | `a44fe6451c18`  |
| 1311   | Layout 2 | `a44fe6451c18`  |
| 1309   | Layout 2 | `a44fe6451c18`  |
| 1304   | Layout 2 | `a44fe6451c18`  |
| 1292   | Layout 2 | `a44fe6451c18`  |
| 1286   | Layout 2 | `a44fe6451c18`  |
| 1280   | Layout 2 | `a44fe6451c18`  |
| 1276   | Layout 2 | `a44fe6451c18`  |
| 1267   | Layout 2 | `a44fe6451c18`  |
| 1261   | Layout 2 | `a44fe6451c18`  |
| 1256   | Layout 2 | `a44fe6451c18`  |
| 1250   | Layout 2 | `a44fe6451c18`  |
| 1246   | Layout 2 | `a44fe6451c18`  |
| 1239   | Layout 2 | `a44fe6451c18`  |
| 1230   | Layout 2 | `a44fe6451c18`  |
| 1226   | Layout 2 | `a44fe6451c18`  |
| 1220   | Layout 2 | `a44fe6451c18`  |
| 1217   | Layout 2 | `a44fe6451c18`  |
| 1211   | Layout 2 | `a44fe6451c18`  |
| 1210   | Layout 2 | `a44fe6451c18`  |
| 1208   | Layout 2 | `a44fe6451c18`  |
| 1203   | Layout 2 | `a44fe6451c18`  |
| 1197   | Layout 2 | `a44fe6451c18`  |
| 1194   | Layout 2 | `a44fe6451c18`  |
| 1192   | Layout 2 | `a44fe6451c18`  |
| 1187   | Layout 2 | `a44fe6451c18`  |
| 1183   | Layout 2 | `a44fe6451c18`  |
| 1177   | Layout 2 | `a44fe6451c18`  |
| 1173   | Layout 2 | `a44fe6451c18`  |
| 1167   | Layout 2 | `a44fe6451c18`  |
| 1164   | Layout 2 | `a44fe6451c18`  |
| 1156   | Layout 2 | `a44fe6451c18`  |
| 1149   | Layout 2 | `a44fe6451c18`  |
| 1144   | Layout 2 | `a44fe6451c18`  |
| 1137   | Layout 2 | `a44fe6451c18`  |
| 1132   | Layout 2 | `a44fe6451c18`  |
| 1127   | Layout 2 | `a44fe6451c18`  |
| 1122   | Layout 2 | `a44fe6451c18`  |
| 1118   | Layout 2 | `a44fe6451c18`  |
| 1114   | Layout 2 | `a44fe6451c18`  |
| 1109   | Layout 2 | `a44fe6451c18`  |
| 1102   | Layout 2 | `a44fe6451c18`  |
| 1096   | Layout 2 | `a44fe6451c18`  |
| 1088   | Layout 2 | `a44fe6451c18`  |
| 1081   | Layout 2 | `a44fe6451c18`  |
| 1076   | Layout 2 | `a44fe6451c18`  |
| 1069   | Layout 2 | `a44fe6451c18`  |
| 1064   | Layout 2 | `a44fe6451c18`  |
| 1058   | Layout 2 | `a44fe6451c18`  |
| 1051   | Layout 2 | `a44fe6451c18`  |
| 1044   | Layout 2 | `a44fe6451c18`  |
| 1036   | Layout 2 | `a44fe6451c18`  |
| 1026   | Layout 2 | `a44fe6451c18`  |
| 1016   | Layout 2 | `a44fe6451c18`  |
| 1009   | Layout 2 | `a44fe6451c18`  |
| 1005   | Layout 2 | `a44fe6451c18`  |
| 1000   | Layout 2 | `a44fe6451c18`  |
| 998    | Layout 2 | `a44fe6451c18`  |
| 990    | Layout 2 | `a44fe6451c18`  |
| 979    | Layout 2 | `a44fe6451c18`  |
| 972    | Layout 2 | `a44fe6451c18`  |
| 963    | Layout 2 | `a44fe6451c18`  |
| 955    | Layout 2 | `a44fe6451c18`  |
| 946    | Layout 2 | `a44fe6451c18`  |
| 938    | Layout 2 | `a44fe6451c18`  |
| 927    | Layout 2 | `a44fe6451c18`  |
| 911    | Layout 2 | `a44fe6451c18`  |
| 904    | Layout 2 | `a44fe6451c18`  |
| 899    | Layout 2 | `a44fe6451c18`  |
| 894    | Layout 2 | `a44fe6451c18`  |
| 885    | Layout 2 | `a44fe6451c18`  |
| 879    | Layout 1 | `a44fe6451c18`  |
| 872    | Layout 1 | `a44fe6451c18`  |
| 864    | No file  | `a44fe6451c18`  |
| 855    | No file  | `a44fe6451c18`  |
| 853    | No file  | `a44fe6451c18`  |
| 845    | No file  | `a44fe6451c18`  |
| 837    | No file  | `a44fe6451c18`  |
| 829    | No file  | `a44fe6451c18`  |
| 822    | No file  | `a44fe6451c18`  |
| 814    | No file  | `a44fe6451c18`  |
| 805    | No file  | `a44fe6451c18`  |
| 794    | No file  | `a44fe6451c18`  |
| 787    | No file  | `a44fe6451c18`  |
| 780    | No file  | `a44fe6451c18`  |
| 771    | No file  | `a44fe6451c18`  |
| 760    | No file  | `a44fe6451c18`  |
| 748    | No file  | `a44fe6451c18`  |
| 741    | No file  | `a44fe6451c18`  |
| 736    | No file  | `a44fe6451c18`  |
| 731    | No file  | `a44fe6451c18`  |
| 723    | No file  | `a44fe6451c18`  |
| 711    | No file  | `a44fe6451c18`  |
| 707    | No file  | `a44fe6451c18`  |
| 697    | No file  | `a44fe6451c18`  |
| 689    | No file  | `a44fe6451c18`  |
| 683    | No file  | `a44fe6451c18`  |
| 678    | No file  | `a44fe6451c18`  |
| 670    | No file  | `a44fe6451c18`  |
| 661    | No file  | `a44fe6451c18`  |
| 656    | No file  | `a44fe6451c18`  |
| 652    | No file  | `a44fe6451c18`  |
| 643    | No file  | `a44fe6451c18`  |
| 637    | No file  | `a44fe6451c18`  |
| 630    | No file  | `a44fe6451c18`  |
| 627    | No file  | `a44fe6451c18`  |
| 621    | No file  | `a44fe6451c18`  |
| 617    | No file  | `a44fe6451c18`  |
| 615    | No file  | `a44fe6451c18`  |
| 606    | No file  | `a44fe6451c18`  |
| 599    | No file  | `a44fe6451c18`  |
| 592    | No file  | `a44fe6451c18`  |
| 586    | No file  | `a44fe6451c18`  |
| 577    | No file  | `a44fe6451c18`  |
| 569    | No file  | `a44fe6451c18`  |
| 561    | No file  | `a44fe6451c18`  |
| 554    | No file  | `a44fe6451c18`  |
| 542    | No file  | `a44fe6451c18`  |
| 532    | No file  | `a44fe6451c18`  |
| 531    | No file  | `a44fe6451c18`  |
| 526    | No file  | `a44fe6451c18`  |
| 521    | No file  | `a44fe6451c18`  |
| 517    | No file  | `a44fe6451c18`  |
| 510    | No file  | `a44fe6451c18`  |
| 508    | No file  | `a44fe6451c18`  |
| 504    | No file  | `a44fe6451c18`  |
| 497    | No file  | `a44fe6451c18`  |
| 491    | No file  | `a44fe6451c18`  |
| 485    | No file  | `a44fe6451c18`  |
| 478    | No file  | `a44fe6451c18`  |
| 472    | No file  | `a44fe6451c18`  |
| 466    | No file  | `a44fe6451c18`  |
| 457    | No file  | `a44fe6451c18`  |
| 452    | No file  | `a44fe6451c18`  |
| 449    | No file  | `a44fe6451c18`  |
| 435    | No file  | `a44fe6451c18`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                   |
| --------------------- | -------- | ---------------------- |
| `languagedata_en.loc` | Optional | Item names, LOC type 0 |

All multi-byte values are little-endian.

## Layout 7

Nothing in the file says which blocks it holds. A block is there when the
string table has not started where the one before it ends, so each number of
blocks is its own layout.

### File Layout

| Offset              | Type           | Field        | Notes                                   |
| ------------------- | -------------- | ------------ | --------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                            |
| `+0x04`             | u32            | count        | Number of upgrades, `6` on every client |
| `+0x08`             | Upgrade[count] | upgrades     | See Upgrade                             |
| `upgrades+0x00`     | Grid Block     | grid_block   | See Grid Block                          |
| `grid_block+0x00`   | Tier Block     | tier_block   | See Tier Block                          |
| `tier_block+0x00`   | String Table   | string_table | See String Table                        |
| `string_table+0x00` | u32            | table_start  | Offset of the string table              |
| `string_table+0x04` | u32            | zero         | Always `0`                              |

### Upgrade (62 bytes)

| Offset  | Type   | Field                | Notes                                                        |
| ------- | ------ | -------------------- | ------------------------------------------------------------ |
| `+0x00` | u8     | siege_upgrade_target | `0` player, `1` elephant, `2` cannon                         |
| `+0x01` | u8     | siege_upgrade_type   | `0` attack, `1` defense                                      |
| `+0x02` | u32[3] | upgrade_rates        | One per step, the stats it adds to a base of 50%: `200000` (20%) on every client |
| `+0x0E` | i64[3] | require_resources    | One per step, `100` on every client                          |
| `+0x26` | i64[3] | require_times        | One per step in seconds, `300` on every client               |

### Grid Block (variable: 70 bytes + tier grids)

| Offset            | Type                       | Field           | Notes                                                             |
| ----------------- | -------------------------- | --------------- | ----------------------------------------------------------------- |
| `+0x00`           | u32                        | medal_item_id   | The medal item: `15692` Resplendent Medal of Honor, `44388` on client 885 |
| `+0x04`           | u16                        | tier_grid_count | Number of tiers, `4` on every client                              |
| `+0x06`           | Tier Grid[tier_grid_count] | tier_grids      | See Tier Grid, the same bytes every time                          |
| `tier_grids+0x00` | Major Rewards              | major_rewards   | See Major Rewards                                                 |

### Tier Grid (48 bytes)

One Tier Grid holds the values of all four tiers. The file repeats it once
per tier, and the repeats hold nothing new.

| Offset  | Type   | Field                | Notes                                                        |
| ------- | ------ | -------------------- | ------------------------------------------------------------ |
| `+0x00` | u16[4] | win_medal_counts     | Medals per tier for a victory: `12, 16, 20, 24`              |
| `+0x08` | u16[4] | lose_medal_counts    | For a defeat: `1, 1, 1, 1` on client 1784, `12, 16, 20, 24` on 2553 |
| `+0x10` | u16[4] | release_medal_counts | For a liberation: `4, 6, 8, 10` on client 1784, `12, 16, 20, 24` on 2553 |
| `+0x18` | u16[4] | plus_medal_counts    | `5, 5, 5, 5`                                                 |
| `+0x20` | u32[4] | plus_item_ids        | `44392, 44392, 44391, 44391` (Battlefield Honor, Battlefield Glory) |

### Major Rewards (64 bytes)

The Conquest War rewards.

| Offset  | Type             | Field                     | Notes                                            |
| ------- | ---------------- | ------------------------- | ------------------------------------------------ |
| `+0x00` | u16              | win_medal_count           | Medals for a victory                             |
| `+0x02` | u16              | lose_medal_count          | For a defeat                                     |
| `+0x04` | u16              | release_medal_count       | For a liberation                                 |
| `+0x06` | u16              | plus_medal_count          | Medals of `plus_medal_item_id`                   |
| `+0x08` | u32              | plus_item_id              | `44391` Battlefield Glory                        |
| `+0x0C` | u32              | win_medal_item_id         | Glorious Victor Reward, `45964` on client 1784   |
| `+0x10` | u32              | lose_medal_item_id        | Fighting Spirit Reward, `45971`                  |
| `+0x14` | u32              | release_medal_item_id     | Burning Inspiration Reward, `45970`              |
| `+0x18` | u32              | plus_medal_item_id        | The same as the block's `medal_item_id`          |
| `+0x1C` | Release Medal[5] | release_medals            | Score 2nd to 6th, see Release Medal              |
| `+0x3A` | u32              | release_win_medal_item_id | Score 1st: Burning Spirit Victor Reward, `59796` |
| `+0x3E` | u16              | release_win_medal_count   | `1`                                              |

### Release Medal (6 bytes)

| Offset  | Type | Field   | Notes                                                    |
| ------- | ---- | ------- | -------------------------------------------------------- |
| `+0x00` | u16  | count   | `1`                                                      |
| `+0x02` | u32  | item_id | `45965` to `45969`, Burning Spirit Reward (V) to (I)     |

### Tier Block (variable: 70 bytes + tiers)

| Offset       | Type             | Field         | Notes                                |
| ------------ | ---------------- | ------------- | ------------------------------------ |
| `+0x00`      | u32              | medal_item_id | `15692`                              |
| `+0x04`      | u16              | tier_count    | Number of `tiers`, `4`               |
| `+0x06`      | Tier[tier_count] | tiers         | See Tier                             |
| `tiers+0x00` | Major Rewards    | major_rewards | See Major Rewards, items `65308` to `65316` |

### Tier (24 bytes)

| Offset  | Type | Field                  | Notes                                             |
| ------- | ---- | ---------------------- | ------------------------------------------------- |
| `+0x00` | u16  | win_reward_count       | `1`                                               |
| `+0x02` | u16  | lose_reward_count      | `1`                                               |
| `+0x04` | u16  | release_reward_count   | `1`                                               |
| `+0x06` | u16  | plus_medal_count       | Medals of `medal_item_id`, `5`                    |
| `+0x08` | u32  | win_reward_item_id     | `65306`, `65304`, `65302` and `65300` by tier     |
| `+0x0C` | u32  | lose_reward_item_id    | `65307`, `65305`, `65303` and `65301` by tier     |
| `+0x10` | u32  | release_reward_item_id | The same item as `lose_reward_item_id`            |
| `+0x14` | u32  | plus_item_id           | `44392, 44392, 44391, 44391` by tier              |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes               |
| ------- | ------------------ | ------------ | ------------------- |
| `+0x00` | u32                | string_count | Number of strings   |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Layout 6

The file ends after the Grid Block. Only the File Layout differs from Layout
7.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | count        |       |
| `+0x08`             | Upgrade[count] | upgrades     |       |
| `upgrades+0x00`     | Grid Block     | grid_block   |       |
| `grid_block+0x00`   | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  |       |
| `string_table+0x04` | u32            | zero         |       |

## Layout 5

The Major Rewards end at `release_medals`.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | count        |       |
| `+0x08`             | Upgrade[count] | upgrades     |       |
| `upgrades+0x00`     | Grid Block     | grid_block   |       |
| `grid_block+0x00`   | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  |       |
| `string_table+0x04` | u32            | zero         |       |

### Grid Block (variable: 64 bytes + tier grids)

| Offset            | Type                       | Field           | Notes |
| ----------------- | -------------------------- | --------------- | ----- |
| `+0x00`           | u32                        | medal_item_id   |       |
| `+0x04`           | u16                        | tier_grid_count |       |
| `+0x06`           | Tier Grid[tier_grid_count] | tier_grids      |       |
| `tier_grids+0x00` | Major Rewards              | major_rewards   |       |

### Major Rewards (58 bytes)

| Offset  | Type             | Field                 | Notes |
| ------- | ---------------- | --------------------- | ----- |
| `+0x00` | u16              | win_medal_count       |       |
| `+0x02` | u16              | lose_medal_count      |       |
| `+0x04` | u16              | release_medal_count   |       |
| `+0x06` | u16              | plus_medal_count      |       |
| `+0x08` | u32              | plus_item_id          |       |
| `+0x0C` | u32              | win_medal_item_id     |       |
| `+0x10` | u32              | lose_medal_item_id    |       |
| `+0x14` | u32              | release_medal_item_id |       |
| `+0x18` | u32              | plus_medal_item_id    |       |
| `+0x1C` | Release Medal[5] | release_medals        |       |

## Layout 4

The Major Rewards end at `plus_medal_item_id`. The items are `45180` to
`45182` here, not the reward boxes of the later clients.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | count        |       |
| `+0x08`             | Upgrade[count] | upgrades     |       |
| `upgrades+0x00`     | Grid Block     | grid_block   |       |
| `grid_block+0x00`   | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  |       |
| `string_table+0x04` | u32            | zero         |       |

### Grid Block (variable: 34 bytes + tier grids)

| Offset            | Type                       | Field           | Notes |
| ----------------- | -------------------------- | --------------- | ----- |
| `+0x00`           | u32                        | medal_item_id   |       |
| `+0x04`           | u16                        | tier_grid_count |       |
| `+0x06`           | Tier Grid[tier_grid_count] | tier_grids      |       |
| `tier_grids+0x00` | Major Rewards              | major_rewards   |       |

### Major Rewards (28 bytes)

| Offset  | Type | Field                 | Notes |
| ------- | ---- | --------------------- | ----- |
| `+0x00` | u16  | win_medal_count       |       |
| `+0x02` | u16  | lose_medal_count      |       |
| `+0x04` | u16  | release_medal_count   |       |
| `+0x06` | u16  | plus_medal_count      |       |
| `+0x08` | u32  | plus_item_id          |       |
| `+0x0C` | u32  | win_medal_item_id     |       |
| `+0x10` | u32  | lose_medal_item_id    |       |
| `+0x14` | u32  | release_medal_item_id |       |
| `+0x18` | u32  | plus_medal_item_id    |       |

## Layout 3

The Major Rewards end at `plus_item_id`. The victory and liberation counts
are `84` and `36` here and `1` in every later layout, which gives a reward
box in place of the medals.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | count        |       |
| `+0x08`             | Upgrade[count] | upgrades     |       |
| `upgrades+0x00`     | Grid Block     | grid_block   |       |
| `grid_block+0x00`   | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  |       |
| `string_table+0x04` | u32            | zero         |       |

### Grid Block (variable: 18 bytes + tier grids)

| Offset            | Type                       | Field           | Notes |
| ----------------- | -------------------------- | --------------- | ----- |
| `+0x00`           | u32                        | medal_item_id   |       |
| `+0x04`           | u16                        | tier_grid_count |       |
| `+0x06`           | Tier Grid[tier_grid_count] | tier_grids      |       |
| `tier_grids+0x00` | Major Rewards              | major_rewards   |       |

### Major Rewards (12 bytes)

| Offset  | Type | Field               | Notes |
| ------- | ---- | ------------------- | ----- |
| `+0x00` | u16  | win_medal_count     |       |
| `+0x02` | u16  | lose_medal_count    |       |
| `+0x04` | u16  | release_medal_count |       |
| `+0x06` | u16  | plus_medal_count    |       |
| `+0x08` | u32  | plus_item_id        |       |

## Layout 2

The Grid Block has no Major Rewards.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | count        |       |
| `+0x08`             | Upgrade[count] | upgrades     |       |
| `upgrades+0x00`     | Grid Block     | grid_block   |       |
| `grid_block+0x00`   | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  |       |
| `string_table+0x04` | u32            | zero         |       |

### Grid Block (variable: 6 bytes + tier grids)

| Offset            | Type                       | Field           | Notes |
| ----------------- | -------------------------- | --------------- | ----- |
| `+0x00`           | u32                        | medal_item_id   |       |
| `+0x04`           | u16                        | tier_grid_count |       |
| `+0x06`           | Tier Grid[tier_grid_count] | tier_grids      |       |

## Layout 1

The file holds only the upgrades.

### File Layout

| Offset              | Type           | Field        | Notes |
| ------------------- | -------------- | ------------ | ----- |
| `+0x00`             | char[4]        | magic        |       |
| `+0x04`             | u32            | count        |       |
| `+0x08`             | Upgrade[count] | upgrades     |       |
| `upgrades+0x00`     | String Table   | string_table |       |
| `string_table+0x00` | u32            | table_start  |       |
| `string_table+0x04` | u32            | zero         |       |

## Field Names

The names come from three sheets of the version 1784 server datasheets.

| Sheet          | Part          | Check                                                                                                                                                     |
| -------------- | ------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `SiegeUpgrade` | Upgrade       | `SiegeUpgradeTarget`, `SiegeUpgradeType`, `UpgradeRate_N`, `RequireResources_N` and `RequireTime_N`. All six rows equal the client 1784 file, in another order |
| `MedalTable`   | Grid Block    | `MedalItemKey`, `WinMedal_N`, `LoseMedal_N`, `ReleaseMedal_N`, `PlusMedal_N`, `PlusItem_N` and the `_Major` columns. Every value equals the client 1784 file |
| `SiegeReward`  | Tier Block    | The counts, the plus items and the medal equal the client 2553 file. The reward items differ, the sheet is older                                          |

The developer comments of `SiegeUpgrade` name the targets and types and give
the units: one upgrade of `200000` brings an object from 50% to 70% of its
normal stats.

The game code of client 1784 writes all five arrays of a Tier Grid inside its
loop over the tiers, which is why the grid repeats.

## Notes

- The handler (`_bss/siegeupgradedata/`) shows one row per upgrade step, then
  one per reward slot with the columns of `siegerewarddata.bss`. It shows the
  Tier Grid once.
