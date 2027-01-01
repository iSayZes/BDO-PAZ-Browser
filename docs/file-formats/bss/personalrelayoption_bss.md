# `personalrelayoption.bss` Format

## Purpose

The personal relay fields, the mirror fields of
`__eMirrorFieldContentsKey_PersonalRelayField` in the client Lua. One row
per field: its Korean name in the string table, three points, two times,
the NPC and monster character keys, two item IDs and unnamed counts. On client 3474 the
file has 2 rows, 금돼지굴 (Golden Pig Cave) with Golden Pig and 금돼지굴(일반)
(Golden Pig Cave, normal) with Golden Pigs, both with the NPC Munsik
(title Golden Pig Cave Subjugation).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                      | Bytes | Records | Row bytes |
| ------ | -------------- | ------------------------- | ----- | ------- | --------- |
| 2      | 3561 and later | `personalrelayoption.bss` | 258   | 2 Row   | 102       |
| 1      | 2811 to 3537   | `personalrelayoption.bss` | 250   | 2 Row   | 98        |

| Layout | File                      | Known        | Unknown       |
| ------ | ------------------------- | ------------ | ------------- |
| 2      | `personalrelayoption.bss` | 94 B (36.4%) | 164 B (63.6%) |
| 1      | `personalrelayoption.bss` | 86 B (34.4%) | 164 B (65.6%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `a597988e3720`  |
| 3561   | Layout 2 | `a597988e3720`  |
| 3537   | Layout 1 | `a597988e3720`  |
| 3483   | Layout 1 | `a597988e3720`  |
| 3482   | Layout 1 | `a597988e3720`  |
| 3474   | Layout 1 | `a597988e3720`  |
| 3473   | Layout 1 | `a597988e3720`  |
| 3464   | Layout 1 | `a597988e3720`  |
| 3458   | Layout 1 | `a597988e3720`  |
| 3454   | Layout 1 | `a597988e3720`  |
| 3444   | Layout 1 | `a597988e3720`  |
| 3435   | Layout 1 | `a597988e3720`  |
| 3426   | Layout 1 | `a597988e3720`  |
| 3418   | Layout 1 | `a597988e3720`  |
| 3412   | Layout 1 | `a597988e3720`  |
| 3402   | Layout 1 | `a597988e3720`  |
| 3396   | Layout 1 | `a597988e3720`  |
| 3387   | Layout 1 | `a597988e3720`  |
| 3381   | Layout 1 | `a597988e3720`  |
| 3373   | Layout 1 | `a597988e3720`  |
| 3364   | Layout 1 | `a597988e3720`  |
| 3356   | Layout 1 | `a597988e3720`  |
| 3349   | Layout 1 | `a597988e3720`  |
| 3342   | Layout 1 | `a597988e3720`  |
| 3335   | Layout 1 | `a597988e3720`  |
| 3326   | Layout 1 | `a597988e3720`  |
| 3321   | Layout 1 | `a597988e3720`  |
| 3314   | Layout 1 | `a597988e3720`  |
| 3303   | Layout 1 | `a597988e3720`  |
| 3302   | Layout 1 | `a597988e3720`  |
| 3293   | Layout 1 | `a597988e3720`  |
| 3283   | Layout 1 | `a597988e3720`  |
| 3275   | Layout 1 | `a597988e3720`  |
| 3267   | Layout 1 | `a597988e3720`  |
| 3258   | Layout 1 | `a597988e3720`  |
| 3251   | Layout 1 | `a597988e3720`  |
| 3242   | Layout 1 | `a597988e3720`  |
| 3235   | Layout 1 | `a597988e3720`  |
| 3229   | Layout 1 | `a597988e3720`  |
| 3212   | Layout 1 | `a597988e3720`  |
| 3203   | Layout 1 | `a597988e3720`  |
| 3193   | Layout 1 | `a597988e3720`  |
| 3186   | Layout 1 | `a597988e3720`  |
| 3177   | Layout 1 | `a597988e3720`  |
| 3169   | Layout 1 | `a597988e3720`  |
| 3158   | Layout 1 | `a597988e3720`  |
| 3151   | Layout 1 | `a597988e3720`  |
| 3144   | Layout 1 | `a597988e3720`  |
| 3133   | Layout 1 | `a597988e3720`  |
| 3125   | Layout 1 | `a597988e3720`  |
| 3118   | Layout 1 | `a597988e3720`  |
| 3111   | Layout 1 | `a597988e3720`  |
| 3103   | Layout 1 | `a597988e3720`  |
| 3095   | Layout 1 | `a597988e3720`  |
| 3086   | Layout 1 | `a597988e3720`  |
| 3072   | Layout 1 | `a597988e3720`  |
| 3062   | Layout 1 | `a597988e3720`  |
| 3052   | Layout 1 | `a597988e3720`  |
| 3045   | Layout 1 | `a597988e3720`  |
| 3037   | Layout 1 | `a597988e3720`  |
| 3030   | Layout 1 | `a597988e3720`  |
| 3021   | Layout 1 | `a597988e3720`  |
| 3012   | Layout 1 | `a597988e3720`  |
| 3002   | Layout 1 | `a597988e3720`  |
| 2995   | Layout 1 | `a597988e3720`  |
| 2987   | Layout 1 | `a597988e3720`  |
| 2978   | Layout 1 | `a597988e3720`  |
| 2970   | Layout 1 | `a597988e3720`  |
| 2959   | Layout 1 | `a597988e3720`  |
| 2951   | Layout 1 | `a597988e3720`  |
| 2942   | Layout 1 | `a597988e3720`  |
| 2935   | Layout 1 | `a597988e3720`  |
| 2932   | Layout 1 | `a597988e3720`  |
| 2923   | Layout 1 | `a597988e3720`  |
| 2919   | Layout 1 | `a597988e3720`  |
| 2907   | Layout 1 | `a597988e3720`  |
| 2900   | Layout 1 | `a597988e3720`  |
| 2891   | Layout 1 | `a597988e3720`  |
| 2882   | Layout 1 | `a597988e3720`  |
| 2872   | Layout 1 | `a597988e3720`  |
| 2863   | Layout 1 | `a597988e3720`  |
| 2855   | Layout 1 | `a597988e3720`  |
| 2849   | Layout 1 | `a597988e3720`  |
| 2844   | Layout 1 | `a597988e3720`  |
| 2834   | Layout 1 | `a597988e3720`  |
| 2825   | Layout 1 | `a597988e3720`  |
| 2819   | Layout 1 | `a597988e3720`  |
| 2811   | Layout 1 | `a597988e3720`  |
| 2803   | No file  | `a597988e3720`  |
| 2794   | No file  | `a597988e3720`  |
| 2783   | No file  | `a597988e3720`  |
| 2774   | No file  | `a597988e3720`  |
| 2765   | No file  | `a597988e3720`  |
| 2756   | No file  | `a597988e3720`  |
| 2750   | No file  | `a597988e3720`  |
| 2743   | No file  | `a597988e3720`  |
| 2736   | No file  | `a597988e3720`  |
| 2726   | No file  | `a597988e3720`  |
| 2717   | No file  | `a597988e3720`  |
| 2709   | No file  | `a597988e3720`  |
| 2703   | No file  | `a597988e3720`  |
| 2695   | No file  | `a597988e3720`  |
| 2684   | No file  | `a597988e3720`  |
| 2672   | No file  | `a597988e3720`  |
| 2665   | No file  | `a597988e3720`  |
| 2657   | No file  | `a597988e3720`  |
| 2649   | No file  | `a597988e3720`  |
| 2644   | No file  | `a597988e3720`  |
| 2637   | No file  | `a597988e3720`  |
| 2629   | No file  | `a597988e3720`  |
| 2619   | No file  | `a597988e3720`  |
| 2612   | No file  | `a597988e3720`  |
| 2606   | No file  | `a597988e3720`  |
| 2602   | No file  | `a597988e3720`  |
| 2601   | No file  | `a597988e3720`  |
| 2592   | No file  | `a597988e3720`  |
| 2583   | No file  | `a597988e3720`  |
| 2575   | No file  | `a597988e3720`  |
| 2567   | No file  | `a597988e3720`  |
| 2560   | No file  | `a597988e3720`  |
| 2553   | No file  | `a597988e3720`  |
| 2545   | No file  | `a597988e3720`  |
| 2538   | No file  | `a597988e3720`  |
| 2529   | No file  | `a597988e3720`  |
| 2519   | No file  | `a597988e3720`  |
| 2513   | No file  | `a597988e3720`  |
| 2510   | No file  | `a597988e3720`  |
| 2507   | No file  | `a597988e3720`  |
| 2503   | No file  | `a597988e3720`  |
| 2498   | No file  | `a597988e3720`  |
| 2492   | No file  | `a597988e3720`  |
| 2487   | No file  | `a597988e3720`  |
| 2480   | No file  | `a597988e3720`  |
| 2474   | No file  | `a597988e3720`  |
| 2468   | No file  | `a597988e3720`  |
| 2460   | No file  | `a597988e3720`  |
| 2453   | No file  | `a597988e3720`  |
| 2444   | No file  | `a597988e3720`  |
| 2438   | No file  | `a597988e3720`  |
| 2434   | No file  | `a597988e3720`  |
| 2429   | No file  | `a597988e3720`  |
| 2421   | No file  | `a597988e3720`  |
| 2414   | No file  | `a597988e3720`  |
| 2407   | No file  | `a597988e3720`  |
| 2401   | No file  | `a597988e3720`  |
| 2397   | No file  | `a597988e3720`  |
| 2393   | No file  | `a597988e3720`  |
| 2384   | No file  | `a597988e3720`  |
| 2378   | No file  | `a597988e3720`  |
| 2372   | No file  | `a597988e3720`  |
| 2358   | No file  | `a597988e3720`  |
| 2352   | No file  | `a597988e3720`  |
| 2347   | No file  | `a597988e3720`  |
| 2343   | No file  | `a597988e3720`  |
| 2335   | No file  | `a597988e3720`  |
| 2327   | No file  | `a597988e3720`  |
| 2324   | No file  | `a597988e3720`  |
| 2319   | No file  | `a597988e3720`  |
| 2313   | No file  | `a597988e3720`  |
| 2308   | No file  | `a597988e3720`  |
| 2302   | No file  | `a597988e3720`  |
| 2295   | No file  | `a597988e3720`  |
| 2290   | No file  | `a597988e3720`  |
| 2284   | No file  | `a597988e3720`  |
| 2276   | No file  | `a597988e3720`  |
| 2269   | No file  | `a597988e3720`  |
| 2259   | No file  | `a597988e3720`  |
| 2250   | No file  | `a597988e3720`  |
| 2243   | No file  | `a597988e3720`  |
| 2235   | No file  | `a597988e3720`  |
| 2229   | No file  | `a597988e3720`  |
| 2224   | No file  | `a597988e3720`  |
| 2218   | No file  | `a597988e3720`  |
| 2215   | No file  | `a597988e3720`  |
| 2207   | No file  | `a597988e3720`  |
| 2203   | No file  | `a597988e3720`  |
| 2196   | No file  | `a597988e3720`  |
| 2192   | No file  | `a597988e3720`  |
| 2189   | No file  | `a597988e3720`  |
| 2183   | No file  | `a597988e3720`  |
| 2179   | No file  | `a597988e3720`  |
| 2171   | No file  | `a597988e3720`  |
| 2163   | No file  | `a597988e3720`  |
| 2156   | No file  | `a597988e3720`  |
| 2151   | No file  | `a597988e3720`  |
| 2147   | No file  | `a597988e3720`  |
| 2142   | No file  | `a597988e3720`  |
| 2138   | No file  | `a597988e3720`  |
| 2134   | No file  | `a597988e3720`  |
| 2130   | No file  | `a597988e3720`  |
| 2122   | No file  | `a597988e3720`  |
| 2107   | No file  | `a597988e3720`  |
| 2098   | No file  | `a597988e3720`  |
| 2089   | No file  | `a597988e3720`  |
| 2081   | No file  | `a597988e3720`  |
| 2073   | No file  | `a597988e3720`  |
| 2067   | No file  | `a597988e3720`  |
| 2063   | No file  | `a597988e3720`  |
| 2059   | No file  | `a597988e3720`  |
| 2052   | No file  | `a597988e3720`  |
| 2044   | No file  | `a597988e3720`  |
| 2039   | No file  | `a597988e3720`  |
| 2032   | No file  | `a597988e3720`  |
| 2025   | No file  | `a597988e3720`  |
| 2011   | No file  | `a597988e3720`  |
| 2005   | No file  | `a597988e3720`  |
| 2000   | No file  | `a597988e3720`  |
| 1996   | No file  | `a597988e3720`  |
| 1991   | No file  | `a597988e3720`  |
| 1985   | No file  | `a597988e3720`  |
| 1980   | No file  | `a597988e3720`  |
| 1969   | No file  | `a597988e3720`  |
| 1964   | No file  | `a597988e3720`  |
| 1958   | No file  | `a597988e3720`  |
| 1950   | No file  | `a597988e3720`  |
| 1945   | No file  | `a597988e3720`  |
| 1937   | No file  | `a597988e3720`  |
| 1933   | No file  | `a597988e3720`  |
| 1927   | No file  | `a597988e3720`  |
| 1921   | No file  | `a597988e3720`  |
| 1914   | No file  | `a597988e3720`  |
| 1908   | No file  | `a597988e3720`  |
| 1897   | No file  | `a597988e3720`  |
| 1892   | No file  | `a597988e3720`  |
| 1886   | No file  | `a597988e3720`  |
| 1881   | No file  | `a597988e3720`  |
| 1871   | No file  | `a597988e3720`  |
| 1866   | No file  | `a597988e3720`  |
| 1862   | No file  | `a597988e3720`  |
| 1854   | No file  | `a597988e3720`  |
| 1846   | No file  | `a597988e3720`  |
| 1838   | No file  | `a597988e3720`  |
| 1832   | No file  | `a597988e3720`  |
| 1826   | No file  | `a597988e3720`  |
| 1822   | No file  | `a597988e3720`  |
| 1818   | No file  | `a597988e3720`  |
| 1804   | No file  | `a597988e3720`  |
| 1794   | No file  | `a597988e3720`  |
| 1790   | No file  | `a597988e3720`  |
| 1784   | No file  | `a597988e3720`  |
| 1774   | No file  | `a597988e3720`  |
| 1771   | No file  | `a597988e3720`  |
| 1762   | No file  | `a597988e3720`  |
| 1759   | No file  | `a597988e3720`  |
| 1754   | No file  | `a597988e3720`  |
| 1749   | No file  | `a597988e3720`  |
| 1743   | No file  | `a597988e3720`  |
| 1737   | No file  | `a597988e3720`  |
| 1731   | No file  | `a597988e3720`  |
| 1725   | No file  | `a597988e3720`  |
| 1717   | No file  | `a597988e3720`  |
| 1710   | No file  | `a597988e3720`  |
| 1704   | No file  | `a597988e3720`  |
| 1698   | No file  | `a597988e3720`  |
| 1690   | No file  | `a597988e3720`  |
| 1685   | No file  | `a597988e3720`  |
| 1680   | No file  | `a597988e3720`  |
| 1674   | No file  | `a597988e3720`  |
| 1668   | No file  | `a597988e3720`  |
| 1659   | No file  | `a597988e3720`  |
| 1649   | No file  | `a597988e3720`  |
| 1642   | No file  | `a597988e3720`  |
| 1636   | No file  | `a597988e3720`  |
| 1628   | No file  | `a597988e3720`  |
| 1622   | No file  | `a597988e3720`  |
| 1614   | No file  | `a597988e3720`  |
| 1608   | No file  | `a597988e3720`  |
| 1602   | No file  | `a597988e3720`  |
| 1598   | No file  | `a597988e3720`  |
| 1594   | No file  | `a597988e3720`  |
| 1590   | No file  | `a597988e3720`  |
| 1587   | No file  | `a597988e3720`  |
| 1584   | No file  | `a597988e3720`  |
| 1579   | No file  | `a597988e3720`  |
| 1572   | No file  | `a597988e3720`  |
| 1565   | No file  | `a597988e3720`  |
| 1559   | No file  | `a597988e3720`  |
| 1554   | No file  | `a597988e3720`  |
| 1547   | No file  | `a597988e3720`  |
| 1537   | No file  | `a597988e3720`  |
| 1529   | No file  | `a597988e3720`  |
| 1524   | No file  | `a597988e3720`  |
| 1519   | No file  | `a597988e3720`  |
| 1509   | No file  | `a597988e3720`  |
| 1506   | No file  | `a597988e3720`  |
| 1504   | No file  | `a597988e3720`  |
| 1500   | No file  | `a597988e3720`  |
| 1493   | No file  | `a597988e3720`  |
| 1489   | No file  | `a597988e3720`  |
| 1485   | No file  | `a597988e3720`  |
| 1481   | No file  | `a597988e3720`  |
| 1474   | No file  | `a597988e3720`  |
| 1466   | No file  | `a597988e3720`  |
| 1462   | No file  | `a597988e3720`  |
| 1459   | No file  | `a597988e3720`  |
| 1453   | No file  | `a597988e3720`  |
| 1450   | No file  | `a597988e3720`  |
| 1445   | No file  | `a597988e3720`  |
| 1439   | No file  | `a597988e3720`  |
| 1433   | No file  | `a597988e3720`  |
| 1430   | No file  | `a597988e3720`  |
| 1426   | No file  | `a597988e3720`  |
| 1421   | No file  | `a597988e3720`  |
| 1417   | No file  | `a597988e3720`  |
| 1416   | No file  | `a597988e3720`  |
| 1409   | No file  | `a597988e3720`  |
| 1405   | No file  | `a597988e3720`  |
| 1401   | No file  | `a597988e3720`  |
| 1396   | No file  | `a597988e3720`  |
| 1391   | No file  | `a597988e3720`  |
| 1390   | No file  | `a597988e3720`  |
| 1386   | No file  | `a597988e3720`  |
| 1381   | No file  | `a597988e3720`  |
| 1379   | No file  | `a597988e3720`  |
| 1372   | No file  | `a597988e3720`  |
| 1366   | No file  | `a597988e3720`  |
| 1364   | No file  | `a597988e3720`  |
| 1363   | No file  | `a597988e3720`  |
| 1360   | No file  | `a597988e3720`  |
| 1358   | No file  | `a597988e3720`  |
| 1355   | No file  | `a597988e3720`  |
| 1351   | No file  | `a597988e3720`  |
| 1348   | No file  | `a597988e3720`  |
| 1346   | No file  | `a597988e3720`  |
| 1341   | No file  | `a597988e3720`  |
| 1340   | No file  | `a597988e3720`  |
| 1338   | No file  | `a597988e3720`  |
| 1335   | No file  | `a597988e3720`  |
| 1333   | No file  | `a597988e3720`  |
| 1329   | No file  | `a597988e3720`  |
| 1327   | No file  | `a597988e3720`  |
| 1324   | No file  | `a597988e3720`  |
| 1321   | No file  | `a597988e3720`  |
| 1319   | No file  | `a597988e3720`  |
| 1318   | No file  | `a597988e3720`  |
| 1316   | No file  | `a597988e3720`  |
| 1313   | No file  | `a597988e3720`  |
| 1311   | No file  | `a597988e3720`  |
| 1309   | No file  | `a597988e3720`  |
| 1304   | No file  | `a597988e3720`  |
| 1292   | No file  | `a597988e3720`  |
| 1286   | No file  | `a597988e3720`  |
| 1280   | No file  | `a597988e3720`  |
| 1276   | No file  | `a597988e3720`  |
| 1267   | No file  | `a597988e3720`  |
| 1261   | No file  | `a597988e3720`  |
| 1256   | No file  | `a597988e3720`  |
| 1250   | No file  | `a597988e3720`  |
| 1246   | No file  | `a597988e3720`  |
| 1239   | No file  | `a597988e3720`  |
| 1230   | No file  | `a597988e3720`  |
| 1226   | No file  | `a597988e3720`  |
| 1220   | No file  | `a597988e3720`  |
| 1217   | No file  | `a597988e3720`  |
| 1211   | No file  | `a597988e3720`  |
| 1210   | No file  | `a597988e3720`  |
| 1208   | No file  | `a597988e3720`  |
| 1203   | No file  | `a597988e3720`  |
| 1197   | No file  | `a597988e3720`  |
| 1194   | No file  | `a597988e3720`  |
| 1192   | No file  | `a597988e3720`  |
| 1187   | No file  | `a597988e3720`  |
| 1183   | No file  | `a597988e3720`  |
| 1177   | No file  | `a597988e3720`  |
| 1173   | No file  | `a597988e3720`  |
| 1167   | No file  | `a597988e3720`  |
| 1164   | No file  | `a597988e3720`  |
| 1156   | No file  | `a597988e3720`  |
| 1149   | No file  | `a597988e3720`  |
| 1144   | No file  | `a597988e3720`  |
| 1137   | No file  | `a597988e3720`  |
| 1132   | No file  | `a597988e3720`  |
| 1127   | No file  | `a597988e3720`  |
| 1122   | No file  | `a597988e3720`  |
| 1118   | No file  | `a597988e3720`  |
| 1114   | No file  | `a597988e3720`  |
| 1109   | No file  | `a597988e3720`  |
| 1102   | No file  | `a597988e3720`  |
| 1096   | No file  | `a597988e3720`  |
| 1088   | No file  | `a597988e3720`  |
| 1081   | No file  | `a597988e3720`  |
| 1076   | No file  | `a597988e3720`  |
| 1069   | No file  | `a597988e3720`  |
| 1064   | No file  | `a597988e3720`  |
| 1058   | No file  | `a597988e3720`  |
| 1051   | No file  | `a597988e3720`  |
| 1044   | No file  | `a597988e3720`  |
| 1036   | No file  | `a597988e3720`  |
| 1026   | No file  | `a597988e3720`  |
| 1016   | No file  | `a597988e3720`  |
| 1009   | No file  | `a597988e3720`  |
| 1005   | No file  | `a597988e3720`  |
| 1000   | No file  | `a597988e3720`  |
| 998    | No file  | `a597988e3720`  |
| 990    | No file  | `a597988e3720`  |
| 979    | No file  | `a597988e3720`  |
| 972    | No file  | `a597988e3720`  |
| 963    | No file  | `a597988e3720`  |
| 955    | No file  | `a597988e3720`  |
| 946    | No file  | `a597988e3720`  |
| 938    | No file  | `a597988e3720`  |
| 927    | No file  | `a597988e3720`  |
| 911    | No file  | `a597988e3720`  |
| 904    | No file  | `a597988e3720`  |
| 899    | No file  | `a597988e3720`  |
| 894    | No file  | `a597988e3720`  |
| 885    | No file  | `a597988e3720`  |
| 879    | No file  | `a597988e3720`  |
| 872    | No file  | `a597988e3720`  |
| 864    | No file  | `a597988e3720`  |
| 855    | No file  | `a597988e3720`  |
| 853    | No file  | `a597988e3720`  |
| 845    | No file  | `a597988e3720`  |
| 837    | No file  | `a597988e3720`  |
| 829    | No file  | `a597988e3720`  |
| 822    | No file  | `a597988e3720`  |
| 814    | No file  | `a597988e3720`  |
| 805    | No file  | `a597988e3720`  |
| 794    | No file  | `a597988e3720`  |
| 787    | No file  | `a597988e3720`  |
| 780    | No file  | `a597988e3720`  |
| 771    | No file  | `a597988e3720`  |
| 760    | No file  | `a597988e3720`  |
| 748    | No file  | `a597988e3720`  |
| 741    | No file  | `a597988e3720`  |
| 736    | No file  | `a597988e3720`  |
| 731    | No file  | `a597988e3720`  |
| 723    | No file  | `a597988e3720`  |
| 711    | No file  | `a597988e3720`  |
| 707    | No file  | `a597988e3720`  |
| 697    | No file  | `a597988e3720`  |
| 689    | No file  | `a597988e3720`  |
| 683    | No file  | `a597988e3720`  |
| 678    | No file  | `a597988e3720`  |
| 670    | No file  | `a597988e3720`  |
| 661    | No file  | `a597988e3720`  |
| 656    | No file  | `a597988e3720`  |
| 652    | No file  | `a597988e3720`  |
| 643    | No file  | `a597988e3720`  |
| 637    | No file  | `a597988e3720`  |
| 630    | No file  | `a597988e3720`  |
| 627    | No file  | `a597988e3720`  |
| 621    | No file  | `a597988e3720`  |
| 617    | No file  | `a597988e3720`  |
| 615    | No file  | `a597988e3720`  |
| 606    | No file  | `a597988e3720`  |
| 599    | No file  | `a597988e3720`  |
| 592    | No file  | `a597988e3720`  |
| 586    | No file  | `a597988e3720`  |
| 577    | No file  | `a597988e3720`  |
| 569    | No file  | `a597988e3720`  |
| 561    | No file  | `a597988e3720`  |
| 554    | No file  | `a597988e3720`  |
| 542    | No file  | `a597988e3720`  |
| 532    | No file  | `a597988e3720`  |
| 531    | No file  | `a597988e3720`  |
| 526    | No file  | `a597988e3720`  |
| 521    | No file  | `a597988e3720`  |
| 517    | No file  | `a597988e3720`  |
| 510    | No file  | `a597988e3720`  |
| 508    | No file  | `a597988e3720`  |
| 504    | No file  | `a597988e3720`  |
| 497    | No file  | `a597988e3720`  |
| 491    | No file  | `a597988e3720`  |
| 485    | No file  | `a597988e3720`  |
| 478    | No file  | `a597988e3720`  |
| 472    | No file  | `a597988e3720`  |
| 466    | No file  | `a597988e3720`  |
| 457    | No file  | `a597988e3720`  |
| 452    | No file  | `a597988e3720`  |
| 449    | No file  | `a597988e3720`  |
| 435    | No file  | `a597988e3720`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                        |
| --------------------- | -------- | --------------------------- |
| `languagedata_en.loc` | Optional | Character names, LOC type 6; item names, LOC type 0 |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys `npc_character_key` and
`monster_character_key` to u32. The hex in an `unknown_<hex>` name is the offset
in Layout 1.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row; byte-packed                          |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (102 bytes)

| Offset  | Type | Field                 | Notes                                                                           |
| ------- | ---- | --------------------- | ------------------------------------------------------------------------------- |
| `+0x00` | u32  | name_ref              | String table index of the field's Korean name (`name_kr`)                       |
| `+0x04` | f32  | unknown_04            | `-1171716.125` on both rows (client 3474); with `unknown_08` and `unknown_0c` one x, y, z point |
| `+0x08` | f32  | unknown_08            | `3134.306` on both rows                                                         |
| `+0x0C` | f32  | unknown_0c            | `1172652.125` on both rows                                                      |
| `+0x10` | f32  | unknown_10            | `-1163441` on both rows; with `unknown_14` and `unknown_18` a second point      |
| `+0x14` | f32  | unknown_14            | `3322` on both rows                                                             |
| `+0x18` | f32  | unknown_18            | `1169000` on both rows                                                          |
| `+0x1C` | f32  | unknown_1c            | `-1172216` on both rows; with `unknown_20` and `unknown_24` a third point       |
| `+0x20` | f32  | unknown_20            | `2934` on both rows                                                             |
| `+0x24` | f32  | unknown_24            | `1171490` on both rows                                                          |
| `+0x28` | u64  | unknown_28            | `43200000` on both rows (12 hours in milliseconds)                              |
| `+0x30` | u64  | unknown_30            | `14400000` on both rows (4 hours in milliseconds)                               |
| `+0x38` | u32  | npc_character_key     | `characterstatic.dbss` key: `62194` Munsik on both rows                          |
| `+0x3C` | u32  | monster_character_key | `characterstatic.dbss` key: `21948` Golden Pig, `24711` Golden Pigs             |
| `+0x40` | u32  | summon_item_id        | Item ID: `56336` Rare Treasures, `1` on the second row; see Field Names         |
| `+0x44` | u32  | token_item_id         | Item ID: `56335` Golden Pigs Subjugation Token, `1` on the second row           |
| `+0x48` | u32  | unknown_44            | `0` on both rows                                                                |
| `+0x4C` | u16  | unknown_48            | `0` on both rows                                                                |
| `+0x4E` | u32  | unknown_4a            | `1`, `2`                                                                        |
| `+0x52` | u32  | unknown_4e            | `1`, `0`                                                                        |
| `+0x56` | u32  | unknown_52            | `400`, `999`                                                                    |
| `+0x5A` | u32  | unknown_56            | `650`, `999`                                                                    |
| `+0x5E` | u32  | unknown_5a            | `100` on both rows                                                              |
| `+0x62` | f32  | unknown_5e            | `13000` on both rows                                                            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                 |
| ------- | ------------------ | ------------ | ----------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `2` on client 3474                 |
| `+0x04` | pstr[string_count] | strings      | Wide Korean field names, `금돼지굴`, `금돼지굴(일반)` |

## Layout 1

`npc_character_key` and `monster_character_key` are u16.

### Row (98 bytes)

| Offset  | Type | Field                 | Notes                                                                           |
| ------- | ---- | --------------------- | ------------------------------------------------------------------------------- |
| `+0x00` | u32  | name_ref | |
| `+0x04` | f32  | unknown_04 | |
| `+0x08` | f32  | unknown_08 | |
| `+0x0C` | f32  | unknown_0c | |
| `+0x10` | f32  | unknown_10 | |
| `+0x14` | f32  | unknown_14 | |
| `+0x18` | f32  | unknown_18 | |
| `+0x1C` | f32  | unknown_1c | |
| `+0x20` | f32  | unknown_20 | |
| `+0x24` | f32  | unknown_24 | |
| `+0x28` | u64  | unknown_28 | |
| `+0x30` | u64  | unknown_30 | |
| `+0x38` | u16  | npc_character_key | |
| `+0x3A` | u16  | monster_character_key | |
| `+0x3C` | u32  | summon_item_id | |
| `+0x40` | u32  | token_item_id | |
| `+0x44` | u32  | unknown_44 | |
| `+0x48` | u16  | unknown_48 | |
| `+0x4A` | u32  | unknown_4a | |
| `+0x4E` | u32  | unknown_4e | |
| `+0x52` | u32  | unknown_52 | |
| `+0x56` | u32  | unknown_56 | |
| `+0x5A` | u32  | unknown_5a | |
| `+0x5E` | f32  | unknown_5e | |

## Field Names

No sheet of the version 1784 server datasheets covers the file, which
clients 1784 to 2519 do not ship. `name_ref` points to the field name the
relay widget shows with `ToClient_GetCurrentPersonalRelayFieldName()`
(`panel_widget_personalfield_all`). `npc_character_key` and
`monster_character_key` resolve to LOC type 6 names: `62194` is Munsik with
the title Golden Pig Cave Subjugation, `21948` Golden Pig and `24711` Golden
Pigs, the monsters of the cave.

`summon_item_id` and `token_item_id` follow the LOC type 0 item names and
descriptions of the first row (client 3474), which
[bdocodex](https://bdocodex.com/us/item/56336/) shows the same: `56336`
Rare Treasures, "A magical item that summons rare treasures", used for
Golden Pig Cave Rare Treasures Summon, and `56335` Golden Pigs Subjugation
Token, "A token for clearing out the Golden Pig Cave", obtained from
Golden Pig Cave Subjugation
([bdocodex](https://bdocodex.com/us/item/56335/)). The second row, the
normal field, holds `1` in both (as an item, Silver), so what the fields
mean there is open.

## Notes

- The file is 250 bytes and the same on clients 3002, 3251 and 3474.
- The three points lie near x -1.17 million, z 1.17 million, outside the
  world map; which is the entry, the spawn or the exit is not known.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the shared layout table in `_bss/pabr_values/pvp_tables.py`:
  the Korean name, the two characters and the two items with icons.

## Open Questions

### Items of the Normal Field

What `summon_item_id` and `token_item_id` mean on the second row, the
normal field, where both are `1`. As item IDs that is Silver; it may also
mark a field without a summon item and token.

### Times and Counts

What `unknown_28` and `unknown_30` (12 and 4 hours as milliseconds) and
`unknown_4a` to `unknown_5e` hold. The second row, the normal field, has
`999` where the first has `400` and `650`, which fits a cap that the normal
field does not apply.
