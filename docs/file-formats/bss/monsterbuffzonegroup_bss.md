# `monsterbuffzonegroup.bss` Format

## Purpose

Per region a list of structure monsters (totems, guard towers, statues,
altars) and for each one a list of up to five other character keys. On
client 3482 the file has 28 regions, all hunting grounds (Olun's Valley,
Tunkuta, Hystria Ruins, Aakman Temple, Gyfin Rhasia Temple, Roud Sulfur
Works and more); Olun's Golem `21249` in Olun's Valley lists `21250` and
`21253`, Cyclops Statue `21696` in Cyclops Land lists Cyclops `21693`. The
file name ties it to the monster buff zone of
[`monsterbuffzone.bss`](monsterbuffzone_bss.md). The file is a u32 count
and variable rows, with no PABR magic.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes | Records          | Row bytes |
| ------ | -------------- | -------------------------- | ----- | ---------------- | --------- |
| 2      | 3561 and later | `monsterbuffzonegroup.bss` | 1,502 | 28 Row, 34 Entry | 35        |
| 1      | 2243 to 3537   | `monsterbuffzonegroup.bss` | 1,026 | 34 Entry, 28 Row | 21        |

| Layout | File                       | Known           | Unknown       |
| ------ | -------------------------- | --------------- | ------------- |
| 2      | `monsterbuffzonegroup.bss` | 1,260 B (83.9%) | 242 B (16.1%) |
| 1      | `monsterbuffzonegroup.bss` | 784 B (76.4%)   | 242 B (23.6%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 2             | `7dc265017bba`  |
| 3561   | Layout 2             | `7dc265017bba`  |
| 3537   | Layout 1             | `7dc265017bba`  |
| 3483   | Layout 1             | `7dc265017bba`  |
| 3482   | Layout 1             | `7dc265017bba`  |
| 3474   | Layout 1             | `7dc265017bba`  |
| 3473   | Layout 1             | `7dc265017bba`  |
| 3464   | Layout 1             | `7dc265017bba`  |
| 3458   | Layout 1             | `7dc265017bba`  |
| 3454   | Layout 1             | `7dc265017bba`  |
| 3444   | Layout 1             | `7dc265017bba`  |
| 3435   | Layout 1             | `7dc265017bba`  |
| 3426   | Layout 1             | `7dc265017bba`  |
| 3418   | Layout 1             | `7dc265017bba`  |
| 3412   | Layout 1             | `7dc265017bba`  |
| 3402   | Layout 1             | `7dc265017bba`  |
| 3396   | Layout 1             | `7dc265017bba`  |
| 3387   | Layout 1             | `7dc265017bba`  |
| 3381   | Layout 1             | `7dc265017bba`  |
| 3373   | Layout 1             | `7dc265017bba`  |
| 3364   | Layout 1             | `7dc265017bba`  |
| 3356   | Layout 1             | `7dc265017bba`  |
| 3349   | Layout 1             | `7dc265017bba`  |
| 3342   | Layout 1             | `7dc265017bba`  |
| 3335   | Layout 1             | `7dc265017bba`  |
| 3326   | Layout 1             | `7dc265017bba`  |
| 3321   | Layout 1             | `7dc265017bba`  |
| 3314   | Layout 1             | `7dc265017bba`  |
| 3303   | Layout 1             | `7dc265017bba`  |
| 3302   | Layout 1             | `7dc265017bba`  |
| 3293   | Layout 1             | `7dc265017bba`  |
| 3283   | Layout 1             | `7dc265017bba`  |
| 3275   | Layout 1             | `7dc265017bba`  |
| 3267   | Layout 1             | `7dc265017bba`  |
| 3258   | Layout 1             | `7dc265017bba`  |
| 3251   | Layout 1             | `7dc265017bba`  |
| 3242   | Layout 1             | `7dc265017bba`  |
| 3235   | Layout 1             | `7dc265017bba`  |
| 3229   | Layout 1             | `7dc265017bba`  |
| 3212   | Layout 1             | `7dc265017bba`  |
| 3203   | Layout 1             | `7dc265017bba`  |
| 3193   | Layout 1             | `7dc265017bba`  |
| 3186   | Layout 1             | `7dc265017bba`  |
| 3177   | Layout 1             | `7dc265017bba`  |
| 3169   | Layout 1             | `7dc265017bba`  |
| 3158   | Layout 1             | `7dc265017bba`  |
| 3151   | Layout 1             | `7dc265017bba`  |
| 3144   | Layout 1             | `7dc265017bba`  |
| 3133   | Layout 1             | `7dc265017bba`  |
| 3125   | Layout 1             | `7dc265017bba`  |
| 3118   | Layout 1             | `7dc265017bba`  |
| 3111   | Layout 1             | `7dc265017bba`  |
| 3103   | Layout 1             | `7dc265017bba`  |
| 3095   | Layout 1             | `7dc265017bba`  |
| 3086   | Layout 1             | `7dc265017bba`  |
| 3072   | Layout 1             | `7dc265017bba`  |
| 3062   | Layout 1             | `7dc265017bba`  |
| 3052   | Layout 1             | `7dc265017bba`  |
| 3045   | Layout 1             | `7dc265017bba`  |
| 3037   | Layout 1             | `7dc265017bba`  |
| 3030   | Layout 1             | `7dc265017bba`  |
| 3021   | Layout 1             | `7dc265017bba`  |
| 3012   | Layout 1             | `7dc265017bba`  |
| 3002   | Layout 1             | `7dc265017bba`  |
| 2995   | Layout 1             | `7dc265017bba`  |
| 2987   | Layout 1             | `7dc265017bba`  |
| 2978   | Layout 1             | `7dc265017bba`  |
| 2970   | Layout 1             | `7dc265017bba`  |
| 2959   | Layout 1             | `7dc265017bba`  |
| 2951   | Layout 1             | `7dc265017bba`  |
| 2942   | Layout 1             | `7dc265017bba`  |
| 2935   | Layout 1             | `7dc265017bba`  |
| 2932   | Layout 1             | `7dc265017bba`  |
| 2923   | Layout 1             | `7dc265017bba`  |
| 2919   | Layout 1             | `7dc265017bba`  |
| 2907   | Layout 1             | `7dc265017bba`  |
| 2900   | Layout 1             | `7dc265017bba`  |
| 2891   | Layout 1             | `7dc265017bba`  |
| 2882   | Layout 1             | `7dc265017bba`  |
| 2872   | Layout 1             | `7dc265017bba`  |
| 2863   | Layout 1             | `7dc265017bba`  |
| 2855   | Layout 1             | `7dc265017bba`  |
| 2849   | Layout 1             | `7dc265017bba`  |
| 2844   | Layout 1             | `7dc265017bba`  |
| 2834   | Layout 1             | `7dc265017bba`  |
| 2825   | Layout 1             | `7dc265017bba`  |
| 2819   | Layout 1             | `7dc265017bba`  |
| 2811   | Layout 1             | `7dc265017bba`  |
| 2803   | Layout 1             | `7dc265017bba`  |
| 2794   | Layout 1             | `7dc265017bba`  |
| 2783   | Layout 1             | `7dc265017bba`  |
| 2774   | Layout 1             | `7dc265017bba`  |
| 2765   | Layout 1             | `7dc265017bba`  |
| 2756   | Layout 1             | `7dc265017bba`  |
| 2750   | Layout 1             | `7dc265017bba`  |
| 2743   | Layout 1             | `7dc265017bba`  |
| 2736   | Layout 1             | `7dc265017bba`  |
| 2726   | Layout 1             | `7dc265017bba`  |
| 2717   | Layout 1             | `7dc265017bba`  |
| 2709   | Layout 1             | `7dc265017bba`  |
| 2703   | Layout 1             | `7dc265017bba`  |
| 2695   | Layout 1             | `7dc265017bba`  |
| 2684   | Layout 1             | `7dc265017bba`  |
| 2672   | Layout 1             | `7dc265017bba`  |
| 2665   | Layout 1             | `7dc265017bba`  |
| 2657   | Layout 1             | `7dc265017bba`  |
| 2649   | Layout 1             | `7dc265017bba`  |
| 2644   | Layout 1             | `7dc265017bba`  |
| 2637   | Layout 1             | `7dc265017bba`  |
| 2629   | Layout 1             | `7dc265017bba`  |
| 2619   | Layout 1             | `7dc265017bba`  |
| 2612   | Layout 1             | `7dc265017bba`  |
| 2606   | Layout 1             | `7dc265017bba`  |
| 2602   | Layout 1             | `7dc265017bba`  |
| 2601   | Layout 1             | `7dc265017bba`  |
| 2592   | Layout 1             | `7dc265017bba`  |
| 2583   | Layout 1             | `7dc265017bba`  |
| 2575   | Layout 1             | `7dc265017bba`  |
| 2567   | Layout 1             | `7dc265017bba`  |
| 2560   | Layout 1             | `7dc265017bba`  |
| 2553   | Layout 1             | `7dc265017bba`  |
| 2545   | Layout 1             | `7dc265017bba`  |
| 2538   | Layout 1             | `7dc265017bba`  |
| 2529   | Layout 1             | `7dc265017bba`  |
| 2519   | Layout 1             | `7dc265017bba`  |
| 2513   | Layout 1             | `7dc265017bba`  |
| 2510   | Layout 1             | `7dc265017bba`  |
| 2507   | Layout 1             | `7dc265017bba`  |
| 2503   | Layout 1             | `7dc265017bba`  |
| 2498   | Layout 1             | `7dc265017bba`  |
| 2492   | Layout 1             | `7dc265017bba`  |
| 2487   | Layout 1             | `7dc265017bba`  |
| 2480   | Layout 1             | `7dc265017bba`  |
| 2474   | Layout 1             | `7dc265017bba`  |
| 2468   | Layout 1             | `7dc265017bba`  |
| 2460   | Layout 1             | `7dc265017bba`  |
| 2453   | Layout 1             | `7dc265017bba`  |
| 2444   | Layout 1             | `7dc265017bba`  |
| 2438   | Layout 1             | `7dc265017bba`  |
| 2434   | Layout 1             | `7dc265017bba`  |
| 2429   | Layout 1             | `7dc265017bba`  |
| 2421   | Layout 1             | `7dc265017bba`  |
| 2414   | Layout 1             | `7dc265017bba`  |
| 2407   | Layout 1             | `7dc265017bba`  |
| 2401   | Layout 1             | `7dc265017bba`  |
| 2397   | Layout 1             | `7dc265017bba`  |
| 2393   | Layout 1             | `7dc265017bba`  |
| 2384   | Layout 1             | `7dc265017bba`  |
| 2378   | Layout 1             | `7dc265017bba`  |
| 2372   | Layout 1             | `7dc265017bba`  |
| 2358   | Layout 1             | `7dc265017bba`  |
| 2352   | Layout 1             | `7dc265017bba`  |
| 2347   | Layout 1             | `7dc265017bba`  |
| 2343   | Layout 1             | `7dc265017bba`  |
| 2335   | Layout 1             | `7dc265017bba`  |
| 2327   | Layout 1             | `7dc265017bba`  |
| 2324   | Layout 1             | `7dc265017bba`  |
| 2319   | Layout 1             | `7dc265017bba`  |
| 2313   | Layout 1             | `7dc265017bba`  |
| 2308   | Layout 1             | `7dc265017bba`  |
| 2302   | Layout 1             | `7dc265017bba`  |
| 2295   | Layout 1             | `7dc265017bba`  |
| 2290   | Layout 1             | `7dc265017bba`  |
| 2284   | Layout 1             | `7dc265017bba`  |
| 2276   | Layout 1             | `7dc265017bba`  |
| 2269   | Layout 1             | `7dc265017bba`  |
| 2259   | No documented layout | `7dc265017bba`  |
| 2250   | Layout 1             | `7dc265017bba`  |
| 2243   | Layout 1             | `7dc265017bba`  |
| 2235   | No file              | `7dc265017bba`  |
| 2229   | No file              | `7dc265017bba`  |
| 2224   | No file              | `7dc265017bba`  |
| 2218   | No file              | `7dc265017bba`  |
| 2215   | No file              | `7dc265017bba`  |
| 2207   | No file              | `7dc265017bba`  |
| 2203   | No file              | `7dc265017bba`  |
| 2196   | No file              | `7dc265017bba`  |
| 2192   | No file              | `7dc265017bba`  |
| 2189   | No file              | `7dc265017bba`  |
| 2183   | No file              | `7dc265017bba`  |
| 2179   | No file              | `7dc265017bba`  |
| 2171   | No file              | `7dc265017bba`  |
| 2163   | No file              | `7dc265017bba`  |
| 2156   | No file              | `7dc265017bba`  |
| 2151   | No file              | `7dc265017bba`  |
| 2147   | No file              | `7dc265017bba`  |
| 2142   | No file              | `7dc265017bba`  |
| 2138   | No file              | `7dc265017bba`  |
| 2134   | No file              | `7dc265017bba`  |
| 2130   | No file              | `7dc265017bba`  |
| 2122   | No file              | `7dc265017bba`  |
| 2107   | No file              | `7dc265017bba`  |
| 2098   | No file              | `7dc265017bba`  |
| 2089   | No file              | `7dc265017bba`  |
| 2081   | No file              | `7dc265017bba`  |
| 2073   | No file              | `7dc265017bba`  |
| 2067   | No file              | `7dc265017bba`  |
| 2063   | No file              | `7dc265017bba`  |
| 2059   | No file              | `7dc265017bba`  |
| 2052   | No file              | `7dc265017bba`  |
| 2044   | No file              | `7dc265017bba`  |
| 2039   | No file              | `7dc265017bba`  |
| 2032   | No file              | `7dc265017bba`  |
| 2025   | No file              | `7dc265017bba`  |
| 2011   | No file              | `7dc265017bba`  |
| 2005   | No file              | `7dc265017bba`  |
| 2000   | No file              | `7dc265017bba`  |
| 1996   | No file              | `7dc265017bba`  |
| 1991   | No file              | `7dc265017bba`  |
| 1985   | No file              | `7dc265017bba`  |
| 1980   | No file              | `7dc265017bba`  |
| 1969   | No file              | `7dc265017bba`  |
| 1964   | No file              | `7dc265017bba`  |
| 1958   | No file              | `7dc265017bba`  |
| 1950   | No file              | `7dc265017bba`  |
| 1945   | No file              | `7dc265017bba`  |
| 1937   | No file              | `7dc265017bba`  |
| 1933   | No file              | `7dc265017bba`  |
| 1927   | No file              | `7dc265017bba`  |
| 1921   | No file              | `7dc265017bba`  |
| 1914   | No file              | `7dc265017bba`  |
| 1908   | No file              | `7dc265017bba`  |
| 1897   | No file              | `7dc265017bba`  |
| 1892   | No file              | `7dc265017bba`  |
| 1886   | No file              | `7dc265017bba`  |
| 1881   | No file              | `7dc265017bba`  |
| 1871   | No file              | `7dc265017bba`  |
| 1866   | No file              | `7dc265017bba`  |
| 1862   | No file              | `7dc265017bba`  |
| 1854   | No file              | `7dc265017bba`  |
| 1846   | No file              | `7dc265017bba`  |
| 1838   | No file              | `7dc265017bba`  |
| 1832   | No file              | `7dc265017bba`  |
| 1826   | No file              | `7dc265017bba`  |
| 1822   | No file              | `7dc265017bba`  |
| 1818   | No file              | `7dc265017bba`  |
| 1804   | No file              | `7dc265017bba`  |
| 1794   | No file              | `7dc265017bba`  |
| 1790   | No file              | `7dc265017bba`  |
| 1784   | No file              | `7dc265017bba`  |
| 1774   | No file              | `7dc265017bba`  |
| 1771   | No file              | `7dc265017bba`  |
| 1762   | No file              | `7dc265017bba`  |
| 1759   | No file              | `7dc265017bba`  |
| 1754   | No file              | `7dc265017bba`  |
| 1749   | No file              | `7dc265017bba`  |
| 1743   | No file              | `7dc265017bba`  |
| 1737   | No file              | `7dc265017bba`  |
| 1731   | No file              | `7dc265017bba`  |
| 1725   | No file              | `7dc265017bba`  |
| 1717   | No file              | `7dc265017bba`  |
| 1710   | No file              | `7dc265017bba`  |
| 1704   | No file              | `7dc265017bba`  |
| 1698   | No file              | `7dc265017bba`  |
| 1690   | No file              | `7dc265017bba`  |
| 1685   | No file              | `7dc265017bba`  |
| 1680   | No file              | `7dc265017bba`  |
| 1674   | No file              | `7dc265017bba`  |
| 1668   | No file              | `7dc265017bba`  |
| 1659   | No file              | `7dc265017bba`  |
| 1649   | No file              | `7dc265017bba`  |
| 1642   | No file              | `7dc265017bba`  |
| 1636   | No file              | `7dc265017bba`  |
| 1628   | No file              | `7dc265017bba`  |
| 1622   | No file              | `7dc265017bba`  |
| 1614   | No file              | `7dc265017bba`  |
| 1608   | No file              | `7dc265017bba`  |
| 1602   | No file              | `7dc265017bba`  |
| 1598   | No file              | `7dc265017bba`  |
| 1594   | No file              | `7dc265017bba`  |
| 1590   | No file              | `7dc265017bba`  |
| 1587   | No file              | `7dc265017bba`  |
| 1584   | No file              | `7dc265017bba`  |
| 1579   | No file              | `7dc265017bba`  |
| 1572   | No file              | `7dc265017bba`  |
| 1565   | No file              | `7dc265017bba`  |
| 1559   | No file              | `7dc265017bba`  |
| 1554   | No file              | `7dc265017bba`  |
| 1547   | No file              | `7dc265017bba`  |
| 1537   | No file              | `7dc265017bba`  |
| 1529   | No file              | `7dc265017bba`  |
| 1524   | No file              | `7dc265017bba`  |
| 1519   | No file              | `7dc265017bba`  |
| 1509   | No file              | `7dc265017bba`  |
| 1506   | No file              | `7dc265017bba`  |
| 1504   | No file              | `7dc265017bba`  |
| 1500   | No file              | `7dc265017bba`  |
| 1493   | No file              | `7dc265017bba`  |
| 1489   | No file              | `7dc265017bba`  |
| 1485   | No file              | `7dc265017bba`  |
| 1481   | No file              | `7dc265017bba`  |
| 1474   | No file              | `7dc265017bba`  |
| 1466   | No file              | `7dc265017bba`  |
| 1462   | No file              | `7dc265017bba`  |
| 1459   | No file              | `7dc265017bba`  |
| 1453   | No file              | `7dc265017bba`  |
| 1450   | No file              | `7dc265017bba`  |
| 1445   | No file              | `7dc265017bba`  |
| 1439   | No file              | `7dc265017bba`  |
| 1433   | No file              | `7dc265017bba`  |
| 1430   | No file              | `7dc265017bba`  |
| 1426   | No file              | `7dc265017bba`  |
| 1421   | No file              | `7dc265017bba`  |
| 1417   | No file              | `7dc265017bba`  |
| 1416   | No file              | `7dc265017bba`  |
| 1409   | No file              | `7dc265017bba`  |
| 1405   | No file              | `7dc265017bba`  |
| 1401   | No file              | `7dc265017bba`  |
| 1396   | No file              | `7dc265017bba`  |
| 1391   | No file              | `7dc265017bba`  |
| 1390   | No file              | `7dc265017bba`  |
| 1386   | No file              | `7dc265017bba`  |
| 1381   | No file              | `7dc265017bba`  |
| 1379   | No file              | `7dc265017bba`  |
| 1372   | No file              | `7dc265017bba`  |
| 1366   | No file              | `7dc265017bba`  |
| 1364   | No file              | `7dc265017bba`  |
| 1363   | No file              | `7dc265017bba`  |
| 1360   | No file              | `7dc265017bba`  |
| 1358   | No file              | `7dc265017bba`  |
| 1355   | No file              | `7dc265017bba`  |
| 1351   | No file              | `7dc265017bba`  |
| 1348   | No file              | `7dc265017bba`  |
| 1346   | No file              | `7dc265017bba`  |
| 1341   | No file              | `7dc265017bba`  |
| 1340   | No file              | `7dc265017bba`  |
| 1338   | No file              | `7dc265017bba`  |
| 1335   | No file              | `7dc265017bba`  |
| 1333   | No file              | `7dc265017bba`  |
| 1329   | No file              | `7dc265017bba`  |
| 1327   | No file              | `7dc265017bba`  |
| 1324   | No file              | `7dc265017bba`  |
| 1321   | No file              | `7dc265017bba`  |
| 1319   | No file              | `7dc265017bba`  |
| 1318   | No file              | `7dc265017bba`  |
| 1316   | No file              | `7dc265017bba`  |
| 1313   | No file              | `7dc265017bba`  |
| 1311   | No file              | `7dc265017bba`  |
| 1309   | No file              | `7dc265017bba`  |
| 1304   | No file              | `7dc265017bba`  |
| 1292   | No file              | `7dc265017bba`  |
| 1286   | No file              | `7dc265017bba`  |
| 1280   | No file              | `7dc265017bba`  |
| 1276   | No file              | `7dc265017bba`  |
| 1267   | No file              | `7dc265017bba`  |
| 1261   | No file              | `7dc265017bba`  |
| 1256   | No file              | `7dc265017bba`  |
| 1250   | No file              | `7dc265017bba`  |
| 1246   | No file              | `7dc265017bba`  |
| 1239   | No file              | `7dc265017bba`  |
| 1230   | No file              | `7dc265017bba`  |
| 1226   | No file              | `7dc265017bba`  |
| 1220   | No file              | `7dc265017bba`  |
| 1217   | No file              | `7dc265017bba`  |
| 1211   | No file              | `7dc265017bba`  |
| 1210   | No file              | `7dc265017bba`  |
| 1208   | No file              | `7dc265017bba`  |
| 1203   | No file              | `7dc265017bba`  |
| 1197   | No file              | `7dc265017bba`  |
| 1194   | No file              | `7dc265017bba`  |
| 1192   | No file              | `7dc265017bba`  |
| 1187   | No file              | `7dc265017bba`  |
| 1183   | No file              | `7dc265017bba`  |
| 1177   | No file              | `7dc265017bba`  |
| 1173   | No file              | `7dc265017bba`  |
| 1167   | No file              | `7dc265017bba`  |
| 1164   | No file              | `7dc265017bba`  |
| 1156   | No file              | `7dc265017bba`  |
| 1149   | No file              | `7dc265017bba`  |
| 1144   | No file              | `7dc265017bba`  |
| 1137   | No file              | `7dc265017bba`  |
| 1132   | No file              | `7dc265017bba`  |
| 1127   | No file              | `7dc265017bba`  |
| 1122   | No file              | `7dc265017bba`  |
| 1118   | No file              | `7dc265017bba`  |
| 1114   | No file              | `7dc265017bba`  |
| 1109   | No file              | `7dc265017bba`  |
| 1102   | No file              | `7dc265017bba`  |
| 1096   | No file              | `7dc265017bba`  |
| 1088   | No file              | `7dc265017bba`  |
| 1081   | No file              | `7dc265017bba`  |
| 1076   | No file              | `7dc265017bba`  |
| 1069   | No file              | `7dc265017bba`  |
| 1064   | No file              | `7dc265017bba`  |
| 1058   | No file              | `7dc265017bba`  |
| 1051   | No file              | `7dc265017bba`  |
| 1044   | No file              | `7dc265017bba`  |
| 1036   | No file              | `7dc265017bba`  |
| 1026   | No file              | `7dc265017bba`  |
| 1016   | No file              | `7dc265017bba`  |
| 1009   | No file              | `7dc265017bba`  |
| 1005   | No file              | `7dc265017bba`  |
| 1000   | No file              | `7dc265017bba`  |
| 998    | No file              | `7dc265017bba`  |
| 990    | No file              | `7dc265017bba`  |
| 979    | No file              | `7dc265017bba`  |
| 972    | No file              | `7dc265017bba`  |
| 963    | No file              | `7dc265017bba`  |
| 955    | No file              | `7dc265017bba`  |
| 946    | No file              | `7dc265017bba`  |
| 938    | No file              | `7dc265017bba`  |
| 927    | No file              | `7dc265017bba`  |
| 911    | No file              | `7dc265017bba`  |
| 904    | No file              | `7dc265017bba`  |
| 899    | No file              | `7dc265017bba`  |
| 894    | No file              | `7dc265017bba`  |
| 885    | No file              | `7dc265017bba`  |
| 879    | No file              | `7dc265017bba`  |
| 872    | No file              | `7dc265017bba`  |
| 864    | No file              | `7dc265017bba`  |
| 855    | No file              | `7dc265017bba`  |
| 853    | No file              | `7dc265017bba`  |
| 845    | No file              | `7dc265017bba`  |
| 837    | No file              | `7dc265017bba`  |
| 829    | No file              | `7dc265017bba`  |
| 822    | No file              | `7dc265017bba`  |
| 814    | No file              | `7dc265017bba`  |
| 805    | No file              | `7dc265017bba`  |
| 794    | No file              | `7dc265017bba`  |
| 787    | No file              | `7dc265017bba`  |
| 780    | No file              | `7dc265017bba`  |
| 771    | No file              | `7dc265017bba`  |
| 760    | No file              | `7dc265017bba`  |
| 748    | No file              | `7dc265017bba`  |
| 741    | No file              | `7dc265017bba`  |
| 736    | No file              | `7dc265017bba`  |
| 731    | No file              | `7dc265017bba`  |
| 723    | No file              | `7dc265017bba`  |
| 711    | No file              | `7dc265017bba`  |
| 707    | No file              | `7dc265017bba`  |
| 697    | No file              | `7dc265017bba`  |
| 689    | No file              | `7dc265017bba`  |
| 683    | No file              | `7dc265017bba`  |
| 678    | No file              | `7dc265017bba`  |
| 670    | No file              | `7dc265017bba`  |
| 661    | No file              | `7dc265017bba`  |
| 656    | No file              | `7dc265017bba`  |
| 652    | No file              | `7dc265017bba`  |
| 643    | No file              | `7dc265017bba`  |
| 637    | No file              | `7dc265017bba`  |
| 630    | No file              | `7dc265017bba`  |
| 627    | No file              | `7dc265017bba`  |
| 621    | No file              | `7dc265017bba`  |
| 617    | No file              | `7dc265017bba`  |
| 615    | No file              | `7dc265017bba`  |
| 606    | No file              | `7dc265017bba`  |
| 599    | No file              | `7dc265017bba`  |
| 592    | No file              | `7dc265017bba`  |
| 586    | No file              | `7dc265017bba`  |
| 577    | No file              | `7dc265017bba`  |
| 569    | No file              | `7dc265017bba`  |
| 561    | No file              | `7dc265017bba`  |
| 554    | No file              | `7dc265017bba`  |
| 542    | No file              | `7dc265017bba`  |
| 532    | No file              | `7dc265017bba`  |
| 531    | No file              | `7dc265017bba`  |
| 526    | No file              | `7dc265017bba`  |
| 521    | No file              | `7dc265017bba`  |
| 517    | No file              | `7dc265017bba`  |
| 510    | No file              | `7dc265017bba`  |
| 508    | No file              | `7dc265017bba`  |
| 504    | No file              | `7dc265017bba`  |
| 497    | No file              | `7dc265017bba`  |
| 491    | No file              | `7dc265017bba`  |
| 485    | No file              | `7dc265017bba`  |
| 478    | No file              | `7dc265017bba`  |
| 472    | No file              | `7dc265017bba`  |
| 466    | No file              | `7dc265017bba`  |
| 457    | No file              | `7dc265017bba`  |
| 452    | No file              | `7dc265017bba`  |
| 449    | No file              | `7dc265017bba`  |
| 435    | No file              | `7dc265017bba`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role |
| ---------------------------- | -------- | ---- |
| `languagedata_en.loc`        | Optional | Region names (LOC type 17) and character names (LOC type 6) |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened the character keys of an entry to u32: `character_key`, its
copy and `character_keys`. The hex in an `unknown_<hex>` name is the offset in
Layout 1.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

### Row (variable: 11 bytes + entries)

| Offset  | Type               | Field       | Notes |
| ------- | ------------------ | ----------- | ----- |
| `+0x00` | u16                | region_key  | `regioninfo.bss` region key; unique, not sorted |
| `+0x02` | u32                | unknown_02  | `1` on every row (client 3482) |
| `+0x06` | u8                 | unknown_06  | `0` on every row |
| `+0x07` | u32                | entry_count | Number of entries, `1` or `2` |
| `+0x0B` | Entry[entry_count] | entries     | See Entry |

### Entry (variable: 15 bytes + list)

| Offset  | Type                   | Field             | Notes |
| ------- | ---------------------- | ----------------- | ----- |
| `+0x00` | u32                    | character_key     | `characterstatic.dbss` character key of a structure monster |
| `+0x04` | u8                     | unknown_02        | `0` on every entry |
| `+0x05` | u32                    | character_key_dup | Equals `character_key` on every entry |
| `+0x09` | u16                    | unknown_05        | Equals the row's `region_key` on every entry |
| `+0x0B` | u32                    | character_count   | `5` on every entry |
| `+0x0F` | u32[character_count]   | character_keys    | Character keys, the unused slots `0` (client 3482) |

## Layout 1

The character keys of an entry are u16.

### Entry (variable: 11 bytes + list)

| Offset  | Type                   | Field             | Notes |
| ------- | ---------------------- | ----------------- | ----- |
| `+0x00` | u16                    | character_key | |
| `+0x02` | u8                     | unknown_02 | |
| `+0x03` | u16                    | character_key_dup | |
| `+0x05` | u16                    | unknown_05 | |
| `+0x07` | u32                    | character_count | |
| `+0x0B` | u16[character_count]   | character_keys | |

## Regions (Client 3482)

| Structure monster                  | Listed characters             | Regions |
| ---------------------------------- | ----------------------------- | ------- |
| Olun's Golem `21249`               | `21250`, `21253`              | 958, 1030, 1041, 1058 |
| Turo Totem `21618`, Turo Charm `21617` | `21500`, `21499`          | 965, 967, 1013, 1032, 1034, 1049 |
| Eye of Despair `20411`             | `21630`                       | 962, 1047, 1051 |
| Rift Seed `20000`                  | `21100`, `21105`              | 743 |
| Gyfin Rhasia Tower of Carnage `28470` | `28471`                    | 739, 740 |
| Mirumok Lookout `21634`            | `21635`                       | 729, 732 |
| Jail Alarm Device `22599`          | `22491`                       | 691 |
| Hystria Guard Tower `22489`        | `22598`                       | 689 |
| Aakman Illusion Statue `22595`     | `22597`                       | 688 |
| Argos Obsidian Altar `21141`       | `21140`                       | 622, 625 |
| Cadry Cannon `21660`               | `21666`                       | 579, 631 |
| Cyclops Statue `21696`             | Cyclops `21693`               | 249 |
| Lava Phlogiston Condenser `22896`  | `22493`                       | 418, 420 |

Every listed character has the name of its structure monster, except
Cyclops `21693`. The two Turo entries are always together.

## Field Names

`region_key` resolves to a LOC type 17 region name on all 28 rows, and the
regions hold the structure monsters of their entries (Turo Totem in Tunkuta,
Lava Phlogiston Condenser in Roud Sulfur Works). The character keys resolve
to LOC type 6 names. The file is not in client 1784, no sheet of the version
1784 server datasheets has a column with `BuffZone` in its name, and no
client Lua function on client 3482 reads the table, so the other fields keep
`unknown_` names.

## Notes

- The file is in client 2250 and later. Client 2519 has 19 rows, and its
  `character_keys` hold five keys on every entry: the first key repeated
  (`22493` five times), or other keys (`21250, 21068, 21650, 21660,
  21669` for Olun's Golem, where client 2765 and later have `21250, 0, 0,
  0, 0`).

## Open Questions

### What the Listed Characters Are

The listed characters carry the structure monster's name (Olun's Golem
`21250` and `21253` for `21249`), except the Cyclops listed for the
Cyclops Statue. They could be the forms the structure takes while a
monster buff zone is active, or the monsters it summons; the file and
the Lua show neither.

### unknown_02 and unknown_06

`1` and `0` on every row of every client that has the file. Whether
`unknown_02` is a count of something with `unknown_06` its only entry is
open.
