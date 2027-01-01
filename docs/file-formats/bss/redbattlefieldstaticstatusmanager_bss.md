# `redbattlefieldstaticstatusmanager.bss` Format

## Purpose

The Red Battlefield settings: 28 unnamed times and limits, the banner text
and the banner and map textures of the Red Battlefield window (client 3474
on), and the reward items for a win and a loss. On client 3474 the banner
text is "Red Battlefield: Castle Ruins", the win reward Battlefield Token
x50, Skill EXP (Red Battlefield Win) and Combat Secret Book (S), the loss
reward Battlefield Token x10 and Skill EXP (Red Battlefield Lose).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                    | Bytes | Records       | Row bytes |
| ------ | -------------- | --------------------------------------- | ----- | ------------- | --------- |
| 9      | 3275 and later | `redbattlefieldstaticstatusmanager.bss` | 488   | 5 Reward Item | 12        |
| 8      | 3258 to 3267   | `redbattlefieldstaticstatusmanager.bss` | 202   | 4 Reward Item | 12        |
| 7      | 3242 to 3251   | `redbattlefieldstaticstatusmanager.bss` | 198   | 4 Reward Item | 12        |
| 6      | 3235           | `redbattlefieldstaticstatusmanager.bss` | 182   | 4 Reward Item | 12        |
| 5      | 2849 to 3229   | `redbattlefieldstaticstatusmanager.bss` | 178   | 4 Reward Item | 12        |
| 4      | 2844           | `redbattlefieldstaticstatusmanager.bss` | 194   | 6 Reward Item | 12        |
| 3      | 2819 to 2834   | `redbattlefieldstaticstatusmanager.bss` | 174   | 4 Reward Item | 12        |
| 2      | 2811           | `redbattlefieldstaticstatusmanager.bss` | 150   | 4 Reward Item | 12        |
| 1      | 2803           | `redbattlefieldstaticstatusmanager.bss` | 134   | 4 Reward Item | 12        |

| Layout | File                                    | Known         | Unknown       |
| ------ | --------------------------------------- | ------------- | ------------- |
| 9      | `redbattlefieldstaticstatusmanager.bss` | 358 B (73.4%) | 130 B (26.6%) |
| 8      | `redbattlefieldstaticstatusmanager.bss` | 72 B (35.6%)  | 130 B (64.4%) |
| 7      | `redbattlefieldstaticstatusmanager.bss` | 72 B (36.4%)  | 126 B (63.6%) |
| 6      | `redbattlefieldstaticstatusmanager.bss` | 72 B (39.6%)  | 110 B (60.4%) |
| 5      | `redbattlefieldstaticstatusmanager.bss` | 72 B (40.4%)  | 106 B (59.6%) |
| 4      | `redbattlefieldstaticstatusmanager.bss` | 96 B (49.5%)  | 98 B (50.5%)  |
| 3      | `redbattlefieldstaticstatusmanager.bss` | 72 B (41.4%)  | 102 B (58.6%) |
| 2      | `redbattlefieldstaticstatusmanager.bss` | 72 B (48.0%)  | 78 B (52.0%)  |
| 1      | `redbattlefieldstaticstatusmanager.bss` | 72 B (53.7%)  | 62 B (46.3%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 9 | `ca7f26b1dd94`  |
| 3561   | Layout 9 | `ca7f26b1dd94`  |
| 3537   | Layout 9 | `ca7f26b1dd94`  |
| 3483   | Layout 9 | `ca7f26b1dd94`  |
| 3482   | Layout 9 | `ca7f26b1dd94`  |
| 3474   | Layout 9 | `ca7f26b1dd94`  |
| 3473   | Layout 9 | `ca7f26b1dd94`  |
| 3464   | Layout 9 | `ca7f26b1dd94`  |
| 3458   | Layout 9 | `ca7f26b1dd94`  |
| 3454   | Layout 9 | `ca7f26b1dd94`  |
| 3444   | Layout 9 | `ca7f26b1dd94`  |
| 3435   | Layout 9 | `ca7f26b1dd94`  |
| 3426   | Layout 9 | `ca7f26b1dd94`  |
| 3418   | Layout 9 | `ca7f26b1dd94`  |
| 3412   | Layout 9 | `ca7f26b1dd94`  |
| 3402   | Layout 9 | `ca7f26b1dd94`  |
| 3396   | Layout 9 | `ca7f26b1dd94`  |
| 3387   | Layout 9 | `ca7f26b1dd94`  |
| 3381   | Layout 9 | `ca7f26b1dd94`  |
| 3373   | Layout 9 | `ca7f26b1dd94`  |
| 3364   | Layout 9 | `ca7f26b1dd94`  |
| 3356   | Layout 9 | `ca7f26b1dd94`  |
| 3349   | Layout 9 | `ca7f26b1dd94`  |
| 3342   | Layout 9 | `ca7f26b1dd94`  |
| 3335   | Layout 9 | `ca7f26b1dd94`  |
| 3326   | Layout 9 | `ca7f26b1dd94`  |
| 3321   | Layout 9 | `ca7f26b1dd94`  |
| 3314   | Layout 9 | `ca7f26b1dd94`  |
| 3303   | Layout 9 | `ca7f26b1dd94`  |
| 3302   | Layout 9 | `ca7f26b1dd94`  |
| 3293   | Layout 9 | `ca7f26b1dd94`  |
| 3283   | Layout 9 | `ca7f26b1dd94`  |
| 3275   | Layout 9 | `ca7f26b1dd94`  |
| 3267   | Layout 8 | `ca7f26b1dd94`  |
| 3258   | Layout 8 | `ca7f26b1dd94`  |
| 3251   | Layout 7 | `ca7f26b1dd94`  |
| 3242   | Layout 7 | `ca7f26b1dd94`  |
| 3235   | Layout 6 | `ca7f26b1dd94`  |
| 3229   | Layout 5 | `ca7f26b1dd94`  |
| 3212   | Layout 5 | `ca7f26b1dd94`  |
| 3203   | Layout 5 | `ca7f26b1dd94`  |
| 3193   | Layout 5 | `ca7f26b1dd94`  |
| 3186   | Layout 5 | `ca7f26b1dd94`  |
| 3177   | Layout 5 | `ca7f26b1dd94`  |
| 3169   | Layout 5 | `ca7f26b1dd94`  |
| 3158   | Layout 5 | `ca7f26b1dd94`  |
| 3151   | Layout 5 | `ca7f26b1dd94`  |
| 3144   | Layout 5 | `ca7f26b1dd94`  |
| 3133   | Layout 5 | `ca7f26b1dd94`  |
| 3125   | Layout 5 | `ca7f26b1dd94`  |
| 3118   | Layout 5 | `ca7f26b1dd94`  |
| 3111   | Layout 5 | `ca7f26b1dd94`  |
| 3103   | Layout 5 | `ca7f26b1dd94`  |
| 3095   | Layout 5 | `ca7f26b1dd94`  |
| 3086   | Layout 5 | `ca7f26b1dd94`  |
| 3072   | Layout 5 | `ca7f26b1dd94`  |
| 3062   | Layout 5 | `ca7f26b1dd94`  |
| 3052   | Layout 5 | `ca7f26b1dd94`  |
| 3045   | Layout 5 | `ca7f26b1dd94`  |
| 3037   | Layout 5 | `ca7f26b1dd94`  |
| 3030   | Layout 5 | `ca7f26b1dd94`  |
| 3021   | Layout 5 | `ca7f26b1dd94`  |
| 3012   | Layout 5 | `ca7f26b1dd94`  |
| 3002   | Layout 5 | `ca7f26b1dd94`  |
| 2995   | Layout 5 | `ca7f26b1dd94`  |
| 2987   | Layout 5 | `ca7f26b1dd94`  |
| 2978   | Layout 5 | `ca7f26b1dd94`  |
| 2970   | Layout 5 | `ca7f26b1dd94`  |
| 2959   | Layout 5 | `ca7f26b1dd94`  |
| 2951   | Layout 5 | `ca7f26b1dd94`  |
| 2942   | Layout 5 | `ca7f26b1dd94`  |
| 2935   | Layout 5 | `ca7f26b1dd94`  |
| 2932   | Layout 5 | `ca7f26b1dd94`  |
| 2923   | Layout 5 | `ca7f26b1dd94`  |
| 2919   | Layout 5 | `ca7f26b1dd94`  |
| 2907   | Layout 5 | `ca7f26b1dd94`  |
| 2900   | Layout 5 | `ca7f26b1dd94`  |
| 2891   | Layout 5 | `ca7f26b1dd94`  |
| 2882   | Layout 5 | `ca7f26b1dd94`  |
| 2872   | Layout 5 | `ca7f26b1dd94`  |
| 2863   | Layout 5 | `ca7f26b1dd94`  |
| 2855   | Layout 5 | `ca7f26b1dd94`  |
| 2849   | Layout 5 | `ca7f26b1dd94`  |
| 2844   | Layout 4 | `ca7f26b1dd94`  |
| 2834   | Layout 3 | `ca7f26b1dd94`  |
| 2825   | Layout 3 | `ca7f26b1dd94`  |
| 2819   | Layout 3 | `ca7f26b1dd94`  |
| 2811   | Layout 2 | `ca7f26b1dd94`  |
| 2803   | Layout 1 | `ca7f26b1dd94`  |
| 2794   | No file  | `ca7f26b1dd94`  |
| 2783   | No file  | `ca7f26b1dd94`  |
| 2774   | No file  | `ca7f26b1dd94`  |
| 2765   | No file  | `ca7f26b1dd94`  |
| 2756   | No file  | `ca7f26b1dd94`  |
| 2750   | No file  | `ca7f26b1dd94`  |
| 2743   | No file  | `ca7f26b1dd94`  |
| 2736   | No file  | `ca7f26b1dd94`  |
| 2726   | No file  | `ca7f26b1dd94`  |
| 2717   | No file  | `ca7f26b1dd94`  |
| 2709   | No file  | `ca7f26b1dd94`  |
| 2703   | No file  | `ca7f26b1dd94`  |
| 2695   | No file  | `ca7f26b1dd94`  |
| 2684   | No file  | `ca7f26b1dd94`  |
| 2672   | No file  | `ca7f26b1dd94`  |
| 2665   | No file  | `ca7f26b1dd94`  |
| 2657   | No file  | `ca7f26b1dd94`  |
| 2649   | No file  | `ca7f26b1dd94`  |
| 2644   | No file  | `ca7f26b1dd94`  |
| 2637   | No file  | `ca7f26b1dd94`  |
| 2629   | No file  | `ca7f26b1dd94`  |
| 2619   | No file  | `ca7f26b1dd94`  |
| 2612   | No file  | `ca7f26b1dd94`  |
| 2606   | No file  | `ca7f26b1dd94`  |
| 2602   | No file  | `ca7f26b1dd94`  |
| 2601   | No file  | `ca7f26b1dd94`  |
| 2592   | No file  | `ca7f26b1dd94`  |
| 2583   | No file  | `ca7f26b1dd94`  |
| 2575   | No file  | `ca7f26b1dd94`  |
| 2567   | No file  | `ca7f26b1dd94`  |
| 2560   | No file  | `ca7f26b1dd94`  |
| 2553   | No file  | `ca7f26b1dd94`  |
| 2545   | No file  | `ca7f26b1dd94`  |
| 2538   | No file  | `ca7f26b1dd94`  |
| 2529   | No file  | `ca7f26b1dd94`  |
| 2519   | No file  | `ca7f26b1dd94`  |
| 2513   | No file  | `ca7f26b1dd94`  |
| 2510   | No file  | `ca7f26b1dd94`  |
| 2507   | No file  | `ca7f26b1dd94`  |
| 2503   | No file  | `ca7f26b1dd94`  |
| 2498   | No file  | `ca7f26b1dd94`  |
| 2492   | No file  | `ca7f26b1dd94`  |
| 2487   | No file  | `ca7f26b1dd94`  |
| 2480   | No file  | `ca7f26b1dd94`  |
| 2474   | No file  | `ca7f26b1dd94`  |
| 2468   | No file  | `ca7f26b1dd94`  |
| 2460   | No file  | `ca7f26b1dd94`  |
| 2453   | No file  | `ca7f26b1dd94`  |
| 2444   | No file  | `ca7f26b1dd94`  |
| 2438   | No file  | `ca7f26b1dd94`  |
| 2434   | No file  | `ca7f26b1dd94`  |
| 2429   | No file  | `ca7f26b1dd94`  |
| 2421   | No file  | `ca7f26b1dd94`  |
| 2414   | No file  | `ca7f26b1dd94`  |
| 2407   | No file  | `ca7f26b1dd94`  |
| 2401   | No file  | `ca7f26b1dd94`  |
| 2397   | No file  | `ca7f26b1dd94`  |
| 2393   | No file  | `ca7f26b1dd94`  |
| 2384   | No file  | `ca7f26b1dd94`  |
| 2378   | No file  | `ca7f26b1dd94`  |
| 2372   | No file  | `ca7f26b1dd94`  |
| 2358   | No file  | `ca7f26b1dd94`  |
| 2352   | No file  | `ca7f26b1dd94`  |
| 2347   | No file  | `ca7f26b1dd94`  |
| 2343   | No file  | `ca7f26b1dd94`  |
| 2335   | No file  | `ca7f26b1dd94`  |
| 2327   | No file  | `ca7f26b1dd94`  |
| 2324   | No file  | `ca7f26b1dd94`  |
| 2319   | No file  | `ca7f26b1dd94`  |
| 2313   | No file  | `ca7f26b1dd94`  |
| 2308   | No file  | `ca7f26b1dd94`  |
| 2302   | No file  | `ca7f26b1dd94`  |
| 2295   | No file  | `ca7f26b1dd94`  |
| 2290   | No file  | `ca7f26b1dd94`  |
| 2284   | No file  | `ca7f26b1dd94`  |
| 2276   | No file  | `ca7f26b1dd94`  |
| 2269   | No file  | `ca7f26b1dd94`  |
| 2259   | No file  | `ca7f26b1dd94`  |
| 2250   | No file  | `ca7f26b1dd94`  |
| 2243   | No file  | `ca7f26b1dd94`  |
| 2235   | No file  | `ca7f26b1dd94`  |
| 2229   | No file  | `ca7f26b1dd94`  |
| 2224   | No file  | `ca7f26b1dd94`  |
| 2218   | No file  | `ca7f26b1dd94`  |
| 2215   | No file  | `ca7f26b1dd94`  |
| 2207   | No file  | `ca7f26b1dd94`  |
| 2203   | No file  | `ca7f26b1dd94`  |
| 2196   | No file  | `ca7f26b1dd94`  |
| 2192   | No file  | `ca7f26b1dd94`  |
| 2189   | No file  | `ca7f26b1dd94`  |
| 2183   | No file  | `ca7f26b1dd94`  |
| 2179   | No file  | `ca7f26b1dd94`  |
| 2171   | No file  | `ca7f26b1dd94`  |
| 2163   | No file  | `ca7f26b1dd94`  |
| 2156   | No file  | `ca7f26b1dd94`  |
| 2151   | No file  | `ca7f26b1dd94`  |
| 2147   | No file  | `ca7f26b1dd94`  |
| 2142   | No file  | `ca7f26b1dd94`  |
| 2138   | No file  | `ca7f26b1dd94`  |
| 2134   | No file  | `ca7f26b1dd94`  |
| 2130   | No file  | `ca7f26b1dd94`  |
| 2122   | No file  | `ca7f26b1dd94`  |
| 2107   | No file  | `ca7f26b1dd94`  |
| 2098   | No file  | `ca7f26b1dd94`  |
| 2089   | No file  | `ca7f26b1dd94`  |
| 2081   | No file  | `ca7f26b1dd94`  |
| 2073   | No file  | `ca7f26b1dd94`  |
| 2067   | No file  | `ca7f26b1dd94`  |
| 2063   | No file  | `ca7f26b1dd94`  |
| 2059   | No file  | `ca7f26b1dd94`  |
| 2052   | No file  | `ca7f26b1dd94`  |
| 2044   | No file  | `ca7f26b1dd94`  |
| 2039   | No file  | `ca7f26b1dd94`  |
| 2032   | No file  | `ca7f26b1dd94`  |
| 2025   | No file  | `ca7f26b1dd94`  |
| 2011   | No file  | `ca7f26b1dd94`  |
| 2005   | No file  | `ca7f26b1dd94`  |
| 2000   | No file  | `ca7f26b1dd94`  |
| 1996   | No file  | `ca7f26b1dd94`  |
| 1991   | No file  | `ca7f26b1dd94`  |
| 1985   | No file  | `ca7f26b1dd94`  |
| 1980   | No file  | `ca7f26b1dd94`  |
| 1969   | No file  | `ca7f26b1dd94`  |
| 1964   | No file  | `ca7f26b1dd94`  |
| 1958   | No file  | `ca7f26b1dd94`  |
| 1950   | No file  | `ca7f26b1dd94`  |
| 1945   | No file  | `ca7f26b1dd94`  |
| 1937   | No file  | `ca7f26b1dd94`  |
| 1933   | No file  | `ca7f26b1dd94`  |
| 1927   | No file  | `ca7f26b1dd94`  |
| 1921   | No file  | `ca7f26b1dd94`  |
| 1914   | No file  | `ca7f26b1dd94`  |
| 1908   | No file  | `ca7f26b1dd94`  |
| 1897   | No file  | `ca7f26b1dd94`  |
| 1892   | No file  | `ca7f26b1dd94`  |
| 1886   | No file  | `ca7f26b1dd94`  |
| 1881   | No file  | `ca7f26b1dd94`  |
| 1871   | No file  | `ca7f26b1dd94`  |
| 1866   | No file  | `ca7f26b1dd94`  |
| 1862   | No file  | `ca7f26b1dd94`  |
| 1854   | No file  | `ca7f26b1dd94`  |
| 1846   | No file  | `ca7f26b1dd94`  |
| 1838   | No file  | `ca7f26b1dd94`  |
| 1832   | No file  | `ca7f26b1dd94`  |
| 1826   | No file  | `ca7f26b1dd94`  |
| 1822   | No file  | `ca7f26b1dd94`  |
| 1818   | No file  | `ca7f26b1dd94`  |
| 1804   | No file  | `ca7f26b1dd94`  |
| 1794   | No file  | `ca7f26b1dd94`  |
| 1790   | No file  | `ca7f26b1dd94`  |
| 1784   | No file  | `ca7f26b1dd94`  |
| 1774   | No file  | `ca7f26b1dd94`  |
| 1771   | No file  | `ca7f26b1dd94`  |
| 1762   | No file  | `ca7f26b1dd94`  |
| 1759   | No file  | `ca7f26b1dd94`  |
| 1754   | No file  | `ca7f26b1dd94`  |
| 1749   | No file  | `ca7f26b1dd94`  |
| 1743   | No file  | `ca7f26b1dd94`  |
| 1737   | No file  | `ca7f26b1dd94`  |
| 1731   | No file  | `ca7f26b1dd94`  |
| 1725   | No file  | `ca7f26b1dd94`  |
| 1717   | No file  | `ca7f26b1dd94`  |
| 1710   | No file  | `ca7f26b1dd94`  |
| 1704   | No file  | `ca7f26b1dd94`  |
| 1698   | No file  | `ca7f26b1dd94`  |
| 1690   | No file  | `ca7f26b1dd94`  |
| 1685   | No file  | `ca7f26b1dd94`  |
| 1680   | No file  | `ca7f26b1dd94`  |
| 1674   | No file  | `ca7f26b1dd94`  |
| 1668   | No file  | `ca7f26b1dd94`  |
| 1659   | No file  | `ca7f26b1dd94`  |
| 1649   | No file  | `ca7f26b1dd94`  |
| 1642   | No file  | `ca7f26b1dd94`  |
| 1636   | No file  | `ca7f26b1dd94`  |
| 1628   | No file  | `ca7f26b1dd94`  |
| 1622   | No file  | `ca7f26b1dd94`  |
| 1614   | No file  | `ca7f26b1dd94`  |
| 1608   | No file  | `ca7f26b1dd94`  |
| 1602   | No file  | `ca7f26b1dd94`  |
| 1598   | No file  | `ca7f26b1dd94`  |
| 1594   | No file  | `ca7f26b1dd94`  |
| 1590   | No file  | `ca7f26b1dd94`  |
| 1587   | No file  | `ca7f26b1dd94`  |
| 1584   | No file  | `ca7f26b1dd94`  |
| 1579   | No file  | `ca7f26b1dd94`  |
| 1572   | No file  | `ca7f26b1dd94`  |
| 1565   | No file  | `ca7f26b1dd94`  |
| 1559   | No file  | `ca7f26b1dd94`  |
| 1554   | No file  | `ca7f26b1dd94`  |
| 1547   | No file  | `ca7f26b1dd94`  |
| 1537   | No file  | `ca7f26b1dd94`  |
| 1529   | No file  | `ca7f26b1dd94`  |
| 1524   | No file  | `ca7f26b1dd94`  |
| 1519   | No file  | `ca7f26b1dd94`  |
| 1509   | No file  | `ca7f26b1dd94`  |
| 1506   | No file  | `ca7f26b1dd94`  |
| 1504   | No file  | `ca7f26b1dd94`  |
| 1500   | No file  | `ca7f26b1dd94`  |
| 1493   | No file  | `ca7f26b1dd94`  |
| 1489   | No file  | `ca7f26b1dd94`  |
| 1485   | No file  | `ca7f26b1dd94`  |
| 1481   | No file  | `ca7f26b1dd94`  |
| 1474   | No file  | `ca7f26b1dd94`  |
| 1466   | No file  | `ca7f26b1dd94`  |
| 1462   | No file  | `ca7f26b1dd94`  |
| 1459   | No file  | `ca7f26b1dd94`  |
| 1453   | No file  | `ca7f26b1dd94`  |
| 1450   | No file  | `ca7f26b1dd94`  |
| 1445   | No file  | `ca7f26b1dd94`  |
| 1439   | No file  | `ca7f26b1dd94`  |
| 1433   | No file  | `ca7f26b1dd94`  |
| 1430   | No file  | `ca7f26b1dd94`  |
| 1426   | No file  | `ca7f26b1dd94`  |
| 1421   | No file  | `ca7f26b1dd94`  |
| 1417   | No file  | `ca7f26b1dd94`  |
| 1416   | No file  | `ca7f26b1dd94`  |
| 1409   | No file  | `ca7f26b1dd94`  |
| 1405   | No file  | `ca7f26b1dd94`  |
| 1401   | No file  | `ca7f26b1dd94`  |
| 1396   | No file  | `ca7f26b1dd94`  |
| 1391   | No file  | `ca7f26b1dd94`  |
| 1390   | No file  | `ca7f26b1dd94`  |
| 1386   | No file  | `ca7f26b1dd94`  |
| 1381   | No file  | `ca7f26b1dd94`  |
| 1379   | No file  | `ca7f26b1dd94`  |
| 1372   | No file  | `ca7f26b1dd94`  |
| 1366   | No file  | `ca7f26b1dd94`  |
| 1364   | No file  | `ca7f26b1dd94`  |
| 1363   | No file  | `ca7f26b1dd94`  |
| 1360   | No file  | `ca7f26b1dd94`  |
| 1358   | No file  | `ca7f26b1dd94`  |
| 1355   | No file  | `ca7f26b1dd94`  |
| 1351   | No file  | `ca7f26b1dd94`  |
| 1348   | No file  | `ca7f26b1dd94`  |
| 1346   | No file  | `ca7f26b1dd94`  |
| 1341   | No file  | `ca7f26b1dd94`  |
| 1340   | No file  | `ca7f26b1dd94`  |
| 1338   | No file  | `ca7f26b1dd94`  |
| 1335   | No file  | `ca7f26b1dd94`  |
| 1333   | No file  | `ca7f26b1dd94`  |
| 1329   | No file  | `ca7f26b1dd94`  |
| 1327   | No file  | `ca7f26b1dd94`  |
| 1324   | No file  | `ca7f26b1dd94`  |
| 1321   | No file  | `ca7f26b1dd94`  |
| 1319   | No file  | `ca7f26b1dd94`  |
| 1318   | No file  | `ca7f26b1dd94`  |
| 1316   | No file  | `ca7f26b1dd94`  |
| 1313   | No file  | `ca7f26b1dd94`  |
| 1311   | No file  | `ca7f26b1dd94`  |
| 1309   | No file  | `ca7f26b1dd94`  |
| 1304   | No file  | `ca7f26b1dd94`  |
| 1292   | No file  | `ca7f26b1dd94`  |
| 1286   | No file  | `ca7f26b1dd94`  |
| 1280   | No file  | `ca7f26b1dd94`  |
| 1276   | No file  | `ca7f26b1dd94`  |
| 1267   | No file  | `ca7f26b1dd94`  |
| 1261   | No file  | `ca7f26b1dd94`  |
| 1256   | No file  | `ca7f26b1dd94`  |
| 1250   | No file  | `ca7f26b1dd94`  |
| 1246   | No file  | `ca7f26b1dd94`  |
| 1239   | No file  | `ca7f26b1dd94`  |
| 1230   | No file  | `ca7f26b1dd94`  |
| 1226   | No file  | `ca7f26b1dd94`  |
| 1220   | No file  | `ca7f26b1dd94`  |
| 1217   | No file  | `ca7f26b1dd94`  |
| 1211   | No file  | `ca7f26b1dd94`  |
| 1210   | No file  | `ca7f26b1dd94`  |
| 1208   | No file  | `ca7f26b1dd94`  |
| 1203   | No file  | `ca7f26b1dd94`  |
| 1197   | No file  | `ca7f26b1dd94`  |
| 1194   | No file  | `ca7f26b1dd94`  |
| 1192   | No file  | `ca7f26b1dd94`  |
| 1187   | No file  | `ca7f26b1dd94`  |
| 1183   | No file  | `ca7f26b1dd94`  |
| 1177   | No file  | `ca7f26b1dd94`  |
| 1173   | No file  | `ca7f26b1dd94`  |
| 1167   | No file  | `ca7f26b1dd94`  |
| 1164   | No file  | `ca7f26b1dd94`  |
| 1156   | No file  | `ca7f26b1dd94`  |
| 1149   | No file  | `ca7f26b1dd94`  |
| 1144   | No file  | `ca7f26b1dd94`  |
| 1137   | No file  | `ca7f26b1dd94`  |
| 1132   | No file  | `ca7f26b1dd94`  |
| 1127   | No file  | `ca7f26b1dd94`  |
| 1122   | No file  | `ca7f26b1dd94`  |
| 1118   | No file  | `ca7f26b1dd94`  |
| 1114   | No file  | `ca7f26b1dd94`  |
| 1109   | No file  | `ca7f26b1dd94`  |
| 1102   | No file  | `ca7f26b1dd94`  |
| 1096   | No file  | `ca7f26b1dd94`  |
| 1088   | No file  | `ca7f26b1dd94`  |
| 1081   | No file  | `ca7f26b1dd94`  |
| 1076   | No file  | `ca7f26b1dd94`  |
| 1069   | No file  | `ca7f26b1dd94`  |
| 1064   | No file  | `ca7f26b1dd94`  |
| 1058   | No file  | `ca7f26b1dd94`  |
| 1051   | No file  | `ca7f26b1dd94`  |
| 1044   | No file  | `ca7f26b1dd94`  |
| 1036   | No file  | `ca7f26b1dd94`  |
| 1026   | No file  | `ca7f26b1dd94`  |
| 1016   | No file  | `ca7f26b1dd94`  |
| 1009   | No file  | `ca7f26b1dd94`  |
| 1005   | No file  | `ca7f26b1dd94`  |
| 1000   | No file  | `ca7f26b1dd94`  |
| 998    | No file  | `ca7f26b1dd94`  |
| 990    | No file  | `ca7f26b1dd94`  |
| 979    | No file  | `ca7f26b1dd94`  |
| 972    | No file  | `ca7f26b1dd94`  |
| 963    | No file  | `ca7f26b1dd94`  |
| 955    | No file  | `ca7f26b1dd94`  |
| 946    | No file  | `ca7f26b1dd94`  |
| 938    | No file  | `ca7f26b1dd94`  |
| 927    | No file  | `ca7f26b1dd94`  |
| 911    | No file  | `ca7f26b1dd94`  |
| 904    | No file  | `ca7f26b1dd94`  |
| 899    | No file  | `ca7f26b1dd94`  |
| 894    | No file  | `ca7f26b1dd94`  |
| 885    | No file  | `ca7f26b1dd94`  |
| 879    | No file  | `ca7f26b1dd94`  |
| 872    | No file  | `ca7f26b1dd94`  |
| 864    | No file  | `ca7f26b1dd94`  |
| 855    | No file  | `ca7f26b1dd94`  |
| 853    | No file  | `ca7f26b1dd94`  |
| 845    | No file  | `ca7f26b1dd94`  |
| 837    | No file  | `ca7f26b1dd94`  |
| 829    | No file  | `ca7f26b1dd94`  |
| 822    | No file  | `ca7f26b1dd94`  |
| 814    | No file  | `ca7f26b1dd94`  |
| 805    | No file  | `ca7f26b1dd94`  |
| 794    | No file  | `ca7f26b1dd94`  |
| 787    | No file  | `ca7f26b1dd94`  |
| 780    | No file  | `ca7f26b1dd94`  |
| 771    | No file  | `ca7f26b1dd94`  |
| 760    | No file  | `ca7f26b1dd94`  |
| 748    | No file  | `ca7f26b1dd94`  |
| 741    | No file  | `ca7f26b1dd94`  |
| 736    | No file  | `ca7f26b1dd94`  |
| 731    | No file  | `ca7f26b1dd94`  |
| 723    | No file  | `ca7f26b1dd94`  |
| 711    | No file  | `ca7f26b1dd94`  |
| 707    | No file  | `ca7f26b1dd94`  |
| 697    | No file  | `ca7f26b1dd94`  |
| 689    | No file  | `ca7f26b1dd94`  |
| 683    | No file  | `ca7f26b1dd94`  |
| 678    | No file  | `ca7f26b1dd94`  |
| 670    | No file  | `ca7f26b1dd94`  |
| 661    | No file  | `ca7f26b1dd94`  |
| 656    | No file  | `ca7f26b1dd94`  |
| 652    | No file  | `ca7f26b1dd94`  |
| 643    | No file  | `ca7f26b1dd94`  |
| 637    | No file  | `ca7f26b1dd94`  |
| 630    | No file  | `ca7f26b1dd94`  |
| 627    | No file  | `ca7f26b1dd94`  |
| 621    | No file  | `ca7f26b1dd94`  |
| 617    | No file  | `ca7f26b1dd94`  |
| 615    | No file  | `ca7f26b1dd94`  |
| 606    | No file  | `ca7f26b1dd94`  |
| 599    | No file  | `ca7f26b1dd94`  |
| 592    | No file  | `ca7f26b1dd94`  |
| 586    | No file  | `ca7f26b1dd94`  |
| 577    | No file  | `ca7f26b1dd94`  |
| 569    | No file  | `ca7f26b1dd94`  |
| 561    | No file  | `ca7f26b1dd94`  |
| 554    | No file  | `ca7f26b1dd94`  |
| 542    | No file  | `ca7f26b1dd94`  |
| 532    | No file  | `ca7f26b1dd94`  |
| 531    | No file  | `ca7f26b1dd94`  |
| 526    | No file  | `ca7f26b1dd94`  |
| 521    | No file  | `ca7f26b1dd94`  |
| 517    | No file  | `ca7f26b1dd94`  |
| 510    | No file  | `ca7f26b1dd94`  |
| 508    | No file  | `ca7f26b1dd94`  |
| 504    | No file  | `ca7f26b1dd94`  |
| 497    | No file  | `ca7f26b1dd94`  |
| 491    | No file  | `ca7f26b1dd94`  |
| 485    | No file  | `ca7f26b1dd94`  |
| 478    | No file  | `ca7f26b1dd94`  |
| 472    | No file  | `ca7f26b1dd94`  |
| 466    | No file  | `ca7f26b1dd94`  |
| 457    | No file  | `ca7f26b1dd94`  |
| 452    | No file  | `ca7f26b1dd94`  |
| 449    | No file  | `ca7f26b1dd94`  |
| 435    | No file  | `ca7f26b1dd94`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                      |
| --------------------- | -------- | --------------------------------------------------------- |
| `languagedata_en.loc` | Optional | Item names, LOC type 0; the banner text, LOC type 37      |

All multi-byte values are little-endian.

## Layout 9

### File Layout

| Offset                   | Type                          | Field                 | Notes                                                                    |
| ------------------------ | ----------------------------- | --------------------- | ------------------------------------------------------------------------ |
| `+0x00`                  | char[4]                       | magic                 | ASCII `PABR`                                                             |
| `+0x04`                  | u32                           | unknown_04            | `300000` on clients 3002 to 3474                                         |
| `+0x08`                  | u64                           | unknown_08            | `120`                                                                    |
| `+0x10`                  | u16                           | unknown_10            | `1`                                                                      |
| `+0x12`                  | u16                           | unknown_12            | `426`                                                                    |
| `+0x14`                  | f32                           | unknown_14            | `200`                                                                    |
| `+0x18`                  | f32                           | unknown_18            | `180`                                                                    |
| `+0x1C`                  | f32                           | unknown_1c            | `580`                                                                    |
| `+0x20`                  | u16                           | unknown_20            | `20` on client 3474, `16` on 3002 and 3251                               |
| `+0x22`                  | u32                           | unknown_22            | `100`                                                                    |
| `+0x26`                  | f32                           | unknown_26            | `999`                                                                    |
| `+0x2A`                  | f32                           | unknown_2a            | `999`                                                                    |
| `+0x2E`                  | f32                           | unknown_2e            | `999`                                                                    |
| `+0x32`                  | u32                           | unknown_32            | `20`                                                                     |
| `+0x36`                  | u64                           | unknown_36            | `120`                                                                    |
| `+0x3E`                  | u64                           | unknown_3e            | `30`                                                                     |
| `+0x46`                  | u64                           | unknown_46            | `300`                                                                    |
| `+0x4E`                  | u32                           | unknown_4e            | `1`                                                                      |
| `+0x52`                  | u32                           | unknown_52            | `3`; not on client 3002                                                  |
| `+0x56`                  | u32                           | unknown_56            | `2`                                                                      |
| `+0x5A`                  | u32                           | unknown_5a            | `40` on client 3474, `20` on 3002 and 3251                               |
| `+0x5E`                  | u32                           | unknown_5e            | `30` on client 3474, `16` on 3002 and 3251                               |
| `+0x62`                  | u64                           | unknown_62            | `180`                                                                    |
| `+0x6A`                  | u64                           | unknown_6a            | `900`                                                                    |
| `+0x72`                  | u32                           | unknown_72            | `3`; not on client 3002                                                  |
| `+0x76`                  | u32                           | unknown_76            | `15` on client 3474, `3` on 3251                                         |
| `+0x7A`                  | u32                           | unknown_7a            | `200000` on client 3474, `1000` on 3251                                  |
| `+0x7E`                  | u32                           | unknown_7e            | `100000` on client 3474, `1200` on 3251                                  |
| `+0x82`                  | u32                           | unknown_82            | `3`; client 3474 only                                                    |
| `+0x86`                  | u32                           | banner_text_sheet_ref | String table index of the sheet of the banner text, `GAME`               |
| `+0x8A`                  | u32                           | banner_text_key_ref   | String table index of the banner text key, `LUA_WINDOW_VOICECHAT_SETTING_CHANNEL_2` ("Red Battlefield: Castle Ruins") |
| `+0x8E`                  | u32                           | banner_texture_ref    | String table index of the banner texture, `Combine_Etc_RedBattleField_War_Renewal_Img_02` |
| `+0x92`                  | u32                           | map_texture_ref       | String table index of the map texture, `Ingame_RedBattleField_War_Map_01` |
| `+0x96`                  | u32                           | win_reward_count      | Number of win rewards, up to 3 (the Lua asserts it)                      |
| `+0x9A`                  | Reward Item[win_reward_count] | win_reward_items      | See Reward Item                                                          |
| `win_reward_items+0x00`  | u32                           | lose_reward_count     | Number of loss rewards, up to 3                                          |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items    | See Reward Item                                                          |
| `lose_reward_items+0x00` | String Table                  | string_table          | See String Table                                                         |
| `string_table+0x00`      | u32                           | table_start           | Offset of the string table, where `lose_reward_items` ends               |
| `string_table+0x04`      | u32                           | zero                  | Always `0`                                                               |

Values without a client are the same on clients 3002, 3251 and 3474.

### Reward Item (12 bytes)

| Offset  | Type | Field      | Notes                                                                                     |
| ------- | ---- | ---------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key   | `enchant_level << 24 \| item_id`, the key of [itemenchant](../dbss/itemenchant_dbss.md); every level is `0` |
| `+0x04` | u64  | item_count | Number of items                                                                           |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                  |
| ------- | ------------------ | ------------ | ---------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `4` on client 3474, `0` on 3002 and 3251            |
| `+0x04` | pstr[string_count] | strings      | Wide ASCII: the sheet, the text key and the two texture names, in field order |

## Layout 8

Clients 3258 and 3267. No banner text and no textures.

### File Layout

| Offset                   | Type                           | Field             | Notes                                                          |
| ------------------------ | ------------------------------ | ----------------- | -------------------------------------------------------------- |
| `+0x00`                  | char[4]                        | magic             | ASCII `PABR`                                                   |
| `+0x04`                  | u32                            | unknown_04        |                                                                |
| `+0x08`                  | u64                            | unknown_08        |                                                                |
| `+0x10`                  | u16                            | unknown_10        |                                                                |
| `+0x12`                  | u16                            | unknown_12        |                                                                |
| `+0x14`                  | f32                            | unknown_14        |                                                                |
| `+0x18`                  | f32                            | unknown_18        |                                                                |
| `+0x1C`                  | f32                            | unknown_1c        |                                                                |
| `+0x20`                  | u16                            | unknown_20        |                                                                |
| `+0x22`                  | u32                            | unknown_22        |                                                                |
| `+0x26`                  | f32                            | unknown_26        |                                                                |
| `+0x2A`                  | f32                            | unknown_2a        |                                                                |
| `+0x2E`                  | f32                            | unknown_2e        |                                                                |
| `+0x32`                  | u32                            | unknown_32        |                                                                |
| `+0x36`                  | u64                            | unknown_36        |                                                                |
| `+0x3E`                  | u64                            | unknown_3e        |                                                                |
| `+0x46`                  | u64                            | unknown_46        |                                                                |
| `+0x4E`                  | u32                            | unknown_4e        |                                                                |
| `+0x52`                  | u32 = 3                        | unknown_52        | The constant tells a Layout 5 file apart, which holds `2` here |
| `+0x56`                  | u32                            | unknown_56        |                                                                |
| `+0x5A`                  | u32                            | unknown_5a        |                                                                |
| `+0x5E`                  | u32                            | unknown_5e        |                                                                |
| `+0x62`                  | u64                            | unknown_62        |                                                                |
| `+0x6A`                  | u64                            | unknown_6a        |                                                                |
| `+0x72`                  | u32                            | unknown_72        |                                                                |
| `+0x76`                  | u32                            | unknown_76        |                                                                |
| `+0x7A`                  | u32                            | unknown_7a        |                                                                |
| `+0x7E`                  | u32                            | unknown_7e        |                                                                |
| `+0x82`                  | u32                            | unknown_82        |                                                                |
| `+0x86`                  | u32                            | win_reward_count  |                                                                |
| `+0x8A`                  | Reward Item[win_reward_count]  | win_reward_items  | See Reward Item                                                |
| `win_reward_items+0x00`  | u32                            | lose_reward_count |                                                                |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items |                                                                |
| `lose_reward_items+0x00` | String Table                   | string_table      | No strings                                                     |
| `string_table+0x00`      | u32                            | table_start       |                                                                |
| `string_table+0x04`      | u32                            | zero              |                                                                |

## Layout 7

Clients 3242 and 3251. No `unknown_82`.

### File Layout

| Offset                   | Type                           | Field             | Notes                                                          |
| ------------------------ | ------------------------------ | ----------------- | -------------------------------------------------------------- |
| `+0x00`                  | char[4]                        | magic             | ASCII `PABR`                                                   |
| `+0x04`                  | u32                            | unknown_04        |                                                                |
| `+0x08`                  | u64                            | unknown_08        |                                                                |
| `+0x10`                  | u16                            | unknown_10        |                                                                |
| `+0x12`                  | u16                            | unknown_12        |                                                                |
| `+0x14`                  | f32                            | unknown_14        |                                                                |
| `+0x18`                  | f32                            | unknown_18        |                                                                |
| `+0x1C`                  | f32                            | unknown_1c        |                                                                |
| `+0x20`                  | u16                            | unknown_20        |                                                                |
| `+0x22`                  | u32                            | unknown_22        |                                                                |
| `+0x26`                  | f32                            | unknown_26        |                                                                |
| `+0x2A`                  | f32                            | unknown_2a        |                                                                |
| `+0x2E`                  | f32                            | unknown_2e        |                                                                |
| `+0x32`                  | u32                            | unknown_32        |                                                                |
| `+0x36`                  | u64                            | unknown_36        |                                                                |
| `+0x3E`                  | u64                            | unknown_3e        |                                                                |
| `+0x46`                  | u64                            | unknown_46        |                                                                |
| `+0x4E`                  | u32                            | unknown_4e        |                                                                |
| `+0x52`                  | u32 = 3                        | unknown_52        | The constant tells a Layout 3 file apart, which holds `1` here |
| `+0x56`                  | u32                            | unknown_56        |                                                                |
| `+0x5A`                  | u32                            | unknown_5a        |                                                                |
| `+0x5E`                  | u32                            | unknown_5e        |                                                                |
| `+0x62`                  | u64                            | unknown_62        |                                                                |
| `+0x6A`                  | u64                            | unknown_6a        |                                                                |
| `+0x72`                  | u32                            | unknown_72        |                                                                |
| `+0x76`                  | u32                            | unknown_76        |                                                                |
| `+0x7A`                  | u32                            | unknown_7a        |                                                                |
| `+0x7E`                  | u32                            | unknown_7e        |                                                                |
| `+0x82`                  | u32                            | win_reward_count  |                                                                |
| `+0x86`                  | Reward Item[win_reward_count]  | win_reward_items  | See Reward Item                                                |
| `win_reward_items+0x00`  | u32                            | lose_reward_count |                                                                |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items |                                                                |
| `lose_reward_items+0x00` | String Table                   | string_table      | No strings                                                     |
| `string_table+0x00`      | u32                            | table_start       |                                                                |
| `string_table+0x04`      | u32                            | zero              |                                                                |

## Layout 6

Client 3235. The settings end with `unknown_6a`.

### File Layout

| Offset                   | Type                           | Field             | Notes           |
| ------------------------ | ------------------------------ | ----------------- | --------------- |
| `+0x00`                  | char[4]                        | magic             | ASCII `PABR`    |
| `+0x04`                  | u32                            | unknown_04        |                 |
| `+0x08`                  | u64                            | unknown_08        |                 |
| `+0x10`                  | u16                            | unknown_10        |                 |
| `+0x12`                  | u16                            | unknown_12        |                 |
| `+0x14`                  | f32                            | unknown_14        |                 |
| `+0x18`                  | f32                            | unknown_18        |                 |
| `+0x1C`                  | f32                            | unknown_1c        |                 |
| `+0x20`                  | u16                            | unknown_20        |                 |
| `+0x22`                  | u32                            | unknown_22        |                 |
| `+0x26`                  | f32                            | unknown_26        |                 |
| `+0x2A`                  | f32                            | unknown_2a        |                 |
| `+0x2E`                  | f32                            | unknown_2e        |                 |
| `+0x32`                  | u32                            | unknown_32        |                 |
| `+0x36`                  | u64                            | unknown_36        |                 |
| `+0x3E`                  | u64                            | unknown_3e        |                 |
| `+0x46`                  | u64                            | unknown_46        |                 |
| `+0x4E`                  | u32                            | unknown_4e        |                 |
| `+0x52`                  | u32                            | unknown_52        |                 |
| `+0x56`                  | u32                            | unknown_56        |                 |
| `+0x5A`                  | u32                            | unknown_5a        |                 |
| `+0x5E`                  | u32                            | unknown_5e        |                 |
| `+0x62`                  | u64                            | unknown_62        |                 |
| `+0x6A`                  | u64                            | unknown_6a        |                 |
| `+0x72`                  | u32                            | win_reward_count  |                 |
| `+0x76`                  | Reward Item[win_reward_count]  | win_reward_items  | See Reward Item |
| `win_reward_items+0x00`  | u32                            | lose_reward_count |                 |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items |                 |
| `lose_reward_items+0x00` | String Table                   | string_table      | No strings      |
| `string_table+0x00`      | u32                            | table_start       |                 |
| `string_table+0x04`      | u32                            | zero              |                 |

## Layout 5

Clients 2849 to 3229. No `unknown_52`.

### File Layout

| Offset                   | Type                           | Field             | Notes                          |
| ------------------------ | ------------------------------ | ----------------- | ------------------------------ |
| `+0x00`                  | char[4]                        | magic             | ASCII `PABR`                   |
| `+0x04`                  | u32                            | unknown_04        |                                |
| `+0x08`                  | u64                            | unknown_08        |                                |
| `+0x10`                  | u16                            | unknown_10        |                                |
| `+0x12`                  | u16                            | unknown_12        |                                |
| `+0x14`                  | f32                            | unknown_14        |                                |
| `+0x18`                  | f32                            | unknown_18        |                                |
| `+0x1C`                  | f32                            | unknown_1c        |                                |
| `+0x20`                  | u16                            | unknown_20        | `20`, from client 2919 on `16` |
| `+0x22`                  | u32                            | unknown_22        |                                |
| `+0x26`                  | f32                            | unknown_26        |                                |
| `+0x2A`                  | f32                            | unknown_2a        |                                |
| `+0x2E`                  | f32                            | unknown_2e        |                                |
| `+0x32`                  | u32                            | unknown_32        |                                |
| `+0x36`                  | u64                            | unknown_36        |                                |
| `+0x3E`                  | u64                            | unknown_3e        |                                |
| `+0x46`                  | u64                            | unknown_46        |                                |
| `+0x4E`                  | u32                            | unknown_4e        |                                |
| `+0x52`                  | u32                            | unknown_56        |                                |
| `+0x56`                  | u32                            | unknown_5a        | `30`, from client 2919 on `20` |
| `+0x5A`                  | u32                            | unknown_5e        | `20`, from client 2919 on `16` |
| `+0x5E`                  | u64                            | unknown_62        |                                |
| `+0x66`                  | u64                            | unknown_6a        |                                |
| `+0x6E`                  | u32                            | win_reward_count  |                                |
| `+0x72`                  | Reward Item[win_reward_count]  | win_reward_items  | See Reward Item                |
| `win_reward_items+0x00`  | u32                            | lose_reward_count |                                |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items |                                |
| `lose_reward_items+0x00` | String Table                   | string_table      | No strings                     |
| `string_table+0x00`      | u32                            | table_start       |                                |
| `string_table+0x04`      | u32                            | zero              |                                |

## Layout 4

Client 2844. No `unknown_6a`.

### File Layout

| Offset                   | Type                           | Field             | Notes           |
| ------------------------ | ------------------------------ | ----------------- | --------------- |
| `+0x00`                  | char[4]                        | magic             | ASCII `PABR`    |
| `+0x04`                  | u32                            | unknown_04        |                 |
| `+0x08`                  | u64                            | unknown_08        |                 |
| `+0x10`                  | u16                            | unknown_10        |                 |
| `+0x12`                  | u16                            | unknown_12        |                 |
| `+0x14`                  | f32                            | unknown_14        |                 |
| `+0x18`                  | f32                            | unknown_18        |                 |
| `+0x1C`                  | f32                            | unknown_1c        |                 |
| `+0x20`                  | u16                            | unknown_20        | `2`             |
| `+0x22`                  | u32                            | unknown_22        |                 |
| `+0x26`                  | f32                            | unknown_26        |                 |
| `+0x2A`                  | f32                            | unknown_2a        |                 |
| `+0x2E`                  | f32                            | unknown_2e        |                 |
| `+0x32`                  | u32                            | unknown_32        | `30`            |
| `+0x36`                  | u64                            | unknown_36        | `60`            |
| `+0x3E`                  | u64                            | unknown_3e        |                 |
| `+0x46`                  | u64                            | unknown_46        |                 |
| `+0x4E`                  | u32                            | unknown_4e        |                 |
| `+0x52`                  | u32                            | unknown_56        |                 |
| `+0x56`                  | u32                            | unknown_5a        | `32`            |
| `+0x5A`                  | u32                            | unknown_5e        | `24`            |
| `+0x5E`                  | u64                            | unknown_62        | `240`           |
| `+0x66`                  | u32                            | win_reward_count  |                 |
| `+0x6A`                  | Reward Item[win_reward_count]  | win_reward_items  | See Reward Item |
| `win_reward_items+0x00`  | u32                            | lose_reward_count |                 |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items |                 |
| `lose_reward_items+0x00` | String Table                   | string_table      | No strings      |
| `string_table+0x00`      | u32                            | table_start       |                 |
| `string_table+0x04`      | u32                            | zero              |                 |

## Layout 3

Clients 2819 to 2834. Two u16 between `unknown_10` and `unknown_12`.

### File Layout

| Offset                   | Type                           | Field                     | Notes                                                                       |
| ------------------------ | ------------------------------ | ------------------------- | --------------------------------------------------------------------------- |
| `+0x00`                  | char[4]                        | magic                     | ASCII `PABR`                                                                |
| `+0x04`                  | u32                            | unknown_04                |                                                                             |
| `+0x08`                  | u64                            | unknown_08                |                                                                             |
| `+0x10`                  | u16                            | unknown_10                |                                                                             |
| `+0x12`                  | u16                            | unknown_after_unknown_10  | `1623`                                                                      |
| `+0x14`                  | u16                            | unknown_before_unknown_12 | `1`, with `unknown_12` the same pair as `unknown_10` and the field after it |
| `+0x16`                  | u16                            | unknown_12                |                                                                             |
| `+0x18`                  | f32                            | unknown_14                |                                                                             |
| `+0x1C`                  | f32                            | unknown_18                |                                                                             |
| `+0x20`                  | f32                            | unknown_1c                |                                                                             |
| `+0x24`                  | u16                            | unknown_20                | `2`                                                                         |
| `+0x26`                  | u32                            | unknown_22                |                                                                             |
| `+0x2A`                  | f32                            | unknown_26                |                                                                             |
| `+0x2E`                  | f32                            | unknown_2a                |                                                                             |
| `+0x32`                  | f32                            | unknown_2e                |                                                                             |
| `+0x36`                  | u32                            | unknown_32                | `30`                                                                        |
| `+0x3A`                  | u64                            | unknown_36                | `60`                                                                        |
| `+0x42`                  | u64                            | unknown_3e                |                                                                             |
| `+0x4A`                  | u64                            | unknown_46                |                                                                             |
| `+0x52`                  | u32 = 1                        | unknown_4e                | The constant tells a Layout 2 file apart, which holds `2` here              |
| `+0x56`                  | u32                            | unknown_56                |                                                                             |
| `+0x5A`                  | u32                            | unknown_5a                | `20`                                                                        |
| `+0x5E`                  | u32                            | unknown_5e                | `16`                                                                        |
| `+0x62`                  | u64                            | unknown_62                | `300`                                                                       |
| `+0x6A`                  | u32                            | win_reward_count          |                                                                             |
| `+0x6E`                  | Reward Item[win_reward_count]  | win_reward_items          | See Reward Item                                                             |
| `win_reward_items+0x00`  | u32                            | lose_reward_count         |                                                                             |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items         |                                                                             |
| `lose_reward_items+0x00` | String Table                   | string_table              | No strings                                                                  |
| `string_table+0x00`      | u32                            | table_start               |                                                                             |
| `string_table+0x04`      | u32                            | zero                      |                                                                             |

## Layout 2

Client 2811. No `unknown_3e` and nothing between `unknown_56` and the
rewards.

### File Layout

| Offset                   | Type                           | Field                     | Notes                                                                       |
| ------------------------ | ------------------------------ | ------------------------- | --------------------------------------------------------------------------- |
| `+0x00`                  | char[4]                        | magic                     | ASCII `PABR`                                                                |
| `+0x04`                  | u32                            | unknown_04                |                                                                             |
| `+0x08`                  | u64                            | unknown_08                |                                                                             |
| `+0x10`                  | u16                            | unknown_10                |                                                                             |
| `+0x12`                  | u16                            | unknown_after_unknown_10  | `1623`                                                                      |
| `+0x14`                  | u16                            | unknown_before_unknown_12 | `1`, with `unknown_12` the same pair as `unknown_10` and the field after it |
| `+0x16`                  | u16                            | unknown_12                |                                                                             |
| `+0x18`                  | f32                            | unknown_14                |                                                                             |
| `+0x1C`                  | f32                            | unknown_18                |                                                                             |
| `+0x20`                  | f32                            | unknown_1c                |                                                                             |
| `+0x24`                  | u16                            | unknown_20                | `2`                                                                         |
| `+0x26`                  | u32                            | unknown_22                |                                                                             |
| `+0x2A`                  | f32                            | unknown_26                |                                                                             |
| `+0x2E`                  | f32                            | unknown_2a                |                                                                             |
| `+0x32`                  | f32                            | unknown_2e                |                                                                             |
| `+0x36`                  | u32                            | unknown_32                | `30`                                                                        |
| `+0x3A`                  | u64                            | unknown_36                | `60`                                                                        |
| `+0x42`                  | u64                            | unknown_46                | `300`                                                                       |
| `+0x4A`                  | u32                            | unknown_4e                |                                                                             |
| `+0x4E`                  | u32                            | unknown_56                |                                                                             |
| `+0x52`                  | u32                            | win_reward_count          |                                                                             |
| `+0x56`                  | Reward Item[win_reward_count]  | win_reward_items          | See Reward Item                                                             |
| `win_reward_items+0x00`  | u32                            | lose_reward_count         |                                                                             |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items         |                                                                             |
| `lose_reward_items+0x00` | String Table                   | string_table              | No strings                                                                  |
| `string_table+0x00`      | u32                            | table_start               |                                                                             |
| `string_table+0x04`      | u32                            | zero                      |                                                                             |

## Layout 1

Client 2803. The settings end with `unknown_36`.

### File Layout

| Offset                   | Type                           | Field                     | Notes                                                                       |
| ------------------------ | ------------------------------ | ------------------------- | --------------------------------------------------------------------------- |
| `+0x00`                  | char[4]                        | magic                     | ASCII `PABR`                                                                |
| `+0x04`                  | u32                            | unknown_04                |                                                                             |
| `+0x08`                  | u64                            | unknown_08                |                                                                             |
| `+0x10`                  | u16                            | unknown_10                |                                                                             |
| `+0x12`                  | u16                            | unknown_after_unknown_10  | `1623`                                                                      |
| `+0x14`                  | u16                            | unknown_before_unknown_12 | `1`, with `unknown_12` the same pair as `unknown_10` and the field after it |
| `+0x16`                  | u16                            | unknown_12                |                                                                             |
| `+0x18`                  | f32                            | unknown_14                |                                                                             |
| `+0x1C`                  | f32                            | unknown_18                |                                                                             |
| `+0x20`                  | f32                            | unknown_1c                |                                                                             |
| `+0x24`                  | u16                            | unknown_20                | `2`                                                                         |
| `+0x26`                  | u32                            | unknown_22                |                                                                             |
| `+0x2A`                  | f32                            | unknown_26                |                                                                             |
| `+0x2E`                  | f32                            | unknown_2a                |                                                                             |
| `+0x32`                  | f32                            | unknown_2e                |                                                                             |
| `+0x36`                  | u32                            | unknown_32                | `30`                                                                        |
| `+0x3A`                  | u64                            | unknown_36                | `60`                                                                        |
| `+0x42`                  | u32                            | win_reward_count          |                                                                             |
| `+0x46`                  | Reward Item[win_reward_count]  | win_reward_items          | See Reward Item                                                             |
| `win_reward_items+0x00`  | u32                            | lose_reward_count         |                                                                             |
| `win_reward_items+0x04`  | Reward Item[lose_reward_count] | lose_reward_items         |                                                                             |
| `lose_reward_items+0x00` | String Table                   | string_table              | No strings                                                                  |
| `string_table+0x00`      | u32                            | table_start               |                                                                             |
| `string_table+0x04`      | u32                            | zero                      |                                                                             |

## Reward Items

| Client      | Win                                                                                      | Loss                                                              |
| ----------- | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| 2803 to 2834 | Battlefield Token (721090) x5, Skill EXP (Red Battlefield Win) (61) x1 | Battlefield Token x3, Skill EXP (Red Battlefield Lose) (62) x1 |
| 2844        | As 2834, and Gold Bar 100G (4) x5 | As 2834, and Gold Bar 100G x1 |
| 3002, 3251  | Weathered Battlefield Token (767689) x25, Skill EXP (Red Battlefield Win) (61) x1          | Weathered Battlefield Token x10, Skill EXP (Red Battlefield Lose) (62) x1 |
| 3474        | Battlefield Token (890002) x50, Skill EXP (Red Battlefield Win) x1, Combat Secret Book (S) (890117) x1 | Battlefield Token x10, Skill EXP (Red Battlefield Lose) x1 |

## Field Names

The Red Battlefield file is newer than client 1784 and 2107, which do not
ship it, so no sheet of the version 1784 server datasheets covers it. The
named fields follow the client Lua of client 3474:

- `panel_redbattlefieldinfo_all` reads `ToClient_GetRedBattleFieldRewardSize(isWin)`,
  then per index `...RewardItemKey(isWin, index)` and `...RewardItemCount`,
  and asserts at most 3 rewards per side. The first list is the win side:
  its Skill EXP item is the Win one.
- `banner_Init` sets the banner title from
  `ToClient_GetRedBattleFieldBannerMapString()`, the banner from
  `...BannerTextureID()` and the minimap from `...MapTextureID()`. The four
  string-table entries are a GAME sheet key whose text names a battlefield
  map and two texture names, a banner image and a map image.

The Lua also reads `ToClient_GetPlayingTimeRedBattleField()`,
`...IntrusionTime...` (both divided by 60 for minutes),
`...MatchingPlayerCount()`, `...MaxPlayerCount()`,
`ToClient_GetAttackForLimitedRedBattleField()`, `...Defense...` and
`...ADSummary...`; which unnamed values they come from is not known.

## Notes

- The first client with the file is 2803. It is 134 bytes there, 178 on
  client 3002, 198 on 3251 and 488 on 3474.
- A file with two win rewards also fills a longer layout that reads an empty
  win list: Layout 2 fills Layout 3, Layout 3 fills Layout 7 and Layout 5
  fills Layout 8. The constants of those layouts keep them apart. The
  handler rejects a u64 setting of 2^32 or more instead, which the wrong
  layout always gives. Every u64 setting is `900` or less on clients 2803
  to 3474.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/redbattlefield_tables.py`:
  the banner text key with its text, the two textures and the reward items.
  Up to Layout 8 only the rewards are filled.

## Open Questions

### Unnamed Settings

Which of `unknown_04` to `unknown_82` are the play time, the join
(intrusion) time, the matching and maximum player counts and the AP, DP and
AP + DP limits of the limited Red Battlefield. Leads: `unknown_14` to
`unknown_1c` (200, 180, 580) and `unknown_26` to `unknown_2e` (999 each)
are float triples that fit the three limits; `unknown_6a` is 900 (15
minutes in seconds). The u64 and u16 widths follow zero high bytes and are
not confirmed.
