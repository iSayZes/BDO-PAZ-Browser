# `exchangecoin.bss` Format

## Purpose

The coin exchange: per coin item (seals, tokens and medals) its category,
the coin counts of its accumulated use levels and the rewards it buys, each
with its exchange number, coin cost, item and count, exchange type, limit
and the accumulated level it needs. The exchange window Lua
(`panel_exchangecoin_all_1.luac`) walks the coins with
`ToClient_getCountOfCoinList()` and `ToClient_getCoinItemEnchantKeyByIndex(index)`,
reads the category with `ToClient_getCoinInfoCategoryByIndex(index)` and a
reward with `ToClient_getExchangeNo`, `ToClient_getNeedCoinCount`,
`ToClient_getRewardItemWrapperByType`, `ToClient_getLimitCountByExchangeNo`
and `ToClient_getAccumulatedCoinNeedLevel`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes  | Records             | Row bytes |
| ------ | -------------- | ------------------ | ------ | ------------------- | --------- |
| 3      | 3412 and later | `exchangecoin.bss` | 28,680 | 54 Coin, 772 Reward | 35        |
| 2      | 3111 to 3402   | `exchangecoin.bss` | 28,824 | 810 Reward, 58 Coin | 34        |
| 1      | 2480 to 3103   | `exchangecoin.bss` | 22,114 | 623 Reward, 44 Coin | 34        |

| Layout | File               | Known            | Unknown         |
| ------ | ------------------ | ---------------- | --------------- |
| 3      | `exchangecoin.bss` | 22,072 B (77.0%) | 6,608 B (23.0%) |
| 2      | `exchangecoin.bss` | 21,880 B (75.9%) | 6,944 B (24.1%) |
| 1      | `exchangecoin.bss` | 16,778 B (75.9%) | 5,336 B (24.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `301dcc24e4be`  |
| 3561   | Layout 3 | `301dcc24e4be`  |
| 3537   | Layout 3 | `301dcc24e4be`  |
| 3483   | Layout 3 | `301dcc24e4be`  |
| 3482   | Layout 3 | `301dcc24e4be`  |
| 3474   | Layout 3 | `301dcc24e4be`  |
| 3473   | Layout 3 | `301dcc24e4be`  |
| 3464   | Layout 3 | `301dcc24e4be`  |
| 3458   | Layout 3 | `301dcc24e4be`  |
| 3454   | Layout 3 | `301dcc24e4be`  |
| 3444   | Layout 3 | `301dcc24e4be`  |
| 3435   | Layout 3 | `301dcc24e4be`  |
| 3426   | Layout 3 | `301dcc24e4be`  |
| 3418   | Layout 3 | `301dcc24e4be`  |
| 3412   | Layout 3 | `301dcc24e4be`  |
| 3402   | Layout 2 | `301dcc24e4be`  |
| 3396   | Layout 2 | `301dcc24e4be`  |
| 3387   | Layout 2 | `301dcc24e4be`  |
| 3381   | Layout 2 | `301dcc24e4be`  |
| 3373   | Layout 2 | `301dcc24e4be`  |
| 3364   | Layout 2 | `301dcc24e4be`  |
| 3356   | Layout 2 | `301dcc24e4be`  |
| 3349   | Layout 2 | `301dcc24e4be`  |
| 3342   | Layout 2 | `301dcc24e4be`  |
| 3335   | Layout 2 | `301dcc24e4be`  |
| 3326   | Layout 2 | `301dcc24e4be`  |
| 3321   | Layout 2 | `301dcc24e4be`  |
| 3314   | Layout 2 | `301dcc24e4be`  |
| 3303   | Layout 2 | `301dcc24e4be`  |
| 3302   | Layout 2 | `301dcc24e4be`  |
| 3293   | Layout 2 | `301dcc24e4be`  |
| 3283   | Layout 2 | `301dcc24e4be`  |
| 3275   | Layout 2 | `301dcc24e4be`  |
| 3267   | Layout 2 | `301dcc24e4be`  |
| 3258   | Layout 2 | `301dcc24e4be`  |
| 3251   | Layout 2 | `301dcc24e4be`  |
| 3242   | Layout 2 | `301dcc24e4be`  |
| 3235   | Layout 2 | `301dcc24e4be`  |
| 3229   | Layout 2 | `301dcc24e4be`  |
| 3212   | Layout 2 | `301dcc24e4be`  |
| 3203   | Layout 2 | `301dcc24e4be`  |
| 3193   | Layout 2 | `301dcc24e4be`  |
| 3186   | Layout 2 | `301dcc24e4be`  |
| 3177   | Layout 2 | `301dcc24e4be`  |
| 3169   | Layout 2 | `301dcc24e4be`  |
| 3158   | Layout 2 | `301dcc24e4be`  |
| 3151   | Layout 2 | `301dcc24e4be`  |
| 3144   | Layout 2 | `301dcc24e4be`  |
| 3133   | Layout 2 | `301dcc24e4be`  |
| 3125   | Layout 2 | `301dcc24e4be`  |
| 3118   | Layout 2 | `301dcc24e4be`  |
| 3111   | Layout 2 | `301dcc24e4be`  |
| 3103   | Layout 1 | `301dcc24e4be`  |
| 3095   | Layout 1 | `301dcc24e4be`  |
| 3086   | Layout 1 | `301dcc24e4be`  |
| 3072   | Layout 1 | `301dcc24e4be`  |
| 3062   | Layout 1 | `301dcc24e4be`  |
| 3052   | Layout 1 | `301dcc24e4be`  |
| 3045   | Layout 1 | `301dcc24e4be`  |
| 3037   | Layout 1 | `301dcc24e4be`  |
| 3030   | Layout 1 | `301dcc24e4be`  |
| 3021   | Layout 1 | `301dcc24e4be`  |
| 3012   | Layout 1 | `301dcc24e4be`  |
| 3002   | Layout 1 | `301dcc24e4be`  |
| 2995   | Layout 1 | `301dcc24e4be`  |
| 2987   | Layout 1 | `301dcc24e4be`  |
| 2978   | Layout 1 | `301dcc24e4be`  |
| 2970   | Layout 1 | `301dcc24e4be`  |
| 2959   | Layout 1 | `301dcc24e4be`  |
| 2951   | Layout 1 | `301dcc24e4be`  |
| 2942   | Layout 1 | `301dcc24e4be`  |
| 2935   | Layout 1 | `301dcc24e4be`  |
| 2932   | Layout 1 | `301dcc24e4be`  |
| 2923   | Layout 1 | `301dcc24e4be`  |
| 2919   | Layout 1 | `301dcc24e4be`  |
| 2907   | Layout 1 | `301dcc24e4be`  |
| 2900   | Layout 1 | `301dcc24e4be`  |
| 2891   | Layout 1 | `301dcc24e4be`  |
| 2882   | Layout 1 | `301dcc24e4be`  |
| 2872   | Layout 1 | `301dcc24e4be`  |
| 2863   | Layout 1 | `301dcc24e4be`  |
| 2855   | Layout 1 | `301dcc24e4be`  |
| 2849   | Layout 1 | `301dcc24e4be`  |
| 2844   | Layout 1 | `301dcc24e4be`  |
| 2834   | Layout 1 | `301dcc24e4be`  |
| 2825   | Layout 1 | `301dcc24e4be`  |
| 2819   | Layout 1 | `301dcc24e4be`  |
| 2811   | Layout 1 | `301dcc24e4be`  |
| 2803   | Layout 1 | `301dcc24e4be`  |
| 2794   | Layout 1 | `301dcc24e4be`  |
| 2783   | Layout 1 | `301dcc24e4be`  |
| 2774   | Layout 1 | `301dcc24e4be`  |
| 2765   | Layout 1 | `301dcc24e4be`  |
| 2756   | Layout 1 | `301dcc24e4be`  |
| 2750   | Layout 1 | `301dcc24e4be`  |
| 2743   | Layout 1 | `301dcc24e4be`  |
| 2736   | Layout 1 | `301dcc24e4be`  |
| 2726   | Layout 1 | `301dcc24e4be`  |
| 2717   | Layout 1 | `301dcc24e4be`  |
| 2709   | Layout 1 | `301dcc24e4be`  |
| 2703   | Layout 1 | `301dcc24e4be`  |
| 2695   | Layout 1 | `301dcc24e4be`  |
| 2684   | Layout 1 | `301dcc24e4be`  |
| 2672   | Layout 1 | `301dcc24e4be`  |
| 2665   | Layout 1 | `301dcc24e4be`  |
| 2657   | Layout 1 | `301dcc24e4be`  |
| 2649   | Layout 1 | `301dcc24e4be`  |
| 2644   | Layout 1 | `301dcc24e4be`  |
| 2637   | Layout 1 | `301dcc24e4be`  |
| 2629   | Layout 1 | `301dcc24e4be`  |
| 2619   | Layout 1 | `301dcc24e4be`  |
| 2612   | Layout 1 | `301dcc24e4be`  |
| 2606   | Layout 1 | `301dcc24e4be`  |
| 2602   | Layout 1 | `301dcc24e4be`  |
| 2601   | Layout 1 | `301dcc24e4be`  |
| 2592   | Layout 1 | `301dcc24e4be`  |
| 2583   | Layout 1 | `301dcc24e4be`  |
| 2575   | Layout 1 | `301dcc24e4be`  |
| 2567   | Layout 1 | `301dcc24e4be`  |
| 2560   | Layout 1 | `301dcc24e4be`  |
| 2553   | Layout 1 | `301dcc24e4be`  |
| 2545   | Layout 1 | `301dcc24e4be`  |
| 2538   | Layout 1 | `301dcc24e4be`  |
| 2529   | Layout 1 | `301dcc24e4be`  |
| 2519   | Layout 1 | `301dcc24e4be`  |
| 2513   | Layout 1 | `301dcc24e4be`  |
| 2510   | Layout 1 | `301dcc24e4be`  |
| 2507   | Layout 1 | `301dcc24e4be`  |
| 2503   | Layout 1 | `301dcc24e4be`  |
| 2498   | Layout 1 | `301dcc24e4be`  |
| 2492   | Layout 1 | `301dcc24e4be`  |
| 2487   | Layout 1 | `301dcc24e4be`  |
| 2480   | Layout 1 | `301dcc24e4be`  |
| 2474   | No file  | `301dcc24e4be`  |
| 2468   | No file  | `301dcc24e4be`  |
| 2460   | No file  | `301dcc24e4be`  |
| 2453   | No file  | `301dcc24e4be`  |
| 2444   | No file  | `301dcc24e4be`  |
| 2438   | No file  | `301dcc24e4be`  |
| 2434   | No file  | `301dcc24e4be`  |
| 2429   | No file  | `301dcc24e4be`  |
| 2421   | No file  | `301dcc24e4be`  |
| 2414   | No file  | `301dcc24e4be`  |
| 2407   | No file  | `301dcc24e4be`  |
| 2401   | No file  | `301dcc24e4be`  |
| 2397   | No file  | `301dcc24e4be`  |
| 2393   | No file  | `301dcc24e4be`  |
| 2384   | No file  | `301dcc24e4be`  |
| 2378   | No file  | `301dcc24e4be`  |
| 2372   | No file  | `301dcc24e4be`  |
| 2358   | No file  | `301dcc24e4be`  |
| 2352   | No file  | `301dcc24e4be`  |
| 2347   | No file  | `301dcc24e4be`  |
| 2343   | No file  | `301dcc24e4be`  |
| 2335   | No file  | `301dcc24e4be`  |
| 2327   | No file  | `301dcc24e4be`  |
| 2324   | No file  | `301dcc24e4be`  |
| 2319   | No file  | `301dcc24e4be`  |
| 2313   | No file  | `301dcc24e4be`  |
| 2308   | No file  | `301dcc24e4be`  |
| 2302   | No file  | `301dcc24e4be`  |
| 2295   | No file  | `301dcc24e4be`  |
| 2290   | No file  | `301dcc24e4be`  |
| 2284   | No file  | `301dcc24e4be`  |
| 2276   | No file  | `301dcc24e4be`  |
| 2269   | No file  | `301dcc24e4be`  |
| 2259   | No file  | `301dcc24e4be`  |
| 2250   | No file  | `301dcc24e4be`  |
| 2243   | No file  | `301dcc24e4be`  |
| 2235   | No file  | `301dcc24e4be`  |
| 2229   | No file  | `301dcc24e4be`  |
| 2224   | No file  | `301dcc24e4be`  |
| 2218   | No file  | `301dcc24e4be`  |
| 2215   | No file  | `301dcc24e4be`  |
| 2207   | No file  | `301dcc24e4be`  |
| 2203   | No file  | `301dcc24e4be`  |
| 2196   | No file  | `301dcc24e4be`  |
| 2192   | No file  | `301dcc24e4be`  |
| 2189   | No file  | `301dcc24e4be`  |
| 2183   | No file  | `301dcc24e4be`  |
| 2179   | No file  | `301dcc24e4be`  |
| 2171   | No file  | `301dcc24e4be`  |
| 2163   | No file  | `301dcc24e4be`  |
| 2156   | No file  | `301dcc24e4be`  |
| 2151   | No file  | `301dcc24e4be`  |
| 2147   | No file  | `301dcc24e4be`  |
| 2142   | No file  | `301dcc24e4be`  |
| 2138   | No file  | `301dcc24e4be`  |
| 2134   | No file  | `301dcc24e4be`  |
| 2130   | No file  | `301dcc24e4be`  |
| 2122   | No file  | `301dcc24e4be`  |
| 2107   | No file  | `301dcc24e4be`  |
| 2098   | No file  | `301dcc24e4be`  |
| 2089   | No file  | `301dcc24e4be`  |
| 2081   | No file  | `301dcc24e4be`  |
| 2073   | No file  | `301dcc24e4be`  |
| 2067   | No file  | `301dcc24e4be`  |
| 2063   | No file  | `301dcc24e4be`  |
| 2059   | No file  | `301dcc24e4be`  |
| 2052   | No file  | `301dcc24e4be`  |
| 2044   | No file  | `301dcc24e4be`  |
| 2039   | No file  | `301dcc24e4be`  |
| 2032   | No file  | `301dcc24e4be`  |
| 2025   | No file  | `301dcc24e4be`  |
| 2011   | No file  | `301dcc24e4be`  |
| 2005   | No file  | `301dcc24e4be`  |
| 2000   | No file  | `301dcc24e4be`  |
| 1996   | No file  | `301dcc24e4be`  |
| 1991   | No file  | `301dcc24e4be`  |
| 1985   | No file  | `301dcc24e4be`  |
| 1980   | No file  | `301dcc24e4be`  |
| 1969   | No file  | `301dcc24e4be`  |
| 1964   | No file  | `301dcc24e4be`  |
| 1958   | No file  | `301dcc24e4be`  |
| 1950   | No file  | `301dcc24e4be`  |
| 1945   | No file  | `301dcc24e4be`  |
| 1937   | No file  | `301dcc24e4be`  |
| 1933   | No file  | `301dcc24e4be`  |
| 1927   | No file  | `301dcc24e4be`  |
| 1921   | No file  | `301dcc24e4be`  |
| 1914   | No file  | `301dcc24e4be`  |
| 1908   | No file  | `301dcc24e4be`  |
| 1897   | No file  | `301dcc24e4be`  |
| 1892   | No file  | `301dcc24e4be`  |
| 1886   | No file  | `301dcc24e4be`  |
| 1881   | No file  | `301dcc24e4be`  |
| 1871   | No file  | `301dcc24e4be`  |
| 1866   | No file  | `301dcc24e4be`  |
| 1862   | No file  | `301dcc24e4be`  |
| 1854   | No file  | `301dcc24e4be`  |
| 1846   | No file  | `301dcc24e4be`  |
| 1838   | No file  | `301dcc24e4be`  |
| 1832   | No file  | `301dcc24e4be`  |
| 1826   | No file  | `301dcc24e4be`  |
| 1822   | No file  | `301dcc24e4be`  |
| 1818   | No file  | `301dcc24e4be`  |
| 1804   | No file  | `301dcc24e4be`  |
| 1794   | No file  | `301dcc24e4be`  |
| 1790   | No file  | `301dcc24e4be`  |
| 1784   | No file  | `301dcc24e4be`  |
| 1774   | No file  | `301dcc24e4be`  |
| 1771   | No file  | `301dcc24e4be`  |
| 1762   | No file  | `301dcc24e4be`  |
| 1759   | No file  | `301dcc24e4be`  |
| 1754   | No file  | `301dcc24e4be`  |
| 1749   | No file  | `301dcc24e4be`  |
| 1743   | No file  | `301dcc24e4be`  |
| 1737   | No file  | `301dcc24e4be`  |
| 1731   | No file  | `301dcc24e4be`  |
| 1725   | No file  | `301dcc24e4be`  |
| 1717   | No file  | `301dcc24e4be`  |
| 1710   | No file  | `301dcc24e4be`  |
| 1704   | No file  | `301dcc24e4be`  |
| 1698   | No file  | `301dcc24e4be`  |
| 1690   | No file  | `301dcc24e4be`  |
| 1685   | No file  | `301dcc24e4be`  |
| 1680   | No file  | `301dcc24e4be`  |
| 1674   | No file  | `301dcc24e4be`  |
| 1668   | No file  | `301dcc24e4be`  |
| 1659   | No file  | `301dcc24e4be`  |
| 1649   | No file  | `301dcc24e4be`  |
| 1642   | No file  | `301dcc24e4be`  |
| 1636   | No file  | `301dcc24e4be`  |
| 1628   | No file  | `301dcc24e4be`  |
| 1622   | No file  | `301dcc24e4be`  |
| 1614   | No file  | `301dcc24e4be`  |
| 1608   | No file  | `301dcc24e4be`  |
| 1602   | No file  | `301dcc24e4be`  |
| 1598   | No file  | `301dcc24e4be`  |
| 1594   | No file  | `301dcc24e4be`  |
| 1590   | No file  | `301dcc24e4be`  |
| 1587   | No file  | `301dcc24e4be`  |
| 1584   | No file  | `301dcc24e4be`  |
| 1579   | No file  | `301dcc24e4be`  |
| 1572   | No file  | `301dcc24e4be`  |
| 1565   | No file  | `301dcc24e4be`  |
| 1559   | No file  | `301dcc24e4be`  |
| 1554   | No file  | `301dcc24e4be`  |
| 1547   | No file  | `301dcc24e4be`  |
| 1537   | No file  | `301dcc24e4be`  |
| 1529   | No file  | `301dcc24e4be`  |
| 1524   | No file  | `301dcc24e4be`  |
| 1519   | No file  | `301dcc24e4be`  |
| 1509   | No file  | `301dcc24e4be`  |
| 1506   | No file  | `301dcc24e4be`  |
| 1504   | No file  | `301dcc24e4be`  |
| 1500   | No file  | `301dcc24e4be`  |
| 1493   | No file  | `301dcc24e4be`  |
| 1489   | No file  | `301dcc24e4be`  |
| 1485   | No file  | `301dcc24e4be`  |
| 1481   | No file  | `301dcc24e4be`  |
| 1474   | No file  | `301dcc24e4be`  |
| 1466   | No file  | `301dcc24e4be`  |
| 1462   | No file  | `301dcc24e4be`  |
| 1459   | No file  | `301dcc24e4be`  |
| 1453   | No file  | `301dcc24e4be`  |
| 1450   | No file  | `301dcc24e4be`  |
| 1445   | No file  | `301dcc24e4be`  |
| 1439   | No file  | `301dcc24e4be`  |
| 1433   | No file  | `301dcc24e4be`  |
| 1430   | No file  | `301dcc24e4be`  |
| 1426   | No file  | `301dcc24e4be`  |
| 1421   | No file  | `301dcc24e4be`  |
| 1417   | No file  | `301dcc24e4be`  |
| 1416   | No file  | `301dcc24e4be`  |
| 1409   | No file  | `301dcc24e4be`  |
| 1405   | No file  | `301dcc24e4be`  |
| 1401   | No file  | `301dcc24e4be`  |
| 1396   | No file  | `301dcc24e4be`  |
| 1391   | No file  | `301dcc24e4be`  |
| 1390   | No file  | `301dcc24e4be`  |
| 1386   | No file  | `301dcc24e4be`  |
| 1381   | No file  | `301dcc24e4be`  |
| 1379   | No file  | `301dcc24e4be`  |
| 1372   | No file  | `301dcc24e4be`  |
| 1366   | No file  | `301dcc24e4be`  |
| 1364   | No file  | `301dcc24e4be`  |
| 1363   | No file  | `301dcc24e4be`  |
| 1360   | No file  | `301dcc24e4be`  |
| 1358   | No file  | `301dcc24e4be`  |
| 1355   | No file  | `301dcc24e4be`  |
| 1351   | No file  | `301dcc24e4be`  |
| 1348   | No file  | `301dcc24e4be`  |
| 1346   | No file  | `301dcc24e4be`  |
| 1341   | No file  | `301dcc24e4be`  |
| 1340   | No file  | `301dcc24e4be`  |
| 1338   | No file  | `301dcc24e4be`  |
| 1335   | No file  | `301dcc24e4be`  |
| 1333   | No file  | `301dcc24e4be`  |
| 1329   | No file  | `301dcc24e4be`  |
| 1327   | No file  | `301dcc24e4be`  |
| 1324   | No file  | `301dcc24e4be`  |
| 1321   | No file  | `301dcc24e4be`  |
| 1319   | No file  | `301dcc24e4be`  |
| 1318   | No file  | `301dcc24e4be`  |
| 1316   | No file  | `301dcc24e4be`  |
| 1313   | No file  | `301dcc24e4be`  |
| 1311   | No file  | `301dcc24e4be`  |
| 1309   | No file  | `301dcc24e4be`  |
| 1304   | No file  | `301dcc24e4be`  |
| 1292   | No file  | `301dcc24e4be`  |
| 1286   | No file  | `301dcc24e4be`  |
| 1280   | No file  | `301dcc24e4be`  |
| 1276   | No file  | `301dcc24e4be`  |
| 1267   | No file  | `301dcc24e4be`  |
| 1261   | No file  | `301dcc24e4be`  |
| 1256   | No file  | `301dcc24e4be`  |
| 1250   | No file  | `301dcc24e4be`  |
| 1246   | No file  | `301dcc24e4be`  |
| 1239   | No file  | `301dcc24e4be`  |
| 1230   | No file  | `301dcc24e4be`  |
| 1226   | No file  | `301dcc24e4be`  |
| 1220   | No file  | `301dcc24e4be`  |
| 1217   | No file  | `301dcc24e4be`  |
| 1211   | No file  | `301dcc24e4be`  |
| 1210   | No file  | `301dcc24e4be`  |
| 1208   | No file  | `301dcc24e4be`  |
| 1203   | No file  | `301dcc24e4be`  |
| 1197   | No file  | `301dcc24e4be`  |
| 1194   | No file  | `301dcc24e4be`  |
| 1192   | No file  | `301dcc24e4be`  |
| 1187   | No file  | `301dcc24e4be`  |
| 1183   | No file  | `301dcc24e4be`  |
| 1177   | No file  | `301dcc24e4be`  |
| 1173   | No file  | `301dcc24e4be`  |
| 1167   | No file  | `301dcc24e4be`  |
| 1164   | No file  | `301dcc24e4be`  |
| 1156   | No file  | `301dcc24e4be`  |
| 1149   | No file  | `301dcc24e4be`  |
| 1144   | No file  | `301dcc24e4be`  |
| 1137   | No file  | `301dcc24e4be`  |
| 1132   | No file  | `301dcc24e4be`  |
| 1127   | No file  | `301dcc24e4be`  |
| 1122   | No file  | `301dcc24e4be`  |
| 1118   | No file  | `301dcc24e4be`  |
| 1114   | No file  | `301dcc24e4be`  |
| 1109   | No file  | `301dcc24e4be`  |
| 1102   | No file  | `301dcc24e4be`  |
| 1096   | No file  | `301dcc24e4be`  |
| 1088   | No file  | `301dcc24e4be`  |
| 1081   | No file  | `301dcc24e4be`  |
| 1076   | No file  | `301dcc24e4be`  |
| 1069   | No file  | `301dcc24e4be`  |
| 1064   | No file  | `301dcc24e4be`  |
| 1058   | No file  | `301dcc24e4be`  |
| 1051   | No file  | `301dcc24e4be`  |
| 1044   | No file  | `301dcc24e4be`  |
| 1036   | No file  | `301dcc24e4be`  |
| 1026   | No file  | `301dcc24e4be`  |
| 1016   | No file  | `301dcc24e4be`  |
| 1009   | No file  | `301dcc24e4be`  |
| 1005   | No file  | `301dcc24e4be`  |
| 1000   | No file  | `301dcc24e4be`  |
| 998    | No file  | `301dcc24e4be`  |
| 990    | No file  | `301dcc24e4be`  |
| 979    | No file  | `301dcc24e4be`  |
| 972    | No file  | `301dcc24e4be`  |
| 963    | No file  | `301dcc24e4be`  |
| 955    | No file  | `301dcc24e4be`  |
| 946    | No file  | `301dcc24e4be`  |
| 938    | No file  | `301dcc24e4be`  |
| 927    | No file  | `301dcc24e4be`  |
| 911    | No file  | `301dcc24e4be`  |
| 904    | No file  | `301dcc24e4be`  |
| 899    | No file  | `301dcc24e4be`  |
| 894    | No file  | `301dcc24e4be`  |
| 885    | No file  | `301dcc24e4be`  |
| 879    | No file  | `301dcc24e4be`  |
| 872    | No file  | `301dcc24e4be`  |
| 864    | No file  | `301dcc24e4be`  |
| 855    | No file  | `301dcc24e4be`  |
| 853    | No file  | `301dcc24e4be`  |
| 845    | No file  | `301dcc24e4be`  |
| 837    | No file  | `301dcc24e4be`  |
| 829    | No file  | `301dcc24e4be`  |
| 822    | No file  | `301dcc24e4be`  |
| 814    | No file  | `301dcc24e4be`  |
| 805    | No file  | `301dcc24e4be`  |
| 794    | No file  | `301dcc24e4be`  |
| 787    | No file  | `301dcc24e4be`  |
| 780    | No file  | `301dcc24e4be`  |
| 771    | No file  | `301dcc24e4be`  |
| 760    | No file  | `301dcc24e4be`  |
| 748    | No file  | `301dcc24e4be`  |
| 741    | No file  | `301dcc24e4be`  |
| 736    | No file  | `301dcc24e4be`  |
| 731    | No file  | `301dcc24e4be`  |
| 723    | No file  | `301dcc24e4be`  |
| 711    | No file  | `301dcc24e4be`  |
| 707    | No file  | `301dcc24e4be`  |
| 697    | No file  | `301dcc24e4be`  |
| 689    | No file  | `301dcc24e4be`  |
| 683    | No file  | `301dcc24e4be`  |
| 678    | No file  | `301dcc24e4be`  |
| 670    | No file  | `301dcc24e4be`  |
| 661    | No file  | `301dcc24e4be`  |
| 656    | No file  | `301dcc24e4be`  |
| 652    | No file  | `301dcc24e4be`  |
| 643    | No file  | `301dcc24e4be`  |
| 637    | No file  | `301dcc24e4be`  |
| 630    | No file  | `301dcc24e4be`  |
| 627    | No file  | `301dcc24e4be`  |
| 621    | No file  | `301dcc24e4be`  |
| 617    | No file  | `301dcc24e4be`  |
| 615    | No file  | `301dcc24e4be`  |
| 606    | No file  | `301dcc24e4be`  |
| 599    | No file  | `301dcc24e4be`  |
| 592    | No file  | `301dcc24e4be`  |
| 586    | No file  | `301dcc24e4be`  |
| 577    | No file  | `301dcc24e4be`  |
| 569    | No file  | `301dcc24e4be`  |
| 561    | No file  | `301dcc24e4be`  |
| 554    | No file  | `301dcc24e4be`  |
| 542    | No file  | `301dcc24e4be`  |
| 532    | No file  | `301dcc24e4be`  |
| 531    | No file  | `301dcc24e4be`  |
| 526    | No file  | `301dcc24e4be`  |
| 521    | No file  | `301dcc24e4be`  |
| 517    | No file  | `301dcc24e4be`  |
| 510    | No file  | `301dcc24e4be`  |
| 508    | No file  | `301dcc24e4be`  |
| 504    | No file  | `301dcc24e4be`  |
| 497    | No file  | `301dcc24e4be`  |
| 491    | No file  | `301dcc24e4be`  |
| 485    | No file  | `301dcc24e4be`  |
| 478    | No file  | `301dcc24e4be`  |
| 472    | No file  | `301dcc24e4be`  |
| 466    | No file  | `301dcc24e4be`  |
| 457    | No file  | `301dcc24e4be`  |
| 452    | No file  | `301dcc24e4be`  |
| 449    | No file  | `301dcc24e4be`  |
| 435    | No file  | `301dcc24e4be`  |

<!-- versions:end -->

## Companion Files

None. The handler names the coin and reward items from the item lookup
indexes and LOC type 0.

All multi-byte values are little-endian.

## Layout 3

### File Layout

No `PABR` magic and no string table.

| Offset           | Type                     | Field              | Notes                                                                    |
| ---------------- | ------------------------ | ------------------ | ------------------------------------------------------------------------ |
| `+0x00`          | u32                      | coin_count         | Number of coins, `54` on client 3482                                     |
| `+0x04`          | Coin[coin_count]         | coins              | See Coin                                                                 |
| `coins+0x00`     | u32                      | coin_key_count     | Equals `coin_count` on client 3482                                       |
| `coins+0x04`     | u32[coin_key_count]      | coin_keys          | The `coin_item_key` of every coin, in another order than `coins`. See Open Questions |

### Coin (variable: 26 bytes + levels and rewards)

| Offset                            | Type                                | Field                     | Notes                                                                       |
| --------------------------------- | ----------------------------------- | ------------------------- | --------------------------------------------------------------------------- |
| `+0x00`                           | u8                                  | is_sealed_coin            | `ToClient_isSealedCoin(coin_item_key)`: `1` on four coins of client 3482 (`860216`, `860333`, `860451`, `890085`), else `0` |
| `+0x01`                           | u32                                 | coin_item_key             | The coin item (`ItemEnchantKey`, level 0 here); unique                      |
| `+0x05`                           | u8                                  | info_category             | See Info Categories                                                         |
| `+0x06`                           | i64                                 | unknown_06                | `-1` on every coin of client 3482                                           |
| `+0x0E`                           | u64                                 | accumulated_level_count   | Number of `accumulated_need_counts`; `4` on Agris Gold Coin (`890085`), `0` on the other 53 coins |
| `+0x16`                           | u64[accumulated_level_count]        | accumulated_need_counts   | Coins to have used for each accumulated level, rising (`200`, `1000`, `1800`, `3500`) |
| `accumulated_need_counts+0x00`    | u32                                 | reward_count              | Number of `rewards`                                                         |
| `accumulated_need_counts+0x04`    | Reward[reward_count]                | rewards                   | See Reward                                                                  |

### Reward (35 bytes)

| Offset  | Type | Field                  | Notes                                                                                      |
| ------- | ---- | ---------------------- | ------------------------------------------------------------------------------------------ |
| `+0x00` | u32  | exchange_no            | Exchange number (`ToClient_getExchangeNo`), unique over the file                           |
| `+0x04` | u64  | need_coin_count        | Coins one exchange costs                                                                   |
| `+0x0C` | u32  | item_key               | Item given (`ItemEnchantKey`)                                                              |
| `+0x10` | u64  | item_count             | Count given per exchange                                                                   |
| `+0x18` | u8   | exchange_type          | See Exchange Types                                                                         |
| `+0x19` | u8   | limit_count            | Exchanges allowed per period of `exchange_type` (`ToClient_getLimitCountByExchangeNo`); `0` on 331 of the 339 `Always` rewards of client 3482 |
| `+0x1A` | i64  | unknown_1a             | `-1` on every reward of client 3482                                                        |
| `+0x22` | u8   | accumulated_need_level | Accumulated level the reward needs, `0` to `accumulated_level_count`; `255` for none, the value of every reward of coins without levels |

On client 3482 the 54 coins hold 752 rewards.

## Layout 2

No accumulated levels: a coin has no `accumulated_level_count` and
`accumulated_need_counts`, a reward no `accumulated_need_level`. Only the
Coin and the Reward differ from Layout 3.

### Coin (variable: 18 bytes + rewards)

| Offset  | Type                 | Field         | Notes |
| ------- | -------------------- | ------------- | ----- |
| `+0x00` | u8                   | is_sealed_coin |       |
| `+0x01` | u32                  | coin_item_key |       |
| `+0x05` | u8                   | info_category |       |
| `+0x06` | i64                  | unknown_06    |       |
| `+0x0E` | u32                  | reward_count  |       |
| `+0x12` | Reward[reward_count] | rewards       |       |

### Reward (34 bytes)

| Offset  | Type | Field           | Notes |
| ------- | ---- | --------------- | ----- |
| `+0x00` | u32  | exchange_no     |       |
| `+0x04` | u64  | need_coin_count |       |
| `+0x0C` | u32  | item_key        |       |
| `+0x10` | u64  | item_count      |       |
| `+0x18` | u8   | exchange_type   |       |
| `+0x19` | u8   | limit_count     |       |
| `+0x1A` | i64  | unknown_1a      |       |

## Layout 1

No `is_sealed_coin` byte before the coin item key. The rest is as in Layout 2.

### Coin (variable: 17 bytes + rewards)

| Offset  | Type                 | Field         | Notes |
| ------- | -------------------- | ------------- | ----- |
| `+0x00` | u32                  | coin_item_key |       |
| `+0x04` | u8                   | info_category |       |
| `+0x05` | i64                  | unknown_06    |       |
| `+0x0D` | u32                  | reward_count  |       |
| `+0x11` | Reward[reward_count] | rewards       |       |

## Info Categories

`ToClient_getCoinInfoCategoryByIndex()` returns a coin's category, which
the Lua compares with `__eExchangeCoinInfoCategory_Season`, `_Event`,
`_Contents`, `_BossReward` and `_Bookmark`; the Lua does not hold their
values. The coins of each value on client 3482 name it:

| Value | Category   | Coins (client 3482)                                                        |
| ----- | ---------- | -------------------------------------------------------------------------- |
| 0     | Season     | The two `[Season]` items (`[Season] Adventure Token`, `[Season] Seal of Journey`) |
| 1     | Event      | 16 coins, 13 of them named `[Event] ...`                                   |
| 2     | Contents   | 29 coins of standing content (`Hunter's Seal`, `Golden Seal - [Imperial Training]`, `Battlefield Token`) |
| 4     | BossReward | The seven `Boss Blitz Token - ...` items                                   |

No coin has `3`; the bookmark tab is the player's own list.

## Exchange Types

`exchange_type` is the `_exchangeTypeEnum` of the exchange window Lua
(`panel_exchangecoin_all.luac`), which passes it to
`ToClient_getCountOfRewardListByType(coin, type)`.

| Value | Lua name | Rewards (client 3482) |
| ----- | -------- | --------------------- |
| 0     | `ALWAYS` | 339                   |
| 1     | `DAY`    | 6                     |
| 2     | `WEEK`   | 65                    |
| 3     | `FAMILY` | 342                   |
| 4     | `LEVEL`  | 0                     |

The rewards of Agris Gold Coin that need an accumulated level are type `3`.

## Notes

- Client 1784 has no `exchangecoin.bss`, and the version 1784 server
  datasheets have no coin exchange sheet, so the field names come from the
  Lua.
- The handler (`_bss/exchangecoin/`) shows one row per reward. The accumulated
  level is empty on clients without levels (Layouts 1 and 2).

## Field Names

The names come from the exchange window. `is_sealed_coin` is the value of
`ToClient_isSealedCoin(coinItemKey)` in
[`panel_exchangecoin_all_1.luac`](../lua/panel_exchangecoin_all_1_luac.md): the
call is new in the script of client 3111, the client whose file adds the byte,
and it is the only new call that takes a coin. The flag is set on Faded Golden
Seal, Dreamer's Seal, Strange Moonlight Seal and Agris Gold Coin and clear on
the other 50 coins of client 3482.

`coin_keys` holds each coin's key once, 58 of 58 on client 3561.

## Open Questions

### What the Coin's `-1` Holds

`unknown_06` is `-1` on every coin of clients 2480 to 3561.

### What the Reward's `-1` Holds

`unknown_1a` is `-1` on all 752 rewards of client 3482, and on every reward of clients 2480 to 3561. A sale end time or
a per-account limit that is off would read this way.

### What the Coin Key List Orders

`coin_keys` lists the same 54 coins as `coins` in another order
(`860451`, `1000845`, `980170`, ...). The window sorts by its bookmark list
first and has a `LINEUP` tab; which of the two lists
`ToClient_getCoinItemEnchantKeyByIndex()` walks is open.
