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

| Layout | File                    | Known             | Unknown        |
| ------ | ----------------------- | ----------------- | -------------- |
| 6      | `guildquest.dbss`       | 244,344 B (99.1%) | 2,192 B (0.9%) |
| 6      | `guildquestoffset.dbss` | 1,684 B (100.0%)  | 0 B (0.0%)     |
| 5      | `guildquest.dbss`       | 242,346 B (99.1%) | 2,192 B (0.9%) |
| 5      | `guildquestoffset.dbss` | 1,684 B (100.0%)  | 0 B (0.0%)     |
| 4      | `guildquest.dbss`       | 212,636 B (99.2%) | 1,664 B (0.8%) |
| 4      | `guildquestoffset.dbss` | 1,444 B (100.0%)  | 0 B (0.0%)     |
| 3      | `guildquest.dbss`       | 837,596 B (99.8%) | 1,784 B (0.2%) |
| 3      | `guildquestoffset.dbss` | 5,356 B (100.0%)  | 0 B (0.0%)     |
| 2      | `guildquest.dbss`       | 735,116 B (99.8%) | 1,560 B (0.2%) |
| 2      | `guildquestoffset.dbss` | 4,684 B (100.0%)  | 0 B (0.0%)     |
| 1      | `guildquest.dbss`       | 740,944 B (99.8%) | 1,560 B (0.2%) |
| 1      | `guildquestoffset.dbss` | 4,684 B (100.0%)  | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 6             | `a4f8e065c48c`  |
| 3537   | Layout 5             | `a4f8e065c48c`  |
| 3483   | Layout 5             | `a4f8e065c48c`  |
| 3482   | Layout 5             | `a4f8e065c48c`  |
| 3474   | Layout 5             | `a4f8e065c48c`  |
| 3473   | Layout 5             | `a4f8e065c48c`  |
| 3464   | Layout 5             | `a4f8e065c48c`  |
| 3458   | Layout 5             | `a4f8e065c48c`  |
| 3454   | Layout 5             | `a4f8e065c48c`  |
| 3444   | Layout 5             | `a4f8e065c48c`  |
| 3435   | Layout 5             | `a4f8e065c48c`  |
| 3426   | Layout 5             | `a4f8e065c48c`  |
| 3418   | Layout 5             | `a4f8e065c48c`  |
| 3412   | Layout 5             | `a4f8e065c48c`  |
| 3402   | Layout 5             | `a4f8e065c48c`  |
| 3396   | Layout 5             | `a4f8e065c48c`  |
| 3387   | Layout 5             | `a4f8e065c48c`  |
| 3381   | Layout 5             | `a4f8e065c48c`  |
| 3373   | Layout 5             | `a4f8e065c48c`  |
| 3364   | Layout 5             | `a4f8e065c48c`  |
| 3356   | Layout 5             | `a4f8e065c48c`  |
| 3349   | Layout 5             | `a4f8e065c48c`  |
| 3342   | Layout 5             | `a4f8e065c48c`  |
| 3335   | Layout 5             | `a4f8e065c48c`  |
| 3326   | Layout 5             | `a4f8e065c48c`  |
| 3321   | Layout 5             | `a4f8e065c48c`  |
| 3314   | Layout 5             | `a4f8e065c48c`  |
| 3303   | Layout 5             | `a4f8e065c48c`  |
| 3302   | Layout 5             | `a4f8e065c48c`  |
| 3293   | Layout 5             | `a4f8e065c48c`  |
| 3283   | Layout 5             | `a4f8e065c48c`  |
| 3275   | Layout 5             | `a4f8e065c48c`  |
| 3267   | Layout 5             | `a4f8e065c48c`  |
| 3258   | Layout 5             | `a4f8e065c48c`  |
| 3251   | Layout 5             | `a4f8e065c48c`  |
| 3242   | Layout 5             | `a4f8e065c48c`  |
| 3235   | Layout 5             | `a4f8e065c48c`  |
| 3229   | Layout 5             | `a4f8e065c48c`  |
| 3212   | Layout 5             | `a4f8e065c48c`  |
| 3203   | Layout 5             | `a4f8e065c48c`  |
| 3193   | Layout 5             | `a4f8e065c48c`  |
| 3186   | Layout 5             | `a4f8e065c48c`  |
| 3177   | Layout 5             | `a4f8e065c48c`  |
| 3169   | Layout 5             | `a4f8e065c48c`  |
| 3158   | Layout 5             | `a4f8e065c48c`  |
| 3151   | Layout 5             | `a4f8e065c48c`  |
| 3144   | Layout 5             | `a4f8e065c48c`  |
| 3133   | Layout 5             | `a4f8e065c48c`  |
| 3125   | Layout 5             | `a4f8e065c48c`  |
| 3118   | Layout 5             | `a4f8e065c48c`  |
| 3111   | Layout 5             | `a4f8e065c48c`  |
| 3103   | Layout 5             | `a4f8e065c48c`  |
| 3095   | Layout 5             | `a4f8e065c48c`  |
| 3086   | Layout 5             | `a4f8e065c48c`  |
| 3072   | Layout 5             | `a4f8e065c48c`  |
| 3062   | Layout 5             | `a4f8e065c48c`  |
| 3052   | Layout 5             | `a4f8e065c48c`  |
| 3045   | Layout 5             | `a4f8e065c48c`  |
| 3037   | Layout 5             | `a4f8e065c48c`  |
| 3030   | Layout 5             | `a4f8e065c48c`  |
| 3021   | Layout 5             | `a4f8e065c48c`  |
| 3012   | Layout 5             | `a4f8e065c48c`  |
| 3002   | Layout 5             | `a4f8e065c48c`  |
| 2995   | Layout 5             | `a4f8e065c48c`  |
| 2987   | Layout 5             | `a4f8e065c48c`  |
| 2978   | Layout 5             | `a4f8e065c48c`  |
| 2970   | Layout 5             | `a4f8e065c48c`  |
| 2959   | Layout 5             | `a4f8e065c48c`  |
| 2951   | Layout 5             | `a4f8e065c48c`  |
| 2942   | Layout 5             | `a4f8e065c48c`  |
| 2935   | Layout 5             | `a4f8e065c48c`  |
| 2932   | Layout 5             | `a4f8e065c48c`  |
| 2923   | Layout 5             | `a4f8e065c48c`  |
| 2919   | Layout 4             | `a4f8e065c48c`  |
| 2907   | Layout 4             | `a4f8e065c48c`  |
| 2900   | Layout 4             | `a4f8e065c48c`  |
| 2891   | Layout 4             | `a4f8e065c48c`  |
| 2882   | Layout 4             | `a4f8e065c48c`  |
| 2872   | Layout 4             | `a4f8e065c48c`  |
| 2863   | Layout 4             | `a4f8e065c48c`  |
| 2855   | Layout 4             | `a4f8e065c48c`  |
| 2849   | Layout 4             | `a4f8e065c48c`  |
| 2844   | Layout 3             | `a4f8e065c48c`  |
| 2834   | Layout 3             | `a4f8e065c48c`  |
| 2825   | Layout 3             | `a4f8e065c48c`  |
| 2819   | Layout 3             | `a4f8e065c48c`  |
| 2811   | Layout 3             | `a4f8e065c48c`  |
| 2803   | Layout 3             | `a4f8e065c48c`  |
| 2794   | Layout 3             | `a4f8e065c48c`  |
| 2783   | Layout 3             | `a4f8e065c48c`  |
| 2774   | Layout 3             | `a4f8e065c48c`  |
| 2765   | Layout 3             | `a4f8e065c48c`  |
| 2756   | Layout 3             | `a4f8e065c48c`  |
| 2750   | Layout 3             | `a4f8e065c48c`  |
| 2743   | Layout 3             | `a4f8e065c48c`  |
| 2736   | Layout 3             | `a4f8e065c48c`  |
| 2726   | Layout 3             | `a4f8e065c48c`  |
| 2717   | Layout 3             | `a4f8e065c48c`  |
| 2709   | Layout 3             | `a4f8e065c48c`  |
| 2703   | Layout 3             | `a4f8e065c48c`  |
| 2695   | Layout 3             | `a4f8e065c48c`  |
| 2684   | Layout 3             | `a4f8e065c48c`  |
| 2672   | Layout 3             | `a4f8e065c48c`  |
| 2665   | Layout 3             | `a4f8e065c48c`  |
| 2657   | Layout 3             | `a4f8e065c48c`  |
| 2649   | Layout 3             | `a4f8e065c48c`  |
| 2644   | Layout 3             | `a4f8e065c48c`  |
| 2637   | Layout 3             | `a4f8e065c48c`  |
| 2629   | Layout 3             | `a4f8e065c48c`  |
| 2619   | Layout 3             | `a4f8e065c48c`  |
| 2612   | Layout 3             | `a4f8e065c48c`  |
| 2606   | Layout 3             | `a4f8e065c48c`  |
| 2602   | Layout 3             | `a4f8e065c48c`  |
| 2601   | Layout 3             | `a4f8e065c48c`  |
| 2592   | Layout 3             | `a4f8e065c48c`  |
| 2583   | Layout 3             | `a4f8e065c48c`  |
| 2575   | Layout 2             | `a4f8e065c48c`  |
| 2567   | Layout 2             | `a4f8e065c48c`  |
| 2560   | Layout 2             | `a4f8e065c48c`  |
| 2553   | Layout 2             | `a4f8e065c48c`  |
| 2545   | Layout 1             | `a4f8e065c48c`  |
| 2538   | Layout 1             | `a4f8e065c48c`  |
| 2529   | Layout 1             | `a4f8e065c48c`  |
| 2519   | Layout 1             | `a4f8e065c48c`  |
| 2513   | Layout 1             | `a4f8e065c48c`  |
| 2510   | Layout 1             | `a4f8e065c48c`  |
| 2507   | Layout 1             | `a4f8e065c48c`  |
| 2503   | Layout 1             | `a4f8e065c48c`  |
| 2498   | Layout 1             | `a4f8e065c48c`  |
| 2492   | Layout 1             | `a4f8e065c48c`  |
| 2487   | Layout 1             | `a4f8e065c48c`  |
| 2480   | Layout 1             | `a4f8e065c48c`  |
| 2474   | Layout 1             | `a4f8e065c48c`  |
| 2468   | Layout 1             | `a4f8e065c48c`  |
| 2460   | Layout 1             | `a4f8e065c48c`  |
| 2453   | Layout 1             | `a4f8e065c48c`  |
| 2444   | Layout 1             | `a4f8e065c48c`  |
| 2438   | Layout 1             | `a4f8e065c48c`  |
| 2434   | Layout 1             | `a4f8e065c48c`  |
| 2429   | Layout 1             | `a4f8e065c48c`  |
| 2421   | Layout 1             | `a4f8e065c48c`  |
| 2414   | Layout 1             | `a4f8e065c48c`  |
| 2407   | Layout 1             | `a4f8e065c48c`  |
| 2401   | Layout 1             | `a4f8e065c48c`  |
| 2397   | Layout 1             | `a4f8e065c48c`  |
| 2393   | Layout 1             | `a4f8e065c48c`  |
| 2384   | Layout 1             | `a4f8e065c48c`  |
| 2378   | Layout 1             | `a4f8e065c48c`  |
| 2372   | Layout 1             | `a4f8e065c48c`  |
| 2358   | Layout 1             | `a4f8e065c48c`  |
| 2352   | Layout 1             | `a4f8e065c48c`  |
| 2347   | Layout 1             | `a4f8e065c48c`  |
| 2343   | Layout 1             | `a4f8e065c48c`  |
| 2335   | Layout 1             | `a4f8e065c48c`  |
| 2327   | Layout 1             | `a4f8e065c48c`  |
| 2324   | Layout 1             | `a4f8e065c48c`  |
| 2319   | Layout 1             | `a4f8e065c48c`  |
| 2313   | Layout 1             | `a4f8e065c48c`  |
| 2308   | Layout 1             | `a4f8e065c48c`  |
| 2302   | Layout 1             | `a4f8e065c48c`  |
| 2295   | Layout 1             | `a4f8e065c48c`  |
| 2290   | Layout 1             | `a4f8e065c48c`  |
| 2284   | Layout 1             | `a4f8e065c48c`  |
| 2276   | Layout 1             | `a4f8e065c48c`  |
| 2269   | Layout 1             | `a4f8e065c48c`  |
| 2259   | Layout 1             | `a4f8e065c48c`  |
| 2250   | Layout 1             | `a4f8e065c48c`  |
| 2243   | Layout 1             | `a4f8e065c48c`  |
| 2235   | Layout 1             | `a4f8e065c48c`  |
| 2229   | Layout 1             | `a4f8e065c48c`  |
| 2224   | Layout 1             | `a4f8e065c48c`  |
| 2218   | Layout 1             | `a4f8e065c48c`  |
| 2215   | Layout 1             | `a4f8e065c48c`  |
| 2207   | Layout 1             | `a4f8e065c48c`  |
| 2203   | Layout 1             | `a4f8e065c48c`  |
| 2196   | Layout 1             | `a4f8e065c48c`  |
| 2192   | Layout 1             | `a4f8e065c48c`  |
| 2189   | Layout 1             | `a4f8e065c48c`  |
| 2183   | Layout 1             | `a4f8e065c48c`  |
| 2179   | Layout 1             | `a4f8e065c48c`  |
| 2171   | Layout 1             | `a4f8e065c48c`  |
| 2163   | Layout 1             | `a4f8e065c48c`  |
| 2156   | Layout 1             | `a4f8e065c48c`  |
| 2151   | Layout 1             | `a4f8e065c48c`  |
| 2147   | Layout 1             | `a4f8e065c48c`  |
| 2142   | Layout 1             | `a4f8e065c48c`  |
| 2138   | Layout 1             | `a4f8e065c48c`  |
| 2134   | Layout 1             | `a4f8e065c48c`  |
| 2130   | Layout 1             | `a4f8e065c48c`  |
| 2122   | Layout 1             | `a4f8e065c48c`  |
| 2107   | Layout 1             | `a4f8e065c48c`  |
| 2098   | Layout 1             | `a4f8e065c48c`  |
| 2089   | Layout 1             | `a4f8e065c48c`  |
| 2081   | Layout 1             | `a4f8e065c48c`  |
| 2073   | Layout 1             | `a4f8e065c48c`  |
| 2067   | Layout 1             | `a4f8e065c48c`  |
| 2063   | Layout 1             | `a4f8e065c48c`  |
| 2059   | Layout 1             | `a4f8e065c48c`  |
| 2052   | Layout 1             | `a4f8e065c48c`  |
| 2044   | Layout 1             | `a4f8e065c48c`  |
| 2039   | Layout 1             | `a4f8e065c48c`  |
| 2032   | Layout 1             | `a4f8e065c48c`  |
| 2025   | Layout 1             | `a4f8e065c48c`  |
| 2011   | Layout 1             | `a4f8e065c48c`  |
| 2005   | Layout 1             | `a4f8e065c48c`  |
| 2000   | Layout 1             | `a4f8e065c48c`  |
| 1996   | Layout 1             | `a4f8e065c48c`  |
| 1991   | Layout 1             | `a4f8e065c48c`  |
| 1985   | Layout 1             | `a4f8e065c48c`  |
| 1980   | Layout 1             | `a4f8e065c48c`  |
| 1969   | Layout 1             | `a4f8e065c48c`  |
| 1964   | Layout 1             | `a4f8e065c48c`  |
| 1958   | Layout 1             | `a4f8e065c48c`  |
| 1950   | Layout 1             | `a4f8e065c48c`  |
| 1945   | Layout 1             | `a4f8e065c48c`  |
| 1937   | Layout 1             | `a4f8e065c48c`  |
| 1933   | Layout 1             | `a4f8e065c48c`  |
| 1927   | Layout 1             | `a4f8e065c48c`  |
| 1921   | Layout 1             | `a4f8e065c48c`  |
| 1914   | Layout 1             | `a4f8e065c48c`  |
| 1908   | Layout 1             | `a4f8e065c48c`  |
| 1897   | Layout 1             | `a4f8e065c48c`  |
| 1892   | Layout 1             | `a4f8e065c48c`  |
| 1886   | Layout 1             | `a4f8e065c48c`  |
| 1881   | Layout 1             | `a4f8e065c48c`  |
| 1871   | Layout 1             | `a4f8e065c48c`  |
| 1866   | Layout 1             | `a4f8e065c48c`  |
| 1862   | Layout 1             | `a4f8e065c48c`  |
| 1854   | Layout 1             | `a4f8e065c48c`  |
| 1846   | Layout 1             | `a4f8e065c48c`  |
| 1838   | Layout 1             | `a4f8e065c48c`  |
| 1832   | Layout 1             | `a4f8e065c48c`  |
| 1826   | Layout 1             | `a4f8e065c48c`  |
| 1822   | Layout 1             | `a4f8e065c48c`  |
| 1818   | Layout 1             | `a4f8e065c48c`  |
| 1804   | Layout 1             | `a4f8e065c48c`  |
| 1794   | Layout 1             | `a4f8e065c48c`  |
| 1790   | Layout 1             | `a4f8e065c48c`  |
| 1784   | Layout 1             | `a4f8e065c48c`  |
| 1774   | Layout 1             | `a4f8e065c48c`  |
| 1771   | Layout 1             | `a4f8e065c48c`  |
| 1762   | Layout 1             | `a4f8e065c48c`  |
| 1759   | Layout 1             | `a4f8e065c48c`  |
| 1754   | Layout 1             | `a4f8e065c48c`  |
| 1749   | Layout 1             | `a4f8e065c48c`  |
| 1743   | Layout 1             | `a4f8e065c48c`  |
| 1737   | Layout 1             | `a4f8e065c48c`  |
| 1731   | Layout 1             | `a4f8e065c48c`  |
| 1725   | Layout 1             | `a4f8e065c48c`  |
| 1717   | Layout 1             | `a4f8e065c48c`  |
| 1710   | Layout 1             | `a4f8e065c48c`  |
| 1704   | Layout 1             | `a4f8e065c48c`  |
| 1698   | Layout 1             | `a4f8e065c48c`  |
| 1690   | Layout 1             | `a4f8e065c48c`  |
| 1685   | Layout 1             | `a4f8e065c48c`  |
| 1680   | Layout 1             | `a4f8e065c48c`  |
| 1674   | Layout 1             | `a4f8e065c48c`  |
| 1668   | Layout 1             | `a4f8e065c48c`  |
| 1659   | Layout 1             | `a4f8e065c48c`  |
| 1649   | Layout 1             | `a4f8e065c48c`  |
| 1642   | Layout 1             | `a4f8e065c48c`  |
| 1636   | Layout 1             | `a4f8e065c48c`  |
| 1628   | Layout 1             | `a4f8e065c48c`  |
| 1622   | Layout 1             | `a4f8e065c48c`  |
| 1614   | Layout 1             | `a4f8e065c48c`  |
| 1608   | Layout 1             | `a4f8e065c48c`  |
| 1602   | Layout 1             | `a4f8e065c48c`  |
| 1598   | Layout 1             | `a4f8e065c48c`  |
| 1594   | No documented layout | `a4f8e065c48c`  |
| 1590   | No documented layout | `a4f8e065c48c`  |
| 1587   | No documented layout | `a4f8e065c48c`  |
| 1584   | No documented layout | `a4f8e065c48c`  |
| 1579   | No documented layout | `a4f8e065c48c`  |
| 1572   | No documented layout | `a4f8e065c48c`  |
| 1565   | No documented layout | `a4f8e065c48c`  |
| 1559   | No documented layout | `a4f8e065c48c`  |
| 1554   | No documented layout | `a4f8e065c48c`  |
| 1547   | No documented layout | `a4f8e065c48c`  |
| 1537   | No documented layout | `a4f8e065c48c`  |
| 1529   | No documented layout | `a4f8e065c48c`  |
| 1524   | No documented layout | `a4f8e065c48c`  |
| 1519   | No documented layout | `a4f8e065c48c`  |
| 1509   | No documented layout | `a4f8e065c48c`  |
| 1506   | No documented layout | `a4f8e065c48c`  |
| 1504   | No documented layout | `a4f8e065c48c`  |
| 1500   | No documented layout | `a4f8e065c48c`  |
| 1493   | No documented layout | `a4f8e065c48c`  |
| 1489   | No documented layout | `a4f8e065c48c`  |
| 1485   | No documented layout | `a4f8e065c48c`  |
| 1481   | No documented layout | `a4f8e065c48c`  |
| 1474   | No documented layout | `a4f8e065c48c`  |
| 1466   | No documented layout | `a4f8e065c48c`  |
| 1462   | No documented layout | `a4f8e065c48c`  |
| 1459   | No documented layout | `a4f8e065c48c`  |
| 1453   | No documented layout | `a4f8e065c48c`  |
| 1450   | No documented layout | `a4f8e065c48c`  |
| 1445   | No documented layout | `a4f8e065c48c`  |
| 1439   | No documented layout | `a4f8e065c48c`  |
| 1433   | No documented layout | `a4f8e065c48c`  |
| 1430   | No documented layout | `a4f8e065c48c`  |
| 1426   | No documented layout | `a4f8e065c48c`  |
| 1421   | No documented layout | `a4f8e065c48c`  |
| 1417   | No documented layout | `a4f8e065c48c`  |
| 1416   | No documented layout | `a4f8e065c48c`  |
| 1409   | No documented layout | `a4f8e065c48c`  |
| 1405   | No documented layout | `a4f8e065c48c`  |
| 1401   | No documented layout | `a4f8e065c48c`  |
| 1396   | No documented layout | `a4f8e065c48c`  |
| 1391   | No documented layout | `a4f8e065c48c`  |
| 1390   | No documented layout | `a4f8e065c48c`  |
| 1386   | No documented layout | `a4f8e065c48c`  |
| 1381   | No documented layout | `a4f8e065c48c`  |
| 1379   | No documented layout | `a4f8e065c48c`  |
| 1372   | No documented layout | `a4f8e065c48c`  |
| 1366   | No documented layout | `a4f8e065c48c`  |
| 1364   | No documented layout | `a4f8e065c48c`  |
| 1363   | No documented layout | `a4f8e065c48c`  |
| 1360   | No documented layout | `a4f8e065c48c`  |
| 1358   | No documented layout | `a4f8e065c48c`  |
| 1355   | No documented layout | `a4f8e065c48c`  |
| 1351   | No documented layout | `a4f8e065c48c`  |
| 1348   | No documented layout | `a4f8e065c48c`  |
| 1346   | No documented layout | `a4f8e065c48c`  |
| 1341   | No documented layout | `a4f8e065c48c`  |
| 1340   | No documented layout | `a4f8e065c48c`  |
| 1338   | No documented layout | `a4f8e065c48c`  |
| 1335   | No documented layout | `a4f8e065c48c`  |
| 1333   | No documented layout | `a4f8e065c48c`  |
| 1329   | No documented layout | `a4f8e065c48c`  |
| 1327   | No documented layout | `a4f8e065c48c`  |
| 1324   | No documented layout | `a4f8e065c48c`  |
| 1321   | No documented layout | `a4f8e065c48c`  |
| 1319   | No documented layout | `a4f8e065c48c`  |
| 1318   | No documented layout | `a4f8e065c48c`  |
| 1316   | No documented layout | `a4f8e065c48c`  |
| 1313   | No documented layout | `a4f8e065c48c`  |
| 1311   | No documented layout | `a4f8e065c48c`  |
| 1309   | No documented layout | `a4f8e065c48c`  |
| 1304   | No documented layout | `a4f8e065c48c`  |
| 1292   | No documented layout | `a4f8e065c48c`  |
| 1286   | No documented layout | `a4f8e065c48c`  |
| 1280   | No documented layout | `a4f8e065c48c`  |
| 1276   | No documented layout | `a4f8e065c48c`  |
| 1267   | No documented layout | `a4f8e065c48c`  |
| 1261   | No documented layout | `a4f8e065c48c`  |
| 1256   | No documented layout | `a4f8e065c48c`  |
| 1250   | No documented layout | `a4f8e065c48c`  |
| 1246   | No documented layout | `a4f8e065c48c`  |
| 1239   | No file              | `a4f8e065c48c`  |
| 1230   | No file              | `a4f8e065c48c`  |
| 1226   | No file              | `a4f8e065c48c`  |
| 1220   | No file              | `a4f8e065c48c`  |
| 1217   | No file              | `a4f8e065c48c`  |
| 1211   | No file              | `a4f8e065c48c`  |
| 1210   | No file              | `a4f8e065c48c`  |
| 1208   | No file              | `a4f8e065c48c`  |
| 1203   | No file              | `a4f8e065c48c`  |
| 1197   | No file              | `a4f8e065c48c`  |
| 1194   | No file              | `a4f8e065c48c`  |
| 1192   | No file              | `a4f8e065c48c`  |
| 1187   | No file              | `a4f8e065c48c`  |
| 1183   | No file              | `a4f8e065c48c`  |
| 1177   | No file              | `a4f8e065c48c`  |
| 1173   | No file              | `a4f8e065c48c`  |
| 1167   | No file              | `a4f8e065c48c`  |
| 1164   | No file              | `a4f8e065c48c`  |
| 1156   | No file              | `a4f8e065c48c`  |
| 1149   | No file              | `a4f8e065c48c`  |
| 1144   | No file              | `a4f8e065c48c`  |
| 1137   | No file              | `a4f8e065c48c`  |
| 1132   | No file              | `a4f8e065c48c`  |
| 1127   | No file              | `a4f8e065c48c`  |
| 1122   | No file              | `a4f8e065c48c`  |
| 1118   | No file              | `a4f8e065c48c`  |
| 1114   | No file              | `a4f8e065c48c`  |
| 1109   | No file              | `a4f8e065c48c`  |
| 1102   | No file              | `a4f8e065c48c`  |
| 1096   | No file              | `a4f8e065c48c`  |
| 1088   | No file              | `a4f8e065c48c`  |
| 1081   | No file              | `a4f8e065c48c`  |
| 1076   | No file              | `a4f8e065c48c`  |
| 1069   | No file              | `a4f8e065c48c`  |
| 1064   | No file              | `a4f8e065c48c`  |
| 1058   | No file              | `a4f8e065c48c`  |
| 1051   | No file              | `a4f8e065c48c`  |
| 1044   | No file              | `a4f8e065c48c`  |
| 1036   | No file              | `a4f8e065c48c`  |
| 1026   | No file              | `a4f8e065c48c`  |
| 1016   | No file              | `a4f8e065c48c`  |
| 1009   | No file              | `a4f8e065c48c`  |
| 1005   | No file              | `a4f8e065c48c`  |
| 1000   | No file              | `a4f8e065c48c`  |
| 998    | No file              | `a4f8e065c48c`  |
| 990    | No file              | `a4f8e065c48c`  |
| 979    | No file              | `a4f8e065c48c`  |
| 972    | No file              | `a4f8e065c48c`  |
| 963    | No file              | `a4f8e065c48c`  |
| 955    | No file              | `a4f8e065c48c`  |
| 946    | No file              | `a4f8e065c48c`  |
| 938    | No file              | `a4f8e065c48c`  |
| 927    | No file              | `a4f8e065c48c`  |
| 911    | No file              | `a4f8e065c48c`  |
| 904    | No file              | `a4f8e065c48c`  |
| 899    | No file              | `a4f8e065c48c`  |
| 894    | No file              | `a4f8e065c48c`  |
| 885    | No file              | `a4f8e065c48c`  |
| 879    | No file              | `a4f8e065c48c`  |
| 872    | No file              | `a4f8e065c48c`  |
| 864    | No file              | `a4f8e065c48c`  |
| 855    | No file              | `a4f8e065c48c`  |
| 853    | No file              | `a4f8e065c48c`  |
| 845    | No file              | `a4f8e065c48c`  |
| 837    | No file              | `a4f8e065c48c`  |
| 829    | No file              | `a4f8e065c48c`  |
| 822    | No file              | `a4f8e065c48c`  |
| 814    | No file              | `a4f8e065c48c`  |
| 805    | No file              | `a4f8e065c48c`  |
| 794    | No file              | `a4f8e065c48c`  |
| 787    | No file              | `a4f8e065c48c`  |
| 780    | No file              | `a4f8e065c48c`  |
| 771    | No file              | `a4f8e065c48c`  |
| 760    | No file              | `a4f8e065c48c`  |
| 748    | No file              | `a4f8e065c48c`  |
| 741    | No file              | `a4f8e065c48c`  |
| 736    | No file              | `a4f8e065c48c`  |
| 731    | No file              | `a4f8e065c48c`  |
| 723    | No file              | `a4f8e065c48c`  |
| 711    | No file              | `a4f8e065c48c`  |
| 707    | No file              | `a4f8e065c48c`  |
| 697    | No file              | `a4f8e065c48c`  |
| 689    | No file              | `a4f8e065c48c`  |
| 683    | No file              | `a4f8e065c48c`  |
| 678    | No file              | `a4f8e065c48c`  |
| 670    | No file              | `a4f8e065c48c`  |
| 661    | No file              | `a4f8e065c48c`  |
| 656    | No file              | `a4f8e065c48c`  |
| 652    | No file              | `a4f8e065c48c`  |
| 643    | No file              | `a4f8e065c48c`  |
| 637    | No file              | `a4f8e065c48c`  |
| 630    | No file              | `a4f8e065c48c`  |
| 627    | No file              | `a4f8e065c48c`  |
| 621    | No file              | `a4f8e065c48c`  |
| 617    | No file              | `a4f8e065c48c`  |
| 615    | No file              | `a4f8e065c48c`  |
| 606    | No file              | `a4f8e065c48c`  |
| 599    | No file              | `a4f8e065c48c`  |
| 592    | No file              | `a4f8e065c48c`  |
| 586    | No file              | `a4f8e065c48c`  |
| 577    | No file              | `a4f8e065c48c`  |
| 569    | No file              | `a4f8e065c48c`  |
| 561    | No file              | `a4f8e065c48c`  |
| 554    | No file              | `a4f8e065c48c`  |
| 542    | No file              | `a4f8e065c48c`  |
| 532    | No file              | `a4f8e065c48c`  |
| 531    | No file              | `a4f8e065c48c`  |
| 526    | No file              | `a4f8e065c48c`  |
| 521    | No file              | `a4f8e065c48c`  |
| 517    | No file              | `a4f8e065c48c`  |
| 510    | No file              | `a4f8e065c48c`  |
| 508    | No file              | `a4f8e065c48c`  |
| 504    | No file              | `a4f8e065c48c`  |
| 497    | No file              | `a4f8e065c48c`  |
| 491    | No file              | `a4f8e065c48c`  |
| 485    | No file              | `a4f8e065c48c`  |
| 478    | No file              | `a4f8e065c48c`  |
| 472    | No file              | `a4f8e065c48c`  |
| 466    | No file              | `a4f8e065c48c`  |
| 457    | No file              | `a4f8e065c48c`  |
| 452    | No file              | `a4f8e065c48c`  |
| 449    | No file              | `a4f8e065c48c`  |
| 435    | No file              | `a4f8e065c48c`  |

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
| `+0x9E` | i32        | bonus_money_rate     | Rate of a type `15` reward, see [Field Names](quest_dbss.md#field-names). `0` on every entry |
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
| `+0x9C` | i32        | bonus_money_rate | |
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
| `+0x9C` | i32       | bonus_money_rate        | Rate of a type `15` reward, see [Field Names](quest_dbss.md#field-names) |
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

The Reward Entry is 186 bytes: `family_stat_point`
stands before `bonus_money_rate`.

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
`GuildQuest_Table` sheet of the version 1784 server datasheets. The 2016
struct lists `_completeConditionString`, `_completeConditionText`,
`_activityPerDemand`, `_rewardGroup`, `_questLevel` (`unsigned short`),
`_questName`, `_questDesc`, `_questIcon`, `_limitMinute`, `_itemKey`,
`_itemCount` (`__int64`), `_isPreoccupancy` (`bool`), `_expectedPrice`,
`_restricted`, `_questNo` and `_contentsGroupKey`. The row stores the
strings, `quest_level` and the accept fields in that order; `quest_level` is
the only u16 and `is_preoccupancy` the only u8 of the struct in their
places.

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
