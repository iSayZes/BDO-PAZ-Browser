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
| 6      | 3561 and later | `challenge.dbss`       | 1,444,208 | 3,725 Reward Entry, 1,786 Row, 1,786 Record | 180       |
| 6      | 3561 and later | `challengeoffset.dbss` | 17,864    | 1,786 Offset Row                            | 10        |
| 5      | 2923 to 3537   | `challenge.dbss`       | 1,430,746 | 3,712 Reward Entry, 1,778 Row, 1,778 Record | 178       |
| 5      | 2923 to 3537   | `challengeoffset.dbss` | 17,784    | 1,778 Offset Row                            | 10        |
| 4      | 2583 to 2919   | `challenge.dbss`       | 1,309,380 | 3,417 Reward Entry, 1,648 Row, 1,648 Record | 182       |
| 4      | 2583 to 2919   | `challengeoffset.dbss` | 16,484    | 1,648 Offset Row                            | 10        |
| 3      | 2553 to 2575   | `challenge.dbss`       | 1,251,254 | 3,260 Reward Entry, 1,552 Row, 1,552 Record | 186       |
| 3      | 2553 to 2575   | `challengeoffset.dbss` | 15,524    | 1,552 Offset Row                            | 10        |
| 2      | 2259 to 2545   | `challenge.dbss`       | 1,243,094 | 3,225 Reward Entry, 1,534 Row, 1,534 Record | 188       |
| 2      | 2259 to 2545   | `challengeoffset.dbss` | 15,344    | 1,534 Offset Row                            | 10        |
| 1      | 1598 to 2250   | `challenge.dbss`       | 1,192,444 | 3,125 Reward Entry, 1,430 Row, 1,430 Record | 188       |
| 1      | 1598 to 2250   | `challengeoffset.dbss` | 14,304    | 1,430 Offset Row                            | 10        |

| Layout | File                   | Known                | Unknown         |
| ------ | ---------------------- | -------------------- | --------------- |
| 6      | `challenge.dbss`       | 1,429,308 B (99.0%)  | 14,900 B (1.0%) |
| 6      | `challengeoffset.dbss` | 17,864 B (100.0%)    | 0 B (0.0%)      |
| 5      | `challenge.dbss`       | 1,415,898 B (99.0%)  | 14,848 B (1.0%) |
| 5      | `challengeoffset.dbss` | 17,784 B (100.0%)    | 0 B (0.0%)      |
| 4      | `challenge.dbss`       | 1,295,712 B (99.0%)  | 13,668 B (1.0%) |
| 4      | `challengeoffset.dbss` | 16,484 B (100.0%)    | 0 B (0.0%)      |
| 3      | `challenge.dbss`       | 1,251,254 B (100.0%) | 0 B (0.0%)      |
| 3      | `challengeoffset.dbss` | 15,524 B (100.0%)    | 0 B (0.0%)      |
| 2      | `challenge.dbss`       | 1,243,094 B (100.0%) | 0 B (0.0%)      |
| 2      | `challengeoffset.dbss` | 15,344 B (100.0%)    | 0 B (0.0%)      |
| 1      | `challenge.dbss`       | 1,192,444 B (100.0%) | 0 B (0.0%)      |
| 1      | `challengeoffset.dbss` | 14,304 B (100.0%)    | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 6             | `bdb1aa52be0a`  |
| 3537   | Layout 5             | `bdb1aa52be0a`  |
| 3483   | Layout 5             | `bdb1aa52be0a`  |
| 3482   | Layout 5             | `bdb1aa52be0a`  |
| 3474   | Layout 5             | `bdb1aa52be0a`  |
| 3473   | Layout 5             | `bdb1aa52be0a`  |
| 3464   | Layout 5             | `bdb1aa52be0a`  |
| 3458   | Layout 5             | `bdb1aa52be0a`  |
| 3454   | Layout 5             | `bdb1aa52be0a`  |
| 3444   | Layout 5             | `bdb1aa52be0a`  |
| 3435   | Layout 5             | `bdb1aa52be0a`  |
| 3426   | Layout 5             | `bdb1aa52be0a`  |
| 3418   | Layout 5             | `bdb1aa52be0a`  |
| 3412   | Layout 5             | `bdb1aa52be0a`  |
| 3402   | Layout 5             | `bdb1aa52be0a`  |
| 3396   | Layout 5             | `bdb1aa52be0a`  |
| 3387   | Layout 5             | `bdb1aa52be0a`  |
| 3381   | Layout 5             | `bdb1aa52be0a`  |
| 3373   | Layout 5             | `bdb1aa52be0a`  |
| 3364   | Layout 5             | `bdb1aa52be0a`  |
| 3356   | Layout 5             | `bdb1aa52be0a`  |
| 3349   | Layout 5             | `bdb1aa52be0a`  |
| 3342   | Layout 5             | `bdb1aa52be0a`  |
| 3335   | Layout 5             | `bdb1aa52be0a`  |
| 3326   | Layout 5             | `bdb1aa52be0a`  |
| 3321   | Layout 5             | `bdb1aa52be0a`  |
| 3314   | Layout 5             | `bdb1aa52be0a`  |
| 3303   | Layout 5             | `bdb1aa52be0a`  |
| 3302   | Layout 5             | `bdb1aa52be0a`  |
| 3293   | Layout 5             | `bdb1aa52be0a`  |
| 3283   | Layout 5             | `bdb1aa52be0a`  |
| 3275   | Layout 5             | `bdb1aa52be0a`  |
| 3267   | Layout 5             | `bdb1aa52be0a`  |
| 3258   | Layout 5             | `bdb1aa52be0a`  |
| 3251   | Layout 5             | `bdb1aa52be0a`  |
| 3242   | Layout 5             | `bdb1aa52be0a`  |
| 3235   | Layout 5             | `bdb1aa52be0a`  |
| 3229   | Layout 5             | `bdb1aa52be0a`  |
| 3212   | Layout 5             | `bdb1aa52be0a`  |
| 3203   | Layout 5             | `bdb1aa52be0a`  |
| 3193   | Layout 5             | `bdb1aa52be0a`  |
| 3186   | Layout 5             | `bdb1aa52be0a`  |
| 3177   | Layout 5             | `bdb1aa52be0a`  |
| 3169   | Layout 5             | `bdb1aa52be0a`  |
| 3158   | Layout 5             | `bdb1aa52be0a`  |
| 3151   | Layout 5             | `bdb1aa52be0a`  |
| 3144   | Layout 5             | `bdb1aa52be0a`  |
| 3133   | Layout 5             | `bdb1aa52be0a`  |
| 3125   | Layout 5             | `bdb1aa52be0a`  |
| 3118   | Layout 5             | `bdb1aa52be0a`  |
| 3111   | Layout 5             | `bdb1aa52be0a`  |
| 3103   | Layout 5             | `bdb1aa52be0a`  |
| 3095   | Layout 5             | `bdb1aa52be0a`  |
| 3086   | Layout 5             | `bdb1aa52be0a`  |
| 3072   | Layout 5             | `bdb1aa52be0a`  |
| 3062   | Layout 5             | `bdb1aa52be0a`  |
| 3052   | Layout 5             | `bdb1aa52be0a`  |
| 3045   | Layout 5             | `bdb1aa52be0a`  |
| 3037   | Layout 5             | `bdb1aa52be0a`  |
| 3030   | Layout 5             | `bdb1aa52be0a`  |
| 3021   | Layout 5             | `bdb1aa52be0a`  |
| 3012   | Layout 5             | `bdb1aa52be0a`  |
| 3002   | Layout 5             | `bdb1aa52be0a`  |
| 2995   | Layout 5             | `bdb1aa52be0a`  |
| 2987   | Layout 5             | `bdb1aa52be0a`  |
| 2978   | Layout 5             | `bdb1aa52be0a`  |
| 2970   | Layout 5             | `bdb1aa52be0a`  |
| 2959   | Layout 5             | `bdb1aa52be0a`  |
| 2951   | Layout 5             | `bdb1aa52be0a`  |
| 2942   | Layout 5             | `bdb1aa52be0a`  |
| 2935   | Layout 5             | `bdb1aa52be0a`  |
| 2932   | Layout 5             | `bdb1aa52be0a`  |
| 2923   | Layout 5             | `bdb1aa52be0a`  |
| 2919   | Layout 4             | `bdb1aa52be0a`  |
| 2907   | Layout 4             | `bdb1aa52be0a`  |
| 2900   | Layout 4             | `bdb1aa52be0a`  |
| 2891   | Layout 4             | `bdb1aa52be0a`  |
| 2882   | Layout 4             | `bdb1aa52be0a`  |
| 2872   | Layout 4             | `bdb1aa52be0a`  |
| 2863   | Layout 4             | `bdb1aa52be0a`  |
| 2855   | Layout 4             | `bdb1aa52be0a`  |
| 2849   | Layout 4             | `bdb1aa52be0a`  |
| 2844   | Layout 4             | `bdb1aa52be0a`  |
| 2834   | Layout 4             | `bdb1aa52be0a`  |
| 2825   | Layout 4             | `bdb1aa52be0a`  |
| 2819   | Layout 4             | `bdb1aa52be0a`  |
| 2811   | Layout 4             | `bdb1aa52be0a`  |
| 2803   | Layout 4             | `bdb1aa52be0a`  |
| 2794   | Layout 4             | `bdb1aa52be0a`  |
| 2783   | Layout 4             | `bdb1aa52be0a`  |
| 2774   | Layout 4             | `bdb1aa52be0a`  |
| 2765   | Layout 4             | `bdb1aa52be0a`  |
| 2756   | Layout 4             | `bdb1aa52be0a`  |
| 2750   | Layout 4             | `bdb1aa52be0a`  |
| 2743   | Layout 4             | `bdb1aa52be0a`  |
| 2736   | Layout 4             | `bdb1aa52be0a`  |
| 2726   | Layout 4             | `bdb1aa52be0a`  |
| 2717   | Layout 4             | `bdb1aa52be0a`  |
| 2709   | Layout 4             | `bdb1aa52be0a`  |
| 2703   | Layout 4             | `bdb1aa52be0a`  |
| 2695   | Layout 4             | `bdb1aa52be0a`  |
| 2684   | Layout 4             | `bdb1aa52be0a`  |
| 2672   | Layout 4             | `bdb1aa52be0a`  |
| 2665   | Layout 4             | `bdb1aa52be0a`  |
| 2657   | Layout 4             | `bdb1aa52be0a`  |
| 2649   | Layout 4             | `bdb1aa52be0a`  |
| 2644   | Layout 4             | `bdb1aa52be0a`  |
| 2637   | Layout 4             | `bdb1aa52be0a`  |
| 2629   | Layout 4             | `bdb1aa52be0a`  |
| 2619   | Layout 4             | `bdb1aa52be0a`  |
| 2612   | Layout 4             | `bdb1aa52be0a`  |
| 2606   | Layout 4             | `bdb1aa52be0a`  |
| 2602   | Layout 4             | `bdb1aa52be0a`  |
| 2601   | Layout 4             | `bdb1aa52be0a`  |
| 2592   | Layout 4             | `bdb1aa52be0a`  |
| 2583   | Layout 4             | `bdb1aa52be0a`  |
| 2575   | Layout 3             | `bdb1aa52be0a`  |
| 2567   | Layout 3             | `bdb1aa52be0a`  |
| 2560   | Layout 3             | `bdb1aa52be0a`  |
| 2553   | Layout 3             | `bdb1aa52be0a`  |
| 2545   | Layout 2             | `bdb1aa52be0a`  |
| 2538   | Layout 2             | `bdb1aa52be0a`  |
| 2529   | Layout 2             | `bdb1aa52be0a`  |
| 2519   | Layout 2             | `bdb1aa52be0a`  |
| 2513   | Layout 2             | `bdb1aa52be0a`  |
| 2510   | Layout 2             | `bdb1aa52be0a`  |
| 2507   | Layout 2             | `bdb1aa52be0a`  |
| 2503   | Layout 2             | `bdb1aa52be0a`  |
| 2498   | Layout 2             | `bdb1aa52be0a`  |
| 2492   | Layout 2             | `bdb1aa52be0a`  |
| 2487   | Layout 2             | `bdb1aa52be0a`  |
| 2480   | Layout 2             | `bdb1aa52be0a`  |
| 2474   | Layout 2             | `bdb1aa52be0a`  |
| 2468   | Layout 2             | `bdb1aa52be0a`  |
| 2460   | Layout 2             | `bdb1aa52be0a`  |
| 2453   | Layout 2             | `bdb1aa52be0a`  |
| 2444   | Layout 2             | `bdb1aa52be0a`  |
| 2438   | Layout 2             | `bdb1aa52be0a`  |
| 2434   | Layout 2             | `bdb1aa52be0a`  |
| 2429   | Layout 2             | `bdb1aa52be0a`  |
| 2421   | Layout 2             | `bdb1aa52be0a`  |
| 2414   | Layout 2             | `bdb1aa52be0a`  |
| 2407   | Layout 2             | `bdb1aa52be0a`  |
| 2401   | Layout 2             | `bdb1aa52be0a`  |
| 2397   | Layout 2             | `bdb1aa52be0a`  |
| 2393   | Layout 2             | `bdb1aa52be0a`  |
| 2384   | Layout 2             | `bdb1aa52be0a`  |
| 2378   | Layout 2             | `bdb1aa52be0a`  |
| 2372   | Layout 2             | `bdb1aa52be0a`  |
| 2358   | Layout 2             | `bdb1aa52be0a`  |
| 2352   | Layout 2             | `bdb1aa52be0a`  |
| 2347   | Layout 2             | `bdb1aa52be0a`  |
| 2343   | Layout 2             | `bdb1aa52be0a`  |
| 2335   | Layout 2             | `bdb1aa52be0a`  |
| 2327   | Layout 2             | `bdb1aa52be0a`  |
| 2324   | Layout 2             | `bdb1aa52be0a`  |
| 2319   | Layout 2             | `bdb1aa52be0a`  |
| 2313   | Layout 2             | `bdb1aa52be0a`  |
| 2308   | Layout 2             | `bdb1aa52be0a`  |
| 2302   | Layout 2             | `bdb1aa52be0a`  |
| 2295   | Layout 2             | `bdb1aa52be0a`  |
| 2290   | Layout 2             | `bdb1aa52be0a`  |
| 2284   | Layout 2             | `bdb1aa52be0a`  |
| 2276   | Layout 2             | `bdb1aa52be0a`  |
| 2269   | Layout 2             | `bdb1aa52be0a`  |
| 2259   | Layout 2             | `bdb1aa52be0a`  |
| 2250   | Layout 1             | `bdb1aa52be0a`  |
| 2243   | Layout 1             | `bdb1aa52be0a`  |
| 2235   | Layout 1             | `bdb1aa52be0a`  |
| 2229   | Layout 1             | `bdb1aa52be0a`  |
| 2224   | Layout 1             | `bdb1aa52be0a`  |
| 2218   | Layout 1             | `bdb1aa52be0a`  |
| 2215   | Layout 1             | `bdb1aa52be0a`  |
| 2207   | Layout 1             | `bdb1aa52be0a`  |
| 2203   | Layout 1             | `bdb1aa52be0a`  |
| 2196   | Layout 1             | `bdb1aa52be0a`  |
| 2192   | Layout 1             | `bdb1aa52be0a`  |
| 2189   | Layout 1             | `bdb1aa52be0a`  |
| 2183   | Layout 1             | `bdb1aa52be0a`  |
| 2179   | Layout 1             | `bdb1aa52be0a`  |
| 2171   | Layout 1             | `bdb1aa52be0a`  |
| 2163   | Layout 1             | `bdb1aa52be0a`  |
| 2156   | Layout 1             | `bdb1aa52be0a`  |
| 2151   | Layout 1             | `bdb1aa52be0a`  |
| 2147   | Layout 1             | `bdb1aa52be0a`  |
| 2142   | Layout 1             | `bdb1aa52be0a`  |
| 2138   | Layout 1             | `bdb1aa52be0a`  |
| 2134   | Layout 1             | `bdb1aa52be0a`  |
| 2130   | Layout 1             | `bdb1aa52be0a`  |
| 2122   | Layout 1             | `bdb1aa52be0a`  |
| 2107   | Layout 1             | `bdb1aa52be0a`  |
| 2098   | Layout 1             | `bdb1aa52be0a`  |
| 2089   | Layout 1             | `bdb1aa52be0a`  |
| 2081   | Layout 1             | `bdb1aa52be0a`  |
| 2073   | Layout 1             | `bdb1aa52be0a`  |
| 2067   | Layout 1             | `bdb1aa52be0a`  |
| 2063   | Layout 1             | `bdb1aa52be0a`  |
| 2059   | Layout 1             | `bdb1aa52be0a`  |
| 2052   | Layout 1             | `bdb1aa52be0a`  |
| 2044   | Layout 1             | `bdb1aa52be0a`  |
| 2039   | Layout 1             | `bdb1aa52be0a`  |
| 2032   | Layout 1             | `bdb1aa52be0a`  |
| 2025   | Layout 1             | `bdb1aa52be0a`  |
| 2011   | Layout 1             | `bdb1aa52be0a`  |
| 2005   | Layout 1             | `bdb1aa52be0a`  |
| 2000   | Layout 1             | `bdb1aa52be0a`  |
| 1996   | Layout 1             | `bdb1aa52be0a`  |
| 1991   | Layout 1             | `bdb1aa52be0a`  |
| 1985   | Layout 1             | `bdb1aa52be0a`  |
| 1980   | Layout 1             | `bdb1aa52be0a`  |
| 1969   | Layout 1             | `bdb1aa52be0a`  |
| 1964   | Layout 1             | `bdb1aa52be0a`  |
| 1958   | Layout 1             | `bdb1aa52be0a`  |
| 1950   | Layout 1             | `bdb1aa52be0a`  |
| 1945   | Layout 1             | `bdb1aa52be0a`  |
| 1937   | Layout 1             | `bdb1aa52be0a`  |
| 1933   | Layout 1             | `bdb1aa52be0a`  |
| 1927   | Layout 1             | `bdb1aa52be0a`  |
| 1921   | Layout 1             | `bdb1aa52be0a`  |
| 1914   | Layout 1             | `bdb1aa52be0a`  |
| 1908   | Layout 1             | `bdb1aa52be0a`  |
| 1897   | Layout 1             | `bdb1aa52be0a`  |
| 1892   | Layout 1             | `bdb1aa52be0a`  |
| 1886   | Layout 1             | `bdb1aa52be0a`  |
| 1881   | Layout 1             | `bdb1aa52be0a`  |
| 1871   | Layout 1             | `bdb1aa52be0a`  |
| 1866   | Layout 1             | `bdb1aa52be0a`  |
| 1862   | Layout 1             | `bdb1aa52be0a`  |
| 1854   | Layout 1             | `bdb1aa52be0a`  |
| 1846   | Layout 1             | `bdb1aa52be0a`  |
| 1838   | Layout 1             | `bdb1aa52be0a`  |
| 1832   | Layout 1             | `bdb1aa52be0a`  |
| 1826   | Layout 1             | `bdb1aa52be0a`  |
| 1822   | Layout 1             | `bdb1aa52be0a`  |
| 1818   | Layout 1             | `bdb1aa52be0a`  |
| 1804   | Layout 1             | `bdb1aa52be0a`  |
| 1794   | Layout 1             | `bdb1aa52be0a`  |
| 1790   | Layout 1             | `bdb1aa52be0a`  |
| 1784   | Layout 1             | `bdb1aa52be0a`  |
| 1774   | Layout 1             | `bdb1aa52be0a`  |
| 1771   | Layout 1             | `bdb1aa52be0a`  |
| 1762   | Layout 1             | `bdb1aa52be0a`  |
| 1759   | Layout 1             | `bdb1aa52be0a`  |
| 1754   | Layout 1             | `bdb1aa52be0a`  |
| 1749   | Layout 1             | `bdb1aa52be0a`  |
| 1743   | Layout 1             | `bdb1aa52be0a`  |
| 1737   | Layout 1             | `bdb1aa52be0a`  |
| 1731   | Layout 1             | `bdb1aa52be0a`  |
| 1725   | Layout 1             | `bdb1aa52be0a`  |
| 1717   | Layout 1             | `bdb1aa52be0a`  |
| 1710   | Layout 1             | `bdb1aa52be0a`  |
| 1704   | Layout 1             | `bdb1aa52be0a`  |
| 1698   | Layout 1             | `bdb1aa52be0a`  |
| 1690   | Layout 1             | `bdb1aa52be0a`  |
| 1685   | Layout 1             | `bdb1aa52be0a`  |
| 1680   | Layout 1             | `bdb1aa52be0a`  |
| 1674   | Layout 1             | `bdb1aa52be0a`  |
| 1668   | Layout 1             | `bdb1aa52be0a`  |
| 1659   | Layout 1             | `bdb1aa52be0a`  |
| 1649   | Layout 1             | `bdb1aa52be0a`  |
| 1642   | Layout 1             | `bdb1aa52be0a`  |
| 1636   | Layout 1             | `bdb1aa52be0a`  |
| 1628   | Layout 1             | `bdb1aa52be0a`  |
| 1622   | Layout 1             | `bdb1aa52be0a`  |
| 1614   | Layout 1             | `bdb1aa52be0a`  |
| 1608   | Layout 1             | `bdb1aa52be0a`  |
| 1602   | Layout 1             | `bdb1aa52be0a`  |
| 1598   | Layout 1             | `bdb1aa52be0a`  |
| 1594   | No documented layout | `bdb1aa52be0a`  |
| 1590   | No documented layout | `bdb1aa52be0a`  |
| 1587   | No documented layout | `bdb1aa52be0a`  |
| 1584   | No documented layout | `bdb1aa52be0a`  |
| 1579   | No documented layout | `bdb1aa52be0a`  |
| 1572   | No documented layout | `bdb1aa52be0a`  |
| 1565   | No documented layout | `bdb1aa52be0a`  |
| 1559   | No documented layout | `bdb1aa52be0a`  |
| 1554   | No documented layout | `bdb1aa52be0a`  |
| 1547   | No documented layout | `bdb1aa52be0a`  |
| 1537   | No documented layout | `bdb1aa52be0a`  |
| 1529   | No documented layout | `bdb1aa52be0a`  |
| 1524   | No documented layout | `bdb1aa52be0a`  |
| 1519   | No documented layout | `bdb1aa52be0a`  |
| 1509   | No documented layout | `bdb1aa52be0a`  |
| 1506   | No documented layout | `bdb1aa52be0a`  |
| 1504   | No documented layout | `bdb1aa52be0a`  |
| 1500   | No documented layout | `bdb1aa52be0a`  |
| 1493   | No documented layout | `bdb1aa52be0a`  |
| 1489   | No documented layout | `bdb1aa52be0a`  |
| 1485   | No documented layout | `bdb1aa52be0a`  |
| 1481   | No documented layout | `bdb1aa52be0a`  |
| 1474   | No documented layout | `bdb1aa52be0a`  |
| 1466   | No documented layout | `bdb1aa52be0a`  |
| 1462   | No documented layout | `bdb1aa52be0a`  |
| 1459   | No documented layout | `bdb1aa52be0a`  |
| 1453   | No documented layout | `bdb1aa52be0a`  |
| 1450   | No documented layout | `bdb1aa52be0a`  |
| 1445   | No documented layout | `bdb1aa52be0a`  |
| 1439   | No documented layout | `bdb1aa52be0a`  |
| 1433   | No documented layout | `bdb1aa52be0a`  |
| 1430   | No documented layout | `bdb1aa52be0a`  |
| 1426   | No documented layout | `bdb1aa52be0a`  |
| 1421   | No documented layout | `bdb1aa52be0a`  |
| 1417   | No documented layout | `bdb1aa52be0a`  |
| 1416   | No documented layout | `bdb1aa52be0a`  |
| 1409   | No documented layout | `bdb1aa52be0a`  |
| 1405   | No documented layout | `bdb1aa52be0a`  |
| 1401   | No documented layout | `bdb1aa52be0a`  |
| 1396   | No documented layout | `bdb1aa52be0a`  |
| 1391   | No documented layout | `bdb1aa52be0a`  |
| 1390   | No documented layout | `bdb1aa52be0a`  |
| 1386   | No documented layout | `bdb1aa52be0a`  |
| 1381   | No documented layout | `bdb1aa52be0a`  |
| 1379   | No documented layout | `bdb1aa52be0a`  |
| 1372   | No documented layout | `bdb1aa52be0a`  |
| 1366   | No documented layout | `bdb1aa52be0a`  |
| 1364   | No documented layout | `bdb1aa52be0a`  |
| 1363   | No documented layout | `bdb1aa52be0a`  |
| 1360   | No documented layout | `bdb1aa52be0a`  |
| 1358   | No documented layout | `bdb1aa52be0a`  |
| 1355   | No documented layout | `bdb1aa52be0a`  |
| 1351   | No documented layout | `bdb1aa52be0a`  |
| 1348   | No documented layout | `bdb1aa52be0a`  |
| 1346   | No documented layout | `bdb1aa52be0a`  |
| 1341   | No documented layout | `bdb1aa52be0a`  |
| 1340   | No documented layout | `bdb1aa52be0a`  |
| 1338   | No documented layout | `bdb1aa52be0a`  |
| 1335   | No documented layout | `bdb1aa52be0a`  |
| 1333   | No documented layout | `bdb1aa52be0a`  |
| 1329   | No documented layout | `bdb1aa52be0a`  |
| 1327   | No documented layout | `bdb1aa52be0a`  |
| 1324   | No documented layout | `bdb1aa52be0a`  |
| 1321   | No documented layout | `bdb1aa52be0a`  |
| 1319   | No documented layout | `bdb1aa52be0a`  |
| 1318   | No documented layout | `bdb1aa52be0a`  |
| 1316   | No documented layout | `bdb1aa52be0a`  |
| 1313   | No documented layout | `bdb1aa52be0a`  |
| 1311   | No documented layout | `bdb1aa52be0a`  |
| 1309   | No documented layout | `bdb1aa52be0a`  |
| 1304   | No documented layout | `bdb1aa52be0a`  |
| 1292   | No documented layout | `bdb1aa52be0a`  |
| 1286   | No documented layout | `bdb1aa52be0a`  |
| 1280   | No documented layout | `bdb1aa52be0a`  |
| 1276   | No documented layout | `bdb1aa52be0a`  |
| 1267   | No documented layout | `bdb1aa52be0a`  |
| 1261   | No documented layout | `bdb1aa52be0a`  |
| 1256   | No documented layout | `bdb1aa52be0a`  |
| 1250   | No documented layout | `bdb1aa52be0a`  |
| 1246   | No documented layout | `bdb1aa52be0a`  |
| 1239   | No documented layout | `bdb1aa52be0a`  |
| 1230   | No documented layout | `bdb1aa52be0a`  |
| 1226   | No documented layout | `bdb1aa52be0a`  |
| 1220   | No file              | `bdb1aa52be0a`  |
| 1217   | No file              | `bdb1aa52be0a`  |
| 1211   | No file              | `bdb1aa52be0a`  |
| 1210   | No file              | `bdb1aa52be0a`  |
| 1208   | No file              | `bdb1aa52be0a`  |
| 1203   | No file              | `bdb1aa52be0a`  |
| 1197   | No file              | `bdb1aa52be0a`  |
| 1194   | No file              | `bdb1aa52be0a`  |
| 1192   | No file              | `bdb1aa52be0a`  |
| 1187   | No file              | `bdb1aa52be0a`  |
| 1183   | No file              | `bdb1aa52be0a`  |
| 1177   | No file              | `bdb1aa52be0a`  |
| 1173   | No file              | `bdb1aa52be0a`  |
| 1167   | No file              | `bdb1aa52be0a`  |
| 1164   | No file              | `bdb1aa52be0a`  |
| 1156   | No file              | `bdb1aa52be0a`  |
| 1149   | No file              | `bdb1aa52be0a`  |
| 1144   | No file              | `bdb1aa52be0a`  |
| 1137   | No file              | `bdb1aa52be0a`  |
| 1132   | No file              | `bdb1aa52be0a`  |
| 1127   | No file              | `bdb1aa52be0a`  |
| 1122   | No file              | `bdb1aa52be0a`  |
| 1118   | No file              | `bdb1aa52be0a`  |
| 1114   | No file              | `bdb1aa52be0a`  |
| 1109   | No file              | `bdb1aa52be0a`  |
| 1102   | No file              | `bdb1aa52be0a`  |
| 1096   | No file              | `bdb1aa52be0a`  |
| 1088   | No file              | `bdb1aa52be0a`  |
| 1081   | No file              | `bdb1aa52be0a`  |
| 1076   | No file              | `bdb1aa52be0a`  |
| 1069   | No file              | `bdb1aa52be0a`  |
| 1064   | No file              | `bdb1aa52be0a`  |
| 1058   | No file              | `bdb1aa52be0a`  |
| 1051   | No file              | `bdb1aa52be0a`  |
| 1044   | No file              | `bdb1aa52be0a`  |
| 1036   | No file              | `bdb1aa52be0a`  |
| 1026   | No file              | `bdb1aa52be0a`  |
| 1016   | No file              | `bdb1aa52be0a`  |
| 1009   | No file              | `bdb1aa52be0a`  |
| 1005   | No file              | `bdb1aa52be0a`  |
| 1000   | No file              | `bdb1aa52be0a`  |
| 998    | No file              | `bdb1aa52be0a`  |
| 990    | No file              | `bdb1aa52be0a`  |
| 979    | No file              | `bdb1aa52be0a`  |
| 972    | No file              | `bdb1aa52be0a`  |
| 963    | No file              | `bdb1aa52be0a`  |
| 955    | No file              | `bdb1aa52be0a`  |
| 946    | No file              | `bdb1aa52be0a`  |
| 938    | No file              | `bdb1aa52be0a`  |
| 927    | No file              | `bdb1aa52be0a`  |
| 911    | No file              | `bdb1aa52be0a`  |
| 904    | No file              | `bdb1aa52be0a`  |
| 899    | No file              | `bdb1aa52be0a`  |
| 894    | No file              | `bdb1aa52be0a`  |
| 885    | No file              | `bdb1aa52be0a`  |
| 879    | No file              | `bdb1aa52be0a`  |
| 872    | No file              | `bdb1aa52be0a`  |
| 864    | No file              | `bdb1aa52be0a`  |
| 855    | No file              | `bdb1aa52be0a`  |
| 853    | No file              | `bdb1aa52be0a`  |
| 845    | No file              | `bdb1aa52be0a`  |
| 837    | No file              | `bdb1aa52be0a`  |
| 829    | No file              | `bdb1aa52be0a`  |
| 822    | No file              | `bdb1aa52be0a`  |
| 814    | No file              | `bdb1aa52be0a`  |
| 805    | No file              | `bdb1aa52be0a`  |
| 794    | No file              | `bdb1aa52be0a`  |
| 787    | No file              | `bdb1aa52be0a`  |
| 780    | No file              | `bdb1aa52be0a`  |
| 771    | No file              | `bdb1aa52be0a`  |
| 760    | No file              | `bdb1aa52be0a`  |
| 748    | No file              | `bdb1aa52be0a`  |
| 741    | No file              | `bdb1aa52be0a`  |
| 736    | No file              | `bdb1aa52be0a`  |
| 731    | No file              | `bdb1aa52be0a`  |
| 723    | No file              | `bdb1aa52be0a`  |
| 711    | No file              | `bdb1aa52be0a`  |
| 707    | No file              | `bdb1aa52be0a`  |
| 697    | No file              | `bdb1aa52be0a`  |
| 689    | No file              | `bdb1aa52be0a`  |
| 683    | No file              | `bdb1aa52be0a`  |
| 678    | No file              | `bdb1aa52be0a`  |
| 670    | No file              | `bdb1aa52be0a`  |
| 661    | No file              | `bdb1aa52be0a`  |
| 656    | No file              | `bdb1aa52be0a`  |
| 652    | No file              | `bdb1aa52be0a`  |
| 643    | No file              | `bdb1aa52be0a`  |
| 637    | No file              | `bdb1aa52be0a`  |
| 630    | No file              | `bdb1aa52be0a`  |
| 627    | No file              | `bdb1aa52be0a`  |
| 621    | No file              | `bdb1aa52be0a`  |
| 617    | No file              | `bdb1aa52be0a`  |
| 615    | No file              | `bdb1aa52be0a`  |
| 606    | No file              | `bdb1aa52be0a`  |
| 599    | No file              | `bdb1aa52be0a`  |
| 592    | No file              | `bdb1aa52be0a`  |
| 586    | No file              | `bdb1aa52be0a`  |
| 577    | No file              | `bdb1aa52be0a`  |
| 569    | No file              | `bdb1aa52be0a`  |
| 561    | No file              | `bdb1aa52be0a`  |
| 554    | No file              | `bdb1aa52be0a`  |
| 542    | No file              | `bdb1aa52be0a`  |
| 532    | No file              | `bdb1aa52be0a`  |
| 531    | No file              | `bdb1aa52be0a`  |
| 526    | No file              | `bdb1aa52be0a`  |
| 521    | No file              | `bdb1aa52be0a`  |
| 517    | No file              | `bdb1aa52be0a`  |
| 510    | No file              | `bdb1aa52be0a`  |
| 508    | No file              | `bdb1aa52be0a`  |
| 504    | No file              | `bdb1aa52be0a`  |
| 497    | No file              | `bdb1aa52be0a`  |
| 491    | No file              | `bdb1aa52be0a`  |
| 485    | No file              | `bdb1aa52be0a`  |
| 478    | No file              | `bdb1aa52be0a`  |
| 472    | No file              | `bdb1aa52be0a`  |
| 466    | No file              | `bdb1aa52be0a`  |
| 457    | No file              | `bdb1aa52be0a`  |
| 452    | No file              | `bdb1aa52be0a`  |
| 449    | No file              | `bdb1aa52be0a`  |
| 435    | No file              | `bdb1aa52be0a`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                                                 |
| ---------------------- | -------- | ------------------------------------------------------------------------------------ |
| `challengeoffset.dbss` | Optional | `challenge_key -> (offset, size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`  | Optional | Challenge titles and descriptions (type 48) and the reward item names (type 0)       |

All multi-byte values are little-endian.

## Layout 6

Client 3561 widened the character key to a u32, so a Reward Entry is 180 bytes.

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
| `season_rewards+0x10`       | u32                               | text_no                   | The row of the texts (LOC type `48`) in the split language file `Head_LanguageData_*.dbss`, `0` for none. `0` on every row of every client, see Field Names. The row ends here |

### Reward Entry (180 bytes)

The entry of the [`quest.dbss` Reward Entry](quest_dbss.md#reward-entry-180-bytes),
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
| `+0x25` | u32       | intimacy_character   | `0` on every entry |
| `+0x29` | i32       | intimacy_value       | `0` on every entry |
| `+0x2D` | i32       | mental_card_key      | `0` on every entry |
| `+0x31` | u16       | coupon               | Coupon number of a type `6` reward (`5` to `109`), `0` on every item |
| `+0x33` | u8        | exp_grade            | `0` on every entry |
| `+0x34` | u32       | instance_contents_point | Points of a type `10` reward. `0` on every entry |
| `+0x38` | bytes[49] | character_stat       | Character stat of a type `11` reward: a u32 stat type (`16` = none) and the values, see [Reward Types](quest_dbss.md#reward-types). `16`, then zeros, on every entry |
| `+0x69` | bytes[53] | family_stat          | The `quest.dbss` [Family Stat Union](quest_dbss.md#family-stat-union-53-bytes); `family_stat_type` `16` (no stat) on every entry |
| `+0x9E` | i32       | unknown_9c           | `family_stat_point` or `bonus_money_rate` of the 188-byte entry, which one is open. `0` on every entry |
| `+0xA2` | u32       | max_fever_point      | `0` on every entry |
| `+0xA6` | u32       | add_fever_point      | `0` on every entry |
| `+0xAA` | u8        | has_add_fever_drop_rate | `1` when the third `feverpoint()` argument of a type `17` reward is above 0. `0` on every entry |
| `+0xAB` | u8        | season_no            | `0` on every entry |
| `+0xAC` | i64       | explore_exp          | `0` on every entry |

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

## Layout 5

A Reward Entry is 178 bytes, with a u16 `intimacy_character`.

### Reward Entry (178 bytes)

| Offset  | Type      | Field                | Notes |
| ------- | --------- | -------------------- | ----- |
| `+0x00` | u32       | reward_type | |
| `+0x04` | i64       | experience | |
| `+0x0C` | i32       | skill_experience | |
| `+0x10` | i32       | product_experience | |
| `+0x14` | u8        | life_experience_type | |
| `+0x15` | i32       | life_experience | |
| `+0x19` | u32       | item_key | |
| `+0x1D` | i64       | item_count | |
| `+0x25` | u16       | intimacy_character | |
| `+0x27` | i32       | intimacy_value | |
| `+0x2B` | i32       | mental_card_key | |
| `+0x2F` | u16       | coupon | |
| `+0x31` | u8        | exp_grade | |
| `+0x32` | u32       | instance_contents_point | |
| `+0x36` | bytes[49] | character_stat | |
| `+0x67` | bytes[53] | family_stat | |
| `+0x9C` | i32       | unknown_9c | |
| `+0xA0` | u32       | max_fever_point | |
| `+0xA4` | u32       | add_fever_point | |
| `+0xA8` | u8        | has_add_fever_drop_rate | |
| `+0xA9` | u8        | season_no | |
| `+0xAA` | i64       | explore_exp | |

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
| `season_rewards+0x18`       | u32                               | text_no                   |       |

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
- `text_no` is the row the client opens when it runs with split language files,
  checked in the game code of client 1784. No sheet column fills it.

## Open Questions

### Challenges That Break the Receive All Rule

Ten challenges store `0` although every reward is a stackable item: 2257 to
2262, 2310 and 3508 to 3510, on both clients 1784 and 3537. Client 3537 adds
3112. What sets them apart is open.
