# `drawitemstaticstatus.bss` Format

## Purpose

The prizes of the event ticket shop (`panel_event_ticketshop_all`, shown
while `_ContentsGroup_drawEvent` is on): one 26-byte row per prize with
the prize item and count, the coin item a draw costs and the item a lost
draw gives. Each event rewrites the file. On client 3483 the 8 rows are
the `[Event] Agent's Adventures` logs (Subjugation, Gathering, Fishing,
Barter, Training, Hunting, Cooking, Alchemy), drawn with `[Event] Agent's
Adventures` and with `[Event] Agent's Seal` as the lose item; the draw
prompt `LUA_EVENT_TICKETSHOP_POPUP_DESC` reads "There is a chance to
instantly obtain [Event] Agent's Seal".

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records | Row bytes |
| ------ | -------------- | -------------------------- | ----- | ------- | --------- |
| 1      | 1818 and later | `drawitemstaticstatus.bss` | 228   | 8 Row   | 26        |

| Layout | File                       | Known         | Unknown      |
| ------ | -------------------------- | ------------- | ------------ |
| 1      | `drawitemstaticstatus.bss` | 164 B (71.9%) | 64 B (28.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `b08d8dd06cfa`  |
| 3561   | Layout 1 | `b08d8dd06cfa`  |
| 3537   | Layout 1 | `b08d8dd06cfa`  |
| 3483   | Layout 1 | `b08d8dd06cfa`  |
| 3482   | Layout 1 | `b08d8dd06cfa`  |
| 3474   | Layout 1 | `b08d8dd06cfa`  |
| 3473   | Layout 1 | `b08d8dd06cfa`  |
| 3464   | Layout 1 | `b08d8dd06cfa`  |
| 3458   | Layout 1 | `b08d8dd06cfa`  |
| 3454   | Layout 1 | `b08d8dd06cfa`  |
| 3444   | Layout 1 | `b08d8dd06cfa`  |
| 3435   | Layout 1 | `b08d8dd06cfa`  |
| 3426   | Layout 1 | `b08d8dd06cfa`  |
| 3418   | Layout 1 | `b08d8dd06cfa`  |
| 3412   | Layout 1 | `b08d8dd06cfa`  |
| 3402   | Layout 1 | `b08d8dd06cfa`  |
| 3396   | Layout 1 | `b08d8dd06cfa`  |
| 3387   | Layout 1 | `b08d8dd06cfa`  |
| 3381   | Layout 1 | `b08d8dd06cfa`  |
| 3373   | Layout 1 | `b08d8dd06cfa`  |
| 3364   | Layout 1 | `b08d8dd06cfa`  |
| 3356   | Layout 1 | `b08d8dd06cfa`  |
| 3349   | Layout 1 | `b08d8dd06cfa`  |
| 3342   | Layout 1 | `b08d8dd06cfa`  |
| 3335   | Layout 1 | `b08d8dd06cfa`  |
| 3326   | Layout 1 | `b08d8dd06cfa`  |
| 3321   | Layout 1 | `b08d8dd06cfa`  |
| 3314   | Layout 1 | `b08d8dd06cfa`  |
| 3303   | Layout 1 | `b08d8dd06cfa`  |
| 3302   | Layout 1 | `b08d8dd06cfa`  |
| 3293   | Layout 1 | `b08d8dd06cfa`  |
| 3283   | Layout 1 | `b08d8dd06cfa`  |
| 3275   | Layout 1 | `b08d8dd06cfa`  |
| 3267   | Layout 1 | `b08d8dd06cfa`  |
| 3258   | Layout 1 | `b08d8dd06cfa`  |
| 3251   | Layout 1 | `b08d8dd06cfa`  |
| 3242   | Layout 1 | `b08d8dd06cfa`  |
| 3235   | Layout 1 | `b08d8dd06cfa`  |
| 3229   | Layout 1 | `b08d8dd06cfa`  |
| 3212   | Layout 1 | `b08d8dd06cfa`  |
| 3203   | Layout 1 | `b08d8dd06cfa`  |
| 3193   | Layout 1 | `b08d8dd06cfa`  |
| 3186   | Layout 1 | `b08d8dd06cfa`  |
| 3177   | Layout 1 | `b08d8dd06cfa`  |
| 3169   | Layout 1 | `b08d8dd06cfa`  |
| 3158   | Layout 1 | `b08d8dd06cfa`  |
| 3151   | Layout 1 | `b08d8dd06cfa`  |
| 3144   | Layout 1 | `b08d8dd06cfa`  |
| 3133   | Layout 1 | `b08d8dd06cfa`  |
| 3125   | Layout 1 | `b08d8dd06cfa`  |
| 3118   | Layout 1 | `b08d8dd06cfa`  |
| 3111   | Layout 1 | `b08d8dd06cfa`  |
| 3103   | Layout 1 | `b08d8dd06cfa`  |
| 3095   | Layout 1 | `b08d8dd06cfa`  |
| 3086   | Layout 1 | `b08d8dd06cfa`  |
| 3072   | Layout 1 | `b08d8dd06cfa`  |
| 3062   | Layout 1 | `b08d8dd06cfa`  |
| 3052   | Layout 1 | `b08d8dd06cfa`  |
| 3045   | Layout 1 | `b08d8dd06cfa`  |
| 3037   | Layout 1 | `b08d8dd06cfa`  |
| 3030   | Layout 1 | `b08d8dd06cfa`  |
| 3021   | Layout 1 | `b08d8dd06cfa`  |
| 3012   | Layout 1 | `b08d8dd06cfa`  |
| 3002   | Layout 1 | `b08d8dd06cfa`  |
| 2995   | Layout 1 | `b08d8dd06cfa`  |
| 2987   | Layout 1 | `b08d8dd06cfa`  |
| 2978   | Layout 1 | `b08d8dd06cfa`  |
| 2970   | Layout 1 | `b08d8dd06cfa`  |
| 2959   | Layout 1 | `b08d8dd06cfa`  |
| 2951   | Layout 1 | `b08d8dd06cfa`  |
| 2942   | Layout 1 | `b08d8dd06cfa`  |
| 2935   | Layout 1 | `b08d8dd06cfa`  |
| 2932   | Layout 1 | `b08d8dd06cfa`  |
| 2923   | Layout 1 | `b08d8dd06cfa`  |
| 2919   | Layout 1 | `b08d8dd06cfa`  |
| 2907   | Layout 1 | `b08d8dd06cfa`  |
| 2900   | Layout 1 | `b08d8dd06cfa`  |
| 2891   | Layout 1 | `b08d8dd06cfa`  |
| 2882   | Layout 1 | `b08d8dd06cfa`  |
| 2872   | Layout 1 | `b08d8dd06cfa`  |
| 2863   | Layout 1 | `b08d8dd06cfa`  |
| 2855   | Layout 1 | `b08d8dd06cfa`  |
| 2849   | Layout 1 | `b08d8dd06cfa`  |
| 2844   | Layout 1 | `b08d8dd06cfa`  |
| 2834   | Layout 1 | `b08d8dd06cfa`  |
| 2825   | Layout 1 | `b08d8dd06cfa`  |
| 2819   | Layout 1 | `b08d8dd06cfa`  |
| 2811   | Layout 1 | `b08d8dd06cfa`  |
| 2803   | Layout 1 | `b08d8dd06cfa`  |
| 2794   | Layout 1 | `b08d8dd06cfa`  |
| 2783   | Layout 1 | `b08d8dd06cfa`  |
| 2774   | Layout 1 | `b08d8dd06cfa`  |
| 2765   | Layout 1 | `b08d8dd06cfa`  |
| 2756   | Layout 1 | `b08d8dd06cfa`  |
| 2750   | Layout 1 | `b08d8dd06cfa`  |
| 2743   | Layout 1 | `b08d8dd06cfa`  |
| 2736   | Layout 1 | `b08d8dd06cfa`  |
| 2726   | Layout 1 | `b08d8dd06cfa`  |
| 2717   | Layout 1 | `b08d8dd06cfa`  |
| 2709   | Layout 1 | `b08d8dd06cfa`  |
| 2703   | Layout 1 | `b08d8dd06cfa`  |
| 2695   | Layout 1 | `b08d8dd06cfa`  |
| 2684   | Layout 1 | `b08d8dd06cfa`  |
| 2672   | Layout 1 | `b08d8dd06cfa`  |
| 2665   | Layout 1 | `b08d8dd06cfa`  |
| 2657   | Layout 1 | `b08d8dd06cfa`  |
| 2649   | Layout 1 | `b08d8dd06cfa`  |
| 2644   | Layout 1 | `b08d8dd06cfa`  |
| 2637   | Layout 1 | `b08d8dd06cfa`  |
| 2629   | Layout 1 | `b08d8dd06cfa`  |
| 2619   | Layout 1 | `b08d8dd06cfa`  |
| 2612   | Layout 1 | `b08d8dd06cfa`  |
| 2606   | Layout 1 | `b08d8dd06cfa`  |
| 2602   | Layout 1 | `b08d8dd06cfa`  |
| 2601   | Layout 1 | `b08d8dd06cfa`  |
| 2592   | Layout 1 | `b08d8dd06cfa`  |
| 2583   | Layout 1 | `b08d8dd06cfa`  |
| 2575   | Layout 1 | `b08d8dd06cfa`  |
| 2567   | Layout 1 | `b08d8dd06cfa`  |
| 2560   | Layout 1 | `b08d8dd06cfa`  |
| 2553   | Layout 1 | `b08d8dd06cfa`  |
| 2545   | Layout 1 | `b08d8dd06cfa`  |
| 2538   | Layout 1 | `b08d8dd06cfa`  |
| 2529   | Layout 1 | `b08d8dd06cfa`  |
| 2519   | Layout 1 | `b08d8dd06cfa`  |
| 2513   | Layout 1 | `b08d8dd06cfa`  |
| 2510   | Layout 1 | `b08d8dd06cfa`  |
| 2507   | Layout 1 | `b08d8dd06cfa`  |
| 2503   | Layout 1 | `b08d8dd06cfa`  |
| 2498   | Layout 1 | `b08d8dd06cfa`  |
| 2492   | Layout 1 | `b08d8dd06cfa`  |
| 2487   | Layout 1 | `b08d8dd06cfa`  |
| 2480   | Layout 1 | `b08d8dd06cfa`  |
| 2474   | Layout 1 | `b08d8dd06cfa`  |
| 2468   | Layout 1 | `b08d8dd06cfa`  |
| 2460   | Layout 1 | `b08d8dd06cfa`  |
| 2453   | Layout 1 | `b08d8dd06cfa`  |
| 2444   | Layout 1 | `b08d8dd06cfa`  |
| 2438   | Layout 1 | `b08d8dd06cfa`  |
| 2434   | Layout 1 | `b08d8dd06cfa`  |
| 2429   | Layout 1 | `b08d8dd06cfa`  |
| 2421   | Layout 1 | `b08d8dd06cfa`  |
| 2414   | Layout 1 | `b08d8dd06cfa`  |
| 2407   | Layout 1 | `b08d8dd06cfa`  |
| 2401   | Layout 1 | `b08d8dd06cfa`  |
| 2397   | Layout 1 | `b08d8dd06cfa`  |
| 2393   | Layout 1 | `b08d8dd06cfa`  |
| 2384   | Layout 1 | `b08d8dd06cfa`  |
| 2378   | Layout 1 | `b08d8dd06cfa`  |
| 2372   | Layout 1 | `b08d8dd06cfa`  |
| 2358   | Layout 1 | `b08d8dd06cfa`  |
| 2352   | Layout 1 | `b08d8dd06cfa`  |
| 2347   | Layout 1 | `b08d8dd06cfa`  |
| 2343   | Layout 1 | `b08d8dd06cfa`  |
| 2335   | Layout 1 | `b08d8dd06cfa`  |
| 2327   | Layout 1 | `b08d8dd06cfa`  |
| 2324   | Layout 1 | `b08d8dd06cfa`  |
| 2319   | Layout 1 | `b08d8dd06cfa`  |
| 2313   | Layout 1 | `b08d8dd06cfa`  |
| 2308   | Layout 1 | `b08d8dd06cfa`  |
| 2302   | Layout 1 | `b08d8dd06cfa`  |
| 2295   | Layout 1 | `b08d8dd06cfa`  |
| 2290   | Layout 1 | `b08d8dd06cfa`  |
| 2284   | Layout 1 | `b08d8dd06cfa`  |
| 2276   | Layout 1 | `b08d8dd06cfa`  |
| 2269   | Layout 1 | `b08d8dd06cfa`  |
| 2259   | Layout 1 | `b08d8dd06cfa`  |
| 2250   | Layout 1 | `b08d8dd06cfa`  |
| 2243   | Layout 1 | `b08d8dd06cfa`  |
| 2235   | Layout 1 | `b08d8dd06cfa`  |
| 2229   | Layout 1 | `b08d8dd06cfa`  |
| 2224   | Layout 1 | `b08d8dd06cfa`  |
| 2218   | Layout 1 | `b08d8dd06cfa`  |
| 2215   | Layout 1 | `b08d8dd06cfa`  |
| 2207   | Layout 1 | `b08d8dd06cfa`  |
| 2203   | Layout 1 | `b08d8dd06cfa`  |
| 2196   | Layout 1 | `b08d8dd06cfa`  |
| 2192   | Layout 1 | `b08d8dd06cfa`  |
| 2189   | Layout 1 | `b08d8dd06cfa`  |
| 2183   | Layout 1 | `b08d8dd06cfa`  |
| 2179   | Layout 1 | `b08d8dd06cfa`  |
| 2171   | Layout 1 | `b08d8dd06cfa`  |
| 2163   | Layout 1 | `b08d8dd06cfa`  |
| 2156   | Layout 1 | `b08d8dd06cfa`  |
| 2151   | Layout 1 | `b08d8dd06cfa`  |
| 2147   | Layout 1 | `b08d8dd06cfa`  |
| 2142   | Layout 1 | `b08d8dd06cfa`  |
| 2138   | Layout 1 | `b08d8dd06cfa`  |
| 2134   | Layout 1 | `b08d8dd06cfa`  |
| 2130   | Layout 1 | `b08d8dd06cfa`  |
| 2122   | Layout 1 | `b08d8dd06cfa`  |
| 2107   | Layout 1 | `b08d8dd06cfa`  |
| 2098   | Layout 1 | `b08d8dd06cfa`  |
| 2089   | Layout 1 | `b08d8dd06cfa`  |
| 2081   | Layout 1 | `b08d8dd06cfa`  |
| 2073   | Layout 1 | `b08d8dd06cfa`  |
| 2067   | Layout 1 | `b08d8dd06cfa`  |
| 2063   | Layout 1 | `b08d8dd06cfa`  |
| 2059   | Layout 1 | `b08d8dd06cfa`  |
| 2052   | Layout 1 | `b08d8dd06cfa`  |
| 2044   | Layout 1 | `b08d8dd06cfa`  |
| 2039   | Layout 1 | `b08d8dd06cfa`  |
| 2032   | Layout 1 | `b08d8dd06cfa`  |
| 2025   | Layout 1 | `b08d8dd06cfa`  |
| 2011   | Layout 1 | `b08d8dd06cfa`  |
| 2005   | Layout 1 | `b08d8dd06cfa`  |
| 2000   | Layout 1 | `b08d8dd06cfa`  |
| 1996   | Layout 1 | `b08d8dd06cfa`  |
| 1991   | Layout 1 | `b08d8dd06cfa`  |
| 1985   | Layout 1 | `b08d8dd06cfa`  |
| 1980   | Layout 1 | `b08d8dd06cfa`  |
| 1969   | Layout 1 | `b08d8dd06cfa`  |
| 1964   | Layout 1 | `b08d8dd06cfa`  |
| 1958   | Layout 1 | `b08d8dd06cfa`  |
| 1950   | Layout 1 | `b08d8dd06cfa`  |
| 1945   | Layout 1 | `b08d8dd06cfa`  |
| 1937   | Layout 1 | `b08d8dd06cfa`  |
| 1933   | Layout 1 | `b08d8dd06cfa`  |
| 1927   | Layout 1 | `b08d8dd06cfa`  |
| 1921   | Layout 1 | `b08d8dd06cfa`  |
| 1914   | Layout 1 | `b08d8dd06cfa`  |
| 1908   | Layout 1 | `b08d8dd06cfa`  |
| 1897   | Layout 1 | `b08d8dd06cfa`  |
| 1892   | Layout 1 | `b08d8dd06cfa`  |
| 1886   | Layout 1 | `b08d8dd06cfa`  |
| 1881   | Layout 1 | `b08d8dd06cfa`  |
| 1871   | Layout 1 | `b08d8dd06cfa`  |
| 1866   | Layout 1 | `b08d8dd06cfa`  |
| 1862   | Layout 1 | `b08d8dd06cfa`  |
| 1854   | Layout 1 | `b08d8dd06cfa`  |
| 1846   | Layout 1 | `b08d8dd06cfa`  |
| 1838   | Layout 1 | `b08d8dd06cfa`  |
| 1832   | Layout 1 | `b08d8dd06cfa`  |
| 1826   | Layout 1 | `b08d8dd06cfa`  |
| 1822   | Layout 1 | `b08d8dd06cfa`  |
| 1818   | Layout 1 | `b08d8dd06cfa`  |
| 1804   | No file  | `b08d8dd06cfa`  |
| 1794   | No file  | `b08d8dd06cfa`  |
| 1790   | No file  | `b08d8dd06cfa`  |
| 1784   | No file  | `b08d8dd06cfa`  |
| 1774   | No file  | `b08d8dd06cfa`  |
| 1771   | No file  | `b08d8dd06cfa`  |
| 1762   | No file  | `b08d8dd06cfa`  |
| 1759   | No file  | `b08d8dd06cfa`  |
| 1754   | No file  | `b08d8dd06cfa`  |
| 1749   | No file  | `b08d8dd06cfa`  |
| 1743   | No file  | `b08d8dd06cfa`  |
| 1737   | No file  | `b08d8dd06cfa`  |
| 1731   | No file  | `b08d8dd06cfa`  |
| 1725   | No file  | `b08d8dd06cfa`  |
| 1717   | No file  | `b08d8dd06cfa`  |
| 1710   | No file  | `b08d8dd06cfa`  |
| 1704   | No file  | `b08d8dd06cfa`  |
| 1698   | No file  | `b08d8dd06cfa`  |
| 1690   | No file  | `b08d8dd06cfa`  |
| 1685   | No file  | `b08d8dd06cfa`  |
| 1680   | No file  | `b08d8dd06cfa`  |
| 1674   | No file  | `b08d8dd06cfa`  |
| 1668   | No file  | `b08d8dd06cfa`  |
| 1659   | No file  | `b08d8dd06cfa`  |
| 1649   | No file  | `b08d8dd06cfa`  |
| 1642   | No file  | `b08d8dd06cfa`  |
| 1636   | No file  | `b08d8dd06cfa`  |
| 1628   | No file  | `b08d8dd06cfa`  |
| 1622   | No file  | `b08d8dd06cfa`  |
| 1614   | No file  | `b08d8dd06cfa`  |
| 1608   | No file  | `b08d8dd06cfa`  |
| 1602   | No file  | `b08d8dd06cfa`  |
| 1598   | No file  | `b08d8dd06cfa`  |
| 1594   | No file  | `b08d8dd06cfa`  |
| 1590   | No file  | `b08d8dd06cfa`  |
| 1587   | No file  | `b08d8dd06cfa`  |
| 1584   | No file  | `b08d8dd06cfa`  |
| 1579   | No file  | `b08d8dd06cfa`  |
| 1572   | No file  | `b08d8dd06cfa`  |
| 1565   | No file  | `b08d8dd06cfa`  |
| 1559   | No file  | `b08d8dd06cfa`  |
| 1554   | No file  | `b08d8dd06cfa`  |
| 1547   | No file  | `b08d8dd06cfa`  |
| 1537   | No file  | `b08d8dd06cfa`  |
| 1529   | No file  | `b08d8dd06cfa`  |
| 1524   | No file  | `b08d8dd06cfa`  |
| 1519   | No file  | `b08d8dd06cfa`  |
| 1509   | No file  | `b08d8dd06cfa`  |
| 1506   | No file  | `b08d8dd06cfa`  |
| 1504   | No file  | `b08d8dd06cfa`  |
| 1500   | No file  | `b08d8dd06cfa`  |
| 1493   | No file  | `b08d8dd06cfa`  |
| 1489   | No file  | `b08d8dd06cfa`  |
| 1485   | No file  | `b08d8dd06cfa`  |
| 1481   | No file  | `b08d8dd06cfa`  |
| 1474   | No file  | `b08d8dd06cfa`  |
| 1466   | No file  | `b08d8dd06cfa`  |
| 1462   | No file  | `b08d8dd06cfa`  |
| 1459   | No file  | `b08d8dd06cfa`  |
| 1453   | No file  | `b08d8dd06cfa`  |
| 1450   | No file  | `b08d8dd06cfa`  |
| 1445   | No file  | `b08d8dd06cfa`  |
| 1439   | No file  | `b08d8dd06cfa`  |
| 1433   | No file  | `b08d8dd06cfa`  |
| 1430   | No file  | `b08d8dd06cfa`  |
| 1426   | No file  | `b08d8dd06cfa`  |
| 1421   | No file  | `b08d8dd06cfa`  |
| 1417   | No file  | `b08d8dd06cfa`  |
| 1416   | No file  | `b08d8dd06cfa`  |
| 1409   | No file  | `b08d8dd06cfa`  |
| 1405   | No file  | `b08d8dd06cfa`  |
| 1401   | No file  | `b08d8dd06cfa`  |
| 1396   | No file  | `b08d8dd06cfa`  |
| 1391   | No file  | `b08d8dd06cfa`  |
| 1390   | No file  | `b08d8dd06cfa`  |
| 1386   | No file  | `b08d8dd06cfa`  |
| 1381   | No file  | `b08d8dd06cfa`  |
| 1379   | No file  | `b08d8dd06cfa`  |
| 1372   | No file  | `b08d8dd06cfa`  |
| 1366   | No file  | `b08d8dd06cfa`  |
| 1364   | No file  | `b08d8dd06cfa`  |
| 1363   | No file  | `b08d8dd06cfa`  |
| 1360   | No file  | `b08d8dd06cfa`  |
| 1358   | No file  | `b08d8dd06cfa`  |
| 1355   | No file  | `b08d8dd06cfa`  |
| 1351   | No file  | `b08d8dd06cfa`  |
| 1348   | No file  | `b08d8dd06cfa`  |
| 1346   | No file  | `b08d8dd06cfa`  |
| 1341   | No file  | `b08d8dd06cfa`  |
| 1340   | No file  | `b08d8dd06cfa`  |
| 1338   | No file  | `b08d8dd06cfa`  |
| 1335   | No file  | `b08d8dd06cfa`  |
| 1333   | No file  | `b08d8dd06cfa`  |
| 1329   | No file  | `b08d8dd06cfa`  |
| 1327   | No file  | `b08d8dd06cfa`  |
| 1324   | No file  | `b08d8dd06cfa`  |
| 1321   | No file  | `b08d8dd06cfa`  |
| 1319   | No file  | `b08d8dd06cfa`  |
| 1318   | No file  | `b08d8dd06cfa`  |
| 1316   | No file  | `b08d8dd06cfa`  |
| 1313   | No file  | `b08d8dd06cfa`  |
| 1311   | No file  | `b08d8dd06cfa`  |
| 1309   | No file  | `b08d8dd06cfa`  |
| 1304   | No file  | `b08d8dd06cfa`  |
| 1292   | No file  | `b08d8dd06cfa`  |
| 1286   | No file  | `b08d8dd06cfa`  |
| 1280   | No file  | `b08d8dd06cfa`  |
| 1276   | No file  | `b08d8dd06cfa`  |
| 1267   | No file  | `b08d8dd06cfa`  |
| 1261   | No file  | `b08d8dd06cfa`  |
| 1256   | No file  | `b08d8dd06cfa`  |
| 1250   | No file  | `b08d8dd06cfa`  |
| 1246   | No file  | `b08d8dd06cfa`  |
| 1239   | No file  | `b08d8dd06cfa`  |
| 1230   | No file  | `b08d8dd06cfa`  |
| 1226   | No file  | `b08d8dd06cfa`  |
| 1220   | No file  | `b08d8dd06cfa`  |
| 1217   | No file  | `b08d8dd06cfa`  |
| 1211   | No file  | `b08d8dd06cfa`  |
| 1210   | No file  | `b08d8dd06cfa`  |
| 1208   | No file  | `b08d8dd06cfa`  |
| 1203   | No file  | `b08d8dd06cfa`  |
| 1197   | No file  | `b08d8dd06cfa`  |
| 1194   | No file  | `b08d8dd06cfa`  |
| 1192   | No file  | `b08d8dd06cfa`  |
| 1187   | No file  | `b08d8dd06cfa`  |
| 1183   | No file  | `b08d8dd06cfa`  |
| 1177   | No file  | `b08d8dd06cfa`  |
| 1173   | No file  | `b08d8dd06cfa`  |
| 1167   | No file  | `b08d8dd06cfa`  |
| 1164   | No file  | `b08d8dd06cfa`  |
| 1156   | No file  | `b08d8dd06cfa`  |
| 1149   | No file  | `b08d8dd06cfa`  |
| 1144   | No file  | `b08d8dd06cfa`  |
| 1137   | No file  | `b08d8dd06cfa`  |
| 1132   | No file  | `b08d8dd06cfa`  |
| 1127   | No file  | `b08d8dd06cfa`  |
| 1122   | No file  | `b08d8dd06cfa`  |
| 1118   | No file  | `b08d8dd06cfa`  |
| 1114   | No file  | `b08d8dd06cfa`  |
| 1109   | No file  | `b08d8dd06cfa`  |
| 1102   | No file  | `b08d8dd06cfa`  |
| 1096   | No file  | `b08d8dd06cfa`  |
| 1088   | No file  | `b08d8dd06cfa`  |
| 1081   | No file  | `b08d8dd06cfa`  |
| 1076   | No file  | `b08d8dd06cfa`  |
| 1069   | No file  | `b08d8dd06cfa`  |
| 1064   | No file  | `b08d8dd06cfa`  |
| 1058   | No file  | `b08d8dd06cfa`  |
| 1051   | No file  | `b08d8dd06cfa`  |
| 1044   | No file  | `b08d8dd06cfa`  |
| 1036   | No file  | `b08d8dd06cfa`  |
| 1026   | No file  | `b08d8dd06cfa`  |
| 1016   | No file  | `b08d8dd06cfa`  |
| 1009   | No file  | `b08d8dd06cfa`  |
| 1005   | No file  | `b08d8dd06cfa`  |
| 1000   | No file  | `b08d8dd06cfa`  |
| 998    | No file  | `b08d8dd06cfa`  |
| 990    | No file  | `b08d8dd06cfa`  |
| 979    | No file  | `b08d8dd06cfa`  |
| 972    | No file  | `b08d8dd06cfa`  |
| 963    | No file  | `b08d8dd06cfa`  |
| 955    | No file  | `b08d8dd06cfa`  |
| 946    | No file  | `b08d8dd06cfa`  |
| 938    | No file  | `b08d8dd06cfa`  |
| 927    | No file  | `b08d8dd06cfa`  |
| 911    | No file  | `b08d8dd06cfa`  |
| 904    | No file  | `b08d8dd06cfa`  |
| 899    | No file  | `b08d8dd06cfa`  |
| 894    | No file  | `b08d8dd06cfa`  |
| 885    | No file  | `b08d8dd06cfa`  |
| 879    | No file  | `b08d8dd06cfa`  |
| 872    | No file  | `b08d8dd06cfa`  |
| 864    | No file  | `b08d8dd06cfa`  |
| 855    | No file  | `b08d8dd06cfa`  |
| 853    | No file  | `b08d8dd06cfa`  |
| 845    | No file  | `b08d8dd06cfa`  |
| 837    | No file  | `b08d8dd06cfa`  |
| 829    | No file  | `b08d8dd06cfa`  |
| 822    | No file  | `b08d8dd06cfa`  |
| 814    | No file  | `b08d8dd06cfa`  |
| 805    | No file  | `b08d8dd06cfa`  |
| 794    | No file  | `b08d8dd06cfa`  |
| 787    | No file  | `b08d8dd06cfa`  |
| 780    | No file  | `b08d8dd06cfa`  |
| 771    | No file  | `b08d8dd06cfa`  |
| 760    | No file  | `b08d8dd06cfa`  |
| 748    | No file  | `b08d8dd06cfa`  |
| 741    | No file  | `b08d8dd06cfa`  |
| 736    | No file  | `b08d8dd06cfa`  |
| 731    | No file  | `b08d8dd06cfa`  |
| 723    | No file  | `b08d8dd06cfa`  |
| 711    | No file  | `b08d8dd06cfa`  |
| 707    | No file  | `b08d8dd06cfa`  |
| 697    | No file  | `b08d8dd06cfa`  |
| 689    | No file  | `b08d8dd06cfa`  |
| 683    | No file  | `b08d8dd06cfa`  |
| 678    | No file  | `b08d8dd06cfa`  |
| 670    | No file  | `b08d8dd06cfa`  |
| 661    | No file  | `b08d8dd06cfa`  |
| 656    | No file  | `b08d8dd06cfa`  |
| 652    | No file  | `b08d8dd06cfa`  |
| 643    | No file  | `b08d8dd06cfa`  |
| 637    | No file  | `b08d8dd06cfa`  |
| 630    | No file  | `b08d8dd06cfa`  |
| 627    | No file  | `b08d8dd06cfa`  |
| 621    | No file  | `b08d8dd06cfa`  |
| 617    | No file  | `b08d8dd06cfa`  |
| 615    | No file  | `b08d8dd06cfa`  |
| 606    | No file  | `b08d8dd06cfa`  |
| 599    | No file  | `b08d8dd06cfa`  |
| 592    | No file  | `b08d8dd06cfa`  |
| 586    | No file  | `b08d8dd06cfa`  |
| 577    | No file  | `b08d8dd06cfa`  |
| 569    | No file  | `b08d8dd06cfa`  |
| 561    | No file  | `b08d8dd06cfa`  |
| 554    | No file  | `b08d8dd06cfa`  |
| 542    | No file  | `b08d8dd06cfa`  |
| 532    | No file  | `b08d8dd06cfa`  |
| 531    | No file  | `b08d8dd06cfa`  |
| 526    | No file  | `b08d8dd06cfa`  |
| 521    | No file  | `b08d8dd06cfa`  |
| 517    | No file  | `b08d8dd06cfa`  |
| 510    | No file  | `b08d8dd06cfa`  |
| 508    | No file  | `b08d8dd06cfa`  |
| 504    | No file  | `b08d8dd06cfa`  |
| 497    | No file  | `b08d8dd06cfa`  |
| 491    | No file  | `b08d8dd06cfa`  |
| 485    | No file  | `b08d8dd06cfa`  |
| 478    | No file  | `b08d8dd06cfa`  |
| 472    | No file  | `b08d8dd06cfa`  |
| 466    | No file  | `b08d8dd06cfa`  |
| 457    | No file  | `b08d8dd06cfa`  |
| 452    | No file  | `b08d8dd06cfa`  |
| 449    | No file  | `b08d8dd06cfa`  |
| 435    | No file  | `b08d8dd06cfa`  |

<!-- versions:end -->

## Companion Files

None. The handler names each item with LOC type 0 from
`languagedata_*.loc` when it is loaded.

All multi-byte values are little-endian.

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of prizes; `0` between events          |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (26 bytes)

| Offset  | Type | Field           | Notes                                                        |
| ------- | ---- | --------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | item_key        | The prize: `enchant_level << 24 \| item_id`                  |
| `+0x04` | u32  | coin_item_key   | The item a draw costs; the same on every row                 |
| `+0x08` | u32  | lose_item_key   | The item a lost draw gives; the same on every row            |
| `+0x0C` | u32  | unknown_0c      | `0` on every row of every client checked                     |
| `+0x10` | u16  | index           | `1` to `row_count`, unique; the draw number `ToClient_RequestDrawItem` takes |
| `+0x12` | u16  | item_count      | Count of the prize                                           |
| `+0x14` | u16  | unknown_14      | See Open Questions                                           |
| `+0x16` | u16  | unknown_16      | See Open Questions                                           |
| `+0x18` | u8   | grade_type      | `GradeType`: `1` on the highest prizes, see Field Names      |
| `+0x19` | u8   | is_notify_world | `IsNotifyWorld`: `1` when a win is announced to the world, by the name |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                   |
| ------- | ------------------ | ------------ | ----------------------- |
| `+0x00` | u32                | string_count | Number of strings       |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

## Events

The coin and lose items of four clients, with the prize count and the
values of `unknown_14` and `unknown_16`.

| Client | Prizes | `coin_item_key`                                  | `lose_item_key`                              | `unknown_14`       | `unknown_16`       |
| ------ | ------ | ------------------------------------------------ | -------------------------------------------- | ------------------ | ------------------ |
| 2276   | 16     | 752218 [Event] Box Full O' Love                  | 752219 [Event] Sweet Chocolate               | 10 to 50           | equal to `unknown_14` |
| 2583   | 12     | 752669 [Event] Old Moon ADV Lesson Ticket        | 752649 [Event] Jetina's Certificate Seal     | 10, 12 on one row  | 1                  |
| 3242   | 10     | 1000572 [Event] Exciting 10th Anniversary ADV Ticket | 1000571 [Event] Decade-Infused Pearl     | 3500               | 1                  |
| 3483   | 8      | 1000807 [Event] Agent's Adventures               | 1000808 [Event] Agent's Seal                 | 300                | 1                  |

The rows are not in `index` order. Clients 3103, 3169, 3303 and 3364 hold
an empty file (`row_count` `0`). One prize of client 2276 is Caphras Stone
with `item_count` `5000`; every other prize of the four clients has
`item_count` `1`.

## Field Names

The file is not in the archives of client 1784, and no sheet of the version
1784 server datasheets has `Draw` in its name. The names follow the draw
wrapper getters of the client Lua (client 3482,
`panel_event_ticketshop_all_1` and `_2`):

- `getItemkey()` and `getItemCount()` fill the prize slot; the prize varies
  per row, which leaves `item_key` at `+0x00`, and `item_count` is `5000`
  on the Caphras Stone prize of client 2276.
- `getCoinItemKey()` and `getLoseItemKey()` name the two currency tooltips.
  `lose_item_key` is the item the draw prompt says a draw may give
  (`[Event] Agent's Seal`, `1000808`); `coin_item_key` is the event ticket
  the event's challenges hand out (`1000807`, "Use it to choose from
  various adventures").
- `getIndex()` is the number `ToClient_RequestDrawItem` and
  `ToClient_CheckCanDrawItem` take; `index` is the only field that runs
  from `1` to `row_count`.

The Lua reads five more values per prize: `getCoinCount()` (the `{ticket}`
count of the draw prompt), `getLoseCoinCount()`, `getDrawMaxCount()` and
`getDrawMinCount()` (a prize shows sold out when max minus min is `0` or
less), and `getIsSpecialItem()`. They are the leads for the unnamed
fields.

`grade_type` and `is_notify_world` are the columns `GradeType` and
`IsNotifyWorld` of the `DrawEvent` sheet of a set of server sheets from about
client 2052, which equal all 16 rows of that client. On client 2276 `grade_type`
is `1` on 5 of 16 prizes, such as the TET (IV) Black Distortion Earring and the
Choose Your Ship License: Epheria Carrack Box. `is_notify_world` is `1` on 14 of
16 and `0` on the Combat/Skill EXP Exchange Coupon and the Weapon Exchange Coupon
Box. Both are `0` on clients 2583, 2765, 3030, 3242 and 3483.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/enchantshop_tables.py`:
  the index, the prize with its icon and LOC name, the coin and lose items
  and the prize count.

## Open Questions

### Which of `unknown_14` and `unknown_16` Is the Coin Count

One of the two is likely `getCoinCount()` and the other
`getLoseCoinCount()`. `unknown_16` is `1` on every event since client 2583,
and the client 3483 coin item is a single log a player uses to start one
adventure, which fits a cost of one coin per draw. `unknown_14` (`300` on
client 3483) equals the `[Event] Agent's Seal x300` each Agent's
Adventures quest rewards, which fits the lose count. On client 2276 both
fields hold the same value on every row, so that client cannot split them.

The `DrawEvent` sheet has the columns `NeedItemCount` and `FailItemCount` for them. They are
equal on all 16 rows, so the values do not tell which is which. In the sheet's
column order `unknown_14` is `NeedItemCount`, against the reading above.

### What `unknown_0c` Holds

`unknown_0c` is `0` on every row of clients 2276, 2583, 2765, 3030, 3242
and 3483. With `getDrawMaxCount()` and `getDrawMinCount()` both unplaced,
it may be one of them. The `DrawEvent` sheet has a `SuccessRate` column that is
`0` on every row too.
