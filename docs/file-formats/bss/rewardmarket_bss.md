# `rewardmarket.bss` Format

## Purpose

The pet exchange: per trade the pet it takes and the items it gives for
it. On client 3482 every trade takes one pet and gives a Choose Your Tier 3
Exchange Gift Box (`1000130`) for a tier 3 pet, or a Choose Your Tier 4
Exchange Gift Box (`1000131`) and an `[Event] Pet Exchange Token`
(`1000692`) for a tier 4 pet. The exchange window Lua
(`panel_window_rewardmarket_all_1.luac`) reads a trade through
`ToClient_GetRewardMarketStaticStatusByKey(tradeKey)` and its rewards
through `ToClient_GetRewardMarketRewardItemKey(tradeKey, index)` and
`ToClient_GetRewardMarketRewardItemCount(tradeKey, index)`; its tabs are
`__eRewardMarketTradeType_PetToItem` and `_ItemToItem`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes  | Records               | Row bytes |
| ------ | -------------- | ------------------ | ------ | --------------------- | --------- |
| 2      | 3561 and later | `rewardmarket.bss` | 34,830 | 854 Row, 1,264 Reward | 12        |
| 1      | 2844 to 3537   | `rewardmarket.bss` | 33,122 | 1,264 Reward, 854 Row | 12        |

| Layout | File               | Known            | Unknown          |
| ------ | ------------------ | ---------------- | ---------------- |
| 2      | `rewardmarket.bss` | 23,728 B (68.1%) | 11,102 B (31.9%) |
| 1      | `rewardmarket.bss` | 23,728 B (71.6%) | 9,394 B (28.4%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `5430aba27753`  |
| 3561   | Layout 2 | `5430aba27753`  |
| 3537   | Layout 1 | `5430aba27753`  |
| 3483   | Layout 1 | `5430aba27753`  |
| 3482   | Layout 1 | `5430aba27753`  |
| 3474   | Layout 1 | `5430aba27753`  |
| 3473   | Layout 1 | `5430aba27753`  |
| 3464   | Layout 1 | `5430aba27753`  |
| 3458   | Layout 1 | `5430aba27753`  |
| 3454   | Layout 1 | `5430aba27753`  |
| 3444   | Layout 1 | `5430aba27753`  |
| 3435   | Layout 1 | `5430aba27753`  |
| 3426   | Layout 1 | `5430aba27753`  |
| 3418   | Layout 1 | `5430aba27753`  |
| 3412   | Layout 1 | `5430aba27753`  |
| 3402   | Layout 1 | `5430aba27753`  |
| 3396   | Layout 1 | `5430aba27753`  |
| 3387   | Layout 1 | `5430aba27753`  |
| 3381   | Layout 1 | `5430aba27753`  |
| 3373   | Layout 1 | `5430aba27753`  |
| 3364   | Layout 1 | `5430aba27753`  |
| 3356   | Layout 1 | `5430aba27753`  |
| 3349   | Layout 1 | `5430aba27753`  |
| 3342   | Layout 1 | `5430aba27753`  |
| 3335   | Layout 1 | `5430aba27753`  |
| 3326   | Layout 1 | `5430aba27753`  |
| 3321   | Layout 1 | `5430aba27753`  |
| 3314   | Layout 1 | `5430aba27753`  |
| 3303   | Layout 1 | `5430aba27753`  |
| 3302   | Layout 1 | `5430aba27753`  |
| 3293   | Layout 1 | `5430aba27753`  |
| 3283   | Layout 1 | `5430aba27753`  |
| 3275   | Layout 1 | `5430aba27753`  |
| 3267   | Layout 1 | `5430aba27753`  |
| 3258   | Layout 1 | `5430aba27753`  |
| 3251   | Layout 1 | `5430aba27753`  |
| 3242   | Layout 1 | `5430aba27753`  |
| 3235   | Layout 1 | `5430aba27753`  |
| 3229   | Layout 1 | `5430aba27753`  |
| 3212   | Layout 1 | `5430aba27753`  |
| 3203   | Layout 1 | `5430aba27753`  |
| 3193   | Layout 1 | `5430aba27753`  |
| 3186   | Layout 1 | `5430aba27753`  |
| 3177   | Layout 1 | `5430aba27753`  |
| 3169   | Layout 1 | `5430aba27753`  |
| 3158   | Layout 1 | `5430aba27753`  |
| 3151   | Layout 1 | `5430aba27753`  |
| 3144   | Layout 1 | `5430aba27753`  |
| 3133   | Layout 1 | `5430aba27753`  |
| 3125   | Layout 1 | `5430aba27753`  |
| 3118   | Layout 1 | `5430aba27753`  |
| 3111   | Layout 1 | `5430aba27753`  |
| 3103   | Layout 1 | `5430aba27753`  |
| 3095   | Layout 1 | `5430aba27753`  |
| 3086   | Layout 1 | `5430aba27753`  |
| 3072   | Layout 1 | `5430aba27753`  |
| 3062   | Layout 1 | `5430aba27753`  |
| 3052   | Layout 1 | `5430aba27753`  |
| 3045   | Layout 1 | `5430aba27753`  |
| 3037   | Layout 1 | `5430aba27753`  |
| 3030   | Layout 1 | `5430aba27753`  |
| 3021   | Layout 1 | `5430aba27753`  |
| 3012   | Layout 1 | `5430aba27753`  |
| 3002   | Layout 1 | `5430aba27753`  |
| 2995   | Layout 1 | `5430aba27753`  |
| 2987   | Layout 1 | `5430aba27753`  |
| 2978   | Layout 1 | `5430aba27753`  |
| 2970   | Layout 1 | `5430aba27753`  |
| 2959   | Layout 1 | `5430aba27753`  |
| 2951   | Layout 1 | `5430aba27753`  |
| 2942   | Layout 1 | `5430aba27753`  |
| 2935   | Layout 1 | `5430aba27753`  |
| 2932   | Layout 1 | `5430aba27753`  |
| 2923   | Layout 1 | `5430aba27753`  |
| 2919   | Layout 1 | `5430aba27753`  |
| 2907   | Layout 1 | `5430aba27753`  |
| 2900   | Layout 1 | `5430aba27753`  |
| 2891   | Layout 1 | `5430aba27753`  |
| 2882   | Layout 1 | `5430aba27753`  |
| 2872   | Layout 1 | `5430aba27753`  |
| 2863   | Layout 1 | `5430aba27753`  |
| 2855   | Layout 1 | `5430aba27753`  |
| 2849   | Layout 1 | `5430aba27753`  |
| 2844   | Layout 1 | `5430aba27753`  |
| 2834   | No file  | `5430aba27753`  |
| 2825   | No file  | `5430aba27753`  |
| 2819   | No file  | `5430aba27753`  |
| 2811   | No file  | `5430aba27753`  |
| 2803   | No file  | `5430aba27753`  |
| 2794   | No file  | `5430aba27753`  |
| 2783   | No file  | `5430aba27753`  |
| 2774   | No file  | `5430aba27753`  |
| 2765   | No file  | `5430aba27753`  |
| 2756   | No file  | `5430aba27753`  |
| 2750   | No file  | `5430aba27753`  |
| 2743   | No file  | `5430aba27753`  |
| 2736   | No file  | `5430aba27753`  |
| 2726   | No file  | `5430aba27753`  |
| 2717   | No file  | `5430aba27753`  |
| 2709   | No file  | `5430aba27753`  |
| 2703   | No file  | `5430aba27753`  |
| 2695   | No file  | `5430aba27753`  |
| 2684   | No file  | `5430aba27753`  |
| 2672   | No file  | `5430aba27753`  |
| 2665   | No file  | `5430aba27753`  |
| 2657   | No file  | `5430aba27753`  |
| 2649   | No file  | `5430aba27753`  |
| 2644   | No file  | `5430aba27753`  |
| 2637   | No file  | `5430aba27753`  |
| 2629   | No file  | `5430aba27753`  |
| 2619   | No file  | `5430aba27753`  |
| 2612   | No file  | `5430aba27753`  |
| 2606   | No file  | `5430aba27753`  |
| 2602   | No file  | `5430aba27753`  |
| 2601   | No file  | `5430aba27753`  |
| 2592   | No file  | `5430aba27753`  |
| 2583   | No file  | `5430aba27753`  |
| 2575   | No file  | `5430aba27753`  |
| 2567   | No file  | `5430aba27753`  |
| 2560   | No file  | `5430aba27753`  |
| 2553   | No file  | `5430aba27753`  |
| 2545   | No file  | `5430aba27753`  |
| 2538   | No file  | `5430aba27753`  |
| 2529   | No file  | `5430aba27753`  |
| 2519   | No file  | `5430aba27753`  |
| 2513   | No file  | `5430aba27753`  |
| 2510   | No file  | `5430aba27753`  |
| 2507   | No file  | `5430aba27753`  |
| 2503   | No file  | `5430aba27753`  |
| 2498   | No file  | `5430aba27753`  |
| 2492   | No file  | `5430aba27753`  |
| 2487   | No file  | `5430aba27753`  |
| 2480   | No file  | `5430aba27753`  |
| 2474   | No file  | `5430aba27753`  |
| 2468   | No file  | `5430aba27753`  |
| 2460   | No file  | `5430aba27753`  |
| 2453   | No file  | `5430aba27753`  |
| 2444   | No file  | `5430aba27753`  |
| 2438   | No file  | `5430aba27753`  |
| 2434   | No file  | `5430aba27753`  |
| 2429   | No file  | `5430aba27753`  |
| 2421   | No file  | `5430aba27753`  |
| 2414   | No file  | `5430aba27753`  |
| 2407   | No file  | `5430aba27753`  |
| 2401   | No file  | `5430aba27753`  |
| 2397   | No file  | `5430aba27753`  |
| 2393   | No file  | `5430aba27753`  |
| 2384   | No file  | `5430aba27753`  |
| 2378   | No file  | `5430aba27753`  |
| 2372   | No file  | `5430aba27753`  |
| 2358   | No file  | `5430aba27753`  |
| 2352   | No file  | `5430aba27753`  |
| 2347   | No file  | `5430aba27753`  |
| 2343   | No file  | `5430aba27753`  |
| 2335   | No file  | `5430aba27753`  |
| 2327   | No file  | `5430aba27753`  |
| 2324   | No file  | `5430aba27753`  |
| 2319   | No file  | `5430aba27753`  |
| 2313   | No file  | `5430aba27753`  |
| 2308   | No file  | `5430aba27753`  |
| 2302   | No file  | `5430aba27753`  |
| 2295   | No file  | `5430aba27753`  |
| 2290   | No file  | `5430aba27753`  |
| 2284   | No file  | `5430aba27753`  |
| 2276   | No file  | `5430aba27753`  |
| 2269   | No file  | `5430aba27753`  |
| 2259   | No file  | `5430aba27753`  |
| 2250   | No file  | `5430aba27753`  |
| 2243   | No file  | `5430aba27753`  |
| 2235   | No file  | `5430aba27753`  |
| 2229   | No file  | `5430aba27753`  |
| 2224   | No file  | `5430aba27753`  |
| 2218   | No file  | `5430aba27753`  |
| 2215   | No file  | `5430aba27753`  |
| 2207   | No file  | `5430aba27753`  |
| 2203   | No file  | `5430aba27753`  |
| 2196   | No file  | `5430aba27753`  |
| 2192   | No file  | `5430aba27753`  |
| 2189   | No file  | `5430aba27753`  |
| 2183   | No file  | `5430aba27753`  |
| 2179   | No file  | `5430aba27753`  |
| 2171   | No file  | `5430aba27753`  |
| 2163   | No file  | `5430aba27753`  |
| 2156   | No file  | `5430aba27753`  |
| 2151   | No file  | `5430aba27753`  |
| 2147   | No file  | `5430aba27753`  |
| 2142   | No file  | `5430aba27753`  |
| 2138   | No file  | `5430aba27753`  |
| 2134   | No file  | `5430aba27753`  |
| 2130   | No file  | `5430aba27753`  |
| 2122   | No file  | `5430aba27753`  |
| 2107   | No file  | `5430aba27753`  |
| 2098   | No file  | `5430aba27753`  |
| 2089   | No file  | `5430aba27753`  |
| 2081   | No file  | `5430aba27753`  |
| 2073   | No file  | `5430aba27753`  |
| 2067   | No file  | `5430aba27753`  |
| 2063   | No file  | `5430aba27753`  |
| 2059   | No file  | `5430aba27753`  |
| 2052   | No file  | `5430aba27753`  |
| 2044   | No file  | `5430aba27753`  |
| 2039   | No file  | `5430aba27753`  |
| 2032   | No file  | `5430aba27753`  |
| 2025   | No file  | `5430aba27753`  |
| 2011   | No file  | `5430aba27753`  |
| 2005   | No file  | `5430aba27753`  |
| 2000   | No file  | `5430aba27753`  |
| 1996   | No file  | `5430aba27753`  |
| 1991   | No file  | `5430aba27753`  |
| 1985   | No file  | `5430aba27753`  |
| 1980   | No file  | `5430aba27753`  |
| 1969   | No file  | `5430aba27753`  |
| 1964   | No file  | `5430aba27753`  |
| 1958   | No file  | `5430aba27753`  |
| 1950   | No file  | `5430aba27753`  |
| 1945   | No file  | `5430aba27753`  |
| 1937   | No file  | `5430aba27753`  |
| 1933   | No file  | `5430aba27753`  |
| 1927   | No file  | `5430aba27753`  |
| 1921   | No file  | `5430aba27753`  |
| 1914   | No file  | `5430aba27753`  |
| 1908   | No file  | `5430aba27753`  |
| 1897   | No file  | `5430aba27753`  |
| 1892   | No file  | `5430aba27753`  |
| 1886   | No file  | `5430aba27753`  |
| 1881   | No file  | `5430aba27753`  |
| 1871   | No file  | `5430aba27753`  |
| 1866   | No file  | `5430aba27753`  |
| 1862   | No file  | `5430aba27753`  |
| 1854   | No file  | `5430aba27753`  |
| 1846   | No file  | `5430aba27753`  |
| 1838   | No file  | `5430aba27753`  |
| 1832   | No file  | `5430aba27753`  |
| 1826   | No file  | `5430aba27753`  |
| 1822   | No file  | `5430aba27753`  |
| 1818   | No file  | `5430aba27753`  |
| 1804   | No file  | `5430aba27753`  |
| 1794   | No file  | `5430aba27753`  |
| 1790   | No file  | `5430aba27753`  |
| 1784   | No file  | `5430aba27753`  |
| 1774   | No file  | `5430aba27753`  |
| 1771   | No file  | `5430aba27753`  |
| 1762   | No file  | `5430aba27753`  |
| 1759   | No file  | `5430aba27753`  |
| 1754   | No file  | `5430aba27753`  |
| 1749   | No file  | `5430aba27753`  |
| 1743   | No file  | `5430aba27753`  |
| 1737   | No file  | `5430aba27753`  |
| 1731   | No file  | `5430aba27753`  |
| 1725   | No file  | `5430aba27753`  |
| 1717   | No file  | `5430aba27753`  |
| 1710   | No file  | `5430aba27753`  |
| 1704   | No file  | `5430aba27753`  |
| 1698   | No file  | `5430aba27753`  |
| 1690   | No file  | `5430aba27753`  |
| 1685   | No file  | `5430aba27753`  |
| 1680   | No file  | `5430aba27753`  |
| 1674   | No file  | `5430aba27753`  |
| 1668   | No file  | `5430aba27753`  |
| 1659   | No file  | `5430aba27753`  |
| 1649   | No file  | `5430aba27753`  |
| 1642   | No file  | `5430aba27753`  |
| 1636   | No file  | `5430aba27753`  |
| 1628   | No file  | `5430aba27753`  |
| 1622   | No file  | `5430aba27753`  |
| 1614   | No file  | `5430aba27753`  |
| 1608   | No file  | `5430aba27753`  |
| 1602   | No file  | `5430aba27753`  |
| 1598   | No file  | `5430aba27753`  |
| 1594   | No file  | `5430aba27753`  |
| 1590   | No file  | `5430aba27753`  |
| 1587   | No file  | `5430aba27753`  |
| 1584   | No file  | `5430aba27753`  |
| 1579   | No file  | `5430aba27753`  |
| 1572   | No file  | `5430aba27753`  |
| 1565   | No file  | `5430aba27753`  |
| 1559   | No file  | `5430aba27753`  |
| 1554   | No file  | `5430aba27753`  |
| 1547   | No file  | `5430aba27753`  |
| 1537   | No file  | `5430aba27753`  |
| 1529   | No file  | `5430aba27753`  |
| 1524   | No file  | `5430aba27753`  |
| 1519   | No file  | `5430aba27753`  |
| 1509   | No file  | `5430aba27753`  |
| 1506   | No file  | `5430aba27753`  |
| 1504   | No file  | `5430aba27753`  |
| 1500   | No file  | `5430aba27753`  |
| 1493   | No file  | `5430aba27753`  |
| 1489   | No file  | `5430aba27753`  |
| 1485   | No file  | `5430aba27753`  |
| 1481   | No file  | `5430aba27753`  |
| 1474   | No file  | `5430aba27753`  |
| 1466   | No file  | `5430aba27753`  |
| 1462   | No file  | `5430aba27753`  |
| 1459   | No file  | `5430aba27753`  |
| 1453   | No file  | `5430aba27753`  |
| 1450   | No file  | `5430aba27753`  |
| 1445   | No file  | `5430aba27753`  |
| 1439   | No file  | `5430aba27753`  |
| 1433   | No file  | `5430aba27753`  |
| 1430   | No file  | `5430aba27753`  |
| 1426   | No file  | `5430aba27753`  |
| 1421   | No file  | `5430aba27753`  |
| 1417   | No file  | `5430aba27753`  |
| 1416   | No file  | `5430aba27753`  |
| 1409   | No file  | `5430aba27753`  |
| 1405   | No file  | `5430aba27753`  |
| 1401   | No file  | `5430aba27753`  |
| 1396   | No file  | `5430aba27753`  |
| 1391   | No file  | `5430aba27753`  |
| 1390   | No file  | `5430aba27753`  |
| 1386   | No file  | `5430aba27753`  |
| 1381   | No file  | `5430aba27753`  |
| 1379   | No file  | `5430aba27753`  |
| 1372   | No file  | `5430aba27753`  |
| 1366   | No file  | `5430aba27753`  |
| 1364   | No file  | `5430aba27753`  |
| 1363   | No file  | `5430aba27753`  |
| 1360   | No file  | `5430aba27753`  |
| 1358   | No file  | `5430aba27753`  |
| 1355   | No file  | `5430aba27753`  |
| 1351   | No file  | `5430aba27753`  |
| 1348   | No file  | `5430aba27753`  |
| 1346   | No file  | `5430aba27753`  |
| 1341   | No file  | `5430aba27753`  |
| 1340   | No file  | `5430aba27753`  |
| 1338   | No file  | `5430aba27753`  |
| 1335   | No file  | `5430aba27753`  |
| 1333   | No file  | `5430aba27753`  |
| 1329   | No file  | `5430aba27753`  |
| 1327   | No file  | `5430aba27753`  |
| 1324   | No file  | `5430aba27753`  |
| 1321   | No file  | `5430aba27753`  |
| 1319   | No file  | `5430aba27753`  |
| 1318   | No file  | `5430aba27753`  |
| 1316   | No file  | `5430aba27753`  |
| 1313   | No file  | `5430aba27753`  |
| 1311   | No file  | `5430aba27753`  |
| 1309   | No file  | `5430aba27753`  |
| 1304   | No file  | `5430aba27753`  |
| 1292   | No file  | `5430aba27753`  |
| 1286   | No file  | `5430aba27753`  |
| 1280   | No file  | `5430aba27753`  |
| 1276   | No file  | `5430aba27753`  |
| 1267   | No file  | `5430aba27753`  |
| 1261   | No file  | `5430aba27753`  |
| 1256   | No file  | `5430aba27753`  |
| 1250   | No file  | `5430aba27753`  |
| 1246   | No file  | `5430aba27753`  |
| 1239   | No file  | `5430aba27753`  |
| 1230   | No file  | `5430aba27753`  |
| 1226   | No file  | `5430aba27753`  |
| 1220   | No file  | `5430aba27753`  |
| 1217   | No file  | `5430aba27753`  |
| 1211   | No file  | `5430aba27753`  |
| 1210   | No file  | `5430aba27753`  |
| 1208   | No file  | `5430aba27753`  |
| 1203   | No file  | `5430aba27753`  |
| 1197   | No file  | `5430aba27753`  |
| 1194   | No file  | `5430aba27753`  |
| 1192   | No file  | `5430aba27753`  |
| 1187   | No file  | `5430aba27753`  |
| 1183   | No file  | `5430aba27753`  |
| 1177   | No file  | `5430aba27753`  |
| 1173   | No file  | `5430aba27753`  |
| 1167   | No file  | `5430aba27753`  |
| 1164   | No file  | `5430aba27753`  |
| 1156   | No file  | `5430aba27753`  |
| 1149   | No file  | `5430aba27753`  |
| 1144   | No file  | `5430aba27753`  |
| 1137   | No file  | `5430aba27753`  |
| 1132   | No file  | `5430aba27753`  |
| 1127   | No file  | `5430aba27753`  |
| 1122   | No file  | `5430aba27753`  |
| 1118   | No file  | `5430aba27753`  |
| 1114   | No file  | `5430aba27753`  |
| 1109   | No file  | `5430aba27753`  |
| 1102   | No file  | `5430aba27753`  |
| 1096   | No file  | `5430aba27753`  |
| 1088   | No file  | `5430aba27753`  |
| 1081   | No file  | `5430aba27753`  |
| 1076   | No file  | `5430aba27753`  |
| 1069   | No file  | `5430aba27753`  |
| 1064   | No file  | `5430aba27753`  |
| 1058   | No file  | `5430aba27753`  |
| 1051   | No file  | `5430aba27753`  |
| 1044   | No file  | `5430aba27753`  |
| 1036   | No file  | `5430aba27753`  |
| 1026   | No file  | `5430aba27753`  |
| 1016   | No file  | `5430aba27753`  |
| 1009   | No file  | `5430aba27753`  |
| 1005   | No file  | `5430aba27753`  |
| 1000   | No file  | `5430aba27753`  |
| 998    | No file  | `5430aba27753`  |
| 990    | No file  | `5430aba27753`  |
| 979    | No file  | `5430aba27753`  |
| 972    | No file  | `5430aba27753`  |
| 963    | No file  | `5430aba27753`  |
| 955    | No file  | `5430aba27753`  |
| 946    | No file  | `5430aba27753`  |
| 938    | No file  | `5430aba27753`  |
| 927    | No file  | `5430aba27753`  |
| 911    | No file  | `5430aba27753`  |
| 904    | No file  | `5430aba27753`  |
| 899    | No file  | `5430aba27753`  |
| 894    | No file  | `5430aba27753`  |
| 885    | No file  | `5430aba27753`  |
| 879    | No file  | `5430aba27753`  |
| 872    | No file  | `5430aba27753`  |
| 864    | No file  | `5430aba27753`  |
| 855    | No file  | `5430aba27753`  |
| 853    | No file  | `5430aba27753`  |
| 845    | No file  | `5430aba27753`  |
| 837    | No file  | `5430aba27753`  |
| 829    | No file  | `5430aba27753`  |
| 822    | No file  | `5430aba27753`  |
| 814    | No file  | `5430aba27753`  |
| 805    | No file  | `5430aba27753`  |
| 794    | No file  | `5430aba27753`  |
| 787    | No file  | `5430aba27753`  |
| 780    | No file  | `5430aba27753`  |
| 771    | No file  | `5430aba27753`  |
| 760    | No file  | `5430aba27753`  |
| 748    | No file  | `5430aba27753`  |
| 741    | No file  | `5430aba27753`  |
| 736    | No file  | `5430aba27753`  |
| 731    | No file  | `5430aba27753`  |
| 723    | No file  | `5430aba27753`  |
| 711    | No file  | `5430aba27753`  |
| 707    | No file  | `5430aba27753`  |
| 697    | No file  | `5430aba27753`  |
| 689    | No file  | `5430aba27753`  |
| 683    | No file  | `5430aba27753`  |
| 678    | No file  | `5430aba27753`  |
| 670    | No file  | `5430aba27753`  |
| 661    | No file  | `5430aba27753`  |
| 656    | No file  | `5430aba27753`  |
| 652    | No file  | `5430aba27753`  |
| 643    | No file  | `5430aba27753`  |
| 637    | No file  | `5430aba27753`  |
| 630    | No file  | `5430aba27753`  |
| 627    | No file  | `5430aba27753`  |
| 621    | No file  | `5430aba27753`  |
| 617    | No file  | `5430aba27753`  |
| 615    | No file  | `5430aba27753`  |
| 606    | No file  | `5430aba27753`  |
| 599    | No file  | `5430aba27753`  |
| 592    | No file  | `5430aba27753`  |
| 586    | No file  | `5430aba27753`  |
| 577    | No file  | `5430aba27753`  |
| 569    | No file  | `5430aba27753`  |
| 561    | No file  | `5430aba27753`  |
| 554    | No file  | `5430aba27753`  |
| 542    | No file  | `5430aba27753`  |
| 532    | No file  | `5430aba27753`  |
| 531    | No file  | `5430aba27753`  |
| 526    | No file  | `5430aba27753`  |
| 521    | No file  | `5430aba27753`  |
| 517    | No file  | `5430aba27753`  |
| 510    | No file  | `5430aba27753`  |
| 508    | No file  | `5430aba27753`  |
| 504    | No file  | `5430aba27753`  |
| 497    | No file  | `5430aba27753`  |
| 491    | No file  | `5430aba27753`  |
| 485    | No file  | `5430aba27753`  |
| 478    | No file  | `5430aba27753`  |
| 472    | No file  | `5430aba27753`  |
| 466    | No file  | `5430aba27753`  |
| 457    | No file  | `5430aba27753`  |
| 452    | No file  | `5430aba27753`  |
| 449    | No file  | `5430aba27753`  |
| 435    | No file  | `5430aba27753`  |

<!-- versions:end -->

## Companion Files

None. The handler names the pet from LOC type 6 and links it to its
[`pet.dbss`](../dbss/pet_dbss.md) row; the reward items take their names and icons
from the item lookup indexes.

All multi-byte values are little-endian.

## Layout 2

Client 3561 added two bytes to `unknown_06`. All of it is `0` on both sides, so
which two are new is open.

### File Layout

| Offset              | Type           | Field        | Notes                                       |
| ------------------- | -------------- | ------------ | ------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                |
| `+0x04`             | u32            | row_count    | Number of trades, `854` on client 3482      |
| `+0x08`             | Row[row_count] | rows         | See Row                                     |
| `rows+0x00`         | String Table   | string_table | See String Table                            |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                  |

### Row (variable: 23 bytes + rewards)

| Offset  | Type                 | Field        | Notes                                                                       |
| ------- | -------------------- | ------------ | --------------------------------------------------------------------------- |
| `+0x00` | u16                  | trade_key    | Row key, the Lua `tradeKeyRaw`; unique, `1` to `866` on client 3482          |
| `+0x02` | u32                  | pet_key      | The pet traded in: a [`pet.dbss`](../dbss/pet_dbss.md) pet ID (854 of 854 on client 3482), named by LOC type 6 |
| `+0x06` | bytes[13]            | unknown_06   | `0` on every row of clients 3537 and 3561, see Open Questions |
| `+0x13` | u32                  | reward_count | Number of `rewards`, `1` or `2` on client 3482                              |
| `+0x17` | Reward[reward_count] | rewards      | See Reward                                                                  |

### Reward (12 bytes)

| Offset  | Type | Field      | Notes                                       |
| ------- | ---- | ---------- | ------------------------------------------- |
| `+0x00` | u32  | item_key   | Item given (`ItemEnchantKey`, level 0 here) |
| `+0x04` | u64  | item_count | Count, `1` on every reward of client 3482   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes             |
| ------- | ------------------ | ------------ | ----------------- |
| `+0x00` | u32                | string_count | `0` on client 3482 |
| `+0x04` | pstr[string_count] | strings      | None              |

## Layout 1

`unknown_06` is 11 bytes.

### Row (variable: 21 bytes + rewards)

| Offset  | Type                 | Field        | Notes                                                                       |
| ------- | -------------------- | ------------ | --------------------------------------------------------------------------- |
| `+0x00` | u16                  | trade_key | |
| `+0x02` | u32                  | pet_key | |
| `+0x06` | bytes[11]            | unknown_06 | |
| `+0x11` | u32                  | reward_count | |
| `+0x15` | Reward[reward_count] | rewards | |

## Notes

- The tier 3 box goes with the pets whose `pet.dbss` `tier` is `2` (444
  trades), the tier 4 box and token with `tier` `3` (410 trades), on
  client 3482.
- Client 1784 has no `rewardmarket.bss`, and the version 1784 server
  datasheets have no reward market sheet, so the field names come from the
  Lua.

## Open Questions

### What the Zero Bytes Hold

`unknown_06` is `0` on all 854 rows of clients 3482 and 3561, where every trade is
`PetToItem`. An item to item trade would need a material item key and
count, and a trade type byte would tell the two tabs apart. `unknown_06`
would hold those if an `ItemToItem` trade ever ships.
