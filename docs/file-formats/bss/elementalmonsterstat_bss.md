# `elementalmonsterstat.bss` Format

## Purpose

The monsters of the Black Shrine (검은 사당) boss blitz in the Land of the
Morning Light: one variable-length row per character, the boss of each
group and difficulty and the monsters of its fight. A row holds the boss
group and difficulty, the aura the monster is weak to, its aura offence and
defence, the minimum AP of the higher Calamities, what unlocks the
difficulty, the reward preview of the window and the world position the
window navigates to. The Black Shrine window reads a row through
`ToClient_getElementalMonsterInfo(group, level)` and
`ToClient_getElementalMonsterInfoByCharacterKey(characterKey)`.

On client 3474 the 1,000 rows hold 108 bosses in 17 groups: groups `0` to
`9` are Black Shrine: Donghae (Solo) with ten Calamities each (seven for
groups `3` and `9`), groups `10` to `16` Black Shrine: Hwanghae (Party)
with a Normal and a Hard difficulty each.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes  | Records                  | Row bytes               |
| ------ | -------------- | -------------------------- | ------ | ------------------------ | ----------------------- |
| 4      | 3561 and later | `elementalmonsterstat.bss` | 11,919 | 104 Reward Item, 201 Row | 51 to 67, 59 on average |
| 3      | 3473 to 3537   | `elementalmonsterstat.bss` | 10,311 | 104 Reward Item, 201 Row | 43 to 59, 51 on average |
| 2      | 2726 to 3464   | `elementalmonsterstat.bss` | 43,436 | 1,000 Row                | 43 to 47, 43 on average |
| 1      | 2224 to 2606   | `elementalmonsterstat.bss` | 38,138 | 993 Row                  | 38 to 42, 38 on average |

| Layout | File                       | Known             | Unknown      |
| ------ | -------------------------- | ----------------- | ------------ |
| 4      | `elementalmonsterstat.bss` | 11,517 B (96.6%)  | 402 B (3.4%) |
| 3      | `elementalmonsterstat.bss` | 10,311 B (100.0%) | 0 B (0.0%)   |
| 2      | `elementalmonsterstat.bss` | 43,436 B (100.0%) | 0 B (0.0%)   |
| 1      | `elementalmonsterstat.bss` | 38,138 B (100.0%) | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 4             | `c216e536e20a`  |
| 3537   | Layout 3             | `c216e536e20a`  |
| 3483   | Layout 3             | `9ccfbcba01de`  |
| 3482   | Layout 3             | `c216e536e20a`  |
| 3474   | Layout 3             | `c216e536e20a`  |
| 3473   | Layout 3             | `c216e536e20a`  |
| 3464   | Layout 2             | `c216e536e20a`  |
| 3458   | Layout 2             | `c216e536e20a`  |
| 3454   | Layout 2             | `c216e536e20a`  |
| 3444   | Layout 2             | `c216e536e20a`  |
| 3435   | Layout 2             | `c216e536e20a`  |
| 3426   | Layout 2             | `c216e536e20a`  |
| 3418   | Layout 2             | `c216e536e20a`  |
| 3412   | Layout 2             | `c216e536e20a`  |
| 3402   | Layout 2             | `c216e536e20a`  |
| 3396   | Layout 2             | `c216e536e20a`  |
| 3387   | Layout 2             | `c216e536e20a`  |
| 3381   | Layout 2             | `c216e536e20a`  |
| 3373   | Layout 2             | `c216e536e20a`  |
| 3364   | Layout 2             | `c216e536e20a`  |
| 3356   | Layout 2             | `c216e536e20a`  |
| 3349   | Layout 2             | `c216e536e20a`  |
| 3342   | Layout 2             | `c216e536e20a`  |
| 3335   | Layout 2             | `c216e536e20a`  |
| 3326   | Layout 2             | `c216e536e20a`  |
| 3321   | Layout 2             | `c216e536e20a`  |
| 3314   | Layout 2             | `c216e536e20a`  |
| 3303   | Layout 2             | `c216e536e20a`  |
| 3302   | Layout 2             | `c216e536e20a`  |
| 3293   | Layout 2             | `c216e536e20a`  |
| 3283   | Layout 2             | `c216e536e20a`  |
| 3275   | Layout 2             | `c216e536e20a`  |
| 3267   | Layout 2             | `c216e536e20a`  |
| 3258   | Layout 2             | `c216e536e20a`  |
| 3251   | Layout 2             | `c216e536e20a`  |
| 3242   | Layout 2             | `c216e536e20a`  |
| 3235   | Layout 2             | `c216e536e20a`  |
| 3229   | Layout 2             | `c216e536e20a`  |
| 3212   | Layout 2             | `c216e536e20a`  |
| 3203   | Layout 2             | `c216e536e20a`  |
| 3193   | Layout 2             | `c216e536e20a`  |
| 3186   | Layout 2             | `c216e536e20a`  |
| 3177   | Layout 2             | `c216e536e20a`  |
| 3169   | Layout 2             | `c216e536e20a`  |
| 3158   | Layout 2             | `c216e536e20a`  |
| 3151   | Layout 2             | `c216e536e20a`  |
| 3144   | Layout 2             | `c216e536e20a`  |
| 3133   | Layout 2             | `c216e536e20a`  |
| 3125   | Layout 2             | `c216e536e20a`  |
| 3118   | Layout 2             | `c216e536e20a`  |
| 3111   | Layout 2             | `c216e536e20a`  |
| 3103   | Layout 2             | `c216e536e20a`  |
| 3095   | Layout 2             | `c216e536e20a`  |
| 3086   | Layout 2             | `c216e536e20a`  |
| 3072   | Layout 2             | `c216e536e20a`  |
| 3062   | Layout 2             | `c216e536e20a`  |
| 3052   | Layout 2             | `c216e536e20a`  |
| 3045   | Layout 2             | `c216e536e20a`  |
| 3037   | Layout 2             | `c216e536e20a`  |
| 3030   | Layout 2             | `c216e536e20a`  |
| 3021   | Layout 2             | `c216e536e20a`  |
| 3012   | Layout 2             | `c216e536e20a`  |
| 3002   | Layout 2             | `c216e536e20a`  |
| 2995   | Layout 2             | `c216e536e20a`  |
| 2987   | Layout 2             | `c216e536e20a`  |
| 2978   | Layout 2             | `c216e536e20a`  |
| 2970   | Layout 2             | `c216e536e20a`  |
| 2959   | Layout 2             | `c216e536e20a`  |
| 2951   | Layout 2             | `c216e536e20a`  |
| 2942   | Layout 2             | `c216e536e20a`  |
| 2935   | Layout 2             | `c216e536e20a`  |
| 2932   | Layout 2             | `c216e536e20a`  |
| 2923   | Layout 2             | `c216e536e20a`  |
| 2919   | Layout 2             | `c216e536e20a`  |
| 2907   | Layout 2             | `c216e536e20a`  |
| 2900   | Layout 2             | `c216e536e20a`  |
| 2891   | Layout 2             | `c216e536e20a`  |
| 2882   | Layout 2             | `c216e536e20a`  |
| 2872   | Layout 2             | `c216e536e20a`  |
| 2863   | Layout 2             | `c216e536e20a`  |
| 2855   | Layout 2             | `c216e536e20a`  |
| 2849   | Layout 2             | `c216e536e20a`  |
| 2844   | Layout 2             | `c216e536e20a`  |
| 2834   | Layout 2             | `c216e536e20a`  |
| 2825   | Layout 2             | `c216e536e20a`  |
| 2819   | Layout 2             | `c216e536e20a`  |
| 2811   | Layout 2             | `c216e536e20a`  |
| 2803   | Layout 2             | `c216e536e20a`  |
| 2794   | Layout 2             | `c216e536e20a`  |
| 2783   | Layout 2             | `c216e536e20a`  |
| 2774   | Layout 2             | `c216e536e20a`  |
| 2765   | Layout 2             | `c216e536e20a`  |
| 2756   | Layout 2             | `c216e536e20a`  |
| 2750   | Layout 2             | `c216e536e20a`  |
| 2743   | Layout 2             | `c216e536e20a`  |
| 2736   | Layout 2             | `c216e536e20a`  |
| 2726   | Layout 2             | `c216e536e20a`  |
| 2717   | No documented layout | `c216e536e20a`  |
| 2709   | No documented layout | `c216e536e20a`  |
| 2703   | No documented layout | `c216e536e20a`  |
| 2695   | No documented layout | `c216e536e20a`  |
| 2684   | No documented layout | `c216e536e20a`  |
| 2672   | No documented layout | `c216e536e20a`  |
| 2665   | No documented layout | `c216e536e20a`  |
| 2657   | No documented layout | `c216e536e20a`  |
| 2649   | No documented layout | `c216e536e20a`  |
| 2644   | No documented layout | `c216e536e20a`  |
| 2637   | No documented layout | `c216e536e20a`  |
| 2629   | No documented layout | `c216e536e20a`  |
| 2619   | No documented layout | `c216e536e20a`  |
| 2612   | No documented layout | `c216e536e20a`  |
| 2606   | Layout 1             | `c216e536e20a`  |
| 2602   | Layout 1             | `c216e536e20a`  |
| 2601   | Layout 1             | `c216e536e20a`  |
| 2592   | Layout 1             | `c216e536e20a`  |
| 2583   | Layout 1             | `c216e536e20a`  |
| 2575   | Layout 1             | `c216e536e20a`  |
| 2567   | Layout 1             | `c216e536e20a`  |
| 2560   | Layout 1             | `c216e536e20a`  |
| 2553   | Layout 1             | `c216e536e20a`  |
| 2545   | Layout 1             | `c216e536e20a`  |
| 2538   | Layout 1             | `c216e536e20a`  |
| 2529   | Layout 1             | `c216e536e20a`  |
| 2519   | Layout 1             | `c216e536e20a`  |
| 2513   | Layout 1             | `c216e536e20a`  |
| 2510   | Layout 1             | `c216e536e20a`  |
| 2507   | Layout 1             | `c216e536e20a`  |
| 2503   | Layout 1             | `c216e536e20a`  |
| 2498   | Layout 1             | `c216e536e20a`  |
| 2492   | Layout 1             | `c216e536e20a`  |
| 2487   | Layout 1             | `c216e536e20a`  |
| 2480   | Layout 1             | `c216e536e20a`  |
| 2474   | Layout 1             | `c216e536e20a`  |
| 2468   | Layout 1             | `c216e536e20a`  |
| 2460   | Layout 1             | `c216e536e20a`  |
| 2453   | Layout 1             | `c216e536e20a`  |
| 2444   | Layout 1             | `c216e536e20a`  |
| 2438   | Layout 1             | `c216e536e20a`  |
| 2434   | Layout 1             | `c216e536e20a`  |
| 2429   | Layout 1             | `c216e536e20a`  |
| 2421   | Layout 1             | `c216e536e20a`  |
| 2414   | Layout 1             | `c216e536e20a`  |
| 2407   | Layout 1             | `c216e536e20a`  |
| 2401   | Layout 1             | `c216e536e20a`  |
| 2397   | Layout 1             | `c216e536e20a`  |
| 2393   | Layout 1             | `c216e536e20a`  |
| 2384   | Layout 1             | `c216e536e20a`  |
| 2378   | Layout 1             | `c216e536e20a`  |
| 2372   | Layout 1             | `c216e536e20a`  |
| 2358   | Layout 1             | `c216e536e20a`  |
| 2352   | Layout 1             | `c216e536e20a`  |
| 2347   | Layout 1             | `c216e536e20a`  |
| 2343   | Layout 1             | `c216e536e20a`  |
| 2335   | Layout 1             | `c216e536e20a`  |
| 2327   | Layout 1             | `c216e536e20a`  |
| 2324   | Layout 1             | `c216e536e20a`  |
| 2319   | Layout 1             | `c216e536e20a`  |
| 2313   | Layout 1             | `c216e536e20a`  |
| 2308   | Layout 1             | `c216e536e20a`  |
| 2302   | Layout 1             | `c216e536e20a`  |
| 2295   | Layout 1             | `c216e536e20a`  |
| 2290   | Layout 1             | `c216e536e20a`  |
| 2284   | Layout 1             | `c216e536e20a`  |
| 2276   | Layout 1             | `c216e536e20a`  |
| 2269   | Layout 1             | `c216e536e20a`  |
| 2259   | Layout 1             | `c216e536e20a`  |
| 2250   | Layout 1             | `c216e536e20a`  |
| 2243   | Layout 1             | `c216e536e20a`  |
| 2235   | Layout 1             | `c216e536e20a`  |
| 2229   | Layout 1             | `c216e536e20a`  |
| 2224   | Layout 1             | `c216e536e20a`  |
| 2218   | No file              | `c216e536e20a`  |
| 2215   | No file              | `c216e536e20a`  |
| 2207   | No file              | `c216e536e20a`  |
| 2203   | No file              | `c216e536e20a`  |
| 2196   | No file              | `c216e536e20a`  |
| 2192   | No file              | `c216e536e20a`  |
| 2189   | No file              | `c216e536e20a`  |
| 2183   | No file              | `c216e536e20a`  |
| 2179   | No file              | `c216e536e20a`  |
| 2171   | No file              | `c216e536e20a`  |
| 2163   | No file              | `c216e536e20a`  |
| 2156   | No file              | `c216e536e20a`  |
| 2151   | No file              | `c216e536e20a`  |
| 2147   | No file              | `c216e536e20a`  |
| 2142   | No file              | `c216e536e20a`  |
| 2138   | No file              | `c216e536e20a`  |
| 2134   | No file              | `c216e536e20a`  |
| 2130   | No file              | `c216e536e20a`  |
| 2122   | No file              | `c216e536e20a`  |
| 2107   | No file              | `c216e536e20a`  |
| 2098   | No file              | `c216e536e20a`  |
| 2089   | No file              | `c216e536e20a`  |
| 2081   | No file              | `c216e536e20a`  |
| 2073   | No file              | `c216e536e20a`  |
| 2067   | No file              | `c216e536e20a`  |
| 2063   | No file              | `c216e536e20a`  |
| 2059   | No file              | `c216e536e20a`  |
| 2052   | No file              | `c216e536e20a`  |
| 2044   | No file              | `c216e536e20a`  |
| 2039   | No file              | `c216e536e20a`  |
| 2032   | No file              | `c216e536e20a`  |
| 2025   | No file              | `c216e536e20a`  |
| 2011   | No file              | `c216e536e20a`  |
| 2005   | No file              | `c216e536e20a`  |
| 2000   | No file              | `c216e536e20a`  |
| 1996   | No file              | `c216e536e20a`  |
| 1991   | No file              | `c216e536e20a`  |
| 1985   | No file              | `c216e536e20a`  |
| 1980   | No file              | `c216e536e20a`  |
| 1969   | No file              | `c216e536e20a`  |
| 1964   | No file              | `c216e536e20a`  |
| 1958   | No file              | `c216e536e20a`  |
| 1950   | No file              | `c216e536e20a`  |
| 1945   | No file              | `c216e536e20a`  |
| 1937   | No file              | `c216e536e20a`  |
| 1933   | No file              | `c216e536e20a`  |
| 1927   | No file              | `c216e536e20a`  |
| 1921   | No file              | `c216e536e20a`  |
| 1914   | No file              | `c216e536e20a`  |
| 1908   | No file              | `c216e536e20a`  |
| 1897   | No file              | `c216e536e20a`  |
| 1892   | No file              | `c216e536e20a`  |
| 1886   | No file              | `c216e536e20a`  |
| 1881   | No file              | `c216e536e20a`  |
| 1871   | No file              | `c216e536e20a`  |
| 1866   | No file              | `c216e536e20a`  |
| 1862   | No file              | `c216e536e20a`  |
| 1854   | No file              | `c216e536e20a`  |
| 1846   | No file              | `c216e536e20a`  |
| 1838   | No file              | `c216e536e20a`  |
| 1832   | No file              | `c216e536e20a`  |
| 1826   | No file              | `c216e536e20a`  |
| 1822   | No file              | `c216e536e20a`  |
| 1818   | No file              | `c216e536e20a`  |
| 1804   | No file              | `c216e536e20a`  |
| 1794   | No file              | `c216e536e20a`  |
| 1790   | No file              | `c216e536e20a`  |
| 1784   | No file              | `c216e536e20a`  |
| 1774   | No file              | `c216e536e20a`  |
| 1771   | No file              | `c216e536e20a`  |
| 1762   | No file              | `c216e536e20a`  |
| 1759   | No file              | `c216e536e20a`  |
| 1754   | No file              | `c216e536e20a`  |
| 1749   | No file              | `c216e536e20a`  |
| 1743   | No file              | `c216e536e20a`  |
| 1737   | No file              | `c216e536e20a`  |
| 1731   | No file              | `c216e536e20a`  |
| 1725   | No file              | `c216e536e20a`  |
| 1717   | No file              | `c216e536e20a`  |
| 1710   | No file              | `c216e536e20a`  |
| 1704   | No file              | `c216e536e20a`  |
| 1698   | No file              | `c216e536e20a`  |
| 1690   | No file              | `c216e536e20a`  |
| 1685   | No file              | `c216e536e20a`  |
| 1680   | No file              | `c216e536e20a`  |
| 1674   | No file              | `c216e536e20a`  |
| 1668   | No file              | `c216e536e20a`  |
| 1659   | No file              | `c216e536e20a`  |
| 1649   | No file              | `c216e536e20a`  |
| 1642   | No file              | `c216e536e20a`  |
| 1636   | No file              | `c216e536e20a`  |
| 1628   | No file              | `c216e536e20a`  |
| 1622   | No file              | `c216e536e20a`  |
| 1614   | No file              | `c216e536e20a`  |
| 1608   | No file              | `c216e536e20a`  |
| 1602   | No file              | `c216e536e20a`  |
| 1598   | No file              | `c216e536e20a`  |
| 1594   | No file              | `c216e536e20a`  |
| 1590   | No file              | `c216e536e20a`  |
| 1587   | No file              | `c216e536e20a`  |
| 1584   | No file              | `c216e536e20a`  |
| 1579   | No file              | `c216e536e20a`  |
| 1572   | No file              | `c216e536e20a`  |
| 1565   | No file              | `c216e536e20a`  |
| 1559   | No file              | `c216e536e20a`  |
| 1554   | No file              | `c216e536e20a`  |
| 1547   | No file              | `c216e536e20a`  |
| 1537   | No file              | `c216e536e20a`  |
| 1529   | No file              | `c216e536e20a`  |
| 1524   | No file              | `c216e536e20a`  |
| 1519   | No file              | `c216e536e20a`  |
| 1509   | No file              | `c216e536e20a`  |
| 1506   | No file              | `c216e536e20a`  |
| 1504   | No file              | `c216e536e20a`  |
| 1500   | No file              | `c216e536e20a`  |
| 1493   | No file              | `c216e536e20a`  |
| 1489   | No file              | `c216e536e20a`  |
| 1485   | No file              | `c216e536e20a`  |
| 1481   | No file              | `c216e536e20a`  |
| 1474   | No file              | `c216e536e20a`  |
| 1466   | No file              | `c216e536e20a`  |
| 1462   | No file              | `c216e536e20a`  |
| 1459   | No file              | `c216e536e20a`  |
| 1453   | No file              | `c216e536e20a`  |
| 1450   | No file              | `c216e536e20a`  |
| 1445   | No file              | `c216e536e20a`  |
| 1439   | No file              | `c216e536e20a`  |
| 1433   | No file              | `c216e536e20a`  |
| 1430   | No file              | `c216e536e20a`  |
| 1426   | No file              | `c216e536e20a`  |
| 1421   | No file              | `c216e536e20a`  |
| 1417   | No file              | `c216e536e20a`  |
| 1416   | No file              | `c216e536e20a`  |
| 1409   | No file              | `c216e536e20a`  |
| 1405   | No file              | `c216e536e20a`  |
| 1401   | No file              | `c216e536e20a`  |
| 1396   | No file              | `c216e536e20a`  |
| 1391   | No file              | `c216e536e20a`  |
| 1390   | No file              | `c216e536e20a`  |
| 1386   | No file              | `c216e536e20a`  |
| 1381   | No file              | `c216e536e20a`  |
| 1379   | No file              | `c216e536e20a`  |
| 1372   | No file              | `c216e536e20a`  |
| 1366   | No file              | `c216e536e20a`  |
| 1364   | No file              | `c216e536e20a`  |
| 1363   | No file              | `c216e536e20a`  |
| 1360   | No file              | `c216e536e20a`  |
| 1358   | No file              | `c216e536e20a`  |
| 1355   | No file              | `c216e536e20a`  |
| 1351   | No file              | `c216e536e20a`  |
| 1348   | No file              | `c216e536e20a`  |
| 1346   | No file              | `c216e536e20a`  |
| 1341   | No file              | `c216e536e20a`  |
| 1340   | No file              | `c216e536e20a`  |
| 1338   | No file              | `c216e536e20a`  |
| 1335   | No file              | `c216e536e20a`  |
| 1333   | No file              | `c216e536e20a`  |
| 1329   | No file              | `c216e536e20a`  |
| 1327   | No file              | `c216e536e20a`  |
| 1324   | No file              | `c216e536e20a`  |
| 1321   | No file              | `c216e536e20a`  |
| 1319   | No file              | `c216e536e20a`  |
| 1318   | No file              | `c216e536e20a`  |
| 1316   | No file              | `c216e536e20a`  |
| 1313   | No file              | `c216e536e20a`  |
| 1311   | No file              | `c216e536e20a`  |
| 1309   | No file              | `c216e536e20a`  |
| 1304   | No file              | `c216e536e20a`  |
| 1292   | No file              | `c216e536e20a`  |
| 1286   | No file              | `c216e536e20a`  |
| 1280   | No file              | `c216e536e20a`  |
| 1276   | No file              | `c216e536e20a`  |
| 1267   | No file              | `c216e536e20a`  |
| 1261   | No file              | `c216e536e20a`  |
| 1256   | No file              | `c216e536e20a`  |
| 1250   | No file              | `c216e536e20a`  |
| 1246   | No file              | `c216e536e20a`  |
| 1239   | No file              | `c216e536e20a`  |
| 1230   | No file              | `c216e536e20a`  |
| 1226   | No file              | `c216e536e20a`  |
| 1220   | No file              | `c216e536e20a`  |
| 1217   | No file              | `c216e536e20a`  |
| 1211   | No file              | `c216e536e20a`  |
| 1210   | No file              | `c216e536e20a`  |
| 1208   | No file              | `c216e536e20a`  |
| 1203   | No file              | `c216e536e20a`  |
| 1197   | No file              | `c216e536e20a`  |
| 1194   | No file              | `c216e536e20a`  |
| 1192   | No file              | `c216e536e20a`  |
| 1187   | No file              | `c216e536e20a`  |
| 1183   | No file              | `c216e536e20a`  |
| 1177   | No file              | `c216e536e20a`  |
| 1173   | No file              | `c216e536e20a`  |
| 1167   | No file              | `c216e536e20a`  |
| 1164   | No file              | `c216e536e20a`  |
| 1156   | No file              | `c216e536e20a`  |
| 1149   | No file              | `c216e536e20a`  |
| 1144   | No file              | `c216e536e20a`  |
| 1137   | No file              | `c216e536e20a`  |
| 1132   | No file              | `c216e536e20a`  |
| 1127   | No file              | `c216e536e20a`  |
| 1122   | No file              | `c216e536e20a`  |
| 1118   | No file              | `c216e536e20a`  |
| 1114   | No file              | `c216e536e20a`  |
| 1109   | No file              | `c216e536e20a`  |
| 1102   | No file              | `c216e536e20a`  |
| 1096   | No file              | `c216e536e20a`  |
| 1088   | No file              | `c216e536e20a`  |
| 1081   | No file              | `c216e536e20a`  |
| 1076   | No file              | `c216e536e20a`  |
| 1069   | No file              | `c216e536e20a`  |
| 1064   | No file              | `c216e536e20a`  |
| 1058   | No file              | `c216e536e20a`  |
| 1051   | No file              | `c216e536e20a`  |
| 1044   | No file              | `c216e536e20a`  |
| 1036   | No file              | `c216e536e20a`  |
| 1026   | No file              | `c216e536e20a`  |
| 1016   | No file              | `c216e536e20a`  |
| 1009   | No file              | `c216e536e20a`  |
| 1005   | No file              | `c216e536e20a`  |
| 1000   | No file              | `c216e536e20a`  |
| 998    | No file              | `c216e536e20a`  |
| 990    | No file              | `c216e536e20a`  |
| 979    | No file              | `c216e536e20a`  |
| 972    | No file              | `c216e536e20a`  |
| 963    | No file              | `c216e536e20a`  |
| 955    | No file              | `c216e536e20a`  |
| 946    | No file              | `c216e536e20a`  |
| 938    | No file              | `c216e536e20a`  |
| 927    | No file              | `c216e536e20a`  |
| 911    | No file              | `c216e536e20a`  |
| 904    | No file              | `c216e536e20a`  |
| 899    | No file              | `c216e536e20a`  |
| 894    | No file              | `c216e536e20a`  |
| 885    | No file              | `c216e536e20a`  |
| 879    | No file              | `c216e536e20a`  |
| 872    | No file              | `c216e536e20a`  |
| 864    | No file              | `c216e536e20a`  |
| 855    | No file              | `c216e536e20a`  |
| 853    | No file              | `c216e536e20a`  |
| 845    | No file              | `c216e536e20a`  |
| 837    | No file              | `c216e536e20a`  |
| 829    | No file              | `c216e536e20a`  |
| 822    | No file              | `c216e536e20a`  |
| 814    | No file              | `c216e536e20a`  |
| 805    | No file              | `c216e536e20a`  |
| 794    | No file              | `c216e536e20a`  |
| 787    | No file              | `c216e536e20a`  |
| 780    | No file              | `c216e536e20a`  |
| 771    | No file              | `c216e536e20a`  |
| 760    | No file              | `c216e536e20a`  |
| 748    | No file              | `c216e536e20a`  |
| 741    | No file              | `c216e536e20a`  |
| 736    | No file              | `c216e536e20a`  |
| 731    | No file              | `c216e536e20a`  |
| 723    | No file              | `c216e536e20a`  |
| 711    | No file              | `c216e536e20a`  |
| 707    | No file              | `c216e536e20a`  |
| 697    | No file              | `c216e536e20a`  |
| 689    | No file              | `c216e536e20a`  |
| 683    | No file              | `c216e536e20a`  |
| 678    | No file              | `c216e536e20a`  |
| 670    | No file              | `c216e536e20a`  |
| 661    | No file              | `c216e536e20a`  |
| 656    | No file              | `c216e536e20a`  |
| 652    | No file              | `c216e536e20a`  |
| 643    | No file              | `c216e536e20a`  |
| 637    | No file              | `c216e536e20a`  |
| 630    | No file              | `c216e536e20a`  |
| 627    | No file              | `c216e536e20a`  |
| 621    | No file              | `c216e536e20a`  |
| 617    | No file              | `c216e536e20a`  |
| 615    | No file              | `c216e536e20a`  |
| 606    | No file              | `c216e536e20a`  |
| 599    | No file              | `c216e536e20a`  |
| 592    | No file              | `c216e536e20a`  |
| 586    | No file              | `c216e536e20a`  |
| 577    | No file              | `c216e536e20a`  |
| 569    | No file              | `c216e536e20a`  |
| 561    | No file              | `c216e536e20a`  |
| 554    | No file              | `c216e536e20a`  |
| 542    | No file              | `c216e536e20a`  |
| 532    | No file              | `c216e536e20a`  |
| 531    | No file              | `c216e536e20a`  |
| 526    | No file              | `c216e536e20a`  |
| 521    | No file              | `c216e536e20a`  |
| 517    | No file              | `c216e536e20a`  |
| 510    | No file              | `c216e536e20a`  |
| 508    | No file              | `c216e536e20a`  |
| 504    | No file              | `c216e536e20a`  |
| 497    | No file              | `c216e536e20a`  |
| 491    | No file              | `c216e536e20a`  |
| 485    | No file              | `c216e536e20a`  |
| 478    | No file              | `c216e536e20a`  |
| 472    | No file              | `c216e536e20a`  |
| 466    | No file              | `c216e536e20a`  |
| 457    | No file              | `c216e536e20a`  |
| 452    | No file              | `c216e536e20a`  |
| 449    | No file              | `c216e536e20a`  |
| 435    | No file              | `c216e536e20a`  |

<!-- versions:end -->

## Companion Files

None. The handler names characters, items and knowledge from
`languagedata_*.loc` and the lookup indexes, and the parts, difficulties and
auras with the `stringtable.bss` keys the Black Shrine window uses (LOC
type 37), when they are loaded.

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened the character keys `character_key`, `character_key_dup` and
`unlock_character_key` to u32 and added 2 bytes after `min_ap`.

### File Layout

Plain binary: no `PABR` magic, no offset file and no trailer.

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 51 bytes + show rewards)

| Offset              | Type                            | Field                  | Notes                                                                              |
| ------------------- | ------------------------------- | ---------------------- | ---------------------------------------------------------------------------------- |
| `+0x00`             | u32                             | character_key          | Row key, the `characterstatic.dbss` character; `getCharacterKeyRaw()`              |
| `+0x04`             | u32                             | character_key_dup      | Equals `character_key` on every row                                                |
| `+0x08`             | u32                             | unlock_character_key   | Boss of the previous difficulty of the group, `0` when none; see Field Names       |
| `+0x0c`             | u32                             | unlock_mental_card_key | Knowledge (LOC type 34) that unlocks the group, `0` when none; `getUnlockConditionMentalCardKeyRaw()` |
| `+0x10`             | f32                             | offence_stat           | Aura offence; `getOffenceStat()`, see Open Questions                               |
| `+0x14`             | f32                             | defence_stat           | Aura defence; `getDffenceStat()`, see Open Questions                               |
| `+0x18`             | u8                              | element_type           | The aura the monster is weak to, see [`elementalstat.bss` Element Types](elementalstat_bss.md#element-types); `getElementalStatType()` |
| `+0x19`             | u8                              | level                  | Difficulty, from `0`; `getLevel()`, see [Difficulties](#difficulties)              |
| `+0x1a`             | u8                              | group                  | Boss group, see [Groups](#groups); `getGroup()`                                    |
| `+0x1b`             | u8                              | is_boss                | `1` on the boss of the group and difficulty, `0` on the other monsters; `getIsBoss()` |
| `+0x1c`             | u8                              | monster_part           | `1` Donghae (Solo), `2` Hwanghae (Party); `getMorningLandMonsterPartRaw()`         |
| `+0x1d`             | u32                             | show_reward_count      | Number of `show_rewards`; `1` on the 108 bosses, `0` on the other rows (client 3474) |
| `+0x21`             | Reward Item[show_reward_count]  | show_rewards           | The reward preview of the window; `ToClient_getElementalMonsterShowRewardItemKey` |
| `show_rewards+0x00` | f32                             | position_x             | World position the window navigates to; `getPosition()`                            |
| `show_rewards+0x04` | f32                             | position_y             | Height                                                                             |
| `show_rewards+0x08` | f32                             | position_z             |                                                                                    |
| `show_rewards+0x0c` | f32                             | min_ap                 | Minimum displayed AP to enter; `getMinAP()`, `0` when there is none               |
| `show_rewards+0x10` | u16 | unknown_layout_4_show_rewards_10 | `1` on the Hwanghae (Party) rows, `0` on the Donghae (Solo) rows (client 3561); see Open Questions |

### Reward Item (16 bytes)

| Offset  | Type     | Field      | Notes                                                                    |
| ------- | -------- | ---------- | ------------------------------------------------------------------------ |
| `+0x00` | u32      | item_key   | Item key, `enchant_level << 24 \| item_id` (`ItemEnchantKey` in the Lua) |
| `+0x04` | bytes[4] | padding_04 | Alignment of `count`; `bf 00 00 00` on every entry (client 3474), see Notes |
| `+0x08` | i64      | count      | Number of the item; `ToClient_getElementalMonsterShowRewardItemCount`    |

## Layout 3

The three character keys are u16, and the row ends with `min_ap`.

### Row (variable: 43 bytes + show rewards)

| Offset              | Type                            | Field                  | Notes                                                                              |
| ------------------- | ------------------------------- | ---------------------- | ---------------------------------------------------------------------------------- |
| `+0x00`             | u16                             | character_key | |
| `+0x02`             | u16                             | character_key_dup | |
| `+0x04`             | u16                             | unlock_character_key | |
| `+0x06`             | u32                             | unlock_mental_card_key | |
| `+0x0a`             | f32                             | offence_stat | |
| `+0x0e`             | f32                             | defence_stat | |
| `+0x12`             | u8                              | element_type | |
| `+0x13`             | u8                              | level | |
| `+0x14`             | u8                              | group | |
| `+0x15`             | u8                              | is_boss | |
| `+0x16`             | u8                              | monster_part | |
| `+0x17`             | u32                             | show_reward_count | |
| `+0x1b`             | Reward Item[show_reward_count]  | show_rewards | |
| `show_rewards+0x00` | f32                             | position_x | |
| `show_rewards+0x04` | f32                             | position_y | |
| `show_rewards+0x08` | f32                             | position_z | |
| `show_rewards+0x0c` | f32                             | min_ap | |

## Layout 2

### Row (variable: 43 bytes + show rewards)

| Offset              | Type                    | Field                  | Notes                                 |
| ------------------- | ----------------------- | ---------------------- | ------------------------------------- |
| `+0x00`             | u16                     | character_key          |                                       |
| `+0x02`             | u16                     | character_key_dup      |                                       |
| `+0x04`             | u16                     | unlock_character_key   |                                       |
| `+0x06`             | u32                     | unlock_mental_card_key |                                       |
| `+0x0a`             | f32                     | offence_stat           |                                       |
| `+0x0e`             | f32                     | defence_stat           |                                       |
| `+0x12`             | u8                      | element_type           |                                       |
| `+0x13`             | u8                      | level                  |                                       |
| `+0x14`             | u8                      | group                  |                                       |
| `+0x15`             | u8                      | is_boss                |                                       |
| `+0x16`             | u8                      | monster_part           |                                       |
| `+0x17`             | u32                     | show_reward_count      |                                       |
| `+0x1b`             | u32[show_reward_count]  | show_rewards           | Item keys alone, no count             |
| `show_rewards+0x00` | f32                     | position_x             |                                       |
| `show_rewards+0x04` | f32                     | position_y             |                                       |
| `show_rewards+0x08` | f32                     | position_z             |                                       |
| `show_rewards+0x0c` | f32                     | min_ap                 |                                       |

## Layout 1

### Row (variable: 38 bytes + show rewards)

| Offset              | Type                    | Field                  | Notes                                 |
| ------------------- | ----------------------- | ---------------------- | ------------------------------------- |
| `+0x00`             | u16                     | character_key          |                                       |
| `+0x02`             | u16                     | character_key_dup      |                                       |
| `+0x04`             | u16                     | unlock_character_key   |                                       |
| `+0x06`             | u32                     | unlock_mental_card_key |                                       |
| `+0x0a`             | f32                     | offence_stat           |                                       |
| `+0x0e`             | f32                     | defence_stat           |                                       |
| `+0x12`             | u8                      | element_type           |                                       |
| `+0x13`             | u8                      | level                  |                                       |
| `+0x14`             | u8                      | group                  |                                       |
| `+0x15`             | u8                      | is_boss                |                                       |
| `+0x16`             | u32                     | show_reward_count      |                                       |
| `+0x1a`             | u32[show_reward_count]  | show_rewards           | Item keys alone, no count             |
| `show_rewards+0x00` | f32                     | position_x             |                                       |
| `show_rewards+0x04` | f32                     | position_y             |                                       |
| `show_rewards+0x08` | f32                     | position_z             |                                       |

Layout 1 has no `monster_part` and no `min_ap`: the client had only the
Donghae (Solo) bosses, and every difficulty was gated by its offence and
defence.

## Groups

The level `0` boss of each group on client 3474, with the aura it is weak
to. The weak auras are the ones the official event notice "[Black Shrine]
Enhanced Blessing and Unpurified Energy" lists per boss.

| Group | Part             | Boss (level 0)           | Weak aura | Levels | `unlock_mental_card_key` (levels 0 to 4) |
| ----- | ---------------- | ------------------------ | --------- | ------ | ---------------------------------------- |
| `0`   | Donghae (Solo)   | Golden Pig King          | Sun       | 0 to 9 | `11742` Tale of the Golden Pig King      |
| `1`   | Donghae (Solo)   | Oduksini                 | Sun       | 0 to 9 | `11756` Tale of the Oduksini             |
| `2`   | Donghae (Solo)   | Apex Changui             | Sun       | 0 to 9 | `11750` Tale of the Apex Changui         |
| `3`   | Donghae (Solo)   | Bari                     | Moon      | 0 to 6 | `11733` Tale of the Mudang Wraith        |
| `4`   | Donghae (Solo)   | Songakshi                | Moon      | 0 to 9 | `11739` Tale of the Songakshi            |
| `5`   | Donghae (Solo)   | Bamboo Legion Lieutenant | Moon      | 0 to 9 | `11748` Tale of the Bamboo Legion        |
| `6`   | Donghae (Solo)   | Sangoon                  | Earth     | 0 to 9 | `11753` Tale of Sangoon                  |
| `7`   | Donghae (Solo)   | Gumiho                   | Earth     | 0 to 9 | `11736` Tale of the Gumiho               |
| `8`   | Donghae (Solo)   | Duoksini                 | Earth     | 0 to 9 | `11745` Tale of Duoksini                 |
| `9`   | Donghae (Solo)   | Imoogi                   | Earth     | 0 to 6 | `11756` Tale of the Oduksini             |
| `10`  | Hwanghae (Party) | Jigwi                    | Sun       | 0 to 1 | `0`                                      |
| `11`  | Hwanghae (Party) | Blue-clad Youth          | Sun       | 0 to 1 | `0`                                      |
| `12`  | Hwanghae (Party) | Bulgasal                 | Sun       | 0 to 1 | `0`                                      |
| `13`  | Hwanghae (Party) | Uturi                    | Sun       | 0 to 1 | `0`                                      |
| `14`  | Hwanghae (Party) | Dark Bonghwang           | Sun       | 0 to 1 | `0`                                      |
| `15`  | Hwanghae (Party) | Deposed Crown Prince     | Sun       | 0 to 1 | `0`                                      |
| `16`  | Hwanghae (Party) | Bihyung                  | Sun       | 0 to 1 | `0`                                      |

Every Hwanghae (Party) row holds `element_type` `0`.

## Difficulties

The window names a Donghae (Solo) `level` with the GAME sheet key
`LUA_MORNING_ATTRBOSS_DIFFICULTY_<level>` ("Calamity 1" for `0`) and the
two Hwanghae (Party) levels with the RESOURCE sheet keys
`PANEL_MORNING2_EASY` ("Normal", `0`) and `PANEL_MORNING2_HARD` ("Hard",
`1`); its radio buttons pass `0` and `1` to `difficultySelectMorning2`.

On client 3474 the stats split by difficulty:

| Rows                         | `offence_stat`, `defence_stat` | `min_ap`              |
| ---------------------------- | ------------------------------ | --------------------- |
| Donghae (Solo), levels 0 to 6 | Set on every row              | `0`                   |
| Donghae (Solo), levels 7 to 9 | `0`                           | `305` to `385`        |
| Hwanghae (Party)             | `0`                            | `0`                   |

Client 3482 reworks the Donghae (Solo) difficulties: its 201 rows hold 104
bosses, nine levels (`0` to `8`) per Donghae group, each gated by `min_ap`
alone (`300` to `430`). `unlock_character_key`, `unlock_mental_card_key`,
`offence_stat` and `defence_stat` are `0` on every row.

## Field Names

No reference source has the file. It first appears on client 2519 (absent
on client 2107), so a private server's `DataSheets.bexcel`, `.xlsm` sheets
and server dump on client 1784 have no `Elemental` sheet or column, and the
2016 client and the client 519 server tables predate it.

The names follow the getters the client Lua of client 3474 calls on a row
(`panel_window_morningland_boss_all_1.luac`,
`panel_window_morningland_detailreward_all.luac`,
`panel_widget_monsterbar_renew.luac`): `getCharacterKeyRaw`, `getGroup`,
`getLevel`, `getElementalStatType`, `getIsBoss`,
`getMorningLandMonsterPartRaw`, `getUnlockConditionMentalCardKeyRaw`,
`getPosition`, `getMinAP`, `getOffenceStat` and `getDffenceStat`. Each
field matches its getter by value:

- `character_key` is the key the window passes to
  `getCharacterStaticStatusWarpper`; the names are the bosses of the official
  wiki pages "Black Shrine: Donghae (Solo)" and "Black Shrine: Hwanghae
  (Party)".
- `group` and `level` are the two arguments of
  `ToClient_getElementalMonsterInfo(group, level)`: the window walks groups
  `0` to `_MORNINGLAND_PART1_BOSSCOUNT - 1` for Donghae and on to
  `_MORNINGLAND_PART2_BOSSCOUNT - 1` for Hwanghae, levels `0` to `9` in the
  first and `0` to `1` in the second, which are the values the rows hold.
- `element_type` is the boss weakness of the window
  (`_frmBossWeeknessUV[getElementalStatType()]`), and its values match the
  weak auras of [Groups](#groups).
- `is_boss` and `show_reward_count` are `1` on the same 108 rows, one per
  group and difficulty, and each of those rows' `show_rewards` item is the
  boss's own reward box ("Boss Blitz Reward: Golden Pig King" `761555` on
  group `0`, "Boss Slayer's Haul - Jigwi (Normal)" `761337` on group `10`
  level `0`).
- `monster_part`: the window compares `getMorningLandMonsterPartRaw()` with
  `__eMorningLandMosterPart1` and `__eMorningLandMosterPart2`, whose values
  the client Lua does not hold; `1` sits on groups `0` to `9`, `2` on
  groups `10` to `16`.
- `unlock_mental_card_key`: the window reads it from level `0` of a group
  and names the knowledge in `LUA_MORNING_ATTRBOSS_LOCK` when the group is
  locked. Each group's key is its boss's "Tale of" knowledge (LOC type 34),
  on levels `0` to `4`.
- `unlock_character_key` has no getter in the Lua. On every one of its 20
  non-zero rows (client 3474) it is the boss of the same group one level
  lower, on levels `5` and `6` (Calamity 6 and 7). The official wiki page
  "Black Shrine: Donghae (Solo)" says "Calamity 6 to 10 bosses will only
  unlock if an Adventurer successfully defeats the boss of the previous
  level". On client 2519 the field held the lower boss on levels `5` to
  `9`, before Calamity 8 to 10 moved to `min_ap`.
- `min_ap` is the "At least {value} AP" line (`PANEL_MORNINGBOSS_LIMITAPVALUE`)
  of the window, which greys out the enter button below it. The official
  "[Update History] Black Shrine (Boss Blitz)" page lists "Displayed AP"
  requirements of 330 to 380 for Calamity 8 to 10, the range of the
  levels `7` to `9` rows.
- `offence_stat` and `defence_stat`: the monster bar of a developer client
  prints `getElementalStatType()`, `getOffenceStat()` and `getDffenceStat()`
  as "속성" (aura), "공" (attack) and "방" (defence). The two f32 values at
  `+0x0a` and `+0x0e` are the only fields left for them; their order is an
  Open Question.

## Notes

- Client 3474 has 1,000 rows and every `character_key` is unique. The 892
  rows with `is_boss` `0` are the other monsters of a fight and carry the
  group, level, weak aura and stats of their boss's fight; one of them,
  `21082` Imoogi, also has a position.
- `padding_04` is the 4 bytes between the u32 `item_key` and the 8-aligned
  i64 `count`. It holds `bf 00 00 00` on every entry here and `fc 7f 00 00`
  or `f7 7f 00 00` in [`elementalmonsterreward.bss`](elementalmonsterreward_bss.md),
  the leftover bytes of the tool that wrote the file.
- The 108 boss rows hold the same position on every difficulty of a group.
- Layout 2 (clients 3002 and 3251) stored the reward preview as item keys
  alone; Layout 3 (client 3474) adds the count and the padding.
- On client 2519 (Layout 1), levels `7` to `9` held an offence and defence
  like the lower levels (`1240` and `358` on the group `0` level `7` boss),
  and `unlock_mental_card_key` was set on level `0` alone. On clients 3002
  and 3251 it was also set on levels `7` to `9` of some groups.
- The handler (`_bss/elementalmonsterstat/`) links each `character_key` to
  its `characterstatic.dbss` row, names the unlock boss with its difficulty
  ("Gumiho (Calamity 6)"), the knowledge, the weak aura, the part and the
  difficulty with the window's own text, and shows a zero `min_ap` or
  unlock key as empty.
- The rewards a boss gives by its ranking are in
  [`elementalmonsterreward.bss`](elementalmonsterreward_bss.md), keyed by the
  same `character_key`. The server blessings of a defeated boss, by its
  `element_type`, are in [`elementalserverbuff.bss`](elementalserverbuff_bss.md),
  the aura stats of the player in [`elementalstat.bss`](elementalstat_bss.md).

## Open Questions

### The Two Bytes After min_ap

`unknown_layout_4_show_rewards_10` is `1` on every Hwanghae (Party) row and
`0` on every Donghae (Solo) row of client 3561, so it repeats what
`monster_part` says. Its second byte is always `0`, so it can be one u16 or
two u8.

### Order of the Offence and Defence Stats

`offence_stat` (`+0x0a`) holds the larger value on every row (`1000` and
`233` on group `1` level `5`), `defence_stat` (`+0x0e`) the smaller. The
Lua getters `getOffenceStat` and `getDffenceStat` show only their names,
not their offsets. A boss offence near the 1,000 DP of ten Light Orbs (100
DP each) and a defence near their 500 AP (50 AP each) fit this order, but
only a developer client's monster bar line, or a fight that changes with
one orb, would confirm it.
