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
`unknown_after_urls`. Clients up to 3483 ship `weburl.bss`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                            | Bytes | Records           | Row bytes              |
| ------ | -------------- | ------------------------------- | ----- | ----------------- | ---------------------- |
| 3      | 3537 and later | `weburlstaticstatusmanager.bss` | 1,396 | 32 Insert, 17 Url | 8                      |
| 2      | 1358 to 3483   | `weburl.bss`                    | 1,236 | 32 Insert, 17 Url | 5                      |
| 1      | 1309 to 1355   | `weburl.bss`                    | 255   | 4 Insert, 8 Url   | 8 to 18, 10 on average |

| Layout | File                            | Known            | Unknown    |
| ------ | ------------------------------- | ---------------- | ---------- |
| 3      | `weburlstaticstatusmanager.bss` | 1,396 B (100.0%) | 0 B (0.0%) |
| 2      | `weburl.bss`                    | 1,232 B (99.7%)  | 4 B (0.3%) |
| 1      | `weburl.bss`                    | 255 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `6b79c0922dd4`  |
| 3537   | Layout 3 | `6b79c0922dd4`  |
| 3483   | Layout 2 | `6b79c0922dd4`  |
| 3482   | Layout 2 | `6b79c0922dd4`  |
| 3474   | Layout 2 | `6b79c0922dd4`  |
| 3473   | Layout 2 | `6b79c0922dd4`  |
| 3464   | Layout 2 | `6b79c0922dd4`  |
| 3458   | Layout 2 | `6b79c0922dd4`  |
| 3454   | Layout 2 | `6b79c0922dd4`  |
| 3444   | Layout 2 | `6b79c0922dd4`  |
| 3435   | Layout 2 | `6b79c0922dd4`  |
| 3426   | Layout 2 | `6b79c0922dd4`  |
| 3418   | Layout 2 | `6b79c0922dd4`  |
| 3412   | Layout 2 | `6b79c0922dd4`  |
| 3402   | Layout 2 | `6b79c0922dd4`  |
| 3396   | Layout 2 | `6b79c0922dd4`  |
| 3387   | Layout 2 | `6b79c0922dd4`  |
| 3381   | Layout 2 | `6b79c0922dd4`  |
| 3373   | Layout 2 | `6b79c0922dd4`  |
| 3364   | Layout 2 | `6b79c0922dd4`  |
| 3356   | Layout 2 | `6b79c0922dd4`  |
| 3349   | Layout 2 | `6b79c0922dd4`  |
| 3342   | Layout 2 | `6b79c0922dd4`  |
| 3335   | Layout 2 | `6b79c0922dd4`  |
| 3326   | Layout 2 | `6b79c0922dd4`  |
| 3321   | Layout 2 | `6b79c0922dd4`  |
| 3314   | Layout 2 | `6b79c0922dd4`  |
| 3303   | Layout 2 | `6b79c0922dd4`  |
| 3302   | Layout 2 | `6b79c0922dd4`  |
| 3293   | Layout 2 | `6b79c0922dd4`  |
| 3283   | Layout 2 | `6b79c0922dd4`  |
| 3275   | Layout 2 | `6b79c0922dd4`  |
| 3267   | Layout 2 | `6b79c0922dd4`  |
| 3258   | Layout 2 | `6b79c0922dd4`  |
| 3251   | Layout 2 | `6b79c0922dd4`  |
| 3242   | Layout 2 | `6b79c0922dd4`  |
| 3235   | Layout 2 | `6b79c0922dd4`  |
| 3229   | Layout 2 | `6b79c0922dd4`  |
| 3212   | Layout 2 | `6b79c0922dd4`  |
| 3203   | Layout 2 | `6b79c0922dd4`  |
| 3193   | Layout 2 | `6b79c0922dd4`  |
| 3186   | Layout 2 | `6b79c0922dd4`  |
| 3177   | Layout 2 | `6b79c0922dd4`  |
| 3169   | Layout 2 | `6b79c0922dd4`  |
| 3158   | Layout 2 | `6b79c0922dd4`  |
| 3151   | Layout 2 | `6b79c0922dd4`  |
| 3144   | Layout 2 | `6b79c0922dd4`  |
| 3133   | Layout 2 | `6b79c0922dd4`  |
| 3125   | Layout 2 | `6b79c0922dd4`  |
| 3118   | Layout 2 | `6b79c0922dd4`  |
| 3111   | Layout 2 | `6b79c0922dd4`  |
| 3103   | Layout 2 | `6b79c0922dd4`  |
| 3095   | Layout 2 | `6b79c0922dd4`  |
| 3086   | Layout 2 | `6b79c0922dd4`  |
| 3072   | Layout 2 | `6b79c0922dd4`  |
| 3062   | Layout 2 | `6b79c0922dd4`  |
| 3052   | Layout 2 | `6b79c0922dd4`  |
| 3045   | Layout 2 | `6b79c0922dd4`  |
| 3037   | Layout 2 | `6b79c0922dd4`  |
| 3030   | Layout 2 | `6b79c0922dd4`  |
| 3021   | Layout 2 | `6b79c0922dd4`  |
| 3012   | Layout 2 | `6b79c0922dd4`  |
| 3002   | Layout 2 | `6b79c0922dd4`  |
| 2995   | Layout 2 | `6b79c0922dd4`  |
| 2987   | Layout 2 | `6b79c0922dd4`  |
| 2978   | Layout 2 | `6b79c0922dd4`  |
| 2970   | Layout 2 | `6b79c0922dd4`  |
| 2959   | Layout 2 | `6b79c0922dd4`  |
| 2951   | Layout 2 | `6b79c0922dd4`  |
| 2942   | Layout 2 | `6b79c0922dd4`  |
| 2935   | Layout 2 | `6b79c0922dd4`  |
| 2932   | Layout 2 | `6b79c0922dd4`  |
| 2923   | Layout 2 | `6b79c0922dd4`  |
| 2919   | Layout 2 | `6b79c0922dd4`  |
| 2907   | Layout 2 | `6b79c0922dd4`  |
| 2900   | Layout 2 | `6b79c0922dd4`  |
| 2891   | Layout 2 | `6b79c0922dd4`  |
| 2882   | Layout 2 | `6b79c0922dd4`  |
| 2872   | Layout 2 | `6b79c0922dd4`  |
| 2863   | Layout 2 | `6b79c0922dd4`  |
| 2855   | Layout 2 | `6b79c0922dd4`  |
| 2849   | Layout 2 | `6b79c0922dd4`  |
| 2844   | Layout 2 | `6b79c0922dd4`  |
| 2834   | Layout 2 | `6b79c0922dd4`  |
| 2825   | Layout 2 | `6b79c0922dd4`  |
| 2819   | Layout 2 | `6b79c0922dd4`  |
| 2811   | Layout 2 | `6b79c0922dd4`  |
| 2803   | Layout 2 | `6b79c0922dd4`  |
| 2794   | Layout 2 | `6b79c0922dd4`  |
| 2783   | Layout 2 | `6b79c0922dd4`  |
| 2774   | Layout 2 | `6b79c0922dd4`  |
| 2765   | Layout 2 | `6b79c0922dd4`  |
| 2756   | Layout 2 | `6b79c0922dd4`  |
| 2750   | Layout 2 | `6b79c0922dd4`  |
| 2743   | Layout 2 | `6b79c0922dd4`  |
| 2736   | Layout 2 | `6b79c0922dd4`  |
| 2726   | Layout 2 | `6b79c0922dd4`  |
| 2717   | Layout 2 | `6b79c0922dd4`  |
| 2709   | Layout 2 | `6b79c0922dd4`  |
| 2703   | Layout 2 | `6b79c0922dd4`  |
| 2695   | Layout 2 | `6b79c0922dd4`  |
| 2684   | Layout 2 | `6b79c0922dd4`  |
| 2672   | Layout 2 | `6b79c0922dd4`  |
| 2665   | Layout 2 | `6b79c0922dd4`  |
| 2657   | Layout 2 | `6b79c0922dd4`  |
| 2649   | Layout 2 | `6b79c0922dd4`  |
| 2644   | Layout 2 | `6b79c0922dd4`  |
| 2637   | Layout 2 | `6b79c0922dd4`  |
| 2629   | Layout 2 | `6b79c0922dd4`  |
| 2619   | Layout 2 | `6b79c0922dd4`  |
| 2612   | Layout 2 | `6b79c0922dd4`  |
| 2606   | Layout 2 | `6b79c0922dd4`  |
| 2602   | Layout 2 | `6b79c0922dd4`  |
| 2601   | Layout 2 | `6b79c0922dd4`  |
| 2592   | Layout 2 | `6b79c0922dd4`  |
| 2583   | Layout 2 | `6b79c0922dd4`  |
| 2575   | Layout 2 | `6b79c0922dd4`  |
| 2567   | Layout 2 | `6b79c0922dd4`  |
| 2560   | Layout 2 | `6b79c0922dd4`  |
| 2553   | Layout 2 | `6b79c0922dd4`  |
| 2545   | Layout 2 | `6b79c0922dd4`  |
| 2538   | Layout 2 | `6b79c0922dd4`  |
| 2529   | Layout 2 | `6b79c0922dd4`  |
| 2519   | Layout 2 | `6b79c0922dd4`  |
| 2513   | Layout 2 | `6b79c0922dd4`  |
| 2510   | Layout 2 | `6b79c0922dd4`  |
| 2507   | Layout 2 | `6b79c0922dd4`  |
| 2503   | Layout 2 | `6b79c0922dd4`  |
| 2498   | Layout 2 | `6b79c0922dd4`  |
| 2492   | Layout 2 | `6b79c0922dd4`  |
| 2487   | Layout 2 | `6b79c0922dd4`  |
| 2480   | Layout 2 | `6b79c0922dd4`  |
| 2474   | Layout 2 | `6b79c0922dd4`  |
| 2468   | Layout 2 | `6b79c0922dd4`  |
| 2460   | Layout 2 | `6b79c0922dd4`  |
| 2453   | Layout 2 | `6b79c0922dd4`  |
| 2444   | Layout 2 | `6b79c0922dd4`  |
| 2438   | Layout 2 | `6b79c0922dd4`  |
| 2434   | Layout 2 | `6b79c0922dd4`  |
| 2429   | Layout 2 | `6b79c0922dd4`  |
| 2421   | Layout 2 | `6b79c0922dd4`  |
| 2414   | Layout 2 | `6b79c0922dd4`  |
| 2407   | Layout 2 | `6b79c0922dd4`  |
| 2401   | Layout 2 | `6b79c0922dd4`  |
| 2397   | Layout 2 | `6b79c0922dd4`  |
| 2393   | Layout 2 | `6b79c0922dd4`  |
| 2384   | Layout 2 | `6b79c0922dd4`  |
| 2378   | Layout 2 | `6b79c0922dd4`  |
| 2372   | Layout 2 | `6b79c0922dd4`  |
| 2358   | Layout 2 | `6b79c0922dd4`  |
| 2352   | Layout 2 | `6b79c0922dd4`  |
| 2347   | Layout 2 | `6b79c0922dd4`  |
| 2343   | Layout 2 | `6b79c0922dd4`  |
| 2335   | Layout 2 | `6b79c0922dd4`  |
| 2327   | Layout 2 | `6b79c0922dd4`  |
| 2324   | Layout 2 | `6b79c0922dd4`  |
| 2319   | Layout 2 | `6b79c0922dd4`  |
| 2313   | Layout 2 | `6b79c0922dd4`  |
| 2308   | Layout 2 | `6b79c0922dd4`  |
| 2302   | Layout 2 | `6b79c0922dd4`  |
| 2295   | Layout 2 | `6b79c0922dd4`  |
| 2290   | Layout 2 | `6b79c0922dd4`  |
| 2284   | Layout 2 | `6b79c0922dd4`  |
| 2276   | Layout 2 | `6b79c0922dd4`  |
| 2269   | Layout 2 | `6b79c0922dd4`  |
| 2259   | Layout 2 | `6b79c0922dd4`  |
| 2250   | Layout 2 | `6b79c0922dd4`  |
| 2243   | Layout 2 | `6b79c0922dd4`  |
| 2235   | Layout 2 | `6b79c0922dd4`  |
| 2229   | Layout 2 | `6b79c0922dd4`  |
| 2224   | Layout 2 | `6b79c0922dd4`  |
| 2218   | Layout 2 | `6b79c0922dd4`  |
| 2215   | Layout 2 | `6b79c0922dd4`  |
| 2207   | Layout 2 | `6b79c0922dd4`  |
| 2203   | Layout 2 | `6b79c0922dd4`  |
| 2196   | Layout 2 | `6b79c0922dd4`  |
| 2192   | Layout 2 | `6b79c0922dd4`  |
| 2189   | Layout 2 | `6b79c0922dd4`  |
| 2183   | Layout 2 | `6b79c0922dd4`  |
| 2179   | Layout 2 | `6b79c0922dd4`  |
| 2171   | Layout 2 | `6b79c0922dd4`  |
| 2163   | Layout 2 | `6b79c0922dd4`  |
| 2156   | Layout 2 | `6b79c0922dd4`  |
| 2151   | Layout 2 | `6b79c0922dd4`  |
| 2147   | Layout 2 | `6b79c0922dd4`  |
| 2142   | Layout 2 | `6b79c0922dd4`  |
| 2138   | Layout 2 | `6b79c0922dd4`  |
| 2134   | Layout 2 | `6b79c0922dd4`  |
| 2130   | Layout 2 | `6b79c0922dd4`  |
| 2122   | Layout 2 | `6b79c0922dd4`  |
| 2107   | Layout 2 | `6b79c0922dd4`  |
| 2098   | Layout 2 | `6b79c0922dd4`  |
| 2089   | Layout 2 | `6b79c0922dd4`  |
| 2081   | Layout 2 | `6b79c0922dd4`  |
| 2073   | Layout 2 | `6b79c0922dd4`  |
| 2067   | Layout 2 | `6b79c0922dd4`  |
| 2063   | Layout 2 | `6b79c0922dd4`  |
| 2059   | Layout 2 | `6b79c0922dd4`  |
| 2052   | Layout 2 | `6b79c0922dd4`  |
| 2044   | Layout 2 | `6b79c0922dd4`  |
| 2039   | Layout 2 | `6b79c0922dd4`  |
| 2032   | Layout 2 | `6b79c0922dd4`  |
| 2025   | Layout 2 | `6b79c0922dd4`  |
| 2011   | Layout 2 | `6b79c0922dd4`  |
| 2005   | Layout 2 | `6b79c0922dd4`  |
| 2000   | Layout 2 | `6b79c0922dd4`  |
| 1996   | Layout 2 | `6b79c0922dd4`  |
| 1991   | Layout 2 | `6b79c0922dd4`  |
| 1985   | Layout 2 | `6b79c0922dd4`  |
| 1980   | Layout 2 | `6b79c0922dd4`  |
| 1969   | Layout 2 | `6b79c0922dd4`  |
| 1964   | Layout 2 | `6b79c0922dd4`  |
| 1958   | Layout 2 | `6b79c0922dd4`  |
| 1950   | Layout 2 | `6b79c0922dd4`  |
| 1945   | Layout 2 | `6b79c0922dd4`  |
| 1937   | Layout 2 | `6b79c0922dd4`  |
| 1933   | Layout 2 | `6b79c0922dd4`  |
| 1927   | Layout 2 | `6b79c0922dd4`  |
| 1921   | Layout 2 | `6b79c0922dd4`  |
| 1914   | Layout 2 | `6b79c0922dd4`  |
| 1908   | Layout 2 | `6b79c0922dd4`  |
| 1897   | Layout 2 | `6b79c0922dd4`  |
| 1892   | Layout 2 | `6b79c0922dd4`  |
| 1886   | Layout 2 | `6b79c0922dd4`  |
| 1881   | Layout 2 | `6b79c0922dd4`  |
| 1871   | Layout 2 | `6b79c0922dd4`  |
| 1866   | Layout 2 | `6b79c0922dd4`  |
| 1862   | Layout 2 | `6b79c0922dd4`  |
| 1854   | Layout 2 | `6b79c0922dd4`  |
| 1846   | Layout 2 | `6b79c0922dd4`  |
| 1838   | Layout 2 | `6b79c0922dd4`  |
| 1832   | Layout 2 | `6b79c0922dd4`  |
| 1826   | Layout 2 | `6b79c0922dd4`  |
| 1822   | Layout 2 | `6b79c0922dd4`  |
| 1818   | Layout 2 | `6b79c0922dd4`  |
| 1804   | Layout 2 | `6b79c0922dd4`  |
| 1794   | Layout 2 | `6b79c0922dd4`  |
| 1790   | Layout 2 | `6b79c0922dd4`  |
| 1784   | Layout 2 | `6b79c0922dd4`  |
| 1774   | Layout 2 | `6b79c0922dd4`  |
| 1771   | Layout 2 | `6b79c0922dd4`  |
| 1762   | Layout 2 | `6b79c0922dd4`  |
| 1759   | Layout 2 | `6b79c0922dd4`  |
| 1754   | Layout 2 | `6b79c0922dd4`  |
| 1749   | Layout 2 | `6b79c0922dd4`  |
| 1743   | Layout 2 | `6b79c0922dd4`  |
| 1737   | Layout 2 | `6b79c0922dd4`  |
| 1731   | Layout 2 | `6b79c0922dd4`  |
| 1725   | Layout 2 | `6b79c0922dd4`  |
| 1717   | Layout 2 | `6b79c0922dd4`  |
| 1710   | Layout 2 | `6b79c0922dd4`  |
| 1704   | Layout 2 | `6b79c0922dd4`  |
| 1698   | Layout 2 | `6b79c0922dd4`  |
| 1690   | Layout 2 | `6b79c0922dd4`  |
| 1685   | Layout 2 | `6b79c0922dd4`  |
| 1680   | Layout 2 | `6b79c0922dd4`  |
| 1674   | Layout 2 | `6b79c0922dd4`  |
| 1668   | Layout 2 | `6b79c0922dd4`  |
| 1659   | Layout 2 | `6b79c0922dd4`  |
| 1649   | Layout 2 | `6b79c0922dd4`  |
| 1642   | Layout 2 | `6b79c0922dd4`  |
| 1636   | Layout 2 | `6b79c0922dd4`  |
| 1628   | Layout 2 | `6b79c0922dd4`  |
| 1622   | Layout 2 | `6b79c0922dd4`  |
| 1614   | Layout 2 | `6b79c0922dd4`  |
| 1608   | Layout 2 | `6b79c0922dd4`  |
| 1602   | Layout 2 | `6b79c0922dd4`  |
| 1598   | Layout 2 | `6b79c0922dd4`  |
| 1594   | Layout 2 | `6b79c0922dd4`  |
| 1590   | Layout 2 | `6b79c0922dd4`  |
| 1587   | Layout 2 | `6b79c0922dd4`  |
| 1584   | Layout 2 | `6b79c0922dd4`  |
| 1579   | Layout 2 | `6b79c0922dd4`  |
| 1572   | Layout 2 | `6b79c0922dd4`  |
| 1565   | Layout 2 | `6b79c0922dd4`  |
| 1559   | Layout 2 | `6b79c0922dd4`  |
| 1554   | Layout 2 | `6b79c0922dd4`  |
| 1547   | Layout 2 | `6b79c0922dd4`  |
| 1537   | Layout 2 | `6b79c0922dd4`  |
| 1529   | Layout 2 | `6b79c0922dd4`  |
| 1524   | Layout 2 | `6b79c0922dd4`  |
| 1519   | Layout 2 | `6b79c0922dd4`  |
| 1509   | Layout 2 | `6b79c0922dd4`  |
| 1506   | Layout 2 | `6b79c0922dd4`  |
| 1504   | Layout 2 | `6b79c0922dd4`  |
| 1500   | Layout 2 | `6b79c0922dd4`  |
| 1493   | Layout 2 | `6b79c0922dd4`  |
| 1489   | Layout 2 | `6b79c0922dd4`  |
| 1485   | Layout 2 | `6b79c0922dd4`  |
| 1481   | Layout 2 | `6b79c0922dd4`  |
| 1474   | Layout 2 | `6b79c0922dd4`  |
| 1466   | Layout 2 | `6b79c0922dd4`  |
| 1462   | Layout 2 | `6b79c0922dd4`  |
| 1459   | Layout 2 | `6b79c0922dd4`  |
| 1453   | Layout 2 | `6b79c0922dd4`  |
| 1450   | Layout 2 | `6b79c0922dd4`  |
| 1445   | Layout 2 | `6b79c0922dd4`  |
| 1439   | Layout 2 | `6b79c0922dd4`  |
| 1433   | Layout 2 | `6b79c0922dd4`  |
| 1430   | Layout 2 | `6b79c0922dd4`  |
| 1426   | Layout 2 | `6b79c0922dd4`  |
| 1421   | Layout 2 | `6b79c0922dd4`  |
| 1417   | Layout 2 | `6b79c0922dd4`  |
| 1416   | Layout 2 | `6b79c0922dd4`  |
| 1409   | Layout 2 | `6b79c0922dd4`  |
| 1405   | Layout 2 | `6b79c0922dd4`  |
| 1401   | Layout 2 | `6b79c0922dd4`  |
| 1396   | Layout 2 | `6b79c0922dd4`  |
| 1391   | Layout 2 | `6b79c0922dd4`  |
| 1390   | Layout 2 | `6b79c0922dd4`  |
| 1386   | Layout 2 | `6b79c0922dd4`  |
| 1381   | Layout 2 | `6b79c0922dd4`  |
| 1379   | Layout 2 | `6b79c0922dd4`  |
| 1372   | Layout 2 | `6b79c0922dd4`  |
| 1366   | Layout 2 | `6b79c0922dd4`  |
| 1364   | Layout 2 | `6b79c0922dd4`  |
| 1363   | Layout 2 | `6b79c0922dd4`  |
| 1360   | Layout 2 | `6b79c0922dd4`  |
| 1358   | Layout 2 | `6b79c0922dd4`  |
| 1355   | Layout 1 | `6b79c0922dd4`  |
| 1351   | Layout 1 | `6b79c0922dd4`  |
| 1348   | Layout 1 | `6b79c0922dd4`  |
| 1346   | Layout 1 | `6b79c0922dd4`  |
| 1341   | Layout 1 | `6b79c0922dd4`  |
| 1340   | Layout 1 | `6b79c0922dd4`  |
| 1338   | Layout 1 | `6b79c0922dd4`  |
| 1335   | Layout 1 | `6b79c0922dd4`  |
| 1333   | Layout 1 | `6b79c0922dd4`  |
| 1329   | Layout 1 | `6b79c0922dd4`  |
| 1327   | Layout 1 | `6b79c0922dd4`  |
| 1324   | Layout 1 | `6b79c0922dd4`  |
| 1321   | Layout 1 | `6b79c0922dd4`  |
| 1319   | Layout 1 | `6b79c0922dd4`  |
| 1318   | Layout 1 | `6b79c0922dd4`  |
| 1316   | Layout 1 | `6b79c0922dd4`  |
| 1313   | Layout 1 | `6b79c0922dd4`  |
| 1311   | Layout 1 | `6b79c0922dd4`  |
| 1309   | Layout 1 | `6b79c0922dd4`  |
| 1304   | No file  | `6b79c0922dd4`  |
| 1292   | No file  | `6b79c0922dd4`  |
| 1286   | No file  | `6b79c0922dd4`  |
| 1280   | No file  | `6b79c0922dd4`  |
| 1276   | No file  | `6b79c0922dd4`  |
| 1267   | No file  | `6b79c0922dd4`  |
| 1261   | No file  | `6b79c0922dd4`  |
| 1256   | No file  | `6b79c0922dd4`  |
| 1250   | No file  | `6b79c0922dd4`  |
| 1246   | No file  | `6b79c0922dd4`  |
| 1239   | No file  | `6b79c0922dd4`  |
| 1230   | No file  | `6b79c0922dd4`  |
| 1226   | No file  | `6b79c0922dd4`  |
| 1220   | No file  | `6b79c0922dd4`  |
| 1217   | No file  | `6b79c0922dd4`  |
| 1211   | No file  | `6b79c0922dd4`  |
| 1210   | No file  | `6b79c0922dd4`  |
| 1208   | No file  | `6b79c0922dd4`  |
| 1203   | No file  | `6b79c0922dd4`  |
| 1197   | No file  | `6b79c0922dd4`  |
| 1194   | No file  | `6b79c0922dd4`  |
| 1192   | No file  | `6b79c0922dd4`  |
| 1187   | No file  | `6b79c0922dd4`  |
| 1183   | No file  | `6b79c0922dd4`  |
| 1177   | No file  | `6b79c0922dd4`  |
| 1173   | No file  | `6b79c0922dd4`  |
| 1167   | No file  | `6b79c0922dd4`  |
| 1164   | No file  | `6b79c0922dd4`  |
| 1156   | No file  | `6b79c0922dd4`  |
| 1149   | No file  | `6b79c0922dd4`  |
| 1144   | No file  | `6b79c0922dd4`  |
| 1137   | No file  | `6b79c0922dd4`  |
| 1132   | No file  | `6b79c0922dd4`  |
| 1127   | No file  | `6b79c0922dd4`  |
| 1122   | No file  | `6b79c0922dd4`  |
| 1118   | No file  | `6b79c0922dd4`  |
| 1114   | No file  | `6b79c0922dd4`  |
| 1109   | No file  | `6b79c0922dd4`  |
| 1102   | No file  | `6b79c0922dd4`  |
| 1096   | No file  | `6b79c0922dd4`  |
| 1088   | No file  | `6b79c0922dd4`  |
| 1081   | No file  | `6b79c0922dd4`  |
| 1076   | No file  | `6b79c0922dd4`  |
| 1069   | No file  | `6b79c0922dd4`  |
| 1064   | No file  | `6b79c0922dd4`  |
| 1058   | No file  | `6b79c0922dd4`  |
| 1051   | No file  | `6b79c0922dd4`  |
| 1044   | No file  | `6b79c0922dd4`  |
| 1036   | No file  | `6b79c0922dd4`  |
| 1026   | No file  | `6b79c0922dd4`  |
| 1016   | No file  | `6b79c0922dd4`  |
| 1009   | No file  | `6b79c0922dd4`  |
| 1005   | No file  | `6b79c0922dd4`  |
| 1000   | No file  | `6b79c0922dd4`  |
| 998    | No file  | `6b79c0922dd4`  |
| 990    | No file  | `6b79c0922dd4`  |
| 979    | No file  | `6b79c0922dd4`  |
| 972    | No file  | `6b79c0922dd4`  |
| 963    | No file  | `6b79c0922dd4`  |
| 955    | No file  | `6b79c0922dd4`  |
| 946    | No file  | `6b79c0922dd4`  |
| 938    | No file  | `6b79c0922dd4`  |
| 927    | No file  | `6b79c0922dd4`  |
| 911    | No file  | `6b79c0922dd4`  |
| 904    | No file  | `6b79c0922dd4`  |
| 899    | No file  | `6b79c0922dd4`  |
| 894    | No file  | `6b79c0922dd4`  |
| 885    | No file  | `6b79c0922dd4`  |
| 879    | No file  | `6b79c0922dd4`  |
| 872    | No file  | `6b79c0922dd4`  |
| 864    | No file  | `6b79c0922dd4`  |
| 855    | No file  | `6b79c0922dd4`  |
| 853    | No file  | `6b79c0922dd4`  |
| 845    | No file  | `6b79c0922dd4`  |
| 837    | No file  | `6b79c0922dd4`  |
| 829    | No file  | `6b79c0922dd4`  |
| 822    | No file  | `6b79c0922dd4`  |
| 814    | No file  | `6b79c0922dd4`  |
| 805    | No file  | `6b79c0922dd4`  |
| 794    | No file  | `6b79c0922dd4`  |
| 787    | No file  | `6b79c0922dd4`  |
| 780    | No file  | `6b79c0922dd4`  |
| 771    | No file  | `6b79c0922dd4`  |
| 760    | No file  | `6b79c0922dd4`  |
| 748    | No file  | `6b79c0922dd4`  |
| 741    | No file  | `6b79c0922dd4`  |
| 736    | No file  | `6b79c0922dd4`  |
| 731    | No file  | `6b79c0922dd4`  |
| 723    | No file  | `6b79c0922dd4`  |
| 711    | No file  | `6b79c0922dd4`  |
| 707    | No file  | `6b79c0922dd4`  |
| 697    | No file  | `6b79c0922dd4`  |
| 689    | No file  | `6b79c0922dd4`  |
| 683    | No file  | `6b79c0922dd4`  |
| 678    | No file  | `6b79c0922dd4`  |
| 670    | No file  | `6b79c0922dd4`  |
| 661    | No file  | `6b79c0922dd4`  |
| 656    | No file  | `6b79c0922dd4`  |
| 652    | No file  | `6b79c0922dd4`  |
| 643    | No file  | `6b79c0922dd4`  |
| 637    | No file  | `6b79c0922dd4`  |
| 630    | No file  | `6b79c0922dd4`  |
| 627    | No file  | `6b79c0922dd4`  |
| 621    | No file  | `6b79c0922dd4`  |
| 617    | No file  | `6b79c0922dd4`  |
| 615    | No file  | `6b79c0922dd4`  |
| 606    | No file  | `6b79c0922dd4`  |
| 599    | No file  | `6b79c0922dd4`  |
| 592    | No file  | `6b79c0922dd4`  |
| 586    | No file  | `6b79c0922dd4`  |
| 577    | No file  | `6b79c0922dd4`  |
| 569    | No file  | `6b79c0922dd4`  |
| 561    | No file  | `6b79c0922dd4`  |
| 554    | No file  | `6b79c0922dd4`  |
| 542    | No file  | `6b79c0922dd4`  |
| 532    | No file  | `6b79c0922dd4`  |
| 531    | No file  | `6b79c0922dd4`  |
| 526    | No file  | `6b79c0922dd4`  |
| 521    | No file  | `6b79c0922dd4`  |
| 517    | No file  | `6b79c0922dd4`  |
| 510    | No file  | `6b79c0922dd4`  |
| 508    | No file  | `6b79c0922dd4`  |
| 504    | No file  | `6b79c0922dd4`  |
| 497    | No file  | `6b79c0922dd4`  |
| 491    | No file  | `6b79c0922dd4`  |
| 485    | No file  | `6b79c0922dd4`  |
| 478    | No file  | `6b79c0922dd4`  |
| 472    | No file  | `6b79c0922dd4`  |
| 466    | No file  | `6b79c0922dd4`  |
| 457    | No file  | `6b79c0922dd4`  |
| 452    | No file  | `6b79c0922dd4`  |
| 449    | No file  | `6b79c0922dd4`  |
| 435    | No file  | `6b79c0922dd4`  |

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
`unknown_after_urls` follows the last URL.

### File Layout

| Offset                     | Type                     | Field              | Notes                                                                  |
| -------------------------- | ------------------------ | ------------------ | ---------------------------------------------------------------------- |
| `+0x00`                    | char[4]                  | magic              | ASCII `PABR`                                                           |
| `+0x04`                    | Url                      | first_url          | The URL at position `0`; see Url                                       |
| `first_url+0x00`           | Url[while url_ref != 0]  | urls               | The URLs at positions `1` and up, up to `unknown_after_urls`           |
| `urls+0x00`                | u32                      | unknown_after_urls | `0` on every client checked; the URL list has no count and ends here   |
| `urls+0x04`                | String Table             | string_table       | See String Table                                                       |
| `string_table+0x00`        | u32                      | table_start        | Offset of the string table, 4 bytes after the last URL                 |
| `string_table+0x04`        | u32                      | zero               | Always `0`                                                             |

The file stores no URL count. The string table lists its strings in
first-use order, so the first URL always reads string `0` and a later URL
reads `0` only if it repeats the first one, which no client checked does.
A reader takes `first_url`, then URLs up to the `url_ref` of `0` that
`unknown_after_urls` holds, which ends 4 bytes before `table_start`.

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

There is no `unknown_after_urls`. An unused position reads the empty
string, which is not string `0` here.

## Insert Types

Every insert point of client 3482 sits right after the text below. The
last column is the placeholder [`sha_weburl.bss`](sha_weburl_bss.md)
writes at the matching place of its Shadow Arena URLs: `{branch}` after
`https://` on every URL and `{region}` after it on the `game-*` hosts
only, as type `5` follows type `4` only on the `game-*` hosts here.

| `insert_type` | Text before the insert                               | URLs (client 3482) | Same place in `sha_weburl.bss` |
| ------------- | ---------------------------------------------------- | ------------------ | ------------------------------ |
| `0`           | `?userId=`, `?accountNo=`                            | 3                  | none                           |
| `2`           | `&sessionTicket=`                                    | 2                  | none                           |
| `3`           | `&lang=`                                             | 2                  | `{lang}` after `language=`     |
| `4`           | `https://`, on every URL                             | 16                 | `{branch}`                     |
| `5`           | `https://` after type `4`, on the `game-*` hosts     | 4                  | `{region}`                     |
| `6`           | `www.naeu.playblackdesert.com/`, before a page path  | 4                  | none                           |
| `7`           | `&userNo=`                                           | 1                  | none                           |

## URLs

Client 3482, the URL text with each insert point as `<insert_type>`:

| Position | URL                                                                                                   |
| -------- | ----------------------------------------------------------------------------------------------------- |
| `0`  | `https://<4>payment.naeu.playblackdesert.com/Pay/AcoinCharge?userId=<0>`                              |
| `1`  | `https://<4>payment.naeu.playblackdesert.com/Pay/Steam?accountNo=<0>&sessionTicket=<2>&lang=<3>`      |
| `2`  | `https://<4>www.naeu.playblackdesert.com/<6>/InGame/AdventurerNotes`                                  |
| `3`  | `https://<4><5>game-portal.naeu.playblackdesert.com/Coupon`                                           |
| `4`  | `https://<4><5>game.naeu.playblackdesert.com`                                                         |
| `5`  | `https://<4><5>game-api.naeu.playblackdesert.com`                                                     |
| `6`  | `https://<4><5>game-portal.naeu.playblackdesert.com`                                                  |
| `7`  | `https://<4>payment.naeu.playblackdesert.com`                                                         |
| `8`  | `https://<4>www.naeu.playblackdesert.com`                                                             |
| `9`  | `https://<4>www.naeu.playblackdesert.com/<6>/News/Notice/Search/`                                     |
| `10` | `https://<4>blackdesert.pearlabyss.com`                                                               |
| `11` | `https://<4>payment.naeu.playblackdesert.com/Pay/Steam/WebStorage?accountNo=<0>&userNo=<7>&sessionTicket=<2>&lang=<3>` |
| `12` | `https://<4>bdo-portal.naeu.playblackdesert.com`                                                      |
| `13` | `https://<4>www.naeu.playblackdesert.com/InGame/Banner/Index?bannerType=0&bannerPosition=`            |
| `14` | the same as position `9`                                                                                |
| `15` | empty                                                                                                 |
| `16` | `https://<4>www.naeu.playblackdesert.com/<6>/News/Detail?groupContentNo=`                             |

## Field Names

No sheet of a private server's `DataSheets.bexcel` on client 1784 has
the web URLs, and no enum of the 2016 PDB has `WebUrl` in its name. The
names follow the bytes: `url_ref` indexes the string table, and every
`insert_offset` of clients 1309, 1784, 2107, 2765 and 3482 lands at a
place where a URL takes a value (after
`https://`, after a `=` with nothing behind it, or after the host's
`/` before a page path), at most the length of its URL.

The client Lua of client 3482 reads the URLs through
`ToClient_getWebUrl(__eWebUrl_IngameWeb)` (the Arsha server application
page, `panel_arsha_applyweb_all_1.lua`),
`ToClient_getWebUrl(__eWebUrl_Notice) .. "hboost"`
(`panel_widget_menu_remake_2.lua`) and
`ToClient_getWebUrl(__eWebUrl_InGameCashWebDescUrl) .. tostring(keyword)`
(`panel_window_expiriencewiki_all_2.lua`). The `__eWebUrl_*` values are
set by the client code, so which position each one reads is open.

## Notes

- Layout 1 has no `unknown_after_urls`: its URLs run up to the string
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

### Which Value Each Insert Type Is

The insert types are named by where they sit only. Type `0` follows
`userId=` and `accountNo=`, `2` `sessionTicket=`, `3` `lang=`, `7`
`userNo=`, and `4` and `5` match the `{branch}` and `{region}`
placeholders of `sha_weburl.bss`; type `6` sits where older clients
spell the language into the path (`en-US`). No client file names the
types, and no URL of clients 1309, 1784, 2107, 2765 or 3482 has type
`1`.

### Which Position Each `__eWebUrl` Type Reads

The Lua appends `hboost` to `__eWebUrl_Notice`, which fits the
`/News/Notice/Search/` URLs at positions `9` and `14`, and a keyword to
`__eWebUrl_InGameCashWebDescUrl`. The enum values are not in the client
Lua, so the position of each type is open.

### The Value After the URLs

`unknown_after_urls` is `0` on every client checked. Whether it is the
count of a second, empty list or an end mark the reader checks is open.
Layout 3 (client 3537) no longer has it.
