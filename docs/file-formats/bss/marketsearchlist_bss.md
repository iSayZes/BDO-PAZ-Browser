# `marketsearchlist.bss` Format

## Purpose

The item list of the Central Market name search: one 12-byte row per item
with the item key, the string table index of the item's Korean name and a
u32 `unknown_08`. On client 3483 the file holds 12,842 items, every key an
item of [`itemenchant.dbss`](../dbss/itemenchant_dbss.md), and each row's string
equals the Korean name `itemenchant.dbss` stores for that item (12,842 of
12,842).

The Central Market window (`panel_window_marketplace_itemmarket_renew.luac`,
client 3482) passes the typed text to `ToClient_searchWorldMarketItem`, lists
the hits with `ToClient_getSearchWorldMarketItemListSize`,
`ToClient_getSearchWorldMarketItemName(index)` and
`ToClient_getSearchWorldMarketItemKey(index)`, and draws each hit with
`PaGlobalFunc_ItemMarket_CreateControlMarketSearchList`. In the decompiled
version 1784 server code the file is read by
`ItemEnchantStaticStatusManager::readFromBinary`, whose error text names
`marketSearchList()`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                   | Bytes   | Records    | Row bytes |
| ------ | -------------- | ---------------------- | ------- | ---------- | --------- |
| 2      | 1319 and later | `marketsearchlist.bss` | 559,037 | 12,888 Row | 12        |
| 1      | 979 to 1318    | `marketsearchlist.bss` | 285,016 | 7,594 Row  | 8         |

| Layout | File                   | Known              | Unknown    |
| ------ | ---------------------- | ------------------ | ---------- |
| 2      | `marketsearchlist.bss` | 559,037 B (100.0%) | 0 B (0.0%) |
| 1      | `marketsearchlist.bss` | 285,016 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `6ae99ec93840`  |
| 3561   | Layout 2 | `6ae99ec93840`  |
| 3537   | Layout 2 | `6ae99ec93840`  |
| 3483   | Layout 2 | `6ae99ec93840`  |
| 3482   | Layout 2 | `6ae99ec93840`  |
| 3474   | Layout 2 | `6ae99ec93840`  |
| 3473   | Layout 2 | `6ae99ec93840`  |
| 3464   | Layout 2 | `6ae99ec93840`  |
| 3458   | Layout 2 | `6ae99ec93840`  |
| 3454   | Layout 2 | `6ae99ec93840`  |
| 3444   | Layout 2 | `6ae99ec93840`  |
| 3435   | Layout 2 | `6ae99ec93840`  |
| 3426   | Layout 2 | `6ae99ec93840`  |
| 3418   | Layout 2 | `6ae99ec93840`  |
| 3412   | Layout 2 | `6ae99ec93840`  |
| 3402   | Layout 2 | `6ae99ec93840`  |
| 3396   | Layout 2 | `6ae99ec93840`  |
| 3387   | Layout 2 | `6ae99ec93840`  |
| 3381   | Layout 2 | `6ae99ec93840`  |
| 3373   | Layout 2 | `6ae99ec93840`  |
| 3364   | Layout 2 | `6ae99ec93840`  |
| 3356   | Layout 2 | `6ae99ec93840`  |
| 3349   | Layout 2 | `6ae99ec93840`  |
| 3342   | Layout 2 | `6ae99ec93840`  |
| 3335   | Layout 2 | `6ae99ec93840`  |
| 3326   | Layout 2 | `6ae99ec93840`  |
| 3321   | Layout 2 | `6ae99ec93840`  |
| 3314   | Layout 2 | `6ae99ec93840`  |
| 3303   | Layout 2 | `6ae99ec93840`  |
| 3302   | Layout 2 | `6ae99ec93840`  |
| 3293   | Layout 2 | `6ae99ec93840`  |
| 3283   | Layout 2 | `6ae99ec93840`  |
| 3275   | Layout 2 | `6ae99ec93840`  |
| 3267   | Layout 2 | `6ae99ec93840`  |
| 3258   | Layout 2 | `6ae99ec93840`  |
| 3251   | Layout 2 | `6ae99ec93840`  |
| 3242   | Layout 2 | `6ae99ec93840`  |
| 3235   | Layout 2 | `6ae99ec93840`  |
| 3229   | Layout 2 | `6ae99ec93840`  |
| 3212   | Layout 2 | `6ae99ec93840`  |
| 3203   | Layout 2 | `6ae99ec93840`  |
| 3193   | Layout 2 | `6ae99ec93840`  |
| 3186   | Layout 2 | `6ae99ec93840`  |
| 3177   | Layout 2 | `6ae99ec93840`  |
| 3169   | Layout 2 | `6ae99ec93840`  |
| 3158   | Layout 2 | `6ae99ec93840`  |
| 3151   | Layout 2 | `6ae99ec93840`  |
| 3144   | Layout 2 | `6ae99ec93840`  |
| 3133   | Layout 2 | `6ae99ec93840`  |
| 3125   | Layout 2 | `6ae99ec93840`  |
| 3118   | Layout 2 | `6ae99ec93840`  |
| 3111   | Layout 2 | `6ae99ec93840`  |
| 3103   | Layout 2 | `6ae99ec93840`  |
| 3095   | Layout 2 | `6ae99ec93840`  |
| 3086   | Layout 2 | `6ae99ec93840`  |
| 3072   | Layout 2 | `6ae99ec93840`  |
| 3062   | Layout 2 | `6ae99ec93840`  |
| 3052   | Layout 2 | `6ae99ec93840`  |
| 3045   | Layout 2 | `6ae99ec93840`  |
| 3037   | Layout 2 | `6ae99ec93840`  |
| 3030   | Layout 2 | `6ae99ec93840`  |
| 3021   | Layout 2 | `6ae99ec93840`  |
| 3012   | Layout 2 | `6ae99ec93840`  |
| 3002   | Layout 2 | `6ae99ec93840`  |
| 2995   | Layout 2 | `6ae99ec93840`  |
| 2987   | Layout 2 | `6ae99ec93840`  |
| 2978   | Layout 2 | `6ae99ec93840`  |
| 2970   | Layout 2 | `6ae99ec93840`  |
| 2959   | Layout 2 | `6ae99ec93840`  |
| 2951   | Layout 2 | `6ae99ec93840`  |
| 2942   | Layout 2 | `6ae99ec93840`  |
| 2935   | Layout 2 | `6ae99ec93840`  |
| 2932   | Layout 2 | `6ae99ec93840`  |
| 2923   | Layout 2 | `6ae99ec93840`  |
| 2919   | Layout 2 | `6ae99ec93840`  |
| 2907   | Layout 2 | `6ae99ec93840`  |
| 2900   | Layout 2 | `6ae99ec93840`  |
| 2891   | Layout 2 | `6ae99ec93840`  |
| 2882   | Layout 2 | `6ae99ec93840`  |
| 2872   | Layout 2 | `6ae99ec93840`  |
| 2863   | Layout 2 | `6ae99ec93840`  |
| 2855   | Layout 2 | `6ae99ec93840`  |
| 2849   | Layout 2 | `6ae99ec93840`  |
| 2844   | Layout 2 | `6ae99ec93840`  |
| 2834   | Layout 2 | `6ae99ec93840`  |
| 2825   | Layout 2 | `6ae99ec93840`  |
| 2819   | Layout 2 | `6ae99ec93840`  |
| 2811   | Layout 2 | `6ae99ec93840`  |
| 2803   | Layout 2 | `6ae99ec93840`  |
| 2794   | Layout 2 | `6ae99ec93840`  |
| 2783   | Layout 2 | `6ae99ec93840`  |
| 2774   | Layout 2 | `6ae99ec93840`  |
| 2765   | Layout 2 | `6ae99ec93840`  |
| 2756   | Layout 2 | `6ae99ec93840`  |
| 2750   | Layout 2 | `6ae99ec93840`  |
| 2743   | Layout 2 | `6ae99ec93840`  |
| 2736   | Layout 2 | `6ae99ec93840`  |
| 2726   | Layout 2 | `6ae99ec93840`  |
| 2717   | Layout 2 | `6ae99ec93840`  |
| 2709   | Layout 2 | `6ae99ec93840`  |
| 2703   | Layout 2 | `6ae99ec93840`  |
| 2695   | Layout 2 | `6ae99ec93840`  |
| 2684   | Layout 2 | `6ae99ec93840`  |
| 2672   | Layout 2 | `6ae99ec93840`  |
| 2665   | Layout 2 | `6ae99ec93840`  |
| 2657   | Layout 2 | `6ae99ec93840`  |
| 2649   | Layout 2 | `6ae99ec93840`  |
| 2644   | Layout 2 | `6ae99ec93840`  |
| 2637   | Layout 2 | `6ae99ec93840`  |
| 2629   | Layout 2 | `6ae99ec93840`  |
| 2619   | Layout 2 | `6ae99ec93840`  |
| 2612   | Layout 2 | `6ae99ec93840`  |
| 2606   | Layout 2 | `6ae99ec93840`  |
| 2602   | Layout 2 | `6ae99ec93840`  |
| 2601   | Layout 2 | `6ae99ec93840`  |
| 2592   | Layout 2 | `6ae99ec93840`  |
| 2583   | Layout 2 | `6ae99ec93840`  |
| 2575   | Layout 2 | `6ae99ec93840`  |
| 2567   | Layout 2 | `6ae99ec93840`  |
| 2560   | Layout 2 | `6ae99ec93840`  |
| 2553   | Layout 2 | `6ae99ec93840`  |
| 2545   | Layout 2 | `6ae99ec93840`  |
| 2538   | Layout 2 | `6ae99ec93840`  |
| 2529   | Layout 2 | `6ae99ec93840`  |
| 2519   | Layout 2 | `6ae99ec93840`  |
| 2513   | Layout 2 | `6ae99ec93840`  |
| 2510   | Layout 2 | `6ae99ec93840`  |
| 2507   | Layout 2 | `6ae99ec93840`  |
| 2503   | Layout 2 | `6ae99ec93840`  |
| 2498   | Layout 2 | `6ae99ec93840`  |
| 2492   | Layout 2 | `6ae99ec93840`  |
| 2487   | Layout 2 | `6ae99ec93840`  |
| 2480   | Layout 2 | `6ae99ec93840`  |
| 2474   | Layout 2 | `6ae99ec93840`  |
| 2468   | Layout 2 | `6ae99ec93840`  |
| 2460   | Layout 2 | `6ae99ec93840`  |
| 2453   | Layout 2 | `6ae99ec93840`  |
| 2444   | Layout 2 | `6ae99ec93840`  |
| 2438   | Layout 2 | `6ae99ec93840`  |
| 2434   | Layout 2 | `6ae99ec93840`  |
| 2429   | Layout 2 | `6ae99ec93840`  |
| 2421   | Layout 2 | `6ae99ec93840`  |
| 2414   | Layout 2 | `6ae99ec93840`  |
| 2407   | Layout 2 | `6ae99ec93840`  |
| 2401   | Layout 2 | `6ae99ec93840`  |
| 2397   | Layout 2 | `6ae99ec93840`  |
| 2393   | Layout 2 | `6ae99ec93840`  |
| 2384   | Layout 2 | `6ae99ec93840`  |
| 2378   | Layout 2 | `6ae99ec93840`  |
| 2372   | Layout 2 | `6ae99ec93840`  |
| 2358   | Layout 2 | `6ae99ec93840`  |
| 2352   | Layout 2 | `6ae99ec93840`  |
| 2347   | Layout 2 | `6ae99ec93840`  |
| 2343   | Layout 2 | `6ae99ec93840`  |
| 2335   | Layout 2 | `6ae99ec93840`  |
| 2327   | Layout 2 | `6ae99ec93840`  |
| 2324   | Layout 2 | `6ae99ec93840`  |
| 2319   | Layout 2 | `6ae99ec93840`  |
| 2313   | Layout 2 | `6ae99ec93840`  |
| 2308   | Layout 2 | `6ae99ec93840`  |
| 2302   | Layout 2 | `6ae99ec93840`  |
| 2295   | Layout 2 | `6ae99ec93840`  |
| 2290   | Layout 2 | `6ae99ec93840`  |
| 2284   | Layout 2 | `6ae99ec93840`  |
| 2276   | Layout 2 | `6ae99ec93840`  |
| 2269   | Layout 2 | `6ae99ec93840`  |
| 2259   | Layout 2 | `6ae99ec93840`  |
| 2250   | Layout 2 | `6ae99ec93840`  |
| 2243   | Layout 2 | `6ae99ec93840`  |
| 2235   | Layout 2 | `6ae99ec93840`  |
| 2229   | Layout 2 | `6ae99ec93840`  |
| 2224   | Layout 2 | `6ae99ec93840`  |
| 2218   | Layout 2 | `6ae99ec93840`  |
| 2215   | Layout 2 | `6ae99ec93840`  |
| 2207   | Layout 2 | `6ae99ec93840`  |
| 2203   | Layout 2 | `6ae99ec93840`  |
| 2196   | Layout 2 | `6ae99ec93840`  |
| 2192   | Layout 2 | `6ae99ec93840`  |
| 2189   | Layout 2 | `6ae99ec93840`  |
| 2183   | Layout 2 | `6ae99ec93840`  |
| 2179   | Layout 2 | `6ae99ec93840`  |
| 2171   | Layout 2 | `6ae99ec93840`  |
| 2163   | Layout 2 | `6ae99ec93840`  |
| 2156   | Layout 2 | `6ae99ec93840`  |
| 2151   | Layout 2 | `6ae99ec93840`  |
| 2147   | Layout 2 | `6ae99ec93840`  |
| 2142   | Layout 2 | `6ae99ec93840`  |
| 2138   | Layout 2 | `6ae99ec93840`  |
| 2134   | Layout 2 | `6ae99ec93840`  |
| 2130   | Layout 2 | `6ae99ec93840`  |
| 2122   | Layout 2 | `6ae99ec93840`  |
| 2107   | Layout 2 | `6ae99ec93840`  |
| 2098   | Layout 2 | `6ae99ec93840`  |
| 2089   | Layout 2 | `6ae99ec93840`  |
| 2081   | Layout 2 | `6ae99ec93840`  |
| 2073   | Layout 2 | `6ae99ec93840`  |
| 2067   | Layout 2 | `6ae99ec93840`  |
| 2063   | Layout 2 | `6ae99ec93840`  |
| 2059   | Layout 2 | `6ae99ec93840`  |
| 2052   | Layout 2 | `6ae99ec93840`  |
| 2044   | Layout 2 | `6ae99ec93840`  |
| 2039   | Layout 2 | `6ae99ec93840`  |
| 2032   | Layout 2 | `6ae99ec93840`  |
| 2025   | Layout 2 | `6ae99ec93840`  |
| 2011   | Layout 2 | `6ae99ec93840`  |
| 2005   | Layout 2 | `6ae99ec93840`  |
| 2000   | Layout 2 | `6ae99ec93840`  |
| 1996   | Layout 2 | `6ae99ec93840`  |
| 1991   | Layout 2 | `6ae99ec93840`  |
| 1985   | Layout 2 | `6ae99ec93840`  |
| 1980   | Layout 2 | `6ae99ec93840`  |
| 1969   | Layout 2 | `6ae99ec93840`  |
| 1964   | Layout 2 | `6ae99ec93840`  |
| 1958   | Layout 2 | `6ae99ec93840`  |
| 1950   | Layout 2 | `6ae99ec93840`  |
| 1945   | Layout 2 | `6ae99ec93840`  |
| 1937   | Layout 2 | `6ae99ec93840`  |
| 1933   | Layout 2 | `6ae99ec93840`  |
| 1927   | Layout 2 | `6ae99ec93840`  |
| 1921   | Layout 2 | `6ae99ec93840`  |
| 1914   | Layout 2 | `6ae99ec93840`  |
| 1908   | Layout 2 | `6ae99ec93840`  |
| 1897   | Layout 2 | `6ae99ec93840`  |
| 1892   | Layout 2 | `6ae99ec93840`  |
| 1886   | Layout 2 | `6ae99ec93840`  |
| 1881   | Layout 2 | `6ae99ec93840`  |
| 1871   | Layout 2 | `6ae99ec93840`  |
| 1866   | Layout 2 | `6ae99ec93840`  |
| 1862   | Layout 2 | `6ae99ec93840`  |
| 1854   | Layout 2 | `6ae99ec93840`  |
| 1846   | Layout 2 | `6ae99ec93840`  |
| 1838   | Layout 2 | `6ae99ec93840`  |
| 1832   | Layout 2 | `6ae99ec93840`  |
| 1826   | Layout 2 | `6ae99ec93840`  |
| 1822   | Layout 2 | `6ae99ec93840`  |
| 1818   | Layout 2 | `6ae99ec93840`  |
| 1804   | Layout 2 | `6ae99ec93840`  |
| 1794   | Layout 2 | `6ae99ec93840`  |
| 1790   | Layout 2 | `6ae99ec93840`  |
| 1784   | Layout 2 | `6ae99ec93840`  |
| 1774   | Layout 2 | `6ae99ec93840`  |
| 1771   | Layout 2 | `6ae99ec93840`  |
| 1762   | Layout 2 | `6ae99ec93840`  |
| 1759   | Layout 2 | `6ae99ec93840`  |
| 1754   | Layout 2 | `6ae99ec93840`  |
| 1749   | Layout 2 | `6ae99ec93840`  |
| 1743   | Layout 2 | `6ae99ec93840`  |
| 1737   | Layout 2 | `6ae99ec93840`  |
| 1731   | Layout 2 | `6ae99ec93840`  |
| 1725   | Layout 2 | `6ae99ec93840`  |
| 1717   | Layout 2 | `6ae99ec93840`  |
| 1710   | Layout 2 | `6ae99ec93840`  |
| 1704   | Layout 2 | `6ae99ec93840`  |
| 1698   | Layout 2 | `6ae99ec93840`  |
| 1690   | Layout 2 | `6ae99ec93840`  |
| 1685   | Layout 2 | `6ae99ec93840`  |
| 1680   | Layout 2 | `6ae99ec93840`  |
| 1674   | Layout 2 | `6ae99ec93840`  |
| 1668   | Layout 2 | `6ae99ec93840`  |
| 1659   | Layout 2 | `6ae99ec93840`  |
| 1649   | Layout 2 | `6ae99ec93840`  |
| 1642   | Layout 2 | `6ae99ec93840`  |
| 1636   | Layout 2 | `6ae99ec93840`  |
| 1628   | Layout 2 | `6ae99ec93840`  |
| 1622   | Layout 2 | `6ae99ec93840`  |
| 1614   | Layout 2 | `6ae99ec93840`  |
| 1608   | Layout 2 | `6ae99ec93840`  |
| 1602   | Layout 2 | `6ae99ec93840`  |
| 1598   | Layout 2 | `6ae99ec93840`  |
| 1594   | Layout 2 | `6ae99ec93840`  |
| 1590   | Layout 2 | `6ae99ec93840`  |
| 1587   | Layout 2 | `6ae99ec93840`  |
| 1584   | Layout 2 | `6ae99ec93840`  |
| 1579   | Layout 2 | `6ae99ec93840`  |
| 1572   | Layout 2 | `6ae99ec93840`  |
| 1565   | Layout 2 | `6ae99ec93840`  |
| 1559   | Layout 2 | `6ae99ec93840`  |
| 1554   | Layout 2 | `6ae99ec93840`  |
| 1547   | Layout 2 | `6ae99ec93840`  |
| 1537   | Layout 2 | `6ae99ec93840`  |
| 1529   | Layout 2 | `6ae99ec93840`  |
| 1524   | Layout 2 | `6ae99ec93840`  |
| 1519   | Layout 2 | `6ae99ec93840`  |
| 1509   | Layout 2 | `6ae99ec93840`  |
| 1506   | Layout 2 | `6ae99ec93840`  |
| 1504   | Layout 2 | `6ae99ec93840`  |
| 1500   | Layout 2 | `6ae99ec93840`  |
| 1493   | Layout 2 | `6ae99ec93840`  |
| 1489   | Layout 2 | `6ae99ec93840`  |
| 1485   | Layout 2 | `6ae99ec93840`  |
| 1481   | Layout 2 | `6ae99ec93840`  |
| 1474   | Layout 2 | `6ae99ec93840`  |
| 1466   | Layout 2 | `6ae99ec93840`  |
| 1462   | Layout 2 | `6ae99ec93840`  |
| 1459   | Layout 2 | `6ae99ec93840`  |
| 1453   | Layout 2 | `6ae99ec93840`  |
| 1450   | Layout 2 | `6ae99ec93840`  |
| 1445   | Layout 2 | `6ae99ec93840`  |
| 1439   | Layout 2 | `6ae99ec93840`  |
| 1433   | Layout 2 | `6ae99ec93840`  |
| 1430   | Layout 2 | `6ae99ec93840`  |
| 1426   | Layout 2 | `6ae99ec93840`  |
| 1421   | Layout 2 | `6ae99ec93840`  |
| 1417   | Layout 2 | `6ae99ec93840`  |
| 1416   | Layout 2 | `6ae99ec93840`  |
| 1409   | Layout 2 | `6ae99ec93840`  |
| 1405   | Layout 2 | `6ae99ec93840`  |
| 1401   | Layout 2 | `6ae99ec93840`  |
| 1396   | Layout 2 | `6ae99ec93840`  |
| 1391   | Layout 2 | `6ae99ec93840`  |
| 1390   | Layout 2 | `6ae99ec93840`  |
| 1386   | Layout 2 | `6ae99ec93840`  |
| 1381   | Layout 2 | `6ae99ec93840`  |
| 1379   | Layout 2 | `6ae99ec93840`  |
| 1372   | Layout 2 | `6ae99ec93840`  |
| 1366   | Layout 2 | `6ae99ec93840`  |
| 1364   | Layout 2 | `6ae99ec93840`  |
| 1363   | Layout 2 | `6ae99ec93840`  |
| 1360   | Layout 2 | `6ae99ec93840`  |
| 1358   | Layout 2 | `6ae99ec93840`  |
| 1355   | Layout 2 | `6ae99ec93840`  |
| 1351   | Layout 2 | `6ae99ec93840`  |
| 1348   | Layout 2 | `6ae99ec93840`  |
| 1346   | Layout 2 | `6ae99ec93840`  |
| 1341   | Layout 2 | `6ae99ec93840`  |
| 1340   | Layout 2 | `6ae99ec93840`  |
| 1338   | Layout 2 | `6ae99ec93840`  |
| 1335   | Layout 2 | `6ae99ec93840`  |
| 1333   | Layout 2 | `6ae99ec93840`  |
| 1329   | Layout 2 | `6ae99ec93840`  |
| 1327   | Layout 2 | `6ae99ec93840`  |
| 1324   | Layout 2 | `6ae99ec93840`  |
| 1321   | Layout 2 | `6ae99ec93840`  |
| 1319   | Layout 2 | `6ae99ec93840`  |
| 1318   | Layout 1 | `6ae99ec93840`  |
| 1316   | Layout 1 | `6ae99ec93840`  |
| 1313   | Layout 1 | `6ae99ec93840`  |
| 1311   | Layout 1 | `6ae99ec93840`  |
| 1309   | Layout 1 | `6ae99ec93840`  |
| 1304   | Layout 1 | `6ae99ec93840`  |
| 1292   | Layout 1 | `6ae99ec93840`  |
| 1286   | Layout 1 | `6ae99ec93840`  |
| 1280   | Layout 1 | `6ae99ec93840`  |
| 1276   | Layout 1 | `6ae99ec93840`  |
| 1267   | Layout 1 | `6ae99ec93840`  |
| 1261   | Layout 1 | `6ae99ec93840`  |
| 1256   | Layout 1 | `6ae99ec93840`  |
| 1250   | Layout 1 | `6ae99ec93840`  |
| 1246   | Layout 1 | `6ae99ec93840`  |
| 1239   | Layout 1 | `6ae99ec93840`  |
| 1230   | Layout 1 | `6ae99ec93840`  |
| 1226   | Layout 1 | `6ae99ec93840`  |
| 1220   | Layout 1 | `6ae99ec93840`  |
| 1217   | Layout 1 | `6ae99ec93840`  |
| 1211   | Layout 1 | `6ae99ec93840`  |
| 1210   | Layout 1 | `6ae99ec93840`  |
| 1208   | Layout 1 | `6ae99ec93840`  |
| 1203   | Layout 1 | `6ae99ec93840`  |
| 1197   | Layout 1 | `6ae99ec93840`  |
| 1194   | Layout 1 | `6ae99ec93840`  |
| 1192   | Layout 1 | `6ae99ec93840`  |
| 1187   | Layout 1 | `6ae99ec93840`  |
| 1183   | Layout 1 | `6ae99ec93840`  |
| 1177   | Layout 1 | `6ae99ec93840`  |
| 1173   | Layout 1 | `6ae99ec93840`  |
| 1167   | Layout 1 | `6ae99ec93840`  |
| 1164   | Layout 1 | `6ae99ec93840`  |
| 1156   | Layout 1 | `6ae99ec93840`  |
| 1149   | Layout 1 | `6ae99ec93840`  |
| 1144   | Layout 1 | `6ae99ec93840`  |
| 1137   | Layout 1 | `6ae99ec93840`  |
| 1132   | Layout 1 | `6ae99ec93840`  |
| 1127   | Layout 1 | `6ae99ec93840`  |
| 1122   | Layout 1 | `6ae99ec93840`  |
| 1118   | Layout 1 | `6ae99ec93840`  |
| 1114   | Layout 1 | `6ae99ec93840`  |
| 1109   | Layout 1 | `6ae99ec93840`  |
| 1102   | Layout 1 | `6ae99ec93840`  |
| 1096   | Layout 1 | `6ae99ec93840`  |
| 1088   | Layout 1 | `6ae99ec93840`  |
| 1081   | Layout 1 | `6ae99ec93840`  |
| 1076   | Layout 1 | `6ae99ec93840`  |
| 1069   | Layout 1 | `6ae99ec93840`  |
| 1064   | Layout 1 | `6ae99ec93840`  |
| 1058   | Layout 1 | `6ae99ec93840`  |
| 1051   | Layout 1 | `6ae99ec93840`  |
| 1044   | Layout 1 | `6ae99ec93840`  |
| 1036   | Layout 1 | `6ae99ec93840`  |
| 1026   | Layout 1 | `6ae99ec93840`  |
| 1016   | Layout 1 | `6ae99ec93840`  |
| 1009   | Layout 1 | `6ae99ec93840`  |
| 1005   | Layout 1 | `6ae99ec93840`  |
| 1000   | Layout 1 | `6ae99ec93840`  |
| 998    | Layout 1 | `6ae99ec93840`  |
| 990    | Layout 1 | `6ae99ec93840`  |
| 979    | Layout 1 | `6ae99ec93840`  |
| 972    | No file  | `6ae99ec93840`  |
| 963    | No file  | `6ae99ec93840`  |
| 955    | No file  | `6ae99ec93840`  |
| 946    | No file  | `6ae99ec93840`  |
| 938    | No file  | `6ae99ec93840`  |
| 927    | No file  | `6ae99ec93840`  |
| 911    | No file  | `6ae99ec93840`  |
| 904    | No file  | `6ae99ec93840`  |
| 899    | No file  | `6ae99ec93840`  |
| 894    | No file  | `6ae99ec93840`  |
| 885    | No file  | `6ae99ec93840`  |
| 879    | No file  | `6ae99ec93840`  |
| 872    | No file  | `6ae99ec93840`  |
| 864    | No file  | `6ae99ec93840`  |
| 855    | No file  | `6ae99ec93840`  |
| 853    | No file  | `6ae99ec93840`  |
| 845    | No file  | `6ae99ec93840`  |
| 837    | No file  | `6ae99ec93840`  |
| 829    | No file  | `6ae99ec93840`  |
| 822    | No file  | `6ae99ec93840`  |
| 814    | No file  | `6ae99ec93840`  |
| 805    | No file  | `6ae99ec93840`  |
| 794    | No file  | `6ae99ec93840`  |
| 787    | No file  | `6ae99ec93840`  |
| 780    | No file  | `6ae99ec93840`  |
| 771    | No file  | `6ae99ec93840`  |
| 760    | No file  | `6ae99ec93840`  |
| 748    | No file  | `6ae99ec93840`  |
| 741    | No file  | `6ae99ec93840`  |
| 736    | No file  | `6ae99ec93840`  |
| 731    | No file  | `6ae99ec93840`  |
| 723    | No file  | `6ae99ec93840`  |
| 711    | No file  | `6ae99ec93840`  |
| 707    | No file  | `6ae99ec93840`  |
| 697    | No file  | `6ae99ec93840`  |
| 689    | No file  | `6ae99ec93840`  |
| 683    | No file  | `6ae99ec93840`  |
| 678    | No file  | `6ae99ec93840`  |
| 670    | No file  | `6ae99ec93840`  |
| 661    | No file  | `6ae99ec93840`  |
| 656    | No file  | `6ae99ec93840`  |
| 652    | No file  | `6ae99ec93840`  |
| 643    | No file  | `6ae99ec93840`  |
| 637    | No file  | `6ae99ec93840`  |
| 630    | No file  | `6ae99ec93840`  |
| 627    | No file  | `6ae99ec93840`  |
| 621    | No file  | `6ae99ec93840`  |
| 617    | No file  | `6ae99ec93840`  |
| 615    | No file  | `6ae99ec93840`  |
| 606    | No file  | `6ae99ec93840`  |
| 599    | No file  | `6ae99ec93840`  |
| 592    | No file  | `6ae99ec93840`  |
| 586    | No file  | `6ae99ec93840`  |
| 577    | No file  | `6ae99ec93840`  |
| 569    | No file  | `6ae99ec93840`  |
| 561    | No file  | `6ae99ec93840`  |
| 554    | No file  | `6ae99ec93840`  |
| 542    | No file  | `6ae99ec93840`  |
| 532    | No file  | `6ae99ec93840`  |
| 531    | No file  | `6ae99ec93840`  |
| 526    | No file  | `6ae99ec93840`  |
| 521    | No file  | `6ae99ec93840`  |
| 517    | No file  | `6ae99ec93840`  |
| 510    | No file  | `6ae99ec93840`  |
| 508    | No file  | `6ae99ec93840`  |
| 504    | No file  | `6ae99ec93840`  |
| 497    | No file  | `6ae99ec93840`  |
| 491    | No file  | `6ae99ec93840`  |
| 485    | No file  | `6ae99ec93840`  |
| 478    | No file  | `6ae99ec93840`  |
| 472    | No file  | `6ae99ec93840`  |
| 466    | No file  | `6ae99ec93840`  |
| 457    | No file  | `6ae99ec93840`  |
| 452    | No file  | `6ae99ec93840`  |
| 449    | No file  | `6ae99ec93840`  |
| 435    | No file  | `6ae99ec93840`  |

<!-- versions:end -->

## Companion Files

None. The handler names each item with LOC type 0 from
`languagedata_*.loc` when it is loaded, else with the Korean name of the
`ITEM_NAME_KR` lookup index (built from `itemenchant.dbss`), and draws its
icon from the item icon index.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of items                               |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (12 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | item_key      | Item ID; no key above `0xFFFFFF`, so no enhancement level is packed in |
| `+0x04` | u32  | item_name_ref | String table index of the item's Korean name                          |
| `+0x08` | u32  | text_no       | The row of the item name (text type `0`) in the split language file `Head_LanguageData_*.dbss`, `0` for none. `0` on every row of the 8 clients in Row Order, see Field Names |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                    |
| ------- | ------------------ | ------------ | -------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                        |
| `+0x04` | pstr[string_count] | strings      | UTF-16LE Korean item names, each distinct name once      |

## Layout 1

Rows of 8 bytes, without `text_no`. The File Layout and the String Table
are the same as in Layout 2.

### Row (8 bytes)

| Offset  | Type | Field         | Notes                                        |
| ------- | ---- | ------------- | -------------------------------------------- |
| `+0x00` | u32  | item_key      | Item ID                                      |
| `+0x04` | u32  | item_name_ref | String table index of the item's Korean name |

## Rows and Strings

Counted on client 3483 and on client 1784:

| Client | Rows   | Strings | Strings shared by several rows |
| ------ | ------ | ------- | ------------------------------ |
| 3483   | 12,842 | 12,669  | 158 strings, 331 rows          |
| 1784   | 9,000  | 8,776   | 156 strings, 380 rows          |

Every key appears once. The string table holds each distinct name once:
items with the same Korean name (the class variants of one costume piece,
for example) point at the same string. The strings are in the order of
their first use, so the first row that uses a name holds the next index.
Every string has `is_wide` `1` on both clients.

### Row Order

The rows are sorted by `item_key ^ 0xDEADBEEF`, compared as unsigned
numbers. This holds for every row on clients 1319, 1784, 1862, 2107, 2726,
3111, 3483 and 3561.

### Which Items Are Listed

The decompiled version 1784 server code builds the list from the item table.
An item is listed when all of these hold (columns of `Item_Table`):

| Column                         | Condition                                            |
| ------------------------------ | ---------------------------------------------------- |
| `isDisplayWorldMarket`         | Not `0`                                              |
| `maxRegisterCountForWorldMarket` | Not `0`                                            |
| `maxRegisterCountForItemMarket` | Above `0`                                           |
| `DoApplyDirectly`              | `0`                                                  |
| `ExpirationPeriod`             | `0`                                                  |
| `VestedType`                   | `0` or `2`                                           |
| `IsCash`                       | Not `1`, checked on two of the server's service types only |

I tested the rule on client 1784, with the two World Market columns from the
version 1784 server datasheets and the others from the client's
`itemenchant.dbss`. 8,993 items pass and all of them are in the file. The
other 7 of its 9,000 items (600090, 601214 to 601218 and 604489) fail only
because their sheet has `maxRegisterCountForWorldMarket` `0`. The 847 items
of the client that have the display flag and are not listed all have
`maxRegisterCountForItemMarket` `0`. 5,304 listed items are cash items.

The search does not filter the list further: in the game code of client 1784
`ToClient_searchWorldMarketItem` with mode `0` keeps every row whose name
contains the text. Modes `1` and `2` search two other item lists and keep the
hits that are in this file.

## Field Names

No sheet of the version 1784 server datasheets is named after this file; the
rows are a selection of its `Item_Table`. `item_key` is the `Item_Table`
`Index` of the row's item: the official client 1784 file's 9,000 keys are
all in that sheet. `item_name_ref` points at the item's `ItemName`; the live
client check above (12,842 of 12,842 against `itemenchant.dbss`,
client 3483) confirms it without the sheet.

`text_no` came with Layout 2. The game code of client 1784 opens the split
language file of text type `0`, the item names, at the row `text_no` of each
entry and puts the name found there in place of the Korean one. The decompiled
version 1784 server code copies the value from the item, so no sheet column
fills it, and the name search does not read it. Earlier versions of this doc
called it `unknown_08`.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/item_tables.py`: the item
  ID, its icon and its name. The Korean name of the row stays on the record
  as `item_name_kr` for search and export.
