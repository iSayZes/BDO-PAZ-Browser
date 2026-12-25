# Empty DBSS Tables Format

## Purpose

DBSS tables the client ships with no records. Each file below is a u32 count
of `0` and nothing else, on every client checked (1784 and 3473):

| Main file               | Offset companion              |
| ----------------------- | ----------------------------- |
| `alchemystatus.dbss`    | `alchemystatusoffset.dbss`    |
| `buffcondition.dbss`    | `buffconditionoffset.dbss`    |
| `cashforui.dbss`        | `cashforuioffset.dbss`        |
| `chinaspawnoption.dbss` | `chinaspawnoptionoffset.dbss` |
| `grenadedata.dbss`      | `grenadedataoffset.dbss`      |
| `installation.dbss`     | `installationoffset.dbss`     |
| `petmarketsetting.dbss` | `petmarketsettingoffset.dbss` |
| `petset.dbss`           | `petsetoffset.dbss`           |
| `servantcategory.dbss`  | `servantcategoryoffset.dbss`  |
| `worldquest.dbss`       | `worldquestoffset.dbss`       |

`worldquestoffset.dbss` ships on clients 1598 to 2059. From client 2063 on
`worldquest.dbss` has no offset companion.

`itemcouponreward.dbss` also declares zero records but has 12 bytes after the
count; see [itemcouponreward](itemcouponreward_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | ------- | --------- |
| 1      | 1256 and later | `alchemystatus.dbss`          | 4     | -       | -         |
| 1      | 1256 and later | `alchemystatusoffset.dbss`    | 4     | -       | -         |
| 1      | 1239 and later | `buffcondition.dbss`          | 4     | -       | -         |
| 1      | 1239 and later | `buffconditionoffset.dbss`    | 4     | -       | -         |
| 1      | 1286 and later | `cashforui.dbss`              | 4     | -       | -         |
| 1      | 1286 and later | `cashforuioffset.dbss`        | 4     | -       | -         |
| 1      | 1346 and later | `chinaspawnoption.dbss`       | 4     | -       | -         |
| 1      | 1346 and later | `chinaspawnoptionoffset.dbss` | 4     | -       | -         |
| 1      | 1267 and later | `grenadedata.dbss`            | 4     | -       | -         |
| 1      | 1267 and later | `grenadedataoffset.dbss`      | 4     | -       | -         |
| 1      | 1267 and later | `installation.dbss`           | 4     | -       | -         |
| 1      | 1267 and later | `installationoffset.dbss`     | 4     | -       | -         |
| 1      | 1261 and later | `petmarketsetting.dbss`       | 4     | -       | -         |
| 1      | 1261 and later | `petmarketsettingoffset.dbss` | 4     | -       | -         |
| 1      | 1313 and later | `petset.dbss`                 | 4     | -       | -         |
| 1      | 1313 and later | `petsetoffset.dbss`           | 4     | -       | -         |
| 1      | 1774 and later | `servantcategory.dbss`        | 4     | -       | -         |
| 1      | 1774 and later | `servantcategoryoffset.dbss`  | 4     | -       | -         |
| 1      | 1774 and later | `worldquest.dbss`             | 4     | -       | -         |
| 1      | 1774 and later | `worldquestoffset.dbss`       | 4     | -       | -         |

| Layout | File                          | Known        | Unknown    |
| ------ | ----------------------------- | ------------ | ---------- |
| 1      | `alchemystatus.dbss`          | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `alchemystatusoffset.dbss`    | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `buffcondition.dbss`          | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `buffconditionoffset.dbss`    | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `cashforui.dbss`              | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `cashforuioffset.dbss`        | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `chinaspawnoption.dbss`       | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `chinaspawnoptionoffset.dbss` | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `grenadedata.dbss`            | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `grenadedataoffset.dbss`      | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `installation.dbss`           | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `installationoffset.dbss`     | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `petmarketsetting.dbss`       | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `petmarketsettingoffset.dbss` | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `petset.dbss`                 | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `petsetoffset.dbss`           | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `servantcategory.dbss`        | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `servantcategoryoffset.dbss`  | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `worldquest.dbss`             | 4 B (100.0%) | 0 B (0.0%) |
| 1      | `worldquestoffset.dbss`       | 4 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 1             | `205187fdb766`  |
| 3537   | Layout 1             | `205187fdb766`  |
| 3483   | Layout 1             | `205187fdb766`  |
| 3482   | Layout 1             | `205187fdb766`  |
| 3474   | Layout 1             | `205187fdb766`  |
| 3473   | Layout 1             | `205187fdb766`  |
| 3464   | Layout 1             | `205187fdb766`  |
| 3458   | Layout 1             | `205187fdb766`  |
| 3454   | Layout 1             | `205187fdb766`  |
| 3444   | Layout 1             | `205187fdb766`  |
| 3435   | Layout 1             | `205187fdb766`  |
| 3426   | Layout 1             | `205187fdb766`  |
| 3418   | Layout 1             | `205187fdb766`  |
| 3412   | Layout 1             | `205187fdb766`  |
| 3402   | Layout 1             | `205187fdb766`  |
| 3396   | Layout 1             | `205187fdb766`  |
| 3387   | Layout 1             | `205187fdb766`  |
| 3381   | Layout 1             | `205187fdb766`  |
| 3373   | Layout 1             | `205187fdb766`  |
| 3364   | Layout 1             | `205187fdb766`  |
| 3356   | Layout 1             | `205187fdb766`  |
| 3349   | Layout 1             | `205187fdb766`  |
| 3342   | Layout 1             | `205187fdb766`  |
| 3335   | Layout 1             | `205187fdb766`  |
| 3326   | Layout 1             | `205187fdb766`  |
| 3321   | Layout 1             | `205187fdb766`  |
| 3314   | Layout 1             | `205187fdb766`  |
| 3303   | Layout 1             | `205187fdb766`  |
| 3302   | Layout 1             | `205187fdb766`  |
| 3293   | Layout 1             | `205187fdb766`  |
| 3283   | Layout 1             | `205187fdb766`  |
| 3275   | Layout 1             | `205187fdb766`  |
| 3267   | Layout 1             | `205187fdb766`  |
| 3258   | Layout 1             | `205187fdb766`  |
| 3251   | Layout 1             | `205187fdb766`  |
| 3242   | Layout 1             | `205187fdb766`  |
| 3235   | Layout 1             | `205187fdb766`  |
| 3229   | Layout 1             | `205187fdb766`  |
| 3212   | Layout 1             | `205187fdb766`  |
| 3203   | Layout 1             | `205187fdb766`  |
| 3193   | Layout 1             | `205187fdb766`  |
| 3186   | Layout 1             | `205187fdb766`  |
| 3177   | Layout 1             | `205187fdb766`  |
| 3169   | Layout 1             | `205187fdb766`  |
| 3158   | Layout 1             | `205187fdb766`  |
| 3151   | Layout 1             | `205187fdb766`  |
| 3144   | Layout 1             | `205187fdb766`  |
| 3133   | Layout 1             | `205187fdb766`  |
| 3125   | Layout 1             | `205187fdb766`  |
| 3118   | Layout 1             | `205187fdb766`  |
| 3111   | Layout 1             | `205187fdb766`  |
| 3103   | Layout 1             | `205187fdb766`  |
| 3095   | Layout 1             | `205187fdb766`  |
| 3086   | Layout 1             | `205187fdb766`  |
| 3072   | Layout 1             | `205187fdb766`  |
| 3062   | Layout 1             | `205187fdb766`  |
| 3052   | Layout 1             | `205187fdb766`  |
| 3045   | Layout 1             | `205187fdb766`  |
| 3037   | Layout 1             | `205187fdb766`  |
| 3030   | Layout 1             | `205187fdb766`  |
| 3021   | Layout 1             | `205187fdb766`  |
| 3012   | Layout 1             | `205187fdb766`  |
| 3002   | Layout 1             | `205187fdb766`  |
| 2995   | Layout 1             | `205187fdb766`  |
| 2987   | Layout 1             | `205187fdb766`  |
| 2978   | Layout 1             | `205187fdb766`  |
| 2970   | Layout 1             | `205187fdb766`  |
| 2959   | Layout 1             | `205187fdb766`  |
| 2951   | Layout 1             | `205187fdb766`  |
| 2942   | Layout 1             | `205187fdb766`  |
| 2935   | Layout 1             | `205187fdb766`  |
| 2932   | Layout 1             | `205187fdb766`  |
| 2923   | Layout 1             | `205187fdb766`  |
| 2919   | Layout 1             | `205187fdb766`  |
| 2907   | Layout 1             | `205187fdb766`  |
| 2900   | Layout 1             | `205187fdb766`  |
| 2891   | Layout 1             | `205187fdb766`  |
| 2882   | Layout 1             | `205187fdb766`  |
| 2872   | Layout 1             | `205187fdb766`  |
| 2863   | Layout 1             | `205187fdb766`  |
| 2855   | Layout 1             | `205187fdb766`  |
| 2849   | Layout 1             | `205187fdb766`  |
| 2844   | Layout 1             | `205187fdb766`  |
| 2834   | Layout 1             | `205187fdb766`  |
| 2825   | Layout 1             | `205187fdb766`  |
| 2819   | Layout 1             | `205187fdb766`  |
| 2811   | Layout 1             | `205187fdb766`  |
| 2803   | Layout 1             | `205187fdb766`  |
| 2794   | Layout 1             | `205187fdb766`  |
| 2783   | Layout 1             | `205187fdb766`  |
| 2774   | Layout 1             | `205187fdb766`  |
| 2765   | Layout 1             | `205187fdb766`  |
| 2756   | Layout 1             | `205187fdb766`  |
| 2750   | Layout 1             | `205187fdb766`  |
| 2743   | Layout 1             | `205187fdb766`  |
| 2736   | Layout 1             | `205187fdb766`  |
| 2726   | Layout 1             | `205187fdb766`  |
| 2717   | Layout 1             | `205187fdb766`  |
| 2709   | Layout 1             | `205187fdb766`  |
| 2703   | Layout 1             | `205187fdb766`  |
| 2695   | Layout 1             | `205187fdb766`  |
| 2684   | Layout 1             | `205187fdb766`  |
| 2672   | Layout 1             | `205187fdb766`  |
| 2665   | Layout 1             | `205187fdb766`  |
| 2657   | Layout 1             | `205187fdb766`  |
| 2649   | Layout 1             | `205187fdb766`  |
| 2644   | Layout 1             | `205187fdb766`  |
| 2637   | Layout 1             | `205187fdb766`  |
| 2629   | Layout 1             | `205187fdb766`  |
| 2619   | Layout 1             | `205187fdb766`  |
| 2612   | Layout 1             | `205187fdb766`  |
| 2606   | Layout 1             | `205187fdb766`  |
| 2602   | Layout 1             | `205187fdb766`  |
| 2601   | Layout 1             | `205187fdb766`  |
| 2592   | Layout 1             | `205187fdb766`  |
| 2583   | Layout 1             | `205187fdb766`  |
| 2575   | Layout 1             | `205187fdb766`  |
| 2567   | Layout 1             | `205187fdb766`  |
| 2560   | Layout 1             | `205187fdb766`  |
| 2553   | Layout 1             | `205187fdb766`  |
| 2545   | Layout 1             | `205187fdb766`  |
| 2538   | Layout 1             | `205187fdb766`  |
| 2529   | Layout 1             | `205187fdb766`  |
| 2519   | Layout 1             | `205187fdb766`  |
| 2513   | Layout 1             | `205187fdb766`  |
| 2510   | Layout 1             | `205187fdb766`  |
| 2507   | Layout 1             | `205187fdb766`  |
| 2503   | Layout 1             | `205187fdb766`  |
| 2498   | Layout 1             | `205187fdb766`  |
| 2492   | Layout 1             | `205187fdb766`  |
| 2487   | Layout 1             | `205187fdb766`  |
| 2480   | Layout 1             | `205187fdb766`  |
| 2474   | Layout 1             | `205187fdb766`  |
| 2468   | Layout 1             | `205187fdb766`  |
| 2460   | Layout 1             | `205187fdb766`  |
| 2453   | Layout 1             | `205187fdb766`  |
| 2444   | Layout 1             | `205187fdb766`  |
| 2438   | Layout 1             | `205187fdb766`  |
| 2434   | Layout 1             | `205187fdb766`  |
| 2429   | Layout 1             | `205187fdb766`  |
| 2421   | Layout 1             | `205187fdb766`  |
| 2414   | Layout 1             | `205187fdb766`  |
| 2407   | Layout 1             | `205187fdb766`  |
| 2401   | Layout 1             | `205187fdb766`  |
| 2397   | Layout 1             | `205187fdb766`  |
| 2393   | Layout 1             | `205187fdb766`  |
| 2384   | Layout 1             | `205187fdb766`  |
| 2378   | Layout 1             | `205187fdb766`  |
| 2372   | Layout 1             | `205187fdb766`  |
| 2358   | Layout 1             | `205187fdb766`  |
| 2352   | Layout 1             | `205187fdb766`  |
| 2347   | Layout 1             | `205187fdb766`  |
| 2343   | Layout 1             | `205187fdb766`  |
| 2335   | Layout 1             | `205187fdb766`  |
| 2327   | Layout 1             | `205187fdb766`  |
| 2324   | Layout 1             | `205187fdb766`  |
| 2319   | Layout 1             | `205187fdb766`  |
| 2313   | Layout 1             | `205187fdb766`  |
| 2308   | Layout 1             | `205187fdb766`  |
| 2302   | Layout 1             | `205187fdb766`  |
| 2295   | Layout 1             | `205187fdb766`  |
| 2290   | Layout 1             | `205187fdb766`  |
| 2284   | Layout 1             | `205187fdb766`  |
| 2276   | Layout 1             | `205187fdb766`  |
| 2269   | Layout 1             | `205187fdb766`  |
| 2259   | Layout 1             | `205187fdb766`  |
| 2250   | Layout 1             | `205187fdb766`  |
| 2243   | Layout 1             | `205187fdb766`  |
| 2235   | Layout 1             | `205187fdb766`  |
| 2229   | Layout 1             | `205187fdb766`  |
| 2224   | Layout 1             | `205187fdb766`  |
| 2218   | Layout 1             | `205187fdb766`  |
| 2215   | Layout 1             | `205187fdb766`  |
| 2207   | Layout 1             | `205187fdb766`  |
| 2203   | Layout 1             | `205187fdb766`  |
| 2196   | Layout 1             | `205187fdb766`  |
| 2192   | Layout 1             | `205187fdb766`  |
| 2189   | Layout 1             | `205187fdb766`  |
| 2183   | Layout 1             | `205187fdb766`  |
| 2179   | Layout 1             | `205187fdb766`  |
| 2171   | Layout 1             | `205187fdb766`  |
| 2163   | Layout 1             | `205187fdb766`  |
| 2156   | Layout 1             | `205187fdb766`  |
| 2151   | Layout 1             | `205187fdb766`  |
| 2147   | Layout 1             | `205187fdb766`  |
| 2142   | Layout 1             | `205187fdb766`  |
| 2138   | Layout 1             | `205187fdb766`  |
| 2134   | Layout 1             | `205187fdb766`  |
| 2130   | Layout 1             | `205187fdb766`  |
| 2122   | Layout 1             | `205187fdb766`  |
| 2107   | Layout 1             | `205187fdb766`  |
| 2098   | Layout 1             | `205187fdb766`  |
| 2089   | Layout 1             | `205187fdb766`  |
| 2081   | Layout 1             | `205187fdb766`  |
| 2073   | Layout 1             | `205187fdb766`  |
| 2067   | Layout 1             | `205187fdb766`  |
| 2063   | Layout 1             | `205187fdb766`  |
| 2059   | Layout 1             | `205187fdb766`  |
| 2052   | Layout 1             | `205187fdb766`  |
| 2044   | Layout 1             | `205187fdb766`  |
| 2039   | Layout 1             | `205187fdb766`  |
| 2032   | Layout 1             | `205187fdb766`  |
| 2025   | Layout 1             | `205187fdb766`  |
| 2011   | Layout 1             | `205187fdb766`  |
| 2005   | Layout 1             | `205187fdb766`  |
| 2000   | Layout 1             | `205187fdb766`  |
| 1996   | Layout 1             | `205187fdb766`  |
| 1991   | Layout 1             | `205187fdb766`  |
| 1985   | Layout 1             | `205187fdb766`  |
| 1980   | Layout 1             | `205187fdb766`  |
| 1969   | Layout 1             | `205187fdb766`  |
| 1964   | Layout 1             | `205187fdb766`  |
| 1958   | Layout 1             | `205187fdb766`  |
| 1950   | Layout 1             | `205187fdb766`  |
| 1945   | Layout 1             | `205187fdb766`  |
| 1937   | Layout 1             | `205187fdb766`  |
| 1933   | Layout 1             | `205187fdb766`  |
| 1927   | Layout 1             | `205187fdb766`  |
| 1921   | Layout 1             | `205187fdb766`  |
| 1914   | Layout 1             | `205187fdb766`  |
| 1908   | Layout 1             | `205187fdb766`  |
| 1897   | Layout 1             | `205187fdb766`  |
| 1892   | Layout 1             | `205187fdb766`  |
| 1886   | Layout 1             | `205187fdb766`  |
| 1881   | Layout 1             | `205187fdb766`  |
| 1871   | Layout 1             | `205187fdb766`  |
| 1866   | Layout 1             | `205187fdb766`  |
| 1862   | Layout 1             | `205187fdb766`  |
| 1854   | Layout 1             | `205187fdb766`  |
| 1846   | Layout 1             | `205187fdb766`  |
| 1838   | Layout 1             | `205187fdb766`  |
| 1832   | Layout 1             | `205187fdb766`  |
| 1826   | Layout 1             | `205187fdb766`  |
| 1822   | Layout 1             | `205187fdb766`  |
| 1818   | Layout 1             | `205187fdb766`  |
| 1804   | Layout 1             | `205187fdb766`  |
| 1794   | Layout 1             | `205187fdb766`  |
| 1790   | Layout 1             | `205187fdb766`  |
| 1784   | Layout 1             | `205187fdb766`  |
| 1774   | Layout 1             | `205187fdb766`  |
| 1771   | No documented layout | `205187fdb766`  |
| 1762   | No documented layout | `205187fdb766`  |
| 1759   | No documented layout | `205187fdb766`  |
| 1754   | No documented layout | `205187fdb766`  |
| 1749   | No documented layout | `205187fdb766`  |
| 1743   | No documented layout | `205187fdb766`  |
| 1737   | No documented layout | `205187fdb766`  |
| 1731   | No documented layout | `205187fdb766`  |
| 1725   | No documented layout | `205187fdb766`  |
| 1717   | No documented layout | `205187fdb766`  |
| 1710   | No documented layout | `205187fdb766`  |
| 1704   | No documented layout | `205187fdb766`  |
| 1698   | No documented layout | `205187fdb766`  |
| 1690   | No documented layout | `205187fdb766`  |
| 1685   | No documented layout | `205187fdb766`  |
| 1680   | No documented layout | `205187fdb766`  |
| 1674   | No documented layout | `205187fdb766`  |
| 1668   | No documented layout | `205187fdb766`  |
| 1659   | No documented layout | `205187fdb766`  |
| 1649   | No documented layout | `205187fdb766`  |
| 1642   | No documented layout | `205187fdb766`  |
| 1636   | No documented layout | `205187fdb766`  |
| 1628   | No documented layout | `205187fdb766`  |
| 1622   | No documented layout | `205187fdb766`  |
| 1614   | No documented layout | `205187fdb766`  |
| 1608   | No documented layout | `205187fdb766`  |
| 1602   | No documented layout | `205187fdb766`  |
| 1598   | No documented layout | `205187fdb766`  |
| 1594   | No documented layout | `205187fdb766`  |
| 1590   | No documented layout | `205187fdb766`  |
| 1587   | No documented layout | `205187fdb766`  |
| 1584   | No documented layout | `205187fdb766`  |
| 1579   | No documented layout | `205187fdb766`  |
| 1572   | No documented layout | `205187fdb766`  |
| 1565   | No documented layout | `205187fdb766`  |
| 1559   | No documented layout | `205187fdb766`  |
| 1554   | No documented layout | `205187fdb766`  |
| 1547   | No documented layout | `205187fdb766`  |
| 1537   | No documented layout | `205187fdb766`  |
| 1529   | No documented layout | `205187fdb766`  |
| 1524   | No documented layout | `205187fdb766`  |
| 1519   | No documented layout | `205187fdb766`  |
| 1509   | No documented layout | `205187fdb766`  |
| 1506   | No documented layout | `205187fdb766`  |
| 1504   | No documented layout | `205187fdb766`  |
| 1500   | No documented layout | `205187fdb766`  |
| 1493   | No documented layout | `205187fdb766`  |
| 1489   | No documented layout | `205187fdb766`  |
| 1485   | No documented layout | `205187fdb766`  |
| 1481   | No documented layout | `205187fdb766`  |
| 1474   | No documented layout | `205187fdb766`  |
| 1466   | No documented layout | `205187fdb766`  |
| 1462   | No documented layout | `205187fdb766`  |
| 1459   | No documented layout | `205187fdb766`  |
| 1453   | No documented layout | `205187fdb766`  |
| 1450   | No documented layout | `205187fdb766`  |
| 1445   | No documented layout | `205187fdb766`  |
| 1439   | No documented layout | `205187fdb766`  |
| 1433   | No documented layout | `205187fdb766`  |
| 1430   | No documented layout | `205187fdb766`  |
| 1426   | No documented layout | `205187fdb766`  |
| 1421   | No documented layout | `205187fdb766`  |
| 1417   | No documented layout | `205187fdb766`  |
| 1416   | No documented layout | `205187fdb766`  |
| 1409   | No documented layout | `205187fdb766`  |
| 1405   | No documented layout | `205187fdb766`  |
| 1401   | No documented layout | `205187fdb766`  |
| 1396   | No documented layout | `205187fdb766`  |
| 1391   | No documented layout | `205187fdb766`  |
| 1390   | No documented layout | `205187fdb766`  |
| 1386   | No documented layout | `205187fdb766`  |
| 1381   | No documented layout | `205187fdb766`  |
| 1379   | No documented layout | `205187fdb766`  |
| 1372   | No documented layout | `205187fdb766`  |
| 1366   | No documented layout | `205187fdb766`  |
| 1364   | No documented layout | `205187fdb766`  |
| 1363   | No documented layout | `205187fdb766`  |
| 1360   | No documented layout | `205187fdb766`  |
| 1358   | No documented layout | `205187fdb766`  |
| 1355   | No documented layout | `205187fdb766`  |
| 1351   | No documented layout | `205187fdb766`  |
| 1348   | Layout 1             | `205187fdb766`  |
| 1346   | Layout 1             | `205187fdb766`  |
| 1341   | Layout 1             | `205187fdb766`  |
| 1340   | Layout 1             | `205187fdb766`  |
| 1338   | Layout 1             | `205187fdb766`  |
| 1335   | Layout 1             | `205187fdb766`  |
| 1333   | Layout 1             | `205187fdb766`  |
| 1329   | Layout 1             | `205187fdb766`  |
| 1327   | Layout 1             | `205187fdb766`  |
| 1324   | Layout 1             | `205187fdb766`  |
| 1321   | Layout 1             | `205187fdb766`  |
| 1319   | Layout 1             | `205187fdb766`  |
| 1318   | Layout 1             | `205187fdb766`  |
| 1316   | Layout 1             | `205187fdb766`  |
| 1313   | Layout 1             | `205187fdb766`  |
| 1311   | Layout 1             | `205187fdb766`  |
| 1309   | Layout 1             | `205187fdb766`  |
| 1304   | Layout 1             | `205187fdb766`  |
| 1292   | Layout 1             | `205187fdb766`  |
| 1286   | Layout 1             | `205187fdb766`  |
| 1280   | Layout 1             | `205187fdb766`  |
| 1276   | Layout 1             | `205187fdb766`  |
| 1267   | Layout 1             | `205187fdb766`  |
| 1261   | Layout 1             | `205187fdb766`  |
| 1256   | Layout 1             | `205187fdb766`  |
| 1250   | Layout 1             | `205187fdb766`  |
| 1246   | Layout 1             | `205187fdb766`  |
| 1239   | Layout 1             | `205187fdb766`  |
| 1230   | No file              | `205187fdb766`  |
| 1226   | No file              | `205187fdb766`  |
| 1220   | No file              | `205187fdb766`  |
| 1217   | No file              | `205187fdb766`  |
| 1211   | No file              | `205187fdb766`  |
| 1210   | No file              | `205187fdb766`  |
| 1208   | No file              | `205187fdb766`  |
| 1203   | No file              | `205187fdb766`  |
| 1197   | No file              | `205187fdb766`  |
| 1194   | No file              | `205187fdb766`  |
| 1192   | No file              | `205187fdb766`  |
| 1187   | No file              | `205187fdb766`  |
| 1183   | No file              | `205187fdb766`  |
| 1177   | No file              | `205187fdb766`  |
| 1173   | No file              | `205187fdb766`  |
| 1167   | No file              | `205187fdb766`  |
| 1164   | No file              | `205187fdb766`  |
| 1156   | No file              | `205187fdb766`  |
| 1149   | No file              | `205187fdb766`  |
| 1144   | No file              | `205187fdb766`  |
| 1137   | No file              | `205187fdb766`  |
| 1132   | No file              | `205187fdb766`  |
| 1127   | No file              | `205187fdb766`  |
| 1122   | No file              | `205187fdb766`  |
| 1118   | No file              | `205187fdb766`  |
| 1114   | No file              | `205187fdb766`  |
| 1109   | No file              | `205187fdb766`  |
| 1102   | No file              | `205187fdb766`  |
| 1096   | No file              | `205187fdb766`  |
| 1088   | No file              | `205187fdb766`  |
| 1081   | No file              | `205187fdb766`  |
| 1076   | No file              | `205187fdb766`  |
| 1069   | No file              | `205187fdb766`  |
| 1064   | No file              | `205187fdb766`  |
| 1058   | No file              | `205187fdb766`  |
| 1051   | No file              | `205187fdb766`  |
| 1044   | No file              | `205187fdb766`  |
| 1036   | No file              | `205187fdb766`  |
| 1026   | No file              | `205187fdb766`  |
| 1016   | No file              | `205187fdb766`  |
| 1009   | No file              | `205187fdb766`  |
| 1005   | No file              | `205187fdb766`  |
| 1000   | No file              | `205187fdb766`  |
| 998    | No file              | `205187fdb766`  |
| 990    | No file              | `205187fdb766`  |
| 979    | No file              | `205187fdb766`  |
| 972    | No file              | `205187fdb766`  |
| 963    | No file              | `205187fdb766`  |
| 955    | No file              | `205187fdb766`  |
| 946    | No file              | `205187fdb766`  |
| 938    | No file              | `205187fdb766`  |
| 927    | No file              | `205187fdb766`  |
| 911    | No file              | `205187fdb766`  |
| 904    | No file              | `205187fdb766`  |
| 899    | No file              | `205187fdb766`  |
| 894    | No file              | `205187fdb766`  |
| 885    | No file              | `205187fdb766`  |
| 879    | No file              | `205187fdb766`  |
| 872    | No file              | `205187fdb766`  |
| 864    | No file              | `205187fdb766`  |
| 855    | No file              | `205187fdb766`  |
| 853    | No file              | `205187fdb766`  |
| 845    | No file              | `205187fdb766`  |
| 837    | No file              | `205187fdb766`  |
| 829    | No file              | `205187fdb766`  |
| 822    | No file              | `205187fdb766`  |
| 814    | No file              | `205187fdb766`  |
| 805    | No file              | `205187fdb766`  |
| 794    | No file              | `205187fdb766`  |
| 787    | No file              | `205187fdb766`  |
| 780    | No file              | `205187fdb766`  |
| 771    | No file              | `205187fdb766`  |
| 760    | No file              | `205187fdb766`  |
| 748    | No file              | `205187fdb766`  |
| 741    | No file              | `205187fdb766`  |
| 736    | No file              | `205187fdb766`  |
| 731    | No file              | `205187fdb766`  |
| 723    | No file              | `205187fdb766`  |
| 711    | No file              | `205187fdb766`  |
| 707    | No file              | `205187fdb766`  |
| 697    | No file              | `205187fdb766`  |
| 689    | No file              | `205187fdb766`  |
| 683    | No file              | `205187fdb766`  |
| 678    | No file              | `205187fdb766`  |
| 670    | No file              | `205187fdb766`  |
| 661    | No file              | `205187fdb766`  |
| 656    | No file              | `205187fdb766`  |
| 652    | No file              | `205187fdb766`  |
| 643    | No file              | `205187fdb766`  |
| 637    | No file              | `205187fdb766`  |
| 630    | No file              | `205187fdb766`  |
| 627    | No file              | `205187fdb766`  |
| 621    | No file              | `205187fdb766`  |
| 617    | No file              | `205187fdb766`  |
| 615    | No file              | `205187fdb766`  |
| 606    | No file              | `205187fdb766`  |
| 599    | No file              | `205187fdb766`  |
| 592    | No file              | `205187fdb766`  |
| 586    | No file              | `205187fdb766`  |
| 577    | No file              | `205187fdb766`  |
| 569    | No file              | `205187fdb766`  |
| 561    | No file              | `205187fdb766`  |
| 554    | No file              | `205187fdb766`  |
| 542    | No file              | `205187fdb766`  |
| 532    | No file              | `205187fdb766`  |
| 531    | No file              | `205187fdb766`  |
| 526    | No file              | `205187fdb766`  |
| 521    | No file              | `205187fdb766`  |
| 517    | No file              | `205187fdb766`  |
| 510    | No file              | `205187fdb766`  |
| 508    | No file              | `205187fdb766`  |
| 504    | No file              | `205187fdb766`  |
| 497    | No file              | `205187fdb766`  |
| 491    | No file              | `205187fdb766`  |
| 485    | No file              | `205187fdb766`  |
| 478    | No file              | `205187fdb766`  |
| 472    | No file              | `205187fdb766`  |
| 466    | No file              | `205187fdb766`  |
| 457    | No file              | `205187fdb766`  |
| 452    | No file              | `205187fdb766`  |
| 449    | No file              | `205187fdb766`  |
| 435    | No file              | `205187fdb766`  |

<!-- versions:end -->

## Companion Files

None. Each offset companion in the table above is a file of its own with
the same layout as its main file.

All multi-byte values are little-endian.

## Layout 1

### File Layout

Main files and offset companions share one layout. No record structure can
be inferred because the files hold no records.

| Offset  | Type | Field | Notes                                  |
| ------- | ---- | ----- | -------------------------------------- |
| `+0x00` | u32  | count | Number of records; `0` in every file   |

## Notes

- Raw bytes of every file: `00 00 00 00`.
- The list comes from a scan of every file under `gamecommondata/binary/` for
  files of at most 8 bytes that are all zero.
- One handler class (`EmptyTableHandler`, `_common/empty_table.py`) previews
  every file in `_dbss/empty_tables/tables.py`. A file whose count is not `0`
  raises an error, so a client that fills one of these tables shows up as a
  parse error and in the tests.
- `worldquest.dbss` had the same 4 bytes before the 2026-09-27 client update.
- `growthpasspointshop.dbss`, `instancedungeonskillstatic.dbss` and
  `itemtradegroupfromnpc.dbss` are a count of `0` on client 3473 but hold
  records on client 1784, so each has a doc and a handler of its own:
  [growthpasspointshop](growthpasspointshop_dbss.md),
  [instancedungeonskillstatic](instancedungeonskillstatic_dbss.md) and
  [itemtradegroupfromnpc](itemtradegroupfromnpc_dbss.md).

## Open Questions

### worldquest.dbss Record

No client from 1598 on has a record, so this reading comes from the game code
of client 1784 alone. After the count, a record is a u32 quest number, a u32,
an i64, a u64 count and that many 16-byte entries. `worldquestoffset.dbss`
holds (u32 quest number, u32 offset, u32 size) rows whose offset points past
the quest number. The names of the other fields are open, and so is
whether a filled file looks like this.

### Non-Empty Layout

No file has a record on client 1784 or client 3473, so every record layout
is unknown. When a client ships `count > 0` for one of these tables, it
moves to its own doc and handler, with records starting at `+0x04`.
