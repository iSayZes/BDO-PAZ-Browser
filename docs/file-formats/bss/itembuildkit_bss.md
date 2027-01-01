# `itembuildkit.bss` Format

## Purpose

The siege build kits: per kit item the structures it can place in a Node
or Conquest War (fences, barricades, the fort and command post annexes),
each with the condition script that allows it, a contents event, its icon
and its Korean description. Clients 1784 and 3482 have one kit, item 59791
`[Guild] Node/Conquest War Annex Assembly Tool`. The siege installation
window (`panel_house_installationmode_siege_all_1.luac`) lists the
structures with `ToClient_getSiegeInstallableListSize()` and
`ToClient_getSiegeInstallableListByIndex(index)` and places one with
`ToClient_requestSiegeInstallationStart(itemEnchantKey, characterKey)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes  | Records   | Row bytes |
| ------ | -------------- | ------------------ | ------ | --------- | --------- |
| 4      | 3561 and later | `itembuildkit.bss` | 41,475 | 102 Entry | 37        |
| 3      | 2507 to 3537   | `itembuildkit.bss` | 41,271 | 102 Entry | 35        |
| 2      | 1704 to 2503   | `itembuildkit.bss` | 56,950 | 56 Entry  | 26        |
| 1      | 1680 to 1698   | `itembuildkit.bss` | 2,770  | 56 Entry  | 22        |

| Layout | File               | Known             | Unknown      |
| ------ | ------------------ | ----------------- | ------------ |
| 4      | `itembuildkit.bss` | 40,557 B (97.8%)  | 918 B (2.2%) |
| 3      | `itembuildkit.bss` | 40,353 B (97.8%)  | 918 B (2.2%) |
| 2      | `itembuildkit.bss` | 56,950 B (100.0%) | 0 B (0.0%)   |
| 1      | `itembuildkit.bss` | 2,770 B (100.0%)  | 0 B (0.0%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `e0aeec687d41`  |
| 3561   | Layout 4 | `e0aeec687d41`  |
| 3537   | Layout 3 | `e0aeec687d41`  |
| 3483   | Layout 3 | `e0aeec687d41`  |
| 3482   | Layout 3 | `e0aeec687d41`  |
| 3474   | Layout 3 | `e0aeec687d41`  |
| 3473   | Layout 3 | `e0aeec687d41`  |
| 3464   | Layout 3 | `e0aeec687d41`  |
| 3458   | Layout 3 | `e0aeec687d41`  |
| 3454   | Layout 3 | `e0aeec687d41`  |
| 3444   | Layout 3 | `e0aeec687d41`  |
| 3435   | Layout 3 | `e0aeec687d41`  |
| 3426   | Layout 3 | `e0aeec687d41`  |
| 3418   | Layout 3 | `e0aeec687d41`  |
| 3412   | Layout 3 | `e0aeec687d41`  |
| 3402   | Layout 3 | `e0aeec687d41`  |
| 3396   | Layout 3 | `e0aeec687d41`  |
| 3387   | Layout 3 | `e0aeec687d41`  |
| 3381   | Layout 3 | `e0aeec687d41`  |
| 3373   | Layout 3 | `e0aeec687d41`  |
| 3364   | Layout 3 | `e0aeec687d41`  |
| 3356   | Layout 3 | `e0aeec687d41`  |
| 3349   | Layout 3 | `e0aeec687d41`  |
| 3342   | Layout 3 | `e0aeec687d41`  |
| 3335   | Layout 3 | `e0aeec687d41`  |
| 3326   | Layout 3 | `e0aeec687d41`  |
| 3321   | Layout 3 | `e0aeec687d41`  |
| 3314   | Layout 3 | `e0aeec687d41`  |
| 3303   | Layout 3 | `e0aeec687d41`  |
| 3302   | Layout 3 | `e0aeec687d41`  |
| 3293   | Layout 3 | `e0aeec687d41`  |
| 3283   | Layout 3 | `e0aeec687d41`  |
| 3275   | Layout 3 | `e0aeec687d41`  |
| 3267   | Layout 3 | `e0aeec687d41`  |
| 3258   | Layout 3 | `e0aeec687d41`  |
| 3251   | Layout 3 | `e0aeec687d41`  |
| 3242   | Layout 3 | `e0aeec687d41`  |
| 3235   | Layout 3 | `e0aeec687d41`  |
| 3229   | Layout 3 | `e0aeec687d41`  |
| 3212   | Layout 3 | `e0aeec687d41`  |
| 3203   | Layout 3 | `e0aeec687d41`  |
| 3193   | Layout 3 | `e0aeec687d41`  |
| 3186   | Layout 3 | `e0aeec687d41`  |
| 3177   | Layout 3 | `e0aeec687d41`  |
| 3169   | Layout 3 | `e0aeec687d41`  |
| 3158   | Layout 3 | `e0aeec687d41`  |
| 3151   | Layout 3 | `e0aeec687d41`  |
| 3144   | Layout 3 | `e0aeec687d41`  |
| 3133   | Layout 3 | `e0aeec687d41`  |
| 3125   | Layout 3 | `e0aeec687d41`  |
| 3118   | Layout 3 | `e0aeec687d41`  |
| 3111   | Layout 3 | `e0aeec687d41`  |
| 3103   | Layout 3 | `e0aeec687d41`  |
| 3095   | Layout 3 | `e0aeec687d41`  |
| 3086   | Layout 3 | `e0aeec687d41`  |
| 3072   | Layout 3 | `e0aeec687d41`  |
| 3062   | Layout 3 | `e0aeec687d41`  |
| 3052   | Layout 3 | `e0aeec687d41`  |
| 3045   | Layout 3 | `e0aeec687d41`  |
| 3037   | Layout 3 | `e0aeec687d41`  |
| 3030   | Layout 3 | `e0aeec687d41`  |
| 3021   | Layout 3 | `e0aeec687d41`  |
| 3012   | Layout 3 | `e0aeec687d41`  |
| 3002   | Layout 3 | `e0aeec687d41`  |
| 2995   | Layout 3 | `e0aeec687d41`  |
| 2987   | Layout 3 | `e0aeec687d41`  |
| 2978   | Layout 3 | `e0aeec687d41`  |
| 2970   | Layout 3 | `e0aeec687d41`  |
| 2959   | Layout 3 | `e0aeec687d41`  |
| 2951   | Layout 3 | `e0aeec687d41`  |
| 2942   | Layout 3 | `e0aeec687d41`  |
| 2935   | Layout 3 | `e0aeec687d41`  |
| 2932   | Layout 3 | `e0aeec687d41`  |
| 2923   | Layout 3 | `e0aeec687d41`  |
| 2919   | Layout 3 | `e0aeec687d41`  |
| 2907   | Layout 3 | `e0aeec687d41`  |
| 2900   | Layout 3 | `e0aeec687d41`  |
| 2891   | Layout 3 | `e0aeec687d41`  |
| 2882   | Layout 3 | `e0aeec687d41`  |
| 2872   | Layout 3 | `e0aeec687d41`  |
| 2863   | Layout 3 | `e0aeec687d41`  |
| 2855   | Layout 3 | `e0aeec687d41`  |
| 2849   | Layout 3 | `e0aeec687d41`  |
| 2844   | Layout 3 | `e0aeec687d41`  |
| 2834   | Layout 3 | `e0aeec687d41`  |
| 2825   | Layout 3 | `e0aeec687d41`  |
| 2819   | Layout 3 | `e0aeec687d41`  |
| 2811   | Layout 3 | `e0aeec687d41`  |
| 2803   | Layout 3 | `e0aeec687d41`  |
| 2794   | Layout 3 | `e0aeec687d41`  |
| 2783   | Layout 3 | `e0aeec687d41`  |
| 2774   | Layout 3 | `e0aeec687d41`  |
| 2765   | Layout 3 | `e0aeec687d41`  |
| 2756   | Layout 3 | `e0aeec687d41`  |
| 2750   | Layout 3 | `e0aeec687d41`  |
| 2743   | Layout 3 | `e0aeec687d41`  |
| 2736   | Layout 3 | `e0aeec687d41`  |
| 2726   | Layout 3 | `e0aeec687d41`  |
| 2717   | Layout 3 | `e0aeec687d41`  |
| 2709   | Layout 3 | `e0aeec687d41`  |
| 2703   | Layout 3 | `e0aeec687d41`  |
| 2695   | Layout 3 | `e0aeec687d41`  |
| 2684   | Layout 3 | `e0aeec687d41`  |
| 2672   | Layout 3 | `e0aeec687d41`  |
| 2665   | Layout 3 | `e0aeec687d41`  |
| 2657   | Layout 3 | `e0aeec687d41`  |
| 2649   | Layout 3 | `e0aeec687d41`  |
| 2644   | Layout 3 | `e0aeec687d41`  |
| 2637   | Layout 3 | `e0aeec687d41`  |
| 2629   | Layout 3 | `e0aeec687d41`  |
| 2619   | Layout 3 | `e0aeec687d41`  |
| 2612   | Layout 3 | `e0aeec687d41`  |
| 2606   | Layout 3 | `e0aeec687d41`  |
| 2602   | Layout 3 | `e0aeec687d41`  |
| 2601   | Layout 3 | `e0aeec687d41`  |
| 2592   | Layout 3 | `e0aeec687d41`  |
| 2583   | Layout 3 | `e0aeec687d41`  |
| 2575   | Layout 3 | `e0aeec687d41`  |
| 2567   | Layout 3 | `e0aeec687d41`  |
| 2560   | Layout 3 | `e0aeec687d41`  |
| 2553   | Layout 3 | `e0aeec687d41`  |
| 2545   | Layout 3 | `e0aeec687d41`  |
| 2538   | Layout 3 | `e0aeec687d41`  |
| 2529   | Layout 3 | `e0aeec687d41`  |
| 2519   | Layout 3 | `e0aeec687d41`  |
| 2513   | Layout 3 | `e0aeec687d41`  |
| 2510   | Layout 3 | `e0aeec687d41`  |
| 2507   | Layout 3 | `e0aeec687d41`  |
| 2503   | Layout 2 | `e0aeec687d41`  |
| 2498   | Layout 2 | `e0aeec687d41`  |
| 2492   | Layout 2 | `e0aeec687d41`  |
| 2487   | Layout 2 | `e0aeec687d41`  |
| 2480   | Layout 2 | `e0aeec687d41`  |
| 2474   | Layout 2 | `e0aeec687d41`  |
| 2468   | Layout 2 | `e0aeec687d41`  |
| 2460   | Layout 2 | `e0aeec687d41`  |
| 2453   | Layout 2 | `e0aeec687d41`  |
| 2444   | Layout 2 | `e0aeec687d41`  |
| 2438   | Layout 2 | `e0aeec687d41`  |
| 2434   | Layout 2 | `e0aeec687d41`  |
| 2429   | Layout 2 | `e0aeec687d41`  |
| 2421   | Layout 2 | `e0aeec687d41`  |
| 2414   | Layout 2 | `e0aeec687d41`  |
| 2407   | Layout 2 | `e0aeec687d41`  |
| 2401   | Layout 2 | `e0aeec687d41`  |
| 2397   | Layout 2 | `e0aeec687d41`  |
| 2393   | Layout 2 | `e0aeec687d41`  |
| 2384   | Layout 2 | `e0aeec687d41`  |
| 2378   | Layout 2 | `e0aeec687d41`  |
| 2372   | Layout 2 | `e0aeec687d41`  |
| 2358   | Layout 2 | `e0aeec687d41`  |
| 2352   | Layout 2 | `e0aeec687d41`  |
| 2347   | Layout 2 | `e0aeec687d41`  |
| 2343   | Layout 2 | `e0aeec687d41`  |
| 2335   | Layout 2 | `e0aeec687d41`  |
| 2327   | Layout 2 | `e0aeec687d41`  |
| 2324   | Layout 2 | `e0aeec687d41`  |
| 2319   | Layout 2 | `e0aeec687d41`  |
| 2313   | Layout 2 | `e0aeec687d41`  |
| 2308   | Layout 2 | `e0aeec687d41`  |
| 2302   | Layout 2 | `e0aeec687d41`  |
| 2295   | Layout 2 | `e0aeec687d41`  |
| 2290   | Layout 2 | `e0aeec687d41`  |
| 2284   | Layout 2 | `e0aeec687d41`  |
| 2276   | Layout 2 | `e0aeec687d41`  |
| 2269   | Layout 2 | `e0aeec687d41`  |
| 2259   | Layout 2 | `e0aeec687d41`  |
| 2250   | Layout 2 | `e0aeec687d41`  |
| 2243   | Layout 2 | `e0aeec687d41`  |
| 2235   | Layout 2 | `e0aeec687d41`  |
| 2229   | Layout 2 | `e0aeec687d41`  |
| 2224   | Layout 2 | `e0aeec687d41`  |
| 2218   | Layout 2 | `e0aeec687d41`  |
| 2215   | Layout 2 | `e0aeec687d41`  |
| 2207   | Layout 2 | `e0aeec687d41`  |
| 2203   | Layout 2 | `e0aeec687d41`  |
| 2196   | Layout 2 | `e0aeec687d41`  |
| 2192   | Layout 2 | `e0aeec687d41`  |
| 2189   | Layout 2 | `e0aeec687d41`  |
| 2183   | Layout 2 | `e0aeec687d41`  |
| 2179   | Layout 2 | `e0aeec687d41`  |
| 2171   | Layout 2 | `e0aeec687d41`  |
| 2163   | Layout 2 | `e0aeec687d41`  |
| 2156   | Layout 2 | `e0aeec687d41`  |
| 2151   | Layout 2 | `e0aeec687d41`  |
| 2147   | Layout 2 | `e0aeec687d41`  |
| 2142   | Layout 2 | `e0aeec687d41`  |
| 2138   | Layout 2 | `e0aeec687d41`  |
| 2134   | Layout 2 | `e0aeec687d41`  |
| 2130   | Layout 2 | `e0aeec687d41`  |
| 2122   | Layout 2 | `e0aeec687d41`  |
| 2107   | Layout 2 | `e0aeec687d41`  |
| 2098   | Layout 2 | `e0aeec687d41`  |
| 2089   | Layout 2 | `e0aeec687d41`  |
| 2081   | Layout 2 | `e0aeec687d41`  |
| 2073   | Layout 2 | `e0aeec687d41`  |
| 2067   | Layout 2 | `e0aeec687d41`  |
| 2063   | Layout 2 | `e0aeec687d41`  |
| 2059   | Layout 2 | `e0aeec687d41`  |
| 2052   | Layout 2 | `e0aeec687d41`  |
| 2044   | Layout 2 | `e0aeec687d41`  |
| 2039   | Layout 2 | `e0aeec687d41`  |
| 2032   | Layout 2 | `e0aeec687d41`  |
| 2025   | Layout 2 | `e0aeec687d41`  |
| 2011   | Layout 2 | `e0aeec687d41`  |
| 2005   | Layout 2 | `e0aeec687d41`  |
| 2000   | Layout 2 | `e0aeec687d41`  |
| 1996   | Layout 2 | `e0aeec687d41`  |
| 1991   | Layout 2 | `e0aeec687d41`  |
| 1985   | Layout 2 | `e0aeec687d41`  |
| 1980   | Layout 2 | `e0aeec687d41`  |
| 1969   | Layout 2 | `e0aeec687d41`  |
| 1964   | Layout 2 | `e0aeec687d41`  |
| 1958   | Layout 2 | `e0aeec687d41`  |
| 1950   | Layout 2 | `e0aeec687d41`  |
| 1945   | Layout 2 | `e0aeec687d41`  |
| 1937   | Layout 2 | `e0aeec687d41`  |
| 1933   | Layout 2 | `e0aeec687d41`  |
| 1927   | Layout 2 | `e0aeec687d41`  |
| 1921   | Layout 2 | `e0aeec687d41`  |
| 1914   | Layout 2 | `e0aeec687d41`  |
| 1908   | Layout 2 | `e0aeec687d41`  |
| 1897   | Layout 2 | `e0aeec687d41`  |
| 1892   | Layout 2 | `e0aeec687d41`  |
| 1886   | Layout 2 | `e0aeec687d41`  |
| 1881   | Layout 2 | `e0aeec687d41`  |
| 1871   | Layout 2 | `e0aeec687d41`  |
| 1866   | Layout 2 | `e0aeec687d41`  |
| 1862   | Layout 2 | `e0aeec687d41`  |
| 1854   | Layout 2 | `e0aeec687d41`  |
| 1846   | Layout 2 | `e0aeec687d41`  |
| 1838   | Layout 2 | `e0aeec687d41`  |
| 1832   | Layout 2 | `e0aeec687d41`  |
| 1826   | Layout 2 | `e0aeec687d41`  |
| 1822   | Layout 2 | `e0aeec687d41`  |
| 1818   | Layout 2 | `e0aeec687d41`  |
| 1804   | Layout 2 | `e0aeec687d41`  |
| 1794   | Layout 2 | `e0aeec687d41`  |
| 1790   | Layout 2 | `e0aeec687d41`  |
| 1784   | Layout 2 | `e0aeec687d41`  |
| 1774   | Layout 2 | `e0aeec687d41`  |
| 1771   | Layout 2 | `e0aeec687d41`  |
| 1762   | Layout 2 | `e0aeec687d41`  |
| 1759   | Layout 2 | `e0aeec687d41`  |
| 1754   | Layout 2 | `e0aeec687d41`  |
| 1749   | Layout 2 | `e0aeec687d41`  |
| 1743   | Layout 2 | `e0aeec687d41`  |
| 1737   | Layout 2 | `e0aeec687d41`  |
| 1731   | Layout 2 | `e0aeec687d41`  |
| 1725   | Layout 2 | `e0aeec687d41`  |
| 1717   | Layout 2 | `e0aeec687d41`  |
| 1710   | Layout 2 | `e0aeec687d41`  |
| 1704   | Layout 2 | `e0aeec687d41`  |
| 1698   | Layout 1 | `e0aeec687d41`  |
| 1690   | Layout 1 | `e0aeec687d41`  |
| 1685   | Layout 1 | `e0aeec687d41`  |
| 1680   | Layout 1 | `e0aeec687d41`  |
| 1674   | No file  | `e0aeec687d41`  |
| 1668   | No file  | `e0aeec687d41`  |
| 1659   | No file  | `e0aeec687d41`  |
| 1649   | No file  | `e0aeec687d41`  |
| 1642   | No file  | `e0aeec687d41`  |
| 1636   | No file  | `e0aeec687d41`  |
| 1628   | No file  | `e0aeec687d41`  |
| 1622   | No file  | `e0aeec687d41`  |
| 1614   | No file  | `e0aeec687d41`  |
| 1608   | No file  | `e0aeec687d41`  |
| 1602   | No file  | `e0aeec687d41`  |
| 1598   | No file  | `e0aeec687d41`  |
| 1594   | No file  | `e0aeec687d41`  |
| 1590   | No file  | `e0aeec687d41`  |
| 1587   | No file  | `e0aeec687d41`  |
| 1584   | No file  | `e0aeec687d41`  |
| 1579   | No file  | `e0aeec687d41`  |
| 1572   | No file  | `e0aeec687d41`  |
| 1565   | No file  | `e0aeec687d41`  |
| 1559   | No file  | `e0aeec687d41`  |
| 1554   | No file  | `e0aeec687d41`  |
| 1547   | No file  | `e0aeec687d41`  |
| 1537   | No file  | `e0aeec687d41`  |
| 1529   | No file  | `e0aeec687d41`  |
| 1524   | No file  | `e0aeec687d41`  |
| 1519   | No file  | `e0aeec687d41`  |
| 1509   | No file  | `e0aeec687d41`  |
| 1506   | No file  | `e0aeec687d41`  |
| 1504   | No file  | `e0aeec687d41`  |
| 1500   | No file  | `e0aeec687d41`  |
| 1493   | No file  | `e0aeec687d41`  |
| 1489   | No file  | `e0aeec687d41`  |
| 1485   | No file  | `e0aeec687d41`  |
| 1481   | No file  | `e0aeec687d41`  |
| 1474   | No file  | `e0aeec687d41`  |
| 1466   | No file  | `e0aeec687d41`  |
| 1462   | No file  | `e0aeec687d41`  |
| 1459   | No file  | `e0aeec687d41`  |
| 1453   | No file  | `e0aeec687d41`  |
| 1450   | No file  | `e0aeec687d41`  |
| 1445   | No file  | `e0aeec687d41`  |
| 1439   | No file  | `e0aeec687d41`  |
| 1433   | No file  | `e0aeec687d41`  |
| 1430   | No file  | `e0aeec687d41`  |
| 1426   | No file  | `e0aeec687d41`  |
| 1421   | No file  | `e0aeec687d41`  |
| 1417   | No file  | `e0aeec687d41`  |
| 1416   | No file  | `e0aeec687d41`  |
| 1409   | No file  | `e0aeec687d41`  |
| 1405   | No file  | `e0aeec687d41`  |
| 1401   | No file  | `e0aeec687d41`  |
| 1396   | No file  | `e0aeec687d41`  |
| 1391   | No file  | `e0aeec687d41`  |
| 1390   | No file  | `e0aeec687d41`  |
| 1386   | No file  | `e0aeec687d41`  |
| 1381   | No file  | `e0aeec687d41`  |
| 1379   | No file  | `e0aeec687d41`  |
| 1372   | No file  | `e0aeec687d41`  |
| 1366   | No file  | `e0aeec687d41`  |
| 1364   | No file  | `e0aeec687d41`  |
| 1363   | No file  | `e0aeec687d41`  |
| 1360   | No file  | `e0aeec687d41`  |
| 1358   | No file  | `e0aeec687d41`  |
| 1355   | No file  | `e0aeec687d41`  |
| 1351   | No file  | `e0aeec687d41`  |
| 1348   | No file  | `e0aeec687d41`  |
| 1346   | No file  | `e0aeec687d41`  |
| 1341   | No file  | `e0aeec687d41`  |
| 1340   | No file  | `e0aeec687d41`  |
| 1338   | No file  | `e0aeec687d41`  |
| 1335   | No file  | `e0aeec687d41`  |
| 1333   | No file  | `e0aeec687d41`  |
| 1329   | No file  | `e0aeec687d41`  |
| 1327   | No file  | `e0aeec687d41`  |
| 1324   | No file  | `e0aeec687d41`  |
| 1321   | No file  | `e0aeec687d41`  |
| 1319   | No file  | `e0aeec687d41`  |
| 1318   | No file  | `e0aeec687d41`  |
| 1316   | No file  | `e0aeec687d41`  |
| 1313   | No file  | `e0aeec687d41`  |
| 1311   | No file  | `e0aeec687d41`  |
| 1309   | No file  | `e0aeec687d41`  |
| 1304   | No file  | `e0aeec687d41`  |
| 1292   | No file  | `e0aeec687d41`  |
| 1286   | No file  | `e0aeec687d41`  |
| 1280   | No file  | `e0aeec687d41`  |
| 1276   | No file  | `e0aeec687d41`  |
| 1267   | No file  | `e0aeec687d41`  |
| 1261   | No file  | `e0aeec687d41`  |
| 1256   | No file  | `e0aeec687d41`  |
| 1250   | No file  | `e0aeec687d41`  |
| 1246   | No file  | `e0aeec687d41`  |
| 1239   | No file  | `e0aeec687d41`  |
| 1230   | No file  | `e0aeec687d41`  |
| 1226   | No file  | `e0aeec687d41`  |
| 1220   | No file  | `e0aeec687d41`  |
| 1217   | No file  | `e0aeec687d41`  |
| 1211   | No file  | `e0aeec687d41`  |
| 1210   | No file  | `e0aeec687d41`  |
| 1208   | No file  | `e0aeec687d41`  |
| 1203   | No file  | `e0aeec687d41`  |
| 1197   | No file  | `e0aeec687d41`  |
| 1194   | No file  | `e0aeec687d41`  |
| 1192   | No file  | `e0aeec687d41`  |
| 1187   | No file  | `e0aeec687d41`  |
| 1183   | No file  | `e0aeec687d41`  |
| 1177   | No file  | `e0aeec687d41`  |
| 1173   | No file  | `e0aeec687d41`  |
| 1167   | No file  | `e0aeec687d41`  |
| 1164   | No file  | `e0aeec687d41`  |
| 1156   | No file  | `e0aeec687d41`  |
| 1149   | No file  | `e0aeec687d41`  |
| 1144   | No file  | `e0aeec687d41`  |
| 1137   | No file  | `e0aeec687d41`  |
| 1132   | No file  | `e0aeec687d41`  |
| 1127   | No file  | `e0aeec687d41`  |
| 1122   | No file  | `e0aeec687d41`  |
| 1118   | No file  | `e0aeec687d41`  |
| 1114   | No file  | `e0aeec687d41`  |
| 1109   | No file  | `e0aeec687d41`  |
| 1102   | No file  | `e0aeec687d41`  |
| 1096   | No file  | `e0aeec687d41`  |
| 1088   | No file  | `e0aeec687d41`  |
| 1081   | No file  | `e0aeec687d41`  |
| 1076   | No file  | `e0aeec687d41`  |
| 1069   | No file  | `e0aeec687d41`  |
| 1064   | No file  | `e0aeec687d41`  |
| 1058   | No file  | `e0aeec687d41`  |
| 1051   | No file  | `e0aeec687d41`  |
| 1044   | No file  | `e0aeec687d41`  |
| 1036   | No file  | `e0aeec687d41`  |
| 1026   | No file  | `e0aeec687d41`  |
| 1016   | No file  | `e0aeec687d41`  |
| 1009   | No file  | `e0aeec687d41`  |
| 1005   | No file  | `e0aeec687d41`  |
| 1000   | No file  | `e0aeec687d41`  |
| 998    | No file  | `e0aeec687d41`  |
| 990    | No file  | `e0aeec687d41`  |
| 979    | No file  | `e0aeec687d41`  |
| 972    | No file  | `e0aeec687d41`  |
| 963    | No file  | `e0aeec687d41`  |
| 955    | No file  | `e0aeec687d41`  |
| 946    | No file  | `e0aeec687d41`  |
| 938    | No file  | `e0aeec687d41`  |
| 927    | No file  | `e0aeec687d41`  |
| 911    | No file  | `e0aeec687d41`  |
| 904    | No file  | `e0aeec687d41`  |
| 899    | No file  | `e0aeec687d41`  |
| 894    | No file  | `e0aeec687d41`  |
| 885    | No file  | `e0aeec687d41`  |
| 879    | No file  | `e0aeec687d41`  |
| 872    | No file  | `e0aeec687d41`  |
| 864    | No file  | `e0aeec687d41`  |
| 855    | No file  | `e0aeec687d41`  |
| 853    | No file  | `e0aeec687d41`  |
| 845    | No file  | `e0aeec687d41`  |
| 837    | No file  | `e0aeec687d41`  |
| 829    | No file  | `e0aeec687d41`  |
| 822    | No file  | `e0aeec687d41`  |
| 814    | No file  | `e0aeec687d41`  |
| 805    | No file  | `e0aeec687d41`  |
| 794    | No file  | `e0aeec687d41`  |
| 787    | No file  | `e0aeec687d41`  |
| 780    | No file  | `e0aeec687d41`  |
| 771    | No file  | `e0aeec687d41`  |
| 760    | No file  | `e0aeec687d41`  |
| 748    | No file  | `e0aeec687d41`  |
| 741    | No file  | `e0aeec687d41`  |
| 736    | No file  | `e0aeec687d41`  |
| 731    | No file  | `e0aeec687d41`  |
| 723    | No file  | `e0aeec687d41`  |
| 711    | No file  | `e0aeec687d41`  |
| 707    | No file  | `e0aeec687d41`  |
| 697    | No file  | `e0aeec687d41`  |
| 689    | No file  | `e0aeec687d41`  |
| 683    | No file  | `e0aeec687d41`  |
| 678    | No file  | `e0aeec687d41`  |
| 670    | No file  | `e0aeec687d41`  |
| 661    | No file  | `e0aeec687d41`  |
| 656    | No file  | `e0aeec687d41`  |
| 652    | No file  | `e0aeec687d41`  |
| 643    | No file  | `e0aeec687d41`  |
| 637    | No file  | `e0aeec687d41`  |
| 630    | No file  | `e0aeec687d41`  |
| 627    | No file  | `e0aeec687d41`  |
| 621    | No file  | `e0aeec687d41`  |
| 617    | No file  | `e0aeec687d41`  |
| 615    | No file  | `e0aeec687d41`  |
| 606    | No file  | `e0aeec687d41`  |
| 599    | No file  | `e0aeec687d41`  |
| 592    | No file  | `e0aeec687d41`  |
| 586    | No file  | `e0aeec687d41`  |
| 577    | No file  | `e0aeec687d41`  |
| 569    | No file  | `e0aeec687d41`  |
| 561    | No file  | `e0aeec687d41`  |
| 554    | No file  | `e0aeec687d41`  |
| 542    | No file  | `e0aeec687d41`  |
| 532    | No file  | `e0aeec687d41`  |
| 531    | No file  | `e0aeec687d41`  |
| 526    | No file  | `e0aeec687d41`  |
| 521    | No file  | `e0aeec687d41`  |
| 517    | No file  | `e0aeec687d41`  |
| 510    | No file  | `e0aeec687d41`  |
| 508    | No file  | `e0aeec687d41`  |
| 504    | No file  | `e0aeec687d41`  |
| 497    | No file  | `e0aeec687d41`  |
| 491    | No file  | `e0aeec687d41`  |
| 485    | No file  | `e0aeec687d41`  |
| 478    | No file  | `e0aeec687d41`  |
| 472    | No file  | `e0aeec687d41`  |
| 466    | No file  | `e0aeec687d41`  |
| 457    | No file  | `e0aeec687d41`  |
| 452    | No file  | `e0aeec687d41`  |
| 449    | No file  | `e0aeec687d41`  |
| 435    | No file  | `e0aeec687d41`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                      |
| ---------------------------- | -------- | ------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a structure without a row shows as plain text |
| `languagedata_en.loc`        | Optional | Item names (LOC type 0) and structure names (LOC type 6)                  |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `character_key` to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 3.

### File Layout

| Offset              | Type           | Field        | Notes                                        |
| ------------------- | -------------- | ------------ | -------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                 |
| `+0x04`             | u32            | kit_count    | Number of kits; `1` on clients 1784 and 3482 |
| `+0x08`             | Kit[kit_count] | kits         | See Kit                                      |
| `kits+0x00`         | String Table   | string_table | See String Table                             |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `kits` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                   |

### Kit (variable: 4 bytes + entries)

| Offset  | Type               | Field       | Notes                                       |
| ------- | ------------------ | ----------- | ------------------------------------------- |
| `+0x00` | u32                | entry_count | Number of `entries`; 103 on client 3482     |
| `+0x04` | Entry[entry_count] | entries     | See Entry; one per structure the kit places |

### Entry (37 bytes)

| Offset  | Type | Field                 | Notes                                                                                     |
| ------- | ---- | --------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key              | The kit, a packed item key; the same in every entry of a kit                               |
| `+0x04` | u32  | character_key         | The structure placed (`2046` Wooden Fence, `12606` Barricade); unique within a kit          |
| `+0x08` | u32  | use_condition         | Index into `strings`: the condition script (`checksiegetower(0);checkInstallTentLevel(5);`) |
| `+0x0C` | u32  | contents_event_type   | `1` on every entry of clients 1784 and 3482                                                |
| `+0x10` | u32  | contents_event_param1 | `15000` on every entry of client 1784, `5000` on client 3482                               |
| `+0x14` | u32  | icon_image_file       | Index into `strings`: the icon path (`New_Icon/03_ETC/06_Housing/00056071.dds`)            |
| `+0x18` | u32  | description           | Index into `strings`: the Korean description, with `<PAColor>` tags and `\n` escapes        |
| `+0x1C` | u32  | unknown_1a            | `0`, `30000000` or `50000000` on client 3482; see Open Questions                           |
| `+0x20` | u32  | unknown_1e            | `0` on every entry of client 3482                                                          |
| `+0x24` | u8   | unknown_22            | `0`, `1` or `2` on client 3482; see Open Questions                                          |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                       |
| ------- | ------------------ | ------------ | --------------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; 73 on client 3482                                        |
| `+0x04` | pstr[string_count] | strings      | Condition scripts and descriptions UTF-16LE (`is_wide` 1), icon paths UTF-8; each text stored once |

## Layout 3

`character_key` is a u16.

### Entry (35 bytes)

| Offset  | Type | Field                 | Notes                                                                                     |
| ------- | ---- | --------------------- | ----------------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_key | |
| `+0x04` | u16  | character_key | |
| `+0x06` | u32  | use_condition | |
| `+0x0A` | u32  | contents_event_type | |
| `+0x0E` | u32  | contents_event_param1 | |
| `+0x12` | u32  | icon_image_file | |
| `+0x16` | u32  | description | |
| `+0x1A` | u32  | unknown_1a | |
| `+0x1E` | u32  | unknown_1e | |
| `+0x22` | u8   | unknown_22 | |

## Layout 2

The entry ends after `description`. Only the Entry differs from Layout 3.

### Entry (26 bytes)

| Offset  | Type | Field                 | Notes |
| ------- | ---- | --------------------- | ----- |
| `+0x00` | u32  | item_key              |       |
| `+0x04` | u16  | character_key         |       |
| `+0x06` | u32  | use_condition         |       |
| `+0x0A` | u32  | contents_event_type   |       |
| `+0x0E` | u32  | contents_event_param1 |       |
| `+0x12` | u32  | icon_image_file       |       |
| `+0x16` | u32  | description           |       |

## Layout 1

The entry ends after `icon_image_file`: no description. Only the Entry
differs from Layout 2.

### Entry (22 bytes)

| Offset  | Type | Field                 | Notes |
| ------- | ---- | --------------------- | ----- |
| `+0x00` | u32  | item_key              |       |
| `+0x04` | u16  | character_key         |       |
| `+0x06` | u32  | use_condition         |       |
| `+0x0A` | u32  | contents_event_type   |       |
| `+0x0E` | u32  | contents_event_param1 |       |
| `+0x12` | u32  | icon_image_file       |       |

## Field Names

The `SiegeItemInstallation` sheet of the version 1784 server datasheets has
the columns `ItemKey`, `CharacterKey`, `UseCondition`, `ContentsEventType`,
`ContentsEventParam1`, `IconImageFile` and `Description`, one sheet row per
entry, in another order than the file. Matched on (`ItemKey`,
`CharacterKey`):

| Field                 | Column                | Same value (client 1784) | Same value (client 3482) |
| --------------------- | --------------------- | ------------------------ | ------------------------ |
| item_key              | `ItemKey`             | 56 of 56                 | 52 of 103                |
| character_key         | `CharacterKey`        | 56 of 56                 | 52 of 52                 |
| use_condition         | `UseCondition`        | 56 of 56                 | 28 of 52                 |
| contents_event_type   | `ContentsEventType`   | 56 of 56                 | 52 of 52                 |
| contents_event_param1 | `ContentsEventParam1` | 56 of 56                 | 0 of 52                  |
| icon_image_file       | `IconImageFile`       | 56 of 56                 | 52 of 52                 |
| description           | `Description`         | 56 of 56                 | 5 of 52                  |

The client 3482 misses are changed conditions and descriptions and the
parameter `5000` in place of `15000`. The sheet has no column for the three
fields Layout 3 adds.

## Notes

- `use_condition` calls `checksiegetower`, `checksiegetowercharacter`,
  `checkInstallTentLevel`, `checkiskingguild` and, on client 3482,
  `checksiege2024groupno`.
- On client 3482, `unknown_1a` is `30000000` on 6 entries and `50000000` on
  9, all of them with `unknown_22` `1`; these 15 entries (characters `12759`
  to `12790`) are the ones whose condition calls `checksiege2024groupno`.
- The handler (`_bss/itembuildkit/`) shows one row per entry: the kit, the
  structure with its name, the condition, the contents event, the icon and
  the description. It reads all three layouts: the one whose clients cover
  the loaded client first, then the others newest first, and keeps the first
  whose kits end where the string table starts. A Layout 1 entry has no
  description, so its Description cell shows `-`.

## Open Questions

### What the Three Fields Layout 3 Adds Hold

`unknown_1a` (`0`, `30000000`, `50000000`), `unknown_1e` (`0`) and
`unknown_22` (`0`, `1`, `2`) are new on client 2519 and match no sheet
column. `unknown_1a` may be a Silver cost of the 15 newer structures; the
client 3482 Lua reads no cost from the installable list.
