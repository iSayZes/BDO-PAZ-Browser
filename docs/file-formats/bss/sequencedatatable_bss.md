# `sequencedatatable.bss` Format

## Purpose

Where and when a cutscene starts on its own, and what it runs. Each row
names one cutscene file (`CS_Tutorial_06_EternalWinter_0000.pas`), the
region it belongs to, a start condition script (`checkposition(x, y, z,
radius)`, quest state checks) and two scripts the client runs when the
cutscene starts and ends (`acceptquest`, `completequestcondition`,
`setPosition`). The file holds the `CutsceneBeginningLocationInfo` sheet
plus two columns that sheet did not have yet. It is a PABR table of
27-byte rows whose text sits in the string table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                    | Bytes  | Records | Row bytes |
| ------ | -------------- | ----------------------- | ------ | ------- | --------- |
| 2      | 2011 and later | `sequencedatatable.bss` | 62,474 | 184 Row | 27        |
| 1      | 1927 to 2005   | `sequencedatatable.bss` | 38,651 | 76 Row  | 26        |

| Layout | File                    | Known             | Unknown    |
| ------ | ----------------------- | ----------------- | ---------- |
| 2      | `sequencedatatable.bss` | 62,474 B (100.0%) | 0 B (0.0%) |
| 1      | `sequencedatatable.bss` | 38,651 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `9c91fc659ede`  |
| 3561   | Layout 2 | `9c91fc659ede`  |
| 3537   | Layout 2 | `9c91fc659ede`  |
| 3483   | Layout 2 | `9c91fc659ede`  |
| 3482   | Layout 2 | `9c91fc659ede`  |
| 3474   | Layout 2 | `9c91fc659ede`  |
| 3473   | Layout 2 | `9c91fc659ede`  |
| 3464   | Layout 2 | `9c91fc659ede`  |
| 3458   | Layout 2 | `9c91fc659ede`  |
| 3454   | Layout 2 | `9c91fc659ede`  |
| 3444   | Layout 2 | `9c91fc659ede`  |
| 3435   | Layout 2 | `9c91fc659ede`  |
| 3426   | Layout 2 | `9c91fc659ede`  |
| 3418   | Layout 2 | `9c91fc659ede`  |
| 3412   | Layout 2 | `9c91fc659ede`  |
| 3402   | Layout 2 | `9c91fc659ede`  |
| 3396   | Layout 2 | `9c91fc659ede`  |
| 3387   | Layout 2 | `9c91fc659ede`  |
| 3381   | Layout 2 | `9c91fc659ede`  |
| 3373   | Layout 2 | `9c91fc659ede`  |
| 3364   | Layout 2 | `9c91fc659ede`  |
| 3356   | Layout 2 | `9c91fc659ede`  |
| 3349   | Layout 2 | `9c91fc659ede`  |
| 3342   | Layout 2 | `9c91fc659ede`  |
| 3335   | Layout 2 | `9c91fc659ede`  |
| 3326   | Layout 2 | `9c91fc659ede`  |
| 3321   | Layout 2 | `9c91fc659ede`  |
| 3314   | Layout 2 | `9c91fc659ede`  |
| 3303   | Layout 2 | `9c91fc659ede`  |
| 3302   | Layout 2 | `9c91fc659ede`  |
| 3293   | Layout 2 | `9c91fc659ede`  |
| 3283   | Layout 2 | `9c91fc659ede`  |
| 3275   | Layout 2 | `9c91fc659ede`  |
| 3267   | Layout 2 | `9c91fc659ede`  |
| 3258   | Layout 2 | `9c91fc659ede`  |
| 3251   | Layout 2 | `9c91fc659ede`  |
| 3242   | Layout 2 | `9c91fc659ede`  |
| 3235   | Layout 2 | `9c91fc659ede`  |
| 3229   | Layout 2 | `9c91fc659ede`  |
| 3212   | Layout 2 | `9c91fc659ede`  |
| 3203   | Layout 2 | `9c91fc659ede`  |
| 3193   | Layout 2 | `9c91fc659ede`  |
| 3186   | Layout 2 | `9c91fc659ede`  |
| 3177   | Layout 2 | `9c91fc659ede`  |
| 3169   | Layout 2 | `9c91fc659ede`  |
| 3158   | Layout 2 | `9c91fc659ede`  |
| 3151   | Layout 2 | `9c91fc659ede`  |
| 3144   | Layout 2 | `9c91fc659ede`  |
| 3133   | Layout 2 | `9c91fc659ede`  |
| 3125   | Layout 2 | `9c91fc659ede`  |
| 3118   | Layout 2 | `9c91fc659ede`  |
| 3111   | Layout 2 | `9c91fc659ede`  |
| 3103   | Layout 2 | `9c91fc659ede`  |
| 3095   | Layout 2 | `9c91fc659ede`  |
| 3086   | Layout 2 | `9c91fc659ede`  |
| 3072   | Layout 2 | `9c91fc659ede`  |
| 3062   | Layout 2 | `9c91fc659ede`  |
| 3052   | Layout 2 | `9c91fc659ede`  |
| 3045   | Layout 2 | `9c91fc659ede`  |
| 3037   | Layout 2 | `9c91fc659ede`  |
| 3030   | Layout 2 | `9c91fc659ede`  |
| 3021   | Layout 2 | `9c91fc659ede`  |
| 3012   | Layout 2 | `9c91fc659ede`  |
| 3002   | Layout 2 | `9c91fc659ede`  |
| 2995   | Layout 2 | `9c91fc659ede`  |
| 2987   | Layout 2 | `9c91fc659ede`  |
| 2978   | Layout 2 | `9c91fc659ede`  |
| 2970   | Layout 2 | `9c91fc659ede`  |
| 2959   | Layout 2 | `9c91fc659ede`  |
| 2951   | Layout 2 | `9c91fc659ede`  |
| 2942   | Layout 2 | `9c91fc659ede`  |
| 2935   | Layout 2 | `9c91fc659ede`  |
| 2932   | Layout 2 | `9c91fc659ede`  |
| 2923   | Layout 2 | `9c91fc659ede`  |
| 2919   | Layout 2 | `9c91fc659ede`  |
| 2907   | Layout 2 | `9c91fc659ede`  |
| 2900   | Layout 2 | `9c91fc659ede`  |
| 2891   | Layout 2 | `9c91fc659ede`  |
| 2882   | Layout 2 | `9c91fc659ede`  |
| 2872   | Layout 2 | `9c91fc659ede`  |
| 2863   | Layout 2 | `9c91fc659ede`  |
| 2855   | Layout 2 | `9c91fc659ede`  |
| 2849   | Layout 2 | `9c91fc659ede`  |
| 2844   | Layout 2 | `9c91fc659ede`  |
| 2834   | Layout 2 | `9c91fc659ede`  |
| 2825   | Layout 2 | `9c91fc659ede`  |
| 2819   | Layout 2 | `9c91fc659ede`  |
| 2811   | Layout 2 | `9c91fc659ede`  |
| 2803   | Layout 2 | `9c91fc659ede`  |
| 2794   | Layout 2 | `9c91fc659ede`  |
| 2783   | Layout 2 | `9c91fc659ede`  |
| 2774   | Layout 2 | `9c91fc659ede`  |
| 2765   | Layout 2 | `9c91fc659ede`  |
| 2756   | Layout 2 | `9c91fc659ede`  |
| 2750   | Layout 2 | `9c91fc659ede`  |
| 2743   | Layout 2 | `9c91fc659ede`  |
| 2736   | Layout 2 | `9c91fc659ede`  |
| 2726   | Layout 2 | `9c91fc659ede`  |
| 2717   | Layout 2 | `9c91fc659ede`  |
| 2709   | Layout 2 | `9c91fc659ede`  |
| 2703   | Layout 2 | `9c91fc659ede`  |
| 2695   | Layout 2 | `9c91fc659ede`  |
| 2684   | Layout 2 | `9c91fc659ede`  |
| 2672   | Layout 2 | `9c91fc659ede`  |
| 2665   | Layout 2 | `9c91fc659ede`  |
| 2657   | Layout 2 | `9c91fc659ede`  |
| 2649   | Layout 2 | `9c91fc659ede`  |
| 2644   | Layout 2 | `9c91fc659ede`  |
| 2637   | Layout 2 | `9c91fc659ede`  |
| 2629   | Layout 2 | `9c91fc659ede`  |
| 2619   | Layout 2 | `9c91fc659ede`  |
| 2612   | Layout 2 | `9c91fc659ede`  |
| 2606   | Layout 2 | `9c91fc659ede`  |
| 2602   | Layout 2 | `9c91fc659ede`  |
| 2601   | Layout 2 | `9c91fc659ede`  |
| 2592   | Layout 2 | `9c91fc659ede`  |
| 2583   | Layout 2 | `9c91fc659ede`  |
| 2575   | Layout 2 | `9c91fc659ede`  |
| 2567   | Layout 2 | `9c91fc659ede`  |
| 2560   | Layout 2 | `9c91fc659ede`  |
| 2553   | Layout 2 | `9c91fc659ede`  |
| 2545   | Layout 2 | `9c91fc659ede`  |
| 2538   | Layout 2 | `9c91fc659ede`  |
| 2529   | Layout 2 | `9c91fc659ede`  |
| 2519   | Layout 2 | `9c91fc659ede`  |
| 2513   | Layout 2 | `9c91fc659ede`  |
| 2510   | Layout 2 | `9c91fc659ede`  |
| 2507   | Layout 2 | `9c91fc659ede`  |
| 2503   | Layout 2 | `9c91fc659ede`  |
| 2498   | Layout 2 | `9c91fc659ede`  |
| 2492   | Layout 2 | `9c91fc659ede`  |
| 2487   | Layout 2 | `9c91fc659ede`  |
| 2480   | Layout 2 | `9c91fc659ede`  |
| 2474   | Layout 2 | `9c91fc659ede`  |
| 2468   | Layout 2 | `9c91fc659ede`  |
| 2460   | Layout 2 | `9c91fc659ede`  |
| 2453   | Layout 2 | `9c91fc659ede`  |
| 2444   | Layout 2 | `9c91fc659ede`  |
| 2438   | Layout 2 | `9c91fc659ede`  |
| 2434   | Layout 2 | `9c91fc659ede`  |
| 2429   | Layout 2 | `9c91fc659ede`  |
| 2421   | Layout 2 | `9c91fc659ede`  |
| 2414   | Layout 2 | `9c91fc659ede`  |
| 2407   | Layout 2 | `9c91fc659ede`  |
| 2401   | Layout 2 | `9c91fc659ede`  |
| 2397   | Layout 2 | `9c91fc659ede`  |
| 2393   | Layout 2 | `9c91fc659ede`  |
| 2384   | Layout 2 | `9c91fc659ede`  |
| 2378   | Layout 2 | `9c91fc659ede`  |
| 2372   | Layout 2 | `9c91fc659ede`  |
| 2358   | Layout 2 | `9c91fc659ede`  |
| 2352   | Layout 2 | `9c91fc659ede`  |
| 2347   | Layout 2 | `9c91fc659ede`  |
| 2343   | Layout 2 | `9c91fc659ede`  |
| 2335   | Layout 2 | `9c91fc659ede`  |
| 2327   | Layout 2 | `9c91fc659ede`  |
| 2324   | Layout 2 | `9c91fc659ede`  |
| 2319   | Layout 2 | `9c91fc659ede`  |
| 2313   | Layout 2 | `9c91fc659ede`  |
| 2308   | Layout 2 | `9c91fc659ede`  |
| 2302   | Layout 2 | `9c91fc659ede`  |
| 2295   | Layout 2 | `9c91fc659ede`  |
| 2290   | Layout 2 | `9c91fc659ede`  |
| 2284   | Layout 2 | `9c91fc659ede`  |
| 2276   | Layout 2 | `9c91fc659ede`  |
| 2269   | Layout 2 | `9c91fc659ede`  |
| 2259   | Layout 2 | `9c91fc659ede`  |
| 2250   | Layout 2 | `9c91fc659ede`  |
| 2243   | Layout 2 | `9c91fc659ede`  |
| 2235   | Layout 2 | `9c91fc659ede`  |
| 2229   | Layout 2 | `9c91fc659ede`  |
| 2224   | Layout 2 | `9c91fc659ede`  |
| 2218   | Layout 2 | `9c91fc659ede`  |
| 2215   | Layout 2 | `9c91fc659ede`  |
| 2207   | Layout 2 | `9c91fc659ede`  |
| 2203   | Layout 2 | `9c91fc659ede`  |
| 2196   | Layout 2 | `9c91fc659ede`  |
| 2192   | Layout 2 | `9c91fc659ede`  |
| 2189   | Layout 2 | `9c91fc659ede`  |
| 2183   | Layout 2 | `9c91fc659ede`  |
| 2179   | Layout 2 | `9c91fc659ede`  |
| 2171   | Layout 2 | `9c91fc659ede`  |
| 2163   | Layout 2 | `9c91fc659ede`  |
| 2156   | Layout 2 | `9c91fc659ede`  |
| 2151   | Layout 2 | `9c91fc659ede`  |
| 2147   | Layout 2 | `9c91fc659ede`  |
| 2142   | Layout 2 | `9c91fc659ede`  |
| 2138   | Layout 2 | `9c91fc659ede`  |
| 2134   | Layout 2 | `9c91fc659ede`  |
| 2130   | Layout 2 | `9c91fc659ede`  |
| 2122   | Layout 2 | `9c91fc659ede`  |
| 2107   | Layout 2 | `9c91fc659ede`  |
| 2098   | Layout 2 | `9c91fc659ede`  |
| 2089   | Layout 2 | `9c91fc659ede`  |
| 2081   | Layout 2 | `9c91fc659ede`  |
| 2073   | Layout 2 | `9c91fc659ede`  |
| 2067   | Layout 2 | `9c91fc659ede`  |
| 2063   | Layout 2 | `9c91fc659ede`  |
| 2059   | Layout 2 | `9c91fc659ede`  |
| 2052   | Layout 2 | `9c91fc659ede`  |
| 2044   | Layout 2 | `9c91fc659ede`  |
| 2039   | Layout 2 | `9c91fc659ede`  |
| 2032   | Layout 2 | `9c91fc659ede`  |
| 2025   | Layout 2 | `9c91fc659ede`  |
| 2011   | Layout 2 | `9c91fc659ede`  |
| 2005   | Layout 1 | `9c91fc659ede`  |
| 2000   | Layout 1 | `9c91fc659ede`  |
| 1996   | Layout 1 | `9c91fc659ede`  |
| 1991   | Layout 1 | `9c91fc659ede`  |
| 1985   | Layout 1 | `9c91fc659ede`  |
| 1980   | Layout 1 | `9c91fc659ede`  |
| 1969   | Layout 1 | `9c91fc659ede`  |
| 1964   | Layout 1 | `9c91fc659ede`  |
| 1958   | Layout 1 | `9c91fc659ede`  |
| 1950   | Layout 1 | `9c91fc659ede`  |
| 1945   | Layout 1 | `9c91fc659ede`  |
| 1937   | Layout 1 | `9c91fc659ede`  |
| 1933   | Layout 1 | `9c91fc659ede`  |
| 1927   | Layout 1 | `9c91fc659ede`  |
| 1921   | No file  | `9c91fc659ede`  |
| 1914   | No file  | `9c91fc659ede`  |
| 1908   | No file  | `9c91fc659ede`  |
| 1897   | No file  | `9c91fc659ede`  |
| 1892   | No file  | `9c91fc659ede`  |
| 1886   | No file  | `9c91fc659ede`  |
| 1881   | No file  | `9c91fc659ede`  |
| 1871   | No file  | `9c91fc659ede`  |
| 1866   | No file  | `9c91fc659ede`  |
| 1862   | No file  | `9c91fc659ede`  |
| 1854   | No file  | `9c91fc659ede`  |
| 1846   | No file  | `9c91fc659ede`  |
| 1838   | No file  | `9c91fc659ede`  |
| 1832   | No file  | `9c91fc659ede`  |
| 1826   | No file  | `9c91fc659ede`  |
| 1822   | No file  | `9c91fc659ede`  |
| 1818   | No file  | `9c91fc659ede`  |
| 1804   | No file  | `9c91fc659ede`  |
| 1794   | No file  | `9c91fc659ede`  |
| 1790   | No file  | `9c91fc659ede`  |
| 1784   | No file  | `9c91fc659ede`  |
| 1774   | No file  | `9c91fc659ede`  |
| 1771   | No file  | `9c91fc659ede`  |
| 1762   | No file  | `9c91fc659ede`  |
| 1759   | No file  | `9c91fc659ede`  |
| 1754   | No file  | `9c91fc659ede`  |
| 1749   | No file  | `9c91fc659ede`  |
| 1743   | No file  | `9c91fc659ede`  |
| 1737   | No file  | `9c91fc659ede`  |
| 1731   | No file  | `9c91fc659ede`  |
| 1725   | No file  | `9c91fc659ede`  |
| 1717   | No file  | `9c91fc659ede`  |
| 1710   | No file  | `9c91fc659ede`  |
| 1704   | No file  | `9c91fc659ede`  |
| 1698   | No file  | `9c91fc659ede`  |
| 1690   | No file  | `9c91fc659ede`  |
| 1685   | No file  | `9c91fc659ede`  |
| 1680   | No file  | `9c91fc659ede`  |
| 1674   | No file  | `9c91fc659ede`  |
| 1668   | No file  | `9c91fc659ede`  |
| 1659   | No file  | `9c91fc659ede`  |
| 1649   | No file  | `9c91fc659ede`  |
| 1642   | No file  | `9c91fc659ede`  |
| 1636   | No file  | `9c91fc659ede`  |
| 1628   | No file  | `9c91fc659ede`  |
| 1622   | No file  | `9c91fc659ede`  |
| 1614   | No file  | `9c91fc659ede`  |
| 1608   | No file  | `9c91fc659ede`  |
| 1602   | No file  | `9c91fc659ede`  |
| 1598   | No file  | `9c91fc659ede`  |
| 1594   | No file  | `9c91fc659ede`  |
| 1590   | No file  | `9c91fc659ede`  |
| 1587   | No file  | `9c91fc659ede`  |
| 1584   | No file  | `9c91fc659ede`  |
| 1579   | No file  | `9c91fc659ede`  |
| 1572   | No file  | `9c91fc659ede`  |
| 1565   | No file  | `9c91fc659ede`  |
| 1559   | No file  | `9c91fc659ede`  |
| 1554   | No file  | `9c91fc659ede`  |
| 1547   | No file  | `9c91fc659ede`  |
| 1537   | No file  | `9c91fc659ede`  |
| 1529   | No file  | `9c91fc659ede`  |
| 1524   | No file  | `9c91fc659ede`  |
| 1519   | No file  | `9c91fc659ede`  |
| 1509   | No file  | `9c91fc659ede`  |
| 1506   | No file  | `9c91fc659ede`  |
| 1504   | No file  | `9c91fc659ede`  |
| 1500   | No file  | `9c91fc659ede`  |
| 1493   | No file  | `9c91fc659ede`  |
| 1489   | No file  | `9c91fc659ede`  |
| 1485   | No file  | `9c91fc659ede`  |
| 1481   | No file  | `9c91fc659ede`  |
| 1474   | No file  | `9c91fc659ede`  |
| 1466   | No file  | `9c91fc659ede`  |
| 1462   | No file  | `9c91fc659ede`  |
| 1459   | No file  | `9c91fc659ede`  |
| 1453   | No file  | `9c91fc659ede`  |
| 1450   | No file  | `9c91fc659ede`  |
| 1445   | No file  | `9c91fc659ede`  |
| 1439   | No file  | `9c91fc659ede`  |
| 1433   | No file  | `9c91fc659ede`  |
| 1430   | No file  | `9c91fc659ede`  |
| 1426   | No file  | `9c91fc659ede`  |
| 1421   | No file  | `9c91fc659ede`  |
| 1417   | No file  | `9c91fc659ede`  |
| 1416   | No file  | `9c91fc659ede`  |
| 1409   | No file  | `9c91fc659ede`  |
| 1405   | No file  | `9c91fc659ede`  |
| 1401   | No file  | `9c91fc659ede`  |
| 1396   | No file  | `9c91fc659ede`  |
| 1391   | No file  | `9c91fc659ede`  |
| 1390   | No file  | `9c91fc659ede`  |
| 1386   | No file  | `9c91fc659ede`  |
| 1381   | No file  | `9c91fc659ede`  |
| 1379   | No file  | `9c91fc659ede`  |
| 1372   | No file  | `9c91fc659ede`  |
| 1366   | No file  | `9c91fc659ede`  |
| 1364   | No file  | `9c91fc659ede`  |
| 1363   | No file  | `9c91fc659ede`  |
| 1360   | No file  | `9c91fc659ede`  |
| 1358   | No file  | `9c91fc659ede`  |
| 1355   | No file  | `9c91fc659ede`  |
| 1351   | No file  | `9c91fc659ede`  |
| 1348   | No file  | `9c91fc659ede`  |
| 1346   | No file  | `9c91fc659ede`  |
| 1341   | No file  | `9c91fc659ede`  |
| 1340   | No file  | `9c91fc659ede`  |
| 1338   | No file  | `9c91fc659ede`  |
| 1335   | No file  | `9c91fc659ede`  |
| 1333   | No file  | `9c91fc659ede`  |
| 1329   | No file  | `9c91fc659ede`  |
| 1327   | No file  | `9c91fc659ede`  |
| 1324   | No file  | `9c91fc659ede`  |
| 1321   | No file  | `9c91fc659ede`  |
| 1319   | No file  | `9c91fc659ede`  |
| 1318   | No file  | `9c91fc659ede`  |
| 1316   | No file  | `9c91fc659ede`  |
| 1313   | No file  | `9c91fc659ede`  |
| 1311   | No file  | `9c91fc659ede`  |
| 1309   | No file  | `9c91fc659ede`  |
| 1304   | No file  | `9c91fc659ede`  |
| 1292   | No file  | `9c91fc659ede`  |
| 1286   | No file  | `9c91fc659ede`  |
| 1280   | No file  | `9c91fc659ede`  |
| 1276   | No file  | `9c91fc659ede`  |
| 1267   | No file  | `9c91fc659ede`  |
| 1261   | No file  | `9c91fc659ede`  |
| 1256   | No file  | `9c91fc659ede`  |
| 1250   | No file  | `9c91fc659ede`  |
| 1246   | No file  | `9c91fc659ede`  |
| 1239   | No file  | `9c91fc659ede`  |
| 1230   | No file  | `9c91fc659ede`  |
| 1226   | No file  | `9c91fc659ede`  |
| 1220   | No file  | `9c91fc659ede`  |
| 1217   | No file  | `9c91fc659ede`  |
| 1211   | No file  | `9c91fc659ede`  |
| 1210   | No file  | `9c91fc659ede`  |
| 1208   | No file  | `9c91fc659ede`  |
| 1203   | No file  | `9c91fc659ede`  |
| 1197   | No file  | `9c91fc659ede`  |
| 1194   | No file  | `9c91fc659ede`  |
| 1192   | No file  | `9c91fc659ede`  |
| 1187   | No file  | `9c91fc659ede`  |
| 1183   | No file  | `9c91fc659ede`  |
| 1177   | No file  | `9c91fc659ede`  |
| 1173   | No file  | `9c91fc659ede`  |
| 1167   | No file  | `9c91fc659ede`  |
| 1164   | No file  | `9c91fc659ede`  |
| 1156   | No file  | `9c91fc659ede`  |
| 1149   | No file  | `9c91fc659ede`  |
| 1144   | No file  | `9c91fc659ede`  |
| 1137   | No file  | `9c91fc659ede`  |
| 1132   | No file  | `9c91fc659ede`  |
| 1127   | No file  | `9c91fc659ede`  |
| 1122   | No file  | `9c91fc659ede`  |
| 1118   | No file  | `9c91fc659ede`  |
| 1114   | No file  | `9c91fc659ede`  |
| 1109   | No file  | `9c91fc659ede`  |
| 1102   | No file  | `9c91fc659ede`  |
| 1096   | No file  | `9c91fc659ede`  |
| 1088   | No file  | `9c91fc659ede`  |
| 1081   | No file  | `9c91fc659ede`  |
| 1076   | No file  | `9c91fc659ede`  |
| 1069   | No file  | `9c91fc659ede`  |
| 1064   | No file  | `9c91fc659ede`  |
| 1058   | No file  | `9c91fc659ede`  |
| 1051   | No file  | `9c91fc659ede`  |
| 1044   | No file  | `9c91fc659ede`  |
| 1036   | No file  | `9c91fc659ede`  |
| 1026   | No file  | `9c91fc659ede`  |
| 1016   | No file  | `9c91fc659ede`  |
| 1009   | No file  | `9c91fc659ede`  |
| 1005   | No file  | `9c91fc659ede`  |
| 1000   | No file  | `9c91fc659ede`  |
| 998    | No file  | `9c91fc659ede`  |
| 990    | No file  | `9c91fc659ede`  |
| 979    | No file  | `9c91fc659ede`  |
| 972    | No file  | `9c91fc659ede`  |
| 963    | No file  | `9c91fc659ede`  |
| 955    | No file  | `9c91fc659ede`  |
| 946    | No file  | `9c91fc659ede`  |
| 938    | No file  | `9c91fc659ede`  |
| 927    | No file  | `9c91fc659ede`  |
| 911    | No file  | `9c91fc659ede`  |
| 904    | No file  | `9c91fc659ede`  |
| 899    | No file  | `9c91fc659ede`  |
| 894    | No file  | `9c91fc659ede`  |
| 885    | No file  | `9c91fc659ede`  |
| 879    | No file  | `9c91fc659ede`  |
| 872    | No file  | `9c91fc659ede`  |
| 864    | No file  | `9c91fc659ede`  |
| 855    | No file  | `9c91fc659ede`  |
| 853    | No file  | `9c91fc659ede`  |
| 845    | No file  | `9c91fc659ede`  |
| 837    | No file  | `9c91fc659ede`  |
| 829    | No file  | `9c91fc659ede`  |
| 822    | No file  | `9c91fc659ede`  |
| 814    | No file  | `9c91fc659ede`  |
| 805    | No file  | `9c91fc659ede`  |
| 794    | No file  | `9c91fc659ede`  |
| 787    | No file  | `9c91fc659ede`  |
| 780    | No file  | `9c91fc659ede`  |
| 771    | No file  | `9c91fc659ede`  |
| 760    | No file  | `9c91fc659ede`  |
| 748    | No file  | `9c91fc659ede`  |
| 741    | No file  | `9c91fc659ede`  |
| 736    | No file  | `9c91fc659ede`  |
| 731    | No file  | `9c91fc659ede`  |
| 723    | No file  | `9c91fc659ede`  |
| 711    | No file  | `9c91fc659ede`  |
| 707    | No file  | `9c91fc659ede`  |
| 697    | No file  | `9c91fc659ede`  |
| 689    | No file  | `9c91fc659ede`  |
| 683    | No file  | `9c91fc659ede`  |
| 678    | No file  | `9c91fc659ede`  |
| 670    | No file  | `9c91fc659ede`  |
| 661    | No file  | `9c91fc659ede`  |
| 656    | No file  | `9c91fc659ede`  |
| 652    | No file  | `9c91fc659ede`  |
| 643    | No file  | `9c91fc659ede`  |
| 637    | No file  | `9c91fc659ede`  |
| 630    | No file  | `9c91fc659ede`  |
| 627    | No file  | `9c91fc659ede`  |
| 621    | No file  | `9c91fc659ede`  |
| 617    | No file  | `9c91fc659ede`  |
| 615    | No file  | `9c91fc659ede`  |
| 606    | No file  | `9c91fc659ede`  |
| 599    | No file  | `9c91fc659ede`  |
| 592    | No file  | `9c91fc659ede`  |
| 586    | No file  | `9c91fc659ede`  |
| 577    | No file  | `9c91fc659ede`  |
| 569    | No file  | `9c91fc659ede`  |
| 561    | No file  | `9c91fc659ede`  |
| 554    | No file  | `9c91fc659ede`  |
| 542    | No file  | `9c91fc659ede`  |
| 532    | No file  | `9c91fc659ede`  |
| 531    | No file  | `9c91fc659ede`  |
| 526    | No file  | `9c91fc659ede`  |
| 521    | No file  | `9c91fc659ede`  |
| 517    | No file  | `9c91fc659ede`  |
| 510    | No file  | `9c91fc659ede`  |
| 508    | No file  | `9c91fc659ede`  |
| 504    | No file  | `9c91fc659ede`  |
| 497    | No file  | `9c91fc659ede`  |
| 491    | No file  | `9c91fc659ede`  |
| 485    | No file  | `9c91fc659ede`  |
| 478    | No file  | `9c91fc659ede`  |
| 472    | No file  | `9c91fc659ede`  |
| 466    | No file  | `9c91fc659ede`  |
| 457    | No file  | `9c91fc659ede`  |
| 452    | No file  | `9c91fc659ede`  |
| 449    | No file  | `9c91fc659ede`  |
| 435    | No file  | `9c91fc659ede`  |

<!-- versions:end -->

## Companion Files

None. The handler names the region with its LOC type 17 name from
`languagedata_*.loc` when it is loaded. The cutscene file stays a name:
the `.pas` cutscenes under `character/cutscene/` and the `.paseqfe`
sequences under `sequence/` have no handler.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field              | Notes                                         |
| ------------------- | -------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic              | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count          | Number of rows                                |
| `+0x08`             | Row[row_count] | rows               | See Row                                       |
| `rows+0x00`         | String Table   | string_table       | See String Table                              |
| `string_table+0x00` | u32            | string_table_start | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero               | `0`                                           |

### Row (27 bytes)

| Offset  | Type | Field                 | Notes                                                        |
| ------- | ---- | --------------------- | ------------------------------------------------------------ |
| `+0x00` | u16  | region_key            | `regioninfo.bss` region the cutscene belongs to (`890` Duvencrune Mountain, LOC type 17) |
| `+0x02` | u32  | file_name_hash        | ASCII key hash (lookup3, seed `0xC5EDE`) of `cutscene_file_name` without `.pas`; matches on every row |
| `+0x06` | u32  | cutscene_file_name    | Index into `strings`: the cutscene file with `.pas` (`CS_Tutorial_06_EternalWinter_0000.pas`); unique |
| `+0x0A` | u32  | start_condition       | Index into `strings`: the script that must hold for the cutscene to start; empty when none |
| `+0x0E` | u32  | start_execute         | Index into `strings`: the script run when the cutscene starts; empty on most rows |
| `+0x12` | u32  | end_execute           | Index into `strings`: the script run when the cutscene ends  |
| `+0x16` | u32  | skip_key              | `SkipKey`: unique per row, `2` to `288` with gaps on client 3482 |
| `+0x1A` | u8   | is_reserved_cut_scene | `ReservedCutScene`: `0` or `1`, see Open Questions           |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                       |
| ------- | ------------------ | ------------ | --------------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                                           |
| `+0x04` | pstr[string_count] | strings      | UTF-8 file names and scripts; one empty string serves every empty field     |

## Layout 1

The row has no `is_reserved_cut_scene`.

### Row (26 bytes)

| Offset  | Type | Field              | Notes                     |
| ------- | ---- | ------------------ | ------------------------- |
| `+0x00` | u16  | region_key         | As in Layout 2            |
| `+0x02` | u32  | file_name_hash     | As in Layout 2            |
| `+0x06` | u32  | cutscene_file_name | As in Layout 2            |
| `+0x0A` | u32  | start_condition    | As in Layout 2            |
| `+0x0E` | u32  | start_execute      | As in Layout 2            |
| `+0x12` | u32  | end_execute        | As in Layout 2            |
| `+0x16` | u32  | skip_key           | Unique per row, see Notes |

## Scripts

The three script fields hold calls joined by `;`. A `!` in front of a
call negates it, and `<or>` splits a condition into alternatives (6 rows).
Counts are rows using each call, client 3482.

| Field             | Calls (rows)                                                                                                                                   |
| ----------------- | ---------------------------------------------------------------------------------------------------------------------------------------------- |
| `start_condition` | `clearquest` (123), `progressquest` (108), `checkposition` (90), `checkquestcondition` (69), `checkinstancefieldmapkey` (27), `checkreservedplaynewcutscene` (16), `isContentsGroupOpen` (13), `checkclass` (4), `getlevel` (1) |
| `start_execute`   | `acceptquest` (7), `executeonlypartyleaderskip` (3)                                                                                             |
| `end_execute`     | `setPosition` (153), `completequestcondition` (67), `acceptquest` (38), `pushitem` (22), `executereserveplaynewcutscene` (19), `completequest` (6), `executeaicall` (3) |

`checkposition(x, y, z, radius)` takes world coordinates and a radius in
the same units (`500` in 51 of the 90 calls, `300` to `10000` in the rest);
`setPosition(x, y, z, angle)` moves the player when the cutscene ends.
`executereserveplaynewcutscene` in one row's `end_execute` and
`checkreservedplaynewcutscene` in another's `start_condition` chain
cutscenes.

On client 3482 the 185 rows cover 63 regions. `start_condition` is empty
on 68 rows, `start_execute` on 175 and `end_execute` on 1. The file names
group by story: `AbyssEntranceS1` (34), `EternalWinter` (33), `AbyssOneS1`
(31), `AbyssActiveS1` (19), `ReBalenos` (18), `AbyssTerritoryS1` (16),
`Yolunakea` (15), `Tutorial` (7) and 10 more.

## Field Names

`region_key`, `cutscene_file_name`, `start_condition`, `start_execute` and
`end_execute` are the `RegionKey`, `CutsceneFileName`, `StartCondition`,
`StartExecute` and `EndExecute` columns of the `CutsceneBeginningLocationInfo`
sheet in the version 1784 server datasheets. The sheet's 10 rows match the 10
rows of that client's `newcutscenedatatable.bss` in every column. 9 of the 10
file names are in client 3482's file; the region matches on 8 of them and all
four text columns on 4; the other 5 check and grant other quest steps now
(`CS_Tutorial_01_EternalWinter_0000` added `isContentsGroupOpen(0,8)` and checks
on four more quests). The sheet stores the file name without `.pas`; both
clients' files add it. The sheet's `#RegionName` note column names each start
place (`드벤크룬 산 : 깨어났을 때`, Duvencrune Mountain: on waking up). `file_name_hash`
is not a sheet column; the hash matches the name on all 185 rows of client 3482.

`skip_key` and `is_reserved_cut_scene` are the columns `SkipKey` and
`ReservedCutScene` of the same sheet in a set of server sheets from about client
2052. All 155 of its rows find a row of client 2052 by `SkipKey`, 154 with the same
region and 152 with the same file name. `ReservedCutScene` equals the flag on 144.
The other 11 are `1` in the file and empty in the sheet, which fits a sheet a few
clients older than the file.

## Notes

- Client 1784 has no `sequencedatatable.bss`. Its
  `newcutscenedatatable.bss` holds the sheet's rows as 22-byte rows: the
  fields up to `end_execute`. The test clients have
  `sequencedatatable.bss` in its place from client 1927, with 26-byte rows
  (Layout 1, `skip_key` added) up to client 2005 and 27-byte rows
  (`is_reserved_cut_scene` added) from client 2011.
- `skip_key` keeps its number per file name across clients: the 61
  names client 1927 shares with client 3482 all have the same number, and
  142 of the 143 client 2011 shares
  (`CS_AbyssEntranceS1_53_LightScattering_00` moved from `191` to `242`).
- On client 3482, 114 of the file names are both a `character/cutscene/`
  `.pas` and a `sequence/` `.paseqfe` file of the same name (lower case),
  the other 71 only a `.pas`.
- Rows are in no key order: the file opens with
  `CS_Tutorial_06_EternalWinter_0000` (`skip_key` `7`), then
  `CS_EternalWinter_50_RabreDDuk6_0000` (`43`).

## Open Questions

### What the Client Does With a Reserved Cutscene

`is_reserved_cut_scene` is `1` on 40 rows of client 3482: all 34 `AbyssEntranceS1`
cutscenes and 6 of the 31 `AbyssOneS1` ones. 33 of the 40 have no start condition,
but 35 `0` rows have none either. The calls `executereserveplaynewcutscene` and
`checkreservedplaynewcutscene` may belong to it.
