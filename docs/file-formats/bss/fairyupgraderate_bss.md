# `fairyupgraderate.bss` Format

## Purpose

Defines the **Sprouting** success rates for fairies. Sprouting is the attempt to
raise a max-level fairy into the next grade, and it consumes fairy-growth wine.
Each wine consumed adds a fixed slice of success chance, so the file stores, per
grade transition and per usable item, the chance contributed by **one** item and
the item count that reaches a guaranteed 100%.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                   | Bytes | Records           | Row bytes |
| ------ | ------------- | ---------------------- | ----- | ----------------- | --------- |
| 3      | 805 and later | `fairyupgraderate.bss` | 143   | 3 Record, 6 Entry | 16        |
| 2      | 689 to 794    | `fairyupgraderate.bss` | 127   | 6 Entry, 3 Record | 16        |
| 1      | 683           | `fairyupgraderate.bss` | 20    | 4 Record          | 4         |

| Layout | File                   | Known         | Unknown    |
| ------ | ---------------------- | ------------- | ---------- |
| 3      | `fairyupgraderate.bss` | 140 B (97.9%) | 3 B (2.1%) |
| 2      | `fairyupgraderate.bss` | 124 B (97.6%) | 3 B (2.4%) |
| 1      | `fairyupgraderate.bss` | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `8241bbc78dc2`  |
| 3561   | Layout 3 | `8241bbc78dc2`  |
| 3537   | Layout 3 | `8241bbc78dc2`  |
| 3483   | Layout 3 | `8241bbc78dc2`  |
| 3482   | Layout 3 | `8241bbc78dc2`  |
| 3474   | Layout 3 | `8241bbc78dc2`  |
| 3473   | Layout 3 | `8241bbc78dc2`  |
| 3464   | Layout 3 | `8241bbc78dc2`  |
| 3458   | Layout 3 | `8241bbc78dc2`  |
| 3454   | Layout 3 | `8241bbc78dc2`  |
| 3444   | Layout 3 | `8241bbc78dc2`  |
| 3435   | Layout 3 | `8241bbc78dc2`  |
| 3426   | Layout 3 | `8241bbc78dc2`  |
| 3418   | Layout 3 | `8241bbc78dc2`  |
| 3412   | Layout 3 | `8241bbc78dc2`  |
| 3402   | Layout 3 | `8241bbc78dc2`  |
| 3396   | Layout 3 | `8241bbc78dc2`  |
| 3387   | Layout 3 | `8241bbc78dc2`  |
| 3381   | Layout 3 | `8241bbc78dc2`  |
| 3373   | Layout 3 | `8241bbc78dc2`  |
| 3364   | Layout 3 | `8241bbc78dc2`  |
| 3356   | Layout 3 | `8241bbc78dc2`  |
| 3349   | Layout 3 | `8241bbc78dc2`  |
| 3342   | Layout 3 | `8241bbc78dc2`  |
| 3335   | Layout 3 | `8241bbc78dc2`  |
| 3326   | Layout 3 | `8241bbc78dc2`  |
| 3321   | Layout 3 | `8241bbc78dc2`  |
| 3314   | Layout 3 | `8241bbc78dc2`  |
| 3303   | Layout 3 | `8241bbc78dc2`  |
| 3302   | Layout 3 | `8241bbc78dc2`  |
| 3293   | Layout 3 | `8241bbc78dc2`  |
| 3283   | Layout 3 | `8241bbc78dc2`  |
| 3275   | Layout 3 | `8241bbc78dc2`  |
| 3267   | Layout 3 | `8241bbc78dc2`  |
| 3258   | Layout 3 | `8241bbc78dc2`  |
| 3251   | Layout 3 | `8241bbc78dc2`  |
| 3242   | Layout 3 | `8241bbc78dc2`  |
| 3235   | Layout 3 | `8241bbc78dc2`  |
| 3229   | Layout 3 | `8241bbc78dc2`  |
| 3212   | Layout 3 | `8241bbc78dc2`  |
| 3203   | Layout 3 | `8241bbc78dc2`  |
| 3193   | Layout 3 | `8241bbc78dc2`  |
| 3186   | Layout 3 | `8241bbc78dc2`  |
| 3177   | Layout 3 | `8241bbc78dc2`  |
| 3169   | Layout 3 | `8241bbc78dc2`  |
| 3158   | Layout 3 | `8241bbc78dc2`  |
| 3151   | Layout 3 | `8241bbc78dc2`  |
| 3144   | Layout 3 | `8241bbc78dc2`  |
| 3133   | Layout 3 | `8241bbc78dc2`  |
| 3125   | Layout 3 | `8241bbc78dc2`  |
| 3118   | Layout 3 | `8241bbc78dc2`  |
| 3111   | Layout 3 | `8241bbc78dc2`  |
| 3103   | Layout 3 | `8241bbc78dc2`  |
| 3095   | Layout 3 | `8241bbc78dc2`  |
| 3086   | Layout 3 | `8241bbc78dc2`  |
| 3072   | Layout 3 | `8241bbc78dc2`  |
| 3062   | Layout 3 | `8241bbc78dc2`  |
| 3052   | Layout 3 | `8241bbc78dc2`  |
| 3045   | Layout 3 | `8241bbc78dc2`  |
| 3037   | Layout 3 | `8241bbc78dc2`  |
| 3030   | Layout 3 | `8241bbc78dc2`  |
| 3021   | Layout 3 | `8241bbc78dc2`  |
| 3012   | Layout 3 | `8241bbc78dc2`  |
| 3002   | Layout 3 | `8241bbc78dc2`  |
| 2995   | Layout 3 | `8241bbc78dc2`  |
| 2987   | Layout 3 | `8241bbc78dc2`  |
| 2978   | Layout 3 | `8241bbc78dc2`  |
| 2970   | Layout 3 | `8241bbc78dc2`  |
| 2959   | Layout 3 | `8241bbc78dc2`  |
| 2951   | Layout 3 | `8241bbc78dc2`  |
| 2942   | Layout 3 | `8241bbc78dc2`  |
| 2935   | Layout 3 | `8241bbc78dc2`  |
| 2932   | Layout 3 | `8241bbc78dc2`  |
| 2923   | Layout 3 | `8241bbc78dc2`  |
| 2919   | Layout 3 | `8241bbc78dc2`  |
| 2907   | Layout 3 | `8241bbc78dc2`  |
| 2900   | Layout 3 | `8241bbc78dc2`  |
| 2891   | Layout 3 | `8241bbc78dc2`  |
| 2882   | Layout 3 | `8241bbc78dc2`  |
| 2872   | Layout 3 | `8241bbc78dc2`  |
| 2863   | Layout 3 | `8241bbc78dc2`  |
| 2855   | Layout 3 | `8241bbc78dc2`  |
| 2849   | Layout 3 | `8241bbc78dc2`  |
| 2844   | Layout 3 | `8241bbc78dc2`  |
| 2834   | Layout 3 | `8241bbc78dc2`  |
| 2825   | Layout 3 | `8241bbc78dc2`  |
| 2819   | Layout 3 | `8241bbc78dc2`  |
| 2811   | Layout 3 | `8241bbc78dc2`  |
| 2803   | Layout 3 | `8241bbc78dc2`  |
| 2794   | Layout 3 | `8241bbc78dc2`  |
| 2783   | Layout 3 | `8241bbc78dc2`  |
| 2774   | Layout 3 | `8241bbc78dc2`  |
| 2765   | Layout 3 | `8241bbc78dc2`  |
| 2756   | Layout 3 | `8241bbc78dc2`  |
| 2750   | Layout 3 | `8241bbc78dc2`  |
| 2743   | Layout 3 | `8241bbc78dc2`  |
| 2736   | Layout 3 | `8241bbc78dc2`  |
| 2726   | Layout 3 | `8241bbc78dc2`  |
| 2717   | Layout 3 | `8241bbc78dc2`  |
| 2709   | Layout 3 | `8241bbc78dc2`  |
| 2703   | Layout 3 | `8241bbc78dc2`  |
| 2695   | Layout 3 | `8241bbc78dc2`  |
| 2684   | Layout 3 | `8241bbc78dc2`  |
| 2672   | Layout 3 | `8241bbc78dc2`  |
| 2665   | Layout 3 | `8241bbc78dc2`  |
| 2657   | Layout 3 | `8241bbc78dc2`  |
| 2649   | Layout 3 | `8241bbc78dc2`  |
| 2644   | Layout 3 | `8241bbc78dc2`  |
| 2637   | Layout 3 | `8241bbc78dc2`  |
| 2629   | Layout 3 | `8241bbc78dc2`  |
| 2619   | Layout 3 | `8241bbc78dc2`  |
| 2612   | Layout 3 | `8241bbc78dc2`  |
| 2606   | Layout 3 | `8241bbc78dc2`  |
| 2602   | Layout 3 | `8241bbc78dc2`  |
| 2601   | Layout 3 | `8241bbc78dc2`  |
| 2592   | Layout 3 | `8241bbc78dc2`  |
| 2583   | Layout 3 | `8241bbc78dc2`  |
| 2575   | Layout 3 | `8241bbc78dc2`  |
| 2567   | Layout 3 | `8241bbc78dc2`  |
| 2560   | Layout 3 | `8241bbc78dc2`  |
| 2553   | Layout 3 | `8241bbc78dc2`  |
| 2545   | Layout 3 | `8241bbc78dc2`  |
| 2538   | Layout 3 | `8241bbc78dc2`  |
| 2529   | Layout 3 | `8241bbc78dc2`  |
| 2519   | Layout 3 | `8241bbc78dc2`  |
| 2513   | Layout 3 | `8241bbc78dc2`  |
| 2510   | Layout 3 | `8241bbc78dc2`  |
| 2507   | Layout 3 | `8241bbc78dc2`  |
| 2503   | Layout 3 | `8241bbc78dc2`  |
| 2498   | Layout 3 | `8241bbc78dc2`  |
| 2492   | Layout 3 | `8241bbc78dc2`  |
| 2487   | Layout 3 | `8241bbc78dc2`  |
| 2480   | Layout 3 | `8241bbc78dc2`  |
| 2474   | Layout 3 | `8241bbc78dc2`  |
| 2468   | Layout 3 | `8241bbc78dc2`  |
| 2460   | Layout 3 | `8241bbc78dc2`  |
| 2453   | Layout 3 | `8241bbc78dc2`  |
| 2444   | Layout 3 | `8241bbc78dc2`  |
| 2438   | Layout 3 | `8241bbc78dc2`  |
| 2434   | Layout 3 | `8241bbc78dc2`  |
| 2429   | Layout 3 | `8241bbc78dc2`  |
| 2421   | Layout 3 | `8241bbc78dc2`  |
| 2414   | Layout 3 | `8241bbc78dc2`  |
| 2407   | Layout 3 | `8241bbc78dc2`  |
| 2401   | Layout 3 | `8241bbc78dc2`  |
| 2397   | Layout 3 | `8241bbc78dc2`  |
| 2393   | Layout 3 | `8241bbc78dc2`  |
| 2384   | Layout 3 | `8241bbc78dc2`  |
| 2378   | Layout 3 | `8241bbc78dc2`  |
| 2372   | Layout 3 | `8241bbc78dc2`  |
| 2358   | Layout 3 | `8241bbc78dc2`  |
| 2352   | Layout 3 | `8241bbc78dc2`  |
| 2347   | Layout 3 | `8241bbc78dc2`  |
| 2343   | Layout 3 | `8241bbc78dc2`  |
| 2335   | Layout 3 | `8241bbc78dc2`  |
| 2327   | Layout 3 | `8241bbc78dc2`  |
| 2324   | Layout 3 | `8241bbc78dc2`  |
| 2319   | Layout 3 | `8241bbc78dc2`  |
| 2313   | Layout 3 | `8241bbc78dc2`  |
| 2308   | Layout 3 | `8241bbc78dc2`  |
| 2302   | Layout 3 | `8241bbc78dc2`  |
| 2295   | Layout 3 | `8241bbc78dc2`  |
| 2290   | Layout 3 | `8241bbc78dc2`  |
| 2284   | Layout 3 | `8241bbc78dc2`  |
| 2276   | Layout 3 | `8241bbc78dc2`  |
| 2269   | Layout 3 | `8241bbc78dc2`  |
| 2259   | Layout 3 | `8241bbc78dc2`  |
| 2250   | Layout 3 | `8241bbc78dc2`  |
| 2243   | Layout 3 | `8241bbc78dc2`  |
| 2235   | Layout 3 | `8241bbc78dc2`  |
| 2229   | Layout 3 | `8241bbc78dc2`  |
| 2224   | Layout 3 | `8241bbc78dc2`  |
| 2218   | Layout 3 | `8241bbc78dc2`  |
| 2215   | Layout 3 | `8241bbc78dc2`  |
| 2207   | Layout 3 | `8241bbc78dc2`  |
| 2203   | Layout 3 | `8241bbc78dc2`  |
| 2196   | Layout 3 | `8241bbc78dc2`  |
| 2192   | Layout 3 | `8241bbc78dc2`  |
| 2189   | Layout 3 | `8241bbc78dc2`  |
| 2183   | Layout 3 | `8241bbc78dc2`  |
| 2179   | Layout 3 | `8241bbc78dc2`  |
| 2171   | Layout 3 | `8241bbc78dc2`  |
| 2163   | Layout 3 | `8241bbc78dc2`  |
| 2156   | Layout 3 | `8241bbc78dc2`  |
| 2151   | Layout 3 | `8241bbc78dc2`  |
| 2147   | Layout 3 | `8241bbc78dc2`  |
| 2142   | Layout 3 | `8241bbc78dc2`  |
| 2138   | Layout 3 | `8241bbc78dc2`  |
| 2134   | Layout 3 | `8241bbc78dc2`  |
| 2130   | Layout 3 | `8241bbc78dc2`  |
| 2122   | Layout 3 | `8241bbc78dc2`  |
| 2107   | Layout 3 | `8241bbc78dc2`  |
| 2098   | Layout 3 | `8241bbc78dc2`  |
| 2089   | Layout 3 | `8241bbc78dc2`  |
| 2081   | Layout 3 | `8241bbc78dc2`  |
| 2073   | Layout 3 | `8241bbc78dc2`  |
| 2067   | Layout 3 | `8241bbc78dc2`  |
| 2063   | Layout 3 | `8241bbc78dc2`  |
| 2059   | Layout 3 | `8241bbc78dc2`  |
| 2052   | Layout 3 | `8241bbc78dc2`  |
| 2044   | Layout 3 | `8241bbc78dc2`  |
| 2039   | Layout 3 | `8241bbc78dc2`  |
| 2032   | Layout 3 | `8241bbc78dc2`  |
| 2025   | Layout 3 | `8241bbc78dc2`  |
| 2011   | Layout 3 | `8241bbc78dc2`  |
| 2005   | Layout 3 | `8241bbc78dc2`  |
| 2000   | Layout 3 | `8241bbc78dc2`  |
| 1996   | Layout 3 | `8241bbc78dc2`  |
| 1991   | Layout 3 | `8241bbc78dc2`  |
| 1985   | Layout 3 | `8241bbc78dc2`  |
| 1980   | Layout 3 | `8241bbc78dc2`  |
| 1969   | Layout 3 | `8241bbc78dc2`  |
| 1964   | Layout 3 | `8241bbc78dc2`  |
| 1958   | Layout 3 | `8241bbc78dc2`  |
| 1950   | Layout 3 | `8241bbc78dc2`  |
| 1945   | Layout 3 | `8241bbc78dc2`  |
| 1937   | Layout 3 | `8241bbc78dc2`  |
| 1933   | Layout 3 | `8241bbc78dc2`  |
| 1927   | Layout 3 | `8241bbc78dc2`  |
| 1921   | Layout 3 | `8241bbc78dc2`  |
| 1914   | Layout 3 | `8241bbc78dc2`  |
| 1908   | Layout 3 | `8241bbc78dc2`  |
| 1897   | Layout 3 | `8241bbc78dc2`  |
| 1892   | Layout 3 | `8241bbc78dc2`  |
| 1886   | Layout 3 | `8241bbc78dc2`  |
| 1881   | Layout 3 | `8241bbc78dc2`  |
| 1871   | Layout 3 | `8241bbc78dc2`  |
| 1866   | Layout 3 | `8241bbc78dc2`  |
| 1862   | Layout 3 | `8241bbc78dc2`  |
| 1854   | Layout 3 | `8241bbc78dc2`  |
| 1846   | Layout 3 | `8241bbc78dc2`  |
| 1838   | Layout 3 | `8241bbc78dc2`  |
| 1832   | Layout 3 | `8241bbc78dc2`  |
| 1826   | Layout 3 | `8241bbc78dc2`  |
| 1822   | Layout 3 | `8241bbc78dc2`  |
| 1818   | Layout 3 | `8241bbc78dc2`  |
| 1804   | Layout 3 | `8241bbc78dc2`  |
| 1794   | Layout 3 | `8241bbc78dc2`  |
| 1790   | Layout 3 | `8241bbc78dc2`  |
| 1784   | Layout 3 | `8241bbc78dc2`  |
| 1774   | Layout 3 | `8241bbc78dc2`  |
| 1771   | Layout 3 | `8241bbc78dc2`  |
| 1762   | Layout 3 | `8241bbc78dc2`  |
| 1759   | Layout 3 | `8241bbc78dc2`  |
| 1754   | Layout 3 | `8241bbc78dc2`  |
| 1749   | Layout 3 | `8241bbc78dc2`  |
| 1743   | Layout 3 | `8241bbc78dc2`  |
| 1737   | Layout 3 | `8241bbc78dc2`  |
| 1731   | Layout 3 | `8241bbc78dc2`  |
| 1725   | Layout 3 | `8241bbc78dc2`  |
| 1717   | Layout 3 | `8241bbc78dc2`  |
| 1710   | Layout 3 | `8241bbc78dc2`  |
| 1704   | Layout 3 | `8241bbc78dc2`  |
| 1698   | Layout 3 | `8241bbc78dc2`  |
| 1690   | Layout 3 | `8241bbc78dc2`  |
| 1685   | Layout 3 | `8241bbc78dc2`  |
| 1680   | Layout 3 | `8241bbc78dc2`  |
| 1674   | Layout 3 | `8241bbc78dc2`  |
| 1668   | Layout 3 | `8241bbc78dc2`  |
| 1659   | Layout 3 | `8241bbc78dc2`  |
| 1649   | Layout 3 | `8241bbc78dc2`  |
| 1642   | Layout 3 | `8241bbc78dc2`  |
| 1636   | Layout 3 | `8241bbc78dc2`  |
| 1628   | Layout 3 | `8241bbc78dc2`  |
| 1622   | Layout 3 | `8241bbc78dc2`  |
| 1614   | Layout 3 | `8241bbc78dc2`  |
| 1608   | Layout 3 | `8241bbc78dc2`  |
| 1602   | Layout 3 | `8241bbc78dc2`  |
| 1598   | Layout 3 | `8241bbc78dc2`  |
| 1594   | Layout 3 | `8241bbc78dc2`  |
| 1590   | Layout 3 | `8241bbc78dc2`  |
| 1587   | Layout 3 | `8241bbc78dc2`  |
| 1584   | Layout 3 | `8241bbc78dc2`  |
| 1579   | Layout 3 | `8241bbc78dc2`  |
| 1572   | Layout 3 | `8241bbc78dc2`  |
| 1565   | Layout 3 | `8241bbc78dc2`  |
| 1559   | Layout 3 | `8241bbc78dc2`  |
| 1554   | Layout 3 | `8241bbc78dc2`  |
| 1547   | Layout 3 | `8241bbc78dc2`  |
| 1537   | Layout 3 | `8241bbc78dc2`  |
| 1529   | Layout 3 | `8241bbc78dc2`  |
| 1524   | Layout 3 | `8241bbc78dc2`  |
| 1519   | Layout 3 | `8241bbc78dc2`  |
| 1509   | Layout 3 | `8241bbc78dc2`  |
| 1506   | Layout 3 | `8241bbc78dc2`  |
| 1504   | Layout 3 | `8241bbc78dc2`  |
| 1500   | Layout 3 | `8241bbc78dc2`  |
| 1493   | Layout 3 | `8241bbc78dc2`  |
| 1489   | Layout 3 | `8241bbc78dc2`  |
| 1485   | Layout 3 | `8241bbc78dc2`  |
| 1481   | Layout 3 | `8241bbc78dc2`  |
| 1474   | Layout 3 | `8241bbc78dc2`  |
| 1466   | Layout 3 | `8241bbc78dc2`  |
| 1462   | Layout 3 | `8241bbc78dc2`  |
| 1459   | Layout 3 | `8241bbc78dc2`  |
| 1453   | Layout 3 | `8241bbc78dc2`  |
| 1450   | Layout 3 | `8241bbc78dc2`  |
| 1445   | Layout 3 | `8241bbc78dc2`  |
| 1439   | Layout 3 | `8241bbc78dc2`  |
| 1433   | Layout 3 | `8241bbc78dc2`  |
| 1430   | Layout 3 | `8241bbc78dc2`  |
| 1426   | Layout 3 | `8241bbc78dc2`  |
| 1421   | Layout 3 | `8241bbc78dc2`  |
| 1417   | Layout 3 | `8241bbc78dc2`  |
| 1416   | Layout 3 | `8241bbc78dc2`  |
| 1409   | Layout 3 | `8241bbc78dc2`  |
| 1405   | Layout 3 | `8241bbc78dc2`  |
| 1401   | Layout 3 | `8241bbc78dc2`  |
| 1396   | Layout 3 | `8241bbc78dc2`  |
| 1391   | Layout 3 | `8241bbc78dc2`  |
| 1390   | Layout 3 | `8241bbc78dc2`  |
| 1386   | Layout 3 | `8241bbc78dc2`  |
| 1381   | Layout 3 | `8241bbc78dc2`  |
| 1379   | Layout 3 | `8241bbc78dc2`  |
| 1372   | Layout 3 | `8241bbc78dc2`  |
| 1366   | Layout 3 | `8241bbc78dc2`  |
| 1364   | Layout 3 | `8241bbc78dc2`  |
| 1363   | Layout 3 | `8241bbc78dc2`  |
| 1360   | Layout 3 | `8241bbc78dc2`  |
| 1358   | Layout 3 | `8241bbc78dc2`  |
| 1355   | Layout 3 | `8241bbc78dc2`  |
| 1351   | Layout 3 | `8241bbc78dc2`  |
| 1348   | Layout 3 | `8241bbc78dc2`  |
| 1346   | Layout 3 | `8241bbc78dc2`  |
| 1341   | Layout 3 | `8241bbc78dc2`  |
| 1340   | Layout 3 | `8241bbc78dc2`  |
| 1338   | Layout 3 | `8241bbc78dc2`  |
| 1335   | Layout 3 | `8241bbc78dc2`  |
| 1333   | Layout 3 | `8241bbc78dc2`  |
| 1329   | Layout 3 | `8241bbc78dc2`  |
| 1327   | Layout 3 | `8241bbc78dc2`  |
| 1324   | Layout 3 | `8241bbc78dc2`  |
| 1321   | Layout 3 | `8241bbc78dc2`  |
| 1319   | Layout 3 | `8241bbc78dc2`  |
| 1318   | Layout 3 | `8241bbc78dc2`  |
| 1316   | Layout 3 | `8241bbc78dc2`  |
| 1313   | Layout 3 | `8241bbc78dc2`  |
| 1311   | Layout 3 | `8241bbc78dc2`  |
| 1309   | Layout 3 | `8241bbc78dc2`  |
| 1304   | Layout 3 | `8241bbc78dc2`  |
| 1292   | Layout 3 | `8241bbc78dc2`  |
| 1286   | Layout 3 | `8241bbc78dc2`  |
| 1280   | Layout 3 | `8241bbc78dc2`  |
| 1276   | Layout 3 | `8241bbc78dc2`  |
| 1267   | Layout 3 | `8241bbc78dc2`  |
| 1261   | Layout 3 | `8241bbc78dc2`  |
| 1256   | Layout 3 | `8241bbc78dc2`  |
| 1250   | Layout 3 | `8241bbc78dc2`  |
| 1246   | Layout 3 | `8241bbc78dc2`  |
| 1239   | Layout 3 | `8241bbc78dc2`  |
| 1230   | Layout 3 | `8241bbc78dc2`  |
| 1226   | Layout 3 | `8241bbc78dc2`  |
| 1220   | Layout 3 | `8241bbc78dc2`  |
| 1217   | Layout 3 | `8241bbc78dc2`  |
| 1211   | Layout 3 | `8241bbc78dc2`  |
| 1210   | Layout 3 | `8241bbc78dc2`  |
| 1208   | Layout 3 | `8241bbc78dc2`  |
| 1203   | Layout 3 | `8241bbc78dc2`  |
| 1197   | Layout 3 | `8241bbc78dc2`  |
| 1194   | Layout 3 | `8241bbc78dc2`  |
| 1192   | Layout 3 | `8241bbc78dc2`  |
| 1187   | Layout 3 | `8241bbc78dc2`  |
| 1183   | Layout 3 | `8241bbc78dc2`  |
| 1177   | Layout 3 | `8241bbc78dc2`  |
| 1173   | Layout 3 | `8241bbc78dc2`  |
| 1167   | Layout 3 | `8241bbc78dc2`  |
| 1164   | Layout 3 | `8241bbc78dc2`  |
| 1156   | Layout 3 | `8241bbc78dc2`  |
| 1149   | Layout 3 | `8241bbc78dc2`  |
| 1144   | Layout 3 | `8241bbc78dc2`  |
| 1137   | Layout 3 | `8241bbc78dc2`  |
| 1132   | Layout 3 | `8241bbc78dc2`  |
| 1127   | Layout 3 | `8241bbc78dc2`  |
| 1122   | Layout 3 | `8241bbc78dc2`  |
| 1118   | Layout 3 | `8241bbc78dc2`  |
| 1114   | Layout 3 | `8241bbc78dc2`  |
| 1109   | Layout 3 | `8241bbc78dc2`  |
| 1102   | Layout 3 | `8241bbc78dc2`  |
| 1096   | Layout 3 | `8241bbc78dc2`  |
| 1088   | Layout 3 | `8241bbc78dc2`  |
| 1081   | Layout 3 | `8241bbc78dc2`  |
| 1076   | Layout 3 | `8241bbc78dc2`  |
| 1069   | Layout 3 | `8241bbc78dc2`  |
| 1064   | Layout 3 | `8241bbc78dc2`  |
| 1058   | Layout 3 | `8241bbc78dc2`  |
| 1051   | Layout 3 | `8241bbc78dc2`  |
| 1044   | Layout 3 | `8241bbc78dc2`  |
| 1036   | Layout 3 | `8241bbc78dc2`  |
| 1026   | Layout 3 | `8241bbc78dc2`  |
| 1016   | Layout 3 | `8241bbc78dc2`  |
| 1009   | Layout 3 | `8241bbc78dc2`  |
| 1005   | Layout 3 | `8241bbc78dc2`  |
| 1000   | Layout 3 | `8241bbc78dc2`  |
| 998    | Layout 3 | `8241bbc78dc2`  |
| 990    | Layout 3 | `8241bbc78dc2`  |
| 979    | Layout 3 | `8241bbc78dc2`  |
| 972    | Layout 3 | `8241bbc78dc2`  |
| 963    | Layout 3 | `8241bbc78dc2`  |
| 955    | Layout 3 | `8241bbc78dc2`  |
| 946    | Layout 3 | `8241bbc78dc2`  |
| 938    | Layout 3 | `8241bbc78dc2`  |
| 927    | Layout 3 | `8241bbc78dc2`  |
| 911    | Layout 3 | `8241bbc78dc2`  |
| 904    | Layout 3 | `8241bbc78dc2`  |
| 899    | Layout 3 | `8241bbc78dc2`  |
| 894    | Layout 3 | `8241bbc78dc2`  |
| 885    | Layout 3 | `8241bbc78dc2`  |
| 879    | Layout 3 | `8241bbc78dc2`  |
| 872    | Layout 3 | `8241bbc78dc2`  |
| 864    | Layout 3 | `8241bbc78dc2`  |
| 855    | Layout 3 | `8241bbc78dc2`  |
| 853    | Layout 3 | `8241bbc78dc2`  |
| 845    | Layout 3 | `8241bbc78dc2`  |
| 837    | Layout 3 | `8241bbc78dc2`  |
| 829    | Layout 3 | `8241bbc78dc2`  |
| 822    | Layout 3 | `8241bbc78dc2`  |
| 814    | Layout 3 | `8241bbc78dc2`  |
| 805    | Layout 3 | `8241bbc78dc2`  |
| 794    | Layout 2 | `8241bbc78dc2`  |
| 787    | Layout 2 | `8241bbc78dc2`  |
| 780    | Layout 2 | `8241bbc78dc2`  |
| 771    | Layout 2 | `8241bbc78dc2`  |
| 760    | Layout 2 | `8241bbc78dc2`  |
| 748    | Layout 2 | `8241bbc78dc2`  |
| 741    | Layout 2 | `8241bbc78dc2`  |
| 736    | Layout 2 | `8241bbc78dc2`  |
| 731    | Layout 2 | `8241bbc78dc2`  |
| 723    | Layout 2 | `8241bbc78dc2`  |
| 711    | Layout 2 | `8241bbc78dc2`  |
| 707    | Layout 2 | `8241bbc78dc2`  |
| 697    | Layout 2 | `8241bbc78dc2`  |
| 689    | Layout 2 | `8241bbc78dc2`  |
| 683    | Layout 1 | `8241bbc78dc2`  |
| 678    | No file  | `8241bbc78dc2`  |
| 670    | No file  | `8241bbc78dc2`  |
| 661    | No file  | `8241bbc78dc2`  |
| 656    | No file  | `8241bbc78dc2`  |
| 652    | No file  | `8241bbc78dc2`  |
| 643    | No file  | `8241bbc78dc2`  |
| 637    | No file  | `8241bbc78dc2`  |
| 630    | No file  | `8241bbc78dc2`  |
| 627    | No file  | `8241bbc78dc2`  |
| 621    | No file  | `8241bbc78dc2`  |
| 617    | No file  | `8241bbc78dc2`  |
| 615    | No file  | `8241bbc78dc2`  |
| 606    | No file  | `8241bbc78dc2`  |
| 599    | No file  | `8241bbc78dc2`  |
| 592    | No file  | `8241bbc78dc2`  |
| 586    | No file  | `8241bbc78dc2`  |
| 577    | No file  | `8241bbc78dc2`  |
| 569    | No file  | `8241bbc78dc2`  |
| 561    | No file  | `8241bbc78dc2`  |
| 554    | No file  | `8241bbc78dc2`  |
| 542    | No file  | `8241bbc78dc2`  |
| 532    | No file  | `8241bbc78dc2`  |
| 531    | No file  | `8241bbc78dc2`  |
| 526    | No file  | `8241bbc78dc2`  |
| 521    | No file  | `8241bbc78dc2`  |
| 517    | No file  | `8241bbc78dc2`  |
| 510    | No file  | `8241bbc78dc2`  |
| 508    | No file  | `8241bbc78dc2`  |
| 504    | No file  | `8241bbc78dc2`  |
| 497    | No file  | `8241bbc78dc2`  |
| 491    | No file  | `8241bbc78dc2`  |
| 485    | No file  | `8241bbc78dc2`  |
| 478    | No file  | `8241bbc78dc2`  |
| 472    | No file  | `8241bbc78dc2`  |
| 466    | No file  | `8241bbc78dc2`  |
| 457    | No file  | `8241bbc78dc2`  |
| 452    | No file  | `8241bbc78dc2`  |
| 449    | No file  | `8241bbc78dc2`  |
| 435    | No file  | `8241bbc78dc2`  |

<!-- versions:end -->

## Companion Files

The format is self-contained; there is no `fairyupgraderateoffset.dbss`.

| File                    | Required | Role                                                         |
| ----------------------- | -------- | ------------------------------------------------------------ |
| `languagedata_en.loc`   | Optional | Item name for `item_id` (`str_type=0`, `str_id1=item_id`)    |
| `fairyfeedingitem.dbss` | Optional | Full fairy feeding item list ([fairyfeedingitem](../dbss/fairyfeedingitem_dbss.md)); contains both `item_id` values |

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type          | Field          | Notes                                         |
| ------------------- | ------------- | -------------- | --------------------------------------------- |
| `+0x00`             | char[4]       | magic          | `PABR` (ASCII)                                |
| `+0x04`             | u32           | count          | Number of records; observed 3                 |
| `+0x08`             | Record[count] | records        | Variable-length records, back to back         |
| `records+0x00`      | String Table  | string_table   | The PABR string table, here with no strings   |
| `string_table+0x00` | u32           | end_of_records | Byte offset just past the last record; observed 131 |
| `string_table+0x04` | u32           | zero           | Always `0`                                    |

Observed file size is 143 bytes: 8-byte header, 3 × 41-byte records, 12-byte trailer.

The 12-byte trailer (`string_table`, `end_of_records`, `zero`) follows the
last record, the same trailer shape used by
[zodiacsignindex.bss](zodiacsignindex_bss.md).

`end_of_records` is authoritative for where the record stream stops; parse
records until that offset rather than assuming a fixed record size.

### Record (variable: 9 bytes + entries)

One record per grade transition, in ascending grade order.

| Offset  | Type               | Field            | Observed | Notes                                        |
| ------- | ------------------ | ---------------- | -------- | -------------------------------------------- |
| `+0x00` | u8                 | unknown_00       | 0        | Zero in all three records                    |
| `+0x01` | u32                | success_cap_ppm  | 1000000  | The most the items of one attempt can add up to, in millionths |
| `+0x05` | u32                | entry_count      | 2        | Number of item entries that follow           |
| `+0x09` | Entry[entry_count] | entries          |          | `entry_count` × 16-byte entries              |

Records carry no explicit key; the upgrade step is the record index.

Earlier versions of this doc called `unknown_00` `unknown_lead`.

### Entry (16 bytes)

One entry per item type that can be used for this Sprouting step. Only one item
type may be used per attempt; the entries are alternatives, not a combined pool.

| Offset  | Type | Field         | Notes                                                              |
| ------- | ---- | ------------- | ------------------------------------------------------------------ |
| `+0x00` | u32  | item_id       | Fairy-growth item consumed; LOC `str_type=0`, `str_id1=item_id`    |
| `+0x04` | u32  | rate_ppm      | Success chance added by **one** item, in millionths: `success_cap_ppm / items_for_max`, rounded down |
| `+0x08` | i64  | items_for_max | Item count that reaches the cap; also the per-attempt maximum      |

Success chance for `n` items is `min(n × rate_ppm, success_cap_ppm)`, with `n`
capped at `items_for_max`.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Observed | Notes       |
| ------- | ------------------ | ------------ | -------- | ----------- |
| `+0x00` | u32                | string_count | 0        | Always zero |
| `+0x04` | pstr[string_count] | strings      |          | Empty       |

Earlier versions of this doc called `string_count` the trailer's `unknown_00`
and `zero` its `unknown_08`, and read the upper half of `items_for_max` as
`unknown_0c`.

## Layout 2

Clients 689 to 794 have the same records without the `PABR` magic and the
trailer. On client 689 the cap is `300000`: at most 30% per attempt.

### File Layout

| Offset  | Type          | Field   | Notes |
| ------- | ------------- | ------- | ----- |
| `+0x00` | u32           | count   |       |
| `+0x04` | Record[count] | records |       |

## Layout 1

Client 683 stores one rate per grade and no items.

### Record (4 bytes)

| Offset  | Type | Field           | Notes                                                                |
| ------- | ---- | --------------- | -------------------------------------------------------------------- |
| `+0x00` | u32  | success_cap_ppm | `1000000`, `350000`, `200000` and `0`. The last grade has no upgrade |

## Field Names

The `Fairy_Upgrade` sheet of the version 1784 server datasheets has `Rate`
(`success_cap_ppm`) and `ItemCount` (`items_for_max`), equal on 6 of 6
entries. `rate_ppm` is not a column: the loader computes it as `Rate /
ItemCount` (checked in the game code of client 1784).

## Item IDs

| item_id | English name              |
| ------- | ------------------------- |
| 18448   | Ornette's Dark Honey Wine |
| 54030   | Sweet Honey Wine          |

These are the only two items in `languagedata_en.loc` whose tooltip says the
item can be used to _grow your Fairy_, and both appear in `fairyfeedingitem.dbss`.

Item icons are derived from the item ID as
`ui_texture/icon/new_icon/product_icon_png/{item_id:08d}.png`. Each item also has
a `.dds` icon, but those sit in per-category folders that differ per item
(`03_etc/09_petitem/` for 54030, `09_cash/` for 18448) and are not derivable from
the ID. Item 18448 has no unprefixed PNG, only a `web_`-prefixed one; the preview
icon resolver falls back to that sibling, so the canonical path is still correct.

## Decoded Table

Record index is the ascending grade transition, using the grade order
established in [fairyequipskillaquire.dbss](../dbss/fairyequipskillaquire_dbss.md)
(Faint → Glimmering → Brilliant → Radiant, tiers 1–4).

| Record | Upgrade step                     | Sweet Honey Wine         | Ornette's Dark Honey Wine |
| ------ | -------------------------------- | ------------------------ | ------------------------- |
| 0      | Faint → Glimmering (T1 → T2)     | 2.2222% each, 45 for max | 33.3333% each, 3 for max  |
| 1      | Glimmering → Brilliant (T2 → T3) | 0.6666% each, 150 for max | 10.0000% each, 10 for max |
| 2      | Brilliant → Radiant (T3 → T4)    | 0.2500% each, 400 for max | 4.0000% each, 25 for max  |

Record 2 matches the published Tier 3 → Tier 4 cost of 400 Sweet Honey Wine or
25 Ornette's Dark Honey Wine for a guaranteed Sprout, which fixes both the record
order and the meaning of `items_for_max`.

Ornette's Dark Honey Wine is worth exactly 15× Sweet Honey Wine at the first two
steps and 16× at the last.

## Notes

- Sprouting may only be attempted once per fairy unless a rebirth is used, and a
  successful Sprout resets the fairy's skills, which are then rerolled from
  `fairyequipskillaquire.dbss` at the new grade.
- A fairy can only Sprout at its tier's level cap, which community guides give as
  10 for Faint, 20 for Glimmering, 30 for Brilliant, and 50 for Radiant. Those
  caps are not stored in this file.
- A failed Sprout consumes the fairy's single attempt permanently; the only way
  back is a cash-shop Rebirth. That makes `items_for_max` the practically
  relevant column: players push to the 100% cost rather than gamble on
  `rate_ppm`, because there is no second roll to fall back on.
- `success_cap_ppm` is `1,000,000` in every record on client 3561, the same parts-per-million
  convention already confirmed for `fairyequipskillaquire.dbss` and
  `petequipskillaquire.dbss`.
- Unlike the aquire tables, rates here do **not** sum to the cap across entries:
  the two entries are mutually exclusive item choices, each with its own
  per-item contribution.
- `items_for_max × rate_ppm` stays under the cap in three of six entries
  (`45 × 22222 = 999,990`, `150 × 6666 = 999,900`, `3 × 333333 = 999,999`),
  because the division behind `rate_ppm` rounds down.
- Records are self-describing through `entry_count`, so a parser must not assume
  the observed 41-byte record size.
- Framing check: leading-byte framing is the only one that fits. With a trailing
  byte per record the third record would end at 132, one byte past the
  `end_of_records` value of 131.
- [fairyfeedenchantfailcount.bss](fairyfeedenchantfailcount_bss.md) sits next to
  this file in the PAZ tree. It holds the fail stack range of each equipment
  feed key and has no link to Sprouting.
- Observed: 3 records and 6 entries in the pre-2026-09-27 fixture and in the
  2026-09-27 client; the file is byte-identical between the two.

## Open Questions

### `unknown_00` Meaning

The first byte of every record is `0`. In the game code of client 1784 nothing
sets it and nothing reads it: the code that uses a record reads only the fields
after it. Only a file where it varies would show what it was for.

### Rebirth Interaction

Sprouting can be retried after a rebirth, but nothing in this file encodes a
retry allowance, a rebirth cost, or a changed rate on a retry. Those values live
elsewhere; the fairy potion tables are the nearest candidate.
[fairyfeedenchantfailcount.bss](fairyfeedenchantfailcount_bss.md) is the
equipment feeding table of the `FairyFeed_Table` sheet and holds none of them.
