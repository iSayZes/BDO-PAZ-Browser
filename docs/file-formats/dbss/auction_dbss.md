# `auction.dbss` Format

## Purpose

The static auction table. Each row is one auction: its number, its goods type
(guild house, villa, item, worker and so on, the client's
`CppEnums.AuctionType`), two tick counts, a Korean description and the goods
the auction offers from the start. The guild house and villa auctions list
their houses by character key with a lower price; the masterpiece auctions
(`1001` to `1003`) have room for items with a price, an exhibitor name and a
description, but hold none on client 3474. `auctionoffset.dbss` indexes the
rows by auction number.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records                  | Row bytes                  |
| ------ | -------------- | -------------------- | ----- | ------------------------ | -------------------------- |
| 4      | 3561 and later | `auction.dbss`       | 2,216 | 36 Row, 37 House         | 12                         |
| 4      | 3561 and later | `auctionoffset.dbss` | 380   | 36 Index Row             | 10                         |
| 3      | 2575 to 3537   | `auction.dbss`       | 2,142 | 36 Row, 37 House         | 10                         |
| 3      | 2575 to 3537   | `auctionoffset.dbss` | 380   | 36 Index Row             | 10                         |
| 2      | 1276 to 2567   | `auction.dbss`       | 2,714 | 40 Row, 37 House         | 53 to 213, 68 on average   |
| 2      | 1276 to 2567   | `auctionoffset.dbss` | 420   | 40 Index Row             | 10                         |
| 1      | 1261 to 1267   | `auction.dbss`       | 3,422 | 3 Item, 38 Row, 37 House | 49 to 1,055, 90 on average |
| 1      | 1261 to 1267   | `auctionoffset.dbss` | 400   | 38 Index Row             | 10                         |

| Layout | File                 | Known            | Unknown    |
| ------ | -------------------- | ---------------- | ---------- |
| 4      | `auction.dbss`       | 2,216 B (100.0%) | 0 B (0.0%) |
| 4      | `auctionoffset.dbss` | 380 B (100.0%)   | 0 B (0.0%) |
| 3      | `auction.dbss`       | 2,142 B (100.0%) | 0 B (0.0%) |
| 3      | `auctionoffset.dbss` | 380 B (100.0%)   | 0 B (0.0%) |
| 2      | `auction.dbss`       | 2,714 B (100.0%) | 0 B (0.0%) |
| 2      | `auctionoffset.dbss` | 420 B (100.0%)   | 0 B (0.0%) |
| 1      | `auction.dbss`       | 3,422 B (100.0%) | 0 B (0.0%) |
| 1      | `auctionoffset.dbss` | 400 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `216450dd2998`  |
| 3561   | Layout 4 | `216450dd2998`  |
| 3537   | Layout 3 | `216450dd2998`  |
| 3483   | Layout 3 | `216450dd2998`  |
| 3482   | Layout 3 | `216450dd2998`  |
| 3474   | Layout 3 | `216450dd2998`  |
| 3473   | Layout 3 | `216450dd2998`  |
| 3464   | Layout 3 | `216450dd2998`  |
| 3458   | Layout 3 | `216450dd2998`  |
| 3454   | Layout 3 | `216450dd2998`  |
| 3444   | Layout 3 | `216450dd2998`  |
| 3435   | Layout 3 | `216450dd2998`  |
| 3426   | Layout 3 | `216450dd2998`  |
| 3418   | Layout 3 | `216450dd2998`  |
| 3412   | Layout 3 | `216450dd2998`  |
| 3402   | Layout 3 | `216450dd2998`  |
| 3396   | Layout 3 | `216450dd2998`  |
| 3387   | Layout 3 | `216450dd2998`  |
| 3381   | Layout 3 | `216450dd2998`  |
| 3373   | Layout 3 | `216450dd2998`  |
| 3364   | Layout 3 | `216450dd2998`  |
| 3356   | Layout 3 | `216450dd2998`  |
| 3349   | Layout 3 | `216450dd2998`  |
| 3342   | Layout 3 | `216450dd2998`  |
| 3335   | Layout 3 | `216450dd2998`  |
| 3326   | Layout 3 | `216450dd2998`  |
| 3321   | Layout 3 | `216450dd2998`  |
| 3314   | Layout 3 | `216450dd2998`  |
| 3303   | Layout 3 | `216450dd2998`  |
| 3302   | Layout 3 | `216450dd2998`  |
| 3293   | Layout 3 | `216450dd2998`  |
| 3283   | Layout 3 | `216450dd2998`  |
| 3275   | Layout 3 | `216450dd2998`  |
| 3267   | Layout 3 | `216450dd2998`  |
| 3258   | Layout 3 | `216450dd2998`  |
| 3251   | Layout 3 | `216450dd2998`  |
| 3242   | Layout 3 | `216450dd2998`  |
| 3235   | Layout 3 | `216450dd2998`  |
| 3229   | Layout 3 | `216450dd2998`  |
| 3212   | Layout 3 | `216450dd2998`  |
| 3203   | Layout 3 | `216450dd2998`  |
| 3193   | Layout 3 | `216450dd2998`  |
| 3186   | Layout 3 | `216450dd2998`  |
| 3177   | Layout 3 | `216450dd2998`  |
| 3169   | Layout 3 | `216450dd2998`  |
| 3158   | Layout 3 | `216450dd2998`  |
| 3151   | Layout 3 | `216450dd2998`  |
| 3144   | Layout 3 | `216450dd2998`  |
| 3133   | Layout 3 | `216450dd2998`  |
| 3125   | Layout 3 | `216450dd2998`  |
| 3118   | Layout 3 | `216450dd2998`  |
| 3111   | Layout 3 | `216450dd2998`  |
| 3103   | Layout 3 | `216450dd2998`  |
| 3095   | Layout 3 | `216450dd2998`  |
| 3086   | Layout 3 | `216450dd2998`  |
| 3072   | Layout 3 | `216450dd2998`  |
| 3062   | Layout 3 | `216450dd2998`  |
| 3052   | Layout 3 | `216450dd2998`  |
| 3045   | Layout 3 | `216450dd2998`  |
| 3037   | Layout 3 | `216450dd2998`  |
| 3030   | Layout 3 | `216450dd2998`  |
| 3021   | Layout 3 | `216450dd2998`  |
| 3012   | Layout 3 | `216450dd2998`  |
| 3002   | Layout 3 | `216450dd2998`  |
| 2995   | Layout 3 | `216450dd2998`  |
| 2987   | Layout 3 | `216450dd2998`  |
| 2978   | Layout 3 | `216450dd2998`  |
| 2970   | Layout 3 | `216450dd2998`  |
| 2959   | Layout 3 | `216450dd2998`  |
| 2951   | Layout 3 | `216450dd2998`  |
| 2942   | Layout 3 | `216450dd2998`  |
| 2935   | Layout 3 | `216450dd2998`  |
| 2932   | Layout 3 | `216450dd2998`  |
| 2923   | Layout 3 | `216450dd2998`  |
| 2919   | Layout 3 | `216450dd2998`  |
| 2907   | Layout 3 | `216450dd2998`  |
| 2900   | Layout 3 | `216450dd2998`  |
| 2891   | Layout 3 | `216450dd2998`  |
| 2882   | Layout 3 | `216450dd2998`  |
| 2872   | Layout 3 | `216450dd2998`  |
| 2863   | Layout 3 | `216450dd2998`  |
| 2855   | Layout 3 | `216450dd2998`  |
| 2849   | Layout 3 | `216450dd2998`  |
| 2844   | Layout 3 | `216450dd2998`  |
| 2834   | Layout 3 | `216450dd2998`  |
| 2825   | Layout 3 | `216450dd2998`  |
| 2819   | Layout 3 | `216450dd2998`  |
| 2811   | Layout 3 | `216450dd2998`  |
| 2803   | Layout 3 | `216450dd2998`  |
| 2794   | Layout 3 | `216450dd2998`  |
| 2783   | Layout 3 | `216450dd2998`  |
| 2774   | Layout 3 | `216450dd2998`  |
| 2765   | Layout 3 | `216450dd2998`  |
| 2756   | Layout 3 | `216450dd2998`  |
| 2750   | Layout 3 | `216450dd2998`  |
| 2743   | Layout 3 | `216450dd2998`  |
| 2736   | Layout 3 | `216450dd2998`  |
| 2726   | Layout 3 | `216450dd2998`  |
| 2717   | Layout 3 | `216450dd2998`  |
| 2709   | Layout 3 | `216450dd2998`  |
| 2703   | Layout 3 | `216450dd2998`  |
| 2695   | Layout 3 | `216450dd2998`  |
| 2684   | Layout 3 | `216450dd2998`  |
| 2672   | Layout 3 | `216450dd2998`  |
| 2665   | Layout 3 | `216450dd2998`  |
| 2657   | Layout 3 | `216450dd2998`  |
| 2649   | Layout 3 | `216450dd2998`  |
| 2644   | Layout 3 | `216450dd2998`  |
| 2637   | Layout 3 | `216450dd2998`  |
| 2629   | Layout 3 | `216450dd2998`  |
| 2619   | Layout 3 | `216450dd2998`  |
| 2612   | Layout 3 | `216450dd2998`  |
| 2606   | Layout 3 | `216450dd2998`  |
| 2602   | Layout 3 | `216450dd2998`  |
| 2601   | Layout 3 | `216450dd2998`  |
| 2592   | Layout 3 | `216450dd2998`  |
| 2583   | Layout 3 | `216450dd2998`  |
| 2575   | Layout 3 | `216450dd2998`  |
| 2567   | Layout 2 | `216450dd2998`  |
| 2560   | Layout 2 | `216450dd2998`  |
| 2553   | Layout 2 | `216450dd2998`  |
| 2545   | Layout 2 | `216450dd2998`  |
| 2538   | Layout 2 | `216450dd2998`  |
| 2529   | Layout 2 | `216450dd2998`  |
| 2519   | Layout 2 | `216450dd2998`  |
| 2513   | Layout 2 | `216450dd2998`  |
| 2510   | Layout 2 | `216450dd2998`  |
| 2507   | Layout 2 | `216450dd2998`  |
| 2503   | Layout 2 | `216450dd2998`  |
| 2498   | Layout 2 | `216450dd2998`  |
| 2492   | Layout 2 | `216450dd2998`  |
| 2487   | Layout 2 | `216450dd2998`  |
| 2480   | Layout 2 | `216450dd2998`  |
| 2474   | Layout 2 | `216450dd2998`  |
| 2468   | Layout 2 | `216450dd2998`  |
| 2460   | Layout 2 | `216450dd2998`  |
| 2453   | Layout 2 | `216450dd2998`  |
| 2444   | Layout 2 | `216450dd2998`  |
| 2438   | Layout 2 | `216450dd2998`  |
| 2434   | Layout 2 | `216450dd2998`  |
| 2429   | Layout 2 | `216450dd2998`  |
| 2421   | Layout 2 | `216450dd2998`  |
| 2414   | Layout 2 | `216450dd2998`  |
| 2407   | Layout 2 | `216450dd2998`  |
| 2401   | Layout 2 | `216450dd2998`  |
| 2397   | Layout 2 | `216450dd2998`  |
| 2393   | Layout 2 | `216450dd2998`  |
| 2384   | Layout 2 | `216450dd2998`  |
| 2378   | Layout 2 | `216450dd2998`  |
| 2372   | Layout 2 | `216450dd2998`  |
| 2358   | Layout 2 | `216450dd2998`  |
| 2352   | Layout 2 | `216450dd2998`  |
| 2347   | Layout 2 | `216450dd2998`  |
| 2343   | Layout 2 | `216450dd2998`  |
| 2335   | Layout 2 | `216450dd2998`  |
| 2327   | Layout 2 | `216450dd2998`  |
| 2324   | Layout 2 | `216450dd2998`  |
| 2319   | Layout 2 | `216450dd2998`  |
| 2313   | Layout 2 | `216450dd2998`  |
| 2308   | Layout 2 | `216450dd2998`  |
| 2302   | Layout 2 | `216450dd2998`  |
| 2295   | Layout 2 | `216450dd2998`  |
| 2290   | Layout 2 | `216450dd2998`  |
| 2284   | Layout 2 | `216450dd2998`  |
| 2276   | Layout 2 | `216450dd2998`  |
| 2269   | Layout 2 | `216450dd2998`  |
| 2259   | Layout 2 | `216450dd2998`  |
| 2250   | Layout 2 | `216450dd2998`  |
| 2243   | Layout 2 | `216450dd2998`  |
| 2235   | Layout 2 | `216450dd2998`  |
| 2229   | Layout 2 | `216450dd2998`  |
| 2224   | Layout 2 | `216450dd2998`  |
| 2218   | Layout 2 | `216450dd2998`  |
| 2215   | Layout 2 | `216450dd2998`  |
| 2207   | Layout 2 | `216450dd2998`  |
| 2203   | Layout 2 | `216450dd2998`  |
| 2196   | Layout 2 | `216450dd2998`  |
| 2192   | Layout 2 | `216450dd2998`  |
| 2189   | Layout 2 | `216450dd2998`  |
| 2183   | Layout 2 | `216450dd2998`  |
| 2179   | Layout 2 | `216450dd2998`  |
| 2171   | Layout 2 | `216450dd2998`  |
| 2163   | Layout 2 | `216450dd2998`  |
| 2156   | Layout 2 | `216450dd2998`  |
| 2151   | Layout 2 | `216450dd2998`  |
| 2147   | Layout 2 | `216450dd2998`  |
| 2142   | Layout 2 | `216450dd2998`  |
| 2138   | Layout 2 | `216450dd2998`  |
| 2134   | Layout 2 | `216450dd2998`  |
| 2130   | Layout 2 | `216450dd2998`  |
| 2122   | Layout 2 | `216450dd2998`  |
| 2107   | Layout 2 | `216450dd2998`  |
| 2098   | Layout 2 | `216450dd2998`  |
| 2089   | Layout 2 | `216450dd2998`  |
| 2081   | Layout 2 | `216450dd2998`  |
| 2073   | Layout 2 | `216450dd2998`  |
| 2067   | Layout 2 | `216450dd2998`  |
| 2063   | Layout 2 | `216450dd2998`  |
| 2059   | Layout 2 | `216450dd2998`  |
| 2052   | Layout 2 | `216450dd2998`  |
| 2044   | Layout 2 | `216450dd2998`  |
| 2039   | Layout 2 | `216450dd2998`  |
| 2032   | Layout 2 | `216450dd2998`  |
| 2025   | Layout 2 | `216450dd2998`  |
| 2011   | Layout 2 | `216450dd2998`  |
| 2005   | Layout 2 | `216450dd2998`  |
| 2000   | Layout 2 | `216450dd2998`  |
| 1996   | Layout 2 | `216450dd2998`  |
| 1991   | Layout 2 | `216450dd2998`  |
| 1985   | Layout 2 | `216450dd2998`  |
| 1980   | Layout 2 | `216450dd2998`  |
| 1969   | Layout 2 | `216450dd2998`  |
| 1964   | Layout 2 | `216450dd2998`  |
| 1958   | Layout 2 | `216450dd2998`  |
| 1950   | Layout 2 | `216450dd2998`  |
| 1945   | Layout 2 | `216450dd2998`  |
| 1937   | Layout 2 | `216450dd2998`  |
| 1933   | Layout 2 | `216450dd2998`  |
| 1927   | Layout 2 | `216450dd2998`  |
| 1921   | Layout 2 | `216450dd2998`  |
| 1914   | Layout 2 | `216450dd2998`  |
| 1908   | Layout 2 | `216450dd2998`  |
| 1897   | Layout 2 | `216450dd2998`  |
| 1892   | Layout 2 | `216450dd2998`  |
| 1886   | Layout 2 | `216450dd2998`  |
| 1881   | Layout 2 | `216450dd2998`  |
| 1871   | Layout 2 | `216450dd2998`  |
| 1866   | Layout 2 | `216450dd2998`  |
| 1862   | Layout 2 | `216450dd2998`  |
| 1854   | Layout 2 | `216450dd2998`  |
| 1846   | Layout 2 | `216450dd2998`  |
| 1838   | Layout 2 | `216450dd2998`  |
| 1832   | Layout 2 | `216450dd2998`  |
| 1826   | Layout 2 | `216450dd2998`  |
| 1822   | Layout 2 | `216450dd2998`  |
| 1818   | Layout 2 | `216450dd2998`  |
| 1804   | Layout 2 | `216450dd2998`  |
| 1794   | Layout 2 | `216450dd2998`  |
| 1790   | Layout 2 | `216450dd2998`  |
| 1784   | Layout 2 | `216450dd2998`  |
| 1774   | Layout 2 | `216450dd2998`  |
| 1771   | Layout 2 | `216450dd2998`  |
| 1762   | Layout 2 | `216450dd2998`  |
| 1759   | Layout 2 | `216450dd2998`  |
| 1754   | Layout 2 | `216450dd2998`  |
| 1749   | Layout 2 | `216450dd2998`  |
| 1743   | Layout 2 | `216450dd2998`  |
| 1737   | Layout 2 | `216450dd2998`  |
| 1731   | Layout 2 | `216450dd2998`  |
| 1725   | Layout 2 | `216450dd2998`  |
| 1717   | Layout 2 | `216450dd2998`  |
| 1710   | Layout 2 | `216450dd2998`  |
| 1704   | Layout 2 | `216450dd2998`  |
| 1698   | Layout 2 | `216450dd2998`  |
| 1690   | Layout 2 | `216450dd2998`  |
| 1685   | Layout 2 | `216450dd2998`  |
| 1680   | Layout 2 | `216450dd2998`  |
| 1674   | Layout 2 | `216450dd2998`  |
| 1668   | Layout 2 | `216450dd2998`  |
| 1659   | Layout 2 | `216450dd2998`  |
| 1649   | Layout 2 | `216450dd2998`  |
| 1642   | Layout 2 | `216450dd2998`  |
| 1636   | Layout 2 | `216450dd2998`  |
| 1628   | Layout 2 | `216450dd2998`  |
| 1622   | Layout 2 | `216450dd2998`  |
| 1614   | Layout 2 | `216450dd2998`  |
| 1608   | Layout 2 | `216450dd2998`  |
| 1602   | Layout 2 | `216450dd2998`  |
| 1598   | Layout 2 | `216450dd2998`  |
| 1594   | Layout 2 | `216450dd2998`  |
| 1590   | Layout 2 | `216450dd2998`  |
| 1587   | Layout 2 | `216450dd2998`  |
| 1584   | Layout 2 | `216450dd2998`  |
| 1579   | Layout 2 | `216450dd2998`  |
| 1572   | Layout 2 | `216450dd2998`  |
| 1565   | Layout 2 | `216450dd2998`  |
| 1559   | Layout 2 | `216450dd2998`  |
| 1554   | Layout 2 | `216450dd2998`  |
| 1547   | Layout 2 | `216450dd2998`  |
| 1537   | Layout 2 | `216450dd2998`  |
| 1529   | Layout 2 | `216450dd2998`  |
| 1524   | Layout 2 | `216450dd2998`  |
| 1519   | Layout 2 | `216450dd2998`  |
| 1509   | Layout 2 | `216450dd2998`  |
| 1506   | Layout 2 | `216450dd2998`  |
| 1504   | Layout 2 | `216450dd2998`  |
| 1500   | Layout 2 | `216450dd2998`  |
| 1493   | Layout 2 | `216450dd2998`  |
| 1489   | Layout 2 | `216450dd2998`  |
| 1485   | Layout 2 | `216450dd2998`  |
| 1481   | Layout 2 | `216450dd2998`  |
| 1474   | Layout 2 | `216450dd2998`  |
| 1466   | Layout 2 | `216450dd2998`  |
| 1462   | Layout 2 | `216450dd2998`  |
| 1459   | Layout 2 | `216450dd2998`  |
| 1453   | Layout 2 | `216450dd2998`  |
| 1450   | Layout 2 | `216450dd2998`  |
| 1445   | Layout 2 | `216450dd2998`  |
| 1439   | Layout 2 | `216450dd2998`  |
| 1433   | Layout 2 | `216450dd2998`  |
| 1430   | Layout 2 | `216450dd2998`  |
| 1426   | Layout 2 | `216450dd2998`  |
| 1421   | Layout 2 | `216450dd2998`  |
| 1417   | Layout 2 | `216450dd2998`  |
| 1416   | Layout 2 | `216450dd2998`  |
| 1409   | Layout 2 | `216450dd2998`  |
| 1405   | Layout 2 | `216450dd2998`  |
| 1401   | Layout 2 | `216450dd2998`  |
| 1396   | Layout 2 | `216450dd2998`  |
| 1391   | Layout 2 | `216450dd2998`  |
| 1390   | Layout 2 | `216450dd2998`  |
| 1386   | Layout 2 | `216450dd2998`  |
| 1381   | Layout 2 | `216450dd2998`  |
| 1379   | Layout 2 | `216450dd2998`  |
| 1372   | Layout 2 | `216450dd2998`  |
| 1366   | Layout 2 | `216450dd2998`  |
| 1364   | Layout 2 | `216450dd2998`  |
| 1363   | Layout 2 | `216450dd2998`  |
| 1360   | Layout 2 | `216450dd2998`  |
| 1358   | Layout 2 | `216450dd2998`  |
| 1355   | Layout 2 | `216450dd2998`  |
| 1351   | Layout 2 | `216450dd2998`  |
| 1348   | Layout 2 | `216450dd2998`  |
| 1346   | Layout 2 | `216450dd2998`  |
| 1341   | Layout 2 | `216450dd2998`  |
| 1340   | Layout 2 | `216450dd2998`  |
| 1338   | Layout 2 | `216450dd2998`  |
| 1335   | Layout 2 | `216450dd2998`  |
| 1333   | Layout 2 | `216450dd2998`  |
| 1329   | Layout 2 | `216450dd2998`  |
| 1327   | Layout 2 | `216450dd2998`  |
| 1324   | Layout 2 | `216450dd2998`  |
| 1321   | Layout 2 | `216450dd2998`  |
| 1319   | Layout 2 | `216450dd2998`  |
| 1318   | Layout 2 | `216450dd2998`  |
| 1316   | Layout 2 | `216450dd2998`  |
| 1313   | Layout 2 | `216450dd2998`  |
| 1311   | Layout 2 | `216450dd2998`  |
| 1309   | Layout 2 | `216450dd2998`  |
| 1304   | Layout 2 | `216450dd2998`  |
| 1292   | Layout 2 | `216450dd2998`  |
| 1286   | Layout 2 | `216450dd2998`  |
| 1280   | Layout 2 | `216450dd2998`  |
| 1276   | Layout 2 | `216450dd2998`  |
| 1267   | Layout 1 | `216450dd2998`  |
| 1261   | Layout 1 | `216450dd2998`  |
| 1256   | No file  | `216450dd2998`  |
| 1250   | No file  | `216450dd2998`  |
| 1246   | No file  | `216450dd2998`  |
| 1239   | No file  | `216450dd2998`  |
| 1230   | No file  | `216450dd2998`  |
| 1226   | No file  | `216450dd2998`  |
| 1220   | No file  | `216450dd2998`  |
| 1217   | No file  | `216450dd2998`  |
| 1211   | No file  | `216450dd2998`  |
| 1210   | No file  | `216450dd2998`  |
| 1208   | No file  | `216450dd2998`  |
| 1203   | No file  | `216450dd2998`  |
| 1197   | No file  | `216450dd2998`  |
| 1194   | No file  | `216450dd2998`  |
| 1192   | No file  | `216450dd2998`  |
| 1187   | No file  | `216450dd2998`  |
| 1183   | No file  | `216450dd2998`  |
| 1177   | No file  | `216450dd2998`  |
| 1173   | No file  | `216450dd2998`  |
| 1167   | No file  | `216450dd2998`  |
| 1164   | No file  | `216450dd2998`  |
| 1156   | No file  | `216450dd2998`  |
| 1149   | No file  | `216450dd2998`  |
| 1144   | No file  | `216450dd2998`  |
| 1137   | No file  | `216450dd2998`  |
| 1132   | No file  | `216450dd2998`  |
| 1127   | No file  | `216450dd2998`  |
| 1122   | No file  | `216450dd2998`  |
| 1118   | No file  | `216450dd2998`  |
| 1114   | No file  | `216450dd2998`  |
| 1109   | No file  | `216450dd2998`  |
| 1102   | No file  | `216450dd2998`  |
| 1096   | No file  | `216450dd2998`  |
| 1088   | No file  | `216450dd2998`  |
| 1081   | No file  | `216450dd2998`  |
| 1076   | No file  | `216450dd2998`  |
| 1069   | No file  | `216450dd2998`  |
| 1064   | No file  | `216450dd2998`  |
| 1058   | No file  | `216450dd2998`  |
| 1051   | No file  | `216450dd2998`  |
| 1044   | No file  | `216450dd2998`  |
| 1036   | No file  | `216450dd2998`  |
| 1026   | No file  | `216450dd2998`  |
| 1016   | No file  | `216450dd2998`  |
| 1009   | No file  | `216450dd2998`  |
| 1005   | No file  | `216450dd2998`  |
| 1000   | No file  | `216450dd2998`  |
| 998    | No file  | `216450dd2998`  |
| 990    | No file  | `216450dd2998`  |
| 979    | No file  | `216450dd2998`  |
| 972    | No file  | `216450dd2998`  |
| 963    | No file  | `216450dd2998`  |
| 955    | No file  | `216450dd2998`  |
| 946    | No file  | `216450dd2998`  |
| 938    | No file  | `216450dd2998`  |
| 927    | No file  | `216450dd2998`  |
| 911    | No file  | `216450dd2998`  |
| 904    | No file  | `216450dd2998`  |
| 899    | No file  | `216450dd2998`  |
| 894    | No file  | `216450dd2998`  |
| 885    | No file  | `216450dd2998`  |
| 879    | No file  | `216450dd2998`  |
| 872    | No file  | `216450dd2998`  |
| 864    | No file  | `216450dd2998`  |
| 855    | No file  | `216450dd2998`  |
| 853    | No file  | `216450dd2998`  |
| 845    | No file  | `216450dd2998`  |
| 837    | No file  | `216450dd2998`  |
| 829    | No file  | `216450dd2998`  |
| 822    | No file  | `216450dd2998`  |
| 814    | No file  | `216450dd2998`  |
| 805    | No file  | `216450dd2998`  |
| 794    | No file  | `216450dd2998`  |
| 787    | No file  | `216450dd2998`  |
| 780    | No file  | `216450dd2998`  |
| 771    | No file  | `216450dd2998`  |
| 760    | No file  | `216450dd2998`  |
| 748    | No file  | `216450dd2998`  |
| 741    | No file  | `216450dd2998`  |
| 736    | No file  | `216450dd2998`  |
| 731    | No file  | `216450dd2998`  |
| 723    | No file  | `216450dd2998`  |
| 711    | No file  | `216450dd2998`  |
| 707    | No file  | `216450dd2998`  |
| 697    | No file  | `216450dd2998`  |
| 689    | No file  | `216450dd2998`  |
| 683    | No file  | `216450dd2998`  |
| 678    | No file  | `216450dd2998`  |
| 670    | No file  | `216450dd2998`  |
| 661    | No file  | `216450dd2998`  |
| 656    | No file  | `216450dd2998`  |
| 652    | No file  | `216450dd2998`  |
| 643    | No file  | `216450dd2998`  |
| 637    | No file  | `216450dd2998`  |
| 630    | No file  | `216450dd2998`  |
| 627    | No file  | `216450dd2998`  |
| 621    | No file  | `216450dd2998`  |
| 617    | No file  | `216450dd2998`  |
| 615    | No file  | `216450dd2998`  |
| 606    | No file  | `216450dd2998`  |
| 599    | No file  | `216450dd2998`  |
| 592    | No file  | `216450dd2998`  |
| 586    | No file  | `216450dd2998`  |
| 577    | No file  | `216450dd2998`  |
| 569    | No file  | `216450dd2998`  |
| 561    | No file  | `216450dd2998`  |
| 554    | No file  | `216450dd2998`  |
| 542    | No file  | `216450dd2998`  |
| 532    | No file  | `216450dd2998`  |
| 531    | No file  | `216450dd2998`  |
| 526    | No file  | `216450dd2998`  |
| 521    | No file  | `216450dd2998`  |
| 517    | No file  | `216450dd2998`  |
| 510    | No file  | `216450dd2998`  |
| 508    | No file  | `216450dd2998`  |
| 504    | No file  | `216450dd2998`  |
| 497    | No file  | `216450dd2998`  |
| 491    | No file  | `216450dd2998`  |
| 485    | No file  | `216450dd2998`  |
| 478    | No file  | `216450dd2998`  |
| 472    | No file  | `216450dd2998`  |
| 466    | No file  | `216450dd2998`  |
| 457    | No file  | `216450dd2998`  |
| 452    | No file  | `216450dd2998`  |
| 449    | No file  | `216450dd2998`  |
| 435    | No file  | `216450dd2998`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                          |
| ---------------------------- | -------- | ----------------------------------------------------------------------------- |
| `auctionoffset.dbss`         | Optional | Maps `auction_no` to its row; the main file can be walked without it          |
| `languagedata_en.loc`        | Optional | House names (LOC type 6, keyed by `character_key`) and item names (LOC type 0) |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset  | Type       | Field | Notes                                                   |
| ------- | ---------- | ----- | ------------------------------------------------------- |
| `+0x00` | u32        | count | Number of rows; equals the `auctionoffset.dbss` count   |
| `+0x04` | Row[count] | rows  | See Row; the rows follow each other with no gap          |

### Row (variable: 43 bytes + description, workers, houses and items)

| Offset         | Type               | Field               | Notes                                                                 |
| -------------- | ------------------ | ------------------- | --------------------------------------------------------------------- |
| `+0x00`        | u16                | auction_no          | Unique; equals the offset-table key                                   |
| `+0x02`        | u64                | start_tick_count    | `5,184,000,000` on the house, villa and masterpiece auctions, else `0` (client 3474) |
| `+0x0A`        | u64                | interval_tick_count | `7,776,000,000` where `start_tick_count` is set, else `0` (client 3474) |
| `+0x12`        | str16              | desc_kr             | Korean description, `발렌시아 고급 빌라`; empty on 23 of the 36 rows (client 3474) |
| `desc_kr+0x00` | u8                 | auction_type        | `CppEnums.AuctionType`; see Auction Types                             |
| `desc_kr+0x01` | u32                    | worker_count          | Workers the auction starts with. `0` on every row of clients 1261 to 3561 |
| `desc_kr+0x05` | Worker[worker_count]   | workers               | See Worker |
| `workers+0x00` | u32                    | house_count           | Houses the auction starts with. `0` outside types `2` and `6` |
| `workers+0x04` | House[house_count]     | houses                | See House |
| `houses+0x00`  | u32                | item_count          | `0` on every row (client 3474)                                        |
| `houses+0x04`  | Item[item_count]   | items               | See Item                                                              |
| `items+0x00`   | u32                | text_no             | `0` on every row of clients 1276 to 3561. The row of the texts (LOC type `3`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |

### Worker (12 bytes)

No client holds a worker. The list is read like the houses (checked in the
game code of client 1784).

| Offset  | Type | Field         | Notes                      |
| ------- | ---- | ------------- | -------------------------- |
| `+0x00` | u32  | character_key | The worker's character     |
| `+0x04` | i64  | lower_price   | As in House                |

### House (12 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | character_key | The house's character; LOC type 6 names it, `3371` Kunid's Villa      |
| `+0x04` | i64  | lower_price   | `100,000` on every guild house, `1,000,000` on every villa (client 3474) |

### Item (variable: 32 bytes + exhibitor and description text)

Clients 1261 to 2538, 2825 to 2849 and 3235 to 3326 hold items, the live
client none. The layout comes from the three items
of auction `1001` on client 1784 (Layout 2).

| Offset                | Type  | Field                     | Notes                                                   |
| --------------------- | ----- | ------------------------- | ------------------------------------------------------- |
| `+0x00`               | u32   | item_key                  | Item ID; `320009` on client 1784                        |
| `+0x04`               | i64   | price                     | `1,000,000,000` on all three items of client 1784       |
| `+0x0C`               | str16 | exhibitor_kr              | Korean exhibitor name, `리베 루쏘` on client 1784        |
| `exhibitor_kr+0x00`   | str16 | description_kr            | Korean item description with `<PAColor>` tags and stored `\n` escapes |
| `description_kr+0x00` | u32   | text_no                   | `0` on every item of clients 1276 to 3326. The row of the texts (LOC type `53`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |

### `auctionoffset.dbss`

| Offset              | Type             | Field          | Notes                                               |
| ------------------- | ---------------- | -------------- | --------------------------------------------------- |
| `+0x00`             | char[4]          | magic          | `PABR` (ASCII)                                      |
| `+0x04`             | u32              | count          | Number of index rows; equals the main file's `count` |
| `+0x08`             | Index Row[count] | records        | See Index Row                                       |
| `records+0x00`      | String Table     | string_table   | The 12-byte trailer starts here; see String Table   |
| `string_table+0x00` | u32              | end_of_records | Byte offset of the end of `records` in this file    |
| `string_table+0x04` | u32              | zero           | Always `0`                                          |

### Index Row (10 bytes)

| Offset  | Type | Field      | Notes                                                           |
| ------- | ---- | ---------- | --------------------------------------------------------------- |
| `+0x00` | u16  | auction_no | Equals the row's own `auction_no`                               |
| `+0x02` | u32  | offset     | Byte offset of the row in `auction.dbss`, at its `auction_no`   |
| `+0x06` | u32  | size       | Row byte count, from `auction_no` to the end of the row's `text_no` |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 3

`character_key` of a Worker and a House is a u16.

### Worker (10 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u16  | character_key |       |
| `+0x02` | i64  | lower_price   |       |

### House (10 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | i64  | lower_price | |

## Layout 2

On client 1784 the row holds a territory trade good between `auction_type`
and `worker_count`: a territory key and its lower price, 10 bytes. The
2016 `gc::AuctionStaticStatus` has the same pair as `_territoryTrade`
(`_territoryKey`, `_lowerPrice`). Only the Row differs from Layout 3.

### Row (variable: 53 bytes + description, workers, houses and items)

| Offset         | Type               | Field                 | Notes                                                        |
| -------------- | ------------------ | --------------------- | ------------------------------------------------------------ |
| `+0x00`        | u16                | auction_no            |                                                              |
| `+0x02`        | u64                | start_tick_count      | `5,184,000,000` on the type `5` rows too                     |
| `+0x0A`        | u64                | interval_tick_count   | `518,400,000` on the type `5` rows                           |
| `+0x12`        | str16              | desc_kr               |                                                              |
| `desc_kr+0x00` | u8                 | auction_type          |                                                              |
| `desc_kr+0x01` | i16                | territory_key         | `0` to `3` on the four type `5` rows (`109`, `119`, `129`, `139`), `-1` on the others |
| `desc_kr+0x03` | i64                | territory_lower_price | `10,000` on the type `5` rows, `0` on the others             |
| `desc_kr+0x0B` | u32                    | worker_count          | `0` on every row |
| `desc_kr+0x0F` | Worker[worker_count]   | workers               |  |
| `workers+0x00` | u32                    | house_count           |  |
| `workers+0x04` | House[house_count]     | houses                |  |
| `houses+0x00`  | u32                | item_count            | `3` on auction `1001`, `0` on the others                     |
| `houses+0x04`  | Item[item_count]   | items                 | Items `320009`, `320010` and `320011` on auction `1001`      |
| `items+0x00`   | u32                | text_no               | `0` on every row of clients 1276 to 3561. The row of the texts (LOC type `3`) in the split language file `Head_LanguageData_*.dbss`, `0` for none |

## Layout 1

Neither the Row nor an Item has a `text_no`. The territory trade good is there
as in Layout 2.

### Row (variable: 49 bytes + description, workers, houses and items)

| Offset         | Type                 | Field                 | Notes |
| -------------- | -------------------- | --------------------- | ----- |
| `+0x00`        | u16                  | auction_no            |       |
| `+0x02`        | u64                  | start_tick_count      |       |
| `+0x0A`        | u64                  | interval_tick_count   |       |
| `+0x12`        | str16                | desc_kr               |       |
| `desc_kr+0x00` | u8                   | auction_type          |       |
| `desc_kr+0x01` | i16                  | territory_key         |       |
| `desc_kr+0x03` | i64                  | territory_lower_price |       |
| `desc_kr+0x0B` | u32                  | worker_count          |       |
| `desc_kr+0x0F` | Worker[worker_count] | workers               |       |
| `workers+0x00` | u32                  | house_count           |       |
| `workers+0x04` | House[house_count]   | houses                |       |
| `houses+0x00`  | u32                  | item_count            |       |
| `houses+0x04`  | Item[item_count]     | items                 |       |

### Item (variable: 28 bytes + exhibitor and description text)

| Offset              | Type  | Field          | Notes |
| ------------------- | ----- | -------------- | ----- |
| `+0x00`             | u32   | item_key       |       |
| `+0x04`             | i64   | price          |       |
| `+0x0C`             | str16 | exhibitor_kr   |       |
| `exhibitor_kr+0x00` | str16 | description_kr |       |

## Auction Types

`auction_type` is `CppEnums.AuctionType` in
`luacscript/x64/include/global_define_cpp_enum.luac` on client 3474. The
2016 `gc::AuctionGoodsType` has the same values to `7`, with `5` named
`AuctionGoods_TerritoryTrade`; client 3474 renamed it `AuctionGoods_Temp`
and has no type `5` row. Rows per type on client 3474:

| Value | Name (client 3474)          | Rows | Auctions                                        |
| ----: | --------------------------- | ---: | ----------------------------------------------- |
| 0     | `AuctionGoods_Item`         | 5    | `103`, `113`, `1001` to `1003`                  |
| 1     | `AuctionGoods_WorkerNpc`    | 1    | `140`                                           |
| 2     | `AuctionGoods_House`        | 8    | `101`, `102`, `112`, `122`, `131`, `132`, `141`, `143` |
| 3     | `AuctionGoods_ServantMating` | 10  | `104`, `106`, `114`, `116`, `124`, `126`, `134`, `144`, `154`, `164` |
| 4     | `AuctionGoods_ServantMarket` | 10  | `105`, `107`, `115`, `117`, `125`, `127`, `135`, `145`, `155`, `165` |
| 5     | `AuctionGoods_Temp`         | 0    | Client 1784: `109`, `119`, `129`, `139`         |
| 6     | `AuctionGoods_Villa`        | 1    | `142`                                           |
| 7     | `AuctionGoods_Pet`          | 1    | `207`                                           |
| 8     | `AuctionGoods_ServantRent`  | 0    |                                                 |
| 9     | `AuctionGoods_ServantReturn` | 0   |                                                 |

## Field Names

The names come from two sheets of the version 1784 server datasheets, and
from the 2016 `gc::AuctionStaticStatus`:

| Field                 | Sheet column                                       | 2016 member          |
| --------------------- | -------------------------------------------------- | -------------------- |
| `auction_no`          | `Auction_InfoTable` `AuctionNo`                    |                      |
| `auction_type`        | `Auction_InfoTable` `AuctionType`                  | `_auctionType`       |
| `start_tick_count`    | `Auction_InfoTable` `AuctionStartCumulatedTickCount` | `_startTickCount`  |
| `interval_tick_count` | `Auction_InfoTable` `AuctionInterval`              | `_intervalTickCount` |
| `desc_kr`             | `Auction_InfoTable` `AuctionDesc`                  | `_auctionDesc`       |
| `workers`             |                                                    | `_workerList`        |
| `character_key`       | `Auction_Table` `Key`                              | `_houseList[]._character` |
| `lower_price`         | `Auction_Table` `Price`                            | `_houseList[]._lowerPrice` |
| `territory_key`       | `Auction_Table` `Key`                              | `_territoryTrade._territoryKey` |
| `territory_lower_price` | `Auction_Table` `Price`                          | `_territoryTrade._lowerPrice` |
| `item_key`, `price`, `exhibitor_kr`, `description_kr` | `Auction_Table` `Key`, `Price`, `Exhibitor`, `Description` | |

`Auction_InfoTable` has 38 rows. The client 1784 file holds the same 38
auctions, and all five columns match on every row. The client 3474 file
shares 34 of them and they match there too; it drops the four type `5` rows
and adds `1002` and `1003`, the two masterpiece auctions `카쿠오의 명품관` and
`파라푸라의 명품관`.

`Auction_Table` lists the goods per `AuctionNo`. Its 37 house and villa rows
are the `houses` of both clients, in the same order and with the same price.
Its four type `5` rows are the `territory_key` and `territory_lower_price` of
client 1784. Its item rows all belong to auction `1001` and carry a
`PA_GAME_SERVICE_TYPE`; client 1784 holds three of them, items `320009` to
`320011` with the exhibitor `리베 루쏘`, and client 3474 none.

## Notes

- `text_no` is the row the client opens when it runs with split language
  files. The Row's replaces `desc_kr`, an Item's `exhibitor_kr` and
  `description_kr`. Checked in the game code of client 1784.
- The game code of client 1784 checks each worker against the character table
  and logs a wrong one. No sheet column fills the list.
- Rows are not sorted by `auction_no` in either file, and the two files use
  different orders. Each index row's `offset` points at its row's
  `auction_no` and `size` covers the whole row, so the index rows tile the
  main file from byte 4 to its end.
- Every house `character_key` has a LOC type 6 name on client 3474: auction
  `143` holds the four Cadry guild houses `3351` to `3354`, auction `142` the
  14 Valencia villas `3371` to `3384`.
- The masterpiece auctions are type `0` and the client shows them in
  `panel_masterpiece_auction_all`; the guild house and villa auctions use
  `panel_guildhouse_auction_all` and `panel_villa_auction`, which label the
  house price `LUA_GUILDHOUSE_AUCTION_LOWPRICE`.

## Open Questions

### Tick Count Unit

`start_tick_count` and `interval_tick_count` are `5,184,000,000` and
`7,776,000,000`, which would be 60 and 90 days in milliseconds; the client
1784 type `5` interval `518,400,000` would be 6 days. Neither the unit nor
what the client counts the start from is in the file or the auction Lua.
