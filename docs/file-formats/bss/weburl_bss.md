# `weburl.bss` Format

## Purpose

The web addresses the game client opens: payment pages, the coupon page,
the game portal, the news and notice pages. A PABR list of URLs with no
count; each URL is a string-table index and a list of insert points,
the character offsets in the URL where the client fills in a value such
as the account number or the language. The client Lua reads the URLs by
web URL type through `ToClient_getWebUrl`. On client 3482 it holds
17 URLs, all on the `naeu.playblackdesert.com` hosts and
`blackdesert.pearlabyss.com`.

Client 3537 ships the file as `weburlstaticstatusmanager.bss`, in Layout 3:
the same 17 URLs, with a u64 insert count, a u32 `insert_type` and no
`extra_set_count`. Clients up to 3483 ship `weburl.bss`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records           | Row bytes              |
| ------ | -------------- | ------------------------------- | ----- | ----------------- | ---------------------- |
| 3      | 3537 and later | `weburlstaticstatusmanager.bss` | 1,396 | 17 Url, 32 Insert | 8                      |
| 2      | 1358 to 3483   | `weburl.bss`                    | 1,236 | 32 Insert, 17 Url | 5                      |
| 1      | 1309 to 1355   | `weburl.bss`                    | 255   | 4 Insert, 8 Url   | 8 to 18, 10 on average |

| Layout | File                            | Known            | Unknown    |
| ------ | ------------------------------- | ---------------- | ---------- |
| 3      | `weburlstaticstatusmanager.bss` | 1,396 B (100.0%) | 0 B (0.0%) |
| 2      | `weburl.bss`                    | 1,236 B (100.0%) | 0 B (0.0%) |
| 1      | `weburl.bss`                    | 255 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `0ece373c3266`  |
| 3561   | Layout 3 | `0ece373c3266`  |
| 3537   | Layout 3 | `0ece373c3266`  |
| 3483   | Layout 2 | `0ece373c3266`  |
| 3482   | Layout 2 | `0ece373c3266`  |
| 3474   | Layout 2 | `0ece373c3266`  |
| 3473   | Layout 2 | `0ece373c3266`  |
| 3464   | Layout 2 | `0ece373c3266`  |
| 3458   | Layout 2 | `0ece373c3266`  |
| 3454   | Layout 2 | `0ece373c3266`  |
| 3444   | Layout 2 | `0ece373c3266`  |
| 3435   | Layout 2 | `0ece373c3266`  |
| 3426   | Layout 2 | `0ece373c3266`  |
| 3418   | Layout 2 | `0ece373c3266`  |
| 3412   | Layout 2 | `0ece373c3266`  |
| 3402   | Layout 2 | `0ece373c3266`  |
| 3396   | Layout 2 | `0ece373c3266`  |
| 3387   | Layout 2 | `0ece373c3266`  |
| 3381   | Layout 2 | `0ece373c3266`  |
| 3373   | Layout 2 | `0ece373c3266`  |
| 3364   | Layout 2 | `0ece373c3266`  |
| 3356   | Layout 2 | `0ece373c3266`  |
| 3349   | Layout 2 | `0ece373c3266`  |
| 3342   | Layout 2 | `0ece373c3266`  |
| 3335   | Layout 2 | `0ece373c3266`  |
| 3326   | Layout 2 | `0ece373c3266`  |
| 3321   | Layout 2 | `0ece373c3266`  |
| 3314   | Layout 2 | `0ece373c3266`  |
| 3303   | Layout 2 | `0ece373c3266`  |
| 3302   | Layout 2 | `0ece373c3266`  |
| 3293   | Layout 2 | `0ece373c3266`  |
| 3283   | Layout 2 | `0ece373c3266`  |
| 3275   | Layout 2 | `0ece373c3266`  |
| 3267   | Layout 2 | `0ece373c3266`  |
| 3258   | Layout 2 | `0ece373c3266`  |
| 3251   | Layout 2 | `0ece373c3266`  |
| 3242   | Layout 2 | `0ece373c3266`  |
| 3235   | Layout 2 | `0ece373c3266`  |
| 3229   | Layout 2 | `0ece373c3266`  |
| 3212   | Layout 2 | `0ece373c3266`  |
| 3203   | Layout 2 | `0ece373c3266`  |
| 3193   | Layout 2 | `0ece373c3266`  |
| 3186   | Layout 2 | `0ece373c3266`  |
| 3177   | Layout 2 | `0ece373c3266`  |
| 3169   | Layout 2 | `0ece373c3266`  |
| 3158   | Layout 2 | `0ece373c3266`  |
| 3151   | Layout 2 | `0ece373c3266`  |
| 3144   | Layout 2 | `0ece373c3266`  |
| 3133   | Layout 2 | `0ece373c3266`  |
| 3125   | Layout 2 | `0ece373c3266`  |
| 3118   | Layout 2 | `0ece373c3266`  |
| 3111   | Layout 2 | `0ece373c3266`  |
| 3103   | Layout 2 | `0ece373c3266`  |
| 3095   | Layout 2 | `0ece373c3266`  |
| 3086   | Layout 2 | `0ece373c3266`  |
| 3072   | Layout 2 | `0ece373c3266`  |
| 3062   | Layout 2 | `0ece373c3266`  |
| 3052   | Layout 2 | `0ece373c3266`  |
| 3045   | Layout 2 | `0ece373c3266`  |
| 3037   | Layout 2 | `0ece373c3266`  |
| 3030   | Layout 2 | `0ece373c3266`  |
| 3021   | Layout 2 | `0ece373c3266`  |
| 3012   | Layout 2 | `0ece373c3266`  |
| 3002   | Layout 2 | `0ece373c3266`  |
| 2995   | Layout 2 | `0ece373c3266`  |
| 2987   | Layout 2 | `0ece373c3266`  |
| 2978   | Layout 2 | `0ece373c3266`  |
| 2970   | Layout 2 | `0ece373c3266`  |
| 2959   | Layout 2 | `0ece373c3266`  |
| 2951   | Layout 2 | `0ece373c3266`  |
| 2942   | Layout 2 | `0ece373c3266`  |
| 2935   | Layout 2 | `0ece373c3266`  |
| 2932   | Layout 2 | `0ece373c3266`  |
| 2923   | Layout 2 | `0ece373c3266`  |
| 2919   | Layout 2 | `0ece373c3266`  |
| 2907   | Layout 2 | `0ece373c3266`  |
| 2900   | Layout 2 | `0ece373c3266`  |
| 2891   | Layout 2 | `0ece373c3266`  |
| 2882   | Layout 2 | `0ece373c3266`  |
| 2872   | Layout 2 | `0ece373c3266`  |
| 2863   | Layout 2 | `0ece373c3266`  |
| 2855   | Layout 2 | `0ece373c3266`  |
| 2849   | Layout 2 | `0ece373c3266`  |
| 2844   | Layout 2 | `0ece373c3266`  |
| 2834   | Layout 2 | `0ece373c3266`  |
| 2825   | Layout 2 | `0ece373c3266`  |
| 2819   | Layout 2 | `0ece373c3266`  |
| 2811   | Layout 2 | `0ece373c3266`  |
| 2803   | Layout 2 | `0ece373c3266`  |
| 2794   | Layout 2 | `0ece373c3266`  |
| 2783   | Layout 2 | `0ece373c3266`  |
| 2774   | Layout 2 | `0ece373c3266`  |
| 2765   | Layout 2 | `0ece373c3266`  |
| 2756   | Layout 2 | `0ece373c3266`  |
| 2750   | Layout 2 | `0ece373c3266`  |
| 2743   | Layout 2 | `0ece373c3266`  |
| 2736   | Layout 2 | `0ece373c3266`  |
| 2726   | Layout 2 | `0ece373c3266`  |
| 2717   | Layout 2 | `0ece373c3266`  |
| 2709   | Layout 2 | `0ece373c3266`  |
| 2703   | Layout 2 | `0ece373c3266`  |
| 2695   | Layout 2 | `0ece373c3266`  |
| 2684   | Layout 2 | `0ece373c3266`  |
| 2672   | Layout 2 | `0ece373c3266`  |
| 2665   | Layout 2 | `0ece373c3266`  |
| 2657   | Layout 2 | `0ece373c3266`  |
| 2649   | Layout 2 | `0ece373c3266`  |
| 2644   | Layout 2 | `0ece373c3266`  |
| 2637   | Layout 2 | `0ece373c3266`  |
| 2629   | Layout 2 | `0ece373c3266`  |
| 2619   | Layout 2 | `0ece373c3266`  |
| 2612   | Layout 2 | `0ece373c3266`  |
| 2606   | Layout 2 | `0ece373c3266`  |
| 2602   | Layout 2 | `0ece373c3266`  |
| 2601   | Layout 2 | `0ece373c3266`  |
| 2592   | Layout 2 | `0ece373c3266`  |
| 2583   | Layout 2 | `0ece373c3266`  |
| 2575   | Layout 2 | `0ece373c3266`  |
| 2567   | Layout 2 | `0ece373c3266`  |
| 2560   | Layout 2 | `0ece373c3266`  |
| 2553   | Layout 2 | `0ece373c3266`  |
| 2545   | Layout 2 | `0ece373c3266`  |
| 2538   | Layout 2 | `0ece373c3266`  |
| 2529   | Layout 2 | `0ece373c3266`  |
| 2519   | Layout 2 | `0ece373c3266`  |
| 2513   | Layout 2 | `0ece373c3266`  |
| 2510   | Layout 2 | `0ece373c3266`  |
| 2507   | Layout 2 | `0ece373c3266`  |
| 2503   | Layout 2 | `0ece373c3266`  |
| 2498   | Layout 2 | `0ece373c3266`  |
| 2492   | Layout 2 | `0ece373c3266`  |
| 2487   | Layout 2 | `0ece373c3266`  |
| 2480   | Layout 2 | `0ece373c3266`  |
| 2474   | Layout 2 | `0ece373c3266`  |
| 2468   | Layout 2 | `0ece373c3266`  |
| 2460   | Layout 2 | `0ece373c3266`  |
| 2453   | Layout 2 | `0ece373c3266`  |
| 2444   | Layout 2 | `0ece373c3266`  |
| 2438   | Layout 2 | `0ece373c3266`  |
| 2434   | Layout 2 | `0ece373c3266`  |
| 2429   | Layout 2 | `0ece373c3266`  |
| 2421   | Layout 2 | `0ece373c3266`  |
| 2414   | Layout 2 | `0ece373c3266`  |
| 2407   | Layout 2 | `0ece373c3266`  |
| 2401   | Layout 2 | `0ece373c3266`  |
| 2397   | Layout 2 | `0ece373c3266`  |
| 2393   | Layout 2 | `0ece373c3266`  |
| 2384   | Layout 2 | `0ece373c3266`  |
| 2378   | Layout 2 | `0ece373c3266`  |
| 2372   | Layout 2 | `0ece373c3266`  |
| 2358   | Layout 2 | `0ece373c3266`  |
| 2352   | Layout 2 | `0ece373c3266`  |
| 2347   | Layout 2 | `0ece373c3266`  |
| 2343   | Layout 2 | `0ece373c3266`  |
| 2335   | Layout 2 | `0ece373c3266`  |
| 2327   | Layout 2 | `0ece373c3266`  |
| 2324   | Layout 2 | `0ece373c3266`  |
| 2319   | Layout 2 | `0ece373c3266`  |
| 2313   | Layout 2 | `0ece373c3266`  |
| 2308   | Layout 2 | `0ece373c3266`  |
| 2302   | Layout 2 | `0ece373c3266`  |
| 2295   | Layout 2 | `0ece373c3266`  |
| 2290   | Layout 2 | `0ece373c3266`  |
| 2284   | Layout 2 | `0ece373c3266`  |
| 2276   | Layout 2 | `0ece373c3266`  |
| 2269   | Layout 2 | `0ece373c3266`  |
| 2259   | Layout 2 | `0ece373c3266`  |
| 2250   | Layout 2 | `0ece373c3266`  |
| 2243   | Layout 2 | `0ece373c3266`  |
| 2235   | Layout 2 | `0ece373c3266`  |
| 2229   | Layout 2 | `0ece373c3266`  |
| 2224   | Layout 2 | `0ece373c3266`  |
| 2218   | Layout 2 | `0ece373c3266`  |
| 2215   | Layout 2 | `0ece373c3266`  |
| 2207   | Layout 2 | `0ece373c3266`  |
| 2203   | Layout 2 | `0ece373c3266`  |
| 2196   | Layout 2 | `0ece373c3266`  |
| 2192   | Layout 2 | `0ece373c3266`  |
| 2189   | Layout 2 | `0ece373c3266`  |
| 2183   | Layout 2 | `0ece373c3266`  |
| 2179   | Layout 2 | `0ece373c3266`  |
| 2171   | Layout 2 | `0ece373c3266`  |
| 2163   | Layout 2 | `0ece373c3266`  |
| 2156   | Layout 2 | `0ece373c3266`  |
| 2151   | Layout 2 | `0ece373c3266`  |
| 2147   | Layout 2 | `0ece373c3266`  |
| 2142   | Layout 2 | `0ece373c3266`  |
| 2138   | Layout 2 | `0ece373c3266`  |
| 2134   | Layout 2 | `0ece373c3266`  |
| 2130   | Layout 2 | `0ece373c3266`  |
| 2122   | Layout 2 | `0ece373c3266`  |
| 2107   | Layout 2 | `0ece373c3266`  |
| 2098   | Layout 2 | `0ece373c3266`  |
| 2089   | Layout 2 | `0ece373c3266`  |
| 2081   | Layout 2 | `0ece373c3266`  |
| 2073   | Layout 2 | `0ece373c3266`  |
| 2067   | Layout 2 | `0ece373c3266`  |
| 2063   | Layout 2 | `0ece373c3266`  |
| 2059   | Layout 2 | `0ece373c3266`  |
| 2052   | Layout 2 | `0ece373c3266`  |
| 2044   | Layout 2 | `0ece373c3266`  |
| 2039   | Layout 2 | `0ece373c3266`  |
| 2032   | Layout 2 | `0ece373c3266`  |
| 2025   | Layout 2 | `0ece373c3266`  |
| 2011   | Layout 2 | `0ece373c3266`  |
| 2005   | Layout 2 | `0ece373c3266`  |
| 2000   | Layout 2 | `0ece373c3266`  |
| 1996   | Layout 2 | `0ece373c3266`  |
| 1991   | Layout 2 | `0ece373c3266`  |
| 1985   | Layout 2 | `0ece373c3266`  |
| 1980   | Layout 2 | `0ece373c3266`  |
| 1969   | Layout 2 | `0ece373c3266`  |
| 1964   | Layout 2 | `0ece373c3266`  |
| 1958   | Layout 2 | `0ece373c3266`  |
| 1950   | Layout 2 | `0ece373c3266`  |
| 1945   | Layout 2 | `0ece373c3266`  |
| 1937   | Layout 2 | `0ece373c3266`  |
| 1933   | Layout 2 | `0ece373c3266`  |
| 1927   | Layout 2 | `0ece373c3266`  |
| 1921   | Layout 2 | `0ece373c3266`  |
| 1914   | Layout 2 | `0ece373c3266`  |
| 1908   | Layout 2 | `0ece373c3266`  |
| 1897   | Layout 2 | `0ece373c3266`  |
| 1892   | Layout 2 | `0ece373c3266`  |
| 1886   | Layout 2 | `0ece373c3266`  |
| 1881   | Layout 2 | `0ece373c3266`  |
| 1871   | Layout 2 | `0ece373c3266`  |
| 1866   | Layout 2 | `0ece373c3266`  |
| 1862   | Layout 2 | `0ece373c3266`  |
| 1854   | Layout 2 | `0ece373c3266`  |
| 1846   | Layout 2 | `0ece373c3266`  |
| 1838   | Layout 2 | `0ece373c3266`  |
| 1832   | Layout 2 | `0ece373c3266`  |
| 1826   | Layout 2 | `0ece373c3266`  |
| 1822   | Layout 2 | `0ece373c3266`  |
| 1818   | Layout 2 | `0ece373c3266`  |
| 1804   | Layout 2 | `0ece373c3266`  |
| 1794   | Layout 2 | `0ece373c3266`  |
| 1790   | Layout 2 | `0ece373c3266`  |
| 1784   | Layout 2 | `0ece373c3266`  |
| 1774   | Layout 2 | `0ece373c3266`  |
| 1771   | Layout 2 | `0ece373c3266`  |
| 1762   | Layout 2 | `0ece373c3266`  |
| 1759   | Layout 2 | `0ece373c3266`  |
| 1754   | Layout 2 | `0ece373c3266`  |
| 1749   | Layout 2 | `0ece373c3266`  |
| 1743   | Layout 2 | `0ece373c3266`  |
| 1737   | Layout 2 | `0ece373c3266`  |
| 1731   | Layout 2 | `0ece373c3266`  |
| 1725   | Layout 2 | `0ece373c3266`  |
| 1717   | Layout 2 | `0ece373c3266`  |
| 1710   | Layout 2 | `0ece373c3266`  |
| 1704   | Layout 2 | `0ece373c3266`  |
| 1698   | Layout 2 | `0ece373c3266`  |
| 1690   | Layout 2 | `0ece373c3266`  |
| 1685   | Layout 2 | `0ece373c3266`  |
| 1680   | Layout 2 | `0ece373c3266`  |
| 1674   | Layout 2 | `0ece373c3266`  |
| 1668   | Layout 2 | `0ece373c3266`  |
| 1659   | Layout 2 | `0ece373c3266`  |
| 1649   | Layout 2 | `0ece373c3266`  |
| 1642   | Layout 2 | `0ece373c3266`  |
| 1636   | Layout 2 | `0ece373c3266`  |
| 1628   | Layout 2 | `0ece373c3266`  |
| 1622   | Layout 2 | `0ece373c3266`  |
| 1614   | Layout 2 | `0ece373c3266`  |
| 1608   | Layout 2 | `0ece373c3266`  |
| 1602   | Layout 2 | `0ece373c3266`  |
| 1598   | Layout 2 | `0ece373c3266`  |
| 1594   | Layout 2 | `0ece373c3266`  |
| 1590   | Layout 2 | `0ece373c3266`  |
| 1587   | Layout 2 | `0ece373c3266`  |
| 1584   | Layout 2 | `0ece373c3266`  |
| 1579   | Layout 2 | `0ece373c3266`  |
| 1572   | Layout 2 | `0ece373c3266`  |
| 1565   | Layout 2 | `0ece373c3266`  |
| 1559   | Layout 2 | `0ece373c3266`  |
| 1554   | Layout 2 | `0ece373c3266`  |
| 1547   | Layout 2 | `0ece373c3266`  |
| 1537   | Layout 2 | `0ece373c3266`  |
| 1529   | Layout 2 | `0ece373c3266`  |
| 1524   | Layout 2 | `0ece373c3266`  |
| 1519   | Layout 2 | `0ece373c3266`  |
| 1509   | Layout 2 | `0ece373c3266`  |
| 1506   | Layout 2 | `0ece373c3266`  |
| 1504   | Layout 2 | `0ece373c3266`  |
| 1500   | Layout 2 | `0ece373c3266`  |
| 1493   | Layout 2 | `0ece373c3266`  |
| 1489   | Layout 2 | `0ece373c3266`  |
| 1485   | Layout 2 | `0ece373c3266`  |
| 1481   | Layout 2 | `0ece373c3266`  |
| 1474   | Layout 2 | `0ece373c3266`  |
| 1466   | Layout 2 | `0ece373c3266`  |
| 1462   | Layout 2 | `0ece373c3266`  |
| 1459   | Layout 2 | `0ece373c3266`  |
| 1453   | Layout 2 | `0ece373c3266`  |
| 1450   | Layout 2 | `0ece373c3266`  |
| 1445   | Layout 2 | `0ece373c3266`  |
| 1439   | Layout 2 | `0ece373c3266`  |
| 1433   | Layout 2 | `0ece373c3266`  |
| 1430   | Layout 2 | `0ece373c3266`  |
| 1426   | Layout 2 | `0ece373c3266`  |
| 1421   | Layout 2 | `0ece373c3266`  |
| 1417   | Layout 2 | `0ece373c3266`  |
| 1416   | Layout 2 | `0ece373c3266`  |
| 1409   | Layout 2 | `0ece373c3266`  |
| 1405   | Layout 2 | `0ece373c3266`  |
| 1401   | Layout 2 | `0ece373c3266`  |
| 1396   | Layout 2 | `0ece373c3266`  |
| 1391   | Layout 2 | `0ece373c3266`  |
| 1390   | Layout 2 | `0ece373c3266`  |
| 1386   | Layout 2 | `0ece373c3266`  |
| 1381   | Layout 2 | `0ece373c3266`  |
| 1379   | Layout 2 | `0ece373c3266`  |
| 1372   | Layout 2 | `0ece373c3266`  |
| 1366   | Layout 2 | `0ece373c3266`  |
| 1364   | Layout 2 | `0ece373c3266`  |
| 1363   | Layout 2 | `0ece373c3266`  |
| 1360   | Layout 2 | `0ece373c3266`  |
| 1358   | Layout 2 | `0ece373c3266`  |
| 1355   | Layout 1 | `0ece373c3266`  |
| 1351   | Layout 1 | `0ece373c3266`  |
| 1348   | Layout 1 | `0ece373c3266`  |
| 1346   | Layout 1 | `0ece373c3266`  |
| 1341   | Layout 1 | `0ece373c3266`  |
| 1340   | Layout 1 | `0ece373c3266`  |
| 1338   | Layout 1 | `0ece373c3266`  |
| 1335   | Layout 1 | `0ece373c3266`  |
| 1333   | Layout 1 | `0ece373c3266`  |
| 1329   | Layout 1 | `0ece373c3266`  |
| 1327   | Layout 1 | `0ece373c3266`  |
| 1324   | Layout 1 | `0ece373c3266`  |
| 1321   | Layout 1 | `0ece373c3266`  |
| 1319   | Layout 1 | `0ece373c3266`  |
| 1318   | Layout 1 | `0ece373c3266`  |
| 1316   | Layout 1 | `0ece373c3266`  |
| 1313   | Layout 1 | `0ece373c3266`  |
| 1311   | Layout 1 | `0ece373c3266`  |
| 1309   | Layout 1 | `0ece373c3266`  |
| 1304   | No file  | `0ece373c3266`  |
| 1292   | No file  | `0ece373c3266`  |
| 1286   | No file  | `0ece373c3266`  |
| 1280   | No file  | `0ece373c3266`  |
| 1276   | No file  | `0ece373c3266`  |
| 1267   | No file  | `0ece373c3266`  |
| 1261   | No file  | `0ece373c3266`  |
| 1256   | No file  | `0ece373c3266`  |
| 1250   | No file  | `0ece373c3266`  |
| 1246   | No file  | `0ece373c3266`  |
| 1239   | No file  | `0ece373c3266`  |
| 1230   | No file  | `0ece373c3266`  |
| 1226   | No file  | `0ece373c3266`  |
| 1220   | No file  | `0ece373c3266`  |
| 1217   | No file  | `0ece373c3266`  |
| 1211   | No file  | `0ece373c3266`  |
| 1210   | No file  | `0ece373c3266`  |
| 1208   | No file  | `0ece373c3266`  |
| 1203   | No file  | `0ece373c3266`  |
| 1197   | No file  | `0ece373c3266`  |
| 1194   | No file  | `0ece373c3266`  |
| 1192   | No file  | `0ece373c3266`  |
| 1187   | No file  | `0ece373c3266`  |
| 1183   | No file  | `0ece373c3266`  |
| 1177   | No file  | `0ece373c3266`  |
| 1173   | No file  | `0ece373c3266`  |
| 1167   | No file  | `0ece373c3266`  |
| 1164   | No file  | `0ece373c3266`  |
| 1156   | No file  | `0ece373c3266`  |
| 1149   | No file  | `0ece373c3266`  |
| 1144   | No file  | `0ece373c3266`  |
| 1137   | No file  | `0ece373c3266`  |
| 1132   | No file  | `0ece373c3266`  |
| 1127   | No file  | `0ece373c3266`  |
| 1122   | No file  | `0ece373c3266`  |
| 1118   | No file  | `0ece373c3266`  |
| 1114   | No file  | `0ece373c3266`  |
| 1109   | No file  | `0ece373c3266`  |
| 1102   | No file  | `0ece373c3266`  |
| 1096   | No file  | `0ece373c3266`  |
| 1088   | No file  | `0ece373c3266`  |
| 1081   | No file  | `0ece373c3266`  |
| 1076   | No file  | `0ece373c3266`  |
| 1069   | No file  | `0ece373c3266`  |
| 1064   | No file  | `0ece373c3266`  |
| 1058   | No file  | `0ece373c3266`  |
| 1051   | No file  | `0ece373c3266`  |
| 1044   | No file  | `0ece373c3266`  |
| 1036   | No file  | `0ece373c3266`  |
| 1026   | No file  | `0ece373c3266`  |
| 1016   | No file  | `0ece373c3266`  |
| 1009   | No file  | `0ece373c3266`  |
| 1005   | No file  | `0ece373c3266`  |
| 1000   | No file  | `0ece373c3266`  |
| 998    | No file  | `0ece373c3266`  |
| 990    | No file  | `0ece373c3266`  |
| 979    | No file  | `0ece373c3266`  |
| 972    | No file  | `0ece373c3266`  |
| 963    | No file  | `0ece373c3266`  |
| 955    | No file  | `0ece373c3266`  |
| 946    | No file  | `0ece373c3266`  |
| 938    | No file  | `0ece373c3266`  |
| 927    | No file  | `0ece373c3266`  |
| 911    | No file  | `0ece373c3266`  |
| 904    | No file  | `0ece373c3266`  |
| 899    | No file  | `0ece373c3266`  |
| 894    | No file  | `0ece373c3266`  |
| 885    | No file  | `0ece373c3266`  |
| 879    | No file  | `0ece373c3266`  |
| 872    | No file  | `0ece373c3266`  |
| 864    | No file  | `0ece373c3266`  |
| 855    | No file  | `0ece373c3266`  |
| 853    | No file  | `0ece373c3266`  |
| 845    | No file  | `0ece373c3266`  |
| 837    | No file  | `0ece373c3266`  |
| 829    | No file  | `0ece373c3266`  |
| 822    | No file  | `0ece373c3266`  |
| 814    | No file  | `0ece373c3266`  |
| 805    | No file  | `0ece373c3266`  |
| 794    | No file  | `0ece373c3266`  |
| 787    | No file  | `0ece373c3266`  |
| 780    | No file  | `0ece373c3266`  |
| 771    | No file  | `0ece373c3266`  |
| 760    | No file  | `0ece373c3266`  |
| 748    | No file  | `0ece373c3266`  |
| 741    | No file  | `0ece373c3266`  |
| 736    | No file  | `0ece373c3266`  |
| 731    | No file  | `0ece373c3266`  |
| 723    | No file  | `0ece373c3266`  |
| 711    | No file  | `0ece373c3266`  |
| 707    | No file  | `0ece373c3266`  |
| 697    | No file  | `0ece373c3266`  |
| 689    | No file  | `0ece373c3266`  |
| 683    | No file  | `0ece373c3266`  |
| 678    | No file  | `0ece373c3266`  |
| 670    | No file  | `0ece373c3266`  |
| 661    | No file  | `0ece373c3266`  |
| 656    | No file  | `0ece373c3266`  |
| 652    | No file  | `0ece373c3266`  |
| 643    | No file  | `0ece373c3266`  |
| 637    | No file  | `0ece373c3266`  |
| 630    | No file  | `0ece373c3266`  |
| 627    | No file  | `0ece373c3266`  |
| 621    | No file  | `0ece373c3266`  |
| 617    | No file  | `0ece373c3266`  |
| 615    | No file  | `0ece373c3266`  |
| 606    | No file  | `0ece373c3266`  |
| 599    | No file  | `0ece373c3266`  |
| 592    | No file  | `0ece373c3266`  |
| 586    | No file  | `0ece373c3266`  |
| 577    | No file  | `0ece373c3266`  |
| 569    | No file  | `0ece373c3266`  |
| 561    | No file  | `0ece373c3266`  |
| 554    | No file  | `0ece373c3266`  |
| 542    | No file  | `0ece373c3266`  |
| 532    | No file  | `0ece373c3266`  |
| 531    | No file  | `0ece373c3266`  |
| 526    | No file  | `0ece373c3266`  |
| 521    | No file  | `0ece373c3266`  |
| 517    | No file  | `0ece373c3266`  |
| 510    | No file  | `0ece373c3266`  |
| 508    | No file  | `0ece373c3266`  |
| 504    | No file  | `0ece373c3266`  |
| 497    | No file  | `0ece373c3266`  |
| 491    | No file  | `0ece373c3266`  |
| 485    | No file  | `0ece373c3266`  |
| 478    | No file  | `0ece373c3266`  |
| 472    | No file  | `0ece373c3266`  |
| 466    | No file  | `0ece373c3266`  |
| 457    | No file  | `0ece373c3266`  |
| 452    | No file  | `0ece373c3266`  |
| 449    | No file  | `0ece373c3266`  |
| 435    | No file  | `0ece373c3266`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 3

### File Layout

| Offset      | Type               | Field        | Notes                                              |
| ----------- | ------------------ | ------------ | -------------------------------------------------- |
| `+0x00`     | char[4]            | magic        | ASCII `PABR`                                       |
| `+0x04`     | Url[..table_start] | urls         | The URLs from position `0`, up to the string table |
| `urls+0x00` | String Table       | string_table | See String Table                                   |
| `EOF-0x08`  | u32                | table_start  | Offset of the string table, where `urls` ends      |
| `EOF-0x04`  | u32                | zero         | Always `0`                                         |

The file stores no URL count, and no value follows the last URL: the URLs
run up to `table_start`. Only the first URL reads string `0`, as in
Layout 2.

### Url (variable: 12 bytes + inserts)

| Offset  | Type                 | Field        | Notes                                                       |
| ------- | -------------------- | ------------ | ----------------------------------------------------------- |
| `+0x00` | u32                  | url_ref      | String table index of the URL text; the empty string for an unused position |
| `+0x04` | u64                  | insert_count | Number of insert points; `0` for the empty URL              |
| `+0x0C` | Insert[insert_count] | inserts      | See Insert, in rising `insert_offset` order                 |

### Insert (8 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | insert_offset | Character offset in the URL text where the value goes in              |
| `+0x04` | u32  | insert_type   | Which value goes in, `0` to `7` without `1` on client 3537; see Insert Types |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                     |
| ------- | ------------------ | ------------ | --------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `16` on client 3537                    |
| `+0x04` | pstr[string_count] | strings      | UTF-8 URL texts in first-use order, one empty string      |

## Layout 2

Against Layout 3, the insert count is a u32, `insert_type` a u8, and
`extra_set_count` follows the last URL.

### File Layout

| Offset                     | Type                     | Field              | Notes                                                                  |
| -------------------------- | ------------------------ | ------------------ | ---------------------------------------------------------------------- |
| `+0x00`                    | char[4]                  | magic              | ASCII `PABR`                                                           |
| `+0x04`                    | Url                      | first_url          | The URL at position `0`; see Url                                       |
| `first_url+0x00`           | Url[while url_ref != 0]  | urls               | The URLs at positions `1` and up, up to `extra_set_count`           |
| `urls+0x00`                | u32                      | extra_set_count | Number of extra URL sets. `0` on clients 1358 to 3483, see Extra URL Sets |
| `urls+0x04`                | String Table             | string_table       | See String Table                                                       |
| `string_table+0x00`        | u32                      | table_start        | Offset of the string table, 4 bytes after the last URL                 |
| `string_table+0x04`        | u32                      | zero               | Always `0`                                                             |

The file stores no URL count. The string table lists its strings in
first-use order, so the first URL always reads string `0` and a later URL
reads `0` only if it repeats the first one, which no client checked does.
A reader takes `first_url`, then URLs up to the `url_ref` of `0` that
`extra_set_count` holds, which ends 4 bytes before `table_start`.

### Url (variable: 8 bytes + inserts)

| Offset  | Type                 | Field        | Notes                                                       |
| ------- | -------------------- | ------------ | ----------------------------------------------------------- |
| `+0x00` | u32                  | url_ref      | String table index of the URL text; the empty string for an unused position |
| `+0x04` | u32                  | insert_count | Number of insert points; `0` for the empty URL              |
| `+0x08` | Insert[insert_count] | inserts      | See Insert, in rising `insert_offset` order                 |

### Insert (5 bytes)

| Offset  | Type | Field         | Notes                                                                 |
| ------- | ---- | ------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | insert_offset | Character offset in the URL text where the value goes in              |
| `+0x04` | u8   | insert_type   | Which value goes in, `0` to `7` without `1` on client 3482; see Insert Types |

## Layout 1

### File Layout

| Offset      | Type               | Field        | Notes                                                   |
| ----------- | ------------------ | ------------ | ------------------------------------------------------- |
| `+0x00`     | char[4]            | magic        | ASCII `PABR`                                            |
| `+0x04`     | Url[..table_start] | urls         | The URLs from position `0`, up to the string table      |
| `urls+0x00` | String Table       | string_table | See String Table                                        |
| `EOF-0x08`  | u32                | table_start  | Offset of the string table, where `urls` ends           |
| `EOF-0x04`  | u32                | zero         | Always `0`                                              |

There is no `extra_set_count`. An unused position reads the empty
string, which is not string `0` here.

## Insert Types

`insert_type` is the place of a placeholder in the client's list, checked in
the game code of client 1784. The `URLSetting` sheet writes them into its URLs
as `{userid}`. The text before the insert is that of client 3482, and the last
column the placeholder [`sha_weburl.bss`](sha_weburl_bss.md) writes at the
matching place of its Shadow Arena URLs.

| `insert_type` | Placeholder      | Text before the insert                              | URLs (client 3482) | Same place in `sha_weburl.bss` |
| ------------- | ---------------- | --------------------------------------------------- | ------------------ | ------------------------------ |
| `0`           | `userid`         | `?userId=`, `?accountNo=`                           | 3                  | none                           |
| `1`           | `ticket`         | On no URL of clients 1309 to 3561                   | 0                  | none                           |
| `2`           | `steamticket`    | `&sessionTicket=`                                   | 2                  | none                           |
| `3`           | `langtype`       | `&lang=`                                            | 2                  | `{lang}` after `language=`     |
| `4`           | `alphatag`       | `https://`, on every URL                            | 16                 | `{branch}`                     |
| `5`           | `nationtag`      | `https://` after type `4`, on the `game-*` hosts    | 4                  | `{region}`                     |
| `6`           | `webCultureCode` | `www.naeu.playblackdesert.com/`, before a page path | 4                  | none                           |
| `7`           | not known        | `&userNo=`, from client 1921 on                     | 1                  | none                           |

## Extra URL Sets

`extra_set_count` counts further sets of URLs, one per resource type. Each set
is a u8 with the resource type and then the same number of URLs again. No
client holds one, so the layout does not list them. They come from the
`URLSetting_Resource` sheet, whose `ResourceType` column names the type (`PT`
and `ES` in the version 1784 server sheet). Checked in the game code of
client 1784.

## URLs

Client 3482, the URL text with each insert point as its placeholder (see Insert Types),
`{7}` for the type with no known name:

| Position | URL                                                                                                   |
| -------- | ----------------------------------------------------------------------------------------------------- |
| `0`  | `https://{alphatag}payment.naeu.playblackdesert.com/Pay/AcoinCharge?userId={userid}`                              |
| `1`  | `https://{alphatag}payment.naeu.playblackdesert.com/Pay/Steam?accountNo={userid}&sessionTicket={steamticket}&lang={langtype}`      |
| `2`  | `https://{alphatag}www.naeu.playblackdesert.com/{webCultureCode}/InGame/AdventurerNotes`                                  |
| `3`  | `https://{alphatag}{nationtag}game-portal.naeu.playblackdesert.com/Coupon`                                           |
| `4`  | `https://{alphatag}{nationtag}game.naeu.playblackdesert.com`                                                         |
| `5`  | `https://{alphatag}{nationtag}game-api.naeu.playblackdesert.com`                                                     |
| `6`  | `https://{alphatag}{nationtag}game-portal.naeu.playblackdesert.com`                                                  |
| `7`  | `https://{alphatag}payment.naeu.playblackdesert.com`                                                         |
| `8`  | `https://{alphatag}www.naeu.playblackdesert.com`                                                             |
| `9`  | `https://{alphatag}www.naeu.playblackdesert.com/{webCultureCode}/News/Notice/Search/`                                     |
| `10` | `https://{alphatag}blackdesert.pearlabyss.com`                                                               |
| `11` | `https://{alphatag}payment.naeu.playblackdesert.com/Pay/Steam/WebStorage?accountNo={userid}&userNo={7}&sessionTicket={steamticket}&lang={langtype}` |
| `12` | `https://{alphatag}bdo-portal.naeu.playblackdesert.com`                                                      |
| `13` | `https://{alphatag}www.naeu.playblackdesert.com/InGame/Banner/Index?bannerType=0&bannerPosition=`            |
| `14` | the same as position `9`                                                                                |
| `15` | empty                                                                                                 |
| `16` | `https://{alphatag}www.naeu.playblackdesert.com/{webCultureCode}/News/Detail?groupContentNo=`                             |

## Field Names

The placeholder names and the 17 URLs of client 1784 come from the
`URLSetting` sheet of the version 1784 server datasheets, one row per
`PA_GAME_SERVICE_TYPE`. The placeholders of its NA and EU row (`12`) sit at
the file's insert points. Its columns are the positions `0` to `16`, in the
order the game code of client 1784 stores them. Clients 1649 to 1804 hold
these 17 URLs, the other clients another number:

| Position | Column                                             |
| -------- | -------------------------------------------------- |
| `0`      | `ChargeCash`                                       |
| `1`      | `ChargeCachSteam` (sic)                            |
| `2`      | `IngameBoard`                                      |
| `3`      | `IngameCoupon`                                     |
| `4`      | `IngameWeb`                                        |
| `5`      | `IngamePortal`                                     |
| `6`      | `Pay`                                              |
| `7`      | `IngameWiki`                                       |
| `8`      | `IngamePetWiki`                                    |
| `9`      | `IngameMaidWiki`                                   |
| `10`     | `IngameFairyWiki`                                  |
| `11`     | `IngamePearlAppWiki` (empty)                       |
| `12`     | `IngameFamilyInventoryWiki`                        |
| `13`     | `IngameHorseRacingWiki`                            |
| `14`     | `IngameFairyRate`                                  |
| `15`     | `SeasonNotice`                                     |
| `16`     | `GTAccount`                                        |

The columns do not name the URLs of client 3482 above: its position `16` is a
news entry, not the account page.

The client Lua of client 3482 reads the URLs through
`ToClient_getWebUrl(__eWebUrl_IngameWeb)` (the Arsha server application
page, `panel_arsha_applyweb_all_1.lua`),
`ToClient_getWebUrl(__eWebUrl_Notice) .. "hboost"`
(`panel_widget_menu_remake_2.lua`) and
`ToClient_getWebUrl(__eWebUrl_InGameCashWebDescUrl) .. tostring(keyword)`
(`panel_window_expiriencewiki_all_2.lua`). The `__eWebUrl_*` values are
set by the client code, so which position each one reads on later clients is
open.

## Notes

- Layout 1 has no `extra_set_count`: its URLs run up to the string
  table, and its unused positions read the empty string, which is not
  string `0` there (`url_ref` `2` on client 1355).
- Client 1784 holds 17 URLs, client 2107 22 and client 2765 24. The
  older URLs spell the language into the path (`/en-US/Wiki?wikiNo=148`)
  where client 3482 has an insert of type `6`.
- The URL texts are those of the NA and EU client the test clients come
  from.
- The handler (`_bss/weburl/`) shows one row per URL, with the URL text
  and its insert points.

## Open Questions

### What Insert Type 7 Is Called

Type `7` follows `userNo=`, first on client 1921. The placeholder list of
client 1784 ends at type `6`, so its name is not known.

### Which Position Each `__eWebUrl` Type Reads

The Lua appends `hboost` to `__eWebUrl_Notice`, which fits the
`/News/Notice/Search/` URLs at positions `9` and `14`, and a keyword to
`__eWebUrl_InGameCashWebDescUrl`. The enum values are not in the client
Lua, so the position of each type is open.
