# `intimacyrelation.dbss` Format

## Purpose

The first meeting with an NPC, per NPC character key: the line the NPC says
while its knowledge cannot be gained yet (`covered_dialog_kr`), the line
and cutscene when it is discovered, the knowledge the discovery grants
(`discover_function`, a `Pushknowledge(<knowledge>,0)` script) and up to
five more lines, each with a condition string. Every text is Korean;
LOC type 23 holds the user-language text under the NPC key. Companion
`intimacyrelationoffset.dbss` lists where every record sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes   | Records                 | Row bytes                    |
| ------ | -------------- | ----------------------------- | ------- | ----------------------- | ---------------------------- |
| 4      | 3561 and later | `intimacyrelation.dbss`       | 750,865 | 2,206 Row, 2,206 Record | 138 to 1,506, 336 on average |
| 4      | 3561 and later | `intimacyrelationoffset.dbss` | 26,476  | 2,206 Offset Row        | 12                           |
| 3      | 2583 to 3537   | `intimacyrelation.dbss`       | 742,265 | 2,206 Row, 2,206 Record | 136 to 1,504, 334 on average |
| 3      | 2583 to 3537   | `intimacyrelationoffset.dbss` | 22,064  | 2,206 Offset Row        | 10                           |
| 2      | 1346 to 2575   | `intimacyrelation.dbss`       | 667,200 | 1,895 Row, 1,895 Record | 140 to 1,508, 350 on average |
| 2      | 1346 to 2575   | `intimacyrelationoffset.dbss` | 18,954  | 1,895 Offset Row        | 10                           |
| 1      | 1246 to 1341   | `intimacyrelation.dbss`       | 422,598 | 1,256 Row               | 140 to 1,582, 336 on average |
| 1      | 1246 to 1341   | `intimacyrelationoffset.dbss` | 12,564  | 1,256 Offset Row        | 10                           |

| Layout | File                          | Known             | Unknown        |
| ------ | ----------------------------- | ----------------- | -------------- |
| 4      | `intimacyrelation.dbss`       | 742,041 B (98.8%) | 8,824 B (1.2%) |
| 4      | `intimacyrelationoffset.dbss` | 26,476 B (100.0%) | 0 B (0.0%)     |
| 3      | `intimacyrelation.dbss`       | 733,441 B (98.8%) | 8,824 B (1.2%) |
| 3      | `intimacyrelationoffset.dbss` | 22,064 B (100.0%) | 0 B (0.0%)     |
| 2      | `intimacyrelation.dbss`       | 659,620 B (98.9%) | 7,580 B (1.1%) |
| 2      | `intimacyrelationoffset.dbss` | 18,954 B (100.0%) | 0 B (0.0%)     |
| 1      | `intimacyrelation.dbss`       | 417,574 B (98.8%) | 5,024 B (1.2%) |
| 1      | `intimacyrelationoffset.dbss` | 12,564 B (100.0%) | 0 B (0.0%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 4 | `7c89addd2314`  |
| 3537   | Layout 3 | `7c89addd2314`  |
| 3483   | Layout 3 | `5a4fdea8ba87`  |
| 3482   | Layout 3 | `7c89addd2314`  |
| 3474   | Layout 3 | `7c89addd2314`  |
| 3473   | Layout 3 | `7c89addd2314`  |
| 3464   | Layout 3 | `7c89addd2314`  |
| 3458   | Layout 3 | `7c89addd2314`  |
| 3454   | Layout 3 | `7c89addd2314`  |
| 3444   | Layout 3 | `7c89addd2314`  |
| 3435   | Layout 3 | `7c89addd2314`  |
| 3426   | Layout 3 | `7c89addd2314`  |
| 3418   | Layout 3 | `7c89addd2314`  |
| 3412   | Layout 3 | `7c89addd2314`  |
| 3402   | Layout 3 | `7c89addd2314`  |
| 3396   | Layout 3 | `7c89addd2314`  |
| 3387   | Layout 3 | `7c89addd2314`  |
| 3381   | Layout 3 | `7c89addd2314`  |
| 3373   | Layout 3 | `7c89addd2314`  |
| 3364   | Layout 3 | `7c89addd2314`  |
| 3356   | Layout 3 | `7c89addd2314`  |
| 3349   | Layout 3 | `7c89addd2314`  |
| 3342   | Layout 3 | `7c89addd2314`  |
| 3335   | Layout 3 | `7c89addd2314`  |
| 3326   | Layout 3 | `7c89addd2314`  |
| 3321   | Layout 3 | `7c89addd2314`  |
| 3314   | Layout 3 | `7c89addd2314`  |
| 3303   | Layout 3 | `7c89addd2314`  |
| 3302   | Layout 3 | `7c89addd2314`  |
| 3293   | Layout 3 | `7c89addd2314`  |
| 3283   | Layout 3 | `7c89addd2314`  |
| 3275   | Layout 3 | `7c89addd2314`  |
| 3267   | Layout 3 | `7c89addd2314`  |
| 3258   | Layout 3 | `7c89addd2314`  |
| 3251   | Layout 3 | `7c89addd2314`  |
| 3242   | Layout 3 | `7c89addd2314`  |
| 3235   | Layout 3 | `7c89addd2314`  |
| 3229   | Layout 3 | `7c89addd2314`  |
| 3212   | Layout 3 | `7c89addd2314`  |
| 3203   | Layout 3 | `7c89addd2314`  |
| 3193   | Layout 3 | `7c89addd2314`  |
| 3186   | Layout 3 | `7c89addd2314`  |
| 3177   | Layout 3 | `7c89addd2314`  |
| 3169   | Layout 3 | `7c89addd2314`  |
| 3158   | Layout 3 | `7c89addd2314`  |
| 3151   | Layout 3 | `7c89addd2314`  |
| 3144   | Layout 3 | `7c89addd2314`  |
| 3133   | Layout 3 | `7c89addd2314`  |
| 3125   | Layout 3 | `7c89addd2314`  |
| 3118   | Layout 3 | `7c89addd2314`  |
| 3111   | Layout 3 | `7c89addd2314`  |
| 3103   | Layout 3 | `7c89addd2314`  |
| 3095   | Layout 3 | `7c89addd2314`  |
| 3086   | Layout 3 | `7c89addd2314`  |
| 3072   | Layout 3 | `7c89addd2314`  |
| 3062   | Layout 3 | `7c89addd2314`  |
| 3052   | Layout 3 | `7c89addd2314`  |
| 3045   | Layout 3 | `7c89addd2314`  |
| 3037   | Layout 3 | `7c89addd2314`  |
| 3030   | Layout 3 | `7c89addd2314`  |
| 3021   | Layout 3 | `7c89addd2314`  |
| 3012   | Layout 3 | `7c89addd2314`  |
| 3002   | Layout 3 | `7c89addd2314`  |
| 2995   | Layout 3 | `7c89addd2314`  |
| 2987   | Layout 3 | `7c89addd2314`  |
| 2978   | Layout 3 | `7c89addd2314`  |
| 2970   | Layout 3 | `7c89addd2314`  |
| 2959   | Layout 3 | `7c89addd2314`  |
| 2951   | Layout 3 | `7c89addd2314`  |
| 2942   | Layout 3 | `7c89addd2314`  |
| 2935   | Layout 3 | `7c89addd2314`  |
| 2932   | Layout 3 | `7c89addd2314`  |
| 2923   | Layout 3 | `7c89addd2314`  |
| 2919   | Layout 3 | `7c89addd2314`  |
| 2907   | Layout 3 | `7c89addd2314`  |
| 2900   | Layout 3 | `7c89addd2314`  |
| 2891   | Layout 3 | `7c89addd2314`  |
| 2882   | Layout 3 | `7c89addd2314`  |
| 2872   | Layout 3 | `7c89addd2314`  |
| 2863   | Layout 3 | `7c89addd2314`  |
| 2855   | Layout 3 | `7c89addd2314`  |
| 2849   | Layout 3 | `7c89addd2314`  |
| 2844   | Layout 3 | `7c89addd2314`  |
| 2834   | Layout 3 | `7c89addd2314`  |
| 2825   | Layout 3 | `7c89addd2314`  |
| 2819   | Layout 3 | `7c89addd2314`  |
| 2811   | Layout 3 | `7c89addd2314`  |
| 2803   | Layout 3 | `7c89addd2314`  |
| 2794   | Layout 3 | `7c89addd2314`  |
| 2783   | Layout 3 | `7c89addd2314`  |
| 2774   | Layout 3 | `7c89addd2314`  |
| 2765   | Layout 3 | `7c89addd2314`  |
| 2756   | Layout 3 | `7c89addd2314`  |
| 2750   | Layout 3 | `7c89addd2314`  |
| 2743   | Layout 3 | `7c89addd2314`  |
| 2736   | Layout 3 | `7c89addd2314`  |
| 2726   | Layout 3 | `7c89addd2314`  |
| 2717   | Layout 3 | `7c89addd2314`  |
| 2709   | Layout 3 | `7c89addd2314`  |
| 2703   | Layout 3 | `7c89addd2314`  |
| 2695   | Layout 3 | `7c89addd2314`  |
| 2684   | Layout 3 | `7c89addd2314`  |
| 2672   | Layout 3 | `7c89addd2314`  |
| 2665   | Layout 3 | `7c89addd2314`  |
| 2657   | Layout 3 | `7c89addd2314`  |
| 2649   | Layout 3 | `7c89addd2314`  |
| 2644   | Layout 3 | `7c89addd2314`  |
| 2637   | Layout 3 | `7c89addd2314`  |
| 2629   | Layout 3 | `7c89addd2314`  |
| 2619   | Layout 3 | `7c89addd2314`  |
| 2612   | Layout 3 | `7c89addd2314`  |
| 2606   | Layout 3 | `7c89addd2314`  |
| 2602   | Layout 3 | `7c89addd2314`  |
| 2601   | Layout 3 | `7c89addd2314`  |
| 2592   | Layout 3 | `7c89addd2314`  |
| 2583   | Layout 3 | `7c89addd2314`  |
| 2575   | Layout 2 | `7c89addd2314`  |
| 2567   | Layout 2 | `7c89addd2314`  |
| 2560   | Layout 2 | `7c89addd2314`  |
| 2553   | Layout 2 | `7c89addd2314`  |
| 2545   | Layout 2 | `7c89addd2314`  |
| 2538   | Layout 2 | `7c89addd2314`  |
| 2529   | Layout 2 | `7c89addd2314`  |
| 2519   | Layout 2 | `7c89addd2314`  |
| 2513   | Layout 2 | `7c89addd2314`  |
| 2510   | Layout 2 | `7c89addd2314`  |
| 2507   | Layout 2 | `7c89addd2314`  |
| 2503   | Layout 2 | `7c89addd2314`  |
| 2498   | Layout 2 | `7c89addd2314`  |
| 2492   | Layout 2 | `7c89addd2314`  |
| 2487   | Layout 2 | `7c89addd2314`  |
| 2480   | Layout 2 | `7c89addd2314`  |
| 2474   | Layout 2 | `7c89addd2314`  |
| 2468   | Layout 2 | `7c89addd2314`  |
| 2460   | Layout 2 | `7c89addd2314`  |
| 2453   | Layout 2 | `7c89addd2314`  |
| 2444   | Layout 2 | `7c89addd2314`  |
| 2438   | Layout 2 | `7c89addd2314`  |
| 2434   | Layout 2 | `7c89addd2314`  |
| 2429   | Layout 2 | `7c89addd2314`  |
| 2421   | Layout 2 | `7c89addd2314`  |
| 2414   | Layout 2 | `7c89addd2314`  |
| 2407   | Layout 2 | `7c89addd2314`  |
| 2401   | Layout 2 | `7c89addd2314`  |
| 2397   | Layout 2 | `7c89addd2314`  |
| 2393   | Layout 2 | `7c89addd2314`  |
| 2384   | Layout 2 | `7c89addd2314`  |
| 2378   | Layout 2 | `7c89addd2314`  |
| 2372   | Layout 2 | `7c89addd2314`  |
| 2358   | Layout 2 | `7c89addd2314`  |
| 2352   | Layout 2 | `7c89addd2314`  |
| 2347   | Layout 2 | `7c89addd2314`  |
| 2343   | Layout 2 | `7c89addd2314`  |
| 2335   | Layout 2 | `7c89addd2314`  |
| 2327   | Layout 2 | `7c89addd2314`  |
| 2324   | Layout 2 | `7c89addd2314`  |
| 2319   | Layout 2 | `7c89addd2314`  |
| 2313   | Layout 2 | `7c89addd2314`  |
| 2308   | Layout 2 | `7c89addd2314`  |
| 2302   | Layout 2 | `7c89addd2314`  |
| 2295   | Layout 2 | `7c89addd2314`  |
| 2290   | Layout 2 | `7c89addd2314`  |
| 2284   | Layout 2 | `7c89addd2314`  |
| 2276   | Layout 2 | `7c89addd2314`  |
| 2269   | Layout 2 | `7c89addd2314`  |
| 2259   | Layout 2 | `7c89addd2314`  |
| 2250   | Layout 2 | `7c89addd2314`  |
| 2243   | Layout 2 | `7c89addd2314`  |
| 2235   | Layout 2 | `7c89addd2314`  |
| 2229   | Layout 2 | `7c89addd2314`  |
| 2224   | Layout 2 | `7c89addd2314`  |
| 2218   | Layout 2 | `7c89addd2314`  |
| 2215   | Layout 2 | `7c89addd2314`  |
| 2207   | Layout 2 | `7c89addd2314`  |
| 2203   | Layout 2 | `7c89addd2314`  |
| 2196   | Layout 2 | `7c89addd2314`  |
| 2192   | Layout 2 | `7c89addd2314`  |
| 2189   | Layout 2 | `7c89addd2314`  |
| 2183   | Layout 2 | `7c89addd2314`  |
| 2179   | Layout 2 | `7c89addd2314`  |
| 2171   | Layout 2 | `7c89addd2314`  |
| 2163   | Layout 2 | `7c89addd2314`  |
| 2156   | Layout 2 | `7c89addd2314`  |
| 2151   | Layout 2 | `7c89addd2314`  |
| 2147   | Layout 2 | `7c89addd2314`  |
| 2142   | Layout 2 | `7c89addd2314`  |
| 2138   | Layout 2 | `7c89addd2314`  |
| 2134   | Layout 2 | `7c89addd2314`  |
| 2130   | Layout 2 | `7c89addd2314`  |
| 2122   | Layout 2 | `7c89addd2314`  |
| 2107   | Layout 2 | `7c89addd2314`  |
| 2098   | Layout 2 | `7c89addd2314`  |
| 2089   | Layout 2 | `7c89addd2314`  |
| 2081   | Layout 2 | `7c89addd2314`  |
| 2073   | Layout 2 | `7c89addd2314`  |
| 2067   | Layout 2 | `7c89addd2314`  |
| 2063   | Layout 2 | `7c89addd2314`  |
| 2059   | Layout 2 | `7c89addd2314`  |
| 2052   | Layout 2 | `7c89addd2314`  |
| 2044   | Layout 2 | `7c89addd2314`  |
| 2039   | Layout 2 | `7c89addd2314`  |
| 2032   | Layout 2 | `7c89addd2314`  |
| 2025   | Layout 2 | `7c89addd2314`  |
| 2011   | Layout 2 | `7c89addd2314`  |
| 2005   | Layout 2 | `7c89addd2314`  |
| 2000   | Layout 2 | `7c89addd2314`  |
| 1996   | Layout 2 | `7c89addd2314`  |
| 1991   | Layout 2 | `7c89addd2314`  |
| 1985   | Layout 2 | `7c89addd2314`  |
| 1980   | Layout 2 | `7c89addd2314`  |
| 1969   | Layout 2 | `7c89addd2314`  |
| 1964   | Layout 2 | `7c89addd2314`  |
| 1958   | Layout 2 | `7c89addd2314`  |
| 1950   | Layout 2 | `7c89addd2314`  |
| 1945   | Layout 2 | `7c89addd2314`  |
| 1937   | Layout 2 | `7c89addd2314`  |
| 1933   | Layout 2 | `7c89addd2314`  |
| 1927   | Layout 2 | `7c89addd2314`  |
| 1921   | Layout 2 | `7c89addd2314`  |
| 1914   | Layout 2 | `7c89addd2314`  |
| 1908   | Layout 2 | `7c89addd2314`  |
| 1897   | Layout 2 | `7c89addd2314`  |
| 1892   | Layout 2 | `7c89addd2314`  |
| 1886   | Layout 2 | `7c89addd2314`  |
| 1881   | Layout 2 | `7c89addd2314`  |
| 1871   | Layout 2 | `7c89addd2314`  |
| 1866   | Layout 2 | `7c89addd2314`  |
| 1862   | Layout 2 | `7c89addd2314`  |
| 1854   | Layout 2 | `7c89addd2314`  |
| 1846   | Layout 2 | `7c89addd2314`  |
| 1838   | Layout 2 | `7c89addd2314`  |
| 1832   | Layout 2 | `7c89addd2314`  |
| 1826   | Layout 2 | `7c89addd2314`  |
| 1822   | Layout 2 | `7c89addd2314`  |
| 1818   | Layout 2 | `7c89addd2314`  |
| 1804   | Layout 2 | `7c89addd2314`  |
| 1794   | Layout 2 | `7c89addd2314`  |
| 1790   | Layout 2 | `7c89addd2314`  |
| 1784   | Layout 2 | `7c89addd2314`  |
| 1774   | Layout 2 | `7c89addd2314`  |
| 1771   | Layout 2 | `7c89addd2314`  |
| 1762   | Layout 2 | `7c89addd2314`  |
| 1759   | Layout 2 | `7c89addd2314`  |
| 1754   | Layout 2 | `7c89addd2314`  |
| 1749   | Layout 2 | `7c89addd2314`  |
| 1743   | Layout 2 | `7c89addd2314`  |
| 1737   | Layout 2 | `7c89addd2314`  |
| 1731   | Layout 2 | `7c89addd2314`  |
| 1725   | Layout 2 | `7c89addd2314`  |
| 1717   | Layout 2 | `7c89addd2314`  |
| 1710   | Layout 2 | `7c89addd2314`  |
| 1704   | Layout 2 | `7c89addd2314`  |
| 1698   | Layout 2 | `7c89addd2314`  |
| 1690   | Layout 2 | `7c89addd2314`  |
| 1685   | Layout 2 | `7c89addd2314`  |
| 1680   | Layout 2 | `7c89addd2314`  |
| 1674   | Layout 2 | `7c89addd2314`  |
| 1668   | Layout 2 | `7c89addd2314`  |
| 1659   | Layout 2 | `7c89addd2314`  |
| 1649   | Layout 2 | `7c89addd2314`  |
| 1642   | Layout 2 | `7c89addd2314`  |
| 1636   | Layout 2 | `7c89addd2314`  |
| 1628   | Layout 2 | `7c89addd2314`  |
| 1622   | Layout 2 | `7c89addd2314`  |
| 1614   | Layout 2 | `7c89addd2314`  |
| 1608   | Layout 2 | `7c89addd2314`  |
| 1602   | Layout 2 | `7c89addd2314`  |
| 1598   | Layout 2 | `7c89addd2314`  |
| 1594   | Layout 2 | `7c89addd2314`  |
| 1590   | Layout 2 | `7c89addd2314`  |
| 1587   | Layout 2 | `7c89addd2314`  |
| 1584   | Layout 2 | `7c89addd2314`  |
| 1579   | Layout 2 | `7c89addd2314`  |
| 1572   | Layout 2 | `7c89addd2314`  |
| 1565   | Layout 2 | `7c89addd2314`  |
| 1559   | Layout 2 | `7c89addd2314`  |
| 1554   | Layout 2 | `7c89addd2314`  |
| 1547   | Layout 2 | `7c89addd2314`  |
| 1537   | Layout 2 | `7c89addd2314`  |
| 1529   | Layout 2 | `7c89addd2314`  |
| 1524   | Layout 2 | `7c89addd2314`  |
| 1519   | Layout 2 | `7c89addd2314`  |
| 1509   | Layout 2 | `7c89addd2314`  |
| 1506   | Layout 2 | `7c89addd2314`  |
| 1504   | Layout 2 | `7c89addd2314`  |
| 1500   | Layout 2 | `7c89addd2314`  |
| 1493   | Layout 2 | `7c89addd2314`  |
| 1489   | Layout 2 | `7c89addd2314`  |
| 1485   | Layout 2 | `7c89addd2314`  |
| 1481   | Layout 2 | `7c89addd2314`  |
| 1474   | Layout 2 | `7c89addd2314`  |
| 1466   | Layout 2 | `7c89addd2314`  |
| 1462   | Layout 2 | `7c89addd2314`  |
| 1459   | Layout 2 | `7c89addd2314`  |
| 1453   | Layout 2 | `7c89addd2314`  |
| 1450   | Layout 2 | `7c89addd2314`  |
| 1445   | Layout 2 | `7c89addd2314`  |
| 1439   | Layout 2 | `7c89addd2314`  |
| 1433   | Layout 2 | `7c89addd2314`  |
| 1430   | Layout 2 | `7c89addd2314`  |
| 1426   | Layout 2 | `7c89addd2314`  |
| 1421   | Layout 2 | `7c89addd2314`  |
| 1417   | Layout 2 | `7c89addd2314`  |
| 1416   | Layout 2 | `7c89addd2314`  |
| 1409   | Layout 2 | `7c89addd2314`  |
| 1405   | Layout 2 | `7c89addd2314`  |
| 1401   | Layout 2 | `7c89addd2314`  |
| 1396   | Layout 2 | `7c89addd2314`  |
| 1391   | Layout 2 | `7c89addd2314`  |
| 1390   | Layout 2 | `7c89addd2314`  |
| 1386   | Layout 2 | `7c89addd2314`  |
| 1381   | Layout 2 | `7c89addd2314`  |
| 1379   | Layout 2 | `7c89addd2314`  |
| 1372   | Layout 2 | `7c89addd2314`  |
| 1366   | Layout 2 | `7c89addd2314`  |
| 1364   | Layout 2 | `7c89addd2314`  |
| 1363   | Layout 2 | `7c89addd2314`  |
| 1360   | Layout 2 | `7c89addd2314`  |
| 1358   | Layout 2 | `7c89addd2314`  |
| 1355   | Layout 2 | `7c89addd2314`  |
| 1351   | Layout 2 | `7c89addd2314`  |
| 1348   | Layout 2 | `7c89addd2314`  |
| 1346   | Layout 2 | `7c89addd2314`  |
| 1341   | Layout 1 | `7c89addd2314`  |
| 1340   | Layout 1 | `7c89addd2314`  |
| 1338   | Layout 1 | `7c89addd2314`  |
| 1335   | Layout 1 | `7c89addd2314`  |
| 1333   | Layout 1 | `7c89addd2314`  |
| 1329   | Layout 1 | `7c89addd2314`  |
| 1327   | Layout 1 | `7c89addd2314`  |
| 1324   | Layout 1 | `7c89addd2314`  |
| 1321   | Layout 1 | `7c89addd2314`  |
| 1319   | Layout 1 | `7c89addd2314`  |
| 1318   | Layout 1 | `7c89addd2314`  |
| 1316   | Layout 1 | `7c89addd2314`  |
| 1313   | Layout 1 | `7c89addd2314`  |
| 1311   | Layout 1 | `7c89addd2314`  |
| 1309   | Layout 1 | `7c89addd2314`  |
| 1304   | Layout 1 | `7c89addd2314`  |
| 1292   | Layout 1 | `7c89addd2314`  |
| 1286   | Layout 1 | `7c89addd2314`  |
| 1280   | Layout 1 | `7c89addd2314`  |
| 1276   | Layout 1 | `7c89addd2314`  |
| 1267   | Layout 1 | `7c89addd2314`  |
| 1261   | Layout 1 | `7c89addd2314`  |
| 1256   | Layout 1 | `7c89addd2314`  |
| 1250   | Layout 1 | `7c89addd2314`  |
| 1246   | Layout 1 | `7c89addd2314`  |
| 1239   | No file  | `7c89addd2314`  |
| 1230   | No file  | `7c89addd2314`  |
| 1226   | No file  | `7c89addd2314`  |
| 1220   | No file  | `7c89addd2314`  |
| 1217   | No file  | `7c89addd2314`  |
| 1211   | No file  | `7c89addd2314`  |
| 1210   | No file  | `7c89addd2314`  |
| 1208   | No file  | `7c89addd2314`  |
| 1203   | No file  | `7c89addd2314`  |
| 1197   | No file  | `7c89addd2314`  |
| 1194   | No file  | `7c89addd2314`  |
| 1192   | No file  | `7c89addd2314`  |
| 1187   | No file  | `7c89addd2314`  |
| 1183   | No file  | `7c89addd2314`  |
| 1177   | No file  | `7c89addd2314`  |
| 1173   | No file  | `7c89addd2314`  |
| 1167   | No file  | `7c89addd2314`  |
| 1164   | No file  | `7c89addd2314`  |
| 1156   | No file  | `7c89addd2314`  |
| 1149   | No file  | `7c89addd2314`  |
| 1144   | No file  | `7c89addd2314`  |
| 1137   | No file  | `7c89addd2314`  |
| 1132   | No file  | `7c89addd2314`  |
| 1127   | No file  | `7c89addd2314`  |
| 1122   | No file  | `7c89addd2314`  |
| 1118   | No file  | `7c89addd2314`  |
| 1114   | No file  | `7c89addd2314`  |
| 1109   | No file  | `7c89addd2314`  |
| 1102   | No file  | `7c89addd2314`  |
| 1096   | No file  | `7c89addd2314`  |
| 1088   | No file  | `7c89addd2314`  |
| 1081   | No file  | `7c89addd2314`  |
| 1076   | No file  | `7c89addd2314`  |
| 1069   | No file  | `7c89addd2314`  |
| 1064   | No file  | `7c89addd2314`  |
| 1058   | No file  | `7c89addd2314`  |
| 1051   | No file  | `7c89addd2314`  |
| 1044   | No file  | `7c89addd2314`  |
| 1036   | No file  | `7c89addd2314`  |
| 1026   | No file  | `7c89addd2314`  |
| 1016   | No file  | `7c89addd2314`  |
| 1009   | No file  | `7c89addd2314`  |
| 1005   | No file  | `7c89addd2314`  |
| 1000   | No file  | `7c89addd2314`  |
| 998    | No file  | `7c89addd2314`  |
| 990    | No file  | `7c89addd2314`  |
| 979    | No file  | `7c89addd2314`  |
| 972    | No file  | `7c89addd2314`  |
| 963    | No file  | `7c89addd2314`  |
| 955    | No file  | `7c89addd2314`  |
| 946    | No file  | `7c89addd2314`  |
| 938    | No file  | `7c89addd2314`  |
| 927    | No file  | `7c89addd2314`  |
| 911    | No file  | `7c89addd2314`  |
| 904    | No file  | `7c89addd2314`  |
| 899    | No file  | `7c89addd2314`  |
| 894    | No file  | `7c89addd2314`  |
| 885    | No file  | `7c89addd2314`  |
| 879    | No file  | `7c89addd2314`  |
| 872    | No file  | `7c89addd2314`  |
| 864    | No file  | `7c89addd2314`  |
| 855    | No file  | `7c89addd2314`  |
| 853    | No file  | `7c89addd2314`  |
| 845    | No file  | `7c89addd2314`  |
| 837    | No file  | `7c89addd2314`  |
| 829    | No file  | `7c89addd2314`  |
| 822    | No file  | `7c89addd2314`  |
| 814    | No file  | `7c89addd2314`  |
| 805    | No file  | `7c89addd2314`  |
| 794    | No file  | `7c89addd2314`  |
| 787    | No file  | `7c89addd2314`  |
| 780    | No file  | `7c89addd2314`  |
| 771    | No file  | `7c89addd2314`  |
| 760    | No file  | `7c89addd2314`  |
| 748    | No file  | `7c89addd2314`  |
| 741    | No file  | `7c89addd2314`  |
| 736    | No file  | `7c89addd2314`  |
| 731    | No file  | `7c89addd2314`  |
| 723    | No file  | `7c89addd2314`  |
| 711    | No file  | `7c89addd2314`  |
| 707    | No file  | `7c89addd2314`  |
| 697    | No file  | `7c89addd2314`  |
| 689    | No file  | `7c89addd2314`  |
| 683    | No file  | `7c89addd2314`  |
| 678    | No file  | `7c89addd2314`  |
| 670    | No file  | `7c89addd2314`  |
| 661    | No file  | `7c89addd2314`  |
| 656    | No file  | `7c89addd2314`  |
| 652    | No file  | `7c89addd2314`  |
| 643    | No file  | `7c89addd2314`  |
| 637    | No file  | `7c89addd2314`  |
| 630    | No file  | `7c89addd2314`  |
| 627    | No file  | `7c89addd2314`  |
| 621    | No file  | `7c89addd2314`  |
| 617    | No file  | `7c89addd2314`  |
| 615    | No file  | `7c89addd2314`  |
| 606    | No file  | `7c89addd2314`  |
| 599    | No file  | `7c89addd2314`  |
| 592    | No file  | `7c89addd2314`  |
| 586    | No file  | `7c89addd2314`  |
| 577    | No file  | `7c89addd2314`  |
| 569    | No file  | `7c89addd2314`  |
| 561    | No file  | `7c89addd2314`  |
| 554    | No file  | `7c89addd2314`  |
| 542    | No file  | `7c89addd2314`  |
| 532    | No file  | `7c89addd2314`  |
| 531    | No file  | `7c89addd2314`  |
| 526    | No file  | `7c89addd2314`  |
| 521    | No file  | `7c89addd2314`  |
| 517    | No file  | `7c89addd2314`  |
| 510    | No file  | `7c89addd2314`  |
| 508    | No file  | `7c89addd2314`  |
| 504    | No file  | `7c89addd2314`  |
| 497    | No file  | `7c89addd2314`  |
| 491    | No file  | `7c89addd2314`  |
| 485    | No file  | `7c89addd2314`  |
| 478    | No file  | `7c89addd2314`  |
| 472    | No file  | `7c89addd2314`  |
| 466    | No file  | `7c89addd2314`  |
| 457    | No file  | `7c89addd2314`  |
| 452    | No file  | `7c89addd2314`  |
| 449    | No file  | `7c89addd2314`  |
| 435    | No file  | `7c89addd2314`  |

<!-- versions:end -->

## Companion Files

| File                              | Required | Role                                                                            |
| --------------------------------- | -------- | ------------------------------------------------------------------------------- |
| `intimacyrelationoffset.dbss`     | Optional | `npc_key -> (offset, size)` of every row; the parser walks the main file without it |
| `languagedata_en.loc`             | Optional | NPC names (type 6), knowledge names (type 34) and the record's texts (type 23)  |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `npc_key` and its copy `key_prefix`, a character key, to
u32.

### File Layout

No `PABR` magic and no string table. A record count, then the records back
to back; the file ends after the last record.

| Offset  | Type          | Field   | Notes                                     |
| ------- | ------------- | ------- | ----------------------------------------- |
| `+0x00` | u32           | count   | Number of NPCs; `2206` on client 3483     |
| `+0x04` | Record[count] | records | See Record                                |

### Record (variable: 4 bytes + row)

| Offset  | Type | Field      | Notes                               |
| ------- | ---- | ---------- | ----------------------------------- |
| `+0x00` | u32  | key_prefix | Equals `npc_key`                    |
| `+0x04` | Row  | row        | The offset row points at this field |

### Row (variable: 40 bytes + texts)

| Offset                     | Type      | Field                          | Notes |
| -------------------------- | --------- | ------------------------------ | ----- |
| `+0x00`                    | u32       | npc_key                        | NPC character key (LOC type 6); every key has a LOC type 6 name on client 3483 |
| `+0x04`                    | str16     | covered_dialog_kr              | Korean line while the knowledge cannot be gained yet; LOC type 23 `(npc_key, 0)`. Lines that send the player to another NPC first open with `{Position(x, y, z)}` |
| `covered_dialog_kr+0x00`   | str8      | discover_cutscene              | `.pas` cutscene played on discovery (`CS_Velia_01_Lilia_0001.pas`); set on 16 of 2,206 rows of client 3483 |
| `discover_cutscene+0x00`   | str16     | discover_dialog_kr             | Korean line on discovery, often opening with `{AudioVoice(<voice>)}`; LOC type 23 `(npc_key, 1)` |
| `discover_dialog_kr+0x00`  | str16     | discover_function              | Script run on discovery: `Pushknowledge(<knowledge key>,0)` with an optional `;`, spelled in three cases; empty on 28 rows of client 3483 |
| `discover_function+0x00`   | str16[5]  | discover_conditions            | Condition string of each `discover_dialogs_kr` line: `0` where the line is set, empty where it is not (client 3483); see Discover Conditions |
| `discover_conditions+0x00` | str16[5]  | discover_dialogs_kr            | Five more Korean lines; line `n` (from 1) is LOC type 23 `(npc_key, n + 1)` |
| `discover_dialogs_kr+0x00` | u32       | unknown_discover_dialogs_kr_00 | `0` on every row of clients 1250, 1784 and 3483 |

The LOC type 23 key is `(npc_key, 0, 0, slot)`: slot `0` is
`covered_dialog_kr`, `1` is `discover_dialog_kr` and `2` to `6` are the five
`discover_dialogs_kr`. On client 3483 every non-empty text has its LOC row.

### `intimacyrelationoffset.dbss`

Bare offset table into `intimacyrelation.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                      |
| ------- | ----------------- | ----- | ------------------------------------------ |
| `+0x00` | u32               | count | Equals the `intimacyrelation.dbss` count   |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                             |

### Offset Row (12 bytes)

| Offset  | Type | Field       | Notes                                                                   |
| ------- | ---- | ----------- | ----------------------------------------------------------------------- |
| `+0x00` | u32  | npc_key     | Key of the record it points at                                          |
| `+0x04` | u32  | data_offset | Absolute offset in `intimacyrelation.dbss` of the row, past the key prefix |
| `+0x08` | u32  | data_size   | Row size in bytes, without the key prefix                               |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are not in file order; read in offset order they cover the main file
from `+0x04` to its end, each record's key prefix included (clients 1784
and 3483).

## Layout 3

`key_prefix` and `npc_key` are u16.

### Record (variable: 2 bytes + row)

| Offset  | Type | Field      | Notes                               |
| ------- | ---- | ---------- | ----------------------------------- |
| `+0x00` | u16  | key_prefix | |
| `+0x02` | Row  | row | |

### Row (variable: 38 bytes + texts)

| Offset                     | Type      | Field                          | Notes |
| -------------------------- | --------- | ------------------------------ | ----- |
| `+0x00`                    | u16       | npc_key | |
| `+0x02`                    | str16     | covered_dialog_kr | |
| `covered_dialog_kr+0x00`   | str8      | discover_cutscene | |
| `discover_cutscene+0x00`   | str16     | discover_dialog_kr | |
| `discover_dialog_kr+0x00`  | str16     | discover_function | |
| `discover_function+0x00`   | str16[5]  | discover_conditions | |
| `discover_conditions+0x00` | str16[5]  | discover_dialogs_kr | |
| `discover_dialogs_kr+0x00` | u32       | unknown_discover_dialogs_kr_00 | |

### Offset Row (10 bytes)

| Offset  | Type | Field       | Notes                                                                   |
| ------- | ---- | ----------- | ----------------------------------------------------------------------- |
| `+0x00` | u16  | npc_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 2

### Row (variable: 42 bytes + texts)

A u32 `npc_importance` sits between `discover_function` and
`discover_conditions`.

| Offset                     | Type     | Field                          | Notes |
| -------------------------- | -------- | ------------------------------ | ----- |
| `+0x00`                    | u16      | npc_key                        |       |
| `+0x02`                    | str16    | covered_dialog_kr              |       |
| `covered_dialog_kr+0x00`   | str8     | discover_cutscene              |       |
| `discover_cutscene+0x00`   | str16    | discover_dialog_kr             |       |
| `discover_dialog_kr+0x00`  | str16    | discover_function              |       |
| `discover_function+0x00`   | u32      | npc_importance                 | `100000` on 1,390 of 1,446 rows of client 1784, else `200000`, `300000` or `500000` |
| `discover_function+0x04`   | str16[5] | discover_conditions            |       |
| `discover_conditions+0x00` | str16[5] | discover_dialogs_kr            |       |
| `discover_dialogs_kr+0x00` | u32      | unknown_discover_dialogs_kr_00 |       |

## Layout 1

### File Layout

The rows follow the count with no key prefix in front of each. The
`intimacyrelationoffset.dbss` rows have the Layout 3 shape, but their
`data_offset` points at the row start, so the first is `0x04` (clients 1250
to 1341). The Row is the one of Layout 2.

| Offset  | Type       | Field | Notes                                 |
| ------- | ---------- | ----- | ------------------------------------- |
| `+0x00` | u32        | count | Number of NPCs; `1255` on client 1250 |
| `+0x04` | Row[count] | rows  | See Row in Layout 2                   |

## Field Names

The 2016 `gc::IntimacyRelationStaticStatus` holds `_conditionList` (five
`gc::DlgConditionList`), `_conditionStringList` and `_discoverDialogList`
(five wide strings each), `_coveredDialog` (wide), `_discoverCutScene`
(narrow, as the `str8` here), `_discoverDialog` (wide), `_discoverExecutes`
(a `gc::DlgCommonExecute` list), `_key` (u16) and `_supportPointPercent`
(i32). The `NpcRelation` sheet of a private server's `DataSheets.bexcel` on
client 1784 has the columns `NpcKey`, `NPC_Importance`, `NpcIcon`,
`CoveredDialog`, `DiscoverDialog`, `DiscoverFunction`, `DiscoverCutScene`
and `DiscoverCondition1` to `5` with `DiscoverDialog1` to `5`, 1,643 rows.
Matched by `NpcKey`, empty cells (`<null>`) as empty strings:

| Field               | Column                          | Same value (client 1784) | Same value (client 3483) |
| ------------------- | ------------------------------- | ------------------------ | ------------------------ |
| npc_key             | `NpcKey`                        | 1,446 of 1,446           | 1,592 of 1,592           |
| covered_dialog_kr   | `CoveredDialog`                 | 1,446 of 1,446           | 1,574 of 1,592           |
| discover_cutscene   | `DiscoverCutScene`              | 1,446 of 1,446           | 1,585 of 1,592           |
| discover_dialog_kr  | `DiscoverDialog`                | 1,446 of 1,446           | 1,525 of 1,592           |
| discover_function   | `DiscoverFunction`              | 1,446 of 1,446           | 1,584 of 1,592           |
| discover_conditions | `DiscoverCondition1` to `5`     | 1,446 of 1,446 each      | 1,577 to 1,584 of 1,592  |
| discover_dialogs_kr | `DiscoverDialog1` to `5`        | 1,443 to 1,446 of 1,446  | 1,562 to 1,584 of 1,592  |
| npc_importance      | `NPC_Importance`                | 1,446 of 1,446           | (Layout 3 has no field)  |

The client 3483 misses are edited texts and scripts (`Pushknowledge(372,0);`
where the sheet has no `;`). `NpcIcon` (`Icon/Quest/Messien.dds` on every
row) is not compiled. The client Lua of client 3483 reads nothing of this
table.

The 2016 loader `gc::GameCommonParameterLoaderFromExcel::loadIntimacyRelationInformation`
stores `NPC_Importance` in `_supportPointPercent` (struct offset `0x2cc`),
and `gc::IntimacyRelationStaticStatus::set` rejects a value below `0` or
above `3000000`; its error text calls the range 0 to 300 percent. So
`npc_importance` is `_supportPointPercent`, and the last u32 is a field the
2016 struct did not have yet.

The 1784 server reads a Layout 2 row in file order
(`gc::IntimacyRelationStaticStatusManager::ReadRecord_intimacyRelation`):
the key, the four texts, the u32 `npc_importance` into its record at `+0x04`
next to the key, the five condition strings, the five lines, then it parses
`discover_function` into a command list and reads the last u32 into its
record at `+0x260`. The private server's `NpcRelation` sheet in
`datasheet_relationdatatable.xlsm` on client 1784 has no column for that
u32.

## Discover Conditions

The 2016 client handles the five condition strings as follows:

1. The loader reads `DiscoverDialog<n>` only when the cell
   `DiscoverCondition<n>` is filled, which is why `0` sits exactly where a
   line is set.
2. `gc::IntimacyRelationStaticStatusManager::linkAndCheckValid` parses each
   string with `gc::DlgConditionList::parse`: split on `<or>`, then each part
   by `gc::DlgCommonCondition::parseConditions`, which knows names such as
   `getknowledge`, `getlevel`, `getintimacy` and `checkquestcondition`.
3. The token `0` builds a `gc::CheckFalse`. Its `compare` returns true only
   when `_checkValue` is false, and the parser creates every condition with
   `_checkValue` set to true.
4. `gc::IntimacyRelationStaticStatus::checkCondition` returns the first of
   the five slots whose string is not empty and whose conditions pass, or
   `-1`.

With `0` in every set slot, no slot passes in the 2016 client. The 1784
server still has a `gc::CheckFalse` class.

## Notes

- The parser reads all three layouts. Nothing in the file names its
  layout, so it keeps the first one, in client order, whose rows end at the
  last byte. Layout 1 and 2 records add `npc_importance`. The client 1784
  files of the official test client and of a private server are the same
  bytes, so the client 1784 figures above hold for both.
- `discover_function` names a knowledge with a LOC type 34 name on 2,177
  of the 2,178 rows that set it; on 2,153 rows that name is the NPC's own
  LOC type 6 name (client 3483).
- On client 3483, LOC type 23 holds 103 texts for 53 NPC keys with no row
  here. 51 of the 53 keys have no `characterstatic.dbss` row, while every
  key with a row here has one. The 2016 loader drops a `NpcRelation` row
  whose `NpcKey` has no character and logs
  `(로컬라이징때문인지)캐릭터가 존재하지 않기에, 제외합니다.` ("the
  character does not exist, perhaps because of localization, so it is left
  out"); the texts still reach the LOC. 38 of the 53 keys are rows of the
  private server `NpcRelation` sheets on clients 1485 and 1784: Girgo Viano
  copies (`45563`, `45592`, `46040`, `47021`, `47054`, `49494` to `49517`,
  most of them PC-room or paid-service merchants by the sheet's comment
  column), the Eiorah global test server merchants (`50751` to `50757`),
  Devan `49490` and Fuba `44634`.
- The `covered_dialog_kr` lines that send the player to another NPC end
  with a note, in the English LOC of client 3483 (Zaaira, `40002`): "※ You
  must meet a certain requirement to obtain this NPC's knowledge. Visit the
  NPC marked on the world map, then return to acquire the knowledge." That
  is the line shown while the knowledge is covered.
- `discover_dialogs_kr` line 1 repeats `discover_dialog_kr` on 17 of the
  371 rows that set it (client 3483).

## Open Questions

### What the Last u32 Holds

`unknown_discover_dialogs_kr_00` is `0` on every row of clients 1250, 1784
and 3483. It is not `_supportPointPercent` (see Field Names), the 1784
server reads it into its record at `+0x260`, and the private server
`NpcRelation` sheets on clients 1485 and 1784 have no column for it.
What it holds, and what reads it, is open.

### Whether the Live Client Shows the Five Lines

In the 2016 client the condition `0` is a `gc::CheckFalse` that never
passes, so `checkCondition` picks none of the five `discover_dialogs_kr`
lines (see Discover Conditions). Whether `0` still parses that way on
client 3483, and whether anything else shows these lines, is open.

### Why Spook Has No Row

Spook `62103` and `62104` have LOC type 23 texts and `characterstatic.dbss`
rows on client 3483 but no row here, so the missing-character rule does not
explain them. Which other check leaves them out is open.
