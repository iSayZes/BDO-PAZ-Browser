# `employeejobslotstaticstatus.bss` Format

## Purpose

Sailor preset job slots per ship: for each ship character eight slot
counts, one per preset job of the Sailor Preset window (the
`__eEmployeePresetJob_*` jobs `ViceCaptain`, `Sail`, `Helmsman`,
`CannonSlot`, `Deck`, `Cook`, `Cabin` and `Fishing`; their order in the
row is an open question). After the ships follows a table of 41 entries, keys `0` to
`40`, with values `1` to `8`. On client 3482 the file lists 15 ships, from
the Epheria Sailboat to the four Epheria Carrack types.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes | Records          | Row bytes |
| ------ | -------------- | --------------------------------- | ----- | ---------------- | --------- |
| 2      | 3561 and later | `employeejobslotstaticstatus.bss` | 443   | 15 Row, 41 Entry | 3         |
| 1      | 2825 to 3537   | `employeejobslotstaticstatus.bss` | 413   | 15 Row, 41 Entry | 3         |

| Layout | File                              | Known         | Unknown       |
| ------ | --------------------------------- | ------------- | ------------- |
| 2      | `employeejobslotstaticstatus.bss` | 320 B (72.2%) | 123 B (27.8%) |
| 1      | `employeejobslotstaticstatus.bss` | 290 B (70.2%) | 123 B (29.8%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `226c11284139`  |
| 3561   | Layout 2 | `226c11284139`  |
| 3537   | Layout 1 | `226c11284139`  |
| 3483   | Layout 1 | `226c11284139`  |
| 3482   | Layout 1 | `226c11284139`  |
| 3474   | Layout 1 | `226c11284139`  |
| 3473   | Layout 1 | `226c11284139`  |
| 3464   | Layout 1 | `226c11284139`  |
| 3458   | Layout 1 | `226c11284139`  |
| 3454   | Layout 1 | `226c11284139`  |
| 3444   | Layout 1 | `226c11284139`  |
| 3435   | Layout 1 | `226c11284139`  |
| 3426   | Layout 1 | `226c11284139`  |
| 3418   | Layout 1 | `226c11284139`  |
| 3412   | Layout 1 | `226c11284139`  |
| 3402   | Layout 1 | `226c11284139`  |
| 3396   | Layout 1 | `226c11284139`  |
| 3387   | Layout 1 | `226c11284139`  |
| 3381   | Layout 1 | `226c11284139`  |
| 3373   | Layout 1 | `226c11284139`  |
| 3364   | Layout 1 | `226c11284139`  |
| 3356   | Layout 1 | `226c11284139`  |
| 3349   | Layout 1 | `226c11284139`  |
| 3342   | Layout 1 | `226c11284139`  |
| 3335   | Layout 1 | `226c11284139`  |
| 3326   | Layout 1 | `226c11284139`  |
| 3321   | Layout 1 | `226c11284139`  |
| 3314   | Layout 1 | `226c11284139`  |
| 3303   | Layout 1 | `226c11284139`  |
| 3302   | Layout 1 | `226c11284139`  |
| 3293   | Layout 1 | `226c11284139`  |
| 3283   | Layout 1 | `226c11284139`  |
| 3275   | Layout 1 | `226c11284139`  |
| 3267   | Layout 1 | `226c11284139`  |
| 3258   | Layout 1 | `226c11284139`  |
| 3251   | Layout 1 | `226c11284139`  |
| 3242   | Layout 1 | `226c11284139`  |
| 3235   | Layout 1 | `226c11284139`  |
| 3229   | Layout 1 | `226c11284139`  |
| 3212   | Layout 1 | `226c11284139`  |
| 3203   | Layout 1 | `226c11284139`  |
| 3193   | Layout 1 | `226c11284139`  |
| 3186   | Layout 1 | `226c11284139`  |
| 3177   | Layout 1 | `226c11284139`  |
| 3169   | Layout 1 | `226c11284139`  |
| 3158   | Layout 1 | `226c11284139`  |
| 3151   | Layout 1 | `226c11284139`  |
| 3144   | Layout 1 | `226c11284139`  |
| 3133   | Layout 1 | `226c11284139`  |
| 3125   | Layout 1 | `226c11284139`  |
| 3118   | Layout 1 | `226c11284139`  |
| 3111   | Layout 1 | `226c11284139`  |
| 3103   | Layout 1 | `226c11284139`  |
| 3095   | Layout 1 | `226c11284139`  |
| 3086   | Layout 1 | `226c11284139`  |
| 3072   | Layout 1 | `226c11284139`  |
| 3062   | Layout 1 | `226c11284139`  |
| 3052   | Layout 1 | `226c11284139`  |
| 3045   | Layout 1 | `226c11284139`  |
| 3037   | Layout 1 | `226c11284139`  |
| 3030   | Layout 1 | `226c11284139`  |
| 3021   | Layout 1 | `226c11284139`  |
| 3012   | Layout 1 | `226c11284139`  |
| 3002   | Layout 1 | `226c11284139`  |
| 2995   | Layout 1 | `226c11284139`  |
| 2987   | Layout 1 | `226c11284139`  |
| 2978   | Layout 1 | `226c11284139`  |
| 2970   | Layout 1 | `226c11284139`  |
| 2959   | Layout 1 | `226c11284139`  |
| 2951   | Layout 1 | `226c11284139`  |
| 2942   | Layout 1 | `226c11284139`  |
| 2935   | Layout 1 | `226c11284139`  |
| 2932   | Layout 1 | `226c11284139`  |
| 2923   | Layout 1 | `226c11284139`  |
| 2919   | Layout 1 | `226c11284139`  |
| 2907   | Layout 1 | `226c11284139`  |
| 2900   | Layout 1 | `226c11284139`  |
| 2891   | Layout 1 | `226c11284139`  |
| 2882   | Layout 1 | `226c11284139`  |
| 2872   | Layout 1 | `226c11284139`  |
| 2863   | Layout 1 | `226c11284139`  |
| 2855   | Layout 1 | `226c11284139`  |
| 2849   | Layout 1 | `226c11284139`  |
| 2844   | Layout 1 | `226c11284139`  |
| 2834   | Layout 1 | `226c11284139`  |
| 2825   | Layout 1 | `226c11284139`  |
| 2819   | No file  | `226c11284139`  |
| 2811   | No file  | `226c11284139`  |
| 2803   | No file  | `226c11284139`  |
| 2794   | No file  | `226c11284139`  |
| 2783   | No file  | `226c11284139`  |
| 2774   | No file  | `226c11284139`  |
| 2765   | No file  | `226c11284139`  |
| 2756   | No file  | `226c11284139`  |
| 2750   | No file  | `226c11284139`  |
| 2743   | No file  | `226c11284139`  |
| 2736   | No file  | `226c11284139`  |
| 2726   | No file  | `226c11284139`  |
| 2717   | No file  | `226c11284139`  |
| 2709   | No file  | `226c11284139`  |
| 2703   | No file  | `226c11284139`  |
| 2695   | No file  | `226c11284139`  |
| 2684   | No file  | `226c11284139`  |
| 2672   | No file  | `226c11284139`  |
| 2665   | No file  | `226c11284139`  |
| 2657   | No file  | `226c11284139`  |
| 2649   | No file  | `226c11284139`  |
| 2644   | No file  | `226c11284139`  |
| 2637   | No file  | `226c11284139`  |
| 2629   | No file  | `226c11284139`  |
| 2619   | No file  | `226c11284139`  |
| 2612   | No file  | `226c11284139`  |
| 2606   | No file  | `226c11284139`  |
| 2602   | No file  | `226c11284139`  |
| 2601   | No file  | `226c11284139`  |
| 2592   | No file  | `226c11284139`  |
| 2583   | No file  | `226c11284139`  |
| 2575   | No file  | `226c11284139`  |
| 2567   | No file  | `226c11284139`  |
| 2560   | No file  | `226c11284139`  |
| 2553   | No file  | `226c11284139`  |
| 2545   | No file  | `226c11284139`  |
| 2538   | No file  | `226c11284139`  |
| 2529   | No file  | `226c11284139`  |
| 2519   | No file  | `226c11284139`  |
| 2513   | No file  | `226c11284139`  |
| 2510   | No file  | `226c11284139`  |
| 2507   | No file  | `226c11284139`  |
| 2503   | No file  | `226c11284139`  |
| 2498   | No file  | `226c11284139`  |
| 2492   | No file  | `226c11284139`  |
| 2487   | No file  | `226c11284139`  |
| 2480   | No file  | `226c11284139`  |
| 2474   | No file  | `226c11284139`  |
| 2468   | No file  | `226c11284139`  |
| 2460   | No file  | `226c11284139`  |
| 2453   | No file  | `226c11284139`  |
| 2444   | No file  | `226c11284139`  |
| 2438   | No file  | `226c11284139`  |
| 2434   | No file  | `226c11284139`  |
| 2429   | No file  | `226c11284139`  |
| 2421   | No file  | `226c11284139`  |
| 2414   | No file  | `226c11284139`  |
| 2407   | No file  | `226c11284139`  |
| 2401   | No file  | `226c11284139`  |
| 2397   | No file  | `226c11284139`  |
| 2393   | No file  | `226c11284139`  |
| 2384   | No file  | `226c11284139`  |
| 2378   | No file  | `226c11284139`  |
| 2372   | No file  | `226c11284139`  |
| 2358   | No file  | `226c11284139`  |
| 2352   | No file  | `226c11284139`  |
| 2347   | No file  | `226c11284139`  |
| 2343   | No file  | `226c11284139`  |
| 2335   | No file  | `226c11284139`  |
| 2327   | No file  | `226c11284139`  |
| 2324   | No file  | `226c11284139`  |
| 2319   | No file  | `226c11284139`  |
| 2313   | No file  | `226c11284139`  |
| 2308   | No file  | `226c11284139`  |
| 2302   | No file  | `226c11284139`  |
| 2295   | No file  | `226c11284139`  |
| 2290   | No file  | `226c11284139`  |
| 2284   | No file  | `226c11284139`  |
| 2276   | No file  | `226c11284139`  |
| 2269   | No file  | `226c11284139`  |
| 2259   | No file  | `226c11284139`  |
| 2250   | No file  | `226c11284139`  |
| 2243   | No file  | `226c11284139`  |
| 2235   | No file  | `226c11284139`  |
| 2229   | No file  | `226c11284139`  |
| 2224   | No file  | `226c11284139`  |
| 2218   | No file  | `226c11284139`  |
| 2215   | No file  | `226c11284139`  |
| 2207   | No file  | `226c11284139`  |
| 2203   | No file  | `226c11284139`  |
| 2196   | No file  | `226c11284139`  |
| 2192   | No file  | `226c11284139`  |
| 2189   | No file  | `226c11284139`  |
| 2183   | No file  | `226c11284139`  |
| 2179   | No file  | `226c11284139`  |
| 2171   | No file  | `226c11284139`  |
| 2163   | No file  | `226c11284139`  |
| 2156   | No file  | `226c11284139`  |
| 2151   | No file  | `226c11284139`  |
| 2147   | No file  | `226c11284139`  |
| 2142   | No file  | `226c11284139`  |
| 2138   | No file  | `226c11284139`  |
| 2134   | No file  | `226c11284139`  |
| 2130   | No file  | `226c11284139`  |
| 2122   | No file  | `226c11284139`  |
| 2107   | No file  | `226c11284139`  |
| 2098   | No file  | `226c11284139`  |
| 2089   | No file  | `226c11284139`  |
| 2081   | No file  | `226c11284139`  |
| 2073   | No file  | `226c11284139`  |
| 2067   | No file  | `226c11284139`  |
| 2063   | No file  | `226c11284139`  |
| 2059   | No file  | `226c11284139`  |
| 2052   | No file  | `226c11284139`  |
| 2044   | No file  | `226c11284139`  |
| 2039   | No file  | `226c11284139`  |
| 2032   | No file  | `226c11284139`  |
| 2025   | No file  | `226c11284139`  |
| 2011   | No file  | `226c11284139`  |
| 2005   | No file  | `226c11284139`  |
| 2000   | No file  | `226c11284139`  |
| 1996   | No file  | `226c11284139`  |
| 1991   | No file  | `226c11284139`  |
| 1985   | No file  | `226c11284139`  |
| 1980   | No file  | `226c11284139`  |
| 1969   | No file  | `226c11284139`  |
| 1964   | No file  | `226c11284139`  |
| 1958   | No file  | `226c11284139`  |
| 1950   | No file  | `226c11284139`  |
| 1945   | No file  | `226c11284139`  |
| 1937   | No file  | `226c11284139`  |
| 1933   | No file  | `226c11284139`  |
| 1927   | No file  | `226c11284139`  |
| 1921   | No file  | `226c11284139`  |
| 1914   | No file  | `226c11284139`  |
| 1908   | No file  | `226c11284139`  |
| 1897   | No file  | `226c11284139`  |
| 1892   | No file  | `226c11284139`  |
| 1886   | No file  | `226c11284139`  |
| 1881   | No file  | `226c11284139`  |
| 1871   | No file  | `226c11284139`  |
| 1866   | No file  | `226c11284139`  |
| 1862   | No file  | `226c11284139`  |
| 1854   | No file  | `226c11284139`  |
| 1846   | No file  | `226c11284139`  |
| 1838   | No file  | `226c11284139`  |
| 1832   | No file  | `226c11284139`  |
| 1826   | No file  | `226c11284139`  |
| 1822   | No file  | `226c11284139`  |
| 1818   | No file  | `226c11284139`  |
| 1804   | No file  | `226c11284139`  |
| 1794   | No file  | `226c11284139`  |
| 1790   | No file  | `226c11284139`  |
| 1784   | No file  | `226c11284139`  |
| 1774   | No file  | `226c11284139`  |
| 1771   | No file  | `226c11284139`  |
| 1762   | No file  | `226c11284139`  |
| 1759   | No file  | `226c11284139`  |
| 1754   | No file  | `226c11284139`  |
| 1749   | No file  | `226c11284139`  |
| 1743   | No file  | `226c11284139`  |
| 1737   | No file  | `226c11284139`  |
| 1731   | No file  | `226c11284139`  |
| 1725   | No file  | `226c11284139`  |
| 1717   | No file  | `226c11284139`  |
| 1710   | No file  | `226c11284139`  |
| 1704   | No file  | `226c11284139`  |
| 1698   | No file  | `226c11284139`  |
| 1690   | No file  | `226c11284139`  |
| 1685   | No file  | `226c11284139`  |
| 1680   | No file  | `226c11284139`  |
| 1674   | No file  | `226c11284139`  |
| 1668   | No file  | `226c11284139`  |
| 1659   | No file  | `226c11284139`  |
| 1649   | No file  | `226c11284139`  |
| 1642   | No file  | `226c11284139`  |
| 1636   | No file  | `226c11284139`  |
| 1628   | No file  | `226c11284139`  |
| 1622   | No file  | `226c11284139`  |
| 1614   | No file  | `226c11284139`  |
| 1608   | No file  | `226c11284139`  |
| 1602   | No file  | `226c11284139`  |
| 1598   | No file  | `226c11284139`  |
| 1594   | No file  | `226c11284139`  |
| 1590   | No file  | `226c11284139`  |
| 1587   | No file  | `226c11284139`  |
| 1584   | No file  | `226c11284139`  |
| 1579   | No file  | `226c11284139`  |
| 1572   | No file  | `226c11284139`  |
| 1565   | No file  | `226c11284139`  |
| 1559   | No file  | `226c11284139`  |
| 1554   | No file  | `226c11284139`  |
| 1547   | No file  | `226c11284139`  |
| 1537   | No file  | `226c11284139`  |
| 1529   | No file  | `226c11284139`  |
| 1524   | No file  | `226c11284139`  |
| 1519   | No file  | `226c11284139`  |
| 1509   | No file  | `226c11284139`  |
| 1506   | No file  | `226c11284139`  |
| 1504   | No file  | `226c11284139`  |
| 1500   | No file  | `226c11284139`  |
| 1493   | No file  | `226c11284139`  |
| 1489   | No file  | `226c11284139`  |
| 1485   | No file  | `226c11284139`  |
| 1481   | No file  | `226c11284139`  |
| 1474   | No file  | `226c11284139`  |
| 1466   | No file  | `226c11284139`  |
| 1462   | No file  | `226c11284139`  |
| 1459   | No file  | `226c11284139`  |
| 1453   | No file  | `226c11284139`  |
| 1450   | No file  | `226c11284139`  |
| 1445   | No file  | `226c11284139`  |
| 1439   | No file  | `226c11284139`  |
| 1433   | No file  | `226c11284139`  |
| 1430   | No file  | `226c11284139`  |
| 1426   | No file  | `226c11284139`  |
| 1421   | No file  | `226c11284139`  |
| 1417   | No file  | `226c11284139`  |
| 1416   | No file  | `226c11284139`  |
| 1409   | No file  | `226c11284139`  |
| 1405   | No file  | `226c11284139`  |
| 1401   | No file  | `226c11284139`  |
| 1396   | No file  | `226c11284139`  |
| 1391   | No file  | `226c11284139`  |
| 1390   | No file  | `226c11284139`  |
| 1386   | No file  | `226c11284139`  |
| 1381   | No file  | `226c11284139`  |
| 1379   | No file  | `226c11284139`  |
| 1372   | No file  | `226c11284139`  |
| 1366   | No file  | `226c11284139`  |
| 1364   | No file  | `226c11284139`  |
| 1363   | No file  | `226c11284139`  |
| 1360   | No file  | `226c11284139`  |
| 1358   | No file  | `226c11284139`  |
| 1355   | No file  | `226c11284139`  |
| 1351   | No file  | `226c11284139`  |
| 1348   | No file  | `226c11284139`  |
| 1346   | No file  | `226c11284139`  |
| 1341   | No file  | `226c11284139`  |
| 1340   | No file  | `226c11284139`  |
| 1338   | No file  | `226c11284139`  |
| 1335   | No file  | `226c11284139`  |
| 1333   | No file  | `226c11284139`  |
| 1329   | No file  | `226c11284139`  |
| 1327   | No file  | `226c11284139`  |
| 1324   | No file  | `226c11284139`  |
| 1321   | No file  | `226c11284139`  |
| 1319   | No file  | `226c11284139`  |
| 1318   | No file  | `226c11284139`  |
| 1316   | No file  | `226c11284139`  |
| 1313   | No file  | `226c11284139`  |
| 1311   | No file  | `226c11284139`  |
| 1309   | No file  | `226c11284139`  |
| 1304   | No file  | `226c11284139`  |
| 1292   | No file  | `226c11284139`  |
| 1286   | No file  | `226c11284139`  |
| 1280   | No file  | `226c11284139`  |
| 1276   | No file  | `226c11284139`  |
| 1267   | No file  | `226c11284139`  |
| 1261   | No file  | `226c11284139`  |
| 1256   | No file  | `226c11284139`  |
| 1250   | No file  | `226c11284139`  |
| 1246   | No file  | `226c11284139`  |
| 1239   | No file  | `226c11284139`  |
| 1230   | No file  | `226c11284139`  |
| 1226   | No file  | `226c11284139`  |
| 1220   | No file  | `226c11284139`  |
| 1217   | No file  | `226c11284139`  |
| 1211   | No file  | `226c11284139`  |
| 1210   | No file  | `226c11284139`  |
| 1208   | No file  | `226c11284139`  |
| 1203   | No file  | `226c11284139`  |
| 1197   | No file  | `226c11284139`  |
| 1194   | No file  | `226c11284139`  |
| 1192   | No file  | `226c11284139`  |
| 1187   | No file  | `226c11284139`  |
| 1183   | No file  | `226c11284139`  |
| 1177   | No file  | `226c11284139`  |
| 1173   | No file  | `226c11284139`  |
| 1167   | No file  | `226c11284139`  |
| 1164   | No file  | `226c11284139`  |
| 1156   | No file  | `226c11284139`  |
| 1149   | No file  | `226c11284139`  |
| 1144   | No file  | `226c11284139`  |
| 1137   | No file  | `226c11284139`  |
| 1132   | No file  | `226c11284139`  |
| 1127   | No file  | `226c11284139`  |
| 1122   | No file  | `226c11284139`  |
| 1118   | No file  | `226c11284139`  |
| 1114   | No file  | `226c11284139`  |
| 1109   | No file  | `226c11284139`  |
| 1102   | No file  | `226c11284139`  |
| 1096   | No file  | `226c11284139`  |
| 1088   | No file  | `226c11284139`  |
| 1081   | No file  | `226c11284139`  |
| 1076   | No file  | `226c11284139`  |
| 1069   | No file  | `226c11284139`  |
| 1064   | No file  | `226c11284139`  |
| 1058   | No file  | `226c11284139`  |
| 1051   | No file  | `226c11284139`  |
| 1044   | No file  | `226c11284139`  |
| 1036   | No file  | `226c11284139`  |
| 1026   | No file  | `226c11284139`  |
| 1016   | No file  | `226c11284139`  |
| 1009   | No file  | `226c11284139`  |
| 1005   | No file  | `226c11284139`  |
| 1000   | No file  | `226c11284139`  |
| 998    | No file  | `226c11284139`  |
| 990    | No file  | `226c11284139`  |
| 979    | No file  | `226c11284139`  |
| 972    | No file  | `226c11284139`  |
| 963    | No file  | `226c11284139`  |
| 955    | No file  | `226c11284139`  |
| 946    | No file  | `226c11284139`  |
| 938    | No file  | `226c11284139`  |
| 927    | No file  | `226c11284139`  |
| 911    | No file  | `226c11284139`  |
| 904    | No file  | `226c11284139`  |
| 899    | No file  | `226c11284139`  |
| 894    | No file  | `226c11284139`  |
| 885    | No file  | `226c11284139`  |
| 879    | No file  | `226c11284139`  |
| 872    | No file  | `226c11284139`  |
| 864    | No file  | `226c11284139`  |
| 855    | No file  | `226c11284139`  |
| 853    | No file  | `226c11284139`  |
| 845    | No file  | `226c11284139`  |
| 837    | No file  | `226c11284139`  |
| 829    | No file  | `226c11284139`  |
| 822    | No file  | `226c11284139`  |
| 814    | No file  | `226c11284139`  |
| 805    | No file  | `226c11284139`  |
| 794    | No file  | `226c11284139`  |
| 787    | No file  | `226c11284139`  |
| 780    | No file  | `226c11284139`  |
| 771    | No file  | `226c11284139`  |
| 760    | No file  | `226c11284139`  |
| 748    | No file  | `226c11284139`  |
| 741    | No file  | `226c11284139`  |
| 736    | No file  | `226c11284139`  |
| 731    | No file  | `226c11284139`  |
| 723    | No file  | `226c11284139`  |
| 711    | No file  | `226c11284139`  |
| 707    | No file  | `226c11284139`  |
| 697    | No file  | `226c11284139`  |
| 689    | No file  | `226c11284139`  |
| 683    | No file  | `226c11284139`  |
| 678    | No file  | `226c11284139`  |
| 670    | No file  | `226c11284139`  |
| 661    | No file  | `226c11284139`  |
| 656    | No file  | `226c11284139`  |
| 652    | No file  | `226c11284139`  |
| 643    | No file  | `226c11284139`  |
| 637    | No file  | `226c11284139`  |
| 630    | No file  | `226c11284139`  |
| 627    | No file  | `226c11284139`  |
| 621    | No file  | `226c11284139`  |
| 617    | No file  | `226c11284139`  |
| 615    | No file  | `226c11284139`  |
| 606    | No file  | `226c11284139`  |
| 599    | No file  | `226c11284139`  |
| 592    | No file  | `226c11284139`  |
| 586    | No file  | `226c11284139`  |
| 577    | No file  | `226c11284139`  |
| 569    | No file  | `226c11284139`  |
| 561    | No file  | `226c11284139`  |
| 554    | No file  | `226c11284139`  |
| 542    | No file  | `226c11284139`  |
| 532    | No file  | `226c11284139`  |
| 531    | No file  | `226c11284139`  |
| 526    | No file  | `226c11284139`  |
| 521    | No file  | `226c11284139`  |
| 517    | No file  | `226c11284139`  |
| 510    | No file  | `226c11284139`  |
| 508    | No file  | `226c11284139`  |
| 504    | No file  | `226c11284139`  |
| 497    | No file  | `226c11284139`  |
| 491    | No file  | `226c11284139`  |
| 485    | No file  | `226c11284139`  |
| 478    | No file  | `226c11284139`  |
| 472    | No file  | `226c11284139`  |
| 466    | No file  | `226c11284139`  |
| 457    | No file  | `226c11284139`  |
| 452    | No file  | `226c11284139`  |
| 449    | No file  | `226c11284139`  |
| 435    | No file  | `226c11284139`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role |
| ---------------------------- | -------- | ---- |
| `languagedata_en.loc`        | Optional | Ship names (LOC type 6) |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so a ship without a row shows as plain text instead of a link |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_key` to a u32. Entries are 3
bytes, so the 30 bytes the 15 rows grew by are also 10 whole entries, and both
layouts fill the file. The parser tells them apart by `unknown_00`, which counts
up from `0`.

### File Layout

The PABR layout of [`bdoservanttitless.bss`](bdoservanttitless_bss.md)
with a second table between the rows and the empty string table; no count
gives its length, it runs up to `table_start`.

| Offset         | Type                  | Field        | Notes |
| -------------- | --------------------- | ------------ | ----- |
| `+0x00`        | char[4]               | magic        | `PABR` |
| `+0x04`        | u32                   | record_count | Number of ships |
| `+0x08`        | Row[record_count]     | records      | See Row |
| `records+0x00` | Entry[41]             | entries      | No count in the file, 41 on client 3561; see Entry |
| `EOF-0x0C`     | u32                   | string_count | Always `0`; the empty PABR string table |
| `EOF-0x08`     | u32                   | table_start  | Offset of `string_count`, where the entries end |
| `EOF-0x04`     | u32                   | zero         | Always `0` |

### Row (20 bytes)

| Offset  | Type   | Field           | Notes |
| ------- | ------ | --------------- | ----- |
| `+0x00` | u32    | character_key   | Ship character key (`31001` Epheria Sailboat, `31045` Epheria Carrack); unique |
| `+0x04` | u16[8] | job_slot_counts | Slots per preset job; see [Job Slots](#job-slots-client-3482) |

### Entry (3 bytes)

| Offset  | Type | Field      | Notes |
| ------- | ---- | ---------- | ----- |
| `+0x00` | u16  | unknown_00 | `0` to `40`, one entry each, in this order |
| `+0x02` | u8   | unknown_02 | `1` to `8`, never falling from one entry to the next |

## Layout 1

`character_key` is a u16, and the entries run up to `table_start`.

### File Layout

| Offset         | Type                  | Field        | Notes |
| -------------- | --------------------- | ------------ | ----- |
| `+0x00`        | char[4]               | magic        | |
| `+0x04`        | u32                   | record_count | |
| `+0x08`        | Row[record_count]     | records      | |
| `records+0x00` | Entry[..table_start]  | entries      | |
| `EOF-0x0C`     | u32                   | string_count | |
| `EOF-0x08`     | u32                   | table_start  | |
| `EOF-0x04`     | u32                   | zero         | |

### Row (18 bytes)

| Offset  | Type   | Field           | Notes |
| ------- | ------ | --------------- | ----- |
| `+0x00` | u16    | character_key | |
| `+0x02` | u16[8] | job_slot_counts | |

## Job Slots (Client 3482)

| Ships | `job_slot_counts` |
| ----- | ----------------- |
| Epheria Sailboat `31001`, Epheria Frigate `31003`, Bartali Sailboat `31053`, Improved Epheria Sailboat `31058`, Improved Epheria Frigate `31059` | `0, 0, 0, 0, 0, 0, 2, 0` |
| Epheria Caravel `31048`, Epheria Galleass `31049` | `0, 0, 0, 0, 0, 0, 6, 0` |
| Epheria Carrack `31045`, Epheria Carrack: Valor `31085` | `1, 1, 1, 1, 2, 1, 20, 0` |
| Panokseon `31025` | `1, 1, 1, 1, 3, 1, 30, 0` |
| Epheria Carrack: Advance `31054` | `1, 1, 1, 1, 1, 2, 20, 1` |
| Epheria Carrack: Balance `31055`, Epheria Carrack: Volante `31056` | `1, 2, 1, 1, 1, 1, 20, 1` |
| Epheria Carrack: Valor `31057`, GM: Epheria Carrack `31084` | `1, 1, 1, 1, 2, 1, 20, 1` |

The entries rise as `0:1, 1:2, 2:2, 3:3, 4:4, 5:5, 6:5, 7:5, 8:6, 9:6,
10:7, 11:8` and stay at `8` from key `11` to `40`.

## Field Names

`ToClient_getEmployeePresetJobCount(shipCharacterKey, job)` in
`panel_window_sailorpresetmanager_all_1.luac` (client 3482) gives the number
of slots of one preset job on a ship, for `job` from `1` to
`__eEmployeePresetJob_Count - 1`, and hides a job whose count is `0`. The
row is a ship character key and eight counts, the eight preset jobs of that
window (`ViceCaptain`, `Sail`, `Deck`, `Helmsman`, `CannonSlot`, `Cook`,
`Fishing`, `Cabin`), so the array is named `job_slot_counts`. The file is
not in client 1784 and has no sheet in the version 1784 server datasheets.

## Notes

- The file is in client 2834 and later; clients 3002 to 3482 hold the
  same bytes.
- The largest count (`2` to `30`) is the seventh. The Sailor Preset window
  pages its Cabin slots (`_currentCabinPageCount`), which fits a job with
  many slots.

## Open Questions

### Order of the Preset Jobs

The Lua names the jobs but not their numbers, which the client sets.
The tooltip texts of the window are numbered `LUA_SAILOR_PRESET_SLOT_01`
(`ViceCaptain`), `_02` (`Sail`), `_03` (`Helmsman`), `_04` (`CannonSlot`),
`_05` (`Deck`), `_06` (`Cook`), `_07` (`Cabin`) and `_08` (`Fishing`).
Read in that order, the seventh count is `Cabin` (`2` to `30`), the
eighth `Fishing` (`1` on Epheria Carrack: Advance, Balance, Volante,
Valor `31057` and the GM carrack only), and Epheria Carrack: Balance and
Volante get two `Sail` slots. Whether the array follows that numbering is
not confirmed.

### What the Entries Are

41 entries with keys `0` to `40` and values `1` to `8`. Sailors reach
level 10 (`employeeexp.bss`), so the key is not a sailor level; the top
value `8` equals the number of preset jobs. What the key counts is open.
