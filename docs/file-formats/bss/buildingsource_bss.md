# `buildingsource.bss` Format

## Purpose

The guild building kits placed for Node and Conquest Wars: forts, command
posts, field HQs, Indomitable Flags and wooden fence gates. Each row names
the kit by its item key and holds its build time, its work animation, and
the items, percent and time a repair of the placed building takes. The
siege buildings placed around them (Barricades, Hwachas, Flame Towers)
upgrade through [`buildingupgrade.dbss`](../dbss/buildingupgrade_dbss.md).

On client 3474 the 78 rows fall into five repair groups; names are LOC type
0:

| Repair items          | `repair_time` | Rows | Kits                                                                                           |
| --------------------- | ------------- | ---- | ---------------------------------------------------------------------------------------------- |
| Polished Stone x1     | `40000`       | 39   | Square Forts, the regional Forts (Tier 1 to 5), Indomitable Flags, the `[Node]` forts          |
| Polished Stone x1     | `120000`      | 16   | Command Posts, Field HQs and Field Command Posts (Tier 1, Tier 2, Unlimited, `[Conquest]`)     |
| Usable Scantling x2   | `40000`       | 11   | Wooden Fence Gates and `[Guild] [Tier 1] Wooden Fence (Conquest War)` (`56071`)                |
| Polished Stone x1     | `60000`       | 9    | Strong Square and Sturdy Octagonal Forts, `[Conquest] Square Fort` (`56005`)                   |
| Polished Stone x1     | `3000000`     | 3    | `[Guild] Blue Battlefield Fort` (Tier 3 to 5, `761710` to `761712`)                            |

Every row on client 3474 has one repair item at `repair_percents` `10000`.
Seven keys (`56521` to `56525`, `56535`, `56537`) are `[장미 전쟁]` (War of
the Roses) kits with a Korean name only, and three (`59792`, `59793`,
`59795`) have no item in `itemenchant.dbss` and no LOC type 0 name. Client
1784 has 37 rows, all of them in client 3474. 22 take Impeccably Polished
Stone x1 at `7500` and Polished Stone x1 to x5 at `5000`, 5 (the command
posts and field HQs) Fine Black Stone Powder x1 at `7500` and Black Stone
Powder x5 at `5000`, and the other 10 one item at `5000`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `buildingsource.bss` | 5,406 | 78 Row  | 69        |
| 1      | 1602 to 3537   | `buildingsource.bss` | 5,250 | 78 Row  | 67        |

| Layout | File                 | Known            | Unknown    |
| ------ | -------------------- | ---------------- | ---------- |
| 2      | `buildingsource.bss` | 5,406 B (100.0%) | 0 B (0.0%) |
| 1      | `buildingsource.bss` | 5,250 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `4b5a168c7f6d`  |
| 3561   | Layout 2             | `4b5a168c7f6d`  |
| 3537   | Layout 1             | `4b5a168c7f6d`  |
| 3483   | Layout 1             | `4b5a168c7f6d`  |
| 3482   | Layout 1             | `4b5a168c7f6d`  |
| 3474   | Layout 1             | `4b5a168c7f6d`  |
| 3473   | Layout 1             | `4b5a168c7f6d`  |
| 3464   | Layout 1             | `4b5a168c7f6d`  |
| 3458   | Layout 1             | `4b5a168c7f6d`  |
| 3454   | Layout 1             | `4b5a168c7f6d`  |
| 3444   | Layout 1             | `4b5a168c7f6d`  |
| 3435   | Layout 1             | `4b5a168c7f6d`  |
| 3426   | Layout 1             | `4b5a168c7f6d`  |
| 3418   | Layout 1             | `4b5a168c7f6d`  |
| 3412   | Layout 1             | `4b5a168c7f6d`  |
| 3402   | Layout 1             | `4b5a168c7f6d`  |
| 3396   | Layout 1             | `4b5a168c7f6d`  |
| 3387   | Layout 1             | `4b5a168c7f6d`  |
| 3381   | Layout 1             | `4b5a168c7f6d`  |
| 3373   | Layout 1             | `4b5a168c7f6d`  |
| 3364   | Layout 1             | `4b5a168c7f6d`  |
| 3356   | Layout 1             | `4b5a168c7f6d`  |
| 3349   | Layout 1             | `4b5a168c7f6d`  |
| 3342   | Layout 1             | `4b5a168c7f6d`  |
| 3335   | Layout 1             | `4b5a168c7f6d`  |
| 3326   | Layout 1             | `4b5a168c7f6d`  |
| 3321   | Layout 1             | `4b5a168c7f6d`  |
| 3314   | Layout 1             | `4b5a168c7f6d`  |
| 3303   | Layout 1             | `4b5a168c7f6d`  |
| 3302   | Layout 1             | `4b5a168c7f6d`  |
| 3293   | Layout 1             | `4b5a168c7f6d`  |
| 3283   | Layout 1             | `4b5a168c7f6d`  |
| 3275   | Layout 1             | `4b5a168c7f6d`  |
| 3267   | Layout 1             | `4b5a168c7f6d`  |
| 3258   | Layout 1             | `4b5a168c7f6d`  |
| 3251   | Layout 1             | `4b5a168c7f6d`  |
| 3242   | Layout 1             | `4b5a168c7f6d`  |
| 3235   | Layout 1             | `4b5a168c7f6d`  |
| 3229   | Layout 1             | `4b5a168c7f6d`  |
| 3212   | Layout 1             | `4b5a168c7f6d`  |
| 3203   | Layout 1             | `4b5a168c7f6d`  |
| 3193   | Layout 1             | `4b5a168c7f6d`  |
| 3186   | Layout 1             | `4b5a168c7f6d`  |
| 3177   | Layout 1             | `4b5a168c7f6d`  |
| 3169   | Layout 1             | `4b5a168c7f6d`  |
| 3158   | Layout 1             | `4b5a168c7f6d`  |
| 3151   | Layout 1             | `4b5a168c7f6d`  |
| 3144   | Layout 1             | `4b5a168c7f6d`  |
| 3133   | Layout 1             | `4b5a168c7f6d`  |
| 3125   | Layout 1             | `4b5a168c7f6d`  |
| 3118   | Layout 1             | `4b5a168c7f6d`  |
| 3111   | Layout 1             | `4b5a168c7f6d`  |
| 3103   | Layout 1             | `4b5a168c7f6d`  |
| 3095   | Layout 1             | `4b5a168c7f6d`  |
| 3086   | Layout 1             | `4b5a168c7f6d`  |
| 3072   | Layout 1             | `4b5a168c7f6d`  |
| 3062   | Layout 1             | `4b5a168c7f6d`  |
| 3052   | Layout 1             | `4b5a168c7f6d`  |
| 3045   | Layout 1             | `4b5a168c7f6d`  |
| 3037   | Layout 1             | `4b5a168c7f6d`  |
| 3030   | Layout 1             | `4b5a168c7f6d`  |
| 3021   | Layout 1             | `4b5a168c7f6d`  |
| 3012   | Layout 1             | `4b5a168c7f6d`  |
| 3002   | Layout 1             | `4b5a168c7f6d`  |
| 2995   | Layout 1             | `4b5a168c7f6d`  |
| 2987   | Layout 1             | `4b5a168c7f6d`  |
| 2978   | Layout 1             | `4b5a168c7f6d`  |
| 2970   | Layout 1             | `4b5a168c7f6d`  |
| 2959   | Layout 1             | `4b5a168c7f6d`  |
| 2951   | Layout 1             | `4b5a168c7f6d`  |
| 2942   | Layout 1             | `4b5a168c7f6d`  |
| 2935   | Layout 1             | `4b5a168c7f6d`  |
| 2932   | Layout 1             | `4b5a168c7f6d`  |
| 2923   | Layout 1             | `4b5a168c7f6d`  |
| 2919   | Layout 1             | `4b5a168c7f6d`  |
| 2907   | Layout 1             | `4b5a168c7f6d`  |
| 2900   | Layout 1             | `4b5a168c7f6d`  |
| 2891   | Layout 1             | `4b5a168c7f6d`  |
| 2882   | Layout 1             | `4b5a168c7f6d`  |
| 2872   | Layout 1             | `4b5a168c7f6d`  |
| 2863   | Layout 1             | `4b5a168c7f6d`  |
| 2855   | Layout 1             | `4b5a168c7f6d`  |
| 2849   | Layout 1             | `4b5a168c7f6d`  |
| 2844   | Layout 1             | `4b5a168c7f6d`  |
| 2834   | Layout 1             | `4b5a168c7f6d`  |
| 2825   | Layout 1             | `4b5a168c7f6d`  |
| 2819   | Layout 1             | `4b5a168c7f6d`  |
| 2811   | Layout 1             | `4b5a168c7f6d`  |
| 2803   | Layout 1             | `4b5a168c7f6d`  |
| 2794   | Layout 1             | `4b5a168c7f6d`  |
| 2783   | Layout 1             | `4b5a168c7f6d`  |
| 2774   | Layout 1             | `4b5a168c7f6d`  |
| 2765   | Layout 1             | `4b5a168c7f6d`  |
| 2756   | Layout 1             | `4b5a168c7f6d`  |
| 2750   | Layout 1             | `4b5a168c7f6d`  |
| 2743   | Layout 1             | `4b5a168c7f6d`  |
| 2736   | Layout 1             | `4b5a168c7f6d`  |
| 2726   | Layout 1             | `4b5a168c7f6d`  |
| 2717   | Layout 1             | `4b5a168c7f6d`  |
| 2709   | Layout 1             | `4b5a168c7f6d`  |
| 2703   | Layout 1             | `4b5a168c7f6d`  |
| 2695   | Layout 1             | `4b5a168c7f6d`  |
| 2684   | Layout 1             | `4b5a168c7f6d`  |
| 2672   | Layout 1             | `4b5a168c7f6d`  |
| 2665   | Layout 1             | `4b5a168c7f6d`  |
| 2657   | Layout 1             | `4b5a168c7f6d`  |
| 2649   | Layout 1             | `4b5a168c7f6d`  |
| 2644   | Layout 1             | `4b5a168c7f6d`  |
| 2637   | Layout 1             | `4b5a168c7f6d`  |
| 2629   | Layout 1             | `4b5a168c7f6d`  |
| 2619   | Layout 1             | `4b5a168c7f6d`  |
| 2612   | Layout 1             | `4b5a168c7f6d`  |
| 2606   | Layout 1             | `4b5a168c7f6d`  |
| 2602   | Layout 1             | `4b5a168c7f6d`  |
| 2601   | Layout 1             | `4b5a168c7f6d`  |
| 2592   | Layout 1             | `4b5a168c7f6d`  |
| 2583   | Layout 1             | `4b5a168c7f6d`  |
| 2575   | Layout 1             | `4b5a168c7f6d`  |
| 2567   | Layout 1             | `4b5a168c7f6d`  |
| 2560   | Layout 1             | `4b5a168c7f6d`  |
| 2553   | Layout 1             | `4b5a168c7f6d`  |
| 2545   | Layout 1             | `4b5a168c7f6d`  |
| 2538   | Layout 1             | `4b5a168c7f6d`  |
| 2529   | Layout 1             | `4b5a168c7f6d`  |
| 2519   | Layout 1             | `4b5a168c7f6d`  |
| 2513   | Layout 1             | `4b5a168c7f6d`  |
| 2510   | Layout 1             | `4b5a168c7f6d`  |
| 2507   | Layout 1             | `4b5a168c7f6d`  |
| 2503   | Layout 1             | `4b5a168c7f6d`  |
| 2498   | Layout 1             | `4b5a168c7f6d`  |
| 2492   | Layout 1             | `4b5a168c7f6d`  |
| 2487   | Layout 1             | `4b5a168c7f6d`  |
| 2480   | Layout 1             | `4b5a168c7f6d`  |
| 2474   | Layout 1             | `4b5a168c7f6d`  |
| 2468   | Layout 1             | `4b5a168c7f6d`  |
| 2460   | Layout 1             | `4b5a168c7f6d`  |
| 2453   | Layout 1             | `4b5a168c7f6d`  |
| 2444   | Layout 1             | `4b5a168c7f6d`  |
| 2438   | Layout 1             | `4b5a168c7f6d`  |
| 2434   | Layout 1             | `4b5a168c7f6d`  |
| 2429   | Layout 1             | `4b5a168c7f6d`  |
| 2421   | Layout 1             | `4b5a168c7f6d`  |
| 2414   | Layout 1             | `4b5a168c7f6d`  |
| 2407   | Layout 1             | `4b5a168c7f6d`  |
| 2401   | Layout 1             | `4b5a168c7f6d`  |
| 2397   | Layout 1             | `4b5a168c7f6d`  |
| 2393   | Layout 1             | `4b5a168c7f6d`  |
| 2384   | Layout 1             | `4b5a168c7f6d`  |
| 2378   | Layout 1             | `4b5a168c7f6d`  |
| 2372   | Layout 1             | `4b5a168c7f6d`  |
| 2358   | Layout 1             | `4b5a168c7f6d`  |
| 2352   | Layout 1             | `4b5a168c7f6d`  |
| 2347   | Layout 1             | `4b5a168c7f6d`  |
| 2343   | Layout 1             | `4b5a168c7f6d`  |
| 2335   | Layout 1             | `4b5a168c7f6d`  |
| 2327   | Layout 1             | `4b5a168c7f6d`  |
| 2324   | Layout 1             | `4b5a168c7f6d`  |
| 2319   | Layout 1             | `4b5a168c7f6d`  |
| 2313   | Layout 1             | `4b5a168c7f6d`  |
| 2308   | Layout 1             | `4b5a168c7f6d`  |
| 2302   | Layout 1             | `4b5a168c7f6d`  |
| 2295   | Layout 1             | `4b5a168c7f6d`  |
| 2290   | Layout 1             | `4b5a168c7f6d`  |
| 2284   | Layout 1             | `4b5a168c7f6d`  |
| 2276   | Layout 1             | `4b5a168c7f6d`  |
| 2269   | Layout 1             | `4b5a168c7f6d`  |
| 2259   | Layout 1             | `4b5a168c7f6d`  |
| 2250   | Layout 1             | `4b5a168c7f6d`  |
| 2243   | Layout 1             | `4b5a168c7f6d`  |
| 2235   | Layout 1             | `4b5a168c7f6d`  |
| 2229   | Layout 1             | `4b5a168c7f6d`  |
| 2224   | Layout 1             | `4b5a168c7f6d`  |
| 2218   | Layout 1             | `4b5a168c7f6d`  |
| 2215   | Layout 1             | `4b5a168c7f6d`  |
| 2207   | Layout 1             | `4b5a168c7f6d`  |
| 2203   | Layout 1             | `4b5a168c7f6d`  |
| 2196   | Layout 1             | `4b5a168c7f6d`  |
| 2192   | Layout 1             | `4b5a168c7f6d`  |
| 2189   | Layout 1             | `4b5a168c7f6d`  |
| 2183   | Layout 1             | `4b5a168c7f6d`  |
| 2179   | Layout 1             | `4b5a168c7f6d`  |
| 2171   | Layout 1             | `4b5a168c7f6d`  |
| 2163   | Layout 1             | `4b5a168c7f6d`  |
| 2156   | Layout 1             | `4b5a168c7f6d`  |
| 2151   | Layout 1             | `4b5a168c7f6d`  |
| 2147   | Layout 1             | `4b5a168c7f6d`  |
| 2142   | Layout 1             | `4b5a168c7f6d`  |
| 2138   | Layout 1             | `4b5a168c7f6d`  |
| 2134   | Layout 1             | `4b5a168c7f6d`  |
| 2130   | Layout 1             | `4b5a168c7f6d`  |
| 2122   | Layout 1             | `4b5a168c7f6d`  |
| 2107   | Layout 1             | `4b5a168c7f6d`  |
| 2098   | Layout 1             | `4b5a168c7f6d`  |
| 2089   | Layout 1             | `4b5a168c7f6d`  |
| 2081   | Layout 1             | `4b5a168c7f6d`  |
| 2073   | Layout 1             | `4b5a168c7f6d`  |
| 2067   | Layout 1             | `4b5a168c7f6d`  |
| 2063   | Layout 1             | `4b5a168c7f6d`  |
| 2059   | Layout 1             | `4b5a168c7f6d`  |
| 2052   | Layout 1             | `4b5a168c7f6d`  |
| 2044   | Layout 1             | `4b5a168c7f6d`  |
| 2039   | Layout 1             | `4b5a168c7f6d`  |
| 2032   | Layout 1             | `4b5a168c7f6d`  |
| 2025   | Layout 1             | `4b5a168c7f6d`  |
| 2011   | Layout 1             | `4b5a168c7f6d`  |
| 2005   | Layout 1             | `4b5a168c7f6d`  |
| 2000   | Layout 1             | `4b5a168c7f6d`  |
| 1996   | Layout 1             | `4b5a168c7f6d`  |
| 1991   | Layout 1             | `4b5a168c7f6d`  |
| 1985   | Layout 1             | `4b5a168c7f6d`  |
| 1980   | Layout 1             | `4b5a168c7f6d`  |
| 1969   | Layout 1             | `4b5a168c7f6d`  |
| 1964   | Layout 1             | `4b5a168c7f6d`  |
| 1958   | Layout 1             | `4b5a168c7f6d`  |
| 1950   | Layout 1             | `4b5a168c7f6d`  |
| 1945   | Layout 1             | `4b5a168c7f6d`  |
| 1937   | Layout 1             | `4b5a168c7f6d`  |
| 1933   | Layout 1             | `4b5a168c7f6d`  |
| 1927   | Layout 1             | `4b5a168c7f6d`  |
| 1921   | Layout 1             | `4b5a168c7f6d`  |
| 1914   | Layout 1             | `4b5a168c7f6d`  |
| 1908   | Layout 1             | `4b5a168c7f6d`  |
| 1897   | Layout 1             | `4b5a168c7f6d`  |
| 1892   | Layout 1             | `4b5a168c7f6d`  |
| 1886   | Layout 1             | `4b5a168c7f6d`  |
| 1881   | Layout 1             | `4b5a168c7f6d`  |
| 1871   | Layout 1             | `4b5a168c7f6d`  |
| 1866   | Layout 1             | `4b5a168c7f6d`  |
| 1862   | Layout 1             | `4b5a168c7f6d`  |
| 1854   | Layout 1             | `4b5a168c7f6d`  |
| 1846   | Layout 1             | `4b5a168c7f6d`  |
| 1838   | Layout 1             | `4b5a168c7f6d`  |
| 1832   | Layout 1             | `4b5a168c7f6d`  |
| 1826   | Layout 1             | `4b5a168c7f6d`  |
| 1822   | Layout 1             | `4b5a168c7f6d`  |
| 1818   | Layout 1             | `4b5a168c7f6d`  |
| 1804   | Layout 1             | `4b5a168c7f6d`  |
| 1794   | Layout 1             | `4b5a168c7f6d`  |
| 1790   | Layout 1             | `4b5a168c7f6d`  |
| 1784   | Layout 1             | `4b5a168c7f6d`  |
| 1774   | Layout 1             | `4b5a168c7f6d`  |
| 1771   | Layout 1             | `4b5a168c7f6d`  |
| 1762   | Layout 1             | `4b5a168c7f6d`  |
| 1759   | Layout 1             | `4b5a168c7f6d`  |
| 1754   | Layout 1             | `4b5a168c7f6d`  |
| 1749   | Layout 1             | `4b5a168c7f6d`  |
| 1743   | Layout 1             | `4b5a168c7f6d`  |
| 1737   | Layout 1             | `4b5a168c7f6d`  |
| 1731   | Layout 1             | `4b5a168c7f6d`  |
| 1725   | Layout 1             | `4b5a168c7f6d`  |
| 1717   | Layout 1             | `4b5a168c7f6d`  |
| 1710   | Layout 1             | `4b5a168c7f6d`  |
| 1704   | Layout 1             | `4b5a168c7f6d`  |
| 1698   | Layout 1             | `4b5a168c7f6d`  |
| 1690   | Layout 1             | `4b5a168c7f6d`  |
| 1685   | Layout 1             | `4b5a168c7f6d`  |
| 1680   | Layout 1             | `4b5a168c7f6d`  |
| 1674   | Layout 1             | `4b5a168c7f6d`  |
| 1668   | Layout 1             | `4b5a168c7f6d`  |
| 1659   | Layout 1             | `4b5a168c7f6d`  |
| 1649   | Layout 1             | `4b5a168c7f6d`  |
| 1642   | Layout 1             | `4b5a168c7f6d`  |
| 1636   | Layout 1             | `4b5a168c7f6d`  |
| 1628   | Layout 1             | `4b5a168c7f6d`  |
| 1622   | Layout 1             | `4b5a168c7f6d`  |
| 1614   | Layout 1             | `4b5a168c7f6d`  |
| 1608   | Layout 1             | `4b5a168c7f6d`  |
| 1602   | Layout 1             | `4b5a168c7f6d`  |
| 1598   | No documented layout | `4b5a168c7f6d`  |
| 1594   | No documented layout | `4b5a168c7f6d`  |
| 1590   | No documented layout | `4b5a168c7f6d`  |
| 1587   | No documented layout | `4b5a168c7f6d`  |
| 1584   | No documented layout | `4b5a168c7f6d`  |
| 1579   | No documented layout | `4b5a168c7f6d`  |
| 1572   | No documented layout | `4b5a168c7f6d`  |
| 1565   | No documented layout | `4b5a168c7f6d`  |
| 1559   | No documented layout | `4b5a168c7f6d`  |
| 1554   | No documented layout | `4b5a168c7f6d`  |
| 1547   | No documented layout | `4b5a168c7f6d`  |
| 1537   | No documented layout | `4b5a168c7f6d`  |
| 1529   | No documented layout | `4b5a168c7f6d`  |
| 1524   | No documented layout | `4b5a168c7f6d`  |
| 1519   | No documented layout | `4b5a168c7f6d`  |
| 1509   | No documented layout | `4b5a168c7f6d`  |
| 1506   | No documented layout | `4b5a168c7f6d`  |
| 1504   | No documented layout | `4b5a168c7f6d`  |
| 1500   | No documented layout | `4b5a168c7f6d`  |
| 1493   | No documented layout | `4b5a168c7f6d`  |
| 1489   | No documented layout | `4b5a168c7f6d`  |
| 1485   | No documented layout | `4b5a168c7f6d`  |
| 1481   | No documented layout | `4b5a168c7f6d`  |
| 1474   | No documented layout | `4b5a168c7f6d`  |
| 1466   | No documented layout | `4b5a168c7f6d`  |
| 1462   | No documented layout | `4b5a168c7f6d`  |
| 1459   | No documented layout | `4b5a168c7f6d`  |
| 1453   | No documented layout | `4b5a168c7f6d`  |
| 1450   | No documented layout | `4b5a168c7f6d`  |
| 1445   | No documented layout | `4b5a168c7f6d`  |
| 1439   | No documented layout | `4b5a168c7f6d`  |
| 1433   | No documented layout | `4b5a168c7f6d`  |
| 1430   | No documented layout | `4b5a168c7f6d`  |
| 1426   | No documented layout | `4b5a168c7f6d`  |
| 1421   | No documented layout | `4b5a168c7f6d`  |
| 1417   | No documented layout | `4b5a168c7f6d`  |
| 1416   | No documented layout | `4b5a168c7f6d`  |
| 1409   | No documented layout | `4b5a168c7f6d`  |
| 1405   | No documented layout | `4b5a168c7f6d`  |
| 1401   | No documented layout | `4b5a168c7f6d`  |
| 1396   | No documented layout | `4b5a168c7f6d`  |
| 1391   | No documented layout | `4b5a168c7f6d`  |
| 1390   | No documented layout | `4b5a168c7f6d`  |
| 1386   | No documented layout | `4b5a168c7f6d`  |
| 1381   | No documented layout | `4b5a168c7f6d`  |
| 1379   | No documented layout | `4b5a168c7f6d`  |
| 1372   | No documented layout | `4b5a168c7f6d`  |
| 1366   | No documented layout | `4b5a168c7f6d`  |
| 1364   | No documented layout | `4b5a168c7f6d`  |
| 1363   | No documented layout | `4b5a168c7f6d`  |
| 1360   | No documented layout | `4b5a168c7f6d`  |
| 1358   | No documented layout | `4b5a168c7f6d`  |
| 1355   | No documented layout | `4b5a168c7f6d`  |
| 1351   | No documented layout | `4b5a168c7f6d`  |
| 1348   | No documented layout | `4b5a168c7f6d`  |
| 1346   | No documented layout | `4b5a168c7f6d`  |
| 1341   | No documented layout | `4b5a168c7f6d`  |
| 1340   | No documented layout | `4b5a168c7f6d`  |
| 1338   | No documented layout | `4b5a168c7f6d`  |
| 1335   | No documented layout | `4b5a168c7f6d`  |
| 1333   | No documented layout | `4b5a168c7f6d`  |
| 1329   | No documented layout | `4b5a168c7f6d`  |
| 1327   | No documented layout | `4b5a168c7f6d`  |
| 1324   | No documented layout | `4b5a168c7f6d`  |
| 1321   | No documented layout | `4b5a168c7f6d`  |
| 1319   | No documented layout | `4b5a168c7f6d`  |
| 1318   | No documented layout | `4b5a168c7f6d`  |
| 1316   | No documented layout | `4b5a168c7f6d`  |
| 1313   | No documented layout | `4b5a168c7f6d`  |
| 1311   | No documented layout | `4b5a168c7f6d`  |
| 1309   | No documented layout | `4b5a168c7f6d`  |
| 1304   | No documented layout | `4b5a168c7f6d`  |
| 1292   | No documented layout | `4b5a168c7f6d`  |
| 1286   | No documented layout | `4b5a168c7f6d`  |
| 1280   | No documented layout | `4b5a168c7f6d`  |
| 1276   | No documented layout | `4b5a168c7f6d`  |
| 1267   | No documented layout | `4b5a168c7f6d`  |
| 1261   | No documented layout | `4b5a168c7f6d`  |
| 1256   | No documented layout | `4b5a168c7f6d`  |
| 1250   | No documented layout | `4b5a168c7f6d`  |
| 1246   | No documented layout | `4b5a168c7f6d`  |
| 1239   | No documented layout | `4b5a168c7f6d`  |
| 1230   | No documented layout | `4b5a168c7f6d`  |
| 1226   | No documented layout | `4b5a168c7f6d`  |
| 1220   | No documented layout | `4b5a168c7f6d`  |
| 1217   | No documented layout | `4b5a168c7f6d`  |
| 1211   | No documented layout | `4b5a168c7f6d`  |
| 1210   | No documented layout | `4b5a168c7f6d`  |
| 1208   | No documented layout | `4b5a168c7f6d`  |
| 1203   | No documented layout | `4b5a168c7f6d`  |
| 1197   | No documented layout | `4b5a168c7f6d`  |
| 1194   | No documented layout | `4b5a168c7f6d`  |
| 1192   | No documented layout | `4b5a168c7f6d`  |
| 1187   | No documented layout | `4b5a168c7f6d`  |
| 1183   | No documented layout | `4b5a168c7f6d`  |
| 1177   | No documented layout | `4b5a168c7f6d`  |
| 1173   | No documented layout | `4b5a168c7f6d`  |
| 1167   | No documented layout | `4b5a168c7f6d`  |
| 1164   | No documented layout | `4b5a168c7f6d`  |
| 1156   | No documented layout | `4b5a168c7f6d`  |
| 1149   | No documented layout | `4b5a168c7f6d`  |
| 1144   | No documented layout | `4b5a168c7f6d`  |
| 1137   | No documented layout | `4b5a168c7f6d`  |
| 1132   | No documented layout | `4b5a168c7f6d`  |
| 1127   | No documented layout | `4b5a168c7f6d`  |
| 1122   | No documented layout | `4b5a168c7f6d`  |
| 1118   | No documented layout | `4b5a168c7f6d`  |
| 1114   | No documented layout | `4b5a168c7f6d`  |
| 1109   | No documented layout | `4b5a168c7f6d`  |
| 1102   | No documented layout | `4b5a168c7f6d`  |
| 1096   | No documented layout | `4b5a168c7f6d`  |
| 1088   | No documented layout | `4b5a168c7f6d`  |
| 1081   | No documented layout | `4b5a168c7f6d`  |
| 1076   | No documented layout | `4b5a168c7f6d`  |
| 1069   | No documented layout | `4b5a168c7f6d`  |
| 1064   | No documented layout | `4b5a168c7f6d`  |
| 1058   | No documented layout | `4b5a168c7f6d`  |
| 1051   | No documented layout | `4b5a168c7f6d`  |
| 1044   | No documented layout | `4b5a168c7f6d`  |
| 1036   | No documented layout | `4b5a168c7f6d`  |
| 1026   | No documented layout | `4b5a168c7f6d`  |
| 1016   | No documented layout | `4b5a168c7f6d`  |
| 1009   | No documented layout | `4b5a168c7f6d`  |
| 1005   | No documented layout | `4b5a168c7f6d`  |
| 1000   | No documented layout | `4b5a168c7f6d`  |
| 998    | No documented layout | `4b5a168c7f6d`  |
| 990    | No documented layout | `4b5a168c7f6d`  |
| 979    | No documented layout | `4b5a168c7f6d`  |
| 972    | No documented layout | `4b5a168c7f6d`  |
| 963    | No documented layout | `4b5a168c7f6d`  |
| 955    | No documented layout | `4b5a168c7f6d`  |
| 946    | No documented layout | `4b5a168c7f6d`  |
| 938    | No documented layout | `4b5a168c7f6d`  |
| 927    | No documented layout | `4b5a168c7f6d`  |
| 911    | No documented layout | `4b5a168c7f6d`  |
| 904    | No documented layout | `4b5a168c7f6d`  |
| 899    | No documented layout | `4b5a168c7f6d`  |
| 894    | No documented layout | `4b5a168c7f6d`  |
| 885    | No documented layout | `4b5a168c7f6d`  |
| 879    | No documented layout | `4b5a168c7f6d`  |
| 872    | No documented layout | `4b5a168c7f6d`  |
| 864    | No documented layout | `4b5a168c7f6d`  |
| 855    | No documented layout | `4b5a168c7f6d`  |
| 853    | No documented layout | `4b5a168c7f6d`  |
| 845    | No documented layout | `4b5a168c7f6d`  |
| 837    | No documented layout | `4b5a168c7f6d`  |
| 829    | No documented layout | `4b5a168c7f6d`  |
| 822    | No documented layout | `4b5a168c7f6d`  |
| 814    | No documented layout | `4b5a168c7f6d`  |
| 805    | No documented layout | `4b5a168c7f6d`  |
| 794    | No documented layout | `4b5a168c7f6d`  |
| 787    | No documented layout | `4b5a168c7f6d`  |
| 780    | No documented layout | `4b5a168c7f6d`  |
| 771    | No documented layout | `4b5a168c7f6d`  |
| 760    | No documented layout | `4b5a168c7f6d`  |
| 748    | No documented layout | `4b5a168c7f6d`  |
| 741    | No documented layout | `4b5a168c7f6d`  |
| 736    | No documented layout | `4b5a168c7f6d`  |
| 731    | No documented layout | `4b5a168c7f6d`  |
| 723    | No documented layout | `4b5a168c7f6d`  |
| 711    | No documented layout | `4b5a168c7f6d`  |
| 707    | No documented layout | `4b5a168c7f6d`  |
| 697    | No documented layout | `4b5a168c7f6d`  |
| 689    | No documented layout | `4b5a168c7f6d`  |
| 683    | No documented layout | `4b5a168c7f6d`  |
| 678    | No documented layout | `4b5a168c7f6d`  |
| 670    | No documented layout | `4b5a168c7f6d`  |
| 661    | No documented layout | `4b5a168c7f6d`  |
| 656    | No documented layout | `4b5a168c7f6d`  |
| 652    | No documented layout | `4b5a168c7f6d`  |
| 643    | No documented layout | `4b5a168c7f6d`  |
| 637    | No documented layout | `4b5a168c7f6d`  |
| 630    | No documented layout | `4b5a168c7f6d`  |
| 627    | No documented layout | `4b5a168c7f6d`  |
| 621    | No documented layout | `4b5a168c7f6d`  |
| 617    | No documented layout | `4b5a168c7f6d`  |
| 615    | No documented layout | `4b5a168c7f6d`  |
| 606    | No documented layout | `4b5a168c7f6d`  |
| 599    | No documented layout | `4b5a168c7f6d`  |
| 592    | No documented layout | `4b5a168c7f6d`  |
| 586    | No documented layout | `4b5a168c7f6d`  |
| 577    | No documented layout | `4b5a168c7f6d`  |
| 569    | No documented layout | `4b5a168c7f6d`  |
| 561    | No documented layout | `4b5a168c7f6d`  |
| 554    | No documented layout | `4b5a168c7f6d`  |
| 542    | No documented layout | `4b5a168c7f6d`  |
| 532    | No documented layout | `4b5a168c7f6d`  |
| 531    | No documented layout | `4b5a168c7f6d`  |
| 526    | No documented layout | `4b5a168c7f6d`  |
| 521    | No documented layout | `4b5a168c7f6d`  |
| 517    | No documented layout | `4b5a168c7f6d`  |
| 510    | No documented layout | `4b5a168c7f6d`  |
| 508    | No documented layout | `4b5a168c7f6d`  |
| 504    | No documented layout | `4b5a168c7f6d`  |
| 497    | No documented layout | `4b5a168c7f6d`  |
| 491    | No documented layout | `4b5a168c7f6d`  |
| 485    | No documented layout | `4b5a168c7f6d`  |
| 478    | No documented layout | `4b5a168c7f6d`  |
| 472    | No documented layout | `4b5a168c7f6d`  |
| 466    | No documented layout | `4b5a168c7f6d`  |
| 457    | No documented layout | `4b5a168c7f6d`  |
| 452    | No documented layout | `4b5a168c7f6d`  |
| 449    | No documented layout | `4b5a168c7f6d`  |
| 435    | No documented layout | `4b5a168c7f6d`  |

<!-- versions:end -->

## Companion Files

None. The handler names each kit and repair item through the LOC and the
item lookup index.

All multi-byte values are little-endian.

## Layout 2

Client 3561 made `character_key` a u32.

### File Layout

A `PABR` table of variable rows with an empty string table.

| Offset      | Type       | Field              | Notes                                                    |
| ----------- | ---------- | ------------------ | -------------------------------------------------------- |
| `+0x00`     | char[4]    | magic              | `PABR`                                                   |
| `+0x04`     | u32        | count              | Number of rows                                           |
| `+0x08`     | Row[count] | rows               | See Row                                                  |
| `rows+0x00` | u32        | character_row_count | `0` on every client                                     |
| `rows+0x04` | Character Row[character_row_count] | character_rows | See Character Row                    |
| `character_rows+0x00` | u32 | string_count    | `0`: the empty PABR string table                         |
| `character_rows+0x04` | u32 | table_start     | Offset of `string_count`                                 |
| `character_rows+0x08` | u32 | zero            | Always `0`                                               |

### Row (variable: 53 bytes + repair lists)

| Offset                    | Type                          | Field                      | Notes                                                                      |
| ------------------------- | ----------------------------- | -------------------------- | -------------------------------------------------------------------------- |
| `+0x00`                   | u32                           | item_key                   | The kit, an item enchant key (`enchant_level << 24 \| item_id`); level `0` on every row of clients 1784 and 3474; unique |
| `+0x04`                   | u32                           | item_key_dup               | Equals `item_key` on every row of clients 1784 and 3474                    |
| `+0x08`                   | u32                           | character_key              | `0` on every row, see Field Names                                          |
| `+0x0C`                   | u32                           | build_time                 | `50000` on every row of clients 1784 and 3474; see In-Game Checks          |
| `+0x10`                   | u8                            | work_ani_type              | 2016 `gc::EWorkAniType`; `5` (Architecture) on every row of clients 1784 and 3474 |
| `+0x11`                   | u64                           | repair_item_keys_count     | Number of repair items                                                     |
| `+0x19`                   | u32[repair_item_keys_count]   | repair_item_keys           | Item enchant keys, level `0` on clients 1784 and 3474                      |
| `repair_item_keys+0x00`   | u64                           | repair_item_counts_count   | Equals `repair_item_keys_count` on clients 1784 and 3474                   |
| `repair_item_keys+0x08`   | i64[repair_item_counts_count] | repair_item_counts         | How many of the repair item at the same index                              |
| `repair_item_counts+0x00` | u64                           | repair_time                | See the table in Purpose and In-Game Checks                                |
| `repair_item_counts+0x08` | u64                           | repair_percents_count      | Equals `repair_item_keys_count` on clients 1784 and 3474                   |
| `repair_item_counts+0x10` | u32[repair_percents_count]    | repair_percents            | One per repair item; see Open Questions                                    |
| `repair_percents+0x00`    | u32                           | source_item_count          | `0` on every row. `5` at most                                              |
| `repair_percents+0x04`    | Source Item[source_item_count] | source_items              | See Source Item                                                            |

### Source Item (8 bytes)

| Offset  | Type | Field    | Notes                              |
| ------- | ---- | -------- | ---------------------------------- |
| `+0x00` | u32  | item_key | `SourceItemKey00` to `04`          |
| `+0x04` | i32  | count    | `ItemCount00` to `04`              |

### Character Row (variable: 4 bytes + row)

A building keyed by a character instead of an item. No client has one, so the
u32 rests on the other character keys client 3561 widened.

| Offset  | Type | Field                | Notes                 |
| ------- | ---- | -------------------- | --------------------- |
| `+0x00` | u32  | source_character_key | The key of the row    |
| `+0x04` | Row  | row                  | See Row               |

## Layout 1

`character_key` and `source_character_key` are a u16.

### Row (variable: 51 bytes + repair lists)

| Offset                    | Type                          | Field                      | Notes                                                                      |
| ------------------------- | ----------------------------- | -------------------------- | -------------------------------------------------------------------------- |
| `+0x00`                   | u32                           | item_key | |
| `+0x04`                   | u32                           | item_key_dup | |
| `+0x08`                   | u16                           | character_key | |
| `+0x0A`                   | u32                           | build_time | |
| `+0x0E`                   | u8                            | work_ani_type | |
| `+0x0F`                   | u64                           | repair_item_keys_count | |
| `+0x17`                   | u32[repair_item_keys_count]   | repair_item_keys | |
| `repair_item_keys+0x00`   | u64                           | repair_item_counts_count | |
| `repair_item_keys+0x08`   | i64[repair_item_counts_count] | repair_item_counts | |
| `repair_item_counts+0x00` | u64                           | repair_time | |
| `repair_item_counts+0x08` | u64                           | repair_percents_count | |
| `repair_item_counts+0x10` | u32[repair_percents_count]    | repair_percents | |
| `repair_percents+0x00`    | u32                           | source_item_count | |
| `repair_percents+0x04`    | Source Item[source_item_count] | source_items | |

### Character Row (variable: 2 bytes + row)

| Offset  | Type | Field                | Notes |
| ------- | ---- | -------------------- | ----- |
| `+0x00` | u16  | source_character_key |       |
| `+0x02` | Row  | row                  |       |

## Work Animations

`work_ani_type` values, named after the 2016 `gc::EWorkAniType` enum, the
same enum as the `work_ani_type` of
[`itemexchangesource.bss`](itemexchangesource_bss.md#work-animations).
Every row of clients 1784 and 3474 has `5`, `eWorkAniType_Architecture`;
the enum runs from `0` Mining to `8` Breeding, and `9` is
`eWorkAniType_Count`, the value of a row whose
`WorkAniType` cell is empty.

## Field Names

The names are the columns of the `BuildingSource_Table` sheet: `Index`,
`IndexType`, `WorkAniType`, `BuildTime`, `SourceItemKey00` to
`SourceItemKey04` with `ItemCount00` to `ItemCount04`, `RepairItemKey`,
`RepairItemCount`, `RepairPercent` and `RepairTime`. `Index` holds the
kit's item key, so the field is `item_key`; `RepairItemKey`,
`RepairItemCount` and `RepairPercent` are comma lists and become
`repair_item_keys`, `repair_item_counts` and `repair_percents`.

| Source                                          | Rows | Matches                                                                            |
| ----------------------------------------------- | ---- | ---------------------------------------------------------------------------------- |
| Server datasheets, version 1784 | 37   | 37 of 37 client 1784 rows in every column; client 1784's file is byte for byte a private server's compiled `buildingsource.bss`. Client 3474 holds all 37 keys, with the same `BuildTime` and `WorkAniType` on 37 and the same `RepairTime` on 36 |
| Server emulator `BuildingSource_Table`, version 519 | 12 | `44294`, `56005`, `56006`, `56010`, `56011`, `56039`, `56060`, `56061`, `56070`, `56071`, `56073` and `56118`: `BuildTime`, `WorkAniType` and `RepairTime` as in the client 1784 file on all 12; one `RepairItemKey` and `RepairItemCount` per row, the last of the client 1784 lists, and no `RepairPercent` column |

On client 3474 the repair lists of the 37 shared keys differ from the
sheet: each holds one item at `10000` (see Purpose). `56775`, `[Guild]
[Tier 1] Field Command Post (Conquest War)`, has `RepairTime` `60000` in
the sheet and `120000` on client 3474. `IndexType` is `0` and every
`SourceItemKey` cell is empty in both server tables.

The game code of client 1784 confirms the lists. With `IndexType` `1` the
number in `Index` is a character key, stored in `character_key`, and the row
goes to the `character_rows` with that key in front. Otherwise it is the item
key. `SourceItemKey00` to `04` with `ItemCount00` to `04` are the
`source_items`. No row has `IndexType` `1` or a source item on clients 1602 to
3561, so both lists are empty and `character_key` is `0`.

The 2016 `gc::BuildingSourceStaticStatus` has `_key`
(`gc::ItemEnchantKey`), `_isBlockedBuilding` (bool), `_sourceItemKey`
(`pa_vector<std::pair<gc::ItemEnchantKey,int>>`), `_sourceItemStatic`,
`_totalPoint` (int), `_buildTime` (unsigned int), `_workAniType`
(`gc::EWorkAniType`), one `_repairItemKey`, `_repairItemCount` (`__int64`)
and `_repairTime` (unsigned `__int64`). The file stores no
`_isBlockedBuilding`.

## Notes

- The client 3474 Lua has no reader for this table. The progress bar of
  `panel_widget_progressbar_renew.luac` shows `LUA_PROGRESSBAR_REPAIR` for
  bar type 11 while the player's action is `COMMAND_REPAIR`
  (`checkRepairKingOrLordTentAction`), and `PANEL_PROGRESSBAR_INSTALL_TENT`
  for bar type 3 while it is `BUILD_TENT`; the server sends the bar's time.
- The LOC type 0 description of `[Guild] [Tier 2] Field Command Post
  (Conquest War)` (`767208`) says the post "will be completed automatically
  after 1 hour"; its `build_time` is `50000`, as on every row.

## Open Questions

### What `repair_percents` Measures

Client 1784 pairs Impeccably Polished Stone and Fine Black Stone Powder
with `7500`, and Polished Stone, Black Stone Powder and Usable Scantling
with `5000`; client 3474 has `10000` on every repair item. A scale of 10,000 for 100% fits, as a share of the building's
durability one repair restores per item, but no Lua or UI text reads the
value.

## In-Game Checks

### Build and Repair Time in Milliseconds

Needs item (all):

- [[Guild] Indomitable Flag](https://bdocodex.com/us/item/44294/)
- [Polished Stone](https://bdocodex.com/us/item/4068/) x1

Needs zone: a Node War or Conquest War where your guild has placed a Square
Fort

This checks whether `build_time` and `repair_time` are in milliseconds.

1. Use the Indomitable Flag at a spot where it can be installed.
2. Time the install progress bar from start to end.
3. Interact with the damaged Square Fort and pick Repair.
4. Time the Repair progress bar from start to end.

Expected result: the install bar takes about 50 seconds (`build_time`
`50000`) and the Repair bar about 40 seconds (`repair_time` `40000` for
`[Node] Square Fort` and the `[Guild] Square Fort` tiers). Bars of 50,000
and 40,000 seconds or bars that end at once mean another unit.
