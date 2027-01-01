# `sha_weburl.bss` Format

## Purpose

The web addresses of Shadow Arena: seven string-table indexes in one
PABR row, each pointing at a URL template with `{branch}`, `{region}`,
`{lang}` and `{pos}` placeholders, such as
`https://{branch}payment.pearlabyss.com`. The row has no count and no key.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File             | Bytes | Records        | Row bytes |
| ------ | -------------- | ---------------- | ----- | -------------- | --------- |
| 4      | 1485 and later | `sha_weburl.bss` | 438   | 1 String Table | 398       |
| 3      | 1481           | `sha_weburl.bss` | 391   | 1 String Table | 355       |
| 2      | 1358 to 1474   | `sha_weburl.bss` | 329   | 1 String Table | 297       |
| 1      | 1355           | `sha_weburl.bss` | 92    | 1 String Table | 76        |

| Layout | File             | Known          | Unknown    |
| ------ | ---------------- | -------------- | ---------- |
| 4      | `sha_weburl.bss` | 438 B (100.0%) | 0 B (0.0%) |
| 3      | `sha_weburl.bss` | 391 B (100.0%) | 0 B (0.0%) |
| 2      | `sha_weburl.bss` | 329 B (100.0%) | 0 B (0.0%) |
| 1      | `sha_weburl.bss` | 92 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `751533c05689`  |
| 3561   | Layout 4 | `751533c05689`  |
| 3537   | Layout 4 | `751533c05689`  |
| 3483   | Layout 4 | `751533c05689`  |
| 3482   | Layout 4 | `751533c05689`  |
| 3474   | Layout 4 | `751533c05689`  |
| 3473   | Layout 4 | `751533c05689`  |
| 3464   | Layout 4 | `751533c05689`  |
| 3458   | Layout 4 | `751533c05689`  |
| 3454   | Layout 4 | `751533c05689`  |
| 3444   | Layout 4 | `751533c05689`  |
| 3435   | Layout 4 | `751533c05689`  |
| 3426   | Layout 4 | `751533c05689`  |
| 3418   | Layout 4 | `751533c05689`  |
| 3412   | Layout 4 | `751533c05689`  |
| 3402   | Layout 4 | `751533c05689`  |
| 3396   | Layout 4 | `751533c05689`  |
| 3387   | Layout 4 | `751533c05689`  |
| 3381   | Layout 4 | `751533c05689`  |
| 3373   | Layout 4 | `751533c05689`  |
| 3364   | Layout 4 | `751533c05689`  |
| 3356   | Layout 4 | `751533c05689`  |
| 3349   | Layout 4 | `751533c05689`  |
| 3342   | Layout 4 | `751533c05689`  |
| 3335   | Layout 4 | `751533c05689`  |
| 3326   | Layout 4 | `751533c05689`  |
| 3321   | Layout 4 | `751533c05689`  |
| 3314   | Layout 4 | `751533c05689`  |
| 3303   | Layout 4 | `751533c05689`  |
| 3302   | Layout 4 | `751533c05689`  |
| 3293   | Layout 4 | `751533c05689`  |
| 3283   | Layout 4 | `751533c05689`  |
| 3275   | Layout 4 | `751533c05689`  |
| 3267   | Layout 4 | `751533c05689`  |
| 3258   | Layout 4 | `751533c05689`  |
| 3251   | Layout 4 | `751533c05689`  |
| 3242   | Layout 4 | `751533c05689`  |
| 3235   | Layout 4 | `751533c05689`  |
| 3229   | Layout 4 | `751533c05689`  |
| 3212   | Layout 4 | `751533c05689`  |
| 3203   | Layout 4 | `751533c05689`  |
| 3193   | Layout 4 | `751533c05689`  |
| 3186   | Layout 4 | `751533c05689`  |
| 3177   | Layout 4 | `751533c05689`  |
| 3169   | Layout 4 | `751533c05689`  |
| 3158   | Layout 4 | `751533c05689`  |
| 3151   | Layout 4 | `751533c05689`  |
| 3144   | Layout 4 | `751533c05689`  |
| 3133   | Layout 4 | `751533c05689`  |
| 3125   | Layout 4 | `751533c05689`  |
| 3118   | Layout 4 | `751533c05689`  |
| 3111   | Layout 4 | `751533c05689`  |
| 3103   | Layout 4 | `751533c05689`  |
| 3095   | Layout 4 | `751533c05689`  |
| 3086   | Layout 4 | `751533c05689`  |
| 3072   | Layout 4 | `751533c05689`  |
| 3062   | Layout 4 | `751533c05689`  |
| 3052   | Layout 4 | `751533c05689`  |
| 3045   | Layout 4 | `751533c05689`  |
| 3037   | Layout 4 | `751533c05689`  |
| 3030   | Layout 4 | `751533c05689`  |
| 3021   | Layout 4 | `751533c05689`  |
| 3012   | Layout 4 | `751533c05689`  |
| 3002   | Layout 4 | `751533c05689`  |
| 2995   | Layout 4 | `751533c05689`  |
| 2987   | Layout 4 | `751533c05689`  |
| 2978   | Layout 4 | `751533c05689`  |
| 2970   | Layout 4 | `751533c05689`  |
| 2959   | Layout 4 | `751533c05689`  |
| 2951   | Layout 4 | `751533c05689`  |
| 2942   | Layout 4 | `751533c05689`  |
| 2935   | Layout 4 | `751533c05689`  |
| 2932   | Layout 4 | `751533c05689`  |
| 2923   | Layout 4 | `751533c05689`  |
| 2919   | Layout 4 | `751533c05689`  |
| 2907   | Layout 4 | `751533c05689`  |
| 2900   | Layout 4 | `751533c05689`  |
| 2891   | Layout 4 | `751533c05689`  |
| 2882   | Layout 4 | `751533c05689`  |
| 2872   | Layout 4 | `751533c05689`  |
| 2863   | Layout 4 | `751533c05689`  |
| 2855   | Layout 4 | `751533c05689`  |
| 2849   | Layout 4 | `751533c05689`  |
| 2844   | Layout 4 | `751533c05689`  |
| 2834   | Layout 4 | `751533c05689`  |
| 2825   | Layout 4 | `751533c05689`  |
| 2819   | Layout 4 | `751533c05689`  |
| 2811   | Layout 4 | `751533c05689`  |
| 2803   | Layout 4 | `751533c05689`  |
| 2794   | Layout 4 | `751533c05689`  |
| 2783   | Layout 4 | `751533c05689`  |
| 2774   | Layout 4 | `751533c05689`  |
| 2765   | Layout 4 | `751533c05689`  |
| 2756   | Layout 4 | `751533c05689`  |
| 2750   | Layout 4 | `751533c05689`  |
| 2743   | Layout 4 | `751533c05689`  |
| 2736   | Layout 4 | `751533c05689`  |
| 2726   | Layout 4 | `751533c05689`  |
| 2717   | Layout 4 | `751533c05689`  |
| 2709   | Layout 4 | `751533c05689`  |
| 2703   | Layout 4 | `751533c05689`  |
| 2695   | Layout 4 | `751533c05689`  |
| 2684   | Layout 4 | `751533c05689`  |
| 2672   | Layout 4 | `751533c05689`  |
| 2665   | Layout 4 | `751533c05689`  |
| 2657   | Layout 4 | `751533c05689`  |
| 2649   | Layout 4 | `751533c05689`  |
| 2644   | Layout 4 | `751533c05689`  |
| 2637   | Layout 4 | `751533c05689`  |
| 2629   | Layout 4 | `751533c05689`  |
| 2619   | Layout 4 | `751533c05689`  |
| 2612   | Layout 4 | `751533c05689`  |
| 2606   | Layout 4 | `751533c05689`  |
| 2602   | Layout 4 | `751533c05689`  |
| 2601   | Layout 4 | `751533c05689`  |
| 2592   | Layout 4 | `751533c05689`  |
| 2583   | Layout 4 | `751533c05689`  |
| 2575   | Layout 4 | `751533c05689`  |
| 2567   | Layout 4 | `751533c05689`  |
| 2560   | Layout 4 | `751533c05689`  |
| 2553   | Layout 4 | `751533c05689`  |
| 2545   | Layout 4 | `751533c05689`  |
| 2538   | Layout 4 | `751533c05689`  |
| 2529   | Layout 4 | `751533c05689`  |
| 2519   | Layout 4 | `751533c05689`  |
| 2513   | Layout 4 | `751533c05689`  |
| 2510   | Layout 4 | `751533c05689`  |
| 2507   | Layout 4 | `751533c05689`  |
| 2503   | Layout 4 | `751533c05689`  |
| 2498   | Layout 4 | `751533c05689`  |
| 2492   | Layout 4 | `751533c05689`  |
| 2487   | Layout 4 | `751533c05689`  |
| 2480   | Layout 4 | `751533c05689`  |
| 2474   | Layout 4 | `751533c05689`  |
| 2468   | Layout 4 | `751533c05689`  |
| 2460   | Layout 4 | `751533c05689`  |
| 2453   | Layout 4 | `751533c05689`  |
| 2444   | Layout 4 | `751533c05689`  |
| 2438   | Layout 4 | `751533c05689`  |
| 2434   | Layout 4 | `751533c05689`  |
| 2429   | Layout 4 | `751533c05689`  |
| 2421   | Layout 4 | `751533c05689`  |
| 2414   | Layout 4 | `751533c05689`  |
| 2407   | Layout 4 | `751533c05689`  |
| 2401   | Layout 4 | `751533c05689`  |
| 2397   | Layout 4 | `751533c05689`  |
| 2393   | Layout 4 | `751533c05689`  |
| 2384   | Layout 4 | `751533c05689`  |
| 2378   | Layout 4 | `751533c05689`  |
| 2372   | Layout 4 | `751533c05689`  |
| 2358   | Layout 4 | `751533c05689`  |
| 2352   | Layout 4 | `751533c05689`  |
| 2347   | Layout 4 | `751533c05689`  |
| 2343   | Layout 4 | `751533c05689`  |
| 2335   | Layout 4 | `751533c05689`  |
| 2327   | Layout 4 | `751533c05689`  |
| 2324   | Layout 4 | `751533c05689`  |
| 2319   | Layout 4 | `751533c05689`  |
| 2313   | Layout 4 | `751533c05689`  |
| 2308   | Layout 4 | `751533c05689`  |
| 2302   | Layout 4 | `751533c05689`  |
| 2295   | Layout 4 | `751533c05689`  |
| 2290   | Layout 4 | `751533c05689`  |
| 2284   | Layout 4 | `751533c05689`  |
| 2276   | Layout 4 | `751533c05689`  |
| 2269   | Layout 4 | `751533c05689`  |
| 2259   | Layout 4 | `751533c05689`  |
| 2250   | Layout 4 | `751533c05689`  |
| 2243   | Layout 4 | `751533c05689`  |
| 2235   | Layout 4 | `751533c05689`  |
| 2229   | Layout 4 | `751533c05689`  |
| 2224   | Layout 4 | `751533c05689`  |
| 2218   | Layout 4 | `751533c05689`  |
| 2215   | Layout 4 | `751533c05689`  |
| 2207   | Layout 4 | `751533c05689`  |
| 2203   | Layout 4 | `751533c05689`  |
| 2196   | Layout 4 | `751533c05689`  |
| 2192   | Layout 4 | `751533c05689`  |
| 2189   | Layout 4 | `751533c05689`  |
| 2183   | Layout 4 | `751533c05689`  |
| 2179   | Layout 4 | `751533c05689`  |
| 2171   | Layout 4 | `751533c05689`  |
| 2163   | Layout 4 | `751533c05689`  |
| 2156   | Layout 4 | `751533c05689`  |
| 2151   | Layout 4 | `751533c05689`  |
| 2147   | Layout 4 | `751533c05689`  |
| 2142   | Layout 4 | `751533c05689`  |
| 2138   | Layout 4 | `751533c05689`  |
| 2134   | Layout 4 | `751533c05689`  |
| 2130   | Layout 4 | `751533c05689`  |
| 2122   | Layout 4 | `751533c05689`  |
| 2107   | Layout 4 | `751533c05689`  |
| 2098   | Layout 4 | `751533c05689`  |
| 2089   | Layout 4 | `751533c05689`  |
| 2081   | Layout 4 | `751533c05689`  |
| 2073   | Layout 4 | `751533c05689`  |
| 2067   | Layout 4 | `751533c05689`  |
| 2063   | Layout 4 | `751533c05689`  |
| 2059   | Layout 4 | `751533c05689`  |
| 2052   | Layout 4 | `751533c05689`  |
| 2044   | Layout 4 | `751533c05689`  |
| 2039   | Layout 4 | `751533c05689`  |
| 2032   | Layout 4 | `751533c05689`  |
| 2025   | Layout 4 | `751533c05689`  |
| 2011   | Layout 4 | `751533c05689`  |
| 2005   | Layout 4 | `751533c05689`  |
| 2000   | Layout 4 | `751533c05689`  |
| 1996   | Layout 4 | `751533c05689`  |
| 1991   | Layout 4 | `751533c05689`  |
| 1985   | Layout 4 | `751533c05689`  |
| 1980   | Layout 4 | `751533c05689`  |
| 1969   | Layout 4 | `751533c05689`  |
| 1964   | Layout 4 | `751533c05689`  |
| 1958   | Layout 4 | `751533c05689`  |
| 1950   | Layout 4 | `751533c05689`  |
| 1945   | Layout 4 | `751533c05689`  |
| 1937   | Layout 4 | `751533c05689`  |
| 1933   | Layout 4 | `751533c05689`  |
| 1927   | Layout 4 | `751533c05689`  |
| 1921   | Layout 4 | `751533c05689`  |
| 1914   | Layout 4 | `751533c05689`  |
| 1908   | Layout 4 | `751533c05689`  |
| 1897   | Layout 4 | `751533c05689`  |
| 1892   | Layout 4 | `751533c05689`  |
| 1886   | Layout 4 | `751533c05689`  |
| 1881   | Layout 4 | `751533c05689`  |
| 1871   | Layout 4 | `751533c05689`  |
| 1866   | Layout 4 | `751533c05689`  |
| 1862   | Layout 4 | `751533c05689`  |
| 1854   | Layout 4 | `751533c05689`  |
| 1846   | Layout 4 | `751533c05689`  |
| 1838   | Layout 4 | `751533c05689`  |
| 1832   | Layout 4 | `751533c05689`  |
| 1826   | Layout 4 | `751533c05689`  |
| 1822   | Layout 4 | `751533c05689`  |
| 1818   | Layout 4 | `751533c05689`  |
| 1804   | Layout 4 | `751533c05689`  |
| 1794   | Layout 4 | `751533c05689`  |
| 1790   | Layout 4 | `751533c05689`  |
| 1784   | Layout 4 | `751533c05689`  |
| 1774   | Layout 4 | `751533c05689`  |
| 1771   | Layout 4 | `751533c05689`  |
| 1762   | Layout 4 | `751533c05689`  |
| 1759   | Layout 4 | `751533c05689`  |
| 1754   | Layout 4 | `751533c05689`  |
| 1749   | Layout 4 | `751533c05689`  |
| 1743   | Layout 4 | `751533c05689`  |
| 1737   | Layout 4 | `751533c05689`  |
| 1731   | Layout 4 | `751533c05689`  |
| 1725   | Layout 4 | `751533c05689`  |
| 1717   | Layout 4 | `751533c05689`  |
| 1710   | Layout 4 | `751533c05689`  |
| 1704   | Layout 4 | `751533c05689`  |
| 1698   | Layout 4 | `751533c05689`  |
| 1690   | Layout 4 | `751533c05689`  |
| 1685   | Layout 4 | `751533c05689`  |
| 1680   | Layout 4 | `751533c05689`  |
| 1674   | Layout 4 | `751533c05689`  |
| 1668   | Layout 4 | `751533c05689`  |
| 1659   | Layout 4 | `751533c05689`  |
| 1649   | Layout 4 | `751533c05689`  |
| 1642   | Layout 4 | `751533c05689`  |
| 1636   | Layout 4 | `751533c05689`  |
| 1628   | Layout 4 | `751533c05689`  |
| 1622   | Layout 4 | `751533c05689`  |
| 1614   | Layout 4 | `751533c05689`  |
| 1608   | Layout 4 | `751533c05689`  |
| 1602   | Layout 4 | `751533c05689`  |
| 1598   | Layout 4 | `751533c05689`  |
| 1594   | Layout 4 | `751533c05689`  |
| 1590   | Layout 4 | `751533c05689`  |
| 1587   | Layout 4 | `751533c05689`  |
| 1584   | Layout 4 | `751533c05689`  |
| 1579   | Layout 4 | `751533c05689`  |
| 1572   | Layout 4 | `751533c05689`  |
| 1565   | Layout 4 | `751533c05689`  |
| 1559   | Layout 4 | `751533c05689`  |
| 1554   | Layout 4 | `751533c05689`  |
| 1547   | Layout 4 | `751533c05689`  |
| 1537   | Layout 4 | `751533c05689`  |
| 1529   | Layout 4 | `751533c05689`  |
| 1524   | Layout 4 | `751533c05689`  |
| 1519   | Layout 4 | `751533c05689`  |
| 1509   | Layout 4 | `751533c05689`  |
| 1506   | Layout 4 | `751533c05689`  |
| 1504   | Layout 4 | `751533c05689`  |
| 1500   | Layout 4 | `751533c05689`  |
| 1493   | Layout 4 | `751533c05689`  |
| 1489   | Layout 4 | `751533c05689`  |
| 1485   | Layout 4 | `751533c05689`  |
| 1481   | Layout 3 | `751533c05689`  |
| 1474   | Layout 2 | `751533c05689`  |
| 1466   | Layout 2 | `751533c05689`  |
| 1462   | Layout 2 | `751533c05689`  |
| 1459   | Layout 2 | `751533c05689`  |
| 1453   | Layout 2 | `751533c05689`  |
| 1450   | Layout 2 | `751533c05689`  |
| 1445   | Layout 2 | `751533c05689`  |
| 1439   | Layout 2 | `751533c05689`  |
| 1433   | Layout 2 | `751533c05689`  |
| 1430   | Layout 2 | `751533c05689`  |
| 1426   | Layout 2 | `751533c05689`  |
| 1421   | Layout 2 | `751533c05689`  |
| 1417   | Layout 2 | `751533c05689`  |
| 1416   | Layout 2 | `751533c05689`  |
| 1409   | Layout 2 | `751533c05689`  |
| 1405   | Layout 2 | `751533c05689`  |
| 1401   | Layout 2 | `751533c05689`  |
| 1396   | Layout 2 | `751533c05689`  |
| 1391   | Layout 2 | `751533c05689`  |
| 1390   | Layout 2 | `751533c05689`  |
| 1386   | Layout 2 | `751533c05689`  |
| 1381   | Layout 2 | `751533c05689`  |
| 1379   | Layout 2 | `751533c05689`  |
| 1372   | Layout 2 | `751533c05689`  |
| 1366   | Layout 2 | `751533c05689`  |
| 1364   | Layout 2 | `751533c05689`  |
| 1363   | Layout 2 | `751533c05689`  |
| 1360   | Layout 2 | `751533c05689`  |
| 1358   | Layout 2 | `751533c05689`  |
| 1355   | Layout 1 | `751533c05689`  |
| 1351   | No file  | `751533c05689`  |
| 1348   | No file  | `751533c05689`  |
| 1346   | No file  | `751533c05689`  |
| 1341   | No file  | `751533c05689`  |
| 1340   | No file  | `751533c05689`  |
| 1338   | No file  | `751533c05689`  |
| 1335   | No file  | `751533c05689`  |
| 1333   | No file  | `751533c05689`  |
| 1329   | No file  | `751533c05689`  |
| 1327   | No file  | `751533c05689`  |
| 1324   | No file  | `751533c05689`  |
| 1321   | No file  | `751533c05689`  |
| 1319   | No file  | `751533c05689`  |
| 1318   | No file  | `751533c05689`  |
| 1316   | No file  | `751533c05689`  |
| 1313   | No file  | `751533c05689`  |
| 1311   | No file  | `751533c05689`  |
| 1309   | No file  | `751533c05689`  |
| 1304   | No file  | `751533c05689`  |
| 1292   | No file  | `751533c05689`  |
| 1286   | No file  | `751533c05689`  |
| 1280   | No file  | `751533c05689`  |
| 1276   | No file  | `751533c05689`  |
| 1267   | No file  | `751533c05689`  |
| 1261   | No file  | `751533c05689`  |
| 1256   | No file  | `751533c05689`  |
| 1250   | No file  | `751533c05689`  |
| 1246   | No file  | `751533c05689`  |
| 1239   | No file  | `751533c05689`  |
| 1230   | No file  | `751533c05689`  |
| 1226   | No file  | `751533c05689`  |
| 1220   | No file  | `751533c05689`  |
| 1217   | No file  | `751533c05689`  |
| 1211   | No file  | `751533c05689`  |
| 1210   | No file  | `751533c05689`  |
| 1208   | No file  | `751533c05689`  |
| 1203   | No file  | `751533c05689`  |
| 1197   | No file  | `751533c05689`  |
| 1194   | No file  | `751533c05689`  |
| 1192   | No file  | `751533c05689`  |
| 1187   | No file  | `751533c05689`  |
| 1183   | No file  | `751533c05689`  |
| 1177   | No file  | `751533c05689`  |
| 1173   | No file  | `751533c05689`  |
| 1167   | No file  | `751533c05689`  |
| 1164   | No file  | `751533c05689`  |
| 1156   | No file  | `751533c05689`  |
| 1149   | No file  | `751533c05689`  |
| 1144   | No file  | `751533c05689`  |
| 1137   | No file  | `751533c05689`  |
| 1132   | No file  | `751533c05689`  |
| 1127   | No file  | `751533c05689`  |
| 1122   | No file  | `751533c05689`  |
| 1118   | No file  | `751533c05689`  |
| 1114   | No file  | `751533c05689`  |
| 1109   | No file  | `751533c05689`  |
| 1102   | No file  | `751533c05689`  |
| 1096   | No file  | `751533c05689`  |
| 1088   | No file  | `751533c05689`  |
| 1081   | No file  | `751533c05689`  |
| 1076   | No file  | `751533c05689`  |
| 1069   | No file  | `751533c05689`  |
| 1064   | No file  | `751533c05689`  |
| 1058   | No file  | `751533c05689`  |
| 1051   | No file  | `751533c05689`  |
| 1044   | No file  | `751533c05689`  |
| 1036   | No file  | `751533c05689`  |
| 1026   | No file  | `751533c05689`  |
| 1016   | No file  | `751533c05689`  |
| 1009   | No file  | `751533c05689`  |
| 1005   | No file  | `751533c05689`  |
| 1000   | No file  | `751533c05689`  |
| 998    | No file  | `751533c05689`  |
| 990    | No file  | `751533c05689`  |
| 979    | No file  | `751533c05689`  |
| 972    | No file  | `751533c05689`  |
| 963    | No file  | `751533c05689`  |
| 955    | No file  | `751533c05689`  |
| 946    | No file  | `751533c05689`  |
| 938    | No file  | `751533c05689`  |
| 927    | No file  | `751533c05689`  |
| 911    | No file  | `751533c05689`  |
| 904    | No file  | `751533c05689`  |
| 899    | No file  | `751533c05689`  |
| 894    | No file  | `751533c05689`  |
| 885    | No file  | `751533c05689`  |
| 879    | No file  | `751533c05689`  |
| 872    | No file  | `751533c05689`  |
| 864    | No file  | `751533c05689`  |
| 855    | No file  | `751533c05689`  |
| 853    | No file  | `751533c05689`  |
| 845    | No file  | `751533c05689`  |
| 837    | No file  | `751533c05689`  |
| 829    | No file  | `751533c05689`  |
| 822    | No file  | `751533c05689`  |
| 814    | No file  | `751533c05689`  |
| 805    | No file  | `751533c05689`  |
| 794    | No file  | `751533c05689`  |
| 787    | No file  | `751533c05689`  |
| 780    | No file  | `751533c05689`  |
| 771    | No file  | `751533c05689`  |
| 760    | No file  | `751533c05689`  |
| 748    | No file  | `751533c05689`  |
| 741    | No file  | `751533c05689`  |
| 736    | No file  | `751533c05689`  |
| 731    | No file  | `751533c05689`  |
| 723    | No file  | `751533c05689`  |
| 711    | No file  | `751533c05689`  |
| 707    | No file  | `751533c05689`  |
| 697    | No file  | `751533c05689`  |
| 689    | No file  | `751533c05689`  |
| 683    | No file  | `751533c05689`  |
| 678    | No file  | `751533c05689`  |
| 670    | No file  | `751533c05689`  |
| 661    | No file  | `751533c05689`  |
| 656    | No file  | `751533c05689`  |
| 652    | No file  | `751533c05689`  |
| 643    | No file  | `751533c05689`  |
| 637    | No file  | `751533c05689`  |
| 630    | No file  | `751533c05689`  |
| 627    | No file  | `751533c05689`  |
| 621    | No file  | `751533c05689`  |
| 617    | No file  | `751533c05689`  |
| 615    | No file  | `751533c05689`  |
| 606    | No file  | `751533c05689`  |
| 599    | No file  | `751533c05689`  |
| 592    | No file  | `751533c05689`  |
| 586    | No file  | `751533c05689`  |
| 577    | No file  | `751533c05689`  |
| 569    | No file  | `751533c05689`  |
| 561    | No file  | `751533c05689`  |
| 554    | No file  | `751533c05689`  |
| 542    | No file  | `751533c05689`  |
| 532    | No file  | `751533c05689`  |
| 531    | No file  | `751533c05689`  |
| 526    | No file  | `751533c05689`  |
| 521    | No file  | `751533c05689`  |
| 517    | No file  | `751533c05689`  |
| 510    | No file  | `751533c05689`  |
| 508    | No file  | `751533c05689`  |
| 504    | No file  | `751533c05689`  |
| 497    | No file  | `751533c05689`  |
| 491    | No file  | `751533c05689`  |
| 485    | No file  | `751533c05689`  |
| 478    | No file  | `751533c05689`  |
| 472    | No file  | `751533c05689`  |
| 466    | No file  | `751533c05689`  |
| 457    | No file  | `751533c05689`  |
| 452    | No file  | `751533c05689`  |
| 449    | No file  | `751533c05689`  |
| 435    | No file  | `751533c05689`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset              | Type         | Field             | Notes                                                                 |
| ------------------- | ------------ | ----------------- | --------------------------------------------------------------------- |
| `+0x00`             | char[4]      | magic             | ASCII `PABR`                                                          |
| `+0x04`             | u32          | record_client_ref | String table index of the record client API URL                       |
| `+0x08`             | u32          | event_banner_ref  | String table index of the event banner URL                             |
| `+0x0C`             | u32          | cash_shop_ref     | String table index of the cash shop (in-game banner) URL              |
| `+0x10`             | u32          | cash_shop_ref_dup | Equals `cash_shop_ref` on clients 1358 to 3561                        |
| `+0x14`             | u32          | cash_shop_ref_dup2 | Equals `cash_shop_ref` on clients 1358 to 3561                        |
| `+0x18`             | u32          | replay_ref        | String table index of the replay API URL                              |
| `+0x1C`             | u32          | payment_ref       | String table index of the payment URL                                 |
| `+0x20`             | String Table | string_table      | See String Table                                                      |
| `string_table+0x00` | u32          | table_start       | Offset of the string table; `0x20` on every client checked            |
| `string_table+0x04` | u32          | zero              | Always `0`                                                            |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                    |
| ------- | ------------------ | ------------ | -------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `5` on every client checked           |
| `+0x04` | pstr[string_count] | strings      | UTF-8 URL templates in first-use order; see URLs         |

## Layout 3

### File Layout

| Offset              | Type         | Field             | Notes                                           |
| ------------------- | ------------ | ----------------- | ----------------------------------------------- |
| `+0x00`             | char[4]      | magic             | ASCII `PABR`                                    |
| `+0x04`             | u32          | record_client_ref | As in Layout 4                                  |
| `+0x08`             | u32          | event_banner_ref  | As in Layout 4                                  |
| `+0x0C`             | u32          | cash_shop_ref     | As in Layout 4                                  |
| `+0x10`             | u32          | cash_shop_ref_dup | As in Layout 4                                  |
| `+0x14`             | u32          | cash_shop_ref_dup2 | As in Layout 4                                  |
| `+0x18`             | u32          | replay_ref        | As in Layout 4                                  |
| `+0x1C`             | String Table | string_table      | See String Table                                |
| `string_table+0x00` | u32          | table_start       | Offset of the string table, `0x1C`              |
| `string_table+0x04` | u32          | zero              | Always `0`                                      |

## Layout 2

### File Layout

| Offset              | Type         | Field             | Notes                                           |
| ------------------- | ------------ | ----------------- | ----------------------------------------------- |
| `+0x00`             | char[4]      | magic             | ASCII `PABR`                                    |
| `+0x04`             | u32          | record_client_ref | As in Layout 4                                  |
| `+0x08`             | u32          | event_banner_ref  | As in Layout 4                                  |
| `+0x0C`             | u32          | cash_shop_ref     | As in Layout 4                                  |
| `+0x10`             | u32          | cash_shop_ref_dup | As in Layout 4                                  |
| `+0x14`             | u32          | cash_shop_ref_dup2 | As in Layout 4                                  |
| `+0x18`             | String Table | string_table      | See String Table                                |
| `string_table+0x00` | u32          | table_start       | Offset of the string table, `0x18`              |
| `string_table+0x04` | u32          | zero              | Always `0`                                      |

## Layout 1

### File Layout

| Offset              | Type         | Field             | Notes                                           |
| ------------------- | ------------ | ----------------- | ----------------------------------------------- |
| `+0x00`             | char[4]      | magic             | ASCII `PABR`                                    |
| `+0x04`             | u32          | record_client_ref | As in Layout 4                                  |
| `+0x08`             | String Table | string_table      | See String Table                                |
| `string_table+0x00` | u32          | table_start       | Offset of the string table, `0x08`              |
| `string_table+0x04` | u32          | zero              | Always `0`                                      |

## URLs

Client 3482:

| Field               | URL                                                                                           |
| ------------------- | --------------------------------------------------------------------------------------------- |
| `record_client_ref` | `https://{branch}{region}recordclient-api-shadowarena.pearlabyss.com`                         |
| `event_banner_ref`  | `https://{branch}{region}game-shadowarena.pearlabyss.com/InGameBanner/Home/EventBanner?language={lang}` |
| `cash_shop_ref`     | `https://{branch}{region}game-shadowarena.pearlabyss.com/InGameBanner/Home/Index?language={lang}&position={pos}` |
| `cash_shop_ref_dup`, `cash_shop_ref_dup2` | the same as `cash_shop_ref` |
| `replay_ref`        | `https://{branch}api-shadowarena.pearlabyss.com/Replay`                                       |
| `payment_ref`       | `https://{branch}payment.pearlabyss.com`                                                      |

## Field Names

The `SA_Web_URL` sheet of the version 1784 server datasheets has seven
columns, `RecordClient`, `RecordServer`, `EventBanner`, `CashShop`, `Policy`,
`Replay` and `Payment`, and one row. The client 1784 file is the same 438
bytes as the client 3482 file. Every URL of the file equals its column in
that row:

| Field                                                        | Column         |
| ------------------------------------------------------------ | -------------- |
| `record_client_ref`                                          | `RecordClient` |
| `event_banner_ref`                                           | `EventBanner`  |
| `cash_shop_ref`, `cash_shop_ref_dup`, `cash_shop_ref_dup2`   | `CashShop`     |
| `replay_ref`                                                 | `Replay`       |
| `payment_ref`                                                | `Payment`      |

The sheet loader reads the one `CashShop` cell three times, so the three
entries always name the same URL. It reads `RecordServer` too, but the file
does not store it (checked in the game code of client 1784). `Policy` is not
in the file either.

## Notes

- The file is the same on clients 1784, 2107, 2765, 3002 and 3482. The
  older layouts hold the first fields only: Layout 1 `record_client_ref`,
  Layout 2 up to `cash_shop_ref_dup2`, Layout 3 up to `replay_ref`.
- The `SA` prefix of the sheet and of [`bgmstatesa.bss`](bgmstatesa_bss.md)
  reads as Shadow Arena, the `*-shadowarena.pearlabyss.com` hosts of the
  URLs.
- No client Lua file of client 3482 names the table, a Shadow Arena URL
  or a `{branch}` placeholder.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layout in `_bss/pabr_values/client_tables.py`, with
  one column per URL and the cash shop URL once.
