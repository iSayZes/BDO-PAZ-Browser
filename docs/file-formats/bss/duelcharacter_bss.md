# `duelcharacter.bss` Format

## Purpose

The options of Tag Characters (duel characters in the client code), one
record with no header: the quest that opens the item copy of
Marni's Suspicious Device, the fuel item the copy uses and the fuel item
the single copy uses, then values not tied to a meaning yet. On
client 3482 the quest is Black Spirit's Gift (Marni's Suspicious Device)
(chain `21418`, quest `5`), the items Marni's Unstable Fuel (`45026`) and
Marni's Processed Fuel (`320157`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------- | ----- | ------- | --------- |
| 1      | 3258 and later | `duelcharacter.bss` | 59    | -       | -         |

| Layout | File                | Known        | Unknown      |
| ------ | ------------------- | ------------ | ------------ |
| 1      | `duelcharacter.bss` | 12 B (20.3%) | 47 B (79.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `2556011c5e3f`  |
| 3561   | Layout 1 | `2556011c5e3f`  |
| 3537   | Layout 1 | `2556011c5e3f`  |
| 3483   | Layout 1 | `2556011c5e3f`  |
| 3482   | Layout 1 | `2556011c5e3f`  |
| 3474   | Layout 1 | `2556011c5e3f`  |
| 3473   | Layout 1 | `2556011c5e3f`  |
| 3464   | Layout 1 | `2556011c5e3f`  |
| 3458   | Layout 1 | `2556011c5e3f`  |
| 3454   | Layout 1 | `2556011c5e3f`  |
| 3444   | Layout 1 | `2556011c5e3f`  |
| 3435   | Layout 1 | `2556011c5e3f`  |
| 3426   | Layout 1 | `2556011c5e3f`  |
| 3418   | Layout 1 | `2556011c5e3f`  |
| 3412   | Layout 1 | `2556011c5e3f`  |
| 3402   | Layout 1 | `2556011c5e3f`  |
| 3396   | Layout 1 | `2556011c5e3f`  |
| 3387   | Layout 1 | `2556011c5e3f`  |
| 3381   | Layout 1 | `2556011c5e3f`  |
| 3373   | Layout 1 | `2556011c5e3f`  |
| 3364   | Layout 1 | `2556011c5e3f`  |
| 3356   | Layout 1 | `2556011c5e3f`  |
| 3349   | Layout 1 | `2556011c5e3f`  |
| 3342   | Layout 1 | `2556011c5e3f`  |
| 3335   | Layout 1 | `2556011c5e3f`  |
| 3326   | Layout 1 | `2556011c5e3f`  |
| 3321   | Layout 1 | `2556011c5e3f`  |
| 3314   | Layout 1 | `2556011c5e3f`  |
| 3303   | Layout 1 | `2556011c5e3f`  |
| 3302   | Layout 1 | `2556011c5e3f`  |
| 3293   | Layout 1 | `2556011c5e3f`  |
| 3283   | Layout 1 | `2556011c5e3f`  |
| 3275   | Layout 1 | `2556011c5e3f`  |
| 3267   | Layout 1 | `2556011c5e3f`  |
| 3258   | Layout 1 | `2556011c5e3f`  |
| 3251   | No file  | `2556011c5e3f`  |
| 3242   | No file  | `2556011c5e3f`  |
| 3235   | No file  | `2556011c5e3f`  |
| 3229   | No file  | `2556011c5e3f`  |
| 3212   | No file  | `2556011c5e3f`  |
| 3203   | No file  | `2556011c5e3f`  |
| 3193   | No file  | `2556011c5e3f`  |
| 3186   | No file  | `2556011c5e3f`  |
| 3177   | No file  | `2556011c5e3f`  |
| 3169   | No file  | `2556011c5e3f`  |
| 3158   | No file  | `2556011c5e3f`  |
| 3151   | No file  | `2556011c5e3f`  |
| 3144   | No file  | `2556011c5e3f`  |
| 3133   | No file  | `2556011c5e3f`  |
| 3125   | No file  | `2556011c5e3f`  |
| 3118   | No file  | `2556011c5e3f`  |
| 3111   | No file  | `2556011c5e3f`  |
| 3103   | No file  | `2556011c5e3f`  |
| 3095   | No file  | `2556011c5e3f`  |
| 3086   | No file  | `2556011c5e3f`  |
| 3072   | No file  | `2556011c5e3f`  |
| 3062   | No file  | `2556011c5e3f`  |
| 3052   | No file  | `2556011c5e3f`  |
| 3045   | No file  | `2556011c5e3f`  |
| 3037   | No file  | `2556011c5e3f`  |
| 3030   | No file  | `2556011c5e3f`  |
| 3021   | No file  | `2556011c5e3f`  |
| 3012   | No file  | `2556011c5e3f`  |
| 3002   | No file  | `2556011c5e3f`  |
| 2995   | No file  | `2556011c5e3f`  |
| 2987   | No file  | `2556011c5e3f`  |
| 2978   | No file  | `2556011c5e3f`  |
| 2970   | No file  | `2556011c5e3f`  |
| 2959   | No file  | `2556011c5e3f`  |
| 2951   | No file  | `2556011c5e3f`  |
| 2942   | No file  | `2556011c5e3f`  |
| 2935   | No file  | `2556011c5e3f`  |
| 2932   | No file  | `2556011c5e3f`  |
| 2923   | No file  | `2556011c5e3f`  |
| 2919   | No file  | `2556011c5e3f`  |
| 2907   | No file  | `2556011c5e3f`  |
| 2900   | No file  | `2556011c5e3f`  |
| 2891   | No file  | `2556011c5e3f`  |
| 2882   | No file  | `2556011c5e3f`  |
| 2872   | No file  | `2556011c5e3f`  |
| 2863   | No file  | `2556011c5e3f`  |
| 2855   | No file  | `2556011c5e3f`  |
| 2849   | No file  | `2556011c5e3f`  |
| 2844   | No file  | `2556011c5e3f`  |
| 2834   | No file  | `2556011c5e3f`  |
| 2825   | No file  | `2556011c5e3f`  |
| 2819   | No file  | `2556011c5e3f`  |
| 2811   | No file  | `2556011c5e3f`  |
| 2803   | No file  | `2556011c5e3f`  |
| 2794   | No file  | `2556011c5e3f`  |
| 2783   | No file  | `2556011c5e3f`  |
| 2774   | No file  | `2556011c5e3f`  |
| 2765   | No file  | `2556011c5e3f`  |
| 2756   | No file  | `2556011c5e3f`  |
| 2750   | No file  | `2556011c5e3f`  |
| 2743   | No file  | `2556011c5e3f`  |
| 2736   | No file  | `2556011c5e3f`  |
| 2726   | No file  | `2556011c5e3f`  |
| 2717   | No file  | `2556011c5e3f`  |
| 2709   | No file  | `2556011c5e3f`  |
| 2703   | No file  | `2556011c5e3f`  |
| 2695   | No file  | `2556011c5e3f`  |
| 2684   | No file  | `2556011c5e3f`  |
| 2672   | No file  | `2556011c5e3f`  |
| 2665   | No file  | `2556011c5e3f`  |
| 2657   | No file  | `2556011c5e3f`  |
| 2649   | No file  | `2556011c5e3f`  |
| 2644   | No file  | `2556011c5e3f`  |
| 2637   | No file  | `2556011c5e3f`  |
| 2629   | No file  | `2556011c5e3f`  |
| 2619   | No file  | `2556011c5e3f`  |
| 2612   | No file  | `2556011c5e3f`  |
| 2606   | No file  | `2556011c5e3f`  |
| 2602   | No file  | `2556011c5e3f`  |
| 2601   | No file  | `2556011c5e3f`  |
| 2592   | No file  | `2556011c5e3f`  |
| 2583   | No file  | `2556011c5e3f`  |
| 2575   | No file  | `2556011c5e3f`  |
| 2567   | No file  | `2556011c5e3f`  |
| 2560   | No file  | `2556011c5e3f`  |
| 2553   | No file  | `2556011c5e3f`  |
| 2545   | No file  | `2556011c5e3f`  |
| 2538   | No file  | `2556011c5e3f`  |
| 2529   | No file  | `2556011c5e3f`  |
| 2519   | No file  | `2556011c5e3f`  |
| 2513   | No file  | `2556011c5e3f`  |
| 2510   | No file  | `2556011c5e3f`  |
| 2507   | No file  | `2556011c5e3f`  |
| 2503   | No file  | `2556011c5e3f`  |
| 2498   | No file  | `2556011c5e3f`  |
| 2492   | No file  | `2556011c5e3f`  |
| 2487   | No file  | `2556011c5e3f`  |
| 2480   | No file  | `2556011c5e3f`  |
| 2474   | No file  | `2556011c5e3f`  |
| 2468   | No file  | `2556011c5e3f`  |
| 2460   | No file  | `2556011c5e3f`  |
| 2453   | No file  | `2556011c5e3f`  |
| 2444   | No file  | `2556011c5e3f`  |
| 2438   | No file  | `2556011c5e3f`  |
| 2434   | No file  | `2556011c5e3f`  |
| 2429   | No file  | `2556011c5e3f`  |
| 2421   | No file  | `2556011c5e3f`  |
| 2414   | No file  | `2556011c5e3f`  |
| 2407   | No file  | `2556011c5e3f`  |
| 2401   | No file  | `2556011c5e3f`  |
| 2397   | No file  | `2556011c5e3f`  |
| 2393   | No file  | `2556011c5e3f`  |
| 2384   | No file  | `2556011c5e3f`  |
| 2378   | No file  | `2556011c5e3f`  |
| 2372   | No file  | `2556011c5e3f`  |
| 2358   | No file  | `2556011c5e3f`  |
| 2352   | No file  | `2556011c5e3f`  |
| 2347   | No file  | `2556011c5e3f`  |
| 2343   | No file  | `2556011c5e3f`  |
| 2335   | No file  | `2556011c5e3f`  |
| 2327   | No file  | `2556011c5e3f`  |
| 2324   | No file  | `2556011c5e3f`  |
| 2319   | No file  | `2556011c5e3f`  |
| 2313   | No file  | `2556011c5e3f`  |
| 2308   | No file  | `2556011c5e3f`  |
| 2302   | No file  | `2556011c5e3f`  |
| 2295   | No file  | `2556011c5e3f`  |
| 2290   | No file  | `2556011c5e3f`  |
| 2284   | No file  | `2556011c5e3f`  |
| 2276   | No file  | `2556011c5e3f`  |
| 2269   | No file  | `2556011c5e3f`  |
| 2259   | No file  | `2556011c5e3f`  |
| 2250   | No file  | `2556011c5e3f`  |
| 2243   | No file  | `2556011c5e3f`  |
| 2235   | No file  | `2556011c5e3f`  |
| 2229   | No file  | `2556011c5e3f`  |
| 2224   | No file  | `2556011c5e3f`  |
| 2218   | No file  | `2556011c5e3f`  |
| 2215   | No file  | `2556011c5e3f`  |
| 2207   | No file  | `2556011c5e3f`  |
| 2203   | No file  | `2556011c5e3f`  |
| 2196   | No file  | `2556011c5e3f`  |
| 2192   | No file  | `2556011c5e3f`  |
| 2189   | No file  | `2556011c5e3f`  |
| 2183   | No file  | `2556011c5e3f`  |
| 2179   | No file  | `2556011c5e3f`  |
| 2171   | No file  | `2556011c5e3f`  |
| 2163   | No file  | `2556011c5e3f`  |
| 2156   | No file  | `2556011c5e3f`  |
| 2151   | No file  | `2556011c5e3f`  |
| 2147   | No file  | `2556011c5e3f`  |
| 2142   | No file  | `2556011c5e3f`  |
| 2138   | No file  | `2556011c5e3f`  |
| 2134   | No file  | `2556011c5e3f`  |
| 2130   | No file  | `2556011c5e3f`  |
| 2122   | No file  | `2556011c5e3f`  |
| 2107   | No file  | `2556011c5e3f`  |
| 2098   | No file  | `2556011c5e3f`  |
| 2089   | No file  | `2556011c5e3f`  |
| 2081   | No file  | `2556011c5e3f`  |
| 2073   | No file  | `2556011c5e3f`  |
| 2067   | No file  | `2556011c5e3f`  |
| 2063   | No file  | `2556011c5e3f`  |
| 2059   | No file  | `2556011c5e3f`  |
| 2052   | No file  | `2556011c5e3f`  |
| 2044   | No file  | `2556011c5e3f`  |
| 2039   | No file  | `2556011c5e3f`  |
| 2032   | No file  | `2556011c5e3f`  |
| 2025   | No file  | `2556011c5e3f`  |
| 2011   | No file  | `2556011c5e3f`  |
| 2005   | No file  | `2556011c5e3f`  |
| 2000   | No file  | `2556011c5e3f`  |
| 1996   | No file  | `2556011c5e3f`  |
| 1991   | No file  | `2556011c5e3f`  |
| 1985   | No file  | `2556011c5e3f`  |
| 1980   | No file  | `2556011c5e3f`  |
| 1969   | No file  | `2556011c5e3f`  |
| 1964   | No file  | `2556011c5e3f`  |
| 1958   | No file  | `2556011c5e3f`  |
| 1950   | No file  | `2556011c5e3f`  |
| 1945   | No file  | `2556011c5e3f`  |
| 1937   | No file  | `2556011c5e3f`  |
| 1933   | No file  | `2556011c5e3f`  |
| 1927   | No file  | `2556011c5e3f`  |
| 1921   | No file  | `2556011c5e3f`  |
| 1914   | No file  | `2556011c5e3f`  |
| 1908   | No file  | `2556011c5e3f`  |
| 1897   | No file  | `2556011c5e3f`  |
| 1892   | No file  | `2556011c5e3f`  |
| 1886   | No file  | `2556011c5e3f`  |
| 1881   | No file  | `2556011c5e3f`  |
| 1871   | No file  | `2556011c5e3f`  |
| 1866   | No file  | `2556011c5e3f`  |
| 1862   | No file  | `2556011c5e3f`  |
| 1854   | No file  | `2556011c5e3f`  |
| 1846   | No file  | `2556011c5e3f`  |
| 1838   | No file  | `2556011c5e3f`  |
| 1832   | No file  | `2556011c5e3f`  |
| 1826   | No file  | `2556011c5e3f`  |
| 1822   | No file  | `2556011c5e3f`  |
| 1818   | No file  | `2556011c5e3f`  |
| 1804   | No file  | `2556011c5e3f`  |
| 1794   | No file  | `2556011c5e3f`  |
| 1790   | No file  | `2556011c5e3f`  |
| 1784   | No file  | `2556011c5e3f`  |
| 1774   | No file  | `2556011c5e3f`  |
| 1771   | No file  | `2556011c5e3f`  |
| 1762   | No file  | `2556011c5e3f`  |
| 1759   | No file  | `2556011c5e3f`  |
| 1754   | No file  | `2556011c5e3f`  |
| 1749   | No file  | `2556011c5e3f`  |
| 1743   | No file  | `2556011c5e3f`  |
| 1737   | No file  | `2556011c5e3f`  |
| 1731   | No file  | `2556011c5e3f`  |
| 1725   | No file  | `2556011c5e3f`  |
| 1717   | No file  | `2556011c5e3f`  |
| 1710   | No file  | `2556011c5e3f`  |
| 1704   | No file  | `2556011c5e3f`  |
| 1698   | No file  | `2556011c5e3f`  |
| 1690   | No file  | `2556011c5e3f`  |
| 1685   | No file  | `2556011c5e3f`  |
| 1680   | No file  | `2556011c5e3f`  |
| 1674   | No file  | `2556011c5e3f`  |
| 1668   | No file  | `2556011c5e3f`  |
| 1659   | No file  | `2556011c5e3f`  |
| 1649   | No file  | `2556011c5e3f`  |
| 1642   | No file  | `2556011c5e3f`  |
| 1636   | No file  | `2556011c5e3f`  |
| 1628   | No file  | `2556011c5e3f`  |
| 1622   | No file  | `2556011c5e3f`  |
| 1614   | No file  | `2556011c5e3f`  |
| 1608   | No file  | `2556011c5e3f`  |
| 1602   | No file  | `2556011c5e3f`  |
| 1598   | No file  | `2556011c5e3f`  |
| 1594   | No file  | `2556011c5e3f`  |
| 1590   | No file  | `2556011c5e3f`  |
| 1587   | No file  | `2556011c5e3f`  |
| 1584   | No file  | `2556011c5e3f`  |
| 1579   | No file  | `2556011c5e3f`  |
| 1572   | No file  | `2556011c5e3f`  |
| 1565   | No file  | `2556011c5e3f`  |
| 1559   | No file  | `2556011c5e3f`  |
| 1554   | No file  | `2556011c5e3f`  |
| 1547   | No file  | `2556011c5e3f`  |
| 1537   | No file  | `2556011c5e3f`  |
| 1529   | No file  | `2556011c5e3f`  |
| 1524   | No file  | `2556011c5e3f`  |
| 1519   | No file  | `2556011c5e3f`  |
| 1509   | No file  | `2556011c5e3f`  |
| 1506   | No file  | `2556011c5e3f`  |
| 1504   | No file  | `2556011c5e3f`  |
| 1500   | No file  | `2556011c5e3f`  |
| 1493   | No file  | `2556011c5e3f`  |
| 1489   | No file  | `2556011c5e3f`  |
| 1485   | No file  | `2556011c5e3f`  |
| 1481   | No file  | `2556011c5e3f`  |
| 1474   | No file  | `2556011c5e3f`  |
| 1466   | No file  | `2556011c5e3f`  |
| 1462   | No file  | `2556011c5e3f`  |
| 1459   | No file  | `2556011c5e3f`  |
| 1453   | No file  | `2556011c5e3f`  |
| 1450   | No file  | `2556011c5e3f`  |
| 1445   | No file  | `2556011c5e3f`  |
| 1439   | No file  | `2556011c5e3f`  |
| 1433   | No file  | `2556011c5e3f`  |
| 1430   | No file  | `2556011c5e3f`  |
| 1426   | No file  | `2556011c5e3f`  |
| 1421   | No file  | `2556011c5e3f`  |
| 1417   | No file  | `2556011c5e3f`  |
| 1416   | No file  | `2556011c5e3f`  |
| 1409   | No file  | `2556011c5e3f`  |
| 1405   | No file  | `2556011c5e3f`  |
| 1401   | No file  | `2556011c5e3f`  |
| 1396   | No file  | `2556011c5e3f`  |
| 1391   | No file  | `2556011c5e3f`  |
| 1390   | No file  | `2556011c5e3f`  |
| 1386   | No file  | `2556011c5e3f`  |
| 1381   | No file  | `2556011c5e3f`  |
| 1379   | No file  | `2556011c5e3f`  |
| 1372   | No file  | `2556011c5e3f`  |
| 1366   | No file  | `2556011c5e3f`  |
| 1364   | No file  | `2556011c5e3f`  |
| 1363   | No file  | `2556011c5e3f`  |
| 1360   | No file  | `2556011c5e3f`  |
| 1358   | No file  | `2556011c5e3f`  |
| 1355   | No file  | `2556011c5e3f`  |
| 1351   | No file  | `2556011c5e3f`  |
| 1348   | No file  | `2556011c5e3f`  |
| 1346   | No file  | `2556011c5e3f`  |
| 1341   | No file  | `2556011c5e3f`  |
| 1340   | No file  | `2556011c5e3f`  |
| 1338   | No file  | `2556011c5e3f`  |
| 1335   | No file  | `2556011c5e3f`  |
| 1333   | No file  | `2556011c5e3f`  |
| 1329   | No file  | `2556011c5e3f`  |
| 1327   | No file  | `2556011c5e3f`  |
| 1324   | No file  | `2556011c5e3f`  |
| 1321   | No file  | `2556011c5e3f`  |
| 1319   | No file  | `2556011c5e3f`  |
| 1318   | No file  | `2556011c5e3f`  |
| 1316   | No file  | `2556011c5e3f`  |
| 1313   | No file  | `2556011c5e3f`  |
| 1311   | No file  | `2556011c5e3f`  |
| 1309   | No file  | `2556011c5e3f`  |
| 1304   | No file  | `2556011c5e3f`  |
| 1292   | No file  | `2556011c5e3f`  |
| 1286   | No file  | `2556011c5e3f`  |
| 1280   | No file  | `2556011c5e3f`  |
| 1276   | No file  | `2556011c5e3f`  |
| 1267   | No file  | `2556011c5e3f`  |
| 1261   | No file  | `2556011c5e3f`  |
| 1256   | No file  | `2556011c5e3f`  |
| 1250   | No file  | `2556011c5e3f`  |
| 1246   | No file  | `2556011c5e3f`  |
| 1239   | No file  | `2556011c5e3f`  |
| 1230   | No file  | `2556011c5e3f`  |
| 1226   | No file  | `2556011c5e3f`  |
| 1220   | No file  | `2556011c5e3f`  |
| 1217   | No file  | `2556011c5e3f`  |
| 1211   | No file  | `2556011c5e3f`  |
| 1210   | No file  | `2556011c5e3f`  |
| 1208   | No file  | `2556011c5e3f`  |
| 1203   | No file  | `2556011c5e3f`  |
| 1197   | No file  | `2556011c5e3f`  |
| 1194   | No file  | `2556011c5e3f`  |
| 1192   | No file  | `2556011c5e3f`  |
| 1187   | No file  | `2556011c5e3f`  |
| 1183   | No file  | `2556011c5e3f`  |
| 1177   | No file  | `2556011c5e3f`  |
| 1173   | No file  | `2556011c5e3f`  |
| 1167   | No file  | `2556011c5e3f`  |
| 1164   | No file  | `2556011c5e3f`  |
| 1156   | No file  | `2556011c5e3f`  |
| 1149   | No file  | `2556011c5e3f`  |
| 1144   | No file  | `2556011c5e3f`  |
| 1137   | No file  | `2556011c5e3f`  |
| 1132   | No file  | `2556011c5e3f`  |
| 1127   | No file  | `2556011c5e3f`  |
| 1122   | No file  | `2556011c5e3f`  |
| 1118   | No file  | `2556011c5e3f`  |
| 1114   | No file  | `2556011c5e3f`  |
| 1109   | No file  | `2556011c5e3f`  |
| 1102   | No file  | `2556011c5e3f`  |
| 1096   | No file  | `2556011c5e3f`  |
| 1088   | No file  | `2556011c5e3f`  |
| 1081   | No file  | `2556011c5e3f`  |
| 1076   | No file  | `2556011c5e3f`  |
| 1069   | No file  | `2556011c5e3f`  |
| 1064   | No file  | `2556011c5e3f`  |
| 1058   | No file  | `2556011c5e3f`  |
| 1051   | No file  | `2556011c5e3f`  |
| 1044   | No file  | `2556011c5e3f`  |
| 1036   | No file  | `2556011c5e3f`  |
| 1026   | No file  | `2556011c5e3f`  |
| 1016   | No file  | `2556011c5e3f`  |
| 1009   | No file  | `2556011c5e3f`  |
| 1005   | No file  | `2556011c5e3f`  |
| 1000   | No file  | `2556011c5e3f`  |
| 998    | No file  | `2556011c5e3f`  |
| 990    | No file  | `2556011c5e3f`  |
| 979    | No file  | `2556011c5e3f`  |
| 972    | No file  | `2556011c5e3f`  |
| 963    | No file  | `2556011c5e3f`  |
| 955    | No file  | `2556011c5e3f`  |
| 946    | No file  | `2556011c5e3f`  |
| 938    | No file  | `2556011c5e3f`  |
| 927    | No file  | `2556011c5e3f`  |
| 911    | No file  | `2556011c5e3f`  |
| 904    | No file  | `2556011c5e3f`  |
| 899    | No file  | `2556011c5e3f`  |
| 894    | No file  | `2556011c5e3f`  |
| 885    | No file  | `2556011c5e3f`  |
| 879    | No file  | `2556011c5e3f`  |
| 872    | No file  | `2556011c5e3f`  |
| 864    | No file  | `2556011c5e3f`  |
| 855    | No file  | `2556011c5e3f`  |
| 853    | No file  | `2556011c5e3f`  |
| 845    | No file  | `2556011c5e3f`  |
| 837    | No file  | `2556011c5e3f`  |
| 829    | No file  | `2556011c5e3f`  |
| 822    | No file  | `2556011c5e3f`  |
| 814    | No file  | `2556011c5e3f`  |
| 805    | No file  | `2556011c5e3f`  |
| 794    | No file  | `2556011c5e3f`  |
| 787    | No file  | `2556011c5e3f`  |
| 780    | No file  | `2556011c5e3f`  |
| 771    | No file  | `2556011c5e3f`  |
| 760    | No file  | `2556011c5e3f`  |
| 748    | No file  | `2556011c5e3f`  |
| 741    | No file  | `2556011c5e3f`  |
| 736    | No file  | `2556011c5e3f`  |
| 731    | No file  | `2556011c5e3f`  |
| 723    | No file  | `2556011c5e3f`  |
| 711    | No file  | `2556011c5e3f`  |
| 707    | No file  | `2556011c5e3f`  |
| 697    | No file  | `2556011c5e3f`  |
| 689    | No file  | `2556011c5e3f`  |
| 683    | No file  | `2556011c5e3f`  |
| 678    | No file  | `2556011c5e3f`  |
| 670    | No file  | `2556011c5e3f`  |
| 661    | No file  | `2556011c5e3f`  |
| 656    | No file  | `2556011c5e3f`  |
| 652    | No file  | `2556011c5e3f`  |
| 643    | No file  | `2556011c5e3f`  |
| 637    | No file  | `2556011c5e3f`  |
| 630    | No file  | `2556011c5e3f`  |
| 627    | No file  | `2556011c5e3f`  |
| 621    | No file  | `2556011c5e3f`  |
| 617    | No file  | `2556011c5e3f`  |
| 615    | No file  | `2556011c5e3f`  |
| 606    | No file  | `2556011c5e3f`  |
| 599    | No file  | `2556011c5e3f`  |
| 592    | No file  | `2556011c5e3f`  |
| 586    | No file  | `2556011c5e3f`  |
| 577    | No file  | `2556011c5e3f`  |
| 569    | No file  | `2556011c5e3f`  |
| 561    | No file  | `2556011c5e3f`  |
| 554    | No file  | `2556011c5e3f`  |
| 542    | No file  | `2556011c5e3f`  |
| 532    | No file  | `2556011c5e3f`  |
| 531    | No file  | `2556011c5e3f`  |
| 526    | No file  | `2556011c5e3f`  |
| 521    | No file  | `2556011c5e3f`  |
| 517    | No file  | `2556011c5e3f`  |
| 510    | No file  | `2556011c5e3f`  |
| 508    | No file  | `2556011c5e3f`  |
| 504    | No file  | `2556011c5e3f`  |
| 497    | No file  | `2556011c5e3f`  |
| 491    | No file  | `2556011c5e3f`  |
| 485    | No file  | `2556011c5e3f`  |
| 478    | No file  | `2556011c5e3f`  |
| 472    | No file  | `2556011c5e3f`  |
| 466    | No file  | `2556011c5e3f`  |
| 457    | No file  | `2556011c5e3f`  |
| 452    | No file  | `2556011c5e3f`  |
| 449    | No file  | `2556011c5e3f`  |
| 435    | No file  | `2556011c5e3f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                              |
| --------------------- | -------- | ------------------------------------------------- |
| `languagedata_en.loc` | Optional | Quest title (LOC type 18) and item names (type 0) |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type | Field                         | Notes                                                                                   |
| ------- | ---- | ----------------------------- | --------------------------------------------------------------------------------------- |
| `+0x00` | u32  | item_copy_quest               | Packed quest ID: low u16 quest chain, high u16 quest (`349098` = chain 21418, quest 5) |
| `+0x04` | u32  | need_item_for_copy            | Item key of the item copy fuel (`45026`, enhancement level 0)                          |
| `+0x08` | u32  | need_item_for_individual_copy | Item key of the single copy fuel (`320157`)                                            |
| `+0x0C` | u32  | unknown_0c                    | `1500` (client 3482); see Open Questions                                                |
| `+0x10` | u32  | unknown_10                    | `100000000` (client 3482); see Open Questions                                           |
| `+0x14` | u32  | unknown_14                    | `0` (client 3482)                                                                       |
| `+0x18` | u32  | unknown_18                    | `0` (client 3482)                                                                       |
| `+0x1C` | u32  | unknown_1c                    | `0` (client 3482)                                                                       |
| `+0x20` | u32  | unknown_20                    | `2000` (client 3482)                                                                    |
| `+0x24` | u32  | unknown_24                    | `0` (client 3482)                                                                       |
| `+0x28` | u32  | unknown_28                    | `1` (client 3482)                                                                       |
| `+0x2C` | u32  | unknown_2c                    | `1` (client 3482)                                                                       |
| `+0x30` | u32  | unknown_30                    | `0` (client 3482)                                                                       |
| `+0x34` | u32 | unknown_38_count | Number of `unknown_38` values: `2` (clients 3302 to 3537), `3` (client 3561) |
| `+0x38` | u8[unknown_38_count] | unknown_38 | `5, 7` (client 3302), `20, 21` (client 3482), `32, 24` (client 3537), `8, 34, 35` (client 3561) |

## Field Names

No sheet of the version 1784 server datasheets holds the table, and client
1784 ships no `duelcharacter.bss`. The three names follow the client Lua
(3482) that reads them and the records they point at:

| Field                         | Lua call                                         | Evidence (client 3482)                                                                 |
| ----------------------------- | ------------------------------------------------ | -------------------------------------------------------------------------------------- |
| item_copy_quest               | `ToClient_isClearedDuelCharacterItemCopyQuest()` | The quest's text says the player can now use Marni's Suspicious Device in the Tag Character menu |
| need_item_for_copy            | `ToClient_getNeedItemForDuelCopy()`              | Marni's Unstable Fuel, "Used to copy gear so that 2 tagged characters can use it at the same time" |
| need_item_for_individual_copy | `ToClient_getNeedItemForIndividuelCopy()`        | Marni's Processed Fuel, used "to use the Single Copy function"                          |

`panel_window_equip_charactertag_itemcopy_all_1.luac` passes both item
keys to `getItemEnchantStaticStatus()`.

## Notes

- The decompiled version 1784 server code names `DuelCharacterExpValue` with
  `_mainCharacterExpRate`, `_subCharacterExpRate` and
  `_mainCharacterSkillExpRate` under `LocalizingOption`, not under this
  table.

## Open Questions

### What the `unknown_38` List Holds

The values change with the client: `5, 7` on 3302, `20, 21` on 3482,
`32, 24` on 3537 and `8, 34, 35` on 3561. They could be class numbers
(`CppEnums.ClassType`), but no Lua getter returns the list.

### What the Unknown Values Hold

`unknown_0c` (`1500`), `unknown_10` (`100000000`), `unknown_20` (`2000`),
`unknown_28` and `unknown_2c` (`1`) and the `unknown_38` list have no Lua
getter that returns them as is. The item copy window
reads two fuel counts, `ToClient_getCopyItemForDuelNeedItemCount()` and
`ToClient_getAddCopyItemForDuelNeedItemCount()`; they are leads for
`unknown_0c` and one more field, but no data ties a count to an offset.
