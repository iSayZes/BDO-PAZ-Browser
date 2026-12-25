# `charactertrigger.bss` Format

## Purpose

The trigger objects: per row a character that runs a trigger script, the
type that says when the script runs, the script's class name and whether
the client keeps the object when the player moves away from it. The
scripts are the XML files `character/triggerscript/<name>.trigger` (lower
case), which summon characters when a condition holds. On client 1784 the
nine rows are four test triggers and five triggers of a Calpheon instance
dungeon (`Cal_SummonMonster_5s` summons characters 27518, 27519 and 27520
five seconds after the player enters). The live client ships the file with
no rows and has no `character/triggerscript/` folder.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                   | Bytes | Records        | Row bytes |
| ------ | ------------- | ---------------------- | ----- | -------------- | --------- |
| 2      | 822 and later | `charactertrigger.bss` | 20    | 1 String Table | 4         |
| 1      | 814 to 955    | `charactertrigger.bss` | 136   | 4 Row          | 7         |

| Layout | File                   | Known          | Unknown    |
| ------ | ---------------------- | -------------- | ---------- |
| 2      | `charactertrigger.bss` | 20 B (100.0%)  | 0 B (0.0%) |
| 1      | `charactertrigger.bss` | 136 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `a0d11d9f6810`  |
| 3537   | Layout 2 | `a0d11d9f6810`  |
| 3483   | Layout 2 | `a0d11d9f6810`  |
| 3482   | Layout 2 | `a0d11d9f6810`  |
| 3474   | Layout 2 | `a0d11d9f6810`  |
| 3473   | Layout 2 | `a0d11d9f6810`  |
| 3464   | Layout 2 | `a0d11d9f6810`  |
| 3458   | Layout 2 | `a0d11d9f6810`  |
| 3454   | Layout 2 | `a0d11d9f6810`  |
| 3444   | Layout 2 | `a0d11d9f6810`  |
| 3435   | Layout 2 | `a0d11d9f6810`  |
| 3426   | Layout 2 | `a0d11d9f6810`  |
| 3418   | Layout 2 | `a0d11d9f6810`  |
| 3412   | Layout 2 | `a0d11d9f6810`  |
| 3402   | Layout 2 | `a0d11d9f6810`  |
| 3396   | Layout 2 | `a0d11d9f6810`  |
| 3387   | Layout 2 | `a0d11d9f6810`  |
| 3381   | Layout 2 | `a0d11d9f6810`  |
| 3373   | Layout 2 | `a0d11d9f6810`  |
| 3364   | Layout 2 | `a0d11d9f6810`  |
| 3356   | Layout 2 | `a0d11d9f6810`  |
| 3349   | Layout 2 | `a0d11d9f6810`  |
| 3342   | Layout 2 | `a0d11d9f6810`  |
| 3335   | Layout 2 | `a0d11d9f6810`  |
| 3326   | Layout 2 | `a0d11d9f6810`  |
| 3321   | Layout 2 | `a0d11d9f6810`  |
| 3314   | Layout 2 | `a0d11d9f6810`  |
| 3303   | Layout 2 | `a0d11d9f6810`  |
| 3302   | Layout 2 | `a0d11d9f6810`  |
| 3293   | Layout 2 | `a0d11d9f6810`  |
| 3283   | Layout 2 | `a0d11d9f6810`  |
| 3275   | Layout 2 | `a0d11d9f6810`  |
| 3267   | Layout 2 | `a0d11d9f6810`  |
| 3258   | Layout 2 | `a0d11d9f6810`  |
| 3251   | Layout 2 | `a0d11d9f6810`  |
| 3242   | Layout 2 | `a0d11d9f6810`  |
| 3235   | Layout 2 | `a0d11d9f6810`  |
| 3229   | Layout 2 | `a0d11d9f6810`  |
| 3212   | Layout 2 | `a0d11d9f6810`  |
| 3203   | Layout 2 | `a0d11d9f6810`  |
| 3193   | Layout 2 | `a0d11d9f6810`  |
| 3186   | Layout 2 | `a0d11d9f6810`  |
| 3177   | Layout 2 | `a0d11d9f6810`  |
| 3169   | Layout 2 | `a0d11d9f6810`  |
| 3158   | Layout 2 | `a0d11d9f6810`  |
| 3151   | Layout 2 | `a0d11d9f6810`  |
| 3144   | Layout 2 | `a0d11d9f6810`  |
| 3133   | Layout 2 | `a0d11d9f6810`  |
| 3125   | Layout 2 | `a0d11d9f6810`  |
| 3118   | Layout 2 | `a0d11d9f6810`  |
| 3111   | Layout 2 | `a0d11d9f6810`  |
| 3103   | Layout 2 | `a0d11d9f6810`  |
| 3095   | Layout 2 | `a0d11d9f6810`  |
| 3086   | Layout 2 | `a0d11d9f6810`  |
| 3072   | Layout 2 | `a0d11d9f6810`  |
| 3062   | Layout 2 | `a0d11d9f6810`  |
| 3052   | Layout 2 | `a0d11d9f6810`  |
| 3045   | Layout 2 | `a0d11d9f6810`  |
| 3037   | Layout 2 | `a0d11d9f6810`  |
| 3030   | Layout 2 | `a0d11d9f6810`  |
| 3021   | Layout 2 | `a0d11d9f6810`  |
| 3012   | Layout 2 | `a0d11d9f6810`  |
| 3002   | Layout 2 | `a0d11d9f6810`  |
| 2995   | Layout 2 | `a0d11d9f6810`  |
| 2987   | Layout 2 | `a0d11d9f6810`  |
| 2978   | Layout 2 | `a0d11d9f6810`  |
| 2970   | Layout 2 | `a0d11d9f6810`  |
| 2959   | Layout 2 | `a0d11d9f6810`  |
| 2951   | Layout 2 | `a0d11d9f6810`  |
| 2942   | Layout 2 | `a0d11d9f6810`  |
| 2935   | Layout 2 | `a0d11d9f6810`  |
| 2932   | Layout 2 | `a0d11d9f6810`  |
| 2923   | Layout 2 | `a0d11d9f6810`  |
| 2919   | Layout 2 | `a0d11d9f6810`  |
| 2907   | Layout 2 | `a0d11d9f6810`  |
| 2900   | Layout 2 | `a0d11d9f6810`  |
| 2891   | Layout 2 | `a0d11d9f6810`  |
| 2882   | Layout 2 | `a0d11d9f6810`  |
| 2872   | Layout 2 | `a0d11d9f6810`  |
| 2863   | Layout 2 | `a0d11d9f6810`  |
| 2855   | Layout 2 | `a0d11d9f6810`  |
| 2849   | Layout 2 | `a0d11d9f6810`  |
| 2844   | Layout 2 | `a0d11d9f6810`  |
| 2834   | Layout 2 | `a0d11d9f6810`  |
| 2825   | Layout 2 | `a0d11d9f6810`  |
| 2819   | Layout 2 | `a0d11d9f6810`  |
| 2811   | Layout 2 | `a0d11d9f6810`  |
| 2803   | Layout 2 | `a0d11d9f6810`  |
| 2794   | Layout 2 | `a0d11d9f6810`  |
| 2783   | Layout 2 | `a0d11d9f6810`  |
| 2774   | Layout 2 | `a0d11d9f6810`  |
| 2765   | Layout 2 | `a0d11d9f6810`  |
| 2756   | Layout 2 | `a0d11d9f6810`  |
| 2750   | Layout 2 | `a0d11d9f6810`  |
| 2743   | Layout 2 | `a0d11d9f6810`  |
| 2736   | Layout 2 | `a0d11d9f6810`  |
| 2726   | Layout 2 | `a0d11d9f6810`  |
| 2717   | Layout 2 | `a0d11d9f6810`  |
| 2709   | Layout 2 | `a0d11d9f6810`  |
| 2703   | Layout 2 | `a0d11d9f6810`  |
| 2695   | Layout 2 | `a0d11d9f6810`  |
| 2684   | Layout 2 | `a0d11d9f6810`  |
| 2672   | Layout 2 | `a0d11d9f6810`  |
| 2665   | Layout 2 | `a0d11d9f6810`  |
| 2657   | Layout 2 | `a0d11d9f6810`  |
| 2649   | Layout 2 | `a0d11d9f6810`  |
| 2644   | Layout 2 | `a0d11d9f6810`  |
| 2637   | Layout 2 | `a0d11d9f6810`  |
| 2629   | Layout 2 | `a0d11d9f6810`  |
| 2619   | Layout 2 | `a0d11d9f6810`  |
| 2612   | Layout 2 | `a0d11d9f6810`  |
| 2606   | Layout 2 | `a0d11d9f6810`  |
| 2602   | Layout 2 | `a0d11d9f6810`  |
| 2601   | Layout 2 | `a0d11d9f6810`  |
| 2592   | Layout 2 | `a0d11d9f6810`  |
| 2583   | Layout 2 | `a0d11d9f6810`  |
| 2575   | Layout 2 | `a0d11d9f6810`  |
| 2567   | Layout 2 | `a0d11d9f6810`  |
| 2560   | Layout 2 | `a0d11d9f6810`  |
| 2553   | Layout 2 | `a0d11d9f6810`  |
| 2545   | Layout 2 | `a0d11d9f6810`  |
| 2538   | Layout 2 | `a0d11d9f6810`  |
| 2529   | Layout 2 | `a0d11d9f6810`  |
| 2519   | Layout 2 | `a0d11d9f6810`  |
| 2513   | Layout 2 | `a0d11d9f6810`  |
| 2510   | Layout 2 | `a0d11d9f6810`  |
| 2507   | Layout 2 | `a0d11d9f6810`  |
| 2503   | Layout 2 | `a0d11d9f6810`  |
| 2498   | Layout 2 | `a0d11d9f6810`  |
| 2492   | Layout 2 | `a0d11d9f6810`  |
| 2487   | Layout 2 | `a0d11d9f6810`  |
| 2480   | Layout 2 | `a0d11d9f6810`  |
| 2474   | Layout 2 | `a0d11d9f6810`  |
| 2468   | Layout 2 | `a0d11d9f6810`  |
| 2460   | Layout 2 | `a0d11d9f6810`  |
| 2453   | Layout 2 | `a0d11d9f6810`  |
| 2444   | Layout 2 | `a0d11d9f6810`  |
| 2438   | Layout 2 | `a0d11d9f6810`  |
| 2434   | Layout 2 | `a0d11d9f6810`  |
| 2429   | Layout 2 | `a0d11d9f6810`  |
| 2421   | Layout 2 | `a0d11d9f6810`  |
| 2414   | Layout 2 | `a0d11d9f6810`  |
| 2407   | Layout 2 | `a0d11d9f6810`  |
| 2401   | Layout 2 | `a0d11d9f6810`  |
| 2397   | Layout 2 | `a0d11d9f6810`  |
| 2393   | Layout 2 | `a0d11d9f6810`  |
| 2384   | Layout 2 | `a0d11d9f6810`  |
| 2378   | Layout 2 | `a0d11d9f6810`  |
| 2372   | Layout 2 | `a0d11d9f6810`  |
| 2358   | Layout 2 | `a0d11d9f6810`  |
| 2352   | Layout 2 | `a0d11d9f6810`  |
| 2347   | Layout 2 | `a0d11d9f6810`  |
| 2343   | Layout 2 | `a0d11d9f6810`  |
| 2335   | Layout 2 | `a0d11d9f6810`  |
| 2327   | Layout 2 | `a0d11d9f6810`  |
| 2324   | Layout 2 | `a0d11d9f6810`  |
| 2319   | Layout 2 | `a0d11d9f6810`  |
| 2313   | Layout 2 | `a0d11d9f6810`  |
| 2308   | Layout 2 | `a0d11d9f6810`  |
| 2302   | Layout 2 | `a0d11d9f6810`  |
| 2295   | Layout 2 | `a0d11d9f6810`  |
| 2290   | Layout 2 | `a0d11d9f6810`  |
| 2284   | Layout 2 | `a0d11d9f6810`  |
| 2276   | Layout 2 | `a0d11d9f6810`  |
| 2269   | Layout 2 | `a0d11d9f6810`  |
| 2259   | Layout 2 | `a0d11d9f6810`  |
| 2250   | Layout 2 | `a0d11d9f6810`  |
| 2243   | Layout 2 | `a0d11d9f6810`  |
| 2235   | Layout 2 | `a0d11d9f6810`  |
| 2229   | Layout 2 | `a0d11d9f6810`  |
| 2224   | Layout 2 | `a0d11d9f6810`  |
| 2218   | Layout 2 | `a0d11d9f6810`  |
| 2215   | Layout 2 | `a0d11d9f6810`  |
| 2207   | Layout 2 | `a0d11d9f6810`  |
| 2203   | Layout 2 | `a0d11d9f6810`  |
| 2196   | Layout 2 | `a0d11d9f6810`  |
| 2192   | Layout 2 | `a0d11d9f6810`  |
| 2189   | Layout 2 | `a0d11d9f6810`  |
| 2183   | Layout 2 | `a0d11d9f6810`  |
| 2179   | Layout 2 | `a0d11d9f6810`  |
| 2171   | Layout 2 | `a0d11d9f6810`  |
| 2163   | Layout 2 | `a0d11d9f6810`  |
| 2156   | Layout 2 | `a0d11d9f6810`  |
| 2151   | Layout 2 | `a0d11d9f6810`  |
| 2147   | Layout 2 | `a0d11d9f6810`  |
| 2142   | Layout 2 | `a0d11d9f6810`  |
| 2138   | Layout 2 | `a0d11d9f6810`  |
| 2134   | Layout 2 | `a0d11d9f6810`  |
| 2130   | Layout 2 | `a0d11d9f6810`  |
| 2122   | Layout 2 | `a0d11d9f6810`  |
| 2107   | Layout 2 | `a0d11d9f6810`  |
| 2098   | Layout 2 | `a0d11d9f6810`  |
| 2089   | Layout 2 | `a0d11d9f6810`  |
| 2081   | Layout 2 | `a0d11d9f6810`  |
| 2073   | Layout 2 | `a0d11d9f6810`  |
| 2067   | Layout 2 | `a0d11d9f6810`  |
| 2063   | Layout 2 | `a0d11d9f6810`  |
| 2059   | Layout 2 | `a0d11d9f6810`  |
| 2052   | Layout 2 | `a0d11d9f6810`  |
| 2044   | Layout 2 | `a0d11d9f6810`  |
| 2039   | Layout 2 | `a0d11d9f6810`  |
| 2032   | Layout 2 | `a0d11d9f6810`  |
| 2025   | Layout 2 | `a0d11d9f6810`  |
| 2011   | Layout 2 | `a0d11d9f6810`  |
| 2005   | Layout 2 | `a0d11d9f6810`  |
| 2000   | Layout 2 | `a0d11d9f6810`  |
| 1996   | Layout 2 | `a0d11d9f6810`  |
| 1991   | Layout 2 | `a0d11d9f6810`  |
| 1985   | Layout 2 | `a0d11d9f6810`  |
| 1980   | Layout 2 | `a0d11d9f6810`  |
| 1969   | Layout 2 | `a0d11d9f6810`  |
| 1964   | Layout 2 | `a0d11d9f6810`  |
| 1958   | Layout 2 | `a0d11d9f6810`  |
| 1950   | Layout 2 | `a0d11d9f6810`  |
| 1945   | Layout 2 | `a0d11d9f6810`  |
| 1937   | Layout 2 | `a0d11d9f6810`  |
| 1933   | Layout 2 | `a0d11d9f6810`  |
| 1927   | Layout 2 | `a0d11d9f6810`  |
| 1921   | Layout 2 | `a0d11d9f6810`  |
| 1914   | Layout 2 | `a0d11d9f6810`  |
| 1908   | Layout 2 | `a0d11d9f6810`  |
| 1897   | Layout 2 | `a0d11d9f6810`  |
| 1892   | Layout 2 | `a0d11d9f6810`  |
| 1886   | Layout 2 | `a0d11d9f6810`  |
| 1881   | Layout 2 | `a0d11d9f6810`  |
| 1871   | Layout 2 | `a0d11d9f6810`  |
| 1866   | Layout 2 | `a0d11d9f6810`  |
| 1862   | Layout 2 | `a0d11d9f6810`  |
| 1854   | Layout 2 | `a0d11d9f6810`  |
| 1846   | Layout 2 | `a0d11d9f6810`  |
| 1838   | Layout 2 | `a0d11d9f6810`  |
| 1832   | Layout 2 | `a0d11d9f6810`  |
| 1826   | Layout 2 | `a0d11d9f6810`  |
| 1822   | Layout 2 | `a0d11d9f6810`  |
| 1818   | Layout 2 | `a0d11d9f6810`  |
| 1804   | Layout 2 | `a0d11d9f6810`  |
| 1794   | Layout 2 | `a0d11d9f6810`  |
| 1790   | Layout 2 | `a0d11d9f6810`  |
| 1784   | Layout 2 | `a0d11d9f6810`  |
| 1774   | Layout 2 | `a0d11d9f6810`  |
| 1771   | Layout 2 | `a0d11d9f6810`  |
| 1762   | Layout 2 | `a0d11d9f6810`  |
| 1759   | Layout 2 | `a0d11d9f6810`  |
| 1754   | Layout 2 | `a0d11d9f6810`  |
| 1749   | Layout 2 | `a0d11d9f6810`  |
| 1743   | Layout 2 | `a0d11d9f6810`  |
| 1737   | Layout 2 | `a0d11d9f6810`  |
| 1731   | Layout 2 | `a0d11d9f6810`  |
| 1725   | Layout 2 | `a0d11d9f6810`  |
| 1717   | Layout 2 | `a0d11d9f6810`  |
| 1710   | Layout 2 | `a0d11d9f6810`  |
| 1704   | Layout 2 | `a0d11d9f6810`  |
| 1698   | Layout 2 | `a0d11d9f6810`  |
| 1690   | Layout 2 | `a0d11d9f6810`  |
| 1685   | Layout 2 | `a0d11d9f6810`  |
| 1680   | Layout 2 | `a0d11d9f6810`  |
| 1674   | Layout 2 | `a0d11d9f6810`  |
| 1668   | Layout 2 | `a0d11d9f6810`  |
| 1659   | Layout 2 | `a0d11d9f6810`  |
| 1649   | Layout 2 | `a0d11d9f6810`  |
| 1642   | Layout 2 | `a0d11d9f6810`  |
| 1636   | Layout 2 | `a0d11d9f6810`  |
| 1628   | Layout 2 | `a0d11d9f6810`  |
| 1622   | Layout 2 | `a0d11d9f6810`  |
| 1614   | Layout 2 | `a0d11d9f6810`  |
| 1608   | Layout 2 | `a0d11d9f6810`  |
| 1602   | Layout 2 | `a0d11d9f6810`  |
| 1598   | Layout 2 | `a0d11d9f6810`  |
| 1594   | Layout 2 | `a0d11d9f6810`  |
| 1590   | Layout 2 | `a0d11d9f6810`  |
| 1587   | Layout 2 | `a0d11d9f6810`  |
| 1584   | Layout 2 | `a0d11d9f6810`  |
| 1579   | Layout 2 | `a0d11d9f6810`  |
| 1572   | Layout 2 | `a0d11d9f6810`  |
| 1565   | Layout 2 | `a0d11d9f6810`  |
| 1559   | Layout 2 | `a0d11d9f6810`  |
| 1554   | Layout 2 | `a0d11d9f6810`  |
| 1547   | Layout 2 | `a0d11d9f6810`  |
| 1537   | Layout 2 | `a0d11d9f6810`  |
| 1529   | Layout 2 | `a0d11d9f6810`  |
| 1524   | Layout 2 | `a0d11d9f6810`  |
| 1519   | Layout 2 | `a0d11d9f6810`  |
| 1509   | Layout 2 | `a0d11d9f6810`  |
| 1506   | Layout 2 | `a0d11d9f6810`  |
| 1504   | Layout 2 | `a0d11d9f6810`  |
| 1500   | Layout 2 | `a0d11d9f6810`  |
| 1493   | Layout 2 | `a0d11d9f6810`  |
| 1489   | Layout 2 | `a0d11d9f6810`  |
| 1485   | Layout 2 | `a0d11d9f6810`  |
| 1481   | Layout 2 | `a0d11d9f6810`  |
| 1474   | Layout 2 | `a0d11d9f6810`  |
| 1466   | Layout 2 | `a0d11d9f6810`  |
| 1462   | Layout 2 | `a0d11d9f6810`  |
| 1459   | Layout 2 | `a0d11d9f6810`  |
| 1453   | Layout 2 | `a0d11d9f6810`  |
| 1450   | Layout 2 | `a0d11d9f6810`  |
| 1445   | Layout 2 | `a0d11d9f6810`  |
| 1439   | Layout 2 | `a0d11d9f6810`  |
| 1433   | Layout 2 | `a0d11d9f6810`  |
| 1430   | Layout 2 | `a0d11d9f6810`  |
| 1426   | Layout 2 | `a0d11d9f6810`  |
| 1421   | Layout 2 | `a0d11d9f6810`  |
| 1417   | Layout 2 | `a0d11d9f6810`  |
| 1416   | Layout 2 | `a0d11d9f6810`  |
| 1409   | Layout 2 | `a0d11d9f6810`  |
| 1405   | Layout 2 | `a0d11d9f6810`  |
| 1401   | Layout 2 | `a0d11d9f6810`  |
| 1396   | Layout 2 | `a0d11d9f6810`  |
| 1391   | Layout 2 | `a0d11d9f6810`  |
| 1390   | Layout 2 | `a0d11d9f6810`  |
| 1386   | Layout 2 | `a0d11d9f6810`  |
| 1381   | Layout 2 | `a0d11d9f6810`  |
| 1379   | Layout 2 | `a0d11d9f6810`  |
| 1372   | Layout 2 | `a0d11d9f6810`  |
| 1366   | Layout 2 | `a0d11d9f6810`  |
| 1364   | Layout 2 | `a0d11d9f6810`  |
| 1363   | Layout 2 | `a0d11d9f6810`  |
| 1360   | Layout 2 | `a0d11d9f6810`  |
| 1358   | Layout 2 | `a0d11d9f6810`  |
| 1355   | Layout 2 | `a0d11d9f6810`  |
| 1351   | Layout 2 | `a0d11d9f6810`  |
| 1348   | Layout 2 | `a0d11d9f6810`  |
| 1346   | Layout 2 | `a0d11d9f6810`  |
| 1341   | Layout 2 | `a0d11d9f6810`  |
| 1340   | Layout 2 | `a0d11d9f6810`  |
| 1338   | Layout 2 | `a0d11d9f6810`  |
| 1335   | Layout 2 | `a0d11d9f6810`  |
| 1333   | Layout 2 | `a0d11d9f6810`  |
| 1329   | Layout 2 | `a0d11d9f6810`  |
| 1327   | Layout 2 | `a0d11d9f6810`  |
| 1324   | Layout 2 | `a0d11d9f6810`  |
| 1321   | Layout 2 | `a0d11d9f6810`  |
| 1319   | Layout 2 | `a0d11d9f6810`  |
| 1318   | Layout 2 | `a0d11d9f6810`  |
| 1316   | Layout 2 | `a0d11d9f6810`  |
| 1313   | Layout 2 | `a0d11d9f6810`  |
| 1311   | Layout 2 | `a0d11d9f6810`  |
| 1309   | Layout 2 | `a0d11d9f6810`  |
| 1304   | Layout 2 | `a0d11d9f6810`  |
| 1292   | Layout 2 | `a0d11d9f6810`  |
| 1286   | Layout 2 | `a0d11d9f6810`  |
| 1280   | Layout 2 | `a0d11d9f6810`  |
| 1276   | Layout 2 | `a0d11d9f6810`  |
| 1267   | Layout 2 | `a0d11d9f6810`  |
| 1261   | Layout 2 | `a0d11d9f6810`  |
| 1256   | Layout 2 | `a0d11d9f6810`  |
| 1250   | Layout 2 | `a0d11d9f6810`  |
| 1246   | Layout 2 | `a0d11d9f6810`  |
| 1239   | Layout 2 | `a0d11d9f6810`  |
| 1230   | Layout 2 | `a0d11d9f6810`  |
| 1226   | Layout 2 | `a0d11d9f6810`  |
| 1220   | Layout 2 | `a0d11d9f6810`  |
| 1217   | Layout 2 | `a0d11d9f6810`  |
| 1211   | Layout 2 | `a0d11d9f6810`  |
| 1210   | Layout 2 | `a0d11d9f6810`  |
| 1208   | Layout 2 | `a0d11d9f6810`  |
| 1203   | Layout 2 | `a0d11d9f6810`  |
| 1197   | Layout 2 | `a0d11d9f6810`  |
| 1194   | Layout 2 | `a0d11d9f6810`  |
| 1192   | Layout 2 | `a0d11d9f6810`  |
| 1187   | Layout 2 | `a0d11d9f6810`  |
| 1183   | Layout 2 | `a0d11d9f6810`  |
| 1177   | Layout 2 | `a0d11d9f6810`  |
| 1173   | Layout 2 | `a0d11d9f6810`  |
| 1167   | Layout 2 | `a0d11d9f6810`  |
| 1164   | Layout 2 | `a0d11d9f6810`  |
| 1156   | Layout 2 | `a0d11d9f6810`  |
| 1149   | Layout 2 | `a0d11d9f6810`  |
| 1144   | Layout 2 | `a0d11d9f6810`  |
| 1137   | Layout 2 | `a0d11d9f6810`  |
| 1132   | Layout 2 | `a0d11d9f6810`  |
| 1127   | Layout 2 | `a0d11d9f6810`  |
| 1122   | Layout 2 | `a0d11d9f6810`  |
| 1118   | Layout 2 | `a0d11d9f6810`  |
| 1114   | Layout 2 | `a0d11d9f6810`  |
| 1109   | Layout 2 | `a0d11d9f6810`  |
| 1102   | Layout 2 | `a0d11d9f6810`  |
| 1096   | Layout 2 | `a0d11d9f6810`  |
| 1088   | Layout 2 | `a0d11d9f6810`  |
| 1081   | Layout 2 | `a0d11d9f6810`  |
| 1076   | Layout 2 | `a0d11d9f6810`  |
| 1069   | Layout 2 | `a0d11d9f6810`  |
| 1064   | Layout 2 | `a0d11d9f6810`  |
| 1058   | Layout 2 | `a0d11d9f6810`  |
| 1051   | Layout 2 | `a0d11d9f6810`  |
| 1044   | Layout 2 | `a0d11d9f6810`  |
| 1036   | Layout 2 | `a0d11d9f6810`  |
| 1026   | Layout 2 | `a0d11d9f6810`  |
| 1016   | Layout 2 | `a0d11d9f6810`  |
| 1009   | Layout 2 | `a0d11d9f6810`  |
| 1005   | Layout 2 | `a0d11d9f6810`  |
| 1000   | Layout 2 | `a0d11d9f6810`  |
| 998    | Layout 2 | `a0d11d9f6810`  |
| 990    | Layout 2 | `a0d11d9f6810`  |
| 979    | Layout 2 | `a0d11d9f6810`  |
| 972    | Layout 2 | `a0d11d9f6810`  |
| 963    | Layout 2 | `a0d11d9f6810`  |
| 955    | Layout 1 | `a0d11d9f6810`  |
| 946    | Layout 1 | `a0d11d9f6810`  |
| 938    | Layout 1 | `a0d11d9f6810`  |
| 927    | Layout 2 | `a0d11d9f6810`  |
| 911    | Layout 2 | `a0d11d9f6810`  |
| 904    | Layout 2 | `a0d11d9f6810`  |
| 899    | Layout 2 | `a0d11d9f6810`  |
| 894    | Layout 2 | `a0d11d9f6810`  |
| 885    | Layout 2 | `a0d11d9f6810`  |
| 879    | Layout 2 | `a0d11d9f6810`  |
| 872    | Layout 2 | `a0d11d9f6810`  |
| 864    | Layout 2 | `a0d11d9f6810`  |
| 855    | Layout 2 | `a0d11d9f6810`  |
| 853    | Layout 2 | `a0d11d9f6810`  |
| 845    | Layout 2 | `a0d11d9f6810`  |
| 837    | Layout 2 | `a0d11d9f6810`  |
| 829    | Layout 2 | `a0d11d9f6810`  |
| 822    | Layout 2 | `a0d11d9f6810`  |
| 814    | Layout 1 | `a0d11d9f6810`  |
| 805    | No file  | `a0d11d9f6810`  |
| 794    | No file  | `a0d11d9f6810`  |
| 787    | No file  | `a0d11d9f6810`  |
| 780    | No file  | `a0d11d9f6810`  |
| 771    | No file  | `a0d11d9f6810`  |
| 760    | No file  | `a0d11d9f6810`  |
| 748    | No file  | `a0d11d9f6810`  |
| 741    | No file  | `a0d11d9f6810`  |
| 736    | No file  | `a0d11d9f6810`  |
| 731    | No file  | `a0d11d9f6810`  |
| 723    | No file  | `a0d11d9f6810`  |
| 711    | No file  | `a0d11d9f6810`  |
| 707    | No file  | `a0d11d9f6810`  |
| 697    | No file  | `a0d11d9f6810`  |
| 689    | No file  | `a0d11d9f6810`  |
| 683    | No file  | `a0d11d9f6810`  |
| 678    | No file  | `a0d11d9f6810`  |
| 670    | No file  | `a0d11d9f6810`  |
| 661    | No file  | `a0d11d9f6810`  |
| 656    | No file  | `a0d11d9f6810`  |
| 652    | No file  | `a0d11d9f6810`  |
| 643    | No file  | `a0d11d9f6810`  |
| 637    | No file  | `a0d11d9f6810`  |
| 630    | No file  | `a0d11d9f6810`  |
| 627    | No file  | `a0d11d9f6810`  |
| 621    | No file  | `a0d11d9f6810`  |
| 617    | No file  | `a0d11d9f6810`  |
| 615    | No file  | `a0d11d9f6810`  |
| 606    | No file  | `a0d11d9f6810`  |
| 599    | No file  | `a0d11d9f6810`  |
| 592    | No file  | `a0d11d9f6810`  |
| 586    | No file  | `a0d11d9f6810`  |
| 577    | No file  | `a0d11d9f6810`  |
| 569    | No file  | `a0d11d9f6810`  |
| 561    | No file  | `a0d11d9f6810`  |
| 554    | No file  | `a0d11d9f6810`  |
| 542    | No file  | `a0d11d9f6810`  |
| 532    | No file  | `a0d11d9f6810`  |
| 531    | No file  | `a0d11d9f6810`  |
| 526    | No file  | `a0d11d9f6810`  |
| 521    | No file  | `a0d11d9f6810`  |
| 517    | No file  | `a0d11d9f6810`  |
| 510    | No file  | `a0d11d9f6810`  |
| 508    | No file  | `a0d11d9f6810`  |
| 504    | No file  | `a0d11d9f6810`  |
| 497    | No file  | `a0d11d9f6810`  |
| 491    | No file  | `a0d11d9f6810`  |
| 485    | No file  | `a0d11d9f6810`  |
| 478    | No file  | `a0d11d9f6810`  |
| 472    | No file  | `a0d11d9f6810`  |
| 466    | No file  | `a0d11d9f6810`  |
| 457    | No file  | `a0d11d9f6810`  |
| 452    | No file  | `a0d11d9f6810`  |
| 449    | No file  | `a0d11d9f6810`  |
| 435    | No file  | `a0d11d9f6810`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                |
| ---------------------------- | -------- | ----------------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a character key without a row shows as plain text |
| `languagedata_en.loc`        | Optional | Character names, LOC type 6                                                          |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows; `0` on the live client        |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (8 bytes)

The map key, then the three members of the client's trigger record.

| Offset  | Type | Field                           | Notes                                                                                     |
| ------- | ---- | ------------------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u16  | character_key                   | Map key: the trigger object character (LOC type 6 name, `57501` Interaction Test Trigger) |
| `+0x02` | u8   | trigger_type                    | When the script runs, see Trigger Types                                                   |
| `+0x03` | u32  | trigger_script_class_name_index | Index into `strings`: the script's class name (`TestInteractionTrigger`)                  |
| `+0x07` | u8   | not_delete_far_from_self        | `1` keeps the object when the player moves away from it. `1` only on key 57502 (client 1784) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                 |
| ------- | ------------------ | ------------ | --------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings, one per row on client 1784                         |
| `+0x04` | pstr[string_count] | strings      | The script class names, UTF-8. Row N points at string N on client 1784 |

## Layout 1

Clients 814 and 938 to 955 hold test triggers from key 57500 on (2 rows on
client 814, 4 on client 955) in 7-byte rows with no
`not_delete_far_from_self`. Only the Row differs from Layout 2. Clients 822
to 927 ship the file with no rows.

### Row (7 bytes)

| Offset  | Type | Field                           | Notes |
| ------- | ---- | ------------------------------- | ----- |
| `+0x00` | u16  | character_key                   |       |
| `+0x02` | u8   | trigger_type                    |       |
| `+0x03` | u32  | trigger_script_class_name_index |       |

## Trigger Types

The developer note on the `TriggerType` column of the source sheet (see
Field Names) gives both values. Rows on client 1784:

| Value | Meaning                                                                                  | Rows (client 1784)  |
| ----- | ---------------------------------------------------------------------------------------- | ------------------- |
| 0     | The trigger script always runs                                                           | 8                   |
| 1     | The script runs only in a given situation, for example an object woken by an interaction | 1 (key 57501)       |

The client's trigger record holds type `2` until the row's byte replaces
it (Field Names). No row of client 1784 holds `2`.

## Field Names

The client 1784 exe reads the file in
`gc::CharacterStaticStatusManager::readFromBinary` (VA `0x14102ae60`, named
by its own log text "characterTrigger Open Failed"): the u32 row count,
then per row a u16 character key, which finds or creates a 0x38-byte
trigger record in a map keyed by it (VA `0x141028650`), a u8 into the
record's `+0x00`, a string into `+0x08` (`BinaryStreamReadString`: a u32
index into the PABR string table) and a u8 into `+0x28`. The record's
constructor (VA `0x141703d60`) sets `+0x00` to `2` and `+0x28` to `0`.

The `TriggerObject_Table` sheet of a private server's `DataSheets.bexcel`
on client 1784 has the columns `Index`, `TriggerType`,
`TriggerScriptClassName` and `NotDeleteFarFromSelf`, 9 rows. The same sheet
in its `datasheet_triggerdatatable.xlsm` adds the note columns `#CharName`
and `#DisplayName` (the Korean character names) and a developer note per
column: `TriggerType` as in Trigger Types, `TriggerScriptClassName` "the
TriggerScript file name", and `NotDeleteFarFromSelf` "a client spawn cannot
be set to Giant, whether it is not deleted when it gets far from
selfPlayer". Sheet rows against the client 1784 file, in read order:

| Field                     | Column                   | Same value (client 1784) |
| ------------------------- | ------------------------ | ------------------------ |
| character_key             | `Index`                  | 9 of 9                   |
| trigger_type              | `TriggerType`            | 9 of 9                   |
| trigger_script_class_name | `TriggerScriptClassName` | 9 of 9                   |
| not_delete_far_from_self  | `NotDeleteFarFromSelf`   | 9 of 9                   |

The file stores the rows in sheet order.

## Notes

- The client 1784 archive holds 12 `.trigger` files under
  `character/triggerscript/`, one for each class name in the file and
  `cal_summonmonster_65s`, `_80s` and `_95s`, which no row names. Each is an
  XML `<root>` of `<SummonCharacter CharacterKey OffsetX OffsetZ>` elements
  with a condition inside: `<DistanceToSelfPlayer cmp value>`
  (`testinteractiontrigger.trigger` summons character 27923 within 1000 of
  the player) or `<CheckTimeAfterEnterInstanceDungeon cmp value>`. The
  client 1784 exe has the matching classes
  `gc::TriggerScriptExecution_SummonCharacter`,
  `gc::TriggerScriptExecution_PlayCutScene`,
  `gc::TriggerCondition_DistanceToSelfPlayer` and
  `gc::TriggerCondition_CheckTimeAfterEnterInstanceDungeon`.
- Every character key of client 1784 has a `characterstatic.dbss` row
  there, and the en LOC names each one as the sheet's Korean `#DisplayName`
  does (`테스트 트리거`, `Test Trigger`). Keys 57505 to 57508 are the
  `Calpheon Instance Dungeon Monster Summon Trigger` at 5, 20, 35 and 50
  seconds.
- The handler (`_bss/charactertrigger/`) shows one row per trigger object:
  the character key and name, the trigger type, the script class name and
  `not_delete_far_from_self`, empty for a Layout 1 row.
