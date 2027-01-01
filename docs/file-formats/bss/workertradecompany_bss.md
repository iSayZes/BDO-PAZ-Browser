# `workertradecompany.bss` Format

## Purpose

The settings of the worker trade company of older clients, one set of values:
what a carriage, a porter, a guard and a lucky charm cost, the exchange rates
between silver and trade coins, and the speed, cargo, luck and defense of a
company. The other four files are
[`workertradeitem.bss`](workertradeitem_bss.md) (the goods),
[`workertrademainnode.bss`](workertrademainnode_bss.md) (their prices per
city), [`workertradeevent.bss`](workertradeevent_bss.md) (events on the road)
and [`workertradeeventnode.bss`](workertradeeventnode_bss.md) (which node has
which events).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                     | Bytes | Records        | Row bytes |
| ------ | ------------- | ------------------------ | ----- | -------------- | --------- |
| 2      | 805 and later | `workertradecompany.bss` | 116   | 1 String Table | 4         |
| 1      | 485 to 794    | `workertradecompany.bss` | 100   | -              | -         |

| Layout | File                     | Known          | Unknown    |
| ------ | ------------------------ | -------------- | ---------- |
| 2      | `workertradecompany.bss` | 116 B (100.0%) | 0 B (0.0%) |
| 1      | `workertradecompany.bss` | 100 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | No file  | `16acaea3da02`  |
| 3561   | No file  | `16acaea3da02`  |
| 3537   | No file  | `16acaea3da02`  |
| 3483   | No file  | `16acaea3da02`  |
| 3482   | No file  | `16acaea3da02`  |
| 3474   | No file  | `16acaea3da02`  |
| 3473   | No file  | `16acaea3da02`  |
| 3464   | No file  | `16acaea3da02`  |
| 3458   | No file  | `16acaea3da02`  |
| 3454   | No file  | `16acaea3da02`  |
| 3444   | No file  | `16acaea3da02`  |
| 3435   | No file  | `16acaea3da02`  |
| 3426   | No file  | `16acaea3da02`  |
| 3418   | No file  | `16acaea3da02`  |
| 3412   | No file  | `16acaea3da02`  |
| 3402   | No file  | `16acaea3da02`  |
| 3396   | No file  | `16acaea3da02`  |
| 3387   | No file  | `16acaea3da02`  |
| 3381   | No file  | `16acaea3da02`  |
| 3373   | No file  | `16acaea3da02`  |
| 3364   | No file  | `16acaea3da02`  |
| 3356   | No file  | `16acaea3da02`  |
| 3349   | No file  | `16acaea3da02`  |
| 3342   | No file  | `16acaea3da02`  |
| 3335   | No file  | `16acaea3da02`  |
| 3326   | No file  | `16acaea3da02`  |
| 3321   | No file  | `16acaea3da02`  |
| 3314   | No file  | `16acaea3da02`  |
| 3303   | No file  | `16acaea3da02`  |
| 3302   | No file  | `16acaea3da02`  |
| 3293   | No file  | `16acaea3da02`  |
| 3283   | No file  | `16acaea3da02`  |
| 3275   | No file  | `16acaea3da02`  |
| 3267   | No file  | `16acaea3da02`  |
| 3258   | No file  | `16acaea3da02`  |
| 3251   | No file  | `16acaea3da02`  |
| 3242   | No file  | `16acaea3da02`  |
| 3235   | No file  | `16acaea3da02`  |
| 3229   | No file  | `16acaea3da02`  |
| 3212   | No file  | `16acaea3da02`  |
| 3203   | No file  | `16acaea3da02`  |
| 3193   | No file  | `16acaea3da02`  |
| 3186   | No file  | `16acaea3da02`  |
| 3177   | No file  | `16acaea3da02`  |
| 3169   | No file  | `16acaea3da02`  |
| 3158   | No file  | `16acaea3da02`  |
| 3151   | No file  | `16acaea3da02`  |
| 3144   | Layout 2 | `16acaea3da02`  |
| 3133   | Layout 2 | `16acaea3da02`  |
| 3125   | Layout 2 | `16acaea3da02`  |
| 3118   | Layout 2 | `16acaea3da02`  |
| 3111   | Layout 2 | `16acaea3da02`  |
| 3103   | Layout 2 | `16acaea3da02`  |
| 3095   | Layout 2 | `16acaea3da02`  |
| 3086   | Layout 2 | `16acaea3da02`  |
| 3072   | Layout 2 | `16acaea3da02`  |
| 3062   | Layout 2 | `16acaea3da02`  |
| 3052   | Layout 2 | `16acaea3da02`  |
| 3045   | Layout 2 | `16acaea3da02`  |
| 3037   | Layout 2 | `16acaea3da02`  |
| 3030   | Layout 2 | `16acaea3da02`  |
| 3021   | Layout 2 | `16acaea3da02`  |
| 3012   | Layout 2 | `16acaea3da02`  |
| 3002   | Layout 2 | `16acaea3da02`  |
| 2995   | Layout 2 | `16acaea3da02`  |
| 2987   | Layout 2 | `16acaea3da02`  |
| 2978   | Layout 2 | `16acaea3da02`  |
| 2970   | Layout 2 | `16acaea3da02`  |
| 2959   | Layout 2 | `16acaea3da02`  |
| 2951   | Layout 2 | `16acaea3da02`  |
| 2942   | Layout 2 | `16acaea3da02`  |
| 2935   | Layout 2 | `16acaea3da02`  |
| 2932   | Layout 2 | `16acaea3da02`  |
| 2923   | Layout 2 | `16acaea3da02`  |
| 2919   | Layout 2 | `16acaea3da02`  |
| 2907   | Layout 2 | `16acaea3da02`  |
| 2900   | Layout 2 | `16acaea3da02`  |
| 2891   | Layout 2 | `16acaea3da02`  |
| 2882   | Layout 2 | `16acaea3da02`  |
| 2872   | Layout 2 | `16acaea3da02`  |
| 2863   | Layout 2 | `16acaea3da02`  |
| 2855   | Layout 2 | `16acaea3da02`  |
| 2849   | Layout 2 | `16acaea3da02`  |
| 2844   | Layout 2 | `16acaea3da02`  |
| 2834   | Layout 2 | `16acaea3da02`  |
| 2825   | Layout 2 | `16acaea3da02`  |
| 2819   | Layout 2 | `16acaea3da02`  |
| 2811   | Layout 2 | `16acaea3da02`  |
| 2803   | Layout 2 | `16acaea3da02`  |
| 2794   | Layout 2 | `16acaea3da02`  |
| 2783   | Layout 2 | `16acaea3da02`  |
| 2774   | Layout 2 | `16acaea3da02`  |
| 2765   | Layout 2 | `16acaea3da02`  |
| 2756   | Layout 2 | `16acaea3da02`  |
| 2750   | Layout 2 | `16acaea3da02`  |
| 2743   | Layout 2 | `16acaea3da02`  |
| 2736   | Layout 2 | `16acaea3da02`  |
| 2726   | Layout 2 | `16acaea3da02`  |
| 2717   | Layout 2 | `16acaea3da02`  |
| 2709   | Layout 2 | `16acaea3da02`  |
| 2703   | Layout 2 | `16acaea3da02`  |
| 2695   | Layout 2 | `16acaea3da02`  |
| 2684   | Layout 2 | `16acaea3da02`  |
| 2672   | Layout 2 | `16acaea3da02`  |
| 2665   | Layout 2 | `16acaea3da02`  |
| 2657   | Layout 2 | `16acaea3da02`  |
| 2649   | Layout 2 | `16acaea3da02`  |
| 2644   | Layout 2 | `16acaea3da02`  |
| 2637   | Layout 2 | `16acaea3da02`  |
| 2629   | Layout 2 | `16acaea3da02`  |
| 2619   | Layout 2 | `16acaea3da02`  |
| 2612   | Layout 2 | `16acaea3da02`  |
| 2606   | Layout 2 | `16acaea3da02`  |
| 2602   | Layout 2 | `16acaea3da02`  |
| 2601   | Layout 2 | `16acaea3da02`  |
| 2592   | Layout 2 | `16acaea3da02`  |
| 2583   | Layout 2 | `16acaea3da02`  |
| 2575   | Layout 2 | `16acaea3da02`  |
| 2567   | Layout 2 | `16acaea3da02`  |
| 2560   | Layout 2 | `16acaea3da02`  |
| 2553   | Layout 2 | `16acaea3da02`  |
| 2545   | Layout 2 | `16acaea3da02`  |
| 2538   | Layout 2 | `16acaea3da02`  |
| 2529   | Layout 2 | `16acaea3da02`  |
| 2519   | Layout 2 | `16acaea3da02`  |
| 2513   | Layout 2 | `16acaea3da02`  |
| 2510   | Layout 2 | `16acaea3da02`  |
| 2507   | Layout 2 | `16acaea3da02`  |
| 2503   | Layout 2 | `16acaea3da02`  |
| 2498   | Layout 2 | `16acaea3da02`  |
| 2492   | Layout 2 | `16acaea3da02`  |
| 2487   | Layout 2 | `16acaea3da02`  |
| 2480   | Layout 2 | `16acaea3da02`  |
| 2474   | Layout 2 | `16acaea3da02`  |
| 2468   | Layout 2 | `16acaea3da02`  |
| 2460   | Layout 2 | `16acaea3da02`  |
| 2453   | Layout 2 | `16acaea3da02`  |
| 2444   | Layout 2 | `16acaea3da02`  |
| 2438   | Layout 2 | `16acaea3da02`  |
| 2434   | Layout 2 | `16acaea3da02`  |
| 2429   | Layout 2 | `16acaea3da02`  |
| 2421   | Layout 2 | `16acaea3da02`  |
| 2414   | Layout 2 | `16acaea3da02`  |
| 2407   | Layout 2 | `16acaea3da02`  |
| 2401   | Layout 2 | `16acaea3da02`  |
| 2397   | Layout 2 | `16acaea3da02`  |
| 2393   | Layout 2 | `16acaea3da02`  |
| 2384   | Layout 2 | `16acaea3da02`  |
| 2378   | Layout 2 | `16acaea3da02`  |
| 2372   | Layout 2 | `16acaea3da02`  |
| 2358   | Layout 2 | `16acaea3da02`  |
| 2352   | Layout 2 | `16acaea3da02`  |
| 2347   | Layout 2 | `16acaea3da02`  |
| 2343   | Layout 2 | `16acaea3da02`  |
| 2335   | Layout 2 | `16acaea3da02`  |
| 2327   | Layout 2 | `16acaea3da02`  |
| 2324   | Layout 2 | `16acaea3da02`  |
| 2319   | Layout 2 | `16acaea3da02`  |
| 2313   | Layout 2 | `16acaea3da02`  |
| 2308   | Layout 2 | `16acaea3da02`  |
| 2302   | Layout 2 | `16acaea3da02`  |
| 2295   | Layout 2 | `16acaea3da02`  |
| 2290   | Layout 2 | `16acaea3da02`  |
| 2284   | Layout 2 | `16acaea3da02`  |
| 2276   | Layout 2 | `16acaea3da02`  |
| 2269   | Layout 2 | `16acaea3da02`  |
| 2259   | Layout 2 | `16acaea3da02`  |
| 2250   | Layout 2 | `16acaea3da02`  |
| 2243   | Layout 2 | `16acaea3da02`  |
| 2235   | Layout 2 | `16acaea3da02`  |
| 2229   | Layout 2 | `16acaea3da02`  |
| 2224   | Layout 2 | `16acaea3da02`  |
| 2218   | Layout 2 | `16acaea3da02`  |
| 2215   | Layout 2 | `16acaea3da02`  |
| 2207   | Layout 2 | `16acaea3da02`  |
| 2203   | Layout 2 | `16acaea3da02`  |
| 2196   | Layout 2 | `16acaea3da02`  |
| 2192   | Layout 2 | `16acaea3da02`  |
| 2189   | Layout 2 | `16acaea3da02`  |
| 2183   | Layout 2 | `16acaea3da02`  |
| 2179   | Layout 2 | `16acaea3da02`  |
| 2171   | Layout 2 | `16acaea3da02`  |
| 2163   | Layout 2 | `16acaea3da02`  |
| 2156   | Layout 2 | `16acaea3da02`  |
| 2151   | Layout 2 | `16acaea3da02`  |
| 2147   | Layout 2 | `16acaea3da02`  |
| 2142   | Layout 2 | `16acaea3da02`  |
| 2138   | Layout 2 | `16acaea3da02`  |
| 2134   | Layout 2 | `16acaea3da02`  |
| 2130   | Layout 2 | `16acaea3da02`  |
| 2122   | Layout 2 | `16acaea3da02`  |
| 2107   | Layout 2 | `16acaea3da02`  |
| 2098   | Layout 2 | `16acaea3da02`  |
| 2089   | Layout 2 | `16acaea3da02`  |
| 2081   | Layout 2 | `16acaea3da02`  |
| 2073   | Layout 2 | `16acaea3da02`  |
| 2067   | Layout 2 | `16acaea3da02`  |
| 2063   | Layout 2 | `16acaea3da02`  |
| 2059   | Layout 2 | `16acaea3da02`  |
| 2052   | Layout 2 | `16acaea3da02`  |
| 2044   | Layout 2 | `16acaea3da02`  |
| 2039   | Layout 2 | `16acaea3da02`  |
| 2032   | Layout 2 | `16acaea3da02`  |
| 2025   | Layout 2 | `16acaea3da02`  |
| 2011   | Layout 2 | `16acaea3da02`  |
| 2005   | Layout 2 | `16acaea3da02`  |
| 2000   | Layout 2 | `16acaea3da02`  |
| 1996   | Layout 2 | `16acaea3da02`  |
| 1991   | Layout 2 | `16acaea3da02`  |
| 1985   | Layout 2 | `16acaea3da02`  |
| 1980   | Layout 2 | `16acaea3da02`  |
| 1969   | Layout 2 | `16acaea3da02`  |
| 1964   | Layout 2 | `16acaea3da02`  |
| 1958   | Layout 2 | `16acaea3da02`  |
| 1950   | Layout 2 | `16acaea3da02`  |
| 1945   | Layout 2 | `16acaea3da02`  |
| 1937   | Layout 2 | `16acaea3da02`  |
| 1933   | Layout 2 | `16acaea3da02`  |
| 1927   | Layout 2 | `16acaea3da02`  |
| 1921   | Layout 2 | `16acaea3da02`  |
| 1914   | Layout 2 | `16acaea3da02`  |
| 1908   | Layout 2 | `16acaea3da02`  |
| 1897   | Layout 2 | `16acaea3da02`  |
| 1892   | Layout 2 | `16acaea3da02`  |
| 1886   | Layout 2 | `16acaea3da02`  |
| 1881   | Layout 2 | `16acaea3da02`  |
| 1871   | Layout 2 | `16acaea3da02`  |
| 1866   | Layout 2 | `16acaea3da02`  |
| 1862   | Layout 2 | `16acaea3da02`  |
| 1854   | Layout 2 | `16acaea3da02`  |
| 1846   | Layout 2 | `16acaea3da02`  |
| 1838   | Layout 2 | `16acaea3da02`  |
| 1832   | Layout 2 | `16acaea3da02`  |
| 1826   | Layout 2 | `16acaea3da02`  |
| 1822   | Layout 2 | `16acaea3da02`  |
| 1818   | Layout 2 | `16acaea3da02`  |
| 1804   | Layout 2 | `16acaea3da02`  |
| 1794   | Layout 2 | `16acaea3da02`  |
| 1790   | Layout 2 | `16acaea3da02`  |
| 1784   | Layout 2 | `16acaea3da02`  |
| 1774   | Layout 2 | `16acaea3da02`  |
| 1771   | Layout 2 | `16acaea3da02`  |
| 1762   | Layout 2 | `16acaea3da02`  |
| 1759   | Layout 2 | `16acaea3da02`  |
| 1754   | Layout 2 | `16acaea3da02`  |
| 1749   | Layout 2 | `16acaea3da02`  |
| 1743   | Layout 2 | `16acaea3da02`  |
| 1737   | Layout 2 | `16acaea3da02`  |
| 1731   | Layout 2 | `16acaea3da02`  |
| 1725   | Layout 2 | `16acaea3da02`  |
| 1717   | Layout 2 | `16acaea3da02`  |
| 1710   | Layout 2 | `16acaea3da02`  |
| 1704   | Layout 2 | `16acaea3da02`  |
| 1698   | Layout 2 | `16acaea3da02`  |
| 1690   | Layout 2 | `16acaea3da02`  |
| 1685   | Layout 2 | `16acaea3da02`  |
| 1680   | Layout 2 | `16acaea3da02`  |
| 1674   | Layout 2 | `16acaea3da02`  |
| 1668   | Layout 2 | `16acaea3da02`  |
| 1659   | Layout 2 | `16acaea3da02`  |
| 1649   | Layout 2 | `16acaea3da02`  |
| 1642   | Layout 2 | `16acaea3da02`  |
| 1636   | Layout 2 | `16acaea3da02`  |
| 1628   | Layout 2 | `16acaea3da02`  |
| 1622   | Layout 2 | `16acaea3da02`  |
| 1614   | Layout 2 | `16acaea3da02`  |
| 1608   | Layout 2 | `16acaea3da02`  |
| 1602   | Layout 2 | `16acaea3da02`  |
| 1598   | Layout 2 | `16acaea3da02`  |
| 1594   | Layout 2 | `16acaea3da02`  |
| 1590   | Layout 2 | `16acaea3da02`  |
| 1587   | Layout 2 | `16acaea3da02`  |
| 1584   | Layout 2 | `16acaea3da02`  |
| 1579   | Layout 2 | `16acaea3da02`  |
| 1572   | Layout 2 | `16acaea3da02`  |
| 1565   | Layout 2 | `16acaea3da02`  |
| 1559   | Layout 2 | `16acaea3da02`  |
| 1554   | Layout 2 | `16acaea3da02`  |
| 1547   | Layout 2 | `16acaea3da02`  |
| 1537   | Layout 2 | `16acaea3da02`  |
| 1529   | Layout 2 | `16acaea3da02`  |
| 1524   | Layout 2 | `16acaea3da02`  |
| 1519   | Layout 2 | `16acaea3da02`  |
| 1509   | Layout 2 | `16acaea3da02`  |
| 1506   | Layout 2 | `16acaea3da02`  |
| 1504   | Layout 2 | `16acaea3da02`  |
| 1500   | Layout 2 | `16acaea3da02`  |
| 1493   | Layout 2 | `16acaea3da02`  |
| 1489   | Layout 2 | `16acaea3da02`  |
| 1485   | Layout 2 | `16acaea3da02`  |
| 1481   | Layout 2 | `16acaea3da02`  |
| 1474   | Layout 2 | `16acaea3da02`  |
| 1466   | Layout 2 | `16acaea3da02`  |
| 1462   | Layout 2 | `16acaea3da02`  |
| 1459   | Layout 2 | `16acaea3da02`  |
| 1453   | Layout 2 | `16acaea3da02`  |
| 1450   | Layout 2 | `16acaea3da02`  |
| 1445   | Layout 2 | `16acaea3da02`  |
| 1439   | Layout 2 | `16acaea3da02`  |
| 1433   | Layout 2 | `16acaea3da02`  |
| 1430   | Layout 2 | `16acaea3da02`  |
| 1426   | Layout 2 | `16acaea3da02`  |
| 1421   | Layout 2 | `16acaea3da02`  |
| 1417   | Layout 2 | `16acaea3da02`  |
| 1416   | Layout 2 | `16acaea3da02`  |
| 1409   | Layout 2 | `16acaea3da02`  |
| 1405   | Layout 2 | `16acaea3da02`  |
| 1401   | Layout 2 | `16acaea3da02`  |
| 1396   | Layout 2 | `16acaea3da02`  |
| 1391   | Layout 2 | `16acaea3da02`  |
| 1390   | Layout 2 | `16acaea3da02`  |
| 1386   | Layout 2 | `16acaea3da02`  |
| 1381   | Layout 2 | `16acaea3da02`  |
| 1379   | Layout 2 | `16acaea3da02`  |
| 1372   | Layout 2 | `16acaea3da02`  |
| 1366   | Layout 2 | `16acaea3da02`  |
| 1364   | Layout 2 | `16acaea3da02`  |
| 1363   | Layout 2 | `16acaea3da02`  |
| 1360   | Layout 2 | `16acaea3da02`  |
| 1358   | Layout 2 | `16acaea3da02`  |
| 1355   | Layout 2 | `16acaea3da02`  |
| 1351   | Layout 2 | `16acaea3da02`  |
| 1348   | Layout 2 | `16acaea3da02`  |
| 1346   | Layout 2 | `16acaea3da02`  |
| 1341   | Layout 2 | `16acaea3da02`  |
| 1340   | Layout 2 | `16acaea3da02`  |
| 1338   | Layout 2 | `16acaea3da02`  |
| 1335   | Layout 2 | `16acaea3da02`  |
| 1333   | Layout 2 | `16acaea3da02`  |
| 1329   | Layout 2 | `16acaea3da02`  |
| 1327   | Layout 2 | `16acaea3da02`  |
| 1324   | Layout 2 | `16acaea3da02`  |
| 1321   | Layout 2 | `16acaea3da02`  |
| 1319   | Layout 2 | `16acaea3da02`  |
| 1318   | Layout 2 | `16acaea3da02`  |
| 1316   | Layout 2 | `16acaea3da02`  |
| 1313   | Layout 2 | `16acaea3da02`  |
| 1311   | Layout 2 | `16acaea3da02`  |
| 1309   | Layout 2 | `16acaea3da02`  |
| 1304   | Layout 2 | `16acaea3da02`  |
| 1292   | Layout 2 | `16acaea3da02`  |
| 1286   | Layout 2 | `16acaea3da02`  |
| 1280   | Layout 2 | `16acaea3da02`  |
| 1276   | Layout 2 | `16acaea3da02`  |
| 1267   | Layout 2 | `16acaea3da02`  |
| 1261   | Layout 2 | `16acaea3da02`  |
| 1256   | Layout 2 | `16acaea3da02`  |
| 1250   | Layout 2 | `16acaea3da02`  |
| 1246   | Layout 2 | `16acaea3da02`  |
| 1239   | Layout 2 | `16acaea3da02`  |
| 1230   | Layout 2 | `16acaea3da02`  |
| 1226   | Layout 2 | `16acaea3da02`  |
| 1220   | Layout 2 | `16acaea3da02`  |
| 1217   | Layout 2 | `16acaea3da02`  |
| 1211   | Layout 2 | `16acaea3da02`  |
| 1210   | Layout 2 | `16acaea3da02`  |
| 1208   | Layout 2 | `16acaea3da02`  |
| 1203   | Layout 2 | `16acaea3da02`  |
| 1197   | Layout 2 | `16acaea3da02`  |
| 1194   | Layout 2 | `16acaea3da02`  |
| 1192   | Layout 2 | `16acaea3da02`  |
| 1187   | Layout 2 | `16acaea3da02`  |
| 1183   | Layout 2 | `16acaea3da02`  |
| 1177   | Layout 2 | `16acaea3da02`  |
| 1173   | Layout 2 | `16acaea3da02`  |
| 1167   | Layout 2 | `16acaea3da02`  |
| 1164   | Layout 2 | `16acaea3da02`  |
| 1156   | Layout 2 | `16acaea3da02`  |
| 1149   | Layout 2 | `16acaea3da02`  |
| 1144   | Layout 2 | `16acaea3da02`  |
| 1137   | Layout 2 | `16acaea3da02`  |
| 1132   | Layout 2 | `16acaea3da02`  |
| 1127   | Layout 2 | `16acaea3da02`  |
| 1122   | Layout 2 | `16acaea3da02`  |
| 1118   | Layout 2 | `16acaea3da02`  |
| 1114   | Layout 2 | `16acaea3da02`  |
| 1109   | Layout 2 | `16acaea3da02`  |
| 1102   | Layout 2 | `16acaea3da02`  |
| 1096   | Layout 2 | `16acaea3da02`  |
| 1088   | Layout 2 | `16acaea3da02`  |
| 1081   | Layout 2 | `16acaea3da02`  |
| 1076   | Layout 2 | `16acaea3da02`  |
| 1069   | Layout 2 | `16acaea3da02`  |
| 1064   | Layout 2 | `16acaea3da02`  |
| 1058   | Layout 2 | `16acaea3da02`  |
| 1051   | Layout 2 | `16acaea3da02`  |
| 1044   | Layout 2 | `16acaea3da02`  |
| 1036   | Layout 2 | `16acaea3da02`  |
| 1026   | Layout 2 | `16acaea3da02`  |
| 1016   | Layout 2 | `16acaea3da02`  |
| 1009   | Layout 2 | `16acaea3da02`  |
| 1005   | Layout 2 | `16acaea3da02`  |
| 1000   | Layout 2 | `16acaea3da02`  |
| 998    | Layout 2 | `16acaea3da02`  |
| 990    | Layout 2 | `16acaea3da02`  |
| 979    | Layout 2 | `16acaea3da02`  |
| 972    | Layout 2 | `16acaea3da02`  |
| 963    | Layout 2 | `16acaea3da02`  |
| 955    | Layout 2 | `16acaea3da02`  |
| 946    | Layout 2 | `16acaea3da02`  |
| 938    | Layout 2 | `16acaea3da02`  |
| 927    | Layout 2 | `16acaea3da02`  |
| 911    | Layout 2 | `16acaea3da02`  |
| 904    | Layout 2 | `16acaea3da02`  |
| 899    | Layout 2 | `16acaea3da02`  |
| 894    | Layout 2 | `16acaea3da02`  |
| 885    | Layout 2 | `16acaea3da02`  |
| 879    | Layout 2 | `16acaea3da02`  |
| 872    | Layout 2 | `16acaea3da02`  |
| 864    | Layout 2 | `16acaea3da02`  |
| 855    | Layout 2 | `16acaea3da02`  |
| 853    | Layout 2 | `16acaea3da02`  |
| 845    | Layout 2 | `16acaea3da02`  |
| 837    | Layout 2 | `16acaea3da02`  |
| 829    | Layout 2 | `16acaea3da02`  |
| 822    | Layout 2 | `16acaea3da02`  |
| 814    | Layout 2 | `16acaea3da02`  |
| 805    | Layout 2 | `16acaea3da02`  |
| 794    | Layout 1 | `16acaea3da02`  |
| 787    | Layout 1 | `16acaea3da02`  |
| 780    | Layout 1 | `16acaea3da02`  |
| 771    | Layout 1 | `16acaea3da02`  |
| 760    | Layout 1 | `16acaea3da02`  |
| 748    | Layout 1 | `16acaea3da02`  |
| 741    | Layout 1 | `16acaea3da02`  |
| 736    | Layout 1 | `16acaea3da02`  |
| 731    | Layout 1 | `16acaea3da02`  |
| 723    | Layout 1 | `16acaea3da02`  |
| 711    | Layout 1 | `16acaea3da02`  |
| 707    | Layout 1 | `16acaea3da02`  |
| 697    | Layout 1 | `16acaea3da02`  |
| 689    | Layout 1 | `16acaea3da02`  |
| 683    | Layout 1 | `16acaea3da02`  |
| 678    | Layout 1 | `16acaea3da02`  |
| 670    | Layout 1 | `16acaea3da02`  |
| 661    | Layout 1 | `16acaea3da02`  |
| 656    | Layout 1 | `16acaea3da02`  |
| 652    | Layout 1 | `16acaea3da02`  |
| 643    | Layout 1 | `16acaea3da02`  |
| 637    | Layout 1 | `16acaea3da02`  |
| 630    | Layout 1 | `16acaea3da02`  |
| 627    | Layout 1 | `16acaea3da02`  |
| 621    | Layout 1 | `16acaea3da02`  |
| 617    | Layout 1 | `16acaea3da02`  |
| 615    | Layout 1 | `16acaea3da02`  |
| 606    | Layout 1 | `16acaea3da02`  |
| 599    | Layout 1 | `16acaea3da02`  |
| 592    | Layout 1 | `16acaea3da02`  |
| 586    | Layout 1 | `16acaea3da02`  |
| 577    | Layout 1 | `16acaea3da02`  |
| 569    | Layout 1 | `16acaea3da02`  |
| 561    | Layout 1 | `16acaea3da02`  |
| 554    | Layout 1 | `16acaea3da02`  |
| 542    | Layout 1 | `16acaea3da02`  |
| 532    | Layout 1 | `16acaea3da02`  |
| 531    | Layout 1 | `16acaea3da02`  |
| 526    | Layout 1 | `16acaea3da02`  |
| 521    | Layout 1 | `16acaea3da02`  |
| 517    | Layout 1 | `16acaea3da02`  |
| 510    | Layout 1 | `16acaea3da02`  |
| 508    | Layout 1 | `16acaea3da02`  |
| 504    | Layout 1 | `16acaea3da02`  |
| 497    | Layout 1 | `16acaea3da02`  |
| 491    | Layout 1 | `16acaea3da02`  |
| 485    | Layout 1 | `16acaea3da02`  |
| 478    | No file  | `16acaea3da02`  |
| 472    | No file  | `16acaea3da02`  |
| 466    | No file  | `16acaea3da02`  |
| 457    | No file  | `16acaea3da02`  |
| 452    | No file  | `16acaea3da02`  |
| 449    | No file  | `16acaea3da02`  |
| 435    | No file  | `16acaea3da02`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type         | Field                   | Notes                                            |
| ------------------- | ------------ | ----------------------- | ------------------------------------------------ |
| `+0x00`             | char[4]      | magic                   | ASCII `PABR`                                     |
| `+0x04`             | i64          | porter_price_dup        | Equals `porter_price`                            |
| `+0x0C`             | i64          | carriage_price          | Price of a carriage                              |
| `+0x14`             | i64          | horse_price             | Price of a lucky charm (see Field Names)         |
| `+0x1C`             | i64          | porter_price            | Price of a porter                                |
| `+0x24`             | i64          | guard_price             | Price of a guard                                 |
| `+0x2C`             | u32          | exchange_rate           | Silver to trade coin rate                        |
| `+0x30`             | u32          | coin_exchange_rate      | Trade coin to silver rate                        |
| `+0x34`             | i64          | trader_price            | Price of one more trade company                  |
| `+0x3C`             | u32          | trader_min_speed        | Lowest speed of a company                        |
| `+0x40`             | u32          | trader_max_speed        | Highest speed of a company                       |
| `+0x44`             | u32          | trader_default_speed    | Speed before any change                          |
| `+0x48`             | f32          | trader_default_trunk    | Cargo space without a carriage                   |
| `+0x4C`             | f32          | trader_default_luck     | Luck without a charm                             |
| `+0x50`             | f32          | trader_default_defense  | Defense without a guard                          |
| `+0x54`             | u32          | trader_increase_trunk   | Cargo space per carriage                         |
| `+0x58`             | u32          | trader_increase_luck    | Luck per lucky charm, `1,000,000` = 100%         |
| `+0x5C`             | u32          | trader_increase_defense | Defense per guard, `1,000,000` = 100%            |
| `+0x60`             | u32          | trader_decrease_speed   | Speed lost per carriage                          |
| `+0x64`             | u32          | worker_increase_speed   | Speed gained per porter                          |
| `+0x68`             | String Table | string_table            | The PABR string table, present but empty         |
| `string_table+0x00` | u32          | string_table_start      | Absolute offset of `string_count`, always `0x68` |
| `string_table+0x04` | u32          | zero                    | Always `0`                                       |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 1

The same values with no `PABR` magic, string table or trailer.

### File Layout

| Offset  | Type | Field                   | Notes |
| ------- | ---- | ----------------------- | ----- |
| `+0x00` | i64  | porter_price_dup        |       |
| `+0x08` | i64  | carriage_price          |       |
| `+0x10` | i64  | horse_price             |       |
| `+0x18` | i64  | porter_price            |       |
| `+0x20` | i64  | guard_price             |       |
| `+0x28` | u32  | exchange_rate           |       |
| `+0x2C` | u32  | coin_exchange_rate      |       |
| `+0x30` | i64  | trader_price            |       |
| `+0x38` | u32  | trader_min_speed        |       |
| `+0x3C` | u32  | trader_max_speed        |       |
| `+0x40` | u32  | trader_default_speed    |       |
| `+0x44` | f32  | trader_default_trunk    |       |
| `+0x48` | f32  | trader_default_luck     |       |
| `+0x4C` | f32  | trader_default_defense  |       |
| `+0x50` | u32  | trader_increase_trunk   |       |
| `+0x54` | u32  | trader_increase_luck    |       |
| `+0x58` | u32  | trader_increase_defense |       |
| `+0x5C` | u32  | trader_decrease_speed   |       |
| `+0x60` | u32  | worker_increase_speed   |       |

## Field Names

The names are the columns of the `EmployPrice_Table` sheet of the version 1784
server datasheets. The sheet has one row, and all 18 columns hold the value of
their field on client 1784. The meanings are its developer comments. The comment
on `HorsePrice` calls it the price of the lucky charm (`행운부적`), so the column
kept an older name.

| Field                   | Value (client 1784) |
| ----------------------- | ------------------- |
| carriage_price          | 42,000              |
| horse_price             | 700                 |
| porter_price            | 500                 |
| guard_price             | 1,800               |
| exchange_rate           | 100                 |
| coin_exchange_rate      | 62                  |
| trader_price            | 1,000               |
| trader_min_speed        | 5                   |
| trader_max_speed        | 2,000               |
| trader_default_speed    | 300                 |
| trader_default_trunk    | 0                   |
| trader_default_luck     | 50                  |
| trader_default_defense  | 50                  |
| trader_increase_trunk   | 1,000               |
| trader_increase_luck    | 100,000             |
| trader_increase_defense | 100,000             |
| trader_decrease_speed   | 55                  |
| worker_increase_speed   | 8                   |

## Notes

- Clients 435 to 478 have the other four worker trade files and no
  `workertradecompany.bss`.
- The values are the same in Layout 1 and Layout 2.
