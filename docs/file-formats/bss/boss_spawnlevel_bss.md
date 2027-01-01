# `boss_spawnlevel.bss` Format

## Purpose

The difficulty levels of the Guild Boss Summon window
(`panel_guild_bosssummon_all`): per guild boss, one entry per level
with the summon skill, the reward item, the window image and the boss character. The window
reads an entry through `ToClient_bossSpawnOptionWrapper(bossKey, level)`
(`getImagePath()`, `getItemEnchantKey()`). The boss key is the key of
[`boss_spawn.bss`](boss_spawn_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes | Records           | Row bytes |
| ------ | -------------- | --------------------- | ----- | ----------------- | --------- |
| 4      | 3561 and later | `boss_spawnlevel.bss` | 1,166 | 6 Group, 24 Entry | 25        |
| 3      | 3412 to 3537   | `boss_spawnlevel.bss` | 1,070 | 24 Entry, 6 Group | 21        |
| 2      | 1280 to 3402   | `boss_spawnlevel.bss` | 841   | 20 Entry, 5 Group | 19        |
| 1      | 1256 to 1276   | `boss_spawnlevel.bss` | 586   | 16 Entry, 4 Group | 17        |

| Layout | File                  | Known            | Unknown    |
| ------ | --------------------- | ---------------- | ---------- |
| 4      | `boss_spawnlevel.bss` | 1,166 B (100.0%) | 0 B (0.0%) |
| 3      | `boss_spawnlevel.bss` | 1,070 B (100.0%) | 0 B (0.0%) |
| 2      | `boss_spawnlevel.bss` | 841 B (100.0%)   | 0 B (0.0%) |
| 1      | `boss_spawnlevel.bss` | 586 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `3b91aa73507b`  |
| 3561   | Layout 4 | `3b91aa73507b`  |
| 3537   | Layout 3 | `3b91aa73507b`  |
| 3483   | Layout 3 | `3b91aa73507b`  |
| 3482   | Layout 3 | `3b91aa73507b`  |
| 3474   | Layout 3 | `3b91aa73507b`  |
| 3473   | Layout 3 | `3b91aa73507b`  |
| 3464   | Layout 3 | `3b91aa73507b`  |
| 3458   | Layout 3 | `3b91aa73507b`  |
| 3454   | Layout 3 | `3b91aa73507b`  |
| 3444   | Layout 3 | `3b91aa73507b`  |
| 3435   | Layout 3 | `3b91aa73507b`  |
| 3426   | Layout 3 | `3b91aa73507b`  |
| 3418   | Layout 3 | `3b91aa73507b`  |
| 3412   | Layout 3 | `3b91aa73507b`  |
| 3402   | Layout 2 | `3b91aa73507b`  |
| 3396   | Layout 2 | `3b91aa73507b`  |
| 3387   | Layout 2 | `3b91aa73507b`  |
| 3381   | Layout 2 | `3b91aa73507b`  |
| 3373   | Layout 2 | `3b91aa73507b`  |
| 3364   | Layout 2 | `3b91aa73507b`  |
| 3356   | Layout 2 | `3b91aa73507b`  |
| 3349   | Layout 2 | `3b91aa73507b`  |
| 3342   | Layout 2 | `3b91aa73507b`  |
| 3335   | Layout 2 | `3b91aa73507b`  |
| 3326   | Layout 2 | `3b91aa73507b`  |
| 3321   | Layout 2 | `3b91aa73507b`  |
| 3314   | Layout 2 | `3b91aa73507b`  |
| 3303   | Layout 2 | `3b91aa73507b`  |
| 3302   | Layout 2 | `3b91aa73507b`  |
| 3293   | Layout 2 | `3b91aa73507b`  |
| 3283   | Layout 2 | `3b91aa73507b`  |
| 3275   | Layout 2 | `3b91aa73507b`  |
| 3267   | Layout 2 | `3b91aa73507b`  |
| 3258   | Layout 2 | `3b91aa73507b`  |
| 3251   | Layout 2 | `3b91aa73507b`  |
| 3242   | Layout 2 | `3b91aa73507b`  |
| 3235   | Layout 2 | `3b91aa73507b`  |
| 3229   | Layout 2 | `3b91aa73507b`  |
| 3212   | Layout 2 | `3b91aa73507b`  |
| 3203   | Layout 2 | `3b91aa73507b`  |
| 3193   | Layout 2 | `3b91aa73507b`  |
| 3186   | Layout 2 | `3b91aa73507b`  |
| 3177   | Layout 2 | `3b91aa73507b`  |
| 3169   | Layout 2 | `3b91aa73507b`  |
| 3158   | Layout 2 | `3b91aa73507b`  |
| 3151   | Layout 2 | `3b91aa73507b`  |
| 3144   | Layout 2 | `3b91aa73507b`  |
| 3133   | Layout 2 | `3b91aa73507b`  |
| 3125   | Layout 2 | `3b91aa73507b`  |
| 3118   | Layout 2 | `3b91aa73507b`  |
| 3111   | Layout 2 | `3b91aa73507b`  |
| 3103   | Layout 2 | `3b91aa73507b`  |
| 3095   | Layout 2 | `3b91aa73507b`  |
| 3086   | Layout 2 | `3b91aa73507b`  |
| 3072   | Layout 2 | `3b91aa73507b`  |
| 3062   | Layout 2 | `3b91aa73507b`  |
| 3052   | Layout 2 | `3b91aa73507b`  |
| 3045   | Layout 2 | `3b91aa73507b`  |
| 3037   | Layout 2 | `3b91aa73507b`  |
| 3030   | Layout 2 | `3b91aa73507b`  |
| 3021   | Layout 2 | `3b91aa73507b`  |
| 3012   | Layout 2 | `3b91aa73507b`  |
| 3002   | Layout 2 | `3b91aa73507b`  |
| 2995   | Layout 2 | `3b91aa73507b`  |
| 2987   | Layout 2 | `3b91aa73507b`  |
| 2978   | Layout 2 | `3b91aa73507b`  |
| 2970   | Layout 2 | `3b91aa73507b`  |
| 2959   | Layout 2 | `3b91aa73507b`  |
| 2951   | Layout 2 | `3b91aa73507b`  |
| 2942   | Layout 2 | `3b91aa73507b`  |
| 2935   | Layout 2 | `3b91aa73507b`  |
| 2932   | Layout 2 | `3b91aa73507b`  |
| 2923   | Layout 2 | `3b91aa73507b`  |
| 2919   | Layout 2 | `3b91aa73507b`  |
| 2907   | Layout 2 | `3b91aa73507b`  |
| 2900   | Layout 2 | `3b91aa73507b`  |
| 2891   | Layout 2 | `3b91aa73507b`  |
| 2882   | Layout 2 | `3b91aa73507b`  |
| 2872   | Layout 2 | `3b91aa73507b`  |
| 2863   | Layout 2 | `3b91aa73507b`  |
| 2855   | Layout 2 | `3b91aa73507b`  |
| 2849   | Layout 2 | `3b91aa73507b`  |
| 2844   | Layout 2 | `3b91aa73507b`  |
| 2834   | Layout 2 | `3b91aa73507b`  |
| 2825   | Layout 2 | `3b91aa73507b`  |
| 2819   | Layout 2 | `3b91aa73507b`  |
| 2811   | Layout 2 | `3b91aa73507b`  |
| 2803   | Layout 2 | `3b91aa73507b`  |
| 2794   | Layout 2 | `3b91aa73507b`  |
| 2783   | Layout 2 | `3b91aa73507b`  |
| 2774   | Layout 2 | `3b91aa73507b`  |
| 2765   | Layout 2 | `3b91aa73507b`  |
| 2756   | Layout 2 | `3b91aa73507b`  |
| 2750   | Layout 2 | `3b91aa73507b`  |
| 2743   | Layout 2 | `3b91aa73507b`  |
| 2736   | Layout 2 | `3b91aa73507b`  |
| 2726   | Layout 2 | `3b91aa73507b`  |
| 2717   | Layout 2 | `3b91aa73507b`  |
| 2709   | Layout 2 | `3b91aa73507b`  |
| 2703   | Layout 2 | `3b91aa73507b`  |
| 2695   | Layout 2 | `3b91aa73507b`  |
| 2684   | Layout 2 | `3b91aa73507b`  |
| 2672   | Layout 2 | `3b91aa73507b`  |
| 2665   | Layout 2 | `3b91aa73507b`  |
| 2657   | Layout 2 | `3b91aa73507b`  |
| 2649   | Layout 2 | `3b91aa73507b`  |
| 2644   | Layout 2 | `3b91aa73507b`  |
| 2637   | Layout 2 | `3b91aa73507b`  |
| 2629   | Layout 2 | `3b91aa73507b`  |
| 2619   | Layout 2 | `3b91aa73507b`  |
| 2612   | Layout 2 | `3b91aa73507b`  |
| 2606   | Layout 2 | `3b91aa73507b`  |
| 2602   | Layout 2 | `3b91aa73507b`  |
| 2601   | Layout 2 | `3b91aa73507b`  |
| 2592   | Layout 2 | `3b91aa73507b`  |
| 2583   | Layout 2 | `3b91aa73507b`  |
| 2575   | Layout 2 | `3b91aa73507b`  |
| 2567   | Layout 2 | `3b91aa73507b`  |
| 2560   | Layout 2 | `3b91aa73507b`  |
| 2553   | Layout 2 | `3b91aa73507b`  |
| 2545   | Layout 2 | `3b91aa73507b`  |
| 2538   | Layout 2 | `3b91aa73507b`  |
| 2529   | Layout 2 | `3b91aa73507b`  |
| 2519   | Layout 2 | `3b91aa73507b`  |
| 2513   | Layout 2 | `3b91aa73507b`  |
| 2510   | Layout 2 | `3b91aa73507b`  |
| 2507   | Layout 2 | `3b91aa73507b`  |
| 2503   | Layout 2 | `3b91aa73507b`  |
| 2498   | Layout 2 | `3b91aa73507b`  |
| 2492   | Layout 2 | `3b91aa73507b`  |
| 2487   | Layout 2 | `3b91aa73507b`  |
| 2480   | Layout 2 | `3b91aa73507b`  |
| 2474   | Layout 2 | `3b91aa73507b`  |
| 2468   | Layout 2 | `3b91aa73507b`  |
| 2460   | Layout 2 | `3b91aa73507b`  |
| 2453   | Layout 2 | `3b91aa73507b`  |
| 2444   | Layout 2 | `3b91aa73507b`  |
| 2438   | Layout 2 | `3b91aa73507b`  |
| 2434   | Layout 2 | `3b91aa73507b`  |
| 2429   | Layout 2 | `3b91aa73507b`  |
| 2421   | Layout 2 | `3b91aa73507b`  |
| 2414   | Layout 2 | `3b91aa73507b`  |
| 2407   | Layout 2 | `3b91aa73507b`  |
| 2401   | Layout 2 | `3b91aa73507b`  |
| 2397   | Layout 2 | `3b91aa73507b`  |
| 2393   | Layout 2 | `3b91aa73507b`  |
| 2384   | Layout 2 | `3b91aa73507b`  |
| 2378   | Layout 2 | `3b91aa73507b`  |
| 2372   | Layout 2 | `3b91aa73507b`  |
| 2358   | Layout 2 | `3b91aa73507b`  |
| 2352   | Layout 2 | `3b91aa73507b`  |
| 2347   | Layout 2 | `3b91aa73507b`  |
| 2343   | Layout 2 | `3b91aa73507b`  |
| 2335   | Layout 2 | `3b91aa73507b`  |
| 2327   | Layout 2 | `3b91aa73507b`  |
| 2324   | Layout 2 | `3b91aa73507b`  |
| 2319   | Layout 2 | `3b91aa73507b`  |
| 2313   | Layout 2 | `3b91aa73507b`  |
| 2308   | Layout 2 | `3b91aa73507b`  |
| 2302   | Layout 2 | `3b91aa73507b`  |
| 2295   | Layout 2 | `3b91aa73507b`  |
| 2290   | Layout 2 | `3b91aa73507b`  |
| 2284   | Layout 2 | `3b91aa73507b`  |
| 2276   | Layout 2 | `3b91aa73507b`  |
| 2269   | Layout 2 | `3b91aa73507b`  |
| 2259   | Layout 2 | `3b91aa73507b`  |
| 2250   | Layout 2 | `3b91aa73507b`  |
| 2243   | Layout 2 | `3b91aa73507b`  |
| 2235   | Layout 2 | `3b91aa73507b`  |
| 2229   | Layout 2 | `3b91aa73507b`  |
| 2224   | Layout 2 | `3b91aa73507b`  |
| 2218   | Layout 2 | `3b91aa73507b`  |
| 2215   | Layout 2 | `3b91aa73507b`  |
| 2207   | Layout 2 | `3b91aa73507b`  |
| 2203   | Layout 2 | `3b91aa73507b`  |
| 2196   | Layout 2 | `3b91aa73507b`  |
| 2192   | Layout 2 | `3b91aa73507b`  |
| 2189   | Layout 2 | `3b91aa73507b`  |
| 2183   | Layout 2 | `3b91aa73507b`  |
| 2179   | Layout 2 | `3b91aa73507b`  |
| 2171   | Layout 2 | `3b91aa73507b`  |
| 2163   | Layout 2 | `3b91aa73507b`  |
| 2156   | Layout 2 | `3b91aa73507b`  |
| 2151   | Layout 2 | `3b91aa73507b`  |
| 2147   | Layout 2 | `3b91aa73507b`  |
| 2142   | Layout 2 | `3b91aa73507b`  |
| 2138   | Layout 2 | `3b91aa73507b`  |
| 2134   | Layout 2 | `3b91aa73507b`  |
| 2130   | Layout 2 | `3b91aa73507b`  |
| 2122   | Layout 2 | `3b91aa73507b`  |
| 2107   | Layout 2 | `3b91aa73507b`  |
| 2098   | Layout 2 | `3b91aa73507b`  |
| 2089   | Layout 2 | `3b91aa73507b`  |
| 2081   | Layout 2 | `3b91aa73507b`  |
| 2073   | Layout 2 | `3b91aa73507b`  |
| 2067   | Layout 2 | `3b91aa73507b`  |
| 2063   | Layout 2 | `3b91aa73507b`  |
| 2059   | Layout 2 | `3b91aa73507b`  |
| 2052   | Layout 2 | `3b91aa73507b`  |
| 2044   | Layout 2 | `3b91aa73507b`  |
| 2039   | Layout 2 | `3b91aa73507b`  |
| 2032   | Layout 2 | `3b91aa73507b`  |
| 2025   | Layout 2 | `3b91aa73507b`  |
| 2011   | Layout 2 | `3b91aa73507b`  |
| 2005   | Layout 2 | `3b91aa73507b`  |
| 2000   | Layout 2 | `3b91aa73507b`  |
| 1996   | Layout 2 | `3b91aa73507b`  |
| 1991   | Layout 2 | `3b91aa73507b`  |
| 1985   | Layout 2 | `3b91aa73507b`  |
| 1980   | Layout 2 | `3b91aa73507b`  |
| 1969   | Layout 2 | `3b91aa73507b`  |
| 1964   | Layout 2 | `3b91aa73507b`  |
| 1958   | Layout 2 | `3b91aa73507b`  |
| 1950   | Layout 2 | `3b91aa73507b`  |
| 1945   | Layout 2 | `3b91aa73507b`  |
| 1937   | Layout 2 | `3b91aa73507b`  |
| 1933   | Layout 2 | `3b91aa73507b`  |
| 1927   | Layout 2 | `3b91aa73507b`  |
| 1921   | Layout 2 | `3b91aa73507b`  |
| 1914   | Layout 2 | `3b91aa73507b`  |
| 1908   | Layout 2 | `3b91aa73507b`  |
| 1897   | Layout 2 | `3b91aa73507b`  |
| 1892   | Layout 2 | `3b91aa73507b`  |
| 1886   | Layout 2 | `3b91aa73507b`  |
| 1881   | Layout 2 | `3b91aa73507b`  |
| 1871   | Layout 2 | `3b91aa73507b`  |
| 1866   | Layout 2 | `3b91aa73507b`  |
| 1862   | Layout 2 | `3b91aa73507b`  |
| 1854   | Layout 2 | `3b91aa73507b`  |
| 1846   | Layout 2 | `3b91aa73507b`  |
| 1838   | Layout 2 | `3b91aa73507b`  |
| 1832   | Layout 2 | `3b91aa73507b`  |
| 1826   | Layout 2 | `3b91aa73507b`  |
| 1822   | Layout 2 | `3b91aa73507b`  |
| 1818   | Layout 2 | `3b91aa73507b`  |
| 1804   | Layout 2 | `3b91aa73507b`  |
| 1794   | Layout 2 | `3b91aa73507b`  |
| 1790   | Layout 2 | `3b91aa73507b`  |
| 1784   | Layout 2 | `3b91aa73507b`  |
| 1774   | Layout 2 | `3b91aa73507b`  |
| 1771   | Layout 2 | `3b91aa73507b`  |
| 1762   | Layout 2 | `3b91aa73507b`  |
| 1759   | Layout 2 | `3b91aa73507b`  |
| 1754   | Layout 2 | `3b91aa73507b`  |
| 1749   | Layout 2 | `3b91aa73507b`  |
| 1743   | Layout 2 | `3b91aa73507b`  |
| 1737   | Layout 2 | `3b91aa73507b`  |
| 1731   | Layout 2 | `3b91aa73507b`  |
| 1725   | Layout 2 | `3b91aa73507b`  |
| 1717   | Layout 2 | `3b91aa73507b`  |
| 1710   | Layout 2 | `3b91aa73507b`  |
| 1704   | Layout 2 | `3b91aa73507b`  |
| 1698   | Layout 2 | `3b91aa73507b`  |
| 1690   | Layout 2 | `3b91aa73507b`  |
| 1685   | Layout 2 | `3b91aa73507b`  |
| 1680   | Layout 2 | `3b91aa73507b`  |
| 1674   | Layout 2 | `3b91aa73507b`  |
| 1668   | Layout 2 | `3b91aa73507b`  |
| 1659   | Layout 2 | `3b91aa73507b`  |
| 1649   | Layout 2 | `3b91aa73507b`  |
| 1642   | Layout 2 | `3b91aa73507b`  |
| 1636   | Layout 2 | `3b91aa73507b`  |
| 1628   | Layout 2 | `3b91aa73507b`  |
| 1622   | Layout 2 | `3b91aa73507b`  |
| 1614   | Layout 2 | `3b91aa73507b`  |
| 1608   | Layout 2 | `3b91aa73507b`  |
| 1602   | Layout 2 | `3b91aa73507b`  |
| 1598   | Layout 2 | `3b91aa73507b`  |
| 1594   | Layout 2 | `3b91aa73507b`  |
| 1590   | Layout 2 | `3b91aa73507b`  |
| 1587   | Layout 2 | `3b91aa73507b`  |
| 1584   | Layout 2 | `3b91aa73507b`  |
| 1579   | Layout 2 | `3b91aa73507b`  |
| 1572   | Layout 2 | `3b91aa73507b`  |
| 1565   | Layout 2 | `3b91aa73507b`  |
| 1559   | Layout 2 | `3b91aa73507b`  |
| 1554   | Layout 2 | `3b91aa73507b`  |
| 1547   | Layout 2 | `3b91aa73507b`  |
| 1537   | Layout 2 | `3b91aa73507b`  |
| 1529   | Layout 2 | `3b91aa73507b`  |
| 1524   | Layout 2 | `3b91aa73507b`  |
| 1519   | Layout 2 | `3b91aa73507b`  |
| 1509   | Layout 2 | `3b91aa73507b`  |
| 1506   | Layout 2 | `3b91aa73507b`  |
| 1504   | Layout 2 | `3b91aa73507b`  |
| 1500   | Layout 2 | `3b91aa73507b`  |
| 1493   | Layout 2 | `3b91aa73507b`  |
| 1489   | Layout 2 | `3b91aa73507b`  |
| 1485   | Layout 2 | `3b91aa73507b`  |
| 1481   | Layout 2 | `3b91aa73507b`  |
| 1474   | Layout 2 | `3b91aa73507b`  |
| 1466   | Layout 2 | `3b91aa73507b`  |
| 1462   | Layout 2 | `3b91aa73507b`  |
| 1459   | Layout 2 | `3b91aa73507b`  |
| 1453   | Layout 2 | `3b91aa73507b`  |
| 1450   | Layout 2 | `3b91aa73507b`  |
| 1445   | Layout 2 | `3b91aa73507b`  |
| 1439   | Layout 2 | `3b91aa73507b`  |
| 1433   | Layout 2 | `3b91aa73507b`  |
| 1430   | Layout 2 | `3b91aa73507b`  |
| 1426   | Layout 2 | `3b91aa73507b`  |
| 1421   | Layout 2 | `3b91aa73507b`  |
| 1417   | Layout 2 | `3b91aa73507b`  |
| 1416   | Layout 2 | `3b91aa73507b`  |
| 1409   | Layout 2 | `3b91aa73507b`  |
| 1405   | Layout 2 | `3b91aa73507b`  |
| 1401   | Layout 2 | `3b91aa73507b`  |
| 1396   | Layout 2 | `3b91aa73507b`  |
| 1391   | Layout 2 | `3b91aa73507b`  |
| 1390   | Layout 2 | `3b91aa73507b`  |
| 1386   | Layout 2 | `3b91aa73507b`  |
| 1381   | Layout 2 | `3b91aa73507b`  |
| 1379   | Layout 2 | `3b91aa73507b`  |
| 1372   | Layout 2 | `3b91aa73507b`  |
| 1366   | Layout 2 | `3b91aa73507b`  |
| 1364   | Layout 2 | `3b91aa73507b`  |
| 1363   | Layout 2 | `3b91aa73507b`  |
| 1360   | Layout 2 | `3b91aa73507b`  |
| 1358   | Layout 2 | `3b91aa73507b`  |
| 1355   | Layout 2 | `3b91aa73507b`  |
| 1351   | Layout 2 | `3b91aa73507b`  |
| 1348   | Layout 2 | `3b91aa73507b`  |
| 1346   | Layout 2 | `3b91aa73507b`  |
| 1341   | Layout 2 | `3b91aa73507b`  |
| 1340   | Layout 2 | `3b91aa73507b`  |
| 1338   | Layout 2 | `3b91aa73507b`  |
| 1335   | Layout 2 | `3b91aa73507b`  |
| 1333   | Layout 2 | `3b91aa73507b`  |
| 1329   | Layout 2 | `3b91aa73507b`  |
| 1327   | Layout 2 | `3b91aa73507b`  |
| 1324   | Layout 2 | `3b91aa73507b`  |
| 1321   | Layout 2 | `3b91aa73507b`  |
| 1319   | Layout 2 | `3b91aa73507b`  |
| 1318   | Layout 2 | `3b91aa73507b`  |
| 1316   | Layout 2 | `3b91aa73507b`  |
| 1313   | Layout 2 | `3b91aa73507b`  |
| 1311   | Layout 2 | `3b91aa73507b`  |
| 1309   | Layout 2 | `3b91aa73507b`  |
| 1304   | Layout 2 | `3b91aa73507b`  |
| 1292   | Layout 2 | `3b91aa73507b`  |
| 1286   | Layout 2 | `3b91aa73507b`  |
| 1280   | Layout 2 | `3b91aa73507b`  |
| 1276   | Layout 1 | `3b91aa73507b`  |
| 1267   | Layout 1 | `3b91aa73507b`  |
| 1261   | Layout 1 | `3b91aa73507b`  |
| 1256   | Layout 1 | `3b91aa73507b`  |
| 1250   | No file  | `3b91aa73507b`  |
| 1246   | No file  | `3b91aa73507b`  |
| 1239   | No file  | `3b91aa73507b`  |
| 1230   | No file  | `3b91aa73507b`  |
| 1226   | No file  | `3b91aa73507b`  |
| 1220   | No file  | `3b91aa73507b`  |
| 1217   | No file  | `3b91aa73507b`  |
| 1211   | No file  | `3b91aa73507b`  |
| 1210   | No file  | `3b91aa73507b`  |
| 1208   | No file  | `3b91aa73507b`  |
| 1203   | No file  | `3b91aa73507b`  |
| 1197   | No file  | `3b91aa73507b`  |
| 1194   | No file  | `3b91aa73507b`  |
| 1192   | No file  | `3b91aa73507b`  |
| 1187   | No file  | `3b91aa73507b`  |
| 1183   | No file  | `3b91aa73507b`  |
| 1177   | No file  | `3b91aa73507b`  |
| 1173   | No file  | `3b91aa73507b`  |
| 1167   | No file  | `3b91aa73507b`  |
| 1164   | No file  | `3b91aa73507b`  |
| 1156   | No file  | `3b91aa73507b`  |
| 1149   | No file  | `3b91aa73507b`  |
| 1144   | No file  | `3b91aa73507b`  |
| 1137   | No file  | `3b91aa73507b`  |
| 1132   | No file  | `3b91aa73507b`  |
| 1127   | No file  | `3b91aa73507b`  |
| 1122   | No file  | `3b91aa73507b`  |
| 1118   | No file  | `3b91aa73507b`  |
| 1114   | No file  | `3b91aa73507b`  |
| 1109   | No file  | `3b91aa73507b`  |
| 1102   | No file  | `3b91aa73507b`  |
| 1096   | No file  | `3b91aa73507b`  |
| 1088   | No file  | `3b91aa73507b`  |
| 1081   | No file  | `3b91aa73507b`  |
| 1076   | No file  | `3b91aa73507b`  |
| 1069   | No file  | `3b91aa73507b`  |
| 1064   | No file  | `3b91aa73507b`  |
| 1058   | No file  | `3b91aa73507b`  |
| 1051   | No file  | `3b91aa73507b`  |
| 1044   | No file  | `3b91aa73507b`  |
| 1036   | No file  | `3b91aa73507b`  |
| 1026   | No file  | `3b91aa73507b`  |
| 1016   | No file  | `3b91aa73507b`  |
| 1009   | No file  | `3b91aa73507b`  |
| 1005   | No file  | `3b91aa73507b`  |
| 1000   | No file  | `3b91aa73507b`  |
| 998    | No file  | `3b91aa73507b`  |
| 990    | No file  | `3b91aa73507b`  |
| 979    | No file  | `3b91aa73507b`  |
| 972    | No file  | `3b91aa73507b`  |
| 963    | No file  | `3b91aa73507b`  |
| 955    | No file  | `3b91aa73507b`  |
| 946    | No file  | `3b91aa73507b`  |
| 938    | No file  | `3b91aa73507b`  |
| 927    | No file  | `3b91aa73507b`  |
| 911    | No file  | `3b91aa73507b`  |
| 904    | No file  | `3b91aa73507b`  |
| 899    | No file  | `3b91aa73507b`  |
| 894    | No file  | `3b91aa73507b`  |
| 885    | No file  | `3b91aa73507b`  |
| 879    | No file  | `3b91aa73507b`  |
| 872    | No file  | `3b91aa73507b`  |
| 864    | No file  | `3b91aa73507b`  |
| 855    | No file  | `3b91aa73507b`  |
| 853    | No file  | `3b91aa73507b`  |
| 845    | No file  | `3b91aa73507b`  |
| 837    | No file  | `3b91aa73507b`  |
| 829    | No file  | `3b91aa73507b`  |
| 822    | No file  | `3b91aa73507b`  |
| 814    | No file  | `3b91aa73507b`  |
| 805    | No file  | `3b91aa73507b`  |
| 794    | No file  | `3b91aa73507b`  |
| 787    | No file  | `3b91aa73507b`  |
| 780    | No file  | `3b91aa73507b`  |
| 771    | No file  | `3b91aa73507b`  |
| 760    | No file  | `3b91aa73507b`  |
| 748    | No file  | `3b91aa73507b`  |
| 741    | No file  | `3b91aa73507b`  |
| 736    | No file  | `3b91aa73507b`  |
| 731    | No file  | `3b91aa73507b`  |
| 723    | No file  | `3b91aa73507b`  |
| 711    | No file  | `3b91aa73507b`  |
| 707    | No file  | `3b91aa73507b`  |
| 697    | No file  | `3b91aa73507b`  |
| 689    | No file  | `3b91aa73507b`  |
| 683    | No file  | `3b91aa73507b`  |
| 678    | No file  | `3b91aa73507b`  |
| 670    | No file  | `3b91aa73507b`  |
| 661    | No file  | `3b91aa73507b`  |
| 656    | No file  | `3b91aa73507b`  |
| 652    | No file  | `3b91aa73507b`  |
| 643    | No file  | `3b91aa73507b`  |
| 637    | No file  | `3b91aa73507b`  |
| 630    | No file  | `3b91aa73507b`  |
| 627    | No file  | `3b91aa73507b`  |
| 621    | No file  | `3b91aa73507b`  |
| 617    | No file  | `3b91aa73507b`  |
| 615    | No file  | `3b91aa73507b`  |
| 606    | No file  | `3b91aa73507b`  |
| 599    | No file  | `3b91aa73507b`  |
| 592    | No file  | `3b91aa73507b`  |
| 586    | No file  | `3b91aa73507b`  |
| 577    | No file  | `3b91aa73507b`  |
| 569    | No file  | `3b91aa73507b`  |
| 561    | No file  | `3b91aa73507b`  |
| 554    | No file  | `3b91aa73507b`  |
| 542    | No file  | `3b91aa73507b`  |
| 532    | No file  | `3b91aa73507b`  |
| 531    | No file  | `3b91aa73507b`  |
| 526    | No file  | `3b91aa73507b`  |
| 521    | No file  | `3b91aa73507b`  |
| 517    | No file  | `3b91aa73507b`  |
| 510    | No file  | `3b91aa73507b`  |
| 508    | No file  | `3b91aa73507b`  |
| 504    | No file  | `3b91aa73507b`  |
| 497    | No file  | `3b91aa73507b`  |
| 491    | No file  | `3b91aa73507b`  |
| 485    | No file  | `3b91aa73507b`  |
| 478    | No file  | `3b91aa73507b`  |
| 472    | No file  | `3b91aa73507b`  |
| 466    | No file  | `3b91aa73507b`  |
| 457    | No file  | `3b91aa73507b`  |
| 452    | No file  | `3b91aa73507b`  |
| 449    | No file  | `3b91aa73507b`  |
| 435    | No file  | `3b91aa73507b`  |

<!-- versions:end -->

## Companion Files

None. Character names come from LOC type 6, reward names from LOC type 0,
skill names from LOC type 10, else the Korean `skilltype.dbss` ones.

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `spawn_character_id` and `character_id` to u32.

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
| `+0x05` | u32  | skill_key      | The summon skill, `skill_no << 16 \| level`: 65308 to 65305 for Ferrid, level `1` on every entry |
| `+0x09` | u32  | reward_item_id | `getItemEnchantKey()`: the boss's Small, Medium, Large and Extra Large Reward |
| `+0x0D` | u32  | image          | String index: `getImagePath()`, relative to `ui_texture/`              |
| `+0x11` | u32  | spawn_character_id | The character the summon spawns. Equals `character_id` except on Khan and Gumiho & Duoksini |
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

## Layout 3

`spawn_character_id` and `character_id` are u16.

### Entry (21 bytes)

| Offset  | Type | Field          | Notes                                                                  |
| ------- | ---- | -------------- | ---------------------------------------------------------------------- |
| `+0x00` | u32  | boss_key | |
| `+0x04` | u8   | level | |
| `+0x05` | u32  | skill_key | |
| `+0x09` | u32  | reward_item_id | |
| `+0x0D` | u32  | image | |
| `+0x11` | u16  | spawn_character_id | |
| `+0x13` | u16  | character_id | |

## Layout 2

The entry ends after `spawn_character_id`, the only character in it. Only the
Entry differs from Layout 3.

### Entry (19 bytes)

| Offset  | Type | Field          | Notes                                                              |
| ------- | ---- | -------------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | boss_key       |                                                                    |
| `+0x04` | u8   | level          |                                                                    |
| `+0x05` | u32  | skill_key      |                                                                    |
| `+0x09` | u32  | reward_item_id |                                                                    |
| `+0x0D` | u32  | image          |                                                                    |
| `+0x11` | u16  | spawn_character_id | Key 4 holds 27198, 27197, 27196 and 27186, the Khan values of client 3473 |

Client 1784 has 4 groups of 4 entries: key 1 is the Giant Mudster (28852 to
28849), 2 Ferrid (28856 to 28853), 3 the Ancient Puturum (28860 to 28857) and
4 Khan.

## Layout 1

The entry has no character. Only the Entry differs from Layout 2.

### Entry (17 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u32  | boss_key       |       |
| `+0x04` | u8   | level          |       |
| `+0x05` | u32  | skill_key      |       |
| `+0x09` | u32  | reward_item_id |       |
| `+0x0D` | u32  | image          |       |

## Field Names

`skill_key` and `spawn_character_id` follow `BossSpawnSkillKey` and
`BossSpawnCharacterKey` of the `BossSpawn_Level` sheet of the version 1784
server datasheets. All 16 entries of the client 1784 file match the sheet on
both, and the game code of client 1784 reads them the same way.
`skilltype.dbss` names the skills after their entries: 65304 is `[길드 토벌] 거대
진흙 괴물 소형` (Guild Subjugation, Giant Mudster, small).

`character_id` came with client 3412. Up to client 3402 `spawn_character_id` is
the boss, so the handler takes the boss name from it there.

## Notes

- `spawn_character_id` on Khan is 27198, 27197, 27196 and 27186, a "Khan" with the model
  `monster/partyleader/ocean_bellj_boss_ghost`, while `character_id` is the
  Khan of `monster/m0423_ocean_boss_junior_boss`. On Gumiho & Duoksini
  `spawn_character_id` is the `monster/guildraidboss/mainreward_guildraid` character
  and `character_id` the nine-tailed fox (`m0498_ninetailedfox_guildraid`).
- The string table has one image per group, in group order; the client
  ships more `GuildBoss_Renewal_*` images (`Gamos`) than the file uses.
- The window prints the level with `LUA_GUILD_BOSSSUMON_DIFFICULTYCOUNT`.

## Open Questions

### Why the Entry Has Two Characters

On Khan and Gumiho & Duoksini `spawn_character_id` is not the boss of
`character_id` but a party leader ghost and a main reward object. What the
client does with `character_id` is not known. No Lua call names either.
