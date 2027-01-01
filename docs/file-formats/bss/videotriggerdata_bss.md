# `videotriggerdata.bss` Format

## Purpose

Where a video plays when the player walks into an area, and the scripts
it runs. Each row names one video (`Intro`, `PEDU2_C6A`) and, from client
3537 on, its folder (`Edania2`), a world position and radius, a start
condition (quest state checks, `getlevel`, `checkwoman`), the scripts the
client runs when the video starts and ends (`acceptquest`,
`completequest`, `setPosition`, `PushItem`) and the contents group that
must be open. It is a PABR table of 49-byte rows (45 up to client 3483)
whose text sits in the string table. The rows have the shape of the
[`sequencetriggerdata.bss`](sequencetriggerdata_bss.md) rows, with a
video in place of the sequence.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------------- | ----- | ------- | --------- |
| 3      | 3537 and later | `videotriggerdata.bss` | 1,712 | 6 Row   | 49        |
| 2      | 3458 to 3483   | `videotriggerdata.bss` | 1,676 | 6 Row   | 45        |
| 1      | 3454           | `videotriggerdata.bss` | 1,507 | 5 Row   | 44        |

| Layout | File                   | Known            | Unknown    |
| ------ | ---------------------- | ---------------- | ---------- |
| 3      | `videotriggerdata.bss` | 1,706 B (99.6%)  | 6 B (0.4%) |
| 2      | `videotriggerdata.bss` | 1,670 B (99.6%)  | 6 B (0.4%) |
| 1      | `videotriggerdata.bss` | 1,507 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `1c8ff660070c`  |
| 3561   | Layout 3 | `1c8ff660070c`  |
| 3537   | Layout 3 | `1c8ff660070c`  |
| 3483   | Layout 2 | `1c8ff660070c`  |
| 3482   | Layout 2 | `1c8ff660070c`  |
| 3474   | Layout 2 | `1c8ff660070c`  |
| 3473   | Layout 2 | `1c8ff660070c`  |
| 3464   | Layout 2 | `1c8ff660070c`  |
| 3458   | Layout 2 | `1c8ff660070c`  |
| 3454   | Layout 1 | `1c8ff660070c`  |
| 3444   | No file  | `1c8ff660070c`  |
| 3435   | No file  | `1c8ff660070c`  |
| 3426   | No file  | `1c8ff660070c`  |
| 3418   | No file  | `1c8ff660070c`  |
| 3412   | No file  | `1c8ff660070c`  |
| 3402   | No file  | `1c8ff660070c`  |
| 3396   | No file  | `1c8ff660070c`  |
| 3387   | No file  | `1c8ff660070c`  |
| 3381   | No file  | `1c8ff660070c`  |
| 3373   | No file  | `1c8ff660070c`  |
| 3364   | No file  | `1c8ff660070c`  |
| 3356   | No file  | `1c8ff660070c`  |
| 3349   | No file  | `1c8ff660070c`  |
| 3342   | No file  | `1c8ff660070c`  |
| 3335   | No file  | `1c8ff660070c`  |
| 3326   | No file  | `1c8ff660070c`  |
| 3321   | No file  | `1c8ff660070c`  |
| 3314   | No file  | `1c8ff660070c`  |
| 3303   | No file  | `1c8ff660070c`  |
| 3302   | No file  | `1c8ff660070c`  |
| 3293   | No file  | `1c8ff660070c`  |
| 3283   | No file  | `1c8ff660070c`  |
| 3275   | No file  | `1c8ff660070c`  |
| 3267   | No file  | `1c8ff660070c`  |
| 3258   | No file  | `1c8ff660070c`  |
| 3251   | No file  | `1c8ff660070c`  |
| 3242   | No file  | `1c8ff660070c`  |
| 3235   | No file  | `1c8ff660070c`  |
| 3229   | No file  | `1c8ff660070c`  |
| 3212   | No file  | `1c8ff660070c`  |
| 3203   | No file  | `1c8ff660070c`  |
| 3193   | No file  | `1c8ff660070c`  |
| 3186   | No file  | `1c8ff660070c`  |
| 3177   | No file  | `1c8ff660070c`  |
| 3169   | No file  | `1c8ff660070c`  |
| 3158   | No file  | `1c8ff660070c`  |
| 3151   | No file  | `1c8ff660070c`  |
| 3144   | No file  | `1c8ff660070c`  |
| 3133   | No file  | `1c8ff660070c`  |
| 3125   | No file  | `1c8ff660070c`  |
| 3118   | No file  | `1c8ff660070c`  |
| 3111   | No file  | `1c8ff660070c`  |
| 3103   | No file  | `1c8ff660070c`  |
| 3095   | No file  | `1c8ff660070c`  |
| 3086   | No file  | `1c8ff660070c`  |
| 3072   | No file  | `1c8ff660070c`  |
| 3062   | No file  | `1c8ff660070c`  |
| 3052   | No file  | `1c8ff660070c`  |
| 3045   | No file  | `1c8ff660070c`  |
| 3037   | No file  | `1c8ff660070c`  |
| 3030   | No file  | `1c8ff660070c`  |
| 3021   | No file  | `1c8ff660070c`  |
| 3012   | No file  | `1c8ff660070c`  |
| 3002   | No file  | `1c8ff660070c`  |
| 2995   | No file  | `1c8ff660070c`  |
| 2987   | No file  | `1c8ff660070c`  |
| 2978   | No file  | `1c8ff660070c`  |
| 2970   | No file  | `1c8ff660070c`  |
| 2959   | No file  | `1c8ff660070c`  |
| 2951   | No file  | `1c8ff660070c`  |
| 2942   | No file  | `1c8ff660070c`  |
| 2935   | No file  | `1c8ff660070c`  |
| 2932   | No file  | `1c8ff660070c`  |
| 2923   | No file  | `1c8ff660070c`  |
| 2919   | No file  | `1c8ff660070c`  |
| 2907   | No file  | `1c8ff660070c`  |
| 2900   | No file  | `1c8ff660070c`  |
| 2891   | No file  | `1c8ff660070c`  |
| 2882   | No file  | `1c8ff660070c`  |
| 2872   | No file  | `1c8ff660070c`  |
| 2863   | No file  | `1c8ff660070c`  |
| 2855   | No file  | `1c8ff660070c`  |
| 2849   | No file  | `1c8ff660070c`  |
| 2844   | No file  | `1c8ff660070c`  |
| 2834   | No file  | `1c8ff660070c`  |
| 2825   | No file  | `1c8ff660070c`  |
| 2819   | No file  | `1c8ff660070c`  |
| 2811   | No file  | `1c8ff660070c`  |
| 2803   | No file  | `1c8ff660070c`  |
| 2794   | No file  | `1c8ff660070c`  |
| 2783   | No file  | `1c8ff660070c`  |
| 2774   | No file  | `1c8ff660070c`  |
| 2765   | No file  | `1c8ff660070c`  |
| 2756   | No file  | `1c8ff660070c`  |
| 2750   | No file  | `1c8ff660070c`  |
| 2743   | No file  | `1c8ff660070c`  |
| 2736   | No file  | `1c8ff660070c`  |
| 2726   | No file  | `1c8ff660070c`  |
| 2717   | No file  | `1c8ff660070c`  |
| 2709   | No file  | `1c8ff660070c`  |
| 2703   | No file  | `1c8ff660070c`  |
| 2695   | No file  | `1c8ff660070c`  |
| 2684   | No file  | `1c8ff660070c`  |
| 2672   | No file  | `1c8ff660070c`  |
| 2665   | No file  | `1c8ff660070c`  |
| 2657   | No file  | `1c8ff660070c`  |
| 2649   | No file  | `1c8ff660070c`  |
| 2644   | No file  | `1c8ff660070c`  |
| 2637   | No file  | `1c8ff660070c`  |
| 2629   | No file  | `1c8ff660070c`  |
| 2619   | No file  | `1c8ff660070c`  |
| 2612   | No file  | `1c8ff660070c`  |
| 2606   | No file  | `1c8ff660070c`  |
| 2602   | No file  | `1c8ff660070c`  |
| 2601   | No file  | `1c8ff660070c`  |
| 2592   | No file  | `1c8ff660070c`  |
| 2583   | No file  | `1c8ff660070c`  |
| 2575   | No file  | `1c8ff660070c`  |
| 2567   | No file  | `1c8ff660070c`  |
| 2560   | No file  | `1c8ff660070c`  |
| 2553   | No file  | `1c8ff660070c`  |
| 2545   | No file  | `1c8ff660070c`  |
| 2538   | No file  | `1c8ff660070c`  |
| 2529   | No file  | `1c8ff660070c`  |
| 2519   | No file  | `1c8ff660070c`  |
| 2513   | No file  | `1c8ff660070c`  |
| 2510   | No file  | `1c8ff660070c`  |
| 2507   | No file  | `1c8ff660070c`  |
| 2503   | No file  | `1c8ff660070c`  |
| 2498   | No file  | `1c8ff660070c`  |
| 2492   | No file  | `1c8ff660070c`  |
| 2487   | No file  | `1c8ff660070c`  |
| 2480   | No file  | `1c8ff660070c`  |
| 2474   | No file  | `1c8ff660070c`  |
| 2468   | No file  | `1c8ff660070c`  |
| 2460   | No file  | `1c8ff660070c`  |
| 2453   | No file  | `1c8ff660070c`  |
| 2444   | No file  | `1c8ff660070c`  |
| 2438   | No file  | `1c8ff660070c`  |
| 2434   | No file  | `1c8ff660070c`  |
| 2429   | No file  | `1c8ff660070c`  |
| 2421   | No file  | `1c8ff660070c`  |
| 2414   | No file  | `1c8ff660070c`  |
| 2407   | No file  | `1c8ff660070c`  |
| 2401   | No file  | `1c8ff660070c`  |
| 2397   | No file  | `1c8ff660070c`  |
| 2393   | No file  | `1c8ff660070c`  |
| 2384   | No file  | `1c8ff660070c`  |
| 2378   | No file  | `1c8ff660070c`  |
| 2372   | No file  | `1c8ff660070c`  |
| 2358   | No file  | `1c8ff660070c`  |
| 2352   | No file  | `1c8ff660070c`  |
| 2347   | No file  | `1c8ff660070c`  |
| 2343   | No file  | `1c8ff660070c`  |
| 2335   | No file  | `1c8ff660070c`  |
| 2327   | No file  | `1c8ff660070c`  |
| 2324   | No file  | `1c8ff660070c`  |
| 2319   | No file  | `1c8ff660070c`  |
| 2313   | No file  | `1c8ff660070c`  |
| 2308   | No file  | `1c8ff660070c`  |
| 2302   | No file  | `1c8ff660070c`  |
| 2295   | No file  | `1c8ff660070c`  |
| 2290   | No file  | `1c8ff660070c`  |
| 2284   | No file  | `1c8ff660070c`  |
| 2276   | No file  | `1c8ff660070c`  |
| 2269   | No file  | `1c8ff660070c`  |
| 2259   | No file  | `1c8ff660070c`  |
| 2250   | No file  | `1c8ff660070c`  |
| 2243   | No file  | `1c8ff660070c`  |
| 2235   | No file  | `1c8ff660070c`  |
| 2229   | No file  | `1c8ff660070c`  |
| 2224   | No file  | `1c8ff660070c`  |
| 2218   | No file  | `1c8ff660070c`  |
| 2215   | No file  | `1c8ff660070c`  |
| 2207   | No file  | `1c8ff660070c`  |
| 2203   | No file  | `1c8ff660070c`  |
| 2196   | No file  | `1c8ff660070c`  |
| 2192   | No file  | `1c8ff660070c`  |
| 2189   | No file  | `1c8ff660070c`  |
| 2183   | No file  | `1c8ff660070c`  |
| 2179   | No file  | `1c8ff660070c`  |
| 2171   | No file  | `1c8ff660070c`  |
| 2163   | No file  | `1c8ff660070c`  |
| 2156   | No file  | `1c8ff660070c`  |
| 2151   | No file  | `1c8ff660070c`  |
| 2147   | No file  | `1c8ff660070c`  |
| 2142   | No file  | `1c8ff660070c`  |
| 2138   | No file  | `1c8ff660070c`  |
| 2134   | No file  | `1c8ff660070c`  |
| 2130   | No file  | `1c8ff660070c`  |
| 2122   | No file  | `1c8ff660070c`  |
| 2107   | No file  | `1c8ff660070c`  |
| 2098   | No file  | `1c8ff660070c`  |
| 2089   | No file  | `1c8ff660070c`  |
| 2081   | No file  | `1c8ff660070c`  |
| 2073   | No file  | `1c8ff660070c`  |
| 2067   | No file  | `1c8ff660070c`  |
| 2063   | No file  | `1c8ff660070c`  |
| 2059   | No file  | `1c8ff660070c`  |
| 2052   | No file  | `1c8ff660070c`  |
| 2044   | No file  | `1c8ff660070c`  |
| 2039   | No file  | `1c8ff660070c`  |
| 2032   | No file  | `1c8ff660070c`  |
| 2025   | No file  | `1c8ff660070c`  |
| 2011   | No file  | `1c8ff660070c`  |
| 2005   | No file  | `1c8ff660070c`  |
| 2000   | No file  | `1c8ff660070c`  |
| 1996   | No file  | `1c8ff660070c`  |
| 1991   | No file  | `1c8ff660070c`  |
| 1985   | No file  | `1c8ff660070c`  |
| 1980   | No file  | `1c8ff660070c`  |
| 1969   | No file  | `1c8ff660070c`  |
| 1964   | No file  | `1c8ff660070c`  |
| 1958   | No file  | `1c8ff660070c`  |
| 1950   | No file  | `1c8ff660070c`  |
| 1945   | No file  | `1c8ff660070c`  |
| 1937   | No file  | `1c8ff660070c`  |
| 1933   | No file  | `1c8ff660070c`  |
| 1927   | No file  | `1c8ff660070c`  |
| 1921   | No file  | `1c8ff660070c`  |
| 1914   | No file  | `1c8ff660070c`  |
| 1908   | No file  | `1c8ff660070c`  |
| 1897   | No file  | `1c8ff660070c`  |
| 1892   | No file  | `1c8ff660070c`  |
| 1886   | No file  | `1c8ff660070c`  |
| 1881   | No file  | `1c8ff660070c`  |
| 1871   | No file  | `1c8ff660070c`  |
| 1866   | No file  | `1c8ff660070c`  |
| 1862   | No file  | `1c8ff660070c`  |
| 1854   | No file  | `1c8ff660070c`  |
| 1846   | No file  | `1c8ff660070c`  |
| 1838   | No file  | `1c8ff660070c`  |
| 1832   | No file  | `1c8ff660070c`  |
| 1826   | No file  | `1c8ff660070c`  |
| 1822   | No file  | `1c8ff660070c`  |
| 1818   | No file  | `1c8ff660070c`  |
| 1804   | No file  | `1c8ff660070c`  |
| 1794   | No file  | `1c8ff660070c`  |
| 1790   | No file  | `1c8ff660070c`  |
| 1784   | No file  | `1c8ff660070c`  |
| 1774   | No file  | `1c8ff660070c`  |
| 1771   | No file  | `1c8ff660070c`  |
| 1762   | No file  | `1c8ff660070c`  |
| 1759   | No file  | `1c8ff660070c`  |
| 1754   | No file  | `1c8ff660070c`  |
| 1749   | No file  | `1c8ff660070c`  |
| 1743   | No file  | `1c8ff660070c`  |
| 1737   | No file  | `1c8ff660070c`  |
| 1731   | No file  | `1c8ff660070c`  |
| 1725   | No file  | `1c8ff660070c`  |
| 1717   | No file  | `1c8ff660070c`  |
| 1710   | No file  | `1c8ff660070c`  |
| 1704   | No file  | `1c8ff660070c`  |
| 1698   | No file  | `1c8ff660070c`  |
| 1690   | No file  | `1c8ff660070c`  |
| 1685   | No file  | `1c8ff660070c`  |
| 1680   | No file  | `1c8ff660070c`  |
| 1674   | No file  | `1c8ff660070c`  |
| 1668   | No file  | `1c8ff660070c`  |
| 1659   | No file  | `1c8ff660070c`  |
| 1649   | No file  | `1c8ff660070c`  |
| 1642   | No file  | `1c8ff660070c`  |
| 1636   | No file  | `1c8ff660070c`  |
| 1628   | No file  | `1c8ff660070c`  |
| 1622   | No file  | `1c8ff660070c`  |
| 1614   | No file  | `1c8ff660070c`  |
| 1608   | No file  | `1c8ff660070c`  |
| 1602   | No file  | `1c8ff660070c`  |
| 1598   | No file  | `1c8ff660070c`  |
| 1594   | No file  | `1c8ff660070c`  |
| 1590   | No file  | `1c8ff660070c`  |
| 1587   | No file  | `1c8ff660070c`  |
| 1584   | No file  | `1c8ff660070c`  |
| 1579   | No file  | `1c8ff660070c`  |
| 1572   | No file  | `1c8ff660070c`  |
| 1565   | No file  | `1c8ff660070c`  |
| 1559   | No file  | `1c8ff660070c`  |
| 1554   | No file  | `1c8ff660070c`  |
| 1547   | No file  | `1c8ff660070c`  |
| 1537   | No file  | `1c8ff660070c`  |
| 1529   | No file  | `1c8ff660070c`  |
| 1524   | No file  | `1c8ff660070c`  |
| 1519   | No file  | `1c8ff660070c`  |
| 1509   | No file  | `1c8ff660070c`  |
| 1506   | No file  | `1c8ff660070c`  |
| 1504   | No file  | `1c8ff660070c`  |
| 1500   | No file  | `1c8ff660070c`  |
| 1493   | No file  | `1c8ff660070c`  |
| 1489   | No file  | `1c8ff660070c`  |
| 1485   | No file  | `1c8ff660070c`  |
| 1481   | No file  | `1c8ff660070c`  |
| 1474   | No file  | `1c8ff660070c`  |
| 1466   | No file  | `1c8ff660070c`  |
| 1462   | No file  | `1c8ff660070c`  |
| 1459   | No file  | `1c8ff660070c`  |
| 1453   | No file  | `1c8ff660070c`  |
| 1450   | No file  | `1c8ff660070c`  |
| 1445   | No file  | `1c8ff660070c`  |
| 1439   | No file  | `1c8ff660070c`  |
| 1433   | No file  | `1c8ff660070c`  |
| 1430   | No file  | `1c8ff660070c`  |
| 1426   | No file  | `1c8ff660070c`  |
| 1421   | No file  | `1c8ff660070c`  |
| 1417   | No file  | `1c8ff660070c`  |
| 1416   | No file  | `1c8ff660070c`  |
| 1409   | No file  | `1c8ff660070c`  |
| 1405   | No file  | `1c8ff660070c`  |
| 1401   | No file  | `1c8ff660070c`  |
| 1396   | No file  | `1c8ff660070c`  |
| 1391   | No file  | `1c8ff660070c`  |
| 1390   | No file  | `1c8ff660070c`  |
| 1386   | No file  | `1c8ff660070c`  |
| 1381   | No file  | `1c8ff660070c`  |
| 1379   | No file  | `1c8ff660070c`  |
| 1372   | No file  | `1c8ff660070c`  |
| 1366   | No file  | `1c8ff660070c`  |
| 1364   | No file  | `1c8ff660070c`  |
| 1363   | No file  | `1c8ff660070c`  |
| 1360   | No file  | `1c8ff660070c`  |
| 1358   | No file  | `1c8ff660070c`  |
| 1355   | No file  | `1c8ff660070c`  |
| 1351   | No file  | `1c8ff660070c`  |
| 1348   | No file  | `1c8ff660070c`  |
| 1346   | No file  | `1c8ff660070c`  |
| 1341   | No file  | `1c8ff660070c`  |
| 1340   | No file  | `1c8ff660070c`  |
| 1338   | No file  | `1c8ff660070c`  |
| 1335   | No file  | `1c8ff660070c`  |
| 1333   | No file  | `1c8ff660070c`  |
| 1329   | No file  | `1c8ff660070c`  |
| 1327   | No file  | `1c8ff660070c`  |
| 1324   | No file  | `1c8ff660070c`  |
| 1321   | No file  | `1c8ff660070c`  |
| 1319   | No file  | `1c8ff660070c`  |
| 1318   | No file  | `1c8ff660070c`  |
| 1316   | No file  | `1c8ff660070c`  |
| 1313   | No file  | `1c8ff660070c`  |
| 1311   | No file  | `1c8ff660070c`  |
| 1309   | No file  | `1c8ff660070c`  |
| 1304   | No file  | `1c8ff660070c`  |
| 1292   | No file  | `1c8ff660070c`  |
| 1286   | No file  | `1c8ff660070c`  |
| 1280   | No file  | `1c8ff660070c`  |
| 1276   | No file  | `1c8ff660070c`  |
| 1267   | No file  | `1c8ff660070c`  |
| 1261   | No file  | `1c8ff660070c`  |
| 1256   | No file  | `1c8ff660070c`  |
| 1250   | No file  | `1c8ff660070c`  |
| 1246   | No file  | `1c8ff660070c`  |
| 1239   | No file  | `1c8ff660070c`  |
| 1230   | No file  | `1c8ff660070c`  |
| 1226   | No file  | `1c8ff660070c`  |
| 1220   | No file  | `1c8ff660070c`  |
| 1217   | No file  | `1c8ff660070c`  |
| 1211   | No file  | `1c8ff660070c`  |
| 1210   | No file  | `1c8ff660070c`  |
| 1208   | No file  | `1c8ff660070c`  |
| 1203   | No file  | `1c8ff660070c`  |
| 1197   | No file  | `1c8ff660070c`  |
| 1194   | No file  | `1c8ff660070c`  |
| 1192   | No file  | `1c8ff660070c`  |
| 1187   | No file  | `1c8ff660070c`  |
| 1183   | No file  | `1c8ff660070c`  |
| 1177   | No file  | `1c8ff660070c`  |
| 1173   | No file  | `1c8ff660070c`  |
| 1167   | No file  | `1c8ff660070c`  |
| 1164   | No file  | `1c8ff660070c`  |
| 1156   | No file  | `1c8ff660070c`  |
| 1149   | No file  | `1c8ff660070c`  |
| 1144   | No file  | `1c8ff660070c`  |
| 1137   | No file  | `1c8ff660070c`  |
| 1132   | No file  | `1c8ff660070c`  |
| 1127   | No file  | `1c8ff660070c`  |
| 1122   | No file  | `1c8ff660070c`  |
| 1118   | No file  | `1c8ff660070c`  |
| 1114   | No file  | `1c8ff660070c`  |
| 1109   | No file  | `1c8ff660070c`  |
| 1102   | No file  | `1c8ff660070c`  |
| 1096   | No file  | `1c8ff660070c`  |
| 1088   | No file  | `1c8ff660070c`  |
| 1081   | No file  | `1c8ff660070c`  |
| 1076   | No file  | `1c8ff660070c`  |
| 1069   | No file  | `1c8ff660070c`  |
| 1064   | No file  | `1c8ff660070c`  |
| 1058   | No file  | `1c8ff660070c`  |
| 1051   | No file  | `1c8ff660070c`  |
| 1044   | No file  | `1c8ff660070c`  |
| 1036   | No file  | `1c8ff660070c`  |
| 1026   | No file  | `1c8ff660070c`  |
| 1016   | No file  | `1c8ff660070c`  |
| 1009   | No file  | `1c8ff660070c`  |
| 1005   | No file  | `1c8ff660070c`  |
| 1000   | No file  | `1c8ff660070c`  |
| 998    | No file  | `1c8ff660070c`  |
| 990    | No file  | `1c8ff660070c`  |
| 979    | No file  | `1c8ff660070c`  |
| 972    | No file  | `1c8ff660070c`  |
| 963    | No file  | `1c8ff660070c`  |
| 955    | No file  | `1c8ff660070c`  |
| 946    | No file  | `1c8ff660070c`  |
| 938    | No file  | `1c8ff660070c`  |
| 927    | No file  | `1c8ff660070c`  |
| 911    | No file  | `1c8ff660070c`  |
| 904    | No file  | `1c8ff660070c`  |
| 899    | No file  | `1c8ff660070c`  |
| 894    | No file  | `1c8ff660070c`  |
| 885    | No file  | `1c8ff660070c`  |
| 879    | No file  | `1c8ff660070c`  |
| 872    | No file  | `1c8ff660070c`  |
| 864    | No file  | `1c8ff660070c`  |
| 855    | No file  | `1c8ff660070c`  |
| 853    | No file  | `1c8ff660070c`  |
| 845    | No file  | `1c8ff660070c`  |
| 837    | No file  | `1c8ff660070c`  |
| 829    | No file  | `1c8ff660070c`  |
| 822    | No file  | `1c8ff660070c`  |
| 814    | No file  | `1c8ff660070c`  |
| 805    | No file  | `1c8ff660070c`  |
| 794    | No file  | `1c8ff660070c`  |
| 787    | No file  | `1c8ff660070c`  |
| 780    | No file  | `1c8ff660070c`  |
| 771    | No file  | `1c8ff660070c`  |
| 760    | No file  | `1c8ff660070c`  |
| 748    | No file  | `1c8ff660070c`  |
| 741    | No file  | `1c8ff660070c`  |
| 736    | No file  | `1c8ff660070c`  |
| 731    | No file  | `1c8ff660070c`  |
| 723    | No file  | `1c8ff660070c`  |
| 711    | No file  | `1c8ff660070c`  |
| 707    | No file  | `1c8ff660070c`  |
| 697    | No file  | `1c8ff660070c`  |
| 689    | No file  | `1c8ff660070c`  |
| 683    | No file  | `1c8ff660070c`  |
| 678    | No file  | `1c8ff660070c`  |
| 670    | No file  | `1c8ff660070c`  |
| 661    | No file  | `1c8ff660070c`  |
| 656    | No file  | `1c8ff660070c`  |
| 652    | No file  | `1c8ff660070c`  |
| 643    | No file  | `1c8ff660070c`  |
| 637    | No file  | `1c8ff660070c`  |
| 630    | No file  | `1c8ff660070c`  |
| 627    | No file  | `1c8ff660070c`  |
| 621    | No file  | `1c8ff660070c`  |
| 617    | No file  | `1c8ff660070c`  |
| 615    | No file  | `1c8ff660070c`  |
| 606    | No file  | `1c8ff660070c`  |
| 599    | No file  | `1c8ff660070c`  |
| 592    | No file  | `1c8ff660070c`  |
| 586    | No file  | `1c8ff660070c`  |
| 577    | No file  | `1c8ff660070c`  |
| 569    | No file  | `1c8ff660070c`  |
| 561    | No file  | `1c8ff660070c`  |
| 554    | No file  | `1c8ff660070c`  |
| 542    | No file  | `1c8ff660070c`  |
| 532    | No file  | `1c8ff660070c`  |
| 531    | No file  | `1c8ff660070c`  |
| 526    | No file  | `1c8ff660070c`  |
| 521    | No file  | `1c8ff660070c`  |
| 517    | No file  | `1c8ff660070c`  |
| 510    | No file  | `1c8ff660070c`  |
| 508    | No file  | `1c8ff660070c`  |
| 504    | No file  | `1c8ff660070c`  |
| 497    | No file  | `1c8ff660070c`  |
| 491    | No file  | `1c8ff660070c`  |
| 485    | No file  | `1c8ff660070c`  |
| 478    | No file  | `1c8ff660070c`  |
| 472    | No file  | `1c8ff660070c`  |
| 466    | No file  | `1c8ff660070c`  |
| 457    | No file  | `1c8ff660070c`  |
| 452    | No file  | `1c8ff660070c`  |
| 449    | No file  | `1c8ff660070c`  |
| 435    | No file  | `1c8ff660070c`  |

<!-- versions:end -->

## Companion Files

None. The video stays a name: the `.bk2` videos under `ui_movie/` have no
handler.

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset              | Type           | Field              | Notes                                         |
| ------------------- | -------------- | ------------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic              | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count          | Number of rows                                |
| `+0x08`             | Row[row_count] | rows               | See Row                                       |
| `rows+0x00`         | String Table   | string_table       | See String Table                              |
| `string_table+0x00` | u32            | string_table_start | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero               | `0`                                           |

### Row (49 bytes)

| Offset  | Type   | Field               | Notes                                                                                                     |
| ------- | ------ | ------------------- | --------------------------------------------------------------------------------------------------------- |
| `+0x00` | u32    | video_name_hash     | ASCII key hash (lookup3, seed `0xC5EDE`) of `video_name`; matches on every row                            |
| `+0x04` | u32    | video_name          | Index into `strings`: the video, `Intro` for `ui_movie/pc/intro/intro.bk2`, `PEDU2_C6A` for `ui_movie/pc/edania2/pedu2_c6a.bk2` |
| `+0x08` | u32    | folder              | Index into `strings`: the folder of the video under `ui_movie/pc/`, `Intro` and `Edania2` on client 3537  |
| `+0x0C` | u32    | start_condition     | Index into `strings`: the script that must hold for the video to start                                    |
| `+0x10` | u32    | start_execute       | Index into `strings`: the script run when the video starts; empty when none                               |
| `+0x14` | u32    | end_execute         | Index into `strings`: the script run when the video ends                                                  |
| `+0x18` | f32[3] | position            | World x, y, z of the trigger area                                                                         |
| `+0x24` | u32    | video_name_hash_dup | Same value as `video_name_hash` on every row                                                              |
| `+0x28` | f32    | radius              | Radius of the trigger area around `position`, in world units (`1100` to `3020` on client 3482)                           |
| `+0x2C` | u32    | contents_group_open | Index into `strings`: the contents group key as decimal text (`9`, `2186`)                                |
| `+0x30` | u8     | unknown_30          | `0` or `1`; see Open Questions                                                                            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                     |
| ------- | ------------------ | ------------ | ------------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                                         |
| `+0x04` | pstr[string_count] | strings      | UTF-8 names, scripts and keys; one empty string serves every empty field  |

## Layout 2

The row has no `folder`. The six rows of client 3482 hold the same values
on client 3537 in every other field. Clients 3458 to 3474 store the folder in
front of `video_name` (`Edania2/PEDU2_C6A`), and `video_name_hash` is the hash
of that text. Clients 3482 and 3483 store the name alone. The handler shows the
folder of clients 3454 to 3474 in its Folder column.

### Row (45 bytes)

| Offset  | Type   | Field               | Notes |
| ------- | ------ | ------------------- | ----- |
| `+0x00` | u32    | video_name_hash     |       |
| `+0x04` | u32    | video_name          |       |
| `+0x08` | u32    | start_condition     |       |
| `+0x0C` | u32    | start_execute       |       |
| `+0x10` | u32    | end_execute         |       |
| `+0x14` | f32[3] | position            |       |
| `+0x20` | u32    | video_name_hash_dup |       |
| `+0x24` | f32    | radius              |       |
| `+0x28` | u32    | contents_group_open |       |
| `+0x2C` | u8     | unknown_30          |       |

## Layout 1

The row has no `unknown_30`.

### Row (44 bytes)

| Offset  | Type   | Field               | Notes                                                        |
| ------- | ------ | ------------------- | ------------------------------------------------------------ |
| `+0x00` | u32    | video_name_hash     | As in Layout 2                                               |
| `+0x04` | u32    | video_name          | As in Layout 2 on client 3458, with the folder in front (`Intro/Intro`) |
| `+0x08` | u32    | start_condition     | As in Layout 2                                               |
| `+0x0C` | u32    | start_execute       | As in Layout 2                                               |
| `+0x10` | u32    | end_execute         | As in Layout 2                                               |
| `+0x14` | f32[3] | position            | As in Layout 2                                               |
| `+0x20` | u32    | video_name_hash_dup | As in Layout 2                                               |
| `+0x24` | f32    | radius              | As in Layout 2                                               |
| `+0x28` | u32    | contents_group_open | As in Layout 2                                               |

## Rows

On client 3482 the file has 6 rows: `Intro` (contents group `9`,
`unknown_30` `0`) and the five Edania videos `PEDU2_C6A`, `PEDU2_C6B`,
`PEDU2_C6C`, `PEDU2_C6C_F` and `PEDU2_C6D` (contents group `2186`,
`unknown_30` `1`). `PEDU2_C6C` and `PEDU2_C6C_F` share quest step
`9306,30` and split on `!checkwoman()` and `checkwoman()`, a male and a
female cut of one video.

## Field Names

No sheet of the version 1784 server datasheets holds the table, and client
1784 has no `videotriggerdata.bss`. The script fields and the trigger area
take their names from the
[`sequencetriggerdata.bss`](sequencetriggerdata_bss.md) row, whose source
XML names them: `StartCondition`, `StartExecute`, `EndExecute`, `Position`,
`Radius` and `ContentsGroupOpen`, and that row also stores a copy of its
name hash before the radius. The values agree: the 157 `PEDU2` sequences of
`sequencetriggerdata.bss` all have contents group `2186`, as the five
`PEDU2` videos do, and 149 sequences have `9`, as `Intro` does (client
3482). `folder` takes the name of the `sequencetriggerdata.bss` field that
holds a sequence's folder: on client 3537 it is `Intro` for the `Intro`
video and `Edania2` for the five `PEDU2` videos, the folders of their `.bk2`
files under `ui_movie/pc/`, and clients 3454 to 3474 wrote the same folder in
front of the name (`Intro/Intro`).

## Notes

- `FromClient_PlayDialogVideo()` in `panel_dialogmovie.luac` plays a video
  path with `.bk2` added (`.webm` on console) and its `.srt` subtitles;
  `CloseDialogMovie()` calls `ToClient_onEndVideoTriggerEvent()`, the end
  of a video trigger.
- `9` and `2186` are contents group keys, not region keys: region `9` is
  Western Guard Camp, and `regioninfo.bss` has no region `2186`.

## Open Questions

### What `unknown_30` Marks

`1` on the five `PEDU2` rows and `0` on `Intro` (clients 3482 and 3537). The six
rows show no pattern beyond that split, and no Lua getter reads the
table, so the byte cannot be tied to one of the six flags that end a
[`sequencetriggerdata.bss`](sequencetriggerdata_bss.md) row.
