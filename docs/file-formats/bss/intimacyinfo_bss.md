# `intimacyinfo.bss` Format

## Purpose

The amity list of the NPC dialog window: per NPC character the entries it
unlocks at an amity value, each a quest, a shop, a knowledge or a talk. The
dialog Lua (`panel_dialog_intimacy_all_1.luac`) reads them through
`getIntimacyInformationCount(characterKey)` and
`getIntimacyInformation(characterKey, index)` and the getters
`getIntimacy()`, `getTypeIndex()`, `getOperatorType()`, `getQuestNo()`,
`getMentalCardKeyRaw()` and `getDialogIndex()`, and shows each entry as
`<type name> : <description> (<operator> <amity>)`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File               | Bytes  | Records           | Row bytes                 |
| ------ | -------------- | ------------------ | ------ | ----------------- | ------------------------- |
| 4      | 3561 and later | `intimacyinfo.bss` | 24,264 | 353 Row, 765 Info | 28                        |
| 3      | 845 to 3537    | `intimacyinfo.bss` | 22,028 | 765 Info, 353 Row | 26                        |
| 2      | 517 to 794     | `intimacyinfo.bss` | 34,588 | 253 Info, 156 Row | 91 to 469, 133 on average |
| 1      | 435 to 510     | `intimacyinfo.bss` | 81,889 | 582 Info, 308 Row | 88 to 687, 138 on average |

| Layout | File               | Known             | Unknown    |
| ------ | ------------------ | ----------------- | ---------- |
| 4      | `intimacyinfo.bss` | 24,264 B (100.0%) | 0 B (0.0%) |
| 3      | `intimacyinfo.bss` | 22,028 B (100.0%) | 0 B (0.0%) |
| 2      | `intimacyinfo.bss` | 34,588 B (100.0%) | 0 B (0.0%) |
| 1      | `intimacyinfo.bss` | 81,889 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `65388a81dbe5`  |
| 3561   | Layout 4 | `65388a81dbe5`  |
| 3537   | Layout 3 | `65388a81dbe5`  |
| 3483   | Layout 3 | `65388a81dbe5`  |
| 3482   | Layout 3 | `65388a81dbe5`  |
| 3474   | Layout 3 | `65388a81dbe5`  |
| 3473   | Layout 3 | `65388a81dbe5`  |
| 3464   | Layout 3 | `65388a81dbe5`  |
| 3458   | Layout 3 | `65388a81dbe5`  |
| 3454   | Layout 3 | `65388a81dbe5`  |
| 3444   | Layout 3 | `65388a81dbe5`  |
| 3435   | Layout 3 | `65388a81dbe5`  |
| 3426   | Layout 3 | `65388a81dbe5`  |
| 3418   | Layout 3 | `65388a81dbe5`  |
| 3412   | Layout 3 | `65388a81dbe5`  |
| 3402   | Layout 3 | `65388a81dbe5`  |
| 3396   | Layout 3 | `65388a81dbe5`  |
| 3387   | Layout 3 | `65388a81dbe5`  |
| 3381   | Layout 3 | `65388a81dbe5`  |
| 3373   | Layout 3 | `65388a81dbe5`  |
| 3364   | Layout 3 | `65388a81dbe5`  |
| 3356   | Layout 3 | `65388a81dbe5`  |
| 3349   | Layout 3 | `65388a81dbe5`  |
| 3342   | Layout 3 | `65388a81dbe5`  |
| 3335   | Layout 3 | `65388a81dbe5`  |
| 3326   | Layout 3 | `65388a81dbe5`  |
| 3321   | Layout 3 | `65388a81dbe5`  |
| 3314   | Layout 3 | `65388a81dbe5`  |
| 3303   | Layout 3 | `65388a81dbe5`  |
| 3302   | Layout 3 | `65388a81dbe5`  |
| 3293   | Layout 3 | `65388a81dbe5`  |
| 3283   | Layout 3 | `65388a81dbe5`  |
| 3275   | Layout 3 | `65388a81dbe5`  |
| 3267   | Layout 3 | `65388a81dbe5`  |
| 3258   | Layout 3 | `65388a81dbe5`  |
| 3251   | Layout 3 | `65388a81dbe5`  |
| 3242   | Layout 3 | `65388a81dbe5`  |
| 3235   | Layout 3 | `65388a81dbe5`  |
| 3229   | Layout 3 | `65388a81dbe5`  |
| 3212   | Layout 3 | `65388a81dbe5`  |
| 3203   | Layout 3 | `65388a81dbe5`  |
| 3193   | Layout 3 | `65388a81dbe5`  |
| 3186   | Layout 3 | `65388a81dbe5`  |
| 3177   | Layout 3 | `65388a81dbe5`  |
| 3169   | Layout 3 | `65388a81dbe5`  |
| 3158   | Layout 3 | `65388a81dbe5`  |
| 3151   | Layout 3 | `65388a81dbe5`  |
| 3144   | Layout 3 | `65388a81dbe5`  |
| 3133   | Layout 3 | `65388a81dbe5`  |
| 3125   | Layout 3 | `65388a81dbe5`  |
| 3118   | Layout 3 | `65388a81dbe5`  |
| 3111   | Layout 3 | `65388a81dbe5`  |
| 3103   | Layout 3 | `65388a81dbe5`  |
| 3095   | Layout 3 | `65388a81dbe5`  |
| 3086   | Layout 3 | `65388a81dbe5`  |
| 3072   | Layout 3 | `65388a81dbe5`  |
| 3062   | Layout 3 | `65388a81dbe5`  |
| 3052   | Layout 3 | `65388a81dbe5`  |
| 3045   | Layout 3 | `65388a81dbe5`  |
| 3037   | Layout 3 | `65388a81dbe5`  |
| 3030   | Layout 3 | `65388a81dbe5`  |
| 3021   | Layout 3 | `65388a81dbe5`  |
| 3012   | Layout 3 | `65388a81dbe5`  |
| 3002   | Layout 3 | `65388a81dbe5`  |
| 2995   | Layout 3 | `65388a81dbe5`  |
| 2987   | Layout 3 | `65388a81dbe5`  |
| 2978   | Layout 3 | `65388a81dbe5`  |
| 2970   | Layout 3 | `65388a81dbe5`  |
| 2959   | Layout 3 | `65388a81dbe5`  |
| 2951   | Layout 3 | `65388a81dbe5`  |
| 2942   | Layout 3 | `65388a81dbe5`  |
| 2935   | Layout 3 | `65388a81dbe5`  |
| 2932   | Layout 3 | `65388a81dbe5`  |
| 2923   | Layout 3 | `65388a81dbe5`  |
| 2919   | Layout 3 | `65388a81dbe5`  |
| 2907   | Layout 3 | `65388a81dbe5`  |
| 2900   | Layout 3 | `65388a81dbe5`  |
| 2891   | Layout 3 | `65388a81dbe5`  |
| 2882   | Layout 3 | `65388a81dbe5`  |
| 2872   | Layout 3 | `65388a81dbe5`  |
| 2863   | Layout 3 | `65388a81dbe5`  |
| 2855   | Layout 3 | `65388a81dbe5`  |
| 2849   | Layout 3 | `65388a81dbe5`  |
| 2844   | Layout 3 | `65388a81dbe5`  |
| 2834   | Layout 3 | `65388a81dbe5`  |
| 2825   | Layout 3 | `65388a81dbe5`  |
| 2819   | Layout 3 | `65388a81dbe5`  |
| 2811   | Layout 3 | `65388a81dbe5`  |
| 2803   | Layout 3 | `65388a81dbe5`  |
| 2794   | Layout 3 | `65388a81dbe5`  |
| 2783   | Layout 3 | `65388a81dbe5`  |
| 2774   | Layout 3 | `65388a81dbe5`  |
| 2765   | Layout 3 | `65388a81dbe5`  |
| 2756   | Layout 3 | `65388a81dbe5`  |
| 2750   | Layout 3 | `65388a81dbe5`  |
| 2743   | Layout 3 | `65388a81dbe5`  |
| 2736   | Layout 3 | `65388a81dbe5`  |
| 2726   | Layout 3 | `65388a81dbe5`  |
| 2717   | Layout 3 | `65388a81dbe5`  |
| 2709   | Layout 3 | `65388a81dbe5`  |
| 2703   | Layout 3 | `65388a81dbe5`  |
| 2695   | Layout 3 | `65388a81dbe5`  |
| 2684   | Layout 3 | `65388a81dbe5`  |
| 2672   | Layout 3 | `65388a81dbe5`  |
| 2665   | Layout 3 | `65388a81dbe5`  |
| 2657   | Layout 3 | `65388a81dbe5`  |
| 2649   | Layout 3 | `65388a81dbe5`  |
| 2644   | Layout 3 | `65388a81dbe5`  |
| 2637   | Layout 3 | `65388a81dbe5`  |
| 2629   | Layout 3 | `65388a81dbe5`  |
| 2619   | Layout 3 | `65388a81dbe5`  |
| 2612   | Layout 3 | `65388a81dbe5`  |
| 2606   | Layout 3 | `65388a81dbe5`  |
| 2602   | Layout 3 | `65388a81dbe5`  |
| 2601   | Layout 3 | `65388a81dbe5`  |
| 2592   | Layout 3 | `65388a81dbe5`  |
| 2583   | Layout 3 | `65388a81dbe5`  |
| 2575   | Layout 3 | `65388a81dbe5`  |
| 2567   | Layout 3 | `65388a81dbe5`  |
| 2560   | Layout 3 | `65388a81dbe5`  |
| 2553   | Layout 3 | `65388a81dbe5`  |
| 2545   | Layout 3 | `65388a81dbe5`  |
| 2538   | Layout 3 | `65388a81dbe5`  |
| 2529   | Layout 3 | `65388a81dbe5`  |
| 2519   | Layout 3 | `65388a81dbe5`  |
| 2513   | Layout 3 | `65388a81dbe5`  |
| 2510   | Layout 3 | `65388a81dbe5`  |
| 2507   | Layout 3 | `65388a81dbe5`  |
| 2503   | Layout 3 | `65388a81dbe5`  |
| 2498   | Layout 3 | `65388a81dbe5`  |
| 2492   | Layout 3 | `65388a81dbe5`  |
| 2487   | Layout 3 | `65388a81dbe5`  |
| 2480   | Layout 3 | `65388a81dbe5`  |
| 2474   | Layout 3 | `65388a81dbe5`  |
| 2468   | Layout 3 | `65388a81dbe5`  |
| 2460   | Layout 3 | `65388a81dbe5`  |
| 2453   | Layout 3 | `65388a81dbe5`  |
| 2444   | Layout 3 | `65388a81dbe5`  |
| 2438   | Layout 3 | `65388a81dbe5`  |
| 2434   | Layout 3 | `65388a81dbe5`  |
| 2429   | Layout 3 | `65388a81dbe5`  |
| 2421   | Layout 3 | `65388a81dbe5`  |
| 2414   | Layout 3 | `65388a81dbe5`  |
| 2407   | Layout 3 | `65388a81dbe5`  |
| 2401   | Layout 3 | `65388a81dbe5`  |
| 2397   | Layout 3 | `65388a81dbe5`  |
| 2393   | Layout 3 | `65388a81dbe5`  |
| 2384   | Layout 3 | `65388a81dbe5`  |
| 2378   | Layout 3 | `65388a81dbe5`  |
| 2372   | Layout 3 | `65388a81dbe5`  |
| 2358   | Layout 3 | `65388a81dbe5`  |
| 2352   | Layout 3 | `65388a81dbe5`  |
| 2347   | Layout 3 | `65388a81dbe5`  |
| 2343   | Layout 3 | `65388a81dbe5`  |
| 2335   | Layout 3 | `65388a81dbe5`  |
| 2327   | Layout 3 | `65388a81dbe5`  |
| 2324   | Layout 3 | `65388a81dbe5`  |
| 2319   | Layout 3 | `65388a81dbe5`  |
| 2313   | Layout 3 | `65388a81dbe5`  |
| 2308   | Layout 3 | `65388a81dbe5`  |
| 2302   | Layout 3 | `65388a81dbe5`  |
| 2295   | Layout 3 | `65388a81dbe5`  |
| 2290   | Layout 3 | `65388a81dbe5`  |
| 2284   | Layout 3 | `65388a81dbe5`  |
| 2276   | Layout 3 | `65388a81dbe5`  |
| 2269   | Layout 3 | `65388a81dbe5`  |
| 2259   | Layout 3 | `65388a81dbe5`  |
| 2250   | Layout 3 | `65388a81dbe5`  |
| 2243   | Layout 3 | `65388a81dbe5`  |
| 2235   | Layout 3 | `65388a81dbe5`  |
| 2229   | Layout 3 | `65388a81dbe5`  |
| 2224   | Layout 3 | `65388a81dbe5`  |
| 2218   | Layout 3 | `65388a81dbe5`  |
| 2215   | Layout 3 | `65388a81dbe5`  |
| 2207   | Layout 3 | `65388a81dbe5`  |
| 2203   | Layout 3 | `65388a81dbe5`  |
| 2196   | Layout 3 | `65388a81dbe5`  |
| 2192   | Layout 3 | `65388a81dbe5`  |
| 2189   | Layout 3 | `65388a81dbe5`  |
| 2183   | Layout 3 | `65388a81dbe5`  |
| 2179   | Layout 3 | `65388a81dbe5`  |
| 2171   | Layout 3 | `65388a81dbe5`  |
| 2163   | Layout 3 | `65388a81dbe5`  |
| 2156   | Layout 3 | `65388a81dbe5`  |
| 2151   | Layout 3 | `65388a81dbe5`  |
| 2147   | Layout 3 | `65388a81dbe5`  |
| 2142   | Layout 3 | `65388a81dbe5`  |
| 2138   | Layout 3 | `65388a81dbe5`  |
| 2134   | Layout 3 | `65388a81dbe5`  |
| 2130   | Layout 3 | `65388a81dbe5`  |
| 2122   | Layout 3 | `65388a81dbe5`  |
| 2107   | Layout 3 | `65388a81dbe5`  |
| 2098   | Layout 3 | `65388a81dbe5`  |
| 2089   | Layout 3 | `65388a81dbe5`  |
| 2081   | Layout 3 | `65388a81dbe5`  |
| 2073   | Layout 3 | `65388a81dbe5`  |
| 2067   | Layout 3 | `65388a81dbe5`  |
| 2063   | Layout 3 | `65388a81dbe5`  |
| 2059   | Layout 3 | `65388a81dbe5`  |
| 2052   | Layout 3 | `65388a81dbe5`  |
| 2044   | Layout 3 | `65388a81dbe5`  |
| 2039   | Layout 3 | `65388a81dbe5`  |
| 2032   | Layout 3 | `65388a81dbe5`  |
| 2025   | Layout 3 | `65388a81dbe5`  |
| 2011   | Layout 3 | `65388a81dbe5`  |
| 2005   | Layout 3 | `65388a81dbe5`  |
| 2000   | Layout 3 | `65388a81dbe5`  |
| 1996   | Layout 3 | `65388a81dbe5`  |
| 1991   | Layout 3 | `65388a81dbe5`  |
| 1985   | Layout 3 | `65388a81dbe5`  |
| 1980   | Layout 3 | `65388a81dbe5`  |
| 1969   | Layout 3 | `65388a81dbe5`  |
| 1964   | Layout 3 | `65388a81dbe5`  |
| 1958   | Layout 3 | `65388a81dbe5`  |
| 1950   | Layout 3 | `65388a81dbe5`  |
| 1945   | Layout 3 | `65388a81dbe5`  |
| 1937   | Layout 3 | `65388a81dbe5`  |
| 1933   | Layout 3 | `65388a81dbe5`  |
| 1927   | Layout 3 | `65388a81dbe5`  |
| 1921   | Layout 3 | `65388a81dbe5`  |
| 1914   | Layout 3 | `65388a81dbe5`  |
| 1908   | Layout 3 | `65388a81dbe5`  |
| 1897   | Layout 3 | `65388a81dbe5`  |
| 1892   | Layout 3 | `65388a81dbe5`  |
| 1886   | Layout 3 | `65388a81dbe5`  |
| 1881   | Layout 3 | `65388a81dbe5`  |
| 1871   | Layout 3 | `65388a81dbe5`  |
| 1866   | Layout 3 | `65388a81dbe5`  |
| 1862   | Layout 3 | `65388a81dbe5`  |
| 1854   | Layout 3 | `65388a81dbe5`  |
| 1846   | Layout 3 | `65388a81dbe5`  |
| 1838   | Layout 3 | `65388a81dbe5`  |
| 1832   | Layout 3 | `65388a81dbe5`  |
| 1826   | Layout 3 | `65388a81dbe5`  |
| 1822   | Layout 3 | `65388a81dbe5`  |
| 1818   | Layout 3 | `65388a81dbe5`  |
| 1804   | Layout 3 | `65388a81dbe5`  |
| 1794   | Layout 3 | `65388a81dbe5`  |
| 1790   | Layout 3 | `65388a81dbe5`  |
| 1784   | Layout 3 | `65388a81dbe5`  |
| 1774   | Layout 3 | `65388a81dbe5`  |
| 1771   | Layout 3 | `65388a81dbe5`  |
| 1762   | Layout 3 | `65388a81dbe5`  |
| 1759   | Layout 3 | `65388a81dbe5`  |
| 1754   | Layout 3 | `65388a81dbe5`  |
| 1749   | Layout 3 | `65388a81dbe5`  |
| 1743   | Layout 3 | `65388a81dbe5`  |
| 1737   | Layout 3 | `65388a81dbe5`  |
| 1731   | Layout 3 | `65388a81dbe5`  |
| 1725   | Layout 3 | `65388a81dbe5`  |
| 1717   | Layout 3 | `65388a81dbe5`  |
| 1710   | Layout 3 | `65388a81dbe5`  |
| 1704   | Layout 3 | `65388a81dbe5`  |
| 1698   | Layout 3 | `65388a81dbe5`  |
| 1690   | Layout 3 | `65388a81dbe5`  |
| 1685   | Layout 3 | `65388a81dbe5`  |
| 1680   | Layout 3 | `65388a81dbe5`  |
| 1674   | Layout 3 | `65388a81dbe5`  |
| 1668   | Layout 3 | `65388a81dbe5`  |
| 1659   | Layout 3 | `65388a81dbe5`  |
| 1649   | Layout 3 | `65388a81dbe5`  |
| 1642   | Layout 3 | `65388a81dbe5`  |
| 1636   | Layout 3 | `65388a81dbe5`  |
| 1628   | Layout 3 | `65388a81dbe5`  |
| 1622   | Layout 3 | `65388a81dbe5`  |
| 1614   | Layout 3 | `65388a81dbe5`  |
| 1608   | Layout 3 | `65388a81dbe5`  |
| 1602   | Layout 3 | `65388a81dbe5`  |
| 1598   | Layout 3 | `65388a81dbe5`  |
| 1594   | Layout 3 | `65388a81dbe5`  |
| 1590   | Layout 3 | `65388a81dbe5`  |
| 1587   | Layout 3 | `65388a81dbe5`  |
| 1584   | Layout 3 | `65388a81dbe5`  |
| 1579   | Layout 3 | `65388a81dbe5`  |
| 1572   | Layout 3 | `65388a81dbe5`  |
| 1565   | Layout 3 | `65388a81dbe5`  |
| 1559   | Layout 3 | `65388a81dbe5`  |
| 1554   | Layout 3 | `65388a81dbe5`  |
| 1547   | Layout 3 | `65388a81dbe5`  |
| 1537   | Layout 3 | `65388a81dbe5`  |
| 1529   | Layout 3 | `65388a81dbe5`  |
| 1524   | Layout 3 | `65388a81dbe5`  |
| 1519   | Layout 3 | `65388a81dbe5`  |
| 1509   | Layout 3 | `65388a81dbe5`  |
| 1506   | Layout 3 | `65388a81dbe5`  |
| 1504   | Layout 3 | `65388a81dbe5`  |
| 1500   | Layout 3 | `65388a81dbe5`  |
| 1493   | Layout 3 | `65388a81dbe5`  |
| 1489   | Layout 3 | `65388a81dbe5`  |
| 1485   | Layout 3 | `65388a81dbe5`  |
| 1481   | Layout 3 | `65388a81dbe5`  |
| 1474   | Layout 3 | `65388a81dbe5`  |
| 1466   | Layout 3 | `65388a81dbe5`  |
| 1462   | Layout 3 | `65388a81dbe5`  |
| 1459   | Layout 3 | `65388a81dbe5`  |
| 1453   | Layout 3 | `65388a81dbe5`  |
| 1450   | Layout 3 | `65388a81dbe5`  |
| 1445   | Layout 3 | `65388a81dbe5`  |
| 1439   | Layout 3 | `65388a81dbe5`  |
| 1433   | Layout 3 | `65388a81dbe5`  |
| 1430   | Layout 3 | `65388a81dbe5`  |
| 1426   | Layout 3 | `65388a81dbe5`  |
| 1421   | Layout 3 | `65388a81dbe5`  |
| 1417   | Layout 3 | `65388a81dbe5`  |
| 1416   | Layout 3 | `65388a81dbe5`  |
| 1409   | Layout 3 | `65388a81dbe5`  |
| 1405   | Layout 3 | `65388a81dbe5`  |
| 1401   | Layout 3 | `65388a81dbe5`  |
| 1396   | Layout 3 | `65388a81dbe5`  |
| 1391   | Layout 3 | `65388a81dbe5`  |
| 1390   | Layout 3 | `65388a81dbe5`  |
| 1386   | Layout 3 | `65388a81dbe5`  |
| 1381   | Layout 3 | `65388a81dbe5`  |
| 1379   | Layout 3 | `65388a81dbe5`  |
| 1372   | Layout 3 | `65388a81dbe5`  |
| 1366   | Layout 3 | `65388a81dbe5`  |
| 1364   | Layout 3 | `65388a81dbe5`  |
| 1363   | Layout 3 | `65388a81dbe5`  |
| 1360   | Layout 3 | `65388a81dbe5`  |
| 1358   | Layout 3 | `65388a81dbe5`  |
| 1355   | Layout 3 | `65388a81dbe5`  |
| 1351   | Layout 3 | `65388a81dbe5`  |
| 1348   | Layout 3 | `65388a81dbe5`  |
| 1346   | Layout 3 | `65388a81dbe5`  |
| 1341   | Layout 3 | `65388a81dbe5`  |
| 1340   | Layout 3 | `65388a81dbe5`  |
| 1338   | Layout 3 | `65388a81dbe5`  |
| 1335   | Layout 3 | `65388a81dbe5`  |
| 1333   | Layout 3 | `65388a81dbe5`  |
| 1329   | Layout 3 | `65388a81dbe5`  |
| 1327   | Layout 3 | `65388a81dbe5`  |
| 1324   | Layout 3 | `65388a81dbe5`  |
| 1321   | Layout 3 | `65388a81dbe5`  |
| 1319   | Layout 3 | `65388a81dbe5`  |
| 1318   | Layout 3 | `65388a81dbe5`  |
| 1316   | Layout 3 | `65388a81dbe5`  |
| 1313   | Layout 3 | `65388a81dbe5`  |
| 1311   | Layout 3 | `65388a81dbe5`  |
| 1309   | Layout 3 | `65388a81dbe5`  |
| 1304   | Layout 3 | `65388a81dbe5`  |
| 1292   | Layout 3 | `65388a81dbe5`  |
| 1286   | Layout 3 | `65388a81dbe5`  |
| 1280   | Layout 3 | `65388a81dbe5`  |
| 1276   | Layout 3 | `65388a81dbe5`  |
| 1267   | Layout 3 | `65388a81dbe5`  |
| 1261   | Layout 3 | `65388a81dbe5`  |
| 1256   | Layout 3 | `65388a81dbe5`  |
| 1250   | Layout 3 | `65388a81dbe5`  |
| 1246   | Layout 3 | `65388a81dbe5`  |
| 1239   | Layout 3 | `65388a81dbe5`  |
| 1230   | Layout 3 | `65388a81dbe5`  |
| 1226   | Layout 3 | `65388a81dbe5`  |
| 1220   | Layout 3 | `65388a81dbe5`  |
| 1217   | Layout 3 | `65388a81dbe5`  |
| 1211   | Layout 3 | `65388a81dbe5`  |
| 1210   | Layout 3 | `65388a81dbe5`  |
| 1208   | Layout 3 | `65388a81dbe5`  |
| 1203   | Layout 3 | `65388a81dbe5`  |
| 1197   | Layout 3 | `65388a81dbe5`  |
| 1194   | Layout 3 | `65388a81dbe5`  |
| 1192   | Layout 3 | `65388a81dbe5`  |
| 1187   | Layout 3 | `65388a81dbe5`  |
| 1183   | Layout 3 | `65388a81dbe5`  |
| 1177   | Layout 3 | `65388a81dbe5`  |
| 1173   | Layout 3 | `65388a81dbe5`  |
| 1167   | Layout 3 | `65388a81dbe5`  |
| 1164   | Layout 3 | `65388a81dbe5`  |
| 1156   | Layout 3 | `65388a81dbe5`  |
| 1149   | Layout 3 | `65388a81dbe5`  |
| 1144   | Layout 3 | `65388a81dbe5`  |
| 1137   | Layout 3 | `65388a81dbe5`  |
| 1132   | Layout 3 | `65388a81dbe5`  |
| 1127   | Layout 3 | `65388a81dbe5`  |
| 1122   | Layout 3 | `65388a81dbe5`  |
| 1118   | Layout 3 | `65388a81dbe5`  |
| 1114   | Layout 3 | `65388a81dbe5`  |
| 1109   | Layout 3 | `65388a81dbe5`  |
| 1102   | Layout 3 | `65388a81dbe5`  |
| 1096   | Layout 3 | `65388a81dbe5`  |
| 1088   | Layout 3 | `65388a81dbe5`  |
| 1081   | Layout 3 | `65388a81dbe5`  |
| 1076   | Layout 3 | `65388a81dbe5`  |
| 1069   | Layout 3 | `65388a81dbe5`  |
| 1064   | Layout 3 | `65388a81dbe5`  |
| 1058   | Layout 3 | `65388a81dbe5`  |
| 1051   | Layout 3 | `65388a81dbe5`  |
| 1044   | Layout 3 | `65388a81dbe5`  |
| 1036   | Layout 3 | `65388a81dbe5`  |
| 1026   | Layout 3 | `65388a81dbe5`  |
| 1016   | Layout 3 | `65388a81dbe5`  |
| 1009   | Layout 3 | `65388a81dbe5`  |
| 1005   | Layout 3 | `65388a81dbe5`  |
| 1000   | Layout 3 | `65388a81dbe5`  |
| 998    | Layout 3 | `65388a81dbe5`  |
| 990    | Layout 3 | `65388a81dbe5`  |
| 979    | Layout 3 | `65388a81dbe5`  |
| 972    | Layout 3 | `65388a81dbe5`  |
| 963    | Layout 3 | `65388a81dbe5`  |
| 955    | Layout 3 | `65388a81dbe5`  |
| 946    | Layout 3 | `65388a81dbe5`  |
| 938    | Layout 3 | `65388a81dbe5`  |
| 927    | Layout 3 | `65388a81dbe5`  |
| 911    | Layout 3 | `65388a81dbe5`  |
| 904    | Layout 3 | `65388a81dbe5`  |
| 899    | Layout 3 | `65388a81dbe5`  |
| 894    | Layout 3 | `65388a81dbe5`  |
| 885    | Layout 3 | `65388a81dbe5`  |
| 879    | Layout 3 | `65388a81dbe5`  |
| 872    | Layout 3 | `65388a81dbe5`  |
| 864    | Layout 3 | `65388a81dbe5`  |
| 855    | Layout 3 | `65388a81dbe5`  |
| 853    | Layout 3 | `65388a81dbe5`  |
| 845    | Layout 3 | `65388a81dbe5`  |
| 837    | No file  | `65388a81dbe5`  |
| 829    | No file  | `65388a81dbe5`  |
| 822    | No file  | `65388a81dbe5`  |
| 814    | No file  | `65388a81dbe5`  |
| 805    | No file  | `65388a81dbe5`  |
| 794    | Layout 2 | `65388a81dbe5`  |
| 787    | Layout 2 | `65388a81dbe5`  |
| 780    | Layout 2 | `65388a81dbe5`  |
| 771    | Layout 2 | `65388a81dbe5`  |
| 760    | Layout 2 | `65388a81dbe5`  |
| 748    | Layout 2 | `65388a81dbe5`  |
| 741    | Layout 2 | `65388a81dbe5`  |
| 736    | Layout 2 | `65388a81dbe5`  |
| 731    | Layout 2 | `65388a81dbe5`  |
| 723    | Layout 2 | `65388a81dbe5`  |
| 711    | Layout 2 | `65388a81dbe5`  |
| 707    | Layout 2 | `65388a81dbe5`  |
| 697    | Layout 2 | `65388a81dbe5`  |
| 689    | Layout 2 | `65388a81dbe5`  |
| 683    | Layout 2 | `65388a81dbe5`  |
| 678    | Layout 2 | `65388a81dbe5`  |
| 670    | Layout 2 | `65388a81dbe5`  |
| 661    | Layout 2 | `65388a81dbe5`  |
| 656    | Layout 2 | `65388a81dbe5`  |
| 652    | Layout 2 | `65388a81dbe5`  |
| 643    | Layout 2 | `65388a81dbe5`  |
| 637    | Layout 2 | `65388a81dbe5`  |
| 630    | Layout 2 | `65388a81dbe5`  |
| 627    | Layout 2 | `65388a81dbe5`  |
| 621    | Layout 2 | `65388a81dbe5`  |
| 617    | Layout 2 | `65388a81dbe5`  |
| 615    | Layout 2 | `65388a81dbe5`  |
| 606    | Layout 2 | `65388a81dbe5`  |
| 599    | Layout 2 | `65388a81dbe5`  |
| 592    | Layout 2 | `65388a81dbe5`  |
| 586    | Layout 2 | `65388a81dbe5`  |
| 577    | Layout 2 | `65388a81dbe5`  |
| 569    | Layout 2 | `65388a81dbe5`  |
| 561    | Layout 2 | `65388a81dbe5`  |
| 554    | Layout 2 | `65388a81dbe5`  |
| 542    | Layout 2 | `65388a81dbe5`  |
| 532    | Layout 2 | `65388a81dbe5`  |
| 531    | Layout 2 | `65388a81dbe5`  |
| 526    | Layout 2 | `65388a81dbe5`  |
| 521    | Layout 2 | `65388a81dbe5`  |
| 517    | Layout 2 | `65388a81dbe5`  |
| 510    | Layout 1 | `65388a81dbe5`  |
| 508    | Layout 1 | `65388a81dbe5`  |
| 504    | Layout 1 | `65388a81dbe5`  |
| 497    | Layout 1 | `65388a81dbe5`  |
| 491    | Layout 1 | `65388a81dbe5`  |
| 485    | Layout 1 | `65388a81dbe5`  |
| 478    | Layout 1 | `65388a81dbe5`  |
| 472    | Layout 1 | `65388a81dbe5`  |
| 466    | Layout 1 | `65388a81dbe5`  |
| 457    | Layout 1 | `65388a81dbe5`  |
| 452    | Layout 1 | `65388a81dbe5`  |
| 449    | Layout 1 | `65388a81dbe5`  |
| 435    | Layout 1 | `65388a81dbe5`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                              |
| ---------------------------- | -------- | --------------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so an NPC key without a row shows as plain text   |
| `languagedata_en.loc`        | Optional | NPC names (type 6), quest titles (type 18) and knowledge names (type 34) |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of NPCs                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (variable: 8 bytes + entries)

| Offset  | Type             | Field         | Notes                                                                           |
| ------- | ---------------- | ------------- | ------------------------------------------------------------------------------- |
| `+0x00` | u32              | character_key | NPC character key (LOC type 6); the rows are in ascending key order, `507` first on client 3482 |
| `+0x04` | u32              | info_count    | Number of `infos`; `1` to `5` on 350 of 353 rows of client 3482, `78` at most  |
| `+0x08` | Info[info_count] | infos         | See Info                                                                        |

### Info (variable: 24 bytes + quest, shop list or dialog)

| Offset             | Type                   | Field               | Notes                                                                                   |
| ------------------ | ---------------------- | ------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`            | u32                    | character_key       | Equals the row's `character_key` on every entry                                         |
| `+0x04`            | i32                    | intimacy            | Amity value the entry compares against, `0` to `2000` on client 3482; the window shows it out of 1,000 |
| `+0x08`            | u32                    | type_index          | `CppEnums.IntimacyInformationTypeInfo`; see Type Index                                  |
| `+0x0C`            | u32                    | operator_type       | `CppEnums.DlgCommonConditionOperatorType`: `0` Equal, `1` Large (▲), `2` Small (▼)      |
| `+0x10`            | u32                    | knowledge_key       | `mentalcard.dbss` knowledge key on type `3` (Knowledge), `0` on the others              |
| `+0x14` | u16 if type_index = 0 | quest_group | Quest group of the quest (`getQuestNo()._group`) |
| `quest_group+0x00` | u16 if type_index = 0 | quest_id | Quest number in its group |
| `quest_id+0x00` | u32 if type_index = 1 | shop_list_index | Which of three lists of the NPC's `characterfunction.dbss` record the entry means; `0` on every shop |
| `shop_list_index+0x00` | u32 if type_index != 0 and type_index != 1 | dialog_index | The NPC's dialog on the other types (`getDialogIndex()`), a `detail_dialog.dbss` key with `character_key` |
| `dialog_index+0x00` | i32 | option_index | `0` on a quest. On a shop the entry in that list, `-1` for no single entry. On the other types the option of the dialog, counted from `0`. See [Dialog Options](#dialog-options) |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 3

`character_key` is a u16 in the Row and in the Info.

### Row (variable: 6 bytes + entries)

| Offset  | Type             | Field         | Notes                                                                           |
| ------- | ---------------- | ------------- | ------------------------------------------------------------------------------- |
| `+0x00` | u16              | character_key | |
| `+0x02` | u32              | info_count | |
| `+0x06` | Info[info_count] | infos | |

### Info (variable: 22 bytes + quest, shop list or dialog)

| Offset             | Type                   | Field               | Notes                                                                                   |
| ------------------ | ---------------------- | ------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`            | u16                    | character_key | |
| `+0x02`            | i32                    | intimacy | |
| `+0x06`            | u32                    | type_index | |
| `+0x0A`            | u32                    | operator_type | |
| `+0x0E`            | u32                    | knowledge_key | |
| `+0x12` | u16 if type_index = 0 | quest_group | |
| `quest_group+0x00` | u16 if type_index = 0 | quest_id | |
| `quest_id+0x00` | u32 if type_index = 1 | shop_list_index | |
| `shop_list_index+0x00` | u32 if type_index != 0 and type_index != 1 | dialog_index | |
| `dialog_index+0x00` | i32 | option_index | |

## Layout 2

No PABR frame: a count, the rows and six texts. Every entry has its texts inside, and
`knowledge_key` sits behind them. The Row is the one of Layout 3.

### File Layout

| Offset      | Type           | Field      | Notes                                         |
| ----------- | -------------- | ---------- | --------------------------------------------- |
| `+0x00`     | u32            | row_count  | |
| `+0x04`     | Row[row_count] | rows       | |
| `rows+0x00` | str8[6]        | type_names | Korean name of each `type_index`, UTF-8: `의뢰`, `상점`, `버프`, `지식`, `대화`, `공헌도아이템` (request, shop, buff, knowledge, talk, contribution item) |

### Info (variable: 34 bytes + texts)

| Offset                  | Type  | Field            | Notes |
| ----------------------- | ----- | ---------------- | ----- |
| `+0x00`                 | u16   | character_key    | |
| `+0x02`                 | i32   | intimacy         | |
| `+0x06`                 | u32   | type_index       | |
| `+0x0A`                 | u32   | operator_type    | |
| `+0x0E`                 | str8  | type_description | Korean text of the entry, UTF-8 |
| `type_description+0x00` | str16 | condition        | Script behind the entry, such as `getintimacy(507)>100;` |
| `condition+0x00`        | u32   | knowledge_key    | |

## Layout 1

Clients 435 to 510. Client 472 ships a file of 52 zero bytes, no rows and six empty
`type_names`, which fits both layouts, so Versions lists it under Layout 2. The first client
with rows in Layout 2 is 517.

### Row (variable: 4 bytes + entries)

The row has no `character_key`: only its entries name the NPC.

| Offset  | Type             | Field         | Notes |
| ------- | ---------------- | ------------- | ----- |
| `+0x00` | u32              | info_count    | |
| `+0x04` | Info[info_count] | infos         | |

## Type Index

`CppEnums.IntimacyInformationTypeInfo` of the client 3482 Lua
(`global_define_cpp_enum.luac`). Entries on client 3482 in the last column.

| Value | Name      | What the entry links                       | Entries (client 3482) |
| ----- | --------- | ------------------------------------------ | --------------------- |
| 0     | Quest     | `quest_group`, `quest_id`                  | 145                   |
| 1     | Shop      | `shop_list_index`, `option_index`          | 175                   |
| 2     | Buff      | `dialog_index`, `option_index`             | 0                     |
| 3     | Knowledge | `knowledge_key`, `dialog_index`, `option_index` | 363              |
| 4     | Talk      | `dialog_index`, `option_index`             | 82                    |
| 5     | Item      |                                            | 0                     |

Clients 1250 to 2959 still have Buff entries (21 on client 1784, options that run
`Pushitem(...)`). Client 435 has 8 Item entries.

## Dialog Options

`option_index` counts the options of the dialog `(character_key, dialog_index)` in
[`detail_dialog.dbss`](../dbss/detail_dialog_dbss.md) from `0`. Every such entry of clients
1784 and 3561 names a dialog that exists and an option it has. The option's `action` pushes
the entry's `knowledge_key` on all 361 knowledge entries of client 1784 and all 363 of
client 3561: character `40001` names option `3`, whose title is Velia, with knowledge `3001`.
The window text of these entries (`getTypeDescription()`) is the text of that option (checked
in the game code of client 1784). The handler shows it counted from 1, as `Knowledge: Velia
(3001), option 4`.

## Field Names

No sheet of the version 1784 server datasheets holds these rows;
`DataSheet_IntimacyDataTable.xlsm` holds the NPC to NPC amity table instead.
The 2016 `gc::IntimacyInformation` holds `_characterKey`, `_intimacy`,
`_typeIndex` (`gc::IntimacyInformationTypeInfo`), `_operatorType`
(`gc::DlgCommonCondition::OperatorType`), `_typeDescription` and a condition
list pointer, in that order. The names after `operator_type` follow the
client 3482 Lua getters and the data:

| Field          | Evidence (client 3482)                                                                 |
| -------------- | -------------------------------------------------------------------------------------- |
| knowledge_key  | 363 of 363 type `3` entries have a LOC type 34 knowledge name (`3001` Velia)           |
| quest_group, quest_id | 145 of 145 type `0` entries have a LOC type 18 quest title                      |
| dialog_index   | 445 of 445 type `3` and `4` entries name a dialog with a LOC type 38 dialog name, keyed `(character_key, dialog_index)`; the Lua skips a knowledge entry whose `getDialogIndex()` is not the open dialog's |
| shop_list_index, option_index | The meaning per type is checked in the game code of client 1784, where the two fields have no name of their own. See [Dialog Options](#dialog-options) |

Earlier versions of this doc called `option_index` `unknown_quest_id_02`.

A shop entry picks an item group of the NPC's
[`characterfunction.dbss`](../dbss/characterfunction_dbss.md) record (game code
of client 1784). `shop_list_index` is `0` for `shop_buy_group`, `1` for
`shop_sell_group` and `2` for `trade_group`, and every entry of the clients I
checked stores `0`. `option_index` counts the subgroups of that
[`itemmaingroup.bss`](itemmaingroup_bss.md) group from `0`. `-1` is the shop
button itself, so the entry says at which Amity the shop opens. On client 1784
all 166 shop entries belong to an NPC with a `shop_buy_group`, and the 132 with
an index stay below its number of subgroups.

## Notes

- Every entry of client 3482 has `knowledge_key` `0` unless its type is
  `3`.
- The window marks a knowledge entry as learned or not from
  `ToClinet_getMentalCardStaticStatus(getMentalCardKeyRaw()):isHasCard()`
  (the Lua spells the function `ToClinet`).
- The `CppEnums.IntimacyInformationTypeInfo` values `2` (Buff) and `5`
  (Item) have no entry on client 3482.
