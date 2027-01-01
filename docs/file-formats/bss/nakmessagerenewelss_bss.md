# `nakmessagerenewelss.bss` Format

## Purpose

The look of every screen-wide message (NAK) that `Panel_NakMessage_Renewel`
shows, one row per message type (306 on client 3482): entering a Safe Zone,
a guild war start, a world boss spawn, a learned skill. Per type the file
holds the display time, the main and the optional sub background texture
with their grid and offsets, up to four text lines with font, colour and
chat flag, the UI effects, the system sounds and the item icon offsets. The
Lua `FromClient_NakMessageRenewelRequest` passes the type to
`ToClient_GetNakMessageRenewelData()` and reads the named fields through
the getters listed in [Field Names](#field-names); the strings it shows come
with the event (`mainStr`, `subStr`), and no getter reads the row's text.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes   | Records                                                   | Row bytes                 |
| ------ | -------------- | ------------------------- | ------- | --------------------------------------------------------- | ------------------------- |
| 4      | 3402 and later | `nakmessagerenewelss.bss` | 170,779 | 306 Row, 612 Background, 1,224 Text, 99 Effect, 152 Sound | 33 to 354, 69 on average  |
| 3      | 3381 to 3396   | `nakmessagerenewelss.bss` | 144,940 | 602 Background, 602 Text, 301 Row, 97 Effect, 150 Sound   | 85 to 138, 102 on average |
| 2      | 2987 to 3373   | `nakmessagerenewelss.bss` | 140,183 | 590 Background, 590 Text, 295 Row, 87 Effect, 144 Sound   | 85 to 138, 102 on average |
| 1      | 2923 to 2978   | `nakmessagerenewelss.bss` | 93,443  | 582 Background, 582 Text, 291 Row, 83 Effect, 141 Sound   | 20 to 73, 37 on average   |

| Layout | File                      | Known             | Unknown        |
| ------ | ------------------------- | ----------------- | -------------- |
| 4      | `nakmessagerenewelss.bss` | 167,719 B (98.2%) | 3,060 B (1.8%) |
| 3      | `nakmessagerenewelss.bss` | 141,930 B (97.9%) | 3,010 B (2.1%) |
| 2      | `nakmessagerenewelss.bss` | 137,233 B (97.9%) | 2,950 B (2.1%) |
| 1      | `nakmessagerenewelss.bss` | 90,533 B (96.9%)  | 2,910 B (3.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `69f3950a631a`  |
| 3561   | Layout 4 | `69f3950a631a`  |
| 3537   | Layout 4 | `69f3950a631a`  |
| 3483   | Layout 4 | `69f3950a631a`  |
| 3482   | Layout 4 | `69f3950a631a`  |
| 3474   | Layout 4 | `69f3950a631a`  |
| 3473   | Layout 4 | `69f3950a631a`  |
| 3464   | Layout 4 | `69f3950a631a`  |
| 3458   | Layout 4 | `69f3950a631a`  |
| 3454   | Layout 4 | `69f3950a631a`  |
| 3444   | Layout 4 | `69f3950a631a`  |
| 3435   | Layout 4 | `69f3950a631a`  |
| 3426   | Layout 4 | `69f3950a631a`  |
| 3418   | Layout 4 | `69f3950a631a`  |
| 3412   | Layout 4 | `69f3950a631a`  |
| 3402   | Layout 4 | `69f3950a631a`  |
| 3396   | Layout 3 | `69f3950a631a`  |
| 3387   | Layout 3 | `69f3950a631a`  |
| 3381   | Layout 3 | `69f3950a631a`  |
| 3373   | Layout 2 | `69f3950a631a`  |
| 3364   | Layout 2 | `69f3950a631a`  |
| 3356   | Layout 2 | `69f3950a631a`  |
| 3349   | Layout 2 | `69f3950a631a`  |
| 3342   | Layout 2 | `69f3950a631a`  |
| 3335   | Layout 2 | `69f3950a631a`  |
| 3326   | Layout 2 | `69f3950a631a`  |
| 3321   | Layout 2 | `69f3950a631a`  |
| 3314   | Layout 2 | `69f3950a631a`  |
| 3303   | Layout 2 | `69f3950a631a`  |
| 3302   | Layout 2 | `69f3950a631a`  |
| 3293   | Layout 2 | `69f3950a631a`  |
| 3283   | Layout 2 | `69f3950a631a`  |
| 3275   | Layout 2 | `69f3950a631a`  |
| 3267   | Layout 2 | `69f3950a631a`  |
| 3258   | Layout 2 | `69f3950a631a`  |
| 3251   | Layout 2 | `69f3950a631a`  |
| 3242   | Layout 2 | `69f3950a631a`  |
| 3235   | Layout 2 | `69f3950a631a`  |
| 3229   | Layout 2 | `69f3950a631a`  |
| 3212   | Layout 2 | `69f3950a631a`  |
| 3203   | Layout 2 | `69f3950a631a`  |
| 3193   | Layout 2 | `69f3950a631a`  |
| 3186   | Layout 2 | `69f3950a631a`  |
| 3177   | Layout 2 | `69f3950a631a`  |
| 3169   | Layout 2 | `69f3950a631a`  |
| 3158   | Layout 2 | `69f3950a631a`  |
| 3151   | Layout 2 | `69f3950a631a`  |
| 3144   | Layout 2 | `69f3950a631a`  |
| 3133   | Layout 2 | `69f3950a631a`  |
| 3125   | Layout 2 | `69f3950a631a`  |
| 3118   | Layout 2 | `69f3950a631a`  |
| 3111   | Layout 2 | `69f3950a631a`  |
| 3103   | Layout 2 | `69f3950a631a`  |
| 3095   | Layout 2 | `69f3950a631a`  |
| 3086   | Layout 2 | `69f3950a631a`  |
| 3072   | Layout 2 | `69f3950a631a`  |
| 3062   | Layout 2 | `69f3950a631a`  |
| 3052   | Layout 2 | `69f3950a631a`  |
| 3045   | Layout 2 | `69f3950a631a`  |
| 3037   | Layout 2 | `69f3950a631a`  |
| 3030   | Layout 2 | `69f3950a631a`  |
| 3021   | Layout 2 | `69f3950a631a`  |
| 3012   | Layout 2 | `69f3950a631a`  |
| 3002   | Layout 2 | `69f3950a631a`  |
| 2995   | Layout 2 | `69f3950a631a`  |
| 2987   | Layout 2 | `69f3950a631a`  |
| 2978   | Layout 1 | `69f3950a631a`  |
| 2970   | Layout 1 | `69f3950a631a`  |
| 2959   | Layout 1 | `69f3950a631a`  |
| 2951   | Layout 1 | `69f3950a631a`  |
| 2942   | Layout 1 | `69f3950a631a`  |
| 2935   | Layout 1 | `69f3950a631a`  |
| 2932   | Layout 1 | `69f3950a631a`  |
| 2923   | Layout 1 | `69f3950a631a`  |
| 2919   | No file  | `69f3950a631a`  |
| 2907   | No file  | `69f3950a631a`  |
| 2900   | No file  | `69f3950a631a`  |
| 2891   | No file  | `69f3950a631a`  |
| 2882   | No file  | `69f3950a631a`  |
| 2872   | No file  | `69f3950a631a`  |
| 2863   | No file  | `69f3950a631a`  |
| 2855   | No file  | `69f3950a631a`  |
| 2849   | No file  | `69f3950a631a`  |
| 2844   | No file  | `69f3950a631a`  |
| 2834   | No file  | `69f3950a631a`  |
| 2825   | No file  | `69f3950a631a`  |
| 2819   | No file  | `69f3950a631a`  |
| 2811   | No file  | `69f3950a631a`  |
| 2803   | No file  | `69f3950a631a`  |
| 2794   | No file  | `69f3950a631a`  |
| 2783   | No file  | `69f3950a631a`  |
| 2774   | No file  | `69f3950a631a`  |
| 2765   | No file  | `69f3950a631a`  |
| 2756   | No file  | `69f3950a631a`  |
| 2750   | No file  | `69f3950a631a`  |
| 2743   | No file  | `69f3950a631a`  |
| 2736   | No file  | `69f3950a631a`  |
| 2726   | No file  | `69f3950a631a`  |
| 2717   | No file  | `69f3950a631a`  |
| 2709   | No file  | `69f3950a631a`  |
| 2703   | No file  | `69f3950a631a`  |
| 2695   | No file  | `69f3950a631a`  |
| 2684   | No file  | `69f3950a631a`  |
| 2672   | No file  | `69f3950a631a`  |
| 2665   | No file  | `69f3950a631a`  |
| 2657   | No file  | `69f3950a631a`  |
| 2649   | No file  | `69f3950a631a`  |
| 2644   | No file  | `69f3950a631a`  |
| 2637   | No file  | `69f3950a631a`  |
| 2629   | No file  | `69f3950a631a`  |
| 2619   | No file  | `69f3950a631a`  |
| 2612   | No file  | `69f3950a631a`  |
| 2606   | No file  | `69f3950a631a`  |
| 2602   | No file  | `69f3950a631a`  |
| 2601   | No file  | `69f3950a631a`  |
| 2592   | No file  | `69f3950a631a`  |
| 2583   | No file  | `69f3950a631a`  |
| 2575   | No file  | `69f3950a631a`  |
| 2567   | No file  | `69f3950a631a`  |
| 2560   | No file  | `69f3950a631a`  |
| 2553   | No file  | `69f3950a631a`  |
| 2545   | No file  | `69f3950a631a`  |
| 2538   | No file  | `69f3950a631a`  |
| 2529   | No file  | `69f3950a631a`  |
| 2519   | No file  | `69f3950a631a`  |
| 2513   | No file  | `69f3950a631a`  |
| 2510   | No file  | `69f3950a631a`  |
| 2507   | No file  | `69f3950a631a`  |
| 2503   | No file  | `69f3950a631a`  |
| 2498   | No file  | `69f3950a631a`  |
| 2492   | No file  | `69f3950a631a`  |
| 2487   | No file  | `69f3950a631a`  |
| 2480   | No file  | `69f3950a631a`  |
| 2474   | No file  | `69f3950a631a`  |
| 2468   | No file  | `69f3950a631a`  |
| 2460   | No file  | `69f3950a631a`  |
| 2453   | No file  | `69f3950a631a`  |
| 2444   | No file  | `69f3950a631a`  |
| 2438   | No file  | `69f3950a631a`  |
| 2434   | No file  | `69f3950a631a`  |
| 2429   | No file  | `69f3950a631a`  |
| 2421   | No file  | `69f3950a631a`  |
| 2414   | No file  | `69f3950a631a`  |
| 2407   | No file  | `69f3950a631a`  |
| 2401   | No file  | `69f3950a631a`  |
| 2397   | No file  | `69f3950a631a`  |
| 2393   | No file  | `69f3950a631a`  |
| 2384   | No file  | `69f3950a631a`  |
| 2378   | No file  | `69f3950a631a`  |
| 2372   | No file  | `69f3950a631a`  |
| 2358   | No file  | `69f3950a631a`  |
| 2352   | No file  | `69f3950a631a`  |
| 2347   | No file  | `69f3950a631a`  |
| 2343   | No file  | `69f3950a631a`  |
| 2335   | No file  | `69f3950a631a`  |
| 2327   | No file  | `69f3950a631a`  |
| 2324   | No file  | `69f3950a631a`  |
| 2319   | No file  | `69f3950a631a`  |
| 2313   | No file  | `69f3950a631a`  |
| 2308   | No file  | `69f3950a631a`  |
| 2302   | No file  | `69f3950a631a`  |
| 2295   | No file  | `69f3950a631a`  |
| 2290   | No file  | `69f3950a631a`  |
| 2284   | No file  | `69f3950a631a`  |
| 2276   | No file  | `69f3950a631a`  |
| 2269   | No file  | `69f3950a631a`  |
| 2259   | No file  | `69f3950a631a`  |
| 2250   | No file  | `69f3950a631a`  |
| 2243   | No file  | `69f3950a631a`  |
| 2235   | No file  | `69f3950a631a`  |
| 2229   | No file  | `69f3950a631a`  |
| 2224   | No file  | `69f3950a631a`  |
| 2218   | No file  | `69f3950a631a`  |
| 2215   | No file  | `69f3950a631a`  |
| 2207   | No file  | `69f3950a631a`  |
| 2203   | No file  | `69f3950a631a`  |
| 2196   | No file  | `69f3950a631a`  |
| 2192   | No file  | `69f3950a631a`  |
| 2189   | No file  | `69f3950a631a`  |
| 2183   | No file  | `69f3950a631a`  |
| 2179   | No file  | `69f3950a631a`  |
| 2171   | No file  | `69f3950a631a`  |
| 2163   | No file  | `69f3950a631a`  |
| 2156   | No file  | `69f3950a631a`  |
| 2151   | No file  | `69f3950a631a`  |
| 2147   | No file  | `69f3950a631a`  |
| 2142   | No file  | `69f3950a631a`  |
| 2138   | No file  | `69f3950a631a`  |
| 2134   | No file  | `69f3950a631a`  |
| 2130   | No file  | `69f3950a631a`  |
| 2122   | No file  | `69f3950a631a`  |
| 2107   | No file  | `69f3950a631a`  |
| 2098   | No file  | `69f3950a631a`  |
| 2089   | No file  | `69f3950a631a`  |
| 2081   | No file  | `69f3950a631a`  |
| 2073   | No file  | `69f3950a631a`  |
| 2067   | No file  | `69f3950a631a`  |
| 2063   | No file  | `69f3950a631a`  |
| 2059   | No file  | `69f3950a631a`  |
| 2052   | No file  | `69f3950a631a`  |
| 2044   | No file  | `69f3950a631a`  |
| 2039   | No file  | `69f3950a631a`  |
| 2032   | No file  | `69f3950a631a`  |
| 2025   | No file  | `69f3950a631a`  |
| 2011   | No file  | `69f3950a631a`  |
| 2005   | No file  | `69f3950a631a`  |
| 2000   | No file  | `69f3950a631a`  |
| 1996   | No file  | `69f3950a631a`  |
| 1991   | No file  | `69f3950a631a`  |
| 1985   | No file  | `69f3950a631a`  |
| 1980   | No file  | `69f3950a631a`  |
| 1969   | No file  | `69f3950a631a`  |
| 1964   | No file  | `69f3950a631a`  |
| 1958   | No file  | `69f3950a631a`  |
| 1950   | No file  | `69f3950a631a`  |
| 1945   | No file  | `69f3950a631a`  |
| 1937   | No file  | `69f3950a631a`  |
| 1933   | No file  | `69f3950a631a`  |
| 1927   | No file  | `69f3950a631a`  |
| 1921   | No file  | `69f3950a631a`  |
| 1914   | No file  | `69f3950a631a`  |
| 1908   | No file  | `69f3950a631a`  |
| 1897   | No file  | `69f3950a631a`  |
| 1892   | No file  | `69f3950a631a`  |
| 1886   | No file  | `69f3950a631a`  |
| 1881   | No file  | `69f3950a631a`  |
| 1871   | No file  | `69f3950a631a`  |
| 1866   | No file  | `69f3950a631a`  |
| 1862   | No file  | `69f3950a631a`  |
| 1854   | No file  | `69f3950a631a`  |
| 1846   | No file  | `69f3950a631a`  |
| 1838   | No file  | `69f3950a631a`  |
| 1832   | No file  | `69f3950a631a`  |
| 1826   | No file  | `69f3950a631a`  |
| 1822   | No file  | `69f3950a631a`  |
| 1818   | No file  | `69f3950a631a`  |
| 1804   | No file  | `69f3950a631a`  |
| 1794   | No file  | `69f3950a631a`  |
| 1790   | No file  | `69f3950a631a`  |
| 1784   | No file  | `69f3950a631a`  |
| 1774   | No file  | `69f3950a631a`  |
| 1771   | No file  | `69f3950a631a`  |
| 1762   | No file  | `69f3950a631a`  |
| 1759   | No file  | `69f3950a631a`  |
| 1754   | No file  | `69f3950a631a`  |
| 1749   | No file  | `69f3950a631a`  |
| 1743   | No file  | `69f3950a631a`  |
| 1737   | No file  | `69f3950a631a`  |
| 1731   | No file  | `69f3950a631a`  |
| 1725   | No file  | `69f3950a631a`  |
| 1717   | No file  | `69f3950a631a`  |
| 1710   | No file  | `69f3950a631a`  |
| 1704   | No file  | `69f3950a631a`  |
| 1698   | No file  | `69f3950a631a`  |
| 1690   | No file  | `69f3950a631a`  |
| 1685   | No file  | `69f3950a631a`  |
| 1680   | No file  | `69f3950a631a`  |
| 1674   | No file  | `69f3950a631a`  |
| 1668   | No file  | `69f3950a631a`  |
| 1659   | No file  | `69f3950a631a`  |
| 1649   | No file  | `69f3950a631a`  |
| 1642   | No file  | `69f3950a631a`  |
| 1636   | No file  | `69f3950a631a`  |
| 1628   | No file  | `69f3950a631a`  |
| 1622   | No file  | `69f3950a631a`  |
| 1614   | No file  | `69f3950a631a`  |
| 1608   | No file  | `69f3950a631a`  |
| 1602   | No file  | `69f3950a631a`  |
| 1598   | No file  | `69f3950a631a`  |
| 1594   | No file  | `69f3950a631a`  |
| 1590   | No file  | `69f3950a631a`  |
| 1587   | No file  | `69f3950a631a`  |
| 1584   | No file  | `69f3950a631a`  |
| 1579   | No file  | `69f3950a631a`  |
| 1572   | No file  | `69f3950a631a`  |
| 1565   | No file  | `69f3950a631a`  |
| 1559   | No file  | `69f3950a631a`  |
| 1554   | No file  | `69f3950a631a`  |
| 1547   | No file  | `69f3950a631a`  |
| 1537   | No file  | `69f3950a631a`  |
| 1529   | No file  | `69f3950a631a`  |
| 1524   | No file  | `69f3950a631a`  |
| 1519   | No file  | `69f3950a631a`  |
| 1509   | No file  | `69f3950a631a`  |
| 1506   | No file  | `69f3950a631a`  |
| 1504   | No file  | `69f3950a631a`  |
| 1500   | No file  | `69f3950a631a`  |
| 1493   | No file  | `69f3950a631a`  |
| 1489   | No file  | `69f3950a631a`  |
| 1485   | No file  | `69f3950a631a`  |
| 1481   | No file  | `69f3950a631a`  |
| 1474   | No file  | `69f3950a631a`  |
| 1466   | No file  | `69f3950a631a`  |
| 1462   | No file  | `69f3950a631a`  |
| 1459   | No file  | `69f3950a631a`  |
| 1453   | No file  | `69f3950a631a`  |
| 1450   | No file  | `69f3950a631a`  |
| 1445   | No file  | `69f3950a631a`  |
| 1439   | No file  | `69f3950a631a`  |
| 1433   | No file  | `69f3950a631a`  |
| 1430   | No file  | `69f3950a631a`  |
| 1426   | No file  | `69f3950a631a`  |
| 1421   | No file  | `69f3950a631a`  |
| 1417   | No file  | `69f3950a631a`  |
| 1416   | No file  | `69f3950a631a`  |
| 1409   | No file  | `69f3950a631a`  |
| 1405   | No file  | `69f3950a631a`  |
| 1401   | No file  | `69f3950a631a`  |
| 1396   | No file  | `69f3950a631a`  |
| 1391   | No file  | `69f3950a631a`  |
| 1390   | No file  | `69f3950a631a`  |
| 1386   | No file  | `69f3950a631a`  |
| 1381   | No file  | `69f3950a631a`  |
| 1379   | No file  | `69f3950a631a`  |
| 1372   | No file  | `69f3950a631a`  |
| 1366   | No file  | `69f3950a631a`  |
| 1364   | No file  | `69f3950a631a`  |
| 1363   | No file  | `69f3950a631a`  |
| 1360   | No file  | `69f3950a631a`  |
| 1358   | No file  | `69f3950a631a`  |
| 1355   | No file  | `69f3950a631a`  |
| 1351   | No file  | `69f3950a631a`  |
| 1348   | No file  | `69f3950a631a`  |
| 1346   | No file  | `69f3950a631a`  |
| 1341   | No file  | `69f3950a631a`  |
| 1340   | No file  | `69f3950a631a`  |
| 1338   | No file  | `69f3950a631a`  |
| 1335   | No file  | `69f3950a631a`  |
| 1333   | No file  | `69f3950a631a`  |
| 1329   | No file  | `69f3950a631a`  |
| 1327   | No file  | `69f3950a631a`  |
| 1324   | No file  | `69f3950a631a`  |
| 1321   | No file  | `69f3950a631a`  |
| 1319   | No file  | `69f3950a631a`  |
| 1318   | No file  | `69f3950a631a`  |
| 1316   | No file  | `69f3950a631a`  |
| 1313   | No file  | `69f3950a631a`  |
| 1311   | No file  | `69f3950a631a`  |
| 1309   | No file  | `69f3950a631a`  |
| 1304   | No file  | `69f3950a631a`  |
| 1292   | No file  | `69f3950a631a`  |
| 1286   | No file  | `69f3950a631a`  |
| 1280   | No file  | `69f3950a631a`  |
| 1276   | No file  | `69f3950a631a`  |
| 1267   | No file  | `69f3950a631a`  |
| 1261   | No file  | `69f3950a631a`  |
| 1256   | No file  | `69f3950a631a`  |
| 1250   | No file  | `69f3950a631a`  |
| 1246   | No file  | `69f3950a631a`  |
| 1239   | No file  | `69f3950a631a`  |
| 1230   | No file  | `69f3950a631a`  |
| 1226   | No file  | `69f3950a631a`  |
| 1220   | No file  | `69f3950a631a`  |
| 1217   | No file  | `69f3950a631a`  |
| 1211   | No file  | `69f3950a631a`  |
| 1210   | No file  | `69f3950a631a`  |
| 1208   | No file  | `69f3950a631a`  |
| 1203   | No file  | `69f3950a631a`  |
| 1197   | No file  | `69f3950a631a`  |
| 1194   | No file  | `69f3950a631a`  |
| 1192   | No file  | `69f3950a631a`  |
| 1187   | No file  | `69f3950a631a`  |
| 1183   | No file  | `69f3950a631a`  |
| 1177   | No file  | `69f3950a631a`  |
| 1173   | No file  | `69f3950a631a`  |
| 1167   | No file  | `69f3950a631a`  |
| 1164   | No file  | `69f3950a631a`  |
| 1156   | No file  | `69f3950a631a`  |
| 1149   | No file  | `69f3950a631a`  |
| 1144   | No file  | `69f3950a631a`  |
| 1137   | No file  | `69f3950a631a`  |
| 1132   | No file  | `69f3950a631a`  |
| 1127   | No file  | `69f3950a631a`  |
| 1122   | No file  | `69f3950a631a`  |
| 1118   | No file  | `69f3950a631a`  |
| 1114   | No file  | `69f3950a631a`  |
| 1109   | No file  | `69f3950a631a`  |
| 1102   | No file  | `69f3950a631a`  |
| 1096   | No file  | `69f3950a631a`  |
| 1088   | No file  | `69f3950a631a`  |
| 1081   | No file  | `69f3950a631a`  |
| 1076   | No file  | `69f3950a631a`  |
| 1069   | No file  | `69f3950a631a`  |
| 1064   | No file  | `69f3950a631a`  |
| 1058   | No file  | `69f3950a631a`  |
| 1051   | No file  | `69f3950a631a`  |
| 1044   | No file  | `69f3950a631a`  |
| 1036   | No file  | `69f3950a631a`  |
| 1026   | No file  | `69f3950a631a`  |
| 1016   | No file  | `69f3950a631a`  |
| 1009   | No file  | `69f3950a631a`  |
| 1005   | No file  | `69f3950a631a`  |
| 1000   | No file  | `69f3950a631a`  |
| 998    | No file  | `69f3950a631a`  |
| 990    | No file  | `69f3950a631a`  |
| 979    | No file  | `69f3950a631a`  |
| 972    | No file  | `69f3950a631a`  |
| 963    | No file  | `69f3950a631a`  |
| 955    | No file  | `69f3950a631a`  |
| 946    | No file  | `69f3950a631a`  |
| 938    | No file  | `69f3950a631a`  |
| 927    | No file  | `69f3950a631a`  |
| 911    | No file  | `69f3950a631a`  |
| 904    | No file  | `69f3950a631a`  |
| 899    | No file  | `69f3950a631a`  |
| 894    | No file  | `69f3950a631a`  |
| 885    | No file  | `69f3950a631a`  |
| 879    | No file  | `69f3950a631a`  |
| 872    | No file  | `69f3950a631a`  |
| 864    | No file  | `69f3950a631a`  |
| 855    | No file  | `69f3950a631a`  |
| 853    | No file  | `69f3950a631a`  |
| 845    | No file  | `69f3950a631a`  |
| 837    | No file  | `69f3950a631a`  |
| 829    | No file  | `69f3950a631a`  |
| 822    | No file  | `69f3950a631a`  |
| 814    | No file  | `69f3950a631a`  |
| 805    | No file  | `69f3950a631a`  |
| 794    | No file  | `69f3950a631a`  |
| 787    | No file  | `69f3950a631a`  |
| 780    | No file  | `69f3950a631a`  |
| 771    | No file  | `69f3950a631a`  |
| 760    | No file  | `69f3950a631a`  |
| 748    | No file  | `69f3950a631a`  |
| 741    | No file  | `69f3950a631a`  |
| 736    | No file  | `69f3950a631a`  |
| 731    | No file  | `69f3950a631a`  |
| 723    | No file  | `69f3950a631a`  |
| 711    | No file  | `69f3950a631a`  |
| 707    | No file  | `69f3950a631a`  |
| 697    | No file  | `69f3950a631a`  |
| 689    | No file  | `69f3950a631a`  |
| 683    | No file  | `69f3950a631a`  |
| 678    | No file  | `69f3950a631a`  |
| 670    | No file  | `69f3950a631a`  |
| 661    | No file  | `69f3950a631a`  |
| 656    | No file  | `69f3950a631a`  |
| 652    | No file  | `69f3950a631a`  |
| 643    | No file  | `69f3950a631a`  |
| 637    | No file  | `69f3950a631a`  |
| 630    | No file  | `69f3950a631a`  |
| 627    | No file  | `69f3950a631a`  |
| 621    | No file  | `69f3950a631a`  |
| 617    | No file  | `69f3950a631a`  |
| 615    | No file  | `69f3950a631a`  |
| 606    | No file  | `69f3950a631a`  |
| 599    | No file  | `69f3950a631a`  |
| 592    | No file  | `69f3950a631a`  |
| 586    | No file  | `69f3950a631a`  |
| 577    | No file  | `69f3950a631a`  |
| 569    | No file  | `69f3950a631a`  |
| 561    | No file  | `69f3950a631a`  |
| 554    | No file  | `69f3950a631a`  |
| 542    | No file  | `69f3950a631a`  |
| 532    | No file  | `69f3950a631a`  |
| 531    | No file  | `69f3950a631a`  |
| 526    | No file  | `69f3950a631a`  |
| 521    | No file  | `69f3950a631a`  |
| 517    | No file  | `69f3950a631a`  |
| 510    | No file  | `69f3950a631a`  |
| 508    | No file  | `69f3950a631a`  |
| 504    | No file  | `69f3950a631a`  |
| 497    | No file  | `69f3950a631a`  |
| 491    | No file  | `69f3950a631a`  |
| 485    | No file  | `69f3950a631a`  |
| 478    | No file  | `69f3950a631a`  |
| 472    | No file  | `69f3950a631a`  |
| 466    | No file  | `69f3950a631a`  |
| 457    | No file  | `69f3950a631a`  |
| 452    | No file  | `69f3950a631a`  |
| 449    | No file  | `69f3950a631a`  |
| 435    | No file  | `69f3950a631a`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                                                      |
| --------------------- | -------- | ------------------------------------------------------------------------- |
| `languagedata_en.loc` | Optional | The text lines: LOC type 132, `str_id1` = `nak_message_type`, `str_id4` = line (`0` main, `1` sub, `2` and `3` the extra lines) |

All multi-byte values are little-endian.

## Layout 4

### File Layout

No `PABR` magic and no string table.

| Offset  | Type       | Field | Notes                                                        |
| ------- | ---------- | ----- | ------------------------------------------------------------ |
| `+0x00` | u32        | count | Number of rows; `306` on client 3482                         |
| `+0x04` | Row[count] | rows  | Back to back to the end of the file; see Row                 |

### Row (variable: 66 bytes + backgrounds, texts, effects and sounds)

On client 3482 the rows are in key order and `nak_message_type` equals the
row index on all 306 rows. Each `is_exist_*` flag is `1` exactly on the rows
whose part holds data, on all 306 rows of client 3482.

| Offset                 | Type                | Field               | Notes                                                                    |
| ---------------------- | ------------------- | ------------------- | ------------------------------------------------------------------------ |
| `+0x00`                | u8                  | is_exist_sub_bg     | `1` when `sub_bg` has a texture; 32 rows                                 |
| `+0x01`                | u8                  | is_exist_sub_text   | `1` when `sub_text` has text; 188 rows                                   |
| `+0x02`                | u8                  | is_exist_sub_text2  | `1` when `sub_text2` has text; 1 row                                     |
| `+0x03`                | u8                  | is_exist_sub_text3  | `1` when `sub_text3` has text; 1 row                                     |
| `+0x04`                | u8                  | is_exist_effect_bg  | `1` when `effects` is not empty; 72 rows                                 |
| `+0x05`                | u8                  | is_exist_sound_list | `1` when `sounds` is not empty; 146 rows                                 |
| `+0x06`                | u8                  | is_exist_icon       | `1` on the 55 rows whose icon fields differ from `0` and `42.0`          |
| `+0x07`                | u32                 | nak_message_type    | Row key, the `__eNakMessage_*` value the Lua passes                      |
| `+0x0B`                | u16                 | unknown_0b          | `1` on 69 rows, `65535` on 66, `100` on 46, `3` on 44, `200` on 38, `300` on 22, also `2`, `4`, `5`, `10`, `400` |
| `+0x0D`                | f32                 | ani_time            | Seconds the message stays, `_AniTime`; `5.0` on 152 rows, `1.8` to `33.0` |
| `+0x11`                | u8                  | unknown_11          | `1` on 3 rows (`44`, `149`, `154`), else `0` |
| `+0x12`                | u8                  | chat_system_type    | `getChatSystemType()`: the kind of system chat line. `7` on the 7 rows `9` to `15` (territory war tents), else `0` |
| `+0x13`                | u8                  | unknown_13          | `0` on every row                                                         |
| `+0x14`                | u8                  | unknown_14          | `1` on 12 rows, else `0`                                                 |
| `+0x15`                | u8                  | unknown_15          | `1` on 22 rows (`0`, `1`, `92`, `93`, `189` to `205`, `270`), else `0`   |
| `+0x16`                | u32                 | unknown_16          | `1` on every row                                                         |
| `+0x1A`                | u32                 | contents_group_hash | Contents group key as the client's string hash; see [Contents Groups](#contents-groups) |
| `+0x1E`                | Background          | main_bg             | See Background                                                           |
| `main_bg+0x00`         | Background          | sub_bg              | Empty texture on the rows without `is_exist_sub_bg`                      |
| `sub_bg+0x00`          | Text                | main_text           | See Text; text on every row                                              |
| `main_text+0x00`       | Text                | sub_text            | Empty strings on the rows without `is_exist_sub_text`                    |
| `sub_text+0x00`        | Text                | sub_text2           | Text on row `297` only                                                   |
| `sub_text2+0x00`       | Text                | sub_text3           | Text on row `297` only                                                   |
| `sub_text3+0x00`       | u32                 | effect_count        | `getEffectFileCount()`; `0` to `4`                                       |
| `sub_text3+0x04`       | Effect[effect_count]| effects             | See Effect                                                               |
| `effects+0x00`         | u32                 | sound_count         | `getSoundListCount()`; `0` to `2`                                        |
| `effects+0x04`         | Sound[sound_count]  | sounds              | See Sound                                                                |
| `sounds+0x00`          | f32                 | icon_span_y         | `getIconSpanY()`: vertical offset of the item icon; `0.0` on 251 rows, `-30.0` to `118.0` |
| `sounds+0x04`          | f32[4]              | icon_uv             | Part of the icon texture in pixels, `x1, y1, x2, y2`: `0, 0, 42, 42` on 303 rows, `0, 0, 144, 144` (`82`), `0, 0, 308, 280` (`83`), `0, 0, 360, 360` (`264`) |
| `sounds+0x14`          | f32[2]              | icon_size           | `getIconSize()`: `42.0, 42.0` on 297 rows, `44.0` to `100.0` (both the same) on 9         |

### Background (variable: 85 bytes + texture ID)

| Offset            | Type   | Field      | Notes                                                                              |
| ----------------- | ------ | ---------- | ---------------------------------------------------------------------------------- |
| `+0x00`           | str8   | texture_id | UI texture ID, `getMainBgTID()` / `getSubBgTID()` (`NakMessage_NakBG_Safety_01`, `Combine_Etc_JinWorldBoss_Nak_BG`) |
| `texture_id+0x00` | u8     | use_grid   | `getMainBgUseGrid()`: `1` draws the texture as a nine-slice grid; 11 main backgrounds, no sub background |
| `texture_id+0x01` | f32[4] | grid_pos_x | `getMainBgGridPosX()`: the four x positions of the grid lines; `0.0` where `use_grid` is `0` |
| `texture_id+0x11` | f32[4] | grid_pos_y | `getMainBgGridPosY()`: the four y positions                                        |
| `texture_id+0x21` | f32[4] | grid_uv_x  | `getMainBgGridUVX()`: the four x texture coordinates                               |
| `texture_id+0x31` | f32[4] | grid_uv_y  | `getMainBgGridUVY()`: the four y texture coordinates                               |
| `texture_id+0x41` | f32    | span_y     | `getMainBgSpanY()`: vertical offset in pixels; `0.0` on 256 main backgrounds, `-110.0` to `70.0` |
| `texture_id+0x45` | f32[2] | size       | `getMainBgSize()`: width and height; `0.0, 0.0` on 288 main backgrounds and 294 sub backgrounds |

The Lua sets the control to `size` when `getMainBgUseFixedSize()` is true,
else to the texture's size. The file has no byte left for that flag; on
client 3482 the last `grid_pos_x` and `grid_pos_y` value equals `size` on
every grid background.

### Text (variable: 33 bytes + text, font and color)

| Offset         | Type  | Field     | Notes                                                                                |
| -------------- | ----- | --------- | ------------------------------------------------------------------------------------ |
| `+0x00`        | str16 | text_kr   | Korean text with `<PAColor>` tags and `{name}` placeholders; LOC type 132 holds the other languages |
| `text_kr+0x00` | str8  | font      | Font name, `getMainTextFont()` (`RealFont_25_Shadhow` on 266 main texts); empty on the lines without text |
| `font+0x00`    | str8  | color     | ARGB colour as hex text, `getMainTextColor()` (`ffdeff6d`, `FFFFEF82`)              |
| `color+0x00`   | u8    | send_chat | `getMainTextSendChat()` / `getSubTextSendChat()`: `1` also posts the line to the system chat; 281 main and 177 sub texts |
| `color+0x01`   | f32   | span_x    | `getMainTextSpanX()`: horizontal offset; `0.0` on every main and sub text, `-55.0` and `55.0` on the extra lines of row `297` |
| `color+0x05`   | f32   | span_y    | `getMainTextSpanY()`: vertical offset                                                |

### Effect (variable: 13 bytes + effect name)

| Offset             | Type  | Field       | Notes                                                                   |
| ------------------ | ----- | ----------- | ----------------------------------------------------------------------- |
| `+0x00`            | str8  | effect_name | `getEffectBgFilePath(index)`: UI effect name (`fui_skillawakenboom_red`, `UI_SiegeWarfare_Win_Red`) |
| `effect_name+0x00` | u8    | loop        | `_loop` of `getEffectBg(index)`; `0` on all 99 effects                  |
| `effect_name+0x01` | i16   | pos_x       | `_posX`: horizontal offset                                              |
| `effect_name+0x03` | i16   | pos_y       | `_posY`: vertical offset                                                |

### Sound (5 bytes)

| Offset  | Type | Field         | Notes                                                                          |
| ------- | ---- | ------------- | ------------------------------------------------------------------------------ |
| `+0x00` | u16  | audio_index   | First argument of `audioPostEvent_SystemUi()`, `_audioIndex`                   |
| `+0x02` | u16  | audio_index_b | Second argument, `_audioIndexB`                                                |
| `+0x04` | u8   | console_play  | `_consolePlay`: `1` also plays it on Xbox; `1` on all 152 sounds               |

## Layout 3

The two extra text lines and their flags are not there yet, and a text line
has no `span_x`.

### Row (variable: 64 bytes + backgrounds, texts, effects and sounds)

| Offset           | Type                 | Field               | Notes                         |
| ---------------- | -------------------- | ------------------- | ----------------------------- |
| `+0x00`          | u8                   | is_exist_sub_bg     |                               |
| `+0x01`          | u8                   | is_exist_sub_text   |                               |
| `+0x02`          | u8                   | is_exist_effect_bg  |                               |
| `+0x03`          | u8                   | is_exist_sound_list |                               |
| `+0x04`          | u8                   | is_exist_icon       |                               |
| `+0x05`          | u32                  | nak_message_type    |                               |
| `+0x09`          | u16                  | unknown_0b          |                               |
| `+0x0B`          | f32                  | ani_time            |                               |
| `+0x0F`          | u8                   | unknown_11          |                               |
| `+0x10`          | u8                   | chat_system_type    |                               |
| `+0x11`          | u8                   | unknown_13          |                               |
| `+0x12`          | u8                   | unknown_14          |                               |
| `+0x13`          | u8                   | unknown_15          |                               |
| `+0x14`          | u32                  | unknown_16          |                               |
| `+0x18`          | u32                  | contents_group_hash |                               |
| `+0x1C`          | Background           | main_bg             |                               |
| `main_bg+0x00`   | Background           | sub_bg              |                               |
| `sub_bg+0x00`    | Text                 | main_text           |                               |
| `main_text+0x00` | Text                 | sub_text            |                               |
| `sub_text+0x00`  | u32                  | effect_count        |                               |
| `sub_text+0x04`  | Effect[effect_count] | effects             |                               |
| `effects+0x00`   | u32                  | sound_count         |                               |
| `effects+0x04`   | Sound[sound_count]   | sounds              |                               |
| `sounds+0x00`    | f32                  | icon_span_y         |                               |
| `sounds+0x04`    | f32[4]               | icon_uv             |                               |
| `sounds+0x14`    | f32[2]               | icon_size           |                               |

On client 3396 the five flags match their parts on all 301 rows.

### Text (variable: 29 bytes + text, font and color)

| Offset         | Type  | Field     | Notes |
| -------------- | ----- | --------- | ----- |
| `+0x00`        | str16 | text_kr   |       |
| `text_kr+0x00` | str8  | font      |       |
| `font+0x00`    | str8  | color     |       |
| `color+0x00`   | u8    | send_chat |       |
| `color+0x01`   | f32   | span_y    |       |

## Layout 2

The row has no `chat_system_type`.

### Row (variable: 63 bytes + backgrounds, texts, effects and sounds)

| Offset           | Type                 | Field               | Notes                         |
| ---------------- | -------------------- | ------------------- | ----------------------------- |
| `+0x00`          | u8                   | is_exist_sub_bg     |                               |
| `+0x01`          | u8                   | is_exist_sub_text   |                               |
| `+0x02`          | u8                   | is_exist_effect_bg  |                               |
| `+0x03`          | u8                   | is_exist_sound_list |                               |
| `+0x04`          | u8                   | is_exist_icon       |                               |
| `+0x05`          | u32                  | nak_message_type    |                               |
| `+0x09`          | u16                  | unknown_0b          |                               |
| `+0x0B`          | f32                  | ani_time            |                               |
| `+0x0F`          | u8                   | unknown_11          |                               |
| `+0x10`          | u8                   | unknown_13          |                               |
| `+0x11`          | u8                   | unknown_14          |                               |
| `+0x12`          | u8                   | unknown_15          |                               |
| `+0x13`          | u32                  | unknown_16          |                               |
| `+0x17`          | u32                  | contents_group_hash |                               |
| `+0x1B`          | Background           | main_bg             |                               |
| `main_bg+0x00`   | Background           | sub_bg              |                               |
| `sub_bg+0x00`    | Text                 | main_text           |                               |
| `main_text+0x00` | Text                 | sub_text            |                               |
| `sub_text+0x00`  | u32                  | effect_count        |                               |
| `sub_text+0x04`  | Effect[effect_count] | effects             |                               |
| `effects+0x00`   | u32                  | sound_count         |                               |
| `effects+0x04`   | Sound[sound_count]   | sounds              |                               |
| `sounds+0x00`    | f32                  | icon_span_y         |                               |
| `sounds+0x04`    | f32[4]               | icon_uv             |                               |
| `sounds+0x14`    | f32[2]               | icon_size           |                               |

On client 3373 the five flags match their parts on all 295 rows.

## Layout 1

A background has no grid yet, and the icon has its offset only.

### Row (variable: 39 bytes + backgrounds, texts, effects and sounds)

| Offset           | Type                 | Field               | Notes                         |
| ---------------- | -------------------- | ------------------- | ----------------------------- |
| `+0x00`          | u8                   | is_exist_sub_bg     |                               |
| `+0x01`          | u8                   | is_exist_sub_text   |                               |
| `+0x02`          | u8                   | is_exist_effect_bg  |                               |
| `+0x03`          | u8                   | is_exist_sound_list |                               |
| `+0x04`          | u8                   | is_exist_icon       |                               |
| `+0x05`          | u32                  | nak_message_type    |                               |
| `+0x09`          | u16                  | unknown_0b          |                               |
| `+0x0B`          | f32                  | ani_time            |                               |
| `+0x0F`          | u8                   | unknown_11          |                               |
| `+0x10`          | u8                   | unknown_13          |                               |
| `+0x11`          | u8                   | unknown_14          |                               |
| `+0x12`          | u8                   | unknown_15          |                               |
| `+0x13`          | u32                  | unknown_16          |                               |
| `+0x17`          | u32                  | contents_group_hash |                               |
| `+0x1B`          | Background           | main_bg             |                               |
| `main_bg+0x00`   | Background           | sub_bg              |                               |
| `sub_bg+0x00`    | Text                 | main_text           |                               |
| `main_text+0x00` | Text                 | sub_text            |                               |
| `sub_text+0x00`  | u32                  | effect_count        |                               |
| `sub_text+0x04`  | Effect[effect_count] | effects             |                               |
| `effects+0x00`   | u32                  | sound_count         |                               |
| `effects+0x04`   | Sound[sound_count]   | sounds              |                               |
| `sounds+0x00`    | f32                  | icon_span_y         |                               |

On client 2970 the five flags match their parts on all 291 rows.

### Background (variable: 20 bytes + texture ID)

| Offset            | Type   | Field      | Notes |
| ----------------- | ------ | ---------- | ----- |
| `+0x00`           | str8   | texture_id |       |
| `texture_id+0x00` | f32    | span_y     |       |
| `texture_id+0x04` | f32[2] | size       |       |

## Field Names

Every named field is a getter or member that
[`nakmessage_renewel.luac`](../lua/nakmessage_renewel_luac.md) (client 3482) reads from the row `ToClient_GetNakMessageRenewelData()`
returns. The `is_exist_*` names are the
Lua members `_isExistSubBg` to `_isExistIcon`; the file stores the icon
flag after the sound flag, and each flag matches its part on all 306 rows.
The Background getters are named for the main background; the sub
background has the same getters with `SubBg`, and the Text getters exist
as `getMainText*`, `getSubText*`, `getSubText*2` and `getSubText*3`. In the
Text block the strings are the font and colour (`ToClient_getFontWrapper`,
`tonumber(color, 16)`) and the two floats the spans, so the one byte left is
the chat flag, the only other text getter. No reference sheet or server
table has this table.

Three names rest on the clients where a field and its reader appear together:

| Field              | First client with the field | Script change on the same client |
| ------------------ | --------------------------- | -------------------------------- |
| `icon_uv`          | 2987 | The script cut `0, 0, 42, 42` out of every icon on client 2978. From 2987 on the client passes it an `iconUV` with `x`, `y`, `z` and `w` |
| `icon_size`        | 2987 | The client passes an `iconSize` right after `iconUV`. From client 2995 on the script calls `getIconSize()` instead |
| `chat_system_type` | 3381 | `getChatSystemType()` is not in the script of client 3373. The new byte is `7` on row `12` at once |

## Contents Groups

`contents_group_hash` is the client's string hash (`_common/string_hash.py`
`key_hash`) of a contents group key written in decimal, as in
[`characterstatic.dbss`](../dbss/characterstatic_dbss.md#contents-groups). On
client 3482, 274 rows hold the hash of `0`, and the others are `1880` (11
Rose War rows, `107` to `117`), `1177` (the guild war rows `295` to `301`),
`2137`, `2180`, `1921`, `4034` and `898`.

## Notes

- On client 3482 LOC type 132 has a text for every main and sub line whose
  `text_kr` is not blank, and for the two extra lines of row `297`.
- The Lua handles two types on top of the row: `__eNakMessage_RichMerchantRing`
  and `__eNakMessage_PanOkSeonPersonal` add NPC lines from the `GAME` sheet
  (`LUA_NAKMESSAGE_SHAKATU_MSG_1` and on) and set their own display time.
  The two rows with `ani_time` `33.0`, `149` and `154`, have the
  `Combine_ETC_Nak_MerchantRing_BG` and `Combine_ETC_Nak_Panokseon_BG`
  backgrounds.
- `__eNakMessage_LearnMentalCard` shows the knowledge level icon next to the
  sub text; the level comes from the event, not from the row.
- On client 3482, 70 rows store the text `{empty}` as their main text, in
  `text_kr` and in LOC alike, and rows `285` to `288` store one space as
  their sub text.
- Clients 2923 to 2959 hold the file with a count of `0`, which every layout
  reads; that is why the newest layout's client range starts there.
- [`itemnakmessage.dbss`](../dbss/itemnakmessage_dbss.md) is a different table: the
  rare item lines as `stringtable.bss` keys. It shares no field with this
  one.

## Open Questions

### Display Position and Only Chat

The Lua also calls `getNakMessagePosition()` (`__eNakPosition_Top`,
`__eNakPosition_Center`, else the top edge) and reads `_onlyChat`. The fields
left are `unknown_0b` (u16, `1` to `400` and `65535`), the u8 fields
`unknown_11`, `unknown_13`, `unknown_14` and `unknown_15`, and the u32
`unknown_16` (`1` on every row). `unknown_14` is not `_onlyChat`: two of its
rows, `173` and `261`, send no text to the chat. `unknown_15` could be, but
nothing ties it to the getter. The position needs the client's values of
`__eNakPosition_*`.

### Chat System Types

`chat_system_type` `7` marks the territory war messages, and
`__eChatSystemType_Siege` is the name that fits. The scripts use these names
without their values, so the other values are open.
