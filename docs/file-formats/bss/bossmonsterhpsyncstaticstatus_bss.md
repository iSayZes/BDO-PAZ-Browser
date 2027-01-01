# `bossmonsterhpsyncstaticstatus.bss` Format

## Purpose

Three boss characters, each with a key, a box of world sectors and two
unknown numbers. The name says "boss monster HP sync"; no client Lua names
the file, so what is synced and how is not known from the client.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `bossmonsterhpsyncstaticstatus.bss` | 132   | 4 Row   | 28        |
| 1      | 2284 to 3537   | `bossmonsterhpsyncstaticstatus.bss` | 98    | 3 Row   | 26        |

| Layout | File                                | Known         | Unknown      |
| ------ | ----------------------------------- | ------------- | ------------ |
| 2      | `bossmonsterhpsyncstaticstatus.bss` | 108 B (81.8%) | 24 B (18.2%) |
| 1      | `bossmonsterhpsyncstaticstatus.bss` | 80 B (81.6%)  | 18 B (18.4%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `a73b36e233fb`  |
| 3561   | Layout 2 | `a73b36e233fb`  |
| 3537   | Layout 1 | `a73b36e233fb`  |
| 3483   | Layout 1 | `a73b36e233fb`  |
| 3482   | Layout 1 | `a73b36e233fb`  |
| 3474   | Layout 1 | `a73b36e233fb`  |
| 3473   | Layout 1 | `a73b36e233fb`  |
| 3464   | Layout 1 | `a73b36e233fb`  |
| 3458   | Layout 1 | `a73b36e233fb`  |
| 3454   | Layout 1 | `a73b36e233fb`  |
| 3444   | Layout 1 | `a73b36e233fb`  |
| 3435   | Layout 1 | `a73b36e233fb`  |
| 3426   | Layout 1 | `a73b36e233fb`  |
| 3418   | Layout 1 | `a73b36e233fb`  |
| 3412   | Layout 1 | `a73b36e233fb`  |
| 3402   | Layout 1 | `a73b36e233fb`  |
| 3396   | Layout 1 | `a73b36e233fb`  |
| 3387   | Layout 1 | `a73b36e233fb`  |
| 3381   | Layout 1 | `a73b36e233fb`  |
| 3373   | Layout 1 | `a73b36e233fb`  |
| 3364   | Layout 1 | `a73b36e233fb`  |
| 3356   | Layout 1 | `a73b36e233fb`  |
| 3349   | Layout 1 | `a73b36e233fb`  |
| 3342   | Layout 1 | `a73b36e233fb`  |
| 3335   | Layout 1 | `a73b36e233fb`  |
| 3326   | Layout 1 | `a73b36e233fb`  |
| 3321   | Layout 1 | `a73b36e233fb`  |
| 3314   | Layout 1 | `a73b36e233fb`  |
| 3303   | Layout 1 | `a73b36e233fb`  |
| 3302   | Layout 1 | `a73b36e233fb`  |
| 3293   | Layout 1 | `a73b36e233fb`  |
| 3283   | Layout 1 | `a73b36e233fb`  |
| 3275   | Layout 1 | `a73b36e233fb`  |
| 3267   | Layout 1 | `a73b36e233fb`  |
| 3258   | Layout 1 | `a73b36e233fb`  |
| 3251   | Layout 1 | `a73b36e233fb`  |
| 3242   | Layout 1 | `a73b36e233fb`  |
| 3235   | Layout 1 | `a73b36e233fb`  |
| 3229   | Layout 1 | `a73b36e233fb`  |
| 3212   | Layout 1 | `a73b36e233fb`  |
| 3203   | Layout 1 | `a73b36e233fb`  |
| 3193   | Layout 1 | `a73b36e233fb`  |
| 3186   | Layout 1 | `a73b36e233fb`  |
| 3177   | Layout 1 | `a73b36e233fb`  |
| 3169   | Layout 1 | `a73b36e233fb`  |
| 3158   | Layout 1 | `a73b36e233fb`  |
| 3151   | Layout 1 | `a73b36e233fb`  |
| 3144   | Layout 1 | `a73b36e233fb`  |
| 3133   | Layout 1 | `a73b36e233fb`  |
| 3125   | Layout 1 | `a73b36e233fb`  |
| 3118   | Layout 1 | `a73b36e233fb`  |
| 3111   | Layout 1 | `a73b36e233fb`  |
| 3103   | Layout 1 | `a73b36e233fb`  |
| 3095   | Layout 1 | `a73b36e233fb`  |
| 3086   | Layout 1 | `a73b36e233fb`  |
| 3072   | Layout 1 | `a73b36e233fb`  |
| 3062   | Layout 1 | `a73b36e233fb`  |
| 3052   | Layout 1 | `a73b36e233fb`  |
| 3045   | Layout 1 | `a73b36e233fb`  |
| 3037   | Layout 1 | `a73b36e233fb`  |
| 3030   | Layout 1 | `a73b36e233fb`  |
| 3021   | Layout 1 | `a73b36e233fb`  |
| 3012   | Layout 1 | `a73b36e233fb`  |
| 3002   | Layout 1 | `a73b36e233fb`  |
| 2995   | Layout 1 | `a73b36e233fb`  |
| 2987   | Layout 1 | `a73b36e233fb`  |
| 2978   | Layout 1 | `a73b36e233fb`  |
| 2970   | Layout 1 | `a73b36e233fb`  |
| 2959   | Layout 1 | `a73b36e233fb`  |
| 2951   | Layout 1 | `a73b36e233fb`  |
| 2942   | Layout 1 | `a73b36e233fb`  |
| 2935   | Layout 1 | `a73b36e233fb`  |
| 2932   | Layout 1 | `a73b36e233fb`  |
| 2923   | Layout 1 | `a73b36e233fb`  |
| 2919   | Layout 1 | `a73b36e233fb`  |
| 2907   | Layout 1 | `a73b36e233fb`  |
| 2900   | Layout 1 | `a73b36e233fb`  |
| 2891   | Layout 1 | `a73b36e233fb`  |
| 2882   | Layout 1 | `a73b36e233fb`  |
| 2872   | Layout 1 | `a73b36e233fb`  |
| 2863   | Layout 1 | `a73b36e233fb`  |
| 2855   | Layout 1 | `a73b36e233fb`  |
| 2849   | Layout 1 | `a73b36e233fb`  |
| 2844   | Layout 1 | `a73b36e233fb`  |
| 2834   | Layout 1 | `a73b36e233fb`  |
| 2825   | Layout 1 | `a73b36e233fb`  |
| 2819   | Layout 1 | `a73b36e233fb`  |
| 2811   | Layout 1 | `a73b36e233fb`  |
| 2803   | Layout 1 | `a73b36e233fb`  |
| 2794   | Layout 1 | `a73b36e233fb`  |
| 2783   | Layout 1 | `a73b36e233fb`  |
| 2774   | Layout 1 | `a73b36e233fb`  |
| 2765   | Layout 1 | `a73b36e233fb`  |
| 2756   | Layout 1 | `a73b36e233fb`  |
| 2750   | Layout 1 | `a73b36e233fb`  |
| 2743   | Layout 1 | `a73b36e233fb`  |
| 2736   | Layout 1 | `a73b36e233fb`  |
| 2726   | Layout 1 | `a73b36e233fb`  |
| 2717   | Layout 1 | `a73b36e233fb`  |
| 2709   | Layout 1 | `a73b36e233fb`  |
| 2703   | Layout 1 | `a73b36e233fb`  |
| 2695   | Layout 1 | `a73b36e233fb`  |
| 2684   | Layout 1 | `a73b36e233fb`  |
| 2672   | Layout 1 | `a73b36e233fb`  |
| 2665   | Layout 1 | `a73b36e233fb`  |
| 2657   | Layout 1 | `a73b36e233fb`  |
| 2649   | Layout 1 | `a73b36e233fb`  |
| 2644   | Layout 1 | `a73b36e233fb`  |
| 2637   | Layout 1 | `a73b36e233fb`  |
| 2629   | Layout 1 | `a73b36e233fb`  |
| 2619   | Layout 1 | `a73b36e233fb`  |
| 2612   | Layout 1 | `a73b36e233fb`  |
| 2606   | Layout 1 | `a73b36e233fb`  |
| 2602   | Layout 1 | `a73b36e233fb`  |
| 2601   | Layout 1 | `a73b36e233fb`  |
| 2592   | Layout 1 | `a73b36e233fb`  |
| 2583   | Layout 1 | `a73b36e233fb`  |
| 2575   | Layout 1 | `a73b36e233fb`  |
| 2567   | Layout 1 | `a73b36e233fb`  |
| 2560   | Layout 1 | `a73b36e233fb`  |
| 2553   | Layout 1 | `a73b36e233fb`  |
| 2545   | Layout 1 | `a73b36e233fb`  |
| 2538   | Layout 1 | `a73b36e233fb`  |
| 2529   | Layout 1 | `a73b36e233fb`  |
| 2519   | Layout 1 | `a73b36e233fb`  |
| 2513   | Layout 1 | `a73b36e233fb`  |
| 2510   | Layout 1 | `a73b36e233fb`  |
| 2507   | Layout 1 | `a73b36e233fb`  |
| 2503   | Layout 1 | `a73b36e233fb`  |
| 2498   | Layout 1 | `a73b36e233fb`  |
| 2492   | Layout 1 | `a73b36e233fb`  |
| 2487   | Layout 1 | `a73b36e233fb`  |
| 2480   | Layout 1 | `a73b36e233fb`  |
| 2474   | Layout 1 | `a73b36e233fb`  |
| 2468   | Layout 1 | `a73b36e233fb`  |
| 2460   | Layout 1 | `a73b36e233fb`  |
| 2453   | Layout 1 | `a73b36e233fb`  |
| 2444   | Layout 1 | `a73b36e233fb`  |
| 2438   | Layout 1 | `a73b36e233fb`  |
| 2434   | Layout 1 | `a73b36e233fb`  |
| 2429   | Layout 1 | `a73b36e233fb`  |
| 2421   | Layout 1 | `a73b36e233fb`  |
| 2414   | Layout 1 | `a73b36e233fb`  |
| 2407   | Layout 1 | `a73b36e233fb`  |
| 2401   | Layout 1 | `a73b36e233fb`  |
| 2397   | Layout 1 | `a73b36e233fb`  |
| 2393   | Layout 1 | `a73b36e233fb`  |
| 2384   | Layout 1 | `a73b36e233fb`  |
| 2378   | Layout 1 | `a73b36e233fb`  |
| 2372   | Layout 1 | `a73b36e233fb`  |
| 2358   | Layout 1 | `a73b36e233fb`  |
| 2352   | Layout 1 | `a73b36e233fb`  |
| 2347   | Layout 1 | `a73b36e233fb`  |
| 2343   | Layout 1 | `a73b36e233fb`  |
| 2335   | Layout 1 | `a73b36e233fb`  |
| 2327   | Layout 1 | `a73b36e233fb`  |
| 2324   | Layout 1 | `a73b36e233fb`  |
| 2319   | Layout 1 | `a73b36e233fb`  |
| 2313   | Layout 1 | `a73b36e233fb`  |
| 2308   | Layout 1 | `a73b36e233fb`  |
| 2302   | Layout 1 | `a73b36e233fb`  |
| 2295   | Layout 1 | `a73b36e233fb`  |
| 2290   | Layout 1 | `a73b36e233fb`  |
| 2284   | Layout 1 | `a73b36e233fb`  |
| 2276   | No file  | `a73b36e233fb`  |
| 2269   | No file  | `a73b36e233fb`  |
| 2259   | No file  | `a73b36e233fb`  |
| 2250   | No file  | `a73b36e233fb`  |
| 2243   | No file  | `a73b36e233fb`  |
| 2235   | No file  | `a73b36e233fb`  |
| 2229   | No file  | `a73b36e233fb`  |
| 2224   | No file  | `a73b36e233fb`  |
| 2218   | No file  | `a73b36e233fb`  |
| 2215   | No file  | `a73b36e233fb`  |
| 2207   | No file  | `a73b36e233fb`  |
| 2203   | No file  | `a73b36e233fb`  |
| 2196   | No file  | `a73b36e233fb`  |
| 2192   | No file  | `a73b36e233fb`  |
| 2189   | No file  | `a73b36e233fb`  |
| 2183   | No file  | `a73b36e233fb`  |
| 2179   | No file  | `a73b36e233fb`  |
| 2171   | No file  | `a73b36e233fb`  |
| 2163   | No file  | `a73b36e233fb`  |
| 2156   | No file  | `a73b36e233fb`  |
| 2151   | No file  | `a73b36e233fb`  |
| 2147   | No file  | `a73b36e233fb`  |
| 2142   | No file  | `a73b36e233fb`  |
| 2138   | No file  | `a73b36e233fb`  |
| 2134   | No file  | `a73b36e233fb`  |
| 2130   | No file  | `a73b36e233fb`  |
| 2122   | No file  | `a73b36e233fb`  |
| 2107   | No file  | `a73b36e233fb`  |
| 2098   | No file  | `a73b36e233fb`  |
| 2089   | No file  | `a73b36e233fb`  |
| 2081   | No file  | `a73b36e233fb`  |
| 2073   | No file  | `a73b36e233fb`  |
| 2067   | No file  | `a73b36e233fb`  |
| 2063   | No file  | `a73b36e233fb`  |
| 2059   | No file  | `a73b36e233fb`  |
| 2052   | No file  | `a73b36e233fb`  |
| 2044   | No file  | `a73b36e233fb`  |
| 2039   | No file  | `a73b36e233fb`  |
| 2032   | No file  | `a73b36e233fb`  |
| 2025   | No file  | `a73b36e233fb`  |
| 2011   | No file  | `a73b36e233fb`  |
| 2005   | No file  | `a73b36e233fb`  |
| 2000   | No file  | `a73b36e233fb`  |
| 1996   | No file  | `a73b36e233fb`  |
| 1991   | No file  | `a73b36e233fb`  |
| 1985   | No file  | `a73b36e233fb`  |
| 1980   | No file  | `a73b36e233fb`  |
| 1969   | No file  | `a73b36e233fb`  |
| 1964   | No file  | `a73b36e233fb`  |
| 1958   | No file  | `a73b36e233fb`  |
| 1950   | No file  | `a73b36e233fb`  |
| 1945   | No file  | `a73b36e233fb`  |
| 1937   | No file  | `a73b36e233fb`  |
| 1933   | No file  | `a73b36e233fb`  |
| 1927   | No file  | `a73b36e233fb`  |
| 1921   | No file  | `a73b36e233fb`  |
| 1914   | No file  | `a73b36e233fb`  |
| 1908   | No file  | `a73b36e233fb`  |
| 1897   | No file  | `a73b36e233fb`  |
| 1892   | No file  | `a73b36e233fb`  |
| 1886   | No file  | `a73b36e233fb`  |
| 1881   | No file  | `a73b36e233fb`  |
| 1871   | No file  | `a73b36e233fb`  |
| 1866   | No file  | `a73b36e233fb`  |
| 1862   | No file  | `a73b36e233fb`  |
| 1854   | No file  | `a73b36e233fb`  |
| 1846   | No file  | `a73b36e233fb`  |
| 1838   | No file  | `a73b36e233fb`  |
| 1832   | No file  | `a73b36e233fb`  |
| 1826   | No file  | `a73b36e233fb`  |
| 1822   | No file  | `a73b36e233fb`  |
| 1818   | No file  | `a73b36e233fb`  |
| 1804   | No file  | `a73b36e233fb`  |
| 1794   | No file  | `a73b36e233fb`  |
| 1790   | No file  | `a73b36e233fb`  |
| 1784   | No file  | `a73b36e233fb`  |
| 1774   | No file  | `a73b36e233fb`  |
| 1771   | No file  | `a73b36e233fb`  |
| 1762   | No file  | `a73b36e233fb`  |
| 1759   | No file  | `a73b36e233fb`  |
| 1754   | No file  | `a73b36e233fb`  |
| 1749   | No file  | `a73b36e233fb`  |
| 1743   | No file  | `a73b36e233fb`  |
| 1737   | No file  | `a73b36e233fb`  |
| 1731   | No file  | `a73b36e233fb`  |
| 1725   | No file  | `a73b36e233fb`  |
| 1717   | No file  | `a73b36e233fb`  |
| 1710   | No file  | `a73b36e233fb`  |
| 1704   | No file  | `a73b36e233fb`  |
| 1698   | No file  | `a73b36e233fb`  |
| 1690   | No file  | `a73b36e233fb`  |
| 1685   | No file  | `a73b36e233fb`  |
| 1680   | No file  | `a73b36e233fb`  |
| 1674   | No file  | `a73b36e233fb`  |
| 1668   | No file  | `a73b36e233fb`  |
| 1659   | No file  | `a73b36e233fb`  |
| 1649   | No file  | `a73b36e233fb`  |
| 1642   | No file  | `a73b36e233fb`  |
| 1636   | No file  | `a73b36e233fb`  |
| 1628   | No file  | `a73b36e233fb`  |
| 1622   | No file  | `a73b36e233fb`  |
| 1614   | No file  | `a73b36e233fb`  |
| 1608   | No file  | `a73b36e233fb`  |
| 1602   | No file  | `a73b36e233fb`  |
| 1598   | No file  | `a73b36e233fb`  |
| 1594   | No file  | `a73b36e233fb`  |
| 1590   | No file  | `a73b36e233fb`  |
| 1587   | No file  | `a73b36e233fb`  |
| 1584   | No file  | `a73b36e233fb`  |
| 1579   | No file  | `a73b36e233fb`  |
| 1572   | No file  | `a73b36e233fb`  |
| 1565   | No file  | `a73b36e233fb`  |
| 1559   | No file  | `a73b36e233fb`  |
| 1554   | No file  | `a73b36e233fb`  |
| 1547   | No file  | `a73b36e233fb`  |
| 1537   | No file  | `a73b36e233fb`  |
| 1529   | No file  | `a73b36e233fb`  |
| 1524   | No file  | `a73b36e233fb`  |
| 1519   | No file  | `a73b36e233fb`  |
| 1509   | No file  | `a73b36e233fb`  |
| 1506   | No file  | `a73b36e233fb`  |
| 1504   | No file  | `a73b36e233fb`  |
| 1500   | No file  | `a73b36e233fb`  |
| 1493   | No file  | `a73b36e233fb`  |
| 1489   | No file  | `a73b36e233fb`  |
| 1485   | No file  | `a73b36e233fb`  |
| 1481   | No file  | `a73b36e233fb`  |
| 1474   | No file  | `a73b36e233fb`  |
| 1466   | No file  | `a73b36e233fb`  |
| 1462   | No file  | `a73b36e233fb`  |
| 1459   | No file  | `a73b36e233fb`  |
| 1453   | No file  | `a73b36e233fb`  |
| 1450   | No file  | `a73b36e233fb`  |
| 1445   | No file  | `a73b36e233fb`  |
| 1439   | No file  | `a73b36e233fb`  |
| 1433   | No file  | `a73b36e233fb`  |
| 1430   | No file  | `a73b36e233fb`  |
| 1426   | No file  | `a73b36e233fb`  |
| 1421   | No file  | `a73b36e233fb`  |
| 1417   | No file  | `a73b36e233fb`  |
| 1416   | No file  | `a73b36e233fb`  |
| 1409   | No file  | `a73b36e233fb`  |
| 1405   | No file  | `a73b36e233fb`  |
| 1401   | No file  | `a73b36e233fb`  |
| 1396   | No file  | `a73b36e233fb`  |
| 1391   | No file  | `a73b36e233fb`  |
| 1390   | No file  | `a73b36e233fb`  |
| 1386   | No file  | `a73b36e233fb`  |
| 1381   | No file  | `a73b36e233fb`  |
| 1379   | No file  | `a73b36e233fb`  |
| 1372   | No file  | `a73b36e233fb`  |
| 1366   | No file  | `a73b36e233fb`  |
| 1364   | No file  | `a73b36e233fb`  |
| 1363   | No file  | `a73b36e233fb`  |
| 1360   | No file  | `a73b36e233fb`  |
| 1358   | No file  | `a73b36e233fb`  |
| 1355   | No file  | `a73b36e233fb`  |
| 1351   | No file  | `a73b36e233fb`  |
| 1348   | No file  | `a73b36e233fb`  |
| 1346   | No file  | `a73b36e233fb`  |
| 1341   | No file  | `a73b36e233fb`  |
| 1340   | No file  | `a73b36e233fb`  |
| 1338   | No file  | `a73b36e233fb`  |
| 1335   | No file  | `a73b36e233fb`  |
| 1333   | No file  | `a73b36e233fb`  |
| 1329   | No file  | `a73b36e233fb`  |
| 1327   | No file  | `a73b36e233fb`  |
| 1324   | No file  | `a73b36e233fb`  |
| 1321   | No file  | `a73b36e233fb`  |
| 1319   | No file  | `a73b36e233fb`  |
| 1318   | No file  | `a73b36e233fb`  |
| 1316   | No file  | `a73b36e233fb`  |
| 1313   | No file  | `a73b36e233fb`  |
| 1311   | No file  | `a73b36e233fb`  |
| 1309   | No file  | `a73b36e233fb`  |
| 1304   | No file  | `a73b36e233fb`  |
| 1292   | No file  | `a73b36e233fb`  |
| 1286   | No file  | `a73b36e233fb`  |
| 1280   | No file  | `a73b36e233fb`  |
| 1276   | No file  | `a73b36e233fb`  |
| 1267   | No file  | `a73b36e233fb`  |
| 1261   | No file  | `a73b36e233fb`  |
| 1256   | No file  | `a73b36e233fb`  |
| 1250   | No file  | `a73b36e233fb`  |
| 1246   | No file  | `a73b36e233fb`  |
| 1239   | No file  | `a73b36e233fb`  |
| 1230   | No file  | `a73b36e233fb`  |
| 1226   | No file  | `a73b36e233fb`  |
| 1220   | No file  | `a73b36e233fb`  |
| 1217   | No file  | `a73b36e233fb`  |
| 1211   | No file  | `a73b36e233fb`  |
| 1210   | No file  | `a73b36e233fb`  |
| 1208   | No file  | `a73b36e233fb`  |
| 1203   | No file  | `a73b36e233fb`  |
| 1197   | No file  | `a73b36e233fb`  |
| 1194   | No file  | `a73b36e233fb`  |
| 1192   | No file  | `a73b36e233fb`  |
| 1187   | No file  | `a73b36e233fb`  |
| 1183   | No file  | `a73b36e233fb`  |
| 1177   | No file  | `a73b36e233fb`  |
| 1173   | No file  | `a73b36e233fb`  |
| 1167   | No file  | `a73b36e233fb`  |
| 1164   | No file  | `a73b36e233fb`  |
| 1156   | No file  | `a73b36e233fb`  |
| 1149   | No file  | `a73b36e233fb`  |
| 1144   | No file  | `a73b36e233fb`  |
| 1137   | No file  | `a73b36e233fb`  |
| 1132   | No file  | `a73b36e233fb`  |
| 1127   | No file  | `a73b36e233fb`  |
| 1122   | No file  | `a73b36e233fb`  |
| 1118   | No file  | `a73b36e233fb`  |
| 1114   | No file  | `a73b36e233fb`  |
| 1109   | No file  | `a73b36e233fb`  |
| 1102   | No file  | `a73b36e233fb`  |
| 1096   | No file  | `a73b36e233fb`  |
| 1088   | No file  | `a73b36e233fb`  |
| 1081   | No file  | `a73b36e233fb`  |
| 1076   | No file  | `a73b36e233fb`  |
| 1069   | No file  | `a73b36e233fb`  |
| 1064   | No file  | `a73b36e233fb`  |
| 1058   | No file  | `a73b36e233fb`  |
| 1051   | No file  | `a73b36e233fb`  |
| 1044   | No file  | `a73b36e233fb`  |
| 1036   | No file  | `a73b36e233fb`  |
| 1026   | No file  | `a73b36e233fb`  |
| 1016   | No file  | `a73b36e233fb`  |
| 1009   | No file  | `a73b36e233fb`  |
| 1005   | No file  | `a73b36e233fb`  |
| 1000   | No file  | `a73b36e233fb`  |
| 998    | No file  | `a73b36e233fb`  |
| 990    | No file  | `a73b36e233fb`  |
| 979    | No file  | `a73b36e233fb`  |
| 972    | No file  | `a73b36e233fb`  |
| 963    | No file  | `a73b36e233fb`  |
| 955    | No file  | `a73b36e233fb`  |
| 946    | No file  | `a73b36e233fb`  |
| 938    | No file  | `a73b36e233fb`  |
| 927    | No file  | `a73b36e233fb`  |
| 911    | No file  | `a73b36e233fb`  |
| 904    | No file  | `a73b36e233fb`  |
| 899    | No file  | `a73b36e233fb`  |
| 894    | No file  | `a73b36e233fb`  |
| 885    | No file  | `a73b36e233fb`  |
| 879    | No file  | `a73b36e233fb`  |
| 872    | No file  | `a73b36e233fb`  |
| 864    | No file  | `a73b36e233fb`  |
| 855    | No file  | `a73b36e233fb`  |
| 853    | No file  | `a73b36e233fb`  |
| 845    | No file  | `a73b36e233fb`  |
| 837    | No file  | `a73b36e233fb`  |
| 829    | No file  | `a73b36e233fb`  |
| 822    | No file  | `a73b36e233fb`  |
| 814    | No file  | `a73b36e233fb`  |
| 805    | No file  | `a73b36e233fb`  |
| 794    | No file  | `a73b36e233fb`  |
| 787    | No file  | `a73b36e233fb`  |
| 780    | No file  | `a73b36e233fb`  |
| 771    | No file  | `a73b36e233fb`  |
| 760    | No file  | `a73b36e233fb`  |
| 748    | No file  | `a73b36e233fb`  |
| 741    | No file  | `a73b36e233fb`  |
| 736    | No file  | `a73b36e233fb`  |
| 731    | No file  | `a73b36e233fb`  |
| 723    | No file  | `a73b36e233fb`  |
| 711    | No file  | `a73b36e233fb`  |
| 707    | No file  | `a73b36e233fb`  |
| 697    | No file  | `a73b36e233fb`  |
| 689    | No file  | `a73b36e233fb`  |
| 683    | No file  | `a73b36e233fb`  |
| 678    | No file  | `a73b36e233fb`  |
| 670    | No file  | `a73b36e233fb`  |
| 661    | No file  | `a73b36e233fb`  |
| 656    | No file  | `a73b36e233fb`  |
| 652    | No file  | `a73b36e233fb`  |
| 643    | No file  | `a73b36e233fb`  |
| 637    | No file  | `a73b36e233fb`  |
| 630    | No file  | `a73b36e233fb`  |
| 627    | No file  | `a73b36e233fb`  |
| 621    | No file  | `a73b36e233fb`  |
| 617    | No file  | `a73b36e233fb`  |
| 615    | No file  | `a73b36e233fb`  |
| 606    | No file  | `a73b36e233fb`  |
| 599    | No file  | `a73b36e233fb`  |
| 592    | No file  | `a73b36e233fb`  |
| 586    | No file  | `a73b36e233fb`  |
| 577    | No file  | `a73b36e233fb`  |
| 569    | No file  | `a73b36e233fb`  |
| 561    | No file  | `a73b36e233fb`  |
| 554    | No file  | `a73b36e233fb`  |
| 542    | No file  | `a73b36e233fb`  |
| 532    | No file  | `a73b36e233fb`  |
| 531    | No file  | `a73b36e233fb`  |
| 526    | No file  | `a73b36e233fb`  |
| 521    | No file  | `a73b36e233fb`  |
| 517    | No file  | `a73b36e233fb`  |
| 510    | No file  | `a73b36e233fb`  |
| 508    | No file  | `a73b36e233fb`  |
| 504    | No file  | `a73b36e233fb`  |
| 497    | No file  | `a73b36e233fb`  |
| 491    | No file  | `a73b36e233fb`  |
| 485    | No file  | `a73b36e233fb`  |
| 478    | No file  | `a73b36e233fb`  |
| 472    | No file  | `a73b36e233fb`  |
| 466    | No file  | `a73b36e233fb`  |
| 457    | No file  | `a73b36e233fb`  |
| 452    | No file  | `a73b36e233fb`  |
| 449    | No file  | `a73b36e233fb`  |
| 435    | No file  | `a73b36e233fb`  |

<!-- versions:end -->

## Companion Files

None. Names come from LOC type 6.

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_id`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 1.

### File Layout

| Offset              | Type           | Field        | Notes                                 |
| ------------------- | -------------- | ------------ | ------------------------------------- |
| `+0x00`             | char[4]        | magic        | `PABR`                                |
| `+0x04`             | u32            | row_count    | `3` on client 3464                    |
| `+0x08`             | Row[row_count] | rows         | See Row                               |
| `rows+0x00`         | String Table   | string_table | The string table is empty             |
| `string_table+0x00` | u32            | table_start  | Where the rows end                    |
| `string_table+0x04` | u32            | zero         |                                       |

### Row (28 bytes)

| Offset  | Type | Field        | Notes                                                             |
| ------- | ---- | ------------ | ----------------------------------------------------------------- |
| `+0x00` | u16  | key          | `1, 3, 2` in file order on client 3464                            |
| `+0x02` | u32  | character_id | `characterstatic.dbss` character ID, LOC type 6                   |
| `+0x06` | i32  | min_x        | Sector box, lower corner; one sector is 12,800 world units, as in `instancefield.dbss` |
| `+0x0A` | i32  | min_z        |                                                                   |
| `+0x0E` | i32  | max_x        | Upper corner; 2 above `min_x` on Garmoth and Baby Vell, 1 on Gift Box |
| `+0x12` | i32  | max_z        |                                                                   |
| `+0x16` | u16  | unknown_14   | `30` (Garmoth) or `10`                                            |
| `+0x18` | u32  | unknown_16   | `300000`, `1000000` or `800000`                                   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 1

`character_id` is a u16.

### Row (26 bytes)

| Offset  | Type | Field        | Notes                                                             |
| ------- | ---- | ------------ | ----------------------------------------------------------------- |
| `+0x00` | u16  | key | |
| `+0x02` | u16  | character_id | |
| `+0x04` | i32  | min_x | |
| `+0x08` | i32  | min_z | |
| `+0x0C` | i32  | max_x | |
| `+0x10` | i32  | max_z | |
| `+0x14` | u16  | unknown_14 | |
| `+0x16` | u32  | unknown_16 | |

## Notes

- Garmoth's Boss Info position in
  [`bossinfostaicstatusmanager.bss`](bossinfostaicstatusmanager_bss.md)
  (x -21,954, z -324,742) is sector (-2, -26), inside Garmoth's box here.
  Gift Box's Boss Info position (x -12,325, z 37,767, sector (-1, 2)) is
  outside its box (2, 6) to (3, 7), so the box is not the Boss Info spot
  for every row. Baby Vell has no Boss Info record.
- Reading the four i32s as (min_x, max_x, min_z, max_z) puts a minimum
  above its maximum on Garmoth (-3, -27), so the order is
  (min_x, min_z, max_x, max_z).
- The Lua of the boss HP bar (`panel_widget_monsterbar_renew`,
  `panel_widget_enemygauge_new`) and of the Boss Info window
  (`ToClient_getBossHPPercent`, `ToClient_updateBossHPList`) reads HP from
  the client, not from this file.

## Open Questions

### unknown_14 and unknown_16

`unknown_14` is `30` on Garmoth and `10` on the other rows; `unknown_16` is
`300000`, `1000000` and `800000`. They could be an interval and a range or
an HP threshold, but nothing in the client names them.

### Gift Box Box

The sector box of Gift Box `21878` does not hold its Boss Info position. The
event may place the box elsewhere, or the box may mean something other than
the boss's area. Client 3561 adds a second Gift Box, `8536`, with the box
(-3, 5) to (-2, 6). It takes the place of `21878` in Boss Info, and its
position there (x -21,099, z 80,586, sector (-2, 6)) is inside the box.
