# `boss_spawn.bss` Format

## Purpose

The guild bosses of the Guild Boss Summon window
(`panel_guild_bosssummon_all`): one row per summonable boss with its spawn
key, the summon scroll pieces it costs, where it spawns, the spawn range and
the guild member grades that may summon it. The window reads a row through
`ToClient_bossSpawnList()` and, by `BossSpawnKey`, `ToClient_bossSpawnMaxCost`,
`ToClient_bossSpawnPosition` and `ToClient_bossSpawnRange`. The difficulty
levels with their reward and image are in
[`boss_spawnlevel.bss`](boss_spawnlevel_bss.md), which uses the same keys.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes | Records               | Row bytes |
| ------ | -------------- | ---------------- | ----- | --------------------- | --------- |
| 3      | 1426 and later | `boss_spawn.bss` | 278   | 6 Row                 | 43        |
| 2      | 1276 to 1421   | `boss_spawn.bss` | 136   | 4 Row                 | 29        |
| 1      | 1256 to 1267   | `boss_spawn.bss` | 33    | 1 Row, 1 String Table | 13        |

| Layout | File             | Known          | Unknown    |
| ------ | ---------------- | -------------- | ---------- |
| 3      | `boss_spawn.bss` | 278 B (100.0%) | 0 B (0.0%) |
| 2      | `boss_spawn.bss` | 136 B (100.0%) | 0 B (0.0%) |
| 1      | `boss_spawn.bss` | 33 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `d2b4470f823c`  |
| 3537   | Layout 3 | `d2b4470f823c`  |
| 3483   | Layout 3 | `d2b4470f823c`  |
| 3482   | Layout 3 | `d2b4470f823c`  |
| 3474   | Layout 3 | `d2b4470f823c`  |
| 3473   | Layout 3 | `d2b4470f823c`  |
| 3464   | Layout 3 | `d2b4470f823c`  |
| 3458   | Layout 3 | `d2b4470f823c`  |
| 3454   | Layout 3 | `d2b4470f823c`  |
| 3444   | Layout 3 | `d2b4470f823c`  |
| 3435   | Layout 3 | `d2b4470f823c`  |
| 3426   | Layout 3 | `d2b4470f823c`  |
| 3418   | Layout 3 | `d2b4470f823c`  |
| 3412   | Layout 3 | `d2b4470f823c`  |
| 3402   | Layout 3 | `d2b4470f823c`  |
| 3396   | Layout 3 | `d2b4470f823c`  |
| 3387   | Layout 3 | `d2b4470f823c`  |
| 3381   | Layout 3 | `d2b4470f823c`  |
| 3373   | Layout 3 | `d2b4470f823c`  |
| 3364   | Layout 3 | `d2b4470f823c`  |
| 3356   | Layout 3 | `d2b4470f823c`  |
| 3349   | Layout 3 | `d2b4470f823c`  |
| 3342   | Layout 3 | `d2b4470f823c`  |
| 3335   | Layout 3 | `d2b4470f823c`  |
| 3326   | Layout 3 | `d2b4470f823c`  |
| 3321   | Layout 3 | `d2b4470f823c`  |
| 3314   | Layout 3 | `d2b4470f823c`  |
| 3303   | Layout 3 | `d2b4470f823c`  |
| 3302   | Layout 3 | `d2b4470f823c`  |
| 3293   | Layout 3 | `d2b4470f823c`  |
| 3283   | Layout 3 | `d2b4470f823c`  |
| 3275   | Layout 3 | `d2b4470f823c`  |
| 3267   | Layout 3 | `d2b4470f823c`  |
| 3258   | Layout 3 | `d2b4470f823c`  |
| 3251   | Layout 3 | `d2b4470f823c`  |
| 3242   | Layout 3 | `d2b4470f823c`  |
| 3235   | Layout 3 | `d2b4470f823c`  |
| 3229   | Layout 3 | `d2b4470f823c`  |
| 3212   | Layout 3 | `d2b4470f823c`  |
| 3203   | Layout 3 | `d2b4470f823c`  |
| 3193   | Layout 3 | `d2b4470f823c`  |
| 3186   | Layout 3 | `d2b4470f823c`  |
| 3177   | Layout 3 | `d2b4470f823c`  |
| 3169   | Layout 3 | `d2b4470f823c`  |
| 3158   | Layout 3 | `d2b4470f823c`  |
| 3151   | Layout 3 | `d2b4470f823c`  |
| 3144   | Layout 3 | `d2b4470f823c`  |
| 3133   | Layout 3 | `d2b4470f823c`  |
| 3125   | Layout 3 | `d2b4470f823c`  |
| 3118   | Layout 3 | `d2b4470f823c`  |
| 3111   | Layout 3 | `d2b4470f823c`  |
| 3103   | Layout 3 | `d2b4470f823c`  |
| 3095   | Layout 3 | `d2b4470f823c`  |
| 3086   | Layout 3 | `d2b4470f823c`  |
| 3072   | Layout 3 | `d2b4470f823c`  |
| 3062   | Layout 3 | `d2b4470f823c`  |
| 3052   | Layout 3 | `d2b4470f823c`  |
| 3045   | Layout 3 | `d2b4470f823c`  |
| 3037   | Layout 3 | `d2b4470f823c`  |
| 3030   | Layout 3 | `d2b4470f823c`  |
| 3021   | Layout 3 | `d2b4470f823c`  |
| 3012   | Layout 3 | `d2b4470f823c`  |
| 3002   | Layout 3 | `d2b4470f823c`  |
| 2995   | Layout 3 | `d2b4470f823c`  |
| 2987   | Layout 3 | `d2b4470f823c`  |
| 2978   | Layout 3 | `d2b4470f823c`  |
| 2970   | Layout 3 | `d2b4470f823c`  |
| 2959   | Layout 3 | `d2b4470f823c`  |
| 2951   | Layout 3 | `d2b4470f823c`  |
| 2942   | Layout 3 | `d2b4470f823c`  |
| 2935   | Layout 3 | `d2b4470f823c`  |
| 2932   | Layout 3 | `d2b4470f823c`  |
| 2923   | Layout 3 | `d2b4470f823c`  |
| 2919   | Layout 3 | `d2b4470f823c`  |
| 2907   | Layout 3 | `d2b4470f823c`  |
| 2900   | Layout 3 | `d2b4470f823c`  |
| 2891   | Layout 3 | `d2b4470f823c`  |
| 2882   | Layout 3 | `d2b4470f823c`  |
| 2872   | Layout 3 | `d2b4470f823c`  |
| 2863   | Layout 3 | `d2b4470f823c`  |
| 2855   | Layout 3 | `d2b4470f823c`  |
| 2849   | Layout 3 | `d2b4470f823c`  |
| 2844   | Layout 3 | `d2b4470f823c`  |
| 2834   | Layout 3 | `d2b4470f823c`  |
| 2825   | Layout 3 | `d2b4470f823c`  |
| 2819   | Layout 3 | `d2b4470f823c`  |
| 2811   | Layout 3 | `d2b4470f823c`  |
| 2803   | Layout 3 | `d2b4470f823c`  |
| 2794   | Layout 3 | `d2b4470f823c`  |
| 2783   | Layout 3 | `d2b4470f823c`  |
| 2774   | Layout 3 | `d2b4470f823c`  |
| 2765   | Layout 3 | `d2b4470f823c`  |
| 2756   | Layout 3 | `d2b4470f823c`  |
| 2750   | Layout 3 | `d2b4470f823c`  |
| 2743   | Layout 3 | `d2b4470f823c`  |
| 2736   | Layout 3 | `d2b4470f823c`  |
| 2726   | Layout 3 | `d2b4470f823c`  |
| 2717   | Layout 3 | `d2b4470f823c`  |
| 2709   | Layout 3 | `d2b4470f823c`  |
| 2703   | Layout 3 | `d2b4470f823c`  |
| 2695   | Layout 3 | `d2b4470f823c`  |
| 2684   | Layout 3 | `d2b4470f823c`  |
| 2672   | Layout 3 | `d2b4470f823c`  |
| 2665   | Layout 3 | `d2b4470f823c`  |
| 2657   | Layout 3 | `d2b4470f823c`  |
| 2649   | Layout 3 | `d2b4470f823c`  |
| 2644   | Layout 3 | `d2b4470f823c`  |
| 2637   | Layout 3 | `d2b4470f823c`  |
| 2629   | Layout 3 | `d2b4470f823c`  |
| 2619   | Layout 3 | `d2b4470f823c`  |
| 2612   | Layout 3 | `d2b4470f823c`  |
| 2606   | Layout 3 | `d2b4470f823c`  |
| 2602   | Layout 3 | `d2b4470f823c`  |
| 2601   | Layout 3 | `d2b4470f823c`  |
| 2592   | Layout 3 | `d2b4470f823c`  |
| 2583   | Layout 3 | `d2b4470f823c`  |
| 2575   | Layout 3 | `d2b4470f823c`  |
| 2567   | Layout 3 | `d2b4470f823c`  |
| 2560   | Layout 3 | `d2b4470f823c`  |
| 2553   | Layout 3 | `d2b4470f823c`  |
| 2545   | Layout 3 | `d2b4470f823c`  |
| 2538   | Layout 3 | `d2b4470f823c`  |
| 2529   | Layout 3 | `d2b4470f823c`  |
| 2519   | Layout 3 | `d2b4470f823c`  |
| 2513   | Layout 3 | `d2b4470f823c`  |
| 2510   | Layout 3 | `d2b4470f823c`  |
| 2507   | Layout 3 | `d2b4470f823c`  |
| 2503   | Layout 3 | `d2b4470f823c`  |
| 2498   | Layout 3 | `d2b4470f823c`  |
| 2492   | Layout 3 | `d2b4470f823c`  |
| 2487   | Layout 3 | `d2b4470f823c`  |
| 2480   | Layout 3 | `d2b4470f823c`  |
| 2474   | Layout 3 | `d2b4470f823c`  |
| 2468   | Layout 3 | `d2b4470f823c`  |
| 2460   | Layout 3 | `d2b4470f823c`  |
| 2453   | Layout 3 | `d2b4470f823c`  |
| 2444   | Layout 3 | `d2b4470f823c`  |
| 2438   | Layout 3 | `d2b4470f823c`  |
| 2434   | Layout 3 | `d2b4470f823c`  |
| 2429   | Layout 3 | `d2b4470f823c`  |
| 2421   | Layout 3 | `d2b4470f823c`  |
| 2414   | Layout 3 | `d2b4470f823c`  |
| 2407   | Layout 3 | `d2b4470f823c`  |
| 2401   | Layout 3 | `d2b4470f823c`  |
| 2397   | Layout 3 | `d2b4470f823c`  |
| 2393   | Layout 3 | `d2b4470f823c`  |
| 2384   | Layout 3 | `d2b4470f823c`  |
| 2378   | Layout 3 | `d2b4470f823c`  |
| 2372   | Layout 3 | `d2b4470f823c`  |
| 2358   | Layout 3 | `d2b4470f823c`  |
| 2352   | Layout 3 | `d2b4470f823c`  |
| 2347   | Layout 3 | `d2b4470f823c`  |
| 2343   | Layout 3 | `d2b4470f823c`  |
| 2335   | Layout 3 | `d2b4470f823c`  |
| 2327   | Layout 3 | `d2b4470f823c`  |
| 2324   | Layout 3 | `d2b4470f823c`  |
| 2319   | Layout 3 | `d2b4470f823c`  |
| 2313   | Layout 3 | `d2b4470f823c`  |
| 2308   | Layout 3 | `d2b4470f823c`  |
| 2302   | Layout 3 | `d2b4470f823c`  |
| 2295   | Layout 3 | `d2b4470f823c`  |
| 2290   | Layout 3 | `d2b4470f823c`  |
| 2284   | Layout 3 | `d2b4470f823c`  |
| 2276   | Layout 3 | `d2b4470f823c`  |
| 2269   | Layout 3 | `d2b4470f823c`  |
| 2259   | Layout 3 | `d2b4470f823c`  |
| 2250   | Layout 3 | `d2b4470f823c`  |
| 2243   | Layout 3 | `d2b4470f823c`  |
| 2235   | Layout 3 | `d2b4470f823c`  |
| 2229   | Layout 3 | `d2b4470f823c`  |
| 2224   | Layout 3 | `d2b4470f823c`  |
| 2218   | Layout 3 | `d2b4470f823c`  |
| 2215   | Layout 3 | `d2b4470f823c`  |
| 2207   | Layout 3 | `d2b4470f823c`  |
| 2203   | Layout 3 | `d2b4470f823c`  |
| 2196   | Layout 3 | `d2b4470f823c`  |
| 2192   | Layout 3 | `d2b4470f823c`  |
| 2189   | Layout 3 | `d2b4470f823c`  |
| 2183   | Layout 3 | `d2b4470f823c`  |
| 2179   | Layout 3 | `d2b4470f823c`  |
| 2171   | Layout 3 | `d2b4470f823c`  |
| 2163   | Layout 3 | `d2b4470f823c`  |
| 2156   | Layout 3 | `d2b4470f823c`  |
| 2151   | Layout 3 | `d2b4470f823c`  |
| 2147   | Layout 3 | `d2b4470f823c`  |
| 2142   | Layout 3 | `d2b4470f823c`  |
| 2138   | Layout 3 | `d2b4470f823c`  |
| 2134   | Layout 3 | `d2b4470f823c`  |
| 2130   | Layout 3 | `d2b4470f823c`  |
| 2122   | Layout 3 | `d2b4470f823c`  |
| 2107   | Layout 3 | `d2b4470f823c`  |
| 2098   | Layout 3 | `d2b4470f823c`  |
| 2089   | Layout 3 | `d2b4470f823c`  |
| 2081   | Layout 3 | `d2b4470f823c`  |
| 2073   | Layout 3 | `d2b4470f823c`  |
| 2067   | Layout 3 | `d2b4470f823c`  |
| 2063   | Layout 3 | `d2b4470f823c`  |
| 2059   | Layout 3 | `d2b4470f823c`  |
| 2052   | Layout 3 | `d2b4470f823c`  |
| 2044   | Layout 3 | `d2b4470f823c`  |
| 2039   | Layout 3 | `d2b4470f823c`  |
| 2032   | Layout 3 | `d2b4470f823c`  |
| 2025   | Layout 3 | `d2b4470f823c`  |
| 2011   | Layout 3 | `d2b4470f823c`  |
| 2005   | Layout 3 | `d2b4470f823c`  |
| 2000   | Layout 3 | `d2b4470f823c`  |
| 1996   | Layout 3 | `d2b4470f823c`  |
| 1991   | Layout 3 | `d2b4470f823c`  |
| 1985   | Layout 3 | `d2b4470f823c`  |
| 1980   | Layout 3 | `d2b4470f823c`  |
| 1969   | Layout 3 | `d2b4470f823c`  |
| 1964   | Layout 3 | `d2b4470f823c`  |
| 1958   | Layout 3 | `d2b4470f823c`  |
| 1950   | Layout 3 | `d2b4470f823c`  |
| 1945   | Layout 3 | `d2b4470f823c`  |
| 1937   | Layout 3 | `d2b4470f823c`  |
| 1933   | Layout 3 | `d2b4470f823c`  |
| 1927   | Layout 3 | `d2b4470f823c`  |
| 1921   | Layout 3 | `d2b4470f823c`  |
| 1914   | Layout 3 | `d2b4470f823c`  |
| 1908   | Layout 3 | `d2b4470f823c`  |
| 1897   | Layout 3 | `d2b4470f823c`  |
| 1892   | Layout 3 | `d2b4470f823c`  |
| 1886   | Layout 3 | `d2b4470f823c`  |
| 1881   | Layout 3 | `d2b4470f823c`  |
| 1871   | Layout 3 | `d2b4470f823c`  |
| 1866   | Layout 3 | `d2b4470f823c`  |
| 1862   | Layout 3 | `d2b4470f823c`  |
| 1854   | Layout 3 | `d2b4470f823c`  |
| 1846   | Layout 3 | `d2b4470f823c`  |
| 1838   | Layout 3 | `d2b4470f823c`  |
| 1832   | Layout 3 | `d2b4470f823c`  |
| 1826   | Layout 3 | `d2b4470f823c`  |
| 1822   | Layout 3 | `d2b4470f823c`  |
| 1818   | Layout 3 | `d2b4470f823c`  |
| 1804   | Layout 3 | `d2b4470f823c`  |
| 1794   | Layout 3 | `d2b4470f823c`  |
| 1790   | Layout 3 | `d2b4470f823c`  |
| 1784   | Layout 3 | `d2b4470f823c`  |
| 1774   | Layout 3 | `d2b4470f823c`  |
| 1771   | Layout 3 | `d2b4470f823c`  |
| 1762   | Layout 3 | `d2b4470f823c`  |
| 1759   | Layout 3 | `d2b4470f823c`  |
| 1754   | Layout 3 | `d2b4470f823c`  |
| 1749   | Layout 3 | `d2b4470f823c`  |
| 1743   | Layout 3 | `d2b4470f823c`  |
| 1737   | Layout 3 | `d2b4470f823c`  |
| 1731   | Layout 3 | `d2b4470f823c`  |
| 1725   | Layout 3 | `d2b4470f823c`  |
| 1717   | Layout 3 | `d2b4470f823c`  |
| 1710   | Layout 3 | `d2b4470f823c`  |
| 1704   | Layout 3 | `d2b4470f823c`  |
| 1698   | Layout 3 | `d2b4470f823c`  |
| 1690   | Layout 3 | `d2b4470f823c`  |
| 1685   | Layout 3 | `d2b4470f823c`  |
| 1680   | Layout 3 | `d2b4470f823c`  |
| 1674   | Layout 3 | `d2b4470f823c`  |
| 1668   | Layout 3 | `d2b4470f823c`  |
| 1659   | Layout 3 | `d2b4470f823c`  |
| 1649   | Layout 3 | `d2b4470f823c`  |
| 1642   | Layout 3 | `d2b4470f823c`  |
| 1636   | Layout 3 | `d2b4470f823c`  |
| 1628   | Layout 3 | `d2b4470f823c`  |
| 1622   | Layout 3 | `d2b4470f823c`  |
| 1614   | Layout 3 | `d2b4470f823c`  |
| 1608   | Layout 3 | `d2b4470f823c`  |
| 1602   | Layout 3 | `d2b4470f823c`  |
| 1598   | Layout 3 | `d2b4470f823c`  |
| 1594   | Layout 3 | `d2b4470f823c`  |
| 1590   | Layout 3 | `d2b4470f823c`  |
| 1587   | Layout 3 | `d2b4470f823c`  |
| 1584   | Layout 3 | `d2b4470f823c`  |
| 1579   | Layout 3 | `d2b4470f823c`  |
| 1572   | Layout 3 | `d2b4470f823c`  |
| 1565   | Layout 3 | `d2b4470f823c`  |
| 1559   | Layout 3 | `d2b4470f823c`  |
| 1554   | Layout 3 | `d2b4470f823c`  |
| 1547   | Layout 3 | `d2b4470f823c`  |
| 1537   | Layout 3 | `d2b4470f823c`  |
| 1529   | Layout 3 | `d2b4470f823c`  |
| 1524   | Layout 3 | `d2b4470f823c`  |
| 1519   | Layout 3 | `d2b4470f823c`  |
| 1509   | Layout 3 | `d2b4470f823c`  |
| 1506   | Layout 3 | `d2b4470f823c`  |
| 1504   | Layout 3 | `d2b4470f823c`  |
| 1500   | Layout 3 | `d2b4470f823c`  |
| 1493   | Layout 3 | `d2b4470f823c`  |
| 1489   | Layout 3 | `d2b4470f823c`  |
| 1485   | Layout 3 | `d2b4470f823c`  |
| 1481   | Layout 3 | `d2b4470f823c`  |
| 1474   | Layout 3 | `d2b4470f823c`  |
| 1466   | Layout 3 | `d2b4470f823c`  |
| 1462   | Layout 3 | `d2b4470f823c`  |
| 1459   | Layout 3 | `d2b4470f823c`  |
| 1453   | Layout 3 | `d2b4470f823c`  |
| 1450   | Layout 3 | `d2b4470f823c`  |
| 1445   | Layout 3 | `d2b4470f823c`  |
| 1439   | Layout 3 | `d2b4470f823c`  |
| 1433   | Layout 3 | `d2b4470f823c`  |
| 1430   | Layout 3 | `d2b4470f823c`  |
| 1426   | Layout 3 | `d2b4470f823c`  |
| 1421   | Layout 2 | `d2b4470f823c`  |
| 1417   | Layout 2 | `d2b4470f823c`  |
| 1416   | Layout 2 | `d2b4470f823c`  |
| 1409   | Layout 2 | `d2b4470f823c`  |
| 1405   | Layout 2 | `d2b4470f823c`  |
| 1401   | Layout 2 | `d2b4470f823c`  |
| 1396   | Layout 2 | `d2b4470f823c`  |
| 1391   | Layout 2 | `d2b4470f823c`  |
| 1390   | Layout 2 | `d2b4470f823c`  |
| 1386   | Layout 2 | `d2b4470f823c`  |
| 1381   | Layout 2 | `d2b4470f823c`  |
| 1379   | Layout 2 | `d2b4470f823c`  |
| 1372   | Layout 2 | `d2b4470f823c`  |
| 1366   | Layout 2 | `d2b4470f823c`  |
| 1364   | Layout 2 | `d2b4470f823c`  |
| 1363   | Layout 2 | `d2b4470f823c`  |
| 1360   | Layout 2 | `d2b4470f823c`  |
| 1358   | Layout 2 | `d2b4470f823c`  |
| 1355   | Layout 2 | `d2b4470f823c`  |
| 1351   | Layout 2 | `d2b4470f823c`  |
| 1348   | Layout 2 | `d2b4470f823c`  |
| 1346   | Layout 2 | `d2b4470f823c`  |
| 1341   | Layout 2 | `d2b4470f823c`  |
| 1340   | Layout 2 | `d2b4470f823c`  |
| 1338   | Layout 2 | `d2b4470f823c`  |
| 1335   | Layout 2 | `d2b4470f823c`  |
| 1333   | Layout 2 | `d2b4470f823c`  |
| 1329   | Layout 2 | `d2b4470f823c`  |
| 1327   | Layout 2 | `d2b4470f823c`  |
| 1324   | Layout 2 | `d2b4470f823c`  |
| 1321   | Layout 2 | `d2b4470f823c`  |
| 1319   | Layout 2 | `d2b4470f823c`  |
| 1318   | Layout 2 | `d2b4470f823c`  |
| 1316   | Layout 2 | `d2b4470f823c`  |
| 1313   | Layout 2 | `d2b4470f823c`  |
| 1311   | Layout 2 | `d2b4470f823c`  |
| 1309   | Layout 2 | `d2b4470f823c`  |
| 1304   | Layout 2 | `d2b4470f823c`  |
| 1292   | Layout 2 | `d2b4470f823c`  |
| 1286   | Layout 2 | `d2b4470f823c`  |
| 1280   | Layout 2 | `d2b4470f823c`  |
| 1276   | Layout 2 | `d2b4470f823c`  |
| 1267   | Layout 1 | `d2b4470f823c`  |
| 1261   | Layout 1 | `d2b4470f823c`  |
| 1256   | Layout 1 | `d2b4470f823c`  |
| 1250   | No file  | `d2b4470f823c`  |
| 1246   | No file  | `d2b4470f823c`  |
| 1239   | No file  | `d2b4470f823c`  |
| 1230   | No file  | `d2b4470f823c`  |
| 1226   | No file  | `d2b4470f823c`  |
| 1220   | No file  | `d2b4470f823c`  |
| 1217   | No file  | `d2b4470f823c`  |
| 1211   | No file  | `d2b4470f823c`  |
| 1210   | No file  | `d2b4470f823c`  |
| 1208   | No file  | `d2b4470f823c`  |
| 1203   | No file  | `d2b4470f823c`  |
| 1197   | No file  | `d2b4470f823c`  |
| 1194   | No file  | `d2b4470f823c`  |
| 1192   | No file  | `d2b4470f823c`  |
| 1187   | No file  | `d2b4470f823c`  |
| 1183   | No file  | `d2b4470f823c`  |
| 1177   | No file  | `d2b4470f823c`  |
| 1173   | No file  | `d2b4470f823c`  |
| 1167   | No file  | `d2b4470f823c`  |
| 1164   | No file  | `d2b4470f823c`  |
| 1156   | No file  | `d2b4470f823c`  |
| 1149   | No file  | `d2b4470f823c`  |
| 1144   | No file  | `d2b4470f823c`  |
| 1137   | No file  | `d2b4470f823c`  |
| 1132   | No file  | `d2b4470f823c`  |
| 1127   | No file  | `d2b4470f823c`  |
| 1122   | No file  | `d2b4470f823c`  |
| 1118   | No file  | `d2b4470f823c`  |
| 1114   | No file  | `d2b4470f823c`  |
| 1109   | No file  | `d2b4470f823c`  |
| 1102   | No file  | `d2b4470f823c`  |
| 1096   | No file  | `d2b4470f823c`  |
| 1088   | No file  | `d2b4470f823c`  |
| 1081   | No file  | `d2b4470f823c`  |
| 1076   | No file  | `d2b4470f823c`  |
| 1069   | No file  | `d2b4470f823c`  |
| 1064   | No file  | `d2b4470f823c`  |
| 1058   | No file  | `d2b4470f823c`  |
| 1051   | No file  | `d2b4470f823c`  |
| 1044   | No file  | `d2b4470f823c`  |
| 1036   | No file  | `d2b4470f823c`  |
| 1026   | No file  | `d2b4470f823c`  |
| 1016   | No file  | `d2b4470f823c`  |
| 1009   | No file  | `d2b4470f823c`  |
| 1005   | No file  | `d2b4470f823c`  |
| 1000   | No file  | `d2b4470f823c`  |
| 998    | No file  | `d2b4470f823c`  |
| 990    | No file  | `d2b4470f823c`  |
| 979    | No file  | `d2b4470f823c`  |
| 972    | No file  | `d2b4470f823c`  |
| 963    | No file  | `d2b4470f823c`  |
| 955    | No file  | `d2b4470f823c`  |
| 946    | No file  | `d2b4470f823c`  |
| 938    | No file  | `d2b4470f823c`  |
| 927    | No file  | `d2b4470f823c`  |
| 911    | No file  | `d2b4470f823c`  |
| 904    | No file  | `d2b4470f823c`  |
| 899    | No file  | `d2b4470f823c`  |
| 894    | No file  | `d2b4470f823c`  |
| 885    | No file  | `d2b4470f823c`  |
| 879    | No file  | `d2b4470f823c`  |
| 872    | No file  | `d2b4470f823c`  |
| 864    | No file  | `d2b4470f823c`  |
| 855    | No file  | `d2b4470f823c`  |
| 853    | No file  | `d2b4470f823c`  |
| 845    | No file  | `d2b4470f823c`  |
| 837    | No file  | `d2b4470f823c`  |
| 829    | No file  | `d2b4470f823c`  |
| 822    | No file  | `d2b4470f823c`  |
| 814    | No file  | `d2b4470f823c`  |
| 805    | No file  | `d2b4470f823c`  |
| 794    | No file  | `d2b4470f823c`  |
| 787    | No file  | `d2b4470f823c`  |
| 780    | No file  | `d2b4470f823c`  |
| 771    | No file  | `d2b4470f823c`  |
| 760    | No file  | `d2b4470f823c`  |
| 748    | No file  | `d2b4470f823c`  |
| 741    | No file  | `d2b4470f823c`  |
| 736    | No file  | `d2b4470f823c`  |
| 731    | No file  | `d2b4470f823c`  |
| 723    | No file  | `d2b4470f823c`  |
| 711    | No file  | `d2b4470f823c`  |
| 707    | No file  | `d2b4470f823c`  |
| 697    | No file  | `d2b4470f823c`  |
| 689    | No file  | `d2b4470f823c`  |
| 683    | No file  | `d2b4470f823c`  |
| 678    | No file  | `d2b4470f823c`  |
| 670    | No file  | `d2b4470f823c`  |
| 661    | No file  | `d2b4470f823c`  |
| 656    | No file  | `d2b4470f823c`  |
| 652    | No file  | `d2b4470f823c`  |
| 643    | No file  | `d2b4470f823c`  |
| 637    | No file  | `d2b4470f823c`  |
| 630    | No file  | `d2b4470f823c`  |
| 627    | No file  | `d2b4470f823c`  |
| 621    | No file  | `d2b4470f823c`  |
| 617    | No file  | `d2b4470f823c`  |
| 615    | No file  | `d2b4470f823c`  |
| 606    | No file  | `d2b4470f823c`  |
| 599    | No file  | `d2b4470f823c`  |
| 592    | No file  | `d2b4470f823c`  |
| 586    | No file  | `d2b4470f823c`  |
| 577    | No file  | `d2b4470f823c`  |
| 569    | No file  | `d2b4470f823c`  |
| 561    | No file  | `d2b4470f823c`  |
| 554    | No file  | `d2b4470f823c`  |
| 542    | No file  | `d2b4470f823c`  |
| 532    | No file  | `d2b4470f823c`  |
| 531    | No file  | `d2b4470f823c`  |
| 526    | No file  | `d2b4470f823c`  |
| 521    | No file  | `d2b4470f823c`  |
| 517    | No file  | `d2b4470f823c`  |
| 510    | No file  | `d2b4470f823c`  |
| 508    | No file  | `d2b4470f823c`  |
| 504    | No file  | `d2b4470f823c`  |
| 497    | No file  | `d2b4470f823c`  |
| 491    | No file  | `d2b4470f823c`  |
| 485    | No file  | `d2b4470f823c`  |
| 478    | No file  | `d2b4470f823c`  |
| 472    | No file  | `d2b4470f823c`  |
| 466    | No file  | `d2b4470f823c`  |
| 457    | No file  | `d2b4470f823c`  |
| 452    | No file  | `d2b4470f823c`  |
| 449    | No file  | `d2b4470f823c`  |
| 435    | No file  | `d2b4470f823c`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                 |
| --------------------- | -------- | -------------------------------------------------------------------- |
| `boss_spawnlevel.bss` | Optional | The boss character of each key, from its level 0 entry, and the number of levels ([boss_spawnlevel](boss_spawnlevel_bss.md)) |
| `languagedata_en.loc` | Optional | LOC type 6 boss names                                                |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                              |
| ------------------- | -------------- | ------------ | -------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | `PABR`                                             |
| `+0x04`             | u32            | row_count    | `6` on client 3464                                 |
| `+0x08`             | Row[row_count] | rows         | See Row                                            |
| `rows+0x00`         | String Table   | string_table | The string table is empty                          |
| `string_table+0x00` | u32            | table_start  | Where the rows end                                 |
| `string_table+0x04` | u32            | zero         |                                                    |

### Row (variable: 32 bytes + authority flags)

| Offset  | Type                           | Field                      | Notes                                                           |
| ------- | ------------------------------ | -------------------------- | --------------------------------------------------------------- |
| `+0x00` | u32                            | key                        | `BossSpawnKey`; `8, 5, 4, 3, 2, 1` in file order on client 3464 |
| `+0x04` | u32                            | boss_spawn_cost            | Summon scroll pieces: the window prints it after `getCurrentCost()` as `LUA_GUILD_BOSSSUMON_QUESTCOMPLETECOUNT` |
| `+0x08` | u32                            | boss_spawn_kill_count      | `1`, on some clients `2` (every key on clients 2122 and 2513, key 4 on 1430) |
| `+0x0C` | f32[3]                         | position                   | World position; the second value is the height                  |
| `+0x18` | u32                            | range                      | `ToClient_bossSpawnRange`. `500` (keys 5, 8) or `2000` on client 3464 |
| `+0x1C` | u32                            | boss_spawn_authority_count | Number of flags, one per guild member grade: `8` on clients 1426 to 2107, `9` on 2122 and 2130, `11` from 2134 on |
| `+0x20` | u8[boss_spawn_authority_count] | boss_spawn_authority       | `1` when member grade `N` (the flag's position) may summon the boss. See Grades |

Keys, with the boss from `boss_spawnlevel.bss` (client 3464):

| Key | Boss              | Range | Grades           |
| --- | ----------------- | ----- | ---------------- |
| 1   | Ferrid            | 2000  | 0, 1, 6, 8, 9    |
| 2   | Moghulis          | 2000  | 0, 1, 6, 8, 9    |
| 3   | Giant Mudster     | 2000  | 0, 1, 6, 8, 9    |
| 4   | Org               | 2000  | 0, 1, 6, 8, 9    |
| 5   | Khan              | 500   | 0, 6, 9          |
| 8   | Gumiho & Duoksini | 500   | 0, 6, 9          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 2

The row has a u8 `boss_max_spawn_count` and no grade flags. Only the Row
differs from Layout 3.

### Row (29 bytes)

| Offset  | Type   | Field                 | Notes                                                                 |
| ------- | ------ | --------------------- | --------------------------------------------------------------------- |
| `+0x00` | u32    | key                   |                                                                       |
| `+0x04` | u32    | boss_spawn_cost       |                                                                       |
| `+0x08` | u32    | boss_spawn_kill_count |                                                                       |
| `+0x0C` | u8     | boss_max_spawn_count  | `3` on keys 1 to 3 and `1` on key 4 (client 1276). See Field Names    |
| `+0x0D` | f32[3] | position              |                                                                       |
| `+0x19` | u32    | range                 |                                                                       |

## Layout 1

The row ends after `boss_max_spawn_count`. The clients of this layout ship one
row: key 1 with a cost of `10`.

### Row (13 bytes)

| Offset  | Type | Field                 | Notes |
| ------- | ---- | --------------------- | ----- |
| `+0x00` | u32  | key                   |       |
| `+0x04` | u32  | boss_spawn_cost       |       |
| `+0x08` | u32  | boss_spawn_kill_count |       |
| `+0x0C` | u8   | boss_max_spawn_count  | `0`   |

## Grades

A flag's position is the guild member grade number that
[`guildright.bss`](guildright_bss.md) uses, with the same number of flags:
grade `0` is the master and `1` the sub-master. Which name the higher numbers
have is open there.

## Field Names

The names follow the `BossSpawn_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784. Its rows `1` to `4` match the client 1784
file on `BossSpawnCost` (`4, 4, 4, 5`), `BossSpawnKillCount`, `X`, `Y`, `Z` and
`SpawnRange`, checked in the game code of client 1784 as well.
`BossSpawnAuthority` is a list of grade numbers (`0, 1, 6` on keys 1 to 3,
`0, 6` on key 4), and the client sets the flag at each number.

The sheet's `BossMaxSpawnCount` (`3, 3, 3, 1` on keys 1 to 4) is not in the
Layout 3 row. The byte of Layout 2 holds these four values on client 1276, so
it has that name. Later Layout 2 clients hold `2` on keys 1 to 3.

## Notes

- The number of levels the window steps through (`ToClient_bossSpawnMaxLevel`)
  is the entry count in `boss_spawnlevel.bss`: key 4 of client 1784 has a cost
  of `5` and four levels.
- The keys of client 1784 are not the newer clients' keys: key 1 is the Giant
  Mudster there and key 2 Ferrid.
- Key 3's position lies 621 units from the Field boss Giant Mudster's
  position in [`bossinfostaicstatusmanager.bss`](bossinfostaicstatusmanager_bss.md),
  and key 1's lies 14,870 units from the Dark Rift Ferrid (client 3464). The
  file holds no character ID. The names come only through `boss_spawnlevel.bss`.

## Open Questions

### What the Max Count Reads

The window shows a summon count against `ToClient_bossSpawnMaxCount(bossKey)`.
Layout 3 has no `boss_max_spawn_count`, and `boss_spawn_kill_count` is the
only count left in the row. Whether the call returns it is not checked.
