# `skilltype.dbss` Format

## Purpose

The presentation record of every skill: the Korean skill name, its family
name, whether it is active or passive, the skill icon, its description and
whether it is an Awakening weapon skill. Most other fields copy the learning
rules of [`skillsimply.dbss`](skillsimply_dbss.md) for the same key. This is
where a skill's icon and its Awakening type come from, and `pattern_control`
names the skill's key command row in
[`commandtooltip.dbss`](commandtooltip_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes     | Records                       | Row bytes                    |
| ------ | -------------- | ---------------------- | --------- | ----------------------------- | ---------------------------- |
| 5      | 2259 and later | `skilltype.dbss`       | 8,732,679 | 30,648 Record, 30,648 Payload | 157 to 1,045, 285 on average |
| 5      | 2259 and later | `skilltypeoffset.dbss` | 367,532   | 30,626 Index Row              | 12                           |
| 4      | 1529 to 2250   | `skilltype.dbss`       | 7,826,183 | 25,941 Payload, 25,941 Record | 173 to 1,023, 298 on average |
| 4      | 1529 to 2250   | `skilltypeoffset.dbss` | 311,312   | 25,941 Index Row              | 12                           |
| 3      | 1519 to 1524   | `skilltype.dbss`       | 6,129,022 | 20,898 Payload, 20,898 Record | 165 to 1,015, 289 on average |
| 3      | 1519 to 1524   | `skilltypeoffset.dbss` | 250,796   | 20,898 Index Row              | 12                           |
| 2      | 1381 to 1509   | `skilltype.dbss`       | 6,070,920 | 20,764 Payload, 20,764 Record | 164 to 1,014, 288 on average |
| 2      | 1381 to 1509   | `skilltypeoffset.dbss` | 249,188   | 20,764 Index Row              | 12                           |
| 1      | 1346 to 1379   | `skilltype.dbss`       | 5,847,163 | 19,565 Payload, 19,565 Record | 163 to 1,062, 295 on average |
| 1      | 1346 to 1379   | `skilltypeoffset.dbss` | 234,800   | 19,565 Index Row              | 12                           |

| Layout | File                   | Known                | Unknown    |
| ------ | ---------------------- | -------------------- | ---------- |
| 5      | `skilltype.dbss`       | 8,732,679 B (100.0%) | 0 B (0.0%) |
| 5      | `skilltypeoffset.dbss` | 367,532 B (100.0%)   | 0 B (0.0%) |
| 4      | `skilltype.dbss`       | 7,826,183 B (100.0%) | 0 B (0.0%) |
| 4      | `skilltypeoffset.dbss` | 311,312 B (100.0%)   | 0 B (0.0%) |
| 3      | `skilltype.dbss`       | 6,129,022 B (100.0%) | 0 B (0.0%) |
| 3      | `skilltypeoffset.dbss` | 250,796 B (100.0%)   | 0 B (0.0%) |
| 2      | `skilltype.dbss`       | 6,070,920 B (100.0%) | 0 B (0.0%) |
| 2      | `skilltypeoffset.dbss` | 249,188 B (100.0%)   | 0 B (0.0%) |
| 1      | `skilltype.dbss`       | 5,847,163 B (100.0%) | 0 B (0.0%) |
| 1      | `skilltypeoffset.dbss` | 234,800 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 5             | `42c52e2209c7`  |
| 3561   | Layout 5             | `42c52e2209c7`  |
| 3537   | Layout 5             | `42c52e2209c7`  |
| 3483   | Layout 5             | `42c52e2209c7`  |
| 3482   | Layout 5             | `42c52e2209c7`  |
| 3474   | Layout 5             | `42c52e2209c7`  |
| 3473   | Layout 5             | `42c52e2209c7`  |
| 3464   | Layout 5             | `42c52e2209c7`  |
| 3458   | Layout 5             | `42c52e2209c7`  |
| 3454   | Layout 5             | `42c52e2209c7`  |
| 3444   | Layout 5             | `42c52e2209c7`  |
| 3435   | Layout 5             | `42c52e2209c7`  |
| 3426   | Layout 5             | `42c52e2209c7`  |
| 3418   | Layout 5             | `42c52e2209c7`  |
| 3412   | Layout 5             | `42c52e2209c7`  |
| 3402   | Layout 5             | `42c52e2209c7`  |
| 3396   | Layout 5             | `42c52e2209c7`  |
| 3387   | Layout 5             | `42c52e2209c7`  |
| 3381   | Layout 5             | `42c52e2209c7`  |
| 3373   | Layout 5             | `42c52e2209c7`  |
| 3364   | Layout 5             | `42c52e2209c7`  |
| 3356   | Layout 5             | `42c52e2209c7`  |
| 3349   | Layout 5             | `42c52e2209c7`  |
| 3342   | Layout 5             | `42c52e2209c7`  |
| 3335   | Layout 5             | `42c52e2209c7`  |
| 3326   | Layout 5             | `42c52e2209c7`  |
| 3321   | Layout 5             | `42c52e2209c7`  |
| 3314   | Layout 5             | `42c52e2209c7`  |
| 3303   | Layout 5             | `42c52e2209c7`  |
| 3302   | Layout 5             | `42c52e2209c7`  |
| 3293   | Layout 5             | `42c52e2209c7`  |
| 3283   | Layout 5             | `42c52e2209c7`  |
| 3275   | Layout 5             | `42c52e2209c7`  |
| 3267   | Layout 5             | `42c52e2209c7`  |
| 3258   | Layout 5             | `42c52e2209c7`  |
| 3251   | Layout 5             | `42c52e2209c7`  |
| 3242   | Layout 5             | `42c52e2209c7`  |
| 3235   | Layout 5             | `42c52e2209c7`  |
| 3229   | Layout 5             | `42c52e2209c7`  |
| 3212   | Layout 5             | `42c52e2209c7`  |
| 3203   | Layout 5             | `42c52e2209c7`  |
| 3193   | Layout 5             | `42c52e2209c7`  |
| 3186   | Layout 5             | `42c52e2209c7`  |
| 3177   | Layout 5             | `42c52e2209c7`  |
| 3169   | Layout 5             | `42c52e2209c7`  |
| 3158   | Layout 5             | `42c52e2209c7`  |
| 3151   | Layout 5             | `42c52e2209c7`  |
| 3144   | Layout 5             | `42c52e2209c7`  |
| 3133   | Layout 5             | `42c52e2209c7`  |
| 3125   | Layout 5             | `42c52e2209c7`  |
| 3118   | Layout 5             | `42c52e2209c7`  |
| 3111   | Layout 5             | `42c52e2209c7`  |
| 3103   | Layout 5             | `42c52e2209c7`  |
| 3095   | Layout 5             | `42c52e2209c7`  |
| 3086   | Layout 5             | `42c52e2209c7`  |
| 3072   | Layout 5             | `42c52e2209c7`  |
| 3062   | Layout 5             | `42c52e2209c7`  |
| 3052   | Layout 5             | `42c52e2209c7`  |
| 3045   | Layout 5             | `42c52e2209c7`  |
| 3037   | Layout 5             | `42c52e2209c7`  |
| 3030   | Layout 5             | `42c52e2209c7`  |
| 3021   | Layout 5             | `42c52e2209c7`  |
| 3012   | Layout 5             | `42c52e2209c7`  |
| 3002   | Layout 5             | `42c52e2209c7`  |
| 2995   | Layout 5             | `42c52e2209c7`  |
| 2987   | Layout 5             | `42c52e2209c7`  |
| 2978   | Layout 5             | `42c52e2209c7`  |
| 2970   | Layout 5             | `42c52e2209c7`  |
| 2959   | Layout 5             | `42c52e2209c7`  |
| 2951   | Layout 5             | `42c52e2209c7`  |
| 2942   | Layout 5             | `42c52e2209c7`  |
| 2935   | Layout 5             | `42c52e2209c7`  |
| 2932   | Layout 5             | `42c52e2209c7`  |
| 2923   | Layout 5             | `42c52e2209c7`  |
| 2919   | Layout 5             | `42c52e2209c7`  |
| 2907   | Layout 5             | `42c52e2209c7`  |
| 2900   | Layout 5             | `42c52e2209c7`  |
| 2891   | Layout 5             | `42c52e2209c7`  |
| 2882   | Layout 5             | `42c52e2209c7`  |
| 2872   | Layout 5             | `42c52e2209c7`  |
| 2863   | Layout 5             | `42c52e2209c7`  |
| 2855   | Layout 5             | `42c52e2209c7`  |
| 2849   | Layout 5             | `42c52e2209c7`  |
| 2844   | Layout 5             | `42c52e2209c7`  |
| 2834   | Layout 5             | `42c52e2209c7`  |
| 2825   | Layout 5             | `42c52e2209c7`  |
| 2819   | Layout 5             | `42c52e2209c7`  |
| 2811   | Layout 5             | `42c52e2209c7`  |
| 2803   | Layout 5             | `42c52e2209c7`  |
| 2794   | Layout 5             | `42c52e2209c7`  |
| 2783   | Layout 5             | `42c52e2209c7`  |
| 2774   | Layout 5             | `42c52e2209c7`  |
| 2765   | Layout 5             | `42c52e2209c7`  |
| 2756   | Layout 5             | `42c52e2209c7`  |
| 2750   | Layout 5             | `42c52e2209c7`  |
| 2743   | Layout 5             | `42c52e2209c7`  |
| 2736   | Layout 5             | `42c52e2209c7`  |
| 2726   | Layout 5             | `42c52e2209c7`  |
| 2717   | Layout 5             | `42c52e2209c7`  |
| 2709   | Layout 5             | `42c52e2209c7`  |
| 2703   | Layout 5             | `42c52e2209c7`  |
| 2695   | Layout 5             | `42c52e2209c7`  |
| 2684   | Layout 5             | `42c52e2209c7`  |
| 2672   | Layout 5             | `42c52e2209c7`  |
| 2665   | Layout 5             | `42c52e2209c7`  |
| 2657   | Layout 5             | `42c52e2209c7`  |
| 2649   | Layout 5             | `42c52e2209c7`  |
| 2644   | Layout 5             | `42c52e2209c7`  |
| 2637   | Layout 5             | `42c52e2209c7`  |
| 2629   | Layout 5             | `42c52e2209c7`  |
| 2619   | Layout 5             | `42c52e2209c7`  |
| 2612   | Layout 5             | `42c52e2209c7`  |
| 2606   | Layout 5             | `42c52e2209c7`  |
| 2602   | Layout 5             | `42c52e2209c7`  |
| 2601   | Layout 5             | `42c52e2209c7`  |
| 2592   | Layout 5             | `42c52e2209c7`  |
| 2583   | Layout 5             | `42c52e2209c7`  |
| 2575   | Layout 5             | `42c52e2209c7`  |
| 2567   | Layout 5             | `42c52e2209c7`  |
| 2560   | Layout 5             | `42c52e2209c7`  |
| 2553   | Layout 5             | `42c52e2209c7`  |
| 2545   | Layout 5             | `42c52e2209c7`  |
| 2538   | Layout 5             | `42c52e2209c7`  |
| 2529   | Layout 5             | `42c52e2209c7`  |
| 2519   | Layout 5             | `42c52e2209c7`  |
| 2513   | Layout 5             | `42c52e2209c7`  |
| 2510   | Layout 5             | `42c52e2209c7`  |
| 2507   | Layout 5             | `42c52e2209c7`  |
| 2503   | Layout 5             | `42c52e2209c7`  |
| 2498   | Layout 5             | `42c52e2209c7`  |
| 2492   | Layout 5             | `42c52e2209c7`  |
| 2487   | Layout 5             | `42c52e2209c7`  |
| 2480   | Layout 5             | `42c52e2209c7`  |
| 2474   | Layout 5             | `42c52e2209c7`  |
| 2468   | Layout 5             | `42c52e2209c7`  |
| 2460   | Layout 5             | `42c52e2209c7`  |
| 2453   | Layout 5             | `42c52e2209c7`  |
| 2444   | Layout 5             | `42c52e2209c7`  |
| 2438   | Layout 5             | `42c52e2209c7`  |
| 2434   | Layout 5             | `42c52e2209c7`  |
| 2429   | Layout 5             | `42c52e2209c7`  |
| 2421   | Layout 5             | `42c52e2209c7`  |
| 2414   | Layout 5             | `42c52e2209c7`  |
| 2407   | Layout 5             | `42c52e2209c7`  |
| 2401   | Layout 5             | `42c52e2209c7`  |
| 2397   | Layout 5             | `42c52e2209c7`  |
| 2393   | Layout 5             | `42c52e2209c7`  |
| 2384   | Layout 5             | `42c52e2209c7`  |
| 2378   | Layout 5             | `42c52e2209c7`  |
| 2372   | Layout 5             | `42c52e2209c7`  |
| 2358   | Layout 5             | `42c52e2209c7`  |
| 2352   | Layout 5             | `42c52e2209c7`  |
| 2347   | Layout 5             | `42c52e2209c7`  |
| 2343   | Layout 5             | `42c52e2209c7`  |
| 2335   | Layout 5             | `42c52e2209c7`  |
| 2327   | Layout 5             | `42c52e2209c7`  |
| 2324   | Layout 5             | `42c52e2209c7`  |
| 2319   | Layout 5             | `42c52e2209c7`  |
| 2313   | Layout 5             | `42c52e2209c7`  |
| 2308   | Layout 5             | `42c52e2209c7`  |
| 2302   | Layout 5             | `42c52e2209c7`  |
| 2295   | Layout 5             | `42c52e2209c7`  |
| 2290   | Layout 5             | `42c52e2209c7`  |
| 2284   | Layout 5             | `42c52e2209c7`  |
| 2276   | Layout 5             | `42c52e2209c7`  |
| 2269   | Layout 5             | `42c52e2209c7`  |
| 2259   | Layout 5             | `42c52e2209c7`  |
| 2250   | Layout 4             | `42c52e2209c7`  |
| 2243   | Layout 4             | `42c52e2209c7`  |
| 2235   | Layout 4             | `42c52e2209c7`  |
| 2229   | Layout 4             | `42c52e2209c7`  |
| 2224   | Layout 4             | `42c52e2209c7`  |
| 2218   | Layout 4             | `42c52e2209c7`  |
| 2215   | Layout 4             | `42c52e2209c7`  |
| 2207   | Layout 4             | `42c52e2209c7`  |
| 2203   | Layout 4             | `42c52e2209c7`  |
| 2196   | Layout 4             | `42c52e2209c7`  |
| 2192   | Layout 4             | `42c52e2209c7`  |
| 2189   | Layout 4             | `42c52e2209c7`  |
| 2183   | Layout 4             | `42c52e2209c7`  |
| 2179   | Layout 4             | `42c52e2209c7`  |
| 2171   | Layout 4             | `42c52e2209c7`  |
| 2163   | Layout 4             | `42c52e2209c7`  |
| 2156   | Layout 4             | `42c52e2209c7`  |
| 2151   | Layout 4             | `42c52e2209c7`  |
| 2147   | Layout 4             | `42c52e2209c7`  |
| 2142   | Layout 4             | `42c52e2209c7`  |
| 2138   | Layout 4             | `42c52e2209c7`  |
| 2134   | Layout 4             | `42c52e2209c7`  |
| 2130   | Layout 4             | `42c52e2209c7`  |
| 2122   | Layout 4             | `42c52e2209c7`  |
| 2107   | Layout 4             | `42c52e2209c7`  |
| 2098   | Layout 4             | `42c52e2209c7`  |
| 2089   | Layout 4             | `42c52e2209c7`  |
| 2081   | Layout 4             | `42c52e2209c7`  |
| 2073   | Layout 4             | `42c52e2209c7`  |
| 2067   | Layout 4             | `42c52e2209c7`  |
| 2063   | Layout 4             | `42c52e2209c7`  |
| 2059   | Layout 4             | `42c52e2209c7`  |
| 2052   | Layout 4             | `42c52e2209c7`  |
| 2044   | Layout 4             | `42c52e2209c7`  |
| 2039   | Layout 4             | `42c52e2209c7`  |
| 2032   | Layout 4             | `42c52e2209c7`  |
| 2025   | Layout 4             | `42c52e2209c7`  |
| 2011   | Layout 4             | `42c52e2209c7`  |
| 2005   | Layout 4             | `42c52e2209c7`  |
| 2000   | Layout 4             | `42c52e2209c7`  |
| 1996   | Layout 4             | `42c52e2209c7`  |
| 1991   | Layout 4             | `42c52e2209c7`  |
| 1985   | Layout 4             | `42c52e2209c7`  |
| 1980   | Layout 4             | `42c52e2209c7`  |
| 1969   | Layout 4             | `42c52e2209c7`  |
| 1964   | Layout 4             | `42c52e2209c7`  |
| 1958   | Layout 4             | `42c52e2209c7`  |
| 1950   | Layout 4             | `42c52e2209c7`  |
| 1945   | Layout 4             | `42c52e2209c7`  |
| 1937   | Layout 4             | `42c52e2209c7`  |
| 1933   | Layout 4             | `42c52e2209c7`  |
| 1927   | Layout 4             | `42c52e2209c7`  |
| 1921   | Layout 4             | `42c52e2209c7`  |
| 1914   | Layout 4             | `42c52e2209c7`  |
| 1908   | Layout 4             | `42c52e2209c7`  |
| 1897   | Layout 4             | `42c52e2209c7`  |
| 1892   | Layout 4             | `42c52e2209c7`  |
| 1886   | Layout 4             | `42c52e2209c7`  |
| 1881   | Layout 4             | `42c52e2209c7`  |
| 1871   | Layout 4             | `42c52e2209c7`  |
| 1866   | Layout 4             | `42c52e2209c7`  |
| 1862   | Layout 4             | `42c52e2209c7`  |
| 1854   | Layout 4             | `42c52e2209c7`  |
| 1846   | Layout 4             | `42c52e2209c7`  |
| 1838   | Layout 4             | `42c52e2209c7`  |
| 1832   | Layout 4             | `42c52e2209c7`  |
| 1826   | Layout 4             | `42c52e2209c7`  |
| 1822   | Layout 4             | `42c52e2209c7`  |
| 1818   | Layout 4             | `42c52e2209c7`  |
| 1804   | Layout 4             | `42c52e2209c7`  |
| 1794   | Layout 4             | `42c52e2209c7`  |
| 1790   | Layout 4             | `42c52e2209c7`  |
| 1784   | Layout 4             | `42c52e2209c7`  |
| 1774   | Layout 4             | `42c52e2209c7`  |
| 1771   | Layout 4             | `42c52e2209c7`  |
| 1762   | Layout 4             | `42c52e2209c7`  |
| 1759   | Layout 4             | `42c52e2209c7`  |
| 1754   | Layout 4             | `42c52e2209c7`  |
| 1749   | Layout 4             | `42c52e2209c7`  |
| 1743   | Layout 4             | `42c52e2209c7`  |
| 1737   | Layout 4             | `42c52e2209c7`  |
| 1731   | Layout 4             | `42c52e2209c7`  |
| 1725   | Layout 4             | `42c52e2209c7`  |
| 1717   | Layout 4             | `42c52e2209c7`  |
| 1710   | Layout 4             | `42c52e2209c7`  |
| 1704   | Layout 4             | `42c52e2209c7`  |
| 1698   | Layout 4             | `42c52e2209c7`  |
| 1690   | Layout 4             | `42c52e2209c7`  |
| 1685   | Layout 4             | `42c52e2209c7`  |
| 1680   | Layout 4             | `42c52e2209c7`  |
| 1674   | Layout 4             | `42c52e2209c7`  |
| 1668   | Layout 4             | `42c52e2209c7`  |
| 1659   | Layout 4             | `42c52e2209c7`  |
| 1649   | Layout 4             | `42c52e2209c7`  |
| 1642   | Layout 4             | `42c52e2209c7`  |
| 1636   | Layout 4             | `42c52e2209c7`  |
| 1628   | Layout 4             | `42c52e2209c7`  |
| 1622   | Layout 4             | `42c52e2209c7`  |
| 1614   | Layout 4             | `42c52e2209c7`  |
| 1608   | Layout 4             | `42c52e2209c7`  |
| 1602   | Layout 4             | `42c52e2209c7`  |
| 1598   | Layout 4             | `42c52e2209c7`  |
| 1594   | Layout 4             | `42c52e2209c7`  |
| 1590   | Layout 4             | `42c52e2209c7`  |
| 1587   | Layout 4             | `42c52e2209c7`  |
| 1584   | Layout 4             | `42c52e2209c7`  |
| 1579   | Layout 4             | `42c52e2209c7`  |
| 1572   | Layout 4             | `42c52e2209c7`  |
| 1565   | Layout 4             | `42c52e2209c7`  |
| 1559   | Layout 4             | `42c52e2209c7`  |
| 1554   | Layout 4             | `42c52e2209c7`  |
| 1547   | Layout 4             | `42c52e2209c7`  |
| 1537   | Layout 4             | `42c52e2209c7`  |
| 1529   | Layout 4             | `42c52e2209c7`  |
| 1524   | Layout 3             | `42c52e2209c7`  |
| 1519   | Layout 3             | `42c52e2209c7`  |
| 1509   | Layout 2             | `42c52e2209c7`  |
| 1506   | Layout 2             | `42c52e2209c7`  |
| 1504   | Layout 2             | `42c52e2209c7`  |
| 1500   | Layout 2             | `42c52e2209c7`  |
| 1493   | Layout 2             | `42c52e2209c7`  |
| 1489   | Layout 2             | `42c52e2209c7`  |
| 1485   | Layout 2             | `42c52e2209c7`  |
| 1481   | Layout 2             | `42c52e2209c7`  |
| 1474   | Layout 2             | `42c52e2209c7`  |
| 1466   | Layout 2             | `42c52e2209c7`  |
| 1462   | Layout 2             | `42c52e2209c7`  |
| 1459   | Layout 2             | `42c52e2209c7`  |
| 1453   | Layout 2             | `42c52e2209c7`  |
| 1450   | Layout 2             | `42c52e2209c7`  |
| 1445   | Layout 2             | `42c52e2209c7`  |
| 1439   | Layout 2             | `42c52e2209c7`  |
| 1433   | Layout 2             | `42c52e2209c7`  |
| 1430   | Layout 2             | `42c52e2209c7`  |
| 1426   | Layout 2             | `42c52e2209c7`  |
| 1421   | Layout 2             | `42c52e2209c7`  |
| 1417   | Layout 2             | `42c52e2209c7`  |
| 1416   | Layout 2             | `42c52e2209c7`  |
| 1409   | Layout 2             | `42c52e2209c7`  |
| 1405   | Layout 2             | `42c52e2209c7`  |
| 1401   | Layout 2             | `42c52e2209c7`  |
| 1396   | Layout 2             | `42c52e2209c7`  |
| 1391   | Layout 2             | `42c52e2209c7`  |
| 1390   | Layout 2             | `42c52e2209c7`  |
| 1386   | Layout 2             | `42c52e2209c7`  |
| 1381   | Layout 2             | `42c52e2209c7`  |
| 1379   | Layout 1             | `42c52e2209c7`  |
| 1372   | Layout 1             | `42c52e2209c7`  |
| 1366   | Layout 1             | `42c52e2209c7`  |
| 1364   | Layout 1             | `42c52e2209c7`  |
| 1363   | Layout 1             | `42c52e2209c7`  |
| 1360   | Layout 1             | `42c52e2209c7`  |
| 1358   | Layout 1             | `42c52e2209c7`  |
| 1355   | Layout 1             | `42c52e2209c7`  |
| 1351   | Layout 1             | `42c52e2209c7`  |
| 1348   | Layout 1             | `42c52e2209c7`  |
| 1346   | Layout 1             | `42c52e2209c7`  |
| 1341   | No documented layout | `42c52e2209c7`  |
| 1340   | No documented layout | `42c52e2209c7`  |
| 1338   | No documented layout | `42c52e2209c7`  |
| 1335   | No documented layout | `42c52e2209c7`  |
| 1333   | No documented layout | `42c52e2209c7`  |
| 1329   | No documented layout | `42c52e2209c7`  |
| 1327   | No documented layout | `42c52e2209c7`  |
| 1324   | No documented layout | `42c52e2209c7`  |
| 1321   | No documented layout | `42c52e2209c7`  |
| 1319   | No documented layout | `42c52e2209c7`  |
| 1318   | No documented layout | `42c52e2209c7`  |
| 1316   | No documented layout | `42c52e2209c7`  |
| 1313   | No documented layout | `42c52e2209c7`  |
| 1311   | No documented layout | `42c52e2209c7`  |
| 1309   | No documented layout | `42c52e2209c7`  |
| 1304   | No documented layout | `42c52e2209c7`  |
| 1292   | No documented layout | `42c52e2209c7`  |
| 1286   | No file              | `42c52e2209c7`  |
| 1280   | No file              | `42c52e2209c7`  |
| 1276   | No file              | `42c52e2209c7`  |
| 1267   | No file              | `42c52e2209c7`  |
| 1261   | No file              | `42c52e2209c7`  |
| 1256   | No file              | `42c52e2209c7`  |
| 1250   | No file              | `42c52e2209c7`  |
| 1246   | No file              | `42c52e2209c7`  |
| 1239   | No file              | `42c52e2209c7`  |
| 1230   | No file              | `42c52e2209c7`  |
| 1226   | No file              | `42c52e2209c7`  |
| 1220   | No file              | `42c52e2209c7`  |
| 1217   | No file              | `42c52e2209c7`  |
| 1211   | No file              | `42c52e2209c7`  |
| 1210   | No file              | `42c52e2209c7`  |
| 1208   | No file              | `42c52e2209c7`  |
| 1203   | No file              | `42c52e2209c7`  |
| 1197   | No file              | `42c52e2209c7`  |
| 1194   | No file              | `42c52e2209c7`  |
| 1192   | No file              | `42c52e2209c7`  |
| 1187   | No file              | `42c52e2209c7`  |
| 1183   | No file              | `42c52e2209c7`  |
| 1177   | No file              | `42c52e2209c7`  |
| 1173   | No file              | `42c52e2209c7`  |
| 1167   | No file              | `42c52e2209c7`  |
| 1164   | No file              | `42c52e2209c7`  |
| 1156   | No file              | `42c52e2209c7`  |
| 1149   | No file              | `42c52e2209c7`  |
| 1144   | No file              | `42c52e2209c7`  |
| 1137   | No file              | `42c52e2209c7`  |
| 1132   | No file              | `42c52e2209c7`  |
| 1127   | No file              | `42c52e2209c7`  |
| 1122   | No file              | `42c52e2209c7`  |
| 1118   | No file              | `42c52e2209c7`  |
| 1114   | No file              | `42c52e2209c7`  |
| 1109   | No file              | `42c52e2209c7`  |
| 1102   | No file              | `42c52e2209c7`  |
| 1096   | No file              | `42c52e2209c7`  |
| 1088   | No file              | `42c52e2209c7`  |
| 1081   | No file              | `42c52e2209c7`  |
| 1076   | No file              | `42c52e2209c7`  |
| 1069   | No file              | `42c52e2209c7`  |
| 1064   | No file              | `42c52e2209c7`  |
| 1058   | No file              | `42c52e2209c7`  |
| 1051   | No file              | `42c52e2209c7`  |
| 1044   | No file              | `42c52e2209c7`  |
| 1036   | No file              | `42c52e2209c7`  |
| 1026   | No file              | `42c52e2209c7`  |
| 1016   | No file              | `42c52e2209c7`  |
| 1009   | No file              | `42c52e2209c7`  |
| 1005   | No file              | `42c52e2209c7`  |
| 1000   | No file              | `42c52e2209c7`  |
| 998    | No file              | `42c52e2209c7`  |
| 990    | No file              | `42c52e2209c7`  |
| 979    | No file              | `42c52e2209c7`  |
| 972    | No file              | `42c52e2209c7`  |
| 963    | No file              | `42c52e2209c7`  |
| 955    | No file              | `42c52e2209c7`  |
| 946    | No file              | `42c52e2209c7`  |
| 938    | No file              | `42c52e2209c7`  |
| 927    | No file              | `42c52e2209c7`  |
| 911    | No file              | `42c52e2209c7`  |
| 904    | No file              | `42c52e2209c7`  |
| 899    | No file              | `42c52e2209c7`  |
| 894    | No file              | `42c52e2209c7`  |
| 885    | No file              | `42c52e2209c7`  |
| 879    | No file              | `42c52e2209c7`  |
| 872    | No file              | `42c52e2209c7`  |
| 864    | No file              | `42c52e2209c7`  |
| 855    | No file              | `42c52e2209c7`  |
| 853    | No file              | `42c52e2209c7`  |
| 845    | No file              | `42c52e2209c7`  |
| 837    | No file              | `42c52e2209c7`  |
| 829    | No file              | `42c52e2209c7`  |
| 822    | No file              | `42c52e2209c7`  |
| 814    | No file              | `42c52e2209c7`  |
| 805    | No file              | `42c52e2209c7`  |
| 794    | No file              | `42c52e2209c7`  |
| 787    | No file              | `42c52e2209c7`  |
| 780    | No file              | `42c52e2209c7`  |
| 771    | No file              | `42c52e2209c7`  |
| 760    | No file              | `42c52e2209c7`  |
| 748    | No file              | `42c52e2209c7`  |
| 741    | No file              | `42c52e2209c7`  |
| 736    | No file              | `42c52e2209c7`  |
| 731    | No file              | `42c52e2209c7`  |
| 723    | No file              | `42c52e2209c7`  |
| 711    | No file              | `42c52e2209c7`  |
| 707    | No file              | `42c52e2209c7`  |
| 697    | No file              | `42c52e2209c7`  |
| 689    | No file              | `42c52e2209c7`  |
| 683    | No file              | `42c52e2209c7`  |
| 678    | No file              | `42c52e2209c7`  |
| 670    | No file              | `42c52e2209c7`  |
| 661    | No file              | `42c52e2209c7`  |
| 656    | No file              | `42c52e2209c7`  |
| 652    | No file              | `42c52e2209c7`  |
| 643    | No file              | `42c52e2209c7`  |
| 637    | No file              | `42c52e2209c7`  |
| 630    | No file              | `42c52e2209c7`  |
| 627    | No file              | `42c52e2209c7`  |
| 621    | No file              | `42c52e2209c7`  |
| 617    | No file              | `42c52e2209c7`  |
| 615    | No file              | `42c52e2209c7`  |
| 606    | No file              | `42c52e2209c7`  |
| 599    | No file              | `42c52e2209c7`  |
| 592    | No file              | `42c52e2209c7`  |
| 586    | No file              | `42c52e2209c7`  |
| 577    | No file              | `42c52e2209c7`  |
| 569    | No file              | `42c52e2209c7`  |
| 561    | No file              | `42c52e2209c7`  |
| 554    | No file              | `42c52e2209c7`  |
| 542    | No file              | `42c52e2209c7`  |
| 532    | No file              | `42c52e2209c7`  |
| 531    | No file              | `42c52e2209c7`  |
| 526    | No file              | `42c52e2209c7`  |
| 521    | No file              | `42c52e2209c7`  |
| 517    | No file              | `42c52e2209c7`  |
| 510    | No file              | `42c52e2209c7`  |
| 508    | No file              | `42c52e2209c7`  |
| 504    | No file              | `42c52e2209c7`  |
| 497    | No file              | `42c52e2209c7`  |
| 491    | No file              | `42c52e2209c7`  |
| 485    | No file              | `42c52e2209c7`  |
| 478    | No file              | `42c52e2209c7`  |
| 472    | No file              | `42c52e2209c7`  |
| 466    | No file              | `42c52e2209c7`  |
| 457    | No file              | `42c52e2209c7`  |
| 452    | No file              | `42c52e2209c7`  |
| 449    | No file              | `42c52e2209c7`  |
| 435    | No file              | `42c52e2209c7`  |

<!-- versions:end -->

## Companion Files

| File                   | Required | Role                                                         |
| ---------------------- | -------- | ------------------------------------------------------------ |
| `skilltypeoffset.dbss` | Required | `skill_key → (offset, size)` index into this file            |
| `commandtooltip.dbss`  | Optional | Key command row of each `pattern_control`                    |
| `languagedata_en.loc`  | Optional | English names, LOC type `10`, `str_id1 = skill_no`; key commands, LOC type `55` |

The skill key is the one shared by the whole skill cluster; see
[`skill.dbss` Skill Keys](skill_dbss.md#skill-keys). All multi-byte values are
little-endian.

## Layout 5

### File Layout

The records tile the file like `skill.dbss`: each starts 4 bytes after the
previous one ends, the first at `8`, and the last ends at end of file. Strings
are a `u64` count followed by UTF-16LE units (text) or ASCII bytes (paths).

Every key is level `1`. 30,342 of the 30,352 keys are also in `skill.dbss`;
the 82 `skill.dbss` keys above level 1 have no record here.

| Offset  | Type          | Field   | Notes                                      |
| ------- | ------------- | ------- | ------------------------------------------ |
| `+0x00` | u32           | count   | Number of records; matches the offset file |
| `+0x04` | Record[count] | records | See Record                                 |

### Record (variable: 4 bytes + payload)

| Offset  | Type    | Field      | Notes                                                       |
| ------- | ------- | ---------- | ----------------------------------------------------------- |
| `+0x00` | u32     | key_prefix | Each record is preceded by a repeated copy of its key       |
| `+0x04` | Payload | payload    | `size` bytes; the index row's `offset` points at this field |

### Payload (variable: 141 bytes + text and lists, size from `skilltypeoffset.dbss`)

Most fields after `kind` are copies of `skillsimply.dbss` fields of the same
key; the notes say "as `skillsimply.dbss`" where the two hold the same value
on every shared key (22,884 on client 1784, 30,616 on 3561). Record
counts are from client 3483. The sheet columns behind the fields are in
Field Names.

| Offset                       | Type                          | Field                        | Notes                                                        |
| ---------------------------- | ----------------------------- | ---------------------------- | ------------------------------------------------------------ |
| `+0x00`                      | u32                           | skill_key                    | Equals the index key                                         |
| `+0x04`                      | str16                         | name                         | Korean skill name, e.g. `거대한 진노 III`                         |
| `name+0x00`                  | str16                         | group_name                   | Korean family name, see [`group_name`](#group_name)          |
| `group_name+0x00`            | u32                           | kind                         | `0` other, `1` active, `2` passive; see [`kind`](#kind)      |
| `group_name+0x04`            | u16                           | previous_rank_no             | As `skillsimply.dbss`. Set on 4,622 records                  |
| `group_name+0x06`            | u32                           | next_rank_count              | As `skillsimply.dbss`                                        |
| `group_name+0x0A`            | u32[next_rank_count]          | next_rank_keys               | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x00`        | u64                           | class_mask                   | Bit `n` set: class type `n` can learn it; as `skillsimply.dbss`, see [`class_mask`](#class_mask) |
| `next_rank_keys+0x08`        | u64                           | servant_kinds                | Bit `n` set: servant kind `n` can use it, as `itemenchant.dbss` `servant_kinds`. Always `0`, see [`servant_kinds`](#servant_kinds) |
| `next_rank_keys+0x10`        | u8                            | require_equip_type           | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x11`        | u8                            | is_weapon                    | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x12`        | u8                            | is_sub_weapon                | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x13`        | u8                            | is_extractable               | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x14`        | u8                            | is_use_avatar_mesh           | As `skillsimply.dbss`, but a leftover value on records of type `0`, see [Equip Type Bytes](itemenchant_dbss.md#equip-type-bytes) |
| `next_rank_keys+0x15`        | u8                            | range_type                   | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x16`        | u8                            | is_two_handed                | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x17`        | u8                            | equip_slot                   | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x18`        | u8                            | enchant_fail_type            | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x19`        | u16                           | max_level                    | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x1B`        | u32                           | skill_owner_type             | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x1F`        | u32                           | first_rank_key               | As `skillsimply.dbss`                                        |
| `next_rank_keys+0x23`        | str8                          | icon_path                    | Icon path, see [`icon_path`](#icon_path)                     |
| `icon_path+0x00`             | str16                         | control                      | Command text of the skill. Empty on 29,223 records, `UNKNOWN` on 1,250. The client fills it from `commandtooltip.dbss`, see [`pattern_control`](#pattern_control) |
| `control+0x00`               | str16                         | description                  | Korean description; empty on 1,128 records                   |
| `description+0x00`           | u8                            | piece_count_of_partial_skill | Always `0`                                                   |
| `description+0x01`           | u16                           | skill_flags                  | Eight flags, see [`skill_flags`](#skill_flags). `2` on 21,463 records, `10` on 3,491, `42` on 2,481 |
| `description+0x03`           | u8                            | is_toggle                    | `1` on 11 records, those with bit `0x01` of `skill_flags`. `isToggleSkill` in the client Lua |
| `description+0x04`           | u8                            | can_quick_slot               | As `skillsimply.dbss`                                        |
| `description+0x05`           | u64                           | usable_weapon_type_count     | `0` on 25,757 records, up to `3`                             |
| `description+0x0D`           | u32[usable_weapon_type_count] | usable_weapon_types          | `0` basic, `1` main weapon, `2` Awakening weapon. See [`usable_weapon_types`](#usable_weapon_types) |
| `usable_weapon_types+0x00`   | u8                            | awakening_type               | `0` normal, `1` Awakening weapon (1,860 records); see [`awakening_type`](#awakening_type) |
| `usable_weapon_types+0x01`   | u8                            | skill_command_check          | `1` on 5,286 records                                         |
| `usable_weapon_types+0x02`   | u8                            | skill_alert                  | `1` on 69 records                                            |
| `usable_weapon_types+0x03`   | u8                            | is_developing_contents       | `1` on exactly the 1,250 records whose `name` and `control` are `UNKNOWN` |
| `usable_weapon_types+0x04`   | u32                           | contents_group_count         | As `skillsimply.dbss`                                        |
| `usable_weapon_types+0x08`   | u32[contents_group_count]     | contents_group_hashes        | As `skillsimply.dbss`                                        |
| `contents_group_hashes+0x00` | u32                           | exclusive_count              | The `skillsimply.dbss` count is a u64                        |
| `contents_group_hashes+0x04` | u16[exclusive_count]          | exclusive_skill_nos          | As `skillsimply.dbss`                                        |
| `exclusive_skill_nos+0x00`   | u8                            | condition                    | As `skillsimply.dbss`                                        |
| `exclusive_skill_nos+0x01`   | str16                         | pattern_control              | `commandtooltip.dbss` key such as `ARCHER_01`, `GUILD_33`; set on 7,955 records, see below |
| `pattern_control+0x00`       | u8                            | branch                       | `1` Awakening, `2` Succession, `0` neither; as `skillsimply.dbss` |
| `pattern_control+0x01`       | u32                           | text_no                      | Always `0`. The row of the texts (LOC type `10`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |
| `pattern_control+0x05`       | u16                           | skill_ui_tree_group_level    | The sheet column `SkillUITreeGroupLevel`, `0` when not set   |
| `pattern_control+0x07`       | u16                           | skill_ui_tree_group          | The sheet column `SkillUITreeGroup`, set on 7,476 records    |
| `pattern_control+0x09`       | u8                            | skill_cool_time_ui_check     | `2` on all but 9 records, which hold `1`. `0` hidden, `1` shown, `2` the sheet cell is empty |
| `pattern_control+0x0A`       | str16                         | console_command              | Always empty. The client fills it from `commandtooltip.dbss`, see [`pattern_control`](#pattern_control) |

Every one of the 30,475 records on client 3483 walks to exactly its `size`
with this layout. The shortest is 153 bytes.

### `skilltypeoffset.dbss`

The layout of [`skilloffset.dbss`](skill_dbss.md#skilloffsetdbss). Read it with
`parse_pabr_u32_offset_rows()`.

| Offset              | Type             | Field        | Notes                                        |
| ------------------- | ---------------- | ------------ | -------------------------------------------- |
| `+0x00`             | char[4]          | magic        | ASCII `PABR`                                 |
| `+0x04`             | u32              | count        | Number of index rows; `30352` on client 3458 |
| `+0x08`             | Index Row[count] | rows         | See Index Row                                |
| `rows+0x00`         | String Table     | string_table | Empty: `string_count` is `0`                 |
| `string_table+0x00` | u32              | table_start  | End of the rows, `8 + 12 * count`            |
| `string_table+0x04` | u32              | zero         | Always 0                                     |

### Index Row (12 bytes)

| Offset  | Type | Field     | Notes                                                     |
| ------- | ---- | --------- | --------------------------------------------------------- |
| `+0x00` | u32  | skill_key | `skill_no << 16 \| level`                                 |
| `+0x04` | u32  | offset    | Byte offset of the record's `payload` in `skilltype.dbss` |
| `+0x08` | u32  | size      | Payload size in bytes                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                          |
| ------- | ------------------ | ------------ | ------------------------------ |
| `+0x00` | u32                | string_count | `0`                            |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries; none here |

## Layout 4

Two ASCII paths followed `description`: `movie_path` and
`combo_movie_path`. Only the Payload differs from Layout 5.

### Payload (variable: 157 bytes + text and lists, size from `skilltypeoffset.dbss`)

| Offset                       | Type                          | Field                        | Notes                                                        |
| ---------------------------- | ----------------------------- | ---------------------------- | ------------------------------------------------------------ |
| `+0x00`                      | u32                           | skill_key                    |                                                              |
| `+0x04`                      | str16                         | name                         |                                                              |
| `name+0x00`                  | str16                         | group_name                   |                                                              |
| `group_name+0x00`            | u32                           | kind                         |                                                              |
| `group_name+0x04`            | u16                           | previous_rank_no             |                                                              |
| `group_name+0x06`            | u32                           | next_rank_count              |                                                              |
| `group_name+0x0A`            | u32[next_rank_count]          | next_rank_keys               |                                                              |
| `next_rank_keys+0x00`        | u64                           | class_mask                   |                                                              |
| `next_rank_keys+0x08`        | u64                           | servant_kinds                |                                                              |
| `next_rank_keys+0x10`        | u8                            | require_equip_type           |                                                              |
| `next_rank_keys+0x11`        | u8                            | is_weapon                    |                                                              |
| `next_rank_keys+0x12`        | u8                            | is_sub_weapon                |                                                              |
| `next_rank_keys+0x13`        | u8                            | is_extractable               |                                                              |
| `next_rank_keys+0x14`        | u8                            | is_use_avatar_mesh           |                                                              |
| `next_rank_keys+0x15`        | u8                            | range_type                   |                                                              |
| `next_rank_keys+0x16`        | u8                            | is_two_handed                |                                                              |
| `next_rank_keys+0x17`        | u8                            | equip_slot                   |                                                              |
| `next_rank_keys+0x18`        | u8                            | enchant_fail_type            |                                                              |
| `next_rank_keys+0x19`        | u16                           | max_level                    |                                                              |
| `next_rank_keys+0x1B`        | u32                           | skill_owner_type             |                                                              |
| `next_rank_keys+0x1F`        | u32                           | first_rank_key               |                                                              |
| `next_rank_keys+0x23`        | str8                          | icon_path                    |                                                              |
| `icon_path+0x00`             | str16                         | control                      |                                                              |
| `control+0x00`               | str16                         | description                  |                                                              |
| `description+0x00`           | str8                          | movie_path                   | A `.webm` skill video on 3,914 records of client 1348, e.g. `UI_Movie/Movie_Pc_Skill/9_PEM_Skill/PEM_3328.webm`; empty on every record of clients 1485, 1636, 1784, 1937, 2107 and 2243 |
| `movie_path+0x00`            | str8                          | combo_movie_path             | Empty on every record of clients 1348 to 2243 checked        |
| `combo_movie_path+0x00`      | u8                            | piece_count_of_partial_skill |                                                              |
| `combo_movie_path+0x01`      | u16                           | skill_flags                  |                                                              |
| `combo_movie_path+0x03`      | u8                            | is_toggle                    |                                                              |
| `combo_movie_path+0x04`      | u8                            | can_quick_slot               |                                                              |
| `combo_movie_path+0x05`      | u64                           | usable_weapon_type_count     |                                                              |
| `combo_movie_path+0x0D`      | u32[usable_weapon_type_count] | usable_weapon_types          |                                                              |
| `usable_weapon_types+0x00`   | u8                            | awakening_type               |                                                              |
| `usable_weapon_types+0x01`   | u8                            | skill_command_check          |                                                              |
| `usable_weapon_types+0x02`   | u8                            | skill_alert                  |                                                              |
| `usable_weapon_types+0x03`   | u8                            | is_developing_contents       |                                                              |
| `usable_weapon_types+0x04`   | u32                           | contents_group_count         |                                                              |
| `usable_weapon_types+0x08`   | u32[contents_group_count]     | contents_group_hashes        |                                                              |
| `contents_group_hashes+0x00` | u32                           | exclusive_count              |                                                              |
| `contents_group_hashes+0x04` | u16[exclusive_count]          | exclusive_skill_nos          |                                                              |
| `exclusive_skill_nos+0x00`   | u8                            | condition                    |                                                              |
| `exclusive_skill_nos+0x01`   | str16                         | pattern_control              |                                                              |
| `pattern_control+0x00`       | u8                            | branch                       |                                                              |
| `pattern_control+0x01`       | u32                           | text_no                      |                                                              |
| `pattern_control+0x05`       | u16                           | skill_ui_tree_group_level    |                                                              |
| `pattern_control+0x07`       | u16                           | skill_ui_tree_group          |                                                              |
| `pattern_control+0x09`       | u8                            | skill_cool_time_ui_check     |                                                              |
| `pattern_control+0x0A`       | str16                         | console_command              |                                                              |

## Layout 3

The Payload ended after `skill_cool_time_ui_check`: `console_command` did not exist
yet. Only the Payload differs from Layout 4.

### Payload (variable: 149 bytes + text and lists, size from `skilltypeoffset.dbss`)

| Offset                       | Type                          | Field                        | Notes |
| ---------------------------- | ----------------------------- | ---------------------------- | ----- |
| `+0x00`                      | u32                           | skill_key                    |       |
| `+0x04`                      | str16                         | name                         |       |
| `name+0x00`                  | str16                         | group_name                   |       |
| `group_name+0x00`            | u32                           | kind                         |       |
| `group_name+0x04`            | u16                           | previous_rank_no             |       |
| `group_name+0x06`            | u32                           | next_rank_count              |       |
| `group_name+0x0A`            | u32[next_rank_count]          | next_rank_keys               |       |
| `next_rank_keys+0x00`        | u64                           | class_mask                   |       |
| `next_rank_keys+0x08`        | u64                           | servant_kinds                |       |
| `next_rank_keys+0x10`        | u8                            | require_equip_type           |       |
| `next_rank_keys+0x11`        | u8                            | is_weapon                    |       |
| `next_rank_keys+0x12`        | u8                            | is_sub_weapon                |       |
| `next_rank_keys+0x13`        | u8                            | is_extractable               |       |
| `next_rank_keys+0x14`        | u8                            | is_use_avatar_mesh           |       |
| `next_rank_keys+0x15`        | u8                            | range_type                   |       |
| `next_rank_keys+0x16`        | u8                            | is_two_handed                |       |
| `next_rank_keys+0x17`        | u8                            | equip_slot                   |       |
| `next_rank_keys+0x18`        | u8                            | enchant_fail_type            |       |
| `next_rank_keys+0x19`        | u16                           | max_level                    |       |
| `next_rank_keys+0x1B`        | u32                           | skill_owner_type             |       |
| `next_rank_keys+0x1F`        | u32                           | first_rank_key               |       |
| `next_rank_keys+0x23`        | str8                          | icon_path                    |       |
| `icon_path+0x00`             | str16                         | control                      |       |
| `control+0x00`               | str16                         | description                  |       |
| `description+0x00`           | str8                          | movie_path                   |       |
| `movie_path+0x00`            | str8                          | combo_movie_path             |       |
| `combo_movie_path+0x00`      | u8                            | piece_count_of_partial_skill |       |
| `combo_movie_path+0x01`      | u16                           | skill_flags                  |       |
| `combo_movie_path+0x03`      | u8                            | is_toggle                    |       |
| `combo_movie_path+0x04`      | u8                            | can_quick_slot               |       |
| `combo_movie_path+0x05`      | u64                           | usable_weapon_type_count     |       |
| `combo_movie_path+0x0D`      | u32[usable_weapon_type_count] | usable_weapon_types          |       |
| `usable_weapon_types+0x00`   | u8                            | awakening_type               |       |
| `usable_weapon_types+0x01`   | u8                            | skill_command_check          |       |
| `usable_weapon_types+0x02`   | u8                            | skill_alert                  |       |
| `usable_weapon_types+0x03`   | u8                            | is_developing_contents       |       |
| `usable_weapon_types+0x04`   | u32                           | contents_group_count         |       |
| `usable_weapon_types+0x08`   | u32[contents_group_count]     | contents_group_hashes        |       |
| `contents_group_hashes+0x00` | u32                           | exclusive_count              |       |
| `contents_group_hashes+0x04` | u16[exclusive_count]          | exclusive_skill_nos          |       |
| `exclusive_skill_nos+0x00`   | u8                            | condition                    |       |
| `exclusive_skill_nos+0x01`   | str16                         | pattern_control              |       |
| `pattern_control+0x00`       | u8                            | branch                       |       |
| `pattern_control+0x01`       | u32                           | text_no                      |       |
| `pattern_control+0x05`       | u16                           | skill_ui_tree_group_level    |       |
| `pattern_control+0x07`       | u16                           | skill_ui_tree_group          |       |
| `pattern_control+0x09`       | u8                            | skill_cool_time_ui_check     |       |

## Layout 2

The Payload ended after `skill_ui_tree_group`: `skill_cool_time_ui_check` did
not exist yet. Only the Payload differs from Layout 3.

### Payload (variable: 148 bytes + text and lists, size from `skilltypeoffset.dbss`)

| Offset                       | Type                          | Field                        | Notes |
| ---------------------------- | ----------------------------- | ---------------------------- | ----- |
| `+0x00`                      | u32                           | skill_key                    |       |
| `+0x04`                      | str16                         | name                         |       |
| `name+0x00`                  | str16                         | group_name                   |       |
| `group_name+0x00`            | u32                           | kind                         |       |
| `group_name+0x04`            | u16                           | previous_rank_no             |       |
| `group_name+0x06`            | u32                           | next_rank_count              |       |
| `group_name+0x0A`            | u32[next_rank_count]          | next_rank_keys               |       |
| `next_rank_keys+0x00`        | u64                           | class_mask                   |       |
| `next_rank_keys+0x08`        | u64                           | servant_kinds                |       |
| `next_rank_keys+0x10`        | u8                            | require_equip_type           |       |
| `next_rank_keys+0x11`        | u8                            | is_weapon                    |       |
| `next_rank_keys+0x12`        | u8                            | is_sub_weapon                |       |
| `next_rank_keys+0x13`        | u8                            | is_extractable               |       |
| `next_rank_keys+0x14`        | u8                            | is_use_avatar_mesh           |       |
| `next_rank_keys+0x15`        | u8                            | range_type                   |       |
| `next_rank_keys+0x16`        | u8                            | is_two_handed                |       |
| `next_rank_keys+0x17`        | u8                            | equip_slot                   |       |
| `next_rank_keys+0x18`        | u8                            | enchant_fail_type            |       |
| `next_rank_keys+0x19`        | u16                           | max_level                    |       |
| `next_rank_keys+0x1B`        | u32                           | skill_owner_type             |       |
| `next_rank_keys+0x1F`        | u32                           | first_rank_key               |       |
| `next_rank_keys+0x23`        | str8                          | icon_path                    |       |
| `icon_path+0x00`             | str16                         | control                      |       |
| `control+0x00`               | str16                         | description                  |       |
| `description+0x00`           | str8                          | movie_path                   |       |
| `movie_path+0x00`            | str8                          | combo_movie_path             |       |
| `combo_movie_path+0x00`      | u8                            | piece_count_of_partial_skill |       |
| `combo_movie_path+0x01`      | u16                           | skill_flags                  |       |
| `combo_movie_path+0x03`      | u8                            | is_toggle                    |       |
| `combo_movie_path+0x04`      | u8                            | can_quick_slot               |       |
| `combo_movie_path+0x05`      | u64                           | usable_weapon_type_count     |       |
| `combo_movie_path+0x0D`      | u32[usable_weapon_type_count] | usable_weapon_types          |       |
| `usable_weapon_types+0x00`   | u8                            | awakening_type               |       |
| `usable_weapon_types+0x01`   | u8                            | skill_command_check          |       |
| `usable_weapon_types+0x02`   | u8                            | skill_alert                  |       |
| `usable_weapon_types+0x03`   | u8                            | is_developing_contents       |       |
| `usable_weapon_types+0x04`   | u32                           | contents_group_count         |       |
| `usable_weapon_types+0x08`   | u32[contents_group_count]     | contents_group_hashes        |       |
| `contents_group_hashes+0x00` | u32                           | exclusive_count              |       |
| `contents_group_hashes+0x04` | u16[exclusive_count]          | exclusive_skill_nos          |       |
| `exclusive_skill_nos+0x00`   | u8                            | condition                    |       |
| `exclusive_skill_nos+0x01`   | str16                         | pattern_control              |       |
| `pattern_control+0x00`       | u8                            | branch                       |       |
| `pattern_control+0x01`       | u32                           | text_no                      |       |
| `pattern_control+0x05`       | u16                           | skill_ui_tree_group_level    |       |
| `pattern_control+0x07`       | u16                           | skill_ui_tree_group          |       |

## Layout 1

`skill_alert` did not exist yet, so `is_developing_contents` and every
field after it sat 1 byte earlier than in Layout 2. On client 1348 the third
byte after `awakening_type` matches the fourth of client 1485 on 19,181 of
the 19,228 shared keys. Only the Payload differs from Layout 2.

### Payload (variable: 147 bytes + text and lists, size from `skilltypeoffset.dbss`)

| Offset                       | Type                          | Field                        | Notes |
| ---------------------------- | ----------------------------- | ---------------------------- | ----- |
| `+0x00`                      | u32                           | skill_key                    |       |
| `+0x04`                      | str16                         | name                         |       |
| `name+0x00`                  | str16                         | group_name                   |       |
| `group_name+0x00`            | u32                           | kind                         |       |
| `group_name+0x04`            | u16                           | previous_rank_no             |       |
| `group_name+0x06`            | u32                           | next_rank_count              |       |
| `group_name+0x0A`            | u32[next_rank_count]          | next_rank_keys               |       |
| `next_rank_keys+0x00`        | u64                           | class_mask                   |       |
| `next_rank_keys+0x08`        | u64                           | servant_kinds                |       |
| `next_rank_keys+0x10`        | u8                            | require_equip_type           |       |
| `next_rank_keys+0x11`        | u8                            | is_weapon                    |       |
| `next_rank_keys+0x12`        | u8                            | is_sub_weapon                |       |
| `next_rank_keys+0x13`        | u8                            | is_extractable               |       |
| `next_rank_keys+0x14`        | u8                            | is_use_avatar_mesh           |       |
| `next_rank_keys+0x15`        | u8                            | range_type                   |       |
| `next_rank_keys+0x16`        | u8                            | is_two_handed                |       |
| `next_rank_keys+0x17`        | u8                            | equip_slot                   |       |
| `next_rank_keys+0x18`        | u8                            | enchant_fail_type            |       |
| `next_rank_keys+0x19`        | u16                           | max_level                    |       |
| `next_rank_keys+0x1B`        | u32                           | skill_owner_type             |       |
| `next_rank_keys+0x1F`        | u32                           | first_rank_key               |       |
| `next_rank_keys+0x23`        | str8                          | icon_path                    |       |
| `icon_path+0x00`             | str16                         | control                      |       |
| `control+0x00`               | str16                         | description                  |       |
| `description+0x00`           | str8                          | movie_path                   |       |
| `movie_path+0x00`            | str8                          | combo_movie_path             |       |
| `combo_movie_path+0x00`      | u8                            | piece_count_of_partial_skill |       |
| `combo_movie_path+0x01`      | u16                           | skill_flags                  |       |
| `combo_movie_path+0x03`      | u8                            | is_toggle                    |       |
| `combo_movie_path+0x04`      | u8                            | can_quick_slot               |       |
| `combo_movie_path+0x05`      | u64                           | usable_weapon_type_count     |       |
| `combo_movie_path+0x0D`      | u32[usable_weapon_type_count] | usable_weapon_types          |       |
| `usable_weapon_types+0x00`   | u8                            | awakening_type               |       |
| `usable_weapon_types+0x01`   | u8                            | skill_command_check          |       |
| `usable_weapon_types+0x02`   | u8                            | is_developing_contents       |       |
| `usable_weapon_types+0x03`   | u32                           | contents_group_count         |       |
| `usable_weapon_types+0x07`   | u32[contents_group_count]     | contents_group_hashes        |       |
| `contents_group_hashes+0x00` | u32                           | exclusive_count              |       |
| `contents_group_hashes+0x04` | u16[exclusive_count]          | exclusive_skill_nos          |       |
| `exclusive_skill_nos+0x00`   | u8                            | condition                    |       |
| `exclusive_skill_nos+0x01`   | str16                         | pattern_control              |       |
| `pattern_control+0x00`       | u8                            | branch                       |       |
| `pattern_control+0x01`       | u32                           | text_no                      |       |
| `pattern_control+0x05`       | u16                           | skill_ui_tree_group_level    |       |
| `pattern_control+0x07`       | u16                           | skill_ui_tree_group          |       |

## `group_name`

Equal to `name` on 16,847 records. On the other 13,505 it is the name without
the rank or a qualifier: `거대한 진노 III` -> `거대한 진노`, `탈것 속도 증가 1.0%`
-> `속도 +1.0%`. Some are cut mid-phrase (`극 : 매화의 정신` -> `극 : 매화의`), so it
reads like a short label rather than a clean family name.

## `kind`

| Value | Meaning | Records | Example                                                      |
| ----- | ------- | ------- | ------------------------------------------------------------ |
| 0     | Other   | 14,382  | Item and event skills, "[Event] Energy of Happiness" (57005) |
| 1     | Active  | 10,219  | "Seismic Strike", "Fist Fury I"                              |
| 2     | Passive | 5,751   | "Mountain Aura IX" to "XVI"                                  |

## `class_mask`

Bit `n` is the class type `n` that LOC type `21` names; see
[`skillsimply.dbss` `class_mask`](skillsimply_dbss.md#class_mask). On client
1784 the 320 records with bit 31 set also have bits 32 to 63 set (for
example `0xFFFFFFFF80000040`), as a sign-extended i32 would; that client's
sheet has the 32 class columns `0` to `31` only, so bits 32 to 63 name no
class there.

## `servant_kinds`

The mask is `0` on every record of clients 1292 to 3561, so its name comes
from older clients and the sheet:

- The 2016 `gc::SkillTypeStaticStatus` has `_usableClassType` (one bool per
  class type) and right after it `_usableServantType` (one bool per servant
  type), then the equip type.
- Up to client 1261 the file stores both as one byte per entry. The second
  array has 23 bytes on clients 1118 and 1149, 24 on 1156, 27 on 1164 to 1211
  and 29 on 1217 to 1261. These are the servant kind counts of the
  `servant_flags` in [`itemenchant.dbss`](itemenchant_dbss.md) on the same
  clients. From client 1267 on both arrays are u64 masks, as `class_mask` and
  `servant_kinds` are in the item table.
- `SkillType_Table_New` has the columns `Pet_horse`, `Pet_camel`,
  `Pet_donkey`, `Pet_elephant`, `Pet_carriage2` to `Pet_boatfishing` right
  after the class columns `0` to `31`. The version 1784 sheet loader does not
  read them, which is why the mask stays empty.

## `icon_path`

The skill icon, a path relative to `ui_texture/icon/` such as
`New_Icon/04_PC_Skill/01_PC_Skill/09_PEM_Skill/PEM_Skill_3328.dds`. On client
3483 9,494 records hold a `.dds` path and 7,355 a `.png` path such as
`Real_ETC/Scroll/Icon_ETC_Scroll_00000000.png`; the rest are empty. The
parser keeps only the `.dds` paths as the skill icon.

Lower-cased under `ui_texture/icon/`, 3,452 of the 3,530 distinct `.dds`
paths exist in the client's PAZ files on client 3458; the other 78 point at
missing files (for example
`new_icon/04_pc_skill/01_pc_skill/31_prsa_skill/prsa_skill_8827.dds`).

## `awakening_type`

The value the client Lua reads with `getSkillAwakeningType()`; the client's
`CppEnums.SkillAwakeningType` names `0` `eSkillAwakeningType_Normal` and `1`
`eSkillAwakeningType_AwakeningWeapon`. In a running client 1784, read through
that call on 2026-11-13, Greatbow of Light (3458), Greatbow Training I (3905)
and Black Spirit: Luthraghon's Call I (3949) return `1` and Spirit Arrow I
(3328), Evasion (3347), Emergency Escape (92), Earth Kick I (3343), Winged
Strike I (3423) and Agile Strike I (3401) return `0`, as their records hold.

It is close to `branch` `1` without equalling it. On client 3483:

| `awakening_type` | `branch` | Records | Example                 |
| ---------------- | -------- | ------- | ----------------------- |
| `1`              | `1`      | 1,860   | Awakening weapon skills |
| `0`              | `1`      | 126     | `왕실 검술 : 본 IV`, `궤도 이탈` |
| `0`              | `2`      | 1,121   | Succession skills       |
| `0`              | `0`      | 27,368  | Everything else         |

1,824 of the 1,860 records with `1` have `require_equip_type` `57`, the
Awakening weapon.

## `skill_flags`

The client's sheet loader and the step after it set these bits, checked in the
game code of client 1784. A bit equals its `SkillType_Table_New` column on all
22,885 skills that client shares with the version 1784 server datasheets. The
meaning is the sheet comment.

| Bit    | Column               | Meaning                                                                                  | Client 1784 | Client 3561 |
| ------ | -------------------- | ---------------------------------------------------------------------------------------- | ----------: | ----------: |
| `0x01` | `IsToggle`           | Toggle skill, the same as `is_toggle`                                                    |          11 |          11 |
| `0x02` | none                 | Set on every record                                                                      |         all |         all |
| `0x04` | `IsSiegeArea`        |                                                                                          |           0 |           0 |
| `0x08` | `UiDisplayType`      | Show the guide video when used from the quick slot. `getUiDisplayType` in the client Lua |       5,440 |       6,007 |
| `0x10` | `DisableOnBattle`    | Not usable in combat                                                                     |         129 |           0 |
| `0x20` | none                 | The first rank of the skill has a row in the `Awakening_Table` sheet                     |       2,622 |       3,683 |
| `0x40` | `IsTestimonialSkill` | Recommended skill. `isTestimonialSkill` in the client Lua                                |           3 |           0 |
| `0x80` | `IsUsableFieldOnly`  | Not usable in instances                                                                  |       1,639 |       1,859 |

## `usable_weapon_types`

The sheet column `UsableWeaponType`, a cell of numbers split by spaces. Its
comment says which equipped weapon the skill slot works with: `0` basic, `1`
main weapon, `2` Awakening weapon, and any weapon when the cell is empty. The
list equals the column on all 22,885 shared skills of client 1784.

| Values    | Client 1784 | Client 3561 |
| --------- | ----------: | ----------: |
| `0, 1`    |       2,681 |       3,270 |
| `2`       |       1,150 |       1,338 |
| `1, 2`    |         122 |         128 |
| `1`       |           3 |           4 |
| `0, 1, 2` |           2 |          23 |

## `pattern_control`

The string key of the skill's row in
[`commandtooltip.dbss`](commandtooltip_dbss.md), the key command line of
the skill tooltip: that file stores `key_hash(pattern_control)`. The sheet
column is `PatternControl` (Field Names). Every set `pattern_control` has a
row on clients 1346, 1524, 1529, 1784 and 3482 (7,955 records on 3482). The
ranks of one skill line each have their own key: Earth Kick I to III and
Absolute: Earth Kick are `ARCHER_16` to `ARCHER_19`, all with the command
`F`.

Evasion (`3347`) is `ARCHER_20` and has no row in
[`skillcommand.dbss`](skillcommand_dbss.md), which holds only the Skill
Guide list; its keyboard command is `↑ + ↑`, `→ + →`, `← + ←`, `↓ + ↓`,
`SHIFT + →`, `SHIFT + ←` and `SHIFT + ↓` on client 1784. The handler shows
both commands of the row, in the user's language from LOC type `55`.

Checked in the game code of client 1784: when `control` and `console_command`
are both empty and `pattern_control` is set, the client looks the row up and
puts the keyboard text into `control` and the console text into
`console_command`. That is why the file leaves the second one empty.

## Notes

- The first keys (`0xDEAD0001`, `0xDEAC0001`) look like sentinels but are
  real skills; see [`skill.dbss` Skill Keys](skill_dbss.md#skill-keys).
- The record layout of the first four fields and the `kind` meaning come from
  bdo-data-extractor; the counts and the `group_name` reading were checked
  against client 3458.
- 28,343 of the 29,398 LOC type `10` IDs are skill numbers in this table or `skill.dbss`; 2,009
  skill numbers have no type `10` row and 1,055 type `10` IDs have no skill.
- Nothing in the file names its layout. The parser reads it with the first
  layout, in client order, under which every record ends at its size.

## Field Names

The columns are from the `SkillType_Table_New` sheet of the version 1784
server datasheets. The game code of client 1784 reads the file field by
field in Layout 4's order into the row its sheet loader fills, which gives
the column of each field. Every column with a count equals its field on all
22,885 skills in both.

| Field                                              | Column                                                                       | Equal on client 1784 | Equal on client 3561 (of 22,830) |
| -------------------------------------------------- | ---------------------------------------------------------------------------- | -------------------: | -------------------------------: |
| `name`                                             | `SkillName`                                                                  |                      |                                  |
| `group_name`                                       | `SkillShortName`                                                             |                      |                                  |
| `kind`                                             | `SkillType`                                                                  |                      |                                  |
| `previous_rank_no`                                 | `UpgradeSkillType`                                                           |               22,885 |                           22,731 |
| `class_mask`                                       | `0` to `31`                                                                  |                      |                                  |
| `require_equip_type`                               | `RequireEquipType`                                                           |                      |                                  |
| `skill_owner_type`                                 | `SkillOwnerType`                                                             |                      |                                  |
| `icon_path`                                        | `IconImageFile`                                                              |                      |                                  |
| `control`                                          | `Control`                                                                    |                      |                                  |
| `description`                                      | `Desc`                                                                       |                      |                                  |
| `movie_path`                                       | `MoviePath`                                                                  |                      |                                  |
| `combo_movie_path`                                 | `Combo_MoviePath`                                                            |                      |                                  |
| `piece_count_of_partial_skill`                     | `PieceCountOfPartialSkill`                                                   |               22,885 |                                  |
| `is_toggle`                                        | `IsToggle`                                                                   |               22,885 |                           22,829 |
| `can_quick_slot`                                   | `IsSettableQuickSlot`                                                        |               22,885 |                           22,702 |
| `usable_weapon_types`                              | `UsableWeaponType`                                                           |               22,885 |                                  |
| `awakening_type`                                   | `skillAwakeningType`                                                         |               22,885 |                                  |
| `skill_command_check`                              | `SkillCommandCheck`                                                          |               22,885 |                           22,614 |
| `skill_alert`                                      | `SkillAlert`, "tells nearby players" in Arsha's Spear                        |               22,885 |                           22,825 |
| `exclusive_skill_nos`                              | `ForbidSkillType`                                                            |                      |                                  |
| `condition`                                        | `Condition`                                                                  |                      |                                  |
| `pattern_control`                                  | `PatternControl`                                                             |                      |                                  |
| `branch`                                           | `BranchType`                                                                 |                      |                                  |
| `skill_ui_tree_group_level`, `skill_ui_tree_group` | `SkillUITreeGroupLevel`, `SkillUITreeGroup`, both `0` when either is below 1 |               22,885 |                           22,674 |
| `skill_cool_time_ui_check`                         | `SkillCoolTimeUICheck`, `2` when the cell is empty                           |               22,885 |                           22,830 |

`is_weapon` to `enchant_fail_type` have no column, see
[Equip Type Bytes](itemenchant_dbss.md#equip-type-bytes). `servant_kinds`
has its own section above. `text_no` is the row the client opens when it runs with split
language files. `console_command` is the string `getConsoleCommand` returns in
the client Lua.
