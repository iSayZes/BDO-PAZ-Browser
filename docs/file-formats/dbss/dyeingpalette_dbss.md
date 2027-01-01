# `dyeingpalette.dbss` Format

## Purpose

The colours of every dye palette: one row per palette type, each a list of
colours with an environment and a specular value. A dye item in
[`itempalette.dbss`](itempalette_dbss.md) points at one colour by palette
type and index. Types `1` to `8` are the eight tabs of the dye window
(Basic Dye, then the seven town dyes from Olvian to Valencian Dye); type
`100` holds six lantern colours. Companion `dyeingpaletteoffset.dbss`
lists where every row sits.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                       | Bytes  | Records            | Row bytes |
| ------ | -------------- | -------------------------- | ------ | ------------------ | --------- |
| 2      | 1346 and later | `dyeingpalette.dbss`       | 14,026 | 9 Row, 1,161 Color | 12        |
| 2      | 1346 and later | `dyeingpaletteoffset.dbss` | 85     | 9 Offset Row       | 9         |
| 1      | 1276 to 1341   | `dyeingpalette.dbss`       | 13,009 | 1,077 Color, 9 Row | 12        |
| 1      | 1276 to 1341   | `dyeingpaletteoffset.dbss` | 85     | 9 Offset Row       | 9         |

| Layout | File                       | Known             | Unknown    |
| ------ | -------------------------- | ----------------- | ---------- |
| 2      | `dyeingpalette.dbss`       | 14,026 B (100.0%) | 0 B (0.0%) |
| 2      | `dyeingpaletteoffset.dbss` | 85 B (100.0%)     | 0 B (0.0%) |
| 1      | `dyeingpalette.dbss`       | 13,009 B (100.0%) | 0 B (0.0%) |
| 1      | `dyeingpaletteoffset.dbss` | 85 B (100.0%)     | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `213b72a8518a`  |
| 3561   | Layout 2 | `213b72a8518a`  |
| 3537   | Layout 2 | `213b72a8518a`  |
| 3483   | Layout 2 | `213b72a8518a`  |
| 3482   | Layout 2 | `213b72a8518a`  |
| 3474   | Layout 2 | `213b72a8518a`  |
| 3473   | Layout 2 | `213b72a8518a`  |
| 3464   | Layout 2 | `213b72a8518a`  |
| 3458   | Layout 2 | `213b72a8518a`  |
| 3454   | Layout 2 | `213b72a8518a`  |
| 3444   | Layout 2 | `213b72a8518a`  |
| 3435   | Layout 2 | `213b72a8518a`  |
| 3426   | Layout 2 | `213b72a8518a`  |
| 3418   | Layout 2 | `213b72a8518a`  |
| 3412   | Layout 2 | `213b72a8518a`  |
| 3402   | Layout 2 | `213b72a8518a`  |
| 3396   | Layout 2 | `213b72a8518a`  |
| 3387   | Layout 2 | `213b72a8518a`  |
| 3381   | Layout 2 | `213b72a8518a`  |
| 3373   | Layout 2 | `213b72a8518a`  |
| 3364   | Layout 2 | `213b72a8518a`  |
| 3356   | Layout 2 | `213b72a8518a`  |
| 3349   | Layout 2 | `213b72a8518a`  |
| 3342   | Layout 2 | `213b72a8518a`  |
| 3335   | Layout 2 | `213b72a8518a`  |
| 3326   | Layout 2 | `213b72a8518a`  |
| 3321   | Layout 2 | `213b72a8518a`  |
| 3314   | Layout 2 | `213b72a8518a`  |
| 3303   | Layout 2 | `213b72a8518a`  |
| 3302   | Layout 2 | `213b72a8518a`  |
| 3293   | Layout 2 | `213b72a8518a`  |
| 3283   | Layout 2 | `213b72a8518a`  |
| 3275   | Layout 2 | `213b72a8518a`  |
| 3267   | Layout 2 | `213b72a8518a`  |
| 3258   | Layout 2 | `213b72a8518a`  |
| 3251   | Layout 2 | `213b72a8518a`  |
| 3242   | Layout 2 | `213b72a8518a`  |
| 3235   | Layout 2 | `213b72a8518a`  |
| 3229   | Layout 2 | `213b72a8518a`  |
| 3212   | Layout 2 | `213b72a8518a`  |
| 3203   | Layout 2 | `213b72a8518a`  |
| 3193   | Layout 2 | `213b72a8518a`  |
| 3186   | Layout 2 | `213b72a8518a`  |
| 3177   | Layout 2 | `213b72a8518a`  |
| 3169   | Layout 2 | `213b72a8518a`  |
| 3158   | Layout 2 | `213b72a8518a`  |
| 3151   | Layout 2 | `213b72a8518a`  |
| 3144   | Layout 2 | `213b72a8518a`  |
| 3133   | Layout 2 | `213b72a8518a`  |
| 3125   | Layout 2 | `213b72a8518a`  |
| 3118   | Layout 2 | `213b72a8518a`  |
| 3111   | Layout 2 | `213b72a8518a`  |
| 3103   | Layout 2 | `213b72a8518a`  |
| 3095   | Layout 2 | `213b72a8518a`  |
| 3086   | Layout 2 | `213b72a8518a`  |
| 3072   | Layout 2 | `213b72a8518a`  |
| 3062   | Layout 2 | `213b72a8518a`  |
| 3052   | Layout 2 | `213b72a8518a`  |
| 3045   | Layout 2 | `213b72a8518a`  |
| 3037   | Layout 2 | `213b72a8518a`  |
| 3030   | Layout 2 | `213b72a8518a`  |
| 3021   | Layout 2 | `213b72a8518a`  |
| 3012   | Layout 2 | `213b72a8518a`  |
| 3002   | Layout 2 | `213b72a8518a`  |
| 2995   | Layout 2 | `213b72a8518a`  |
| 2987   | Layout 2 | `213b72a8518a`  |
| 2978   | Layout 2 | `213b72a8518a`  |
| 2970   | Layout 2 | `213b72a8518a`  |
| 2959   | Layout 2 | `213b72a8518a`  |
| 2951   | Layout 2 | `213b72a8518a`  |
| 2942   | Layout 2 | `213b72a8518a`  |
| 2935   | Layout 2 | `213b72a8518a`  |
| 2932   | Layout 2 | `213b72a8518a`  |
| 2923   | Layout 2 | `213b72a8518a`  |
| 2919   | Layout 2 | `213b72a8518a`  |
| 2907   | Layout 2 | `213b72a8518a`  |
| 2900   | Layout 2 | `213b72a8518a`  |
| 2891   | Layout 2 | `213b72a8518a`  |
| 2882   | Layout 2 | `213b72a8518a`  |
| 2872   | Layout 2 | `213b72a8518a`  |
| 2863   | Layout 2 | `213b72a8518a`  |
| 2855   | Layout 2 | `213b72a8518a`  |
| 2849   | Layout 2 | `213b72a8518a`  |
| 2844   | Layout 2 | `213b72a8518a`  |
| 2834   | Layout 2 | `213b72a8518a`  |
| 2825   | Layout 2 | `213b72a8518a`  |
| 2819   | Layout 2 | `213b72a8518a`  |
| 2811   | Layout 2 | `213b72a8518a`  |
| 2803   | Layout 2 | `213b72a8518a`  |
| 2794   | Layout 2 | `213b72a8518a`  |
| 2783   | Layout 2 | `213b72a8518a`  |
| 2774   | Layout 2 | `213b72a8518a`  |
| 2765   | Layout 2 | `213b72a8518a`  |
| 2756   | Layout 2 | `213b72a8518a`  |
| 2750   | Layout 2 | `213b72a8518a`  |
| 2743   | Layout 2 | `213b72a8518a`  |
| 2736   | Layout 2 | `213b72a8518a`  |
| 2726   | Layout 2 | `213b72a8518a`  |
| 2717   | Layout 2 | `213b72a8518a`  |
| 2709   | Layout 2 | `213b72a8518a`  |
| 2703   | Layout 2 | `213b72a8518a`  |
| 2695   | Layout 2 | `213b72a8518a`  |
| 2684   | Layout 2 | `213b72a8518a`  |
| 2672   | Layout 2 | `213b72a8518a`  |
| 2665   | Layout 2 | `213b72a8518a`  |
| 2657   | Layout 2 | `213b72a8518a`  |
| 2649   | Layout 2 | `213b72a8518a`  |
| 2644   | Layout 2 | `213b72a8518a`  |
| 2637   | Layout 2 | `213b72a8518a`  |
| 2629   | Layout 2 | `213b72a8518a`  |
| 2619   | Layout 2 | `213b72a8518a`  |
| 2612   | Layout 2 | `213b72a8518a`  |
| 2606   | Layout 2 | `213b72a8518a`  |
| 2602   | Layout 2 | `213b72a8518a`  |
| 2601   | Layout 2 | `213b72a8518a`  |
| 2592   | Layout 2 | `213b72a8518a`  |
| 2583   | Layout 2 | `213b72a8518a`  |
| 2575   | Layout 2 | `213b72a8518a`  |
| 2567   | Layout 2 | `213b72a8518a`  |
| 2560   | Layout 2 | `213b72a8518a`  |
| 2553   | Layout 2 | `213b72a8518a`  |
| 2545   | Layout 2 | `213b72a8518a`  |
| 2538   | Layout 2 | `213b72a8518a`  |
| 2529   | Layout 2 | `213b72a8518a`  |
| 2519   | Layout 2 | `213b72a8518a`  |
| 2513   | Layout 2 | `213b72a8518a`  |
| 2510   | Layout 2 | `213b72a8518a`  |
| 2507   | Layout 2 | `213b72a8518a`  |
| 2503   | Layout 2 | `213b72a8518a`  |
| 2498   | Layout 2 | `213b72a8518a`  |
| 2492   | Layout 2 | `213b72a8518a`  |
| 2487   | Layout 2 | `213b72a8518a`  |
| 2480   | Layout 2 | `213b72a8518a`  |
| 2474   | Layout 2 | `213b72a8518a`  |
| 2468   | Layout 2 | `213b72a8518a`  |
| 2460   | Layout 2 | `213b72a8518a`  |
| 2453   | Layout 2 | `213b72a8518a`  |
| 2444   | Layout 2 | `213b72a8518a`  |
| 2438   | Layout 2 | `213b72a8518a`  |
| 2434   | Layout 2 | `213b72a8518a`  |
| 2429   | Layout 2 | `213b72a8518a`  |
| 2421   | Layout 2 | `213b72a8518a`  |
| 2414   | Layout 2 | `213b72a8518a`  |
| 2407   | Layout 2 | `213b72a8518a`  |
| 2401   | Layout 2 | `213b72a8518a`  |
| 2397   | Layout 2 | `213b72a8518a`  |
| 2393   | Layout 2 | `213b72a8518a`  |
| 2384   | Layout 2 | `213b72a8518a`  |
| 2378   | Layout 2 | `213b72a8518a`  |
| 2372   | Layout 2 | `213b72a8518a`  |
| 2358   | Layout 2 | `213b72a8518a`  |
| 2352   | Layout 2 | `213b72a8518a`  |
| 2347   | Layout 2 | `213b72a8518a`  |
| 2343   | Layout 2 | `213b72a8518a`  |
| 2335   | Layout 2 | `213b72a8518a`  |
| 2327   | Layout 2 | `213b72a8518a`  |
| 2324   | Layout 2 | `213b72a8518a`  |
| 2319   | Layout 2 | `213b72a8518a`  |
| 2313   | Layout 2 | `213b72a8518a`  |
| 2308   | Layout 2 | `213b72a8518a`  |
| 2302   | Layout 2 | `213b72a8518a`  |
| 2295   | Layout 2 | `213b72a8518a`  |
| 2290   | Layout 2 | `213b72a8518a`  |
| 2284   | Layout 2 | `213b72a8518a`  |
| 2276   | Layout 2 | `213b72a8518a`  |
| 2269   | Layout 2 | `213b72a8518a`  |
| 2259   | Layout 2 | `213b72a8518a`  |
| 2250   | Layout 2 | `213b72a8518a`  |
| 2243   | Layout 2 | `213b72a8518a`  |
| 2235   | Layout 2 | `213b72a8518a`  |
| 2229   | Layout 2 | `213b72a8518a`  |
| 2224   | Layout 2 | `213b72a8518a`  |
| 2218   | Layout 2 | `213b72a8518a`  |
| 2215   | Layout 2 | `213b72a8518a`  |
| 2207   | Layout 2 | `213b72a8518a`  |
| 2203   | Layout 2 | `213b72a8518a`  |
| 2196   | Layout 2 | `213b72a8518a`  |
| 2192   | Layout 2 | `213b72a8518a`  |
| 2189   | Layout 2 | `213b72a8518a`  |
| 2183   | Layout 2 | `213b72a8518a`  |
| 2179   | Layout 2 | `213b72a8518a`  |
| 2171   | Layout 2 | `213b72a8518a`  |
| 2163   | Layout 2 | `213b72a8518a`  |
| 2156   | Layout 2 | `213b72a8518a`  |
| 2151   | Layout 2 | `213b72a8518a`  |
| 2147   | Layout 2 | `213b72a8518a`  |
| 2142   | Layout 2 | `213b72a8518a`  |
| 2138   | Layout 2 | `213b72a8518a`  |
| 2134   | Layout 2 | `213b72a8518a`  |
| 2130   | Layout 2 | `213b72a8518a`  |
| 2122   | Layout 2 | `213b72a8518a`  |
| 2107   | Layout 2 | `213b72a8518a`  |
| 2098   | Layout 2 | `213b72a8518a`  |
| 2089   | Layout 2 | `213b72a8518a`  |
| 2081   | Layout 2 | `213b72a8518a`  |
| 2073   | Layout 2 | `213b72a8518a`  |
| 2067   | Layout 2 | `213b72a8518a`  |
| 2063   | Layout 2 | `213b72a8518a`  |
| 2059   | Layout 2 | `213b72a8518a`  |
| 2052   | Layout 2 | `213b72a8518a`  |
| 2044   | Layout 2 | `213b72a8518a`  |
| 2039   | Layout 2 | `213b72a8518a`  |
| 2032   | Layout 2 | `213b72a8518a`  |
| 2025   | Layout 2 | `213b72a8518a`  |
| 2011   | Layout 2 | `213b72a8518a`  |
| 2005   | Layout 2 | `213b72a8518a`  |
| 2000   | Layout 2 | `213b72a8518a`  |
| 1996   | Layout 2 | `213b72a8518a`  |
| 1991   | Layout 2 | `213b72a8518a`  |
| 1985   | Layout 2 | `213b72a8518a`  |
| 1980   | Layout 2 | `213b72a8518a`  |
| 1969   | Layout 2 | `213b72a8518a`  |
| 1964   | Layout 2 | `213b72a8518a`  |
| 1958   | Layout 2 | `213b72a8518a`  |
| 1950   | Layout 2 | `213b72a8518a`  |
| 1945   | Layout 2 | `213b72a8518a`  |
| 1937   | Layout 2 | `213b72a8518a`  |
| 1933   | Layout 2 | `213b72a8518a`  |
| 1927   | Layout 2 | `213b72a8518a`  |
| 1921   | Layout 2 | `213b72a8518a`  |
| 1914   | Layout 2 | `213b72a8518a`  |
| 1908   | Layout 2 | `213b72a8518a`  |
| 1897   | Layout 2 | `213b72a8518a`  |
| 1892   | Layout 2 | `213b72a8518a`  |
| 1886   | Layout 2 | `213b72a8518a`  |
| 1881   | Layout 2 | `213b72a8518a`  |
| 1871   | Layout 2 | `213b72a8518a`  |
| 1866   | Layout 2 | `213b72a8518a`  |
| 1862   | Layout 2 | `213b72a8518a`  |
| 1854   | Layout 2 | `213b72a8518a`  |
| 1846   | Layout 2 | `213b72a8518a`  |
| 1838   | Layout 2 | `213b72a8518a`  |
| 1832   | Layout 2 | `213b72a8518a`  |
| 1826   | Layout 2 | `213b72a8518a`  |
| 1822   | Layout 2 | `213b72a8518a`  |
| 1818   | Layout 2 | `213b72a8518a`  |
| 1804   | Layout 2 | `213b72a8518a`  |
| 1794   | Layout 2 | `213b72a8518a`  |
| 1790   | Layout 2 | `213b72a8518a`  |
| 1784   | Layout 2 | `213b72a8518a`  |
| 1774   | Layout 2 | `213b72a8518a`  |
| 1771   | Layout 2 | `213b72a8518a`  |
| 1762   | Layout 2 | `213b72a8518a`  |
| 1759   | Layout 2 | `213b72a8518a`  |
| 1754   | Layout 2 | `213b72a8518a`  |
| 1749   | Layout 2 | `213b72a8518a`  |
| 1743   | Layout 2 | `213b72a8518a`  |
| 1737   | Layout 2 | `213b72a8518a`  |
| 1731   | Layout 2 | `213b72a8518a`  |
| 1725   | Layout 2 | `213b72a8518a`  |
| 1717   | Layout 2 | `213b72a8518a`  |
| 1710   | Layout 2 | `213b72a8518a`  |
| 1704   | Layout 2 | `213b72a8518a`  |
| 1698   | Layout 2 | `213b72a8518a`  |
| 1690   | Layout 2 | `213b72a8518a`  |
| 1685   | Layout 2 | `213b72a8518a`  |
| 1680   | Layout 2 | `213b72a8518a`  |
| 1674   | Layout 2 | `213b72a8518a`  |
| 1668   | Layout 2 | `213b72a8518a`  |
| 1659   | Layout 2 | `213b72a8518a`  |
| 1649   | Layout 2 | `213b72a8518a`  |
| 1642   | Layout 2 | `213b72a8518a`  |
| 1636   | Layout 2 | `213b72a8518a`  |
| 1628   | Layout 2 | `213b72a8518a`  |
| 1622   | Layout 2 | `213b72a8518a`  |
| 1614   | Layout 2 | `213b72a8518a`  |
| 1608   | Layout 2 | `213b72a8518a`  |
| 1602   | Layout 2 | `213b72a8518a`  |
| 1598   | Layout 2 | `213b72a8518a`  |
| 1594   | Layout 2 | `213b72a8518a`  |
| 1590   | Layout 2 | `213b72a8518a`  |
| 1587   | Layout 2 | `213b72a8518a`  |
| 1584   | Layout 2 | `213b72a8518a`  |
| 1579   | Layout 2 | `213b72a8518a`  |
| 1572   | Layout 2 | `213b72a8518a`  |
| 1565   | Layout 2 | `213b72a8518a`  |
| 1559   | Layout 2 | `213b72a8518a`  |
| 1554   | Layout 2 | `213b72a8518a`  |
| 1547   | Layout 2 | `213b72a8518a`  |
| 1537   | Layout 2 | `213b72a8518a`  |
| 1529   | Layout 2 | `213b72a8518a`  |
| 1524   | Layout 2 | `213b72a8518a`  |
| 1519   | Layout 2 | `213b72a8518a`  |
| 1509   | Layout 2 | `213b72a8518a`  |
| 1506   | Layout 2 | `213b72a8518a`  |
| 1504   | Layout 2 | `213b72a8518a`  |
| 1500   | Layout 2 | `213b72a8518a`  |
| 1493   | Layout 2 | `213b72a8518a`  |
| 1489   | Layout 2 | `213b72a8518a`  |
| 1485   | Layout 2 | `213b72a8518a`  |
| 1481   | Layout 2 | `213b72a8518a`  |
| 1474   | Layout 2 | `213b72a8518a`  |
| 1466   | Layout 2 | `213b72a8518a`  |
| 1462   | Layout 2 | `213b72a8518a`  |
| 1459   | Layout 2 | `213b72a8518a`  |
| 1453   | Layout 2 | `213b72a8518a`  |
| 1450   | Layout 2 | `213b72a8518a`  |
| 1445   | Layout 2 | `213b72a8518a`  |
| 1439   | Layout 2 | `213b72a8518a`  |
| 1433   | Layout 2 | `213b72a8518a`  |
| 1430   | Layout 2 | `213b72a8518a`  |
| 1426   | Layout 2 | `213b72a8518a`  |
| 1421   | Layout 2 | `213b72a8518a`  |
| 1417   | Layout 2 | `213b72a8518a`  |
| 1416   | Layout 2 | `213b72a8518a`  |
| 1409   | Layout 2 | `213b72a8518a`  |
| 1405   | Layout 2 | `213b72a8518a`  |
| 1401   | Layout 2 | `213b72a8518a`  |
| 1396   | Layout 2 | `213b72a8518a`  |
| 1391   | Layout 2 | `213b72a8518a`  |
| 1390   | Layout 2 | `213b72a8518a`  |
| 1386   | Layout 2 | `213b72a8518a`  |
| 1381   | Layout 2 | `213b72a8518a`  |
| 1379   | Layout 2 | `213b72a8518a`  |
| 1372   | Layout 2 | `213b72a8518a`  |
| 1366   | Layout 2 | `213b72a8518a`  |
| 1364   | Layout 2 | `213b72a8518a`  |
| 1363   | Layout 2 | `213b72a8518a`  |
| 1360   | Layout 2 | `213b72a8518a`  |
| 1358   | Layout 2 | `213b72a8518a`  |
| 1355   | Layout 2 | `213b72a8518a`  |
| 1351   | Layout 2 | `213b72a8518a`  |
| 1348   | Layout 2 | `213b72a8518a`  |
| 1346   | Layout 2 | `213b72a8518a`  |
| 1341   | Layout 1 | `213b72a8518a`  |
| 1340   | Layout 1 | `213b72a8518a`  |
| 1338   | Layout 1 | `213b72a8518a`  |
| 1335   | Layout 1 | `213b72a8518a`  |
| 1333   | Layout 1 | `213b72a8518a`  |
| 1329   | Layout 1 | `213b72a8518a`  |
| 1327   | Layout 1 | `213b72a8518a`  |
| 1324   | Layout 1 | `213b72a8518a`  |
| 1321   | Layout 1 | `213b72a8518a`  |
| 1319   | Layout 1 | `213b72a8518a`  |
| 1318   | Layout 1 | `213b72a8518a`  |
| 1316   | Layout 1 | `213b72a8518a`  |
| 1313   | Layout 1 | `213b72a8518a`  |
| 1311   | Layout 1 | `213b72a8518a`  |
| 1309   | Layout 1 | `213b72a8518a`  |
| 1304   | Layout 1 | `213b72a8518a`  |
| 1292   | Layout 1 | `213b72a8518a`  |
| 1286   | Layout 1 | `213b72a8518a`  |
| 1280   | Layout 1 | `213b72a8518a`  |
| 1276   | Layout 1 | `213b72a8518a`  |
| 1267   | No file  | `213b72a8518a`  |
| 1261   | No file  | `213b72a8518a`  |
| 1256   | No file  | `213b72a8518a`  |
| 1250   | No file  | `213b72a8518a`  |
| 1246   | No file  | `213b72a8518a`  |
| 1239   | No file  | `213b72a8518a`  |
| 1230   | No file  | `213b72a8518a`  |
| 1226   | No file  | `213b72a8518a`  |
| 1220   | No file  | `213b72a8518a`  |
| 1217   | No file  | `213b72a8518a`  |
| 1211   | No file  | `213b72a8518a`  |
| 1210   | No file  | `213b72a8518a`  |
| 1208   | No file  | `213b72a8518a`  |
| 1203   | No file  | `213b72a8518a`  |
| 1197   | No file  | `213b72a8518a`  |
| 1194   | No file  | `213b72a8518a`  |
| 1192   | No file  | `213b72a8518a`  |
| 1187   | No file  | `213b72a8518a`  |
| 1183   | No file  | `213b72a8518a`  |
| 1177   | No file  | `213b72a8518a`  |
| 1173   | No file  | `213b72a8518a`  |
| 1167   | No file  | `213b72a8518a`  |
| 1164   | No file  | `213b72a8518a`  |
| 1156   | No file  | `213b72a8518a`  |
| 1149   | No file  | `213b72a8518a`  |
| 1144   | No file  | `213b72a8518a`  |
| 1137   | No file  | `213b72a8518a`  |
| 1132   | No file  | `213b72a8518a`  |
| 1127   | No file  | `213b72a8518a`  |
| 1122   | No file  | `213b72a8518a`  |
| 1118   | No file  | `213b72a8518a`  |
| 1114   | No file  | `213b72a8518a`  |
| 1109   | No file  | `213b72a8518a`  |
| 1102   | No file  | `213b72a8518a`  |
| 1096   | No file  | `213b72a8518a`  |
| 1088   | No file  | `213b72a8518a`  |
| 1081   | No file  | `213b72a8518a`  |
| 1076   | No file  | `213b72a8518a`  |
| 1069   | No file  | `213b72a8518a`  |
| 1064   | No file  | `213b72a8518a`  |
| 1058   | No file  | `213b72a8518a`  |
| 1051   | No file  | `213b72a8518a`  |
| 1044   | No file  | `213b72a8518a`  |
| 1036   | No file  | `213b72a8518a`  |
| 1026   | No file  | `213b72a8518a`  |
| 1016   | No file  | `213b72a8518a`  |
| 1009   | No file  | `213b72a8518a`  |
| 1005   | No file  | `213b72a8518a`  |
| 1000   | No file  | `213b72a8518a`  |
| 998    | No file  | `213b72a8518a`  |
| 990    | No file  | `213b72a8518a`  |
| 979    | No file  | `213b72a8518a`  |
| 972    | No file  | `213b72a8518a`  |
| 963    | No file  | `213b72a8518a`  |
| 955    | No file  | `213b72a8518a`  |
| 946    | No file  | `213b72a8518a`  |
| 938    | No file  | `213b72a8518a`  |
| 927    | No file  | `213b72a8518a`  |
| 911    | No file  | `213b72a8518a`  |
| 904    | No file  | `213b72a8518a`  |
| 899    | No file  | `213b72a8518a`  |
| 894    | No file  | `213b72a8518a`  |
| 885    | No file  | `213b72a8518a`  |
| 879    | No file  | `213b72a8518a`  |
| 872    | No file  | `213b72a8518a`  |
| 864    | No file  | `213b72a8518a`  |
| 855    | No file  | `213b72a8518a`  |
| 853    | No file  | `213b72a8518a`  |
| 845    | No file  | `213b72a8518a`  |
| 837    | No file  | `213b72a8518a`  |
| 829    | No file  | `213b72a8518a`  |
| 822    | No file  | `213b72a8518a`  |
| 814    | No file  | `213b72a8518a`  |
| 805    | No file  | `213b72a8518a`  |
| 794    | No file  | `213b72a8518a`  |
| 787    | No file  | `213b72a8518a`  |
| 780    | No file  | `213b72a8518a`  |
| 771    | No file  | `213b72a8518a`  |
| 760    | No file  | `213b72a8518a`  |
| 748    | No file  | `213b72a8518a`  |
| 741    | No file  | `213b72a8518a`  |
| 736    | No file  | `213b72a8518a`  |
| 731    | No file  | `213b72a8518a`  |
| 723    | No file  | `213b72a8518a`  |
| 711    | No file  | `213b72a8518a`  |
| 707    | No file  | `213b72a8518a`  |
| 697    | No file  | `213b72a8518a`  |
| 689    | No file  | `213b72a8518a`  |
| 683    | No file  | `213b72a8518a`  |
| 678    | No file  | `213b72a8518a`  |
| 670    | No file  | `213b72a8518a`  |
| 661    | No file  | `213b72a8518a`  |
| 656    | No file  | `213b72a8518a`  |
| 652    | No file  | `213b72a8518a`  |
| 643    | No file  | `213b72a8518a`  |
| 637    | No file  | `213b72a8518a`  |
| 630    | No file  | `213b72a8518a`  |
| 627    | No file  | `213b72a8518a`  |
| 621    | No file  | `213b72a8518a`  |
| 617    | No file  | `213b72a8518a`  |
| 615    | No file  | `213b72a8518a`  |
| 606    | No file  | `213b72a8518a`  |
| 599    | No file  | `213b72a8518a`  |
| 592    | No file  | `213b72a8518a`  |
| 586    | No file  | `213b72a8518a`  |
| 577    | No file  | `213b72a8518a`  |
| 569    | No file  | `213b72a8518a`  |
| 561    | No file  | `213b72a8518a`  |
| 554    | No file  | `213b72a8518a`  |
| 542    | No file  | `213b72a8518a`  |
| 532    | No file  | `213b72a8518a`  |
| 531    | No file  | `213b72a8518a`  |
| 526    | No file  | `213b72a8518a`  |
| 521    | No file  | `213b72a8518a`  |
| 517    | No file  | `213b72a8518a`  |
| 510    | No file  | `213b72a8518a`  |
| 508    | No file  | `213b72a8518a`  |
| 504    | No file  | `213b72a8518a`  |
| 497    | No file  | `213b72a8518a`  |
| 491    | No file  | `213b72a8518a`  |
| 485    | No file  | `213b72a8518a`  |
| 478    | No file  | `213b72a8518a`  |
| 472    | No file  | `213b72a8518a`  |
| 466    | No file  | `213b72a8518a`  |
| 457    | No file  | `213b72a8518a`  |
| 452    | No file  | `213b72a8518a`  |
| 449    | No file  | `213b72a8518a`  |
| 435    | No file  | `213b72a8518a`  |

<!-- versions:end -->

## Companion Files

| File                       | Required | Role                                                                          |
| -------------------------- | -------- | ----------------------------------------------------------------------------- |
| `dyeingpaletteoffset.dbss` | Optional | `palette_type -> (data_offset, data_size)` of every row. The only place of the palette type on Layout 1 |
| `itempalette.dbss`         | Optional | The dye items of each colour, for the Dye Items column                         |
| `languagedata_en.loc`      | Optional | Item names (type `0`) and the dye window's tab names (type `37`)               |

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset  | Type       | Field | Notes                                   |
| ------- | ---------- | ----- | --------------------------------------- |
| `+0x00` | u32        | count | Number of rows; `9` on client 3474      |
| `+0x04` | Row[count] | rows  | Back to back to the end of the file; see Row |

### Row (variable: 10 bytes + colors)

| Offset  | Type               | Field        | Notes                                                                 |
| ------- | ------------------ | ------------ | --------------------------------------------------------------------- |
| `+0x00` | u8                 | palette_type | Row key, the `palette_type` of `itempalette.dbss`                      |
| `+0x01` | u8                 | type         | The struct's own `_type`, never set: `0` on every row of every client. The offset index points here |
| `+0x02` | u64                | color_count  | Number of colours                                                      |
| `+0x0A` | Color[color_count] | colors       | See Color; a colour's position is its `palette_index`                  |

### Color (12 bytes)

The 2016 `gc::DyeingPaletteValue`: a `pa::Color` (blue, green, red, alpha)
and two floats.

| Offset  | Type | Field       | Notes                                                               |
| ------- | ---- | ----------- | ------------------------------------------------------------------- |
| `+0x00` | u8   | color_b     | Blue                                                                |
| `+0x01` | u8   | color_g     | Green                                                               |
| `+0x02` | u8   | color_r     | Red                                                                 |
| `+0x03` | u8   | color_a     | Alpha of the `pa::Color`; `0` on every colour (clients 1784 and 3474) |
| `+0x04` | f32  | environment | One value per palette type, see Palette Types                       |
| `+0x08` | f32  | specular    | One value per palette type, see Palette Types                       |

### `dyeingpaletteoffset.dbss`

Bare offset table into `dyeingpalette.dbss` (no PABR magic, no trailer).

| Offset  | Type              | Field | Notes                                 |
| ------- | ----------------- | ----- | ------------------------------------- |
| `+0x00` | u32               | count | Equals the `dyeingpalette.dbss` count |
| `+0x04` | Offset Row[count] | rows  | See Offset Row                        |

### Offset Row (9 bytes)

| Offset  | Type | Field        | Notes                                                       |
| ------- | ---- | ------------ | ----------------------------------------------------------- |
| `+0x00` | u8   | palette_type | Key of the row it points at                                  |
| `+0x01` | u32  | data_offset  | Row start + 1, at `type`                                     |
| `+0x05` | u32  | data_size    | The row size - 1: `9 + 12 x color_count`                     |

Read by `parse_bare_u8_offset_rows()` in `_common/pabr_offset.py`. The
index lists type `100` between types `3` and `4`; the main file stores the
rows by type. On clients 1784 and 3474 every index row points at the row
with its key.

## Layout 1

The row has no `palette_type`. Only `dyeingpaletteoffset.dbss`, whose
`data_offset` points at the row start, says which palette it is. Only the Row
differs from Layout 2.

### Row (variable: 9 bytes + colors)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u8                 | type         |       |
| `+0x01` | u64                | color_count  |       |
| `+0x09` | Color[color_count] | colors       |       |

## Palette Types

On client 3474 (the same on client 1784):

| Type | Dye window tab (LOC English) | Colours | Environment | Specular |
| ---- | ---------------------------- | ------- | ----------- | -------- |
| 1    | Basic Dye                    | 224     | `-1`        | `-1`     |
| 2    | Olvian Dye                   | 133     | `0`         | `0.02`   |
| 3    | Velian Dye                   | 133     | `0`         | `0.8`    |
| 4    | Heidelian Dye                | 133     | `0.63`      | `0.02`   |
| 5    | Keplanian Dye                | 133     | `0.94`      | `0.39`   |
| 6    | Calpheonian Dye              | 133     | `0.51`      | `0.63`   |
| 7    | Mediahn Dye                  | 133     | `0.57`      | `0.91`   |
| 8    | Valencian Dye                | 133     | `0.94`      | `0.97`   |
| 100  | none                         | 6       | `0`         | `0`      |

The tab names are `LUA_PALETTE_TAB_MATERIAL_0` to `_7` of the dye window
(`panel_window_dyeingpalette_renew.luac`), and the dye items of type N are
the dyes of tab N - 1 (see [`itempalette.dbss`](itempalette_dbss.md)). The
tab descriptions (`LUA_PALETTE_TAB_MATERIAL_DESC_0` to `_7`) name a
material per tab: any material for Basic Dye, then cloth, glossy cloth,
silk, leather, glossy leather, metal and shiny metal.

## Field Names

The `DyeingPalette_Table` sheet of the version 1784 server datasheets has the
columns `Type`, `Env`, `Specular`, `ColorR`, `ColorG` and `ColorB`, one sheet
row per colour in file order. Its 1,161 rows match all 1,161 colours of the
file on all six columns, on client 1784 and on client 3474: `Type` is
`palette_type`, the colour's position among the rows of its type is
`palette_index`. The 2016 client's debug symbols name the colour
`gc::DyeingPaletteValue` (`_color`, `_environment`, `_specular`, the
`pa::Color` with the members `b`, `g`, `r`, `a`) and the row
`gc::DyeingPaletteStaticStauts` (sic) with `_dyeingPaletteValueList` and a u8
`_type`, held in a map by u8 type. In the game code of client 1784 the loader
stores the type only as the map key and leaves the `_type` byte of the row
`0`, so `type` is always `0`. The developer workbook
(`datasheet_itemdatatable_cash.xlsm`) adds the note columns `#참조 -Index` (the
palette index), `#참조 -RGB색상표` (the colour as `#867e7e`) and `#참조-색상명` with
the colour's name: `염색약 - 탁한 빨강 #1` ("dye - dull red #1") in type 1, `Type1
스노우 레드` ("Type1 snow red") in type 2, and `노란색 랜턴` ("yellow lantern") to
`아타니스 반딧불` ("Atanis firefly") in type 100.

## Notes

- The colour is stored as blue, green, red, alpha, the byte order of
  `pa::Color`; the sheet has no alpha column.

## Open Questions

### What Reads Palette Type 100

Type `100` holds six lantern colours (the workbook notes name them) and
no `itempalette.dbss` row points at it. The dye window's Lua
(`panel_window_dyeingpalette_renew.luac`) has tabs for types 1 to 8 only;
which feature offers the lantern colours is not in the client data
checked so far.
