# `commandtooltip.dbss` Format

## Purpose

The key combination line of a skill tooltip, once for keyboard and mouse
(`pc_command_kr`) and once for the console pad (`console_command_kr`):
`<PAColor0xffd8ff00>{KeyBind:Dash} + {KeyBind:Attack2}<PAOldColor>`, or a
note such as `기술 슬롯에 등록해서 사용 가능` ("Can be added to a Quick
Slot"). Each row is keyed by the hash of a string key such as `WARRIOR_01`;
the key itself is not stored. Both texts are Korean; LOC type 55 holds the
user-language text under the same hash. Companion
`commandtooltipoffset.dbss` lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes     | Records          | Row bytes                   |
| ------ | -------------- | --------------------------- | --------- | ---------------- | --------------------------- |
| 3      | 1529 and later | `commandtooltip.dbss`       | 3,887,700 | 7,716 Row        | 36 to 2,614, 504 on average |
| 3      | 1529 and later | `commandtooltipoffset.dbss` | 92,612    | 7,716 Offset Row | 12                          |
| 2      | 1239 to 1524   | `commandtooltip.dbss`       | 1,001,964 | 5,289 Row        | 22 to 1,036, 189 on average |
| 2      | 1239 to 1524   | `commandtooltipoffset.dbss` | 63,488    | 5,289 Offset Row | 12                          |
| 1      | 1230           | `commandtooltip.dbss`       | 246,793   | 4,082 Row        | 12                          |
| 1      | 1230           | `commandtooltipoffset.dbss` | 49,004    | 4,082 Offset Row | 12                          |

| Layout | File                        | Known                | Unknown    |
| ------ | --------------------------- | -------------------- | ---------- |
| 3      | `commandtooltip.dbss`       | 3,887,700 B (100.0%) | 0 B (0.0%) |
| 3      | `commandtooltipoffset.dbss` | 92,612 B (100.0%)    | 0 B (0.0%) |
| 2      | `commandtooltip.dbss`       | 1,001,964 B (100.0%) | 0 B (0.0%) |
| 2      | `commandtooltipoffset.dbss` | 63,488 B (100.0%)    | 0 B (0.0%) |
| 1      | `commandtooltip.dbss`       | 246,793 B (100.0%)   | 0 B (0.0%) |
| 1      | `commandtooltipoffset.dbss` | 49,004 B (100.0%)    | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `6bc0c982cfc3`  |
| 3561   | Layout 3 | `6bc0c982cfc3`  |
| 3537   | Layout 3 | `6bc0c982cfc3`  |
| 3483   | Layout 3 | `6bc0c982cfc3`  |
| 3482   | Layout 3 | `6bc0c982cfc3`  |
| 3474   | Layout 3 | `6bc0c982cfc3`  |
| 3473   | Layout 3 | `6bc0c982cfc3`  |
| 3464   | Layout 3 | `6bc0c982cfc3`  |
| 3458   | Layout 3 | `6bc0c982cfc3`  |
| 3454   | Layout 3 | `6bc0c982cfc3`  |
| 3444   | Layout 3 | `6bc0c982cfc3`  |
| 3435   | Layout 3 | `6bc0c982cfc3`  |
| 3426   | Layout 3 | `6bc0c982cfc3`  |
| 3418   | Layout 3 | `6bc0c982cfc3`  |
| 3412   | Layout 3 | `6bc0c982cfc3`  |
| 3402   | Layout 3 | `6bc0c982cfc3`  |
| 3396   | Layout 3 | `6bc0c982cfc3`  |
| 3387   | Layout 3 | `6bc0c982cfc3`  |
| 3381   | Layout 3 | `6bc0c982cfc3`  |
| 3373   | Layout 3 | `6bc0c982cfc3`  |
| 3364   | Layout 3 | `6bc0c982cfc3`  |
| 3356   | Layout 3 | `6bc0c982cfc3`  |
| 3349   | Layout 3 | `6bc0c982cfc3`  |
| 3342   | Layout 3 | `6bc0c982cfc3`  |
| 3335   | Layout 3 | `6bc0c982cfc3`  |
| 3326   | Layout 3 | `6bc0c982cfc3`  |
| 3321   | Layout 3 | `6bc0c982cfc3`  |
| 3314   | Layout 3 | `6bc0c982cfc3`  |
| 3303   | Layout 3 | `6bc0c982cfc3`  |
| 3302   | Layout 3 | `6bc0c982cfc3`  |
| 3293   | Layout 3 | `6bc0c982cfc3`  |
| 3283   | Layout 3 | `6bc0c982cfc3`  |
| 3275   | Layout 3 | `6bc0c982cfc3`  |
| 3267   | Layout 3 | `6bc0c982cfc3`  |
| 3258   | Layout 3 | `6bc0c982cfc3`  |
| 3251   | Layout 3 | `6bc0c982cfc3`  |
| 3242   | Layout 3 | `6bc0c982cfc3`  |
| 3235   | Layout 3 | `6bc0c982cfc3`  |
| 3229   | Layout 3 | `6bc0c982cfc3`  |
| 3212   | Layout 3 | `6bc0c982cfc3`  |
| 3203   | Layout 3 | `6bc0c982cfc3`  |
| 3193   | Layout 3 | `6bc0c982cfc3`  |
| 3186   | Layout 3 | `6bc0c982cfc3`  |
| 3177   | Layout 3 | `6bc0c982cfc3`  |
| 3169   | Layout 3 | `6bc0c982cfc3`  |
| 3158   | Layout 3 | `6bc0c982cfc3`  |
| 3151   | Layout 3 | `6bc0c982cfc3`  |
| 3144   | Layout 3 | `6bc0c982cfc3`  |
| 3133   | Layout 3 | `6bc0c982cfc3`  |
| 3125   | Layout 3 | `6bc0c982cfc3`  |
| 3118   | Layout 3 | `6bc0c982cfc3`  |
| 3111   | Layout 3 | `6bc0c982cfc3`  |
| 3103   | Layout 3 | `6bc0c982cfc3`  |
| 3095   | Layout 3 | `6bc0c982cfc3`  |
| 3086   | Layout 3 | `6bc0c982cfc3`  |
| 3072   | Layout 3 | `6bc0c982cfc3`  |
| 3062   | Layout 3 | `6bc0c982cfc3`  |
| 3052   | Layout 3 | `6bc0c982cfc3`  |
| 3045   | Layout 3 | `6bc0c982cfc3`  |
| 3037   | Layout 3 | `6bc0c982cfc3`  |
| 3030   | Layout 3 | `6bc0c982cfc3`  |
| 3021   | Layout 3 | `6bc0c982cfc3`  |
| 3012   | Layout 3 | `6bc0c982cfc3`  |
| 3002   | Layout 3 | `6bc0c982cfc3`  |
| 2995   | Layout 3 | `6bc0c982cfc3`  |
| 2987   | Layout 3 | `6bc0c982cfc3`  |
| 2978   | Layout 3 | `6bc0c982cfc3`  |
| 2970   | Layout 3 | `6bc0c982cfc3`  |
| 2959   | Layout 3 | `6bc0c982cfc3`  |
| 2951   | Layout 3 | `6bc0c982cfc3`  |
| 2942   | Layout 3 | `6bc0c982cfc3`  |
| 2935   | Layout 3 | `6bc0c982cfc3`  |
| 2932   | Layout 3 | `6bc0c982cfc3`  |
| 2923   | Layout 3 | `6bc0c982cfc3`  |
| 2919   | Layout 3 | `6bc0c982cfc3`  |
| 2907   | Layout 3 | `6bc0c982cfc3`  |
| 2900   | Layout 3 | `6bc0c982cfc3`  |
| 2891   | Layout 3 | `6bc0c982cfc3`  |
| 2882   | Layout 3 | `6bc0c982cfc3`  |
| 2872   | Layout 3 | `6bc0c982cfc3`  |
| 2863   | Layout 3 | `6bc0c982cfc3`  |
| 2855   | Layout 3 | `6bc0c982cfc3`  |
| 2849   | Layout 3 | `6bc0c982cfc3`  |
| 2844   | Layout 3 | `6bc0c982cfc3`  |
| 2834   | Layout 3 | `6bc0c982cfc3`  |
| 2825   | Layout 3 | `6bc0c982cfc3`  |
| 2819   | Layout 3 | `6bc0c982cfc3`  |
| 2811   | Layout 3 | `6bc0c982cfc3`  |
| 2803   | Layout 3 | `6bc0c982cfc3`  |
| 2794   | Layout 3 | `6bc0c982cfc3`  |
| 2783   | Layout 3 | `6bc0c982cfc3`  |
| 2774   | Layout 3 | `6bc0c982cfc3`  |
| 2765   | Layout 3 | `6bc0c982cfc3`  |
| 2756   | Layout 3 | `6bc0c982cfc3`  |
| 2750   | Layout 3 | `6bc0c982cfc3`  |
| 2743   | Layout 3 | `6bc0c982cfc3`  |
| 2736   | Layout 3 | `6bc0c982cfc3`  |
| 2726   | Layout 3 | `6bc0c982cfc3`  |
| 2717   | Layout 3 | `6bc0c982cfc3`  |
| 2709   | Layout 3 | `6bc0c982cfc3`  |
| 2703   | Layout 3 | `6bc0c982cfc3`  |
| 2695   | Layout 3 | `6bc0c982cfc3`  |
| 2684   | Layout 3 | `6bc0c982cfc3`  |
| 2672   | Layout 3 | `6bc0c982cfc3`  |
| 2665   | Layout 3 | `6bc0c982cfc3`  |
| 2657   | Layout 3 | `6bc0c982cfc3`  |
| 2649   | Layout 3 | `6bc0c982cfc3`  |
| 2644   | Layout 3 | `6bc0c982cfc3`  |
| 2637   | Layout 3 | `6bc0c982cfc3`  |
| 2629   | Layout 3 | `6bc0c982cfc3`  |
| 2619   | Layout 3 | `6bc0c982cfc3`  |
| 2612   | Layout 3 | `6bc0c982cfc3`  |
| 2606   | Layout 3 | `6bc0c982cfc3`  |
| 2602   | Layout 3 | `6bc0c982cfc3`  |
| 2601   | Layout 3 | `6bc0c982cfc3`  |
| 2592   | Layout 3 | `6bc0c982cfc3`  |
| 2583   | Layout 3 | `6bc0c982cfc3`  |
| 2575   | Layout 3 | `6bc0c982cfc3`  |
| 2567   | Layout 3 | `6bc0c982cfc3`  |
| 2560   | Layout 3 | `6bc0c982cfc3`  |
| 2553   | Layout 3 | `6bc0c982cfc3`  |
| 2545   | Layout 3 | `6bc0c982cfc3`  |
| 2538   | Layout 3 | `6bc0c982cfc3`  |
| 2529   | Layout 3 | `6bc0c982cfc3`  |
| 2519   | Layout 3 | `6bc0c982cfc3`  |
| 2513   | Layout 3 | `6bc0c982cfc3`  |
| 2510   | Layout 3 | `6bc0c982cfc3`  |
| 2507   | Layout 3 | `6bc0c982cfc3`  |
| 2503   | Layout 3 | `6bc0c982cfc3`  |
| 2498   | Layout 3 | `6bc0c982cfc3`  |
| 2492   | Layout 3 | `6bc0c982cfc3`  |
| 2487   | Layout 3 | `6bc0c982cfc3`  |
| 2480   | Layout 3 | `6bc0c982cfc3`  |
| 2474   | Layout 3 | `6bc0c982cfc3`  |
| 2468   | Layout 3 | `6bc0c982cfc3`  |
| 2460   | Layout 3 | `6bc0c982cfc3`  |
| 2453   | Layout 3 | `6bc0c982cfc3`  |
| 2444   | Layout 3 | `6bc0c982cfc3`  |
| 2438   | Layout 3 | `6bc0c982cfc3`  |
| 2434   | Layout 3 | `6bc0c982cfc3`  |
| 2429   | Layout 3 | `6bc0c982cfc3`  |
| 2421   | Layout 3 | `6bc0c982cfc3`  |
| 2414   | Layout 3 | `6bc0c982cfc3`  |
| 2407   | Layout 3 | `6bc0c982cfc3`  |
| 2401   | Layout 3 | `6bc0c982cfc3`  |
| 2397   | Layout 3 | `6bc0c982cfc3`  |
| 2393   | Layout 3 | `6bc0c982cfc3`  |
| 2384   | Layout 3 | `6bc0c982cfc3`  |
| 2378   | Layout 3 | `6bc0c982cfc3`  |
| 2372   | Layout 3 | `6bc0c982cfc3`  |
| 2358   | Layout 3 | `6bc0c982cfc3`  |
| 2352   | Layout 3 | `6bc0c982cfc3`  |
| 2347   | Layout 3 | `6bc0c982cfc3`  |
| 2343   | Layout 3 | `6bc0c982cfc3`  |
| 2335   | Layout 3 | `6bc0c982cfc3`  |
| 2327   | Layout 3 | `6bc0c982cfc3`  |
| 2324   | Layout 3 | `6bc0c982cfc3`  |
| 2319   | Layout 3 | `6bc0c982cfc3`  |
| 2313   | Layout 3 | `6bc0c982cfc3`  |
| 2308   | Layout 3 | `6bc0c982cfc3`  |
| 2302   | Layout 3 | `6bc0c982cfc3`  |
| 2295   | Layout 3 | `6bc0c982cfc3`  |
| 2290   | Layout 3 | `6bc0c982cfc3`  |
| 2284   | Layout 3 | `6bc0c982cfc3`  |
| 2276   | Layout 3 | `6bc0c982cfc3`  |
| 2269   | Layout 3 | `6bc0c982cfc3`  |
| 2259   | Layout 3 | `6bc0c982cfc3`  |
| 2250   | Layout 3 | `6bc0c982cfc3`  |
| 2243   | Layout 3 | `6bc0c982cfc3`  |
| 2235   | Layout 3 | `6bc0c982cfc3`  |
| 2229   | Layout 3 | `6bc0c982cfc3`  |
| 2224   | Layout 3 | `6bc0c982cfc3`  |
| 2218   | Layout 3 | `6bc0c982cfc3`  |
| 2215   | Layout 3 | `6bc0c982cfc3`  |
| 2207   | Layout 3 | `6bc0c982cfc3`  |
| 2203   | Layout 3 | `6bc0c982cfc3`  |
| 2196   | Layout 3 | `6bc0c982cfc3`  |
| 2192   | Layout 3 | `6bc0c982cfc3`  |
| 2189   | Layout 3 | `6bc0c982cfc3`  |
| 2183   | Layout 3 | `6bc0c982cfc3`  |
| 2179   | Layout 3 | `6bc0c982cfc3`  |
| 2171   | Layout 3 | `6bc0c982cfc3`  |
| 2163   | Layout 3 | `6bc0c982cfc3`  |
| 2156   | Layout 3 | `6bc0c982cfc3`  |
| 2151   | Layout 3 | `6bc0c982cfc3`  |
| 2147   | Layout 3 | `6bc0c982cfc3`  |
| 2142   | Layout 3 | `6bc0c982cfc3`  |
| 2138   | Layout 3 | `6bc0c982cfc3`  |
| 2134   | Layout 3 | `6bc0c982cfc3`  |
| 2130   | Layout 3 | `6bc0c982cfc3`  |
| 2122   | Layout 3 | `6bc0c982cfc3`  |
| 2107   | Layout 3 | `6bc0c982cfc3`  |
| 2098   | Layout 3 | `6bc0c982cfc3`  |
| 2089   | Layout 3 | `6bc0c982cfc3`  |
| 2081   | Layout 3 | `6bc0c982cfc3`  |
| 2073   | Layout 3 | `6bc0c982cfc3`  |
| 2067   | Layout 3 | `6bc0c982cfc3`  |
| 2063   | Layout 3 | `6bc0c982cfc3`  |
| 2059   | Layout 3 | `6bc0c982cfc3`  |
| 2052   | Layout 3 | `6bc0c982cfc3`  |
| 2044   | Layout 3 | `6bc0c982cfc3`  |
| 2039   | Layout 3 | `6bc0c982cfc3`  |
| 2032   | Layout 3 | `6bc0c982cfc3`  |
| 2025   | Layout 3 | `6bc0c982cfc3`  |
| 2011   | Layout 3 | `6bc0c982cfc3`  |
| 2005   | Layout 3 | `6bc0c982cfc3`  |
| 2000   | Layout 3 | `6bc0c982cfc3`  |
| 1996   | Layout 3 | `6bc0c982cfc3`  |
| 1991   | Layout 3 | `6bc0c982cfc3`  |
| 1985   | Layout 3 | `6bc0c982cfc3`  |
| 1980   | Layout 3 | `6bc0c982cfc3`  |
| 1969   | Layout 3 | `6bc0c982cfc3`  |
| 1964   | Layout 3 | `6bc0c982cfc3`  |
| 1958   | Layout 3 | `6bc0c982cfc3`  |
| 1950   | Layout 3 | `6bc0c982cfc3`  |
| 1945   | Layout 3 | `6bc0c982cfc3`  |
| 1937   | Layout 3 | `6bc0c982cfc3`  |
| 1933   | Layout 3 | `6bc0c982cfc3`  |
| 1927   | Layout 3 | `6bc0c982cfc3`  |
| 1921   | Layout 3 | `6bc0c982cfc3`  |
| 1914   | Layout 3 | `6bc0c982cfc3`  |
| 1908   | Layout 3 | `6bc0c982cfc3`  |
| 1897   | Layout 3 | `6bc0c982cfc3`  |
| 1892   | Layout 3 | `6bc0c982cfc3`  |
| 1886   | Layout 3 | `6bc0c982cfc3`  |
| 1881   | Layout 3 | `6bc0c982cfc3`  |
| 1871   | Layout 3 | `6bc0c982cfc3`  |
| 1866   | Layout 3 | `6bc0c982cfc3`  |
| 1862   | Layout 3 | `6bc0c982cfc3`  |
| 1854   | Layout 3 | `6bc0c982cfc3`  |
| 1846   | Layout 3 | `6bc0c982cfc3`  |
| 1838   | Layout 3 | `6bc0c982cfc3`  |
| 1832   | Layout 3 | `6bc0c982cfc3`  |
| 1826   | Layout 3 | `6bc0c982cfc3`  |
| 1822   | Layout 3 | `6bc0c982cfc3`  |
| 1818   | Layout 3 | `6bc0c982cfc3`  |
| 1804   | Layout 3 | `6bc0c982cfc3`  |
| 1794   | Layout 3 | `6bc0c982cfc3`  |
| 1790   | Layout 3 | `6bc0c982cfc3`  |
| 1784   | Layout 3 | `6bc0c982cfc3`  |
| 1774   | Layout 3 | `6bc0c982cfc3`  |
| 1771   | Layout 3 | `6bc0c982cfc3`  |
| 1762   | Layout 3 | `6bc0c982cfc3`  |
| 1759   | Layout 3 | `6bc0c982cfc3`  |
| 1754   | Layout 3 | `6bc0c982cfc3`  |
| 1749   | Layout 3 | `6bc0c982cfc3`  |
| 1743   | Layout 3 | `6bc0c982cfc3`  |
| 1737   | Layout 3 | `6bc0c982cfc3`  |
| 1731   | Layout 3 | `6bc0c982cfc3`  |
| 1725   | Layout 3 | `6bc0c982cfc3`  |
| 1717   | Layout 3 | `6bc0c982cfc3`  |
| 1710   | Layout 3 | `6bc0c982cfc3`  |
| 1704   | Layout 3 | `6bc0c982cfc3`  |
| 1698   | Layout 3 | `6bc0c982cfc3`  |
| 1690   | Layout 3 | `6bc0c982cfc3`  |
| 1685   | Layout 3 | `6bc0c982cfc3`  |
| 1680   | Layout 3 | `6bc0c982cfc3`  |
| 1674   | Layout 3 | `6bc0c982cfc3`  |
| 1668   | Layout 3 | `6bc0c982cfc3`  |
| 1659   | Layout 3 | `6bc0c982cfc3`  |
| 1649   | Layout 3 | `6bc0c982cfc3`  |
| 1642   | Layout 3 | `6bc0c982cfc3`  |
| 1636   | Layout 3 | `6bc0c982cfc3`  |
| 1628   | Layout 3 | `6bc0c982cfc3`  |
| 1622   | Layout 3 | `6bc0c982cfc3`  |
| 1614   | Layout 3 | `6bc0c982cfc3`  |
| 1608   | Layout 3 | `6bc0c982cfc3`  |
| 1602   | Layout 3 | `6bc0c982cfc3`  |
| 1598   | Layout 3 | `6bc0c982cfc3`  |
| 1594   | Layout 3 | `6bc0c982cfc3`  |
| 1590   | Layout 3 | `6bc0c982cfc3`  |
| 1587   | Layout 3 | `6bc0c982cfc3`  |
| 1584   | Layout 3 | `6bc0c982cfc3`  |
| 1579   | Layout 3 | `6bc0c982cfc3`  |
| 1572   | Layout 3 | `6bc0c982cfc3`  |
| 1565   | Layout 3 | `6bc0c982cfc3`  |
| 1559   | Layout 3 | `6bc0c982cfc3`  |
| 1554   | Layout 3 | `6bc0c982cfc3`  |
| 1547   | Layout 3 | `6bc0c982cfc3`  |
| 1537   | Layout 3 | `6bc0c982cfc3`  |
| 1529   | Layout 3 | `6bc0c982cfc3`  |
| 1524   | Layout 2 | `6bc0c982cfc3`  |
| 1519   | Layout 2 | `6bc0c982cfc3`  |
| 1509   | Layout 2 | `6bc0c982cfc3`  |
| 1506   | Layout 2 | `6bc0c982cfc3`  |
| 1504   | Layout 2 | `6bc0c982cfc3`  |
| 1500   | Layout 2 | `6bc0c982cfc3`  |
| 1493   | Layout 2 | `6bc0c982cfc3`  |
| 1489   | Layout 2 | `6bc0c982cfc3`  |
| 1485   | Layout 2 | `6bc0c982cfc3`  |
| 1481   | Layout 2 | `6bc0c982cfc3`  |
| 1474   | Layout 2 | `6bc0c982cfc3`  |
| 1466   | Layout 2 | `6bc0c982cfc3`  |
| 1462   | Layout 2 | `6bc0c982cfc3`  |
| 1459   | Layout 2 | `6bc0c982cfc3`  |
| 1453   | Layout 2 | `6bc0c982cfc3`  |
| 1450   | Layout 2 | `6bc0c982cfc3`  |
| 1445   | Layout 2 | `6bc0c982cfc3`  |
| 1439   | Layout 2 | `6bc0c982cfc3`  |
| 1433   | Layout 2 | `6bc0c982cfc3`  |
| 1430   | Layout 2 | `6bc0c982cfc3`  |
| 1426   | Layout 2 | `6bc0c982cfc3`  |
| 1421   | Layout 2 | `6bc0c982cfc3`  |
| 1417   | Layout 2 | `6bc0c982cfc3`  |
| 1416   | Layout 2 | `6bc0c982cfc3`  |
| 1409   | Layout 2 | `6bc0c982cfc3`  |
| 1405   | Layout 2 | `6bc0c982cfc3`  |
| 1401   | Layout 2 | `6bc0c982cfc3`  |
| 1396   | Layout 2 | `6bc0c982cfc3`  |
| 1391   | Layout 2 | `6bc0c982cfc3`  |
| 1390   | Layout 2 | `6bc0c982cfc3`  |
| 1386   | Layout 2 | `6bc0c982cfc3`  |
| 1381   | Layout 2 | `6bc0c982cfc3`  |
| 1379   | Layout 2 | `6bc0c982cfc3`  |
| 1372   | Layout 2 | `6bc0c982cfc3`  |
| 1366   | Layout 2 | `6bc0c982cfc3`  |
| 1364   | Layout 2 | `6bc0c982cfc3`  |
| 1363   | Layout 2 | `6bc0c982cfc3`  |
| 1360   | Layout 2 | `6bc0c982cfc3`  |
| 1358   | Layout 2 | `6bc0c982cfc3`  |
| 1355   | Layout 2 | `6bc0c982cfc3`  |
| 1351   | Layout 2 | `6bc0c982cfc3`  |
| 1348   | Layout 2 | `6bc0c982cfc3`  |
| 1346   | Layout 2 | `6bc0c982cfc3`  |
| 1341   | Layout 2 | `6bc0c982cfc3`  |
| 1340   | Layout 2 | `6bc0c982cfc3`  |
| 1338   | Layout 2 | `6bc0c982cfc3`  |
| 1335   | Layout 2 | `6bc0c982cfc3`  |
| 1333   | Layout 2 | `6bc0c982cfc3`  |
| 1329   | Layout 2 | `6bc0c982cfc3`  |
| 1327   | Layout 2 | `6bc0c982cfc3`  |
| 1324   | Layout 2 | `6bc0c982cfc3`  |
| 1321   | Layout 2 | `6bc0c982cfc3`  |
| 1319   | Layout 2 | `6bc0c982cfc3`  |
| 1318   | Layout 2 | `6bc0c982cfc3`  |
| 1316   | Layout 2 | `6bc0c982cfc3`  |
| 1313   | Layout 2 | `6bc0c982cfc3`  |
| 1311   | Layout 2 | `6bc0c982cfc3`  |
| 1309   | Layout 2 | `6bc0c982cfc3`  |
| 1304   | Layout 2 | `6bc0c982cfc3`  |
| 1292   | Layout 2 | `6bc0c982cfc3`  |
| 1286   | Layout 2 | `6bc0c982cfc3`  |
| 1280   | Layout 2 | `6bc0c982cfc3`  |
| 1276   | Layout 2 | `6bc0c982cfc3`  |
| 1267   | Layout 2 | `6bc0c982cfc3`  |
| 1261   | Layout 2 | `6bc0c982cfc3`  |
| 1256   | Layout 2 | `6bc0c982cfc3`  |
| 1250   | Layout 2 | `6bc0c982cfc3`  |
| 1246   | Layout 2 | `6bc0c982cfc3`  |
| 1239   | Layout 2 | `6bc0c982cfc3`  |
| 1230   | Layout 1 | `6bc0c982cfc3`  |
| 1226   | No file  | `6bc0c982cfc3`  |
| 1220   | No file  | `6bc0c982cfc3`  |
| 1217   | No file  | `6bc0c982cfc3`  |
| 1211   | No file  | `6bc0c982cfc3`  |
| 1210   | No file  | `6bc0c982cfc3`  |
| 1208   | No file  | `6bc0c982cfc3`  |
| 1203   | No file  | `6bc0c982cfc3`  |
| 1197   | No file  | `6bc0c982cfc3`  |
| 1194   | No file  | `6bc0c982cfc3`  |
| 1192   | No file  | `6bc0c982cfc3`  |
| 1187   | No file  | `6bc0c982cfc3`  |
| 1183   | No file  | `6bc0c982cfc3`  |
| 1177   | No file  | `6bc0c982cfc3`  |
| 1173   | No file  | `6bc0c982cfc3`  |
| 1167   | No file  | `6bc0c982cfc3`  |
| 1164   | No file  | `6bc0c982cfc3`  |
| 1156   | No file  | `6bc0c982cfc3`  |
| 1149   | No file  | `6bc0c982cfc3`  |
| 1144   | No file  | `6bc0c982cfc3`  |
| 1137   | No file  | `6bc0c982cfc3`  |
| 1132   | No file  | `6bc0c982cfc3`  |
| 1127   | No file  | `6bc0c982cfc3`  |
| 1122   | No file  | `6bc0c982cfc3`  |
| 1118   | No file  | `6bc0c982cfc3`  |
| 1114   | No file  | `6bc0c982cfc3`  |
| 1109   | No file  | `6bc0c982cfc3`  |
| 1102   | No file  | `6bc0c982cfc3`  |
| 1096   | No file  | `6bc0c982cfc3`  |
| 1088   | No file  | `6bc0c982cfc3`  |
| 1081   | No file  | `6bc0c982cfc3`  |
| 1076   | No file  | `6bc0c982cfc3`  |
| 1069   | No file  | `6bc0c982cfc3`  |
| 1064   | No file  | `6bc0c982cfc3`  |
| 1058   | No file  | `6bc0c982cfc3`  |
| 1051   | No file  | `6bc0c982cfc3`  |
| 1044   | No file  | `6bc0c982cfc3`  |
| 1036   | No file  | `6bc0c982cfc3`  |
| 1026   | No file  | `6bc0c982cfc3`  |
| 1016   | No file  | `6bc0c982cfc3`  |
| 1009   | No file  | `6bc0c982cfc3`  |
| 1005   | No file  | `6bc0c982cfc3`  |
| 1000   | No file  | `6bc0c982cfc3`  |
| 998    | No file  | `6bc0c982cfc3`  |
| 990    | No file  | `6bc0c982cfc3`  |
| 979    | No file  | `6bc0c982cfc3`  |
| 972    | No file  | `6bc0c982cfc3`  |
| 963    | No file  | `6bc0c982cfc3`  |
| 955    | No file  | `6bc0c982cfc3`  |
| 946    | No file  | `6bc0c982cfc3`  |
| 938    | No file  | `6bc0c982cfc3`  |
| 927    | No file  | `6bc0c982cfc3`  |
| 911    | No file  | `6bc0c982cfc3`  |
| 904    | No file  | `6bc0c982cfc3`  |
| 899    | No file  | `6bc0c982cfc3`  |
| 894    | No file  | `6bc0c982cfc3`  |
| 885    | No file  | `6bc0c982cfc3`  |
| 879    | No file  | `6bc0c982cfc3`  |
| 872    | No file  | `6bc0c982cfc3`  |
| 864    | No file  | `6bc0c982cfc3`  |
| 855    | No file  | `6bc0c982cfc3`  |
| 853    | No file  | `6bc0c982cfc3`  |
| 845    | No file  | `6bc0c982cfc3`  |
| 837    | No file  | `6bc0c982cfc3`  |
| 829    | No file  | `6bc0c982cfc3`  |
| 822    | No file  | `6bc0c982cfc3`  |
| 814    | No file  | `6bc0c982cfc3`  |
| 805    | No file  | `6bc0c982cfc3`  |
| 794    | No file  | `6bc0c982cfc3`  |
| 787    | No file  | `6bc0c982cfc3`  |
| 780    | No file  | `6bc0c982cfc3`  |
| 771    | No file  | `6bc0c982cfc3`  |
| 760    | No file  | `6bc0c982cfc3`  |
| 748    | No file  | `6bc0c982cfc3`  |
| 741    | No file  | `6bc0c982cfc3`  |
| 736    | No file  | `6bc0c982cfc3`  |
| 731    | No file  | `6bc0c982cfc3`  |
| 723    | No file  | `6bc0c982cfc3`  |
| 711    | No file  | `6bc0c982cfc3`  |
| 707    | No file  | `6bc0c982cfc3`  |
| 697    | No file  | `6bc0c982cfc3`  |
| 689    | No file  | `6bc0c982cfc3`  |
| 683    | No file  | `6bc0c982cfc3`  |
| 678    | No file  | `6bc0c982cfc3`  |
| 670    | No file  | `6bc0c982cfc3`  |
| 661    | No file  | `6bc0c982cfc3`  |
| 656    | No file  | `6bc0c982cfc3`  |
| 652    | No file  | `6bc0c982cfc3`  |
| 643    | No file  | `6bc0c982cfc3`  |
| 637    | No file  | `6bc0c982cfc3`  |
| 630    | No file  | `6bc0c982cfc3`  |
| 627    | No file  | `6bc0c982cfc3`  |
| 621    | No file  | `6bc0c982cfc3`  |
| 617    | No file  | `6bc0c982cfc3`  |
| 615    | No file  | `6bc0c982cfc3`  |
| 606    | No file  | `6bc0c982cfc3`  |
| 599    | No file  | `6bc0c982cfc3`  |
| 592    | No file  | `6bc0c982cfc3`  |
| 586    | No file  | `6bc0c982cfc3`  |
| 577    | No file  | `6bc0c982cfc3`  |
| 569    | No file  | `6bc0c982cfc3`  |
| 561    | No file  | `6bc0c982cfc3`  |
| 554    | No file  | `6bc0c982cfc3`  |
| 542    | No file  | `6bc0c982cfc3`  |
| 532    | No file  | `6bc0c982cfc3`  |
| 531    | No file  | `6bc0c982cfc3`  |
| 526    | No file  | `6bc0c982cfc3`  |
| 521    | No file  | `6bc0c982cfc3`  |
| 517    | No file  | `6bc0c982cfc3`  |
| 510    | No file  | `6bc0c982cfc3`  |
| 508    | No file  | `6bc0c982cfc3`  |
| 504    | No file  | `6bc0c982cfc3`  |
| 497    | No file  | `6bc0c982cfc3`  |
| 491    | No file  | `6bc0c982cfc3`  |
| 485    | No file  | `6bc0c982cfc3`  |
| 478    | No file  | `6bc0c982cfc3`  |
| 472    | No file  | `6bc0c982cfc3`  |
| 466    | No file  | `6bc0c982cfc3`  |
| 457    | No file  | `6bc0c982cfc3`  |
| 452    | No file  | `6bc0c982cfc3`  |
| 449    | No file  | `6bc0c982cfc3`  |
| 435    | No file  | `6bc0c982cfc3`  |

<!-- versions:end -->

## Companion Files

| File                        | Required | Role                                                                          |
| --------------------------- | -------- | ----------------------------------------------------------------------------- |
| `commandtooltipoffset.dbss` | Optional | `key_hash -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`       | Optional | Both texts in the user's language (type `55`)                                  |

All multi-byte values are little-endian.

## Layout 3

### File Layout

No `PABR` magic and no string table. A row count, then the rows back to
back; the file ends after the last row.

| Offset  | Type       | Field | Notes                                 |
| ------- | ---------- | ----- | ------------------------------------- |
| `+0x00` | u32        | count | Number of rows; `7663` on client 3483 |
| `+0x04` | Row[count] | rows  | See Row                               |

### Row (variable: 24 bytes + texts)

| Offset                    | Type  | Field                         | Notes |
| ------------------------- | ----- | ----------------------------- | ----- |
| `+0x00`                   | u32   | key_hash                      | `key_hash()` of the row's string key (lookup3 over its UTF-16LE text, seed `0xC5EDE`, `_common/string_hash.py`); unique per row |
| `+0x04`                   | str16 | pc_command_kr                 | Korean text for keyboard and mouse; LOC type 55 `(key_hash, 0)`. Line breaks are the two characters `\n` |
| `pc_command_kr+0x00`      | str16 | console_command_kr            | Korean text for the console pad; LOC type 55 `(key_hash, 1)`. Equals `pc_command_kr` on 6,817 of 7,663 rows (client 3483) |
| `console_command_kr+0x00` | u32   | text_no                       | Always `0`. The row of the texts (LOC type `55`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |

The rows are not sorted by key. The LOC type 55 key is
`(key_hash, 0, 0, variant)`: variant `0` is `pc_command_kr`, `1` is
`console_command_kr`. On client 3483 every row has both LOC rows.

### `commandtooltipoffset.dbss`

`PABR` index with 12-byte rows and a u32 key.

| Offset              | Type              | Field              | Notes                                         |
| ------------------- | ----------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]           | magic              | ASCII `PABR`                                  |
| `+0x04`             | u32               | count              | Equals the `commandtooltip.dbss` count        |
| `+0x08`             | Offset Row[count] | rows               | See Offset Row                                |
| `rows+0x00`         | String Table      | string_table       | The PABR string table, present but empty      |
| `string_table+0x00` | u32               | string_table_start | Absolute offset of `string_count`; equals `8 + 12 x count` |
| `string_table+0x04` | u32               | zero               | Always `0`                                    |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                       |
| ------- | ---- | ----------- | ----------------------------------------------------------- |
| `+0x00` | u32  | key_hash    | Key of the row it points at                                 |
| `+0x04` | u32  | data_offset | Absolute offset of the row in `commandtooltip.dbss`, at its `key_hash` |
| `+0x08` | u32  | data_size   | The whole row                                               |

Read by `parse_pabr_u32_offset_rows()` in `_common/pabr_offset.py`. The
index rows are in another order than the file; read in offset order they
cover the main file from `+0x04` to its end, and every index row points at
the row with its key (clients 1784 and 3483).

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 2

### Row (variable: 16 bytes + text)

One text per row: `console_command_kr` is not there yet.

| Offset               | Type  | Field                         | Notes |
| -------------------- | ----- | ----------------------------- | ----- |
| `+0x00`              | u32   | key_hash                      |       |
| `+0x04`              | str16 | pc_command_kr                 |       |
| `pc_command_kr+0x00` | u32   | text_no                       |       |

## Layout 1

The rows sit in a `PABR` file with their texts in a string table. The rows of
`commandtooltipoffset.dbss` have `data_size` `0`.

### File Layout

| Offset              | Type         | Field              | Notes                                            |
| ------------------- | ------------ | ------------------ | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                                     |
| `+0x04`             | u32          | count              | Number of rows, `4082` on client 1230            |
| `+0x08`             | Row[count]   | rows               | See Row                                          |
| `rows+0x00`         | String Table | string_table       | The Korean texts, `997` on client 1230           |
| `string_table+0x00` | u32          | string_table_start | Absolute offset of `string_count`, where `rows` ends |
| `string_table+0x04` | u32          | zero               | Always `0`                                       |

### Row (12 bytes)

| Offset  | Type | Field             | Notes                                       |
| ------- | ---- | ----------------- | ------------------------------------------- |
| `+0x00` | u32  | key_hash          |                                             |
| `+0x04` | u32  | pc_command_kr_ref | String table index of the text              |
| `+0x08` | u32  | text_no           | Always `0`                                  |

All 4,082 keys are in the file of client 1239, 4,069 of them with the same
text.

## Field Names

The `Command_Tooltip_Table` sheet of the version 1784 server datasheets has
the columns `Key`, `PC`, `Console`, `Sura` and `Nachal`, 5,822 rows.
`key_hash()` of every `Key` is a `key_hash` of client 1784, whose file also
has 5,822 rows. Matched by that hash:

| Field              | Column    | Same value (client 1784) | Same value (client 3483) |
| ------------------ | --------- | ------------------------ | ------------------------ |
| key_hash           | `Key`     | 5,822 of 5,822 (hashed)  | 5,822 of 5,822 (hashed)  |
| pc_command_kr      | `PC`      | 5,822 of 5,822           | 1,394 of 5,822           |
| console_command_kr | `Console` | 5,822 of 5,822           | 3,813 of 5,822           |

`Sura` and `Nachal` equal `PC` on 5,814 of 5,822 rows and are not
compiled. The client 3483 misses are rewritten texts: on client 1784 no
`PC` text and 4,259 `Console` texts hold a `{KeyBind:...}` placeholder,
on client 3483 most texts of both fields do (see Notes). The field names add
`_command`, after the client Lua: `panel_tooltip_skill.luac` reads a skill's
`getCommand()`, and `getConsoleCommand()` when `_ContentsGroup_isConsole` is
set.

## Notes

- The sheet keys are `<CLASS>_<number>` (`WARRIOR_01`, `BLADER_102`) plus
  `COMMON_*`, `GUILD_*` and a few others. The `PatternControl` column of the
  `SkillType_Table_New` sheet of the same workbook names the key of each
  skill, and `skilltype.dbss` holds these keys as its `pattern_control`
  text: 7,535 of the 7,663 hashes of client 3483 are the hash of such a
  text there, and every set `pattern_control` has a row here (clients 1346,
  1524, 1529, 1784 and 3482). The `skilltype.dbss` handler shows each
  skill's commands from this table.
- Nothing in the file names its layout. The parser reads it with the first
  layout, in client order, whose rows end at the end of the file. The rows of
  Layouts 1 and 2 have no `console_command_kr`.
- On client 3483, 5,726 `pc_command_kr` and 5,623 `console_command_kr`
  texts hold a `{KeyBind:...}` placeholder.
- Clients 1230 to 2250 also have
  [`simplecommandtooltip.dbss`](simplecommandtooltip_dbss.md), a shorter text
  per skill.
- `text_no` is the row the client opens when it runs with split language
  files, checked in the game code of client 1784. It is `0` on every row of
  every checked client.
