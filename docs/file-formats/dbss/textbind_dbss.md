# `textbind.dbss` Format

## Purpose

The Korean text of every TextBind name. LOC and inline text can name a text
instead of holding it, as `{TextBind:NAME}` or
`{StringTableBind(TextBind:NAME)}` (see `languagedata_loc.md`, Type 59). Each
record holds the text of one name in four variants. The English and other
translations are LOC type 59 with the same key; this file is the Korean source
and the fallback without LOC.

Client 3537 ships the file as `textbindstaticstatusmanager.bss`, in the same
Layout 1, and no longer ships `textbindoffset.dbss`. Clients up to 3483 ship
`textbind.dbss` and its offset file.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes     | Records          | Row bytes                      |
| ------ | -------------- | --------------------------------- | --------- | ---------------- | ------------------------------ |
| 1      | 1584 and later | `textbind.dbss`                   | 1,953,258 | 1,169 Record     | 64 to 12,716, 1,671 on average |
| 1      | 1584 and later | `textbindoffset.dbss`             | 14,032    | 1,169 Offset Row | 12                             |
| 1      | 3537 and later | `textbindstaticstatusmanager.bss` | 1,981,164 | 1,183 Record     | 64 to 13,872, 1,675 on average |

| Layout | File                              | Known               | Unknown        |
| ------ | --------------------------------- | ------------------- | -------------- |
| 1      | `textbind.dbss`                   | 1,948,582 B (99.8%) | 4,676 B (0.2%) |
| 1      | `textbindoffset.dbss`             | 14,032 B (100.0%)   | 0 B (0.0%)     |
| 1      | `textbindstaticstatusmanager.bss` | 1,976,432 B (99.8%) | 4,732 B (0.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `f5a9566117b4`  |
| 3561   | Layout 1             | `f5a9566117b4`  |
| 3537   | Layout 1             | `f5a9566117b4`  |
| 3483   | Layout 1             | `f5a9566117b4`  |
| 3482   | Layout 1             | `f5a9566117b4`  |
| 3474   | Layout 1             | `f5a9566117b4`  |
| 3473   | Layout 1             | `f5a9566117b4`  |
| 3464   | Layout 1             | `f5a9566117b4`  |
| 3458   | Layout 1             | `f5a9566117b4`  |
| 3454   | Layout 1             | `f5a9566117b4`  |
| 3444   | Layout 1             | `f5a9566117b4`  |
| 3435   | Layout 1             | `f5a9566117b4`  |
| 3426   | Layout 1             | `f5a9566117b4`  |
| 3418   | Layout 1             | `f5a9566117b4`  |
| 3412   | Layout 1             | `f5a9566117b4`  |
| 3402   | Layout 1             | `f5a9566117b4`  |
| 3396   | Layout 1             | `f5a9566117b4`  |
| 3387   | Layout 1             | `f5a9566117b4`  |
| 3381   | Layout 1             | `f5a9566117b4`  |
| 3373   | Layout 1             | `f5a9566117b4`  |
| 3364   | Layout 1             | `f5a9566117b4`  |
| 3356   | Layout 1             | `f5a9566117b4`  |
| 3349   | Layout 1             | `f5a9566117b4`  |
| 3342   | Layout 1             | `f5a9566117b4`  |
| 3335   | Layout 1             | `f5a9566117b4`  |
| 3326   | Layout 1             | `f5a9566117b4`  |
| 3321   | Layout 1             | `f5a9566117b4`  |
| 3314   | Layout 1             | `f5a9566117b4`  |
| 3303   | Layout 1             | `f5a9566117b4`  |
| 3302   | Layout 1             | `f5a9566117b4`  |
| 3293   | Layout 1             | `f5a9566117b4`  |
| 3283   | Layout 1             | `f5a9566117b4`  |
| 3275   | Layout 1             | `f5a9566117b4`  |
| 3267   | Layout 1             | `f5a9566117b4`  |
| 3258   | Layout 1             | `f5a9566117b4`  |
| 3251   | Layout 1             | `f5a9566117b4`  |
| 3242   | Layout 1             | `f5a9566117b4`  |
| 3235   | Layout 1             | `f5a9566117b4`  |
| 3229   | Layout 1             | `f5a9566117b4`  |
| 3212   | Layout 1             | `f5a9566117b4`  |
| 3203   | Layout 1             | `f5a9566117b4`  |
| 3193   | Layout 1             | `f5a9566117b4`  |
| 3186   | Layout 1             | `f5a9566117b4`  |
| 3177   | Layout 1             | `f5a9566117b4`  |
| 3169   | Layout 1             | `f5a9566117b4`  |
| 3158   | Layout 1             | `f5a9566117b4`  |
| 3151   | Layout 1             | `f5a9566117b4`  |
| 3144   | Layout 1             | `f5a9566117b4`  |
| 3133   | Layout 1             | `f5a9566117b4`  |
| 3125   | Layout 1             | `f5a9566117b4`  |
| 3118   | Layout 1             | `f5a9566117b4`  |
| 3111   | Layout 1             | `f5a9566117b4`  |
| 3103   | Layout 1             | `f5a9566117b4`  |
| 3095   | Layout 1             | `f5a9566117b4`  |
| 3086   | Layout 1             | `f5a9566117b4`  |
| 3072   | Layout 1             | `f5a9566117b4`  |
| 3062   | Layout 1             | `f5a9566117b4`  |
| 3052   | Layout 1             | `f5a9566117b4`  |
| 3045   | Layout 1             | `f5a9566117b4`  |
| 3037   | Layout 1             | `f5a9566117b4`  |
| 3030   | Layout 1             | `f5a9566117b4`  |
| 3021   | Layout 1             | `f5a9566117b4`  |
| 3012   | Layout 1             | `f5a9566117b4`  |
| 3002   | Layout 1             | `f5a9566117b4`  |
| 2995   | Layout 1             | `f5a9566117b4`  |
| 2987   | Layout 1             | `f5a9566117b4`  |
| 2978   | Layout 1             | `f5a9566117b4`  |
| 2970   | Layout 1             | `f5a9566117b4`  |
| 2959   | Layout 1             | `f5a9566117b4`  |
| 2951   | Layout 1             | `f5a9566117b4`  |
| 2942   | Layout 1             | `f5a9566117b4`  |
| 2935   | Layout 1             | `f5a9566117b4`  |
| 2932   | Layout 1             | `f5a9566117b4`  |
| 2923   | Layout 1             | `f5a9566117b4`  |
| 2919   | Layout 1             | `f5a9566117b4`  |
| 2907   | Layout 1             | `f5a9566117b4`  |
| 2900   | Layout 1             | `f5a9566117b4`  |
| 2891   | Layout 1             | `f5a9566117b4`  |
| 2882   | Layout 1             | `f5a9566117b4`  |
| 2872   | Layout 1             | `f5a9566117b4`  |
| 2863   | Layout 1             | `f5a9566117b4`  |
| 2855   | Layout 1             | `f5a9566117b4`  |
| 2849   | Layout 1             | `f5a9566117b4`  |
| 2844   | Layout 1             | `f5a9566117b4`  |
| 2834   | Layout 1             | `f5a9566117b4`  |
| 2825   | Layout 1             | `f5a9566117b4`  |
| 2819   | Layout 1             | `f5a9566117b4`  |
| 2811   | Layout 1             | `f5a9566117b4`  |
| 2803   | Layout 1             | `f5a9566117b4`  |
| 2794   | Layout 1             | `f5a9566117b4`  |
| 2783   | Layout 1             | `f5a9566117b4`  |
| 2774   | Layout 1             | `f5a9566117b4`  |
| 2765   | Layout 1             | `f5a9566117b4`  |
| 2756   | Layout 1             | `f5a9566117b4`  |
| 2750   | Layout 1             | `f5a9566117b4`  |
| 2743   | Layout 1             | `f5a9566117b4`  |
| 2736   | Layout 1             | `f5a9566117b4`  |
| 2726   | Layout 1             | `f5a9566117b4`  |
| 2717   | Layout 1             | `f5a9566117b4`  |
| 2709   | Layout 1             | `f5a9566117b4`  |
| 2703   | Layout 1             | `f5a9566117b4`  |
| 2695   | Layout 1             | `f5a9566117b4`  |
| 2684   | Layout 1             | `f5a9566117b4`  |
| 2672   | Layout 1             | `f5a9566117b4`  |
| 2665   | Layout 1             | `f5a9566117b4`  |
| 2657   | Layout 1             | `f5a9566117b4`  |
| 2649   | Layout 1             | `f5a9566117b4`  |
| 2644   | Layout 1             | `f5a9566117b4`  |
| 2637   | Layout 1             | `f5a9566117b4`  |
| 2629   | Layout 1             | `f5a9566117b4`  |
| 2619   | Layout 1             | `f5a9566117b4`  |
| 2612   | Layout 1             | `f5a9566117b4`  |
| 2606   | Layout 1             | `f5a9566117b4`  |
| 2602   | Layout 1             | `f5a9566117b4`  |
| 2601   | Layout 1             | `f5a9566117b4`  |
| 2592   | Layout 1             | `f5a9566117b4`  |
| 2583   | Layout 1             | `f5a9566117b4`  |
| 2575   | Layout 1             | `f5a9566117b4`  |
| 2567   | Layout 1             | `f5a9566117b4`  |
| 2560   | Layout 1             | `f5a9566117b4`  |
| 2553   | Layout 1             | `f5a9566117b4`  |
| 2545   | Layout 1             | `f5a9566117b4`  |
| 2538   | Layout 1             | `f5a9566117b4`  |
| 2529   | Layout 1             | `f5a9566117b4`  |
| 2519   | Layout 1             | `f5a9566117b4`  |
| 2513   | Layout 1             | `f5a9566117b4`  |
| 2510   | Layout 1             | `f5a9566117b4`  |
| 2507   | Layout 1             | `f5a9566117b4`  |
| 2503   | Layout 1             | `f5a9566117b4`  |
| 2498   | Layout 1             | `f5a9566117b4`  |
| 2492   | Layout 1             | `f5a9566117b4`  |
| 2487   | Layout 1             | `f5a9566117b4`  |
| 2480   | Layout 1             | `f5a9566117b4`  |
| 2474   | Layout 1             | `f5a9566117b4`  |
| 2468   | Layout 1             | `f5a9566117b4`  |
| 2460   | Layout 1             | `f5a9566117b4`  |
| 2453   | Layout 1             | `f5a9566117b4`  |
| 2444   | Layout 1             | `f5a9566117b4`  |
| 2438   | Layout 1             | `f5a9566117b4`  |
| 2434   | Layout 1             | `f5a9566117b4`  |
| 2429   | Layout 1             | `f5a9566117b4`  |
| 2421   | Layout 1             | `f5a9566117b4`  |
| 2414   | Layout 1             | `f5a9566117b4`  |
| 2407   | Layout 1             | `f5a9566117b4`  |
| 2401   | Layout 1             | `f5a9566117b4`  |
| 2397   | Layout 1             | `f5a9566117b4`  |
| 2393   | Layout 1             | `f5a9566117b4`  |
| 2384   | Layout 1             | `f5a9566117b4`  |
| 2378   | Layout 1             | `f5a9566117b4`  |
| 2372   | Layout 1             | `f5a9566117b4`  |
| 2358   | Layout 1             | `f5a9566117b4`  |
| 2352   | Layout 1             | `f5a9566117b4`  |
| 2347   | Layout 1             | `f5a9566117b4`  |
| 2343   | Layout 1             | `f5a9566117b4`  |
| 2335   | Layout 1             | `f5a9566117b4`  |
| 2327   | Layout 1             | `f5a9566117b4`  |
| 2324   | Layout 1             | `f5a9566117b4`  |
| 2319   | Layout 1             | `f5a9566117b4`  |
| 2313   | Layout 1             | `f5a9566117b4`  |
| 2308   | Layout 1             | `f5a9566117b4`  |
| 2302   | Layout 1             | `f5a9566117b4`  |
| 2295   | Layout 1             | `f5a9566117b4`  |
| 2290   | Layout 1             | `f5a9566117b4`  |
| 2284   | Layout 1             | `f5a9566117b4`  |
| 2276   | Layout 1             | `f5a9566117b4`  |
| 2269   | Layout 1             | `f5a9566117b4`  |
| 2259   | Layout 1             | `f5a9566117b4`  |
| 2250   | Layout 1             | `f5a9566117b4`  |
| 2243   | Layout 1             | `f5a9566117b4`  |
| 2235   | Layout 1             | `f5a9566117b4`  |
| 2229   | Layout 1             | `f5a9566117b4`  |
| 2224   | Layout 1             | `f5a9566117b4`  |
| 2218   | Layout 1             | `f5a9566117b4`  |
| 2215   | Layout 1             | `f5a9566117b4`  |
| 2207   | Layout 1             | `f5a9566117b4`  |
| 2203   | Layout 1             | `f5a9566117b4`  |
| 2196   | Layout 1             | `f5a9566117b4`  |
| 2192   | Layout 1             | `f5a9566117b4`  |
| 2189   | Layout 1             | `f5a9566117b4`  |
| 2183   | Layout 1             | `f5a9566117b4`  |
| 2179   | Layout 1             | `f5a9566117b4`  |
| 2171   | Layout 1             | `f5a9566117b4`  |
| 2163   | Layout 1             | `f5a9566117b4`  |
| 2156   | Layout 1             | `f5a9566117b4`  |
| 2151   | Layout 1             | `f5a9566117b4`  |
| 2147   | Layout 1             | `f5a9566117b4`  |
| 2142   | Layout 1             | `f5a9566117b4`  |
| 2138   | Layout 1             | `f5a9566117b4`  |
| 2134   | Layout 1             | `f5a9566117b4`  |
| 2130   | Layout 1             | `f5a9566117b4`  |
| 2122   | Layout 1             | `f5a9566117b4`  |
| 2107   | Layout 1             | `f5a9566117b4`  |
| 2098   | Layout 1             | `f5a9566117b4`  |
| 2089   | Layout 1             | `f5a9566117b4`  |
| 2081   | Layout 1             | `f5a9566117b4`  |
| 2073   | Layout 1             | `f5a9566117b4`  |
| 2067   | Layout 1             | `f5a9566117b4`  |
| 2063   | Layout 1             | `f5a9566117b4`  |
| 2059   | Layout 1             | `f5a9566117b4`  |
| 2052   | Layout 1             | `f5a9566117b4`  |
| 2044   | Layout 1             | `f5a9566117b4`  |
| 2039   | Layout 1             | `f5a9566117b4`  |
| 2032   | Layout 1             | `f5a9566117b4`  |
| 2025   | Layout 1             | `f5a9566117b4`  |
| 2011   | Layout 1             | `f5a9566117b4`  |
| 2005   | Layout 1             | `f5a9566117b4`  |
| 2000   | Layout 1             | `f5a9566117b4`  |
| 1996   | Layout 1             | `f5a9566117b4`  |
| 1991   | Layout 1             | `f5a9566117b4`  |
| 1985   | Layout 1             | `f5a9566117b4`  |
| 1980   | Layout 1             | `f5a9566117b4`  |
| 1969   | Layout 1             | `f5a9566117b4`  |
| 1964   | Layout 1             | `f5a9566117b4`  |
| 1958   | Layout 1             | `f5a9566117b4`  |
| 1950   | Layout 1             | `f5a9566117b4`  |
| 1945   | Layout 1             | `f5a9566117b4`  |
| 1937   | Layout 1             | `f5a9566117b4`  |
| 1933   | Layout 1             | `f5a9566117b4`  |
| 1927   | Layout 1             | `f5a9566117b4`  |
| 1921   | Layout 1             | `f5a9566117b4`  |
| 1914   | Layout 1             | `f5a9566117b4`  |
| 1908   | Layout 1             | `f5a9566117b4`  |
| 1897   | Layout 1             | `f5a9566117b4`  |
| 1892   | Layout 1             | `f5a9566117b4`  |
| 1886   | Layout 1             | `f5a9566117b4`  |
| 1881   | Layout 1             | `f5a9566117b4`  |
| 1871   | Layout 1             | `f5a9566117b4`  |
| 1866   | Layout 1             | `f5a9566117b4`  |
| 1862   | Layout 1             | `f5a9566117b4`  |
| 1854   | Layout 1             | `f5a9566117b4`  |
| 1846   | Layout 1             | `f5a9566117b4`  |
| 1838   | Layout 1             | `f5a9566117b4`  |
| 1832   | Layout 1             | `f5a9566117b4`  |
| 1826   | Layout 1             | `f5a9566117b4`  |
| 1822   | Layout 1             | `f5a9566117b4`  |
| 1818   | Layout 1             | `f5a9566117b4`  |
| 1804   | Layout 1             | `f5a9566117b4`  |
| 1794   | Layout 1             | `f5a9566117b4`  |
| 1790   | Layout 1             | `f5a9566117b4`  |
| 1784   | Layout 1             | `f5a9566117b4`  |
| 1774   | Layout 1             | `f5a9566117b4`  |
| 1771   | Layout 1             | `f5a9566117b4`  |
| 1762   | Layout 1             | `f5a9566117b4`  |
| 1759   | Layout 1             | `f5a9566117b4`  |
| 1754   | Layout 1             | `f5a9566117b4`  |
| 1749   | Layout 1             | `f5a9566117b4`  |
| 1743   | Layout 1             | `f5a9566117b4`  |
| 1737   | Layout 1             | `f5a9566117b4`  |
| 1731   | Layout 1             | `f5a9566117b4`  |
| 1725   | Layout 1             | `f5a9566117b4`  |
| 1717   | Layout 1             | `f5a9566117b4`  |
| 1710   | Layout 1             | `f5a9566117b4`  |
| 1704   | Layout 1             | `f5a9566117b4`  |
| 1698   | Layout 1             | `f5a9566117b4`  |
| 1690   | Layout 1             | `f5a9566117b4`  |
| 1685   | Layout 1             | `f5a9566117b4`  |
| 1680   | Layout 1             | `f5a9566117b4`  |
| 1674   | Layout 1             | `f5a9566117b4`  |
| 1668   | Layout 1             | `f5a9566117b4`  |
| 1659   | Layout 1             | `f5a9566117b4`  |
| 1649   | Layout 1             | `f5a9566117b4`  |
| 1642   | Layout 1             | `f5a9566117b4`  |
| 1636   | Layout 1             | `f5a9566117b4`  |
| 1628   | Layout 1             | `f5a9566117b4`  |
| 1622   | Layout 1             | `f5a9566117b4`  |
| 1614   | Layout 1             | `f5a9566117b4`  |
| 1608   | Layout 1             | `f5a9566117b4`  |
| 1602   | Layout 1             | `f5a9566117b4`  |
| 1598   | Layout 1             | `f5a9566117b4`  |
| 1594   | Layout 1             | `f5a9566117b4`  |
| 1590   | Layout 1             | `f5a9566117b4`  |
| 1587   | Layout 1             | `f5a9566117b4`  |
| 1584   | Layout 1             | `f5a9566117b4`  |
| 1579   | No documented layout | `f5a9566117b4`  |
| 1572   | No documented layout | `f5a9566117b4`  |
| 1565   | No documented layout | `f5a9566117b4`  |
| 1559   | No documented layout | `f5a9566117b4`  |
| 1554   | No documented layout | `f5a9566117b4`  |
| 1547   | No documented layout | `f5a9566117b4`  |
| 1537   | No documented layout | `f5a9566117b4`  |
| 1529   | No documented layout | `f5a9566117b4`  |
| 1524   | No documented layout | `f5a9566117b4`  |
| 1519   | No documented layout | `f5a9566117b4`  |
| 1509   | No documented layout | `f5a9566117b4`  |
| 1506   | No documented layout | `f5a9566117b4`  |
| 1504   | No documented layout | `f5a9566117b4`  |
| 1500   | No documented layout | `f5a9566117b4`  |
| 1493   | No documented layout | `f5a9566117b4`  |
| 1489   | No documented layout | `f5a9566117b4`  |
| 1485   | No documented layout | `f5a9566117b4`  |
| 1481   | No documented layout | `f5a9566117b4`  |
| 1474   | No documented layout | `f5a9566117b4`  |
| 1466   | No documented layout | `f5a9566117b4`  |
| 1462   | No documented layout | `f5a9566117b4`  |
| 1459   | No documented layout | `f5a9566117b4`  |
| 1453   | No documented layout | `f5a9566117b4`  |
| 1450   | No documented layout | `f5a9566117b4`  |
| 1445   | No documented layout | `f5a9566117b4`  |
| 1439   | No documented layout | `f5a9566117b4`  |
| 1433   | No documented layout | `f5a9566117b4`  |
| 1430   | No documented layout | `f5a9566117b4`  |
| 1426   | No documented layout | `f5a9566117b4`  |
| 1421   | No documented layout | `f5a9566117b4`  |
| 1417   | No documented layout | `f5a9566117b4`  |
| 1416   | No documented layout | `f5a9566117b4`  |
| 1409   | No documented layout | `f5a9566117b4`  |
| 1405   | No documented layout | `f5a9566117b4`  |
| 1401   | No documented layout | `f5a9566117b4`  |
| 1396   | No documented layout | `f5a9566117b4`  |
| 1391   | No documented layout | `f5a9566117b4`  |
| 1390   | No documented layout | `f5a9566117b4`  |
| 1386   | No documented layout | `f5a9566117b4`  |
| 1381   | No documented layout | `f5a9566117b4`  |
| 1379   | No documented layout | `f5a9566117b4`  |
| 1372   | No documented layout | `f5a9566117b4`  |
| 1366   | No documented layout | `f5a9566117b4`  |
| 1364   | No documented layout | `f5a9566117b4`  |
| 1363   | No documented layout | `f5a9566117b4`  |
| 1360   | No documented layout | `f5a9566117b4`  |
| 1358   | No documented layout | `f5a9566117b4`  |
| 1355   | No documented layout | `f5a9566117b4`  |
| 1351   | No documented layout | `f5a9566117b4`  |
| 1348   | No documented layout | `f5a9566117b4`  |
| 1346   | No documented layout | `f5a9566117b4`  |
| 1341   | No documented layout | `f5a9566117b4`  |
| 1340   | No documented layout | `f5a9566117b4`  |
| 1338   | No documented layout | `f5a9566117b4`  |
| 1335   | No documented layout | `f5a9566117b4`  |
| 1333   | No documented layout | `f5a9566117b4`  |
| 1329   | No documented layout | `f5a9566117b4`  |
| 1327   | No documented layout | `f5a9566117b4`  |
| 1324   | No documented layout | `f5a9566117b4`  |
| 1321   | No documented layout | `f5a9566117b4`  |
| 1319   | No documented layout | `f5a9566117b4`  |
| 1318   | No documented layout | `f5a9566117b4`  |
| 1316   | No documented layout | `f5a9566117b4`  |
| 1313   | No documented layout | `f5a9566117b4`  |
| 1311   | No documented layout | `f5a9566117b4`  |
| 1309   | No documented layout | `f5a9566117b4`  |
| 1304   | No documented layout | `f5a9566117b4`  |
| 1292   | No documented layout | `f5a9566117b4`  |
| 1286   | No documented layout | `f5a9566117b4`  |
| 1280   | No documented layout | `f5a9566117b4`  |
| 1276   | No documented layout | `f5a9566117b4`  |
| 1267   | No file              | `f5a9566117b4`  |
| 1261   | No file              | `f5a9566117b4`  |
| 1256   | No file              | `f5a9566117b4`  |
| 1250   | No file              | `f5a9566117b4`  |
| 1246   | No file              | `f5a9566117b4`  |
| 1239   | No file              | `f5a9566117b4`  |
| 1230   | No file              | `f5a9566117b4`  |
| 1226   | No file              | `f5a9566117b4`  |
| 1220   | No file              | `f5a9566117b4`  |
| 1217   | No file              | `f5a9566117b4`  |
| 1211   | No file              | `f5a9566117b4`  |
| 1210   | No file              | `f5a9566117b4`  |
| 1208   | No file              | `f5a9566117b4`  |
| 1203   | No file              | `f5a9566117b4`  |
| 1197   | No file              | `f5a9566117b4`  |
| 1194   | No file              | `f5a9566117b4`  |
| 1192   | No file              | `f5a9566117b4`  |
| 1187   | No file              | `f5a9566117b4`  |
| 1183   | No file              | `f5a9566117b4`  |
| 1177   | No file              | `f5a9566117b4`  |
| 1173   | No file              | `f5a9566117b4`  |
| 1167   | No file              | `f5a9566117b4`  |
| 1164   | No file              | `f5a9566117b4`  |
| 1156   | No file              | `f5a9566117b4`  |
| 1149   | No file              | `f5a9566117b4`  |
| 1144   | No file              | `f5a9566117b4`  |
| 1137   | No file              | `f5a9566117b4`  |
| 1132   | No file              | `f5a9566117b4`  |
| 1127   | No file              | `f5a9566117b4`  |
| 1122   | No file              | `f5a9566117b4`  |
| 1118   | No file              | `f5a9566117b4`  |
| 1114   | No file              | `f5a9566117b4`  |
| 1109   | No file              | `f5a9566117b4`  |
| 1102   | No file              | `f5a9566117b4`  |
| 1096   | No file              | `f5a9566117b4`  |
| 1088   | No file              | `f5a9566117b4`  |
| 1081   | No file              | `f5a9566117b4`  |
| 1076   | No file              | `f5a9566117b4`  |
| 1069   | No file              | `f5a9566117b4`  |
| 1064   | No file              | `f5a9566117b4`  |
| 1058   | No file              | `f5a9566117b4`  |
| 1051   | No file              | `f5a9566117b4`  |
| 1044   | No file              | `f5a9566117b4`  |
| 1036   | No file              | `f5a9566117b4`  |
| 1026   | No file              | `f5a9566117b4`  |
| 1016   | No file              | `f5a9566117b4`  |
| 1009   | No file              | `f5a9566117b4`  |
| 1005   | No file              | `f5a9566117b4`  |
| 1000   | No file              | `f5a9566117b4`  |
| 998    | No file              | `f5a9566117b4`  |
| 990    | No file              | `f5a9566117b4`  |
| 979    | No file              | `f5a9566117b4`  |
| 972    | No file              | `f5a9566117b4`  |
| 963    | No file              | `f5a9566117b4`  |
| 955    | No file              | `f5a9566117b4`  |
| 946    | No file              | `f5a9566117b4`  |
| 938    | No file              | `f5a9566117b4`  |
| 927    | No file              | `f5a9566117b4`  |
| 911    | No file              | `f5a9566117b4`  |
| 904    | No file              | `f5a9566117b4`  |
| 899    | No file              | `f5a9566117b4`  |
| 894    | No file              | `f5a9566117b4`  |
| 885    | No file              | `f5a9566117b4`  |
| 879    | No file              | `f5a9566117b4`  |
| 872    | No file              | `f5a9566117b4`  |
| 864    | No file              | `f5a9566117b4`  |
| 855    | No file              | `f5a9566117b4`  |
| 853    | No file              | `f5a9566117b4`  |
| 845    | No file              | `f5a9566117b4`  |
| 837    | No file              | `f5a9566117b4`  |
| 829    | No file              | `f5a9566117b4`  |
| 822    | No file              | `f5a9566117b4`  |
| 814    | No file              | `f5a9566117b4`  |
| 805    | No file              | `f5a9566117b4`  |
| 794    | No file              | `f5a9566117b4`  |
| 787    | No file              | `f5a9566117b4`  |
| 780    | No file              | `f5a9566117b4`  |
| 771    | No file              | `f5a9566117b4`  |
| 760    | No file              | `f5a9566117b4`  |
| 748    | No file              | `f5a9566117b4`  |
| 741    | No file              | `f5a9566117b4`  |
| 736    | No file              | `f5a9566117b4`  |
| 731    | No file              | `f5a9566117b4`  |
| 723    | No file              | `f5a9566117b4`  |
| 711    | No file              | `f5a9566117b4`  |
| 707    | No file              | `f5a9566117b4`  |
| 697    | No file              | `f5a9566117b4`  |
| 689    | No file              | `f5a9566117b4`  |
| 683    | No file              | `f5a9566117b4`  |
| 678    | No file              | `f5a9566117b4`  |
| 670    | No file              | `f5a9566117b4`  |
| 661    | No file              | `f5a9566117b4`  |
| 656    | No file              | `f5a9566117b4`  |
| 652    | No file              | `f5a9566117b4`  |
| 643    | No file              | `f5a9566117b4`  |
| 637    | No file              | `f5a9566117b4`  |
| 630    | No file              | `f5a9566117b4`  |
| 627    | No file              | `f5a9566117b4`  |
| 621    | No file              | `f5a9566117b4`  |
| 617    | No file              | `f5a9566117b4`  |
| 615    | No file              | `f5a9566117b4`  |
| 606    | No file              | `f5a9566117b4`  |
| 599    | No file              | `f5a9566117b4`  |
| 592    | No file              | `f5a9566117b4`  |
| 586    | No file              | `f5a9566117b4`  |
| 577    | No file              | `f5a9566117b4`  |
| 569    | No file              | `f5a9566117b4`  |
| 561    | No file              | `f5a9566117b4`  |
| 554    | No file              | `f5a9566117b4`  |
| 542    | No file              | `f5a9566117b4`  |
| 532    | No file              | `f5a9566117b4`  |
| 531    | No file              | `f5a9566117b4`  |
| 526    | No file              | `f5a9566117b4`  |
| 521    | No file              | `f5a9566117b4`  |
| 517    | No file              | `f5a9566117b4`  |
| 510    | No file              | `f5a9566117b4`  |
| 508    | No file              | `f5a9566117b4`  |
| 504    | No file              | `f5a9566117b4`  |
| 497    | No file              | `f5a9566117b4`  |
| 491    | No file              | `f5a9566117b4`  |
| 485    | No file              | `f5a9566117b4`  |
| 478    | No file              | `f5a9566117b4`  |
| 472    | No file              | `f5a9566117b4`  |
| 466    | No file              | `f5a9566117b4`  |
| 457    | No file              | `f5a9566117b4`  |
| 452    | No file              | `f5a9566117b4`  |
| 449    | No file              | `f5a9566117b4`  |
| 435    | No file              | `f5a9566117b4`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                  |
| --------------------- | -------- | ----------------------------------------------------- |
| `textbindoffset.dbss` | Optional | `key -> (offset, size)` index; records also read in order without it |
| `languagedata_*.loc`  | Optional | Type 59: the same texts in the user language, `str_id4` = variant |

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type          | Field   | Notes                                |
| ------- | ------------- | ------- | ------------------------------------ |
| `+0x00` | u32           | count   | `1,166` on client 3464               |
| `+0x04` | Record[count] | records | Back to back, no padding; see Record |

The records tile the file: the first starts at `0x04` and the last ends at
the end of the file (1,951,374 bytes on client 3464).

### Record (variable: 40 bytes + texts)

| Offset           | Type  | Field                 | Notes |
| ---------------- | ----- | --------------------- | ----- |
| `+0x00`          | u32   | key                   | `key_hash()` of the TextBind name: lookup3 `hashlittle` over the UTF-16LE name, seed `0xC5EDE`, the `stringtable.bss` key hash. LOC type 59 `str_id1` |
| `+0x04`          | str16 | variant_0             | PC text, see Variants |
| `variant_0+0x00` | str16 | variant_1             | PlayStation text, see Variants |
| `variant_1+0x00` | str16 | variant_2             | Console text, see Variants |
| `variant_2+0x00` | u32   | unknown_pre_variant_3 | `0` on all 1,166 records (client 3464) |
| `variant_2+0x04` | str16 | variant_3             | See Variants |

Each string is a u64 length in UTF-16 code units followed by that many
UTF-16LE units, no terminator (`RecordReader.text(wide=True)`). The
`unknown_pre_variant_3` u32 has no fixed offset; it follows the end of
`variant_2`.

### `textbindoffset.dbss`

| Offset  | Type              | Field | Notes                         |
| ------- | ----------------- | ----- | ----------------------------- |
| `+0x00` | u32               | count | Same count as `textbind.dbss` |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                |

No PABR magic. The rows are not in file order or key order; sorted by
`offset` they tile `textbind.dbss` from `0x04` to its end. Read with
`parse_bare_u32_offset_rows()`.

### Offset Row (12 bytes)

| Offset  | Type | Field  | Notes                                        |
| ------- | ---- | ------ | -------------------------------------------- |
| `+0x00` | u32  | key    | Record key, repeated per row                 |
| `+0x04` | u32  | offset | Byte offset of the record in `textbind.dbss` |
| `+0x08` | u32  | size   | Byte size of the record                      |

## Variants

Counted on client 3464:

| Variant | Platform     | Evidence |
| ------- | ------------ | -------- |
| 0       | PC           | Key hints name the mouse actions (`{KeyBind:Attack1}` 235 times, `{KeyBind:Attack2}` 173, `{KeyBind:Confirm}` once). The `TextBind_Table` of the version 519 server emulator has `Key`, `PC` and `Console` columns; its `PC` text equals variant 0 on 233 of the 258 names both hold, and the other 25 differ by later wording changes (`말` to `탑승물`) |
| 1       | PlayStation  | The only variant with `컨트롤러` (12 records, the others say `게임 패드`), `DUALSHOCK` and PlayStation names (4 records), and never `xbox` (variants 0, 2 and 3 have it in 11 records each). Key hints use `{KeyBind:Confirm}` 106 times |
| 2       | Console      | Differs from variant 1 in 82 records: it says `게임 패드` where variant 1 says `컨트롤러` or `DUALSHOCK™4`, and holds `xbox` in 11 records. Key hints use `{KeyBind:Confirm}` 104 times |
| 3       | Not known    | Equal to variant 0 in 1,010 records and to variant 1 in 777; see Open Questions |

All four variants are equal in 635 records. Every record has a non-empty
variant 0. 452 variants hold another TextBind placeholder.

## Notes

- The TextBind name is not stored; only its hash is. Names appear in the
  placeholders that use them, such as `GROWTHPASS_PC_CONSOLE_SEP1` in quest
  4470 / 3.
- LOC type 59 holds 1,203 names on client 3464: all 1,166 of this file and 37
  more with no Korean record.
- The `TEXT_BIND_KR` lookup index maps `key` to the Korean variant 0 text.
  `resolve_text_binds()` in `_common/loc.py` falls back to it when LOC is not
  loaded or has no type 59 text for a name.
- No client Lua script mentions TextBind or picks a variant; the game fills
  placeholders itself.

## Open Questions

### Variant 3

Variant 3 matches variant 0 in 1,010 records, but in 14 records it swaps the
mouse hints for pad buttons (`{KeyBind:Dash}+{KeyBind:Attack2}` becomes
`{KeyBind:Symbol_LT}+{KeyBind:Symbol_X}`), and the chat tip record says
`눌러보세요` ("press") where variant 0 says `클릭해보세요` ("click"). It may be the PC text
for a gamepad player, or the Xbox text with variant 2 being something else.

### `unknown_pre_variant_3`

The u32 between variants 2 and 3 is `0` on every record of client 3464, so
its meaning cannot be read from the data.
