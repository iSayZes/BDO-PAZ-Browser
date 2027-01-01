# `shadowarenaproficiencyoption.bss` Format

## Purpose

The Shadow Arena progression settings: proficiency experience, the
smuggler, silver and experience gains, clan positions, team revival, the
hidden and beginner heroes and the bot match counts. One record of single
values and two class lists. Clients 1292 to 1771 hold the real settings.
From client 1774 every value is `0` except `rival_alert_distance`, both
lists are empty, and the file is gone from client 2545.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records        | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | -------------- | --------- |
| 23     | 1659 and later | `shadowarenaproficiencyoption.bss` | 234   | 1 String Table | 4         |
| 22     | 1594 to 1649   | `shadowarenaproficiencyoption.bss` | 228   | 1 String Table | 4         |
| 21     | 1584 to 1590   | `shadowarenaproficiencyoption.bss` | 224   | 1 String Table | 4         |
| 20     | 1547 to 1579   | `shadowarenaproficiencyoption.bss` | 222   | 1 String Table | 4         |
| 19     | 1519 to 1537   | `shadowarenaproficiencyoption.bss` | 211   | 1 String Table | 4         |
| 18     | 1459 to 1509   | `shadowarenaproficiencyoption.bss` | 209   | 1 String Table | 4         |
| 17     | 1453           | `shadowarenaproficiencyoption.bss` | 207   | 1 String Table | 4         |
| 16     | 1450           | `shadowarenaproficiencyoption.bss` | 203   | 1 String Table | 4         |
| 15     | 1439 to 1445   | `shadowarenaproficiencyoption.bss` | 163   | 1 String Table | 4         |
| 14     | 1430 to 1433   | `shadowarenaproficiencyoption.bss` | 158   | 1 String Table | 4         |
| 13     | 1426           | `shadowarenaproficiencyoption.bss` | 154   | 1 String Table | 4         |
| 12     | 1421           | `shadowarenaproficiencyoption.bss` | 146   | 1 String Table | 4         |
| 11     | 1405 to 1417   | `shadowarenaproficiencyoption.bss` | 138   | 1 String Table | 4         |
| 10     | 1390 to 1401   | `shadowarenaproficiencyoption.bss` | 134   | 1 String Table | 4         |
| 9      | 1379 to 1386   | `shadowarenaproficiencyoption.bss` | 120   | 1 String Table | 4         |
| 8      | 1366 to 1372   | `shadowarenaproficiencyoption.bss` | 116   | 1 String Table | 4         |
| 7      | 1360 to 1364   | `shadowarenaproficiencyoption.bss` | 112   | 1 String Table | 4         |
| 6      | 1355 to 1358   | `shadowarenaproficiencyoption.bss` | 104   | 1 String Table | 4         |
| 5      | 1351           | `shadowarenaproficiencyoption.bss` | 70    | 1 String Table | 4         |
| 4      | 1316 to 1348   | `shadowarenaproficiencyoption.bss` | 62    | 1 String Table | 4         |
| 3      | 1313           | `shadowarenaproficiencyoption.bss` | 50    | 1 String Table | 4         |
| 2      | 1304 to 1311   | `shadowarenaproficiencyoption.bss` | 40    | 1 String Table | 4         |
| 1      | 1292           | `shadowarenaproficiencyoption.bss` | 36    | 1 String Table | 4         |

| Layout | File                               | Known          | Unknown    |
| ------ | ---------------------------------- | -------------- | ---------- |
| 23     | `shadowarenaproficiencyoption.bss` | 230 B (98.3%)  | 4 B (1.7%) |
| 22     | `shadowarenaproficiencyoption.bss` | 224 B (98.2%)  | 4 B (1.8%) |
| 21     | `shadowarenaproficiencyoption.bss` | 220 B (98.2%)  | 4 B (1.8%) |
| 20     | `shadowarenaproficiencyoption.bss` | 218 B (98.2%)  | 4 B (1.8%) |
| 19     | `shadowarenaproficiencyoption.bss` | 207 B (98.1%)  | 4 B (1.9%) |
| 18     | `shadowarenaproficiencyoption.bss` | 205 B (98.1%)  | 4 B (1.9%) |
| 17     | `shadowarenaproficiencyoption.bss` | 203 B (98.1%)  | 4 B (1.9%) |
| 16     | `shadowarenaproficiencyoption.bss` | 199 B (98.0%)  | 4 B (2.0%) |
| 15     | `shadowarenaproficiencyoption.bss` | 159 B (97.5%)  | 4 B (2.5%) |
| 14     | `shadowarenaproficiencyoption.bss` | 154 B (97.5%)  | 4 B (2.5%) |
| 13     | `shadowarenaproficiencyoption.bss` | 150 B (97.4%)  | 4 B (2.6%) |
| 12     | `shadowarenaproficiencyoption.bss` | 142 B (97.3%)  | 4 B (2.7%) |
| 11     | `shadowarenaproficiencyoption.bss` | 134 B (97.1%)  | 4 B (2.9%) |
| 10     | `shadowarenaproficiencyoption.bss` | 130 B (97.0%)  | 4 B (3.0%) |
| 9      | `shadowarenaproficiencyoption.bss` | 116 B (96.7%)  | 4 B (3.3%) |
| 8      | `shadowarenaproficiencyoption.bss` | 112 B (96.6%)  | 4 B (3.4%) |
| 7      | `shadowarenaproficiencyoption.bss` | 112 B (100.0%) | 0 B (0.0%) |
| 6      | `shadowarenaproficiencyoption.bss` | 104 B (100.0%) | 0 B (0.0%) |
| 5      | `shadowarenaproficiencyoption.bss` | 70 B (100.0%)  | 0 B (0.0%) |
| 4      | `shadowarenaproficiencyoption.bss` | 62 B (100.0%)  | 0 B (0.0%) |
| 3      | `shadowarenaproficiencyoption.bss` | 50 B (100.0%)  | 0 B (0.0%) |
| 2      | `shadowarenaproficiencyoption.bss` | 40 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaproficiencyoption.bss` | 36 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result    | Checked against |
| ------ | --------- | --------------- |
| 3569   | No file   | `b05fb7a4bf08`  |
| 3561   | No file   | `b05fb7a4bf08`  |
| 3537   | No file   | `b05fb7a4bf08`  |
| 3483   | No file   | `b05fb7a4bf08`  |
| 3482   | No file   | `b05fb7a4bf08`  |
| 3474   | No file   | `b05fb7a4bf08`  |
| 3473   | No file   | `b05fb7a4bf08`  |
| 3464   | No file   | `b05fb7a4bf08`  |
| 3458   | No file   | `b05fb7a4bf08`  |
| 3454   | No file   | `b05fb7a4bf08`  |
| 3444   | No file   | `b05fb7a4bf08`  |
| 3435   | No file   | `b05fb7a4bf08`  |
| 3426   | No file   | `b05fb7a4bf08`  |
| 3418   | No file   | `b05fb7a4bf08`  |
| 3412   | No file   | `b05fb7a4bf08`  |
| 3402   | No file   | `b05fb7a4bf08`  |
| 3396   | No file   | `b05fb7a4bf08`  |
| 3387   | No file   | `b05fb7a4bf08`  |
| 3381   | No file   | `b05fb7a4bf08`  |
| 3373   | No file   | `b05fb7a4bf08`  |
| 3364   | No file   | `b05fb7a4bf08`  |
| 3356   | No file   | `b05fb7a4bf08`  |
| 3349   | No file   | `b05fb7a4bf08`  |
| 3342   | No file   | `b05fb7a4bf08`  |
| 3335   | No file   | `b05fb7a4bf08`  |
| 3326   | No file   | `b05fb7a4bf08`  |
| 3321   | No file   | `b05fb7a4bf08`  |
| 3314   | No file   | `b05fb7a4bf08`  |
| 3303   | No file   | `b05fb7a4bf08`  |
| 3302   | No file   | `b05fb7a4bf08`  |
| 3293   | No file   | `b05fb7a4bf08`  |
| 3283   | No file   | `b05fb7a4bf08`  |
| 3275   | No file   | `b05fb7a4bf08`  |
| 3267   | No file   | `b05fb7a4bf08`  |
| 3258   | No file   | `b05fb7a4bf08`  |
| 3251   | No file   | `b05fb7a4bf08`  |
| 3242   | No file   | `b05fb7a4bf08`  |
| 3235   | No file   | `b05fb7a4bf08`  |
| 3229   | No file   | `b05fb7a4bf08`  |
| 3212   | No file   | `b05fb7a4bf08`  |
| 3203   | No file   | `b05fb7a4bf08`  |
| 3193   | No file   | `b05fb7a4bf08`  |
| 3186   | No file   | `b05fb7a4bf08`  |
| 3177   | No file   | `b05fb7a4bf08`  |
| 3169   | No file   | `b05fb7a4bf08`  |
| 3158   | No file   | `b05fb7a4bf08`  |
| 3151   | No file   | `b05fb7a4bf08`  |
| 3144   | No file   | `b05fb7a4bf08`  |
| 3133   | No file   | `b05fb7a4bf08`  |
| 3125   | No file   | `b05fb7a4bf08`  |
| 3118   | No file   | `b05fb7a4bf08`  |
| 3111   | No file   | `b05fb7a4bf08`  |
| 3103   | No file   | `b05fb7a4bf08`  |
| 3095   | No file   | `b05fb7a4bf08`  |
| 3086   | No file   | `b05fb7a4bf08`  |
| 3072   | No file   | `b05fb7a4bf08`  |
| 3062   | No file   | `b05fb7a4bf08`  |
| 3052   | No file   | `b05fb7a4bf08`  |
| 3045   | No file   | `b05fb7a4bf08`  |
| 3037   | No file   | `b05fb7a4bf08`  |
| 3030   | No file   | `b05fb7a4bf08`  |
| 3021   | No file   | `b05fb7a4bf08`  |
| 3012   | No file   | `b05fb7a4bf08`  |
| 3002   | No file   | `b05fb7a4bf08`  |
| 2995   | No file   | `b05fb7a4bf08`  |
| 2987   | No file   | `b05fb7a4bf08`  |
| 2978   | No file   | `b05fb7a4bf08`  |
| 2970   | No file   | `b05fb7a4bf08`  |
| 2959   | No file   | `b05fb7a4bf08`  |
| 2951   | No file   | `b05fb7a4bf08`  |
| 2942   | No file   | `b05fb7a4bf08`  |
| 2935   | No file   | `b05fb7a4bf08`  |
| 2932   | No file   | `b05fb7a4bf08`  |
| 2923   | No file   | `b05fb7a4bf08`  |
| 2919   | No file   | `b05fb7a4bf08`  |
| 2907   | No file   | `b05fb7a4bf08`  |
| 2900   | No file   | `b05fb7a4bf08`  |
| 2891   | No file   | `b05fb7a4bf08`  |
| 2882   | No file   | `b05fb7a4bf08`  |
| 2872   | No file   | `b05fb7a4bf08`  |
| 2863   | No file   | `b05fb7a4bf08`  |
| 2855   | No file   | `b05fb7a4bf08`  |
| 2849   | No file   | `b05fb7a4bf08`  |
| 2844   | No file   | `b05fb7a4bf08`  |
| 2834   | No file   | `b05fb7a4bf08`  |
| 2825   | No file   | `b05fb7a4bf08`  |
| 2819   | No file   | `b05fb7a4bf08`  |
| 2811   | No file   | `b05fb7a4bf08`  |
| 2803   | No file   | `b05fb7a4bf08`  |
| 2794   | No file   | `b05fb7a4bf08`  |
| 2783   | No file   | `b05fb7a4bf08`  |
| 2774   | No file   | `b05fb7a4bf08`  |
| 2765   | No file   | `b05fb7a4bf08`  |
| 2756   | No file   | `b05fb7a4bf08`  |
| 2750   | No file   | `b05fb7a4bf08`  |
| 2743   | No file   | `b05fb7a4bf08`  |
| 2736   | No file   | `b05fb7a4bf08`  |
| 2726   | No file   | `b05fb7a4bf08`  |
| 2717   | No file   | `b05fb7a4bf08`  |
| 2709   | No file   | `b05fb7a4bf08`  |
| 2703   | No file   | `b05fb7a4bf08`  |
| 2695   | No file   | `b05fb7a4bf08`  |
| 2684   | No file   | `b05fb7a4bf08`  |
| 2672   | No file   | `b05fb7a4bf08`  |
| 2665   | No file   | `b05fb7a4bf08`  |
| 2657   | No file   | `b05fb7a4bf08`  |
| 2649   | No file   | `b05fb7a4bf08`  |
| 2644   | No file   | `b05fb7a4bf08`  |
| 2637   | No file   | `b05fb7a4bf08`  |
| 2629   | No file   | `b05fb7a4bf08`  |
| 2619   | No file   | `b05fb7a4bf08`  |
| 2612   | No file   | `b05fb7a4bf08`  |
| 2606   | No file   | `b05fb7a4bf08`  |
| 2602   | No file   | `b05fb7a4bf08`  |
| 2601   | No file   | `b05fb7a4bf08`  |
| 2592   | No file   | `b05fb7a4bf08`  |
| 2583   | No file   | `b05fb7a4bf08`  |
| 2575   | No file   | `b05fb7a4bf08`  |
| 2567   | No file   | `b05fb7a4bf08`  |
| 2560   | No file   | `b05fb7a4bf08`  |
| 2553   | No file   | `b05fb7a4bf08`  |
| 2545   | No file   | `b05fb7a4bf08`  |
| 2538   | Layout 23 | `b05fb7a4bf08`  |
| 2529   | Layout 23 | `b05fb7a4bf08`  |
| 2519   | Layout 23 | `b05fb7a4bf08`  |
| 2513   | Layout 23 | `b05fb7a4bf08`  |
| 2510   | Layout 23 | `b05fb7a4bf08`  |
| 2507   | Layout 23 | `b05fb7a4bf08`  |
| 2503   | Layout 23 | `b05fb7a4bf08`  |
| 2498   | Layout 23 | `b05fb7a4bf08`  |
| 2492   | Layout 23 | `b05fb7a4bf08`  |
| 2487   | Layout 23 | `b05fb7a4bf08`  |
| 2480   | Layout 23 | `b05fb7a4bf08`  |
| 2474   | Layout 23 | `b05fb7a4bf08`  |
| 2468   | Layout 23 | `b05fb7a4bf08`  |
| 2460   | Layout 23 | `b05fb7a4bf08`  |
| 2453   | Layout 23 | `b05fb7a4bf08`  |
| 2444   | Layout 23 | `b05fb7a4bf08`  |
| 2438   | Layout 23 | `b05fb7a4bf08`  |
| 2434   | Layout 23 | `b05fb7a4bf08`  |
| 2429   | Layout 23 | `b05fb7a4bf08`  |
| 2421   | Layout 23 | `b05fb7a4bf08`  |
| 2414   | Layout 23 | `b05fb7a4bf08`  |
| 2407   | Layout 23 | `b05fb7a4bf08`  |
| 2401   | Layout 23 | `b05fb7a4bf08`  |
| 2397   | Layout 23 | `b05fb7a4bf08`  |
| 2393   | Layout 23 | `b05fb7a4bf08`  |
| 2384   | Layout 23 | `b05fb7a4bf08`  |
| 2378   | Layout 23 | `b05fb7a4bf08`  |
| 2372   | Layout 23 | `b05fb7a4bf08`  |
| 2358   | Layout 23 | `b05fb7a4bf08`  |
| 2352   | Layout 23 | `b05fb7a4bf08`  |
| 2347   | Layout 23 | `b05fb7a4bf08`  |
| 2343   | Layout 23 | `b05fb7a4bf08`  |
| 2335   | Layout 23 | `b05fb7a4bf08`  |
| 2327   | Layout 23 | `b05fb7a4bf08`  |
| 2324   | Layout 23 | `b05fb7a4bf08`  |
| 2319   | Layout 23 | `b05fb7a4bf08`  |
| 2313   | Layout 23 | `b05fb7a4bf08`  |
| 2308   | Layout 23 | `b05fb7a4bf08`  |
| 2302   | Layout 23 | `b05fb7a4bf08`  |
| 2295   | Layout 23 | `b05fb7a4bf08`  |
| 2290   | Layout 23 | `b05fb7a4bf08`  |
| 2284   | Layout 23 | `b05fb7a4bf08`  |
| 2276   | Layout 23 | `b05fb7a4bf08`  |
| 2269   | Layout 23 | `b05fb7a4bf08`  |
| 2259   | Layout 23 | `b05fb7a4bf08`  |
| 2250   | Layout 23 | `b05fb7a4bf08`  |
| 2243   | Layout 23 | `b05fb7a4bf08`  |
| 2235   | Layout 23 | `b05fb7a4bf08`  |
| 2229   | Layout 23 | `b05fb7a4bf08`  |
| 2224   | Layout 23 | `b05fb7a4bf08`  |
| 2218   | Layout 23 | `b05fb7a4bf08`  |
| 2215   | Layout 23 | `b05fb7a4bf08`  |
| 2207   | Layout 23 | `b05fb7a4bf08`  |
| 2203   | Layout 23 | `b05fb7a4bf08`  |
| 2196   | Layout 23 | `b05fb7a4bf08`  |
| 2192   | Layout 23 | `b05fb7a4bf08`  |
| 2189   | Layout 23 | `b05fb7a4bf08`  |
| 2183   | Layout 23 | `b05fb7a4bf08`  |
| 2179   | Layout 23 | `b05fb7a4bf08`  |
| 2171   | Layout 23 | `b05fb7a4bf08`  |
| 2163   | Layout 23 | `b05fb7a4bf08`  |
| 2156   | Layout 23 | `b05fb7a4bf08`  |
| 2151   | Layout 23 | `b05fb7a4bf08`  |
| 2147   | Layout 23 | `b05fb7a4bf08`  |
| 2142   | Layout 23 | `b05fb7a4bf08`  |
| 2138   | Layout 23 | `b05fb7a4bf08`  |
| 2134   | Layout 23 | `b05fb7a4bf08`  |
| 2130   | Layout 23 | `b05fb7a4bf08`  |
| 2122   | Layout 23 | `b05fb7a4bf08`  |
| 2107   | Layout 23 | `b05fb7a4bf08`  |
| 2098   | Layout 23 | `b05fb7a4bf08`  |
| 2089   | Layout 23 | `b05fb7a4bf08`  |
| 2081   | Layout 23 | `b05fb7a4bf08`  |
| 2073   | Layout 23 | `b05fb7a4bf08`  |
| 2067   | Layout 23 | `b05fb7a4bf08`  |
| 2063   | Layout 23 | `b05fb7a4bf08`  |
| 2059   | Layout 23 | `b05fb7a4bf08`  |
| 2052   | Layout 23 | `b05fb7a4bf08`  |
| 2044   | Layout 23 | `b05fb7a4bf08`  |
| 2039   | Layout 23 | `b05fb7a4bf08`  |
| 2032   | Layout 23 | `b05fb7a4bf08`  |
| 2025   | Layout 23 | `b05fb7a4bf08`  |
| 2011   | Layout 23 | `b05fb7a4bf08`  |
| 2005   | Layout 23 | `b05fb7a4bf08`  |
| 2000   | Layout 23 | `b05fb7a4bf08`  |
| 1996   | Layout 23 | `b05fb7a4bf08`  |
| 1991   | Layout 23 | `b05fb7a4bf08`  |
| 1985   | Layout 23 | `b05fb7a4bf08`  |
| 1980   | Layout 23 | `b05fb7a4bf08`  |
| 1969   | Layout 23 | `b05fb7a4bf08`  |
| 1964   | Layout 23 | `b05fb7a4bf08`  |
| 1958   | Layout 23 | `b05fb7a4bf08`  |
| 1950   | Layout 23 | `b05fb7a4bf08`  |
| 1945   | Layout 23 | `b05fb7a4bf08`  |
| 1937   | Layout 23 | `b05fb7a4bf08`  |
| 1933   | Layout 23 | `b05fb7a4bf08`  |
| 1927   | Layout 23 | `b05fb7a4bf08`  |
| 1921   | Layout 23 | `b05fb7a4bf08`  |
| 1914   | Layout 23 | `b05fb7a4bf08`  |
| 1908   | Layout 23 | `b05fb7a4bf08`  |
| 1897   | Layout 23 | `b05fb7a4bf08`  |
| 1892   | Layout 23 | `b05fb7a4bf08`  |
| 1886   | Layout 23 | `b05fb7a4bf08`  |
| 1881   | Layout 23 | `b05fb7a4bf08`  |
| 1871   | Layout 23 | `b05fb7a4bf08`  |
| 1866   | Layout 23 | `b05fb7a4bf08`  |
| 1862   | Layout 23 | `b05fb7a4bf08`  |
| 1854   | Layout 23 | `b05fb7a4bf08`  |
| 1846   | Layout 23 | `b05fb7a4bf08`  |
| 1838   | Layout 23 | `b05fb7a4bf08`  |
| 1832   | Layout 23 | `b05fb7a4bf08`  |
| 1826   | Layout 23 | `b05fb7a4bf08`  |
| 1822   | Layout 23 | `b05fb7a4bf08`  |
| 1818   | Layout 23 | `b05fb7a4bf08`  |
| 1804   | Layout 23 | `b05fb7a4bf08`  |
| 1794   | Layout 23 | `b05fb7a4bf08`  |
| 1790   | Layout 23 | `b05fb7a4bf08`  |
| 1784   | Layout 23 | `b05fb7a4bf08`  |
| 1774   | Layout 23 | `b05fb7a4bf08`  |
| 1771   | Layout 23 | `b05fb7a4bf08`  |
| 1762   | Layout 23 | `b05fb7a4bf08`  |
| 1759   | Layout 23 | `b05fb7a4bf08`  |
| 1754   | Layout 23 | `b05fb7a4bf08`  |
| 1749   | Layout 23 | `b05fb7a4bf08`  |
| 1743   | Layout 23 | `b05fb7a4bf08`  |
| 1737   | Layout 23 | `b05fb7a4bf08`  |
| 1731   | Layout 23 | `b05fb7a4bf08`  |
| 1725   | Layout 23 | `b05fb7a4bf08`  |
| 1717   | Layout 23 | `b05fb7a4bf08`  |
| 1710   | Layout 23 | `b05fb7a4bf08`  |
| 1704   | Layout 23 | `b05fb7a4bf08`  |
| 1698   | Layout 23 | `b05fb7a4bf08`  |
| 1690   | Layout 23 | `b05fb7a4bf08`  |
| 1685   | Layout 23 | `b05fb7a4bf08`  |
| 1680   | Layout 23 | `b05fb7a4bf08`  |
| 1674   | Layout 23 | `b05fb7a4bf08`  |
| 1668   | Layout 23 | `b05fb7a4bf08`  |
| 1659   | Layout 23 | `b05fb7a4bf08`  |
| 1649   | Layout 22 | `b05fb7a4bf08`  |
| 1642   | Layout 22 | `b05fb7a4bf08`  |
| 1636   | Layout 22 | `b05fb7a4bf08`  |
| 1628   | Layout 22 | `b05fb7a4bf08`  |
| 1622   | Layout 22 | `b05fb7a4bf08`  |
| 1614   | Layout 22 | `b05fb7a4bf08`  |
| 1608   | Layout 22 | `b05fb7a4bf08`  |
| 1602   | Layout 22 | `b05fb7a4bf08`  |
| 1598   | Layout 22 | `b05fb7a4bf08`  |
| 1594   | Layout 22 | `b05fb7a4bf08`  |
| 1590   | Layout 21 | `b05fb7a4bf08`  |
| 1587   | Layout 21 | `b05fb7a4bf08`  |
| 1584   | Layout 21 | `b05fb7a4bf08`  |
| 1579   | Layout 20 | `b05fb7a4bf08`  |
| 1572   | Layout 20 | `b05fb7a4bf08`  |
| 1565   | Layout 20 | `b05fb7a4bf08`  |
| 1559   | Layout 20 | `b05fb7a4bf08`  |
| 1554   | Layout 20 | `b05fb7a4bf08`  |
| 1547   | Layout 20 | `b05fb7a4bf08`  |
| 1537   | Layout 19 | `b05fb7a4bf08`  |
| 1529   | Layout 19 | `b05fb7a4bf08`  |
| 1524   | Layout 19 | `b05fb7a4bf08`  |
| 1519   | Layout 19 | `b05fb7a4bf08`  |
| 1509   | Layout 18 | `b05fb7a4bf08`  |
| 1506   | Layout 18 | `b05fb7a4bf08`  |
| 1504   | Layout 18 | `b05fb7a4bf08`  |
| 1500   | Layout 18 | `b05fb7a4bf08`  |
| 1493   | Layout 18 | `b05fb7a4bf08`  |
| 1489   | Layout 18 | `b05fb7a4bf08`  |
| 1485   | Layout 18 | `b05fb7a4bf08`  |
| 1481   | Layout 18 | `b05fb7a4bf08`  |
| 1474   | Layout 18 | `b05fb7a4bf08`  |
| 1466   | Layout 18 | `b05fb7a4bf08`  |
| 1462   | Layout 18 | `b05fb7a4bf08`  |
| 1459   | Layout 18 | `b05fb7a4bf08`  |
| 1453   | Layout 17 | `b05fb7a4bf08`  |
| 1450   | Layout 16 | `b05fb7a4bf08`  |
| 1445   | Layout 15 | `b05fb7a4bf08`  |
| 1439   | Layout 15 | `b05fb7a4bf08`  |
| 1433   | Layout 14 | `b05fb7a4bf08`  |
| 1430   | Layout 14 | `b05fb7a4bf08`  |
| 1426   | Layout 13 | `b05fb7a4bf08`  |
| 1421   | Layout 12 | `b05fb7a4bf08`  |
| 1417   | Layout 11 | `b05fb7a4bf08`  |
| 1416   | Layout 11 | `b05fb7a4bf08`  |
| 1409   | Layout 11 | `b05fb7a4bf08`  |
| 1405   | Layout 11 | `b05fb7a4bf08`  |
| 1401   | Layout 10 | `b05fb7a4bf08`  |
| 1396   | Layout 10 | `b05fb7a4bf08`  |
| 1391   | Layout 10 | `b05fb7a4bf08`  |
| 1390   | Layout 10 | `b05fb7a4bf08`  |
| 1386   | Layout 9  | `b05fb7a4bf08`  |
| 1381   | Layout 9  | `b05fb7a4bf08`  |
| 1379   | Layout 9  | `b05fb7a4bf08`  |
| 1372   | Layout 8  | `b05fb7a4bf08`  |
| 1366   | Layout 8  | `b05fb7a4bf08`  |
| 1364   | Layout 7  | `b05fb7a4bf08`  |
| 1363   | Layout 7  | `b05fb7a4bf08`  |
| 1360   | Layout 7  | `b05fb7a4bf08`  |
| 1358   | Layout 6  | `b05fb7a4bf08`  |
| 1355   | Layout 6  | `b05fb7a4bf08`  |
| 1351   | Layout 5  | `b05fb7a4bf08`  |
| 1348   | Layout 4  | `b05fb7a4bf08`  |
| 1346   | Layout 4  | `b05fb7a4bf08`  |
| 1341   | Layout 4  | `b05fb7a4bf08`  |
| 1340   | Layout 4  | `b05fb7a4bf08`  |
| 1338   | Layout 4  | `b05fb7a4bf08`  |
| 1335   | Layout 4  | `b05fb7a4bf08`  |
| 1333   | Layout 4  | `b05fb7a4bf08`  |
| 1329   | Layout 4  | `b05fb7a4bf08`  |
| 1327   | Layout 4  | `b05fb7a4bf08`  |
| 1324   | Layout 4  | `b05fb7a4bf08`  |
| 1321   | Layout 4  | `b05fb7a4bf08`  |
| 1319   | Layout 4  | `b05fb7a4bf08`  |
| 1318   | Layout 4  | `b05fb7a4bf08`  |
| 1316   | Layout 4  | `b05fb7a4bf08`  |
| 1313   | Layout 3  | `b05fb7a4bf08`  |
| 1311   | Layout 2  | `b05fb7a4bf08`  |
| 1309   | Layout 2  | `b05fb7a4bf08`  |
| 1304   | Layout 2  | `b05fb7a4bf08`  |
| 1292   | Layout 1  | `b05fb7a4bf08`  |
| 1286   | No file   | `b05fb7a4bf08`  |
| 1280   | No file   | `b05fb7a4bf08`  |
| 1276   | No file   | `b05fb7a4bf08`  |
| 1267   | No file   | `b05fb7a4bf08`  |
| 1261   | No file   | `b05fb7a4bf08`  |
| 1256   | No file   | `b05fb7a4bf08`  |
| 1250   | No file   | `b05fb7a4bf08`  |
| 1246   | No file   | `b05fb7a4bf08`  |
| 1239   | No file   | `b05fb7a4bf08`  |
| 1230   | No file   | `b05fb7a4bf08`  |
| 1226   | No file   | `b05fb7a4bf08`  |
| 1220   | No file   | `b05fb7a4bf08`  |
| 1217   | No file   | `b05fb7a4bf08`  |
| 1211   | No file   | `b05fb7a4bf08`  |
| 1210   | No file   | `b05fb7a4bf08`  |
| 1208   | No file   | `b05fb7a4bf08`  |
| 1203   | No file   | `b05fb7a4bf08`  |
| 1197   | No file   | `b05fb7a4bf08`  |
| 1194   | No file   | `b05fb7a4bf08`  |
| 1192   | No file   | `b05fb7a4bf08`  |
| 1187   | No file   | `b05fb7a4bf08`  |
| 1183   | No file   | `b05fb7a4bf08`  |
| 1177   | No file   | `b05fb7a4bf08`  |
| 1173   | No file   | `b05fb7a4bf08`  |
| 1167   | No file   | `b05fb7a4bf08`  |
| 1164   | No file   | `b05fb7a4bf08`  |
| 1156   | No file   | `b05fb7a4bf08`  |
| 1149   | No file   | `b05fb7a4bf08`  |
| 1144   | No file   | `b05fb7a4bf08`  |
| 1137   | No file   | `b05fb7a4bf08`  |
| 1132   | No file   | `b05fb7a4bf08`  |
| 1127   | No file   | `b05fb7a4bf08`  |
| 1122   | No file   | `b05fb7a4bf08`  |
| 1118   | No file   | `b05fb7a4bf08`  |
| 1114   | No file   | `b05fb7a4bf08`  |
| 1109   | No file   | `b05fb7a4bf08`  |
| 1102   | No file   | `b05fb7a4bf08`  |
| 1096   | No file   | `b05fb7a4bf08`  |
| 1088   | No file   | `b05fb7a4bf08`  |
| 1081   | No file   | `b05fb7a4bf08`  |
| 1076   | No file   | `b05fb7a4bf08`  |
| 1069   | No file   | `b05fb7a4bf08`  |
| 1064   | No file   | `b05fb7a4bf08`  |
| 1058   | No file   | `b05fb7a4bf08`  |
| 1051   | No file   | `b05fb7a4bf08`  |
| 1044   | No file   | `b05fb7a4bf08`  |
| 1036   | No file   | `b05fb7a4bf08`  |
| 1026   | No file   | `b05fb7a4bf08`  |
| 1016   | No file   | `b05fb7a4bf08`  |
| 1009   | No file   | `b05fb7a4bf08`  |
| 1005   | No file   | `b05fb7a4bf08`  |
| 1000   | No file   | `b05fb7a4bf08`  |
| 998    | No file   | `b05fb7a4bf08`  |
| 990    | No file   | `b05fb7a4bf08`  |
| 979    | No file   | `b05fb7a4bf08`  |
| 972    | No file   | `b05fb7a4bf08`  |
| 963    | No file   | `b05fb7a4bf08`  |
| 955    | No file   | `b05fb7a4bf08`  |
| 946    | No file   | `b05fb7a4bf08`  |
| 938    | No file   | `b05fb7a4bf08`  |
| 927    | No file   | `b05fb7a4bf08`  |
| 911    | No file   | `b05fb7a4bf08`  |
| 904    | No file   | `b05fb7a4bf08`  |
| 899    | No file   | `b05fb7a4bf08`  |
| 894    | No file   | `b05fb7a4bf08`  |
| 885    | No file   | `b05fb7a4bf08`  |
| 879    | No file   | `b05fb7a4bf08`  |
| 872    | No file   | `b05fb7a4bf08`  |
| 864    | No file   | `b05fb7a4bf08`  |
| 855    | No file   | `b05fb7a4bf08`  |
| 853    | No file   | `b05fb7a4bf08`  |
| 845    | No file   | `b05fb7a4bf08`  |
| 837    | No file   | `b05fb7a4bf08`  |
| 829    | No file   | `b05fb7a4bf08`  |
| 822    | No file   | `b05fb7a4bf08`  |
| 814    | No file   | `b05fb7a4bf08`  |
| 805    | No file   | `b05fb7a4bf08`  |
| 794    | No file   | `b05fb7a4bf08`  |
| 787    | No file   | `b05fb7a4bf08`  |
| 780    | No file   | `b05fb7a4bf08`  |
| 771    | No file   | `b05fb7a4bf08`  |
| 760    | No file   | `b05fb7a4bf08`  |
| 748    | No file   | `b05fb7a4bf08`  |
| 741    | No file   | `b05fb7a4bf08`  |
| 736    | No file   | `b05fb7a4bf08`  |
| 731    | No file   | `b05fb7a4bf08`  |
| 723    | No file   | `b05fb7a4bf08`  |
| 711    | No file   | `b05fb7a4bf08`  |
| 707    | No file   | `b05fb7a4bf08`  |
| 697    | No file   | `b05fb7a4bf08`  |
| 689    | No file   | `b05fb7a4bf08`  |
| 683    | No file   | `b05fb7a4bf08`  |
| 678    | No file   | `b05fb7a4bf08`  |
| 670    | No file   | `b05fb7a4bf08`  |
| 661    | No file   | `b05fb7a4bf08`  |
| 656    | No file   | `b05fb7a4bf08`  |
| 652    | No file   | `b05fb7a4bf08`  |
| 643    | No file   | `b05fb7a4bf08`  |
| 637    | No file   | `b05fb7a4bf08`  |
| 630    | No file   | `b05fb7a4bf08`  |
| 627    | No file   | `b05fb7a4bf08`  |
| 621    | No file   | `b05fb7a4bf08`  |
| 617    | No file   | `b05fb7a4bf08`  |
| 615    | No file   | `b05fb7a4bf08`  |
| 606    | No file   | `b05fb7a4bf08`  |
| 599    | No file   | `b05fb7a4bf08`  |
| 592    | No file   | `b05fb7a4bf08`  |
| 586    | No file   | `b05fb7a4bf08`  |
| 577    | No file   | `b05fb7a4bf08`  |
| 569    | No file   | `b05fb7a4bf08`  |
| 561    | No file   | `b05fb7a4bf08`  |
| 554    | No file   | `b05fb7a4bf08`  |
| 542    | No file   | `b05fb7a4bf08`  |
| 532    | No file   | `b05fb7a4bf08`  |
| 531    | No file   | `b05fb7a4bf08`  |
| 526    | No file   | `b05fb7a4bf08`  |
| 521    | No file   | `b05fb7a4bf08`  |
| 517    | No file   | `b05fb7a4bf08`  |
| 510    | No file   | `b05fb7a4bf08`  |
| 508    | No file   | `b05fb7a4bf08`  |
| 504    | No file   | `b05fb7a4bf08`  |
| 497    | No file   | `b05fb7a4bf08`  |
| 491    | No file   | `b05fb7a4bf08`  |
| 485    | No file   | `b05fb7a4bf08`  |
| 478    | No file   | `b05fb7a4bf08`  |
| 472    | No file   | `b05fb7a4bf08`  |
| 466    | No file   | `b05fb7a4bf08`  |
| 457    | No file   | `b05fb7a4bf08`  |
| 452    | No file   | `b05fb7a4bf08`  |
| 449    | No file   | `b05fb7a4bf08`  |
| 435    | No file   | `b05fb7a4bf08`  |

<!-- versions:end -->

## Companion Files

None. The handler names the class types (LOC type 21) and the clan position
character (LOC type 6) from `languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 23

The values in the notes are those of client 1771. Client 1784 holds `0` where
no second value is given. The file is 240 bytes on client 1771 and 234 with
both lists empty.

### File Layout

| Offset                      | Type                     | Field                               | Notes                                                                                     |
| --------------------------- | ------------------------ | ----------------------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00`                     | char[4]                  | magic                               | ASCII `PABR`                                                                              |
| `+0x04`                     | u32                      | buy_proficiency_item_limit_level    | `BuyProficiencyItemLimitLevel`: `5`                                                       |
| `+0x08`                     | i64                      | random_proficience_experience_min   | `RandomProficienceExperienceMin`: `1`                                                     |
| `+0x10`                     | i64                      | random_proficience_experience_max   | `RandomProficienceExperienceMax`: `20`                                                    |
| `+0x18`                     | u16                      | smuggler_take_in_count              | `SmugglerTakeInCount`: `1`                                                                |
| `+0x1A`                     | u16                      | smuggler_take_out_count             | `SmugglerTakeOutCount`: `1`                                                               |
| `+0x1C`                     | u16                      | smuggler_random_take_count          | `SmugglerRandomTakeCount`: `3`                                                            |
| `+0x1E`                     | i64                      | smuggler_random_reroll_fee          | `SmugglerRandomRerollFee`: `100`                                                          |
| `+0x26`                     | u16                      | reward_silver_per_kill              | `RewardSilverPerKill`: `2`                                                                |
| `+0x28`                     | u32[5]                   | need_enchant_skill_points           | `NeedEnchantSkillPoint`: `10, 15, 20, 25, 30`                                             |
| `+0x3C`                     | u32                      | pc_room_character_add_exp           | `PCRoomCharacterAddEXP`: `200000`                                                         |
| `+0x40`                     | u32                      | pc_room_add_silver                  | `PCRoomAddSilver`: `200000`                                                               |
| `+0x44`                     | u32                      | account_level_exp_param_1           | `AccountLevelExpParam1`: `300`                                                            |
| `+0x48`                     | u32                      | account_level_exp_param_2           | `AccountLevelExpParam2`: `10`                                                             |
| `+0x4C`                     | u16[4]                   | ping_output_values_in_ui            | `PingOutputValueInUI`: `60, 120, 200, 300`                                                |
| `+0x54`                     | i64                      | need_enchant_skill_clear_silver     | `NeedEnchantSkillClearSilver`: `500`                                                      |
| `+0x5C`                     | u32                      | boost_add_character_exp             | `BoostAddCharacterEXP`: `200000`                                                          |
| `+0x60`                     | u32                      | boost_add_silver                    | `BoostAddSilver`: `200000`                                                                |
| `+0x64`                     | u32                      | unknown_64                          | `0`. See Open Questions                                                                   |
| `+0x68`                     | u16                      | spectate_silver_per_kill            | `SpectateSilverPerKill`: `10`                                                             |
| `+0x6A`                     | u16                      | winner_silver_per_spectate          | `WinnerSilverPerSpectate`: `10`                                                           |
| `+0x6C`                     | i64                      | clan_select_pos_cool_time           | `ClanSelectPosCoolTime`: `600`                                                            |
| `+0x74`                     | u16                      | clan_select_pos_character_key       | `ClanSelectPosCharacterKey`: `29389`. A `characterstatic.dbss` key (`29389` Apex Urukios) |
| `+0x76`                     | u32                      | awakening_reduce_skill_point        | `AwakeningReduceSkillPoint`: `0`                                                          |
| `+0x7A`                     | u32                      | rival_alert_distance                | `RivalAlertDistance`: `6400` (`100` on client 1784)                                       |
| `+0x7E`                     | i64                      | combo_count_reset_time              | `ComboCountResetTime`: `3000`                                                             |
| `+0x86`                     | i64                      | new_account_free_hero_use_time      | `NewAccountFreeHeroUseTime`: `604800`. Seconds: the sheet has `168` hours                 |
| `+0x8E`                     | u32                      | team_revive_tomb_basic_time         | `TeamReviveTombBasicTime`: `10`                                                           |
| `+0x92`                     | u32                      | team_revive_tomb_time               | `TeamReviveTombTime`: `30`                                                                |
| `+0x96`                     | f32                      | team_self_revive_tomb_time          | `TeamSelfReviveTombTime`: `2`                                                             |
| `+0x9A`                     | u32                      | team_revive_tomb_death_penalty_time | `TeamReviveTombDeathPanaltyTime`: `3`                                                     |
| `+0x9E`                     | u32                      | hidden_class_count                  | Entries of `hidden_class_types`                                                           |
| `+0xA2`                     | u8[hidden_class_count]   | hidden_class_types                  | `HiddenClassType`: `67`. Class types, LOC type 21                                         |
| `hidden_class_types+0x00`   | f32[4]                   | classify_color_party                | `ClassifyColorParty`: `0.1, 0.8, 0.3, 1`. The sheet has the first three numbers           |
| `hidden_class_types+0x10`   | f32[4]                   | classify_color_enemy                | `ClassifyColorEnemy`: `1, 0.2, 0, 1`. The sheet has the first three numbers               |
| `hidden_class_types+0x20`   | u16                      | tournament_limit_game_count         | `TournamentLimitGameCount`: `15`                                                          |
| `hidden_class_types+0x22`   | u32                      | max_acc_level_limit                 | `MaxAccLevelLimit`: `1000`                                                                |
| `hidden_class_types+0x26`   | u32                      | force_auto_bot_match_count          | `ForceAutoBotMatchCount`: `3`                                                             |
| `hidden_class_types+0x2A`   | u16                      | beginner_game_count                 | `BeginnerGameCount`: `5`                                                                  |
| `hidden_class_types+0x2C`   | u32                      | beginner_class_count                | Entries of `beginner_class_types`                                                         |
| `hidden_class_types+0x30`   | u8[beginner_class_count] | beginner_class_types                | `BeginnerClassType`: `52, 53, 60, 63, 87`. Class types, LOC type 21                       |
| `beginner_class_types+0x00` | f32                      | interpolation_start                 | `InterpolationStart`: `200`                                                               |
| `beginner_class_types+0x04` | f32                      | interpolation_rate                  | `InterpolationRate`: `500000`                                                             |
| `beginner_class_types+0x08` | f32                      | interpolation_max                   | `InterpolationMax`: `1`                                                                   |
| `beginner_class_types+0x0C` | String Table             | string_table                        | See String Table                                                                          |
| `string_table+0x00`         | u32                      | table_start                         | Offset of the string table, where the values end                                          |
| `string_table+0x04`         | u32                      | zero                                | Always `0`                                                                                |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                  |
| ------- | ------------------ | ------------ | -------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, `0` on every client |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                |

## Layout 22

No interpolation values: the string table follows `beginner_class_types`.

### File Layout

| Offset                      | Type                     | Field                               | Notes                                                              |
| --------------------------- | ------------------------ | ----------------------------------- | ------------------------------------------------------------------ |
| `+0x00`                     | char[4]                  | magic                               | ASCII `PABR`                                                       |
| `+0x04`                     | u32                      | buy_proficiency_item_limit_level    |                                                                    |
| `+0x08`                     | i64                      | random_proficience_experience_min   |                                                                    |
| `+0x10`                     | i64                      | random_proficience_experience_max   |                                                                    |
| `+0x18`                     | u16                      | smuggler_take_in_count              |                                                                    |
| `+0x1A`                     | u16                      | smuggler_take_out_count             |                                                                    |
| `+0x1C`                     | u16                      | smuggler_random_take_count          |                                                                    |
| `+0x1E`                     | i64                      | smuggler_random_reroll_fee          |                                                                    |
| `+0x26`                     | u16                      | reward_silver_per_kill              |                                                                    |
| `+0x28`                     | u32[5]                   | need_enchant_skill_points           |                                                                    |
| `+0x3C`                     | u32                      | pc_room_character_add_exp           |                                                                    |
| `+0x40`                     | u32                      | pc_room_add_silver                  |                                                                    |
| `+0x44`                     | u32                      | account_level_exp_param_1           |                                                                    |
| `+0x48`                     | u32                      | account_level_exp_param_2           |                                                                    |
| `+0x4C`                     | u16[4]                   | ping_output_values_in_ui            |                                                                    |
| `+0x54`                     | i64                      | need_enchant_skill_clear_silver     |                                                                    |
| `+0x5C`                     | u32                      | boost_add_character_exp             |                                                                    |
| `+0x60`                     | u32                      | boost_add_silver                    |                                                                    |
| `+0x64`                     | u32                      | unknown_64                          |                                                                    |
| `+0x68`                     | u16                      | spectate_silver_per_kill            |                                                                    |
| `+0x6A`                     | u16                      | winner_silver_per_spectate          |                                                                    |
| `+0x6C`                     | i64                      | clan_select_pos_cool_time           |                                                                    |
| `+0x74`                     | u16                      | clan_select_pos_character_key       |                                                                    |
| `+0x76`                     | u32                      | awakening_reduce_skill_point        |                                                                    |
| `+0x7A`                     | u32                      | rival_alert_distance                |                                                                    |
| `+0x7E`                     | i64                      | combo_count_reset_time              |                                                                    |
| `+0x86`                     | i64                      | new_account_free_hero_use_time      |                                                                    |
| `+0x8E`                     | u32                      | team_revive_tomb_basic_time         |                                                                    |
| `+0x92`                     | u32                      | team_revive_tomb_time               |                                                                    |
| `+0x96`                     | f32                      | team_self_revive_tomb_time          | `2`: an f32 on clients 1628 to 1649, a u32 on clients 1594 to 1622 |
| `+0x9A`                     | u32                      | team_revive_tomb_death_penalty_time |                                                                    |
| `+0x9E`                     | u32                      | hidden_class_count                  | Entries of `hidden_class_types`                                    |
| `+0xA2`                     | u8[hidden_class_count]   | hidden_class_types                  |                                                                    |
| `hidden_class_types+0x00`   | f32[4]                   | classify_color_party                |                                                                    |
| `hidden_class_types+0x10`   | f32[4]                   | classify_color_enemy                |                                                                    |
| `hidden_class_types+0x20`   | u16                      | tournament_limit_game_count         |                                                                    |
| `hidden_class_types+0x22`   | u32                      | max_acc_level_limit                 |                                                                    |
| `hidden_class_types+0x26`   | u32                      | force_auto_bot_match_count          |                                                                    |
| `hidden_class_types+0x2A`   | u16                      | beginner_game_count                 |                                                                    |
| `hidden_class_types+0x2C`   | u32                      | beginner_class_count                | Entries of `beginner_class_types`                                  |
| `hidden_class_types+0x30`   | u8[beginner_class_count] | beginner_class_types                |                                                                    |
| `beginner_class_types+0x00` | String Table             | string_table                        | See String Table                                                   |
| `string_table+0x00`         | u32                      | table_start                         | Offset of the string table, where the values end                   |
| `string_table+0x04`         | u32                      | zero                                | Always `0`                                                         |

## Layout 21

No `max_acc_level_limit`.

### File Layout

| Offset                      | Type                     | Field                               | Notes                                            |
| --------------------------- | ------------------------ | ----------------------------------- | ------------------------------------------------ |
| `+0x00`                     | char[4]                  | magic                               | ASCII `PABR`                                     |
| `+0x04`                     | u32                      | buy_proficiency_item_limit_level    |                                                  |
| `+0x08`                     | i64                      | random_proficience_experience_min   |                                                  |
| `+0x10`                     | i64                      | random_proficience_experience_max   |                                                  |
| `+0x18`                     | u16                      | smuggler_take_in_count              |                                                  |
| `+0x1A`                     | u16                      | smuggler_take_out_count             |                                                  |
| `+0x1C`                     | u16                      | smuggler_random_take_count          |                                                  |
| `+0x1E`                     | i64                      | smuggler_random_reroll_fee          |                                                  |
| `+0x26`                     | u16                      | reward_silver_per_kill              |                                                  |
| `+0x28`                     | u32[5]                   | need_enchant_skill_points           |                                                  |
| `+0x3C`                     | u32                      | pc_room_character_add_exp           |                                                  |
| `+0x40`                     | u32                      | pc_room_add_silver                  |                                                  |
| `+0x44`                     | u32                      | account_level_exp_param_1           |                                                  |
| `+0x48`                     | u32                      | account_level_exp_param_2           |                                                  |
| `+0x4C`                     | u16[4]                   | ping_output_values_in_ui            |                                                  |
| `+0x54`                     | i64                      | need_enchant_skill_clear_silver     |                                                  |
| `+0x5C`                     | u32                      | boost_add_character_exp             |                                                  |
| `+0x60`                     | u32                      | boost_add_silver                    |                                                  |
| `+0x64`                     | u32                      | unknown_64                          |                                                  |
| `+0x68`                     | u16                      | spectate_silver_per_kill            |                                                  |
| `+0x6A`                     | u16                      | winner_silver_per_spectate          |                                                  |
| `+0x6C`                     | i64                      | clan_select_pos_cool_time           |                                                  |
| `+0x74`                     | u16                      | clan_select_pos_character_key       |                                                  |
| `+0x76`                     | u32                      | awakening_reduce_skill_point        |                                                  |
| `+0x7A`                     | u32                      | rival_alert_distance                |                                                  |
| `+0x7E`                     | i64                      | combo_count_reset_time              |                                                  |
| `+0x86`                     | i64                      | new_account_free_hero_use_time      |                                                  |
| `+0x8E`                     | u32                      | team_revive_tomb_basic_time         |                                                  |
| `+0x92`                     | u32                      | team_revive_tomb_time               |                                                  |
| `+0x96`                     | u32                      | team_self_revive_tomb_time          | A u32 `2` on every client of this layout         |
| `+0x9A`                     | u32                      | team_revive_tomb_death_penalty_time |                                                  |
| `+0x9E`                     | u32                      | hidden_class_count                  | Entries of `hidden_class_types`                  |
| `+0xA2`                     | u8[hidden_class_count]   | hidden_class_types                  |                                                  |
| `hidden_class_types+0x00`   | f32[4]                   | classify_color_party                |                                                  |
| `hidden_class_types+0x10`   | f32[4]                   | classify_color_enemy                |                                                  |
| `hidden_class_types+0x20`   | u16                      | tournament_limit_game_count         |                                                  |
| `hidden_class_types+0x22`   | u32                      | force_auto_bot_match_count          |                                                  |
| `hidden_class_types+0x26`   | u16                      | beginner_game_count                 |                                                  |
| `hidden_class_types+0x28`   | u32                      | beginner_class_count                | Entries of `beginner_class_types`                |
| `hidden_class_types+0x2C`   | u8[beginner_class_count] | beginner_class_types                |                                                  |
| `beginner_class_types+0x00` | String Table             | string_table                        | See String Table                                 |
| `string_table+0x00`         | u32                      | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04`         | u32                      | zero                                | Always `0`                                       |

## Layout 20

`force_auto_bot_match_count` is a u16.

### File Layout

| Offset                      | Type                     | Field                               | Notes                                            |
| --------------------------- | ------------------------ | ----------------------------------- | ------------------------------------------------ |
| `+0x00`                     | char[4]                  | magic                               | ASCII `PABR`                                     |
| `+0x04`                     | u32                      | buy_proficiency_item_limit_level    |                                                  |
| `+0x08`                     | i64                      | random_proficience_experience_min   |                                                  |
| `+0x10`                     | i64                      | random_proficience_experience_max   |                                                  |
| `+0x18`                     | u16                      | smuggler_take_in_count              |                                                  |
| `+0x1A`                     | u16                      | smuggler_take_out_count             |                                                  |
| `+0x1C`                     | u16                      | smuggler_random_take_count          |                                                  |
| `+0x1E`                     | i64                      | smuggler_random_reroll_fee          |                                                  |
| `+0x26`                     | u16                      | reward_silver_per_kill              |                                                  |
| `+0x28`                     | u32[5]                   | need_enchant_skill_points           |                                                  |
| `+0x3C`                     | u32                      | pc_room_character_add_exp           |                                                  |
| `+0x40`                     | u32                      | pc_room_add_silver                  |                                                  |
| `+0x44`                     | u32                      | account_level_exp_param_1           |                                                  |
| `+0x48`                     | u32                      | account_level_exp_param_2           |                                                  |
| `+0x4C`                     | u16[4]                   | ping_output_values_in_ui            |                                                  |
| `+0x54`                     | i64                      | need_enchant_skill_clear_silver     |                                                  |
| `+0x5C`                     | u32                      | boost_add_character_exp             |                                                  |
| `+0x60`                     | u32                      | boost_add_silver                    |                                                  |
| `+0x64`                     | u32                      | unknown_64                          |                                                  |
| `+0x68`                     | u16                      | spectate_silver_per_kill            |                                                  |
| `+0x6A`                     | u16                      | winner_silver_per_spectate          |                                                  |
| `+0x6C`                     | i64                      | clan_select_pos_cool_time           |                                                  |
| `+0x74`                     | u16                      | clan_select_pos_character_key       |                                                  |
| `+0x76`                     | u32                      | awakening_reduce_skill_point        |                                                  |
| `+0x7A`                     | u32                      | rival_alert_distance                |                                                  |
| `+0x7E`                     | i64                      | combo_count_reset_time              |                                                  |
| `+0x86`                     | i64                      | new_account_free_hero_use_time      |                                                  |
| `+0x8E`                     | u32                      | team_revive_tomb_basic_time         |                                                  |
| `+0x92`                     | u32                      | team_revive_tomb_time               |                                                  |
| `+0x96`                     | u32                      | team_self_revive_tomb_time          | A u32 `2` on every client of this layout         |
| `+0x9A`                     | u32                      | team_revive_tomb_death_penalty_time |                                                  |
| `+0x9E`                     | u32                      | hidden_class_count                  | Entries of `hidden_class_types`                  |
| `+0xA2`                     | u8[hidden_class_count]   | hidden_class_types                  |                                                  |
| `hidden_class_types+0x00`   | f32[4]                   | classify_color_party                |                                                  |
| `hidden_class_types+0x10`   | f32[4]                   | classify_color_enemy                |                                                  |
| `hidden_class_types+0x20`   | u16                      | tournament_limit_game_count         |                                                  |
| `hidden_class_types+0x22`   | u16                      | force_auto_bot_match_count          |                                                  |
| `hidden_class_types+0x24`   | u16                      | beginner_game_count                 |                                                  |
| `hidden_class_types+0x26`   | u32                      | beginner_class_count                | Entries of `beginner_class_types`                |
| `hidden_class_types+0x2A`   | u8[beginner_class_count] | beginner_class_types                |                                                  |
| `beginner_class_types+0x00` | String Table             | string_table                        | See String Table                                 |
| `string_table+0x00`         | u32                      | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04`         | u32                      | zero                                | Always `0`                                       |

## Layout 19

The values end at `force_auto_bot_match_count`. It is a u16.

### File Layout

| Offset                    | Type                   | Field                               | Notes                                            |
| ------------------------- | ---------------------- | ----------------------------------- | ------------------------------------------------ |
| `+0x00`                   | char[4]                | magic                               | ASCII `PABR`                                     |
| `+0x04`                   | u32                    | buy_proficiency_item_limit_level    |                                                  |
| `+0x08`                   | i64                    | random_proficience_experience_min   |                                                  |
| `+0x10`                   | i64                    | random_proficience_experience_max   |                                                  |
| `+0x18`                   | u16                    | smuggler_take_in_count              |                                                  |
| `+0x1A`                   | u16                    | smuggler_take_out_count             |                                                  |
| `+0x1C`                   | u16                    | smuggler_random_take_count          |                                                  |
| `+0x1E`                   | i64                    | smuggler_random_reroll_fee          |                                                  |
| `+0x26`                   | u16                    | reward_silver_per_kill              |                                                  |
| `+0x28`                   | u32[5]                 | need_enchant_skill_points           |                                                  |
| `+0x3C`                   | u32                    | pc_room_character_add_exp           |                                                  |
| `+0x40`                   | u32                    | pc_room_add_silver                  |                                                  |
| `+0x44`                   | u32                    | account_level_exp_param_1           |                                                  |
| `+0x48`                   | u32                    | account_level_exp_param_2           |                                                  |
| `+0x4C`                   | u16[4]                 | ping_output_values_in_ui            |                                                  |
| `+0x54`                   | i64                    | need_enchant_skill_clear_silver     |                                                  |
| `+0x5C`                   | u32                    | boost_add_character_exp             |                                                  |
| `+0x60`                   | u32                    | boost_add_silver                    |                                                  |
| `+0x64`                   | u32                    | unknown_64                          |                                                  |
| `+0x68`                   | u16                    | spectate_silver_per_kill            |                                                  |
| `+0x6A`                   | u16                    | winner_silver_per_spectate          |                                                  |
| `+0x6C`                   | i64                    | clan_select_pos_cool_time           |                                                  |
| `+0x74`                   | u16                    | clan_select_pos_character_key       |                                                  |
| `+0x76`                   | u32                    | awakening_reduce_skill_point        |                                                  |
| `+0x7A`                   | u32                    | rival_alert_distance                |                                                  |
| `+0x7E`                   | i64                    | combo_count_reset_time              |                                                  |
| `+0x86`                   | i64                    | new_account_free_hero_use_time      |                                                  |
| `+0x8E`                   | u32                    | team_revive_tomb_basic_time         |                                                  |
| `+0x92`                   | u32                    | team_revive_tomb_time               |                                                  |
| `+0x96`                   | u32                    | team_self_revive_tomb_time          | A u32 `2` on every client of this layout         |
| `+0x9A`                   | u32                    | team_revive_tomb_death_penalty_time |                                                  |
| `+0x9E`                   | u32                    | hidden_class_count                  | Entries of `hidden_class_types`                  |
| `+0xA2`                   | u8[hidden_class_count] | hidden_class_types                  |                                                  |
| `hidden_class_types+0x00` | f32[4]                 | classify_color_party                |                                                  |
| `hidden_class_types+0x10` | f32[4]                 | classify_color_enemy                |                                                  |
| `hidden_class_types+0x20` | u16                    | tournament_limit_game_count         |                                                  |
| `hidden_class_types+0x22` | u16                    | force_auto_bot_match_count          |                                                  |
| `hidden_class_types+0x24` | String Table           | string_table                        | See String Table                                 |
| `string_table+0x00`       | u32                    | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04`       | u32                    | zero                                | Always `0`                                       |

## Layout 18

The values end at `tournament_limit_game_count`.

### File Layout

| Offset                    | Type                   | Field                               | Notes                                            |
| ------------------------- | ---------------------- | ----------------------------------- | ------------------------------------------------ |
| `+0x00`                   | char[4]                | magic                               | ASCII `PABR`                                     |
| `+0x04`                   | u32                    | buy_proficiency_item_limit_level    |                                                  |
| `+0x08`                   | i64                    | random_proficience_experience_min   |                                                  |
| `+0x10`                   | i64                    | random_proficience_experience_max   |                                                  |
| `+0x18`                   | u16                    | smuggler_take_in_count              |                                                  |
| `+0x1A`                   | u16                    | smuggler_take_out_count             |                                                  |
| `+0x1C`                   | u16                    | smuggler_random_take_count          |                                                  |
| `+0x1E`                   | i64                    | smuggler_random_reroll_fee          |                                                  |
| `+0x26`                   | u16                    | reward_silver_per_kill              |                                                  |
| `+0x28`                   | u32[5]                 | need_enchant_skill_points           |                                                  |
| `+0x3C`                   | u32                    | pc_room_character_add_exp           |                                                  |
| `+0x40`                   | u32                    | pc_room_add_silver                  |                                                  |
| `+0x44`                   | u32                    | account_level_exp_param_1           |                                                  |
| `+0x48`                   | u32                    | account_level_exp_param_2           |                                                  |
| `+0x4C`                   | u16[4]                 | ping_output_values_in_ui            |                                                  |
| `+0x54`                   | i64                    | need_enchant_skill_clear_silver     |                                                  |
| `+0x5C`                   | u32                    | boost_add_character_exp             |                                                  |
| `+0x60`                   | u32                    | boost_add_silver                    |                                                  |
| `+0x64`                   | u32                    | unknown_64                          |                                                  |
| `+0x68`                   | u16                    | spectate_silver_per_kill            |                                                  |
| `+0x6A`                   | u16                    | winner_silver_per_spectate          |                                                  |
| `+0x6C`                   | i64                    | clan_select_pos_cool_time           |                                                  |
| `+0x74`                   | u16                    | clan_select_pos_character_key       |                                                  |
| `+0x76`                   | u32                    | awakening_reduce_skill_point        |                                                  |
| `+0x7A`                   | u32                    | rival_alert_distance                |                                                  |
| `+0x7E`                   | i64                    | combo_count_reset_time              |                                                  |
| `+0x86`                   | i64                    | new_account_free_hero_use_time      |                                                  |
| `+0x8E`                   | u32                    | team_revive_tomb_basic_time         |                                                  |
| `+0x92`                   | u32                    | team_revive_tomb_time               |                                                  |
| `+0x96`                   | u32                    | team_self_revive_tomb_time          | A u32 `2` on every client of this layout         |
| `+0x9A`                   | u32                    | team_revive_tomb_death_penalty_time |                                                  |
| `+0x9E`                   | u32                    | hidden_class_count                  | Entries of `hidden_class_types`                  |
| `+0xA2`                   | u8[hidden_class_count] | hidden_class_types                  |                                                  |
| `hidden_class_types+0x00` | f32[4]                 | classify_color_party                |                                                  |
| `hidden_class_types+0x10` | f32[4]                 | classify_color_enemy                |                                                  |
| `hidden_class_types+0x20` | u16                    | tournament_limit_game_count         |                                                  |
| `hidden_class_types+0x22` | String Table           | string_table                        | See String Table                                 |
| `string_table+0x00`       | u32                    | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04`       | u32                    | zero                                | Always `0`                                       |

## Layout 17

The values end at `classify_color_enemy`.

### File Layout

| Offset                    | Type                   | Field                               | Notes                                            |
| ------------------------- | ---------------------- | ----------------------------------- | ------------------------------------------------ |
| `+0x00`                   | char[4]                | magic                               | ASCII `PABR`                                     |
| `+0x04`                   | u32                    | buy_proficiency_item_limit_level    |                                                  |
| `+0x08`                   | i64                    | random_proficience_experience_min   |                                                  |
| `+0x10`                   | i64                    | random_proficience_experience_max   |                                                  |
| `+0x18`                   | u16                    | smuggler_take_in_count              |                                                  |
| `+0x1A`                   | u16                    | smuggler_take_out_count             |                                                  |
| `+0x1C`                   | u16                    | smuggler_random_take_count          |                                                  |
| `+0x1E`                   | i64                    | smuggler_random_reroll_fee          |                                                  |
| `+0x26`                   | u16                    | reward_silver_per_kill              |                                                  |
| `+0x28`                   | u32[5]                 | need_enchant_skill_points           |                                                  |
| `+0x3C`                   | u32                    | pc_room_character_add_exp           |                                                  |
| `+0x40`                   | u32                    | pc_room_add_silver                  |                                                  |
| `+0x44`                   | u32                    | account_level_exp_param_1           |                                                  |
| `+0x48`                   | u32                    | account_level_exp_param_2           |                                                  |
| `+0x4C`                   | u16[4]                 | ping_output_values_in_ui            |                                                  |
| `+0x54`                   | i64                    | need_enchant_skill_clear_silver     |                                                  |
| `+0x5C`                   | u32                    | boost_add_character_exp             |                                                  |
| `+0x60`                   | u32                    | boost_add_silver                    |                                                  |
| `+0x64`                   | u32                    | unknown_64                          |                                                  |
| `+0x68`                   | u16                    | spectate_silver_per_kill            |                                                  |
| `+0x6A`                   | u16                    | winner_silver_per_spectate          |                                                  |
| `+0x6C`                   | i64                    | clan_select_pos_cool_time           |                                                  |
| `+0x74`                   | u16                    | clan_select_pos_character_key       |                                                  |
| `+0x76`                   | u32                    | awakening_reduce_skill_point        |                                                  |
| `+0x7A`                   | u32                    | rival_alert_distance                |                                                  |
| `+0x7E`                   | i64                    | combo_count_reset_time              |                                                  |
| `+0x86`                   | i64                    | new_account_free_hero_use_time      |                                                  |
| `+0x8E`                   | u32                    | team_revive_tomb_basic_time         |                                                  |
| `+0x92`                   | u32                    | team_revive_tomb_time               |                                                  |
| `+0x96`                   | u32                    | team_self_revive_tomb_time          | A u32 `2` on every client of this layout         |
| `+0x9A`                   | u32                    | team_revive_tomb_death_penalty_time |                                                  |
| `+0x9E`                   | u32                    | hidden_class_count                  | Entries of `hidden_class_types`                  |
| `+0xA2`                   | u8[hidden_class_count] | hidden_class_types                  |                                                  |
| `hidden_class_types+0x00` | f32[4]                 | classify_color_party                |                                                  |
| `hidden_class_types+0x10` | f32[4]                 | classify_color_enemy                |                                                  |
| `hidden_class_types+0x20` | String Table           | string_table                        | See String Table                                 |
| `string_table+0x00`       | u32                    | table_start                         | Offset of the string table, where the values end |
| `string_table+0x04`       | u32                    | zero                                | Always `0`                                       |

## Layout 16

No `team_revive_tomb_death_penalty_time`.

### File Layout

| Offset                    | Type                   | Field                             | Notes                                            |
| ------------------------- | ---------------------- | --------------------------------- | ------------------------------------------------ |
| `+0x00`                   | char[4]                | magic                             | ASCII `PABR`                                     |
| `+0x04`                   | u32                    | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`                   | i64                    | random_proficience_experience_min |                                                  |
| `+0x10`                   | i64                    | random_proficience_experience_max |                                                  |
| `+0x18`                   | u16                    | smuggler_take_in_count            |                                                  |
| `+0x1A`                   | u16                    | smuggler_take_out_count           |                                                  |
| `+0x1C`                   | u16                    | smuggler_random_take_count        |                                                  |
| `+0x1E`                   | i64                    | smuggler_random_reroll_fee        |                                                  |
| `+0x26`                   | u16                    | reward_silver_per_kill            |                                                  |
| `+0x28`                   | u32[5]                 | need_enchant_skill_points         |                                                  |
| `+0x3C`                   | u32                    | pc_room_character_add_exp         |                                                  |
| `+0x40`                   | u32                    | pc_room_add_silver                |                                                  |
| `+0x44`                   | u32                    | account_level_exp_param_1         |                                                  |
| `+0x48`                   | u32                    | account_level_exp_param_2         |                                                  |
| `+0x4C`                   | u16[4]                 | ping_output_values_in_ui          |                                                  |
| `+0x54`                   | i64                    | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`                   | u32                    | boost_add_character_exp           |                                                  |
| `+0x60`                   | u32                    | boost_add_silver                  |                                                  |
| `+0x64`                   | u32                    | unknown_64                        |                                                  |
| `+0x68`                   | u16                    | spectate_silver_per_kill          |                                                  |
| `+0x6A`                   | u16                    | winner_silver_per_spectate        |                                                  |
| `+0x6C`                   | i64                    | clan_select_pos_cool_time         |                                                  |
| `+0x74`                   | u16                    | clan_select_pos_character_key     |                                                  |
| `+0x76`                   | u32                    | awakening_reduce_skill_point      |                                                  |
| `+0x7A`                   | u32                    | rival_alert_distance              |                                                  |
| `+0x7E`                   | i64                    | combo_count_reset_time            |                                                  |
| `+0x86`                   | i64                    | new_account_free_hero_use_time    |                                                  |
| `+0x8E`                   | u32                    | team_revive_tomb_basic_time       |                                                  |
| `+0x92`                   | u32                    | team_revive_tomb_time             |                                                  |
| `+0x96`                   | u32                    | team_self_revive_tomb_time        | A u32 `2` on every client of this layout         |
| `+0x9A`                   | u32                    | hidden_class_count                | Entries of `hidden_class_types`                  |
| `+0x9E`                   | u8[hidden_class_count] | hidden_class_types                |                                                  |
| `hidden_class_types+0x00` | f32[4]                 | classify_color_party              |                                                  |
| `hidden_class_types+0x10` | f32[4]                 | classify_color_enemy              |                                                  |
| `hidden_class_types+0x20` | String Table           | string_table                      | See String Table                                 |
| `string_table+0x00`       | u32                    | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04`       | u32                    | zero                              | Always `0`                                       |

## Layout 15

One team revive time, and the values end at `hidden_class_types`.

### File Layout

| Offset                    | Type                   | Field                             | Notes                                            |
| ------------------------- | ---------------------- | --------------------------------- | ------------------------------------------------ |
| `+0x00`                   | char[4]                | magic                             | ASCII `PABR`                                     |
| `+0x04`                   | u32                    | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`                   | i64                    | random_proficience_experience_min |                                                  |
| `+0x10`                   | i64                    | random_proficience_experience_max |                                                  |
| `+0x18`                   | u16                    | smuggler_take_in_count            |                                                  |
| `+0x1A`                   | u16                    | smuggler_take_out_count           |                                                  |
| `+0x1C`                   | u16                    | smuggler_random_take_count        |                                                  |
| `+0x1E`                   | i64                    | smuggler_random_reroll_fee        |                                                  |
| `+0x26`                   | u16                    | reward_silver_per_kill            |                                                  |
| `+0x28`                   | u32[5]                 | need_enchant_skill_points         |                                                  |
| `+0x3C`                   | u32                    | pc_room_character_add_exp         |                                                  |
| `+0x40`                   | u32                    | pc_room_add_silver                |                                                  |
| `+0x44`                   | u32                    | account_level_exp_param_1         |                                                  |
| `+0x48`                   | u32                    | account_level_exp_param_2         |                                                  |
| `+0x4C`                   | u16[4]                 | ping_output_values_in_ui          |                                                  |
| `+0x54`                   | i64                    | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`                   | u32                    | boost_add_character_exp           |                                                  |
| `+0x60`                   | u32                    | boost_add_silver                  |                                                  |
| `+0x64`                   | u32                    | unknown_64                        |                                                  |
| `+0x68`                   | u16                    | spectate_silver_per_kill          |                                                  |
| `+0x6A`                   | u16                    | winner_silver_per_spectate        |                                                  |
| `+0x6C`                   | i64                    | clan_select_pos_cool_time         |                                                  |
| `+0x74`                   | u16                    | clan_select_pos_character_key     |                                                  |
| `+0x76`                   | u32                    | awakening_reduce_skill_point      |                                                  |
| `+0x7A`                   | u32                    | rival_alert_distance              |                                                  |
| `+0x7E`                   | i64                    | combo_count_reset_time            |                                                  |
| `+0x86`                   | i64                    | new_account_free_hero_use_time    |                                                  |
| `+0x8E`                   | u32                    | team_revive_tomb_time             | `30`, the value the field has on client 1771     |
| `+0x92`                   | u32                    | hidden_class_count                | Entries of `hidden_class_types`                  |
| `+0x96`                   | u8[hidden_class_count] | hidden_class_types                |                                                  |
| `hidden_class_types+0x00` | String Table           | string_table                      | See String Table                                 |
| `string_table+0x00`       | u32                    | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04`       | u32                    | zero                              | Always `0`                                       |

## Layout 14

No class list: the values end at `team_revive_tomb_time`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | u16          | spectate_silver_per_kill          |                                                  |
| `+0x6A`             | u16          | winner_silver_per_spectate        |                                                  |
| `+0x6C`             | i64          | clan_select_pos_cool_time         |                                                  |
| `+0x74`             | u16          | clan_select_pos_character_key     |                                                  |
| `+0x76`             | u32          | awakening_reduce_skill_point      |                                                  |
| `+0x7A`             | u32          | rival_alert_distance              |                                                  |
| `+0x7E`             | i64          | combo_count_reset_time            |                                                  |
| `+0x86`             | i64          | new_account_free_hero_use_time    |                                                  |
| `+0x8E`             | u32          | team_revive_tomb_time             | `30`, the value the field has on client 1771     |
| `+0x92`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 13

The values end at `new_account_free_hero_use_time`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | u16          | spectate_silver_per_kill          |                                                  |
| `+0x6A`             | u16          | winner_silver_per_spectate        |                                                  |
| `+0x6C`             | i64          | clan_select_pos_cool_time         |                                                  |
| `+0x74`             | u16          | clan_select_pos_character_key     |                                                  |
| `+0x76`             | u32          | awakening_reduce_skill_point      |                                                  |
| `+0x7A`             | u32          | rival_alert_distance              |                                                  |
| `+0x7E`             | i64          | combo_count_reset_time            |                                                  |
| `+0x86`             | i64          | new_account_free_hero_use_time    |                                                  |
| `+0x8E`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 12

The values end at `combo_count_reset_time`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | u16          | spectate_silver_per_kill          |                                                  |
| `+0x6A`             | u16          | winner_silver_per_spectate        |                                                  |
| `+0x6C`             | i64          | clan_select_pos_cool_time         |                                                  |
| `+0x74`             | u16          | clan_select_pos_character_key     |                                                  |
| `+0x76`             | u32          | awakening_reduce_skill_point      |                                                  |
| `+0x7A`             | u32          | rival_alert_distance              |                                                  |
| `+0x7E`             | i64          | combo_count_reset_time            |                                                  |
| `+0x86`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 11

The values end at `rival_alert_distance`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | u16          | spectate_silver_per_kill          |                                                  |
| `+0x6A`             | u16          | winner_silver_per_spectate        |                                                  |
| `+0x6C`             | i64          | clan_select_pos_cool_time         |                                                  |
| `+0x74`             | u16          | clan_select_pos_character_key     |                                                  |
| `+0x76`             | u32          | awakening_reduce_skill_point      |                                                  |
| `+0x7A`             | u32          | rival_alert_distance              |                                                  |
| `+0x7E`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 10

The values end at `awakening_reduce_skill_point`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | u16          | spectate_silver_per_kill          |                                                  |
| `+0x6A`             | u16          | winner_silver_per_spectate        |                                                  |
| `+0x6C`             | i64          | clan_select_pos_cool_time         |                                                  |
| `+0x74`             | u16          | clan_select_pos_character_key     |                                                  |
| `+0x76`             | u32          | awakening_reduce_skill_point      |                                                  |
| `+0x7A`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 9

The values end at `winner_silver_per_spectate`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | u16          | spectate_silver_per_kill          |                                                  |
| `+0x6A`             | u16          | winner_silver_per_spectate        |                                                  |
| `+0x6C`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 8

The values end at `unknown_64`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | u32          | unknown_64                        |                                                  |
| `+0x68`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 7

The values end at `boost_add_silver`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | u32          | boost_add_character_exp           |                                                  |
| `+0x60`             | u32          | boost_add_silver                  |                                                  |
| `+0x64`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 6

The values end at `need_enchant_skill_clear_silver`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u32[5]       | need_enchant_skill_points         |                                                  |
| `+0x3C`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x40`             | u32          | pc_room_add_silver                |                                                  |
| `+0x44`             | u32          | account_level_exp_param_1         |                                                  |
| `+0x48`             | u32          | account_level_exp_param_2         |                                                  |
| `+0x4C`             | u16[4]       | ping_output_values_in_ui          |                                                  |
| `+0x54`             | i64          | need_enchant_skill_clear_silver   |                                                  |
| `+0x5C`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 5

`need_enchant_skill_points` is five u16, and the values end at `pc_room_add_silver`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u16[5]       | need_enchant_skill_points         |                                                  |
| `+0x32`             | u32          | pc_room_character_add_exp         |                                                  |
| `+0x36`             | u32          | pc_room_add_silver                |                                                  |
| `+0x3A`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 4

The values end at `need_enchant_skill_points`. It is five u16.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | u16          | reward_silver_per_kill            |                                                  |
| `+0x28`             | u16[5]       | need_enchant_skill_points         |                                                  |
| `+0x32`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 3

The values end at `smuggler_random_reroll_fee`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | u16          | smuggler_random_take_count        |                                                  |
| `+0x1E`             | i64          | smuggler_random_reroll_fee        |                                                  |
| `+0x26`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 2

The values end at `smuggler_take_out_count`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | u16          | smuggler_take_in_count            |                                                  |
| `+0x1A`             | u16          | smuggler_take_out_count           |                                                  |
| `+0x1C`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Layout 1

The values end at `random_proficience_experience_max`.

### File Layout

| Offset              | Type         | Field                             | Notes                                            |
| ------------------- | ------------ | --------------------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                             | ASCII `PABR`                                     |
| `+0x04`             | u32          | buy_proficiency_item_limit_level  |                                                  |
| `+0x08`             | i64          | random_proficience_experience_min |                                                  |
| `+0x10`             | i64          | random_proficience_experience_max |                                                  |
| `+0x18`             | String Table | string_table                      | See String Table                                 |
| `string_table+0x00` | u32          | table_start                       | Offset of the string table, where the values end |
| `string_table+0x04` | u32          | zero                              | Always `0`                                       |

## Field Names

The names are the columns of the `SA_ETC_Option_Table` sheet of the version
1784 server datasheets. Checked in the game code of client 1784: the sheet
loader stores each column where the file reader stores the field. The client
1784 file has no values to compare, but on client 1771 every named field
equals its column, `new_account_free_hero_use_time` as seconds of the
sheet's hours. `ping_output_values_in_ui` and the two
`account_level_exp_param` fields are named by these values alone: `60, 120,
200, 300` and `300`, `10` are `PingOutputValueInUI`, `AccountLevelExpParam1`
and `AccountLevelExpParam2`.

`pc_room_character_add_exp` and `pc_room_add_silver` hold the same number on
every client, as do `boost_add_character_exp` and `boost_add_silver`. Their
order comes from the game code.

The sheet spells one column `TeamReviveTombDeathPanaltyTime`. The file does
not store its other columns, such as `BotGameRewardSilver` and
`SpectateUserLimit`.

## Notes

- Clients 1594 to 1649 have files of one size with
  `team_self_revive_tomb_time` as a u32 up to 1622 and as an f32 from 1628.
  The doc check cannot tell the two apart, so both are Layout 22. The
  parser picks the number type by the client.
- Layouts 14 and 15 hold one of the three team revive times. It is
  `team_revive_tomb_time` by its value `30`. The basic time is `10` and the
  self-revive time `2` on every client that has them.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/shadowarena_tables.py`.

## Open Questions

### Value After the Boost Silver

`unknown_64` is `0` on every client from 1366, and no column of the sheet
is `0` next to the boost columns.
