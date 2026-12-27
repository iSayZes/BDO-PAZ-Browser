# `charactersimply.bss` Format

## Purpose

Stores one fixed 119-byte row per character template (player classes, NPCs, monsters, mounts, objects): the character ID, its kind, grade, level and group, spawn hours, body size and height, HP, vehicle settings, display and interaction flags, and string-table indexes for the model path, the voice bank, the Korean name and title, the action script and the interaction condition. It holds the same 24,553 characters as [characterstatic.dbss](../dbss/characterstatic_dbss.md) (client 3474), and every field it shares with that file holds the same value; see [Field Names](#field-names). Names and titles in the user's language come from LOC type `6`, keyed by `character_id`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                  | Bytes     | Records    | Row bytes |
| ------ | -------------- | --------------------- | --------- | ---------- | --------- |
| 3      | 3561 and later | `charactersimply.bss` | 3,908,798 | 24,516 Row | 121       |
| 2      | 3464 to 3537   | `charactersimply.bss` | 3,864,064 | 24,543 Row | 119       |
| 1      | 1762 to 2553   | `charactersimply.bss` | 3,367,224 | 21,220 Row | 121       |

| Layout | File                  | Known               | Unknown          |
| ------ | --------------------- | ------------------- | ---------------- |
| 3      | `charactersimply.bss` | 3,737,186 B (95.6%) | 171,612 B (4.4%) |
| 2      | `charactersimply.bss` | 3,692,263 B (95.6%) | 171,801 B (4.4%) |
| 1      | `charactersimply.bss` | 3,261,124 B (96.8%) | 106,100 B (3.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `4dfd88f1a79f`  |
| 3537   | Layout 2             | `4dfd88f1a79f`  |
| 3483   | Layout 2             | `4dfd88f1a79f`  |
| 3482   | Layout 2             | `4dfd88f1a79f`  |
| 3474   | Layout 2             | `4dfd88f1a79f`  |
| 3473   | Layout 2             | `4dfd88f1a79f`  |
| 3464   | Layout 2             | `4dfd88f1a79f`  |
| 3458   | No documented layout | `4dfd88f1a79f`  |
| 3454   | No documented layout | `4dfd88f1a79f`  |
| 3444   | No documented layout | `4dfd88f1a79f`  |
| 3435   | No documented layout | `4dfd88f1a79f`  |
| 3426   | No documented layout | `4dfd88f1a79f`  |
| 3418   | No documented layout | `4dfd88f1a79f`  |
| 3412   | No documented layout | `4dfd88f1a79f`  |
| 3402   | No documented layout | `4dfd88f1a79f`  |
| 3396   | No documented layout | `4dfd88f1a79f`  |
| 3387   | No documented layout | `4dfd88f1a79f`  |
| 3381   | No documented layout | `4dfd88f1a79f`  |
| 3373   | No documented layout | `4dfd88f1a79f`  |
| 3364   | No documented layout | `4dfd88f1a79f`  |
| 3356   | No documented layout | `4dfd88f1a79f`  |
| 3349   | No documented layout | `4dfd88f1a79f`  |
| 3342   | No documented layout | `4dfd88f1a79f`  |
| 3335   | No documented layout | `4dfd88f1a79f`  |
| 3326   | No documented layout | `4dfd88f1a79f`  |
| 3321   | No documented layout | `4dfd88f1a79f`  |
| 3314   | No documented layout | `4dfd88f1a79f`  |
| 3303   | No documented layout | `4dfd88f1a79f`  |
| 3302   | No documented layout | `4dfd88f1a79f`  |
| 3293   | No documented layout | `4dfd88f1a79f`  |
| 3283   | No documented layout | `4dfd88f1a79f`  |
| 3275   | No documented layout | `4dfd88f1a79f`  |
| 3267   | No documented layout | `4dfd88f1a79f`  |
| 3258   | No documented layout | `4dfd88f1a79f`  |
| 3251   | No documented layout | `4dfd88f1a79f`  |
| 3242   | No documented layout | `4dfd88f1a79f`  |
| 3235   | No documented layout | `4dfd88f1a79f`  |
| 3229   | No documented layout | `4dfd88f1a79f`  |
| 3212   | No documented layout | `4dfd88f1a79f`  |
| 3203   | No documented layout | `4dfd88f1a79f`  |
| 3193   | No documented layout | `4dfd88f1a79f`  |
| 3186   | No documented layout | `4dfd88f1a79f`  |
| 3177   | No documented layout | `4dfd88f1a79f`  |
| 3169   | No documented layout | `4dfd88f1a79f`  |
| 3158   | No documented layout | `4dfd88f1a79f`  |
| 3151   | No documented layout | `4dfd88f1a79f`  |
| 3144   | No documented layout | `4dfd88f1a79f`  |
| 3133   | No documented layout | `4dfd88f1a79f`  |
| 3125   | No documented layout | `4dfd88f1a79f`  |
| 3118   | No documented layout | `4dfd88f1a79f`  |
| 3111   | No documented layout | `4dfd88f1a79f`  |
| 3103   | No documented layout | `4dfd88f1a79f`  |
| 3095   | No documented layout | `4dfd88f1a79f`  |
| 3086   | No documented layout | `4dfd88f1a79f`  |
| 3072   | No documented layout | `4dfd88f1a79f`  |
| 3062   | No documented layout | `4dfd88f1a79f`  |
| 3052   | No documented layout | `4dfd88f1a79f`  |
| 3045   | No documented layout | `4dfd88f1a79f`  |
| 3037   | No documented layout | `4dfd88f1a79f`  |
| 3030   | No documented layout | `4dfd88f1a79f`  |
| 3021   | No documented layout | `4dfd88f1a79f`  |
| 3012   | No documented layout | `4dfd88f1a79f`  |
| 3002   | No documented layout | `4dfd88f1a79f`  |
| 2995   | No documented layout | `4dfd88f1a79f`  |
| 2987   | No documented layout | `4dfd88f1a79f`  |
| 2978   | No documented layout | `4dfd88f1a79f`  |
| 2970   | No documented layout | `4dfd88f1a79f`  |
| 2959   | No documented layout | `4dfd88f1a79f`  |
| 2951   | No documented layout | `4dfd88f1a79f`  |
| 2942   | No documented layout | `4dfd88f1a79f`  |
| 2935   | No documented layout | `4dfd88f1a79f`  |
| 2932   | No documented layout | `4dfd88f1a79f`  |
| 2923   | No documented layout | `4dfd88f1a79f`  |
| 2919   | No documented layout | `4dfd88f1a79f`  |
| 2907   | No documented layout | `4dfd88f1a79f`  |
| 2900   | No documented layout | `4dfd88f1a79f`  |
| 2891   | No documented layout | `4dfd88f1a79f`  |
| 2882   | No documented layout | `4dfd88f1a79f`  |
| 2872   | No documented layout | `4dfd88f1a79f`  |
| 2863   | No documented layout | `4dfd88f1a79f`  |
| 2855   | No documented layout | `4dfd88f1a79f`  |
| 2849   | No documented layout | `4dfd88f1a79f`  |
| 2844   | No documented layout | `4dfd88f1a79f`  |
| 2834   | No documented layout | `4dfd88f1a79f`  |
| 2825   | No documented layout | `4dfd88f1a79f`  |
| 2819   | No documented layout | `4dfd88f1a79f`  |
| 2811   | No documented layout | `4dfd88f1a79f`  |
| 2803   | No documented layout | `4dfd88f1a79f`  |
| 2794   | No documented layout | `4dfd88f1a79f`  |
| 2783   | No documented layout | `4dfd88f1a79f`  |
| 2774   | No documented layout | `4dfd88f1a79f`  |
| 2765   | No documented layout | `4dfd88f1a79f`  |
| 2756   | No documented layout | `4dfd88f1a79f`  |
| 2750   | No documented layout | `4dfd88f1a79f`  |
| 2743   | No documented layout | `4dfd88f1a79f`  |
| 2736   | No documented layout | `4dfd88f1a79f`  |
| 2726   | No documented layout | `4dfd88f1a79f`  |
| 2717   | No documented layout | `4dfd88f1a79f`  |
| 2709   | No documented layout | `4dfd88f1a79f`  |
| 2703   | No documented layout | `4dfd88f1a79f`  |
| 2695   | No documented layout | `4dfd88f1a79f`  |
| 2684   | No documented layout | `4dfd88f1a79f`  |
| 2672   | No documented layout | `4dfd88f1a79f`  |
| 2665   | No documented layout | `4dfd88f1a79f`  |
| 2657   | No documented layout | `4dfd88f1a79f`  |
| 2649   | No documented layout | `4dfd88f1a79f`  |
| 2644   | No documented layout | `4dfd88f1a79f`  |
| 2637   | No documented layout | `4dfd88f1a79f`  |
| 2629   | No documented layout | `4dfd88f1a79f`  |
| 2619   | No documented layout | `4dfd88f1a79f`  |
| 2612   | No documented layout | `4dfd88f1a79f`  |
| 2606   | No documented layout | `4dfd88f1a79f`  |
| 2602   | No documented layout | `4dfd88f1a79f`  |
| 2601   | No documented layout | `4dfd88f1a79f`  |
| 2592   | No documented layout | `4dfd88f1a79f`  |
| 2583   | No documented layout | `4dfd88f1a79f`  |
| 2575   | No documented layout | `4dfd88f1a79f`  |
| 2567   | No documented layout | `4dfd88f1a79f`  |
| 2560   | No documented layout | `4dfd88f1a79f`  |
| 2553   | Layout 1             | `4dfd88f1a79f`  |
| 2545   | Layout 1             | `4dfd88f1a79f`  |
| 2538   | Layout 1             | `4dfd88f1a79f`  |
| 2529   | Layout 1             | `4dfd88f1a79f`  |
| 2519   | Layout 1             | `4dfd88f1a79f`  |
| 2513   | Layout 1             | `4dfd88f1a79f`  |
| 2510   | Layout 1             | `4dfd88f1a79f`  |
| 2507   | Layout 1             | `4dfd88f1a79f`  |
| 2503   | Layout 1             | `4dfd88f1a79f`  |
| 2498   | Layout 1             | `4dfd88f1a79f`  |
| 2492   | Layout 1             | `4dfd88f1a79f`  |
| 2487   | Layout 1             | `4dfd88f1a79f`  |
| 2480   | Layout 1             | `4dfd88f1a79f`  |
| 2474   | Layout 1             | `4dfd88f1a79f`  |
| 2468   | Layout 1             | `4dfd88f1a79f`  |
| 2460   | Layout 1             | `4dfd88f1a79f`  |
| 2453   | Layout 1             | `4dfd88f1a79f`  |
| 2444   | Layout 1             | `4dfd88f1a79f`  |
| 2438   | Layout 1             | `4dfd88f1a79f`  |
| 2434   | Layout 1             | `4dfd88f1a79f`  |
| 2429   | Layout 1             | `4dfd88f1a79f`  |
| 2421   | Layout 1             | `4dfd88f1a79f`  |
| 2414   | Layout 1             | `4dfd88f1a79f`  |
| 2407   | Layout 1             | `4dfd88f1a79f`  |
| 2401   | Layout 1             | `4dfd88f1a79f`  |
| 2397   | Layout 1             | `4dfd88f1a79f`  |
| 2393   | Layout 1             | `4dfd88f1a79f`  |
| 2384   | Layout 1             | `4dfd88f1a79f`  |
| 2378   | Layout 1             | `4dfd88f1a79f`  |
| 2372   | Layout 1             | `4dfd88f1a79f`  |
| 2358   | Layout 1             | `4dfd88f1a79f`  |
| 2352   | Layout 1             | `4dfd88f1a79f`  |
| 2347   | Layout 1             | `4dfd88f1a79f`  |
| 2343   | Layout 1             | `4dfd88f1a79f`  |
| 2335   | Layout 1             | `4dfd88f1a79f`  |
| 2327   | Layout 1             | `4dfd88f1a79f`  |
| 2324   | Layout 1             | `4dfd88f1a79f`  |
| 2319   | Layout 1             | `4dfd88f1a79f`  |
| 2313   | Layout 1             | `4dfd88f1a79f`  |
| 2308   | Layout 1             | `4dfd88f1a79f`  |
| 2302   | Layout 1             | `4dfd88f1a79f`  |
| 2295   | Layout 1             | `4dfd88f1a79f`  |
| 2290   | Layout 1             | `4dfd88f1a79f`  |
| 2284   | Layout 1             | `4dfd88f1a79f`  |
| 2276   | Layout 1             | `4dfd88f1a79f`  |
| 2269   | Layout 1             | `4dfd88f1a79f`  |
| 2259   | Layout 1             | `4dfd88f1a79f`  |
| 2250   | Layout 1             | `4dfd88f1a79f`  |
| 2243   | Layout 1             | `4dfd88f1a79f`  |
| 2235   | Layout 1             | `4dfd88f1a79f`  |
| 2229   | Layout 1             | `4dfd88f1a79f`  |
| 2224   | Layout 1             | `4dfd88f1a79f`  |
| 2218   | Layout 1             | `4dfd88f1a79f`  |
| 2215   | Layout 1             | `4dfd88f1a79f`  |
| 2207   | Layout 1             | `4dfd88f1a79f`  |
| 2203   | Layout 1             | `4dfd88f1a79f`  |
| 2196   | Layout 1             | `4dfd88f1a79f`  |
| 2192   | Layout 1             | `4dfd88f1a79f`  |
| 2189   | Layout 1             | `4dfd88f1a79f`  |
| 2183   | Layout 1             | `4dfd88f1a79f`  |
| 2179   | Layout 1             | `4dfd88f1a79f`  |
| 2171   | Layout 1             | `4dfd88f1a79f`  |
| 2163   | Layout 1             | `4dfd88f1a79f`  |
| 2156   | Layout 1             | `4dfd88f1a79f`  |
| 2151   | Layout 1             | `4dfd88f1a79f`  |
| 2147   | Layout 1             | `4dfd88f1a79f`  |
| 2142   | Layout 1             | `4dfd88f1a79f`  |
| 2138   | Layout 1             | `4dfd88f1a79f`  |
| 2134   | Layout 1             | `4dfd88f1a79f`  |
| 2130   | Layout 1             | `4dfd88f1a79f`  |
| 2122   | Layout 1             | `4dfd88f1a79f`  |
| 2107   | Layout 1             | `4dfd88f1a79f`  |
| 2098   | Layout 1             | `4dfd88f1a79f`  |
| 2089   | Layout 1             | `4dfd88f1a79f`  |
| 2081   | Layout 1             | `4dfd88f1a79f`  |
| 2073   | Layout 1             | `4dfd88f1a79f`  |
| 2067   | Layout 1             | `4dfd88f1a79f`  |
| 2063   | Layout 1             | `4dfd88f1a79f`  |
| 2059   | Layout 1             | `4dfd88f1a79f`  |
| 2052   | Layout 1             | `4dfd88f1a79f`  |
| 2044   | Layout 1             | `4dfd88f1a79f`  |
| 2039   | Layout 1             | `4dfd88f1a79f`  |
| 2032   | Layout 1             | `4dfd88f1a79f`  |
| 2025   | Layout 1             | `4dfd88f1a79f`  |
| 2011   | Layout 1             | `4dfd88f1a79f`  |
| 2005   | Layout 1             | `4dfd88f1a79f`  |
| 2000   | Layout 1             | `4dfd88f1a79f`  |
| 1996   | Layout 1             | `4dfd88f1a79f`  |
| 1991   | Layout 1             | `4dfd88f1a79f`  |
| 1985   | Layout 1             | `4dfd88f1a79f`  |
| 1980   | Layout 1             | `4dfd88f1a79f`  |
| 1969   | Layout 1             | `4dfd88f1a79f`  |
| 1964   | Layout 1             | `4dfd88f1a79f`  |
| 1958   | Layout 1             | `4dfd88f1a79f`  |
| 1950   | Layout 1             | `4dfd88f1a79f`  |
| 1945   | Layout 1             | `4dfd88f1a79f`  |
| 1937   | Layout 1             | `4dfd88f1a79f`  |
| 1933   | Layout 1             | `4dfd88f1a79f`  |
| 1927   | Layout 1             | `4dfd88f1a79f`  |
| 1921   | Layout 1             | `4dfd88f1a79f`  |
| 1914   | Layout 1             | `4dfd88f1a79f`  |
| 1908   | Layout 1             | `4dfd88f1a79f`  |
| 1897   | Layout 1             | `4dfd88f1a79f`  |
| 1892   | Layout 1             | `4dfd88f1a79f`  |
| 1886   | Layout 1             | `4dfd88f1a79f`  |
| 1881   | Layout 1             | `4dfd88f1a79f`  |
| 1871   | Layout 1             | `4dfd88f1a79f`  |
| 1866   | Layout 1             | `4dfd88f1a79f`  |
| 1862   | Layout 1             | `4dfd88f1a79f`  |
| 1854   | Layout 1             | `4dfd88f1a79f`  |
| 1846   | Layout 1             | `4dfd88f1a79f`  |
| 1838   | Layout 1             | `4dfd88f1a79f`  |
| 1832   | Layout 1             | `4dfd88f1a79f`  |
| 1826   | Layout 1             | `4dfd88f1a79f`  |
| 1822   | Layout 1             | `4dfd88f1a79f`  |
| 1818   | Layout 1             | `4dfd88f1a79f`  |
| 1804   | Layout 1             | `4dfd88f1a79f`  |
| 1794   | Layout 1             | `4dfd88f1a79f`  |
| 1790   | Layout 1             | `4dfd88f1a79f`  |
| 1784   | Layout 1             | `4dfd88f1a79f`  |
| 1774   | Layout 1             | `4dfd88f1a79f`  |
| 1771   | Layout 1             | `4dfd88f1a79f`  |
| 1762   | Layout 1             | `4dfd88f1a79f`  |
| 1759   | No documented layout | `4dfd88f1a79f`  |
| 1754   | No documented layout | `4dfd88f1a79f`  |
| 1749   | No documented layout | `4dfd88f1a79f`  |
| 1743   | No documented layout | `4dfd88f1a79f`  |
| 1737   | No documented layout | `4dfd88f1a79f`  |
| 1731   | No documented layout | `4dfd88f1a79f`  |
| 1725   | No documented layout | `4dfd88f1a79f`  |
| 1717   | No documented layout | `4dfd88f1a79f`  |
| 1710   | No documented layout | `4dfd88f1a79f`  |
| 1704   | No documented layout | `4dfd88f1a79f`  |
| 1698   | No documented layout | `4dfd88f1a79f`  |
| 1690   | No documented layout | `4dfd88f1a79f`  |
| 1685   | No documented layout | `4dfd88f1a79f`  |
| 1680   | No documented layout | `4dfd88f1a79f`  |
| 1674   | No documented layout | `4dfd88f1a79f`  |
| 1668   | No documented layout | `4dfd88f1a79f`  |
| 1659   | No documented layout | `4dfd88f1a79f`  |
| 1649   | No documented layout | `4dfd88f1a79f`  |
| 1642   | No documented layout | `4dfd88f1a79f`  |
| 1636   | No documented layout | `4dfd88f1a79f`  |
| 1628   | No documented layout | `4dfd88f1a79f`  |
| 1622   | No documented layout | `4dfd88f1a79f`  |
| 1614   | No documented layout | `4dfd88f1a79f`  |
| 1608   | No documented layout | `4dfd88f1a79f`  |
| 1602   | No documented layout | `4dfd88f1a79f`  |
| 1598   | No documented layout | `4dfd88f1a79f`  |
| 1594   | No documented layout | `4dfd88f1a79f`  |
| 1590   | No documented layout | `4dfd88f1a79f`  |
| 1587   | No documented layout | `4dfd88f1a79f`  |
| 1584   | No documented layout | `4dfd88f1a79f`  |
| 1579   | No documented layout | `4dfd88f1a79f`  |
| 1572   | No documented layout | `4dfd88f1a79f`  |
| 1565   | No documented layout | `4dfd88f1a79f`  |
| 1559   | No documented layout | `4dfd88f1a79f`  |
| 1554   | No documented layout | `4dfd88f1a79f`  |
| 1547   | No documented layout | `4dfd88f1a79f`  |
| 1537   | No documented layout | `4dfd88f1a79f`  |
| 1529   | No documented layout | `4dfd88f1a79f`  |
| 1524   | No documented layout | `4dfd88f1a79f`  |
| 1519   | No documented layout | `4dfd88f1a79f`  |
| 1509   | No documented layout | `4dfd88f1a79f`  |
| 1506   | No documented layout | `4dfd88f1a79f`  |
| 1504   | No documented layout | `4dfd88f1a79f`  |
| 1500   | No documented layout | `4dfd88f1a79f`  |
| 1493   | No documented layout | `4dfd88f1a79f`  |
| 1489   | No documented layout | `4dfd88f1a79f`  |
| 1485   | No documented layout | `4dfd88f1a79f`  |
| 1481   | No documented layout | `4dfd88f1a79f`  |
| 1474   | No documented layout | `4dfd88f1a79f`  |
| 1466   | No documented layout | `4dfd88f1a79f`  |
| 1462   | No documented layout | `4dfd88f1a79f`  |
| 1459   | No documented layout | `4dfd88f1a79f`  |
| 1453   | No documented layout | `4dfd88f1a79f`  |
| 1450   | No documented layout | `4dfd88f1a79f`  |
| 1445   | No documented layout | `4dfd88f1a79f`  |
| 1439   | No documented layout | `4dfd88f1a79f`  |
| 1433   | No documented layout | `4dfd88f1a79f`  |
| 1430   | No documented layout | `4dfd88f1a79f`  |
| 1426   | No documented layout | `4dfd88f1a79f`  |
| 1421   | No documented layout | `4dfd88f1a79f`  |
| 1417   | No documented layout | `4dfd88f1a79f`  |
| 1416   | No documented layout | `4dfd88f1a79f`  |
| 1409   | No documented layout | `4dfd88f1a79f`  |
| 1405   | No documented layout | `4dfd88f1a79f`  |
| 1401   | No documented layout | `4dfd88f1a79f`  |
| 1396   | No documented layout | `4dfd88f1a79f`  |
| 1391   | No documented layout | `4dfd88f1a79f`  |
| 1390   | No documented layout | `4dfd88f1a79f`  |
| 1386   | No documented layout | `4dfd88f1a79f`  |
| 1381   | No documented layout | `4dfd88f1a79f`  |
| 1379   | No documented layout | `4dfd88f1a79f`  |
| 1372   | No documented layout | `4dfd88f1a79f`  |
| 1366   | No documented layout | `4dfd88f1a79f`  |
| 1364   | No documented layout | `4dfd88f1a79f`  |
| 1363   | No documented layout | `4dfd88f1a79f`  |
| 1360   | No documented layout | `4dfd88f1a79f`  |
| 1358   | No documented layout | `4dfd88f1a79f`  |
| 1355   | No documented layout | `4dfd88f1a79f`  |
| 1351   | No documented layout | `4dfd88f1a79f`  |
| 1348   | No documented layout | `4dfd88f1a79f`  |
| 1346   | No documented layout | `4dfd88f1a79f`  |
| 1341   | No documented layout | `4dfd88f1a79f`  |
| 1340   | No documented layout | `4dfd88f1a79f`  |
| 1338   | No documented layout | `4dfd88f1a79f`  |
| 1335   | No documented layout | `4dfd88f1a79f`  |
| 1333   | No documented layout | `4dfd88f1a79f`  |
| 1329   | No documented layout | `4dfd88f1a79f`  |
| 1327   | No documented layout | `4dfd88f1a79f`  |
| 1324   | No documented layout | `4dfd88f1a79f`  |
| 1321   | No documented layout | `4dfd88f1a79f`  |
| 1319   | No documented layout | `4dfd88f1a79f`  |
| 1318   | No documented layout | `4dfd88f1a79f`  |
| 1316   | No documented layout | `4dfd88f1a79f`  |
| 1313   | No documented layout | `4dfd88f1a79f`  |
| 1311   | No documented layout | `4dfd88f1a79f`  |
| 1309   | No documented layout | `4dfd88f1a79f`  |
| 1304   | No documented layout | `4dfd88f1a79f`  |
| 1292   | No documented layout | `4dfd88f1a79f`  |
| 1286   | No documented layout | `4dfd88f1a79f`  |
| 1280   | No documented layout | `4dfd88f1a79f`  |
| 1276   | No documented layout | `4dfd88f1a79f`  |
| 1267   | No documented layout | `4dfd88f1a79f`  |
| 1261   | No documented layout | `4dfd88f1a79f`  |
| 1256   | No documented layout | `4dfd88f1a79f`  |
| 1250   | No documented layout | `4dfd88f1a79f`  |
| 1246   | No documented layout | `4dfd88f1a79f`  |
| 1239   | No documented layout | `4dfd88f1a79f`  |
| 1230   | No documented layout | `4dfd88f1a79f`  |
| 1226   | No documented layout | `4dfd88f1a79f`  |
| 1220   | No documented layout | `4dfd88f1a79f`  |
| 1217   | No file              | `4dfd88f1a79f`  |
| 1211   | No file              | `4dfd88f1a79f`  |
| 1210   | No file              | `4dfd88f1a79f`  |
| 1208   | No file              | `4dfd88f1a79f`  |
| 1203   | No file              | `4dfd88f1a79f`  |
| 1197   | No file              | `4dfd88f1a79f`  |
| 1194   | No file              | `4dfd88f1a79f`  |
| 1192   | No file              | `4dfd88f1a79f`  |
| 1187   | No file              | `4dfd88f1a79f`  |
| 1183   | No file              | `4dfd88f1a79f`  |
| 1177   | No file              | `4dfd88f1a79f`  |
| 1173   | No file              | `4dfd88f1a79f`  |
| 1167   | No file              | `4dfd88f1a79f`  |
| 1164   | No file              | `4dfd88f1a79f`  |
| 1156   | No file              | `4dfd88f1a79f`  |
| 1149   | No file              | `4dfd88f1a79f`  |
| 1144   | No file              | `4dfd88f1a79f`  |
| 1137   | No file              | `4dfd88f1a79f`  |
| 1132   | No file              | `4dfd88f1a79f`  |
| 1127   | No file              | `4dfd88f1a79f`  |
| 1122   | No file              | `4dfd88f1a79f`  |
| 1118   | No file              | `4dfd88f1a79f`  |
| 1114   | No file              | `4dfd88f1a79f`  |
| 1109   | No file              | `4dfd88f1a79f`  |
| 1102   | No file              | `4dfd88f1a79f`  |
| 1096   | No file              | `4dfd88f1a79f`  |
| 1088   | No file              | `4dfd88f1a79f`  |
| 1081   | No file              | `4dfd88f1a79f`  |
| 1076   | No file              | `4dfd88f1a79f`  |
| 1069   | No file              | `4dfd88f1a79f`  |
| 1064   | No file              | `4dfd88f1a79f`  |
| 1058   | No file              | `4dfd88f1a79f`  |
| 1051   | No file              | `4dfd88f1a79f`  |
| 1044   | No file              | `4dfd88f1a79f`  |
| 1036   | No file              | `4dfd88f1a79f`  |
| 1026   | No file              | `4dfd88f1a79f`  |
| 1016   | No file              | `4dfd88f1a79f`  |
| 1009   | No file              | `4dfd88f1a79f`  |
| 1005   | No file              | `4dfd88f1a79f`  |
| 1000   | No file              | `4dfd88f1a79f`  |
| 998    | No file              | `4dfd88f1a79f`  |
| 990    | No file              | `4dfd88f1a79f`  |
| 979    | No file              | `4dfd88f1a79f`  |
| 972    | No file              | `4dfd88f1a79f`  |
| 963    | No file              | `4dfd88f1a79f`  |
| 955    | No file              | `4dfd88f1a79f`  |
| 946    | No file              | `4dfd88f1a79f`  |
| 938    | No file              | `4dfd88f1a79f`  |
| 927    | No file              | `4dfd88f1a79f`  |
| 911    | No file              | `4dfd88f1a79f`  |
| 904    | No file              | `4dfd88f1a79f`  |
| 899    | No file              | `4dfd88f1a79f`  |
| 894    | No file              | `4dfd88f1a79f`  |
| 885    | No file              | `4dfd88f1a79f`  |
| 879    | No file              | `4dfd88f1a79f`  |
| 872    | No file              | `4dfd88f1a79f`  |
| 864    | No file              | `4dfd88f1a79f`  |
| 855    | No file              | `4dfd88f1a79f`  |
| 853    | No file              | `4dfd88f1a79f`  |
| 845    | No file              | `4dfd88f1a79f`  |
| 837    | No file              | `4dfd88f1a79f`  |
| 829    | No file              | `4dfd88f1a79f`  |
| 822    | No file              | `4dfd88f1a79f`  |
| 814    | No file              | `4dfd88f1a79f`  |
| 805    | No file              | `4dfd88f1a79f`  |
| 794    | No file              | `4dfd88f1a79f`  |
| 787    | No file              | `4dfd88f1a79f`  |
| 780    | No file              | `4dfd88f1a79f`  |
| 771    | No file              | `4dfd88f1a79f`  |
| 760    | No file              | `4dfd88f1a79f`  |
| 748    | No file              | `4dfd88f1a79f`  |
| 741    | No file              | `4dfd88f1a79f`  |
| 736    | No file              | `4dfd88f1a79f`  |
| 731    | No file              | `4dfd88f1a79f`  |
| 723    | No file              | `4dfd88f1a79f`  |
| 711    | No file              | `4dfd88f1a79f`  |
| 707    | No file              | `4dfd88f1a79f`  |
| 697    | No file              | `4dfd88f1a79f`  |
| 689    | No file              | `4dfd88f1a79f`  |
| 683    | No file              | `4dfd88f1a79f`  |
| 678    | No file              | `4dfd88f1a79f`  |
| 670    | No file              | `4dfd88f1a79f`  |
| 661    | No file              | `4dfd88f1a79f`  |
| 656    | No file              | `4dfd88f1a79f`  |
| 652    | No file              | `4dfd88f1a79f`  |
| 643    | No file              | `4dfd88f1a79f`  |
| 637    | No file              | `4dfd88f1a79f`  |
| 630    | No file              | `4dfd88f1a79f`  |
| 627    | No file              | `4dfd88f1a79f`  |
| 621    | No file              | `4dfd88f1a79f`  |
| 617    | No file              | `4dfd88f1a79f`  |
| 615    | No file              | `4dfd88f1a79f`  |
| 606    | No file              | `4dfd88f1a79f`  |
| 599    | No file              | `4dfd88f1a79f`  |
| 592    | No file              | `4dfd88f1a79f`  |
| 586    | No file              | `4dfd88f1a79f`  |
| 577    | No file              | `4dfd88f1a79f`  |
| 569    | No file              | `4dfd88f1a79f`  |
| 561    | No file              | `4dfd88f1a79f`  |
| 554    | No file              | `4dfd88f1a79f`  |
| 542    | No file              | `4dfd88f1a79f`  |
| 532    | No file              | `4dfd88f1a79f`  |
| 531    | No file              | `4dfd88f1a79f`  |
| 526    | No file              | `4dfd88f1a79f`  |
| 521    | No file              | `4dfd88f1a79f`  |
| 517    | No file              | `4dfd88f1a79f`  |
| 510    | No file              | `4dfd88f1a79f`  |
| 508    | No file              | `4dfd88f1a79f`  |
| 504    | No file              | `4dfd88f1a79f`  |
| 497    | No file              | `4dfd88f1a79f`  |
| 491    | No file              | `4dfd88f1a79f`  |
| 485    | No file              | `4dfd88f1a79f`  |
| 478    | No file              | `4dfd88f1a79f`  |
| 472    | No file              | `4dfd88f1a79f`  |
| 466    | No file              | `4dfd88f1a79f`  |
| 457    | No file              | `4dfd88f1a79f`  |
| 452    | No file              | `4dfd88f1a79f`  |
| 449    | No file              | `4dfd88f1a79f`  |
| 435    | No file              | `4dfd88f1a79f`  |

<!-- versions:end -->

## Companion Files

None. Names and titles in the user's language come from LOC type `6` (see Purpose).

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_id` to a u32. The row has the 121 bytes of Layout
1 again, with other fields: read as Layout 1, its string indexes point past the
string table, and the parser tells the two apart by that. `vehicle_type` is `66`
on a character that is no vehicle, `65` before, and `unknown_70` went from `10`
to `11` on those rows. The hex in an `unknown_<hex>` name is the offset in
Layout 2.

### File Layout

PABR block: a fixed-width row table, then the counted string table the rows index into, then the 8-byte trailer.

| Offset              | Type          | Field        | Notes |
| ------------------- | ------------- | ------------ | ----- |
| `+0x00`             | char[4]       | magic        | ASCII `PABR` |
| `+0x04`             | u32           | count        | Number of rows; `24553` on client 3474 |
| `+0x08`             | Row[count]    | rows         | See Row |
| `rows+0x00`         | String Table  | string_table | See String Table |
| `string_table+0x00` | u32           | table_start  | Equals `0x08 + count * 121`, where the rows end |
| `string_table+0x04` | u32           | zero         | Always `0` |

### Row (121 bytes)

Counts on client 3474. A field named as in `characterstatic.dbss` holds that file's value for the same character on every row.

| Offset  | Type     | Field                     | Notes |
| ------- | -------- | ------------------------- | ----- |
| `+0x00` | u32      | character_id              | Same key as `characterstatic.dbss`; both files hold the same 24,553 IDs |
| `+0x04` | u8       | is_giant                  | `2` on 992 rows, `1` on 421 |
| `+0x05` | i16      | spawn_start_hour          | `-1` on 24,478 rows |
| `+0x07` | i16      | spawn_end_hour            | `-1` on 24,478 rows |
| `+0x09` | u8       | is_fixed                  | `1` on 4,534 rows |
| `+0x0A` | u16      | collect_drop_id           | Non-zero on 886 rows |
| `+0x0C` | u8       | is_siege_tent             | `1` on 45 rows, exactly the characters whose [`characterobject.dbss`](../dbss/characterobject_dbss.md) `object_kind` is KingTent (`4`), LordTent (`6`) or VillageTent (`8`): node forts, Field HQ, Command Post |
| `+0x0D` | u8       | unknown_0b                | `1` on 193 rows (fences, barricades, siege installations), exactly the `object_kind` values `3`, `7`, `10` to `24`, `26` and `29` to `35`; see [Filled From](#filled-from) |
| `+0x0E` | u8       | is_client_ai              | `1` on 3,582 rows |
| `+0x0F` | u32      | model_path_ref            | String-table index of `model_path`, the action-chart path |
| `+0x13` | u32      | model_path_hash           | Hash of `model_path` |
| `+0x17` | u8       | npc_kind                  | `gc::CharacterKind`; see [`npc_kind` Values](../dbss/characterstatic_dbss.md#npc_kind-values) |
| `+0x18` | u8       | class_type                | `101` on every row that is not a player character |
| `+0x19` | f32      | body_height               | |
| `+0x1D` | f32      | body_size                 | |
| `+0x21` | f32      | max_hp                    | `10000.0` on Ehren (`47791`) |
| `+0x25` | u64      | attribute_type_mask       | Bit `n` set for each `AttributeType` value `n` |
| `+0x2D` | u8       | loads_ai_script           | `1` on 4,860 rows: the character has an `ai_script`, and `is_client_ai` is set or `npc_kind` is `3`. The client loads the AI script itself for these |
| `+0x2E` | u8       | is_talkable               | `1` on 5,725 rows, the sheet's `TalkAble` is not `0` |
| `+0x2F` | u8       | is_tamable                | `1` on 11 rows |
| `+0x30` | u32      | is_opti_monster           | `1` on 54 rows, `2` on 13 |
| `+0x34` | u8       | is_render_shadow          | `1` on 22,103 rows |
| `+0x35` | u8       | use_default_audio         | `1` on 12,462 rows |
| `+0x36` | u32      | voice_bank_ref            | String-table index of `voice_bank` (`NPC_VCE_47343`); the empty string on 14,408 rows |
| `+0x3A` | u8       | has_char_navigation       | `1` on 87 rows, the characters with a navigation mesh of their own in `char_navigation/<character_id>/*.vnm` |
| `+0x3B` | u8       | is_carrier                | `1` on 368 rows |
| `+0x3C` | u8       | vehicle_type              | `CppEnums.VehicleType`; `65` when the character is not a vehicle (`63` in Layout 1) |
| `+0x3D` | i16      | team_no                   | `-1` on 567 rows, `1` to `7` on 306 |
| `+0x3F` | u8       | is_canon                  | `1` on 59 rows |
| `+0x40` | u8       | is_hidden_name            | `1` on 10,373 rows |
| `+0x41` | i32      | is_live_collect           | `-1` on 4 rows, `1` on 3, else `0`; see [Field Names](#field-names) |
| `+0x45` | u8 = 1   | has_ai_script             | `1` when `ai_script` is not empty, so on every row |
| `+0x46` | u32      | name_kr_ref               | String-table index of `name_kr`, the Korean name |
| `+0x4A` | u32      | title_kr_ref              | String-table index of `title_kr`, the Korean title; the empty string on 18,311 rows |
| `+0x4E` | u8       | has_condition             | `1` on 399 rows: the client's parser finds a condition in `condition_script`; see [Filled From](#filled-from) |
| `+0x4F` | u8       | grade                     | `CppEnums.CharacterGradeType` |
| `+0x50` | u8       | is_hidden_hp              | `1` on 4,054 rows |
| `+0x51` | u32      | level                     | `1` on 9,628 rows, `99` on 5,531 |
| `+0x55` | i16      | character_group           | Non-zero on 2,450 rows |
| `+0x57` | u32      | fusion_group_key          | `1` on `530` (Aal's Breath) only; see [Field Names](#field-names) |
| `+0x5B` | u8       | unknown_59                | `1` on 133 rows; `characterstatic.dbss` `unknown_b7`, the sheet's `TalkAble` is `3` |
| `+0x5C` | u8       | character_siege_using_type | `2` on 24,419 rows, `0` on 132, `1` on 2 |
| `+0x5D` | u8       | is_cannon                 | `1` on 77 rows, the client's `isCannon()`. `characterstatic.dbss` `is_cannon`, derived from `vehicle_type` |
| `+0x5E` | u8       | unknown_5c                | Always `0x15`, as `characterstatic.dbss` `unknown_08` |
| `+0x5F` | u32      | action_script_ref         | String-table index of `action_script`; `getknowledge(<id>);` on most of the 5,687 non-empty rows |
| `+0x63` | u16      | steal_drop_id             | Non-zero on 526 rows |
| `+0x65` | u16      | unknown_63                | Always `0` |
| `+0x67` | u8       | inventory_max             | Non-zero on 507 rows |
| `+0x68` | u8       | absolute_interaction      | `1` on 692 rows |
| `+0x69` | u8       | is_attacked_pvp_mode_only | `1` on 1,290 rows |
| `+0x6A` | u8       | vehicle_driver_ridable    | `1` on 3,303 rows |
| `+0x6B` | u8       | vehicle_seat_count        | `1` on 3,034 rows, up to `15` |
| `+0x6C` | u32      | condition_script_ref      | String-table index of `condition_script`, the interaction condition; non-empty on 402 rows |
| `+0x70` | u8       | vehicle_sub_type          | Non-zero on 100 rows (`1` to `4`) |
| `+0x71` | u8       | is_guild_vehicle          | `1` on 85 rows |
| `+0x72` | u8       | unknown_70                | `10` on 24,112 rows; `characterstatic.dbss` `unknown_c2`, derived from `vehicle_type` |
| `+0x73` | u8       | carriage_type             | Non-zero on 30 rows (`1` to `5`) |
| `+0x74` | u32      | text_no                   | Row of the character's name and title in the translated text (LOC type 6), `0` = no row. Always `0` |
| `+0x78` | u8       | unknown_76                | `1` on 2,418 rows; `characterstatic.dbss` `unknown_contents_group_hashes_17` |

The six `*_ref` fields index the string table from `0`. The parser stores each string under the field name without `_ref` (`model_path`, `voice_bank`, `name_kr`, `title_kr`, `action_script`, `condition_script`).

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `31277` on client 3474 |
| `+0x04` | pstr[string_count] | strings      | Counted entries, indexed from `0` |

The entry layout is the one [npcsimply.bss](npcsimply_bss.md) uses: a u8 `is_wide` (`1` for UTF-16LE, `0` for UTF-8), a u32 byte length and the text, with no terminator. On client 3474, 17,566 entries are UTF-16LE (the scripts and the Korean texts) and 13,711 UTF-8 (model paths and voice banks). Index `1` is the empty string. The last entry ends at the trailer.

## Layout 2

`character_id` is a u16, and `vehicle_type` is `65` on a character that is no
vehicle.

### Row (119 bytes)

| Offset  | Type     | Field                     | Notes |
| ------- | -------- | ------------------------- | ----- |
| `+0x00` | u16      | character_id | |
| `+0x02` | u8       | is_giant | |
| `+0x03` | i16      | spawn_start_hour | |
| `+0x05` | i16      | spawn_end_hour | |
| `+0x07` | u8       | is_fixed | |
| `+0x08` | u16      | collect_drop_id | |
| `+0x0A` | u8       | is_siege_tent | |
| `+0x0B` | u8       | unknown_0b | |
| `+0x0C` | u8       | is_client_ai | |
| `+0x0D` | u32      | model_path_ref | |
| `+0x11` | u32      | model_path_hash | |
| `+0x15` | u8       | npc_kind | |
| `+0x16` | u8       | class_type | |
| `+0x17` | f32      | body_height | |
| `+0x1B` | f32      | body_size | |
| `+0x1F` | f32      | max_hp | |
| `+0x23` | u64      | attribute_type_mask | |
| `+0x2B` | u8       | loads_ai_script | |
| `+0x2C` | u8       | is_talkable | |
| `+0x2D` | u8       | is_tamable | |
| `+0x2E` | u32      | is_opti_monster | |
| `+0x32` | u8       | is_render_shadow | |
| `+0x33` | u8       | use_default_audio | |
| `+0x34` | u32      | voice_bank_ref | |
| `+0x38` | u8       | has_char_navigation | |
| `+0x39` | u8       | is_carrier | |
| `+0x3A` | u8       | vehicle_type | |
| `+0x3B` | i16      | team_no | |
| `+0x3D` | u8       | is_canon | |
| `+0x3E` | u8       | is_hidden_name | |
| `+0x3F` | i32      | is_live_collect | |
| `+0x43` | u8       | has_ai_script | |
| `+0x44` | u32      | name_kr_ref | |
| `+0x48` | u32      | title_kr_ref | |
| `+0x4C` | u8       | has_condition | |
| `+0x4D` | u8       | grade | |
| `+0x4E` | u8       | is_hidden_hp | |
| `+0x4F` | u32      | level | |
| `+0x53` | i16      | character_group | |
| `+0x55` | u32      | fusion_group_key | |
| `+0x59` | u8       | unknown_59 | |
| `+0x5A` | u8       | character_siege_using_type | |
| `+0x5B` | u8       | is_cannon  | |
| `+0x5C` | u8       | unknown_5c | |
| `+0x5D` | u32      | action_script_ref | |
| `+0x61` | u16      | steal_drop_id | |
| `+0x63` | u16      | unknown_63 | |
| `+0x65` | u8       | inventory_max | |
| `+0x66` | u8       | absolute_interaction | |
| `+0x67` | u8       | is_attacked_pvp_mode_only | |
| `+0x68` | u8       | vehicle_driver_ridable | |
| `+0x69` | u8       | vehicle_seat_count | |
| `+0x6A` | u32      | condition_script_ref | |
| `+0x6E` | u8       | vehicle_sub_type | |
| `+0x6F` | u8       | is_guild_vehicle | |
| `+0x70` | u8       | unknown_70 | |
| `+0x71` | u8       | carriage_type | |
| `+0x72` | u32      | text_no    | |
| `+0x76` | u8       | unknown_76 | |

## Layout 1

The client 1784 file (15,704 rows of 121 bytes). It has 4 more bytes after `model_path_hash` and a zero byte after `absolute_interaction`, and lacks `unknown_63` and `unknown_76`. Only Row differs from Layout 2. `vehicle_type` is `63` for "not a vehicle", as in `characterstatic.dbss` Layout 1 (`63` is GuildDragon on the live client), and still `63` on client 2553.

The file holds no layout number; the parser reads it with the layout whose rows end where the string table starts, trying the one whose Versions clients cover the loaded client first. Layout 1 records hold None for `unknown_76`. On client 1784 all 15,704 rows equal `characterstatic.dbss` on the eleven fields both files hold, from `npc_kind` to `condition_script`.

### Row (121 bytes)

| Offset  | Type     | Field                                | Notes |
| ------- | -------- | ------------------------------------ | ----- |
| `+0x00` | u16      | character_id                         | |
| `+0x02` | u8       | is_giant                             | |
| `+0x03` | i16      | spawn_start_hour                     | |
| `+0x05` | i16      | spawn_end_hour                       | |
| `+0x07` | u8       | is_fixed                             | |
| `+0x08` | u16      | collect_drop_id                      | |
| `+0x0A` | u8       | is_siege_tent                        | |
| `+0x0B` | u8       | unknown_0b                           | |
| `+0x0C` | u8       | is_client_ai                         | |
| `+0x0D` | u32      | model_path_ref                       | |
| `+0x11` | u32      | model_path_hash                      | |
| `+0x15` | u32      | simple_model_path_hash               | Hash of `<model_path>_simple`, set on the 96 player character rows; `characterstatic.dbss` holds the same value |
| `+0x19` | u8       | npc_kind                             | |
| `+0x1A` | u8       | class_type                           | |
| `+0x1B` | f32      | body_height                          | |
| `+0x1F` | f32      | body_size                            | |
| `+0x23` | f32      | max_hp                               | |
| `+0x27` | u64      | attribute_type_mask                  | |
| `+0x2F` | u8       | loads_ai_script                      | |
| `+0x30` | u8       | is_talkable                          | |
| `+0x31` | u8       | is_tamable                           | |
| `+0x32` | u32      | is_opti_monster                      | |
| `+0x36` | u8       | is_render_shadow                     | |
| `+0x37` | u8       | use_default_audio                    | |
| `+0x38` | u32      | voice_bank_ref                       | |
| `+0x3C` | u8       | has_char_navigation                  | |
| `+0x3D` | u8       | is_carrier                           | |
| `+0x3E` | u8       | vehicle_type                         | |
| `+0x3F` | i16      | team_no                              | |
| `+0x41` | u8       | is_canon                             | |
| `+0x42` | u8       | is_hidden_name                       | |
| `+0x43` | i32      | is_live_collect                      | |
| `+0x47` | u8       | has_ai_script                        | |
| `+0x48` | u32      | name_kr_ref                          | |
| `+0x4C` | u32      | title_kr_ref                         | |
| `+0x50` | u8       | has_condition                        | |
| `+0x51` | u8       | grade                                | |
| `+0x52` | u8       | is_hidden_hp                         | |
| `+0x53` | u32      | level                                | |
| `+0x57` | i16      | character_group                      | |
| `+0x59` | u32      | fusion_group_key                     | |
| `+0x5D` | u8       | unknown_59                           | |
| `+0x5E` | u8       | character_siege_using_type           | |
| `+0x5F` | u8       | is_cannon                            | |
| `+0x60` | u8       | unknown_5c                           | |
| `+0x61` | u32      | action_script_ref                    | |
| `+0x65` | u16      | steal_drop_id                        | |
| `+0x67` | u8       | inventory_max                        | |
| `+0x68` | u8       | absolute_interaction                 | |
| `+0x69` | u8       | unknown_after_absolute_interaction   | Always `0` |
| `+0x6A` | u8       | is_attacked_pvp_mode_only            | |
| `+0x6B` | u8       | vehicle_driver_ridable               | |
| `+0x6C` | u8       | vehicle_seat_count                   | |
| `+0x6D` | u32      | condition_script_ref                 | |
| `+0x71` | u8       | vehicle_sub_type                     | |
| `+0x72` | u8       | is_guild_vehicle                     | |
| `+0x73` | u8       | unknown_70                           | |
| `+0x74` | u8       | carriage_type                        | |
| `+0x75` | u32      | text_no                              | Always `0` |

## Field Names

Every named field except `is_live_collect`, `fusion_group_key` and the four in [Filled From](#filled-from) carries the name of the [characterstatic.dbss](../dbss/characterstatic_dbss.md) field it equals, and each `*_ref` the name of the string it points at: on client 3474 all 24,553 rows hold the same value as that file's field for the same character, the six strings included. `characterstatic.dbss` takes those names from the `Character_Table` sheet of a private server's `DataSheets.bexcel` on client 1784 (see its [Field Names](../dbss/characterstatic_dbss.md#field-names)).

The other two match a `Character_Table` column by value on every row that shares a key with the sheet:

| Field | `Character_Table` column | Rows that agree, client 1784 | Rows that agree, client 3474 |
| ----- | ------------------------ | ---------------------------- | ---------------------------- |
| `is_live_collect` | `IsLiveCollect` | 15,704 of 15,704 | 16,058 of 16,058 |
| `fusion_group_key` | `FusionGroupKey` | 15,704 of 15,704 | 16,058 of 16,058 |

Both fields sit where `characterstatic.dbss` has `is_live_collect` and `unknown_1b`, and hold the same values. `fusion_group_key` is non-zero on one row in both clients (`1` on character `530`, Aal's Breath), so its match rests on that row and the zeros.

### Filled From

The client 1784 game code fills a row of this table from the character's full
`characterstatic.dbss` record, which gives the source of every field. Four
fields are worked out there and have no counterpart in that file:

| Field | `1` when |
| ----- | -------- |
| `is_siege_tent` | `object_kind` is `4`, `6` or `8`. The 2016 client names these KingTent, LordTent and VillageTent and has a `gc::ObjectStaticStatus` member `_isSiegeTent` |
| `loads_ai_script` | The record holds a loaded AI script: `ai_script` is not empty, and `is_client_ai` is set or `npc_kind` is `3` |
| `has_char_navigation` | The record holds a navigation mesh, loaded from `char_navigation/<character_id>/*.vnm` |
| `has_condition` | Parsing `condition_script` gives at least one condition group |

I checked each rule on every row of clients 1784, 2005, 3464 and 3537. They
all hold, except that `has_condition` is `0` on three rows with a
`condition_script` on clients 3464 and 3537 (`23751` Mirumok Watcher Offin,
`23767`, `23810`). Their script is `'getitemcount(40414,0)>0;'` with the quote
characters in the text, so the client most likely finds no condition in it.

The same code fills these fields, which hold one value on every row:

| Field | Source |
| ----- | ------ |
| `unknown_5c` | The sheet's `MiniGameType`, `21` for an empty cell. Under 21 it picks a bit in the actor's list of interactions |
| `unknown_after_absolute_interaction` (Layout 1) | Bit 0 of `characterstatic.dbss` `unknown_a8` |
| `text_no` | `characterstatic.dbss` `text_no` |
| `is_cannon` | `characterstatic.dbss` `is_cannon`: `1` for vehicle types 37, 39, 41, 42, 43 and 45 (no character has 45), held on every record of the seven clients from 1762 to 3561 I read |

`unknown_0b` comes from the same place as `is_siege_tent`, but no source names
it. The 2016 member next to `_isSiegeTent` is `_isSiegeOrFortressTent`, and
the list does not hold the tent kinds `4`, `6` and `8`, so that name does not
fit.

## Notes

- `characterstatic.dbss` gained `unknown_contents_group_hashes_17` in client 3464, and `unknown_76` holds the same value here. The client 1784 row has no such byte.
- Earlier names: `is_siege_tent` was `unknown_0a`, `loads_ai_script` `unknown_2b`, `is_talkable` `unknown_2c`, `has_char_navigation` `unknown_38`, `is_canon` `unknown_3d`, `has_ai_script` `unknown_43`, `has_condition` `unknown_4c`, `character_siege_using_type` `unknown_5a` and `simple_model_path_hash` `unknown_after_model_path_hash`. `is_cannon` was `unknown_5b` and `text_no` `unknown_72`. `unknown_2f` is now part of `is_opti_monster`.
- The row stores the fields in another order than `characterstatic.dbss`: `team_no`, `carriage_type`, `steal_drop_id` and `attribute_type_mask` sit after the strings there and in the fixed row here.
- [Attribute Types](../dbss/characterstatic_dbss.md#attribute-types) and [`npc_kind` Values](../dbss/characterstatic_dbss.md#npc_kind-values) in the `characterstatic.dbss` doc apply to this file unchanged.

## Open Questions

### What do `unknown_0b` and `unknown_76` mark?

The rule for `unknown_0b` is known (see [Filled From](#filled-from)), its
name is not. `unknown_76` is `characterstatic.dbss`
`unknown_contents_group_hashes_17`, which client 1784 does not have.
