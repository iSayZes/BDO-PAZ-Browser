# `simplesequence.bss` Format

## Purpose

Rows numbered within groups. Each row holds the key of its group (238 groups,
`1` to `424`, on client 3474), its number in the group from `1` with no gap, and
a last byte that is `0` or `1` per group. The two numbers are stored three
times. No client Lua, sheet or server text names the table, so what a group and
its rows stand for is open. The file is a u32 count and fixed rows, with no PABR magic.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------- | ----- | ------- | --------- |
| 1      | 2358 and later | `simplesequence.bss` | 6,946 | 534 Row | 13        |

| Layout | File                 | Known           | Unknown      |
| ------ | -------------------- | --------------- | ------------ |
| 1      | `simplesequence.bss` | 6,412 B (92.3%) | 534 B (7.7%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `7587d6b86285`  |
| 3561   | Layout 1             | `7587d6b86285`  |
| 3537   | Layout 1             | `7587d6b86285`  |
| 3483   | Layout 1             | `7587d6b86285`  |
| 3482   | Layout 1             | `7587d6b86285`  |
| 3474   | Layout 1             | `7587d6b86285`  |
| 3473   | Layout 1             | `7587d6b86285`  |
| 3464   | Layout 1             | `7587d6b86285`  |
| 3458   | Layout 1             | `7587d6b86285`  |
| 3454   | Layout 1             | `7587d6b86285`  |
| 3444   | Layout 1             | `7587d6b86285`  |
| 3435   | Layout 1             | `7587d6b86285`  |
| 3426   | Layout 1             | `7587d6b86285`  |
| 3418   | Layout 1             | `7587d6b86285`  |
| 3412   | Layout 1             | `7587d6b86285`  |
| 3402   | Layout 1             | `7587d6b86285`  |
| 3396   | Layout 1             | `7587d6b86285`  |
| 3387   | Layout 1             | `7587d6b86285`  |
| 3381   | Layout 1             | `7587d6b86285`  |
| 3373   | Layout 1             | `7587d6b86285`  |
| 3364   | Layout 1             | `7587d6b86285`  |
| 3356   | Layout 1             | `7587d6b86285`  |
| 3349   | Layout 1             | `7587d6b86285`  |
| 3342   | Layout 1             | `7587d6b86285`  |
| 3335   | Layout 1             | `7587d6b86285`  |
| 3326   | Layout 1             | `7587d6b86285`  |
| 3321   | Layout 1             | `7587d6b86285`  |
| 3314   | Layout 1             | `7587d6b86285`  |
| 3303   | Layout 1             | `7587d6b86285`  |
| 3302   | Layout 1             | `7587d6b86285`  |
| 3293   | Layout 1             | `7587d6b86285`  |
| 3283   | Layout 1             | `7587d6b86285`  |
| 3275   | Layout 1             | `7587d6b86285`  |
| 3267   | Layout 1             | `7587d6b86285`  |
| 3258   | Layout 1             | `7587d6b86285`  |
| 3251   | Layout 1             | `7587d6b86285`  |
| 3242   | Layout 1             | `7587d6b86285`  |
| 3235   | Layout 1             | `7587d6b86285`  |
| 3229   | Layout 1             | `7587d6b86285`  |
| 3212   | Layout 1             | `7587d6b86285`  |
| 3203   | Layout 1             | `7587d6b86285`  |
| 3193   | Layout 1             | `7587d6b86285`  |
| 3186   | Layout 1             | `7587d6b86285`  |
| 3177   | Layout 1             | `7587d6b86285`  |
| 3169   | Layout 1             | `7587d6b86285`  |
| 3158   | Layout 1             | `7587d6b86285`  |
| 3151   | Layout 1             | `7587d6b86285`  |
| 3144   | Layout 1             | `7587d6b86285`  |
| 3133   | Layout 1             | `7587d6b86285`  |
| 3125   | Layout 1             | `7587d6b86285`  |
| 3118   | Layout 1             | `7587d6b86285`  |
| 3111   | Layout 1             | `7587d6b86285`  |
| 3103   | Layout 1             | `7587d6b86285`  |
| 3095   | Layout 1             | `7587d6b86285`  |
| 3086   | Layout 1             | `7587d6b86285`  |
| 3072   | Layout 1             | `7587d6b86285`  |
| 3062   | Layout 1             | `7587d6b86285`  |
| 3052   | Layout 1             | `7587d6b86285`  |
| 3045   | Layout 1             | `7587d6b86285`  |
| 3037   | Layout 1             | `7587d6b86285`  |
| 3030   | Layout 1             | `7587d6b86285`  |
| 3021   | Layout 1             | `7587d6b86285`  |
| 3012   | Layout 1             | `7587d6b86285`  |
| 3002   | Layout 1             | `7587d6b86285`  |
| 2995   | Layout 1             | `7587d6b86285`  |
| 2987   | Layout 1             | `7587d6b86285`  |
| 2978   | Layout 1             | `7587d6b86285`  |
| 2970   | Layout 1             | `7587d6b86285`  |
| 2959   | Layout 1             | `7587d6b86285`  |
| 2951   | Layout 1             | `7587d6b86285`  |
| 2942   | Layout 1             | `7587d6b86285`  |
| 2935   | Layout 1             | `7587d6b86285`  |
| 2932   | Layout 1             | `7587d6b86285`  |
| 2923   | Layout 1             | `7587d6b86285`  |
| 2919   | Layout 1             | `7587d6b86285`  |
| 2907   | Layout 1             | `7587d6b86285`  |
| 2900   | Layout 1             | `7587d6b86285`  |
| 2891   | Layout 1             | `7587d6b86285`  |
| 2882   | Layout 1             | `7587d6b86285`  |
| 2872   | Layout 1             | `7587d6b86285`  |
| 2863   | Layout 1             | `7587d6b86285`  |
| 2855   | Layout 1             | `7587d6b86285`  |
| 2849   | Layout 1             | `7587d6b86285`  |
| 2844   | Layout 1             | `7587d6b86285`  |
| 2834   | Layout 1             | `7587d6b86285`  |
| 2825   | Layout 1             | `7587d6b86285`  |
| 2819   | Layout 1             | `7587d6b86285`  |
| 2811   | Layout 1             | `7587d6b86285`  |
| 2803   | Layout 1             | `7587d6b86285`  |
| 2794   | Layout 1             | `7587d6b86285`  |
| 2783   | Layout 1             | `7587d6b86285`  |
| 2774   | Layout 1             | `7587d6b86285`  |
| 2765   | Layout 1             | `7587d6b86285`  |
| 2756   | Layout 1             | `7587d6b86285`  |
| 2750   | Layout 1             | `7587d6b86285`  |
| 2743   | Layout 1             | `7587d6b86285`  |
| 2736   | Layout 1             | `7587d6b86285`  |
| 2726   | Layout 1             | `7587d6b86285`  |
| 2717   | Layout 1             | `7587d6b86285`  |
| 2709   | Layout 1             | `7587d6b86285`  |
| 2703   | Layout 1             | `7587d6b86285`  |
| 2695   | Layout 1             | `7587d6b86285`  |
| 2684   | Layout 1             | `7587d6b86285`  |
| 2672   | Layout 1             | `7587d6b86285`  |
| 2665   | Layout 1             | `7587d6b86285`  |
| 2657   | Layout 1             | `7587d6b86285`  |
| 2649   | Layout 1             | `7587d6b86285`  |
| 2644   | Layout 1             | `7587d6b86285`  |
| 2637   | Layout 1             | `7587d6b86285`  |
| 2629   | Layout 1             | `7587d6b86285`  |
| 2619   | Layout 1             | `7587d6b86285`  |
| 2612   | Layout 1             | `7587d6b86285`  |
| 2606   | Layout 1             | `7587d6b86285`  |
| 2602   | Layout 1             | `7587d6b86285`  |
| 2601   | Layout 1             | `7587d6b86285`  |
| 2592   | Layout 1             | `7587d6b86285`  |
| 2583   | Layout 1             | `7587d6b86285`  |
| 2575   | Layout 1             | `7587d6b86285`  |
| 2567   | Layout 1             | `7587d6b86285`  |
| 2560   | Layout 1             | `7587d6b86285`  |
| 2553   | Layout 1             | `7587d6b86285`  |
| 2545   | Layout 1             | `7587d6b86285`  |
| 2538   | Layout 1             | `7587d6b86285`  |
| 2529   | Layout 1             | `7587d6b86285`  |
| 2519   | Layout 1             | `7587d6b86285`  |
| 2513   | Layout 1             | `7587d6b86285`  |
| 2510   | Layout 1             | `7587d6b86285`  |
| 2507   | Layout 1             | `7587d6b86285`  |
| 2503   | Layout 1             | `7587d6b86285`  |
| 2498   | Layout 1             | `7587d6b86285`  |
| 2492   | Layout 1             | `7587d6b86285`  |
| 2487   | Layout 1             | `7587d6b86285`  |
| 2480   | Layout 1             | `7587d6b86285`  |
| 2474   | Layout 1             | `7587d6b86285`  |
| 2468   | Layout 1             | `7587d6b86285`  |
| 2460   | Layout 1             | `7587d6b86285`  |
| 2453   | Layout 1             | `7587d6b86285`  |
| 2444   | Layout 1             | `7587d6b86285`  |
| 2438   | Layout 1             | `7587d6b86285`  |
| 2434   | Layout 1             | `7587d6b86285`  |
| 2429   | Layout 1             | `7587d6b86285`  |
| 2421   | Layout 1             | `7587d6b86285`  |
| 2414   | Layout 1             | `7587d6b86285`  |
| 2407   | Layout 1             | `7587d6b86285`  |
| 2401   | Layout 1             | `7587d6b86285`  |
| 2397   | Layout 1             | `7587d6b86285`  |
| 2393   | Layout 1             | `7587d6b86285`  |
| 2384   | Layout 1             | `7587d6b86285`  |
| 2378   | Layout 1             | `7587d6b86285`  |
| 2372   | Layout 1             | `7587d6b86285`  |
| 2358   | Layout 1             | `7587d6b86285`  |
| 2352   | No documented layout | `7587d6b86285`  |
| 2347   | No documented layout | `7587d6b86285`  |
| 2343   | No documented layout | `7587d6b86285`  |
| 2335   | No documented layout | `7587d6b86285`  |
| 2327   | No documented layout | `7587d6b86285`  |
| 2324   | No documented layout | `7587d6b86285`  |
| 2319   | No documented layout | `7587d6b86285`  |
| 2313   | No documented layout | `7587d6b86285`  |
| 2308   | No documented layout | `7587d6b86285`  |
| 2302   | No documented layout | `7587d6b86285`  |
| 2295   | No documented layout | `7587d6b86285`  |
| 2290   | No documented layout | `7587d6b86285`  |
| 2284   | No documented layout | `7587d6b86285`  |
| 2276   | No documented layout | `7587d6b86285`  |
| 2269   | No documented layout | `7587d6b86285`  |
| 2259   | No documented layout | `7587d6b86285`  |
| 2250   | No documented layout | `7587d6b86285`  |
| 2243   | No documented layout | `7587d6b86285`  |
| 2235   | No documented layout | `7587d6b86285`  |
| 2229   | No file              | `7587d6b86285`  |
| 2224   | No file              | `7587d6b86285`  |
| 2218   | No file              | `7587d6b86285`  |
| 2215   | No file              | `7587d6b86285`  |
| 2207   | No file              | `7587d6b86285`  |
| 2203   | No file              | `7587d6b86285`  |
| 2196   | No file              | `7587d6b86285`  |
| 2192   | No file              | `7587d6b86285`  |
| 2189   | No file              | `7587d6b86285`  |
| 2183   | No file              | `7587d6b86285`  |
| 2179   | No file              | `7587d6b86285`  |
| 2171   | No file              | `7587d6b86285`  |
| 2163   | No file              | `7587d6b86285`  |
| 2156   | No file              | `7587d6b86285`  |
| 2151   | No file              | `7587d6b86285`  |
| 2147   | No file              | `7587d6b86285`  |
| 2142   | No file              | `7587d6b86285`  |
| 2138   | No file              | `7587d6b86285`  |
| 2134   | No file              | `7587d6b86285`  |
| 2130   | No file              | `7587d6b86285`  |
| 2122   | No file              | `7587d6b86285`  |
| 2107   | No file              | `7587d6b86285`  |
| 2098   | No file              | `7587d6b86285`  |
| 2089   | No file              | `7587d6b86285`  |
| 2081   | No file              | `7587d6b86285`  |
| 2073   | No file              | `7587d6b86285`  |
| 2067   | No file              | `7587d6b86285`  |
| 2063   | No file              | `7587d6b86285`  |
| 2059   | No file              | `7587d6b86285`  |
| 2052   | No file              | `7587d6b86285`  |
| 2044   | No file              | `7587d6b86285`  |
| 2039   | No file              | `7587d6b86285`  |
| 2032   | No file              | `7587d6b86285`  |
| 2025   | No file              | `7587d6b86285`  |
| 2011   | No file              | `7587d6b86285`  |
| 2005   | No file              | `7587d6b86285`  |
| 2000   | No file              | `7587d6b86285`  |
| 1996   | No file              | `7587d6b86285`  |
| 1991   | No file              | `7587d6b86285`  |
| 1985   | No file              | `7587d6b86285`  |
| 1980   | No file              | `7587d6b86285`  |
| 1969   | No file              | `7587d6b86285`  |
| 1964   | No file              | `7587d6b86285`  |
| 1958   | No file              | `7587d6b86285`  |
| 1950   | No file              | `7587d6b86285`  |
| 1945   | No file              | `7587d6b86285`  |
| 1937   | No file              | `7587d6b86285`  |
| 1933   | No file              | `7587d6b86285`  |
| 1927   | No file              | `7587d6b86285`  |
| 1921   | No file              | `7587d6b86285`  |
| 1914   | No file              | `7587d6b86285`  |
| 1908   | No file              | `7587d6b86285`  |
| 1897   | No file              | `7587d6b86285`  |
| 1892   | No file              | `7587d6b86285`  |
| 1886   | No file              | `7587d6b86285`  |
| 1881   | No file              | `7587d6b86285`  |
| 1871   | No file              | `7587d6b86285`  |
| 1866   | No file              | `7587d6b86285`  |
| 1862   | No file              | `7587d6b86285`  |
| 1854   | No file              | `7587d6b86285`  |
| 1846   | No file              | `7587d6b86285`  |
| 1838   | No file              | `7587d6b86285`  |
| 1832   | No file              | `7587d6b86285`  |
| 1826   | No file              | `7587d6b86285`  |
| 1822   | No file              | `7587d6b86285`  |
| 1818   | No file              | `7587d6b86285`  |
| 1804   | No file              | `7587d6b86285`  |
| 1794   | No file              | `7587d6b86285`  |
| 1790   | No file              | `7587d6b86285`  |
| 1784   | No file              | `7587d6b86285`  |
| 1774   | No file              | `7587d6b86285`  |
| 1771   | No file              | `7587d6b86285`  |
| 1762   | No file              | `7587d6b86285`  |
| 1759   | No file              | `7587d6b86285`  |
| 1754   | No file              | `7587d6b86285`  |
| 1749   | No file              | `7587d6b86285`  |
| 1743   | No file              | `7587d6b86285`  |
| 1737   | No file              | `7587d6b86285`  |
| 1731   | No file              | `7587d6b86285`  |
| 1725   | No file              | `7587d6b86285`  |
| 1717   | No file              | `7587d6b86285`  |
| 1710   | No file              | `7587d6b86285`  |
| 1704   | No file              | `7587d6b86285`  |
| 1698   | No file              | `7587d6b86285`  |
| 1690   | No file              | `7587d6b86285`  |
| 1685   | No file              | `7587d6b86285`  |
| 1680   | No file              | `7587d6b86285`  |
| 1674   | No file              | `7587d6b86285`  |
| 1668   | No file              | `7587d6b86285`  |
| 1659   | No file              | `7587d6b86285`  |
| 1649   | No file              | `7587d6b86285`  |
| 1642   | No file              | `7587d6b86285`  |
| 1636   | No file              | `7587d6b86285`  |
| 1628   | No file              | `7587d6b86285`  |
| 1622   | No file              | `7587d6b86285`  |
| 1614   | No file              | `7587d6b86285`  |
| 1608   | No file              | `7587d6b86285`  |
| 1602   | No file              | `7587d6b86285`  |
| 1598   | No file              | `7587d6b86285`  |
| 1594   | No file              | `7587d6b86285`  |
| 1590   | No file              | `7587d6b86285`  |
| 1587   | No file              | `7587d6b86285`  |
| 1584   | No file              | `7587d6b86285`  |
| 1579   | No file              | `7587d6b86285`  |
| 1572   | No file              | `7587d6b86285`  |
| 1565   | No file              | `7587d6b86285`  |
| 1559   | No file              | `7587d6b86285`  |
| 1554   | No file              | `7587d6b86285`  |
| 1547   | No file              | `7587d6b86285`  |
| 1537   | No file              | `7587d6b86285`  |
| 1529   | No file              | `7587d6b86285`  |
| 1524   | No file              | `7587d6b86285`  |
| 1519   | No file              | `7587d6b86285`  |
| 1509   | No file              | `7587d6b86285`  |
| 1506   | No file              | `7587d6b86285`  |
| 1504   | No file              | `7587d6b86285`  |
| 1500   | No file              | `7587d6b86285`  |
| 1493   | No file              | `7587d6b86285`  |
| 1489   | No file              | `7587d6b86285`  |
| 1485   | No file              | `7587d6b86285`  |
| 1481   | No file              | `7587d6b86285`  |
| 1474   | No file              | `7587d6b86285`  |
| 1466   | No file              | `7587d6b86285`  |
| 1462   | No file              | `7587d6b86285`  |
| 1459   | No file              | `7587d6b86285`  |
| 1453   | No file              | `7587d6b86285`  |
| 1450   | No file              | `7587d6b86285`  |
| 1445   | No file              | `7587d6b86285`  |
| 1439   | No file              | `7587d6b86285`  |
| 1433   | No file              | `7587d6b86285`  |
| 1430   | No file              | `7587d6b86285`  |
| 1426   | No file              | `7587d6b86285`  |
| 1421   | No file              | `7587d6b86285`  |
| 1417   | No file              | `7587d6b86285`  |
| 1416   | No file              | `7587d6b86285`  |
| 1409   | No file              | `7587d6b86285`  |
| 1405   | No file              | `7587d6b86285`  |
| 1401   | No file              | `7587d6b86285`  |
| 1396   | No file              | `7587d6b86285`  |
| 1391   | No file              | `7587d6b86285`  |
| 1390   | No file              | `7587d6b86285`  |
| 1386   | No file              | `7587d6b86285`  |
| 1381   | No file              | `7587d6b86285`  |
| 1379   | No file              | `7587d6b86285`  |
| 1372   | No file              | `7587d6b86285`  |
| 1366   | No file              | `7587d6b86285`  |
| 1364   | No file              | `7587d6b86285`  |
| 1363   | No file              | `7587d6b86285`  |
| 1360   | No file              | `7587d6b86285`  |
| 1358   | No file              | `7587d6b86285`  |
| 1355   | No file              | `7587d6b86285`  |
| 1351   | No file              | `7587d6b86285`  |
| 1348   | No file              | `7587d6b86285`  |
| 1346   | No file              | `7587d6b86285`  |
| 1341   | No file              | `7587d6b86285`  |
| 1340   | No file              | `7587d6b86285`  |
| 1338   | No file              | `7587d6b86285`  |
| 1335   | No file              | `7587d6b86285`  |
| 1333   | No file              | `7587d6b86285`  |
| 1329   | No file              | `7587d6b86285`  |
| 1327   | No file              | `7587d6b86285`  |
| 1324   | No file              | `7587d6b86285`  |
| 1321   | No file              | `7587d6b86285`  |
| 1319   | No file              | `7587d6b86285`  |
| 1318   | No file              | `7587d6b86285`  |
| 1316   | No file              | `7587d6b86285`  |
| 1313   | No file              | `7587d6b86285`  |
| 1311   | No file              | `7587d6b86285`  |
| 1309   | No file              | `7587d6b86285`  |
| 1304   | No file              | `7587d6b86285`  |
| 1292   | No file              | `7587d6b86285`  |
| 1286   | No file              | `7587d6b86285`  |
| 1280   | No file              | `7587d6b86285`  |
| 1276   | No file              | `7587d6b86285`  |
| 1267   | No file              | `7587d6b86285`  |
| 1261   | No file              | `7587d6b86285`  |
| 1256   | No file              | `7587d6b86285`  |
| 1250   | No file              | `7587d6b86285`  |
| 1246   | No file              | `7587d6b86285`  |
| 1239   | No file              | `7587d6b86285`  |
| 1230   | No file              | `7587d6b86285`  |
| 1226   | No file              | `7587d6b86285`  |
| 1220   | No file              | `7587d6b86285`  |
| 1217   | No file              | `7587d6b86285`  |
| 1211   | No file              | `7587d6b86285`  |
| 1210   | No file              | `7587d6b86285`  |
| 1208   | No file              | `7587d6b86285`  |
| 1203   | No file              | `7587d6b86285`  |
| 1197   | No file              | `7587d6b86285`  |
| 1194   | No file              | `7587d6b86285`  |
| 1192   | No file              | `7587d6b86285`  |
| 1187   | No file              | `7587d6b86285`  |
| 1183   | No file              | `7587d6b86285`  |
| 1177   | No file              | `7587d6b86285`  |
| 1173   | No file              | `7587d6b86285`  |
| 1167   | No file              | `7587d6b86285`  |
| 1164   | No file              | `7587d6b86285`  |
| 1156   | No file              | `7587d6b86285`  |
| 1149   | No file              | `7587d6b86285`  |
| 1144   | No file              | `7587d6b86285`  |
| 1137   | No file              | `7587d6b86285`  |
| 1132   | No file              | `7587d6b86285`  |
| 1127   | No file              | `7587d6b86285`  |
| 1122   | No file              | `7587d6b86285`  |
| 1118   | No file              | `7587d6b86285`  |
| 1114   | No file              | `7587d6b86285`  |
| 1109   | No file              | `7587d6b86285`  |
| 1102   | No file              | `7587d6b86285`  |
| 1096   | No file              | `7587d6b86285`  |
| 1088   | No file              | `7587d6b86285`  |
| 1081   | No file              | `7587d6b86285`  |
| 1076   | No file              | `7587d6b86285`  |
| 1069   | No file              | `7587d6b86285`  |
| 1064   | No file              | `7587d6b86285`  |
| 1058   | No file              | `7587d6b86285`  |
| 1051   | No file              | `7587d6b86285`  |
| 1044   | No file              | `7587d6b86285`  |
| 1036   | No file              | `7587d6b86285`  |
| 1026   | No file              | `7587d6b86285`  |
| 1016   | No file              | `7587d6b86285`  |
| 1009   | No file              | `7587d6b86285`  |
| 1005   | No file              | `7587d6b86285`  |
| 1000   | No file              | `7587d6b86285`  |
| 998    | No file              | `7587d6b86285`  |
| 990    | No file              | `7587d6b86285`  |
| 979    | No file              | `7587d6b86285`  |
| 972    | No file              | `7587d6b86285`  |
| 963    | No file              | `7587d6b86285`  |
| 955    | No file              | `7587d6b86285`  |
| 946    | No file              | `7587d6b86285`  |
| 938    | No file              | `7587d6b86285`  |
| 927    | No file              | `7587d6b86285`  |
| 911    | No file              | `7587d6b86285`  |
| 904    | No file              | `7587d6b86285`  |
| 899    | No file              | `7587d6b86285`  |
| 894    | No file              | `7587d6b86285`  |
| 885    | No file              | `7587d6b86285`  |
| 879    | No file              | `7587d6b86285`  |
| 872    | No file              | `7587d6b86285`  |
| 864    | No file              | `7587d6b86285`  |
| 855    | No file              | `7587d6b86285`  |
| 853    | No file              | `7587d6b86285`  |
| 845    | No file              | `7587d6b86285`  |
| 837    | No file              | `7587d6b86285`  |
| 829    | No file              | `7587d6b86285`  |
| 822    | No file              | `7587d6b86285`  |
| 814    | No file              | `7587d6b86285`  |
| 805    | No file              | `7587d6b86285`  |
| 794    | No file              | `7587d6b86285`  |
| 787    | No file              | `7587d6b86285`  |
| 780    | No file              | `7587d6b86285`  |
| 771    | No file              | `7587d6b86285`  |
| 760    | No file              | `7587d6b86285`  |
| 748    | No file              | `7587d6b86285`  |
| 741    | No file              | `7587d6b86285`  |
| 736    | No file              | `7587d6b86285`  |
| 731    | No file              | `7587d6b86285`  |
| 723    | No file              | `7587d6b86285`  |
| 711    | No file              | `7587d6b86285`  |
| 707    | No file              | `7587d6b86285`  |
| 697    | No file              | `7587d6b86285`  |
| 689    | No file              | `7587d6b86285`  |
| 683    | No file              | `7587d6b86285`  |
| 678    | No file              | `7587d6b86285`  |
| 670    | No file              | `7587d6b86285`  |
| 661    | No file              | `7587d6b86285`  |
| 656    | No file              | `7587d6b86285`  |
| 652    | No file              | `7587d6b86285`  |
| 643    | No file              | `7587d6b86285`  |
| 637    | No file              | `7587d6b86285`  |
| 630    | No file              | `7587d6b86285`  |
| 627    | No file              | `7587d6b86285`  |
| 621    | No file              | `7587d6b86285`  |
| 617    | No file              | `7587d6b86285`  |
| 615    | No file              | `7587d6b86285`  |
| 606    | No file              | `7587d6b86285`  |
| 599    | No file              | `7587d6b86285`  |
| 592    | No file              | `7587d6b86285`  |
| 586    | No file              | `7587d6b86285`  |
| 577    | No file              | `7587d6b86285`  |
| 569    | No file              | `7587d6b86285`  |
| 561    | No file              | `7587d6b86285`  |
| 554    | No file              | `7587d6b86285`  |
| 542    | No file              | `7587d6b86285`  |
| 532    | No file              | `7587d6b86285`  |
| 531    | No file              | `7587d6b86285`  |
| 526    | No file              | `7587d6b86285`  |
| 521    | No file              | `7587d6b86285`  |
| 517    | No file              | `7587d6b86285`  |
| 510    | No file              | `7587d6b86285`  |
| 508    | No file              | `7587d6b86285`  |
| 504    | No file              | `7587d6b86285`  |
| 497    | No file              | `7587d6b86285`  |
| 491    | No file              | `7587d6b86285`  |
| 485    | No file              | `7587d6b86285`  |
| 478    | No file              | `7587d6b86285`  |
| 472    | No file              | `7587d6b86285`  |
| 466    | No file              | `7587d6b86285`  |
| 457    | No file              | `7587d6b86285`  |
| 452    | No file              | `7587d6b86285`  |
| 449    | No file              | `7587d6b86285`  |
| 435    | No file              | `7587d6b86285`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (13 bytes)

| Offset  | Type | Field      | Notes                                                       |
| ------- | ---- | ---------- | ----------------------------------------------------------- |
| `+0x00` | u16  | row_number | Number of the row in its group, from `1` with no gap        |
| `+0x02` | u16  | group_key  | The group, see Groups                                       |
| `+0x04` | u16  | row_number_dup | Equals `row_number` on every row                        |
| `+0x06` | u16  | group_key_dup | Equals `group_key` on every row                          |
| `+0x08` | u16  | group_key_dup2 | Equals `group_key` on every row                         |
| `+0x0A` | u16  | row_number_dup2 | Equals `row_number` on every row                       |
| `+0x0C` | u8   | unknown_0c | `0` or `1`, the same on every row of a group (client 3474)   |

The copies hold on every row of all 14 different files from client 2358 to
3561. The handler shows `row_number` and `group_key` also as one u32 key, the group
in its high half.

The rows of a group sit together. Neither the groups nor the rows within
a group are sorted by key (the file opens `0x00AD0002`, `0x00AD0001`,
`0x00AC0004`).

## Groups

On client 3474 the 534 rows form 238 groups: 86 of one row, 83 of two, 35
of three, 22 of four and 12 larger ones up to 22 rows (group `11` has 14,
the largest 22). `unknown_0c` is `0` on all rows of 53 groups (`1` to `40`,
`400` to `407` and `420` to `424`) and `1` on all rows of the other 185.

## Notes

- The file is not in client 1784. The 2016 client's debug symbols, the
  sheets of the version 1784 server datasheets and the decompiled version 1784
  server code hold no `SimpleSequence` name. The only `sequence` sheet column
  there is `sequenceFilePath` of `Emoticon_Table`.
- The client Lua plays cutscenes ("sequences") through `ToClient_*Sequence*`
  calls such as `ToClient_isPlayingSequence`, none with a key.

- Clients 2235 to 2352 ship 9-byte rows with each number twice: `row_number`,
  `group_key`, `group_key`, `row_number` and the last byte.

## Open Questions

### What a Group Stands For

`group_key` (`1` to `424`, 238 values) and `row_number` (`1` to N) match no
table read so far, and `unknown_0c` splits the groups into 53 and 185 by key
ranges. I looked for the group keys and for the combined key in every `.bss` and
`.dbss` and in the LOC types of client 3561. Whether a group is a cutscene, a
quest step chain or something else is open.
