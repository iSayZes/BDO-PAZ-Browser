# `*.pcm` Simple Mesh Format

## Purpose

A triangle mesh with positions only: no materials, texture names or UVs. On client 3483, 14,281 of the 14,319 `.pcm` files sit next to a [`*.pam`](mesh_pam.md) of the same path under `object/`, and 14,156 of 14,280 of those hold fewer triangles than their `.pam`. sibercat/PAZ-Unpacker reads them as collision hulls; that use is not confirmed here. The Model tab of the browser draws them untextured (`PAZ-Parser/par_mesh.py`). Byte `0x04` of the `PAR ` header is `0x11`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients       | File                 | Bytes | Records | Row bytes |
| ------ | ------------- | -------------------- | ----- | ------- | --------- |
| 1      | 491 and later | `ex_ogremine_01.pcm` | 2,004 | -       | -         |

| Layout | File                 | Known           | Unknown     |
| ------ | -------------------- | --------------- | ----------- |
| 1      | `ex_ogremine_01.pcm` | 1,994 B (99.5%) | 10 B (0.5%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `6d252fa3b696`  |
| 3561   | Layout 1             | `6d252fa3b696`  |
| 3537   | Layout 1             | `6d252fa3b696`  |
| 3483   | Layout 1             | `6d252fa3b696`  |
| 3482   | Layout 1             | `6d252fa3b696`  |
| 3474   | Layout 1             | `6d252fa3b696`  |
| 3473   | Layout 1             | `6d252fa3b696`  |
| 3464   | Layout 1             | `6d252fa3b696`  |
| 3458   | Layout 1             | `6d252fa3b696`  |
| 3454   | Layout 1             | `6d252fa3b696`  |
| 3444   | Layout 1             | `6d252fa3b696`  |
| 3435   | Layout 1             | `6d252fa3b696`  |
| 3426   | Layout 1             | `6d252fa3b696`  |
| 3418   | Layout 1             | `6d252fa3b696`  |
| 3412   | Layout 1             | `6d252fa3b696`  |
| 3402   | Layout 1             | `6d252fa3b696`  |
| 3396   | Layout 1             | `6d252fa3b696`  |
| 3387   | Layout 1             | `6d252fa3b696`  |
| 3381   | Layout 1             | `6d252fa3b696`  |
| 3373   | Layout 1             | `6d252fa3b696`  |
| 3364   | Layout 1             | `6d252fa3b696`  |
| 3356   | Layout 1             | `6d252fa3b696`  |
| 3349   | Layout 1             | `6d252fa3b696`  |
| 3342   | Layout 1             | `6d252fa3b696`  |
| 3335   | Layout 1             | `6d252fa3b696`  |
| 3326   | Layout 1             | `6d252fa3b696`  |
| 3321   | Layout 1             | `6d252fa3b696`  |
| 3314   | Layout 1             | `6d252fa3b696`  |
| 3303   | Layout 1             | `6d252fa3b696`  |
| 3302   | Layout 1             | `6d252fa3b696`  |
| 3293   | Layout 1             | `6d252fa3b696`  |
| 3283   | Layout 1             | `6d252fa3b696`  |
| 3275   | Layout 1             | `6d252fa3b696`  |
| 3267   | Layout 1             | `6d252fa3b696`  |
| 3258   | Layout 1             | `6d252fa3b696`  |
| 3251   | Layout 1             | `6d252fa3b696`  |
| 3242   | Layout 1             | `6d252fa3b696`  |
| 3235   | Layout 1             | `6d252fa3b696`  |
| 3229   | Layout 1             | `6d252fa3b696`  |
| 3212   | Layout 1             | `6d252fa3b696`  |
| 3203   | Layout 1             | `6d252fa3b696`  |
| 3193   | Layout 1             | `6d252fa3b696`  |
| 3186   | Layout 1             | `6d252fa3b696`  |
| 3177   | Layout 1             | `6d252fa3b696`  |
| 3169   | Layout 1             | `6d252fa3b696`  |
| 3158   | Layout 1             | `6d252fa3b696`  |
| 3151   | Layout 1             | `6d252fa3b696`  |
| 3144   | Layout 1             | `6d252fa3b696`  |
| 3133   | Layout 1             | `6d252fa3b696`  |
| 3125   | Layout 1             | `6d252fa3b696`  |
| 3118   | Layout 1             | `6d252fa3b696`  |
| 3111   | Layout 1             | `6d252fa3b696`  |
| 3103   | Layout 1             | `6d252fa3b696`  |
| 3095   | Layout 1             | `6d252fa3b696`  |
| 3086   | Layout 1             | `6d252fa3b696`  |
| 3072   | Layout 1             | `6d252fa3b696`  |
| 3062   | Layout 1             | `6d252fa3b696`  |
| 3052   | Layout 1             | `6d252fa3b696`  |
| 3045   | Layout 1             | `6d252fa3b696`  |
| 3037   | Layout 1             | `6d252fa3b696`  |
| 3030   | Layout 1             | `6d252fa3b696`  |
| 3021   | Layout 1             | `6d252fa3b696`  |
| 3012   | Layout 1             | `6d252fa3b696`  |
| 3002   | Layout 1             | `6d252fa3b696`  |
| 2995   | Layout 1             | `6d252fa3b696`  |
| 2987   | Layout 1             | `6d252fa3b696`  |
| 2978   | Layout 1             | `6d252fa3b696`  |
| 2970   | Layout 1             | `6d252fa3b696`  |
| 2959   | Layout 1             | `6d252fa3b696`  |
| 2951   | Layout 1             | `6d252fa3b696`  |
| 2942   | Layout 1             | `6d252fa3b696`  |
| 2935   | Layout 1             | `6d252fa3b696`  |
| 2932   | Layout 1             | `6d252fa3b696`  |
| 2923   | Layout 1             | `6d252fa3b696`  |
| 2919   | Layout 1             | `6d252fa3b696`  |
| 2907   | Layout 1             | `6d252fa3b696`  |
| 2900   | Layout 1             | `6d252fa3b696`  |
| 2891   | Layout 1             | `6d252fa3b696`  |
| 2882   | Layout 1             | `6d252fa3b696`  |
| 2872   | Layout 1             | `6d252fa3b696`  |
| 2863   | Layout 1             | `6d252fa3b696`  |
| 2855   | Layout 1             | `6d252fa3b696`  |
| 2849   | Layout 1             | `6d252fa3b696`  |
| 2844   | Layout 1             | `6d252fa3b696`  |
| 2834   | Layout 1             | `6d252fa3b696`  |
| 2825   | Layout 1             | `6d252fa3b696`  |
| 2819   | Layout 1             | `6d252fa3b696`  |
| 2811   | Layout 1             | `6d252fa3b696`  |
| 2803   | Layout 1             | `6d252fa3b696`  |
| 2794   | Layout 1             | `6d252fa3b696`  |
| 2783   | Layout 1             | `6d252fa3b696`  |
| 2774   | Layout 1             | `6d252fa3b696`  |
| 2765   | Layout 1             | `6d252fa3b696`  |
| 2756   | Layout 1             | `6d252fa3b696`  |
| 2750   | Layout 1             | `6d252fa3b696`  |
| 2743   | Layout 1             | `6d252fa3b696`  |
| 2736   | Layout 1             | `6d252fa3b696`  |
| 2726   | Layout 1             | `6d252fa3b696`  |
| 2717   | Layout 1             | `6d252fa3b696`  |
| 2709   | Layout 1             | `6d252fa3b696`  |
| 2703   | Layout 1             | `6d252fa3b696`  |
| 2695   | Layout 1             | `6d252fa3b696`  |
| 2684   | Layout 1             | `6d252fa3b696`  |
| 2672   | Layout 1             | `6d252fa3b696`  |
| 2665   | Layout 1             | `6d252fa3b696`  |
| 2657   | Layout 1             | `6d252fa3b696`  |
| 2649   | Layout 1             | `6d252fa3b696`  |
| 2644   | Layout 1             | `6d252fa3b696`  |
| 2637   | Layout 1             | `6d252fa3b696`  |
| 2629   | Layout 1             | `6d252fa3b696`  |
| 2619   | Layout 1             | `6d252fa3b696`  |
| 2612   | Layout 1             | `6d252fa3b696`  |
| 2606   | Layout 1             | `6d252fa3b696`  |
| 2602   | Layout 1             | `6d252fa3b696`  |
| 2601   | Layout 1             | `6d252fa3b696`  |
| 2592   | Layout 1             | `6d252fa3b696`  |
| 2583   | Layout 1             | `6d252fa3b696`  |
| 2575   | Layout 1             | `6d252fa3b696`  |
| 2567   | Layout 1             | `6d252fa3b696`  |
| 2560   | Layout 1             | `6d252fa3b696`  |
| 2553   | Layout 1             | `6d252fa3b696`  |
| 2545   | Layout 1             | `6d252fa3b696`  |
| 2538   | Layout 1             | `6d252fa3b696`  |
| 2529   | Layout 1             | `6d252fa3b696`  |
| 2519   | Layout 1             | `6d252fa3b696`  |
| 2513   | Layout 1             | `6d252fa3b696`  |
| 2510   | Layout 1             | `6d252fa3b696`  |
| 2507   | Layout 1             | `6d252fa3b696`  |
| 2503   | Layout 1             | `6d252fa3b696`  |
| 2498   | Layout 1             | `6d252fa3b696`  |
| 2492   | Layout 1             | `6d252fa3b696`  |
| 2487   | Layout 1             | `6d252fa3b696`  |
| 2480   | Layout 1             | `6d252fa3b696`  |
| 2474   | Layout 1             | `6d252fa3b696`  |
| 2468   | Layout 1             | `6d252fa3b696`  |
| 2460   | Layout 1             | `6d252fa3b696`  |
| 2453   | Layout 1             | `6d252fa3b696`  |
| 2444   | Layout 1             | `6d252fa3b696`  |
| 2438   | Layout 1             | `6d252fa3b696`  |
| 2434   | Layout 1             | `6d252fa3b696`  |
| 2429   | Layout 1             | `6d252fa3b696`  |
| 2421   | Layout 1             | `6d252fa3b696`  |
| 2414   | Layout 1             | `6d252fa3b696`  |
| 2407   | Layout 1             | `6d252fa3b696`  |
| 2401   | Layout 1             | `6d252fa3b696`  |
| 2397   | Layout 1             | `6d252fa3b696`  |
| 2393   | Layout 1             | `6d252fa3b696`  |
| 2384   | Layout 1             | `6d252fa3b696`  |
| 2378   | Layout 1             | `6d252fa3b696`  |
| 2372   | Layout 1             | `6d252fa3b696`  |
| 2358   | Layout 1             | `6d252fa3b696`  |
| 2352   | Layout 1             | `6d252fa3b696`  |
| 2347   | Layout 1             | `6d252fa3b696`  |
| 2343   | Layout 1             | `6d252fa3b696`  |
| 2335   | Layout 1             | `6d252fa3b696`  |
| 2327   | Layout 1             | `6d252fa3b696`  |
| 2324   | Layout 1             | `6d252fa3b696`  |
| 2319   | Layout 1             | `6d252fa3b696`  |
| 2313   | Layout 1             | `6d252fa3b696`  |
| 2308   | Layout 1             | `6d252fa3b696`  |
| 2302   | Layout 1             | `6d252fa3b696`  |
| 2295   | Layout 1             | `6d252fa3b696`  |
| 2290   | Layout 1             | `6d252fa3b696`  |
| 2284   | Layout 1             | `6d252fa3b696`  |
| 2276   | Layout 1             | `6d252fa3b696`  |
| 2269   | Layout 1             | `6d252fa3b696`  |
| 2259   | Layout 1             | `6d252fa3b696`  |
| 2250   | Layout 1             | `6d252fa3b696`  |
| 2243   | Layout 1             | `6d252fa3b696`  |
| 2235   | Layout 1             | `6d252fa3b696`  |
| 2229   | Layout 1             | `6d252fa3b696`  |
| 2224   | Layout 1             | `6d252fa3b696`  |
| 2218   | Layout 1             | `6d252fa3b696`  |
| 2215   | Layout 1             | `6d252fa3b696`  |
| 2207   | Layout 1             | `6d252fa3b696`  |
| 2203   | Layout 1             | `6d252fa3b696`  |
| 2196   | Layout 1             | `6d252fa3b696`  |
| 2192   | Layout 1             | `6d252fa3b696`  |
| 2189   | Layout 1             | `6d252fa3b696`  |
| 2183   | Layout 1             | `6d252fa3b696`  |
| 2179   | Layout 1             | `6d252fa3b696`  |
| 2171   | Layout 1             | `6d252fa3b696`  |
| 2163   | Layout 1             | `6d252fa3b696`  |
| 2156   | Layout 1             | `6d252fa3b696`  |
| 2151   | Layout 1             | `6d252fa3b696`  |
| 2147   | Layout 1             | `6d252fa3b696`  |
| 2142   | Layout 1             | `6d252fa3b696`  |
| 2138   | Layout 1             | `6d252fa3b696`  |
| 2134   | Layout 1             | `6d252fa3b696`  |
| 2130   | Layout 1             | `6d252fa3b696`  |
| 2122   | Layout 1             | `6d252fa3b696`  |
| 2107   | Layout 1             | `6d252fa3b696`  |
| 2098   | Layout 1             | `6d252fa3b696`  |
| 2089   | Layout 1             | `6d252fa3b696`  |
| 2081   | Layout 1             | `6d252fa3b696`  |
| 2073   | Layout 1             | `6d252fa3b696`  |
| 2067   | Layout 1             | `6d252fa3b696`  |
| 2063   | Layout 1             | `6d252fa3b696`  |
| 2059   | Layout 1             | `6d252fa3b696`  |
| 2052   | Layout 1             | `6d252fa3b696`  |
| 2044   | Layout 1             | `6d252fa3b696`  |
| 2039   | Layout 1             | `6d252fa3b696`  |
| 2032   | Layout 1             | `6d252fa3b696`  |
| 2025   | Layout 1             | `6d252fa3b696`  |
| 2011   | Layout 1             | `6d252fa3b696`  |
| 2005   | Layout 1             | `6d252fa3b696`  |
| 2000   | Layout 1             | `6d252fa3b696`  |
| 1996   | Layout 1             | `6d252fa3b696`  |
| 1991   | Layout 1             | `6d252fa3b696`  |
| 1985   | Layout 1             | `6d252fa3b696`  |
| 1980   | Layout 1             | `6d252fa3b696`  |
| 1969   | Layout 1             | `6d252fa3b696`  |
| 1964   | Layout 1             | `6d252fa3b696`  |
| 1958   | Layout 1             | `6d252fa3b696`  |
| 1950   | Layout 1             | `6d252fa3b696`  |
| 1945   | Layout 1             | `6d252fa3b696`  |
| 1937   | Layout 1             | `6d252fa3b696`  |
| 1933   | Layout 1             | `6d252fa3b696`  |
| 1927   | Layout 1             | `6d252fa3b696`  |
| 1921   | Layout 1             | `6d252fa3b696`  |
| 1914   | Layout 1             | `6d252fa3b696`  |
| 1908   | Layout 1             | `6d252fa3b696`  |
| 1897   | Layout 1             | `6d252fa3b696`  |
| 1892   | Layout 1             | `6d252fa3b696`  |
| 1886   | Layout 1             | `6d252fa3b696`  |
| 1881   | Layout 1             | `6d252fa3b696`  |
| 1871   | Layout 1             | `6d252fa3b696`  |
| 1866   | Layout 1             | `6d252fa3b696`  |
| 1862   | Layout 1             | `6d252fa3b696`  |
| 1854   | Layout 1             | `6d252fa3b696`  |
| 1846   | Layout 1             | `6d252fa3b696`  |
| 1838   | Layout 1             | `6d252fa3b696`  |
| 1832   | Layout 1             | `6d252fa3b696`  |
| 1826   | Layout 1             | `6d252fa3b696`  |
| 1822   | Layout 1             | `6d252fa3b696`  |
| 1818   | Layout 1             | `6d252fa3b696`  |
| 1804   | Layout 1             | `6d252fa3b696`  |
| 1794   | Layout 1             | `6d252fa3b696`  |
| 1790   | Layout 1             | `6d252fa3b696`  |
| 1784   | Layout 1             | `6d252fa3b696`  |
| 1774   | Layout 1             | `6d252fa3b696`  |
| 1771   | Layout 1             | `6d252fa3b696`  |
| 1762   | Layout 1             | `6d252fa3b696`  |
| 1759   | Layout 1             | `6d252fa3b696`  |
| 1754   | Layout 1             | `6d252fa3b696`  |
| 1749   | Layout 1             | `6d252fa3b696`  |
| 1743   | Layout 1             | `6d252fa3b696`  |
| 1737   | Layout 1             | `6d252fa3b696`  |
| 1731   | Layout 1             | `6d252fa3b696`  |
| 1725   | Layout 1             | `6d252fa3b696`  |
| 1717   | Layout 1             | `6d252fa3b696`  |
| 1710   | Layout 1             | `6d252fa3b696`  |
| 1704   | Layout 1             | `6d252fa3b696`  |
| 1698   | Layout 1             | `6d252fa3b696`  |
| 1690   | Layout 1             | `6d252fa3b696`  |
| 1685   | Layout 1             | `6d252fa3b696`  |
| 1680   | Layout 1             | `6d252fa3b696`  |
| 1674   | Layout 1             | `6d252fa3b696`  |
| 1668   | Layout 1             | `6d252fa3b696`  |
| 1659   | Layout 1             | `6d252fa3b696`  |
| 1649   | Layout 1             | `6d252fa3b696`  |
| 1642   | Layout 1             | `6d252fa3b696`  |
| 1636   | Layout 1             | `6d252fa3b696`  |
| 1628   | Layout 1             | `6d252fa3b696`  |
| 1622   | Layout 1             | `6d252fa3b696`  |
| 1614   | Layout 1             | `6d252fa3b696`  |
| 1608   | Layout 1             | `6d252fa3b696`  |
| 1602   | Layout 1             | `6d252fa3b696`  |
| 1598   | Layout 1             | `6d252fa3b696`  |
| 1594   | Layout 1             | `6d252fa3b696`  |
| 1590   | Layout 1             | `6d252fa3b696`  |
| 1587   | Layout 1             | `6d252fa3b696`  |
| 1584   | Layout 1             | `6d252fa3b696`  |
| 1579   | Layout 1             | `6d252fa3b696`  |
| 1572   | Layout 1             | `6d252fa3b696`  |
| 1565   | Layout 1             | `6d252fa3b696`  |
| 1559   | Layout 1             | `6d252fa3b696`  |
| 1554   | Layout 1             | `6d252fa3b696`  |
| 1547   | Layout 1             | `6d252fa3b696`  |
| 1537   | Layout 1             | `6d252fa3b696`  |
| 1529   | Layout 1             | `6d252fa3b696`  |
| 1524   | Layout 1             | `6d252fa3b696`  |
| 1519   | Layout 1             | `6d252fa3b696`  |
| 1509   | Layout 1             | `6d252fa3b696`  |
| 1506   | Layout 1             | `6d252fa3b696`  |
| 1504   | Layout 1             | `6d252fa3b696`  |
| 1500   | Layout 1             | `6d252fa3b696`  |
| 1493   | Layout 1             | `6d252fa3b696`  |
| 1489   | Layout 1             | `6d252fa3b696`  |
| 1485   | Layout 1             | `6d252fa3b696`  |
| 1481   | Layout 1             | `6d252fa3b696`  |
| 1474   | Layout 1             | `6d252fa3b696`  |
| 1466   | Layout 1             | `6d252fa3b696`  |
| 1462   | Layout 1             | `6d252fa3b696`  |
| 1459   | Layout 1             | `6d252fa3b696`  |
| 1453   | Layout 1             | `6d252fa3b696`  |
| 1450   | Layout 1             | `6d252fa3b696`  |
| 1445   | Layout 1             | `6d252fa3b696`  |
| 1439   | Layout 1             | `6d252fa3b696`  |
| 1433   | Layout 1             | `6d252fa3b696`  |
| 1430   | Layout 1             | `6d252fa3b696`  |
| 1426   | Layout 1             | `6d252fa3b696`  |
| 1421   | Layout 1             | `6d252fa3b696`  |
| 1417   | Layout 1             | `6d252fa3b696`  |
| 1416   | Layout 1             | `6d252fa3b696`  |
| 1409   | Layout 1             | `6d252fa3b696`  |
| 1405   | Layout 1             | `6d252fa3b696`  |
| 1401   | Layout 1             | `6d252fa3b696`  |
| 1396   | Layout 1             | `6d252fa3b696`  |
| 1391   | Layout 1             | `6d252fa3b696`  |
| 1390   | Layout 1             | `6d252fa3b696`  |
| 1386   | Layout 1             | `6d252fa3b696`  |
| 1381   | Layout 1             | `6d252fa3b696`  |
| 1379   | Layout 1             | `6d252fa3b696`  |
| 1372   | Layout 1             | `6d252fa3b696`  |
| 1366   | Layout 1             | `6d252fa3b696`  |
| 1364   | Layout 1             | `6d252fa3b696`  |
| 1363   | Layout 1             | `6d252fa3b696`  |
| 1360   | Layout 1             | `6d252fa3b696`  |
| 1358   | Layout 1             | `6d252fa3b696`  |
| 1355   | Layout 1             | `6d252fa3b696`  |
| 1351   | Layout 1             | `6d252fa3b696`  |
| 1348   | Layout 1             | `6d252fa3b696`  |
| 1346   | Layout 1             | `6d252fa3b696`  |
| 1341   | Layout 1             | `6d252fa3b696`  |
| 1340   | Layout 1             | `6d252fa3b696`  |
| 1338   | Layout 1             | `6d252fa3b696`  |
| 1335   | Layout 1             | `6d252fa3b696`  |
| 1333   | Layout 1             | `6d252fa3b696`  |
| 1329   | Layout 1             | `6d252fa3b696`  |
| 1327   | Layout 1             | `6d252fa3b696`  |
| 1324   | Layout 1             | `6d252fa3b696`  |
| 1321   | Layout 1             | `6d252fa3b696`  |
| 1319   | Layout 1             | `6d252fa3b696`  |
| 1318   | Layout 1             | `6d252fa3b696`  |
| 1316   | Layout 1             | `6d252fa3b696`  |
| 1313   | Layout 1             | `6d252fa3b696`  |
| 1311   | Layout 1             | `6d252fa3b696`  |
| 1309   | Layout 1             | `6d252fa3b696`  |
| 1304   | Layout 1             | `6d252fa3b696`  |
| 1292   | Layout 1             | `6d252fa3b696`  |
| 1286   | Layout 1             | `6d252fa3b696`  |
| 1280   | Layout 1             | `6d252fa3b696`  |
| 1276   | Layout 1             | `6d252fa3b696`  |
| 1267   | Layout 1             | `6d252fa3b696`  |
| 1261   | Layout 1             | `6d252fa3b696`  |
| 1256   | Layout 1             | `6d252fa3b696`  |
| 1250   | Layout 1             | `6d252fa3b696`  |
| 1246   | Layout 1             | `6d252fa3b696`  |
| 1239   | Layout 1             | `6d252fa3b696`  |
| 1230   | Layout 1             | `6d252fa3b696`  |
| 1226   | Layout 1             | `6d252fa3b696`  |
| 1220   | Layout 1             | `6d252fa3b696`  |
| 1217   | Layout 1             | `6d252fa3b696`  |
| 1211   | Layout 1             | `6d252fa3b696`  |
| 1210   | Layout 1             | `6d252fa3b696`  |
| 1208   | Layout 1             | `6d252fa3b696`  |
| 1203   | Layout 1             | `6d252fa3b696`  |
| 1197   | Layout 1             | `6d252fa3b696`  |
| 1194   | Layout 1             | `6d252fa3b696`  |
| 1192   | Layout 1             | `6d252fa3b696`  |
| 1187   | Layout 1             | `6d252fa3b696`  |
| 1183   | Layout 1             | `6d252fa3b696`  |
| 1177   | Layout 1             | `6d252fa3b696`  |
| 1173   | Layout 1             | `6d252fa3b696`  |
| 1167   | Layout 1             | `6d252fa3b696`  |
| 1164   | Layout 1             | `6d252fa3b696`  |
| 1156   | Layout 1             | `6d252fa3b696`  |
| 1149   | Layout 1             | `6d252fa3b696`  |
| 1144   | Layout 1             | `6d252fa3b696`  |
| 1137   | Layout 1             | `6d252fa3b696`  |
| 1132   | Layout 1             | `6d252fa3b696`  |
| 1127   | Layout 1             | `6d252fa3b696`  |
| 1122   | Layout 1             | `6d252fa3b696`  |
| 1118   | Layout 1             | `6d252fa3b696`  |
| 1114   | Layout 1             | `6d252fa3b696`  |
| 1109   | Layout 1             | `6d252fa3b696`  |
| 1102   | Layout 1             | `6d252fa3b696`  |
| 1096   | Layout 1             | `6d252fa3b696`  |
| 1088   | Layout 1             | `6d252fa3b696`  |
| 1081   | Layout 1             | `6d252fa3b696`  |
| 1076   | Layout 1             | `6d252fa3b696`  |
| 1069   | Layout 1             | `6d252fa3b696`  |
| 1064   | Layout 1             | `6d252fa3b696`  |
| 1058   | Layout 1             | `6d252fa3b696`  |
| 1051   | Layout 1             | `6d252fa3b696`  |
| 1044   | Layout 1             | `6d252fa3b696`  |
| 1036   | Layout 1             | `6d252fa3b696`  |
| 1026   | Layout 1             | `6d252fa3b696`  |
| 1016   | Layout 1             | `6d252fa3b696`  |
| 1009   | Layout 1             | `6d252fa3b696`  |
| 1005   | Layout 1             | `6d252fa3b696`  |
| 1000   | Layout 1             | `6d252fa3b696`  |
| 998    | Layout 1             | `6d252fa3b696`  |
| 990    | Layout 1             | `6d252fa3b696`  |
| 979    | Layout 1             | `6d252fa3b696`  |
| 972    | Layout 1             | `6d252fa3b696`  |
| 963    | Layout 1             | `6d252fa3b696`  |
| 955    | Layout 1             | `6d252fa3b696`  |
| 946    | Layout 1             | `6d252fa3b696`  |
| 938    | Layout 1             | `6d252fa3b696`  |
| 927    | Layout 1             | `6d252fa3b696`  |
| 911    | Layout 1             | `6d252fa3b696`  |
| 904    | Layout 1             | `6d252fa3b696`  |
| 899    | Layout 1             | `6d252fa3b696`  |
| 894    | Layout 1             | `6d252fa3b696`  |
| 885    | Layout 1             | `6d252fa3b696`  |
| 879    | Layout 1             | `6d252fa3b696`  |
| 872    | Layout 1             | `6d252fa3b696`  |
| 864    | Layout 1             | `6d252fa3b696`  |
| 855    | Layout 1             | `6d252fa3b696`  |
| 853    | Layout 1             | `6d252fa3b696`  |
| 845    | Layout 1             | `6d252fa3b696`  |
| 837    | Layout 1             | `6d252fa3b696`  |
| 829    | Layout 1             | `6d252fa3b696`  |
| 822    | Layout 1             | `6d252fa3b696`  |
| 814    | Layout 1             | `6d252fa3b696`  |
| 805    | Layout 1             | `6d252fa3b696`  |
| 794    | Layout 1             | `6d252fa3b696`  |
| 787    | Layout 1             | `6d252fa3b696`  |
| 780    | Layout 1             | `6d252fa3b696`  |
| 771    | Layout 1             | `6d252fa3b696`  |
| 760    | Layout 1             | `6d252fa3b696`  |
| 748    | Layout 1             | `6d252fa3b696`  |
| 741    | Layout 1             | `6d252fa3b696`  |
| 736    | Layout 1             | `6d252fa3b696`  |
| 731    | Layout 1             | `6d252fa3b696`  |
| 723    | Layout 1             | `6d252fa3b696`  |
| 711    | Layout 1             | `6d252fa3b696`  |
| 707    | Layout 1             | `6d252fa3b696`  |
| 697    | Layout 1             | `6d252fa3b696`  |
| 689    | Layout 1             | `6d252fa3b696`  |
| 683    | Layout 1             | `6d252fa3b696`  |
| 678    | Layout 1             | `6d252fa3b696`  |
| 670    | Layout 1             | `6d252fa3b696`  |
| 661    | Layout 1             | `6d252fa3b696`  |
| 656    | Layout 1             | `6d252fa3b696`  |
| 652    | Layout 1             | `6d252fa3b696`  |
| 643    | Layout 1             | `6d252fa3b696`  |
| 637    | Layout 1             | `6d252fa3b696`  |
| 630    | Layout 1             | `6d252fa3b696`  |
| 627    | Layout 1             | `6d252fa3b696`  |
| 621    | Layout 1             | `6d252fa3b696`  |
| 617    | Layout 1             | `6d252fa3b696`  |
| 615    | Layout 1             | `6d252fa3b696`  |
| 606    | Layout 1             | `6d252fa3b696`  |
| 599    | Layout 1             | `6d252fa3b696`  |
| 592    | Layout 1             | `6d252fa3b696`  |
| 586    | Layout 1             | `6d252fa3b696`  |
| 577    | Layout 1             | `6d252fa3b696`  |
| 569    | Layout 1             | `6d252fa3b696`  |
| 561    | Layout 1             | `6d252fa3b696`  |
| 554    | Layout 1             | `6d252fa3b696`  |
| 542    | Layout 1             | `6d252fa3b696`  |
| 532    | Layout 1             | `6d252fa3b696`  |
| 531    | Layout 1             | `6d252fa3b696`  |
| 526    | Layout 1             | `6d252fa3b696`  |
| 521    | Layout 1             | `6d252fa3b696`  |
| 517    | Layout 1             | `6d252fa3b696`  |
| 510    | Layout 1             | `6d252fa3b696`  |
| 508    | Layout 1             | `6d252fa3b696`  |
| 504    | Layout 1             | `6d252fa3b696`  |
| 497    | Layout 1             | `6d252fa3b696`  |
| 491    | Layout 1             | `6d252fa3b696`  |
| 485    | No documented layout | `6d252fa3b696`  |
| 478    | No documented layout | `6d252fa3b696`  |
| 472    | No documented layout | `6d252fa3b696`  |
| 466    | No documented layout | `6d252fa3b696`  |
| 457    | No documented layout | `6d252fa3b696`  |
| 452    | No documented layout | `6d252fa3b696`  |
| 449    | No documented layout | `6d252fa3b696`  |
| 435    | No documented layout | `6d252fa3b696`  |

<!-- versions:end -->

## Companion Files

None.

## Layout 1

### File Layout

| Offset           | Type                      | Field        | Notes |
| ---------------- | ------------------------- | ------------ | ----- |
| `+0x00`          | char[4]                   | magic        | ASCII `PAR ` |
| `+0x04`          | u8                        | kind         | `0x11` on every `.pcm` |
| `+0x05`          | u8                        | version      | `2` on all 14,319 files (client 3483) |
| `+0x06`          | bytes[10]                 | unknown_06   | `00 01 02 03 04 05 06 07 08 09` on 998 of 1,000 sampled files; `00 00 01 02 03 04 05 06 07 08` on 2 |
| `+0x10`          | u32                       | vertex_count |  |
| `+0x14`          | f32[vertex_count][3]      | positions    | x, y, z in centimetres per vertex, y up |
| `positions+0x00` | u32                       | index_count  | A multiple of 3 |
| `positions+0x04` | u16[index_count]          | indices      | Three per triangle, each below `vertex_count` |

## Notes

- Every `.pcm` on client 3483 walks to its last byte by this layout (14,319 files, checked with `par_mesh.py`).
- 11,979 of the 14,280 `.pcm` files with a non-empty `.pam` next to them lie inside that mesh's box widened by 5 cm on each side.

## Open Questions

### What the Game Uses `.pcm` For

The geometry is a reduced copy of the `.pam` beside it in most files, which fits a collision or occlusion hull. The client Lua or the files that place objects (`.ipam`, `.object`) may name the `.pcm` and its role.
