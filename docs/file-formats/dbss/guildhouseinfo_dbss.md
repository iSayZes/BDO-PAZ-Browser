# `guildhouseinfo.dbss` Format

## Purpose

The guild houses: one variable-length row per guild house with its town,
its worldmap node and its uses (a [`houseinforeceipe.dbss`](houseinforeceipe_dbss.md)
receipe and the highest level the house reaches with it), the house's
character key after them. The client Lua reads a row through
`ToClient_GetGuildHouseInfoStaticStatusWrapper(houseKey)`. The node houses
are in [`houseinfo.bss`](../bss/houseinfo_bss.md), whose row ends in the same
`Craft` entries. Companion `guildhouseinfooffset.dbss` lists where every row
sits.

On client 3482 the 23 rows cover eight towns: Velia, Olvia, Heidel,
Calpheon City, Altinova, Tarif, Valencia City and Marzana's Villa (town
`650`, the four Valencia guild houses on Shakatu, Taphtar Plain, Pujiya
Canyon and Cadry Ruins). The file is byte for byte the same on clients 1784
and 3482.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                        | Bytes | Records          | Row bytes |
| ------ | -------------- | --------------------------- | ----- | ---------------- | --------- |
| 3      | 3561 and later | `guildhouseinfo.dbss`       | 1,020 | 23 Row, 81 Craft | 8         |
| 3      | 3561 and later | `guildhouseinfooffset.dbss` | 280   | 23 Offset Row    | 12        |
| 2      | 1346 to 3537   | `guildhouseinfo.dbss`       | 974   | 81 Craft, 23 Row | 8         |
| 2      | 1346 to 3537   | `guildhouseinfooffset.dbss` | 234   | 23 Offset Row    | 10        |
| 1      | 1292 to 1341   | `guildhouseinfo.dbss`       | 978   | 81 Craft, 23 Row | 8         |
| 1      | 1292 to 1341   | `guildhouseinfooffset.dbss` | 234   | 23 Offset Row    | 10        |

| Layout | File                        | Known          | Unknown     |
| ------ | --------------------------- | -------------- | ----------- |
| 3      | `guildhouseinfo.dbss`       | 974 B (95.5%)  | 46 B (4.5%) |
| 3      | `guildhouseinfooffset.dbss` | 280 B (100.0%) | 0 B (0.0%)  |
| 2      | `guildhouseinfo.dbss`       | 928 B (95.3%)  | 46 B (4.7%) |
| 2      | `guildhouseinfooffset.dbss` | 234 B (100.0%) | 0 B (0.0%)  |
| 1      | `guildhouseinfo.dbss`       | 932 B (95.3%)  | 46 B (4.7%) |
| 1      | `guildhouseinfooffset.dbss` | 234 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 3 | `0f738e62332f`  |
| 3561   | Layout 3 | `0f738e62332f`  |
| 3537   | Layout 2 | `0f738e62332f`  |
| 3483   | Layout 2 | `0f738e62332f`  |
| 3482   | Layout 2 | `0f738e62332f`  |
| 3474   | Layout 2 | `0f738e62332f`  |
| 3473   | Layout 2 | `0f738e62332f`  |
| 3464   | Layout 2 | `0f738e62332f`  |
| 3458   | Layout 2 | `0f738e62332f`  |
| 3454   | Layout 2 | `0f738e62332f`  |
| 3444   | Layout 2 | `0f738e62332f`  |
| 3435   | Layout 2 | `0f738e62332f`  |
| 3426   | Layout 2 | `0f738e62332f`  |
| 3418   | Layout 2 | `0f738e62332f`  |
| 3412   | Layout 2 | `0f738e62332f`  |
| 3402   | Layout 2 | `0f738e62332f`  |
| 3396   | Layout 2 | `0f738e62332f`  |
| 3387   | Layout 2 | `0f738e62332f`  |
| 3381   | Layout 2 | `0f738e62332f`  |
| 3373   | Layout 2 | `0f738e62332f`  |
| 3364   | Layout 2 | `0f738e62332f`  |
| 3356   | Layout 2 | `0f738e62332f`  |
| 3349   | Layout 2 | `0f738e62332f`  |
| 3342   | Layout 2 | `0f738e62332f`  |
| 3335   | Layout 2 | `0f738e62332f`  |
| 3326   | Layout 2 | `0f738e62332f`  |
| 3321   | Layout 2 | `0f738e62332f`  |
| 3314   | Layout 2 | `0f738e62332f`  |
| 3303   | Layout 2 | `0f738e62332f`  |
| 3302   | Layout 2 | `0f738e62332f`  |
| 3293   | Layout 2 | `0f738e62332f`  |
| 3283   | Layout 2 | `0f738e62332f`  |
| 3275   | Layout 2 | `0f738e62332f`  |
| 3267   | Layout 2 | `0f738e62332f`  |
| 3258   | Layout 2 | `0f738e62332f`  |
| 3251   | Layout 2 | `0f738e62332f`  |
| 3242   | Layout 2 | `0f738e62332f`  |
| 3235   | Layout 2 | `0f738e62332f`  |
| 3229   | Layout 2 | `0f738e62332f`  |
| 3212   | Layout 2 | `0f738e62332f`  |
| 3203   | Layout 2 | `0f738e62332f`  |
| 3193   | Layout 2 | `0f738e62332f`  |
| 3186   | Layout 2 | `0f738e62332f`  |
| 3177   | Layout 2 | `0f738e62332f`  |
| 3169   | Layout 2 | `0f738e62332f`  |
| 3158   | Layout 2 | `0f738e62332f`  |
| 3151   | Layout 2 | `0f738e62332f`  |
| 3144   | Layout 2 | `0f738e62332f`  |
| 3133   | Layout 2 | `0f738e62332f`  |
| 3125   | Layout 2 | `0f738e62332f`  |
| 3118   | Layout 2 | `0f738e62332f`  |
| 3111   | Layout 2 | `0f738e62332f`  |
| 3103   | Layout 2 | `0f738e62332f`  |
| 3095   | Layout 2 | `0f738e62332f`  |
| 3086   | Layout 2 | `0f738e62332f`  |
| 3072   | Layout 2 | `0f738e62332f`  |
| 3062   | Layout 2 | `0f738e62332f`  |
| 3052   | Layout 2 | `0f738e62332f`  |
| 3045   | Layout 2 | `0f738e62332f`  |
| 3037   | Layout 2 | `0f738e62332f`  |
| 3030   | Layout 2 | `0f738e62332f`  |
| 3021   | Layout 2 | `0f738e62332f`  |
| 3012   | Layout 2 | `0f738e62332f`  |
| 3002   | Layout 2 | `0f738e62332f`  |
| 2995   | Layout 2 | `0f738e62332f`  |
| 2987   | Layout 2 | `0f738e62332f`  |
| 2978   | Layout 2 | `0f738e62332f`  |
| 2970   | Layout 2 | `0f738e62332f`  |
| 2959   | Layout 2 | `0f738e62332f`  |
| 2951   | Layout 2 | `0f738e62332f`  |
| 2942   | Layout 2 | `0f738e62332f`  |
| 2935   | Layout 2 | `0f738e62332f`  |
| 2932   | Layout 2 | `0f738e62332f`  |
| 2923   | Layout 2 | `0f738e62332f`  |
| 2919   | Layout 2 | `0f738e62332f`  |
| 2907   | Layout 2 | `0f738e62332f`  |
| 2900   | Layout 2 | `0f738e62332f`  |
| 2891   | Layout 2 | `0f738e62332f`  |
| 2882   | Layout 2 | `0f738e62332f`  |
| 2872   | Layout 2 | `0f738e62332f`  |
| 2863   | Layout 2 | `0f738e62332f`  |
| 2855   | Layout 2 | `0f738e62332f`  |
| 2849   | Layout 2 | `0f738e62332f`  |
| 2844   | Layout 2 | `0f738e62332f`  |
| 2834   | Layout 2 | `0f738e62332f`  |
| 2825   | Layout 2 | `0f738e62332f`  |
| 2819   | Layout 2 | `0f738e62332f`  |
| 2811   | Layout 2 | `0f738e62332f`  |
| 2803   | Layout 2 | `0f738e62332f`  |
| 2794   | Layout 2 | `0f738e62332f`  |
| 2783   | Layout 2 | `0f738e62332f`  |
| 2774   | Layout 2 | `0f738e62332f`  |
| 2765   | Layout 2 | `0f738e62332f`  |
| 2756   | Layout 2 | `0f738e62332f`  |
| 2750   | Layout 2 | `0f738e62332f`  |
| 2743   | Layout 2 | `0f738e62332f`  |
| 2736   | Layout 2 | `0f738e62332f`  |
| 2726   | Layout 2 | `0f738e62332f`  |
| 2717   | Layout 2 | `0f738e62332f`  |
| 2709   | Layout 2 | `0f738e62332f`  |
| 2703   | Layout 2 | `0f738e62332f`  |
| 2695   | Layout 2 | `0f738e62332f`  |
| 2684   | Layout 2 | `0f738e62332f`  |
| 2672   | Layout 2 | `0f738e62332f`  |
| 2665   | Layout 2 | `0f738e62332f`  |
| 2657   | Layout 2 | `0f738e62332f`  |
| 2649   | Layout 2 | `0f738e62332f`  |
| 2644   | Layout 2 | `0f738e62332f`  |
| 2637   | Layout 2 | `0f738e62332f`  |
| 2629   | Layout 2 | `0f738e62332f`  |
| 2619   | Layout 2 | `0f738e62332f`  |
| 2612   | Layout 2 | `0f738e62332f`  |
| 2606   | Layout 2 | `0f738e62332f`  |
| 2602   | Layout 2 | `0f738e62332f`  |
| 2601   | Layout 2 | `0f738e62332f`  |
| 2592   | Layout 2 | `0f738e62332f`  |
| 2583   | Layout 2 | `0f738e62332f`  |
| 2575   | Layout 2 | `0f738e62332f`  |
| 2567   | Layout 2 | `0f738e62332f`  |
| 2560   | Layout 2 | `0f738e62332f`  |
| 2553   | Layout 2 | `0f738e62332f`  |
| 2545   | Layout 2 | `0f738e62332f`  |
| 2538   | Layout 2 | `0f738e62332f`  |
| 2529   | Layout 2 | `0f738e62332f`  |
| 2519   | Layout 2 | `0f738e62332f`  |
| 2513   | Layout 2 | `0f738e62332f`  |
| 2510   | Layout 2 | `0f738e62332f`  |
| 2507   | Layout 2 | `0f738e62332f`  |
| 2503   | Layout 2 | `0f738e62332f`  |
| 2498   | Layout 2 | `0f738e62332f`  |
| 2492   | Layout 2 | `0f738e62332f`  |
| 2487   | Layout 2 | `0f738e62332f`  |
| 2480   | Layout 2 | `0f738e62332f`  |
| 2474   | Layout 2 | `0f738e62332f`  |
| 2468   | Layout 2 | `0f738e62332f`  |
| 2460   | Layout 2 | `0f738e62332f`  |
| 2453   | Layout 2 | `0f738e62332f`  |
| 2444   | Layout 2 | `0f738e62332f`  |
| 2438   | Layout 2 | `0f738e62332f`  |
| 2434   | Layout 2 | `0f738e62332f`  |
| 2429   | Layout 2 | `0f738e62332f`  |
| 2421   | Layout 2 | `0f738e62332f`  |
| 2414   | Layout 2 | `0f738e62332f`  |
| 2407   | Layout 2 | `0f738e62332f`  |
| 2401   | Layout 2 | `0f738e62332f`  |
| 2397   | Layout 2 | `0f738e62332f`  |
| 2393   | Layout 2 | `0f738e62332f`  |
| 2384   | Layout 2 | `0f738e62332f`  |
| 2378   | Layout 2 | `0f738e62332f`  |
| 2372   | Layout 2 | `0f738e62332f`  |
| 2358   | Layout 2 | `0f738e62332f`  |
| 2352   | Layout 2 | `0f738e62332f`  |
| 2347   | Layout 2 | `0f738e62332f`  |
| 2343   | Layout 2 | `0f738e62332f`  |
| 2335   | Layout 2 | `0f738e62332f`  |
| 2327   | Layout 2 | `0f738e62332f`  |
| 2324   | Layout 2 | `0f738e62332f`  |
| 2319   | Layout 2 | `0f738e62332f`  |
| 2313   | Layout 2 | `0f738e62332f`  |
| 2308   | Layout 2 | `0f738e62332f`  |
| 2302   | Layout 2 | `0f738e62332f`  |
| 2295   | Layout 2 | `0f738e62332f`  |
| 2290   | Layout 2 | `0f738e62332f`  |
| 2284   | Layout 2 | `0f738e62332f`  |
| 2276   | Layout 2 | `0f738e62332f`  |
| 2269   | Layout 2 | `0f738e62332f`  |
| 2259   | Layout 2 | `0f738e62332f`  |
| 2250   | Layout 2 | `0f738e62332f`  |
| 2243   | Layout 2 | `0f738e62332f`  |
| 2235   | Layout 2 | `0f738e62332f`  |
| 2229   | Layout 2 | `0f738e62332f`  |
| 2224   | Layout 2 | `0f738e62332f`  |
| 2218   | Layout 2 | `0f738e62332f`  |
| 2215   | Layout 2 | `0f738e62332f`  |
| 2207   | Layout 2 | `0f738e62332f`  |
| 2203   | Layout 2 | `0f738e62332f`  |
| 2196   | Layout 2 | `0f738e62332f`  |
| 2192   | Layout 2 | `0f738e62332f`  |
| 2189   | Layout 2 | `0f738e62332f`  |
| 2183   | Layout 2 | `0f738e62332f`  |
| 2179   | Layout 2 | `0f738e62332f`  |
| 2171   | Layout 2 | `0f738e62332f`  |
| 2163   | Layout 2 | `0f738e62332f`  |
| 2156   | Layout 2 | `0f738e62332f`  |
| 2151   | Layout 2 | `0f738e62332f`  |
| 2147   | Layout 2 | `0f738e62332f`  |
| 2142   | Layout 2 | `0f738e62332f`  |
| 2138   | Layout 2 | `0f738e62332f`  |
| 2134   | Layout 2 | `0f738e62332f`  |
| 2130   | Layout 2 | `0f738e62332f`  |
| 2122   | Layout 2 | `0f738e62332f`  |
| 2107   | Layout 2 | `0f738e62332f`  |
| 2098   | Layout 2 | `0f738e62332f`  |
| 2089   | Layout 2 | `0f738e62332f`  |
| 2081   | Layout 2 | `0f738e62332f`  |
| 2073   | Layout 2 | `0f738e62332f`  |
| 2067   | Layout 2 | `0f738e62332f`  |
| 2063   | Layout 2 | `0f738e62332f`  |
| 2059   | Layout 2 | `0f738e62332f`  |
| 2052   | Layout 2 | `0f738e62332f`  |
| 2044   | Layout 2 | `0f738e62332f`  |
| 2039   | Layout 2 | `0f738e62332f`  |
| 2032   | Layout 2 | `0f738e62332f`  |
| 2025   | Layout 2 | `0f738e62332f`  |
| 2011   | Layout 2 | `0f738e62332f`  |
| 2005   | Layout 2 | `0f738e62332f`  |
| 2000   | Layout 2 | `0f738e62332f`  |
| 1996   | Layout 2 | `0f738e62332f`  |
| 1991   | Layout 2 | `0f738e62332f`  |
| 1985   | Layout 2 | `0f738e62332f`  |
| 1980   | Layout 2 | `0f738e62332f`  |
| 1969   | Layout 2 | `0f738e62332f`  |
| 1964   | Layout 2 | `0f738e62332f`  |
| 1958   | Layout 2 | `0f738e62332f`  |
| 1950   | Layout 2 | `0f738e62332f`  |
| 1945   | Layout 2 | `0f738e62332f`  |
| 1937   | Layout 2 | `0f738e62332f`  |
| 1933   | Layout 2 | `0f738e62332f`  |
| 1927   | Layout 2 | `0f738e62332f`  |
| 1921   | Layout 2 | `0f738e62332f`  |
| 1914   | Layout 2 | `0f738e62332f`  |
| 1908   | Layout 2 | `0f738e62332f`  |
| 1897   | Layout 2 | `0f738e62332f`  |
| 1892   | Layout 2 | `0f738e62332f`  |
| 1886   | Layout 2 | `0f738e62332f`  |
| 1881   | Layout 2 | `0f738e62332f`  |
| 1871   | Layout 2 | `0f738e62332f`  |
| 1866   | Layout 2 | `0f738e62332f`  |
| 1862   | Layout 2 | `0f738e62332f`  |
| 1854   | Layout 2 | `0f738e62332f`  |
| 1846   | Layout 2 | `0f738e62332f`  |
| 1838   | Layout 2 | `0f738e62332f`  |
| 1832   | Layout 2 | `0f738e62332f`  |
| 1826   | Layout 2 | `0f738e62332f`  |
| 1822   | Layout 2 | `0f738e62332f`  |
| 1818   | Layout 2 | `0f738e62332f`  |
| 1804   | Layout 2 | `0f738e62332f`  |
| 1794   | Layout 2 | `0f738e62332f`  |
| 1790   | Layout 2 | `0f738e62332f`  |
| 1784   | Layout 2 | `0f738e62332f`  |
| 1774   | Layout 2 | `0f738e62332f`  |
| 1771   | Layout 2 | `0f738e62332f`  |
| 1762   | Layout 2 | `0f738e62332f`  |
| 1759   | Layout 2 | `0f738e62332f`  |
| 1754   | Layout 2 | `0f738e62332f`  |
| 1749   | Layout 2 | `0f738e62332f`  |
| 1743   | Layout 2 | `0f738e62332f`  |
| 1737   | Layout 2 | `0f738e62332f`  |
| 1731   | Layout 2 | `0f738e62332f`  |
| 1725   | Layout 2 | `0f738e62332f`  |
| 1717   | Layout 2 | `0f738e62332f`  |
| 1710   | Layout 2 | `0f738e62332f`  |
| 1704   | Layout 2 | `0f738e62332f`  |
| 1698   | Layout 2 | `0f738e62332f`  |
| 1690   | Layout 2 | `0f738e62332f`  |
| 1685   | Layout 2 | `0f738e62332f`  |
| 1680   | Layout 2 | `0f738e62332f`  |
| 1674   | Layout 2 | `0f738e62332f`  |
| 1668   | Layout 2 | `0f738e62332f`  |
| 1659   | Layout 2 | `0f738e62332f`  |
| 1649   | Layout 2 | `0f738e62332f`  |
| 1642   | Layout 2 | `0f738e62332f`  |
| 1636   | Layout 2 | `0f738e62332f`  |
| 1628   | Layout 2 | `0f738e62332f`  |
| 1622   | Layout 2 | `0f738e62332f`  |
| 1614   | Layout 2 | `0f738e62332f`  |
| 1608   | Layout 2 | `0f738e62332f`  |
| 1602   | Layout 2 | `0f738e62332f`  |
| 1598   | Layout 2 | `0f738e62332f`  |
| 1594   | Layout 2 | `0f738e62332f`  |
| 1590   | Layout 2 | `0f738e62332f`  |
| 1587   | Layout 2 | `0f738e62332f`  |
| 1584   | Layout 2 | `0f738e62332f`  |
| 1579   | Layout 2 | `0f738e62332f`  |
| 1572   | Layout 2 | `0f738e62332f`  |
| 1565   | Layout 2 | `0f738e62332f`  |
| 1559   | Layout 2 | `0f738e62332f`  |
| 1554   | Layout 2 | `0f738e62332f`  |
| 1547   | Layout 2 | `0f738e62332f`  |
| 1537   | Layout 2 | `0f738e62332f`  |
| 1529   | Layout 2 | `0f738e62332f`  |
| 1524   | Layout 2 | `0f738e62332f`  |
| 1519   | Layout 2 | `0f738e62332f`  |
| 1509   | Layout 2 | `0f738e62332f`  |
| 1506   | Layout 2 | `0f738e62332f`  |
| 1504   | Layout 2 | `0f738e62332f`  |
| 1500   | Layout 2 | `0f738e62332f`  |
| 1493   | Layout 2 | `0f738e62332f`  |
| 1489   | Layout 2 | `0f738e62332f`  |
| 1485   | Layout 2 | `0f738e62332f`  |
| 1481   | Layout 2 | `0f738e62332f`  |
| 1474   | Layout 2 | `0f738e62332f`  |
| 1466   | Layout 2 | `0f738e62332f`  |
| 1462   | Layout 2 | `0f738e62332f`  |
| 1459   | Layout 2 | `0f738e62332f`  |
| 1453   | Layout 2 | `0f738e62332f`  |
| 1450   | Layout 2 | `0f738e62332f`  |
| 1445   | Layout 2 | `0f738e62332f`  |
| 1439   | Layout 2 | `0f738e62332f`  |
| 1433   | Layout 2 | `0f738e62332f`  |
| 1430   | Layout 2 | `0f738e62332f`  |
| 1426   | Layout 2 | `0f738e62332f`  |
| 1421   | Layout 2 | `0f738e62332f`  |
| 1417   | Layout 2 | `0f738e62332f`  |
| 1416   | Layout 2 | `0f738e62332f`  |
| 1409   | Layout 2 | `0f738e62332f`  |
| 1405   | Layout 2 | `0f738e62332f`  |
| 1401   | Layout 2 | `0f738e62332f`  |
| 1396   | Layout 2 | `0f738e62332f`  |
| 1391   | Layout 2 | `0f738e62332f`  |
| 1390   | Layout 2 | `0f738e62332f`  |
| 1386   | Layout 2 | `0f738e62332f`  |
| 1381   | Layout 2 | `0f738e62332f`  |
| 1379   | Layout 2 | `0f738e62332f`  |
| 1372   | Layout 2 | `0f738e62332f`  |
| 1366   | Layout 2 | `0f738e62332f`  |
| 1364   | Layout 2 | `0f738e62332f`  |
| 1363   | Layout 2 | `0f738e62332f`  |
| 1360   | Layout 2 | `0f738e62332f`  |
| 1358   | Layout 2 | `0f738e62332f`  |
| 1355   | Layout 2 | `0f738e62332f`  |
| 1351   | Layout 2 | `0f738e62332f`  |
| 1348   | Layout 2 | `0f738e62332f`  |
| 1346   | Layout 2 | `0f738e62332f`  |
| 1341   | Layout 1 | `0f738e62332f`  |
| 1340   | Layout 1 | `0f738e62332f`  |
| 1338   | Layout 1 | `0f738e62332f`  |
| 1335   | Layout 1 | `0f738e62332f`  |
| 1333   | Layout 1 | `0f738e62332f`  |
| 1329   | Layout 1 | `0f738e62332f`  |
| 1327   | Layout 1 | `0f738e62332f`  |
| 1324   | Layout 1 | `0f738e62332f`  |
| 1321   | Layout 1 | `0f738e62332f`  |
| 1319   | Layout 1 | `0f738e62332f`  |
| 1318   | Layout 1 | `0f738e62332f`  |
| 1316   | Layout 1 | `0f738e62332f`  |
| 1313   | Layout 1 | `0f738e62332f`  |
| 1311   | Layout 1 | `0f738e62332f`  |
| 1309   | Layout 1 | `0f738e62332f`  |
| 1304   | Layout 1 | `0f738e62332f`  |
| 1292   | Layout 1 | `0f738e62332f`  |
| 1286   | No file  | `0f738e62332f`  |
| 1280   | No file  | `0f738e62332f`  |
| 1276   | No file  | `0f738e62332f`  |
| 1267   | No file  | `0f738e62332f`  |
| 1261   | No file  | `0f738e62332f`  |
| 1256   | No file  | `0f738e62332f`  |
| 1250   | No file  | `0f738e62332f`  |
| 1246   | No file  | `0f738e62332f`  |
| 1239   | No file  | `0f738e62332f`  |
| 1230   | No file  | `0f738e62332f`  |
| 1226   | No file  | `0f738e62332f`  |
| 1220   | No file  | `0f738e62332f`  |
| 1217   | No file  | `0f738e62332f`  |
| 1211   | No file  | `0f738e62332f`  |
| 1210   | No file  | `0f738e62332f`  |
| 1208   | No file  | `0f738e62332f`  |
| 1203   | No file  | `0f738e62332f`  |
| 1197   | No file  | `0f738e62332f`  |
| 1194   | No file  | `0f738e62332f`  |
| 1192   | No file  | `0f738e62332f`  |
| 1187   | No file  | `0f738e62332f`  |
| 1183   | No file  | `0f738e62332f`  |
| 1177   | No file  | `0f738e62332f`  |
| 1173   | No file  | `0f738e62332f`  |
| 1167   | No file  | `0f738e62332f`  |
| 1164   | No file  | `0f738e62332f`  |
| 1156   | No file  | `0f738e62332f`  |
| 1149   | No file  | `0f738e62332f`  |
| 1144   | No file  | `0f738e62332f`  |
| 1137   | No file  | `0f738e62332f`  |
| 1132   | No file  | `0f738e62332f`  |
| 1127   | No file  | `0f738e62332f`  |
| 1122   | No file  | `0f738e62332f`  |
| 1118   | No file  | `0f738e62332f`  |
| 1114   | No file  | `0f738e62332f`  |
| 1109   | No file  | `0f738e62332f`  |
| 1102   | No file  | `0f738e62332f`  |
| 1096   | No file  | `0f738e62332f`  |
| 1088   | No file  | `0f738e62332f`  |
| 1081   | No file  | `0f738e62332f`  |
| 1076   | No file  | `0f738e62332f`  |
| 1069   | No file  | `0f738e62332f`  |
| 1064   | No file  | `0f738e62332f`  |
| 1058   | No file  | `0f738e62332f`  |
| 1051   | No file  | `0f738e62332f`  |
| 1044   | No file  | `0f738e62332f`  |
| 1036   | No file  | `0f738e62332f`  |
| 1026   | No file  | `0f738e62332f`  |
| 1016   | No file  | `0f738e62332f`  |
| 1009   | No file  | `0f738e62332f`  |
| 1005   | No file  | `0f738e62332f`  |
| 1000   | No file  | `0f738e62332f`  |
| 998    | No file  | `0f738e62332f`  |
| 990    | No file  | `0f738e62332f`  |
| 979    | No file  | `0f738e62332f`  |
| 972    | No file  | `0f738e62332f`  |
| 963    | No file  | `0f738e62332f`  |
| 955    | No file  | `0f738e62332f`  |
| 946    | No file  | `0f738e62332f`  |
| 938    | No file  | `0f738e62332f`  |
| 927    | No file  | `0f738e62332f`  |
| 911    | No file  | `0f738e62332f`  |
| 904    | No file  | `0f738e62332f`  |
| 899    | No file  | `0f738e62332f`  |
| 894    | No file  | `0f738e62332f`  |
| 885    | No file  | `0f738e62332f`  |
| 879    | No file  | `0f738e62332f`  |
| 872    | No file  | `0f738e62332f`  |
| 864    | No file  | `0f738e62332f`  |
| 855    | No file  | `0f738e62332f`  |
| 853    | No file  | `0f738e62332f`  |
| 845    | No file  | `0f738e62332f`  |
| 837    | No file  | `0f738e62332f`  |
| 829    | No file  | `0f738e62332f`  |
| 822    | No file  | `0f738e62332f`  |
| 814    | No file  | `0f738e62332f`  |
| 805    | No file  | `0f738e62332f`  |
| 794    | No file  | `0f738e62332f`  |
| 787    | No file  | `0f738e62332f`  |
| 780    | No file  | `0f738e62332f`  |
| 771    | No file  | `0f738e62332f`  |
| 760    | No file  | `0f738e62332f`  |
| 748    | No file  | `0f738e62332f`  |
| 741    | No file  | `0f738e62332f`  |
| 736    | No file  | `0f738e62332f`  |
| 731    | No file  | `0f738e62332f`  |
| 723    | No file  | `0f738e62332f`  |
| 711    | No file  | `0f738e62332f`  |
| 707    | No file  | `0f738e62332f`  |
| 697    | No file  | `0f738e62332f`  |
| 689    | No file  | `0f738e62332f`  |
| 683    | No file  | `0f738e62332f`  |
| 678    | No file  | `0f738e62332f`  |
| 670    | No file  | `0f738e62332f`  |
| 661    | No file  | `0f738e62332f`  |
| 656    | No file  | `0f738e62332f`  |
| 652    | No file  | `0f738e62332f`  |
| 643    | No file  | `0f738e62332f`  |
| 637    | No file  | `0f738e62332f`  |
| 630    | No file  | `0f738e62332f`  |
| 627    | No file  | `0f738e62332f`  |
| 621    | No file  | `0f738e62332f`  |
| 617    | No file  | `0f738e62332f`  |
| 615    | No file  | `0f738e62332f`  |
| 606    | No file  | `0f738e62332f`  |
| 599    | No file  | `0f738e62332f`  |
| 592    | No file  | `0f738e62332f`  |
| 586    | No file  | `0f738e62332f`  |
| 577    | No file  | `0f738e62332f`  |
| 569    | No file  | `0f738e62332f`  |
| 561    | No file  | `0f738e62332f`  |
| 554    | No file  | `0f738e62332f`  |
| 542    | No file  | `0f738e62332f`  |
| 532    | No file  | `0f738e62332f`  |
| 531    | No file  | `0f738e62332f`  |
| 526    | No file  | `0f738e62332f`  |
| 521    | No file  | `0f738e62332f`  |
| 517    | No file  | `0f738e62332f`  |
| 510    | No file  | `0f738e62332f`  |
| 508    | No file  | `0f738e62332f`  |
| 504    | No file  | `0f738e62332f`  |
| 497    | No file  | `0f738e62332f`  |
| 491    | No file  | `0f738e62332f`  |
| 485    | No file  | `0f738e62332f`  |
| 478    | No file  | `0f738e62332f`  |
| 472    | No file  | `0f738e62332f`  |
| 466    | No file  | `0f738e62332f`  |
| 457    | No file  | `0f738e62332f`  |
| 452    | No file  | `0f738e62332f`  |
| 449    | No file  | `0f738e62332f`  |
| 435    | No file  | `0f738e62332f`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                                      |
| ---------------------------- | -------- | ----------------------------------------------------------------------------------------- |
| `guildhouseinfooffset.dbss`  | Optional | `character_key -> (data_offset, data_size)` of every row; the parser walks the main file without it |
| `houseinforeceipe.dbss`      | Optional | Korean receipe names for the uses when LOC has none                                        |
| `characterstaticoffset.dbss` | Optional | The `characterstatic.dbss` keys, so a house key without a row shows as plain text          |
| `languagedata_en.loc`        | Optional | House names (type 6), town names (type 17), node names (type 29), receipe names (type 16)  |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32. The hex in an
`unknown_<hex>` name is the offset in Layout 2.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u32        | count | Number of rows |
| `+0x04` | Row[count] | rows  | See Row        |

On client 3482 12 rows hold four uses and 11 hold three. A row of four is 48
bytes, a row of three 40.

### Row (variable: 16 bytes + crafts)

| Offset        | Type               | Field             | Notes                                                                                   |
| ------------- | ------------------ | ----------------- | --------------------------------------------------------------------------------------- |
| `+0x00`       | u16                | affiliated_town   | Town the house belongs to, a `regioninfo.bss` region key (LOC type 17: `5` Velia, `229` Valencia City) |
| `+0x02`       | u32                | parent_node_key   | Worldmap node of the house (LOC type 29); `getParentNodeKey()`                          |
| `+0x06`       | u32                | craft_count       | Number of `crafts`; `getReceipeCount()`                                                  |
| `+0x0A`       | Craft[craft_count] | crafts            | The uses the house can be set to; see Craft                                             |
| `crafts+0x00` | u32                | character_key     | Row key: the house's `characterstatic.dbss` character                                    |
| `crafts+0x04` | u16                | unknown_crafts_02 | `0xFFFF` on every row of every checked client, see Open Questions                        |

### Craft (8 bytes)

| Offset  | Type | Field       | Notes                                                                       |
| ------- | ---- | ----------- | --------------------------------------------------------------------------- |
| `+0x00` | u32  | receipe_key | [`houseinforeceipe.dbss`](houseinforeceipe_dbss.md) receipe key; `getHouseCraftWrapperByIndex(i):getReceipeKeyRaw()` |
| `+0x04` | u32  | level       | Highest level of the use in this house; `getMaxLevel(receipeKey)`            |

Every row (client 3482) ends with receipe `1610` (Mount Part Workshop) at
level 1, `2` (Storage) at level 5 and `50001` (Guild Storage level 2) at
level 3. The four-use rows open with `1601` (Guild Shipyard) or `1602`
(Elephant Nursery) at level 2.

### `guildhouseinfooffset.dbss`

Bare offset table into `guildhouseinfo.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                  |
| ------- | ----------------- | ----- | -------------------------------------- |
| `+0x00` | u32               | count | Equals the `guildhouseinfo.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                         |

### Offset Row (12 bytes)

| Offset  | Type | Field         | Notes                                                           |
| ------- | ---- | ------------- | --------------------------------------------------------------- |
| `+0x00` | u32  | character_key | Key of the row it points at                                     |
| `+0x04` | u32  | data_offset   | Absolute offset of the row in `guildhouseinfo.dbss`, at `affiliated_town` |
| `+0x08` | u32  | data_size     | The whole row: `48` or `40` bytes                               |

Read by `parse_bare_offset_rows()` in `_common/pabr_offset.py`. The index
rows are in another order than the file; on clients 1784 and 3482 every
index row points at a row whose `character_key` is its key.

## Layout 2

`character_key` is a u16, so a row is `46` or `38` bytes.

### Row (variable: 14 bytes + crafts)

| Offset        | Type               | Field             | Notes                                                                                   |
| ------------- | ------------------ | ----------------- | --------------------------------------------------------------------------------------- |
| `+0x00`       | u16                | affiliated_town | |
| `+0x02`       | u32                | parent_node_key | |
| `+0x06`       | u32                | craft_count | |
| `+0x0A`       | Craft[craft_count] | crafts | |
| `crafts+0x00` | u16                | character_key | |
| `crafts+0x02` | u16                | unknown_crafts_02 | |

### Offset Row (10 bytes)

| Offset  | Type | Field         | Notes                                                           |
| ------- | ---- | ------------- | --------------------------------------------------------------- |
| `+0x00` | u16  | character_key | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 1

The count is a u64, so the rows and every `data_offset` start 4 bytes later.

### File Layout

| Offset  | Type       | Field | Notes          |
| ------- | ---------- | ----- | -------------- |
| `+0x00` | u64        | count | Number of rows |
| `+0x08` | Row[count] | rows  | See Row        |

## Field Names

The `GuildHouseInfo` sheet of the version 1784 server datasheets has the
columns `CharacterKey`, `AffiliatedTown`, `ParentNode` and `CraftList`
(`1601:2, 1610:1, 2:5, 50001:3`). The 2016 `gc::GuildHouseInfoStaticStatus`
holds `_affiliatedTownKey`, `_parentNodeKey`, `_houseCraftList`
(`gc::HouseInfoCraft`: `_receipeKey`, `_level`) and `_key`, in the file's
order.

| Field           | Column           | Same value (client 1784) |
| --------------- | ---------------- | ------------------------ |
| character_key   | `CharacterKey`   | 23 of 23                 |
| affiliated_town | `AffiliatedTown` | 23 of 23                 |
| parent_node_key | `ParentNode`     | 23 of 23                 |
| crafts          | `CraftList`      | 23 of 23                 |

## Notes

- The guild house Lua (`worldmap_grand_guildcraft.luac`,
  `worldmap_grand_guildhousecontrol.luac`,
  `panel_worldmap_guildhousemanagement_renew.luac`) calls `getHouseName()`,
  `getParentNodeKey()`, `getReceipeCount()`,
  `getHouseCraftWrapperByIndex(index)`, `getHouseCraftWrapperByKeyRaw(key)`
  and `getMaxLevel(receipeKey)` on the wrapper.
- Guild houses of one town share a node: the seven Calpheon City guild
  houses (`2427` to `2704`) node `601`, the four Valencia City houses
  `3355` to `3358` node `1301`. The houses `3351` to `3354` of town `650`
  sit on four different nodes.
- Grána (`3520`) and O'draxxia (`3806`) Guild Houses are house characters of
  [`householdlist.bss`](../bss/householdlist_bss.md) with no row here.

## Open Questions

### What `unknown_crafts_02` Holds

The u16 after the key is `0xFFFF` on every row of every checked client, as
`unknown_0a` after the key of [`houseinfo.bss`](../bss/houseinfo_bss.md). The
game code of client 1784 sets it to `0xFFFF`, never changes it and gives it no
name. The 2016 `gc::GuildHouseInfoStaticStatus` follows `_key` with
`bool _isBlockedNpcWork` and `KeyType<short,-1> _territoryKey`, whose unset
value is `-1`. No sheet column fills the field, so it is not named.
