# `siegeterritoryoptionstaticstatus.bss` Format

## Purpose

The Node War options of each territory group: the two territories a
group fights in and the one console shows, the stat limits of its node
wars, the most participants per day, the battle days, the map icon
positions of the two territories, a list of skills and, from client
3537, the node war tier. Client 3482 has three rows, one per
`_eTerritoryGroupType` (`BEGINNER = 0`, `ADVANCED = 1`, `INTERMEDIATE =
2` in `panel_window_villagesiegemenu_all.luac`): Balenos and Serendia,
Calpheon and Ulukita, Valencia and Outer Edania. The Lua reads a row with
`ToClient_GetSiegeTerritoryOptionStaticStatusWrapper(groupType)`, and on
client 3537 also by tier with
`ToClient_GetSiegeTerritoryOptionStaticStatusWrapperByMinorSiegeTier(tier)`.
The
Blue Battlefield table
[`oceansiegeterritoryoption.bss`](oceansiegeterritoryoption_bss.md) opens
its rows with the same keys and limit block.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                   | Bytes | Records | Row bytes                  |
| ------ | -------------- | -------------------------------------- | ----- | ------- | -------------------------- |
| 3      | 3537 and later | `siegeterritoryoptionstaticstatus.bss` | 800   | 3 Row   | 248 to 284, 260 on average |
| 2      | 3402 to 3483   | `siegeterritoryoptionstaticstatus.bss` | 797   | 3 Row   | 247 to 283, 259 on average |
| 1      | 2709 to 3293   | `siegeterritoryoptionstaticstatus.bss` | 485   | 3 Row   | 155                        |

| Layout | File                                   | Known         | Unknown       |
| ------ | -------------------------------------- | ------------- | ------------- |
| 3      | `siegeterritoryoptionstaticstatus.bss` | 305 B (38.1%) | 495 B (61.9%) |
| 2      | `siegeterritoryoptionstaticstatus.bss` | 302 B (37.9%) | 495 B (62.1%) |
| 1      | `siegeterritoryoptionstaticstatus.bss` | 230 B (47.4%) | 255 B (52.6%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `c1dfe24ba7b0`  |
| 3561   | Layout 3             | `c1dfe24ba7b0`  |
| 3537   | Layout 3             | `c1dfe24ba7b0`  |
| 3483   | Layout 2             | `c1dfe24ba7b0`  |
| 3482   | Layout 2             | `c1dfe24ba7b0`  |
| 3474   | Layout 2             | `c1dfe24ba7b0`  |
| 3473   | Layout 2             | `c1dfe24ba7b0`  |
| 3464   | Layout 2             | `c1dfe24ba7b0`  |
| 3458   | Layout 2             | `c1dfe24ba7b0`  |
| 3454   | Layout 2             | `c1dfe24ba7b0`  |
| 3444   | Layout 2             | `c1dfe24ba7b0`  |
| 3435   | Layout 2             | `c1dfe24ba7b0`  |
| 3426   | Layout 2             | `c1dfe24ba7b0`  |
| 3418   | Layout 2             | `c1dfe24ba7b0`  |
| 3412   | Layout 2             | `c1dfe24ba7b0`  |
| 3402   | Layout 2             | `c1dfe24ba7b0`  |
| 3396   | No documented layout | `c1dfe24ba7b0`  |
| 3387   | No documented layout | `c1dfe24ba7b0`  |
| 3381   | No documented layout | `c1dfe24ba7b0`  |
| 3373   | No documented layout | `c1dfe24ba7b0`  |
| 3364   | No documented layout | `c1dfe24ba7b0`  |
| 3356   | No documented layout | `c1dfe24ba7b0`  |
| 3349   | No documented layout | `c1dfe24ba7b0`  |
| 3342   | No documented layout | `c1dfe24ba7b0`  |
| 3335   | No documented layout | `c1dfe24ba7b0`  |
| 3326   | No documented layout | `c1dfe24ba7b0`  |
| 3321   | No documented layout | `c1dfe24ba7b0`  |
| 3314   | No documented layout | `c1dfe24ba7b0`  |
| 3303   | No documented layout | `c1dfe24ba7b0`  |
| 3302   | No documented layout | `c1dfe24ba7b0`  |
| 3293   | Layout 1             | `c1dfe24ba7b0`  |
| 3283   | Layout 1             | `c1dfe24ba7b0`  |
| 3275   | Layout 1             | `c1dfe24ba7b0`  |
| 3267   | Layout 1             | `c1dfe24ba7b0`  |
| 3258   | Layout 1             | `c1dfe24ba7b0`  |
| 3251   | Layout 1             | `c1dfe24ba7b0`  |
| 3242   | Layout 1             | `c1dfe24ba7b0`  |
| 3235   | Layout 1             | `c1dfe24ba7b0`  |
| 3229   | Layout 1             | `c1dfe24ba7b0`  |
| 3212   | Layout 1             | `c1dfe24ba7b0`  |
| 3203   | Layout 1             | `c1dfe24ba7b0`  |
| 3193   | Layout 1             | `c1dfe24ba7b0`  |
| 3186   | Layout 1             | `c1dfe24ba7b0`  |
| 3177   | Layout 1             | `c1dfe24ba7b0`  |
| 3169   | Layout 1             | `c1dfe24ba7b0`  |
| 3158   | Layout 1             | `c1dfe24ba7b0`  |
| 3151   | Layout 1             | `c1dfe24ba7b0`  |
| 3144   | Layout 1             | `c1dfe24ba7b0`  |
| 3133   | Layout 1             | `c1dfe24ba7b0`  |
| 3125   | Layout 1             | `c1dfe24ba7b0`  |
| 3118   | Layout 1             | `c1dfe24ba7b0`  |
| 3111   | Layout 1             | `c1dfe24ba7b0`  |
| 3103   | Layout 1             | `c1dfe24ba7b0`  |
| 3095   | Layout 1             | `c1dfe24ba7b0`  |
| 3086   | Layout 1             | `c1dfe24ba7b0`  |
| 3072   | Layout 1             | `c1dfe24ba7b0`  |
| 3062   | Layout 1             | `c1dfe24ba7b0`  |
| 3052   | Layout 1             | `c1dfe24ba7b0`  |
| 3045   | Layout 1             | `c1dfe24ba7b0`  |
| 3037   | Layout 1             | `c1dfe24ba7b0`  |
| 3030   | Layout 1             | `c1dfe24ba7b0`  |
| 3021   | Layout 1             | `c1dfe24ba7b0`  |
| 3012   | Layout 1             | `c1dfe24ba7b0`  |
| 3002   | Layout 1             | `c1dfe24ba7b0`  |
| 2995   | Layout 1             | `c1dfe24ba7b0`  |
| 2987   | Layout 1             | `c1dfe24ba7b0`  |
| 2978   | Layout 1             | `c1dfe24ba7b0`  |
| 2970   | Layout 1             | `c1dfe24ba7b0`  |
| 2959   | Layout 1             | `c1dfe24ba7b0`  |
| 2951   | Layout 1             | `c1dfe24ba7b0`  |
| 2942   | Layout 1             | `c1dfe24ba7b0`  |
| 2935   | Layout 1             | `c1dfe24ba7b0`  |
| 2932   | Layout 1             | `c1dfe24ba7b0`  |
| 2923   | Layout 1             | `c1dfe24ba7b0`  |
| 2919   | Layout 1             | `c1dfe24ba7b0`  |
| 2907   | Layout 1             | `c1dfe24ba7b0`  |
| 2900   | Layout 1             | `c1dfe24ba7b0`  |
| 2891   | Layout 1             | `c1dfe24ba7b0`  |
| 2882   | Layout 1             | `c1dfe24ba7b0`  |
| 2872   | Layout 1             | `c1dfe24ba7b0`  |
| 2863   | Layout 1             | `c1dfe24ba7b0`  |
| 2855   | Layout 1             | `c1dfe24ba7b0`  |
| 2849   | Layout 1             | `c1dfe24ba7b0`  |
| 2844   | Layout 1             | `c1dfe24ba7b0`  |
| 2834   | Layout 1             | `c1dfe24ba7b0`  |
| 2825   | Layout 1             | `c1dfe24ba7b0`  |
| 2819   | Layout 1             | `c1dfe24ba7b0`  |
| 2811   | Layout 1             | `c1dfe24ba7b0`  |
| 2803   | Layout 1             | `c1dfe24ba7b0`  |
| 2794   | Layout 1             | `c1dfe24ba7b0`  |
| 2783   | Layout 1             | `c1dfe24ba7b0`  |
| 2774   | Layout 1             | `c1dfe24ba7b0`  |
| 2765   | Layout 1             | `c1dfe24ba7b0`  |
| 2756   | Layout 1             | `c1dfe24ba7b0`  |
| 2750   | Layout 1             | `c1dfe24ba7b0`  |
| 2743   | Layout 1             | `c1dfe24ba7b0`  |
| 2736   | Layout 1             | `c1dfe24ba7b0`  |
| 2726   | Layout 1             | `c1dfe24ba7b0`  |
| 2717   | Layout 1             | `c1dfe24ba7b0`  |
| 2709   | Layout 1             | `c1dfe24ba7b0`  |
| 2703   | No documented layout | `c1dfe24ba7b0`  |
| 2695   | No documented layout | `c1dfe24ba7b0`  |
| 2684   | No documented layout | `c1dfe24ba7b0`  |
| 2672   | No documented layout | `c1dfe24ba7b0`  |
| 2665   | No documented layout | `c1dfe24ba7b0`  |
| 2657   | No documented layout | `c1dfe24ba7b0`  |
| 2649   | No documented layout | `c1dfe24ba7b0`  |
| 2644   | No documented layout | `c1dfe24ba7b0`  |
| 2637   | No documented layout | `c1dfe24ba7b0`  |
| 2629   | No documented layout | `c1dfe24ba7b0`  |
| 2619   | No documented layout | `c1dfe24ba7b0`  |
| 2612   | No documented layout | `c1dfe24ba7b0`  |
| 2606   | No documented layout | `c1dfe24ba7b0`  |
| 2602   | No documented layout | `c1dfe24ba7b0`  |
| 2601   | No documented layout | `c1dfe24ba7b0`  |
| 2592   | No documented layout | `c1dfe24ba7b0`  |
| 2583   | No documented layout | `c1dfe24ba7b0`  |
| 2575   | No documented layout | `c1dfe24ba7b0`  |
| 2567   | No documented layout | `c1dfe24ba7b0`  |
| 2560   | No documented layout | `c1dfe24ba7b0`  |
| 2553   | No documented layout | `c1dfe24ba7b0`  |
| 2545   | No documented layout | `c1dfe24ba7b0`  |
| 2538   | No documented layout | `c1dfe24ba7b0`  |
| 2529   | No documented layout | `c1dfe24ba7b0`  |
| 2519   | No documented layout | `c1dfe24ba7b0`  |
| 2513   | No file              | `c1dfe24ba7b0`  |
| 2510   | No file              | `c1dfe24ba7b0`  |
| 2507   | No file              | `c1dfe24ba7b0`  |
| 2503   | No file              | `c1dfe24ba7b0`  |
| 2498   | No file              | `c1dfe24ba7b0`  |
| 2492   | No file              | `c1dfe24ba7b0`  |
| 2487   | No file              | `c1dfe24ba7b0`  |
| 2480   | No file              | `c1dfe24ba7b0`  |
| 2474   | No file              | `c1dfe24ba7b0`  |
| 2468   | No file              | `c1dfe24ba7b0`  |
| 2460   | No file              | `c1dfe24ba7b0`  |
| 2453   | No file              | `c1dfe24ba7b0`  |
| 2444   | No file              | `c1dfe24ba7b0`  |
| 2438   | No file              | `c1dfe24ba7b0`  |
| 2434   | No file              | `c1dfe24ba7b0`  |
| 2429   | No file              | `c1dfe24ba7b0`  |
| 2421   | No file              | `c1dfe24ba7b0`  |
| 2414   | No file              | `c1dfe24ba7b0`  |
| 2407   | No file              | `c1dfe24ba7b0`  |
| 2401   | No file              | `c1dfe24ba7b0`  |
| 2397   | No file              | `c1dfe24ba7b0`  |
| 2393   | No file              | `c1dfe24ba7b0`  |
| 2384   | No file              | `c1dfe24ba7b0`  |
| 2378   | No file              | `c1dfe24ba7b0`  |
| 2372   | No file              | `c1dfe24ba7b0`  |
| 2358   | No file              | `c1dfe24ba7b0`  |
| 2352   | No file              | `c1dfe24ba7b0`  |
| 2347   | No file              | `c1dfe24ba7b0`  |
| 2343   | No file              | `c1dfe24ba7b0`  |
| 2335   | No file              | `c1dfe24ba7b0`  |
| 2327   | No file              | `c1dfe24ba7b0`  |
| 2324   | No file              | `c1dfe24ba7b0`  |
| 2319   | No file              | `c1dfe24ba7b0`  |
| 2313   | No file              | `c1dfe24ba7b0`  |
| 2308   | No file              | `c1dfe24ba7b0`  |
| 2302   | No file              | `c1dfe24ba7b0`  |
| 2295   | No file              | `c1dfe24ba7b0`  |
| 2290   | No file              | `c1dfe24ba7b0`  |
| 2284   | No file              | `c1dfe24ba7b0`  |
| 2276   | No file              | `c1dfe24ba7b0`  |
| 2269   | No file              | `c1dfe24ba7b0`  |
| 2259   | No file              | `c1dfe24ba7b0`  |
| 2250   | No file              | `c1dfe24ba7b0`  |
| 2243   | No file              | `c1dfe24ba7b0`  |
| 2235   | No file              | `c1dfe24ba7b0`  |
| 2229   | No file              | `c1dfe24ba7b0`  |
| 2224   | No file              | `c1dfe24ba7b0`  |
| 2218   | No file              | `c1dfe24ba7b0`  |
| 2215   | No file              | `c1dfe24ba7b0`  |
| 2207   | No file              | `c1dfe24ba7b0`  |
| 2203   | No file              | `c1dfe24ba7b0`  |
| 2196   | No file              | `c1dfe24ba7b0`  |
| 2192   | No file              | `c1dfe24ba7b0`  |
| 2189   | No file              | `c1dfe24ba7b0`  |
| 2183   | No file              | `c1dfe24ba7b0`  |
| 2179   | No file              | `c1dfe24ba7b0`  |
| 2171   | No file              | `c1dfe24ba7b0`  |
| 2163   | No file              | `c1dfe24ba7b0`  |
| 2156   | No file              | `c1dfe24ba7b0`  |
| 2151   | No file              | `c1dfe24ba7b0`  |
| 2147   | No file              | `c1dfe24ba7b0`  |
| 2142   | No file              | `c1dfe24ba7b0`  |
| 2138   | No file              | `c1dfe24ba7b0`  |
| 2134   | No file              | `c1dfe24ba7b0`  |
| 2130   | No file              | `c1dfe24ba7b0`  |
| 2122   | No file              | `c1dfe24ba7b0`  |
| 2107   | No file              | `c1dfe24ba7b0`  |
| 2098   | No file              | `c1dfe24ba7b0`  |
| 2089   | No file              | `c1dfe24ba7b0`  |
| 2081   | No file              | `c1dfe24ba7b0`  |
| 2073   | No file              | `c1dfe24ba7b0`  |
| 2067   | No file              | `c1dfe24ba7b0`  |
| 2063   | No file              | `c1dfe24ba7b0`  |
| 2059   | No file              | `c1dfe24ba7b0`  |
| 2052   | No file              | `c1dfe24ba7b0`  |
| 2044   | No file              | `c1dfe24ba7b0`  |
| 2039   | No file              | `c1dfe24ba7b0`  |
| 2032   | No file              | `c1dfe24ba7b0`  |
| 2025   | No file              | `c1dfe24ba7b0`  |
| 2011   | No file              | `c1dfe24ba7b0`  |
| 2005   | No file              | `c1dfe24ba7b0`  |
| 2000   | No file              | `c1dfe24ba7b0`  |
| 1996   | No file              | `c1dfe24ba7b0`  |
| 1991   | No file              | `c1dfe24ba7b0`  |
| 1985   | No file              | `c1dfe24ba7b0`  |
| 1980   | No file              | `c1dfe24ba7b0`  |
| 1969   | No file              | `c1dfe24ba7b0`  |
| 1964   | No file              | `c1dfe24ba7b0`  |
| 1958   | No file              | `c1dfe24ba7b0`  |
| 1950   | No file              | `c1dfe24ba7b0`  |
| 1945   | No file              | `c1dfe24ba7b0`  |
| 1937   | No file              | `c1dfe24ba7b0`  |
| 1933   | No file              | `c1dfe24ba7b0`  |
| 1927   | No file              | `c1dfe24ba7b0`  |
| 1921   | No file              | `c1dfe24ba7b0`  |
| 1914   | No file              | `c1dfe24ba7b0`  |
| 1908   | No file              | `c1dfe24ba7b0`  |
| 1897   | No file              | `c1dfe24ba7b0`  |
| 1892   | No file              | `c1dfe24ba7b0`  |
| 1886   | No file              | `c1dfe24ba7b0`  |
| 1881   | No file              | `c1dfe24ba7b0`  |
| 1871   | No file              | `c1dfe24ba7b0`  |
| 1866   | No file              | `c1dfe24ba7b0`  |
| 1862   | No file              | `c1dfe24ba7b0`  |
| 1854   | No file              | `c1dfe24ba7b0`  |
| 1846   | No file              | `c1dfe24ba7b0`  |
| 1838   | No file              | `c1dfe24ba7b0`  |
| 1832   | No file              | `c1dfe24ba7b0`  |
| 1826   | No file              | `c1dfe24ba7b0`  |
| 1822   | No file              | `c1dfe24ba7b0`  |
| 1818   | No file              | `c1dfe24ba7b0`  |
| 1804   | No file              | `c1dfe24ba7b0`  |
| 1794   | No file              | `c1dfe24ba7b0`  |
| 1790   | No file              | `c1dfe24ba7b0`  |
| 1784   | No file              | `c1dfe24ba7b0`  |
| 1774   | No file              | `c1dfe24ba7b0`  |
| 1771   | No file              | `c1dfe24ba7b0`  |
| 1762   | No file              | `c1dfe24ba7b0`  |
| 1759   | No file              | `c1dfe24ba7b0`  |
| 1754   | No file              | `c1dfe24ba7b0`  |
| 1749   | No file              | `c1dfe24ba7b0`  |
| 1743   | No file              | `c1dfe24ba7b0`  |
| 1737   | No file              | `c1dfe24ba7b0`  |
| 1731   | No file              | `c1dfe24ba7b0`  |
| 1725   | No file              | `c1dfe24ba7b0`  |
| 1717   | No file              | `c1dfe24ba7b0`  |
| 1710   | No file              | `c1dfe24ba7b0`  |
| 1704   | No file              | `c1dfe24ba7b0`  |
| 1698   | No file              | `c1dfe24ba7b0`  |
| 1690   | No file              | `c1dfe24ba7b0`  |
| 1685   | No file              | `c1dfe24ba7b0`  |
| 1680   | No file              | `c1dfe24ba7b0`  |
| 1674   | No file              | `c1dfe24ba7b0`  |
| 1668   | No file              | `c1dfe24ba7b0`  |
| 1659   | No file              | `c1dfe24ba7b0`  |
| 1649   | No file              | `c1dfe24ba7b0`  |
| 1642   | No file              | `c1dfe24ba7b0`  |
| 1636   | No file              | `c1dfe24ba7b0`  |
| 1628   | No file              | `c1dfe24ba7b0`  |
| 1622   | No file              | `c1dfe24ba7b0`  |
| 1614   | No file              | `c1dfe24ba7b0`  |
| 1608   | No file              | `c1dfe24ba7b0`  |
| 1602   | No file              | `c1dfe24ba7b0`  |
| 1598   | No file              | `c1dfe24ba7b0`  |
| 1594   | No file              | `c1dfe24ba7b0`  |
| 1590   | No file              | `c1dfe24ba7b0`  |
| 1587   | No file              | `c1dfe24ba7b0`  |
| 1584   | No file              | `c1dfe24ba7b0`  |
| 1579   | No file              | `c1dfe24ba7b0`  |
| 1572   | No file              | `c1dfe24ba7b0`  |
| 1565   | No file              | `c1dfe24ba7b0`  |
| 1559   | No file              | `c1dfe24ba7b0`  |
| 1554   | No file              | `c1dfe24ba7b0`  |
| 1547   | No file              | `c1dfe24ba7b0`  |
| 1537   | No file              | `c1dfe24ba7b0`  |
| 1529   | No file              | `c1dfe24ba7b0`  |
| 1524   | No file              | `c1dfe24ba7b0`  |
| 1519   | No file              | `c1dfe24ba7b0`  |
| 1509   | No file              | `c1dfe24ba7b0`  |
| 1506   | No file              | `c1dfe24ba7b0`  |
| 1504   | No file              | `c1dfe24ba7b0`  |
| 1500   | No file              | `c1dfe24ba7b0`  |
| 1493   | No file              | `c1dfe24ba7b0`  |
| 1489   | No file              | `c1dfe24ba7b0`  |
| 1485   | No file              | `c1dfe24ba7b0`  |
| 1481   | No file              | `c1dfe24ba7b0`  |
| 1474   | No file              | `c1dfe24ba7b0`  |
| 1466   | No file              | `c1dfe24ba7b0`  |
| 1462   | No file              | `c1dfe24ba7b0`  |
| 1459   | No file              | `c1dfe24ba7b0`  |
| 1453   | No file              | `c1dfe24ba7b0`  |
| 1450   | No file              | `c1dfe24ba7b0`  |
| 1445   | No file              | `c1dfe24ba7b0`  |
| 1439   | No file              | `c1dfe24ba7b0`  |
| 1433   | No file              | `c1dfe24ba7b0`  |
| 1430   | No file              | `c1dfe24ba7b0`  |
| 1426   | No file              | `c1dfe24ba7b0`  |
| 1421   | No file              | `c1dfe24ba7b0`  |
| 1417   | No file              | `c1dfe24ba7b0`  |
| 1416   | No file              | `c1dfe24ba7b0`  |
| 1409   | No file              | `c1dfe24ba7b0`  |
| 1405   | No file              | `c1dfe24ba7b0`  |
| 1401   | No file              | `c1dfe24ba7b0`  |
| 1396   | No file              | `c1dfe24ba7b0`  |
| 1391   | No file              | `c1dfe24ba7b0`  |
| 1390   | No file              | `c1dfe24ba7b0`  |
| 1386   | No file              | `c1dfe24ba7b0`  |
| 1381   | No file              | `c1dfe24ba7b0`  |
| 1379   | No file              | `c1dfe24ba7b0`  |
| 1372   | No file              | `c1dfe24ba7b0`  |
| 1366   | No file              | `c1dfe24ba7b0`  |
| 1364   | No file              | `c1dfe24ba7b0`  |
| 1363   | No file              | `c1dfe24ba7b0`  |
| 1360   | No file              | `c1dfe24ba7b0`  |
| 1358   | No file              | `c1dfe24ba7b0`  |
| 1355   | No file              | `c1dfe24ba7b0`  |
| 1351   | No file              | `c1dfe24ba7b0`  |
| 1348   | No file              | `c1dfe24ba7b0`  |
| 1346   | No file              | `c1dfe24ba7b0`  |
| 1341   | No file              | `c1dfe24ba7b0`  |
| 1340   | No file              | `c1dfe24ba7b0`  |
| 1338   | No file              | `c1dfe24ba7b0`  |
| 1335   | No file              | `c1dfe24ba7b0`  |
| 1333   | No file              | `c1dfe24ba7b0`  |
| 1329   | No file              | `c1dfe24ba7b0`  |
| 1327   | No file              | `c1dfe24ba7b0`  |
| 1324   | No file              | `c1dfe24ba7b0`  |
| 1321   | No file              | `c1dfe24ba7b0`  |
| 1319   | No file              | `c1dfe24ba7b0`  |
| 1318   | No file              | `c1dfe24ba7b0`  |
| 1316   | No file              | `c1dfe24ba7b0`  |
| 1313   | No file              | `c1dfe24ba7b0`  |
| 1311   | No file              | `c1dfe24ba7b0`  |
| 1309   | No file              | `c1dfe24ba7b0`  |
| 1304   | No file              | `c1dfe24ba7b0`  |
| 1292   | No file              | `c1dfe24ba7b0`  |
| 1286   | No file              | `c1dfe24ba7b0`  |
| 1280   | No file              | `c1dfe24ba7b0`  |
| 1276   | No file              | `c1dfe24ba7b0`  |
| 1267   | No file              | `c1dfe24ba7b0`  |
| 1261   | No file              | `c1dfe24ba7b0`  |
| 1256   | No file              | `c1dfe24ba7b0`  |
| 1250   | No file              | `c1dfe24ba7b0`  |
| 1246   | No file              | `c1dfe24ba7b0`  |
| 1239   | No file              | `c1dfe24ba7b0`  |
| 1230   | No file              | `c1dfe24ba7b0`  |
| 1226   | No file              | `c1dfe24ba7b0`  |
| 1220   | No file              | `c1dfe24ba7b0`  |
| 1217   | No file              | `c1dfe24ba7b0`  |
| 1211   | No file              | `c1dfe24ba7b0`  |
| 1210   | No file              | `c1dfe24ba7b0`  |
| 1208   | No file              | `c1dfe24ba7b0`  |
| 1203   | No file              | `c1dfe24ba7b0`  |
| 1197   | No file              | `c1dfe24ba7b0`  |
| 1194   | No file              | `c1dfe24ba7b0`  |
| 1192   | No file              | `c1dfe24ba7b0`  |
| 1187   | No file              | `c1dfe24ba7b0`  |
| 1183   | No file              | `c1dfe24ba7b0`  |
| 1177   | No file              | `c1dfe24ba7b0`  |
| 1173   | No file              | `c1dfe24ba7b0`  |
| 1167   | No file              | `c1dfe24ba7b0`  |
| 1164   | No file              | `c1dfe24ba7b0`  |
| 1156   | No file              | `c1dfe24ba7b0`  |
| 1149   | No file              | `c1dfe24ba7b0`  |
| 1144   | No file              | `c1dfe24ba7b0`  |
| 1137   | No file              | `c1dfe24ba7b0`  |
| 1132   | No file              | `c1dfe24ba7b0`  |
| 1127   | No file              | `c1dfe24ba7b0`  |
| 1122   | No file              | `c1dfe24ba7b0`  |
| 1118   | No file              | `c1dfe24ba7b0`  |
| 1114   | No file              | `c1dfe24ba7b0`  |
| 1109   | No file              | `c1dfe24ba7b0`  |
| 1102   | No file              | `c1dfe24ba7b0`  |
| 1096   | No file              | `c1dfe24ba7b0`  |
| 1088   | No file              | `c1dfe24ba7b0`  |
| 1081   | No file              | `c1dfe24ba7b0`  |
| 1076   | No file              | `c1dfe24ba7b0`  |
| 1069   | No file              | `c1dfe24ba7b0`  |
| 1064   | No file              | `c1dfe24ba7b0`  |
| 1058   | No file              | `c1dfe24ba7b0`  |
| 1051   | No file              | `c1dfe24ba7b0`  |
| 1044   | No file              | `c1dfe24ba7b0`  |
| 1036   | No file              | `c1dfe24ba7b0`  |
| 1026   | No file              | `c1dfe24ba7b0`  |
| 1016   | No file              | `c1dfe24ba7b0`  |
| 1009   | No file              | `c1dfe24ba7b0`  |
| 1005   | No file              | `c1dfe24ba7b0`  |
| 1000   | No file              | `c1dfe24ba7b0`  |
| 998    | No file              | `c1dfe24ba7b0`  |
| 990    | No file              | `c1dfe24ba7b0`  |
| 979    | No file              | `c1dfe24ba7b0`  |
| 972    | No file              | `c1dfe24ba7b0`  |
| 963    | No file              | `c1dfe24ba7b0`  |
| 955    | No file              | `c1dfe24ba7b0`  |
| 946    | No file              | `c1dfe24ba7b0`  |
| 938    | No file              | `c1dfe24ba7b0`  |
| 927    | No file              | `c1dfe24ba7b0`  |
| 911    | No file              | `c1dfe24ba7b0`  |
| 904    | No file              | `c1dfe24ba7b0`  |
| 899    | No file              | `c1dfe24ba7b0`  |
| 894    | No file              | `c1dfe24ba7b0`  |
| 885    | No file              | `c1dfe24ba7b0`  |
| 879    | No file              | `c1dfe24ba7b0`  |
| 872    | No file              | `c1dfe24ba7b0`  |
| 864    | No file              | `c1dfe24ba7b0`  |
| 855    | No file              | `c1dfe24ba7b0`  |
| 853    | No file              | `c1dfe24ba7b0`  |
| 845    | No file              | `c1dfe24ba7b0`  |
| 837    | No file              | `c1dfe24ba7b0`  |
| 829    | No file              | `c1dfe24ba7b0`  |
| 822    | No file              | `c1dfe24ba7b0`  |
| 814    | No file              | `c1dfe24ba7b0`  |
| 805    | No file              | `c1dfe24ba7b0`  |
| 794    | No file              | `c1dfe24ba7b0`  |
| 787    | No file              | `c1dfe24ba7b0`  |
| 780    | No file              | `c1dfe24ba7b0`  |
| 771    | No file              | `c1dfe24ba7b0`  |
| 760    | No file              | `c1dfe24ba7b0`  |
| 748    | No file              | `c1dfe24ba7b0`  |
| 741    | No file              | `c1dfe24ba7b0`  |
| 736    | No file              | `c1dfe24ba7b0`  |
| 731    | No file              | `c1dfe24ba7b0`  |
| 723    | No file              | `c1dfe24ba7b0`  |
| 711    | No file              | `c1dfe24ba7b0`  |
| 707    | No file              | `c1dfe24ba7b0`  |
| 697    | No file              | `c1dfe24ba7b0`  |
| 689    | No file              | `c1dfe24ba7b0`  |
| 683    | No file              | `c1dfe24ba7b0`  |
| 678    | No file              | `c1dfe24ba7b0`  |
| 670    | No file              | `c1dfe24ba7b0`  |
| 661    | No file              | `c1dfe24ba7b0`  |
| 656    | No file              | `c1dfe24ba7b0`  |
| 652    | No file              | `c1dfe24ba7b0`  |
| 643    | No file              | `c1dfe24ba7b0`  |
| 637    | No file              | `c1dfe24ba7b0`  |
| 630    | No file              | `c1dfe24ba7b0`  |
| 627    | No file              | `c1dfe24ba7b0`  |
| 621    | No file              | `c1dfe24ba7b0`  |
| 617    | No file              | `c1dfe24ba7b0`  |
| 615    | No file              | `c1dfe24ba7b0`  |
| 606    | No file              | `c1dfe24ba7b0`  |
| 599    | No file              | `c1dfe24ba7b0`  |
| 592    | No file              | `c1dfe24ba7b0`  |
| 586    | No file              | `c1dfe24ba7b0`  |
| 577    | No file              | `c1dfe24ba7b0`  |
| 569    | No file              | `c1dfe24ba7b0`  |
| 561    | No file              | `c1dfe24ba7b0`  |
| 554    | No file              | `c1dfe24ba7b0`  |
| 542    | No file              | `c1dfe24ba7b0`  |
| 532    | No file              | `c1dfe24ba7b0`  |
| 531    | No file              | `c1dfe24ba7b0`  |
| 526    | No file              | `c1dfe24ba7b0`  |
| 521    | No file              | `c1dfe24ba7b0`  |
| 517    | No file              | `c1dfe24ba7b0`  |
| 510    | No file              | `c1dfe24ba7b0`  |
| 508    | No file              | `c1dfe24ba7b0`  |
| 504    | No file              | `c1dfe24ba7b0`  |
| 497    | No file              | `c1dfe24ba7b0`  |
| 491    | No file              | `c1dfe24ba7b0`  |
| 485    | No file              | `c1dfe24ba7b0`  |
| 478    | No file              | `c1dfe24ba7b0`  |
| 472    | No file              | `c1dfe24ba7b0`  |
| 466    | No file              | `c1dfe24ba7b0`  |
| 457    | No file              | `c1dfe24ba7b0`  |
| 452    | No file              | `c1dfe24ba7b0`  |
| 449    | No file              | `c1dfe24ba7b0`  |
| 435    | No file              | `c1dfe24ba7b0`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                         |
| --------------------- | -------- | ---------------------------- |
| `languagedata_en.loc` | Optional | Territory names, LOC type 12 |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field        | Notes                                                |
| ------------------- | -------------- | ------------ | ---------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                         |
| `+0x04`             | u32            | row_count    | Number of rows, one per territory group              |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                                 |
| `rows+0x00`         | String Table   | string_table | See String Table                                     |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends        |
| `string_table+0x04` | u32            | zero         | Always `0`                                           |

### Row (variable: 224 bytes + start days and skills)

Values in the Notes are those of the three rows of client 3537, in
order.

| Offset                | Type                          | Field                        | Notes                                                                       |
| --------------------- | ----------------------------- | ---------------------------- | --------------------------------------------------------------------------- |
| `+0x00`               | u16                           | territory_key_1              | `territoryinfo.bss` key, LOC type 12 name: `0`, `2`, `4`                     |
| `+0x02`               | u16                           | territory_key_2              | `1`, `11`, `12`                                                              |
| `+0x04`               | u16                           | console_territory_key        | The territory console shows: `1`, `11`, `12`                                |
| `+0x06`               | u16                           | unknown_06                   | `14`, `4`, `4`                                                               |
| `+0x08`               | f32                           | hp_limit                     | `6500`, `100000000`, `11000`. See Stat Limits                                |
| `+0x0C`               | f32                           | ap_limit                     | `395`, `9999`, `680`                                                         |
| `+0x10`               | f32                           | dr_limit                     | Damage reduction: `335`, `9999`, `530`                                       |
| `+0x14`               | f32                           | unknown_14                   | `270`, FLT_MAX, `309`; with `unknown_18` the AP+DP limit, see Stat Limits     |
| `+0x18`               | f32                           | unknown_18                   | `346`, FLT_MAX, `411`                                                        |
| `+0x1C`               | f32                           | accuracy_limit               | `650`, `9999`, `820`                                                         |
| `+0x20`               | f32                           | evasion_limit                | `738`, `9999`, `908`                                                         |
| `+0x24`               | u32                           | dr_rate_limit                | Damage reduction rate, `1000000` = 100%: `200000`, `1000000`, `300000`       |
| `+0x28`               | u32                           | unknown_28                   | `0`, `1000000`, `0`                                                          |
| `+0x2C`               | u32                           | unknown_2c                   | `0`, `1000000`, `0`                                                          |
| `+0x30`               | u32                           | unknown_30                   | `0` on every row                                                             |
| `+0x34`               | f32                           | unknown_34                   | Equals `ap_limit` on every row                                               |
| `+0x38`               | f32                           | unknown_38                   | Equals `ap_limit` on every row                                               |
| `+0x3C`               | f32                           | unknown_3c                   | `100000000` on every row                                                     |
| `+0x40`               | u32                           | unknown_40                   | `300000`, `1000000`, `1000000`; the next three equal it on every row         |
| `+0x44`               | u32                           | unknown_44                   |                                                                              |
| `+0x48`               | u32                           | unknown_48                   |                                                                              |
| `+0x4C`               | u32                           | unknown_4c                   |                                                                              |
| `+0x50`               | u16                           | unknown_50                   | `0`, `1`, `2`, the row index                                                 |
| `+0x52`               | u16                           | unknown_52                   | `3` on every row                                                             |
| `+0x54`               | u16                           | unknown_54                   | `2` on every row                                                             |
| `+0x56`               | u16                           | unknown_56                   | `1` on every row                                                             |
| `+0x58`               | u16                           | unknown_58                   | `2` on every row                                                             |
| `+0x5A`               | u16                           | unknown_5a                   | `1` on every row                                                             |
| `+0x5C`               | u16                           | unknown_5c                   | `1` on every row                                                             |
| `+0x5E`               | u16                           | unknown_5e                   | `10` on every row                                                            |
| `+0x60`               | u16                           | unknown_60                   | `1` on every row                                                             |
| `+0x62`               | u32                           | unknown_62                   | `10000` on every row                                                         |
| `+0x66`               | u32                           | unknown_66                   | `0` on every row                                                             |
| `+0x6A`               | u32                           | unknown_6a                   | `30000` on every row                                                         |
| `+0x6E`               | u32                           | unknown_6e                   | `0` on every row                                                             |
| `+0x72`               | u16                           | limit_member_count_sunday    | Most participants on a Sunday node war: `30`, `75`, `50`                     |
| `+0x74`               | u16                           | limit_member_count_monday    | `25`, `55`, `40`                                                             |
| `+0x76`               | u16                           | limit_member_count_tuesday   | `30`, `55`, `40`                                                             |
| `+0x78`               | u16                           | limit_member_count_wednesday | `25`, `75`, `40`                                                             |
| `+0x7A`               | u16                           | limit_member_count_thursday  | `30`, `55`, `40`                                                             |
| `+0x7C`               | u16                           | limit_member_count_friday    | `25`, `75`, `50`                                                             |
| `+0x7E`               | u32                           | start_day_count              | Number of `start_days`                                                       |
| `+0x82`               | u32[start_day_count]          | start_days                   | `CppEnums.VillageSiegeType` days; `0` to `5` (Sunday to Friday) on every row |
| `start_days+0x00`     | u8                            | unknown_start_days_00        | `2`, `4`, `3`: `minor_siege_tier` plus 2 on every row                        |
| `start_days+0x01`     | f32                           | territory_1_icon_x           | Map icon of `territory_key_1`: `630`, `430`, `1110`                          |
| `start_days+0x05`     | f32                           | territory_1_icon_y           | `270`, `410`, `220`                                                          |
| `start_days+0x09`     | f32                           | territory_2_icon_x           | Map icon of `territory_key_2`: `660`, `840`, `950`                           |
| `start_days+0x0D`     | f32                           | territory_2_icon_y           | `390`, `420`, `80`                                                           |
| `start_days+0x11`     | u32                           | unknown_start_days_11        | `200000` on the first row, `0x7FFFFFFF` on the others                        |
| `start_days+0x15`     | u32                           | unknown_start_days_15        | `0x7FFFFFFF` on every row                                                    |
| `start_days+0x19`     | u32                           | unknown_start_days_19        | As `unknown_start_days_11`                                                   |
| `start_days+0x1D`     | u32                           | unknown_start_days_1d        | As `unknown_start_days_15`                                                   |
| `start_days+0x21`     | u32                           | unknown_start_days_21        | As `unknown_start_days_11`                                                   |
| `start_days+0x25`     | u32                           | unknown_start_days_25        | As `unknown_start_days_15`                                                   |
| `start_days+0x29`     | u32                           | unknown_start_days_29        | As `unknown_start_days_11`                                                   |
| `start_days+0x2D`     | u32                           | unknown_start_days_2d        | As `unknown_start_days_15`                                                   |
| `start_days+0x31`     | u32                           | unknown_start_days_31        | As `unknown_start_days_11`                                                   |
| `start_days+0x35`     | u32                           | unknown_start_days_35        | As `unknown_start_days_15`                                                   |
| `start_days+0x39`     | u32                           | unknown_start_days_39        | As `unknown_start_days_11`                                                   |
| `start_days+0x3D`     | u32                           | unknown_start_days_3d        | As `unknown_start_days_15`                                                   |
| `start_days+0x41`     | u32                           | unknown_start_days_41        | `200000`, `1000000`, `1000000`                                               |
| `start_days+0x45`     | u32                           | unknown_start_days_45        | `200000`, `0x7FFFFFFF`, `0x7FFFFFFF`                                         |
| `start_days+0x49`     | f32                           | hp_recovery_limit            | `5`, `0`, `0`                                                                |
| `start_days+0x4D`     | u32                           | unknown_start_days_4d        | `10000`, `0`, `0`                                                            |
| `start_days+0x51`     | u32                           | unknown_start_days_51        | `15`, `0`, `0`                                                               |
| `start_days+0x55`     | u32                           | stamina_limit                | `2100`, `0`, `0`                                                             |
| `start_days+0x59`     | u32                           | unknown_skill_no_count       | Number of `unknown_skill_nos`: `18`, `0`, `0`                                |
| `start_days+0x5D`     | u16[unknown_skill_no_count]   | unknown_skill_nos            | Skill numbers, LOC type 10 names. See Notes                                  |
| `unknown_skill_nos+0x00` | u8                         | minor_siege_tier             | `__eMinorSiegeTierType`: `0` Tier1, `2` Unlimited, `1` Tier2. See Field Names |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 2

A Row ends with its skill list: there is no `minor_siege_tier`. Only the
Row differs from Layout 3. Client 3482 stores the capped second set of
limits in the Calpheon and Ulukita row and lifts them for Valencia and
Outer Edania (see Stat Limits).

### Row (variable: 223 bytes + start days and skills)

| Offset                | Type                          | Field                        | Notes |
| --------------------- | ----------------------------- | ---------------------------- | ----- |
| `+0x00`               | u16                           | territory_key_1              |       |
| `+0x02`               | u16                           | territory_key_2              |       |
| `+0x04`               | u16                           | console_territory_key        |       |
| `+0x06`               | u16                           | unknown_06                   | `14`, `3`, `3` on client 3482 |
| `+0x08`               | f32                           | hp_limit                     |       |
| `+0x0C`               | f32                           | ap_limit                     |       |
| `+0x10`               | f32                           | dr_limit                     |       |
| `+0x14`               | f32                           | unknown_14                   |       |
| `+0x18`               | f32                           | unknown_18                   |       |
| `+0x1C`               | f32                           | accuracy_limit               |       |
| `+0x20`               | f32                           | evasion_limit                |       |
| `+0x24`               | u32                           | dr_rate_limit                |       |
| `+0x28`               | u32                           | unknown_28                   |       |
| `+0x2C`               | u32                           | unknown_2c                   |       |
| `+0x30`               | u32                           | unknown_30                   |       |
| `+0x34`               | f32                           | unknown_34                   |       |
| `+0x38`               | f32                           | unknown_38                   |       |
| `+0x3C`               | f32                           | unknown_3c                   |       |
| `+0x40`               | u32                           | unknown_40                   |       |
| `+0x44`               | u32                           | unknown_44                   |       |
| `+0x48`               | u32                           | unknown_48                   |       |
| `+0x4C`               | u32                           | unknown_4c                   |       |
| `+0x50`               | u16                           | unknown_50                   |       |
| `+0x52`               | u16                           | unknown_52                   |       |
| `+0x54`               | u16                           | unknown_54                   |       |
| `+0x56`               | u16                           | unknown_56                   |       |
| `+0x58`               | u16                           | unknown_58                   |       |
| `+0x5A`               | u16                           | unknown_5a                   |       |
| `+0x5C`               | u16                           | unknown_5c                   |       |
| `+0x5E`               | u16                           | unknown_5e                   |       |
| `+0x60`               | u16                           | unknown_60                   |       |
| `+0x62`               | u32                           | unknown_62                   |       |
| `+0x66`               | u32                           | unknown_66                   |       |
| `+0x6A`               | u32                           | unknown_6a                   |       |
| `+0x6E`               | u32                           | unknown_6e                   |       |
| `+0x72`               | u16                           | limit_member_count_sunday    | `30`, `50`, `75` on client 3482 |
| `+0x74`               | u16                           | limit_member_count_monday    |       |
| `+0x76`               | u16                           | limit_member_count_tuesday   |       |
| `+0x78`               | u16                           | limit_member_count_wednesday |       |
| `+0x7A`               | u16                           | limit_member_count_thursday  |       |
| `+0x7C`               | u16                           | limit_member_count_friday    |       |
| `+0x7E`               | u32                           | start_day_count              |       |
| `+0x82`               | u32[start_day_count]          | start_days                   |       |
| `start_days+0x00`     | u8                            | unknown_start_days_00        | `2`, `3`, `4` on client 3482 |
| `start_days+0x01`     | f32                           | territory_1_icon_x           |       |
| `start_days+0x05`     | f32                           | territory_1_icon_y           |       |
| `start_days+0x09`     | f32                           | territory_2_icon_x           |       |
| `start_days+0x0D`     | f32                           | territory_2_icon_y           |       |
| `start_days+0x11`     | u32                           | unknown_start_days_11        |       |
| `start_days+0x15`     | u32                           | unknown_start_days_15        |       |
| `start_days+0x19`     | u32                           | unknown_start_days_19        |       |
| `start_days+0x1D`     | u32                           | unknown_start_days_1d        |       |
| `start_days+0x21`     | u32                           | unknown_start_days_21        |       |
| `start_days+0x25`     | u32                           | unknown_start_days_25        |       |
| `start_days+0x29`     | u32                           | unknown_start_days_29        |       |
| `start_days+0x2D`     | u32                           | unknown_start_days_2d        |       |
| `start_days+0x31`     | u32                           | unknown_start_days_31        |       |
| `start_days+0x35`     | u32                           | unknown_start_days_35        |       |
| `start_days+0x39`     | u32                           | unknown_start_days_39        |       |
| `start_days+0x3D`     | u32                           | unknown_start_days_3d        |       |
| `start_days+0x41`     | u32                           | unknown_start_days_41        |       |
| `start_days+0x45`     | u32                           | unknown_start_days_45        |       |
| `start_days+0x49`     | f32                           | hp_recovery_limit            |       |
| `start_days+0x4D`     | u32                           | unknown_start_days_4d        |       |
| `start_days+0x51`     | u32                           | unknown_start_days_51        |       |
| `start_days+0x55`     | u32                           | stamina_limit                |       |
| `start_days+0x59`     | u32                           | unknown_skill_no_count       |       |
| `start_days+0x5D`     | u16[unknown_skill_no_count]   | unknown_skill_nos            |       |

## Layout 1

### Row (variable: 131 bytes + start days)

| Offset            | Type                 | Field                        | Notes |
| ----------------- | -------------------- | ---------------------------- | ----- |
| `+0x00`           | u16                  | territory_key_1              |       |
| `+0x02`           | u16                  | territory_key_2              |       |
| `+0x04`           | u16                  | console_territory_key        |       |
| `+0x06`           | u16                  | unknown_06                   |       |
| `+0x08`           | f32                  | hp_limit                     |       |
| `+0x0C`           | f32                  | ap_limit                     |       |
| `+0x10`           | f32                  | dr_limit                     |       |
| `+0x14`           | f32                  | unknown_14                   |       |
| `+0x18`           | f32                  | unknown_18                   |       |
| `+0x1C`           | f32                  | accuracy_limit               |       |
| `+0x20`           | f32                  | evasion_limit                |       |
| `+0x24`           | u32                  | dr_rate_limit                |       |
| `+0x28`           | u32                  | unknown_28                   |       |
| `+0x2C`           | u32                  | unknown_2c                   |       |
| `+0x30`           | u32                  | unknown_30                   |       |
| `+0x34`           | f32                  | unknown_34                   |       |
| `+0x38`           | f32                  | unknown_38                   |       |
| `+0x3C`           | f32                  | unknown_3c                   |       |
| `+0x40`           | u32                  | unknown_40                   |       |
| `+0x44`           | u32                  | unknown_44                   |       |
| `+0x48`           | u32                  | unknown_48                   |       |
| `+0x4C`           | u32                  | unknown_4c                   |       |
| `+0x50`           | u16                  | unknown_50                   |       |
| `+0x52`           | u16                  | unknown_52                   |       |
| `+0x54`           | u16                  | unknown_54                   |       |
| `+0x56`           | u16                  | unknown_56                   |       |
| `+0x58`           | u16                  | unknown_58                   |       |
| `+0x5A`           | u16                  | unknown_5a                   |       |
| `+0x5C`           | u16                  | unknown_5c                   |       |
| `+0x5E`           | u16                  | unknown_5e                   |       |
| `+0x60`           | u16                  | unknown_60                   |       |
| `+0x62`           | u32                  | unknown_62                   |       |
| `+0x66`           | u32                  | unknown_66                   |       |
| `+0x6A`           | u32                  | unknown_6a                   |       |
| `+0x6E`           | u32                  | unknown_6e                   |       |
| `+0x72`           | u16                  | limit_member_count_sunday    |       |
| `+0x74`           | u16                  | limit_member_count_monday    |       |
| `+0x76`           | u16                  | limit_member_count_tuesday   |       |
| `+0x78`           | u16                  | limit_member_count_wednesday |       |
| `+0x7A`           | u16                  | limit_member_count_thursday  |       |
| `+0x7C`           | u16                  | limit_member_count_friday    |       |
| `+0x7E`           | u32                  | start_day_count              |       |
| `+0x82`           | u32[start_day_count] | start_days                   |       |
| `start_days+0x00` | u8                   | unknown_start_days_00        |       |

## Stat Limits

The limit block, matched against the node tooltips the
[`regioninfo.bss`](regioninfo_bss.md) Notes record from my game. The
columns follow `minor_siege_tier`: Tier1 is the Balenos and Serendia row on
clients 3482 and 3537. Client 3482 gives the Tier2 limits to Calpheon and
Ulukita and none to Valencia and Outer Edania; client 3537 swaps the two
pairs, and the Valencia and Outer Edania row stores tier `1` (Tier2).

| Field            | Tier1             | Tier2             | Unlimited              | Tooltip                                                         |
| ---------------- | ----------------- | ----------------- | ---------------------- | --------------------------------------------------------------- |
| `hp_limit`       | 6500              | 11000             | 100000000              | HP 6,500 on occupation nodes, 11,000 on Calpheon and Ulukita    |
| `ap_limit`       | 395               | 680               | 9999                   | AP 395 on occupation nodes, 680 at Trina Fort and City of the Dead |
| `dr_limit`       | 335               | 530               | 9999                   | Damage reduction 335 and 530                                    |
| `accuracy_limit` | 650               | 820               | 9999                   | Accuracy 650 and 820                                            |
| `evasion_limit`  | 738               | 908               | 9999                   | Evasion 738 and 908                                             |
| `dr_rate_limit`  | 200000            | 300000            | 1000000                | Damage reduction rate 20% and 30%                               |
| `hp_recovery_limit` | 5              | 0                 | 0                      | HP recovery 5 on occupation nodes                               |
| `stamina_limit`  | 2100              | 0                 | 0                      | Stamina 2,100 on occupation nodes                               |

`unknown_14` and `unknown_18` sum to the "Stats (AP+DP) Limit: {sum}"
line (`LUA_VILLAGESIEGE_LIMITVALUE`) the node war menu prints from
`_siegeMaxDDForUI + _siegeMaxPVForUI`: `616` for Tier1, `720` for Tier2
(the gear limit the `regioninfo.bss` Notes give for the Calpheon and
Ulukita nodes, Tier2 on client 3482), and FLT_MAX for Unlimited, where
`isUnlimitedDDPV()` prints "No Stat Limit".

## Field Names

The table is newer than client 1784: the file is not in its archives and no
sheet of the version 1784 server datasheets has `TerritoryOption` in its
name. The names come from the Lua of client 3482 and the node tooltips:

| Field                                   | Source                                                          |
| --------------------------------------- | --------------------------------------------------------------- |
| `territory_key_1`, `territory_key_2`, `console_territory_key` | `getTerritoryKey1Raw()`, `getTerritoryKey2Raw()`, `getConsoleTerritoryKeyRaw()`; each pair is one row of `_eTerritoryKeyRaw` pairs the Lua draws as flags, and the console key always equals one of the two |
| `limit_member_count_*`, `start_days`    | `getLimitMemberCount(day)`, `getStartDayListCount()`, `getStartDay(index)`, as in `oceansiegeterritoryoption.bss` |
| `hp_limit` to `stamina_limit`           | See Stat Limits; each value matches its tooltip line on both capped rows, or on the occupation row for HP recovery and stamina |
| `territory_1_icon_x` to `territory_2_icon_y` | `_territory1IconPos.x`, `.y` and `_territory2IconPos.x`, `.y`, which `panel_window_villagesiegemenu_all_1.luac` passes to `SetPosXY` for the two territory icons under `_ContentsGroup_SiegeRenewal2026`; the four f32 are the only x, y pairs in the row and are whole tens inside the map panel |
| `minor_siege_tier`                      | Client 3537 [`panel_window_villagesiegemenu_all_1.luac`](../lua/panel_window_villagesiegemenu_all_1_luac.md) fetches one row per `__eMinorSiegeTierType` with `ToClient_GetSiegeTerritoryOptionStaticStatusWrapperByMinorSiegeTier(tier)` and draws tier N with its `Static_Flag_N_*` controls, Tier1 as `0`, Tier2 as `1` and Unlimited as `2`. The byte arrives on the same client, holds `0`, `1` and `2` once each, and the row with FLT_MAX in `unknown_14` and `unknown_18` (`isUnlimitedDDPV()`) holds `2` |

## Notes

- Client 3537 moves the capped Tier2 limits and participant counts from
  the Calpheon and Ulukita row to the Valencia and Outer Edania row, and
  `unknown_06` of both rows from `3` to `4`; the icon positions stay with
  their territories.
- Client 3474 has the same file as client 3482. Clients 2765 to 3251
  use Layout 1 (485 bytes): the rows stop after `unknown_start_days_00`,
  with no icon positions, tail values or skills. Client 2519 has a
  shorter row (428 bytes) that no layout here reads yet.
- `unknown_skill_nos` on the Balenos and Serendia row are the skills
  `10189` to `10194` (Blessing of Taebaek and its PRI to PEN levels) and
  `10206` to `10217` (Blessing of Asadal and Fury of Asadal with theirs).
- The tooltip of an occupation node lists 20% for critical hit rate and
  damage and for back, down and air attack damage, Black Spirit's Rage
  100% and its recovery 0.15%. The first row's twelve
  `unknown_start_days_11` to `_3d` hold six `200000` (20%) values, and
  `unknown_start_days_4d` (`10000`) and `_51` (`15`) read as 100% and
  0.15% on a 10,000 = 100% scale; which value is which line is open.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in
  `_bss/pabr_values/siege_tables.py`: the three territory keys with their
  names, the named limits, the six day limits, the battle days by name,
  the icon positions and the node war tier by its enum name. The
  tier is empty on Layout 2, and on Layout 1 so are the icon positions and
  the HP recovery and stamina limits.

## Open Questions

### Which of the AP+DP Pair Is AP

`unknown_14` and `unknown_18` are `_siegeMaxDDForUI` and
`_siegeMaxPVForUI`, but the Lua only prints their sum. The smaller value
comes first on both capped rows (`270, 346` and `309, 411` on client 3537), as AP comes
before damage reduction in `ap_limit` and `dr_limit`; no source shows
the two apart.

### The Tail Values

What `unknown_start_days_11` to `unknown_start_days_51` limit: the six
pairs of `200000` and `0x7FFFFFFF`, the two values after them and the
`10000` and `15` before the stamina (see Notes), and why the other two
rows leave them unlimited.

### The Skill List

What the game does with `unknown_skill_nos` in Balenos and Serendia node
wars, which list the Taebaek and Asadal skills, and whether it turns them
off there.

### The u16 Block

`unknown_06` (`14`, `4`, `4` on client 3537, `14`, `3`, `3` on client
3482, `13` on client 3251), `unknown_50` to `unknown_60` and
`unknown_start_days_00` (`2`, `4`, `3` on client 3537, `minor_siege_tier`
plus 2 on every row; `2`, `3`, `4` on client 3482, where the limits put the
rows in the order Tier1, Tier2, Unlimited, so it is the tier plus 2 there
too). `unknown_50` may be the `_groupNo` the client 3537 Lua reads (see
[`panel_window_villagesiegemenu_all_1_luac.md`](../lua/panel_window_villagesiegemenu_all_1_luac.md)),
but it equals the row index on all 14 clients I read (2709, 2765, 2834,
2907, 2987, 3062, 3133, 3203, 3251, 3293, 3402, 3458, 3482 and 3537), so
the data cannot tell the two apart. `unknown_52`
(`3`) may be the 3 war heroes the occupation tooltip shows, which
[`siegemercenarylimitcount.bss`](siegemercenarylimitcount_bss.md) also
lists.
