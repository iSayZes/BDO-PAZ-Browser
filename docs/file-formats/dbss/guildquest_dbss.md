# `guildquest.dbss` Format

## Purpose

The guild missions of the guild quest window (`panel_guildquestlist_all`):
one row per mission with its completion script, Korean title, description
and objective, icon, time limit, the silver it costs to accept, a counted
list of item rewards, its contents groups and its mission type
(Subjugation, Life, Trading or Boss Subjugation). The English texts are LOC
type 27 under the mission number. Companion `guildquestoffset.dbss` lists
where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes   | Records                     | Row bytes |
| ------ | -------------- | ----------------------- | ------- | --------------------------- | --------- |
| 6      | 3561 and later | `guildquest.dbss`       | 246,536 | 999 Reward Entry, 140 Row   | 180       |
| 6      | 3561 and later | `guildquestoffset.dbss` | 1,684   | 140 Offset Row              | 12        |
| 5      | 2923 to 3537   | `guildquest.dbss`       | 244,538 | 999 Reward Entry, 140 Row   | 178       |
| 5      | 2923 to 3537   | `guildquestoffset.dbss` | 1,684   | 140 Offset Row              | 12        |
| 4      | 2849 to 2919   | `guildquest.dbss`       | 214,300 | 862 Reward Entry, 120 Row   | 182       |
| 4      | 2849 to 2919   | `guildquestoffset.dbss` | 1,444   | 120 Offset Row              | 12        |
| 3      | 2583 to 2844   | `guildquest.dbss`       | 839,380 | 3,390 Reward Entry, 446 Row | 182       |
| 3      | 2583 to 2844   | `guildquestoffset.dbss` | 5,356   | 446 Offset Row              | 12        |
| 2      | 2553 to 2575   | `guildquest.dbss`       | 736,676 | 2,914 Reward Entry, 390 Row | 186       |
| 2      | 2553 to 2575   | `guildquestoffset.dbss` | 4,684   | 390 Offset Row              | 12        |
| 1      | 1598 to 2545   | `guildquest.dbss`       | 742,504 | 2,914 Reward Entry, 390 Row | 188       |
| 1      | 1598 to 2545   | `guildquestoffset.dbss` | 4,684   | 390 Offset Row              | 12        |

| Layout | File                    | Known             | Unknown         |
| ------ | ----------------------- | ----------------- | --------------- |
| 6      | `guildquest.dbss`       | 240,348 B (97.5%) | 6,188 B (2.5%)  |
| 6      | `guildquestoffset.dbss` | 1,684 B (100.0%)  | 0 B (0.0%)      |
| 5      | `guildquest.dbss`       | 238,350 B (97.5%) | 6,188 B (2.5%)  |
| 5      | `guildquestoffset.dbss` | 1,684 B (100.0%)  | 0 B (0.0%)      |
| 4      | `guildquest.dbss`       | 209,188 B (97.6%) | 5,112 B (2.4%)  |
| 4      | `guildquestoffset.dbss` | 1,444 B (100.0%)  | 0 B (0.0%)      |
| 3      | `guildquest.dbss`       | 824,036 B (98.2%) | 15,344 B (1.8%) |
| 3      | `guildquestoffset.dbss` | 5,356 B (100.0%)  | 0 B (0.0%)      |
| 2      | `guildquest.dbss`       | 735,116 B (99.8%) | 1,560 B (0.2%)  |
| 2      | `guildquestoffset.dbss` | 4,684 B (100.0%)  | 0 B (0.0%)      |
| 1      | `guildquest.dbss`       | 740,944 B (99.8%) | 1,560 B (0.2%)  |
| 1      | `guildquestoffset.dbss` | 4,684 B (100.0%)  | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 6             | `f695659a2609`  |
| 3537   | Layout 5             | `f695659a2609`  |
| 3483   | Layout 5             | `e4dd5d4e671f`  |
| 3482   | Layout 5             | `f695659a2609`  |
| 3474   | Layout 5             | `f695659a2609`  |
| 3473   | Layout 5             | `f695659a2609`  |
| 3464   | Layout 5             | `f695659a2609`  |
| 3458   | Layout 5             | `f695659a2609`  |
| 3454   | Layout 5             | `f695659a2609`  |
| 3444   | Layout 5             | `f695659a2609`  |
| 3435   | Layout 5             | `f695659a2609`  |
| 3426   | Layout 5             | `f695659a2609`  |
| 3418   | Layout 5             | `f695659a2609`  |
| 3412   | Layout 5             | `f695659a2609`  |
| 3402   | Layout 5             | `f695659a2609`  |
| 3396   | Layout 5             | `f695659a2609`  |
| 3387   | Layout 5             | `f695659a2609`  |
| 3381   | Layout 5             | `f695659a2609`  |
| 3373   | Layout 5             | `f695659a2609`  |
| 3364   | Layout 5             | `f695659a2609`  |
| 3356   | Layout 5             | `f695659a2609`  |
| 3349   | Layout 5             | `f695659a2609`  |
| 3342   | Layout 5             | `f695659a2609`  |
| 3335   | Layout 5             | `f695659a2609`  |
| 3326   | Layout 5             | `f695659a2609`  |
| 3321   | Layout 5             | `f695659a2609`  |
| 3314   | Layout 5             | `f695659a2609`  |
| 3303   | Layout 5             | `f695659a2609`  |
| 3302   | Layout 5             | `f695659a2609`  |
| 3293   | Layout 5             | `f695659a2609`  |
| 3283   | Layout 5             | `f695659a2609`  |
| 3275   | Layout 5             | `f695659a2609`  |
| 3267   | Layout 5             | `f695659a2609`  |
| 3258   | Layout 5             | `f695659a2609`  |
| 3251   | Layout 5             | `f695659a2609`  |
| 3242   | Layout 5             | `f695659a2609`  |
| 3235   | Layout 5             | `f695659a2609`  |
| 3229   | Layout 5             | `f695659a2609`  |
| 3212   | Layout 5             | `f695659a2609`  |
| 3203   | Layout 5             | `f695659a2609`  |
| 3193   | Layout 5             | `f695659a2609`  |
| 3186   | Layout 5             | `f695659a2609`  |
| 3177   | Layout 5             | `f695659a2609`  |
| 3169   | Layout 5             | `f695659a2609`  |
| 3158   | Layout 5             | `f695659a2609`  |
| 3151   | Layout 5             | `f695659a2609`  |
| 3144   | Layout 5             | `f695659a2609`  |
| 3133   | Layout 5             | `f695659a2609`  |
| 3125   | Layout 5             | `f695659a2609`  |
| 3118   | Layout 5             | `f695659a2609`  |
| 3111   | Layout 5             | `f695659a2609`  |
| 3103   | Layout 5             | `f695659a2609`  |
| 3095   | Layout 5             | `f695659a2609`  |
| 3086   | Layout 5             | `f695659a2609`  |
| 3072   | Layout 5             | `f695659a2609`  |
| 3062   | Layout 5             | `f695659a2609`  |
| 3052   | Layout 5             | `f695659a2609`  |
| 3045   | Layout 5             | `f695659a2609`  |
| 3037   | Layout 5             | `f695659a2609`  |
| 3030   | Layout 5             | `f695659a2609`  |
| 3021   | Layout 5             | `f695659a2609`  |
| 3012   | Layout 5             | `f695659a2609`  |
| 3002   | Layout 5             | `f695659a2609`  |
| 2995   | Layout 5             | `f695659a2609`  |
| 2987   | Layout 5             | `f695659a2609`  |
| 2978   | Layout 5             | `f695659a2609`  |
| 2970   | Layout 5             | `f695659a2609`  |
| 2959   | Layout 5             | `f695659a2609`  |
| 2951   | Layout 5             | `f695659a2609`  |
| 2942   | Layout 5             | `f695659a2609`  |
| 2935   | Layout 5             | `f695659a2609`  |
| 2932   | Layout 5             | `f695659a2609`  |
| 2923   | Layout 5             | `f695659a2609`  |
| 2919   | Layout 4             | `f695659a2609`  |
| 2907   | Layout 4             | `f695659a2609`  |
| 2900   | Layout 4             | `f695659a2609`  |
| 2891   | Layout 4             | `f695659a2609`  |
| 2882   | Layout 4             | `f695659a2609`  |
| 2872   | Layout 4             | `f695659a2609`  |
| 2863   | Layout 4             | `f695659a2609`  |
| 2855   | Layout 4             | `f695659a2609`  |
| 2849   | Layout 4             | `f695659a2609`  |
| 2844   | Layout 3             | `f695659a2609`  |
| 2834   | Layout 3             | `f695659a2609`  |
| 2825   | Layout 3             | `f695659a2609`  |
| 2819   | Layout 3             | `f695659a2609`  |
| 2811   | Layout 3             | `f695659a2609`  |
| 2803   | Layout 3             | `f695659a2609`  |
| 2794   | Layout 3             | `f695659a2609`  |
| 2783   | Layout 3             | `f695659a2609`  |
| 2774   | Layout 3             | `f695659a2609`  |
| 2765   | Layout 3             | `f695659a2609`  |
| 2756   | Layout 3             | `f695659a2609`  |
| 2750   | Layout 3             | `f695659a2609`  |
| 2743   | Layout 3             | `f695659a2609`  |
| 2736   | Layout 3             | `f695659a2609`  |
| 2726   | Layout 3             | `f695659a2609`  |
| 2717   | Layout 3             | `f695659a2609`  |
| 2709   | Layout 3             | `f695659a2609`  |
| 2703   | Layout 3             | `f695659a2609`  |
| 2695   | Layout 3             | `f695659a2609`  |
| 2684   | Layout 3             | `f695659a2609`  |
| 2672   | Layout 3             | `f695659a2609`  |
| 2665   | Layout 3             | `f695659a2609`  |
| 2657   | Layout 3             | `f695659a2609`  |
| 2649   | Layout 3             | `f695659a2609`  |
| 2644   | Layout 3             | `f695659a2609`  |
| 2637   | Layout 3             | `f695659a2609`  |
| 2629   | Layout 3             | `f695659a2609`  |
| 2619   | Layout 3             | `f695659a2609`  |
| 2612   | Layout 3             | `f695659a2609`  |
| 2606   | Layout 3             | `f695659a2609`  |
| 2602   | Layout 3             | `f695659a2609`  |
| 2601   | Layout 3             | `f695659a2609`  |
| 2592   | Layout 3             | `f695659a2609`  |
| 2583   | Layout 3             | `f695659a2609`  |
| 2575   | Layout 2             | `f695659a2609`  |
| 2567   | Layout 2             | `f695659a2609`  |
| 2560   | Layout 2             | `f695659a2609`  |
| 2553   | Layout 2             | `f695659a2609`  |
| 2545   | Layout 1             | `f695659a2609`  |
| 2538   | Layout 1             | `f695659a2609`  |
| 2529   | Layout 1             | `f695659a2609`  |
| 2519   | Layout 1             | `f695659a2609`  |
| 2513   | Layout 1             | `f695659a2609`  |
| 2510   | Layout 1             | `f695659a2609`  |
| 2507   | Layout 1             | `f695659a2609`  |
| 2503   | Layout 1             | `f695659a2609`  |
| 2498   | Layout 1             | `f695659a2609`  |
| 2492   | Layout 1             | `f695659a2609`  |
| 2487   | Layout 1             | `f695659a2609`  |
| 2480   | Layout 1             | `f695659a2609`  |
| 2474   | Layout 1             | `f695659a2609`  |
| 2468   | Layout 1             | `f695659a2609`  |
| 2460   | Layout 1             | `f695659a2609`  |
| 2453   | Layout 1             | `f695659a2609`  |
| 2444   | Layout 1             | `f695659a2609`  |
| 2438   | Layout 1             | `f695659a2609`  |
| 2434   | Layout 1             | `f695659a2609`  |
| 2429   | Layout 1             | `f695659a2609`  |
| 2421   | Layout 1             | `f695659a2609`  |
| 2414   | Layout 1             | `f695659a2609`  |
| 2407   | Layout 1             | `f695659a2609`  |
| 2401   | Layout 1             | `f695659a2609`  |
| 2397   | Layout 1             | `f695659a2609`  |
| 2393   | Layout 1             | `f695659a2609`  |
| 2384   | Layout 1             | `f695659a2609`  |
| 2378   | Layout 1             | `f695659a2609`  |
| 2372   | Layout 1             | `f695659a2609`  |
| 2358   | Layout 1             | `f695659a2609`  |
| 2352   | Layout 1             | `f695659a2609`  |
| 2347   | Layout 1             | `f695659a2609`  |
| 2343   | Layout 1             | `f695659a2609`  |
| 2335   | Layout 1             | `f695659a2609`  |
| 2327   | Layout 1             | `f695659a2609`  |
| 2324   | Layout 1             | `f695659a2609`  |
| 2319   | Layout 1             | `f695659a2609`  |
| 2313   | Layout 1             | `f695659a2609`  |
| 2308   | Layout 1             | `f695659a2609`  |
| 2302   | Layout 1             | `f695659a2609`  |
| 2295   | Layout 1             | `f695659a2609`  |
| 2290   | Layout 1             | `f695659a2609`  |
| 2284   | Layout 1             | `f695659a2609`  |
| 2276   | Layout 1             | `f695659a2609`  |
| 2269   | Layout 1             | `f695659a2609`  |
| 2259   | Layout 1             | `f695659a2609`  |
| 2250   | Layout 1             | `f695659a2609`  |
| 2243   | Layout 1             | `f695659a2609`  |
| 2235   | Layout 1             | `f695659a2609`  |
| 2229   | Layout 1             | `f695659a2609`  |
| 2224   | Layout 1             | `f695659a2609`  |
| 2218   | Layout 1             | `f695659a2609`  |
| 2215   | Layout 1             | `f695659a2609`  |
| 2207   | Layout 1             | `f695659a2609`  |
| 2203   | Layout 1             | `f695659a2609`  |
| 2196   | Layout 1             | `f695659a2609`  |
| 2192   | Layout 1             | `f695659a2609`  |
| 2189   | Layout 1             | `f695659a2609`  |
| 2183   | Layout 1             | `f695659a2609`  |
| 2179   | Layout 1             | `f695659a2609`  |
| 2171   | Layout 1             | `f695659a2609`  |
| 2163   | Layout 1             | `f695659a2609`  |
| 2156   | Layout 1             | `f695659a2609`  |
| 2151   | Layout 1             | `f695659a2609`  |
| 2147   | Layout 1             | `f695659a2609`  |
| 2142   | Layout 1             | `f695659a2609`  |
| 2138   | Layout 1             | `f695659a2609`  |
| 2134   | Layout 1             | `f695659a2609`  |
| 2130   | Layout 1             | `f695659a2609`  |
| 2122   | Layout 1             | `f695659a2609`  |
| 2107   | Layout 1             | `f695659a2609`  |
| 2098   | Layout 1             | `f695659a2609`  |
| 2089   | Layout 1             | `f695659a2609`  |
| 2081   | Layout 1             | `f695659a2609`  |
| 2073   | Layout 1             | `f695659a2609`  |
| 2067   | Layout 1             | `f695659a2609`  |
| 2063   | Layout 1             | `f695659a2609`  |
| 2059   | Layout 1             | `f695659a2609`  |
| 2052   | Layout 1             | `f695659a2609`  |
| 2044   | Layout 1             | `f695659a2609`  |
| 2039   | Layout 1             | `f695659a2609`  |
| 2032   | Layout 1             | `f695659a2609`  |
| 2025   | Layout 1             | `f695659a2609`  |
| 2011   | Layout 1             | `f695659a2609`  |
| 2005   | Layout 1             | `f695659a2609`  |
| 2000   | Layout 1             | `f695659a2609`  |
| 1996   | Layout 1             | `f695659a2609`  |
| 1991   | Layout 1             | `f695659a2609`  |
| 1985   | Layout 1             | `f695659a2609`  |
| 1980   | Layout 1             | `f695659a2609`  |
| 1969   | Layout 1             | `f695659a2609`  |
| 1964   | Layout 1             | `f695659a2609`  |
| 1958   | Layout 1             | `f695659a2609`  |
| 1950   | Layout 1             | `f695659a2609`  |
| 1945   | Layout 1             | `f695659a2609`  |
| 1937   | Layout 1             | `f695659a2609`  |
| 1933   | Layout 1             | `f695659a2609`  |
| 1927   | Layout 1             | `f695659a2609`  |
| 1921   | Layout 1             | `f695659a2609`  |
| 1914   | Layout 1             | `f695659a2609`  |
| 1908   | Layout 1             | `f695659a2609`  |
| 1897   | Layout 1             | `f695659a2609`  |
| 1892   | Layout 1             | `f695659a2609`  |
| 1886   | Layout 1             | `f695659a2609`  |
| 1881   | Layout 1             | `f695659a2609`  |
| 1871   | Layout 1             | `f695659a2609`  |
| 1866   | Layout 1             | `f695659a2609`  |
| 1862   | Layout 1             | `f695659a2609`  |
| 1854   | Layout 1             | `f695659a2609`  |
| 1846   | Layout 1             | `f695659a2609`  |
| 1838   | Layout 1             | `f695659a2609`  |
| 1832   | Layout 1             | `f695659a2609`  |
| 1826   | Layout 1             | `f695659a2609`  |
| 1822   | Layout 1             | `f695659a2609`  |
| 1818   | Layout 1             | `f695659a2609`  |
| 1804   | Layout 1             | `f695659a2609`  |
| 1794   | Layout 1             | `f695659a2609`  |
| 1790   | Layout 1             | `f695659a2609`  |
| 1784   | Layout 1             | `f695659a2609`  |
| 1774   | Layout 1             | `f695659a2609`  |
| 1771   | Layout 1             | `f695659a2609`  |
| 1762   | Layout 1             | `f695659a2609`  |
| 1759   | Layout 1             | `f695659a2609`  |
| 1754   | Layout 1             | `f695659a2609`  |
| 1749   | Layout 1             | `f695659a2609`  |
| 1743   | Layout 1             | `f695659a2609`  |
| 1737   | Layout 1             | `f695659a2609`  |
| 1731   | Layout 1             | `f695659a2609`  |
| 1725   | Layout 1             | `f695659a2609`  |
| 1717   | Layout 1             | `f695659a2609`  |
| 1710   | Layout 1             | `f695659a2609`  |
| 1704   | Layout 1             | `f695659a2609`  |
| 1698   | Layout 1             | `f695659a2609`  |
| 1690   | Layout 1             | `f695659a2609`  |
| 1685   | Layout 1             | `f695659a2609`  |
| 1680   | Layout 1             | `f695659a2609`  |
| 1674   | Layout 1             | `f695659a2609`  |
| 1668   | Layout 1             | `f695659a2609`  |
| 1659   | Layout 1             | `f695659a2609`  |
| 1649   | Layout 1             | `f695659a2609`  |
| 1642   | Layout 1             | `f695659a2609`  |
| 1636   | Layout 1             | `f695659a2609`  |
| 1628   | Layout 1             | `f695659a2609`  |
| 1622   | Layout 1             | `f695659a2609`  |
| 1614   | Layout 1             | `f695659a2609`  |
| 1608   | Layout 1             | `f695659a2609`  |
| 1602   | Layout 1             | `f695659a2609`  |
| 1598   | Layout 1             | `f695659a2609`  |
| 1594   | No documented layout | `f695659a2609`  |
| 1590   | No documented layout | `f695659a2609`  |
| 1587   | No documented layout | `f695659a2609`  |
| 1584   | No documented layout | `f695659a2609`  |
| 1579   | No documented layout | `f695659a2609`  |
| 1572   | No documented layout | `f695659a2609`  |
| 1565   | No documented layout | `f695659a2609`  |
| 1559   | No documented layout | `f695659a2609`  |
| 1554   | No documented layout | `f695659a2609`  |
| 1547   | No documented layout | `f695659a2609`  |
| 1537   | No documented layout | `f695659a2609`  |
| 1529   | No documented layout | `f695659a2609`  |
| 1524   | No documented layout | `f695659a2609`  |
| 1519   | No documented layout | `f695659a2609`  |
| 1509   | No documented layout | `f695659a2609`  |
| 1506   | No documented layout | `f695659a2609`  |
| 1504   | No documented layout | `f695659a2609`  |
| 1500   | No documented layout | `f695659a2609`  |
| 1493   | No documented layout | `f695659a2609`  |
| 1489   | No documented layout | `f695659a2609`  |
| 1485   | No documented layout | `f695659a2609`  |
| 1481   | No documented layout | `f695659a2609`  |
| 1474   | No documented layout | `f695659a2609`  |
| 1466   | No documented layout | `f695659a2609`  |
| 1462   | No documented layout | `f695659a2609`  |
| 1459   | No documented layout | `f695659a2609`  |
| 1453   | No documented layout | `f695659a2609`  |
| 1450   | No documented layout | `f695659a2609`  |
| 1445   | No documented layout | `f695659a2609`  |
| 1439   | No documented layout | `f695659a2609`  |
| 1433   | No documented layout | `f695659a2609`  |
| 1430   | No documented layout | `f695659a2609`  |
| 1426   | No documented layout | `f695659a2609`  |
| 1421   | No documented layout | `f695659a2609`  |
| 1417   | No documented layout | `f695659a2609`  |
| 1416   | No documented layout | `f695659a2609`  |
| 1409   | No documented layout | `f695659a2609`  |
| 1405   | No documented layout | `f695659a2609`  |
| 1401   | No documented layout | `f695659a2609`  |
| 1396   | No documented layout | `f695659a2609`  |
| 1391   | No documented layout | `f695659a2609`  |
| 1390   | No documented layout | `f695659a2609`  |
| 1386   | No documented layout | `f695659a2609`  |
| 1381   | No documented layout | `f695659a2609`  |
| 1379   | No documented layout | `f695659a2609`  |
| 1372   | No documented layout | `f695659a2609`  |
| 1366   | No documented layout | `f695659a2609`  |
| 1364   | No documented layout | `f695659a2609`  |
| 1363   | No documented layout | `f695659a2609`  |
| 1360   | No documented layout | `f695659a2609`  |
| 1358   | No documented layout | `f695659a2609`  |
| 1355   | No documented layout | `f695659a2609`  |
| 1351   | No documented layout | `f695659a2609`  |
| 1348   | No documented layout | `f695659a2609`  |
| 1346   | No documented layout | `f695659a2609`  |
| 1341   | No documented layout | `f695659a2609`  |
| 1340   | No documented layout | `f695659a2609`  |
| 1338   | No documented layout | `f695659a2609`  |
| 1335   | No documented layout | `f695659a2609`  |
| 1333   | No documented layout | `f695659a2609`  |
| 1329   | No documented layout | `f695659a2609`  |
| 1327   | No documented layout | `f695659a2609`  |
| 1324   | No documented layout | `f695659a2609`  |
| 1321   | No documented layout | `f695659a2609`  |
| 1319   | No documented layout | `f695659a2609`  |
| 1318   | No documented layout | `f695659a2609`  |
| 1316   | No documented layout | `f695659a2609`  |
| 1313   | No documented layout | `f695659a2609`  |
| 1311   | No documented layout | `f695659a2609`  |
| 1309   | No documented layout | `f695659a2609`  |
| 1304   | No documented layout | `f695659a2609`  |
| 1292   | No documented layout | `f695659a2609`  |
| 1286   | No documented layout | `f695659a2609`  |
| 1280   | No documented layout | `f695659a2609`  |
| 1276   | No documented layout | `f695659a2609`  |
| 1267   | No documented layout | `f695659a2609`  |
| 1261   | No documented layout | `f695659a2609`  |
| 1256   | No documented layout | `f695659a2609`  |
| 1250   | No documented layout | `f695659a2609`  |
| 1246   | No documented layout | `f695659a2609`  |
| 1239   | No file              | `f695659a2609`  |
| 1230   | No file              | `f695659a2609`  |
| 1226   | No file              | `f695659a2609`  |
| 1220   | No file              | `f695659a2609`  |
| 1217   | No file              | `f695659a2609`  |
| 1211   | No file              | `f695659a2609`  |
| 1210   | No file              | `f695659a2609`  |
| 1208   | No file              | `f695659a2609`  |
| 1203   | No file              | `f695659a2609`  |
| 1197   | No file              | `f695659a2609`  |
| 1194   | No file              | `f695659a2609`  |
| 1192   | No file              | `f695659a2609`  |
| 1187   | No file              | `f695659a2609`  |
| 1183   | No file              | `f695659a2609`  |
| 1177   | No file              | `f695659a2609`  |
| 1173   | No file              | `f695659a2609`  |
| 1167   | No file              | `f695659a2609`  |
| 1164   | No file              | `f695659a2609`  |
| 1156   | No file              | `f695659a2609`  |
| 1149   | No file              | `f695659a2609`  |
| 1144   | No file              | `f695659a2609`  |
| 1137   | No file              | `f695659a2609`  |
| 1132   | No file              | `f695659a2609`  |
| 1127   | No file              | `f695659a2609`  |
| 1122   | No file              | `f695659a2609`  |
| 1118   | No file              | `f695659a2609`  |
| 1114   | No file              | `f695659a2609`  |
| 1109   | No file              | `f695659a2609`  |
| 1102   | No file              | `f695659a2609`  |
| 1096   | No file              | `f695659a2609`  |
| 1088   | No file              | `f695659a2609`  |
| 1081   | No file              | `f695659a2609`  |
| 1076   | No file              | `f695659a2609`  |
| 1069   | No file              | `f695659a2609`  |
| 1064   | No file              | `f695659a2609`  |
| 1058   | No file              | `f695659a2609`  |
| 1051   | No file              | `f695659a2609`  |
| 1044   | No file              | `f695659a2609`  |
| 1036   | No file              | `f695659a2609`  |
| 1026   | No file              | `f695659a2609`  |
| 1016   | No file              | `f695659a2609`  |
| 1009   | No file              | `f695659a2609`  |
| 1005   | No file              | `f695659a2609`  |
| 1000   | No file              | `f695659a2609`  |
| 998    | No file              | `f695659a2609`  |
| 990    | No file              | `f695659a2609`  |
| 979    | No file              | `f695659a2609`  |
| 972    | No file              | `f695659a2609`  |
| 963    | No file              | `f695659a2609`  |
| 955    | No file              | `f695659a2609`  |
| 946    | No file              | `f695659a2609`  |
| 938    | No file              | `f695659a2609`  |
| 927    | No file              | `f695659a2609`  |
| 911    | No file              | `f695659a2609`  |
| 904    | No file              | `f695659a2609`  |
| 899    | No file              | `f695659a2609`  |
| 894    | No file              | `f695659a2609`  |
| 885    | No file              | `f695659a2609`  |
| 879    | No file              | `f695659a2609`  |
| 872    | No file              | `f695659a2609`  |
| 864    | No file              | `f695659a2609`  |
| 855    | No file              | `f695659a2609`  |
| 853    | No file              | `f695659a2609`  |
| 845    | No file              | `f695659a2609`  |
| 837    | No file              | `f695659a2609`  |
| 829    | No file              | `f695659a2609`  |
| 822    | No file              | `f695659a2609`  |
| 814    | No file              | `f695659a2609`  |
| 805    | No file              | `f695659a2609`  |
| 794    | No file              | `f695659a2609`  |
| 787    | No file              | `f695659a2609`  |
| 780    | No file              | `f695659a2609`  |
| 771    | No file              | `f695659a2609`  |
| 760    | No file              | `f695659a2609`  |
| 748    | No file              | `f695659a2609`  |
| 741    | No file              | `f695659a2609`  |
| 736    | No file              | `f695659a2609`  |
| 731    | No file              | `f695659a2609`  |
| 723    | No file              | `f695659a2609`  |
| 711    | No file              | `f695659a2609`  |
| 707    | No file              | `f695659a2609`  |
| 697    | No file              | `f695659a2609`  |
| 689    | No file              | `f695659a2609`  |
| 683    | No file              | `f695659a2609`  |
| 678    | No file              | `f695659a2609`  |
| 670    | No file              | `f695659a2609`  |
| 661    | No file              | `f695659a2609`  |
| 656    | No file              | `f695659a2609`  |
| 652    | No file              | `f695659a2609`  |
| 643    | No file              | `f695659a2609`  |
| 637    | No file              | `f695659a2609`  |
| 630    | No file              | `f695659a2609`  |
| 627    | No file              | `f695659a2609`  |
| 621    | No file              | `f695659a2609`  |
| 617    | No file              | `f695659a2609`  |
| 615    | No file              | `f695659a2609`  |
| 606    | No file              | `f695659a2609`  |
| 599    | No file              | `f695659a2609`  |
| 592    | No file              | `f695659a2609`  |
| 586    | No file              | `f695659a2609`  |
| 577    | No file              | `f695659a2609`  |
| 569    | No file              | `f695659a2609`  |
| 561    | No file              | `f695659a2609`  |
| 554    | No file              | `f695659a2609`  |
| 542    | No file              | `f695659a2609`  |
| 532    | No file              | `f695659a2609`  |
| 531    | No file              | `f695659a2609`  |
| 526    | No file              | `f695659a2609`  |
| 521    | No file              | `f695659a2609`  |
| 517    | No file              | `f695659a2609`  |
| 510    | No file              | `f695659a2609`  |
| 508    | No file              | `f695659a2609`  |
| 504    | No file              | `f695659a2609`  |
| 497    | No file              | `f695659a2609`  |
| 491    | No file              | `f695659a2609`  |
| 485    | No file              | `f695659a2609`  |
| 478    | No file              | `f695659a2609`  |
| 472    | No file              | `f695659a2609`  |
| 466    | No file              | `f695659a2609`  |
| 457    | No file              | `f695659a2609`  |
| 452    | No file              | `f695659a2609`  |
| 449    | No file              | `f695659a2609`  |
| 435    | No file              | `f695659a2609`  |

<!-- versions:end -->

## Companion Files

| File                    | Required | Role                                                                 |
| ----------------------- | -------- | -------------------------------------------------------------------- |
| `guildquestoffset.dbss` | Optional | `quest_no -> (data_offset, data_size)` of every row; the rows carry their own counts and can be walked without it |
| `languagedata_en.loc`   | Optional | Mission texts (type `27`, `str_id1` = `quest_no`), item names (type `0`) and the mission type names (type `37`) |

All multi-byte values are little-endian.

## Layout 6

Client 3561 widened the character key to a u32, so a Reward Entry is 180 bytes.

### File Layout

| Offset  | Type       | Field | Notes                                        |
| ------- | ---------- | ----- | -------------------------------------------- |
| `+0x00` | u32        | count | Number of rows; `140` on client 3474         |
| `+0x04` | Row[count] | rows  | Back to back to the end of the file; see Row |

### Row (variable: 100 bytes + texts and lists)

Strings are a u64 character count followed by UTF-16LE code units, with no
terminator. Counts in the Notes column are from client 3474.

| Offset                              | Type                                | Field                      | Notes |
| ----------------------------------- | ----------------------------------- | -------------------------- | ----- |
| `+0x00`                             | u32                                 | quest_no                   | Mission number, unique per row; the index key and LOC type 27 `str_id1` |
| `+0x04`                             | str16                               | complete_condition         | Completion script: `killallmonster(1250);`, `gatheritem(6185,0,375);`, `killMonsterGroup(125,10);`, `gatherfishwithgrade(...)`, `barterexchange(...)`, `clearblacktemple(...)` |
| `complete_condition+0x00`           | str16                               | complete_condition_text_kr | Korean objective, e.g. `모든 몬스터 처치;`; LOC type 27 `str_id4` 2 is its translation |
| `complete_condition_text_kr+0x00`   | u16                                 | quest_level                | `1`, `6`, `8`, `12`, `13`, `17` or `18`; see [Mission Levels](#mission-levels) |
| `complete_condition_text_kr+0x02`   | str16                               | title_kr                   | Korean title, e.g. `[토벌] 영예로운 그믐달 길드의 토벌 의뢰` |
| `title_kr+0x00`                     | str16                               | description_kr             | Korean description with PAColor markup |
| `description_kr+0x00`               | str16                               | icon_path                  | `Icon/Quest/0_Guild_Combat.dds` and 14 more paths under `Icon/Quest/0_Guild_` |
| `icon_path+0x00`                    | u32                                 | limit_minute               | Time limit in minutes, `60` to `600` |
| `icon_path+0x04`                    | u32                                 | need_item_key              | Item paid to accept the mission, packed as `enchant_level << 24 \| item_id`; Silver (`1`) on every row |
| `icon_path+0x08`                    | i64                                 | need_item_count            | Amount of `need_item_key`, `10,000` to `200,000` |
| `icon_path+0x10`                    | u8                                  | is_preoccupancy            | `0` on every row |
| `icon_path+0x11`                    | u32                                 | base_reward_count          | `6` to `9` |
| `icon_path+0x15`                    | Reward Entry[base_reward_count]     | base_rewards               | See Reward Entry |
| `base_rewards+0x00`                 | u32                                 | select_reward_count        | `0` on every row; see Field Names |
| `base_rewards+0x04`                 | Reward Entry[select_reward_count]   | select_rewards             | Empty on every row |
| `select_rewards+0x00`               | u32                                 | season_reward_count        | `0` on every row |
| `select_rewards+0x04`               | Reward Entry[season_reward_count]   | season_rewards             | Empty on every row |
| `season_rewards+0x00`               | i64                                 | reward_sell_price          | What a vendor pays for the rewards, see [Reward Group Value](quest_dbss.md#reward-group-value) |
| `season_rewards+0x08`               | u32                                 | contents_group_count       | `1` to `8` |
| `season_rewards+0x0C`               | u32[contents_group_count]           | contents_group_hashes      | `key_hash()` of each contents group key in decimal, as in [`skillsimply.dbss`](skillsimply_dbss.md); see Notes |
| `contents_group_hashes+0x00`        | u8                                  | guild_quest_type           | See [Mission Types](#mission-types) |
| `contents_group_hashes+0x01`        | u32                                 | unknown_value_count        | `0` on 76 rows, `1` on 48, `5` on 16 |
| `contents_group_hashes+0x05`        | u32[unknown_value_count]            | unknown_values             | `5` alone, or `1, 2, 3, 4, 6`; see Open Questions |
| `unknown_values+0x00`               | u32                                 | unknown_after_unknown_values       | `1` on exactly the 64 rows with `unknown_values`, else `0` |
| `unknown_values+0x04`               | u32                                 | unknown_end                | `0` on every row; the row ends here |

### Reward Entry (180 bytes)

The `gc::QuestRewardElement` members of the 2016 client, byte-packed, then
the members of the later reward types, as in the
[`quest.dbss` Reward Entry](quest_dbss.md#reward-entry-180-bytes). Every
guild mission entry is an item; the tail holds no value apart from two
`16` bytes. See [Field Names](#field-names) for how the offsets were
placed.

| Offset  | Type       | Field                | Notes |
| ------- | ---------- | -------------------- | ----- |
| `+0x00` | u32        | reward_type          | `gc::RewardType`: `0` exp, `1` skill exp, `2` life exp, `3` item, `4` amity; `3` on all 999 entries |
| `+0x04` | i64        | experience           | `0` on every entry |
| `+0x0C` | i32        | skill_experience     | `0` on every entry |
| `+0x10` | i32        | product_experience   | `0` on every entry |
| `+0x14` | u8         | life_experience_type | `15` on every entry |
| `+0x15` | i32        | life_experience      | `0` on every entry |
| `+0x19` | u32        | item_key             | Reward item, packed as `need_item_key`; enchant level `0` on every entry |
| `+0x1D` | i64        | item_count           | Amount of `item_key` |
| `+0x25` | u32        | intimacy_character   | `0` on every entry |
| `+0x29` | i32        | intimacy_value       | `0` on every entry |
| `+0x2D` | i32        | mental_card_key      | Knowledge of a type `5` reward; `0` on every entry |
| `+0x31` | u16        | coupon               | Coupon number of a type `6` reward. `0` on every entry |
| `+0x33` | u8         | exp_grade            | `expgrade()` argument of a type `7` reward; `0` on every entry |
| `+0x34` | u32        | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x38` | bytes[49]  | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `16`, then zeros, on every entry |
| `+0x69` | bytes[53]  | family_stat          | The `quest.dbss` [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes); `family_stat_type` `16` (no stat) on every entry |
| `+0x9E` | i32        | unknown_9c           | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open. `0` on every entry |
| `+0xA2` | u32        | max_fever_point      | Agris Fever max points of a type `17` reward; `0` on every entry |
| `+0xA6` | u32        | add_fever_point      | Agris Fever recovery points of a type `17` reward; `0` on every entry |
| `+0xAA` | u8         | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `0` on every entry |
| `+0xAB` | u8         | season_no            | Season of a type `18` reward; `0` on every entry |
| `+0xAC` | i64        | explore_exp          | Contribution EXP of a type `9` reward; `0` on every entry |

### `guildquestoffset.dbss`

| Offset  | Type              | Field | Notes                              |
| ------- | ----------------- | ----- | ---------------------------------- |
| `+0x00` | u32               | count | Equals the `guildquest.dbss` count |
| `+0x04` | Offset Row[count] | rows  | No magic, no trailer               |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                   |
| ------- | ---- | ----------- | --------------------------------------- |
| `+0x00` | u32  | quest_no    | Key of the row it points at             |
| `+0x04` | u32  | data_offset | Row start in `guildquest.dbss`, at `quest_no` |
| `+0x08` | u32  | data_size   | Size of the whole row                   |

Read by `parse_bare_u32_offset_rows()` in `_common/pabr_offset.py`.
Neither the index rows nor the data rows are sorted by `quest_no`, and the
two orders differ. Sorted by `data_offset`, the index rows tile
`guildquest.dbss` from `+0x04` to the end of the file with no gap on
clients 1784 and 3474.

## Layout 5

A Reward Entry is 178 bytes, with a u16 `intimacy_character`.

### Reward Entry (178 bytes)

| Offset  | Type       | Field                | Notes |
| ------- | ---------- | -------------------- | ----- |
| `+0x00` | u32        | reward_type | |
| `+0x04` | i64        | experience | |
| `+0x0C` | i32        | skill_experience | |
| `+0x10` | i32        | product_experience | |
| `+0x14` | u8         | life_experience_type | |
| `+0x15` | i32        | life_experience | |
| `+0x19` | u32        | item_key | |
| `+0x1D` | i64        | item_count | |
| `+0x25` | u16        | intimacy_character | |
| `+0x27` | i32        | intimacy_value | |
| `+0x2B` | i32        | mental_card_key | |
| `+0x2F` | u16        | coupon | |
| `+0x31` | u8         | exp_grade | |
| `+0x32` | u32        | instance_contents_point | |
| `+0x36` | bytes[49]  | character_stat | |
| `+0x67` | bytes[53]  | family_stat | |
| `+0x9C` | i32        | unknown_9c | |
| `+0xA0` | u32        | max_fever_point | |
| `+0xA4` | u32        | add_fever_point | |
| `+0xA8` | u8         | has_add_fever_drop_rate | |
| `+0xA9` | u8         | season_no | |
| `+0xAA` | i64        | explore_exp | |

## Layout 4

The Reward Entry is 182 bytes: `battle_pass_point` follows `season_no`.

### Reward Entry (182 bytes)

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             | |
| `+0x04` | i64       | experience              | |
| `+0x0C` | i32       | skill_experience        | |
| `+0x10` | i32       | product_experience      | |
| `+0x14` | u8        | life_experience_type    | |
| `+0x15` | i32       | life_experience         | |
| `+0x19` | u32       | item_key                | |
| `+0x1D` | i64       | item_count              | |
| `+0x25` | u16       | intimacy_character      | |
| `+0x27` | i32       | intimacy_value          | |
| `+0x2B` | i32       | mental_card_key         | |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8        | exp_grade               | |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes) |
| `+0x9C` | i32       | unknown_9c              | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open |
| `+0xA0` | u32       | max_fever_point         | |
| `+0xA4` | u32       | add_fever_point         | |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xA9` | u8        | season_no               | |
| `+0xAA` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xAE` | i64       | explore_exp             | |

## Layout 3

The row ends with the boss fields of the source sheet in place of
`unknown_values`. The Reward Entry is that of Layout 4. Notes in the table are
from client 1784.

### Row (variable: 100 bytes + texts and lists)

| Offset                              | Type                                | Field                      | Notes |
| ----------------------------------- | ----------------------------------- | -------------------------- | ----- |
| `+0x00`                             | u32                                 | quest_no                   | `1` to `3619` on client 1784 |
| `+0x04`                             | str16                               | complete_condition         | |
| `complete_condition+0x00`           | str16                               | complete_condition_text_kr | |
| `complete_condition_text_kr+0x00`   | u16                                 | quest_level                | `1` on every row |
| `complete_condition_text_kr+0x02`   | str16                               | title_kr                   | |
| `title_kr+0x00`                     | str16                               | description_kr             | |
| `description_kr+0x00`               | str16                               | icon_path                  | `0_Guild_Combat`, `0_Guild_Product` or `0_Guild_Trade` |
| `icon_path+0x00`                    | u32                                 | limit_minute               | |
| `icon_path+0x04`                    | u32                                 | need_item_key              | |
| `icon_path+0x08`                    | i64                                 | need_item_count            | |
| `icon_path+0x10`                    | u8                                  | is_preoccupancy            | |
| `icon_path+0x11`                    | u32                                 | base_reward_count          | |
| `icon_path+0x15`                    | Reward Entry[base_reward_count]     | base_rewards               | |
| `base_rewards+0x00`                 | u32                                 | select_reward_count        | `0` on every row |
| `base_rewards+0x04`                 | Reward Entry[select_reward_count]   | select_rewards             | Empty on every row |
| `select_rewards+0x00`               | u32                                 | season_reward_count        | `0` on every row |
| `select_rewards+0x04`               | Reward Entry[season_reward_count]   | season_rewards             | Empty on every row |
| `season_rewards+0x00`               | i64                                 | reward_sell_price          | What a vendor pays for the rewards, see [Reward Group Value](quest_dbss.md#reward-group-value) |
| `season_rewards+0x08`               | u32                                 | contents_group_count       | |
| `season_rewards+0x0C`               | u32[contents_group_count]           | contents_group_hashes      | |
| `contents_group_hashes+0x00`        | u8                                  | guild_quest_type           | `0`, `1` or `2` |
| `contents_group_hashes+0x01`        | u32                                 | boss_spawn_type            | `0` on 273 rows, `1` to `5` on the other 66 |
| `contents_group_hashes+0x05`        | u32                                 | boss_spawn_cost            | `1` on the rows with a `boss_spawn_type`, else `0` |
| `contents_group_hashes+0x09`        | u32                                 | unknown_end                | `0` on every row |

## Layout 2

The Reward Entry is 186 bytes: it has `family_stat_point` and `bonus_money_rate`
in place of `unknown_9c`.

### Reward Entry (186 bytes)

| Offset  | Type      | Field                   | Notes |
| ------- | --------- | ----------------------- | ----- |
| `+0x00` | u32       | reward_type             | |
| `+0x04` | i64       | experience              | |
| `+0x0C` | i32       | skill_experience        | |
| `+0x10` | i32       | product_experience      | |
| `+0x14` | u8        | life_experience_type    | |
| `+0x15` | i32       | life_experience         | |
| `+0x19` | u32       | item_key                | |
| `+0x1D` | i64       | item_count              | |
| `+0x25` | u16       | intimacy_character      | |
| `+0x27` | i32       | intimacy_value          | |
| `+0x2B` | i32       | mental_card_key         | |
| `+0x2F` | u16       | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8        | exp_grade               | |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49] | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types) |
| `+0x67` | bytes[53] | family_stat             | See [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes) |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward |
| `+0xA4` | u32       | max_fever_point         | |
| `+0xA8` | u32       | add_fever_point         | |
| `+0xAC` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAD` | u8        | season_no               | |
| `+0xAE` | i32       | battle_pass_point       | Points of a type `19` reward |
| `+0xB2` | i64       | explore_exp             | |

## Layout 1

The Reward Entry is 188 bytes: `edan_pass_open` follows `bonus_money_rate`.

### Reward Entry (188 bytes)

| Offset  | Type       | Field                   | Notes |
| ------- | ---------- | ----------------------- | ----- |
| `+0x00` | u32        | reward_type             | `3` on every entry |
| `+0x04` | i64        | experience              | |
| `+0x0C` | i32        | skill_experience        | |
| `+0x10` | i32        | product_experience      | |
| `+0x14` | u8         | life_experience_type    | `15` on every entry |
| `+0x15` | i32        | life_experience         | |
| `+0x19` | u32        | item_key                | |
| `+0x1D` | i64        | item_count              | |
| `+0x25` | u16        | intimacy_character      | |
| `+0x27` | i32        | intimacy_value          | |
| `+0x2B` | i32        | mental_card_key         | |
| `+0x2F` | u16        | coupon                  | Coupon number of a type `6` reward |
| `+0x31` | u8         | exp_grade               | |
| `+0x32` | u32        | instance_contents_point | Points of a type `10` reward |
| `+0x36` | bytes[49]  | character_stat          | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `16`, then zeros, on every entry |
| `+0x67` | bytes[53]  | family_stat             | `family_stat_type` `16` on every entry |
| `+0x9C` | i32        | family_stat_point       | Points of a type `13` reward. `0` on every entry |
| `+0xA0` | i32        | bonus_money_rate        | Rate of a type `15` reward. `0` on every entry |
| `+0xA4` | u16        | edan_pass_open          | Argument of a type `16` reward. `0` on every entry |
| `+0xA6` | u32        | max_fever_point         | |
| `+0xAA` | u32        | add_fever_point         | |
| `+0xAE` | u8         | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAF` | u8         | season_no               | |
| `+0xB0` | i32        | battle_pass_point       | Points of a type `19` reward. `0` on every entry |
| `+0xB4` | i64        | explore_exp             | |

## Mission Types

`guild_quest_type` picks the tab of the guild mission list. In
`panel_guildquestlist_all_2.luac`, `HandleEventLUp_GuildQuest_SelectType`
turns tab 1 to 3 into type 0 to 2 and the last tab (4) into type 4, and
`HandleEventOnOut_GuildQuest_Type_ShowSimpleTooltip` names each tab with a
`RESOURCE` sheet key. No tab shows type `3`. Counts and names from client 3474:

| Value | `RESOURCE` key                          | Tab name         | Rows | Completion scripts |
| ----- | --------------------------------------- | ---------------- | ---- | ------------------ |
| `0`   | `PANEL_GUILDQUEST_QUESTTYPE_BATTLE`     | Subjugation      | 32   | `killallmonster`, `killMonsterGroup` |
| `1`   | `PANEL_GUILDQUEST_QUESTTYPE_LIFE`       | Life             | 64   | `gatheritem`, `gatherfishwithgrade` |
| `2`   | `PANEL_GUILDQUEST_QUESTTYPE_TRADE`      | Trading          | 16   | `barterexchange` |
| `4`   | `PANEL_GUILDQUEST_QUESTTYPE_BOSSBATTLE` | Boss Subjugation | 28   | `clearblacktemple` |

Client 1784 has types `0` (226 rows), `1` (64) and `2` (49), the last with
45 `exchangeitem` delivery scripts and 4 `barterexchange` ones.

## Mission Levels

On client 3474 each mission type uses four `quest_level` values with the
same number of rows each: `1`, `8`, `13` and `18` for Subjugation, Trading
and Boss Subjugation, `1`, `6`, `12` and `17` for Life. Within a series
the level rises with the objective, for example `killallmonster(1250)` and
`(2500)` at `1`, `(3750)` and `(5000)` at `8`.

The mission grade that `getGuildQuestGrade()` returns (`1` to `4`, Small
to Extra Large) is the rank of `quest_level` within its type: the lowest
level is Small, the highest Extra Large. I checked in game that the grade
in the guild mission window follows the level tier.

## Field Names

The names follow the 2016 `gc::GuildQuestStaticStatus` and the
`GuildQuest_Table` sheet of a private server's `DataSheets.bexcel` on
client 1784. The 2016 struct lists `_completeConditionString`,
`_completeConditionText`, `_activityPerDemand`, `_rewardGroup`,
`_questLevel` (`unsigned short`), `_questName`, `_questDesc`, `_questIcon`,
`_limitMinute`, `_itemKey`, `_itemCount` (`__int64`), `_isPreoccupancy`
(`bool`), `_expectedPrice`, `_restricted`, `_questNo` and
`_contentsGroupKey`. The row stores the strings, `quest_level` and the
accept fields in that order; `quest_level` is the only u16 and
`is_preoccupancy` the only u8 of the struct in their places.

All 339 rows of client 1784 are in the sheet (762 rows), and the file
matches it on all 339 for these columns:

| Field                      | Sheet column            | Notes |
| -------------------------- | ----------------------- | ----- |
| `quest_no`                 | `GuildQuestNo`          | |
| `complete_condition`       | `CompleteCondition`     | Line breaks aside |
| `complete_condition_text_kr` | `CompleteConditionText` | Line breaks aside |
| `quest_level`              | `QuestLv`               | `1` on every row of both |
| `title_kr`                 | `Title`                 | |
| `description_kr`           | `Desc`                  | Line breaks aside |
| `icon_path`                | `QuestIcon`             | |
| `limit_minute`             | `LimitMinute`           | |
| `need_item_key`            | `NeedItemKey`           | `1` on every row of both |
| `need_item_count`          | `NeeItemCount`          | |
| `is_preoccupancy`          | `Preoccupancy`          | `0` on every row of both |
| `contents_group_hashes`    | `ContentsGroupKey`      | The comma list, hashed, in sheet order |
| `guild_quest_type`         | `GuildQuestType`        | |
| `boss_spawn_type`          | `BossSpawnType`         | Empty in the sheet where the file has `0` |
| `boss_spawn_cost`          | `BossSpawnCost`         | Empty in the sheet where the file has `0` |

`base_rewards` is the sheet's `Reward` script, `item(item_id,enchant,count);`
per reward: on all 339 rows every file reward is in the script, which lists
1 to 4 more items than the file (a private server's edits). The sheet's
`ActivityPerDemand` (`200` on row 1) and `ExpectedPrice` (empty on every
row) match no field.

`select_reward_count` and `select_rewards` follow the 2016
`gc::QuestRewardGroup` order (`_baseReward`, `_selectReward`) and the
shape of [`quest.dbss`](quest_dbss.md), where the same slot holds a
filled select list on client 3474. The guild missions leave it empty on
every row of both clients; the Lua reads it through
`ToClient_getCurrentGuildQuestSelectRewardCount()`.

The Reward Entry fields are the `gc::QuestRewardElement` members in order,
pointers dropped and no padding: `_type`, `_experience` (`__int64`),
`_skillExperience`, `_productExperience`, `_lifeExperienceType` (one
byte), `_lifeExperience`, `_itemEnchantKey`, `_itemCount` (`__int64`),
`_intimacyCharacter` (`unsigned short`) and `_intimacyValue`. The same
178-byte entry holds the rewards of [`quest.dbss`](quest_dbss.md), where
every reward type is used: on client 3474 its type `0` entries hold their
value at `+0x04`, type `1` at `+0x0C`, type `2` its life skill at `+0x14`
and its amount at `+0x15`, type `3` at `+0x19` and `+0x1D`, and type `4` at
`+0x25` and `+0x27`, the offsets these sizes give. The enum values are the
2016 `gc::RewardType` (`eRewardItem` = `3`). `life_experience_type` is `15`
on every entry of a type other than `2` in both files. The client Lua reads
the entries through `getGuildQuestBaseRewardAt()`, `getType()`
(`__eRewardItem`), `getItemEnchantKey()` and `getItemCount()`.

calpheonlabs (`guildquest.dbss.mdx`, capture PAZ 3595) starts each reward 4
bytes later and reads the `03` that opens the next entry as a trailing
"controlCode174" of 0 or 3; the `gc::RewardType` enum and the
`quest.dbss` entries put `reward_type` at `+0x00`.

## Localization

LOC type 27 holds the mission texts under `str_id1` = `quest_no`, with
`str_id4` `0` the title, `1` the description and `2` the objective. All 140
missions of client 3474 have the three, for example 5001: `[Subjugation]
Glorious Old Moon Guild's Monster Mission`, `Defeat any monster;`. The
type has 1,097 missions on client 3474, more than the file holds.

## Notes

- Contents group `1177` is in the list of exactly the 56 missions with a
  `0_Guild_Honor_` icon and a `Glorious` title (`quest_no` 5001 to 6008 on
  client 3474), and `863` in that of exactly the 28 Boss Subjugation
  missions. `panel_guildquestlist_all_1.luac` shows a mission with
  `isGuildHonorBenefitQuest()` only when `_ContentsGroup_GuildHonorSystem`
  is on and the guild's honor points unlock it.
- Every contents group hash decodes to a key below `0x10000` on clients
  1784 and 3474 (`contents_group_key()` in `_common/contents_group.py`).
- `killMonsterGroup(group, count)` counts kills of the characters whose
  `character_group` in
  [`characterstatic.dbss`](characterstatic_dbss.md#character-group) is
  `group`; the 2016 `gc::KillMonsterGroup` names the argument
  `_characterGroupKey`. On client 3474 the 16 rows with the script use two
  groups: `84` on 8 rows (objective `마고리아 해양 몬스터 처치`, Margoria
  sea monsters; 35 characters such as `21449` Nineshark and `28682`
  Lyngbakr) and `125` on 8 rows (`굶주린 마고리아 해양 몬스터 처치`, hungry
  Margoria sea monsters; `21415` Hekaru and `21416` Ocean Stalker). In the
  `GuildQuest_Table` sheet (client 1784) all 41 keys of the 504
  `killMonsterGroup` calls are `CharacterGroup` values of the
  `Character_Table` sheet. The keys of
  [`monstergroup.dbss`](monstergroup_dbss.md) (`1` to `36`) are a
  different key set. The Kill Groups column shows each call as the group
  key, the kill count and the group's character names, as in
  [`quest.dbss`](quest_dbss.md#notes) (`_common/quest/kill_monster_group.py`).
- Client 1784 has 339 rows, client 3474 140; no `quest_no` is in both.
- The mission list Lua names the guild size of a mission with
  `getGuildQuestGrade()` (`1` Small to `4` Extra Large, `GAME` keys
  `LUA_GUILD_QUEST_SMALL` to `LUA_GUILD_QUEST_BIGGEST`). No row field holds
  `1` to `4`.

## Open Questions

### `unknown_values`

The list came with client 2849, when the boss fields went and the table shrank
from 446 to 120 missions. Its numbers changed later:

| Clients      | Land missions    | Sea missions |
| ------------ | ---------------- | ------------ |
| 2849 to 3133 | 1, 2, 3, 5       | 4            |
| 3158         | 1, 2, 3, 5, 7, 8 | 4            |
| 3186 to 3537 | 1, 2, 3, 4, 6    | 5            |

On client 3537 the land list is on the `killallmonster` missions and the sea
list on the Margoria monster, fishing and barter missions.
`unknown_after_unknown_values` is `1` exactly when the list has values. So the
numbers belong to an enum that was renumbered between clients 3158 and 3186.
calpheonlabs reads the list as region groups, `5` the sea, and the flag as "has
region restriction", which fits but is not confirmed. The numbers are no
territory keys (Balenos is `0` and would be missing), no `national_key` of
`territoryinfo.bss` and no `region_type` of `regioninfo.bss`, whose values did
not change between those clients. No client Lua or enum names them, and client
1784 does not have the field.

### `unknown_end`

The last u32 is `0` on every row. In the game code of client 1784 the loader of
the sheet has no column for it, and reads no `IsMainQuest`, the sheet's last
column.
