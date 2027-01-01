# `characteraudioradius.dbss` Format

## Purpose

The sound radius of a few characters whose sounds carry further than usual: world bosses (Khan, Vell, Erebjork, Moghulis, Org, the Wilderness Golem), weather actors (Sandstorm, Snowstorm), Lekrashan and a tutorial character. Each row is a character key and its radius. `characteraudioradiusoffset.dbss` indexes the rows by character key.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes | Records      | Row bytes |
| ------ | -------------- | --------------------------------- | ----- | ------------ | --------- |
| 2      | 3561 and later | `characteraudioradius.dbss`       | 220   | 27 Row       | 8         |
| 2      | 3561 and later | `characteraudioradiusoffset.dbss` | 344   | 27 Index Row | 12        |
| 1      | 1416 to 3537   | `characteraudioradius.dbss`       | 166   | 27 Row       | 6         |
| 1      | 1416 to 3537   | `characteraudioradiusoffset.dbss` | 290   | 27 Index Row | 10        |

| Layout | File                              | Known          | Unknown    |
| ------ | --------------------------------- | -------------- | ---------- |
| 2      | `characteraudioradius.dbss`       | 220 B (100.0%) | 0 B (0.0%) |
| 2      | `characteraudioradiusoffset.dbss` | 344 B (100.0%) | 0 B (0.0%) |
| 1      | `characteraudioradius.dbss`       | 166 B (100.0%) | 0 B (0.0%) |
| 1      | `characteraudioradiusoffset.dbss` | 290 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `dbf280e8e1b7`  |
| 3561   | Layout 2 | `dbf280e8e1b7`  |
| 3537   | Layout 1 | `dbf280e8e1b7`  |
| 3483   | Layout 1 | `dbf280e8e1b7`  |
| 3482   | Layout 1 | `dbf280e8e1b7`  |
| 3474   | Layout 1 | `dbf280e8e1b7`  |
| 3473   | Layout 1 | `dbf280e8e1b7`  |
| 3464   | Layout 1 | `dbf280e8e1b7`  |
| 3458   | Layout 1 | `dbf280e8e1b7`  |
| 3454   | Layout 1 | `dbf280e8e1b7`  |
| 3444   | Layout 1 | `dbf280e8e1b7`  |
| 3435   | Layout 1 | `dbf280e8e1b7`  |
| 3426   | Layout 1 | `dbf280e8e1b7`  |
| 3418   | Layout 1 | `dbf280e8e1b7`  |
| 3412   | Layout 1 | `dbf280e8e1b7`  |
| 3402   | Layout 1 | `dbf280e8e1b7`  |
| 3396   | Layout 1 | `dbf280e8e1b7`  |
| 3387   | Layout 1 | `dbf280e8e1b7`  |
| 3381   | Layout 1 | `dbf280e8e1b7`  |
| 3373   | Layout 1 | `dbf280e8e1b7`  |
| 3364   | Layout 1 | `dbf280e8e1b7`  |
| 3356   | Layout 1 | `dbf280e8e1b7`  |
| 3349   | Layout 1 | `dbf280e8e1b7`  |
| 3342   | Layout 1 | `dbf280e8e1b7`  |
| 3335   | Layout 1 | `dbf280e8e1b7`  |
| 3326   | Layout 1 | `dbf280e8e1b7`  |
| 3321   | Layout 1 | `dbf280e8e1b7`  |
| 3314   | Layout 1 | `dbf280e8e1b7`  |
| 3303   | Layout 1 | `dbf280e8e1b7`  |
| 3302   | Layout 1 | `dbf280e8e1b7`  |
| 3293   | Layout 1 | `dbf280e8e1b7`  |
| 3283   | Layout 1 | `dbf280e8e1b7`  |
| 3275   | Layout 1 | `dbf280e8e1b7`  |
| 3267   | Layout 1 | `dbf280e8e1b7`  |
| 3258   | Layout 1 | `dbf280e8e1b7`  |
| 3251   | Layout 1 | `dbf280e8e1b7`  |
| 3242   | Layout 1 | `dbf280e8e1b7`  |
| 3235   | Layout 1 | `dbf280e8e1b7`  |
| 3229   | Layout 1 | `dbf280e8e1b7`  |
| 3212   | Layout 1 | `dbf280e8e1b7`  |
| 3203   | Layout 1 | `dbf280e8e1b7`  |
| 3193   | Layout 1 | `dbf280e8e1b7`  |
| 3186   | Layout 1 | `dbf280e8e1b7`  |
| 3177   | Layout 1 | `dbf280e8e1b7`  |
| 3169   | Layout 1 | `dbf280e8e1b7`  |
| 3158   | Layout 1 | `dbf280e8e1b7`  |
| 3151   | Layout 1 | `dbf280e8e1b7`  |
| 3144   | Layout 1 | `dbf280e8e1b7`  |
| 3133   | Layout 1 | `dbf280e8e1b7`  |
| 3125   | Layout 1 | `dbf280e8e1b7`  |
| 3118   | Layout 1 | `dbf280e8e1b7`  |
| 3111   | Layout 1 | `dbf280e8e1b7`  |
| 3103   | Layout 1 | `dbf280e8e1b7`  |
| 3095   | Layout 1 | `dbf280e8e1b7`  |
| 3086   | Layout 1 | `dbf280e8e1b7`  |
| 3072   | Layout 1 | `dbf280e8e1b7`  |
| 3062   | Layout 1 | `dbf280e8e1b7`  |
| 3052   | Layout 1 | `dbf280e8e1b7`  |
| 3045   | Layout 1 | `dbf280e8e1b7`  |
| 3037   | Layout 1 | `dbf280e8e1b7`  |
| 3030   | Layout 1 | `dbf280e8e1b7`  |
| 3021   | Layout 1 | `dbf280e8e1b7`  |
| 3012   | Layout 1 | `dbf280e8e1b7`  |
| 3002   | Layout 1 | `dbf280e8e1b7`  |
| 2995   | Layout 1 | `dbf280e8e1b7`  |
| 2987   | Layout 1 | `dbf280e8e1b7`  |
| 2978   | Layout 1 | `dbf280e8e1b7`  |
| 2970   | Layout 1 | `dbf280e8e1b7`  |
| 2959   | Layout 1 | `dbf280e8e1b7`  |
| 2951   | Layout 1 | `dbf280e8e1b7`  |
| 2942   | Layout 1 | `dbf280e8e1b7`  |
| 2935   | Layout 1 | `dbf280e8e1b7`  |
| 2932   | Layout 1 | `dbf280e8e1b7`  |
| 2923   | Layout 1 | `dbf280e8e1b7`  |
| 2919   | Layout 1 | `dbf280e8e1b7`  |
| 2907   | Layout 1 | `dbf280e8e1b7`  |
| 2900   | Layout 1 | `dbf280e8e1b7`  |
| 2891   | Layout 1 | `dbf280e8e1b7`  |
| 2882   | Layout 1 | `dbf280e8e1b7`  |
| 2872   | Layout 1 | `dbf280e8e1b7`  |
| 2863   | Layout 1 | `dbf280e8e1b7`  |
| 2855   | Layout 1 | `dbf280e8e1b7`  |
| 2849   | Layout 1 | `dbf280e8e1b7`  |
| 2844   | Layout 1 | `dbf280e8e1b7`  |
| 2834   | Layout 1 | `dbf280e8e1b7`  |
| 2825   | Layout 1 | `dbf280e8e1b7`  |
| 2819   | Layout 1 | `dbf280e8e1b7`  |
| 2811   | Layout 1 | `dbf280e8e1b7`  |
| 2803   | Layout 1 | `dbf280e8e1b7`  |
| 2794   | Layout 1 | `dbf280e8e1b7`  |
| 2783   | Layout 1 | `dbf280e8e1b7`  |
| 2774   | Layout 1 | `dbf280e8e1b7`  |
| 2765   | Layout 1 | `dbf280e8e1b7`  |
| 2756   | Layout 1 | `dbf280e8e1b7`  |
| 2750   | Layout 1 | `dbf280e8e1b7`  |
| 2743   | Layout 1 | `dbf280e8e1b7`  |
| 2736   | Layout 1 | `dbf280e8e1b7`  |
| 2726   | Layout 1 | `dbf280e8e1b7`  |
| 2717   | Layout 1 | `dbf280e8e1b7`  |
| 2709   | Layout 1 | `dbf280e8e1b7`  |
| 2703   | Layout 1 | `dbf280e8e1b7`  |
| 2695   | Layout 1 | `dbf280e8e1b7`  |
| 2684   | Layout 1 | `dbf280e8e1b7`  |
| 2672   | Layout 1 | `dbf280e8e1b7`  |
| 2665   | Layout 1 | `dbf280e8e1b7`  |
| 2657   | Layout 1 | `dbf280e8e1b7`  |
| 2649   | Layout 1 | `dbf280e8e1b7`  |
| 2644   | Layout 1 | `dbf280e8e1b7`  |
| 2637   | Layout 1 | `dbf280e8e1b7`  |
| 2629   | Layout 1 | `dbf280e8e1b7`  |
| 2619   | Layout 1 | `dbf280e8e1b7`  |
| 2612   | Layout 1 | `dbf280e8e1b7`  |
| 2606   | Layout 1 | `dbf280e8e1b7`  |
| 2602   | Layout 1 | `dbf280e8e1b7`  |
| 2601   | Layout 1 | `dbf280e8e1b7`  |
| 2592   | Layout 1 | `dbf280e8e1b7`  |
| 2583   | Layout 1 | `dbf280e8e1b7`  |
| 2575   | Layout 1 | `dbf280e8e1b7`  |
| 2567   | Layout 1 | `dbf280e8e1b7`  |
| 2560   | Layout 1 | `dbf280e8e1b7`  |
| 2553   | Layout 1 | `dbf280e8e1b7`  |
| 2545   | Layout 1 | `dbf280e8e1b7`  |
| 2538   | Layout 1 | `dbf280e8e1b7`  |
| 2529   | Layout 1 | `dbf280e8e1b7`  |
| 2519   | Layout 1 | `dbf280e8e1b7`  |
| 2513   | Layout 1 | `dbf280e8e1b7`  |
| 2510   | Layout 1 | `dbf280e8e1b7`  |
| 2507   | Layout 1 | `dbf280e8e1b7`  |
| 2503   | Layout 1 | `dbf280e8e1b7`  |
| 2498   | Layout 1 | `dbf280e8e1b7`  |
| 2492   | Layout 1 | `dbf280e8e1b7`  |
| 2487   | Layout 1 | `dbf280e8e1b7`  |
| 2480   | Layout 1 | `dbf280e8e1b7`  |
| 2474   | Layout 1 | `dbf280e8e1b7`  |
| 2468   | Layout 1 | `dbf280e8e1b7`  |
| 2460   | Layout 1 | `dbf280e8e1b7`  |
| 2453   | Layout 1 | `dbf280e8e1b7`  |
| 2444   | Layout 1 | `dbf280e8e1b7`  |
| 2438   | Layout 1 | `dbf280e8e1b7`  |
| 2434   | Layout 1 | `dbf280e8e1b7`  |
| 2429   | Layout 1 | `dbf280e8e1b7`  |
| 2421   | Layout 1 | `dbf280e8e1b7`  |
| 2414   | Layout 1 | `dbf280e8e1b7`  |
| 2407   | Layout 1 | `dbf280e8e1b7`  |
| 2401   | Layout 1 | `dbf280e8e1b7`  |
| 2397   | Layout 1 | `dbf280e8e1b7`  |
| 2393   | Layout 1 | `dbf280e8e1b7`  |
| 2384   | Layout 1 | `dbf280e8e1b7`  |
| 2378   | Layout 1 | `dbf280e8e1b7`  |
| 2372   | Layout 1 | `dbf280e8e1b7`  |
| 2358   | Layout 1 | `dbf280e8e1b7`  |
| 2352   | Layout 1 | `dbf280e8e1b7`  |
| 2347   | Layout 1 | `dbf280e8e1b7`  |
| 2343   | Layout 1 | `dbf280e8e1b7`  |
| 2335   | Layout 1 | `dbf280e8e1b7`  |
| 2327   | Layout 1 | `dbf280e8e1b7`  |
| 2324   | Layout 1 | `dbf280e8e1b7`  |
| 2319   | Layout 1 | `dbf280e8e1b7`  |
| 2313   | Layout 1 | `dbf280e8e1b7`  |
| 2308   | Layout 1 | `dbf280e8e1b7`  |
| 2302   | Layout 1 | `dbf280e8e1b7`  |
| 2295   | Layout 1 | `dbf280e8e1b7`  |
| 2290   | Layout 1 | `dbf280e8e1b7`  |
| 2284   | Layout 1 | `dbf280e8e1b7`  |
| 2276   | Layout 1 | `dbf280e8e1b7`  |
| 2269   | Layout 1 | `dbf280e8e1b7`  |
| 2259   | Layout 1 | `dbf280e8e1b7`  |
| 2250   | Layout 1 | `dbf280e8e1b7`  |
| 2243   | Layout 1 | `dbf280e8e1b7`  |
| 2235   | Layout 1 | `dbf280e8e1b7`  |
| 2229   | Layout 1 | `dbf280e8e1b7`  |
| 2224   | Layout 1 | `dbf280e8e1b7`  |
| 2218   | Layout 1 | `dbf280e8e1b7`  |
| 2215   | Layout 1 | `dbf280e8e1b7`  |
| 2207   | Layout 1 | `dbf280e8e1b7`  |
| 2203   | Layout 1 | `dbf280e8e1b7`  |
| 2196   | Layout 1 | `dbf280e8e1b7`  |
| 2192   | Layout 1 | `dbf280e8e1b7`  |
| 2189   | Layout 1 | `dbf280e8e1b7`  |
| 2183   | Layout 1 | `dbf280e8e1b7`  |
| 2179   | Layout 1 | `dbf280e8e1b7`  |
| 2171   | Layout 1 | `dbf280e8e1b7`  |
| 2163   | Layout 1 | `dbf280e8e1b7`  |
| 2156   | Layout 1 | `dbf280e8e1b7`  |
| 2151   | Layout 1 | `dbf280e8e1b7`  |
| 2147   | Layout 1 | `dbf280e8e1b7`  |
| 2142   | Layout 1 | `dbf280e8e1b7`  |
| 2138   | Layout 1 | `dbf280e8e1b7`  |
| 2134   | Layout 1 | `dbf280e8e1b7`  |
| 2130   | Layout 1 | `dbf280e8e1b7`  |
| 2122   | Layout 1 | `dbf280e8e1b7`  |
| 2107   | Layout 1 | `dbf280e8e1b7`  |
| 2098   | Layout 1 | `dbf280e8e1b7`  |
| 2089   | Layout 1 | `dbf280e8e1b7`  |
| 2081   | Layout 1 | `dbf280e8e1b7`  |
| 2073   | Layout 1 | `dbf280e8e1b7`  |
| 2067   | Layout 1 | `dbf280e8e1b7`  |
| 2063   | Layout 1 | `dbf280e8e1b7`  |
| 2059   | Layout 1 | `dbf280e8e1b7`  |
| 2052   | Layout 1 | `dbf280e8e1b7`  |
| 2044   | Layout 1 | `dbf280e8e1b7`  |
| 2039   | Layout 1 | `dbf280e8e1b7`  |
| 2032   | Layout 1 | `dbf280e8e1b7`  |
| 2025   | Layout 1 | `dbf280e8e1b7`  |
| 2011   | Layout 1 | `dbf280e8e1b7`  |
| 2005   | Layout 1 | `dbf280e8e1b7`  |
| 2000   | Layout 1 | `dbf280e8e1b7`  |
| 1996   | Layout 1 | `dbf280e8e1b7`  |
| 1991   | Layout 1 | `dbf280e8e1b7`  |
| 1985   | Layout 1 | `dbf280e8e1b7`  |
| 1980   | Layout 1 | `dbf280e8e1b7`  |
| 1969   | Layout 1 | `dbf280e8e1b7`  |
| 1964   | Layout 1 | `dbf280e8e1b7`  |
| 1958   | Layout 1 | `dbf280e8e1b7`  |
| 1950   | Layout 1 | `dbf280e8e1b7`  |
| 1945   | Layout 1 | `dbf280e8e1b7`  |
| 1937   | Layout 1 | `dbf280e8e1b7`  |
| 1933   | Layout 1 | `dbf280e8e1b7`  |
| 1927   | Layout 1 | `dbf280e8e1b7`  |
| 1921   | Layout 1 | `dbf280e8e1b7`  |
| 1914   | Layout 1 | `dbf280e8e1b7`  |
| 1908   | Layout 1 | `dbf280e8e1b7`  |
| 1897   | Layout 1 | `dbf280e8e1b7`  |
| 1892   | Layout 1 | `dbf280e8e1b7`  |
| 1886   | Layout 1 | `dbf280e8e1b7`  |
| 1881   | Layout 1 | `dbf280e8e1b7`  |
| 1871   | Layout 1 | `dbf280e8e1b7`  |
| 1866   | Layout 1 | `dbf280e8e1b7`  |
| 1862   | Layout 1 | `dbf280e8e1b7`  |
| 1854   | Layout 1 | `dbf280e8e1b7`  |
| 1846   | Layout 1 | `dbf280e8e1b7`  |
| 1838   | Layout 1 | `dbf280e8e1b7`  |
| 1832   | Layout 1 | `dbf280e8e1b7`  |
| 1826   | Layout 1 | `dbf280e8e1b7`  |
| 1822   | Layout 1 | `dbf280e8e1b7`  |
| 1818   | Layout 1 | `dbf280e8e1b7`  |
| 1804   | Layout 1 | `dbf280e8e1b7`  |
| 1794   | Layout 1 | `dbf280e8e1b7`  |
| 1790   | Layout 1 | `dbf280e8e1b7`  |
| 1784   | Layout 1 | `dbf280e8e1b7`  |
| 1774   | Layout 1 | `dbf280e8e1b7`  |
| 1771   | Layout 1 | `dbf280e8e1b7`  |
| 1762   | Layout 1 | `dbf280e8e1b7`  |
| 1759   | Layout 1 | `dbf280e8e1b7`  |
| 1754   | Layout 1 | `dbf280e8e1b7`  |
| 1749   | Layout 1 | `dbf280e8e1b7`  |
| 1743   | Layout 1 | `dbf280e8e1b7`  |
| 1737   | Layout 1 | `dbf280e8e1b7`  |
| 1731   | Layout 1 | `dbf280e8e1b7`  |
| 1725   | Layout 1 | `dbf280e8e1b7`  |
| 1717   | Layout 1 | `dbf280e8e1b7`  |
| 1710   | Layout 1 | `dbf280e8e1b7`  |
| 1704   | Layout 1 | `dbf280e8e1b7`  |
| 1698   | Layout 1 | `dbf280e8e1b7`  |
| 1690   | Layout 1 | `dbf280e8e1b7`  |
| 1685   | Layout 1 | `dbf280e8e1b7`  |
| 1680   | Layout 1 | `dbf280e8e1b7`  |
| 1674   | Layout 1 | `dbf280e8e1b7`  |
| 1668   | Layout 1 | `dbf280e8e1b7`  |
| 1659   | Layout 1 | `dbf280e8e1b7`  |
| 1649   | Layout 1 | `dbf280e8e1b7`  |
| 1642   | Layout 1 | `dbf280e8e1b7`  |
| 1636   | Layout 1 | `dbf280e8e1b7`  |
| 1628   | Layout 1 | `dbf280e8e1b7`  |
| 1622   | Layout 1 | `dbf280e8e1b7`  |
| 1614   | Layout 1 | `dbf280e8e1b7`  |
| 1608   | Layout 1 | `dbf280e8e1b7`  |
| 1602   | Layout 1 | `dbf280e8e1b7`  |
| 1598   | Layout 1 | `dbf280e8e1b7`  |
| 1594   | Layout 1 | `dbf280e8e1b7`  |
| 1590   | Layout 1 | `dbf280e8e1b7`  |
| 1587   | Layout 1 | `dbf280e8e1b7`  |
| 1584   | Layout 1 | `dbf280e8e1b7`  |
| 1579   | Layout 1 | `dbf280e8e1b7`  |
| 1572   | Layout 1 | `dbf280e8e1b7`  |
| 1565   | Layout 1 | `dbf280e8e1b7`  |
| 1559   | Layout 1 | `dbf280e8e1b7`  |
| 1554   | Layout 1 | `dbf280e8e1b7`  |
| 1547   | Layout 1 | `dbf280e8e1b7`  |
| 1537   | Layout 1 | `dbf280e8e1b7`  |
| 1529   | Layout 1 | `dbf280e8e1b7`  |
| 1524   | Layout 1 | `dbf280e8e1b7`  |
| 1519   | Layout 1 | `dbf280e8e1b7`  |
| 1509   | Layout 1 | `dbf280e8e1b7`  |
| 1506   | Layout 1 | `dbf280e8e1b7`  |
| 1504   | Layout 1 | `dbf280e8e1b7`  |
| 1500   | Layout 1 | `dbf280e8e1b7`  |
| 1493   | Layout 1 | `dbf280e8e1b7`  |
| 1489   | Layout 1 | `dbf280e8e1b7`  |
| 1485   | Layout 1 | `dbf280e8e1b7`  |
| 1481   | Layout 1 | `dbf280e8e1b7`  |
| 1474   | Layout 1 | `dbf280e8e1b7`  |
| 1466   | Layout 1 | `dbf280e8e1b7`  |
| 1462   | Layout 1 | `dbf280e8e1b7`  |
| 1459   | Layout 1 | `dbf280e8e1b7`  |
| 1453   | Layout 1 | `dbf280e8e1b7`  |
| 1450   | Layout 1 | `dbf280e8e1b7`  |
| 1445   | Layout 1 | `dbf280e8e1b7`  |
| 1439   | Layout 1 | `dbf280e8e1b7`  |
| 1433   | Layout 1 | `dbf280e8e1b7`  |
| 1430   | Layout 1 | `dbf280e8e1b7`  |
| 1426   | Layout 1 | `dbf280e8e1b7`  |
| 1421   | Layout 1 | `dbf280e8e1b7`  |
| 1417   | Layout 1 | `dbf280e8e1b7`  |
| 1416   | Layout 1 | `dbf280e8e1b7`  |
| 1409   | No file  | `dbf280e8e1b7`  |
| 1405   | No file  | `dbf280e8e1b7`  |
| 1401   | No file  | `dbf280e8e1b7`  |
| 1396   | No file  | `dbf280e8e1b7`  |
| 1391   | No file  | `dbf280e8e1b7`  |
| 1390   | No file  | `dbf280e8e1b7`  |
| 1386   | No file  | `dbf280e8e1b7`  |
| 1381   | No file  | `dbf280e8e1b7`  |
| 1379   | No file  | `dbf280e8e1b7`  |
| 1372   | No file  | `dbf280e8e1b7`  |
| 1366   | No file  | `dbf280e8e1b7`  |
| 1364   | No file  | `dbf280e8e1b7`  |
| 1363   | No file  | `dbf280e8e1b7`  |
| 1360   | No file  | `dbf280e8e1b7`  |
| 1358   | No file  | `dbf280e8e1b7`  |
| 1355   | No file  | `dbf280e8e1b7`  |
| 1351   | No file  | `dbf280e8e1b7`  |
| 1348   | No file  | `dbf280e8e1b7`  |
| 1346   | No file  | `dbf280e8e1b7`  |
| 1341   | No file  | `dbf280e8e1b7`  |
| 1340   | No file  | `dbf280e8e1b7`  |
| 1338   | No file  | `dbf280e8e1b7`  |
| 1335   | No file  | `dbf280e8e1b7`  |
| 1333   | No file  | `dbf280e8e1b7`  |
| 1329   | No file  | `dbf280e8e1b7`  |
| 1327   | No file  | `dbf280e8e1b7`  |
| 1324   | No file  | `dbf280e8e1b7`  |
| 1321   | No file  | `dbf280e8e1b7`  |
| 1319   | No file  | `dbf280e8e1b7`  |
| 1318   | No file  | `dbf280e8e1b7`  |
| 1316   | No file  | `dbf280e8e1b7`  |
| 1313   | No file  | `dbf280e8e1b7`  |
| 1311   | No file  | `dbf280e8e1b7`  |
| 1309   | No file  | `dbf280e8e1b7`  |
| 1304   | No file  | `dbf280e8e1b7`  |
| 1292   | No file  | `dbf280e8e1b7`  |
| 1286   | No file  | `dbf280e8e1b7`  |
| 1280   | No file  | `dbf280e8e1b7`  |
| 1276   | No file  | `dbf280e8e1b7`  |
| 1267   | No file  | `dbf280e8e1b7`  |
| 1261   | No file  | `dbf280e8e1b7`  |
| 1256   | No file  | `dbf280e8e1b7`  |
| 1250   | No file  | `dbf280e8e1b7`  |
| 1246   | No file  | `dbf280e8e1b7`  |
| 1239   | No file  | `dbf280e8e1b7`  |
| 1230   | No file  | `dbf280e8e1b7`  |
| 1226   | No file  | `dbf280e8e1b7`  |
| 1220   | No file  | `dbf280e8e1b7`  |
| 1217   | No file  | `dbf280e8e1b7`  |
| 1211   | No file  | `dbf280e8e1b7`  |
| 1210   | No file  | `dbf280e8e1b7`  |
| 1208   | No file  | `dbf280e8e1b7`  |
| 1203   | No file  | `dbf280e8e1b7`  |
| 1197   | No file  | `dbf280e8e1b7`  |
| 1194   | No file  | `dbf280e8e1b7`  |
| 1192   | No file  | `dbf280e8e1b7`  |
| 1187   | No file  | `dbf280e8e1b7`  |
| 1183   | No file  | `dbf280e8e1b7`  |
| 1177   | No file  | `dbf280e8e1b7`  |
| 1173   | No file  | `dbf280e8e1b7`  |
| 1167   | No file  | `dbf280e8e1b7`  |
| 1164   | No file  | `dbf280e8e1b7`  |
| 1156   | No file  | `dbf280e8e1b7`  |
| 1149   | No file  | `dbf280e8e1b7`  |
| 1144   | No file  | `dbf280e8e1b7`  |
| 1137   | No file  | `dbf280e8e1b7`  |
| 1132   | No file  | `dbf280e8e1b7`  |
| 1127   | No file  | `dbf280e8e1b7`  |
| 1122   | No file  | `dbf280e8e1b7`  |
| 1118   | No file  | `dbf280e8e1b7`  |
| 1114   | No file  | `dbf280e8e1b7`  |
| 1109   | No file  | `dbf280e8e1b7`  |
| 1102   | No file  | `dbf280e8e1b7`  |
| 1096   | No file  | `dbf280e8e1b7`  |
| 1088   | No file  | `dbf280e8e1b7`  |
| 1081   | No file  | `dbf280e8e1b7`  |
| 1076   | No file  | `dbf280e8e1b7`  |
| 1069   | No file  | `dbf280e8e1b7`  |
| 1064   | No file  | `dbf280e8e1b7`  |
| 1058   | No file  | `dbf280e8e1b7`  |
| 1051   | No file  | `dbf280e8e1b7`  |
| 1044   | No file  | `dbf280e8e1b7`  |
| 1036   | No file  | `dbf280e8e1b7`  |
| 1026   | No file  | `dbf280e8e1b7`  |
| 1016   | No file  | `dbf280e8e1b7`  |
| 1009   | No file  | `dbf280e8e1b7`  |
| 1005   | No file  | `dbf280e8e1b7`  |
| 1000   | No file  | `dbf280e8e1b7`  |
| 998    | No file  | `dbf280e8e1b7`  |
| 990    | No file  | `dbf280e8e1b7`  |
| 979    | No file  | `dbf280e8e1b7`  |
| 972    | No file  | `dbf280e8e1b7`  |
| 963    | No file  | `dbf280e8e1b7`  |
| 955    | No file  | `dbf280e8e1b7`  |
| 946    | No file  | `dbf280e8e1b7`  |
| 938    | No file  | `dbf280e8e1b7`  |
| 927    | No file  | `dbf280e8e1b7`  |
| 911    | No file  | `dbf280e8e1b7`  |
| 904    | No file  | `dbf280e8e1b7`  |
| 899    | No file  | `dbf280e8e1b7`  |
| 894    | No file  | `dbf280e8e1b7`  |
| 885    | No file  | `dbf280e8e1b7`  |
| 879    | No file  | `dbf280e8e1b7`  |
| 872    | No file  | `dbf280e8e1b7`  |
| 864    | No file  | `dbf280e8e1b7`  |
| 855    | No file  | `dbf280e8e1b7`  |
| 853    | No file  | `dbf280e8e1b7`  |
| 845    | No file  | `dbf280e8e1b7`  |
| 837    | No file  | `dbf280e8e1b7`  |
| 829    | No file  | `dbf280e8e1b7`  |
| 822    | No file  | `dbf280e8e1b7`  |
| 814    | No file  | `dbf280e8e1b7`  |
| 805    | No file  | `dbf280e8e1b7`  |
| 794    | No file  | `dbf280e8e1b7`  |
| 787    | No file  | `dbf280e8e1b7`  |
| 780    | No file  | `dbf280e8e1b7`  |
| 771    | No file  | `dbf280e8e1b7`  |
| 760    | No file  | `dbf280e8e1b7`  |
| 748    | No file  | `dbf280e8e1b7`  |
| 741    | No file  | `dbf280e8e1b7`  |
| 736    | No file  | `dbf280e8e1b7`  |
| 731    | No file  | `dbf280e8e1b7`  |
| 723    | No file  | `dbf280e8e1b7`  |
| 711    | No file  | `dbf280e8e1b7`  |
| 707    | No file  | `dbf280e8e1b7`  |
| 697    | No file  | `dbf280e8e1b7`  |
| 689    | No file  | `dbf280e8e1b7`  |
| 683    | No file  | `dbf280e8e1b7`  |
| 678    | No file  | `dbf280e8e1b7`  |
| 670    | No file  | `dbf280e8e1b7`  |
| 661    | No file  | `dbf280e8e1b7`  |
| 656    | No file  | `dbf280e8e1b7`  |
| 652    | No file  | `dbf280e8e1b7`  |
| 643    | No file  | `dbf280e8e1b7`  |
| 637    | No file  | `dbf280e8e1b7`  |
| 630    | No file  | `dbf280e8e1b7`  |
| 627    | No file  | `dbf280e8e1b7`  |
| 621    | No file  | `dbf280e8e1b7`  |
| 617    | No file  | `dbf280e8e1b7`  |
| 615    | No file  | `dbf280e8e1b7`  |
| 606    | No file  | `dbf280e8e1b7`  |
| 599    | No file  | `dbf280e8e1b7`  |
| 592    | No file  | `dbf280e8e1b7`  |
| 586    | No file  | `dbf280e8e1b7`  |
| 577    | No file  | `dbf280e8e1b7`  |
| 569    | No file  | `dbf280e8e1b7`  |
| 561    | No file  | `dbf280e8e1b7`  |
| 554    | No file  | `dbf280e8e1b7`  |
| 542    | No file  | `dbf280e8e1b7`  |
| 532    | No file  | `dbf280e8e1b7`  |
| 531    | No file  | `dbf280e8e1b7`  |
| 526    | No file  | `dbf280e8e1b7`  |
| 521    | No file  | `dbf280e8e1b7`  |
| 517    | No file  | `dbf280e8e1b7`  |
| 510    | No file  | `dbf280e8e1b7`  |
| 508    | No file  | `dbf280e8e1b7`  |
| 504    | No file  | `dbf280e8e1b7`  |
| 497    | No file  | `dbf280e8e1b7`  |
| 491    | No file  | `dbf280e8e1b7`  |
| 485    | No file  | `dbf280e8e1b7`  |
| 478    | No file  | `dbf280e8e1b7`  |
| 472    | No file  | `dbf280e8e1b7`  |
| 466    | No file  | `dbf280e8e1b7`  |
| 457    | No file  | `dbf280e8e1b7`  |
| 452    | No file  | `dbf280e8e1b7`  |
| 449    | No file  | `dbf280e8e1b7`  |
| 435    | No file  | `dbf280e8e1b7`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                                 |
| --------------------------------- | -------- | -------------------------------------------------------------------- |
| `characteraudioradiusoffset.dbss` | Optional | Maps `character_key` to its row; the main file can be walked without it |
| `characterstaticoffset.dbss`      | Optional | Tells which keys have a [`characterstatic.dbss`](characterstatic_dbss.md) row, for the key link |
| `languagedata_en.loc`             | Optional | Character names (LOC type 6)                                         |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (8 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | Character key; unique, and every key has a `characterstatic.dbss` row (client 3474) |
| `+0x04` | f32  | sound_radius  | Distance the character's sounds carry; whole numbers from `8,000` to `100,000` (client 3474) |

### `characteraudioradiusoffset.dbss`

| Offset              | Type               | Field          | Notes                                                |
| ------------------- | ------------------ | -------------- | ---------------------------------------------------- |
| `+0x00`             | char[4]            | magic          | `PABR` (ASCII)                                       |
| `+0x04`             | u32                | count          | Number of index rows; equals the main file's `count` |
| `+0x08`             | Index Row[count]   | records        | See Index Row                                        |
| `records+0x00`      | String Table       | string_table   | The 12-byte trailer starts here; see String Table    |
| `string_table+0x00` | u32                | end_of_records | Byte offset of the end of `records` in this file     |
| `string_table+0x04` | u32                | zero           | Always `0`                                           |

### Index Row (12 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | character_key | Equals the row's own `character_key`                         |
| `+0x04` | u32  | offset        | Byte offset of the row in `characteraudioradius.dbss`, at its `character_key` |
| `+0x08` | u32  | size          | Row byte count; always `8`                                   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

`character_key` is a u16, and the index `size` is `6`.

### Row (6 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | f32  | sound_radius | |

### Index Row (10 bytes)

| Offset  | Type | Field         | Notes                                                        |
| ------- | ---- | ------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | offset | |
| `+0x06` | u32  | size | |

## Field Names

The names come from the `Monster_SoundRadius` sheet of the version 1784 server datasheets, columns `CharacterKey` and `SoundRadius`. The sheet's third column, `ContentsGroupKey`, is not in the file. Of the sheet's 12 rows, 11 are in the client 3474 file and all 11 match `sound_radius`. The 12th, Lekrashan `29779` (`8,000`, contents group `705`), is missing from both the client 1784 and the client 3474 file.

## Notes

- The main file stores the rows in a different order than the index; neither is sorted by key.
- Client 1784 holds 11 rows, client 3474 holds 27. The 16 added keys are four each of Moghulis (`29697` to `29700`), Org (`29693` to `29696`) and Wilderness Golem (`28628` to `28630`, `29692`), then Baby Vell (`21060`), Snowstorm (`23469`), Tripped Safeguard (`24688`) and `Tutorial_Illezra_Move` (`411`). The 11 shared keys have the same `sound_radius` in both clients.
- On client 3474 three rows set less than `100,000`: Lekrashan `21477` (`8,000`), Snowstorm `23469` (`10,000`) and Tripped Safeguard `24688` (`15,000`). The other 24 set `100,000`.

## Open Questions

### Radius Unit and Default

`sound_radius` is probably in centimetres, the unit of world positions, which makes `100,000` one kilometre. Neither the unit nor the radius a character without a row gets is in the file; the client code that reads the table would answer both.
