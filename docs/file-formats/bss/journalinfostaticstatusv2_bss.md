# `journalinfostaticstatusv2.bss` Format

## Purpose

The books of the adventure journal window `Panel_Window_Journal_Main_All`. A
journal is one region or story (Balenos, Morning Land), and its books are the
chapters on the bookshelf. Each book has a title, a story text, the quests it
tracks, its cover textures and the pages it opens. On client 3561 there are 34
journals with 172 books. The older
[`journalinfostaticstatus.bss`](journalinfostaticstatus_bss.md) holds only the
Morning Land and Edania boards.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes   | Records                                                                | Row bytes |
| ------ | -------------- | ------------------------------- | ------- | ---------------------------------------------------------------------- | --------- |
| 1      | 3537 and later | `journalinfostaticstatusv2.bss` | 102,295 | 34 Journal, 172 Book, 2,894 Quest, 224 Cover, 203 Page Set, 1,278 Page | 4         |

| Layout | File                            | Known            | Unknown        |
| ------ | ------------------------------- | ---------------- | -------------- |
| 1      | `journalinfostaticstatusv2.bss` | 95,463 B (93.3%) | 6,832 B (6.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `43a3c7c5bfcf`  |
| 3561   | Layout 1 | `43a3c7c5bfcf`  |
| 3537   | Layout 1 | `43a3c7c5bfcf`  |
| 3483   | No file  | `43a3c7c5bfcf`  |
| 3482   | No file  | `43a3c7c5bfcf`  |
| 3474   | No file  | `43a3c7c5bfcf`  |
| 3473   | No file  | `43a3c7c5bfcf`  |
| 3464   | No file  | `43a3c7c5bfcf`  |
| 3458   | No file  | `43a3c7c5bfcf`  |
| 3454   | No file  | `43a3c7c5bfcf`  |
| 3444   | No file  | `43a3c7c5bfcf`  |
| 3435   | No file  | `43a3c7c5bfcf`  |
| 3426   | No file  | `43a3c7c5bfcf`  |
| 3418   | No file  | `43a3c7c5bfcf`  |
| 3412   | No file  | `43a3c7c5bfcf`  |
| 3402   | No file  | `43a3c7c5bfcf`  |
| 3396   | No file  | `43a3c7c5bfcf`  |
| 3387   | No file  | `43a3c7c5bfcf`  |
| 3381   | No file  | `43a3c7c5bfcf`  |
| 3373   | No file  | `43a3c7c5bfcf`  |
| 3364   | No file  | `43a3c7c5bfcf`  |
| 3356   | No file  | `43a3c7c5bfcf`  |
| 3349   | No file  | `43a3c7c5bfcf`  |
| 3342   | No file  | `43a3c7c5bfcf`  |
| 3335   | No file  | `43a3c7c5bfcf`  |
| 3326   | No file  | `43a3c7c5bfcf`  |
| 3321   | No file  | `43a3c7c5bfcf`  |
| 3314   | No file  | `43a3c7c5bfcf`  |
| 3303   | No file  | `43a3c7c5bfcf`  |
| 3302   | No file  | `43a3c7c5bfcf`  |
| 3293   | No file  | `43a3c7c5bfcf`  |
| 3283   | No file  | `43a3c7c5bfcf`  |
| 3275   | No file  | `43a3c7c5bfcf`  |
| 3267   | No file  | `43a3c7c5bfcf`  |
| 3258   | No file  | `43a3c7c5bfcf`  |
| 3251   | No file  | `43a3c7c5bfcf`  |
| 3242   | No file  | `43a3c7c5bfcf`  |
| 3235   | No file  | `43a3c7c5bfcf`  |
| 3229   | No file  | `43a3c7c5bfcf`  |
| 3212   | No file  | `43a3c7c5bfcf`  |
| 3203   | No file  | `43a3c7c5bfcf`  |
| 3193   | No file  | `43a3c7c5bfcf`  |
| 3186   | No file  | `43a3c7c5bfcf`  |
| 3177   | No file  | `43a3c7c5bfcf`  |
| 3169   | No file  | `43a3c7c5bfcf`  |
| 3158   | No file  | `43a3c7c5bfcf`  |
| 3151   | No file  | `43a3c7c5bfcf`  |
| 3144   | No file  | `43a3c7c5bfcf`  |
| 3133   | No file  | `43a3c7c5bfcf`  |
| 3125   | No file  | `43a3c7c5bfcf`  |
| 3118   | No file  | `43a3c7c5bfcf`  |
| 3111   | No file  | `43a3c7c5bfcf`  |
| 3103   | No file  | `43a3c7c5bfcf`  |
| 3095   | No file  | `43a3c7c5bfcf`  |
| 3086   | No file  | `43a3c7c5bfcf`  |
| 3072   | No file  | `43a3c7c5bfcf`  |
| 3062   | No file  | `43a3c7c5bfcf`  |
| 3052   | No file  | `43a3c7c5bfcf`  |
| 3045   | No file  | `43a3c7c5bfcf`  |
| 3037   | No file  | `43a3c7c5bfcf`  |
| 3030   | No file  | `43a3c7c5bfcf`  |
| 3021   | No file  | `43a3c7c5bfcf`  |
| 3012   | No file  | `43a3c7c5bfcf`  |
| 3002   | No file  | `43a3c7c5bfcf`  |
| 2995   | No file  | `43a3c7c5bfcf`  |
| 2987   | No file  | `43a3c7c5bfcf`  |
| 2978   | No file  | `43a3c7c5bfcf`  |
| 2970   | No file  | `43a3c7c5bfcf`  |
| 2959   | No file  | `43a3c7c5bfcf`  |
| 2951   | No file  | `43a3c7c5bfcf`  |
| 2942   | No file  | `43a3c7c5bfcf`  |
| 2935   | No file  | `43a3c7c5bfcf`  |
| 2932   | No file  | `43a3c7c5bfcf`  |
| 2923   | No file  | `43a3c7c5bfcf`  |
| 2919   | No file  | `43a3c7c5bfcf`  |
| 2907   | No file  | `43a3c7c5bfcf`  |
| 2900   | No file  | `43a3c7c5bfcf`  |
| 2891   | No file  | `43a3c7c5bfcf`  |
| 2882   | No file  | `43a3c7c5bfcf`  |
| 2872   | No file  | `43a3c7c5bfcf`  |
| 2863   | No file  | `43a3c7c5bfcf`  |
| 2855   | No file  | `43a3c7c5bfcf`  |
| 2849   | No file  | `43a3c7c5bfcf`  |
| 2844   | No file  | `43a3c7c5bfcf`  |
| 2834   | No file  | `43a3c7c5bfcf`  |
| 2825   | No file  | `43a3c7c5bfcf`  |
| 2819   | No file  | `43a3c7c5bfcf`  |
| 2811   | No file  | `43a3c7c5bfcf`  |
| 2803   | No file  | `43a3c7c5bfcf`  |
| 2794   | No file  | `43a3c7c5bfcf`  |
| 2783   | No file  | `43a3c7c5bfcf`  |
| 2774   | No file  | `43a3c7c5bfcf`  |
| 2765   | No file  | `43a3c7c5bfcf`  |
| 2756   | No file  | `43a3c7c5bfcf`  |
| 2750   | No file  | `43a3c7c5bfcf`  |
| 2743   | No file  | `43a3c7c5bfcf`  |
| 2736   | No file  | `43a3c7c5bfcf`  |
| 2726   | No file  | `43a3c7c5bfcf`  |
| 2717   | No file  | `43a3c7c5bfcf`  |
| 2709   | No file  | `43a3c7c5bfcf`  |
| 2703   | No file  | `43a3c7c5bfcf`  |
| 2695   | No file  | `43a3c7c5bfcf`  |
| 2684   | No file  | `43a3c7c5bfcf`  |
| 2672   | No file  | `43a3c7c5bfcf`  |
| 2665   | No file  | `43a3c7c5bfcf`  |
| 2657   | No file  | `43a3c7c5bfcf`  |
| 2649   | No file  | `43a3c7c5bfcf`  |
| 2644   | No file  | `43a3c7c5bfcf`  |
| 2637   | No file  | `43a3c7c5bfcf`  |
| 2629   | No file  | `43a3c7c5bfcf`  |
| 2619   | No file  | `43a3c7c5bfcf`  |
| 2612   | No file  | `43a3c7c5bfcf`  |
| 2606   | No file  | `43a3c7c5bfcf`  |
| 2602   | No file  | `43a3c7c5bfcf`  |
| 2601   | No file  | `43a3c7c5bfcf`  |
| 2592   | No file  | `43a3c7c5bfcf`  |
| 2583   | No file  | `43a3c7c5bfcf`  |
| 2575   | No file  | `43a3c7c5bfcf`  |
| 2567   | No file  | `43a3c7c5bfcf`  |
| 2560   | No file  | `43a3c7c5bfcf`  |
| 2553   | No file  | `43a3c7c5bfcf`  |
| 2545   | No file  | `43a3c7c5bfcf`  |
| 2538   | No file  | `43a3c7c5bfcf`  |
| 2529   | No file  | `43a3c7c5bfcf`  |
| 2519   | No file  | `43a3c7c5bfcf`  |
| 2513   | No file  | `43a3c7c5bfcf`  |
| 2510   | No file  | `43a3c7c5bfcf`  |
| 2507   | No file  | `43a3c7c5bfcf`  |
| 2503   | No file  | `43a3c7c5bfcf`  |
| 2498   | No file  | `43a3c7c5bfcf`  |
| 2492   | No file  | `43a3c7c5bfcf`  |
| 2487   | No file  | `43a3c7c5bfcf`  |
| 2480   | No file  | `43a3c7c5bfcf`  |
| 2474   | No file  | `43a3c7c5bfcf`  |
| 2468   | No file  | `43a3c7c5bfcf`  |
| 2460   | No file  | `43a3c7c5bfcf`  |
| 2453   | No file  | `43a3c7c5bfcf`  |
| 2444   | No file  | `43a3c7c5bfcf`  |
| 2438   | No file  | `43a3c7c5bfcf`  |
| 2434   | No file  | `43a3c7c5bfcf`  |
| 2429   | No file  | `43a3c7c5bfcf`  |
| 2421   | No file  | `43a3c7c5bfcf`  |
| 2414   | No file  | `43a3c7c5bfcf`  |
| 2407   | No file  | `43a3c7c5bfcf`  |
| 2401   | No file  | `43a3c7c5bfcf`  |
| 2397   | No file  | `43a3c7c5bfcf`  |
| 2393   | No file  | `43a3c7c5bfcf`  |
| 2384   | No file  | `43a3c7c5bfcf`  |
| 2378   | No file  | `43a3c7c5bfcf`  |
| 2372   | No file  | `43a3c7c5bfcf`  |
| 2358   | No file  | `43a3c7c5bfcf`  |
| 2352   | No file  | `43a3c7c5bfcf`  |
| 2347   | No file  | `43a3c7c5bfcf`  |
| 2343   | No file  | `43a3c7c5bfcf`  |
| 2335   | No file  | `43a3c7c5bfcf`  |
| 2327   | No file  | `43a3c7c5bfcf`  |
| 2324   | No file  | `43a3c7c5bfcf`  |
| 2319   | No file  | `43a3c7c5bfcf`  |
| 2313   | No file  | `43a3c7c5bfcf`  |
| 2308   | No file  | `43a3c7c5bfcf`  |
| 2302   | No file  | `43a3c7c5bfcf`  |
| 2295   | No file  | `43a3c7c5bfcf`  |
| 2290   | No file  | `43a3c7c5bfcf`  |
| 2284   | No file  | `43a3c7c5bfcf`  |
| 2276   | No file  | `43a3c7c5bfcf`  |
| 2269   | No file  | `43a3c7c5bfcf`  |
| 2259   | No file  | `43a3c7c5bfcf`  |
| 2250   | No file  | `43a3c7c5bfcf`  |
| 2243   | No file  | `43a3c7c5bfcf`  |
| 2235   | No file  | `43a3c7c5bfcf`  |
| 2229   | No file  | `43a3c7c5bfcf`  |
| 2224   | No file  | `43a3c7c5bfcf`  |
| 2218   | No file  | `43a3c7c5bfcf`  |
| 2215   | No file  | `43a3c7c5bfcf`  |
| 2207   | No file  | `43a3c7c5bfcf`  |
| 2203   | No file  | `43a3c7c5bfcf`  |
| 2196   | No file  | `43a3c7c5bfcf`  |
| 2192   | No file  | `43a3c7c5bfcf`  |
| 2189   | No file  | `43a3c7c5bfcf`  |
| 2183   | No file  | `43a3c7c5bfcf`  |
| 2179   | No file  | `43a3c7c5bfcf`  |
| 2171   | No file  | `43a3c7c5bfcf`  |
| 2163   | No file  | `43a3c7c5bfcf`  |
| 2156   | No file  | `43a3c7c5bfcf`  |
| 2151   | No file  | `43a3c7c5bfcf`  |
| 2147   | No file  | `43a3c7c5bfcf`  |
| 2142   | No file  | `43a3c7c5bfcf`  |
| 2138   | No file  | `43a3c7c5bfcf`  |
| 2134   | No file  | `43a3c7c5bfcf`  |
| 2130   | No file  | `43a3c7c5bfcf`  |
| 2122   | No file  | `43a3c7c5bfcf`  |
| 2107   | No file  | `43a3c7c5bfcf`  |
| 2098   | No file  | `43a3c7c5bfcf`  |
| 2089   | No file  | `43a3c7c5bfcf`  |
| 2081   | No file  | `43a3c7c5bfcf`  |
| 2073   | No file  | `43a3c7c5bfcf`  |
| 2067   | No file  | `43a3c7c5bfcf`  |
| 2063   | No file  | `43a3c7c5bfcf`  |
| 2059   | No file  | `43a3c7c5bfcf`  |
| 2052   | No file  | `43a3c7c5bfcf`  |
| 2044   | No file  | `43a3c7c5bfcf`  |
| 2039   | No file  | `43a3c7c5bfcf`  |
| 2032   | No file  | `43a3c7c5bfcf`  |
| 2025   | No file  | `43a3c7c5bfcf`  |
| 2011   | No file  | `43a3c7c5bfcf`  |
| 2005   | No file  | `43a3c7c5bfcf`  |
| 2000   | No file  | `43a3c7c5bfcf`  |
| 1996   | No file  | `43a3c7c5bfcf`  |
| 1991   | No file  | `43a3c7c5bfcf`  |
| 1985   | No file  | `43a3c7c5bfcf`  |
| 1980   | No file  | `43a3c7c5bfcf`  |
| 1969   | No file  | `43a3c7c5bfcf`  |
| 1964   | No file  | `43a3c7c5bfcf`  |
| 1958   | No file  | `43a3c7c5bfcf`  |
| 1950   | No file  | `43a3c7c5bfcf`  |
| 1945   | No file  | `43a3c7c5bfcf`  |
| 1937   | No file  | `43a3c7c5bfcf`  |
| 1933   | No file  | `43a3c7c5bfcf`  |
| 1927   | No file  | `43a3c7c5bfcf`  |
| 1921   | No file  | `43a3c7c5bfcf`  |
| 1914   | No file  | `43a3c7c5bfcf`  |
| 1908   | No file  | `43a3c7c5bfcf`  |
| 1897   | No file  | `43a3c7c5bfcf`  |
| 1892   | No file  | `43a3c7c5bfcf`  |
| 1886   | No file  | `43a3c7c5bfcf`  |
| 1881   | No file  | `43a3c7c5bfcf`  |
| 1871   | No file  | `43a3c7c5bfcf`  |
| 1866   | No file  | `43a3c7c5bfcf`  |
| 1862   | No file  | `43a3c7c5bfcf`  |
| 1854   | No file  | `43a3c7c5bfcf`  |
| 1846   | No file  | `43a3c7c5bfcf`  |
| 1838   | No file  | `43a3c7c5bfcf`  |
| 1832   | No file  | `43a3c7c5bfcf`  |
| 1826   | No file  | `43a3c7c5bfcf`  |
| 1822   | No file  | `43a3c7c5bfcf`  |
| 1818   | No file  | `43a3c7c5bfcf`  |
| 1804   | No file  | `43a3c7c5bfcf`  |
| 1794   | No file  | `43a3c7c5bfcf`  |
| 1790   | No file  | `43a3c7c5bfcf`  |
| 1784   | No file  | `43a3c7c5bfcf`  |
| 1774   | No file  | `43a3c7c5bfcf`  |
| 1771   | No file  | `43a3c7c5bfcf`  |
| 1762   | No file  | `43a3c7c5bfcf`  |
| 1759   | No file  | `43a3c7c5bfcf`  |
| 1754   | No file  | `43a3c7c5bfcf`  |
| 1749   | No file  | `43a3c7c5bfcf`  |
| 1743   | No file  | `43a3c7c5bfcf`  |
| 1737   | No file  | `43a3c7c5bfcf`  |
| 1731   | No file  | `43a3c7c5bfcf`  |
| 1725   | No file  | `43a3c7c5bfcf`  |
| 1717   | No file  | `43a3c7c5bfcf`  |
| 1710   | No file  | `43a3c7c5bfcf`  |
| 1704   | No file  | `43a3c7c5bfcf`  |
| 1698   | No file  | `43a3c7c5bfcf`  |
| 1690   | No file  | `43a3c7c5bfcf`  |
| 1685   | No file  | `43a3c7c5bfcf`  |
| 1680   | No file  | `43a3c7c5bfcf`  |
| 1674   | No file  | `43a3c7c5bfcf`  |
| 1668   | No file  | `43a3c7c5bfcf`  |
| 1659   | No file  | `43a3c7c5bfcf`  |
| 1649   | No file  | `43a3c7c5bfcf`  |
| 1642   | No file  | `43a3c7c5bfcf`  |
| 1636   | No file  | `43a3c7c5bfcf`  |
| 1628   | No file  | `43a3c7c5bfcf`  |
| 1622   | No file  | `43a3c7c5bfcf`  |
| 1614   | No file  | `43a3c7c5bfcf`  |
| 1608   | No file  | `43a3c7c5bfcf`  |
| 1602   | No file  | `43a3c7c5bfcf`  |
| 1598   | No file  | `43a3c7c5bfcf`  |
| 1594   | No file  | `43a3c7c5bfcf`  |
| 1590   | No file  | `43a3c7c5bfcf`  |
| 1587   | No file  | `43a3c7c5bfcf`  |
| 1584   | No file  | `43a3c7c5bfcf`  |
| 1579   | No file  | `43a3c7c5bfcf`  |
| 1572   | No file  | `43a3c7c5bfcf`  |
| 1565   | No file  | `43a3c7c5bfcf`  |
| 1559   | No file  | `43a3c7c5bfcf`  |
| 1554   | No file  | `43a3c7c5bfcf`  |
| 1547   | No file  | `43a3c7c5bfcf`  |
| 1537   | No file  | `43a3c7c5bfcf`  |
| 1529   | No file  | `43a3c7c5bfcf`  |
| 1524   | No file  | `43a3c7c5bfcf`  |
| 1519   | No file  | `43a3c7c5bfcf`  |
| 1509   | No file  | `43a3c7c5bfcf`  |
| 1506   | No file  | `43a3c7c5bfcf`  |
| 1504   | No file  | `43a3c7c5bfcf`  |
| 1500   | No file  | `43a3c7c5bfcf`  |
| 1493   | No file  | `43a3c7c5bfcf`  |
| 1489   | No file  | `43a3c7c5bfcf`  |
| 1485   | No file  | `43a3c7c5bfcf`  |
| 1481   | No file  | `43a3c7c5bfcf`  |
| 1474   | No file  | `43a3c7c5bfcf`  |
| 1466   | No file  | `43a3c7c5bfcf`  |
| 1462   | No file  | `43a3c7c5bfcf`  |
| 1459   | No file  | `43a3c7c5bfcf`  |
| 1453   | No file  | `43a3c7c5bfcf`  |
| 1450   | No file  | `43a3c7c5bfcf`  |
| 1445   | No file  | `43a3c7c5bfcf`  |
| 1439   | No file  | `43a3c7c5bfcf`  |
| 1433   | No file  | `43a3c7c5bfcf`  |
| 1430   | No file  | `43a3c7c5bfcf`  |
| 1426   | No file  | `43a3c7c5bfcf`  |
| 1421   | No file  | `43a3c7c5bfcf`  |
| 1417   | No file  | `43a3c7c5bfcf`  |
| 1416   | No file  | `43a3c7c5bfcf`  |
| 1409   | No file  | `43a3c7c5bfcf`  |
| 1405   | No file  | `43a3c7c5bfcf`  |
| 1401   | No file  | `43a3c7c5bfcf`  |
| 1396   | No file  | `43a3c7c5bfcf`  |
| 1391   | No file  | `43a3c7c5bfcf`  |
| 1390   | No file  | `43a3c7c5bfcf`  |
| 1386   | No file  | `43a3c7c5bfcf`  |
| 1381   | No file  | `43a3c7c5bfcf`  |
| 1379   | No file  | `43a3c7c5bfcf`  |
| 1372   | No file  | `43a3c7c5bfcf`  |
| 1366   | No file  | `43a3c7c5bfcf`  |
| 1364   | No file  | `43a3c7c5bfcf`  |
| 1363   | No file  | `43a3c7c5bfcf`  |
| 1360   | No file  | `43a3c7c5bfcf`  |
| 1358   | No file  | `43a3c7c5bfcf`  |
| 1355   | No file  | `43a3c7c5bfcf`  |
| 1351   | No file  | `43a3c7c5bfcf`  |
| 1348   | No file  | `43a3c7c5bfcf`  |
| 1346   | No file  | `43a3c7c5bfcf`  |
| 1341   | No file  | `43a3c7c5bfcf`  |
| 1340   | No file  | `43a3c7c5bfcf`  |
| 1338   | No file  | `43a3c7c5bfcf`  |
| 1335   | No file  | `43a3c7c5bfcf`  |
| 1333   | No file  | `43a3c7c5bfcf`  |
| 1329   | No file  | `43a3c7c5bfcf`  |
| 1327   | No file  | `43a3c7c5bfcf`  |
| 1324   | No file  | `43a3c7c5bfcf`  |
| 1321   | No file  | `43a3c7c5bfcf`  |
| 1319   | No file  | `43a3c7c5bfcf`  |
| 1318   | No file  | `43a3c7c5bfcf`  |
| 1316   | No file  | `43a3c7c5bfcf`  |
| 1313   | No file  | `43a3c7c5bfcf`  |
| 1311   | No file  | `43a3c7c5bfcf`  |
| 1309   | No file  | `43a3c7c5bfcf`  |
| 1304   | No file  | `43a3c7c5bfcf`  |
| 1292   | No file  | `43a3c7c5bfcf`  |
| 1286   | No file  | `43a3c7c5bfcf`  |
| 1280   | No file  | `43a3c7c5bfcf`  |
| 1276   | No file  | `43a3c7c5bfcf`  |
| 1267   | No file  | `43a3c7c5bfcf`  |
| 1261   | No file  | `43a3c7c5bfcf`  |
| 1256   | No file  | `43a3c7c5bfcf`  |
| 1250   | No file  | `43a3c7c5bfcf`  |
| 1246   | No file  | `43a3c7c5bfcf`  |
| 1239   | No file  | `43a3c7c5bfcf`  |
| 1230   | No file  | `43a3c7c5bfcf`  |
| 1226   | No file  | `43a3c7c5bfcf`  |
| 1220   | No file  | `43a3c7c5bfcf`  |
| 1217   | No file  | `43a3c7c5bfcf`  |
| 1211   | No file  | `43a3c7c5bfcf`  |
| 1210   | No file  | `43a3c7c5bfcf`  |
| 1208   | No file  | `43a3c7c5bfcf`  |
| 1203   | No file  | `43a3c7c5bfcf`  |
| 1197   | No file  | `43a3c7c5bfcf`  |
| 1194   | No file  | `43a3c7c5bfcf`  |
| 1192   | No file  | `43a3c7c5bfcf`  |
| 1187   | No file  | `43a3c7c5bfcf`  |
| 1183   | No file  | `43a3c7c5bfcf`  |
| 1177   | No file  | `43a3c7c5bfcf`  |
| 1173   | No file  | `43a3c7c5bfcf`  |
| 1167   | No file  | `43a3c7c5bfcf`  |
| 1164   | No file  | `43a3c7c5bfcf`  |
| 1156   | No file  | `43a3c7c5bfcf`  |
| 1149   | No file  | `43a3c7c5bfcf`  |
| 1144   | No file  | `43a3c7c5bfcf`  |
| 1137   | No file  | `43a3c7c5bfcf`  |
| 1132   | No file  | `43a3c7c5bfcf`  |
| 1127   | No file  | `43a3c7c5bfcf`  |
| 1122   | No file  | `43a3c7c5bfcf`  |
| 1118   | No file  | `43a3c7c5bfcf`  |
| 1114   | No file  | `43a3c7c5bfcf`  |
| 1109   | No file  | `43a3c7c5bfcf`  |
| 1102   | No file  | `43a3c7c5bfcf`  |
| 1096   | No file  | `43a3c7c5bfcf`  |
| 1088   | No file  | `43a3c7c5bfcf`  |
| 1081   | No file  | `43a3c7c5bfcf`  |
| 1076   | No file  | `43a3c7c5bfcf`  |
| 1069   | No file  | `43a3c7c5bfcf`  |
| 1064   | No file  | `43a3c7c5bfcf`  |
| 1058   | No file  | `43a3c7c5bfcf`  |
| 1051   | No file  | `43a3c7c5bfcf`  |
| 1044   | No file  | `43a3c7c5bfcf`  |
| 1036   | No file  | `43a3c7c5bfcf`  |
| 1026   | No file  | `43a3c7c5bfcf`  |
| 1016   | No file  | `43a3c7c5bfcf`  |
| 1009   | No file  | `43a3c7c5bfcf`  |
| 1005   | No file  | `43a3c7c5bfcf`  |
| 1000   | No file  | `43a3c7c5bfcf`  |
| 998    | No file  | `43a3c7c5bfcf`  |
| 990    | No file  | `43a3c7c5bfcf`  |
| 979    | No file  | `43a3c7c5bfcf`  |
| 972    | No file  | `43a3c7c5bfcf`  |
| 963    | No file  | `43a3c7c5bfcf`  |
| 955    | No file  | `43a3c7c5bfcf`  |
| 946    | No file  | `43a3c7c5bfcf`  |
| 938    | No file  | `43a3c7c5bfcf`  |
| 927    | No file  | `43a3c7c5bfcf`  |
| 911    | No file  | `43a3c7c5bfcf`  |
| 904    | No file  | `43a3c7c5bfcf`  |
| 899    | No file  | `43a3c7c5bfcf`  |
| 894    | No file  | `43a3c7c5bfcf`  |
| 885    | No file  | `43a3c7c5bfcf`  |
| 879    | No file  | `43a3c7c5bfcf`  |
| 872    | No file  | `43a3c7c5bfcf`  |
| 864    | No file  | `43a3c7c5bfcf`  |
| 855    | No file  | `43a3c7c5bfcf`  |
| 853    | No file  | `43a3c7c5bfcf`  |
| 845    | No file  | `43a3c7c5bfcf`  |
| 837    | No file  | `43a3c7c5bfcf`  |
| 829    | No file  | `43a3c7c5bfcf`  |
| 822    | No file  | `43a3c7c5bfcf`  |
| 814    | No file  | `43a3c7c5bfcf`  |
| 805    | No file  | `43a3c7c5bfcf`  |
| 794    | No file  | `43a3c7c5bfcf`  |
| 787    | No file  | `43a3c7c5bfcf`  |
| 780    | No file  | `43a3c7c5bfcf`  |
| 771    | No file  | `43a3c7c5bfcf`  |
| 760    | No file  | `43a3c7c5bfcf`  |
| 748    | No file  | `43a3c7c5bfcf`  |
| 741    | No file  | `43a3c7c5bfcf`  |
| 736    | No file  | `43a3c7c5bfcf`  |
| 731    | No file  | `43a3c7c5bfcf`  |
| 723    | No file  | `43a3c7c5bfcf`  |
| 711    | No file  | `43a3c7c5bfcf`  |
| 707    | No file  | `43a3c7c5bfcf`  |
| 697    | No file  | `43a3c7c5bfcf`  |
| 689    | No file  | `43a3c7c5bfcf`  |
| 683    | No file  | `43a3c7c5bfcf`  |
| 678    | No file  | `43a3c7c5bfcf`  |
| 670    | No file  | `43a3c7c5bfcf`  |
| 661    | No file  | `43a3c7c5bfcf`  |
| 656    | No file  | `43a3c7c5bfcf`  |
| 652    | No file  | `43a3c7c5bfcf`  |
| 643    | No file  | `43a3c7c5bfcf`  |
| 637    | No file  | `43a3c7c5bfcf`  |
| 630    | No file  | `43a3c7c5bfcf`  |
| 627    | No file  | `43a3c7c5bfcf`  |
| 621    | No file  | `43a3c7c5bfcf`  |
| 617    | No file  | `43a3c7c5bfcf`  |
| 615    | No file  | `43a3c7c5bfcf`  |
| 606    | No file  | `43a3c7c5bfcf`  |
| 599    | No file  | `43a3c7c5bfcf`  |
| 592    | No file  | `43a3c7c5bfcf`  |
| 586    | No file  | `43a3c7c5bfcf`  |
| 577    | No file  | `43a3c7c5bfcf`  |
| 569    | No file  | `43a3c7c5bfcf`  |
| 561    | No file  | `43a3c7c5bfcf`  |
| 554    | No file  | `43a3c7c5bfcf`  |
| 542    | No file  | `43a3c7c5bfcf`  |
| 532    | No file  | `43a3c7c5bfcf`  |
| 531    | No file  | `43a3c7c5bfcf`  |
| 526    | No file  | `43a3c7c5bfcf`  |
| 521    | No file  | `43a3c7c5bfcf`  |
| 517    | No file  | `43a3c7c5bfcf`  |
| 510    | No file  | `43a3c7c5bfcf`  |
| 508    | No file  | `43a3c7c5bfcf`  |
| 504    | No file  | `43a3c7c5bfcf`  |
| 497    | No file  | `43a3c7c5bfcf`  |
| 491    | No file  | `43a3c7c5bfcf`  |
| 485    | No file  | `43a3c7c5bfcf`  |
| 478    | No file  | `43a3c7c5bfcf`  |
| 472    | No file  | `43a3c7c5bfcf`  |
| 466    | No file  | `43a3c7c5bfcf`  |
| 457    | No file  | `43a3c7c5bfcf`  |
| 452    | No file  | `43a3c7c5bfcf`  |
| 449    | No file  | `43a3c7c5bfcf`  |
| 435    | No file  | `43a3c7c5bfcf`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role |
| --------------------- | -------- | ----- |
| `languagedata_en.loc` | Optional | Journal title, book title and story text, LOC type 138, and quest titles, LOC type 18 |

All multi-byte values are little-endian.

## Layout 1

### File Layout

Every `*_ref` field is an index into `strings`.

| Offset              | Type                   | Field              | Notes |
| ------------------- | ---------------------- | ------------------ | ----- |
| `+0x00`             | char[4]                | magic              | `PABR` (ASCII) |
| `+0x04`             | u32                    | journal_count      | Number of journals |
| `+0x08`             | Journal[journal_count] | journals           | See Journal |
| `journals+0x00`     | String Table           | string_table       | See String Table |
| `string_table+0x00` | u32                    | string_table_start | File offset of `string_table` |
| `string_table+0x04` | u32                    | zero               | Always `0` |

### Journal (variable: 84 bytes + books)

| Offset       | Type             | Field                               | Notes |
| ------------ | ---------------- | ----------------------------------- | ----- |
| `+0x00`      | u32              | journal_key                         | `getJournalKey()`, unique |
| `+0x04`      | u32              | category                            | `getJournalCategory()`: `0` main story, `1` side story (see Categories and Book Types) |
| `+0x08`      | u32              | book_count                          | `getBookListCount()` |
| `+0x0C`      | Book[book_count] | books                               | See Book |
| `books+0x00` | u32              | title_ref                           | `getTitleString()`: Korean journal title |
| `books+0x04` | u32              | page_base_texture_ref               | `getPageBaseTextureID()`: story page background |
| `books+0x08` | u32              | page_btn_base_texture_ref           | `getPageBtnBaseTextureID()` |
| `books+0x0C` | u32              | page_btn_on_texture_ref             | `getPageBtnOnTextureID()` |
| `books+0x10` | u32              | page_btn_click_texture_ref          | `getPageBtnClickTextureID()` |
| `books+0x14` | u32              | book_base_texture_ref               | `getBookBaseTextureID()`: book background |
| `books+0x18` | u32              | book_btn_l_base_texture_ref         | `getBookBtnLBaseTextureID()`: left page button |
| `books+0x1C` | u32              | book_btn_l_on_texture_ref           | `getBookBtnLOnTextureID()` |
| `books+0x20` | u32              | book_btn_l_click_texture_ref        | `getBookBtnLClickTextureID()` |
| `books+0x24` | u32              | book_btn_r_base_texture_ref         | `getBookBtnRBaseTextureID()`: right page button |
| `books+0x28` | u32              | book_btn_r_on_texture_ref           | `getBookBtnROnTextureID()` |
| `books+0x2C` | u32              | book_btn_r_click_texture_ref        | `getBookBtnRClickTextureID()` |
| `books+0x30` | u32              | book_hidden_base_texture_ref        | `getBookHiddenBaseTextureID()`: hidden page |
| `books+0x34` | u32              | book_left_page_effect_ref           | `getBookLeftPageEffect()`: `UI_Book_02B` or `UI_Book_03B` |
| `books+0x38` | u32              | book_right_page_effect_ref          | `getBookRightPageEffect()`: `UI_Book_02A` or `UI_Book_03A` |
| `books+0x3C` | u32              | main_story_select_base_texture_ref  | `getMainStorySelectTextureId(__eUITextureTypeBase)`, empty on side journals |
| `books+0x40` | u32              | main_story_select_on_texture_ref    | `getMainStorySelectTextureId(__eUITextureTypeOn)` |
| `books+0x44` | u32              | main_story_select_click_texture_ref | `getMainStorySelectTextureId(__eUITextureTypeClick)` |

### Book (variable: 55 bytes + quests, covers and page sets)

| Offset        | Type                     | Field                   | Notes |
| ------------- | ------------------------ | ----------------------- | ----- |
| `+0x00`       | u16                      | book_key                | `getJournalBookKey()`, unique in its journal |
| `+0x02`       | u16                      | total_quest_count       | `getTotalQuestCount()`: at most `quest_count`, equal on 115 of 172 books (client 3561) |
| `+0x04`       | u32                      | quest_count             | Number of quests |
| `+0x08`       | Quest[quest_count]       | quests                  | The first one is `getFirstQuestNo()` |
| `quests+0x00` | u8                       | book_type               | `getJournalBookType()`: `0` story, `1` reward (see Categories and Book Types) |
| `quests+0x01` | u32                      | book_title_ref          | `getTitleString()`: Korean book title |
| `quests+0x05` | u32                      | scenario_desc_ref       | `getScenarioDesc()`: Korean story text |
| `quests+0x09` | u32                      | unknown_str_ref         | The empty string on all 172 books. See Open Questions |
| `quests+0x0D` | u32[3]                   | detail_btn_texture_refs | `getDetailButtonTextureId()`: the textures of the detail button |
| `quests+0x19` | u16                      | unknown_quests_19       | `0` on all 172 books |
| `quests+0x1B` | u32                      | texture_normal_ref      | Cover while no entry of `covers` applies (`..._Region_Secret_Normal`) |
| `quests+0x1F` | u32                      | texture_over_ref        | Its mouse-over texture |
| `quests+0x23` | u32                      | unknown_condition_ref   | Condition script, empty on 91 books (client 3561). See Open Questions |
| `quests+0x27` | u32                      | cover_count             | `0` to `3` |
| `quests+0x2B` | Cover[cover_count]       | covers                  | See Cover |
| `covers+0x00` | u32                      | page_set_count          | `1` to `4` |
| `covers+0x04` | Page Set[page_set_count] | page_sets               | See Page Set |

### Quest (4 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u16  | quest_chain_id | Main quest ID |
| `+0x02` | u16  | quest_id       | Sub quest ID |

### Cover (12 bytes)

| Offset  | Type | Field              | Notes |
| ------- | ---- | ------------------ | ----- |
| `+0x00` | u32  | condition_ref      | Condition script (`clearquest(8503,23);`), empty when the cover always applies |
| `+0x04` | u32  | texture_normal_ref | `ToClient_getJournalBookCoverTextureIdV2(journal, book, __eUITextureTypeBase)` |
| `+0x08` | u32  | texture_over_ref   | The same with `__eUITextureTypeOn` |

### Page Set (variable: 8 bytes + pages)

| Offset  | Type             | Field         | Notes |
| ------- | ---------------- | ------------- | ----- |
| `+0x00` | u32              | condition_ref | Condition script of the set, picked by `ToClient_getBookPageConditionIndex(journal, book)` |
| `+0x04` | u32              | page_count    | `ToClient_getBookPageCount(journal, book, set)` |
| `+0x08` | Page[page_count] | pages         | See Page |

### Page (8 bytes)

| Offset  | Type | Field          | Notes |
| ------- | ---- | -------------- | ----- |
| `+0x00` | u32  | unknown_00     | `1` on all 1,278 pages of client 3561 |
| `+0x04` | u16  | quest_chain_id | `ToClient_getBookPageQuestNo(journal, book, set, page)`, `_group` |
| `+0x06` | u16  | quest_id       | The same, `_quest` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | Number of strings |
| `+0x04` | pstr[string_count] | strings      | Each text is stored once |

## Categories and Book Types

[`panel_window_journal_main_all_1.luac`](../lua/panel_window_journal_main_all_1_luac.md) names both enums without their values.

| Field       | Value | Name                        | Books (client 3561) |
| ----------- | ----- | --------------------------- | ----- |
| `category`  | 0     | `__eJournalCategory_Main`   | 92 |
| `category`  | 1     | `__eJournalCategory_Side`   | 80 |
| `book_type` | 0     | `__eJournalBookType_Story`  | 97 |
| `book_type` | 1     | `__eJournalBookType_Reward` | 75 |

Only the 16 journals of category `0` have `main_story_select_*` textures, which
the script reads for `__eJournalCategory_Main`. Every book of category `0` has
type `0`, and 75 of the 80 books of category `1` have type `1`.

## Field Names

The names follow the getters that [`panel_window_journal_main_all_1.luac`](../lua/panel_window_journal_main_all_1_luac.md),
[`panel_window_journal_book_all.luac`](../lua/panel_window_journal_book_all_luac.md) and
[`panel_window_journal_page_all.luac`](../lua/panel_window_journal_page_all_luac.md) call on
`ToClient_getJournalInfoStaticStatusV2(index)`, its
`getBookInfoStaticStatus(index)` and its `getJournalUITextureInfo()`.

## Notes

- LOC type 138 holds the translations: `str_id1` is `journal_key`, `str_id2`
  `book_key` (`0` for the journal title) and `str_id3` `12`. `str_id4` is `0`
  for a journal title, `2` for a book title and `3` for a story text.
- All 2,894 quests and 1,278 pages of client 3561 are quests of `quest.dbss`.
- The three `detail_btn_texture_refs` of the Morning Land books stand in the
  order normal, click and over.

## Open Questions

### `unknown_str_ref` of a Book

The Lua reads one more text of a book, `getDetailViewString()`, and falls back
to a string sheet text when it is empty. The field may be that text, but it is
empty on every book.

### `unknown_condition_ref` of a Book

The script reads like an unlock condition: the Edania books hold
`getLevel()>59;clearquest(2330,1);`, the main quest before them. The Lua asks
`ToClient_isShowScenarioDesc(journal, book)` before it shows a story text, but
nothing shows that this call reads the field.
