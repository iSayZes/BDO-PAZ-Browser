# `boss_spawnlevel.bss` Format

## Purpose

The difficulty levels of the Guild Boss Summon window
(`panel_guild_bosssummon_all`): per guild boss, one entry per level
with the reward item, the window image and the boss character. The window
reads an entry through `ToClient_bossSpawnOptionWrapper(bossKey, level)`
(`getImagePath()`, `getItemEnchantKey()`). The boss key is the key of
[`boss_spawn.bss`](boss_spawn_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records           | Row bytes |
| ------ | -------------- | --------------------- | ----- | ----------------- | --------- |
| 3      | 3561 and later | `boss_spawnlevel.bss` | 1,166 | 24 Entry, 6 Group | 25        |
| 2      | 3412 to 3537   | `boss_spawnlevel.bss` | 1,070 | 24 Entry, 6 Group | 21        |
| 1      | 1280 to 3402   | `boss_spawnlevel.bss` | 841   | 20 Entry, 5 Group | 19        |

| Layout | File                  | Known         | Unknown       |
| ------ | --------------------- | ------------- | ------------- |
| 3      | `boss_spawnlevel.bss` | 974 B (83.5%) | 192 B (16.5%) |
| 2      | `boss_spawnlevel.bss` | 926 B (86.5%) | 144 B (13.5%) |
| 1      | `boss_spawnlevel.bss` | 721 B (85.7%) | 120 B (14.3%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `dc5d388d84c7`  |
| 3537   | Layout 2             | `dc5d388d84c7`  |
| 3483   | Layout 2             | `dc5d388d84c7`  |
| 3482   | Layout 2             | `dc5d388d84c7`  |
| 3474   | Layout 2             | `dc5d388d84c7`  |
| 3473   | Layout 2             | `dc5d388d84c7`  |
| 3464   | Layout 2             | `dc5d388d84c7`  |
| 3458   | Layout 2             | `dc5d388d84c7`  |
| 3454   | Layout 2             | `dc5d388d84c7`  |
| 3444   | Layout 2             | `dc5d388d84c7`  |
| 3435   | Layout 2             | `dc5d388d84c7`  |
| 3426   | Layout 2             | `dc5d388d84c7`  |
| 3418   | Layout 2             | `dc5d388d84c7`  |
| 3412   | Layout 2             | `dc5d388d84c7`  |
| 3402   | Layout 1             | `dc5d388d84c7`  |
| 3396   | Layout 1             | `dc5d388d84c7`  |
| 3387   | Layout 1             | `dc5d388d84c7`  |
| 3381   | Layout 1             | `dc5d388d84c7`  |
| 3373   | Layout 1             | `dc5d388d84c7`  |
| 3364   | Layout 1             | `dc5d388d84c7`  |
| 3356   | Layout 1             | `dc5d388d84c7`  |
| 3349   | Layout 1             | `dc5d388d84c7`  |
| 3342   | Layout 1             | `dc5d388d84c7`  |
| 3335   | Layout 1             | `dc5d388d84c7`  |
| 3326   | Layout 1             | `dc5d388d84c7`  |
| 3321   | Layout 1             | `dc5d388d84c7`  |
| 3314   | Layout 1             | `dc5d388d84c7`  |
| 3303   | Layout 1             | `dc5d388d84c7`  |
| 3302   | Layout 1             | `dc5d388d84c7`  |
| 3293   | Layout 1             | `dc5d388d84c7`  |
| 3283   | Layout 1             | `dc5d388d84c7`  |
| 3275   | Layout 1             | `dc5d388d84c7`  |
| 3267   | Layout 1             | `dc5d388d84c7`  |
| 3258   | Layout 1             | `dc5d388d84c7`  |
| 3251   | Layout 1             | `dc5d388d84c7`  |
| 3242   | Layout 1             | `dc5d388d84c7`  |
| 3235   | Layout 1             | `dc5d388d84c7`  |
| 3229   | Layout 1             | `dc5d388d84c7`  |
| 3212   | Layout 1             | `dc5d388d84c7`  |
| 3203   | Layout 1             | `dc5d388d84c7`  |
| 3193   | Layout 1             | `dc5d388d84c7`  |
| 3186   | Layout 1             | `dc5d388d84c7`  |
| 3177   | Layout 1             | `dc5d388d84c7`  |
| 3169   | Layout 1             | `dc5d388d84c7`  |
| 3158   | Layout 1             | `dc5d388d84c7`  |
| 3151   | Layout 1             | `dc5d388d84c7`  |
| 3144   | Layout 1             | `dc5d388d84c7`  |
| 3133   | Layout 1             | `dc5d388d84c7`  |
| 3125   | Layout 1             | `dc5d388d84c7`  |
| 3118   | Layout 1             | `dc5d388d84c7`  |
| 3111   | Layout 1             | `dc5d388d84c7`  |
| 3103   | Layout 1             | `dc5d388d84c7`  |
| 3095   | Layout 1             | `dc5d388d84c7`  |
| 3086   | Layout 1             | `dc5d388d84c7`  |
| 3072   | Layout 1             | `dc5d388d84c7`  |
| 3062   | Layout 1             | `dc5d388d84c7`  |
| 3052   | Layout 1             | `dc5d388d84c7`  |
| 3045   | Layout 1             | `dc5d388d84c7`  |
| 3037   | Layout 1             | `dc5d388d84c7`  |
| 3030   | Layout 1             | `dc5d388d84c7`  |
| 3021   | Layout 1             | `dc5d388d84c7`  |
| 3012   | Layout 1             | `dc5d388d84c7`  |
| 3002   | Layout 1             | `dc5d388d84c7`  |
| 2995   | Layout 1             | `dc5d388d84c7`  |
| 2987   | Layout 1             | `dc5d388d84c7`  |
| 2978   | Layout 1             | `dc5d388d84c7`  |
| 2970   | Layout 1             | `dc5d388d84c7`  |
| 2959   | Layout 1             | `dc5d388d84c7`  |
| 2951   | Layout 1             | `dc5d388d84c7`  |
| 2942   | Layout 1             | `dc5d388d84c7`  |
| 2935   | Layout 1             | `dc5d388d84c7`  |
| 2932   | Layout 1             | `dc5d388d84c7`  |
| 2923   | Layout 1             | `dc5d388d84c7`  |
| 2919   | Layout 1             | `dc5d388d84c7`  |
| 2907   | Layout 1             | `dc5d388d84c7`  |
| 2900   | Layout 1             | `dc5d388d84c7`  |
| 2891   | Layout 1             | `dc5d388d84c7`  |
| 2882   | Layout 1             | `dc5d388d84c7`  |
| 2872   | Layout 1             | `dc5d388d84c7`  |
| 2863   | Layout 1             | `dc5d388d84c7`  |
| 2855   | Layout 1             | `dc5d388d84c7`  |
| 2849   | Layout 1             | `dc5d388d84c7`  |
| 2844   | Layout 1             | `dc5d388d84c7`  |
| 2834   | Layout 1             | `dc5d388d84c7`  |
| 2825   | Layout 1             | `dc5d388d84c7`  |
| 2819   | Layout 1             | `dc5d388d84c7`  |
| 2811   | Layout 1             | `dc5d388d84c7`  |
| 2803   | Layout 1             | `dc5d388d84c7`  |
| 2794   | Layout 1             | `dc5d388d84c7`  |
| 2783   | Layout 1             | `dc5d388d84c7`  |
| 2774   | Layout 1             | `dc5d388d84c7`  |
| 2765   | Layout 1             | `dc5d388d84c7`  |
| 2756   | Layout 1             | `dc5d388d84c7`  |
| 2750   | Layout 1             | `dc5d388d84c7`  |
| 2743   | Layout 1             | `dc5d388d84c7`  |
| 2736   | Layout 1             | `dc5d388d84c7`  |
| 2726   | Layout 1             | `dc5d388d84c7`  |
| 2717   | Layout 1             | `dc5d388d84c7`  |
| 2709   | Layout 1             | `dc5d388d84c7`  |
| 2703   | Layout 1             | `dc5d388d84c7`  |
| 2695   | Layout 1             | `dc5d388d84c7`  |
| 2684   | Layout 1             | `dc5d388d84c7`  |
| 2672   | Layout 1             | `dc5d388d84c7`  |
| 2665   | Layout 1             | `dc5d388d84c7`  |
| 2657   | Layout 1             | `dc5d388d84c7`  |
| 2649   | Layout 1             | `dc5d388d84c7`  |
| 2644   | Layout 1             | `dc5d388d84c7`  |
| 2637   | Layout 1             | `dc5d388d84c7`  |
| 2629   | Layout 1             | `dc5d388d84c7`  |
| 2619   | Layout 1             | `dc5d388d84c7`  |
| 2612   | Layout 1             | `dc5d388d84c7`  |
| 2606   | Layout 1             | `dc5d388d84c7`  |
| 2602   | Layout 1             | `dc5d388d84c7`  |
| 2601   | Layout 1             | `dc5d388d84c7`  |
| 2592   | Layout 1             | `dc5d388d84c7`  |
| 2583   | Layout 1             | `dc5d388d84c7`  |
| 2575   | Layout 1             | `dc5d388d84c7`  |
| 2567   | Layout 1             | `dc5d388d84c7`  |
| 2560   | Layout 1             | `dc5d388d84c7`  |
| 2553   | Layout 1             | `dc5d388d84c7`  |
| 2545   | Layout 1             | `dc5d388d84c7`  |
| 2538   | Layout 1             | `dc5d388d84c7`  |
| 2529   | Layout 1             | `dc5d388d84c7`  |
| 2519   | Layout 1             | `dc5d388d84c7`  |
| 2513   | Layout 1             | `dc5d388d84c7`  |
| 2510   | Layout 1             | `dc5d388d84c7`  |
| 2507   | Layout 1             | `dc5d388d84c7`  |
| 2503   | Layout 1             | `dc5d388d84c7`  |
| 2498   | Layout 1             | `dc5d388d84c7`  |
| 2492   | Layout 1             | `dc5d388d84c7`  |
| 2487   | Layout 1             | `dc5d388d84c7`  |
| 2480   | Layout 1             | `dc5d388d84c7`  |
| 2474   | Layout 1             | `dc5d388d84c7`  |
| 2468   | Layout 1             | `dc5d388d84c7`  |
| 2460   | Layout 1             | `dc5d388d84c7`  |
| 2453   | Layout 1             | `dc5d388d84c7`  |
| 2444   | Layout 1             | `dc5d388d84c7`  |
| 2438   | Layout 1             | `dc5d388d84c7`  |
| 2434   | Layout 1             | `dc5d388d84c7`  |
| 2429   | Layout 1             | `dc5d388d84c7`  |
| 2421   | Layout 1             | `dc5d388d84c7`  |
| 2414   | Layout 1             | `dc5d388d84c7`  |
| 2407   | Layout 1             | `dc5d388d84c7`  |
| 2401   | Layout 1             | `dc5d388d84c7`  |
| 2397   | Layout 1             | `dc5d388d84c7`  |
| 2393   | Layout 1             | `dc5d388d84c7`  |
| 2384   | Layout 1             | `dc5d388d84c7`  |
| 2378   | Layout 1             | `dc5d388d84c7`  |
| 2372   | Layout 1             | `dc5d388d84c7`  |
| 2358   | Layout 1             | `dc5d388d84c7`  |
| 2352   | Layout 1             | `dc5d388d84c7`  |
| 2347   | Layout 1             | `dc5d388d84c7`  |
| 2343   | Layout 1             | `dc5d388d84c7`  |
| 2335   | Layout 1             | `dc5d388d84c7`  |
| 2327   | Layout 1             | `dc5d388d84c7`  |
| 2324   | Layout 1             | `dc5d388d84c7`  |
| 2319   | Layout 1             | `dc5d388d84c7`  |
| 2313   | Layout 1             | `dc5d388d84c7`  |
| 2308   | Layout 1             | `dc5d388d84c7`  |
| 2302   | Layout 1             | `dc5d388d84c7`  |
| 2295   | Layout 1             | `dc5d388d84c7`  |
| 2290   | Layout 1             | `dc5d388d84c7`  |
| 2284   | Layout 1             | `dc5d388d84c7`  |
| 2276   | Layout 1             | `dc5d388d84c7`  |
| 2269   | Layout 1             | `dc5d388d84c7`  |
| 2259   | Layout 1             | `dc5d388d84c7`  |
| 2250   | Layout 1             | `dc5d388d84c7`  |
| 2243   | Layout 1             | `dc5d388d84c7`  |
| 2235   | Layout 1             | `dc5d388d84c7`  |
| 2229   | Layout 1             | `dc5d388d84c7`  |
| 2224   | Layout 1             | `dc5d388d84c7`  |
| 2218   | Layout 1             | `dc5d388d84c7`  |
| 2215   | Layout 1             | `dc5d388d84c7`  |
| 2207   | Layout 1             | `dc5d388d84c7`  |
| 2203   | Layout 1             | `dc5d388d84c7`  |
| 2196   | Layout 1             | `dc5d388d84c7`  |
| 2192   | Layout 1             | `dc5d388d84c7`  |
| 2189   | Layout 1             | `dc5d388d84c7`  |
| 2183   | Layout 1             | `dc5d388d84c7`  |
| 2179   | Layout 1             | `dc5d388d84c7`  |
| 2171   | Layout 1             | `dc5d388d84c7`  |
| 2163   | Layout 1             | `dc5d388d84c7`  |
| 2156   | Layout 1             | `dc5d388d84c7`  |
| 2151   | Layout 1             | `dc5d388d84c7`  |
| 2147   | Layout 1             | `dc5d388d84c7`  |
| 2142   | Layout 1             | `dc5d388d84c7`  |
| 2138   | Layout 1             | `dc5d388d84c7`  |
| 2134   | Layout 1             | `dc5d388d84c7`  |
| 2130   | Layout 1             | `dc5d388d84c7`  |
| 2122   | Layout 1             | `dc5d388d84c7`  |
| 2107   | Layout 1             | `dc5d388d84c7`  |
| 2098   | Layout 1             | `dc5d388d84c7`  |
| 2089   | Layout 1             | `dc5d388d84c7`  |
| 2081   | Layout 1             | `dc5d388d84c7`  |
| 2073   | Layout 1             | `dc5d388d84c7`  |
| 2067   | Layout 1             | `dc5d388d84c7`  |
| 2063   | Layout 1             | `dc5d388d84c7`  |
| 2059   | Layout 1             | `dc5d388d84c7`  |
| 2052   | Layout 1             | `dc5d388d84c7`  |
| 2044   | Layout 1             | `dc5d388d84c7`  |
| 2039   | Layout 1             | `dc5d388d84c7`  |
| 2032   | Layout 1             | `dc5d388d84c7`  |
| 2025   | Layout 1             | `dc5d388d84c7`  |
| 2011   | Layout 1             | `dc5d388d84c7`  |
| 2005   | Layout 1             | `dc5d388d84c7`  |
| 2000   | Layout 1             | `dc5d388d84c7`  |
| 1996   | Layout 1             | `dc5d388d84c7`  |
| 1991   | Layout 1             | `dc5d388d84c7`  |
| 1985   | Layout 1             | `dc5d388d84c7`  |
| 1980   | Layout 1             | `dc5d388d84c7`  |
| 1969   | Layout 1             | `dc5d388d84c7`  |
| 1964   | Layout 1             | `dc5d388d84c7`  |
| 1958   | Layout 1             | `dc5d388d84c7`  |
| 1950   | Layout 1             | `dc5d388d84c7`  |
| 1945   | Layout 1             | `dc5d388d84c7`  |
| 1937   | Layout 1             | `dc5d388d84c7`  |
| 1933   | Layout 1             | `dc5d388d84c7`  |
| 1927   | Layout 1             | `dc5d388d84c7`  |
| 1921   | Layout 1             | `dc5d388d84c7`  |
| 1914   | Layout 1             | `dc5d388d84c7`  |
| 1908   | Layout 1             | `dc5d388d84c7`  |
| 1897   | Layout 1             | `dc5d388d84c7`  |
| 1892   | Layout 1             | `dc5d388d84c7`  |
| 1886   | Layout 1             | `dc5d388d84c7`  |
| 1881   | Layout 1             | `dc5d388d84c7`  |
| 1871   | Layout 1             | `dc5d388d84c7`  |
| 1866   | Layout 1             | `dc5d388d84c7`  |
| 1862   | Layout 1             | `dc5d388d84c7`  |
| 1854   | Layout 1             | `dc5d388d84c7`  |
| 1846   | Layout 1             | `dc5d388d84c7`  |
| 1838   | Layout 1             | `dc5d388d84c7`  |
| 1832   | Layout 1             | `dc5d388d84c7`  |
| 1826   | Layout 1             | `dc5d388d84c7`  |
| 1822   | Layout 1             | `dc5d388d84c7`  |
| 1818   | Layout 1             | `dc5d388d84c7`  |
| 1804   | Layout 1             | `dc5d388d84c7`  |
| 1794   | Layout 1             | `dc5d388d84c7`  |
| 1790   | Layout 1             | `dc5d388d84c7`  |
| 1784   | Layout 1             | `dc5d388d84c7`  |
| 1774   | Layout 1             | `dc5d388d84c7`  |
| 1771   | Layout 1             | `dc5d388d84c7`  |
| 1762   | Layout 1             | `dc5d388d84c7`  |
| 1759   | Layout 1             | `dc5d388d84c7`  |
| 1754   | Layout 1             | `dc5d388d84c7`  |
| 1749   | Layout 1             | `dc5d388d84c7`  |
| 1743   | Layout 1             | `dc5d388d84c7`  |
| 1737   | Layout 1             | `dc5d388d84c7`  |
| 1731   | Layout 1             | `dc5d388d84c7`  |
| 1725   | Layout 1             | `dc5d388d84c7`  |
| 1717   | Layout 1             | `dc5d388d84c7`  |
| 1710   | Layout 1             | `dc5d388d84c7`  |
| 1704   | Layout 1             | `dc5d388d84c7`  |
| 1698   | Layout 1             | `dc5d388d84c7`  |
| 1690   | Layout 1             | `dc5d388d84c7`  |
| 1685   | Layout 1             | `dc5d388d84c7`  |
| 1680   | Layout 1             | `dc5d388d84c7`  |
| 1674   | Layout 1             | `dc5d388d84c7`  |
| 1668   | Layout 1             | `dc5d388d84c7`  |
| 1659   | Layout 1             | `dc5d388d84c7`  |
| 1649   | Layout 1             | `dc5d388d84c7`  |
| 1642   | Layout 1             | `dc5d388d84c7`  |
| 1636   | Layout 1             | `dc5d388d84c7`  |
| 1628   | Layout 1             | `dc5d388d84c7`  |
| 1622   | Layout 1             | `dc5d388d84c7`  |
| 1614   | Layout 1             | `dc5d388d84c7`  |
| 1608   | Layout 1             | `dc5d388d84c7`  |
| 1602   | Layout 1             | `dc5d388d84c7`  |
| 1598   | Layout 1             | `dc5d388d84c7`  |
| 1594   | Layout 1             | `dc5d388d84c7`  |
| 1590   | Layout 1             | `dc5d388d84c7`  |
| 1587   | Layout 1             | `dc5d388d84c7`  |
| 1584   | Layout 1             | `dc5d388d84c7`  |
| 1579   | Layout 1             | `dc5d388d84c7`  |
| 1572   | Layout 1             | `dc5d388d84c7`  |
| 1565   | Layout 1             | `dc5d388d84c7`  |
| 1559   | Layout 1             | `dc5d388d84c7`  |
| 1554   | Layout 1             | `dc5d388d84c7`  |
| 1547   | Layout 1             | `dc5d388d84c7`  |
| 1537   | Layout 1             | `dc5d388d84c7`  |
| 1529   | Layout 1             | `dc5d388d84c7`  |
| 1524   | Layout 1             | `dc5d388d84c7`  |
| 1519   | Layout 1             | `dc5d388d84c7`  |
| 1509   | Layout 1             | `dc5d388d84c7`  |
| 1506   | Layout 1             | `dc5d388d84c7`  |
| 1504   | Layout 1             | `dc5d388d84c7`  |
| 1500   | Layout 1             | `dc5d388d84c7`  |
| 1493   | Layout 1             | `dc5d388d84c7`  |
| 1489   | Layout 1             | `dc5d388d84c7`  |
| 1485   | Layout 1             | `dc5d388d84c7`  |
| 1481   | Layout 1             | `dc5d388d84c7`  |
| 1474   | Layout 1             | `dc5d388d84c7`  |
| 1466   | Layout 1             | `dc5d388d84c7`  |
| 1462   | Layout 1             | `dc5d388d84c7`  |
| 1459   | Layout 1             | `dc5d388d84c7`  |
| 1453   | Layout 1             | `dc5d388d84c7`  |
| 1450   | Layout 1             | `dc5d388d84c7`  |
| 1445   | Layout 1             | `dc5d388d84c7`  |
| 1439   | Layout 1             | `dc5d388d84c7`  |
| 1433   | Layout 1             | `dc5d388d84c7`  |
| 1430   | Layout 1             | `dc5d388d84c7`  |
| 1426   | Layout 1             | `dc5d388d84c7`  |
| 1421   | Layout 1             | `dc5d388d84c7`  |
| 1417   | Layout 1             | `dc5d388d84c7`  |
| 1416   | Layout 1             | `dc5d388d84c7`  |
| 1409   | Layout 1             | `dc5d388d84c7`  |
| 1405   | Layout 1             | `dc5d388d84c7`  |
| 1401   | Layout 1             | `dc5d388d84c7`  |
| 1396   | Layout 1             | `dc5d388d84c7`  |
| 1391   | Layout 1             | `dc5d388d84c7`  |
| 1390   | Layout 1             | `dc5d388d84c7`  |
| 1386   | Layout 1             | `dc5d388d84c7`  |
| 1381   | Layout 1             | `dc5d388d84c7`  |
| 1379   | Layout 1             | `dc5d388d84c7`  |
| 1372   | Layout 1             | `dc5d388d84c7`  |
| 1366   | Layout 1             | `dc5d388d84c7`  |
| 1364   | Layout 1             | `dc5d388d84c7`  |
| 1363   | Layout 1             | `dc5d388d84c7`  |
| 1360   | Layout 1             | `dc5d388d84c7`  |
| 1358   | Layout 1             | `dc5d388d84c7`  |
| 1355   | Layout 1             | `dc5d388d84c7`  |
| 1351   | Layout 1             | `dc5d388d84c7`  |
| 1348   | Layout 1             | `dc5d388d84c7`  |
| 1346   | Layout 1             | `dc5d388d84c7`  |
| 1341   | Layout 1             | `dc5d388d84c7`  |
| 1340   | Layout 1             | `dc5d388d84c7`  |
| 1338   | Layout 1             | `dc5d388d84c7`  |
| 1335   | Layout 1             | `dc5d388d84c7`  |
| 1333   | Layout 1             | `dc5d388d84c7`  |
| 1329   | Layout 1             | `dc5d388d84c7`  |
| 1327   | Layout 1             | `dc5d388d84c7`  |
| 1324   | Layout 1             | `dc5d388d84c7`  |
| 1321   | Layout 1             | `dc5d388d84c7`  |
| 1319   | Layout 1             | `dc5d388d84c7`  |
| 1318   | Layout 1             | `dc5d388d84c7`  |
| 1316   | Layout 1             | `dc5d388d84c7`  |
| 1313   | Layout 1             | `dc5d388d84c7`  |
| 1311   | Layout 1             | `dc5d388d84c7`  |
| 1309   | Layout 1             | `dc5d388d84c7`  |
| 1304   | Layout 1             | `dc5d388d84c7`  |
| 1292   | Layout 1             | `dc5d388d84c7`  |
| 1286   | Layout 1             | `dc5d388d84c7`  |
| 1280   | Layout 1             | `dc5d388d84c7`  |
| 1276   | No documented layout | `dc5d388d84c7`  |
| 1267   | No documented layout | `dc5d388d84c7`  |
| 1261   | No documented layout | `dc5d388d84c7`  |
| 1256   | No documented layout | `dc5d388d84c7`  |
| 1250   | No file              | `dc5d388d84c7`  |
| 1246   | No file              | `dc5d388d84c7`  |
| 1239   | No file              | `dc5d388d84c7`  |
| 1230   | No file              | `dc5d388d84c7`  |
| 1226   | No file              | `dc5d388d84c7`  |
| 1220   | No file              | `dc5d388d84c7`  |
| 1217   | No file              | `dc5d388d84c7`  |
| 1211   | No file              | `dc5d388d84c7`  |
| 1210   | No file              | `dc5d388d84c7`  |
| 1208   | No file              | `dc5d388d84c7`  |
| 1203   | No file              | `dc5d388d84c7`  |
| 1197   | No file              | `dc5d388d84c7`  |
| 1194   | No file              | `dc5d388d84c7`  |
| 1192   | No file              | `dc5d388d84c7`  |
| 1187   | No file              | `dc5d388d84c7`  |
| 1183   | No file              | `dc5d388d84c7`  |
| 1177   | No file              | `dc5d388d84c7`  |
| 1173   | No file              | `dc5d388d84c7`  |
| 1167   | No file              | `dc5d388d84c7`  |
| 1164   | No file              | `dc5d388d84c7`  |
| 1156   | No file              | `dc5d388d84c7`  |
| 1149   | No file              | `dc5d388d84c7`  |
| 1144   | No file              | `dc5d388d84c7`  |
| 1137   | No file              | `dc5d388d84c7`  |
| 1132   | No file              | `dc5d388d84c7`  |
| 1127   | No file              | `dc5d388d84c7`  |
| 1122   | No file              | `dc5d388d84c7`  |
| 1118   | No file              | `dc5d388d84c7`  |
| 1114   | No file              | `dc5d388d84c7`  |
| 1109   | No file              | `dc5d388d84c7`  |
| 1102   | No file              | `dc5d388d84c7`  |
| 1096   | No file              | `dc5d388d84c7`  |
| 1088   | No file              | `dc5d388d84c7`  |
| 1081   | No file              | `dc5d388d84c7`  |
| 1076   | No file              | `dc5d388d84c7`  |
| 1069   | No file              | `dc5d388d84c7`  |
| 1064   | No file              | `dc5d388d84c7`  |
| 1058   | No file              | `dc5d388d84c7`  |
| 1051   | No file              | `dc5d388d84c7`  |
| 1044   | No file              | `dc5d388d84c7`  |
| 1036   | No file              | `dc5d388d84c7`  |
| 1026   | No file              | `dc5d388d84c7`  |
| 1016   | No file              | `dc5d388d84c7`  |
| 1009   | No file              | `dc5d388d84c7`  |
| 1005   | No file              | `dc5d388d84c7`  |
| 1000   | No file              | `dc5d388d84c7`  |
| 998    | No file              | `dc5d388d84c7`  |
| 990    | No file              | `dc5d388d84c7`  |
| 979    | No file              | `dc5d388d84c7`  |
| 972    | No file              | `dc5d388d84c7`  |
| 963    | No file              | `dc5d388d84c7`  |
| 955    | No file              | `dc5d388d84c7`  |
| 946    | No file              | `dc5d388d84c7`  |
| 938    | No file              | `dc5d388d84c7`  |
| 927    | No file              | `dc5d388d84c7`  |
| 911    | No file              | `dc5d388d84c7`  |
| 904    | No file              | `dc5d388d84c7`  |
| 899    | No file              | `dc5d388d84c7`  |
| 894    | No file              | `dc5d388d84c7`  |
| 885    | No file              | `dc5d388d84c7`  |
| 879    | No file              | `dc5d388d84c7`  |
| 872    | No file              | `dc5d388d84c7`  |
| 864    | No file              | `dc5d388d84c7`  |
| 855    | No file              | `dc5d388d84c7`  |
| 853    | No file              | `dc5d388d84c7`  |
| 845    | No file              | `dc5d388d84c7`  |
| 837    | No file              | `dc5d388d84c7`  |
| 829    | No file              | `dc5d388d84c7`  |
| 822    | No file              | `dc5d388d84c7`  |
| 814    | No file              | `dc5d388d84c7`  |
| 805    | No file              | `dc5d388d84c7`  |
| 794    | No file              | `dc5d388d84c7`  |
| 787    | No file              | `dc5d388d84c7`  |
| 780    | No file              | `dc5d388d84c7`  |
| 771    | No file              | `dc5d388d84c7`  |
| 760    | No file              | `dc5d388d84c7`  |
| 748    | No file              | `dc5d388d84c7`  |
| 741    | No file              | `dc5d388d84c7`  |
| 736    | No file              | `dc5d388d84c7`  |
| 731    | No file              | `dc5d388d84c7`  |
| 723    | No file              | `dc5d388d84c7`  |
| 711    | No file              | `dc5d388d84c7`  |
| 707    | No file              | `dc5d388d84c7`  |
| 697    | No file              | `dc5d388d84c7`  |
| 689    | No file              | `dc5d388d84c7`  |
| 683    | No file              | `dc5d388d84c7`  |
| 678    | No file              | `dc5d388d84c7`  |
| 670    | No file              | `dc5d388d84c7`  |
| 661    | No file              | `dc5d388d84c7`  |
| 656    | No file              | `dc5d388d84c7`  |
| 652    | No file              | `dc5d388d84c7`  |
| 643    | No file              | `dc5d388d84c7`  |
| 637    | No file              | `dc5d388d84c7`  |
| 630    | No file              | `dc5d388d84c7`  |
| 627    | No file              | `dc5d388d84c7`  |
| 621    | No file              | `dc5d388d84c7`  |
| 617    | No file              | `dc5d388d84c7`  |
| 615    | No file              | `dc5d388d84c7`  |
| 606    | No file              | `dc5d388d84c7`  |
| 599    | No file              | `dc5d388d84c7`  |
| 592    | No file              | `dc5d388d84c7`  |
| 586    | No file              | `dc5d388d84c7`  |
| 577    | No file              | `dc5d388d84c7`  |
| 569    | No file              | `dc5d388d84c7`  |
| 561    | No file              | `dc5d388d84c7`  |
| 554    | No file              | `dc5d388d84c7`  |
| 542    | No file              | `dc5d388d84c7`  |
| 532    | No file              | `dc5d388d84c7`  |
| 531    | No file              | `dc5d388d84c7`  |
| 526    | No file              | `dc5d388d84c7`  |
| 521    | No file              | `dc5d388d84c7`  |
| 517    | No file              | `dc5d388d84c7`  |
| 510    | No file              | `dc5d388d84c7`  |
| 508    | No file              | `dc5d388d84c7`  |
| 504    | No file              | `dc5d388d84c7`  |
| 497    | No file              | `dc5d388d84c7`  |
| 491    | No file              | `dc5d388d84c7`  |
| 485    | No file              | `dc5d388d84c7`  |
| 478    | No file              | `dc5d388d84c7`  |
| 472    | No file              | `dc5d388d84c7`  |
| 466    | No file              | `dc5d388d84c7`  |
| 457    | No file              | `dc5d388d84c7`  |
| 452    | No file              | `dc5d388d84c7`  |
| 449    | No file              | `dc5d388d84c7`  |
| 435    | No file              | `dc5d388d84c7`  |

<!-- versions:end -->

## Companion Files

None. Character names come from LOC type 6, reward names from LOC type 0.

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `unknown_11` and `character_id` to u32, so `unknown_11` is a
character key too.

### File Layout

| Offset              | Type               | Field        | Notes                                                      |
| ------------------- | ------------------ | ------------ | ---------------------------------------------------------- |
| `+0x00`             | char[4]            | magic        | `PABR`                                                     |
| `+0x04`             | u32                | group_count  | `6` on client 3464, one group per boss                     |
| `+0x08`             | Group[group_count] | groups       | Variable size; the last ends where the string table starts |
| `groups+0x00`       | String Table       | string_table | Counted string table (`_common/pabr_strings.py`), UTF-16 image paths |
| `string_table+0x00` | u32                | table_start  | Offset of the string table                                 |
| `string_table+0x04` | u32                | zero         |                                                            |

### Group (variable: 4 bytes + entries)

| Offset  | Type                 | Field       | Notes              |
| ------- | -------------------- | ----------- | ------------------ |
| `+0x00` | u32                  | entry_count | `4` on every group |
| `+0x04` | Entry[entry_count]   | entries     | See Entry          |

### Entry (25 bytes)

| Offset  | Type | Field          | Notes                                                                  |
| ------- | ---- | -------------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | boss_key       | `boss_spawn.bss` key; the same on every entry of a group               |
| `+0x04` | u8   | level          | `0` to `3`, the second argument of `ToClient_bossSpawnOptionWrapper`   |
| `+0x05` | u16  | unknown_05     | `1` on every entry                                                     |
| `+0x07` | u16  | unknown_07     | Falls by 1 per level within a group (65308 to 65305 for Ferrid); see Open Questions |
| `+0x09` | u32  | reward_item_id | `getItemEnchantKey()`: the boss's Small, Medium, Large and Extra Large Reward |
| `+0x0D` | u32  | image          | String index: `getImagePath()`, relative to `ui_texture/`              |
| `+0x11` | u32  | unknown_11     | A character ID; equals `character_id` except on Khan and Gumiho & Duoksini |
| `+0x15` | u32  | character_id   | The boss character, LOC type 6                                        |

The groups on client 3464:

| Key | Boss              | character_id (levels 0 to 3) | Rewards          |
| --- | ----------------- | ---------------------------- | ---------------- |
| 1   | Ferrid            | 28856 to 28853               | 756210 to 756213 |
| 2   | Moghulis          | 29700 to 29697               | 756214 to 756217 |
| 3   | Giant Mudster     | 28852 to 28849               | 756206 to 756209 |
| 4   | Org               | 29696 to 29693               | 756275 to 756278 |
| 5   | Khan              | 23843 to 23840               | 756218 to 756221 |
| 8   | Gumiho & Duoksini | 27897, 27895, 27894, 29539   | 790880, 790877, 790878, 790879 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                      |
| `+0x04` | pstr[string_count] | strings      | Image paths; `image` indexes this list |

## Layout 2

`unknown_11` and `character_id` are u16.

### Entry (21 bytes)

| Offset  | Type | Field          | Notes                                                                  |
| ------- | ---- | -------------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | boss_key | |
| `+0x04` | u8   | level | |
| `+0x05` | u16  | unknown_05 | |
| `+0x07` | u16  | unknown_07 | |
| `+0x09` | u32  | reward_item_id | |
| `+0x0D` | u32  | image | |
| `+0x11` | u16  | unknown_11 | |
| `+0x13` | u16  | character_id | |

## Layout 1

On client 1784 the entry ends after `unknown_11`: it is 19 bytes and has no
`character_id`. Only the Entry differs from Layout 2.

### Entry (19 bytes)

| Offset  | Type | Field          | Notes                                                              |
| ------- | ---- | -------------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | boss_key       |                                                                    |
| `+0x04` | u8   | level          |                                                                    |
| `+0x05` | u16  | unknown_05     |                                                                    |
| `+0x07` | u16  | unknown_07     |                                                                    |
| `+0x09` | u32  | reward_item_id |                                                                    |
| `+0x0D` | u32  | image          |                                                                    |
| `+0x11` | u16  | unknown_11     | Key 4 holds 27198, 27197, 27196 and 27186, the Khan values of `unknown_11` on client 3473 |

Client 1784 has 4 groups (keys 1 to 4) of 4 entries.

## Notes

- `unknown_11` on Khan is 27198, 27197, 27196 and 27186, a "Khan" with the model
  `monster/partyleader/ocean_bellj_boss_ghost`, while `character_id` is the
  Khan of `monster/m0423_ocean_boss_junior_boss`. On Gumiho & Duoksini
  `unknown_11` is the `monster/guildraidboss/mainreward_guildraid` character
  and `character_id` the nine-tailed fox (`m0498_ninetailedfox_guildraid`).
- The string table has one image per group, in group order; the client
  ships more `GuildBoss_Renewal_*` images (`Gamos`) than the file uses.
- The window prints the level with `LUA_GUILD_BOSSSUMON_DIFFICULTYCOUNT`.

## Open Questions

### unknown_07

Two runs of values: 65301 to 65316 on Ferrid, Giant Mudster and Khan, and
62810 to 62856 on Moghulis, Org and Gumiho & Duoksini, falling by 1 per
level. They are not character IDs or `guildquest.dbss` keys, and the four
checked in LOC (65308, 62856, 65316, 62813) only match unrelated type 0
item names.

### unknown_11

A character ID that equals `character_id` on four of the six bosses. On
Khan and Gumiho & Duoksini it is a different character (a party leader
ghost, a main reward object), which may be the character the summon places
first, but no Lua call names it.
