# `majorsiegerewardstaticstatus.bss` Format

## Purpose

The Conquest War (major siege) rewards: per row a u8, eleven item lists
(victory, defeat, score places 1st to 6th, liberation, a medal and a
plus item), a u32 and three item IDs; after the rows one booty list of
item IDs per territory. On client 3482 the three rows (`unknown_00`
`5`, `6` and `7`) hold the Tier 1, Tier 2 and Unlimited Conquest War
reward boxes, and the five booty lists the temporary crown and armor of
Balenos to Valencia with [Guild] Reminiscence of Battle.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records                   | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | ------------------------- | --------- |
| 4      | 3473 and later | `majorsiegerewardstaticstatus.bss` | 1,409 | 3 Row, 5 Booty, 60 Reward | 16        |
| 3      | 3235 to 3464   | `majorsiegerewardstaticstatus.bss` | 581   | 33 Reward, 3 Row, 5 Booty | 12        |
| 2      | 3229           | `majorsiegerewardstaticstatus.bss` | 545   | 33 Reward, 3 Row, 5 Booty | 12        |
| 1      | 2900 to 3212   | `majorsiegerewardstaticstatus.bss` | 533   | 33 Reward, 3 Row, 5 Booty | 12        |

| Layout | File                               | Known           | Unknown       |
| ------ | ---------------------------------- | --------------- | ------------- |
| 4      | `majorsiegerewardstaticstatus.bss` | 1,154 B (81.9%) | 255 B (18.1%) |
| 3      | `majorsiegerewardstaticstatus.bss` | 566 B (97.4%)   | 15 B (2.6%)   |
| 2      | `majorsiegerewardstaticstatus.bss` | 530 B (97.2%)   | 15 B (2.8%)   |
| 1      | `majorsiegerewardstaticstatus.bss` | 530 B (99.4%)   | 3 B (0.6%)    |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `86694c40c659`  |
| 3561   | Layout 4 | `86694c40c659`  |
| 3537   | Layout 4 | `86694c40c659`  |
| 3483   | Layout 4 | `86694c40c659`  |
| 3482   | Layout 4 | `86694c40c659`  |
| 3474   | Layout 4 | `86694c40c659`  |
| 3473   | Layout 4 | `86694c40c659`  |
| 3464   | Layout 3 | `86694c40c659`  |
| 3458   | Layout 3 | `86694c40c659`  |
| 3454   | Layout 3 | `86694c40c659`  |
| 3444   | Layout 3 | `86694c40c659`  |
| 3435   | Layout 3 | `86694c40c659`  |
| 3426   | Layout 3 | `86694c40c659`  |
| 3418   | Layout 3 | `86694c40c659`  |
| 3412   | Layout 3 | `86694c40c659`  |
| 3402   | Layout 3 | `86694c40c659`  |
| 3396   | Layout 3 | `86694c40c659`  |
| 3387   | Layout 3 | `86694c40c659`  |
| 3381   | Layout 3 | `86694c40c659`  |
| 3373   | Layout 3 | `86694c40c659`  |
| 3364   | Layout 3 | `86694c40c659`  |
| 3356   | Layout 3 | `86694c40c659`  |
| 3349   | Layout 3 | `86694c40c659`  |
| 3342   | Layout 3 | `86694c40c659`  |
| 3335   | Layout 3 | `86694c40c659`  |
| 3326   | Layout 3 | `86694c40c659`  |
| 3321   | Layout 3 | `86694c40c659`  |
| 3314   | Layout 3 | `86694c40c659`  |
| 3303   | Layout 3 | `86694c40c659`  |
| 3302   | Layout 3 | `86694c40c659`  |
| 3293   | Layout 3 | `86694c40c659`  |
| 3283   | Layout 3 | `86694c40c659`  |
| 3275   | Layout 3 | `86694c40c659`  |
| 3267   | Layout 3 | `86694c40c659`  |
| 3258   | Layout 3 | `86694c40c659`  |
| 3251   | Layout 3 | `86694c40c659`  |
| 3242   | Layout 3 | `86694c40c659`  |
| 3235   | Layout 3 | `86694c40c659`  |
| 3229   | Layout 2 | `86694c40c659`  |
| 3212   | Layout 1 | `86694c40c659`  |
| 3203   | Layout 1 | `86694c40c659`  |
| 3193   | Layout 1 | `86694c40c659`  |
| 3186   | Layout 1 | `86694c40c659`  |
| 3177   | Layout 1 | `86694c40c659`  |
| 3169   | Layout 1 | `86694c40c659`  |
| 3158   | Layout 1 | `86694c40c659`  |
| 3151   | Layout 1 | `86694c40c659`  |
| 3144   | Layout 1 | `86694c40c659`  |
| 3133   | Layout 1 | `86694c40c659`  |
| 3125   | Layout 1 | `86694c40c659`  |
| 3118   | Layout 1 | `86694c40c659`  |
| 3111   | Layout 1 | `86694c40c659`  |
| 3103   | Layout 1 | `86694c40c659`  |
| 3095   | Layout 1 | `86694c40c659`  |
| 3086   | Layout 1 | `86694c40c659`  |
| 3072   | Layout 1 | `86694c40c659`  |
| 3062   | Layout 1 | `86694c40c659`  |
| 3052   | Layout 1 | `86694c40c659`  |
| 3045   | Layout 1 | `86694c40c659`  |
| 3037   | Layout 1 | `86694c40c659`  |
| 3030   | Layout 1 | `86694c40c659`  |
| 3021   | Layout 1 | `86694c40c659`  |
| 3012   | Layout 1 | `86694c40c659`  |
| 3002   | Layout 1 | `86694c40c659`  |
| 2995   | Layout 1 | `86694c40c659`  |
| 2987   | Layout 1 | `86694c40c659`  |
| 2978   | Layout 1 | `86694c40c659`  |
| 2970   | Layout 1 | `86694c40c659`  |
| 2959   | Layout 1 | `86694c40c659`  |
| 2951   | Layout 1 | `86694c40c659`  |
| 2942   | Layout 1 | `86694c40c659`  |
| 2935   | Layout 1 | `86694c40c659`  |
| 2932   | Layout 1 | `86694c40c659`  |
| 2923   | Layout 1 | `86694c40c659`  |
| 2919   | Layout 1 | `86694c40c659`  |
| 2907   | Layout 1 | `86694c40c659`  |
| 2900   | Layout 1 | `86694c40c659`  |
| 2891   | No file  | `86694c40c659`  |
| 2882   | No file  | `86694c40c659`  |
| 2872   | No file  | `86694c40c659`  |
| 2863   | No file  | `86694c40c659`  |
| 2855   | No file  | `86694c40c659`  |
| 2849   | No file  | `86694c40c659`  |
| 2844   | No file  | `86694c40c659`  |
| 2834   | No file  | `86694c40c659`  |
| 2825   | No file  | `86694c40c659`  |
| 2819   | No file  | `86694c40c659`  |
| 2811   | No file  | `86694c40c659`  |
| 2803   | No file  | `86694c40c659`  |
| 2794   | No file  | `86694c40c659`  |
| 2783   | No file  | `86694c40c659`  |
| 2774   | No file  | `86694c40c659`  |
| 2765   | No file  | `86694c40c659`  |
| 2756   | No file  | `86694c40c659`  |
| 2750   | No file  | `86694c40c659`  |
| 2743   | No file  | `86694c40c659`  |
| 2736   | No file  | `86694c40c659`  |
| 2726   | No file  | `86694c40c659`  |
| 2717   | No file  | `86694c40c659`  |
| 2709   | No file  | `86694c40c659`  |
| 2703   | No file  | `86694c40c659`  |
| 2695   | No file  | `86694c40c659`  |
| 2684   | No file  | `86694c40c659`  |
| 2672   | No file  | `86694c40c659`  |
| 2665   | No file  | `86694c40c659`  |
| 2657   | No file  | `86694c40c659`  |
| 2649   | No file  | `86694c40c659`  |
| 2644   | No file  | `86694c40c659`  |
| 2637   | No file  | `86694c40c659`  |
| 2629   | No file  | `86694c40c659`  |
| 2619   | No file  | `86694c40c659`  |
| 2612   | No file  | `86694c40c659`  |
| 2606   | No file  | `86694c40c659`  |
| 2602   | No file  | `86694c40c659`  |
| 2601   | No file  | `86694c40c659`  |
| 2592   | No file  | `86694c40c659`  |
| 2583   | No file  | `86694c40c659`  |
| 2575   | No file  | `86694c40c659`  |
| 2567   | No file  | `86694c40c659`  |
| 2560   | No file  | `86694c40c659`  |
| 2553   | No file  | `86694c40c659`  |
| 2545   | No file  | `86694c40c659`  |
| 2538   | No file  | `86694c40c659`  |
| 2529   | No file  | `86694c40c659`  |
| 2519   | No file  | `86694c40c659`  |
| 2513   | No file  | `86694c40c659`  |
| 2510   | No file  | `86694c40c659`  |
| 2507   | No file  | `86694c40c659`  |
| 2503   | No file  | `86694c40c659`  |
| 2498   | No file  | `86694c40c659`  |
| 2492   | No file  | `86694c40c659`  |
| 2487   | No file  | `86694c40c659`  |
| 2480   | No file  | `86694c40c659`  |
| 2474   | No file  | `86694c40c659`  |
| 2468   | No file  | `86694c40c659`  |
| 2460   | No file  | `86694c40c659`  |
| 2453   | No file  | `86694c40c659`  |
| 2444   | No file  | `86694c40c659`  |
| 2438   | No file  | `86694c40c659`  |
| 2434   | No file  | `86694c40c659`  |
| 2429   | No file  | `86694c40c659`  |
| 2421   | No file  | `86694c40c659`  |
| 2414   | No file  | `86694c40c659`  |
| 2407   | No file  | `86694c40c659`  |
| 2401   | No file  | `86694c40c659`  |
| 2397   | No file  | `86694c40c659`  |
| 2393   | No file  | `86694c40c659`  |
| 2384   | No file  | `86694c40c659`  |
| 2378   | No file  | `86694c40c659`  |
| 2372   | No file  | `86694c40c659`  |
| 2358   | No file  | `86694c40c659`  |
| 2352   | No file  | `86694c40c659`  |
| 2347   | No file  | `86694c40c659`  |
| 2343   | No file  | `86694c40c659`  |
| 2335   | No file  | `86694c40c659`  |
| 2327   | No file  | `86694c40c659`  |
| 2324   | No file  | `86694c40c659`  |
| 2319   | No file  | `86694c40c659`  |
| 2313   | No file  | `86694c40c659`  |
| 2308   | No file  | `86694c40c659`  |
| 2302   | No file  | `86694c40c659`  |
| 2295   | No file  | `86694c40c659`  |
| 2290   | No file  | `86694c40c659`  |
| 2284   | No file  | `86694c40c659`  |
| 2276   | No file  | `86694c40c659`  |
| 2269   | No file  | `86694c40c659`  |
| 2259   | No file  | `86694c40c659`  |
| 2250   | No file  | `86694c40c659`  |
| 2243   | No file  | `86694c40c659`  |
| 2235   | No file  | `86694c40c659`  |
| 2229   | No file  | `86694c40c659`  |
| 2224   | No file  | `86694c40c659`  |
| 2218   | No file  | `86694c40c659`  |
| 2215   | No file  | `86694c40c659`  |
| 2207   | No file  | `86694c40c659`  |
| 2203   | No file  | `86694c40c659`  |
| 2196   | No file  | `86694c40c659`  |
| 2192   | No file  | `86694c40c659`  |
| 2189   | No file  | `86694c40c659`  |
| 2183   | No file  | `86694c40c659`  |
| 2179   | No file  | `86694c40c659`  |
| 2171   | No file  | `86694c40c659`  |
| 2163   | No file  | `86694c40c659`  |
| 2156   | No file  | `86694c40c659`  |
| 2151   | No file  | `86694c40c659`  |
| 2147   | No file  | `86694c40c659`  |
| 2142   | No file  | `86694c40c659`  |
| 2138   | No file  | `86694c40c659`  |
| 2134   | No file  | `86694c40c659`  |
| 2130   | No file  | `86694c40c659`  |
| 2122   | No file  | `86694c40c659`  |
| 2107   | No file  | `86694c40c659`  |
| 2098   | No file  | `86694c40c659`  |
| 2089   | No file  | `86694c40c659`  |
| 2081   | No file  | `86694c40c659`  |
| 2073   | No file  | `86694c40c659`  |
| 2067   | No file  | `86694c40c659`  |
| 2063   | No file  | `86694c40c659`  |
| 2059   | No file  | `86694c40c659`  |
| 2052   | No file  | `86694c40c659`  |
| 2044   | No file  | `86694c40c659`  |
| 2039   | No file  | `86694c40c659`  |
| 2032   | No file  | `86694c40c659`  |
| 2025   | No file  | `86694c40c659`  |
| 2011   | No file  | `86694c40c659`  |
| 2005   | No file  | `86694c40c659`  |
| 2000   | No file  | `86694c40c659`  |
| 1996   | No file  | `86694c40c659`  |
| 1991   | No file  | `86694c40c659`  |
| 1985   | No file  | `86694c40c659`  |
| 1980   | No file  | `86694c40c659`  |
| 1969   | No file  | `86694c40c659`  |
| 1964   | No file  | `86694c40c659`  |
| 1958   | No file  | `86694c40c659`  |
| 1950   | No file  | `86694c40c659`  |
| 1945   | No file  | `86694c40c659`  |
| 1937   | No file  | `86694c40c659`  |
| 1933   | No file  | `86694c40c659`  |
| 1927   | No file  | `86694c40c659`  |
| 1921   | No file  | `86694c40c659`  |
| 1914   | No file  | `86694c40c659`  |
| 1908   | No file  | `86694c40c659`  |
| 1897   | No file  | `86694c40c659`  |
| 1892   | No file  | `86694c40c659`  |
| 1886   | No file  | `86694c40c659`  |
| 1881   | No file  | `86694c40c659`  |
| 1871   | No file  | `86694c40c659`  |
| 1866   | No file  | `86694c40c659`  |
| 1862   | No file  | `86694c40c659`  |
| 1854   | No file  | `86694c40c659`  |
| 1846   | No file  | `86694c40c659`  |
| 1838   | No file  | `86694c40c659`  |
| 1832   | No file  | `86694c40c659`  |
| 1826   | No file  | `86694c40c659`  |
| 1822   | No file  | `86694c40c659`  |
| 1818   | No file  | `86694c40c659`  |
| 1804   | No file  | `86694c40c659`  |
| 1794   | No file  | `86694c40c659`  |
| 1790   | No file  | `86694c40c659`  |
| 1784   | No file  | `86694c40c659`  |
| 1774   | No file  | `86694c40c659`  |
| 1771   | No file  | `86694c40c659`  |
| 1762   | No file  | `86694c40c659`  |
| 1759   | No file  | `86694c40c659`  |
| 1754   | No file  | `86694c40c659`  |
| 1749   | No file  | `86694c40c659`  |
| 1743   | No file  | `86694c40c659`  |
| 1737   | No file  | `86694c40c659`  |
| 1731   | No file  | `86694c40c659`  |
| 1725   | No file  | `86694c40c659`  |
| 1717   | No file  | `86694c40c659`  |
| 1710   | No file  | `86694c40c659`  |
| 1704   | No file  | `86694c40c659`  |
| 1698   | No file  | `86694c40c659`  |
| 1690   | No file  | `86694c40c659`  |
| 1685   | No file  | `86694c40c659`  |
| 1680   | No file  | `86694c40c659`  |
| 1674   | No file  | `86694c40c659`  |
| 1668   | No file  | `86694c40c659`  |
| 1659   | No file  | `86694c40c659`  |
| 1649   | No file  | `86694c40c659`  |
| 1642   | No file  | `86694c40c659`  |
| 1636   | No file  | `86694c40c659`  |
| 1628   | No file  | `86694c40c659`  |
| 1622   | No file  | `86694c40c659`  |
| 1614   | No file  | `86694c40c659`  |
| 1608   | No file  | `86694c40c659`  |
| 1602   | No file  | `86694c40c659`  |
| 1598   | No file  | `86694c40c659`  |
| 1594   | No file  | `86694c40c659`  |
| 1590   | No file  | `86694c40c659`  |
| 1587   | No file  | `86694c40c659`  |
| 1584   | No file  | `86694c40c659`  |
| 1579   | No file  | `86694c40c659`  |
| 1572   | No file  | `86694c40c659`  |
| 1565   | No file  | `86694c40c659`  |
| 1559   | No file  | `86694c40c659`  |
| 1554   | No file  | `86694c40c659`  |
| 1547   | No file  | `86694c40c659`  |
| 1537   | No file  | `86694c40c659`  |
| 1529   | No file  | `86694c40c659`  |
| 1524   | No file  | `86694c40c659`  |
| 1519   | No file  | `86694c40c659`  |
| 1509   | No file  | `86694c40c659`  |
| 1506   | No file  | `86694c40c659`  |
| 1504   | No file  | `86694c40c659`  |
| 1500   | No file  | `86694c40c659`  |
| 1493   | No file  | `86694c40c659`  |
| 1489   | No file  | `86694c40c659`  |
| 1485   | No file  | `86694c40c659`  |
| 1481   | No file  | `86694c40c659`  |
| 1474   | No file  | `86694c40c659`  |
| 1466   | No file  | `86694c40c659`  |
| 1462   | No file  | `86694c40c659`  |
| 1459   | No file  | `86694c40c659`  |
| 1453   | No file  | `86694c40c659`  |
| 1450   | No file  | `86694c40c659`  |
| 1445   | No file  | `86694c40c659`  |
| 1439   | No file  | `86694c40c659`  |
| 1433   | No file  | `86694c40c659`  |
| 1430   | No file  | `86694c40c659`  |
| 1426   | No file  | `86694c40c659`  |
| 1421   | No file  | `86694c40c659`  |
| 1417   | No file  | `86694c40c659`  |
| 1416   | No file  | `86694c40c659`  |
| 1409   | No file  | `86694c40c659`  |
| 1405   | No file  | `86694c40c659`  |
| 1401   | No file  | `86694c40c659`  |
| 1396   | No file  | `86694c40c659`  |
| 1391   | No file  | `86694c40c659`  |
| 1390   | No file  | `86694c40c659`  |
| 1386   | No file  | `86694c40c659`  |
| 1381   | No file  | `86694c40c659`  |
| 1379   | No file  | `86694c40c659`  |
| 1372   | No file  | `86694c40c659`  |
| 1366   | No file  | `86694c40c659`  |
| 1364   | No file  | `86694c40c659`  |
| 1363   | No file  | `86694c40c659`  |
| 1360   | No file  | `86694c40c659`  |
| 1358   | No file  | `86694c40c659`  |
| 1355   | No file  | `86694c40c659`  |
| 1351   | No file  | `86694c40c659`  |
| 1348   | No file  | `86694c40c659`  |
| 1346   | No file  | `86694c40c659`  |
| 1341   | No file  | `86694c40c659`  |
| 1340   | No file  | `86694c40c659`  |
| 1338   | No file  | `86694c40c659`  |
| 1335   | No file  | `86694c40c659`  |
| 1333   | No file  | `86694c40c659`  |
| 1329   | No file  | `86694c40c659`  |
| 1327   | No file  | `86694c40c659`  |
| 1324   | No file  | `86694c40c659`  |
| 1321   | No file  | `86694c40c659`  |
| 1319   | No file  | `86694c40c659`  |
| 1318   | No file  | `86694c40c659`  |
| 1316   | No file  | `86694c40c659`  |
| 1313   | No file  | `86694c40c659`  |
| 1311   | No file  | `86694c40c659`  |
| 1309   | No file  | `86694c40c659`  |
| 1304   | No file  | `86694c40c659`  |
| 1292   | No file  | `86694c40c659`  |
| 1286   | No file  | `86694c40c659`  |
| 1280   | No file  | `86694c40c659`  |
| 1276   | No file  | `86694c40c659`  |
| 1267   | No file  | `86694c40c659`  |
| 1261   | No file  | `86694c40c659`  |
| 1256   | No file  | `86694c40c659`  |
| 1250   | No file  | `86694c40c659`  |
| 1246   | No file  | `86694c40c659`  |
| 1239   | No file  | `86694c40c659`  |
| 1230   | No file  | `86694c40c659`  |
| 1226   | No file  | `86694c40c659`  |
| 1220   | No file  | `86694c40c659`  |
| 1217   | No file  | `86694c40c659`  |
| 1211   | No file  | `86694c40c659`  |
| 1210   | No file  | `86694c40c659`  |
| 1208   | No file  | `86694c40c659`  |
| 1203   | No file  | `86694c40c659`  |
| 1197   | No file  | `86694c40c659`  |
| 1194   | No file  | `86694c40c659`  |
| 1192   | No file  | `86694c40c659`  |
| 1187   | No file  | `86694c40c659`  |
| 1183   | No file  | `86694c40c659`  |
| 1177   | No file  | `86694c40c659`  |
| 1173   | No file  | `86694c40c659`  |
| 1167   | No file  | `86694c40c659`  |
| 1164   | No file  | `86694c40c659`  |
| 1156   | No file  | `86694c40c659`  |
| 1149   | No file  | `86694c40c659`  |
| 1144   | No file  | `86694c40c659`  |
| 1137   | No file  | `86694c40c659`  |
| 1132   | No file  | `86694c40c659`  |
| 1127   | No file  | `86694c40c659`  |
| 1122   | No file  | `86694c40c659`  |
| 1118   | No file  | `86694c40c659`  |
| 1114   | No file  | `86694c40c659`  |
| 1109   | No file  | `86694c40c659`  |
| 1102   | No file  | `86694c40c659`  |
| 1096   | No file  | `86694c40c659`  |
| 1088   | No file  | `86694c40c659`  |
| 1081   | No file  | `86694c40c659`  |
| 1076   | No file  | `86694c40c659`  |
| 1069   | No file  | `86694c40c659`  |
| 1064   | No file  | `86694c40c659`  |
| 1058   | No file  | `86694c40c659`  |
| 1051   | No file  | `86694c40c659`  |
| 1044   | No file  | `86694c40c659`  |
| 1036   | No file  | `86694c40c659`  |
| 1026   | No file  | `86694c40c659`  |
| 1016   | No file  | `86694c40c659`  |
| 1009   | No file  | `86694c40c659`  |
| 1005   | No file  | `86694c40c659`  |
| 1000   | No file  | `86694c40c659`  |
| 998    | No file  | `86694c40c659`  |
| 990    | No file  | `86694c40c659`  |
| 979    | No file  | `86694c40c659`  |
| 972    | No file  | `86694c40c659`  |
| 963    | No file  | `86694c40c659`  |
| 955    | No file  | `86694c40c659`  |
| 946    | No file  | `86694c40c659`  |
| 938    | No file  | `86694c40c659`  |
| 927    | No file  | `86694c40c659`  |
| 911    | No file  | `86694c40c659`  |
| 904    | No file  | `86694c40c659`  |
| 899    | No file  | `86694c40c659`  |
| 894    | No file  | `86694c40c659`  |
| 885    | No file  | `86694c40c659`  |
| 879    | No file  | `86694c40c659`  |
| 872    | No file  | `86694c40c659`  |
| 864    | No file  | `86694c40c659`  |
| 855    | No file  | `86694c40c659`  |
| 853    | No file  | `86694c40c659`  |
| 845    | No file  | `86694c40c659`  |
| 837    | No file  | `86694c40c659`  |
| 829    | No file  | `86694c40c659`  |
| 822    | No file  | `86694c40c659`  |
| 814    | No file  | `86694c40c659`  |
| 805    | No file  | `86694c40c659`  |
| 794    | No file  | `86694c40c659`  |
| 787    | No file  | `86694c40c659`  |
| 780    | No file  | `86694c40c659`  |
| 771    | No file  | `86694c40c659`  |
| 760    | No file  | `86694c40c659`  |
| 748    | No file  | `86694c40c659`  |
| 741    | No file  | `86694c40c659`  |
| 736    | No file  | `86694c40c659`  |
| 731    | No file  | `86694c40c659`  |
| 723    | No file  | `86694c40c659`  |
| 711    | No file  | `86694c40c659`  |
| 707    | No file  | `86694c40c659`  |
| 697    | No file  | `86694c40c659`  |
| 689    | No file  | `86694c40c659`  |
| 683    | No file  | `86694c40c659`  |
| 678    | No file  | `86694c40c659`  |
| 670    | No file  | `86694c40c659`  |
| 661    | No file  | `86694c40c659`  |
| 656    | No file  | `86694c40c659`  |
| 652    | No file  | `86694c40c659`  |
| 643    | No file  | `86694c40c659`  |
| 637    | No file  | `86694c40c659`  |
| 630    | No file  | `86694c40c659`  |
| 627    | No file  | `86694c40c659`  |
| 621    | No file  | `86694c40c659`  |
| 617    | No file  | `86694c40c659`  |
| 615    | No file  | `86694c40c659`  |
| 606    | No file  | `86694c40c659`  |
| 599    | No file  | `86694c40c659`  |
| 592    | No file  | `86694c40c659`  |
| 586    | No file  | `86694c40c659`  |
| 577    | No file  | `86694c40c659`  |
| 569    | No file  | `86694c40c659`  |
| 561    | No file  | `86694c40c659`  |
| 554    | No file  | `86694c40c659`  |
| 542    | No file  | `86694c40c659`  |
| 532    | No file  | `86694c40c659`  |
| 531    | No file  | `86694c40c659`  |
| 526    | No file  | `86694c40c659`  |
| 521    | No file  | `86694c40c659`  |
| 517    | No file  | `86694c40c659`  |
| 510    | No file  | `86694c40c659`  |
| 508    | No file  | `86694c40c659`  |
| 504    | No file  | `86694c40c659`  |
| 497    | No file  | `86694c40c659`  |
| 491    | No file  | `86694c40c659`  |
| 485    | No file  | `86694c40c659`  |
| 478    | No file  | `86694c40c659`  |
| 472    | No file  | `86694c40c659`  |
| 466    | No file  | `86694c40c659`  |
| 457    | No file  | `86694c40c659`  |
| 452    | No file  | `86694c40c659`  |
| 449    | No file  | `86694c40c659`  |
| 435    | No file  | `86694c40c659`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                              |
| --------------------- | -------- | ------------------------------------------------- |
| `languagedata_en.loc` | Optional | Item names (LOC type 0), territory names (LOC type 12) |

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset              | Type               | Field        | Notes                                               |
| ------------------- | ------------------ | ------------ | --------------------------------------------------- |
| `+0x00`             | char[4]            | magic        | ASCII `PABR`                                        |
| `+0x04`             | u32                | row_count    | Number of rows                                      |
| `+0x08`             | Row[row_count]     | rows         | See Row                                             |
| `rows+0x00`         | u32                | booty_count  | Number of booty lists                               |
| `rows+0x04`         | Booty[booty_count] | booty_items  | See Booty                                           |
| `booty_items+0x00`  | String Table       | string_table | See String Table                                    |
| `string_table+0x00` | u32                | table_start  | Offset of the string table, where `booty_items` ends |
| `string_table+0x04` | u32                | zero         | Always `0`                                          |

### Row (variable: 105 bytes + rewards)

| Offset                   | Type                           | Field                        | Notes                                                    |
| ------------------------ | ------------------------------ | ---------------------------- | -------------------------------------------------------- |
| `+0x00`                  | u8                             | unknown_00                   | `5`, `6`, `7` on client 3482; see Open Questions         |
| `+0x01`                  | u64                            | win_reward_count             | Number of `win_rewards`                                  |
| `+0x09`                  | Reward[win_reward_count]       | win_rewards                  | Victory: Glorious Victor Reward and a Combat Secret Book |
| `win_rewards+0x00`       | u64                            | lose_reward_count            | Number of `lose_rewards`                                 |
| `win_rewards+0x08`       | Reward[lose_reward_count]      | lose_rewards                 | Defeat: Fighting Spirit Reward and a Combat Secret Book  |
| `lose_rewards+0x00`      | u64                            | release_win_reward_count     | Number of `release_win_rewards`                          |
| `lose_rewards+0x08`      | Reward[release_win_reward_count] | release_win_rewards        | Score 1st: Burning Spirit Victor Reward                  |
| `release_win_rewards+0x00` | u64                          | release_reward_count_0       | Number of `release_rewards_0`                            |
| `release_win_rewards+0x08` | Reward[release_reward_count_0] | release_rewards_0          | Score 2nd: Burning Spirit Reward (V)                     |
| `release_rewards_0+0x00` | u64                            | release_reward_count_1       | Number of `release_rewards_1`                            |
| `release_rewards_0+0x08` | Reward[release_reward_count_1] | release_rewards_1            | Score 3rd: Burning Spirit Reward (IV)                    |
| `release_rewards_1+0x00` | u64                            | release_reward_count_2       | Number of `release_rewards_2`                            |
| `release_rewards_1+0x08` | Reward[release_reward_count_2] | release_rewards_2            | Score 4th: Burning Spirit Reward (III)                   |
| `release_rewards_2+0x00` | u64                            | release_reward_count_3       | Number of `release_rewards_3`                            |
| `release_rewards_2+0x08` | Reward[release_reward_count_3] | release_rewards_3            | Score 5th: Burning Spirit Reward (II)                    |
| `release_rewards_3+0x00` | u64                            | release_reward_count_4       | Number of `release_rewards_4`                            |
| `release_rewards_3+0x08` | Reward[release_reward_count_4] | release_rewards_4            | Score 6th: Burning Spirit Reward (I)                     |
| `release_rewards_4+0x00` | u64                            | release_reward_count         | Number of `release_rewards`                              |
| `release_rewards_4+0x08` | Reward[release_reward_count]   | release_rewards              | Liberation: Burning Inspiration Reward                   |
| `release_rewards+0x00`   | u64                            | plus_medal_reward_count      | Number of `plus_medal_rewards`                           |
| `release_rewards+0x08`   | Reward[plus_medal_reward_count] | plus_medal_rewards          | Medal of Glory x5 on client 3482                         |
| `plus_medal_rewards+0x00` | u64                           | plus_item_reward_count       | Number of `plus_item_rewards`                            |
| `plus_medal_rewards+0x08` | Reward[plus_item_reward_count] | plus_item_rewards           | Battlefield Glory x1 on client 3482                      |
| `plus_item_rewards+0x00` | u32                            | unknown_plus_item_rewards_00 | `200000`, `300000`, `500000` by row on client 3482      |
| `plus_item_rewards+0x04` | u32                            | item_id_1                    | Item ID; `44732` [Guild] Valencia/Edania Elephant Nursery |
| `plus_item_rewards+0x08` | u32                            | item_id_2                    | Item ID; `44733` [Guild] Balenos/Serendia Indomitable Flag Factory |
| `plus_item_rewards+0x0C` | u32                            | item_id_3                    | Item ID; `44734` [Guild] Calpheon/Ulukita Indomitable Flag Factory |

The names are the client 3482 boxes of row `5`; rows `6` and `7` hold
the Tier 2 and Unlimited boxes of the same kinds.

### Reward (16 bytes)

| Offset  | Type     | Field      | Notes                                                             |
| ------- | -------- | ---------- | ----------------------------------------------------------------- |
| `+0x00` | u32      | item_id    | `itemenchant.dbss` item ID; the handler shows its LOC type 0 name |
| `+0x04` | bytes[4] | unknown_04 | `00 00 00 00` in the first three lists, `A4 00 00 00` in the others on client 3482 |
| `+0x08` | u64      | count      | How many of the item                                              |

### Booty (variable: 10 bytes + item IDs)

| Offset  | Type            | Field         | Notes                                                           |
| ------- | --------------- | ------------- | --------------------------------------------------------------- |
| `+0x00` | u16             | territory_key | `territoryinfo.bss` key, LOC type 12 name; `0` to `4` on client 3482 |
| `+0x02` | u64             | item_count    | Number of `item_ids`; `3` on every list of client 3482          |
| `+0x0A` | u32[item_count] | item_ids      | The territory's crown and armor (Temp) and [Guild] Reminiscence of Battle |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 3

### Row (149 bytes)

| Offset  | Type   | Field                        | Notes                     |
| ------- | ------ | ---------------------------- | ------------------------- |
| `+0x00` | u8     | unknown_00                   | `5`, `6`, `7`             |
| `+0x01` | Reward | win_rewards                  | One item, no count before |
| `+0x0D` | Reward | lose_rewards                 |                           |
| `+0x19` | Reward | release_win_rewards          |                           |
| `+0x25` | Reward | release_rewards_0            |                           |
| `+0x31` | Reward | release_rewards_1            |                           |
| `+0x3D` | Reward | release_rewards_2            |                           |
| `+0x49` | Reward | release_rewards_3            |                           |
| `+0x55` | Reward | release_rewards_4            |                           |
| `+0x61` | Reward | release_rewards              |                           |
| `+0x6D` | Reward | plus_medal_rewards           |                           |
| `+0x79` | Reward | plus_item_rewards            |                           |
| `+0x85` | u32    | unknown_plus_item_rewards_00 |                           |
| `+0x89` | u32    | item_id_1                    |                           |
| `+0x8D` | u32    | item_id_2                    |                           |
| `+0x91` | u32    | item_id_3                    |                           |

### Reward (12 bytes)

| Offset  | Type | Field   | Notes |
| ------- | ---- | ------- | ----- |
| `+0x00` | u32  | item_id |       |
| `+0x04` | u64  | count   |       |

## Layout 2

### Row (137 bytes)

| Offset  | Type   | Field                        | Notes                     |
| ------- | ------ | ---------------------------- | ------------------------- |
| `+0x00` | u8     | unknown_00                   | `5`, `6`, `7`             |
| `+0x01` | Reward | win_rewards                  | One item, no count before |
| `+0x0D` | Reward | lose_rewards                 |                           |
| `+0x19` | Reward | release_win_rewards          |                           |
| `+0x25` | Reward | release_rewards_0            |                           |
| `+0x31` | Reward | release_rewards_1            |                           |
| `+0x3D` | Reward | release_rewards_2            |                           |
| `+0x49` | Reward | release_rewards_3            |                           |
| `+0x55` | Reward | release_rewards_4            |                           |
| `+0x61` | Reward | release_rewards              |                           |
| `+0x6D` | Reward | plus_medal_rewards           |                           |
| `+0x79` | Reward | plus_item_rewards            |                           |
| `+0x85` | u32    | unknown_plus_item_rewards_00 |                           |

## Layout 1

### Row (133 bytes)

| Offset  | Type   | Field               | Notes                     |
| ------- | ------ | ------------------- | ------------------------- |
| `+0x00` | u8     | unknown_00          | `5`, `6`, `7`             |
| `+0x01` | Reward | win_rewards         | One item, no count before |
| `+0x0D` | Reward | lose_rewards        |                           |
| `+0x19` | Reward | release_win_rewards |                           |
| `+0x25` | Reward | release_rewards_0   |                           |
| `+0x31` | Reward | release_rewards_1   |                           |
| `+0x3D` | Reward | release_rewards_2   |                           |
| `+0x49` | Reward | release_rewards_3   |                           |
| `+0x55` | Reward | release_rewards_4   |                           |
| `+0x61` | Reward | release_rewards     |                           |
| `+0x6D` | Reward | plus_medal_rewards  |                           |
| `+0x79` | Reward | plus_item_rewards   |                           |

## Field Names

The lists take the names of the Conquest War columns of the `SiegeReward`
sheet of the version 1784 server datasheets, where they are single items:
`MajorWinMedal_ItemKey`, `MajorLoseMedal_ItemKey`,
`MajorReleaseWinMedal_ItemKey`, `MajorReleaseMedal_ItemKey_0` to `_4`,
`MajorReleaseMedal_ItemKey`, `MajorPlusMedal_ItemKey` with `PlusMedal_Major`
(`5`) and `PlusItem_Major` (`44391`, Battlefield Glory, the same item as
client 3482's `plus_item_rewards`). That sheet's item IDs are older boxes of
the same names (Glorious Victor Reward `45964`, Fighting Spirit Reward
`45971`, Burning Spirit Reward (V) to (I) `45965` to `45969`). The LOC type
0 text of each client 3482 box confirms the list: "How to Obtain: Tier 1
Conquest War victory", "defeat", "Score 1st" to "Score 6th" and
"liberation", so `Release` is the liberation and `ReleaseWin` the first
score place. The same columns name the Major Rewards of
[`siegerewarddata.bss`](siegerewarddata_bss.md).

The booty lists match the `BootyItem_0` to `BootyItem_4` columns of the
same sheet's service type `1` (DEV) and `3` (KOR_REAL) rows
(`731901,731906,45113` to `731905,731910,45113`, 5 of 5; the other
service types list the permanent `23381,23386` and so on), and
`territory_key` the suffix: each list holds the Temp copies of the crown
and armor that `territoryinfo.bss` gives the lord of that territory in
`booty_item_ids` (Silver Mane for `0` Balenos, Blue Lion for `1`
Serendia, Golden Eagle for `2` Calpheon, Asula for `3` Mediah, Aal for
`4` Valencia).

## Notes

- Clients 3474 and later use Layout 4 (1,409 bytes on client 3482).
  Client 3251 uses Layout 3: one item per list with no counts (581
  bytes). Client 3229 uses Layout 2, with the u32 and without the three
  item IDs (545 bytes): it holds the `200000`, `300000` and `500000` of
  the later clients. Client 3002 uses Layout 1, without the u32 and the
  three item IDs (533 bytes), and the Resplendent Medal of Honor (`15692`)
  as the medal. The file is not in the archives of client 2765 or 1784.
- The three item IDs are the same on all three rows of client 3482: the
  Elephant Nursery and the two Indomitable Flag Factories, guild siege
  buildings.
- The handler (`_bss/majorsiegerewardstaticstatus/`) shows one row per
  item: each row's list items with their count and list, then the three
  item IDs, then each booty list's items with the territory name, in
  file order.
  An item of Layouts 1 to 3 shows like a list with that one item, and a
  client without the three item IDs has no rows for them.

## Open Questions

### The Row u8

`unknown_00` is `5`, `6` and `7`, and the rows' boxes say Tier 1, Tier 2
and Unlimited Conquest War in their LOC text. A siege tier enum where
`1` to `4` are the Node War tiers fits, but no Lua of client 3482 names
such an enum.

### The u32 and the Three Item IDs

`unknown_plus_item_rewards_00` grows by row (`200000`, `300000`,
`500000`), which fits a silver or guild fund amount. The three item IDs
are guild siege building items; whether the row gives them, or allows
them in that tier, is open.
