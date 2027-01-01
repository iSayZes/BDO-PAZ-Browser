# `tooltiptable.dbss` Format

## Purpose

The tooltip text lines that skill and item tooltips are built from. Each
row is one line: the hash of its string key (`DAM_ATT`), the Korean text
with `{p0}` to `{p9}` placeholders for the values the tooltip fills in, the
number of placeholders, the tooltip type and, on skill lines, the effect
icons the skill window shows next to the line (Invincible, Super Armor,
Knockdown and so on). The rows sit in one section per tooltip type, and
the texts in the PABR string table at the end of the file.
`tooltiptableoffset.dbss` indexes every row by type and key hash. LOC type
46 holds the translated line under `(key_hash, 0, tooltip_type, 0)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes   | Records                          | Row bytes |
| ------ | -------------- | ------------------------- | ------- | -------------------------------- | --------- |
| 2      | 1324 and later | `tooltiptable.dbss`       | 894,874 | 3 Section, 4,660 Row             | 21        |
| 2      | 1324 and later | `tooltiptableoffset.dbss` | 55,936  | 4,659 Index Row, 3 Index Section | 12        |
| 1      | 1230 to 1321   | `tooltiptable.dbss`       | 405,047 | 2,554 Row, 3 Section             | 17        |
| 1      | 1230 to 1321   | `tooltiptableoffset.dbss` | 30,676  | 2,554 Index Row, 3 Index Section | 12        |

| Layout | File                      | Known              | Unknown    |
| ------ | ------------------------- | ------------------ | ---------- |
| 2      | `tooltiptable.dbss`       | 894,874 B (100.0%) | 0 B (0.0%) |
| 2      | `tooltiptableoffset.dbss` | 55,936 B (100.0%)  | 0 B (0.0%) |
| 1      | `tooltiptable.dbss`       | 405,047 B (100.0%) | 0 B (0.0%) |
| 1      | `tooltiptableoffset.dbss` | 30,676 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `4ebb466e4bb4`  |
| 3561   | Layout 2 | `4ebb466e4bb4`  |
| 3537   | Layout 2 | `4ebb466e4bb4`  |
| 3483   | Layout 2 | `4ebb466e4bb4`  |
| 3482   | Layout 2 | `4ebb466e4bb4`  |
| 3474   | Layout 2 | `4ebb466e4bb4`  |
| 3473   | Layout 2 | `4ebb466e4bb4`  |
| 3464   | Layout 2 | `4ebb466e4bb4`  |
| 3458   | Layout 2 | `4ebb466e4bb4`  |
| 3454   | Layout 2 | `4ebb466e4bb4`  |
| 3444   | Layout 2 | `4ebb466e4bb4`  |
| 3435   | Layout 2 | `4ebb466e4bb4`  |
| 3426   | Layout 2 | `4ebb466e4bb4`  |
| 3418   | Layout 2 | `4ebb466e4bb4`  |
| 3412   | Layout 2 | `4ebb466e4bb4`  |
| 3402   | Layout 2 | `4ebb466e4bb4`  |
| 3396   | Layout 2 | `4ebb466e4bb4`  |
| 3387   | Layout 2 | `4ebb466e4bb4`  |
| 3381   | Layout 2 | `4ebb466e4bb4`  |
| 3373   | Layout 2 | `4ebb466e4bb4`  |
| 3364   | Layout 2 | `4ebb466e4bb4`  |
| 3356   | Layout 2 | `4ebb466e4bb4`  |
| 3349   | Layout 2 | `4ebb466e4bb4`  |
| 3342   | Layout 2 | `4ebb466e4bb4`  |
| 3335   | Layout 2 | `4ebb466e4bb4`  |
| 3326   | Layout 2 | `4ebb466e4bb4`  |
| 3321   | Layout 2 | `4ebb466e4bb4`  |
| 3314   | Layout 2 | `4ebb466e4bb4`  |
| 3303   | Layout 2 | `4ebb466e4bb4`  |
| 3302   | Layout 2 | `4ebb466e4bb4`  |
| 3293   | Layout 2 | `4ebb466e4bb4`  |
| 3283   | Layout 2 | `4ebb466e4bb4`  |
| 3275   | Layout 2 | `4ebb466e4bb4`  |
| 3267   | Layout 2 | `4ebb466e4bb4`  |
| 3258   | Layout 2 | `4ebb466e4bb4`  |
| 3251   | Layout 2 | `4ebb466e4bb4`  |
| 3242   | Layout 2 | `4ebb466e4bb4`  |
| 3235   | Layout 2 | `4ebb466e4bb4`  |
| 3229   | Layout 2 | `4ebb466e4bb4`  |
| 3212   | Layout 2 | `4ebb466e4bb4`  |
| 3203   | Layout 2 | `4ebb466e4bb4`  |
| 3193   | Layout 2 | `4ebb466e4bb4`  |
| 3186   | Layout 2 | `4ebb466e4bb4`  |
| 3177   | Layout 2 | `4ebb466e4bb4`  |
| 3169   | Layout 2 | `4ebb466e4bb4`  |
| 3158   | Layout 2 | `4ebb466e4bb4`  |
| 3151   | Layout 2 | `4ebb466e4bb4`  |
| 3144   | Layout 2 | `4ebb466e4bb4`  |
| 3133   | Layout 2 | `4ebb466e4bb4`  |
| 3125   | Layout 2 | `4ebb466e4bb4`  |
| 3118   | Layout 2 | `4ebb466e4bb4`  |
| 3111   | Layout 2 | `4ebb466e4bb4`  |
| 3103   | Layout 2 | `4ebb466e4bb4`  |
| 3095   | Layout 2 | `4ebb466e4bb4`  |
| 3086   | Layout 2 | `4ebb466e4bb4`  |
| 3072   | Layout 2 | `4ebb466e4bb4`  |
| 3062   | Layout 2 | `4ebb466e4bb4`  |
| 3052   | Layout 2 | `4ebb466e4bb4`  |
| 3045   | Layout 2 | `4ebb466e4bb4`  |
| 3037   | Layout 2 | `4ebb466e4bb4`  |
| 3030   | Layout 2 | `4ebb466e4bb4`  |
| 3021   | Layout 2 | `4ebb466e4bb4`  |
| 3012   | Layout 2 | `4ebb466e4bb4`  |
| 3002   | Layout 2 | `4ebb466e4bb4`  |
| 2995   | Layout 2 | `4ebb466e4bb4`  |
| 2987   | Layout 2 | `4ebb466e4bb4`  |
| 2978   | Layout 2 | `4ebb466e4bb4`  |
| 2970   | Layout 2 | `4ebb466e4bb4`  |
| 2959   | Layout 2 | `4ebb466e4bb4`  |
| 2951   | Layout 2 | `4ebb466e4bb4`  |
| 2942   | Layout 2 | `4ebb466e4bb4`  |
| 2935   | Layout 2 | `4ebb466e4bb4`  |
| 2932   | Layout 2 | `4ebb466e4bb4`  |
| 2923   | Layout 2 | `4ebb466e4bb4`  |
| 2919   | Layout 2 | `4ebb466e4bb4`  |
| 2907   | Layout 2 | `4ebb466e4bb4`  |
| 2900   | Layout 2 | `4ebb466e4bb4`  |
| 2891   | Layout 2 | `4ebb466e4bb4`  |
| 2882   | Layout 2 | `4ebb466e4bb4`  |
| 2872   | Layout 2 | `4ebb466e4bb4`  |
| 2863   | Layout 2 | `4ebb466e4bb4`  |
| 2855   | Layout 2 | `4ebb466e4bb4`  |
| 2849   | Layout 2 | `4ebb466e4bb4`  |
| 2844   | Layout 2 | `4ebb466e4bb4`  |
| 2834   | Layout 2 | `4ebb466e4bb4`  |
| 2825   | Layout 2 | `4ebb466e4bb4`  |
| 2819   | Layout 2 | `4ebb466e4bb4`  |
| 2811   | Layout 2 | `4ebb466e4bb4`  |
| 2803   | Layout 2 | `4ebb466e4bb4`  |
| 2794   | Layout 2 | `4ebb466e4bb4`  |
| 2783   | Layout 2 | `4ebb466e4bb4`  |
| 2774   | Layout 2 | `4ebb466e4bb4`  |
| 2765   | Layout 2 | `4ebb466e4bb4`  |
| 2756   | Layout 2 | `4ebb466e4bb4`  |
| 2750   | Layout 2 | `4ebb466e4bb4`  |
| 2743   | Layout 2 | `4ebb466e4bb4`  |
| 2736   | Layout 2 | `4ebb466e4bb4`  |
| 2726   | Layout 2 | `4ebb466e4bb4`  |
| 2717   | Layout 2 | `4ebb466e4bb4`  |
| 2709   | Layout 2 | `4ebb466e4bb4`  |
| 2703   | Layout 2 | `4ebb466e4bb4`  |
| 2695   | Layout 2 | `4ebb466e4bb4`  |
| 2684   | Layout 2 | `4ebb466e4bb4`  |
| 2672   | Layout 2 | `4ebb466e4bb4`  |
| 2665   | Layout 2 | `4ebb466e4bb4`  |
| 2657   | Layout 2 | `4ebb466e4bb4`  |
| 2649   | Layout 2 | `4ebb466e4bb4`  |
| 2644   | Layout 2 | `4ebb466e4bb4`  |
| 2637   | Layout 2 | `4ebb466e4bb4`  |
| 2629   | Layout 2 | `4ebb466e4bb4`  |
| 2619   | Layout 2 | `4ebb466e4bb4`  |
| 2612   | Layout 2 | `4ebb466e4bb4`  |
| 2606   | Layout 2 | `4ebb466e4bb4`  |
| 2602   | Layout 2 | `4ebb466e4bb4`  |
| 2601   | Layout 2 | `4ebb466e4bb4`  |
| 2592   | Layout 2 | `4ebb466e4bb4`  |
| 2583   | Layout 2 | `4ebb466e4bb4`  |
| 2575   | Layout 2 | `4ebb466e4bb4`  |
| 2567   | Layout 2 | `4ebb466e4bb4`  |
| 2560   | Layout 2 | `4ebb466e4bb4`  |
| 2553   | Layout 2 | `4ebb466e4bb4`  |
| 2545   | Layout 2 | `4ebb466e4bb4`  |
| 2538   | Layout 2 | `4ebb466e4bb4`  |
| 2529   | Layout 2 | `4ebb466e4bb4`  |
| 2519   | Layout 2 | `4ebb466e4bb4`  |
| 2513   | Layout 2 | `4ebb466e4bb4`  |
| 2510   | Layout 2 | `4ebb466e4bb4`  |
| 2507   | Layout 2 | `4ebb466e4bb4`  |
| 2503   | Layout 2 | `4ebb466e4bb4`  |
| 2498   | Layout 2 | `4ebb466e4bb4`  |
| 2492   | Layout 2 | `4ebb466e4bb4`  |
| 2487   | Layout 2 | `4ebb466e4bb4`  |
| 2480   | Layout 2 | `4ebb466e4bb4`  |
| 2474   | Layout 2 | `4ebb466e4bb4`  |
| 2468   | Layout 2 | `4ebb466e4bb4`  |
| 2460   | Layout 2 | `4ebb466e4bb4`  |
| 2453   | Layout 2 | `4ebb466e4bb4`  |
| 2444   | Layout 2 | `4ebb466e4bb4`  |
| 2438   | Layout 2 | `4ebb466e4bb4`  |
| 2434   | Layout 2 | `4ebb466e4bb4`  |
| 2429   | Layout 2 | `4ebb466e4bb4`  |
| 2421   | Layout 2 | `4ebb466e4bb4`  |
| 2414   | Layout 2 | `4ebb466e4bb4`  |
| 2407   | Layout 2 | `4ebb466e4bb4`  |
| 2401   | Layout 2 | `4ebb466e4bb4`  |
| 2397   | Layout 2 | `4ebb466e4bb4`  |
| 2393   | Layout 2 | `4ebb466e4bb4`  |
| 2384   | Layout 2 | `4ebb466e4bb4`  |
| 2378   | Layout 2 | `4ebb466e4bb4`  |
| 2372   | Layout 2 | `4ebb466e4bb4`  |
| 2358   | Layout 2 | `4ebb466e4bb4`  |
| 2352   | Layout 2 | `4ebb466e4bb4`  |
| 2347   | Layout 2 | `4ebb466e4bb4`  |
| 2343   | Layout 2 | `4ebb466e4bb4`  |
| 2335   | Layout 2 | `4ebb466e4bb4`  |
| 2327   | Layout 2 | `4ebb466e4bb4`  |
| 2324   | Layout 2 | `4ebb466e4bb4`  |
| 2319   | Layout 2 | `4ebb466e4bb4`  |
| 2313   | Layout 2 | `4ebb466e4bb4`  |
| 2308   | Layout 2 | `4ebb466e4bb4`  |
| 2302   | Layout 2 | `4ebb466e4bb4`  |
| 2295   | Layout 2 | `4ebb466e4bb4`  |
| 2290   | Layout 2 | `4ebb466e4bb4`  |
| 2284   | Layout 2 | `4ebb466e4bb4`  |
| 2276   | Layout 2 | `4ebb466e4bb4`  |
| 2269   | Layout 2 | `4ebb466e4bb4`  |
| 2259   | Layout 2 | `4ebb466e4bb4`  |
| 2250   | Layout 2 | `4ebb466e4bb4`  |
| 2243   | Layout 2 | `4ebb466e4bb4`  |
| 2235   | Layout 2 | `4ebb466e4bb4`  |
| 2229   | Layout 2 | `4ebb466e4bb4`  |
| 2224   | Layout 2 | `4ebb466e4bb4`  |
| 2218   | Layout 2 | `4ebb466e4bb4`  |
| 2215   | Layout 2 | `4ebb466e4bb4`  |
| 2207   | Layout 2 | `4ebb466e4bb4`  |
| 2203   | Layout 2 | `4ebb466e4bb4`  |
| 2196   | Layout 2 | `4ebb466e4bb4`  |
| 2192   | Layout 2 | `4ebb466e4bb4`  |
| 2189   | Layout 2 | `4ebb466e4bb4`  |
| 2183   | Layout 2 | `4ebb466e4bb4`  |
| 2179   | Layout 2 | `4ebb466e4bb4`  |
| 2171   | Layout 2 | `4ebb466e4bb4`  |
| 2163   | Layout 2 | `4ebb466e4bb4`  |
| 2156   | Layout 2 | `4ebb466e4bb4`  |
| 2151   | Layout 2 | `4ebb466e4bb4`  |
| 2147   | Layout 2 | `4ebb466e4bb4`  |
| 2142   | Layout 2 | `4ebb466e4bb4`  |
| 2138   | Layout 2 | `4ebb466e4bb4`  |
| 2134   | Layout 2 | `4ebb466e4bb4`  |
| 2130   | Layout 2 | `4ebb466e4bb4`  |
| 2122   | Layout 2 | `4ebb466e4bb4`  |
| 2107   | Layout 2 | `4ebb466e4bb4`  |
| 2098   | Layout 2 | `4ebb466e4bb4`  |
| 2089   | Layout 2 | `4ebb466e4bb4`  |
| 2081   | Layout 2 | `4ebb466e4bb4`  |
| 2073   | Layout 2 | `4ebb466e4bb4`  |
| 2067   | Layout 2 | `4ebb466e4bb4`  |
| 2063   | Layout 2 | `4ebb466e4bb4`  |
| 2059   | Layout 2 | `4ebb466e4bb4`  |
| 2052   | Layout 2 | `4ebb466e4bb4`  |
| 2044   | Layout 2 | `4ebb466e4bb4`  |
| 2039   | Layout 2 | `4ebb466e4bb4`  |
| 2032   | Layout 2 | `4ebb466e4bb4`  |
| 2025   | Layout 2 | `4ebb466e4bb4`  |
| 2011   | Layout 2 | `4ebb466e4bb4`  |
| 2005   | Layout 2 | `4ebb466e4bb4`  |
| 2000   | Layout 2 | `4ebb466e4bb4`  |
| 1996   | Layout 2 | `4ebb466e4bb4`  |
| 1991   | Layout 2 | `4ebb466e4bb4`  |
| 1985   | Layout 2 | `4ebb466e4bb4`  |
| 1980   | Layout 2 | `4ebb466e4bb4`  |
| 1969   | Layout 2 | `4ebb466e4bb4`  |
| 1964   | Layout 2 | `4ebb466e4bb4`  |
| 1958   | Layout 2 | `4ebb466e4bb4`  |
| 1950   | Layout 2 | `4ebb466e4bb4`  |
| 1945   | Layout 2 | `4ebb466e4bb4`  |
| 1937   | Layout 2 | `4ebb466e4bb4`  |
| 1933   | Layout 2 | `4ebb466e4bb4`  |
| 1927   | Layout 2 | `4ebb466e4bb4`  |
| 1921   | Layout 2 | `4ebb466e4bb4`  |
| 1914   | Layout 2 | `4ebb466e4bb4`  |
| 1908   | Layout 2 | `4ebb466e4bb4`  |
| 1897   | Layout 2 | `4ebb466e4bb4`  |
| 1892   | Layout 2 | `4ebb466e4bb4`  |
| 1886   | Layout 2 | `4ebb466e4bb4`  |
| 1881   | Layout 2 | `4ebb466e4bb4`  |
| 1871   | Layout 2 | `4ebb466e4bb4`  |
| 1866   | Layout 2 | `4ebb466e4bb4`  |
| 1862   | Layout 2 | `4ebb466e4bb4`  |
| 1854   | Layout 2 | `4ebb466e4bb4`  |
| 1846   | Layout 2 | `4ebb466e4bb4`  |
| 1838   | Layout 2 | `4ebb466e4bb4`  |
| 1832   | Layout 2 | `4ebb466e4bb4`  |
| 1826   | Layout 2 | `4ebb466e4bb4`  |
| 1822   | Layout 2 | `4ebb466e4bb4`  |
| 1818   | Layout 2 | `4ebb466e4bb4`  |
| 1804   | Layout 2 | `4ebb466e4bb4`  |
| 1794   | Layout 2 | `4ebb466e4bb4`  |
| 1790   | Layout 2 | `4ebb466e4bb4`  |
| 1784   | Layout 2 | `4ebb466e4bb4`  |
| 1774   | Layout 2 | `4ebb466e4bb4`  |
| 1771   | Layout 2 | `4ebb466e4bb4`  |
| 1762   | Layout 2 | `4ebb466e4bb4`  |
| 1759   | Layout 2 | `4ebb466e4bb4`  |
| 1754   | Layout 2 | `4ebb466e4bb4`  |
| 1749   | Layout 2 | `4ebb466e4bb4`  |
| 1743   | Layout 2 | `4ebb466e4bb4`  |
| 1737   | Layout 2 | `4ebb466e4bb4`  |
| 1731   | Layout 2 | `4ebb466e4bb4`  |
| 1725   | Layout 2 | `4ebb466e4bb4`  |
| 1717   | Layout 2 | `4ebb466e4bb4`  |
| 1710   | Layout 2 | `4ebb466e4bb4`  |
| 1704   | Layout 2 | `4ebb466e4bb4`  |
| 1698   | Layout 2 | `4ebb466e4bb4`  |
| 1690   | Layout 2 | `4ebb466e4bb4`  |
| 1685   | Layout 2 | `4ebb466e4bb4`  |
| 1680   | Layout 2 | `4ebb466e4bb4`  |
| 1674   | Layout 2 | `4ebb466e4bb4`  |
| 1668   | Layout 2 | `4ebb466e4bb4`  |
| 1659   | Layout 2 | `4ebb466e4bb4`  |
| 1649   | Layout 2 | `4ebb466e4bb4`  |
| 1642   | Layout 2 | `4ebb466e4bb4`  |
| 1636   | Layout 2 | `4ebb466e4bb4`  |
| 1628   | Layout 2 | `4ebb466e4bb4`  |
| 1622   | Layout 2 | `4ebb466e4bb4`  |
| 1614   | Layout 2 | `4ebb466e4bb4`  |
| 1608   | Layout 2 | `4ebb466e4bb4`  |
| 1602   | Layout 2 | `4ebb466e4bb4`  |
| 1598   | Layout 2 | `4ebb466e4bb4`  |
| 1594   | Layout 2 | `4ebb466e4bb4`  |
| 1590   | Layout 2 | `4ebb466e4bb4`  |
| 1587   | Layout 2 | `4ebb466e4bb4`  |
| 1584   | Layout 2 | `4ebb466e4bb4`  |
| 1579   | Layout 2 | `4ebb466e4bb4`  |
| 1572   | Layout 2 | `4ebb466e4bb4`  |
| 1565   | Layout 2 | `4ebb466e4bb4`  |
| 1559   | Layout 2 | `4ebb466e4bb4`  |
| 1554   | Layout 2 | `4ebb466e4bb4`  |
| 1547   | Layout 2 | `4ebb466e4bb4`  |
| 1537   | Layout 2 | `4ebb466e4bb4`  |
| 1529   | Layout 2 | `4ebb466e4bb4`  |
| 1524   | Layout 2 | `4ebb466e4bb4`  |
| 1519   | Layout 2 | `4ebb466e4bb4`  |
| 1509   | Layout 2 | `4ebb466e4bb4`  |
| 1506   | Layout 2 | `4ebb466e4bb4`  |
| 1504   | Layout 2 | `4ebb466e4bb4`  |
| 1500   | Layout 2 | `4ebb466e4bb4`  |
| 1493   | Layout 2 | `4ebb466e4bb4`  |
| 1489   | Layout 2 | `4ebb466e4bb4`  |
| 1485   | Layout 2 | `4ebb466e4bb4`  |
| 1481   | Layout 2 | `4ebb466e4bb4`  |
| 1474   | Layout 2 | `4ebb466e4bb4`  |
| 1466   | Layout 2 | `4ebb466e4bb4`  |
| 1462   | Layout 2 | `4ebb466e4bb4`  |
| 1459   | Layout 2 | `4ebb466e4bb4`  |
| 1453   | Layout 2 | `4ebb466e4bb4`  |
| 1450   | Layout 2 | `4ebb466e4bb4`  |
| 1445   | Layout 2 | `4ebb466e4bb4`  |
| 1439   | Layout 2 | `4ebb466e4bb4`  |
| 1433   | Layout 2 | `4ebb466e4bb4`  |
| 1430   | Layout 2 | `4ebb466e4bb4`  |
| 1426   | Layout 2 | `4ebb466e4bb4`  |
| 1421   | Layout 2 | `4ebb466e4bb4`  |
| 1417   | Layout 2 | `4ebb466e4bb4`  |
| 1416   | Layout 2 | `4ebb466e4bb4`  |
| 1409   | Layout 2 | `4ebb466e4bb4`  |
| 1405   | Layout 2 | `4ebb466e4bb4`  |
| 1401   | Layout 2 | `4ebb466e4bb4`  |
| 1396   | Layout 2 | `4ebb466e4bb4`  |
| 1391   | Layout 2 | `4ebb466e4bb4`  |
| 1390   | Layout 2 | `4ebb466e4bb4`  |
| 1386   | Layout 2 | `4ebb466e4bb4`  |
| 1381   | Layout 2 | `4ebb466e4bb4`  |
| 1379   | Layout 2 | `4ebb466e4bb4`  |
| 1372   | Layout 2 | `4ebb466e4bb4`  |
| 1366   | Layout 2 | `4ebb466e4bb4`  |
| 1364   | Layout 2 | `4ebb466e4bb4`  |
| 1363   | Layout 2 | `4ebb466e4bb4`  |
| 1360   | Layout 2 | `4ebb466e4bb4`  |
| 1358   | Layout 2 | `4ebb466e4bb4`  |
| 1355   | Layout 2 | `4ebb466e4bb4`  |
| 1351   | Layout 2 | `4ebb466e4bb4`  |
| 1348   | Layout 2 | `4ebb466e4bb4`  |
| 1346   | Layout 2 | `4ebb466e4bb4`  |
| 1341   | Layout 2 | `4ebb466e4bb4`  |
| 1340   | Layout 2 | `4ebb466e4bb4`  |
| 1338   | Layout 2 | `4ebb466e4bb4`  |
| 1335   | Layout 2 | `4ebb466e4bb4`  |
| 1333   | Layout 2 | `4ebb466e4bb4`  |
| 1329   | Layout 2 | `4ebb466e4bb4`  |
| 1327   | Layout 2 | `4ebb466e4bb4`  |
| 1324   | Layout 2 | `4ebb466e4bb4`  |
| 1321   | Layout 1 | `4ebb466e4bb4`  |
| 1319   | Layout 1 | `4ebb466e4bb4`  |
| 1318   | Layout 1 | `4ebb466e4bb4`  |
| 1316   | Layout 1 | `4ebb466e4bb4`  |
| 1313   | Layout 1 | `4ebb466e4bb4`  |
| 1311   | Layout 1 | `4ebb466e4bb4`  |
| 1309   | Layout 1 | `4ebb466e4bb4`  |
| 1304   | Layout 1 | `4ebb466e4bb4`  |
| 1292   | Layout 1 | `4ebb466e4bb4`  |
| 1286   | Layout 1 | `4ebb466e4bb4`  |
| 1280   | Layout 1 | `4ebb466e4bb4`  |
| 1276   | Layout 1 | `4ebb466e4bb4`  |
| 1267   | Layout 1 | `4ebb466e4bb4`  |
| 1261   | Layout 1 | `4ebb466e4bb4`  |
| 1256   | Layout 1 | `4ebb466e4bb4`  |
| 1250   | Layout 1 | `4ebb466e4bb4`  |
| 1246   | Layout 1 | `4ebb466e4bb4`  |
| 1239   | Layout 1 | `4ebb466e4bb4`  |
| 1230   | Layout 1 | `4ebb466e4bb4`  |
| 1226   | No file  | `4ebb466e4bb4`  |
| 1220   | No file  | `4ebb466e4bb4`  |
| 1217   | No file  | `4ebb466e4bb4`  |
| 1211   | No file  | `4ebb466e4bb4`  |
| 1210   | No file  | `4ebb466e4bb4`  |
| 1208   | No file  | `4ebb466e4bb4`  |
| 1203   | No file  | `4ebb466e4bb4`  |
| 1197   | No file  | `4ebb466e4bb4`  |
| 1194   | No file  | `4ebb466e4bb4`  |
| 1192   | No file  | `4ebb466e4bb4`  |
| 1187   | No file  | `4ebb466e4bb4`  |
| 1183   | No file  | `4ebb466e4bb4`  |
| 1177   | No file  | `4ebb466e4bb4`  |
| 1173   | No file  | `4ebb466e4bb4`  |
| 1167   | No file  | `4ebb466e4bb4`  |
| 1164   | No file  | `4ebb466e4bb4`  |
| 1156   | No file  | `4ebb466e4bb4`  |
| 1149   | No file  | `4ebb466e4bb4`  |
| 1144   | No file  | `4ebb466e4bb4`  |
| 1137   | No file  | `4ebb466e4bb4`  |
| 1132   | No file  | `4ebb466e4bb4`  |
| 1127   | No file  | `4ebb466e4bb4`  |
| 1122   | No file  | `4ebb466e4bb4`  |
| 1118   | No file  | `4ebb466e4bb4`  |
| 1114   | No file  | `4ebb466e4bb4`  |
| 1109   | No file  | `4ebb466e4bb4`  |
| 1102   | No file  | `4ebb466e4bb4`  |
| 1096   | No file  | `4ebb466e4bb4`  |
| 1088   | No file  | `4ebb466e4bb4`  |
| 1081   | No file  | `4ebb466e4bb4`  |
| 1076   | No file  | `4ebb466e4bb4`  |
| 1069   | No file  | `4ebb466e4bb4`  |
| 1064   | No file  | `4ebb466e4bb4`  |
| 1058   | No file  | `4ebb466e4bb4`  |
| 1051   | No file  | `4ebb466e4bb4`  |
| 1044   | No file  | `4ebb466e4bb4`  |
| 1036   | No file  | `4ebb466e4bb4`  |
| 1026   | No file  | `4ebb466e4bb4`  |
| 1016   | No file  | `4ebb466e4bb4`  |
| 1009   | No file  | `4ebb466e4bb4`  |
| 1005   | No file  | `4ebb466e4bb4`  |
| 1000   | No file  | `4ebb466e4bb4`  |
| 998    | No file  | `4ebb466e4bb4`  |
| 990    | No file  | `4ebb466e4bb4`  |
| 979    | No file  | `4ebb466e4bb4`  |
| 972    | No file  | `4ebb466e4bb4`  |
| 963    | No file  | `4ebb466e4bb4`  |
| 955    | No file  | `4ebb466e4bb4`  |
| 946    | No file  | `4ebb466e4bb4`  |
| 938    | No file  | `4ebb466e4bb4`  |
| 927    | No file  | `4ebb466e4bb4`  |
| 911    | No file  | `4ebb466e4bb4`  |
| 904    | No file  | `4ebb466e4bb4`  |
| 899    | No file  | `4ebb466e4bb4`  |
| 894    | No file  | `4ebb466e4bb4`  |
| 885    | No file  | `4ebb466e4bb4`  |
| 879    | No file  | `4ebb466e4bb4`  |
| 872    | No file  | `4ebb466e4bb4`  |
| 864    | No file  | `4ebb466e4bb4`  |
| 855    | No file  | `4ebb466e4bb4`  |
| 853    | No file  | `4ebb466e4bb4`  |
| 845    | No file  | `4ebb466e4bb4`  |
| 837    | No file  | `4ebb466e4bb4`  |
| 829    | No file  | `4ebb466e4bb4`  |
| 822    | No file  | `4ebb466e4bb4`  |
| 814    | No file  | `4ebb466e4bb4`  |
| 805    | No file  | `4ebb466e4bb4`  |
| 794    | No file  | `4ebb466e4bb4`  |
| 787    | No file  | `4ebb466e4bb4`  |
| 780    | No file  | `4ebb466e4bb4`  |
| 771    | No file  | `4ebb466e4bb4`  |
| 760    | No file  | `4ebb466e4bb4`  |
| 748    | No file  | `4ebb466e4bb4`  |
| 741    | No file  | `4ebb466e4bb4`  |
| 736    | No file  | `4ebb466e4bb4`  |
| 731    | No file  | `4ebb466e4bb4`  |
| 723    | No file  | `4ebb466e4bb4`  |
| 711    | No file  | `4ebb466e4bb4`  |
| 707    | No file  | `4ebb466e4bb4`  |
| 697    | No file  | `4ebb466e4bb4`  |
| 689    | No file  | `4ebb466e4bb4`  |
| 683    | No file  | `4ebb466e4bb4`  |
| 678    | No file  | `4ebb466e4bb4`  |
| 670    | No file  | `4ebb466e4bb4`  |
| 661    | No file  | `4ebb466e4bb4`  |
| 656    | No file  | `4ebb466e4bb4`  |
| 652    | No file  | `4ebb466e4bb4`  |
| 643    | No file  | `4ebb466e4bb4`  |
| 637    | No file  | `4ebb466e4bb4`  |
| 630    | No file  | `4ebb466e4bb4`  |
| 627    | No file  | `4ebb466e4bb4`  |
| 621    | No file  | `4ebb466e4bb4`  |
| 617    | No file  | `4ebb466e4bb4`  |
| 615    | No file  | `4ebb466e4bb4`  |
| 606    | No file  | `4ebb466e4bb4`  |
| 599    | No file  | `4ebb466e4bb4`  |
| 592    | No file  | `4ebb466e4bb4`  |
| 586    | No file  | `4ebb466e4bb4`  |
| 577    | No file  | `4ebb466e4bb4`  |
| 569    | No file  | `4ebb466e4bb4`  |
| 561    | No file  | `4ebb466e4bb4`  |
| 554    | No file  | `4ebb466e4bb4`  |
| 542    | No file  | `4ebb466e4bb4`  |
| 532    | No file  | `4ebb466e4bb4`  |
| 531    | No file  | `4ebb466e4bb4`  |
| 526    | No file  | `4ebb466e4bb4`  |
| 521    | No file  | `4ebb466e4bb4`  |
| 517    | No file  | `4ebb466e4bb4`  |
| 510    | No file  | `4ebb466e4bb4`  |
| 508    | No file  | `4ebb466e4bb4`  |
| 504    | No file  | `4ebb466e4bb4`  |
| 497    | No file  | `4ebb466e4bb4`  |
| 491    | No file  | `4ebb466e4bb4`  |
| 485    | No file  | `4ebb466e4bb4`  |
| 478    | No file  | `4ebb466e4bb4`  |
| 472    | No file  | `4ebb466e4bb4`  |
| 466    | No file  | `4ebb466e4bb4`  |
| 457    | No file  | `4ebb466e4bb4`  |
| 452    | No file  | `4ebb466e4bb4`  |
| 449    | No file  | `4ebb466e4bb4`  |
| 435    | No file  | `4ebb466e4bb4`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                         |
| ---------------------------- | -------- | ---------------------------------------------------------------------------- |
| `tooltiptableoffset.dbss`    | Optional | `(tooltip_type, key_hash) -> offset` of every row; the parser walks the main file without it |
| `languagedata_en.loc`        | Optional | The line in the user's language: LOC type 46, `(key_hash, 0, tooltip_type, 0)` |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset             | Type                    | Field        | Notes                                                       |
| ------------------ | ----------------------- | ------------ | ----------------------------------------------------------- |
| `+0x00`            | char[4]                 | magic        | ASCII `PABR`                                                |
| `+0x04`            | Section[..table_start]  | sections     | No count: section `n` holds the rows of `tooltip_type` `n`; 3 sections on clients 1784 and 3483 |
| `sections+0x00`    | String Table            | string_table | See String Table                                            |
| `EOF-0x08`         | u32                     | table_start  | Offset of the string table, where `sections` ends           |
| `EOF-0x04`         | u32                     | zero         | Always `0`                                                  |

### Section (variable: 4 bytes + rows)

| Offset  | Type           | Field     | Notes                                                    |
| ------- | -------------- | --------- | -------------------------------------------------------- |
| `+0x00` | u32            | row_count | Rows of this tooltip type; 3,252, 564 and 799 on client 3483 |
| `+0x04` | Row[row_count] | rows      | See Row; the rows follow each other with no gap          |

### Row (21 bytes)

| Offset  | Type | Field        | Notes                                                                   |
| ------- | ---- | ------------ | ----------------------------------------------------------------------- |
| `+0x00` | u32  | key_hash     | `key_hash()` of the string key (`_common/string_hash.py`), `DAM_ATT` is `3080225168`; unique within a section, 35 keys sit in two sections (clients 1784 and 3483) |
| `+0x04` | u32  | format_ref   | Index of the Korean text in `string_table.strings`; rows that share a text share an index, and every string is used (clients 1784 and 3483) |
| `+0x08` | u32  | param_count  | Equals the highest `{pN}` placeholder of the text plus one, `0` without placeholders, on every row of clients 1784 and 3483 |
| `+0x0C` | u8   | tooltip_type | The section's number; see Tooltip Types                                 |
| `+0x0D` | u32  | text_no      | Row of the line in the client's split translation file `Head_LanguageData_*.dbss` (LOC type 46), `0` = no row. Always `0` |
| `+0x11` | u32  | icon_flags   | One bit per effect icon; see Icon Flags. Set on 757 of the 3,252 type `0` rows, `0` on every type `1` and `2` row (client 3483) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                       |
| ------- | ------------------ | ------------ | ----------------------------------------------------------- |
| `+0x00` | u32                | string_count | 4,362 on client 3483 in `tooltiptable.dbss`; `0` in `tooltiptableoffset.dbss` |
| `+0x04` | pstr[string_count] | strings      | UTF-16 (`is_wide` `1`) on every string of client 3483       |

### `tooltiptableoffset.dbss`

Same frame as the main file: one section per tooltip type, in the same
order, then an empty string table and the 8-byte trailer.

| Offset             | Type                          | Field        | Notes                                                   |
| ------------------ | ----------------------------- | ------------ | ------------------------------------------------------- |
| `+0x00`            | char[4]                       | magic        | ASCII `PABR`                                            |
| `+0x04`            | Index Section[..table_start]  | sections     | Section `n` indexes the rows of section `n` of the main file |
| `sections+0x00`    | String Table                  | string_table | `string_count` is `0`                                   |
| `EOF-0x08`         | u32                           | table_start  | Offset of the string table, where `sections` ends       |
| `EOF-0x04`         | u32                           | zero         | Always `0`                                              |

### Index Section (variable: 4 bytes + index rows)

| Offset  | Type                  | Field     | Notes                                              |
| ------- | --------------------- | --------- | -------------------------------------------------- |
| `+0x00` | u32                   | row_count | Equals the `row_count` of the main file's section  |
| `+0x04` | Index Row[row_count]  | rows      | See Index Row                                      |

### Index Row (12 bytes)

| Offset  | Type | Field       | Notes                                                                 |
| ------- | ---- | ----------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | key_hash    | Equals the `key_hash` of the row it points at                         |
| `+0x04` | i64  | data_offset | Absolute offset of the row in `tooltiptable.dbss`, at its `key_hash`  |

The index rows of a section are neither in file order nor in key order;
read in offset order they point at every row of the main file's section,
21 bytes apart (clients 1784 and 3483).

## Layout 1

The row has no `icon_flags`: it ends after `text_no`. Only the Row
differs from Layout 2.

### Row (17 bytes)

| Offset  | Type | Field        | Notes                                     |
| ------- | ---- | ------------ | ----------------------------------------- |
| `+0x00` | u32  | key_hash     |                                           |
| `+0x04` | u32  | format_ref   |                                           |
| `+0x08` | u32  | param_count  |                                           |
| `+0x0C` | u8   | tooltip_type |                                           |
| `+0x0D` | u32  | text_no      |                                           |

## Tooltip Types

The type is the section number. Counts and LOC type 46 coverage on client
3483:

| Type | Rows  | With LOC text | Lines                                                              |
| ---- | ----- | ------------- | ------------------------------------------------------------------ |
| `0`  | 3,252 | 3,240         | Skill tooltip lines: damage per hit (`DAM_ATT`), effects on hit, recovery, class-specific notes |
| `1`  | 564   | 561           | Item effect headings and lines: `ITEM_EFFECT` "Item Effect", enhancement and added effects |
| `2`  | 799   | 799           | Item description lines: set effects (`ITEM_WEAR_EFFECT_COOK`), outfit notes, appearance weapons |

## Icon Flags

Bit `n` of `icon_flags` is one icon. Each bit is named after the English
LOC type 46 lines of the rows that set it (client 3483): the bit-0 rows
read "Invincible for {p0} sec", "Invincible while moving", the bit-9 rows
"Bound on Grapple", "Knockdown on Grapple" and so on.

| Bit  | Icon           | Rows (client 3483) |
| ---- | -------------- | ------------------ |
| `0`  | Invincible     | 47                 |
| `1`  | Super Armor    | 86                 |
| `2`  | Forward Guard  | 69                 |
| `3`  | Knockdown      | 45                 |
| `4`  | Floating       | 54                 |
| `5`  | Bound          | 49                 |
| `6`  | Stun           | 38                 |
| `7`  | Stiffness      | 58                 |
| `8`  | Knockback      | 38                 |
| `9`  | Grapple        | 11                 |
| `10` | Freezing       | 14                 |
| `11` | Down Smash     | 17                 |
| `12` | Air Smash      | 14                 |
| `13` | Down Attack    | 27                 |
| `14` | Air Attack     | 28                 |
| `15` | HP Recovery    | 101                |
| `16` | Resource Recovery (WP, MP or SP) | 97 |
| `17` | Counter Attack | 7                  |
| `18` | Speed Attack   | 4                  |

A row can set several bits ("Super Armor -> Invincible -> Super Armor" sets
bits `0` and `1`). On client 1784 bits `0` to `14` are the same, and bits
`15` to `18` are Counter Attack, Speed Attack, HP Recovery and Resource
Recovery: the `#Table` sheet of the version 1784 server workbook
`datasheet_tooltip_table.xlsm` lists the skill window icons `1` to `19` in
that order (`0` is no icon, `20` unassigned), and on client 1784 icon `N` is
bit `N - 1` on every row.

## Field Names

The `Tooltip_Table` sheet of the version 1784 server datasheets has the
columns `Type`, `Key`, `StringFormat`, `ParamCount`, `DoNotTranslate` and
`Icon`, 3,703 rows. Matched by `(Type, key_hash(Key))`, 3,496 of the 3,498
rows of client 1784 have a sheet row:

| Field        | Column         | Same value (client 1784) | Same value (client 3483) |
| ------------ | -------------- | ------------------------ | ------------------------ |
| key_hash     | `Key`          | 3,496 of 3,496           | 3,525 of 3,525           |
| tooltip_type | `Type`         | 3,496 of 3,496           | 3,525 of 3,525           |
| format_ref   | `StringFormat` | 3,496 of 3,496           | 2,729 of 3,525           |
| param_count  | `ParamCount`   | 3,496 of 3,496           | 3,449 of 3,525           |
| icon_flags   | `Icon`         | 3,496 of 3,496           | 3,358 of 3,525           |

`key_hash` and `tooltip_type` match by construction of the join. The
client 3483 misses are edited texts and the icon renumbering (Icon Flags).
`Icon` holds a comma-separated list of icon numbers (`1, 2`), which the
file stores as bits; its cell comment calls it the icon number shown in
the skill description window. `DoNotTranslate` (`1` on 17 rows: "do not translate"
in the sheet's cell comment) is not compiled.

The sheet has no column for `text_no` either. The split of the five bytes after
`param_count` into a u8 and a u32, and the 8 bytes of `data_offset`, are checked in
the game code of client 1784. Earlier versions of this doc read a u32
`tooltip_type` and a u8 `unknown_10`, and called the upper half of `data_offset`
`unknown_08`.

## Notes

- The string key itself is not stored, only its hash. The sheet's cell
  comment calls `Key` the string key and `StringFormat` the format string,
  with parameters `{p0}` to `{p9}`.
- 12 type `0` rows and 3 type `1` rows have no LOC type 46 text on client
  3483.
- The client Lua of client 3483 names no getter of this table.

## Open Questions

### Which Tables Use the Keys

No table field documented so far holds a tooltip key hash. Which skill or
item data names the lines, and how the client fills the `{pN}`
placeholders, is open.
