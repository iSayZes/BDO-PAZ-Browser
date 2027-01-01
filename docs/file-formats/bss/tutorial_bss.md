# `tutorial.bss` Format

## Purpose

The steps of the Black Spirit guide tutorials that `Panel_Widget_Tutorial_GuideUI`
plays: on client 3482 four pet tutorials (first meeting, summon and seal,
feeding, groups) with 21 steps. A step is keyed by tutorial type and index;
it has a start condition, the condition script that completes it, the
`tutorial_startevent.bss` events it starts (black and white highlight
boxes), the Black Spirit title and text, an optional artwork image, and
where the text box sits. When a step completes, the Lua asks for the step
with the next index of the same type and ends the tutorial when there is
none.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File           | Bytes | Records | Row bytes               |
| ------ | -------------- | -------------- | ----- | ------- | ----------------------- |
| 4      | 1725 and later | `tutorial.bss` | 7,919 | 21 Row  | 69 to 73, 72 on average |
| 3      | 1717           | `tutorial.bss` | 5,987 | 18 Row  | 68 to 72, 71 on average |
| 2      | 1710           | `tutorial.bss` | 4,088 | 13 Row  | 97                      |
| 1      | 1704           | `tutorial.bss` | 758   | 4 Row   | 64 to 68, 67 on average |

| Layout | File           | Known            | Unknown     |
| ------ | -------------- | ---------------- | ----------- |
| 4      | `tutorial.bss` | 7,919 B (100.0%) | 0 B (0.0%)  |
| 3      | `tutorial.bss` | 5,987 B (100.0%) | 0 B (0.0%)  |
| 2      | `tutorial.bss` | 4,010 B (98.1%)  | 78 B (1.9%) |
| 1      | `tutorial.bss` | 694 B (91.6%)    | 64 B (8.4%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `a23516681949`  |
| 3561   | Layout 4 | `a23516681949`  |
| 3537   | Layout 4 | `a23516681949`  |
| 3483   | Layout 4 | `a23516681949`  |
| 3482   | Layout 4 | `a23516681949`  |
| 3474   | Layout 4 | `a23516681949`  |
| 3473   | Layout 4 | `a23516681949`  |
| 3464   | Layout 4 | `a23516681949`  |
| 3458   | Layout 4 | `a23516681949`  |
| 3454   | Layout 4 | `a23516681949`  |
| 3444   | Layout 4 | `a23516681949`  |
| 3435   | Layout 4 | `a23516681949`  |
| 3426   | Layout 4 | `a23516681949`  |
| 3418   | Layout 4 | `a23516681949`  |
| 3412   | Layout 4 | `a23516681949`  |
| 3402   | Layout 4 | `a23516681949`  |
| 3396   | Layout 4 | `a23516681949`  |
| 3387   | Layout 4 | `a23516681949`  |
| 3381   | Layout 4 | `a23516681949`  |
| 3373   | Layout 4 | `a23516681949`  |
| 3364   | Layout 4 | `a23516681949`  |
| 3356   | Layout 4 | `a23516681949`  |
| 3349   | Layout 4 | `a23516681949`  |
| 3342   | Layout 4 | `a23516681949`  |
| 3335   | Layout 4 | `a23516681949`  |
| 3326   | Layout 4 | `a23516681949`  |
| 3321   | Layout 4 | `a23516681949`  |
| 3314   | Layout 4 | `a23516681949`  |
| 3303   | Layout 4 | `a23516681949`  |
| 3302   | Layout 4 | `a23516681949`  |
| 3293   | Layout 4 | `a23516681949`  |
| 3283   | Layout 4 | `a23516681949`  |
| 3275   | Layout 4 | `a23516681949`  |
| 3267   | Layout 4 | `a23516681949`  |
| 3258   | Layout 4 | `a23516681949`  |
| 3251   | Layout 4 | `a23516681949`  |
| 3242   | Layout 4 | `a23516681949`  |
| 3235   | Layout 4 | `a23516681949`  |
| 3229   | Layout 4 | `a23516681949`  |
| 3212   | Layout 4 | `a23516681949`  |
| 3203   | Layout 4 | `a23516681949`  |
| 3193   | Layout 4 | `a23516681949`  |
| 3186   | Layout 4 | `a23516681949`  |
| 3177   | Layout 4 | `a23516681949`  |
| 3169   | Layout 4 | `a23516681949`  |
| 3158   | Layout 4 | `a23516681949`  |
| 3151   | Layout 4 | `a23516681949`  |
| 3144   | Layout 4 | `a23516681949`  |
| 3133   | Layout 4 | `a23516681949`  |
| 3125   | Layout 4 | `a23516681949`  |
| 3118   | Layout 4 | `a23516681949`  |
| 3111   | Layout 4 | `a23516681949`  |
| 3103   | Layout 4 | `a23516681949`  |
| 3095   | Layout 4 | `a23516681949`  |
| 3086   | Layout 4 | `a23516681949`  |
| 3072   | Layout 4 | `a23516681949`  |
| 3062   | Layout 4 | `a23516681949`  |
| 3052   | Layout 4 | `a23516681949`  |
| 3045   | Layout 4 | `a23516681949`  |
| 3037   | Layout 4 | `a23516681949`  |
| 3030   | Layout 4 | `a23516681949`  |
| 3021   | Layout 4 | `a23516681949`  |
| 3012   | Layout 4 | `a23516681949`  |
| 3002   | Layout 4 | `a23516681949`  |
| 2995   | Layout 4 | `a23516681949`  |
| 2987   | Layout 4 | `a23516681949`  |
| 2978   | Layout 4 | `a23516681949`  |
| 2970   | Layout 4 | `a23516681949`  |
| 2959   | Layout 4 | `a23516681949`  |
| 2951   | Layout 4 | `a23516681949`  |
| 2942   | Layout 4 | `a23516681949`  |
| 2935   | Layout 4 | `a23516681949`  |
| 2932   | Layout 4 | `a23516681949`  |
| 2923   | Layout 4 | `a23516681949`  |
| 2919   | Layout 4 | `a23516681949`  |
| 2907   | Layout 4 | `a23516681949`  |
| 2900   | Layout 4 | `a23516681949`  |
| 2891   | Layout 4 | `a23516681949`  |
| 2882   | Layout 4 | `a23516681949`  |
| 2872   | Layout 4 | `a23516681949`  |
| 2863   | Layout 4 | `a23516681949`  |
| 2855   | Layout 4 | `a23516681949`  |
| 2849   | Layout 4 | `a23516681949`  |
| 2844   | Layout 4 | `a23516681949`  |
| 2834   | Layout 4 | `a23516681949`  |
| 2825   | Layout 4 | `a23516681949`  |
| 2819   | Layout 4 | `a23516681949`  |
| 2811   | Layout 4 | `a23516681949`  |
| 2803   | Layout 4 | `a23516681949`  |
| 2794   | Layout 4 | `a23516681949`  |
| 2783   | Layout 4 | `a23516681949`  |
| 2774   | Layout 4 | `a23516681949`  |
| 2765   | Layout 4 | `a23516681949`  |
| 2756   | Layout 4 | `a23516681949`  |
| 2750   | Layout 4 | `a23516681949`  |
| 2743   | Layout 4 | `a23516681949`  |
| 2736   | Layout 4 | `a23516681949`  |
| 2726   | Layout 4 | `a23516681949`  |
| 2717   | Layout 4 | `a23516681949`  |
| 2709   | Layout 4 | `a23516681949`  |
| 2703   | Layout 4 | `a23516681949`  |
| 2695   | Layout 4 | `a23516681949`  |
| 2684   | Layout 4 | `a23516681949`  |
| 2672   | Layout 4 | `a23516681949`  |
| 2665   | Layout 4 | `a23516681949`  |
| 2657   | Layout 4 | `a23516681949`  |
| 2649   | Layout 4 | `a23516681949`  |
| 2644   | Layout 4 | `a23516681949`  |
| 2637   | Layout 4 | `a23516681949`  |
| 2629   | Layout 4 | `a23516681949`  |
| 2619   | Layout 4 | `a23516681949`  |
| 2612   | Layout 4 | `a23516681949`  |
| 2606   | Layout 4 | `a23516681949`  |
| 2602   | Layout 4 | `a23516681949`  |
| 2601   | Layout 4 | `a23516681949`  |
| 2592   | Layout 4 | `a23516681949`  |
| 2583   | Layout 4 | `a23516681949`  |
| 2575   | Layout 4 | `a23516681949`  |
| 2567   | Layout 4 | `a23516681949`  |
| 2560   | Layout 4 | `a23516681949`  |
| 2553   | Layout 4 | `a23516681949`  |
| 2545   | Layout 4 | `a23516681949`  |
| 2538   | Layout 4 | `a23516681949`  |
| 2529   | Layout 4 | `a23516681949`  |
| 2519   | Layout 4 | `a23516681949`  |
| 2513   | Layout 4 | `a23516681949`  |
| 2510   | Layout 4 | `a23516681949`  |
| 2507   | Layout 4 | `a23516681949`  |
| 2503   | Layout 4 | `a23516681949`  |
| 2498   | Layout 4 | `a23516681949`  |
| 2492   | Layout 4 | `a23516681949`  |
| 2487   | Layout 4 | `a23516681949`  |
| 2480   | Layout 4 | `a23516681949`  |
| 2474   | Layout 4 | `a23516681949`  |
| 2468   | Layout 4 | `a23516681949`  |
| 2460   | Layout 4 | `a23516681949`  |
| 2453   | Layout 4 | `a23516681949`  |
| 2444   | Layout 4 | `a23516681949`  |
| 2438   | Layout 4 | `a23516681949`  |
| 2434   | Layout 4 | `a23516681949`  |
| 2429   | Layout 4 | `a23516681949`  |
| 2421   | Layout 4 | `a23516681949`  |
| 2414   | Layout 4 | `a23516681949`  |
| 2407   | Layout 4 | `a23516681949`  |
| 2401   | Layout 4 | `a23516681949`  |
| 2397   | Layout 4 | `a23516681949`  |
| 2393   | Layout 4 | `a23516681949`  |
| 2384   | Layout 4 | `a23516681949`  |
| 2378   | Layout 4 | `a23516681949`  |
| 2372   | Layout 4 | `a23516681949`  |
| 2358   | Layout 4 | `a23516681949`  |
| 2352   | Layout 4 | `a23516681949`  |
| 2347   | Layout 4 | `a23516681949`  |
| 2343   | Layout 4 | `a23516681949`  |
| 2335   | Layout 4 | `a23516681949`  |
| 2327   | Layout 4 | `a23516681949`  |
| 2324   | Layout 4 | `a23516681949`  |
| 2319   | Layout 4 | `a23516681949`  |
| 2313   | Layout 4 | `a23516681949`  |
| 2308   | Layout 4 | `a23516681949`  |
| 2302   | Layout 4 | `a23516681949`  |
| 2295   | Layout 4 | `a23516681949`  |
| 2290   | Layout 4 | `a23516681949`  |
| 2284   | Layout 4 | `a23516681949`  |
| 2276   | Layout 4 | `a23516681949`  |
| 2269   | Layout 4 | `a23516681949`  |
| 2259   | Layout 4 | `a23516681949`  |
| 2250   | Layout 4 | `a23516681949`  |
| 2243   | Layout 4 | `a23516681949`  |
| 2235   | Layout 4 | `a23516681949`  |
| 2229   | Layout 4 | `a23516681949`  |
| 2224   | Layout 4 | `a23516681949`  |
| 2218   | Layout 4 | `a23516681949`  |
| 2215   | Layout 4 | `a23516681949`  |
| 2207   | Layout 4 | `a23516681949`  |
| 2203   | Layout 4 | `a23516681949`  |
| 2196   | Layout 4 | `a23516681949`  |
| 2192   | Layout 4 | `a23516681949`  |
| 2189   | Layout 4 | `a23516681949`  |
| 2183   | Layout 4 | `a23516681949`  |
| 2179   | Layout 4 | `a23516681949`  |
| 2171   | Layout 4 | `a23516681949`  |
| 2163   | Layout 4 | `a23516681949`  |
| 2156   | Layout 4 | `a23516681949`  |
| 2151   | Layout 4 | `a23516681949`  |
| 2147   | Layout 4 | `a23516681949`  |
| 2142   | Layout 4 | `a23516681949`  |
| 2138   | Layout 4 | `a23516681949`  |
| 2134   | Layout 4 | `a23516681949`  |
| 2130   | Layout 4 | `a23516681949`  |
| 2122   | Layout 4 | `a23516681949`  |
| 2107   | Layout 4 | `a23516681949`  |
| 2098   | Layout 4 | `a23516681949`  |
| 2089   | Layout 4 | `a23516681949`  |
| 2081   | Layout 4 | `a23516681949`  |
| 2073   | Layout 4 | `a23516681949`  |
| 2067   | Layout 4 | `a23516681949`  |
| 2063   | Layout 4 | `a23516681949`  |
| 2059   | Layout 4 | `a23516681949`  |
| 2052   | Layout 4 | `a23516681949`  |
| 2044   | Layout 4 | `a23516681949`  |
| 2039   | Layout 4 | `a23516681949`  |
| 2032   | Layout 4 | `a23516681949`  |
| 2025   | Layout 4 | `a23516681949`  |
| 2011   | Layout 4 | `a23516681949`  |
| 2005   | Layout 4 | `a23516681949`  |
| 2000   | Layout 4 | `a23516681949`  |
| 1996   | Layout 4 | `a23516681949`  |
| 1991   | Layout 4 | `a23516681949`  |
| 1985   | Layout 4 | `a23516681949`  |
| 1980   | Layout 4 | `a23516681949`  |
| 1969   | Layout 4 | `a23516681949`  |
| 1964   | Layout 4 | `a23516681949`  |
| 1958   | Layout 4 | `a23516681949`  |
| 1950   | Layout 4 | `a23516681949`  |
| 1945   | Layout 4 | `a23516681949`  |
| 1937   | Layout 4 | `a23516681949`  |
| 1933   | Layout 4 | `a23516681949`  |
| 1927   | Layout 4 | `a23516681949`  |
| 1921   | Layout 4 | `a23516681949`  |
| 1914   | Layout 4 | `a23516681949`  |
| 1908   | Layout 4 | `a23516681949`  |
| 1897   | Layout 4 | `a23516681949`  |
| 1892   | Layout 4 | `a23516681949`  |
| 1886   | Layout 4 | `a23516681949`  |
| 1881   | Layout 4 | `a23516681949`  |
| 1871   | Layout 4 | `a23516681949`  |
| 1866   | Layout 4 | `a23516681949`  |
| 1862   | Layout 4 | `a23516681949`  |
| 1854   | Layout 4 | `a23516681949`  |
| 1846   | Layout 4 | `a23516681949`  |
| 1838   | Layout 4 | `a23516681949`  |
| 1832   | Layout 4 | `a23516681949`  |
| 1826   | Layout 4 | `a23516681949`  |
| 1822   | Layout 4 | `a23516681949`  |
| 1818   | Layout 4 | `a23516681949`  |
| 1804   | Layout 4 | `a23516681949`  |
| 1794   | Layout 4 | `a23516681949`  |
| 1790   | Layout 4 | `a23516681949`  |
| 1784   | Layout 4 | `a23516681949`  |
| 1774   | Layout 4 | `a23516681949`  |
| 1771   | Layout 4 | `a23516681949`  |
| 1762   | Layout 4 | `a23516681949`  |
| 1759   | Layout 4 | `a23516681949`  |
| 1754   | Layout 4 | `a23516681949`  |
| 1749   | Layout 4 | `a23516681949`  |
| 1743   | Layout 4 | `a23516681949`  |
| 1737   | Layout 4 | `a23516681949`  |
| 1731   | Layout 4 | `a23516681949`  |
| 1725   | Layout 4 | `a23516681949`  |
| 1717   | Layout 3 | `a23516681949`  |
| 1710   | Layout 2 | `a23516681949`  |
| 1704   | Layout 1 | `a23516681949`  |
| 1698   | No file  | `a23516681949`  |
| 1690   | No file  | `a23516681949`  |
| 1685   | No file  | `a23516681949`  |
| 1680   | No file  | `a23516681949`  |
| 1674   | No file  | `a23516681949`  |
| 1668   | No file  | `a23516681949`  |
| 1659   | No file  | `a23516681949`  |
| 1649   | No file  | `a23516681949`  |
| 1642   | No file  | `a23516681949`  |
| 1636   | No file  | `a23516681949`  |
| 1628   | No file  | `a23516681949`  |
| 1622   | No file  | `a23516681949`  |
| 1614   | No file  | `a23516681949`  |
| 1608   | No file  | `a23516681949`  |
| 1602   | No file  | `a23516681949`  |
| 1598   | No file  | `a23516681949`  |
| 1594   | No file  | `a23516681949`  |
| 1590   | No file  | `a23516681949`  |
| 1587   | No file  | `a23516681949`  |
| 1584   | No file  | `a23516681949`  |
| 1579   | No file  | `a23516681949`  |
| 1572   | No file  | `a23516681949`  |
| 1565   | No file  | `a23516681949`  |
| 1559   | No file  | `a23516681949`  |
| 1554   | No file  | `a23516681949`  |
| 1547   | No file  | `a23516681949`  |
| 1537   | No file  | `a23516681949`  |
| 1529   | No file  | `a23516681949`  |
| 1524   | No file  | `a23516681949`  |
| 1519   | No file  | `a23516681949`  |
| 1509   | No file  | `a23516681949`  |
| 1506   | No file  | `a23516681949`  |
| 1504   | No file  | `a23516681949`  |
| 1500   | No file  | `a23516681949`  |
| 1493   | No file  | `a23516681949`  |
| 1489   | No file  | `a23516681949`  |
| 1485   | No file  | `a23516681949`  |
| 1481   | No file  | `a23516681949`  |
| 1474   | No file  | `a23516681949`  |
| 1466   | No file  | `a23516681949`  |
| 1462   | No file  | `a23516681949`  |
| 1459   | No file  | `a23516681949`  |
| 1453   | No file  | `a23516681949`  |
| 1450   | No file  | `a23516681949`  |
| 1445   | No file  | `a23516681949`  |
| 1439   | No file  | `a23516681949`  |
| 1433   | No file  | `a23516681949`  |
| 1430   | No file  | `a23516681949`  |
| 1426   | No file  | `a23516681949`  |
| 1421   | No file  | `a23516681949`  |
| 1417   | No file  | `a23516681949`  |
| 1416   | No file  | `a23516681949`  |
| 1409   | No file  | `a23516681949`  |
| 1405   | No file  | `a23516681949`  |
| 1401   | No file  | `a23516681949`  |
| 1396   | No file  | `a23516681949`  |
| 1391   | No file  | `a23516681949`  |
| 1390   | No file  | `a23516681949`  |
| 1386   | No file  | `a23516681949`  |
| 1381   | No file  | `a23516681949`  |
| 1379   | No file  | `a23516681949`  |
| 1372   | No file  | `a23516681949`  |
| 1366   | No file  | `a23516681949`  |
| 1364   | No file  | `a23516681949`  |
| 1363   | No file  | `a23516681949`  |
| 1360   | No file  | `a23516681949`  |
| 1358   | No file  | `a23516681949`  |
| 1355   | No file  | `a23516681949`  |
| 1351   | No file  | `a23516681949`  |
| 1348   | No file  | `a23516681949`  |
| 1346   | No file  | `a23516681949`  |
| 1341   | No file  | `a23516681949`  |
| 1340   | No file  | `a23516681949`  |
| 1338   | No file  | `a23516681949`  |
| 1335   | No file  | `a23516681949`  |
| 1333   | No file  | `a23516681949`  |
| 1329   | No file  | `a23516681949`  |
| 1327   | No file  | `a23516681949`  |
| 1324   | No file  | `a23516681949`  |
| 1321   | No file  | `a23516681949`  |
| 1319   | No file  | `a23516681949`  |
| 1318   | No file  | `a23516681949`  |
| 1316   | No file  | `a23516681949`  |
| 1313   | No file  | `a23516681949`  |
| 1311   | No file  | `a23516681949`  |
| 1309   | No file  | `a23516681949`  |
| 1304   | No file  | `a23516681949`  |
| 1292   | No file  | `a23516681949`  |
| 1286   | No file  | `a23516681949`  |
| 1280   | No file  | `a23516681949`  |
| 1276   | No file  | `a23516681949`  |
| 1267   | No file  | `a23516681949`  |
| 1261   | No file  | `a23516681949`  |
| 1256   | No file  | `a23516681949`  |
| 1250   | No file  | `a23516681949`  |
| 1246   | No file  | `a23516681949`  |
| 1239   | No file  | `a23516681949`  |
| 1230   | No file  | `a23516681949`  |
| 1226   | No file  | `a23516681949`  |
| 1220   | No file  | `a23516681949`  |
| 1217   | No file  | `a23516681949`  |
| 1211   | No file  | `a23516681949`  |
| 1210   | No file  | `a23516681949`  |
| 1208   | No file  | `a23516681949`  |
| 1203   | No file  | `a23516681949`  |
| 1197   | No file  | `a23516681949`  |
| 1194   | No file  | `a23516681949`  |
| 1192   | No file  | `a23516681949`  |
| 1187   | No file  | `a23516681949`  |
| 1183   | No file  | `a23516681949`  |
| 1177   | No file  | `a23516681949`  |
| 1173   | No file  | `a23516681949`  |
| 1167   | No file  | `a23516681949`  |
| 1164   | No file  | `a23516681949`  |
| 1156   | No file  | `a23516681949`  |
| 1149   | No file  | `a23516681949`  |
| 1144   | No file  | `a23516681949`  |
| 1137   | No file  | `a23516681949`  |
| 1132   | No file  | `a23516681949`  |
| 1127   | No file  | `a23516681949`  |
| 1122   | No file  | `a23516681949`  |
| 1118   | No file  | `a23516681949`  |
| 1114   | No file  | `a23516681949`  |
| 1109   | No file  | `a23516681949`  |
| 1102   | No file  | `a23516681949`  |
| 1096   | No file  | `a23516681949`  |
| 1088   | No file  | `a23516681949`  |
| 1081   | No file  | `a23516681949`  |
| 1076   | No file  | `a23516681949`  |
| 1069   | No file  | `a23516681949`  |
| 1064   | No file  | `a23516681949`  |
| 1058   | No file  | `a23516681949`  |
| 1051   | No file  | `a23516681949`  |
| 1044   | No file  | `a23516681949`  |
| 1036   | No file  | `a23516681949`  |
| 1026   | No file  | `a23516681949`  |
| 1016   | No file  | `a23516681949`  |
| 1009   | No file  | `a23516681949`  |
| 1005   | No file  | `a23516681949`  |
| 1000   | No file  | `a23516681949`  |
| 998    | No file  | `a23516681949`  |
| 990    | No file  | `a23516681949`  |
| 979    | No file  | `a23516681949`  |
| 972    | No file  | `a23516681949`  |
| 963    | No file  | `a23516681949`  |
| 955    | No file  | `a23516681949`  |
| 946    | No file  | `a23516681949`  |
| 938    | No file  | `a23516681949`  |
| 927    | No file  | `a23516681949`  |
| 911    | No file  | `a23516681949`  |
| 904    | No file  | `a23516681949`  |
| 899    | No file  | `a23516681949`  |
| 894    | No file  | `a23516681949`  |
| 885    | No file  | `a23516681949`  |
| 879    | No file  | `a23516681949`  |
| 872    | No file  | `a23516681949`  |
| 864    | No file  | `a23516681949`  |
| 855    | No file  | `a23516681949`  |
| 853    | No file  | `a23516681949`  |
| 845    | No file  | `a23516681949`  |
| 837    | No file  | `a23516681949`  |
| 829    | No file  | `a23516681949`  |
| 822    | No file  | `a23516681949`  |
| 814    | No file  | `a23516681949`  |
| 805    | No file  | `a23516681949`  |
| 794    | No file  | `a23516681949`  |
| 787    | No file  | `a23516681949`  |
| 780    | No file  | `a23516681949`  |
| 771    | No file  | `a23516681949`  |
| 760    | No file  | `a23516681949`  |
| 748    | No file  | `a23516681949`  |
| 741    | No file  | `a23516681949`  |
| 736    | No file  | `a23516681949`  |
| 731    | No file  | `a23516681949`  |
| 723    | No file  | `a23516681949`  |
| 711    | No file  | `a23516681949`  |
| 707    | No file  | `a23516681949`  |
| 697    | No file  | `a23516681949`  |
| 689    | No file  | `a23516681949`  |
| 683    | No file  | `a23516681949`  |
| 678    | No file  | `a23516681949`  |
| 670    | No file  | `a23516681949`  |
| 661    | No file  | `a23516681949`  |
| 656    | No file  | `a23516681949`  |
| 652    | No file  | `a23516681949`  |
| 643    | No file  | `a23516681949`  |
| 637    | No file  | `a23516681949`  |
| 630    | No file  | `a23516681949`  |
| 627    | No file  | `a23516681949`  |
| 621    | No file  | `a23516681949`  |
| 617    | No file  | `a23516681949`  |
| 615    | No file  | `a23516681949`  |
| 606    | No file  | `a23516681949`  |
| 599    | No file  | `a23516681949`  |
| 592    | No file  | `a23516681949`  |
| 586    | No file  | `a23516681949`  |
| 577    | No file  | `a23516681949`  |
| 569    | No file  | `a23516681949`  |
| 561    | No file  | `a23516681949`  |
| 554    | No file  | `a23516681949`  |
| 542    | No file  | `a23516681949`  |
| 532    | No file  | `a23516681949`  |
| 531    | No file  | `a23516681949`  |
| 526    | No file  | `a23516681949`  |
| 521    | No file  | `a23516681949`  |
| 517    | No file  | `a23516681949`  |
| 510    | No file  | `a23516681949`  |
| 508    | No file  | `a23516681949`  |
| 504    | No file  | `a23516681949`  |
| 497    | No file  | `a23516681949`  |
| 491    | No file  | `a23516681949`  |
| 485    | No file  | `a23516681949`  |
| 478    | No file  | `a23516681949`  |
| 472    | No file  | `a23516681949`  |
| 466    | No file  | `a23516681949`  |
| 457    | No file  | `a23516681949`  |
| 452    | No file  | `a23516681949`  |
| 449    | No file  | `a23516681949`  |
| 435    | No file  | `a23516681949`  |

<!-- versions:end -->

## Companion Files

None. The handler reads this file alone. Each of a step's
`start_event_keys` links to its
[`tutorial_startevent.bss`](tutorial_startevent_bss.md) row, and that
view links each start event back to the steps that list it. The steps of
clients 1704 and 1710 list none, so their Start Events cells are empty.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of steps                               |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 69 bytes + lists)

Every `*_ref` field is an index into `strings`.

| Offset                  | Type                      | Field                        | Notes |
| ----------------------- | ------------------------- | ---------------------------- | ----- |
| `+0x00`                 | u16                       | tutorial_index               | Step number within its tutorial, from `0`; `TutorialKey:getIndex()` |
| `+0x02`                 | u16                       | tutorial_type                | Tutorial the step belongs to; `TutorialKey:getType()`, `1` to `4` on client 3482 |
| `+0x04`                 | u32                       | start_condition_ref          | Condition script that must hold before the step starts (`getItemCount(331059,0)>0;`); empty on 19 of 21 steps |
| `+0x08`                 | u32                       | complete_condition_ref       | Event that completes the step: `anyinput()`, `useitem(331059)`, `setshowpanel(Panel_Window_PetList_All, 1)` or `uiinputevent(<panel>, <control>, Mouse_LUp)` |
| `+0x0C`                 | u64                       | start_event_count            | `getStartEventCount()`; `0` or `1`                                  |
| `+0x14`                 | u32[start_event_count]    | start_event_keys             | `getStartEventKey(i)`: `tutorial_startevent.bss` keys, `1` to `17` |
| `start_event_keys+0x00` | u32                       | title_ref                    | `getTitle()`: Korean tutorial title, the same on every step of a type |
| `start_event_keys+0x04` | u32                       | desc_ref                     | `getDesc()`: Korean Black Spirit text with `<PAColor>` tags and `\n` escapes |
| `start_event_keys+0x08` | u32                       | image_path_ref               | `getImagePath()`: artwork shown under the text (`UI_Artwork/Tutorial_Pet_00.dds`); empty on 19 steps |
| `start_event_keys+0x0C` | u32                       | base_pos_panel_hash          | `getBasePosPanelID()`: `ascii_key_hash()` of the panel the text box is placed against (`Panel_Window_Inventory_All`, `Panel_Window_PetList_All`); `0` places it against the screen |
| `start_event_keys+0x10` | f32[2]                    | pos                          | `getPos()`: x and y used when `attr` has no flag for that axis      |
| `start_event_keys+0x18` | f32[2]                    | pan                          | `getPan()`: x and y offset from the aligned edge when `attr` has a flag for that axis |
| `start_event_keys+0x20` | u32                       | attr                         | `isAttr()` flags, see [Position Flags](#position-flags)             |
| `start_event_keys+0x24` | u8                        | use_skip                     | `isUseSkip()`: shows the skip button. `1` on every step |
| `start_event_keys+0x25` | u16                       | accept_tutorial_type         | `2` on step `1.4` and `3` on step `2.4`, the last steps of types 1 and 2. Else `0` |
| `start_event_keys+0x27` | u8                        | not_input                    | `isNotInput()` of the running tutorial, `0` on every step |
| `start_event_keys+0x28` | u64                       | allow_key_count              | `0` on every step |
| `start_event_keys+0x30` | u32[allow_key_count]      | allow_keys                   | `ascii_key_hash()` of each key name the step accepts |
| `allow_keys+0x00`       | u8                        | use_popup                    | `1` on the first steps of tutorials 1 and 4, else `0` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                  |
| ------- | ------------------ | ------------ | ------------------------------------------------------ |
| `+0x00` | u32                | string_count | Number of strings; `46` on client 3482                 |
| `+0x04` | pstr[string_count] | strings      | String `0` is empty; each text is stored once          |

## Layout 3

Layout 4 without `use_popup`.

### Row (variable: 68 bytes + lists)

| Offset                  | Type                   | Field                       | Notes |
| ----------------------- | ---------------------- | --------------------------- | ----- |
| `+0x00`                 | u16                    | tutorial_index              |       |
| `+0x02`                 | u16                    | tutorial_type               |       |
| `+0x04`                 | u32                    | start_condition_ref         |       |
| `+0x08`                 | u32                    | complete_condition_ref      |       |
| `+0x0C`                 | u64                    | start_event_count           |       |
| `+0x14`                 | u32[start_event_count] | start_event_keys            |       |
| `start_event_keys+0x00` | u32                    | title_ref                   |       |
| `start_event_keys+0x04` | u32                    | desc_ref                    |       |
| `start_event_keys+0x08` | u32                    | image_path_ref              |       |
| `start_event_keys+0x0C` | u32                    | base_pos_panel_hash         |       |
| `start_event_keys+0x10` | f32[2]                 | pos                         |       |
| `start_event_keys+0x18` | f32[2]                 | pan                         |       |
| `start_event_keys+0x20` | u32                    | attr                        |       |
| `start_event_keys+0x24` | u8                     | use_skip                    | `isUseSkip()`: shows the skip button. `1` on every step |
| `start_event_keys+0x25` | u16                    | accept_tutorial_type        |       |
| `start_event_keys+0x27` | u8                     | not_input                   | `isNotInput()` of the running tutorial, `0` on every step |
| `start_event_keys+0x28` | u64                    | allow_key_count             | `0` on every step |
| `start_event_keys+0x30` | u32[allow_key_count]   | allow_keys                  |       |

## Layout 2

Each step holds its one start event itself: a type, four parameter
strings and the black frame around the target. Client 1710 has no
`tutorial_startevent.bss` and no `start_event_keys`.

### Row (97 bytes)

| Offset  | Type   | Field                  | Notes |
| ------- | ------ | ---------------------- | ----- |
| `+0x00` | u16    | tutorial_index         |       |
| `+0x02` | u16    | tutorial_type          | `1` to `3` on client 1710 |
| `+0x04` | u32    | start_condition_ref    | Empty on all 13 steps |
| `+0x08` | u32    | complete_condition_ref |       |
| `+0x0C` | u8     | start_event_type       | `getStartEventType()`: `0` on the 6 steps whose parameters name a panel and a control (`__eTutorialStartEventType_FindControl`); `1` on the `useitem(331059)` step, whose parameters hold an item key (`_FindItemInInventory`); `2` on the 6 steps without parameters |
| `+0x0D` | u32[4] | param_value_refs       | `getParamValue(0)` to `(3)` as strings: panel name, control name and `1` for type `0` (the control to find, then the black frame on); `0` and `331059` for type `1` (item where type, item key); slot `3` is empty on every step |
| `+0x1D` | u32    | unknown_1d             | `0` on every step |
| `+0x21` | u32    | title_ref              |       |
| `+0x25` | u32    | desc_ref               |       |
| `+0x29` | u32    | image_path_ref         |       |
| `+0x2D` | u32    | base_pos_panel_hash    |       |
| `+0x31` | f32[2] | pos                    |       |
| `+0x39` | f32[2] | pan                    |       |
| `+0x41` | u32    | attr                   |       |
| `+0x45` | u8     | unknown_45             | `0` on every step |
| `+0x46` | u8     | unknown_46             | `1` on the 7 steps with start event type `0` or `1` and on step `1.4`, else `0` |
| `+0x47` | f32[2] | offset_black_bg        | `getOffsetBlackBG()`: x and y the black frame grows by around the found control; `30, 30` on the four `Panel_Window_PetList_All` steps, else `0, 0` |
| `+0x4F` | f32[2] | pos_black_bg           | `getPosBlackBG()`: `1500, 300` on step `1.1`, else `0, 0` |
| `+0x57` | f32[2] | size_black_bg          | `getSizeBlackBG()`: `500, 300` on step `1.1`, else `0, 0` |
| `+0x5F` | u16    | accept_tutorial_type   | `2` on step `1.4` and `3` on step `2.3`, the last steps of types 1 and 2 |

## Layout 1

Each step lists `tutorial_initevent.bss` keys in place of start events and
has no start condition and no image path; the row ends at `attr`.

### Row (variable: 64 bytes + init event keys)

| Offset                 | Type                  | Field                      | Notes |
| ---------------------- | --------------------- | -------------------------- | ----- |
| `+0x00`                | u16                   | tutorial_index             |       |
| `+0x02`                | u16                   | tutorial_type              | `1` on all 4 steps of client 1704 |
| `+0x04`                | u64                   | init_event_count           | `getInitEventKeyCount()`; `0` or `1` |
| `+0x0C`                | u32[init_event_count] | init_event_keys            | `getInitEventKey(i)`: `tutorial_initevent.bss` keys `1`, `2` and `4`; the `useitem(331059)` step names key `2`, whose row holds item `331059` |
| `init_event_keys+0x00` | u32                   | complete_condition_ref     |       |
| `init_event_keys+0x04` | u32                   | title_ref                  | Set on step `1.0` only, to the title client 1710 shows on every step |
| `init_event_keys+0x08` | u32                   | desc_ref                   | `getDesc(0)`: the Black Spirit text; set on step `1.0` only |
| `init_event_keys+0x0C` | u32[4]                | unknown_init_event_keys_0c | Indexes into `strings`; slot `0` holds a short text on step `1.0` (`열어봐`, "open it"), the rest are empty; see Open Questions |
| `init_event_keys+0x1C` | u32                   | base_pos_panel_hash        |       |
| `init_event_keys+0x20` | f32[2]                | pos                        |       |
| `init_event_keys+0x28` | f32[2]                | pan                        |       |
| `init_event_keys+0x30` | u32                   | attr                       |       |

## Position Flags

`attr` against the `Pos` column of the `Tutorial_Table` sheet (21 of 21
steps, client 3482):

| `attr`    | Sheet `Pos`      | Flags                     |
| --------- | ---------------- | ------------------------- |
| `0x10001` | `left, middle`   | `0x1` left, `0x10000` middle |
| `0x10010` | `center, middle` | `0x10` center, `0x10000` middle |
| `0`       | `-700, 0`        | none: `pos` holds the sheet value |

The Lua also tests `__eTutorialAttrPos_Right`, `_Top` and `_Bottom`; no
step uses them, so their bits are not known.

## Field Names

The `Tutorial_Table` sheet of the version 1784 server datasheets has 21 rows,
and the file is the same from client 1784 to client 3482. Matched on all 21
rows: `Type` and `Index` (the key), `StartCondition`, `CompleteCondition`,
`StartEventKeyList`, `Title`, `Desc`, `ImagePath`, `BasePosPanel` (hashed),
`Pos` (as `pos` or as `attr`), `Pan`, `AcceptTutorialType` and `UsePopup`.
`UseSkip` is `1` and `NotInput` `0` on all 21 rows and `AllowKey` is empty, as
in the file. I took their place from the game code of client 1784, which does
not read the sheet's `DoNotTranslate`. The Lua getters in
[`panel_widget_tutorial_guideui_1.luac`](../lua/panel_widget_tutorial_guideui_1_luac.md)
name the same fields (`getStartEventKey`, `getBasePosPanelID`, `getPan`,
`getPos`, `isAttr`, `getImagePath`, `isUseSkip`).

Layouts 1 to 3 have no sheet. Their fields take the Layout 4 name where
the same step (type and index) holds the same kind of value on the next
newer client, and the client's own copy of the script names the rest:
`getInitEventKeyCount()`, `getInitEventKey(i)` and `getDesc(0)` on client
1704, `getStartEventType()`, `getParamValue(i)`, `getOffsetBlackBG()`,
`getPosBlackBG()` and `getSizeBlackBG()` on client 1710.

## Notes

- The rows are not in key order: type 4 comes first, its steps from index
  3 down to 0.
- `complete_condition_ref` and `start_condition_ref` hold the step scripts
  as text; the `uiinputevent` panel and control names are the client's UI
  names.
- Layout 2 reads the three black frame pairs in the order the Lua uses
  them: the client 1710 script draws the frame at `pos_black_bg` with
  `size_black_bg` when both are above `0` (`1500, 300` and `500, 300` on
  the inventory step `1.1`), and around a found control grown by
  `offset_black_bg` (`30, 30` on the four pet list steps).
- On client 1704 string `0` is the first step's complete condition and
  string `1` is empty; every empty text field holds `1`.

## Open Questions

### Text Slots of Client 1704

The client 1704 script reads only `getDesc(0)`, and the index says the
step holds more than one text. `unknown_init_event_keys_0c` is four string
indexes after `desc_ref`: slot `0` is a short text (`열어봐`) on step
`1.0` and the rest are empty, so they are desc slots `1` to `4` or fields
that no client 1704 script reads.

### Skip and Focus Flags of Client 1710

The client 1710 script reads `isUseSkip()` (the skip button) and
`isUseFocus()` (the black frame's focus layer), and Layout 2 has two
unnamed bytes, `unknown_45` (`0` on every step) and `unknown_46` (`1` on
the steps with a start event and on step `1.4`). Step `1.4` has no frame,
so `unknown_46` reads as `isUseSkip()`, but the other steps cannot tell
the two apart.
