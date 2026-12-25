# `challenge.dbss` Format

## Purpose

The challenges of the character window (`panel_characterinfo_challenge_all`):
per challenge key its type, Korean title and description, the server
progress condition and the reward condition scripts, the completion type
with two parameters, the reset rule, the base and selectable rewards in the
178-byte reward entries of [`quest.dbss`](quest_dbss.md#reward-entry-178-bytes),
and the reward flags. `challengeoffset.dbss` indexes the rows by key. The
reward items of all challenges are listed again in
[`challengerewardlist.bss`](../bss/challengerewardlist_bss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes     | Records                                     | Row bytes |
| ------ | -------------- | ---------------------- | --------- | ------------------------------------------- | --------- |
| 5      | 2923 and later | `challenge.dbss`       | 1,430,746 | 3,712 Reward Entry, 1,778 Row, 1,778 Record | 178       |
| 5      | 2923 and later | `challengeoffset.dbss` | 17,784    | 1,778 Offset Row                            | 10        |
| 4      | 2583 to 2919   | `challenge.dbss`       | 1,309,380 | 3,417 Reward Entry, 1,648 Row, 1,648 Record | 182       |
| 4      | 2583 to 2919   | `challengeoffset.dbss` | 16,484    | 1,648 Offset Row                            | 10        |
| 3      | 2553 to 2575   | `challenge.dbss`       | 1,251,254 | 3,260 Reward Entry, 1,552 Row, 1,552 Record | 186       |
| 3      | 2553 to 2575   | `challengeoffset.dbss` | 15,524    | 1,552 Offset Row                            | 10        |
| 2      | 2259 to 2545   | `challenge.dbss`       | 1,243,094 | 3,225 Reward Entry, 1,534 Row, 1,534 Record | 188       |
| 2      | 2259 to 2545   | `challengeoffset.dbss` | 15,344    | 1,534 Offset Row                            | 10        |
| 1      | 1598 to 2250   | `challenge.dbss`       | 1,192,444 | 3,125 Reward Entry, 1,430 Row, 1,430 Record | 188       |
| 1      | 1598 to 2250   | `challengeoffset.dbss` | 14,304    | 1,430 Offset Row                            | 10        |

| Layout | File                   | Known               | Unknown         |
| ------ | ---------------------- | ------------------- | --------------- |
| 5      | `challenge.dbss`       | 1,408,786 B (98.5%) | 21,960 B (1.5%) |
| 5      | `challengeoffset.dbss` | 17,784 B (100.0%)   | 0 B (0.0%)      |
| 4      | `challenge.dbss`       | 1,289,120 B (98.5%) | 20,260 B (1.5%) |
| 4      | `challengeoffset.dbss` | 16,484 B (100.0%)   | 0 B (0.0%)      |
| 3      | `challenge.dbss`       | 1,245,046 B (99.5%) | 6,208 B (0.5%)  |
| 3      | `challengeoffset.dbss` | 15,524 B (100.0%)   | 0 B (0.0%)      |
| 2      | `challenge.dbss`       | 1,236,958 B (99.5%) | 6,136 B (0.5%)  |
| 2      | `challengeoffset.dbss` | 15,344 B (100.0%)   | 0 B (0.0%)      |
| 1      | `challenge.dbss`       | 1,186,724 B (99.5%) | 5,720 B (0.5%)  |
| 1      | `challengeoffset.dbss` | 14,304 B (100.0%)   | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3537   | Layout 5             | `9c0075d715e7`  |
| 3483   | Layout 5             | `ba364580032e`  |
| 3482   | Layout 5             | `9c0075d715e7`  |
| 3474   | Layout 5             | `9c0075d715e7`  |
| 3473   | Layout 5             | `9c0075d715e7`  |
| 3464   | Layout 5             | `9c0075d715e7`  |
| 3458   | Layout 5             | `9c0075d715e7`  |
| 3454   | Layout 5             | `9c0075d715e7`  |
| 3444   | Layout 5             | `9c0075d715e7`  |
| 3435   | Layout 5             | `9c0075d715e7`  |
| 3426   | Layout 5             | `9c0075d715e7`  |
| 3418   | Layout 5             | `9c0075d715e7`  |
| 3412   | Layout 5             | `9c0075d715e7`  |
| 3402   | Layout 5             | `9c0075d715e7`  |
| 3396   | Layout 5             | `9c0075d715e7`  |
| 3387   | Layout 5             | `9c0075d715e7`  |
| 3381   | Layout 5             | `9c0075d715e7`  |
| 3373   | Layout 5             | `9c0075d715e7`  |
| 3364   | Layout 5             | `9c0075d715e7`  |
| 3356   | Layout 5             | `9c0075d715e7`  |
| 3349   | Layout 5             | `9c0075d715e7`  |
| 3342   | Layout 5             | `9c0075d715e7`  |
| 3335   | Layout 5             | `9c0075d715e7`  |
| 3326   | Layout 5             | `9c0075d715e7`  |
| 3321   | Layout 5             | `9c0075d715e7`  |
| 3314   | Layout 5             | `9c0075d715e7`  |
| 3303   | Layout 5             | `9c0075d715e7`  |
| 3302   | Layout 5             | `9c0075d715e7`  |
| 3293   | Layout 5             | `9c0075d715e7`  |
| 3283   | Layout 5             | `9c0075d715e7`  |
| 3275   | Layout 5             | `9c0075d715e7`  |
| 3267   | Layout 5             | `9c0075d715e7`  |
| 3258   | Layout 5             | `9c0075d715e7`  |
| 3251   | Layout 5             | `9c0075d715e7`  |
| 3242   | Layout 5             | `9c0075d715e7`  |
| 3235   | Layout 5             | `9c0075d715e7`  |
| 3229   | Layout 5             | `9c0075d715e7`  |
| 3212   | Layout 5             | `9c0075d715e7`  |
| 3203   | Layout 5             | `9c0075d715e7`  |
| 3193   | Layout 5             | `9c0075d715e7`  |
| 3186   | Layout 5             | `9c0075d715e7`  |
| 3177   | Layout 5             | `9c0075d715e7`  |
| 3169   | Layout 5             | `9c0075d715e7`  |
| 3158   | Layout 5             | `9c0075d715e7`  |
| 3151   | Layout 5             | `9c0075d715e7`  |
| 3144   | Layout 5             | `9c0075d715e7`  |
| 3133   | Layout 5             | `9c0075d715e7`  |
| 3125   | Layout 5             | `9c0075d715e7`  |
| 3118   | Layout 5             | `9c0075d715e7`  |
| 3111   | Layout 5             | `9c0075d715e7`  |
| 3103   | Layout 5             | `9c0075d715e7`  |
| 3095   | Layout 5             | `9c0075d715e7`  |
| 3086   | Layout 5             | `9c0075d715e7`  |
| 3072   | Layout 5             | `9c0075d715e7`  |
| 3062   | Layout 5             | `9c0075d715e7`  |
| 3052   | Layout 5             | `9c0075d715e7`  |
| 3045   | Layout 5             | `9c0075d715e7`  |
| 3037   | Layout 5             | `9c0075d715e7`  |
| 3030   | Layout 5             | `9c0075d715e7`  |
| 3021   | Layout 5             | `9c0075d715e7`  |
| 3012   | Layout 5             | `9c0075d715e7`  |
| 3002   | Layout 5             | `9c0075d715e7`  |
| 2995   | Layout 5             | `9c0075d715e7`  |
| 2987   | Layout 5             | `9c0075d715e7`  |
| 2978   | Layout 5             | `9c0075d715e7`  |
| 2970   | Layout 5             | `9c0075d715e7`  |
| 2959   | Layout 5             | `9c0075d715e7`  |
| 2951   | Layout 5             | `9c0075d715e7`  |
| 2942   | Layout 5             | `9c0075d715e7`  |
| 2935   | Layout 5             | `9c0075d715e7`  |
| 2932   | Layout 5             | `9c0075d715e7`  |
| 2923   | Layout 5             | `9c0075d715e7`  |
| 2919   | Layout 4             | `9c0075d715e7`  |
| 2907   | Layout 4             | `9c0075d715e7`  |
| 2900   | Layout 4             | `9c0075d715e7`  |
| 2891   | Layout 4             | `9c0075d715e7`  |
| 2882   | Layout 4             | `9c0075d715e7`  |
| 2872   | Layout 4             | `9c0075d715e7`  |
| 2863   | Layout 4             | `9c0075d715e7`  |
| 2855   | Layout 4             | `9c0075d715e7`  |
| 2849   | Layout 4             | `9c0075d715e7`  |
| 2844   | Layout 4             | `9c0075d715e7`  |
| 2834   | Layout 4             | `9c0075d715e7`  |
| 2825   | Layout 4             | `9c0075d715e7`  |
| 2819   | Layout 4             | `9c0075d715e7`  |
| 2811   | Layout 4             | `9c0075d715e7`  |
| 2803   | Layout 4             | `9c0075d715e7`  |
| 2794   | Layout 4             | `9c0075d715e7`  |
| 2783   | Layout 4             | `9c0075d715e7`  |
| 2774   | Layout 4             | `9c0075d715e7`  |
| 2765   | Layout 4             | `9c0075d715e7`  |
| 2756   | Layout 4             | `9c0075d715e7`  |
| 2750   | Layout 4             | `9c0075d715e7`  |
| 2743   | Layout 4             | `9c0075d715e7`  |
| 2736   | Layout 4             | `9c0075d715e7`  |
| 2726   | Layout 4             | `9c0075d715e7`  |
| 2717   | Layout 4             | `9c0075d715e7`  |
| 2709   | Layout 4             | `9c0075d715e7`  |
| 2703   | Layout 4             | `9c0075d715e7`  |
| 2695   | Layout 4             | `9c0075d715e7`  |
| 2684   | Layout 4             | `9c0075d715e7`  |
| 2672   | Layout 4             | `9c0075d715e7`  |
| 2665   | Layout 4             | `9c0075d715e7`  |
| 2657   | Layout 4             | `9c0075d715e7`  |
| 2649   | Layout 4             | `9c0075d715e7`  |
| 2644   | Layout 4             | `9c0075d715e7`  |
| 2637   | Layout 4             | `9c0075d715e7`  |
| 2629   | Layout 4             | `9c0075d715e7`  |
| 2619   | Layout 4             | `9c0075d715e7`  |
| 2612   | Layout 4             | `9c0075d715e7`  |
| 2606   | Layout 4             | `9c0075d715e7`  |
| 2602   | Layout 4             | `9c0075d715e7`  |
| 2601   | Layout 4             | `9c0075d715e7`  |
| 2592   | Layout 4             | `9c0075d715e7`  |
| 2583   | Layout 4             | `9c0075d715e7`  |
| 2575   | Layout 3             | `9c0075d715e7`  |
| 2567   | Layout 3             | `9c0075d715e7`  |
| 2560   | Layout 3             | `9c0075d715e7`  |
| 2553   | Layout 3             | `9c0075d715e7`  |
| 2545   | Layout 2             | `9c0075d715e7`  |
| 2538   | Layout 2             | `9c0075d715e7`  |
| 2529   | Layout 2             | `9c0075d715e7`  |
| 2519   | Layout 2             | `9c0075d715e7`  |
| 2513   | Layout 2             | `9c0075d715e7`  |
| 2510   | Layout 2             | `9c0075d715e7`  |
| 2507   | Layout 2             | `9c0075d715e7`  |
| 2503   | Layout 2             | `9c0075d715e7`  |
| 2498   | Layout 2             | `9c0075d715e7`  |
| 2492   | Layout 2             | `9c0075d715e7`  |
| 2487   | Layout 2             | `9c0075d715e7`  |
| 2480   | Layout 2             | `9c0075d715e7`  |
| 2474   | Layout 2             | `9c0075d715e7`  |
| 2468   | Layout 2             | `9c0075d715e7`  |
| 2460   | Layout 2             | `9c0075d715e7`  |
| 2453   | Layout 2             | `9c0075d715e7`  |
| 2444   | Layout 2             | `9c0075d715e7`  |
| 2438   | Layout 2             | `9c0075d715e7`  |
| 2434   | Layout 2             | `9c0075d715e7`  |
| 2429   | Layout 2             | `9c0075d715e7`  |
| 2421   | Layout 2             | `9c0075d715e7`  |
| 2414   | Layout 2             | `9c0075d715e7`  |
| 2407   | Layout 2             | `9c0075d715e7`  |
| 2401   | Layout 2             | `9c0075d715e7`  |
| 2397   | Layout 2             | `9c0075d715e7`  |
| 2393   | Layout 2             | `9c0075d715e7`  |
| 2384   | Layout 2             | `9c0075d715e7`  |
| 2378   | Layout 2             | `9c0075d715e7`  |
| 2372   | Layout 2             | `9c0075d715e7`  |
| 2358   | Layout 2             | `9c0075d715e7`  |
| 2352   | Layout 2             | `9c0075d715e7`  |
| 2347   | Layout 2             | `9c0075d715e7`  |
| 2343   | Layout 2             | `9c0075d715e7`  |
| 2335   | Layout 2             | `9c0075d715e7`  |
| 2327   | Layout 2             | `9c0075d715e7`  |
| 2324   | Layout 2             | `9c0075d715e7`  |
| 2319   | Layout 2             | `9c0075d715e7`  |
| 2313   | Layout 2             | `9c0075d715e7`  |
| 2308   | Layout 2             | `9c0075d715e7`  |
| 2302   | Layout 2             | `9c0075d715e7`  |
| 2295   | Layout 2             | `9c0075d715e7`  |
| 2290   | Layout 2             | `9c0075d715e7`  |
| 2284   | Layout 2             | `9c0075d715e7`  |
| 2276   | Layout 2             | `9c0075d715e7`  |
| 2269   | Layout 2             | `9c0075d715e7`  |
| 2259   | Layout 2             | `9c0075d715e7`  |
| 2250   | Layout 1             | `9c0075d715e7`  |
| 2243   | Layout 1             | `9c0075d715e7`  |
| 2235   | Layout 1             | `9c0075d715e7`  |
| 2229   | Layout 1             | `9c0075d715e7`  |
| 2224   | Layout 1             | `9c0075d715e7`  |
| 2218   | Layout 1             | `9c0075d715e7`  |
| 2215   | Layout 1             | `9c0075d715e7`  |
| 2207   | Layout 1             | `9c0075d715e7`  |
| 2203   | Layout 1             | `9c0075d715e7`  |
| 2196   | Layout 1             | `9c0075d715e7`  |
| 2192   | Layout 1             | `9c0075d715e7`  |
| 2189   | Layout 1             | `9c0075d715e7`  |
| 2183   | Layout 1             | `9c0075d715e7`  |
| 2179   | Layout 1             | `9c0075d715e7`  |
| 2171   | Layout 1             | `9c0075d715e7`  |
| 2163   | Layout 1             | `9c0075d715e7`  |
| 2156   | Layout 1             | `9c0075d715e7`  |
| 2151   | Layout 1             | `9c0075d715e7`  |
| 2147   | Layout 1             | `9c0075d715e7`  |
| 2142   | Layout 1             | `9c0075d715e7`  |
| 2138   | Layout 1             | `9c0075d715e7`  |
| 2134   | Layout 1             | `9c0075d715e7`  |
| 2130   | Layout 1             | `9c0075d715e7`  |
| 2122   | Layout 1             | `9c0075d715e7`  |
| 2107   | Layout 1             | `9c0075d715e7`  |
| 2098   | Layout 1             | `9c0075d715e7`  |
| 2089   | Layout 1             | `9c0075d715e7`  |
| 2081   | Layout 1             | `9c0075d715e7`  |
| 2073   | Layout 1             | `9c0075d715e7`  |
| 2067   | Layout 1             | `9c0075d715e7`  |
| 2063   | Layout 1             | `9c0075d715e7`  |
| 2059   | Layout 1             | `9c0075d715e7`  |
| 2052   | Layout 1             | `9c0075d715e7`  |
| 2044   | Layout 1             | `9c0075d715e7`  |
| 2039   | Layout 1             | `9c0075d715e7`  |
| 2032   | Layout 1             | `9c0075d715e7`  |
| 2025   | Layout 1             | `9c0075d715e7`  |
| 2011   | Layout 1             | `9c0075d715e7`  |
| 2005   | Layout 1             | `9c0075d715e7`  |
| 2000   | Layout 1             | `9c0075d715e7`  |
| 1996   | Layout 1             | `9c0075d715e7`  |
| 1991   | Layout 1             | `9c0075d715e7`  |
| 1985   | Layout 1             | `9c0075d715e7`  |
| 1980   | Layout 1             | `9c0075d715e7`  |
| 1969   | Layout 1             | `9c0075d715e7`  |
| 1964   | Layout 1             | `9c0075d715e7`  |
| 1958   | Layout 1             | `9c0075d715e7`  |
| 1950   | Layout 1             | `9c0075d715e7`  |
| 1945   | Layout 1             | `9c0075d715e7`  |
| 1937   | Layout 1             | `9c0075d715e7`  |
| 1933   | Layout 1             | `9c0075d715e7`  |
| 1927   | Layout 1             | `9c0075d715e7`  |
| 1921   | Layout 1             | `9c0075d715e7`  |
| 1914   | Layout 1             | `9c0075d715e7`  |
| 1908   | Layout 1             | `9c0075d715e7`  |
| 1897   | Layout 1             | `9c0075d715e7`  |
| 1892   | Layout 1             | `9c0075d715e7`  |
| 1886   | Layout 1             | `9c0075d715e7`  |
| 1881   | Layout 1             | `9c0075d715e7`  |
| 1871   | Layout 1             | `9c0075d715e7`  |
| 1866   | Layout 1             | `9c0075d715e7`  |
| 1862   | Layout 1             | `9c0075d715e7`  |
| 1854   | Layout 1             | `9c0075d715e7`  |
| 1846   | Layout 1             | `9c0075d715e7`  |
| 1838   | Layout 1             | `9c0075d715e7`  |
| 1832   | Layout 1             | `9c0075d715e7`  |
| 1826   | Layout 1             | `9c0075d715e7`  |
| 1822   | Layout 1             | `9c0075d715e7`  |
| 1818   | Layout 1             | `9c0075d715e7`  |
| 1804   | Layout 1             | `9c0075d715e7`  |
| 1794   | Layout 1             | `9c0075d715e7`  |
| 1790   | Layout 1             | `9c0075d715e7`  |
| 1784   | Layout 1             | `9c0075d715e7`  |
| 1774   | Layout 1             | `9c0075d715e7`  |
| 1771   | Layout 1             | `9c0075d715e7`  |
| 1762   | Layout 1             | `9c0075d715e7`  |
| 1759   | Layout 1             | `9c0075d715e7`  |
| 1754   | Layout 1             | `9c0075d715e7`  |
| 1749   | Layout 1             | `9c0075d715e7`  |
| 1743   | Layout 1             | `9c0075d715e7`  |
| 1737   | Layout 1             | `9c0075d715e7`  |
| 1731   | Layout 1             | `9c0075d715e7`  |
| 1725   | Layout 1             | `9c0075d715e7`  |
| 1717   | Layout 1             | `9c0075d715e7`  |
| 1710   | Layout 1             | `9c0075d715e7`  |
| 1704   | Layout 1             | `9c0075d715e7`  |
| 1698   | Layout 1             | `9c0075d715e7`  |
| 1690   | Layout 1             | `9c0075d715e7`  |
| 1685   | Layout 1             | `9c0075d715e7`  |
| 1680   | Layout 1             | `9c0075d715e7`  |
| 1674   | Layout 1             | `9c0075d715e7`  |
| 1668   | Layout 1             | `9c0075d715e7`  |
| 1659   | Layout 1             | `9c0075d715e7`  |
| 1649   | Layout 1             | `9c0075d715e7`  |
| 1642   | Layout 1             | `9c0075d715e7`  |
| 1636   | Layout 1             | `9c0075d715e7`  |
| 1628   | Layout 1             | `9c0075d715e7`  |
| 1622   | Layout 1             | `9c0075d715e7`  |
| 1614   | Layout 1             | `9c0075d715e7`  |
| 1608   | Layout 1             | `9c0075d715e7`  |
| 1602   | Layout 1             | `9c0075d715e7`  |
| 1598   | Layout 1             | `9c0075d715e7`  |
| 1594   | No documented layout | `9c0075d715e7`  |
| 1590   | No documented layout | `9c0075d715e7`  |
| 1587   | No documented layout | `9c0075d715e7`  |
| 1584   | No documented layout | `9c0075d715e7`  |
| 1579   | No documented layout | `9c0075d715e7`  |
| 1572   | No documented layout | `9c0075d715e7`  |
| 1565   | No documented layout | `9c0075d715e7`  |
| 1559   | No documented layout | `9c0075d715e7`  |
| 1554   | No documented layout | `9c0075d715e7`  |
| 1547   | No documented layout | `9c0075d715e7`  |
| 1537   | No documented layout | `9c0075d715e7`  |
| 1529   | No documented layout | `9c0075d715e7`  |
| 1524   | No documented layout | `9c0075d715e7`  |
| 1519   | No documented layout | `9c0075d715e7`  |
| 1509   | No documented layout | `9c0075d715e7`  |
| 1506   | No documented layout | `9c0075d715e7`  |
| 1504   | No documented layout | `9c0075d715e7`  |
| 1500   | No documented layout | `9c0075d715e7`  |
| 1493   | No documented layout | `9c0075d715e7`  |
| 1489   | No documented layout | `9c0075d715e7`  |
| 1485   | No documented layout | `9c0075d715e7`  |
| 1481   | No documented layout | `9c0075d715e7`  |
| 1474   | No documented layout | `9c0075d715e7`  |
| 1466   | No documented layout | `9c0075d715e7`  |
| 1462   | No documented layout | `9c0075d715e7`  |
| 1459   | No documented layout | `9c0075d715e7`  |
| 1453   | No documented layout | `9c0075d715e7`  |
| 1450   | No documented layout | `9c0075d715e7`  |
| 1445   | No documented layout | `9c0075d715e7`  |
| 1439   | No documented layout | `9c0075d715e7`  |
| 1433   | No documented layout | `9c0075d715e7`  |
| 1430   | No documented layout | `9c0075d715e7`  |
| 1426   | No documented layout | `9c0075d715e7`  |
| 1421   | No documented layout | `9c0075d715e7`  |
| 1417   | No documented layout | `9c0075d715e7`  |
| 1416   | No documented layout | `9c0075d715e7`  |
| 1409   | No documented layout | `9c0075d715e7`  |
| 1405   | No documented layout | `9c0075d715e7`  |
| 1401   | No documented layout | `9c0075d715e7`  |
| 1396   | No documented layout | `9c0075d715e7`  |
| 1391   | No documented layout | `9c0075d715e7`  |
| 1390   | No documented layout | `9c0075d715e7`  |
| 1386   | No documented layout | `9c0075d715e7`  |
| 1381   | No documented layout | `9c0075d715e7`  |
| 1379   | No documented layout | `9c0075d715e7`  |
| 1372   | No documented layout | `9c0075d715e7`  |
| 1366   | No documented layout | `9c0075d715e7`  |
| 1364   | No documented layout | `9c0075d715e7`  |
| 1363   | No documented layout | `9c0075d715e7`  |
| 1360   | No documented layout | `9c0075d715e7`  |
| 1358   | No documented layout | `9c0075d715e7`  |
| 1355   | No documented layout | `9c0075d715e7`  |
| 1351   | No documented layout | `9c0075d715e7`  |
| 1348   | No documented layout | `9c0075d715e7`  |
| 1346   | No documented layout | `9c0075d715e7`  |
| 1341   | No documented layout | `9c0075d715e7`  |
| 1340   | No documented layout | `9c0075d715e7`  |
| 1338   | No documented layout | `9c0075d715e7`  |
| 1335   | No documented layout | `9c0075d715e7`  |
| 1333   | No documented layout | `9c0075d715e7`  |
| 1329   | No documented layout | `9c0075d715e7`  |
| 1327   | No documented layout | `9c0075d715e7`  |
| 1324   | No documented layout | `9c0075d715e7`  |
| 1321   | No documented layout | `9c0075d715e7`  |
| 1319   | No documented layout | `9c0075d715e7`  |
| 1318   | No documented layout | `9c0075d715e7`  |
| 1316   | No documented layout | `9c0075d715e7`  |
| 1313   | No documented layout | `9c0075d715e7`  |
| 1311   | No documented layout | `9c0075d715e7`  |
| 1309   | No documented layout | `9c0075d715e7`  |
| 1304   | No documented layout | `9c0075d715e7`  |
| 1292   | No documented layout | `9c0075d715e7`  |
| 1286   | No documented layout | `9c0075d715e7`  |
| 1280   | No documented layout | `9c0075d715e7`  |
| 1276   | No documented layout | `9c0075d715e7`  |
| 1267   | No documented layout | `9c0075d715e7`  |
| 1261   | No documented layout | `9c0075d715e7`  |
| 1256   | No documented layout | `9c0075d715e7`  |
| 1250   | No documented layout | `9c0075d715e7`  |
| 1246   | No documented layout | `9c0075d715e7`  |
| 1239   | No documented layout | `9c0075d715e7`  |
| 1230   | No documented layout | `9c0075d715e7`  |
| 1226   | No documented layout | `9c0075d715e7`  |
| 1220   | No file              | `9c0075d715e7`  |
| 1217   | No file              | `9c0075d715e7`  |
| 1211   | No file              | `9c0075d715e7`  |
| 1210   | No file              | `9c0075d715e7`  |
| 1208   | No file              | `9c0075d715e7`  |
| 1203   | No file              | `9c0075d715e7`  |
| 1197   | No file              | `9c0075d715e7`  |
| 1194   | No file              | `9c0075d715e7`  |
| 1192   | No file              | `9c0075d715e7`  |
| 1187   | No file              | `9c0075d715e7`  |
| 1183   | No file              | `9c0075d715e7`  |
| 1177   | No file              | `9c0075d715e7`  |
| 1173   | No file              | `9c0075d715e7`  |
| 1167   | No file              | `9c0075d715e7`  |
| 1164   | No file              | `9c0075d715e7`  |
| 1156   | No file              | `9c0075d715e7`  |
| 1149   | No file              | `9c0075d715e7`  |
| 1144   | No file              | `9c0075d715e7`  |
| 1137   | No file              | `9c0075d715e7`  |
| 1132   | No file              | `9c0075d715e7`  |
| 1127   | No file              | `9c0075d715e7`  |
| 1122   | No file              | `9c0075d715e7`  |
| 1118   | No file              | `9c0075d715e7`  |
| 1114   | No file              | `9c0075d715e7`  |
| 1109   | No file              | `9c0075d715e7`  |
| 1102   | No file              | `9c0075d715e7`  |
| 1096   | No file              | `9c0075d715e7`  |
| 1088   | No file              | `9c0075d715e7`  |
| 1081   | No file              | `9c0075d715e7`  |
| 1076   | No file              | `9c0075d715e7`  |
| 1069   | No file              | `9c0075d715e7`  |
| 1064   | No file              | `9c0075d715e7`  |
| 1058   | No file              | `9c0075d715e7`  |
| 1051   | No file              | `9c0075d715e7`  |
| 1044   | No file              | `9c0075d715e7`  |
| 1036   | No file              | `9c0075d715e7`  |
| 1026   | No file              | `9c0075d715e7`  |
| 1016   | No file              | `9c0075d715e7`  |
| 1009   | No file              | `9c0075d715e7`  |
| 1005   | No file              | `9c0075d715e7`  |
| 1000   | No file              | `9c0075d715e7`  |
| 998    | No file              | `9c0075d715e7`  |
| 990    | No file              | `9c0075d715e7`  |
| 979    | No file              | `9c0075d715e7`  |
| 972    | No file              | `9c0075d715e7`  |
| 963    | No file              | `9c0075d715e7`  |
| 955    | No file              | `9c0075d715e7`  |
| 946    | No file              | `9c0075d715e7`  |
| 938    | No file              | `9c0075d715e7`  |
| 927    | No file              | `9c0075d715e7`  |
| 911    | No file              | `9c0075d715e7`  |
| 904    | No file              | `9c0075d715e7`  |
| 899    | No file              | `9c0075d715e7`  |
| 894    | No file              | `9c0075d715e7`  |
| 885    | No file              | `9c0075d715e7`  |
| 879    | No file              | `9c0075d715e7`  |
| 872    | No file              | `9c0075d715e7`  |
| 864    | No file              | `9c0075d715e7`  |
| 855    | No file              | `9c0075d715e7`  |
| 853    | No file              | `9c0075d715e7`  |
| 845    | No file              | `9c0075d715e7`  |
| 837    | No file              | `9c0075d715e7`  |
| 829    | No file              | `9c0075d715e7`  |
| 822    | No file              | `9c0075d715e7`  |
| 814    | No file              | `9c0075d715e7`  |
| 805    | No file              | `9c0075d715e7`  |
| 794    | No file              | `9c0075d715e7`  |
| 787    | No file              | `9c0075d715e7`  |
| 780    | No file              | `9c0075d715e7`  |
| 771    | No file              | `9c0075d715e7`  |
| 760    | No file              | `9c0075d715e7`  |
| 748    | No file              | `9c0075d715e7`  |
| 741    | No file              | `9c0075d715e7`  |
| 736    | No file              | `9c0075d715e7`  |
| 731    | No file              | `9c0075d715e7`  |
| 723    | No file              | `9c0075d715e7`  |
| 711    | No file              | `9c0075d715e7`  |
| 707    | No file              | `9c0075d715e7`  |
| 697    | No file              | `9c0075d715e7`  |
| 689    | No file              | `9c0075d715e7`  |
| 683    | No file              | `9c0075d715e7`  |
| 678    | No file              | `9c0075d715e7`  |
| 670    | No file              | `9c0075d715e7`  |
| 661    | No file              | `9c0075d715e7`  |
| 656    | No file              | `9c0075d715e7`  |
| 652    | No file              | `9c0075d715e7`  |
| 643    | No file              | `9c0075d715e7`  |
| 637    | No file              | `9c0075d715e7`  |
| 630    | No file              | `9c0075d715e7`  |
| 627    | No file              | `9c0075d715e7`  |
| 621    | No file              | `9c0075d715e7`  |
| 617    | No file              | `9c0075d715e7`  |
| 615    | No file              | `9c0075d715e7`  |
| 606    | No file              | `9c0075d715e7`  |
| 599    | No file              | `9c0075d715e7`  |
| 592    | No file              | `9c0075d715e7`  |
| 586    | No file              | `9c0075d715e7`  |
| 577    | No file              | `9c0075d715e7`  |
| 569    | No file              | `9c0075d715e7`  |
| 561    | No file              | `9c0075d715e7`  |
| 554    | No file              | `9c0075d715e7`  |
| 542    | No file              | `9c0075d715e7`  |
| 532    | No file              | `9c0075d715e7`  |
| 531    | No file              | `9c0075d715e7`  |
| 526    | No file              | `9c0075d715e7`  |
| 521    | No file              | `9c0075d715e7`  |
| 517    | No file              | `9c0075d715e7`  |
| 510    | No file              | `9c0075d715e7`  |
| 508    | No file              | `9c0075d715e7`  |
| 504    | No file              | `9c0075d715e7`  |
| 497    | No file              | `9c0075d715e7`  |
| 491    | No file              | `9c0075d715e7`  |
| 485    | No file              | `9c0075d715e7`  |
| 478    | No file              | `9c0075d715e7`  |
| 472    | No file              | `9c0075d715e7`  |
| 466    | No file              | `9c0075d715e7`  |
| 457    | No file              | `9c0075d715e7`  |
| 452    | No file              | `9c0075d715e7`  |
| 449    | No file              | `9c0075d715e7`  |
| 435    | No file              | `9c0075d715e7`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                                                 |
| ---------------------- | -------- | ------------------------------------------------------------------------------------ |
| `challengeoffset.dbss` | Optional | `challenge_key -> (offset, size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`  | Optional | Challenge titles and descriptions (type 48) and the reward item names (type 0)       |

All multi-byte values are little-endian.

## Layout 5

### File Layout

No `PABR` magic and no string table. A record count, then the records back
to back; the file ends after the last record.

| Offset  | Type          | Field   | Notes                                       |
| ------- | ------------- | ------- | ------------------------------------------- |
| `+0x00` | u32           | count   | Number of challenges; `1779` on client 3483 |
| `+0x04` | Record[count] | records | See Record                                  |

### Record (variable: 2 bytes + row)

| Offset  | Type | Field      | Notes                               |
| ------- | ---- | ---------- | ----------------------------------- |
| `+0x00` | u16  | key_prefix | Equals `challenge_key`              |
| `+0x02` | Row  | row        | The offset row points at this field |

### Row (variable: 90 bytes + texts and rewards)

Counts in the Notes column are from client 3483.

| Offset                      | Type                              | Field                     | Notes |
| --------------------------- | --------------------------------- | ------------------------- | ----- |
| `+0x00`                     | u16                               | challenge_key             | `2189` to `15156`; LOC type 48 `str_id1` |
| `+0x02`                     | u32                               | challenge_type            | See [Challenge Types](#challenge-types) |
| `+0x06`                     | str16                             | title_kr                  | Korean title; 106 carry PAColor tags |
| `title_kr+0x00`             | str16                             | description_kr            | Korean description with PAColor tags; line breaks are stored as the two characters `\n` |
| `description_kr+0x00`       | str16                             | progress_condition        | `0` on 1,695 rows, empty on 84; see Field Names |
| `progress_condition+0x00`   | str16                             | reward_condition          | Condition script: empty on 1,414 rows, else `checkClass(n);` (209), `checkPeriod(...)` (67), `checkseasoncharacter()` (47), `!checkSpecialCharacter();` (31), `getLevel()` (6) or `clearquest(...)` (5) first |
| `reward_condition+0x00`     | u32                               | complete_condition_type   | See [Completion Types](#completion-types) |
| `reward_condition+0x04`     | i32                               | condition_param1          | First parameter of the completion type |
| `reward_condition+0x08`     | i32                               | condition_param2          | Second parameter of the completion type |
| `reward_condition+0x0C`     | u32                               | reset_type                | See [Reset Types](#reset-types) |
| `reward_condition+0x10`     | i32                               | reset_value               | `0` on 1,739 rows, `1` on 40 |
| `reward_condition+0x14`     | u32                               | base_reward_count         | `1` to `11` |
| `reward_condition+0x18`     | Reward Entry[base_reward_count]   | base_rewards              | See Reward Entry; 3,304 items (`reward_type` `3`) and 11 coupons (`6`) |
| `base_rewards+0x00`         | u32                               | select_reward_count       | `0` on 1,648 rows, up to `7` |
| `base_rewards+0x04`         | Reward Entry[select_reward_count] | select_rewards            | The rewards the player picks one of; all 408 are items |
| `select_rewards+0x00`       | u32                               | season_reward_count       | `0` on every row |
| `select_rewards+0x04`       | Reward Entry[season_reward_count] | season_rewards            | Empty on every row |
| `season_rewards+0x00`       | i64                               | reward_sell_price         | What a vendor pays for the rewards, see [Reward Group Value](quest_dbss.md#reward-group-value) |
| `season_rewards+0x08`       | u8                                | is_reward_overlapable     | `1` on 1,191 rows, `0` on 588 |
| `season_rewards+0x09`       | u8                                | is_save_repository        | `1` on every row |
| `season_rewards+0x0A`       | u32                               | optional_type             | Reward group: `0` on 471 rows; see Notes |
| `season_rewards+0x0E`       | u8                                | is_possible_all_receive   | `1` on 1,268 rows, `0` on 511; see Receive All |
| `season_rewards+0x0F`       | u8                                | is_show_icon              | `1` on 46 rows |
| `season_rewards+0x10`       | u32                               | unknown_season_rewards_10 | `0` on every row of clients 1784 and 3483; the row ends here |

### Reward Entry (178 bytes)

The entry of the [`quest.dbss` Reward Entry](quest_dbss.md#reward-entry-178-bytes),
read by the same reader (`_common/quest/reward_entry.py`). Challenges use
two reward types: items (`3`) and coupons (`6`).

| Offset  | Type      | Field                | Notes |
| ------- | --------- | -------------------- | ----- |
| `+0x00` | u32       | reward_type          | `3` item or `6` coupon; see Reward Types in [`quest.dbss`](quest_dbss.md#reward-types) |
| `+0x04` | i64       | experience           | `0` on every entry |
| `+0x0C` | i32       | skill_experience     | `0` on every entry |
| `+0x10` | i32       | product_experience   | `0` on every entry |
| `+0x14` | u8        | life_experience_type | `15` on every entry |
| `+0x15` | i32       | life_experience      | `0` on every entry |
| `+0x19` | u32       | item_key             | Item of type `3`, packed as `enchant_level << 24 \| item_id` |
| `+0x1D` | i64       | item_count           | Amount of `item_key` |
| `+0x25` | u16       | intimacy_character   | `0` on every entry |
| `+0x27` | i32       | intimacy_value       | `0` on every entry |
| `+0x2B` | i32       | mental_card_key      | `0` on every entry |
| `+0x2F` | u16       | coupon               | Coupon number of a type `6` reward (`5` to `109`), `0` on every item |
| `+0x31` | u8        | exp_grade            | `0` on every entry |
| `+0x32` | u32       | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x36` | bytes[49] | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `16`, then zeros, on every entry |
| `+0x67` | bytes[53] | family_stat          | The `quest.dbss` [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes); `family_stat_type` `16` (no stat) on every entry |
| `+0x9C` | i32       | unknown_9c           | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open. `0` on every entry |
| `+0xA0` | u32       | max_fever_point      | `0` on every entry |
| `+0xA4` | u32       | add_fever_point      | `0` on every entry |
| `+0xA8` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `0` on every entry |
| `+0xA9` | u8        | season_no            | `0` on every entry |
| `+0xAA` | i64       | explore_exp          | `0` on every entry |

### `challengeoffset.dbss`

Bare offset table into `challenge.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                  |
| ------- | ----------------- | ----- | -------------------------------------- |
| `+0x00` | u32               | count | Equals the `challenge.dbss` count      |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                         |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | challenge_key | Key of the record it points at                                        |
| `+0x02` | u32  | data_offset   | Absolute offset in `challenge.dbss` of the row, past the key prefix   |
| `+0x06` | u32  | data_size     | Row size in bytes, without the key prefix                             |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. Neither the
index rows nor the records are sorted by key; read in offset order the
index rows cover the main file from `+0x04` to its end, each record's key
prefix included (clients 1784 and 3483).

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

## Layout 2

The Reward Entry is 188 bytes: `edan_pass_open` follows `bonus_money_rate`.

### Reward Entry (188 bytes)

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
| `+0x67` | bytes[53] | family_stat             | |
| `+0x9C` | i32       | family_stat_point       | Points of a type `13` reward. `0` on every entry |
| `+0xA0` | i32       | bonus_money_rate        | Rate of a type `15` reward. `0` on every entry |
| `+0xA4` | u16       | edan_pass_open          | Argument of a type `16` reward. `0` on every entry |
| `+0xA6` | u32       | max_fever_point         | |
| `+0xAA` | u32       | add_fever_point         | |
| `+0xAE` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0 |
| `+0xAF` | u8        | season_no               | |
| `+0xB0` | i32       | battle_pass_point       | Points of a type `19` reward. `0` on every entry |
| `+0xB4` | i64       | explore_exp             | |

## Layout 1

An i64 `expected_price` sits between `is_save_repository` and
`optional_type`. The Reward Entry is that of Layout 2.

### Row (variable: 98 bytes + texts and rewards)

| Offset                      | Type                              | Field                     | Notes |
| --------------------------- | --------------------------------- | ------------------------- | ----- |
| `+0x00`                     | u16                               | challenge_key             | |
| `+0x02`                     | u32                               | challenge_type            | |
| `+0x06`                     | str16                             | title_kr                  | |
| `title_kr+0x00`             | str16                             | description_kr            | |
| `description_kr+0x00`       | str16                             | progress_condition        | |
| `progress_condition+0x00`   | str16                             | reward_condition          | |
| `reward_condition+0x00`     | u32                               | complete_condition_type   | |
| `reward_condition+0x04`     | i32                               | condition_param1          | |
| `reward_condition+0x08`     | i32                               | condition_param2          | |
| `reward_condition+0x0C`     | u32                               | reset_type                | |
| `reward_condition+0x10`     | i32                               | reset_value               | |
| `reward_condition+0x14`     | u32                               | base_reward_count         | |
| `reward_condition+0x18`     | Reward Entry[base_reward_count]   | base_rewards              | |
| `base_rewards+0x00`         | u32                               | select_reward_count       | |
| `base_rewards+0x04`         | Reward Entry[select_reward_count] | select_rewards            | |
| `select_rewards+0x00`       | u32                               | season_reward_count       | `0` on every row |
| `select_rewards+0x04`       | Reward Entry[season_reward_count] | season_rewards            | Empty on every row |
| `season_rewards+0x00`       | i64                               | reward_sell_price         | What a vendor pays for the rewards, see [Reward Group Value](quest_dbss.md#reward-group-value) |
| `season_rewards+0x08`       | u8                                | is_reward_overlapable     | |
| `season_rewards+0x09`       | u8                                | is_save_repository        | |
| `season_rewards+0x0A`       | i64                               | expected_price            | `1` on every row of client 1784 |
| `season_rewards+0x12`       | u32                               | optional_type             | |
| `season_rewards+0x16`       | u8                                | is_possible_all_receive   | |
| `season_rewards+0x17`       | u8                                | is_show_icon              | |
| `season_rewards+0x18`       | u32                               | unknown_season_rewards_10 | |

## Challenge Types

`challenge_type` names from `CppEnums.ChallengeType` of the client Lua
(`global_define_cpp_enum.luac`, client 3482); the 2016 `gc::ChallengeType`
has the first seven. Rows from client 3483.

| Value | Name                                   | Rows  |
| ----- | -------------------------------------- | ----- |
| `0`   | `eChallengeType_Benefit`               | 0     |
| `1`   | `eChallengeType_Event`                 | 125   |
| `2`   | `eChallengeType_ShortTerm`             | 81    |
| `3`   | `eChallengeType_LongTerm`              | 1,500 |
| `4`   | `eChallengeType_PcRoom`                | 0     |
| `5`   | `eChallengeType_EnchantPcRoomCount`    | 0     |
| `6`   | `eChallengeType_EnchantValuePackCount` | 0     |
| `7`   | `eChallengeType_PremiumPackage`        | 0     |
| `8`   | `eChallengeType_Coupon`                | 11    |
| `9`   | (`eChallengeType_Count` in the Lua)    | 62    |

The 11 type `8` rows are exactly the rows with a coupon reward. The 62 type
`9` rows are the Pearl spending challenges (`[이벤트] 5000펄 사용`,
completion type `10`); 33 of them are the grouped challenges of
[`pearlusedchallengegroup.bss`](../bss/pearlusedchallengegroup_bss.md).

## Completion Types

`complete_condition_type` names from the 2016 `gc::CompleteChallengeType`;
the parameter notes from the developer comment on the `CompleteConditionType`
column of the client 1784 challenge sheet. Values `8`, `10`, `16` and `17`
are not in the 2016 enum. Rows from client 3483.

| Value | Name                           | Rows | Parameters |
| ----- | ------------------------------ | ---- | ---------- |
| `0`   | `eCompleteType_PastMinute`     | 0    | `condition_param1` minutes after login, not accumulated |
| `1`   | `eCompleteType_Contact`        | 409  | None: done on login |
| `2`   | `eCompleteType_AchieveLevel`   | 413  | `condition_param1` level; `condition_param2` a class type on 230 rows, matching `checkClass(n);` in `reward_condition` on 197 |
| `3`   | `eCompleteType_FirstLogin`     | 40   | `condition_param1` first logins of a day |
| `4`   | `eCompleteType_AchieveLifeLevel` | 41 | `condition_param1` life skill type, `condition_param2` level |
| `5`   | `eCompleteType_PlayTime`       | 76   | Accumulated play time; the comment reads `condition_param1` `0` as family, `1` as character |
| `6`   | `eCompleteType_PcRoomPlayTime` | 0    | |
| `8`   |                                | 697  | `condition_param1` one less than the minutes in the title: `29`, `59`, `89`, `119` and `179` on 278 rows titled with a 30 to 180 minute reward (`60분 보상`); also `57`, `117`, `177` and more |
| `10`  |                                | 62   | `condition_param1` Pearls spent (`500` to `20,000`) |
| `16`  |                                | 21   | `condition_param1` wins in the Solare ranked match (`솔라레의 창 랭크 대전 1승 달성`) |
| `17`  |                                | 20   | `condition_param1` `340` and up, `condition_param2` `1` |

## Reset Types

`reset_type` names from the 2016 `gc::ChallengeResetType`; the comment on
the client 1784 `ResetType` column gives `reset_value` as days for `2` and
as minutes for `3`. Values `4` and `5` are not in the 2016 enum; all 62 of
them are completion type `10`. Rows from client 3483.

| Value | Name                              | Rows |
| ----- | --------------------------------- | ---- |
| `0`   | `eChallengeReset_None`            | 935  |
| `1`   | `eChallengeReset_Immediately`     | 0    |
| `2`   | `eChallengeReset_Day`             | 782  |
| `3`   | `eChallengeReset_CumulatedMinute` | 0    |
| `4`   |                                   | 20   |
| `5`   |                                   | 42   |

## Field Names

The 2016 `gc::ChallengeStaticStatus` holds, in this order, `_key` (u16),
`_challengeType`, `_title`, `_description` (wide strings), `_acceptConditions`
with `_acceptConditionsText`, `_completeType`, `_completeParam1`,
`_completeParam2`, `_resetType`, `_resetValue`, `_rewardGroup`
(`gc::QuestRewardGroup`: `_baseReward`, `_selectReward`, `_expectedPrice`),
`_isRewardOverlapable`, `_isSaveRepository` (bools) and `_expectedPrice`
(`__int64`). The `Challenge_Table` sheet of a private server's
`DataSheets.bexcel` on client 1784 has the columns `Key`, `Type`, `Title`,
`Desc`, `ProgressCondition`, `RewardCondition`, `CompleteConditionType`,
`ConditionParam1`, `ConditionParam2`, `ResetType`, `ResetValue`,
`BaseReward`, `SelectReward`, `isRewardOverlapable`, `isSaveRepository`,
`ExpectedPrice`, `optionalType`, `isShowIcon` and `SeasonAutoClose`, 1,114
rows. Matched by `Key`, empty cells (`<null>`) as empty strings or `0`, the
reward columns as their `item(id,level,count);` and `coupon(n);` calls:

| Field                   | Column                  | Same value (client 1784) | Same value (client 3483) |
| ----------------------- | ----------------------- | ------------------------ | ------------------------ |
| challenge_key           | `Key`                   | 1,091 of 1,091           | 1,041 of 1,041           |
| challenge_type          | `Type`                  | 1,091 of 1,091           | 1,041 of 1,041           |
| title_kr                | `Title`                 | 1,091 of 1,091           | 1,031 of 1,041           |
| description_kr          | `Desc`                  | 1,091 of 1,091           | 851 of 1,041             |
| progress_condition      | `ProgressCondition`     | 1,091 of 1,091           | 1,032 of 1,041           |
| reward_condition        | `RewardCondition`       | 1,085 of 1,091           | 1,035 of 1,041           |
| complete_condition_type | `CompleteConditionType` | 1,091 of 1,091           | 1,041 of 1,041           |
| condition_param1        | `ConditionParam1`       | 1,091 of 1,091           | 1,041 of 1,041           |
| condition_param2        | `ConditionParam2`       | 1,091 of 1,091           | 1,041 of 1,041           |
| reset_type              | `ResetType`             | 1,091 of 1,091           | 1,041 of 1,041           |
| reset_value             | `ResetValue`            | 1,091 of 1,091           | 1,041 of 1,041           |
| base_rewards            | `BaseReward`            | 1,090 of 1,091           | 708 of 1,041             |
| select_rewards          | `SelectReward`          | 1,091 of 1,091           | 1,031 of 1,041           |
| is_reward_overlapable   | `isRewardOverlapable`   | 1,091 of 1,091           | 1,041 of 1,041           |
| is_save_repository      | `isSaveRepository`      | 1,091 of 1,091           | 1,041 of 1,041           |
| expected_price          | `ExpectedPrice`         | 1,091 of 1,091           | (Layout 5 has no field)  |
| optional_type           | `optionalType`          | 1,091 of 1,091           | 1,039 of 1,041           |
| is_show_icon            | `isShowIcon`            | 1,091 of 1,091           | 1,041 of 1,041           |

- The six client 1784 `reward_condition` misses hold
  `getLevel()>14;getLevel()<60;` where the sheet cell is empty; the
  `base_rewards` miss lacks the sheet's `item(750022,0,5);`, the one sheet
  item that [`challengerewardlist.bss`](../bss/challengerewardlist_bss.md) does not
  list either. The client 3483 misses are later edits.
- `isSaveRepository` and `ExpectedPrice` are `1` on every sheet row and
  every row of client 1784, so those two fields take their names from the
  column order, which matches the 2016 member order.
- In the `datasheet_challenge.xlsm` source of that sheet the column reads
  `%ProgressCondition`, the prefix of a server-only column, and its cells
  hold `checkPeriod(...)` scripts; the compiled column keeps `0` or empty.
- `coupon(n)` is the call of all 9 coupon rewards in the sheet; its argument
  equals the u16 at `+0x2F` of each type `6` entry on client 1784 (9 of 9).
- `SeasonAutoClose` (the season-end clean-up of a challenge's records,
  per its comment) is not compiled into this file; 22 rows set it.
- The xlsm comment on `isShowIcon`: shows an alert of how much longer the
  player must stay logged in to complete the challenge.

## Notes

- Rewards with the same non-zero `optional_type` form one row on the
  Rewards tab: `panel_characterinfo_challenge_all_1.luac` groups the
  rewards by `getOptionalType()` and counts a group with
  `ToClient_GetChallengeRewardCountByOptionalType()`. On client 3483, 33 of
  the 1,197 distinct non-zero values are shared by more than one challenge
  (144 rows), up to 12 challenges each (`465`, `848`).
- LOC type 48 holds each title under `(challenge_key, 0, 12, 0)` and each
  description under `(challenge_key, 0, 12, 1)`. On client 3483, 1,772 of
  the 1,779 keys have their row (`15150` to `15156` have none); 255 LOC
  keys have no row here, 144 with `str_id3` `12` and the 111 keys `10000`
  to `10167` with `str_id3` `28`.
- The client Lua reads the challenges through `ToClient_GetProgressChallengeAt()`,
  `ToClient_GetCompletedChallengeAt()` and `ToClient_GetChallengeRewardInfoWrapper()`;
  no Lua function names the file.

## Receive All

In the game code of client 1784 the Lua method `isPossibleAllReceive()` of a
challenge reward returns this byte, which gives the field its name. No script
of that client calls it, and no sheet column holds it.

The byte is `1` only on challenges with no select rewards, at least one base
reward, and base rewards that are all items with `stackable` set in
[`itemenchant.dbss`](itemenchant_dbss.md):

| Client | `1`, rule holds | `0`, rule does not hold | `0`, rule holds | `1`, rule does not hold |
| ------ | --------------- | ----------------------- | --------------- | ----------------------- |
| 3537   | 1,271           | 496                     | 11              | 0                       |
| 1784   | 732             | 349                     | 10              | 0                       |

`reward_sell_price` equals the rule in
[Reward Group Value](quest_dbss.md#reward-group-value) on all 1,778 rows of
client 3537 and all 1,091 of client 1784.

## Open Questions

### Challenges That Break the Receive All Rule

Ten challenges store `0` although every reward is a stackable item: 2257 to
2262, 2310 and 3508 to 3510, on both clients 1784 and 3537. Client 3537 adds
3112. What sets them apart is open.

### `unknown_season_rewards_10`

The last u32 of the row is `0` on every row. In the game code of client 1784
the loader of the sheet never writes it.
