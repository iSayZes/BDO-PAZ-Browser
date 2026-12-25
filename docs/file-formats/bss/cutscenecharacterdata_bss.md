# `cutscenecharacterdata.bss` Format

## Purpose

The character keys set aside as cutscene actors: the player stand-ins
(`401` PC, `410` Player), the tutorial actors `411` to `430`, the
`Sequence_NPC_*` library from `62001` up, and story characters added later
(`29472` Kalqueesh, `25696` Bari). Each entry is one key of
[`characterstatic.dbss`](../dbss/characterstatic_dbss.md). The file holds the
`Index` column of the `Character_Table_CutScene` sheet, packed as a PABR
list with an empty string table.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records        | Row bytes |
| ------ | -------------- | --------------------------- | ----- | -------------- | --------- |
| 2      | 3561 and later | `cutscenecharacterdata.bss` | 508   | 1 String Table | 4         |
| 1      | 1704 to 3537   | `cutscenecharacterdata.bss` | 264   | 1 String Table | 4         |

| Layout | File                        | Known          | Unknown    |
| ------ | --------------------------- | -------------- | ---------- |
| 2      | `cutscenecharacterdata.bss` | 508 B (100.0%) | 0 B (0.0%) |
| 1      | `cutscenecharacterdata.bss` | 264 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `eb8a830f7290`  |
| 3537   | Layout 1 | `eb8a830f7290`  |
| 3483   | Layout 1 | `b0f55ec4235a`  |
| 3482   | Layout 1 | `eb8a830f7290`  |
| 3474   | Layout 1 | `eb8a830f7290`  |
| 3473   | Layout 1 | `eb8a830f7290`  |
| 3464   | Layout 1 | `eb8a830f7290`  |
| 3458   | Layout 1 | `eb8a830f7290`  |
| 3454   | Layout 1 | `eb8a830f7290`  |
| 3444   | Layout 1 | `eb8a830f7290`  |
| 3435   | Layout 1 | `eb8a830f7290`  |
| 3426   | Layout 1 | `eb8a830f7290`  |
| 3418   | Layout 1 | `eb8a830f7290`  |
| 3412   | Layout 1 | `eb8a830f7290`  |
| 3402   | Layout 1 | `eb8a830f7290`  |
| 3396   | Layout 1 | `eb8a830f7290`  |
| 3387   | Layout 1 | `eb8a830f7290`  |
| 3381   | Layout 1 | `eb8a830f7290`  |
| 3373   | Layout 1 | `eb8a830f7290`  |
| 3364   | Layout 1 | `eb8a830f7290`  |
| 3356   | Layout 1 | `eb8a830f7290`  |
| 3349   | Layout 1 | `eb8a830f7290`  |
| 3342   | Layout 1 | `eb8a830f7290`  |
| 3335   | Layout 1 | `eb8a830f7290`  |
| 3326   | Layout 1 | `eb8a830f7290`  |
| 3321   | Layout 1 | `eb8a830f7290`  |
| 3314   | Layout 1 | `eb8a830f7290`  |
| 3303   | Layout 1 | `eb8a830f7290`  |
| 3302   | Layout 1 | `eb8a830f7290`  |
| 3293   | Layout 1 | `eb8a830f7290`  |
| 3283   | Layout 1 | `eb8a830f7290`  |
| 3275   | Layout 1 | `eb8a830f7290`  |
| 3267   | Layout 1 | `eb8a830f7290`  |
| 3258   | Layout 1 | `eb8a830f7290`  |
| 3251   | Layout 1 | `eb8a830f7290`  |
| 3242   | Layout 1 | `eb8a830f7290`  |
| 3235   | Layout 1 | `eb8a830f7290`  |
| 3229   | Layout 1 | `eb8a830f7290`  |
| 3212   | Layout 1 | `eb8a830f7290`  |
| 3203   | Layout 1 | `eb8a830f7290`  |
| 3193   | Layout 1 | `eb8a830f7290`  |
| 3186   | Layout 1 | `eb8a830f7290`  |
| 3177   | Layout 1 | `eb8a830f7290`  |
| 3169   | Layout 1 | `eb8a830f7290`  |
| 3158   | Layout 1 | `eb8a830f7290`  |
| 3151   | Layout 1 | `eb8a830f7290`  |
| 3144   | Layout 1 | `eb8a830f7290`  |
| 3133   | Layout 1 | `eb8a830f7290`  |
| 3125   | Layout 1 | `eb8a830f7290`  |
| 3118   | Layout 1 | `eb8a830f7290`  |
| 3111   | Layout 1 | `eb8a830f7290`  |
| 3103   | Layout 1 | `eb8a830f7290`  |
| 3095   | Layout 1 | `eb8a830f7290`  |
| 3086   | Layout 1 | `eb8a830f7290`  |
| 3072   | Layout 1 | `eb8a830f7290`  |
| 3062   | Layout 1 | `eb8a830f7290`  |
| 3052   | Layout 1 | `eb8a830f7290`  |
| 3045   | Layout 1 | `eb8a830f7290`  |
| 3037   | Layout 1 | `eb8a830f7290`  |
| 3030   | Layout 1 | `eb8a830f7290`  |
| 3021   | Layout 1 | `eb8a830f7290`  |
| 3012   | Layout 1 | `eb8a830f7290`  |
| 3002   | Layout 1 | `eb8a830f7290`  |
| 2995   | Layout 1 | `eb8a830f7290`  |
| 2987   | Layout 1 | `eb8a830f7290`  |
| 2978   | Layout 1 | `eb8a830f7290`  |
| 2970   | Layout 1 | `eb8a830f7290`  |
| 2959   | Layout 1 | `eb8a830f7290`  |
| 2951   | Layout 1 | `eb8a830f7290`  |
| 2942   | Layout 1 | `eb8a830f7290`  |
| 2935   | Layout 1 | `eb8a830f7290`  |
| 2932   | Layout 1 | `eb8a830f7290`  |
| 2923   | Layout 1 | `eb8a830f7290`  |
| 2919   | Layout 1 | `eb8a830f7290`  |
| 2907   | Layout 1 | `eb8a830f7290`  |
| 2900   | Layout 1 | `eb8a830f7290`  |
| 2891   | Layout 1 | `eb8a830f7290`  |
| 2882   | Layout 1 | `eb8a830f7290`  |
| 2872   | Layout 1 | `eb8a830f7290`  |
| 2863   | Layout 1 | `eb8a830f7290`  |
| 2855   | Layout 1 | `eb8a830f7290`  |
| 2849   | Layout 1 | `eb8a830f7290`  |
| 2844   | Layout 1 | `eb8a830f7290`  |
| 2834   | Layout 1 | `eb8a830f7290`  |
| 2825   | Layout 1 | `eb8a830f7290`  |
| 2819   | Layout 1 | `eb8a830f7290`  |
| 2811   | Layout 1 | `eb8a830f7290`  |
| 2803   | Layout 1 | `eb8a830f7290`  |
| 2794   | Layout 1 | `eb8a830f7290`  |
| 2783   | Layout 1 | `eb8a830f7290`  |
| 2774   | Layout 1 | `eb8a830f7290`  |
| 2765   | Layout 1 | `eb8a830f7290`  |
| 2756   | Layout 1 | `eb8a830f7290`  |
| 2750   | Layout 1 | `eb8a830f7290`  |
| 2743   | Layout 1 | `eb8a830f7290`  |
| 2736   | Layout 1 | `eb8a830f7290`  |
| 2726   | Layout 1 | `eb8a830f7290`  |
| 2717   | Layout 1 | `eb8a830f7290`  |
| 2709   | Layout 1 | `eb8a830f7290`  |
| 2703   | Layout 1 | `eb8a830f7290`  |
| 2695   | Layout 1 | `eb8a830f7290`  |
| 2684   | Layout 1 | `eb8a830f7290`  |
| 2672   | Layout 1 | `eb8a830f7290`  |
| 2665   | Layout 1 | `eb8a830f7290`  |
| 2657   | Layout 1 | `eb8a830f7290`  |
| 2649   | Layout 1 | `eb8a830f7290`  |
| 2644   | Layout 1 | `eb8a830f7290`  |
| 2637   | Layout 1 | `eb8a830f7290`  |
| 2629   | Layout 1 | `eb8a830f7290`  |
| 2619   | Layout 1 | `eb8a830f7290`  |
| 2612   | Layout 1 | `eb8a830f7290`  |
| 2606   | Layout 1 | `eb8a830f7290`  |
| 2602   | Layout 1 | `eb8a830f7290`  |
| 2601   | Layout 1 | `eb8a830f7290`  |
| 2592   | Layout 1 | `eb8a830f7290`  |
| 2583   | Layout 1 | `eb8a830f7290`  |
| 2575   | Layout 1 | `eb8a830f7290`  |
| 2567   | Layout 1 | `eb8a830f7290`  |
| 2560   | Layout 1 | `eb8a830f7290`  |
| 2553   | Layout 1 | `eb8a830f7290`  |
| 2545   | Layout 1 | `eb8a830f7290`  |
| 2538   | Layout 1 | `eb8a830f7290`  |
| 2529   | Layout 1 | `eb8a830f7290`  |
| 2519   | Layout 1 | `eb8a830f7290`  |
| 2513   | Layout 1 | `eb8a830f7290`  |
| 2510   | Layout 1 | `eb8a830f7290`  |
| 2507   | Layout 1 | `eb8a830f7290`  |
| 2503   | Layout 1 | `eb8a830f7290`  |
| 2498   | Layout 1 | `eb8a830f7290`  |
| 2492   | Layout 1 | `eb8a830f7290`  |
| 2487   | Layout 1 | `eb8a830f7290`  |
| 2480   | Layout 1 | `eb8a830f7290`  |
| 2474   | Layout 1 | `eb8a830f7290`  |
| 2468   | Layout 1 | `eb8a830f7290`  |
| 2460   | Layout 1 | `eb8a830f7290`  |
| 2453   | Layout 1 | `eb8a830f7290`  |
| 2444   | Layout 1 | `eb8a830f7290`  |
| 2438   | Layout 1 | `eb8a830f7290`  |
| 2434   | Layout 1 | `eb8a830f7290`  |
| 2429   | Layout 1 | `eb8a830f7290`  |
| 2421   | Layout 1 | `eb8a830f7290`  |
| 2414   | Layout 1 | `eb8a830f7290`  |
| 2407   | Layout 1 | `eb8a830f7290`  |
| 2401   | Layout 1 | `eb8a830f7290`  |
| 2397   | Layout 1 | `eb8a830f7290`  |
| 2393   | Layout 1 | `eb8a830f7290`  |
| 2384   | Layout 1 | `eb8a830f7290`  |
| 2378   | Layout 1 | `eb8a830f7290`  |
| 2372   | Layout 1 | `eb8a830f7290`  |
| 2358   | Layout 1 | `eb8a830f7290`  |
| 2352   | Layout 1 | `eb8a830f7290`  |
| 2347   | Layout 1 | `eb8a830f7290`  |
| 2343   | Layout 1 | `eb8a830f7290`  |
| 2335   | Layout 1 | `eb8a830f7290`  |
| 2327   | Layout 1 | `eb8a830f7290`  |
| 2324   | Layout 1 | `eb8a830f7290`  |
| 2319   | Layout 1 | `eb8a830f7290`  |
| 2313   | Layout 1 | `eb8a830f7290`  |
| 2308   | Layout 1 | `eb8a830f7290`  |
| 2302   | Layout 1 | `eb8a830f7290`  |
| 2295   | Layout 1 | `eb8a830f7290`  |
| 2290   | Layout 1 | `eb8a830f7290`  |
| 2284   | Layout 1 | `eb8a830f7290`  |
| 2276   | Layout 1 | `eb8a830f7290`  |
| 2269   | Layout 1 | `eb8a830f7290`  |
| 2259   | Layout 1 | `eb8a830f7290`  |
| 2250   | Layout 1 | `eb8a830f7290`  |
| 2243   | Layout 1 | `eb8a830f7290`  |
| 2235   | Layout 1 | `eb8a830f7290`  |
| 2229   | Layout 1 | `eb8a830f7290`  |
| 2224   | Layout 1 | `eb8a830f7290`  |
| 2218   | Layout 1 | `eb8a830f7290`  |
| 2215   | Layout 1 | `eb8a830f7290`  |
| 2207   | Layout 1 | `eb8a830f7290`  |
| 2203   | Layout 1 | `eb8a830f7290`  |
| 2196   | Layout 1 | `eb8a830f7290`  |
| 2192   | Layout 1 | `eb8a830f7290`  |
| 2189   | Layout 1 | `eb8a830f7290`  |
| 2183   | Layout 1 | `eb8a830f7290`  |
| 2179   | Layout 1 | `eb8a830f7290`  |
| 2171   | Layout 1 | `eb8a830f7290`  |
| 2163   | Layout 1 | `eb8a830f7290`  |
| 2156   | Layout 1 | `eb8a830f7290`  |
| 2151   | Layout 1 | `eb8a830f7290`  |
| 2147   | Layout 1 | `eb8a830f7290`  |
| 2142   | Layout 1 | `eb8a830f7290`  |
| 2138   | Layout 1 | `eb8a830f7290`  |
| 2134   | Layout 1 | `eb8a830f7290`  |
| 2130   | Layout 1 | `eb8a830f7290`  |
| 2122   | Layout 1 | `eb8a830f7290`  |
| 2107   | Layout 1 | `eb8a830f7290`  |
| 2098   | Layout 1 | `eb8a830f7290`  |
| 2089   | Layout 1 | `eb8a830f7290`  |
| 2081   | Layout 1 | `eb8a830f7290`  |
| 2073   | Layout 1 | `eb8a830f7290`  |
| 2067   | Layout 1 | `eb8a830f7290`  |
| 2063   | Layout 1 | `eb8a830f7290`  |
| 2059   | Layout 1 | `eb8a830f7290`  |
| 2052   | Layout 1 | `eb8a830f7290`  |
| 2044   | Layout 1 | `eb8a830f7290`  |
| 2039   | Layout 1 | `eb8a830f7290`  |
| 2032   | Layout 1 | `eb8a830f7290`  |
| 2025   | Layout 1 | `eb8a830f7290`  |
| 2011   | Layout 1 | `eb8a830f7290`  |
| 2005   | Layout 1 | `eb8a830f7290`  |
| 2000   | Layout 1 | `eb8a830f7290`  |
| 1996   | Layout 1 | `eb8a830f7290`  |
| 1991   | Layout 1 | `eb8a830f7290`  |
| 1985   | Layout 1 | `eb8a830f7290`  |
| 1980   | Layout 1 | `eb8a830f7290`  |
| 1969   | Layout 1 | `eb8a830f7290`  |
| 1964   | Layout 1 | `eb8a830f7290`  |
| 1958   | Layout 1 | `eb8a830f7290`  |
| 1950   | Layout 1 | `eb8a830f7290`  |
| 1945   | Layout 1 | `eb8a830f7290`  |
| 1937   | Layout 1 | `eb8a830f7290`  |
| 1933   | Layout 1 | `eb8a830f7290`  |
| 1927   | Layout 1 | `eb8a830f7290`  |
| 1921   | Layout 1 | `eb8a830f7290`  |
| 1914   | Layout 1 | `eb8a830f7290`  |
| 1908   | Layout 1 | `eb8a830f7290`  |
| 1897   | Layout 1 | `eb8a830f7290`  |
| 1892   | Layout 1 | `eb8a830f7290`  |
| 1886   | Layout 1 | `eb8a830f7290`  |
| 1881   | Layout 1 | `eb8a830f7290`  |
| 1871   | Layout 1 | `eb8a830f7290`  |
| 1866   | Layout 1 | `eb8a830f7290`  |
| 1862   | Layout 1 | `eb8a830f7290`  |
| 1854   | Layout 1 | `eb8a830f7290`  |
| 1846   | Layout 1 | `eb8a830f7290`  |
| 1838   | Layout 1 | `eb8a830f7290`  |
| 1832   | Layout 1 | `eb8a830f7290`  |
| 1826   | Layout 1 | `eb8a830f7290`  |
| 1822   | Layout 1 | `eb8a830f7290`  |
| 1818   | Layout 1 | `eb8a830f7290`  |
| 1804   | Layout 1 | `eb8a830f7290`  |
| 1794   | Layout 1 | `eb8a830f7290`  |
| 1790   | Layout 1 | `eb8a830f7290`  |
| 1784   | Layout 1 | `eb8a830f7290`  |
| 1774   | Layout 1 | `eb8a830f7290`  |
| 1771   | Layout 1 | `eb8a830f7290`  |
| 1762   | Layout 1 | `eb8a830f7290`  |
| 1759   | Layout 1 | `eb8a830f7290`  |
| 1754   | Layout 1 | `eb8a830f7290`  |
| 1749   | Layout 1 | `eb8a830f7290`  |
| 1743   | Layout 1 | `eb8a830f7290`  |
| 1737   | Layout 1 | `eb8a830f7290`  |
| 1731   | Layout 1 | `eb8a830f7290`  |
| 1725   | Layout 1 | `eb8a830f7290`  |
| 1717   | Layout 1 | `eb8a830f7290`  |
| 1710   | Layout 1 | `eb8a830f7290`  |
| 1704   | Layout 1 | `eb8a830f7290`  |
| 1698   | No file  | `eb8a830f7290`  |
| 1690   | No file  | `eb8a830f7290`  |
| 1685   | No file  | `eb8a830f7290`  |
| 1680   | No file  | `eb8a830f7290`  |
| 1674   | No file  | `eb8a830f7290`  |
| 1668   | No file  | `eb8a830f7290`  |
| 1659   | No file  | `eb8a830f7290`  |
| 1649   | No file  | `eb8a830f7290`  |
| 1642   | No file  | `eb8a830f7290`  |
| 1636   | No file  | `eb8a830f7290`  |
| 1628   | No file  | `eb8a830f7290`  |
| 1622   | No file  | `eb8a830f7290`  |
| 1614   | No file  | `eb8a830f7290`  |
| 1608   | No file  | `eb8a830f7290`  |
| 1602   | No file  | `eb8a830f7290`  |
| 1598   | No file  | `eb8a830f7290`  |
| 1594   | No file  | `eb8a830f7290`  |
| 1590   | No file  | `eb8a830f7290`  |
| 1587   | No file  | `eb8a830f7290`  |
| 1584   | No file  | `eb8a830f7290`  |
| 1579   | No file  | `eb8a830f7290`  |
| 1572   | No file  | `eb8a830f7290`  |
| 1565   | No file  | `eb8a830f7290`  |
| 1559   | No file  | `eb8a830f7290`  |
| 1554   | No file  | `eb8a830f7290`  |
| 1547   | No file  | `eb8a830f7290`  |
| 1537   | No file  | `eb8a830f7290`  |
| 1529   | No file  | `eb8a830f7290`  |
| 1524   | No file  | `eb8a830f7290`  |
| 1519   | No file  | `eb8a830f7290`  |
| 1509   | No file  | `eb8a830f7290`  |
| 1506   | No file  | `eb8a830f7290`  |
| 1504   | No file  | `eb8a830f7290`  |
| 1500   | No file  | `eb8a830f7290`  |
| 1493   | No file  | `eb8a830f7290`  |
| 1489   | No file  | `eb8a830f7290`  |
| 1485   | No file  | `eb8a830f7290`  |
| 1481   | No file  | `eb8a830f7290`  |
| 1474   | No file  | `eb8a830f7290`  |
| 1466   | No file  | `eb8a830f7290`  |
| 1462   | No file  | `eb8a830f7290`  |
| 1459   | No file  | `eb8a830f7290`  |
| 1453   | No file  | `eb8a830f7290`  |
| 1450   | No file  | `eb8a830f7290`  |
| 1445   | No file  | `eb8a830f7290`  |
| 1439   | No file  | `eb8a830f7290`  |
| 1433   | No file  | `eb8a830f7290`  |
| 1430   | No file  | `eb8a830f7290`  |
| 1426   | No file  | `eb8a830f7290`  |
| 1421   | No file  | `eb8a830f7290`  |
| 1417   | No file  | `eb8a830f7290`  |
| 1416   | No file  | `eb8a830f7290`  |
| 1409   | No file  | `eb8a830f7290`  |
| 1405   | No file  | `eb8a830f7290`  |
| 1401   | No file  | `eb8a830f7290`  |
| 1396   | No file  | `eb8a830f7290`  |
| 1391   | No file  | `eb8a830f7290`  |
| 1390   | No file  | `eb8a830f7290`  |
| 1386   | No file  | `eb8a830f7290`  |
| 1381   | No file  | `eb8a830f7290`  |
| 1379   | No file  | `eb8a830f7290`  |
| 1372   | No file  | `eb8a830f7290`  |
| 1366   | No file  | `eb8a830f7290`  |
| 1364   | No file  | `eb8a830f7290`  |
| 1363   | No file  | `eb8a830f7290`  |
| 1360   | No file  | `eb8a830f7290`  |
| 1358   | No file  | `eb8a830f7290`  |
| 1355   | No file  | `eb8a830f7290`  |
| 1351   | No file  | `eb8a830f7290`  |
| 1348   | No file  | `eb8a830f7290`  |
| 1346   | No file  | `eb8a830f7290`  |
| 1341   | No file  | `eb8a830f7290`  |
| 1340   | No file  | `eb8a830f7290`  |
| 1338   | No file  | `eb8a830f7290`  |
| 1335   | No file  | `eb8a830f7290`  |
| 1333   | No file  | `eb8a830f7290`  |
| 1329   | No file  | `eb8a830f7290`  |
| 1327   | No file  | `eb8a830f7290`  |
| 1324   | No file  | `eb8a830f7290`  |
| 1321   | No file  | `eb8a830f7290`  |
| 1319   | No file  | `eb8a830f7290`  |
| 1318   | No file  | `eb8a830f7290`  |
| 1316   | No file  | `eb8a830f7290`  |
| 1313   | No file  | `eb8a830f7290`  |
| 1311   | No file  | `eb8a830f7290`  |
| 1309   | No file  | `eb8a830f7290`  |
| 1304   | No file  | `eb8a830f7290`  |
| 1292   | No file  | `eb8a830f7290`  |
| 1286   | No file  | `eb8a830f7290`  |
| 1280   | No file  | `eb8a830f7290`  |
| 1276   | No file  | `eb8a830f7290`  |
| 1267   | No file  | `eb8a830f7290`  |
| 1261   | No file  | `eb8a830f7290`  |
| 1256   | No file  | `eb8a830f7290`  |
| 1250   | No file  | `eb8a830f7290`  |
| 1246   | No file  | `eb8a830f7290`  |
| 1239   | No file  | `eb8a830f7290`  |
| 1230   | No file  | `eb8a830f7290`  |
| 1226   | No file  | `eb8a830f7290`  |
| 1220   | No file  | `eb8a830f7290`  |
| 1217   | No file  | `eb8a830f7290`  |
| 1211   | No file  | `eb8a830f7290`  |
| 1210   | No file  | `eb8a830f7290`  |
| 1208   | No file  | `eb8a830f7290`  |
| 1203   | No file  | `eb8a830f7290`  |
| 1197   | No file  | `eb8a830f7290`  |
| 1194   | No file  | `eb8a830f7290`  |
| 1192   | No file  | `eb8a830f7290`  |
| 1187   | No file  | `eb8a830f7290`  |
| 1183   | No file  | `eb8a830f7290`  |
| 1177   | No file  | `eb8a830f7290`  |
| 1173   | No file  | `eb8a830f7290`  |
| 1167   | No file  | `eb8a830f7290`  |
| 1164   | No file  | `eb8a830f7290`  |
| 1156   | No file  | `eb8a830f7290`  |
| 1149   | No file  | `eb8a830f7290`  |
| 1144   | No file  | `eb8a830f7290`  |
| 1137   | No file  | `eb8a830f7290`  |
| 1132   | No file  | `eb8a830f7290`  |
| 1127   | No file  | `eb8a830f7290`  |
| 1122   | No file  | `eb8a830f7290`  |
| 1118   | No file  | `eb8a830f7290`  |
| 1114   | No file  | `eb8a830f7290`  |
| 1109   | No file  | `eb8a830f7290`  |
| 1102   | No file  | `eb8a830f7290`  |
| 1096   | No file  | `eb8a830f7290`  |
| 1088   | No file  | `eb8a830f7290`  |
| 1081   | No file  | `eb8a830f7290`  |
| 1076   | No file  | `eb8a830f7290`  |
| 1069   | No file  | `eb8a830f7290`  |
| 1064   | No file  | `eb8a830f7290`  |
| 1058   | No file  | `eb8a830f7290`  |
| 1051   | No file  | `eb8a830f7290`  |
| 1044   | No file  | `eb8a830f7290`  |
| 1036   | No file  | `eb8a830f7290`  |
| 1026   | No file  | `eb8a830f7290`  |
| 1016   | No file  | `eb8a830f7290`  |
| 1009   | No file  | `eb8a830f7290`  |
| 1005   | No file  | `eb8a830f7290`  |
| 1000   | No file  | `eb8a830f7290`  |
| 998    | No file  | `eb8a830f7290`  |
| 990    | No file  | `eb8a830f7290`  |
| 979    | No file  | `eb8a830f7290`  |
| 972    | No file  | `eb8a830f7290`  |
| 963    | No file  | `eb8a830f7290`  |
| 955    | No file  | `eb8a830f7290`  |
| 946    | No file  | `eb8a830f7290`  |
| 938    | No file  | `eb8a830f7290`  |
| 927    | No file  | `eb8a830f7290`  |
| 911    | No file  | `eb8a830f7290`  |
| 904    | No file  | `eb8a830f7290`  |
| 899    | No file  | `eb8a830f7290`  |
| 894    | No file  | `eb8a830f7290`  |
| 885    | No file  | `eb8a830f7290`  |
| 879    | No file  | `eb8a830f7290`  |
| 872    | No file  | `eb8a830f7290`  |
| 864    | No file  | `eb8a830f7290`  |
| 855    | No file  | `eb8a830f7290`  |
| 853    | No file  | `eb8a830f7290`  |
| 845    | No file  | `eb8a830f7290`  |
| 837    | No file  | `eb8a830f7290`  |
| 829    | No file  | `eb8a830f7290`  |
| 822    | No file  | `eb8a830f7290`  |
| 814    | No file  | `eb8a830f7290`  |
| 805    | No file  | `eb8a830f7290`  |
| 794    | No file  | `eb8a830f7290`  |
| 787    | No file  | `eb8a830f7290`  |
| 780    | No file  | `eb8a830f7290`  |
| 771    | No file  | `eb8a830f7290`  |
| 760    | No file  | `eb8a830f7290`  |
| 748    | No file  | `eb8a830f7290`  |
| 741    | No file  | `eb8a830f7290`  |
| 736    | No file  | `eb8a830f7290`  |
| 731    | No file  | `eb8a830f7290`  |
| 723    | No file  | `eb8a830f7290`  |
| 711    | No file  | `eb8a830f7290`  |
| 707    | No file  | `eb8a830f7290`  |
| 697    | No file  | `eb8a830f7290`  |
| 689    | No file  | `eb8a830f7290`  |
| 683    | No file  | `eb8a830f7290`  |
| 678    | No file  | `eb8a830f7290`  |
| 670    | No file  | `eb8a830f7290`  |
| 661    | No file  | `eb8a830f7290`  |
| 656    | No file  | `eb8a830f7290`  |
| 652    | No file  | `eb8a830f7290`  |
| 643    | No file  | `eb8a830f7290`  |
| 637    | No file  | `eb8a830f7290`  |
| 630    | No file  | `eb8a830f7290`  |
| 627    | No file  | `eb8a830f7290`  |
| 621    | No file  | `eb8a830f7290`  |
| 617    | No file  | `eb8a830f7290`  |
| 615    | No file  | `eb8a830f7290`  |
| 606    | No file  | `eb8a830f7290`  |
| 599    | No file  | `eb8a830f7290`  |
| 592    | No file  | `eb8a830f7290`  |
| 586    | No file  | `eb8a830f7290`  |
| 577    | No file  | `eb8a830f7290`  |
| 569    | No file  | `eb8a830f7290`  |
| 561    | No file  | `eb8a830f7290`  |
| 554    | No file  | `eb8a830f7290`  |
| 542    | No file  | `eb8a830f7290`  |
| 532    | No file  | `eb8a830f7290`  |
| 531    | No file  | `eb8a830f7290`  |
| 526    | No file  | `eb8a830f7290`  |
| 521    | No file  | `eb8a830f7290`  |
| 517    | No file  | `eb8a830f7290`  |
| 510    | No file  | `eb8a830f7290`  |
| 508    | No file  | `eb8a830f7290`  |
| 504    | No file  | `eb8a830f7290`  |
| 497    | No file  | `eb8a830f7290`  |
| 491    | No file  | `eb8a830f7290`  |
| 485    | No file  | `eb8a830f7290`  |
| 478    | No file  | `eb8a830f7290`  |
| 472    | No file  | `eb8a830f7290`  |
| 466    | No file  | `eb8a830f7290`  |
| 457    | No file  | `eb8a830f7290`  |
| 452    | No file  | `eb8a830f7290`  |
| 449    | No file  | `eb8a830f7290`  |
| 435    | No file  | `eb8a830f7290`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                          |
| ---------------------------- | -------- | ------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key; a key without a row shows as plain text instead of a link |
| `languagedata_en.loc`        | Optional | Character name (type `6`, `str_id1` = `character_key`)        |

All multi-byte values are little-endian.

## Layout 2

Client 3561 widened `character_keys` to u32.

### File Layout

A `PABR` table of u32 rows with an empty string table, the shape of
[`itemimprovementdefaultdisplaylist.bss`](itemimprovementdefaultdisplaylist_bss.md).

| Offset              | Type         | Field              | Notes                                   |
| ------------------- | ------------ | ------------------ | --------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                            |
| `+0x04`             | u32          | count              | Number of keys; `122` on client 3474    |
| `+0x08`             | u32[count]   | character_keys     | `characterstatic.dbss` keys; unique     |
| `character_keys+0x00` | String Table | string_table     | Empty string table                      |
| `string_table+0x00` | u32          | string_table_start | End of the keys (`8 + 4 * count`)       |
| `string_table+0x04` | u32          | zero               | `0`                                     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 1

`character_keys` are u16.

### File Layout

| Offset              | Type         | Field              | Notes                                   |
| ------------------- | ------------ | ------------------ | --------------------------------------- |
| `+0x00`             | char[4]      | magic | |
| `+0x04`             | u32          | count | |
| `+0x08`             | u16[count]   | character_keys | |
| `character_keys+0x00` | String Table | string_table | |
| `string_table+0x00` | u32          | string_table_start | |
| `string_table+0x04` | u32          | zero | |

## Key Groups

Key ranges and the developer notes of the `Character_Table_CutScene` sheet
in a private server's `.xlsm` on client 1784; counts and LOC names from
client 3474.

| Keys             | Keys in file | Sheet note (translated)                     | LOC type 6 names                                   |
| ---------------- | ------------ | ------------------------------------------- | -------------------------------------------------- |
| `400` to `410`   | 10           | For cutscenes: PC, object, villagers of each region, boss | Object, PC, Villager, Player          |
| `411` to `430`   | 13           | Tutorial NPCs for staging                   | Tutorial_Illezra_Move, Everfrost_Rare_Fixed        |
| `61032`, `61989` to `61999` | 12 | Not in the sheet                          | A1 Sequence NPC, Sequence NPC                      |
| `44711` to `44714` | 4          | Not in the sheet                            | MediahSequence                                     |
| `62001` to `62047` | 47         | Sequence NPC library, `62001` to `62050`    | Human_Male_Adult_Normal, Other_Mount               |
| `62051` to `62071` | 21         | Sequence monster library, `62051` to `62100` | Monster_Ogre, Monster_Red Nose                    |
| `22914` to `29475` | 15         | Not in the sheet                            | Kalqueesh, Elten, Gumiho, Bari, Lee Duksoo         |

## Field Names

`character_keys` is the `Index` column of the `Character_Table_CutScene`
sheet in a private server's `DataSheets.bexcel` on client 1784, its only
compiled column: the 79 rows match the 79 keys of that client's file in
order, and all 79 are in the client 3474 file. The sheet's note columns
(`#참조1(캐릭터)`, character reference) name each row by its character.

## Notes

- Client 3474 holds the 79 keys of client 1784 plus 43 more. Client 1784
  lists them in ascending order; client 3474 does not (it starts `410`,
  `61990` to `61999`, `61989`, `61032`, `400`), and the order carries no
  meaning found so far.
- On client 3474, `62070` and `62071` have no `characterstatic.dbss` row
  and no LOC type 6 name; every other key has both.
- The server dump of a private server on client 1784 holds the error text
  `CutSceneCharacterStaticStatusManager - linkAndCheckValid` (UTF-16), so
  the server builds a manager over these keys and checks them against the
  character table.
- No client Lua file on client 3474 names the file, the sheet or a
  cutscene character function.

## Open Questions

### What the Client Reads the List For

The client Lua does not read the list, and nothing in the data shows what
membership changes for a character. The 2016 PDB names a function
`PACharacterScene::isCutsceneCharacter`; whether it reads this list is
unknown, since no loader in the PDB names the file.
