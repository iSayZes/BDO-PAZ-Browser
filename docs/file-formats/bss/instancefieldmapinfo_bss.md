# `instancefieldmapinfo.bss` Format

## Purpose

Map data per instance field: a title and description as UI string keys, a map image, a centre point and radius, participant and team limits, a territory lock, an entry item, team spawn
points and a few values without a name. The key is the
[instancefield.dbss](../dbss/instancefield_dbss.md) field key.


## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes  | Records    | Row bytes                  |
| ------ | -------------- | -------------------------- | ------ | ---------- | -------------------------- |
| 12     | 2503 and later | `instancefieldmapinfo.bss` | 44,571 | 193 Record | 196 to 228, 199 on average |
| 11     | 2025 to 2498   | `instancefieldmapinfo.bss` | 35,029 | 153 Record | 192 to 204, 193 on average |
| 10     | 2011           | `instancefieldmapinfo.bss` | 29,617 | 131 Record | 184 to 192, 185 on average |
| 9      | 1685 to 2005   | `instancefieldmapinfo.bss` | 22,625 | 122 Record | 180                        |
| 8      | 1659 to 1680   | `instancefieldmapinfo.bss` | 8,496  | 51 Record  | 156                        |
| 7      | 1622 to 1649   | `instancefieldmapinfo.bss` | 5,314  | 31 Record  | 154                        |
| 6      | 1608 to 1614   | `instancefieldmapinfo.bss` | 2,511  | 14 Record  | 153                        |
| 5      | 1565 to 1602   | `instancefieldmapinfo.bss` | 1,057  | 13 Record  | 51                         |
| 4      | 1481 to 1559   | `instancefieldmapinfo.bss` | 933    | 12 Record  | 47                         |
| 3      | 1439 to 1474   | `instancefieldmapinfo.bss` | 404    | 10 Record  | 35                         |
| 2      | 1416 to 1433   | `instancefieldmapinfo.bss` | 302    | 8 Record   | 31                         |
| 1      | 1409           | `instancefieldmapinfo.bss` | 174    | 4 Record   | 30                         |

| Layout | File                       | Known             | Unknown        |
| ------ | -------------------------- | ----------------- | -------------- |
| 12     | `instancefieldmapinfo.bss` | 41,231 B (92.5%)  | 3,340 B (7.5%) |
| 11     | `instancefieldmapinfo.bss` | 32,417 B (92.5%)  | 2,612 B (7.5%) |
| 10     | `instancefieldmapinfo.bss` | 28,473 B (96.1%)  | 1,144 B (3.9%) |
| 9      | `instancefieldmapinfo.bss` | 22,625 B (100.0%) | 0 B (0.0%)     |
| 8      | `instancefieldmapinfo.bss` | 8,496 B (100.0%)  | 0 B (0.0%)     |
| 7      | `instancefieldmapinfo.bss` | 5,314 B (100.0%)  | 0 B (0.0%)     |
| 6      | `instancefieldmapinfo.bss` | 2,511 B (100.0%)  | 0 B (0.0%)     |
| 5      | `instancefieldmapinfo.bss` | 1,057 B (100.0%)  | 0 B (0.0%)     |
| 4      | `instancefieldmapinfo.bss` | 933 B (100.0%)    | 0 B (0.0%)     |
| 3      | `instancefieldmapinfo.bss` | 404 B (100.0%)    | 0 B (0.0%)     |
| 2      | `instancefieldmapinfo.bss` | 302 B (100.0%)    | 0 B (0.0%)     |
| 1      | `instancefieldmapinfo.bss` | 174 B (100.0%)    | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3561   | Layout 12 | `5a0d51c27e51`  |
| 3537   | Layout 12 | `5a0d51c27e51`  |
| 3483   | Layout 12 | `5a0d51c27e51`  |
| 3482   | Layout 12 | `5a0d51c27e51`  |
| 3474   | Layout 12 | `5a0d51c27e51`  |
| 3473   | Layout 12 | `5a0d51c27e51`  |
| 3464   | Layout 12 | `5a0d51c27e51`  |
| 3458   | Layout 12 | `5a0d51c27e51`  |
| 3454   | Layout 12 | `5a0d51c27e51`  |
| 3444   | Layout 12 | `5a0d51c27e51`  |
| 3435   | Layout 12 | `5a0d51c27e51`  |
| 3426   | Layout 12 | `5a0d51c27e51`  |
| 3418   | Layout 12 | `5a0d51c27e51`  |
| 3412   | Layout 12 | `5a0d51c27e51`  |
| 3402   | Layout 12 | `5a0d51c27e51`  |
| 3396   | Layout 12 | `5a0d51c27e51`  |
| 3387   | Layout 12 | `5a0d51c27e51`  |
| 3381   | Layout 12 | `5a0d51c27e51`  |
| 3373   | Layout 12 | `5a0d51c27e51`  |
| 3364   | Layout 12 | `5a0d51c27e51`  |
| 3356   | Layout 12 | `5a0d51c27e51`  |
| 3349   | Layout 12 | `5a0d51c27e51`  |
| 3342   | Layout 12 | `5a0d51c27e51`  |
| 3335   | Layout 12 | `5a0d51c27e51`  |
| 3326   | Layout 12 | `5a0d51c27e51`  |
| 3321   | Layout 12 | `5a0d51c27e51`  |
| 3314   | Layout 12 | `5a0d51c27e51`  |
| 3303   | Layout 12 | `5a0d51c27e51`  |
| 3302   | Layout 12 | `5a0d51c27e51`  |
| 3293   | Layout 12 | `5a0d51c27e51`  |
| 3283   | Layout 12 | `5a0d51c27e51`  |
| 3275   | Layout 12 | `5a0d51c27e51`  |
| 3267   | Layout 12 | `5a0d51c27e51`  |
| 3258   | Layout 12 | `5a0d51c27e51`  |
| 3251   | Layout 12 | `5a0d51c27e51`  |
| 3242   | Layout 12 | `5a0d51c27e51`  |
| 3235   | Layout 12 | `5a0d51c27e51`  |
| 3229   | Layout 12 | `5a0d51c27e51`  |
| 3212   | Layout 12 | `5a0d51c27e51`  |
| 3203   | Layout 12 | `5a0d51c27e51`  |
| 3193   | Layout 12 | `5a0d51c27e51`  |
| 3186   | Layout 12 | `5a0d51c27e51`  |
| 3177   | Layout 12 | `5a0d51c27e51`  |
| 3169   | Layout 12 | `5a0d51c27e51`  |
| 3158   | Layout 12 | `5a0d51c27e51`  |
| 3151   | Layout 12 | `5a0d51c27e51`  |
| 3144   | Layout 12 | `5a0d51c27e51`  |
| 3133   | Layout 12 | `5a0d51c27e51`  |
| 3125   | Layout 12 | `5a0d51c27e51`  |
| 3118   | Layout 12 | `5a0d51c27e51`  |
| 3111   | Layout 12 | `5a0d51c27e51`  |
| 3103   | Layout 12 | `5a0d51c27e51`  |
| 3095   | Layout 12 | `5a0d51c27e51`  |
| 3086   | Layout 12 | `5a0d51c27e51`  |
| 3072   | Layout 12 | `5a0d51c27e51`  |
| 3062   | Layout 12 | `5a0d51c27e51`  |
| 3052   | Layout 12 | `5a0d51c27e51`  |
| 3045   | Layout 12 | `5a0d51c27e51`  |
| 3037   | Layout 12 | `5a0d51c27e51`  |
| 3030   | Layout 12 | `5a0d51c27e51`  |
| 3021   | Layout 12 | `5a0d51c27e51`  |
| 3012   | Layout 12 | `5a0d51c27e51`  |
| 3002   | Layout 12 | `5a0d51c27e51`  |
| 2995   | Layout 12 | `5a0d51c27e51`  |
| 2987   | Layout 12 | `5a0d51c27e51`  |
| 2978   | Layout 12 | `5a0d51c27e51`  |
| 2970   | Layout 12 | `5a0d51c27e51`  |
| 2959   | Layout 12 | `5a0d51c27e51`  |
| 2951   | Layout 12 | `5a0d51c27e51`  |
| 2942   | Layout 12 | `5a0d51c27e51`  |
| 2935   | Layout 12 | `5a0d51c27e51`  |
| 2932   | Layout 12 | `5a0d51c27e51`  |
| 2923   | Layout 12 | `5a0d51c27e51`  |
| 2919   | Layout 12 | `5a0d51c27e51`  |
| 2907   | Layout 12 | `5a0d51c27e51`  |
| 2900   | Layout 12 | `5a0d51c27e51`  |
| 2891   | Layout 12 | `5a0d51c27e51`  |
| 2882   | Layout 12 | `5a0d51c27e51`  |
| 2872   | Layout 12 | `5a0d51c27e51`  |
| 2863   | Layout 12 | `5a0d51c27e51`  |
| 2855   | Layout 12 | `5a0d51c27e51`  |
| 2849   | Layout 12 | `5a0d51c27e51`  |
| 2844   | Layout 12 | `5a0d51c27e51`  |
| 2834   | Layout 12 | `5a0d51c27e51`  |
| 2825   | Layout 12 | `5a0d51c27e51`  |
| 2819   | Layout 12 | `5a0d51c27e51`  |
| 2811   | Layout 12 | `5a0d51c27e51`  |
| 2803   | Layout 12 | `5a0d51c27e51`  |
| 2794   | Layout 12 | `5a0d51c27e51`  |
| 2783   | Layout 12 | `5a0d51c27e51`  |
| 2774   | Layout 12 | `5a0d51c27e51`  |
| 2765   | Layout 12 | `5a0d51c27e51`  |
| 2756   | Layout 12 | `5a0d51c27e51`  |
| 2750   | Layout 12 | `5a0d51c27e51`  |
| 2743   | Layout 12 | `5a0d51c27e51`  |
| 2736   | Layout 12 | `5a0d51c27e51`  |
| 2726   | Layout 12 | `5a0d51c27e51`  |
| 2717   | Layout 12 | `5a0d51c27e51`  |
| 2709   | Layout 12 | `5a0d51c27e51`  |
| 2703   | Layout 12 | `5a0d51c27e51`  |
| 2695   | Layout 12 | `5a0d51c27e51`  |
| 2684   | Layout 12 | `5a0d51c27e51`  |
| 2672   | Layout 12 | `5a0d51c27e51`  |
| 2665   | Layout 12 | `5a0d51c27e51`  |
| 2657   | Layout 12 | `5a0d51c27e51`  |
| 2649   | Layout 12 | `5a0d51c27e51`  |
| 2644   | Layout 12 | `5a0d51c27e51`  |
| 2637   | Layout 12 | `5a0d51c27e51`  |
| 2629   | Layout 12 | `5a0d51c27e51`  |
| 2619   | Layout 12 | `5a0d51c27e51`  |
| 2612   | Layout 12 | `5a0d51c27e51`  |
| 2606   | Layout 12 | `5a0d51c27e51`  |
| 2602   | Layout 12 | `5a0d51c27e51`  |
| 2601   | Layout 12 | `5a0d51c27e51`  |
| 2592   | Layout 12 | `5a0d51c27e51`  |
| 2583   | Layout 12 | `5a0d51c27e51`  |
| 2575   | Layout 12 | `5a0d51c27e51`  |
| 2567   | Layout 12 | `5a0d51c27e51`  |
| 2560   | Layout 12 | `5a0d51c27e51`  |
| 2553   | Layout 12 | `5a0d51c27e51`  |
| 2545   | Layout 12 | `5a0d51c27e51`  |
| 2538   | Layout 12 | `5a0d51c27e51`  |
| 2529   | Layout 12 | `5a0d51c27e51`  |
| 2519   | Layout 12 | `5a0d51c27e51`  |
| 2513   | Layout 12 | `5a0d51c27e51`  |
| 2510   | Layout 12 | `5a0d51c27e51`  |
| 2507   | Layout 12 | `5a0d51c27e51`  |
| 2503   | Layout 12 | `5a0d51c27e51`  |
| 2498   | Layout 11 | `5a0d51c27e51`  |
| 2492   | Layout 11 | `5a0d51c27e51`  |
| 2487   | Layout 11 | `5a0d51c27e51`  |
| 2480   | Layout 11 | `5a0d51c27e51`  |
| 2474   | Layout 11 | `5a0d51c27e51`  |
| 2468   | Layout 11 | `5a0d51c27e51`  |
| 2460   | Layout 11 | `5a0d51c27e51`  |
| 2453   | Layout 11 | `5a0d51c27e51`  |
| 2444   | Layout 11 | `5a0d51c27e51`  |
| 2438   | Layout 11 | `5a0d51c27e51`  |
| 2434   | Layout 11 | `5a0d51c27e51`  |
| 2429   | Layout 11 | `5a0d51c27e51`  |
| 2421   | Layout 11 | `5a0d51c27e51`  |
| 2414   | Layout 11 | `5a0d51c27e51`  |
| 2407   | Layout 11 | `5a0d51c27e51`  |
| 2401   | Layout 11 | `5a0d51c27e51`  |
| 2397   | Layout 11 | `5a0d51c27e51`  |
| 2393   | Layout 11 | `5a0d51c27e51`  |
| 2384   | Layout 11 | `5a0d51c27e51`  |
| 2378   | Layout 11 | `5a0d51c27e51`  |
| 2372   | Layout 11 | `5a0d51c27e51`  |
| 2358   | Layout 11 | `5a0d51c27e51`  |
| 2352   | Layout 11 | `5a0d51c27e51`  |
| 2347   | Layout 11 | `5a0d51c27e51`  |
| 2343   | Layout 11 | `5a0d51c27e51`  |
| 2335   | Layout 11 | `5a0d51c27e51`  |
| 2327   | Layout 11 | `5a0d51c27e51`  |
| 2324   | Layout 11 | `5a0d51c27e51`  |
| 2319   | Layout 11 | `5a0d51c27e51`  |
| 2313   | Layout 11 | `5a0d51c27e51`  |
| 2308   | Layout 11 | `5a0d51c27e51`  |
| 2302   | Layout 11 | `5a0d51c27e51`  |
| 2295   | Layout 11 | `5a0d51c27e51`  |
| 2290   | Layout 11 | `5a0d51c27e51`  |
| 2284   | Layout 11 | `5a0d51c27e51`  |
| 2276   | Layout 11 | `5a0d51c27e51`  |
| 2269   | Layout 11 | `5a0d51c27e51`  |
| 2259   | Layout 11 | `5a0d51c27e51`  |
| 2250   | Layout 11 | `5a0d51c27e51`  |
| 2243   | Layout 11 | `5a0d51c27e51`  |
| 2235   | Layout 11 | `5a0d51c27e51`  |
| 2229   | Layout 11 | `5a0d51c27e51`  |
| 2224   | Layout 11 | `5a0d51c27e51`  |
| 2218   | Layout 11 | `5a0d51c27e51`  |
| 2215   | Layout 11 | `5a0d51c27e51`  |
| 2207   | Layout 11 | `5a0d51c27e51`  |
| 2203   | Layout 11 | `5a0d51c27e51`  |
| 2196   | Layout 11 | `5a0d51c27e51`  |
| 2192   | Layout 11 | `5a0d51c27e51`  |
| 2189   | Layout 11 | `5a0d51c27e51`  |
| 2183   | Layout 11 | `5a0d51c27e51`  |
| 2179   | Layout 11 | `5a0d51c27e51`  |
| 2171   | Layout 11 | `5a0d51c27e51`  |
| 2163   | Layout 11 | `5a0d51c27e51`  |
| 2156   | Layout 11 | `5a0d51c27e51`  |
| 2151   | Layout 11 | `5a0d51c27e51`  |
| 2147   | Layout 11 | `5a0d51c27e51`  |
| 2142   | Layout 11 | `5a0d51c27e51`  |
| 2138   | Layout 11 | `5a0d51c27e51`  |
| 2134   | Layout 11 | `5a0d51c27e51`  |
| 2130   | Layout 11 | `5a0d51c27e51`  |
| 2122   | Layout 11 | `5a0d51c27e51`  |
| 2107   | Layout 11 | `5a0d51c27e51`  |
| 2098   | Layout 11 | `5a0d51c27e51`  |
| 2089   | Layout 11 | `5a0d51c27e51`  |
| 2081   | Layout 11 | `5a0d51c27e51`  |
| 2073   | Layout 11 | `5a0d51c27e51`  |
| 2067   | Layout 11 | `5a0d51c27e51`  |
| 2063   | Layout 11 | `5a0d51c27e51`  |
| 2059   | Layout 11 | `5a0d51c27e51`  |
| 2052   | Layout 11 | `5a0d51c27e51`  |
| 2044   | Layout 11 | `5a0d51c27e51`  |
| 2039   | Layout 11 | `5a0d51c27e51`  |
| 2032   | Layout 11 | `5a0d51c27e51`  |
| 2025   | Layout 11 | `5a0d51c27e51`  |
| 2011   | Layout 10 | `5a0d51c27e51`  |
| 2005   | Layout 9  | `5a0d51c27e51`  |
| 2000   | Layout 9  | `5a0d51c27e51`  |
| 1996   | Layout 9  | `5a0d51c27e51`  |
| 1991   | Layout 9  | `5a0d51c27e51`  |
| 1985   | Layout 9  | `5a0d51c27e51`  |
| 1980   | Layout 9  | `5a0d51c27e51`  |
| 1969   | Layout 9  | `5a0d51c27e51`  |
| 1964   | Layout 9  | `5a0d51c27e51`  |
| 1958   | Layout 9  | `5a0d51c27e51`  |
| 1950   | Layout 9  | `5a0d51c27e51`  |
| 1945   | Layout 9  | `5a0d51c27e51`  |
| 1937   | Layout 9  | `5a0d51c27e51`  |
| 1933   | Layout 9  | `5a0d51c27e51`  |
| 1927   | Layout 9  | `5a0d51c27e51`  |
| 1921   | Layout 9  | `5a0d51c27e51`  |
| 1914   | Layout 9  | `5a0d51c27e51`  |
| 1908   | Layout 9  | `5a0d51c27e51`  |
| 1897   | Layout 9  | `5a0d51c27e51`  |
| 1892   | Layout 9  | `5a0d51c27e51`  |
| 1886   | Layout 9  | `5a0d51c27e51`  |
| 1881   | Layout 9  | `5a0d51c27e51`  |
| 1871   | Layout 9  | `5a0d51c27e51`  |
| 1866   | Layout 9  | `5a0d51c27e51`  |
| 1862   | Layout 9  | `5a0d51c27e51`  |
| 1854   | Layout 9  | `5a0d51c27e51`  |
| 1846   | Layout 9  | `5a0d51c27e51`  |
| 1838   | Layout 9  | `5a0d51c27e51`  |
| 1832   | Layout 9  | `5a0d51c27e51`  |
| 1826   | Layout 9  | `5a0d51c27e51`  |
| 1822   | Layout 9  | `5a0d51c27e51`  |
| 1818   | Layout 9  | `5a0d51c27e51`  |
| 1804   | Layout 9  | `5a0d51c27e51`  |
| 1794   | Layout 9  | `5a0d51c27e51`  |
| 1790   | Layout 9  | `5a0d51c27e51`  |
| 1784   | Layout 9  | `5a0d51c27e51`  |
| 1774   | Layout 9  | `5a0d51c27e51`  |
| 1771   | Layout 9  | `5a0d51c27e51`  |
| 1762   | Layout 9  | `5a0d51c27e51`  |
| 1759   | Layout 9  | `5a0d51c27e51`  |
| 1754   | Layout 9  | `5a0d51c27e51`  |
| 1749   | Layout 9  | `5a0d51c27e51`  |
| 1743   | Layout 9  | `5a0d51c27e51`  |
| 1737   | Layout 9  | `5a0d51c27e51`  |
| 1731   | Layout 9  | `5a0d51c27e51`  |
| 1725   | Layout 9  | `5a0d51c27e51`  |
| 1717   | Layout 9  | `5a0d51c27e51`  |
| 1710   | Layout 9  | `5a0d51c27e51`  |
| 1704   | Layout 9  | `5a0d51c27e51`  |
| 1698   | Layout 9  | `5a0d51c27e51`  |
| 1690   | Layout 9  | `5a0d51c27e51`  |
| 1685   | Layout 9  | `5a0d51c27e51`  |
| 1680   | Layout 8  | `5a0d51c27e51`  |
| 1674   | Layout 8  | `5a0d51c27e51`  |
| 1668   | Layout 8  | `5a0d51c27e51`  |
| 1659   | Layout 8  | `5a0d51c27e51`  |
| 1649   | Layout 7  | `5a0d51c27e51`  |
| 1642   | Layout 7  | `5a0d51c27e51`  |
| 1636   | Layout 7  | `5a0d51c27e51`  |
| 1628   | Layout 7  | `5a0d51c27e51`  |
| 1622   | Layout 7  | `5a0d51c27e51`  |
| 1614   | Layout 6  | `5a0d51c27e51`  |
| 1608   | Layout 6  | `5a0d51c27e51`  |
| 1602   | Layout 5  | `5a0d51c27e51`  |
| 1598   | Layout 5  | `5a0d51c27e51`  |
| 1594   | Layout 5  | `5a0d51c27e51`  |
| 1590   | Layout 5  | `5a0d51c27e51`  |
| 1587   | Layout 5  | `5a0d51c27e51`  |
| 1584   | Layout 5  | `5a0d51c27e51`  |
| 1579   | Layout 5  | `5a0d51c27e51`  |
| 1572   | Layout 5  | `5a0d51c27e51`  |
| 1565   | Layout 5  | `5a0d51c27e51`  |
| 1559   | Layout 4  | `5a0d51c27e51`  |
| 1554   | Layout 4  | `5a0d51c27e51`  |
| 1547   | Layout 4  | `5a0d51c27e51`  |
| 1537   | Layout 4  | `5a0d51c27e51`  |
| 1529   | Layout 4  | `5a0d51c27e51`  |
| 1524   | Layout 4  | `5a0d51c27e51`  |
| 1519   | Layout 4  | `5a0d51c27e51`  |
| 1509   | Layout 4  | `5a0d51c27e51`  |
| 1506   | Layout 4  | `5a0d51c27e51`  |
| 1504   | Layout 4  | `5a0d51c27e51`  |
| 1500   | Layout 4  | `5a0d51c27e51`  |
| 1493   | Layout 4  | `5a0d51c27e51`  |
| 1489   | Layout 4  | `5a0d51c27e51`  |
| 1485   | Layout 4  | `5a0d51c27e51`  |
| 1481   | Layout 4  | `5a0d51c27e51`  |
| 1474   | Layout 3  | `5a0d51c27e51`  |
| 1466   | Layout 3  | `5a0d51c27e51`  |
| 1462   | Layout 3  | `5a0d51c27e51`  |
| 1459   | Layout 3  | `5a0d51c27e51`  |
| 1453   | Layout 3  | `5a0d51c27e51`  |
| 1450   | Layout 3  | `5a0d51c27e51`  |
| 1445   | Layout 3  | `5a0d51c27e51`  |
| 1439   | Layout 3  | `5a0d51c27e51`  |
| 1433   | Layout 2  | `5a0d51c27e51`  |
| 1430   | Layout 2  | `5a0d51c27e51`  |
| 1426   | Layout 2  | `5a0d51c27e51`  |
| 1421   | Layout 2  | `5a0d51c27e51`  |
| 1417   | Layout 2  | `5a0d51c27e51`  |
| 1416   | Layout 2  | `5a0d51c27e51`  |
| 1409   | Layout 1  | `5a0d51c27e51`  |
| 1405   | No file   | `5a0d51c27e51`  |
| 1401   | No file   | `5a0d51c27e51`  |
| 1396   | No file   | `5a0d51c27e51`  |
| 1391   | No file   | `5a0d51c27e51`  |
| 1390   | No file   | `5a0d51c27e51`  |
| 1386   | No file   | `5a0d51c27e51`  |
| 1381   | No file   | `5a0d51c27e51`  |
| 1379   | No file   | `5a0d51c27e51`  |
| 1372   | No file   | `5a0d51c27e51`  |
| 1366   | No file   | `5a0d51c27e51`  |
| 1364   | No file   | `5a0d51c27e51`  |
| 1363   | No file   | `5a0d51c27e51`  |
| 1360   | No file   | `5a0d51c27e51`  |
| 1358   | No file   | `5a0d51c27e51`  |
| 1355   | No file   | `5a0d51c27e51`  |
| 1351   | No file   | `5a0d51c27e51`  |
| 1348   | No file   | `5a0d51c27e51`  |
| 1346   | No file   | `5a0d51c27e51`  |
| 1341   | No file   | `5a0d51c27e51`  |
| 1340   | No file   | `5a0d51c27e51`  |
| 1338   | No file   | `5a0d51c27e51`  |
| 1335   | No file   | `5a0d51c27e51`  |
| 1333   | No file   | `5a0d51c27e51`  |
| 1329   | No file   | `5a0d51c27e51`  |
| 1327   | No file   | `5a0d51c27e51`  |
| 1324   | No file   | `5a0d51c27e51`  |
| 1321   | No file   | `5a0d51c27e51`  |
| 1319   | No file   | `5a0d51c27e51`  |
| 1318   | No file   | `5a0d51c27e51`  |
| 1316   | No file   | `5a0d51c27e51`  |
| 1313   | No file   | `5a0d51c27e51`  |
| 1311   | No file   | `5a0d51c27e51`  |
| 1309   | No file   | `5a0d51c27e51`  |
| 1304   | No file   | `5a0d51c27e51`  |
| 1292   | No file   | `5a0d51c27e51`  |
| 1286   | No file   | `5a0d51c27e51`  |
| 1280   | No file   | `5a0d51c27e51`  |
| 1276   | No file   | `5a0d51c27e51`  |
| 1267   | No file   | `5a0d51c27e51`  |
| 1261   | No file   | `5a0d51c27e51`  |
| 1256   | No file   | `5a0d51c27e51`  |
| 1250   | No file   | `5a0d51c27e51`  |
| 1246   | No file   | `5a0d51c27e51`  |
| 1239   | No file   | `5a0d51c27e51`  |
| 1230   | No file   | `5a0d51c27e51`  |
| 1226   | No file   | `5a0d51c27e51`  |
| 1220   | No file   | `5a0d51c27e51`  |
| 1217   | No file   | `5a0d51c27e51`  |
| 1211   | No file   | `5a0d51c27e51`  |
| 1210   | No file   | `5a0d51c27e51`  |
| 1208   | No file   | `5a0d51c27e51`  |
| 1203   | No file   | `5a0d51c27e51`  |
| 1197   | No file   | `5a0d51c27e51`  |
| 1194   | No file   | `5a0d51c27e51`  |
| 1192   | No file   | `5a0d51c27e51`  |
| 1187   | No file   | `5a0d51c27e51`  |
| 1183   | No file   | `5a0d51c27e51`  |
| 1177   | No file   | `5a0d51c27e51`  |
| 1173   | No file   | `5a0d51c27e51`  |
| 1167   | No file   | `5a0d51c27e51`  |
| 1164   | No file   | `5a0d51c27e51`  |
| 1156   | No file   | `5a0d51c27e51`  |
| 1149   | No file   | `5a0d51c27e51`  |
| 1144   | No file   | `5a0d51c27e51`  |
| 1137   | No file   | `5a0d51c27e51`  |
| 1132   | No file   | `5a0d51c27e51`  |
| 1127   | No file   | `5a0d51c27e51`  |
| 1122   | No file   | `5a0d51c27e51`  |
| 1118   | No file   | `5a0d51c27e51`  |
| 1114   | No file   | `5a0d51c27e51`  |
| 1109   | No file   | `5a0d51c27e51`  |
| 1102   | No file   | `5a0d51c27e51`  |
| 1096   | No file   | `5a0d51c27e51`  |
| 1088   | No file   | `5a0d51c27e51`  |
| 1081   | No file   | `5a0d51c27e51`  |
| 1076   | No file   | `5a0d51c27e51`  |
| 1069   | No file   | `5a0d51c27e51`  |
| 1064   | No file   | `5a0d51c27e51`  |
| 1058   | No file   | `5a0d51c27e51`  |
| 1051   | No file   | `5a0d51c27e51`  |
| 1044   | No file   | `5a0d51c27e51`  |
| 1036   | No file   | `5a0d51c27e51`  |
| 1026   | No file   | `5a0d51c27e51`  |
| 1016   | No file   | `5a0d51c27e51`  |
| 1009   | No file   | `5a0d51c27e51`  |
| 1005   | No file   | `5a0d51c27e51`  |
| 1000   | No file   | `5a0d51c27e51`  |
| 998    | No file   | `5a0d51c27e51`  |
| 990    | No file   | `5a0d51c27e51`  |
| 979    | No file   | `5a0d51c27e51`  |
| 972    | No file   | `5a0d51c27e51`  |
| 963    | No file   | `5a0d51c27e51`  |
| 955    | No file   | `5a0d51c27e51`  |
| 946    | No file   | `5a0d51c27e51`  |
| 938    | No file   | `5a0d51c27e51`  |
| 927    | No file   | `5a0d51c27e51`  |
| 911    | No file   | `5a0d51c27e51`  |
| 904    | No file   | `5a0d51c27e51`  |
| 899    | No file   | `5a0d51c27e51`  |
| 894    | No file   | `5a0d51c27e51`  |
| 885    | No file   | `5a0d51c27e51`  |
| 879    | No file   | `5a0d51c27e51`  |
| 872    | No file   | `5a0d51c27e51`  |
| 864    | No file   | `5a0d51c27e51`  |
| 855    | No file   | `5a0d51c27e51`  |
| 853    | No file   | `5a0d51c27e51`  |
| 845    | No file   | `5a0d51c27e51`  |
| 837    | No file   | `5a0d51c27e51`  |
| 829    | No file   | `5a0d51c27e51`  |
| 822    | No file   | `5a0d51c27e51`  |
| 814    | No file   | `5a0d51c27e51`  |
| 805    | No file   | `5a0d51c27e51`  |
| 794    | No file   | `5a0d51c27e51`  |
| 787    | No file   | `5a0d51c27e51`  |
| 780    | No file   | `5a0d51c27e51`  |
| 771    | No file   | `5a0d51c27e51`  |
| 760    | No file   | `5a0d51c27e51`  |
| 748    | No file   | `5a0d51c27e51`  |
| 741    | No file   | `5a0d51c27e51`  |
| 736    | No file   | `5a0d51c27e51`  |
| 731    | No file   | `5a0d51c27e51`  |
| 723    | No file   | `5a0d51c27e51`  |
| 711    | No file   | `5a0d51c27e51`  |
| 707    | No file   | `5a0d51c27e51`  |
| 697    | No file   | `5a0d51c27e51`  |
| 689    | No file   | `5a0d51c27e51`  |
| 683    | No file   | `5a0d51c27e51`  |
| 678    | No file   | `5a0d51c27e51`  |
| 670    | No file   | `5a0d51c27e51`  |
| 661    | No file   | `5a0d51c27e51`  |
| 656    | No file   | `5a0d51c27e51`  |
| 652    | No file   | `5a0d51c27e51`  |
| 643    | No file   | `5a0d51c27e51`  |
| 637    | No file   | `5a0d51c27e51`  |
| 630    | No file   | `5a0d51c27e51`  |
| 627    | No file   | `5a0d51c27e51`  |
| 621    | No file   | `5a0d51c27e51`  |
| 617    | No file   | `5a0d51c27e51`  |
| 615    | No file   | `5a0d51c27e51`  |
| 606    | No file   | `5a0d51c27e51`  |
| 599    | No file   | `5a0d51c27e51`  |
| 592    | No file   | `5a0d51c27e51`  |
| 586    | No file   | `5a0d51c27e51`  |
| 577    | No file   | `5a0d51c27e51`  |
| 569    | No file   | `5a0d51c27e51`  |
| 561    | No file   | `5a0d51c27e51`  |
| 554    | No file   | `5a0d51c27e51`  |
| 542    | No file   | `5a0d51c27e51`  |
| 532    | No file   | `5a0d51c27e51`  |
| 531    | No file   | `5a0d51c27e51`  |
| 526    | No file   | `5a0d51c27e51`  |
| 521    | No file   | `5a0d51c27e51`  |
| 517    | No file   | `5a0d51c27e51`  |
| 510    | No file   | `5a0d51c27e51`  |
| 508    | No file   | `5a0d51c27e51`  |
| 504    | No file   | `5a0d51c27e51`  |
| 497    | No file   | `5a0d51c27e51`  |
| 491    | No file   | `5a0d51c27e51`  |
| 485    | No file   | `5a0d51c27e51`  |
| 478    | No file   | `5a0d51c27e51`  |
| 472    | No file   | `5a0d51c27e51`  |
| 466    | No file   | `5a0d51c27e51`  |
| 457    | No file   | `5a0d51c27e51`  |
| 452    | No file   | `5a0d51c27e51`  |
| 449    | No file   | `5a0d51c27e51`  |
| 435    | No file   | `5a0d51c27e51`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                       |
| --------------------- | -------- | ---------------------------------------------------------- |
| `stringtable.bss`     | Optional | Hashes of the `GAME` sheet keys that `title` and `description` store; without it both columns show the key |
| `languagedata_*.loc`  | Optional | LOC type 37 text under those hashes; item names (LOC type 0) |
| `instancefield.dbss`  | Optional | The internal field name per key, through the `INSTANCE_FIELD_NAME` lookup index |

All multi-byte values are little-endian.

## Layout 12

### File Layout

A PABR file with variable-size records and the counted string table that
`exploration.bss` and `npcsimply.bss` also end with (`_common/pabr_strings.py`).
The records end exactly where the string table starts.

| Offset              | Type          | Field              | Notes                               |
| ------------------- | ------------- | ------------------ | ----------------------------------- |
| `+0x00`             | char[4]       | magic              | `PABR`                              |
| `+0x04`             | u32           | count              | Number of records                   |
| `+0x08`             | Record[count] | records            | `count` x record, not sorted by key |
| `records+0x00`      | String Table  | string_table       | See String Table                    |
| `string_table+0x00` | u32           | string_table_start | Offset of the string table          |
| `string_table+0x04` | u32           | zero               | `0`                                 |

### String Table (variable: 4 bytes + strings)

String table entry 0 is the empty string; a string index of `0` means none.

| Offset  | Type               | Field        | Notes                |
| ------- | ------------------ | ------------ | -------------------- |
| `+0x00` | u32                | string_count | Number of strings    |
| `+0x04` | pstr[string_count] | strings      | Shared PABR entries  |

### Record (variable: 196 bytes + lists)

| Offset               | Type                     | Field              | Notes |
| -------------------- | ------------------------ | ------------------ | ----- |
| `+0x00`              | u16                      | key                | `instancefield.dbss` key |
| `+0x02`              | u32                      | max_user           | Most participants: `6` on Solare arenas, `30` on guild matches, `40` on most Crimson fields and Oasis servers, `3000` on the `MajorSiege_*` maps |
| `+0x06`              | u32                      | max_team_count     | `1`, or `2` on team battles (Solare arenas, guild matches, Crimson fields, `PAPUCRIO_ARENA`, `CrewBattle`, `Edania_Field_1vs1`) |
| `+0x0A`              | f32                      | x                  | World position (centimetres); all `0` when unset |
| `+0x0E`              | f32                      | y                  | |
| `+0x12`              | f32                      | z                  | |
| `+0x16`              | f32                      | radius             | Centimetres around that position (`9000` on `Solare_Arena_Reed`); `0` when unset |
| `+0x1A`              | u32                      | title              | String index of a `GAME` sheet key (`LUA_LOCALWAR_SERVERNAME_MAP_1`, `INSTANCEDUNGEONDATA_A1_001_NAME`) |
| `+0x1E`              | u32                      | description        | String index of a `GAME` sheet key (`INSTANCEDUNGEONDATA_A1_001_DESC`) |
| `+0x22`              | u8                       | is_season_only     | `1` on six Crimson field records (keys 11, 12, 17, 18, 22, 24), else `0` |
| `+0x23`              | u32                      | min_user           | Fewest participants; equals `max_team_count` except on `Edania_Field_1vs1` (`1`), horse races (`2`, `3`, `5`) and `Yonggung` (`7`). Never above `max_user` |
| `+0x27`              | u32                      | image              | String index of a `.dds` path (`Map_Nest.dds`, `Combine_Etc_horseracing.dds`) |
| `+0x2B`              | u16[4]                   | image_region       | x1, y1, x2, y2 in pixels of `image`; `0, 0, 1, 1` on the Crimson field maps |
| `+0x33`              | u32                      | enter_camera       | String index of the camera played on entry, `0` on every record. `GC_TutorialDungeon_A` on some records of client 1565 |
| `+0x37`              | char16[51]               | enter_replay       | Name of the replay shown on entry, empty on every record: the first unit is `0`, and the units after it are leftover memory of the tool that wrote the file |
| `+0x9D`              | u8                       | is_show_name_when_camouflage | `1` on the Solare arenas, guild matches, `PAPUCRIO_ARENA` and 8 of the 16 Crimson field records: names stay visible under camouflage |
| `+0x9E`              | u16                      | restrict_territory | `territoryinfo.bss` territory key the map is locked to, `0xFFFF` for none; see [Territory locks](#territory-locks-client-3464) |
| `+0xA0`              | bytes[8]                 | unknown_a0         | Always `0` |
| `+0xA8`              | u32                      | entry_item_key     | Item ID, `0` for none. The "Access Granted" items of Atoraxion |
| `+0xAC`              | u64                      | entry_item_count   | `1` where `entry_item_key` is set, else `0` |
| `+0xB4`              | u32                      | unknown_b4         | `0`, `3600` on the `A1_` fields, `10800` on the Atoraxion Single maps and key 210 |
| `+0xB8`              | u32                      | unknown_str_ref    | String index of the empty string on every record |
| `+0xBC`              | u32                      | hash_count         | |
| `+0xC0`              | u32[hash_count]          | unknown_hashes     | `hash_count` values; only on `A1_` fields (1 to 3 each); not a `stringtable.bss` key hash |
| `unknown_hashes+0x00` | u32                     | spawn_count        | |
| `unknown_hashes+0x04` | f32[spawn_count][3]     | spawns             | World positions; `2` on every guild match map, one per side, both inside the map's box |
| `spawns+0x00`        | f32 if spawn_count != 0  | unknown_spawn_f32  | Only when `spawn_count` is not `0`; `200` on all |
| `unknown_spawn_f32+0x00` | u32 if spawn_count != 0 | unknown_spawn_u32 | Only when `spawn_count` is not `0`; `10` on all |

## Layout 11

The Record of Layout 12 without the spawn list.

### Record (variable: 192 bytes + list)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | key | `instancefield.dbss` key |
| `+0x02` | u32 | max_user |  |
| `+0x06` | u32 | max_team_count |  |
| `+0x0A` | f32 | x |  |
| `+0x0E` | f32 | y |  |
| `+0x12` | f32 | z |  |
| `+0x16` | f32 | radius |  |
| `+0x1A` | u32 | title | String index of a `GAME` sheet key |
| `+0x1E` | u32 | description | String index of a `GAME` sheet key |
| `+0x22` | u8 | is_season_only |  |
| `+0x23` | u32 | min_user |  |
| `+0x27` | u32 | image | String index of a `.dds` path |
| `+0x2B` | u16[4] | image_region |  |
| `+0x33` | u32 | enter_camera | String index |
| `+0x37` | char16[51] | enter_replay | Empty |
| `+0x9D` | u8 | is_show_name_when_camouflage |  |
| `+0x9E` | u16 | restrict_territory | `0xFFFF` for none |
| `+0xA0` | bytes[8] | unknown_a0 | Always `0` |
| `+0xA8` | u32 | entry_item_key | Item ID, `0` for none |
| `+0xAC` | u64 | entry_item_count | `1` where the item is set, else `0` |
| `+0xB4` | u32 | unknown_b4 | See Open Questions |
| `+0xB8` | u32 | unknown_str_ref | String index of the empty string on every row |
| `+0xBC` | u32 | hash_count |  |
| `+0xC0` | u32[hash_count] | unknown_hashes |  |

## Layout 10

The Record of Layout 11 without `unknown_b4` and `unknown_str_ref`.

### Record (variable: 184 bytes + list)

| Offset | Type | Field | Notes |
| ------ | ---- | ----- | ----- |
| `+0x00` | u16 | key | `instancefield.dbss` key |
| `+0x02` | u32 | max_user |  |
| `+0x06` | u32 | max_team_count |  |
| `+0x0A` | f32 | x |  |
| `+0x0E` | f32 | y |  |
| `+0x12` | f32 | z |  |
| `+0x16` | f32 | radius |  |
| `+0x1A` | u32 | title | String index of a `GAME` sheet key |
| `+0x1E` | u32 | description | String index of a `GAME` sheet key |
| `+0x22` | u8 | is_season_only |  |
| `+0x23` | u32 | min_user |  |
| `+0x27` | u32 | image | String index of a `.dds` path |
| `+0x2B` | u16[4] | image_region |  |
| `+0x33` | u32 | enter_camera | String index |
| `+0x37` | char16[51] | enter_replay | Empty |
| `+0x9D` | u8 | is_show_name_when_camouflage |  |
| `+0x9E` | u16 | restrict_territory | `0xFFFF` for none |
| `+0xA0` | bytes[8] | unknown_a0 | Always `0` |
| `+0xA8` | u32 | entry_item_key | Item ID, `0` for none |
| `+0xAC` | u64 | entry_item_count | `1` where the item is set, else `0` |
| `+0xB4` | u32 | hash_count |  |
| `+0xB8` | u32[hash_count] | unknown_hashes |  |

## Layout 9

No `description` and no list. The eight bytes before the entry item are the
end of a first item, `66012` (Talibre's Tear), on the Atoraxion fields.

### Record (180 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |
| `+0x23` | u32        | image                        | String index of a `.dds` path |
| `+0x27` | u16[4]     | image_region                 | |
| `+0x2F` | u32        | enter_camera                 | String index |
| `+0x33` | char16[51] | enter_replay                 | Empty |
| `+0x99` | u8         | is_show_name_when_camouflage | |
| `+0x9A` | u16        | restrict_territory           | `0xFFFF` for none |
| `+0x9C` | u32        | exchange_item_key            | Item ID, `0` for none |
| `+0xA0` | u64        | exchange_item_count          | `1` where the item is set, else `0` |
| `+0xA8` | u32        | entry_item_key               | Item ID, `0` for none |
| `+0xAC` | u64        | entry_item_count             | `1` where the item is set, else `0` |

## Layout 8

No items: the record ends after `restrict_territory`.

### Record (156 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |
| `+0x23` | u32        | image                        | String index of a `.dds` path |
| `+0x27` | u16[4]     | image_region                 | |
| `+0x2F` | u32        | enter_camera                 | String index |
| `+0x33` | char16[51] | enter_replay                 | Empty |
| `+0x99` | u8         | is_show_name_when_camouflage | |
| `+0x9A` | u16        | restrict_territory           | `0xFFFF` for none |

## Layout 7

No `restrict_territory`.

### Record (154 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |
| `+0x23` | u32        | image                        | String index of a `.dds` path |
| `+0x27` | u16[4]     | image_region                 | |
| `+0x2F` | u32        | enter_camera                 | String index |
| `+0x33` | char16[51] | enter_replay                 | Empty |
| `+0x99` | u8         | is_show_name_when_camouflage | |

## Layout 6

No `is_show_name_when_camouflage`.

### Record (153 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |
| `+0x23` | u32        | image                        | String index of a `.dds` path |
| `+0x27` | u16[4]     | image_region                 | |
| `+0x2F` | u32        | enter_camera                 | String index |
| `+0x33` | char16[51] | enter_replay                 | Empty |

## Layout 5

No `enter_replay`.

### Record (51 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |
| `+0x23` | u32        | image                        | String index of a `.dds` path |
| `+0x27` | u16[4]     | image_region                 | |
| `+0x2F` | u32        | enter_camera                 | String index |

## Layout 4

No `enter_camera`.

### Record (47 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |
| `+0x23` | u32        | image                        | String index of a `.dds` path |
| `+0x27` | u16[4]     | image_region                 | |

## Layout 3

No image.

### Record (35 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |
| `+0x1F` | u32        | min_user                     | |

## Layout 2

No `min_user`.

### Record (31 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |
| `+0x1E` | u8         | is_season_only               | |

## Layout 1

No `is_season_only`: the shared head alone.

### Record (30 bytes)

| Offset  | Type       | Field                        | Notes |
| ------- | ---------- | ---------------------------- | ----- |
| `+0x00` | u16        | key                          | `instancefield.dbss` key |
| `+0x02` | u32        | max_user                     | |
| `+0x06` | u32        | max_team_count               | |
| `+0x0A` | f32        | x                            | |
| `+0x0E` | f32        | y                            | |
| `+0x12` | f32        | z                            | |
| `+0x16` | f32        | radius                       | |
| `+0x1A` | u32        | title                        | String index of a `GAME` sheet key |

## Field Names

The names of `max_user`, `max_team_count`, `is_season_only`, `min_user`, `is_show_name_when_camouflage` and `restrict_territory` follow the `InstanceEnterPosition` sheet of a private server's `DataSheets.bexcel` on client 1784 (columns `MaxUser`, `MaxTeamCount`, `isSeasonOnly`, `MinUser`, `isShowNameWnehCamoflage`, `restrictTerritory`). Matched by value over the 77 keys the sheet shares with client 3464: five columns equal the file on all 77 keys, every non-zero value included. `MaxUser` equals `max_user` on 57; the other 20 are later rebalances (Crimson fields `30` to `40` and `2` to `4`, `CrewBattle` `10` to `20`, Atoraxion `5` to `1`).

The sheet's `exchangeItemForNormalFieldEnter` (`66012,0,1,65992,0,1` on key 150) lists item, enchant and count of two items. They are the `exchange_item` and `entry_item` pairs of Layout 9, and from Layout 10 on only the second one is stored. `enter_camera` and `enter_replay` are the columns `EnterCamera` and `EnterReplay` the client reads from that sheet, checked in the game code of client 1784. The sheet has no column for `unknown_b4`, `unknown_hashes` or the spawn list, and its `Team_1` to `Team_4` positions are not the `spawns`.

## Territory Locks (Client 3464)

| Key | Field | restrict_territory | LOC name |
| --- | ----- | -----------------: | -------- |
| 131 | `Personal_Instance_Cal` | 2 | Calpheon |
| 134 | `Personal_Instance_Val` | 4 | Valencia |
| 135 | `Personal_Instance_Kama` | 6 | Kamasylvia |
| 136 | `Personal_Instance_SnowMountain` | 9 | Mountain of Eternal Winter |

`_Ser`, `_Bal` and `_Media` store `0xFFFF`.

## Entry Items (Client 3464)

| Key | Field                          | Item   | LOC name |
| --- | ------------------------------ | -----: | -------- |
| 150, 151, 174 | `Atoraxion_Desert`, `_EZ`, `_Single_Boss` | 65992 | Fate Fulfilled: Atoraxxion |
| 152, 153, 175 | `Atoraxion_SEA`, `_EZ`, `_Single_Boss` | 757260 | Access Granted: Underwater Entrance |
| 154, 155, 176 | `Atoraxion_Jungle`, `_EZ`, `_Single_Boss` | 757313 | Access Granted: Yolu's Nail |
| 156, 157, 177 | `Atoraxion_Thorn`, `_EZ`, `_Single_Boss` | 66948 | Access Granted: Orze's Root |
| 210 | not in `instancefield.dbss`    | 66942  | Access Granted: The Final Gladios |

## Notes

- On client 3464 the file holds 192 records and 164 strings (5 `.dds`
  paths). 185 keys are in both tables. Only here: 210, 4067 to 4071 (named
  `INSTANCEDUNGEONDATA_A1_067_NAME` onwards) and 5000. Only in
  `instancefield.dbss`: 1 to 9, 98, 99, 888, 999 and 9876.
- 142 of the 158 UI keys have `GAME` sheet text. Examples:
  `LUA_LOCALWAR_SERVERNAME_MAP_0` to `_3` read Castle Ruins, Garmoth's Nest,
  Valencia City and Sand Castle Shore-Down (the Crimson fields and
  `PAPUCRIO_ARENA`); `LUA_PERSONAL_SERVER_SER` reads Oasis Server: Serendia;
  `INSTANCEDUNGEONDATA_A1_002_NAME` reads Scarlet Thread. The `A1_003` to
  `A1_008` names are placeholders (`Title 003`, `Desc 003`); `A1_058`,
  `A1_063`, `A1_064` and `A1_067` to `A1_071` have no text.
- `image_region` fits its sheet: `Combine_Etc_horseracing.dds` is 1180 x
  1180 and holds the 500 x 160 boxes `(1, 1005)` and `(502, 1005)`;
  `Combine_Etc_horseracing_01.dds` is 512 x 512 and holds `(1, 1)` to
  `(501, 161)`.
- Positions match the `instancefield.dbss` boxes (sector = position /
  12,800, floored): 79 of the 80 set positions and all 22 spawns lie in the
  box of their key. `Solare_Arena_Reed` sits at sector `(-88, 2, 95)` in
  `-90..-86, 0..3, 93..97`. The exception is `HorseRace_SnowyMountain_Main`,
  whose point is at height sector `2` against a box of `-1..-1`.
- The `INSTANCE_FIELD_TITLE` lookup index holds the `GAME` sheet hash of
  each `title` key, so `instancefield.dbss` (Title column) and the
  `buff.dbss` type 176 Effect text (`Teleport to Instance Field The Magnus:
  The Great Single Path (A1_001)`) read the title without this file.
- The client Lua function `ToClient_GetInstanceFieldPlayerMaxCountByMapKey`
  takes this key; `max_user` is the player cap it names (Solare arenas,
  3 vs 3, store `6`).

## Open Questions

### Zero Bytes and Empty String

`unknown_a0` sits where Layout 9 has the count of its first item and is `0`
on every record from client 2011. `unknown_str_ref` points to the empty
string on every record from client 2025.

### What are `unknown_b4` and the `A1_` hash list?

`unknown_b4` is `3600` on every `A1_` field and `10800` on the Atoraxion
Single maps, which fits a time limit in seconds (the Lua calls
`ToClient_getInstanceFieldRemainTime`). The `unknown_hashes` on 34 `A1_`
fields match no `stringtable.bss` key hash and no LOC type 37 key.
