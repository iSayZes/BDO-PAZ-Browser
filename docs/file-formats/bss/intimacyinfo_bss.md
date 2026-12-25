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

| Layout | Clients        | File               | Bytes  | Records           | Row bytes |
| ------ | -------------- | ------------------ | ------ | ----------------- | --------- |
| 2      | 3561 and later | `intimacyinfo.bss` | 24,264 | 765 Info, 353 Row | 28        |
| 1      | 845 to 3537    | `intimacyinfo.bss` | 22,028 | 765 Info, 353 Row | 26        |

| Layout | File               | Known            | Unknown         |
| ------ | ------------------ | ---------------- | --------------- |
| 2      | `intimacyinfo.bss` | 21,204 B (87.4%) | 3,060 B (12.6%) |
| 1      | `intimacyinfo.bss` | 18,968 B (86.1%) | 3,060 B (13.9%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 2             | `00e56283f494`  |
| 3537   | Layout 1             | `00e56283f494`  |
| 3483   | Layout 1             | `b222d466e128`  |
| 3482   | Layout 1             | `00e56283f494`  |
| 3474   | Layout 1             | `00e56283f494`  |
| 3473   | Layout 1             | `00e56283f494`  |
| 3464   | Layout 1             | `00e56283f494`  |
| 3458   | Layout 1             | `00e56283f494`  |
| 3454   | Layout 1             | `00e56283f494`  |
| 3444   | Layout 1             | `00e56283f494`  |
| 3435   | Layout 1             | `00e56283f494`  |
| 3426   | Layout 1             | `00e56283f494`  |
| 3418   | Layout 1             | `00e56283f494`  |
| 3412   | Layout 1             | `00e56283f494`  |
| 3402   | Layout 1             | `00e56283f494`  |
| 3396   | Layout 1             | `00e56283f494`  |
| 3387   | Layout 1             | `00e56283f494`  |
| 3381   | Layout 1             | `00e56283f494`  |
| 3373   | Layout 1             | `00e56283f494`  |
| 3364   | Layout 1             | `00e56283f494`  |
| 3356   | Layout 1             | `00e56283f494`  |
| 3349   | Layout 1             | `00e56283f494`  |
| 3342   | Layout 1             | `00e56283f494`  |
| 3335   | Layout 1             | `00e56283f494`  |
| 3326   | Layout 1             | `00e56283f494`  |
| 3321   | Layout 1             | `00e56283f494`  |
| 3314   | Layout 1             | `00e56283f494`  |
| 3303   | Layout 1             | `00e56283f494`  |
| 3302   | Layout 1             | `00e56283f494`  |
| 3293   | Layout 1             | `00e56283f494`  |
| 3283   | Layout 1             | `00e56283f494`  |
| 3275   | Layout 1             | `00e56283f494`  |
| 3267   | Layout 1             | `00e56283f494`  |
| 3258   | Layout 1             | `00e56283f494`  |
| 3251   | Layout 1             | `00e56283f494`  |
| 3242   | Layout 1             | `00e56283f494`  |
| 3235   | Layout 1             | `00e56283f494`  |
| 3229   | Layout 1             | `00e56283f494`  |
| 3212   | Layout 1             | `00e56283f494`  |
| 3203   | Layout 1             | `00e56283f494`  |
| 3193   | Layout 1             | `00e56283f494`  |
| 3186   | Layout 1             | `00e56283f494`  |
| 3177   | Layout 1             | `00e56283f494`  |
| 3169   | Layout 1             | `00e56283f494`  |
| 3158   | Layout 1             | `00e56283f494`  |
| 3151   | Layout 1             | `00e56283f494`  |
| 3144   | Layout 1             | `00e56283f494`  |
| 3133   | Layout 1             | `00e56283f494`  |
| 3125   | Layout 1             | `00e56283f494`  |
| 3118   | Layout 1             | `00e56283f494`  |
| 3111   | Layout 1             | `00e56283f494`  |
| 3103   | Layout 1             | `00e56283f494`  |
| 3095   | Layout 1             | `00e56283f494`  |
| 3086   | Layout 1             | `00e56283f494`  |
| 3072   | Layout 1             | `00e56283f494`  |
| 3062   | Layout 1             | `00e56283f494`  |
| 3052   | Layout 1             | `00e56283f494`  |
| 3045   | Layout 1             | `00e56283f494`  |
| 3037   | Layout 1             | `00e56283f494`  |
| 3030   | Layout 1             | `00e56283f494`  |
| 3021   | Layout 1             | `00e56283f494`  |
| 3012   | Layout 1             | `00e56283f494`  |
| 3002   | Layout 1             | `00e56283f494`  |
| 2995   | Layout 1             | `00e56283f494`  |
| 2987   | Layout 1             | `00e56283f494`  |
| 2978   | Layout 1             | `00e56283f494`  |
| 2970   | Layout 1             | `00e56283f494`  |
| 2959   | Layout 1             | `00e56283f494`  |
| 2951   | Layout 1             | `00e56283f494`  |
| 2942   | Layout 1             | `00e56283f494`  |
| 2935   | Layout 1             | `00e56283f494`  |
| 2932   | Layout 1             | `00e56283f494`  |
| 2923   | Layout 1             | `00e56283f494`  |
| 2919   | Layout 1             | `00e56283f494`  |
| 2907   | Layout 1             | `00e56283f494`  |
| 2900   | Layout 1             | `00e56283f494`  |
| 2891   | Layout 1             | `00e56283f494`  |
| 2882   | Layout 1             | `00e56283f494`  |
| 2872   | Layout 1             | `00e56283f494`  |
| 2863   | Layout 1             | `00e56283f494`  |
| 2855   | Layout 1             | `00e56283f494`  |
| 2849   | Layout 1             | `00e56283f494`  |
| 2844   | Layout 1             | `00e56283f494`  |
| 2834   | Layout 1             | `00e56283f494`  |
| 2825   | Layout 1             | `00e56283f494`  |
| 2819   | Layout 1             | `00e56283f494`  |
| 2811   | Layout 1             | `00e56283f494`  |
| 2803   | Layout 1             | `00e56283f494`  |
| 2794   | Layout 1             | `00e56283f494`  |
| 2783   | Layout 1             | `00e56283f494`  |
| 2774   | Layout 1             | `00e56283f494`  |
| 2765   | Layout 1             | `00e56283f494`  |
| 2756   | Layout 1             | `00e56283f494`  |
| 2750   | Layout 1             | `00e56283f494`  |
| 2743   | Layout 1             | `00e56283f494`  |
| 2736   | Layout 1             | `00e56283f494`  |
| 2726   | Layout 1             | `00e56283f494`  |
| 2717   | Layout 1             | `00e56283f494`  |
| 2709   | Layout 1             | `00e56283f494`  |
| 2703   | Layout 1             | `00e56283f494`  |
| 2695   | Layout 1             | `00e56283f494`  |
| 2684   | Layout 1             | `00e56283f494`  |
| 2672   | Layout 1             | `00e56283f494`  |
| 2665   | Layout 1             | `00e56283f494`  |
| 2657   | Layout 1             | `00e56283f494`  |
| 2649   | Layout 1             | `00e56283f494`  |
| 2644   | Layout 1             | `00e56283f494`  |
| 2637   | Layout 1             | `00e56283f494`  |
| 2629   | Layout 1             | `00e56283f494`  |
| 2619   | Layout 1             | `00e56283f494`  |
| 2612   | Layout 1             | `00e56283f494`  |
| 2606   | Layout 1             | `00e56283f494`  |
| 2602   | Layout 1             | `00e56283f494`  |
| 2601   | Layout 1             | `00e56283f494`  |
| 2592   | Layout 1             | `00e56283f494`  |
| 2583   | Layout 1             | `00e56283f494`  |
| 2575   | Layout 1             | `00e56283f494`  |
| 2567   | Layout 1             | `00e56283f494`  |
| 2560   | Layout 1             | `00e56283f494`  |
| 2553   | Layout 1             | `00e56283f494`  |
| 2545   | Layout 1             | `00e56283f494`  |
| 2538   | Layout 1             | `00e56283f494`  |
| 2529   | Layout 1             | `00e56283f494`  |
| 2519   | Layout 1             | `00e56283f494`  |
| 2513   | Layout 1             | `00e56283f494`  |
| 2510   | Layout 1             | `00e56283f494`  |
| 2507   | Layout 1             | `00e56283f494`  |
| 2503   | Layout 1             | `00e56283f494`  |
| 2498   | Layout 1             | `00e56283f494`  |
| 2492   | Layout 1             | `00e56283f494`  |
| 2487   | Layout 1             | `00e56283f494`  |
| 2480   | Layout 1             | `00e56283f494`  |
| 2474   | Layout 1             | `00e56283f494`  |
| 2468   | Layout 1             | `00e56283f494`  |
| 2460   | Layout 1             | `00e56283f494`  |
| 2453   | Layout 1             | `00e56283f494`  |
| 2444   | Layout 1             | `00e56283f494`  |
| 2438   | Layout 1             | `00e56283f494`  |
| 2434   | Layout 1             | `00e56283f494`  |
| 2429   | Layout 1             | `00e56283f494`  |
| 2421   | Layout 1             | `00e56283f494`  |
| 2414   | Layout 1             | `00e56283f494`  |
| 2407   | Layout 1             | `00e56283f494`  |
| 2401   | Layout 1             | `00e56283f494`  |
| 2397   | Layout 1             | `00e56283f494`  |
| 2393   | Layout 1             | `00e56283f494`  |
| 2384   | Layout 1             | `00e56283f494`  |
| 2378   | Layout 1             | `00e56283f494`  |
| 2372   | Layout 1             | `00e56283f494`  |
| 2358   | Layout 1             | `00e56283f494`  |
| 2352   | Layout 1             | `00e56283f494`  |
| 2347   | Layout 1             | `00e56283f494`  |
| 2343   | Layout 1             | `00e56283f494`  |
| 2335   | Layout 1             | `00e56283f494`  |
| 2327   | Layout 1             | `00e56283f494`  |
| 2324   | Layout 1             | `00e56283f494`  |
| 2319   | Layout 1             | `00e56283f494`  |
| 2313   | Layout 1             | `00e56283f494`  |
| 2308   | Layout 1             | `00e56283f494`  |
| 2302   | Layout 1             | `00e56283f494`  |
| 2295   | Layout 1             | `00e56283f494`  |
| 2290   | Layout 1             | `00e56283f494`  |
| 2284   | Layout 1             | `00e56283f494`  |
| 2276   | Layout 1             | `00e56283f494`  |
| 2269   | Layout 1             | `00e56283f494`  |
| 2259   | Layout 1             | `00e56283f494`  |
| 2250   | Layout 1             | `00e56283f494`  |
| 2243   | Layout 1             | `00e56283f494`  |
| 2235   | Layout 1             | `00e56283f494`  |
| 2229   | Layout 1             | `00e56283f494`  |
| 2224   | Layout 1             | `00e56283f494`  |
| 2218   | Layout 1             | `00e56283f494`  |
| 2215   | Layout 1             | `00e56283f494`  |
| 2207   | Layout 1             | `00e56283f494`  |
| 2203   | Layout 1             | `00e56283f494`  |
| 2196   | Layout 1             | `00e56283f494`  |
| 2192   | Layout 1             | `00e56283f494`  |
| 2189   | Layout 1             | `00e56283f494`  |
| 2183   | Layout 1             | `00e56283f494`  |
| 2179   | Layout 1             | `00e56283f494`  |
| 2171   | Layout 1             | `00e56283f494`  |
| 2163   | Layout 1             | `00e56283f494`  |
| 2156   | Layout 1             | `00e56283f494`  |
| 2151   | Layout 1             | `00e56283f494`  |
| 2147   | Layout 1             | `00e56283f494`  |
| 2142   | Layout 1             | `00e56283f494`  |
| 2138   | Layout 1             | `00e56283f494`  |
| 2134   | Layout 1             | `00e56283f494`  |
| 2130   | Layout 1             | `00e56283f494`  |
| 2122   | Layout 1             | `00e56283f494`  |
| 2107   | Layout 1             | `00e56283f494`  |
| 2098   | Layout 1             | `00e56283f494`  |
| 2089   | Layout 1             | `00e56283f494`  |
| 2081   | Layout 1             | `00e56283f494`  |
| 2073   | Layout 1             | `00e56283f494`  |
| 2067   | Layout 1             | `00e56283f494`  |
| 2063   | Layout 1             | `00e56283f494`  |
| 2059   | Layout 1             | `00e56283f494`  |
| 2052   | Layout 1             | `00e56283f494`  |
| 2044   | Layout 1             | `00e56283f494`  |
| 2039   | Layout 1             | `00e56283f494`  |
| 2032   | Layout 1             | `00e56283f494`  |
| 2025   | Layout 1             | `00e56283f494`  |
| 2011   | Layout 1             | `00e56283f494`  |
| 2005   | Layout 1             | `00e56283f494`  |
| 2000   | Layout 1             | `00e56283f494`  |
| 1996   | Layout 1             | `00e56283f494`  |
| 1991   | Layout 1             | `00e56283f494`  |
| 1985   | Layout 1             | `00e56283f494`  |
| 1980   | Layout 1             | `00e56283f494`  |
| 1969   | Layout 1             | `00e56283f494`  |
| 1964   | Layout 1             | `00e56283f494`  |
| 1958   | Layout 1             | `00e56283f494`  |
| 1950   | Layout 1             | `00e56283f494`  |
| 1945   | Layout 1             | `00e56283f494`  |
| 1937   | Layout 1             | `00e56283f494`  |
| 1933   | Layout 1             | `00e56283f494`  |
| 1927   | Layout 1             | `00e56283f494`  |
| 1921   | Layout 1             | `00e56283f494`  |
| 1914   | Layout 1             | `00e56283f494`  |
| 1908   | Layout 1             | `00e56283f494`  |
| 1897   | Layout 1             | `00e56283f494`  |
| 1892   | Layout 1             | `00e56283f494`  |
| 1886   | Layout 1             | `00e56283f494`  |
| 1881   | Layout 1             | `00e56283f494`  |
| 1871   | Layout 1             | `00e56283f494`  |
| 1866   | Layout 1             | `00e56283f494`  |
| 1862   | Layout 1             | `00e56283f494`  |
| 1854   | Layout 1             | `00e56283f494`  |
| 1846   | Layout 1             | `00e56283f494`  |
| 1838   | Layout 1             | `00e56283f494`  |
| 1832   | Layout 1             | `00e56283f494`  |
| 1826   | Layout 1             | `00e56283f494`  |
| 1822   | Layout 1             | `00e56283f494`  |
| 1818   | Layout 1             | `00e56283f494`  |
| 1804   | Layout 1             | `00e56283f494`  |
| 1794   | Layout 1             | `00e56283f494`  |
| 1790   | Layout 1             | `00e56283f494`  |
| 1784   | Layout 1             | `00e56283f494`  |
| 1774   | Layout 1             | `00e56283f494`  |
| 1771   | Layout 1             | `00e56283f494`  |
| 1762   | Layout 1             | `00e56283f494`  |
| 1759   | Layout 1             | `00e56283f494`  |
| 1754   | Layout 1             | `00e56283f494`  |
| 1749   | Layout 1             | `00e56283f494`  |
| 1743   | Layout 1             | `00e56283f494`  |
| 1737   | Layout 1             | `00e56283f494`  |
| 1731   | Layout 1             | `00e56283f494`  |
| 1725   | Layout 1             | `00e56283f494`  |
| 1717   | Layout 1             | `00e56283f494`  |
| 1710   | Layout 1             | `00e56283f494`  |
| 1704   | Layout 1             | `00e56283f494`  |
| 1698   | Layout 1             | `00e56283f494`  |
| 1690   | Layout 1             | `00e56283f494`  |
| 1685   | Layout 1             | `00e56283f494`  |
| 1680   | Layout 1             | `00e56283f494`  |
| 1674   | Layout 1             | `00e56283f494`  |
| 1668   | Layout 1             | `00e56283f494`  |
| 1659   | Layout 1             | `00e56283f494`  |
| 1649   | Layout 1             | `00e56283f494`  |
| 1642   | Layout 1             | `00e56283f494`  |
| 1636   | Layout 1             | `00e56283f494`  |
| 1628   | Layout 1             | `00e56283f494`  |
| 1622   | Layout 1             | `00e56283f494`  |
| 1614   | Layout 1             | `00e56283f494`  |
| 1608   | Layout 1             | `00e56283f494`  |
| 1602   | Layout 1             | `00e56283f494`  |
| 1598   | Layout 1             | `00e56283f494`  |
| 1594   | Layout 1             | `00e56283f494`  |
| 1590   | Layout 1             | `00e56283f494`  |
| 1587   | Layout 1             | `00e56283f494`  |
| 1584   | Layout 1             | `00e56283f494`  |
| 1579   | Layout 1             | `00e56283f494`  |
| 1572   | Layout 1             | `00e56283f494`  |
| 1565   | Layout 1             | `00e56283f494`  |
| 1559   | Layout 1             | `00e56283f494`  |
| 1554   | Layout 1             | `00e56283f494`  |
| 1547   | Layout 1             | `00e56283f494`  |
| 1537   | Layout 1             | `00e56283f494`  |
| 1529   | Layout 1             | `00e56283f494`  |
| 1524   | Layout 1             | `00e56283f494`  |
| 1519   | Layout 1             | `00e56283f494`  |
| 1509   | Layout 1             | `00e56283f494`  |
| 1506   | Layout 1             | `00e56283f494`  |
| 1504   | Layout 1             | `00e56283f494`  |
| 1500   | Layout 1             | `00e56283f494`  |
| 1493   | Layout 1             | `00e56283f494`  |
| 1489   | Layout 1             | `00e56283f494`  |
| 1485   | Layout 1             | `00e56283f494`  |
| 1481   | Layout 1             | `00e56283f494`  |
| 1474   | Layout 1             | `00e56283f494`  |
| 1466   | Layout 1             | `00e56283f494`  |
| 1462   | Layout 1             | `00e56283f494`  |
| 1459   | Layout 1             | `00e56283f494`  |
| 1453   | Layout 1             | `00e56283f494`  |
| 1450   | Layout 1             | `00e56283f494`  |
| 1445   | Layout 1             | `00e56283f494`  |
| 1439   | Layout 1             | `00e56283f494`  |
| 1433   | Layout 1             | `00e56283f494`  |
| 1430   | Layout 1             | `00e56283f494`  |
| 1426   | Layout 1             | `00e56283f494`  |
| 1421   | Layout 1             | `00e56283f494`  |
| 1417   | Layout 1             | `00e56283f494`  |
| 1416   | Layout 1             | `00e56283f494`  |
| 1409   | Layout 1             | `00e56283f494`  |
| 1405   | Layout 1             | `00e56283f494`  |
| 1401   | Layout 1             | `00e56283f494`  |
| 1396   | Layout 1             | `00e56283f494`  |
| 1391   | Layout 1             | `00e56283f494`  |
| 1390   | Layout 1             | `00e56283f494`  |
| 1386   | Layout 1             | `00e56283f494`  |
| 1381   | Layout 1             | `00e56283f494`  |
| 1379   | Layout 1             | `00e56283f494`  |
| 1372   | Layout 1             | `00e56283f494`  |
| 1366   | Layout 1             | `00e56283f494`  |
| 1364   | Layout 1             | `00e56283f494`  |
| 1363   | Layout 1             | `00e56283f494`  |
| 1360   | Layout 1             | `00e56283f494`  |
| 1358   | Layout 1             | `00e56283f494`  |
| 1355   | Layout 1             | `00e56283f494`  |
| 1351   | Layout 1             | `00e56283f494`  |
| 1348   | Layout 1             | `00e56283f494`  |
| 1346   | Layout 1             | `00e56283f494`  |
| 1341   | Layout 1             | `00e56283f494`  |
| 1340   | Layout 1             | `00e56283f494`  |
| 1338   | Layout 1             | `00e56283f494`  |
| 1335   | Layout 1             | `00e56283f494`  |
| 1333   | Layout 1             | `00e56283f494`  |
| 1329   | Layout 1             | `00e56283f494`  |
| 1327   | Layout 1             | `00e56283f494`  |
| 1324   | Layout 1             | `00e56283f494`  |
| 1321   | Layout 1             | `00e56283f494`  |
| 1319   | Layout 1             | `00e56283f494`  |
| 1318   | Layout 1             | `00e56283f494`  |
| 1316   | Layout 1             | `00e56283f494`  |
| 1313   | Layout 1             | `00e56283f494`  |
| 1311   | Layout 1             | `00e56283f494`  |
| 1309   | Layout 1             | `00e56283f494`  |
| 1304   | Layout 1             | `00e56283f494`  |
| 1292   | Layout 1             | `00e56283f494`  |
| 1286   | Layout 1             | `00e56283f494`  |
| 1280   | Layout 1             | `00e56283f494`  |
| 1276   | Layout 1             | `00e56283f494`  |
| 1267   | Layout 1             | `00e56283f494`  |
| 1261   | Layout 1             | `00e56283f494`  |
| 1256   | Layout 1             | `00e56283f494`  |
| 1250   | Layout 1             | `00e56283f494`  |
| 1246   | Layout 1             | `00e56283f494`  |
| 1239   | Layout 1             | `00e56283f494`  |
| 1230   | Layout 1             | `00e56283f494`  |
| 1226   | Layout 1             | `00e56283f494`  |
| 1220   | Layout 1             | `00e56283f494`  |
| 1217   | Layout 1             | `00e56283f494`  |
| 1211   | Layout 1             | `00e56283f494`  |
| 1210   | Layout 1             | `00e56283f494`  |
| 1208   | Layout 1             | `00e56283f494`  |
| 1203   | Layout 1             | `00e56283f494`  |
| 1197   | Layout 1             | `00e56283f494`  |
| 1194   | Layout 1             | `00e56283f494`  |
| 1192   | Layout 1             | `00e56283f494`  |
| 1187   | Layout 1             | `00e56283f494`  |
| 1183   | Layout 1             | `00e56283f494`  |
| 1177   | Layout 1             | `00e56283f494`  |
| 1173   | Layout 1             | `00e56283f494`  |
| 1167   | Layout 1             | `00e56283f494`  |
| 1164   | Layout 1             | `00e56283f494`  |
| 1156   | Layout 1             | `00e56283f494`  |
| 1149   | Layout 1             | `00e56283f494`  |
| 1144   | Layout 1             | `00e56283f494`  |
| 1137   | Layout 1             | `00e56283f494`  |
| 1132   | Layout 1             | `00e56283f494`  |
| 1127   | Layout 1             | `00e56283f494`  |
| 1122   | Layout 1             | `00e56283f494`  |
| 1118   | Layout 1             | `00e56283f494`  |
| 1114   | Layout 1             | `00e56283f494`  |
| 1109   | Layout 1             | `00e56283f494`  |
| 1102   | Layout 1             | `00e56283f494`  |
| 1096   | Layout 1             | `00e56283f494`  |
| 1088   | Layout 1             | `00e56283f494`  |
| 1081   | Layout 1             | `00e56283f494`  |
| 1076   | Layout 1             | `00e56283f494`  |
| 1069   | Layout 1             | `00e56283f494`  |
| 1064   | Layout 1             | `00e56283f494`  |
| 1058   | Layout 1             | `00e56283f494`  |
| 1051   | Layout 1             | `00e56283f494`  |
| 1044   | Layout 1             | `00e56283f494`  |
| 1036   | Layout 1             | `00e56283f494`  |
| 1026   | Layout 1             | `00e56283f494`  |
| 1016   | Layout 1             | `00e56283f494`  |
| 1009   | Layout 1             | `00e56283f494`  |
| 1005   | Layout 1             | `00e56283f494`  |
| 1000   | Layout 1             | `00e56283f494`  |
| 998    | Layout 1             | `00e56283f494`  |
| 990    | Layout 1             | `00e56283f494`  |
| 979    | Layout 1             | `00e56283f494`  |
| 972    | Layout 1             | `00e56283f494`  |
| 963    | Layout 1             | `00e56283f494`  |
| 955    | Layout 1             | `00e56283f494`  |
| 946    | Layout 1             | `00e56283f494`  |
| 938    | Layout 1             | `00e56283f494`  |
| 927    | Layout 1             | `00e56283f494`  |
| 911    | Layout 1             | `00e56283f494`  |
| 904    | Layout 1             | `00e56283f494`  |
| 899    | Layout 1             | `00e56283f494`  |
| 894    | Layout 1             | `00e56283f494`  |
| 885    | Layout 1             | `00e56283f494`  |
| 879    | Layout 1             | `00e56283f494`  |
| 872    | Layout 1             | `00e56283f494`  |
| 864    | Layout 1             | `00e56283f494`  |
| 855    | Layout 1             | `00e56283f494`  |
| 853    | Layout 1             | `00e56283f494`  |
| 845    | Layout 1             | `00e56283f494`  |
| 837    | No file              | `00e56283f494`  |
| 829    | No file              | `00e56283f494`  |
| 822    | No file              | `00e56283f494`  |
| 814    | No file              | `00e56283f494`  |
| 805    | No file              | `00e56283f494`  |
| 794    | No documented layout | `00e56283f494`  |
| 787    | No documented layout | `00e56283f494`  |
| 780    | No documented layout | `00e56283f494`  |
| 771    | No documented layout | `00e56283f494`  |
| 760    | No documented layout | `00e56283f494`  |
| 748    | No documented layout | `00e56283f494`  |
| 741    | No documented layout | `00e56283f494`  |
| 736    | No documented layout | `00e56283f494`  |
| 731    | No documented layout | `00e56283f494`  |
| 723    | No documented layout | `00e56283f494`  |
| 711    | No documented layout | `00e56283f494`  |
| 707    | No documented layout | `00e56283f494`  |
| 697    | No documented layout | `00e56283f494`  |
| 689    | No documented layout | `00e56283f494`  |
| 683    | No documented layout | `00e56283f494`  |
| 678    | No documented layout | `00e56283f494`  |
| 670    | No documented layout | `00e56283f494`  |
| 661    | No documented layout | `00e56283f494`  |
| 656    | No documented layout | `00e56283f494`  |
| 652    | No documented layout | `00e56283f494`  |
| 643    | No documented layout | `00e56283f494`  |
| 637    | No documented layout | `00e56283f494`  |
| 630    | No documented layout | `00e56283f494`  |
| 627    | No documented layout | `00e56283f494`  |
| 621    | No documented layout | `00e56283f494`  |
| 617    | No documented layout | `00e56283f494`  |
| 615    | No documented layout | `00e56283f494`  |
| 606    | No documented layout | `00e56283f494`  |
| 599    | No documented layout | `00e56283f494`  |
| 592    | No documented layout | `00e56283f494`  |
| 586    | No documented layout | `00e56283f494`  |
| 577    | No documented layout | `00e56283f494`  |
| 569    | No documented layout | `00e56283f494`  |
| 561    | No documented layout | `00e56283f494`  |
| 554    | No documented layout | `00e56283f494`  |
| 542    | No documented layout | `00e56283f494`  |
| 532    | No documented layout | `00e56283f494`  |
| 531    | No documented layout | `00e56283f494`  |
| 526    | No documented layout | `00e56283f494`  |
| 521    | No documented layout | `00e56283f494`  |
| 517    | No documented layout | `00e56283f494`  |
| 510    | No documented layout | `00e56283f494`  |
| 508    | No documented layout | `00e56283f494`  |
| 504    | No documented layout | `00e56283f494`  |
| 497    | No documented layout | `00e56283f494`  |
| 491    | No documented layout | `00e56283f494`  |
| 485    | No documented layout | `00e56283f494`  |
| 478    | No documented layout | `00e56283f494`  |
| 472    | No documented layout | `00e56283f494`  |
| 466    | No documented layout | `00e56283f494`  |
| 457    | No documented layout | `00e56283f494`  |
| 452    | No documented layout | `00e56283f494`  |
| 449    | No documented layout | `00e56283f494`  |
| 435    | No documented layout | `00e56283f494`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                              |
| ---------------------------- | -------- | --------------------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so an NPC key without a row shows as plain text   |
| `languagedata_en.loc`        | Optional | NPC names (type 6), quest titles (type 18), knowledge names (type 34) and dialog names (type 38) |

All multi-byte values are little-endian.

## Layout 2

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

### Info (variable: 26 bytes + quest group or dialog index)

| Offset             | Type                   | Field               | Notes                                                                                   |
| ------------------ | ---------------------- | ------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`            | u32                    | character_key       | Equals the row's `character_key` on every entry                                         |
| `+0x04`            | i32                    | intimacy            | Amity value the entry compares against, `0` to `2000` on client 3482; the window shows it out of 1,000 |
| `+0x08`            | u32                    | type_index          | `CppEnums.IntimacyInformationTypeInfo`; see Type Index                                  |
| `+0x0C`            | u32                    | operator_type       | `CppEnums.DlgCommonConditionOperatorType`: `0` Equal, `1` Large (▲), `2` Small (▼)      |
| `+0x10`            | u32                    | knowledge_key       | `mentalcard.dbss` knowledge key on type `3` (Knowledge), `0` on the others              |
| `+0x14`            | u16 if type_index = 0  | quest_group         | Quest group of the quest (`getQuestNo()._group`)                                        |
| `quest_group+0x00` | u16 if type_index != 0 | dialog_index        | The NPC's dialog index on types `3` and `4` (`getDialogIndex()`), `0` on type `1`       |
| `dialog_index+0x00` | u16                   | quest_id            | Quest number in its group on type `0`; `0` on the others                                |
| `dialog_index+0x02` | u32                   | unknown_quest_id_02 | `0` on type `0`; see Open Questions                                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 1

`character_key` is a u16 in the Row and in the Info.

### Row (variable: 6 bytes + entries)

| Offset  | Type             | Field         | Notes                                                                           |
| ------- | ---------------- | ------------- | ------------------------------------------------------------------------------- |
| `+0x00` | u16              | character_key | |
| `+0x02` | u32              | info_count | |
| `+0x06` | Info[info_count] | infos | |

### Info (variable: 24 bytes + quest group or dialog index)

| Offset             | Type                   | Field               | Notes                                                                                   |
| ------------------ | ---------------------- | ------------------- | --------------------------------------------------------------------------------------- |
| `+0x00`            | u16                    | character_key | |
| `+0x02`            | i32                    | intimacy | |
| `+0x06`            | u32                    | type_index | |
| `+0x0A`            | u32                    | operator_type | |
| `+0x0E`            | u32                    | knowledge_key | |
| `+0x12`            | u16 if type_index = 0  | quest_group | |
| `quest_group+0x00` | u16 if type_index != 0 | dialog_index | |
| `dialog_index+0x00` | u16                   | quest_id | |
| `dialog_index+0x02` | u32                   | unknown_quest_id_02 | |

## Type Index

`CppEnums.IntimacyInformationTypeInfo` of the client 3482 Lua
(`global_define_cpp_enum.luac`). Entries on client 3482 in the last column.

| Value | Name      | What the entry links             | Entries (client 3482) |
| ----- | --------- | -------------------------------- | --------------------- |
| 0     | Quest     | `quest_group`, `quest_id`        | 145                   |
| 1     | Shop      | Nothing; `unknown_quest_id_02`   | 175                   |
| 2     | Buff      |                                  | 0                     |
| 3     | Knowledge | `knowledge_key`, `dialog_index`  | 363                   |
| 4     | Talk      | `dialog_index`                   | 82                    |
| 5     | Item      |                                  | 0                     |

## Field Names

No sheet of a private server's `DataSheets.bexcel` on client 1784 holds
these rows; `DataSheet_IntimacyDataTable.xlsm` holds the NPC to NPC amity
table instead. The 2016 `gc::IntimacyInformation` holds `_characterKey`,
`_intimacy`, `_typeIndex` (`gc::IntimacyInformationTypeInfo`),
`_operatorType` (`gc::DlgCommonCondition::OperatorType`), `_typeDescription`
and a condition list pointer, in that order. The names after
`operator_type` follow the client 3482 Lua getters and the data:

| Field          | Evidence (client 3482)                                                                 |
| -------------- | -------------------------------------------------------------------------------------- |
| knowledge_key  | 363 of 363 type `3` entries have a LOC type 34 knowledge name (`3001` Velia)           |
| quest_group, quest_id | 145 of 145 type `0` entries have a LOC type 18 quest title                      |
| dialog_index   | 445 of 445 type `3` and `4` entries name a dialog with a LOC type 38 dialog name, keyed `(character_key, dialog_index)`; the Lua skips a knowledge entry whose `getDialogIndex()` is not the open dialog's |

## Notes

- Every entry of client 3482 has `knowledge_key` `0` unless its type is
  `3`, and `quest_id` `0` unless its type is `0`.
- The window marks a knowledge entry as learned or not from
  `ToClinet_getMentalCardStaticStatus(getMentalCardKeyRaw()):isHasCard()`
  (the Lua spells the function `ToClinet`).
- The `CppEnums.IntimacyInformationTypeInfo` values `2` (Buff) and `5`
  (Item) have no entry on client 3482.

## Open Questions

### What the Last Field Holds

`unknown_quest_id_02` is `0` on every quest entry. On shop entries it is
`0`, `1`, `2`, `3` or `0xFFFFFFFF` (3, 61, 46, 31 and 34 entries on client
3482), on knowledge entries `0` to `281` and rising within an NPC (Igor
Bartali `162` to `166`), on talk entries `0` to `75`. The 2016 struct stored a
`_typeDescription` string here; the window's description text
(`getTypeDescription()`) may come from a string this value selects, but no
LOC type keyed by NPC and this value holds it on client 3482.
