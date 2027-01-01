# `photomodestaticstatus.bss` Format

## Purpose

The weather presets of the photo mode window, in the order its weather picker
shows them: per preset its weather index and the GAME sheet key of the preset's
name (`LUA_PHOTOMODE_WEATHER_DEFAULT` to `LUA_PHOTOMODE_WEATHER_LOCALWAR`).
`panel_widget_photomode_main_all_1.luac` (client 3482) has 15 weather images
(`_weatherRecommend = 15`), and the client calls
`FromClient_SetPhotoModeWeatherPresetIndex(weatherPresetIndex, weatherName)`
with the preset's position and its name key.

Client 3537 ships the file as `photomodestaticstatusmanager.bss`, in
Layout 2: the same 15 presets, then a u32-counted list of u16 region keys
before the string table. Clients up to 3483 ship `photomodestaticstatus.bss`
in Layout 1.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                               | Bytes | Records | Row bytes |
| ------ | -------------- | ---------------------------------- | ----- | ------- | --------- |
| 2      | 3537 and later | `photomodestaticstatusmanager.bss` | 753   | 15 Row  | 8         |
| 1      | 1933 to 3483   | `photomodestaticstatus.bss`        | 691   | 15 Row  | 8         |

| Layout | File                               | Known          | Unknown     |
| ------ | ---------------------------------- | -------------- | ----------- |
| 2      | `photomodestaticstatusmanager.bss` | 691 B (91.8%)  | 62 B (8.2%) |
| 1      | `photomodestaticstatus.bss`        | 691 B (100.0%) | 0 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 2 | `cba7d1627ae5`  |
| 3561   | Layout 2 | `cba7d1627ae5`  |
| 3537   | Layout 2 | `cba7d1627ae5`  |
| 3483   | Layout 1 | `cba7d1627ae5`  |
| 3482   | Layout 1 | `cba7d1627ae5`  |
| 3474   | Layout 1 | `cba7d1627ae5`  |
| 3473   | Layout 1 | `cba7d1627ae5`  |
| 3464   | Layout 1 | `cba7d1627ae5`  |
| 3458   | Layout 1 | `cba7d1627ae5`  |
| 3454   | Layout 1 | `cba7d1627ae5`  |
| 3444   | Layout 1 | `cba7d1627ae5`  |
| 3435   | Layout 1 | `cba7d1627ae5`  |
| 3426   | Layout 1 | `cba7d1627ae5`  |
| 3418   | Layout 1 | `cba7d1627ae5`  |
| 3412   | Layout 1 | `cba7d1627ae5`  |
| 3402   | Layout 1 | `cba7d1627ae5`  |
| 3396   | Layout 1 | `cba7d1627ae5`  |
| 3387   | Layout 1 | `cba7d1627ae5`  |
| 3381   | Layout 1 | `cba7d1627ae5`  |
| 3373   | Layout 1 | `cba7d1627ae5`  |
| 3364   | Layout 1 | `cba7d1627ae5`  |
| 3356   | Layout 1 | `cba7d1627ae5`  |
| 3349   | Layout 1 | `cba7d1627ae5`  |
| 3342   | Layout 1 | `cba7d1627ae5`  |
| 3335   | Layout 1 | `cba7d1627ae5`  |
| 3326   | Layout 1 | `cba7d1627ae5`  |
| 3321   | Layout 1 | `cba7d1627ae5`  |
| 3314   | Layout 1 | `cba7d1627ae5`  |
| 3303   | Layout 1 | `cba7d1627ae5`  |
| 3302   | Layout 1 | `cba7d1627ae5`  |
| 3293   | Layout 1 | `cba7d1627ae5`  |
| 3283   | Layout 1 | `cba7d1627ae5`  |
| 3275   | Layout 1 | `cba7d1627ae5`  |
| 3267   | Layout 1 | `cba7d1627ae5`  |
| 3258   | Layout 1 | `cba7d1627ae5`  |
| 3251   | Layout 1 | `cba7d1627ae5`  |
| 3242   | Layout 1 | `cba7d1627ae5`  |
| 3235   | Layout 1 | `cba7d1627ae5`  |
| 3229   | Layout 1 | `cba7d1627ae5`  |
| 3212   | Layout 1 | `cba7d1627ae5`  |
| 3203   | Layout 1 | `cba7d1627ae5`  |
| 3193   | Layout 1 | `cba7d1627ae5`  |
| 3186   | Layout 1 | `cba7d1627ae5`  |
| 3177   | Layout 1 | `cba7d1627ae5`  |
| 3169   | Layout 1 | `cba7d1627ae5`  |
| 3158   | Layout 1 | `cba7d1627ae5`  |
| 3151   | Layout 1 | `cba7d1627ae5`  |
| 3144   | Layout 1 | `cba7d1627ae5`  |
| 3133   | Layout 1 | `cba7d1627ae5`  |
| 3125   | Layout 1 | `cba7d1627ae5`  |
| 3118   | Layout 1 | `cba7d1627ae5`  |
| 3111   | Layout 1 | `cba7d1627ae5`  |
| 3103   | Layout 1 | `cba7d1627ae5`  |
| 3095   | Layout 1 | `cba7d1627ae5`  |
| 3086   | Layout 1 | `cba7d1627ae5`  |
| 3072   | Layout 1 | `cba7d1627ae5`  |
| 3062   | Layout 1 | `cba7d1627ae5`  |
| 3052   | Layout 1 | `cba7d1627ae5`  |
| 3045   | Layout 1 | `cba7d1627ae5`  |
| 3037   | Layout 1 | `cba7d1627ae5`  |
| 3030   | Layout 1 | `cba7d1627ae5`  |
| 3021   | Layout 1 | `cba7d1627ae5`  |
| 3012   | Layout 1 | `cba7d1627ae5`  |
| 3002   | Layout 1 | `cba7d1627ae5`  |
| 2995   | Layout 1 | `cba7d1627ae5`  |
| 2987   | Layout 1 | `cba7d1627ae5`  |
| 2978   | Layout 1 | `cba7d1627ae5`  |
| 2970   | Layout 1 | `cba7d1627ae5`  |
| 2959   | Layout 1 | `cba7d1627ae5`  |
| 2951   | Layout 1 | `cba7d1627ae5`  |
| 2942   | Layout 1 | `cba7d1627ae5`  |
| 2935   | Layout 1 | `cba7d1627ae5`  |
| 2932   | Layout 1 | `cba7d1627ae5`  |
| 2923   | Layout 1 | `cba7d1627ae5`  |
| 2919   | Layout 1 | `cba7d1627ae5`  |
| 2907   | Layout 1 | `cba7d1627ae5`  |
| 2900   | Layout 1 | `cba7d1627ae5`  |
| 2891   | Layout 1 | `cba7d1627ae5`  |
| 2882   | Layout 1 | `cba7d1627ae5`  |
| 2872   | Layout 1 | `cba7d1627ae5`  |
| 2863   | Layout 1 | `cba7d1627ae5`  |
| 2855   | Layout 1 | `cba7d1627ae5`  |
| 2849   | Layout 1 | `cba7d1627ae5`  |
| 2844   | Layout 1 | `cba7d1627ae5`  |
| 2834   | Layout 1 | `cba7d1627ae5`  |
| 2825   | Layout 1 | `cba7d1627ae5`  |
| 2819   | Layout 1 | `cba7d1627ae5`  |
| 2811   | Layout 1 | `cba7d1627ae5`  |
| 2803   | Layout 1 | `cba7d1627ae5`  |
| 2794   | Layout 1 | `cba7d1627ae5`  |
| 2783   | Layout 1 | `cba7d1627ae5`  |
| 2774   | Layout 1 | `cba7d1627ae5`  |
| 2765   | Layout 1 | `cba7d1627ae5`  |
| 2756   | Layout 1 | `cba7d1627ae5`  |
| 2750   | Layout 1 | `cba7d1627ae5`  |
| 2743   | Layout 1 | `cba7d1627ae5`  |
| 2736   | Layout 1 | `cba7d1627ae5`  |
| 2726   | Layout 1 | `cba7d1627ae5`  |
| 2717   | Layout 1 | `cba7d1627ae5`  |
| 2709   | Layout 1 | `cba7d1627ae5`  |
| 2703   | Layout 1 | `cba7d1627ae5`  |
| 2695   | Layout 1 | `cba7d1627ae5`  |
| 2684   | Layout 1 | `cba7d1627ae5`  |
| 2672   | Layout 1 | `cba7d1627ae5`  |
| 2665   | Layout 1 | `cba7d1627ae5`  |
| 2657   | Layout 1 | `cba7d1627ae5`  |
| 2649   | Layout 1 | `cba7d1627ae5`  |
| 2644   | Layout 1 | `cba7d1627ae5`  |
| 2637   | Layout 1 | `cba7d1627ae5`  |
| 2629   | Layout 1 | `cba7d1627ae5`  |
| 2619   | Layout 1 | `cba7d1627ae5`  |
| 2612   | Layout 1 | `cba7d1627ae5`  |
| 2606   | Layout 1 | `cba7d1627ae5`  |
| 2602   | Layout 1 | `cba7d1627ae5`  |
| 2601   | Layout 1 | `cba7d1627ae5`  |
| 2592   | Layout 1 | `cba7d1627ae5`  |
| 2583   | Layout 1 | `cba7d1627ae5`  |
| 2575   | Layout 1 | `cba7d1627ae5`  |
| 2567   | Layout 1 | `cba7d1627ae5`  |
| 2560   | Layout 1 | `cba7d1627ae5`  |
| 2553   | Layout 1 | `cba7d1627ae5`  |
| 2545   | Layout 1 | `cba7d1627ae5`  |
| 2538   | Layout 1 | `cba7d1627ae5`  |
| 2529   | Layout 1 | `cba7d1627ae5`  |
| 2519   | Layout 1 | `cba7d1627ae5`  |
| 2513   | Layout 1 | `cba7d1627ae5`  |
| 2510   | Layout 1 | `cba7d1627ae5`  |
| 2507   | Layout 1 | `cba7d1627ae5`  |
| 2503   | Layout 1 | `cba7d1627ae5`  |
| 2498   | Layout 1 | `cba7d1627ae5`  |
| 2492   | Layout 1 | `cba7d1627ae5`  |
| 2487   | Layout 1 | `cba7d1627ae5`  |
| 2480   | Layout 1 | `cba7d1627ae5`  |
| 2474   | Layout 1 | `cba7d1627ae5`  |
| 2468   | Layout 1 | `cba7d1627ae5`  |
| 2460   | Layout 1 | `cba7d1627ae5`  |
| 2453   | Layout 1 | `cba7d1627ae5`  |
| 2444   | Layout 1 | `cba7d1627ae5`  |
| 2438   | Layout 1 | `cba7d1627ae5`  |
| 2434   | Layout 1 | `cba7d1627ae5`  |
| 2429   | Layout 1 | `cba7d1627ae5`  |
| 2421   | Layout 1 | `cba7d1627ae5`  |
| 2414   | Layout 1 | `cba7d1627ae5`  |
| 2407   | Layout 1 | `cba7d1627ae5`  |
| 2401   | Layout 1 | `cba7d1627ae5`  |
| 2397   | Layout 1 | `cba7d1627ae5`  |
| 2393   | Layout 1 | `cba7d1627ae5`  |
| 2384   | Layout 1 | `cba7d1627ae5`  |
| 2378   | Layout 1 | `cba7d1627ae5`  |
| 2372   | Layout 1 | `cba7d1627ae5`  |
| 2358   | Layout 1 | `cba7d1627ae5`  |
| 2352   | Layout 1 | `cba7d1627ae5`  |
| 2347   | Layout 1 | `cba7d1627ae5`  |
| 2343   | Layout 1 | `cba7d1627ae5`  |
| 2335   | Layout 1 | `cba7d1627ae5`  |
| 2327   | Layout 1 | `cba7d1627ae5`  |
| 2324   | Layout 1 | `cba7d1627ae5`  |
| 2319   | Layout 1 | `cba7d1627ae5`  |
| 2313   | Layout 1 | `cba7d1627ae5`  |
| 2308   | Layout 1 | `cba7d1627ae5`  |
| 2302   | Layout 1 | `cba7d1627ae5`  |
| 2295   | Layout 1 | `cba7d1627ae5`  |
| 2290   | Layout 1 | `cba7d1627ae5`  |
| 2284   | Layout 1 | `cba7d1627ae5`  |
| 2276   | Layout 1 | `cba7d1627ae5`  |
| 2269   | Layout 1 | `cba7d1627ae5`  |
| 2259   | Layout 1 | `cba7d1627ae5`  |
| 2250   | Layout 1 | `cba7d1627ae5`  |
| 2243   | Layout 1 | `cba7d1627ae5`  |
| 2235   | Layout 1 | `cba7d1627ae5`  |
| 2229   | Layout 1 | `cba7d1627ae5`  |
| 2224   | Layout 1 | `cba7d1627ae5`  |
| 2218   | Layout 1 | `cba7d1627ae5`  |
| 2215   | Layout 1 | `cba7d1627ae5`  |
| 2207   | Layout 1 | `cba7d1627ae5`  |
| 2203   | Layout 1 | `cba7d1627ae5`  |
| 2196   | Layout 1 | `cba7d1627ae5`  |
| 2192   | Layout 1 | `cba7d1627ae5`  |
| 2189   | Layout 1 | `cba7d1627ae5`  |
| 2183   | Layout 1 | `cba7d1627ae5`  |
| 2179   | Layout 1 | `cba7d1627ae5`  |
| 2171   | Layout 1 | `cba7d1627ae5`  |
| 2163   | Layout 1 | `cba7d1627ae5`  |
| 2156   | Layout 1 | `cba7d1627ae5`  |
| 2151   | Layout 1 | `cba7d1627ae5`  |
| 2147   | Layout 1 | `cba7d1627ae5`  |
| 2142   | Layout 1 | `cba7d1627ae5`  |
| 2138   | Layout 1 | `cba7d1627ae5`  |
| 2134   | Layout 1 | `cba7d1627ae5`  |
| 2130   | Layout 1 | `cba7d1627ae5`  |
| 2122   | Layout 1 | `cba7d1627ae5`  |
| 2107   | Layout 1 | `cba7d1627ae5`  |
| 2098   | Layout 1 | `cba7d1627ae5`  |
| 2089   | Layout 1 | `cba7d1627ae5`  |
| 2081   | Layout 1 | `cba7d1627ae5`  |
| 2073   | Layout 1 | `cba7d1627ae5`  |
| 2067   | Layout 1 | `cba7d1627ae5`  |
| 2063   | Layout 1 | `cba7d1627ae5`  |
| 2059   | Layout 1 | `cba7d1627ae5`  |
| 2052   | Layout 1 | `cba7d1627ae5`  |
| 2044   | Layout 1 | `cba7d1627ae5`  |
| 2039   | Layout 1 | `cba7d1627ae5`  |
| 2032   | Layout 1 | `cba7d1627ae5`  |
| 2025   | Layout 1 | `cba7d1627ae5`  |
| 2011   | Layout 1 | `cba7d1627ae5`  |
| 2005   | Layout 1 | `cba7d1627ae5`  |
| 2000   | Layout 1 | `cba7d1627ae5`  |
| 1996   | Layout 1 | `cba7d1627ae5`  |
| 1991   | Layout 1 | `cba7d1627ae5`  |
| 1985   | Layout 1 | `cba7d1627ae5`  |
| 1980   | Layout 1 | `cba7d1627ae5`  |
| 1969   | Layout 1 | `cba7d1627ae5`  |
| 1964   | Layout 1 | `cba7d1627ae5`  |
| 1958   | Layout 1 | `cba7d1627ae5`  |
| 1950   | Layout 1 | `cba7d1627ae5`  |
| 1945   | Layout 1 | `cba7d1627ae5`  |
| 1937   | Layout 1 | `cba7d1627ae5`  |
| 1933   | Layout 1 | `cba7d1627ae5`  |
| 1927   | No file  | `cba7d1627ae5`  |
| 1921   | No file  | `cba7d1627ae5`  |
| 1914   | No file  | `cba7d1627ae5`  |
| 1908   | No file  | `cba7d1627ae5`  |
| 1897   | No file  | `cba7d1627ae5`  |
| 1892   | No file  | `cba7d1627ae5`  |
| 1886   | No file  | `cba7d1627ae5`  |
| 1881   | No file  | `cba7d1627ae5`  |
| 1871   | No file  | `cba7d1627ae5`  |
| 1866   | No file  | `cba7d1627ae5`  |
| 1862   | No file  | `cba7d1627ae5`  |
| 1854   | No file  | `cba7d1627ae5`  |
| 1846   | No file  | `cba7d1627ae5`  |
| 1838   | No file  | `cba7d1627ae5`  |
| 1832   | No file  | `cba7d1627ae5`  |
| 1826   | No file  | `cba7d1627ae5`  |
| 1822   | No file  | `cba7d1627ae5`  |
| 1818   | No file  | `cba7d1627ae5`  |
| 1804   | No file  | `cba7d1627ae5`  |
| 1794   | No file  | `cba7d1627ae5`  |
| 1790   | No file  | `cba7d1627ae5`  |
| 1784   | No file  | `cba7d1627ae5`  |
| 1774   | No file  | `cba7d1627ae5`  |
| 1771   | No file  | `cba7d1627ae5`  |
| 1762   | No file  | `cba7d1627ae5`  |
| 1759   | No file  | `cba7d1627ae5`  |
| 1754   | No file  | `cba7d1627ae5`  |
| 1749   | No file  | `cba7d1627ae5`  |
| 1743   | No file  | `cba7d1627ae5`  |
| 1737   | No file  | `cba7d1627ae5`  |
| 1731   | No file  | `cba7d1627ae5`  |
| 1725   | No file  | `cba7d1627ae5`  |
| 1717   | No file  | `cba7d1627ae5`  |
| 1710   | No file  | `cba7d1627ae5`  |
| 1704   | No file  | `cba7d1627ae5`  |
| 1698   | No file  | `cba7d1627ae5`  |
| 1690   | No file  | `cba7d1627ae5`  |
| 1685   | No file  | `cba7d1627ae5`  |
| 1680   | No file  | `cba7d1627ae5`  |
| 1674   | No file  | `cba7d1627ae5`  |
| 1668   | No file  | `cba7d1627ae5`  |
| 1659   | No file  | `cba7d1627ae5`  |
| 1649   | No file  | `cba7d1627ae5`  |
| 1642   | No file  | `cba7d1627ae5`  |
| 1636   | No file  | `cba7d1627ae5`  |
| 1628   | No file  | `cba7d1627ae5`  |
| 1622   | No file  | `cba7d1627ae5`  |
| 1614   | No file  | `cba7d1627ae5`  |
| 1608   | No file  | `cba7d1627ae5`  |
| 1602   | No file  | `cba7d1627ae5`  |
| 1598   | No file  | `cba7d1627ae5`  |
| 1594   | No file  | `cba7d1627ae5`  |
| 1590   | No file  | `cba7d1627ae5`  |
| 1587   | No file  | `cba7d1627ae5`  |
| 1584   | No file  | `cba7d1627ae5`  |
| 1579   | No file  | `cba7d1627ae5`  |
| 1572   | No file  | `cba7d1627ae5`  |
| 1565   | No file  | `cba7d1627ae5`  |
| 1559   | No file  | `cba7d1627ae5`  |
| 1554   | No file  | `cba7d1627ae5`  |
| 1547   | No file  | `cba7d1627ae5`  |
| 1537   | No file  | `cba7d1627ae5`  |
| 1529   | No file  | `cba7d1627ae5`  |
| 1524   | No file  | `cba7d1627ae5`  |
| 1519   | No file  | `cba7d1627ae5`  |
| 1509   | No file  | `cba7d1627ae5`  |
| 1506   | No file  | `cba7d1627ae5`  |
| 1504   | No file  | `cba7d1627ae5`  |
| 1500   | No file  | `cba7d1627ae5`  |
| 1493   | No file  | `cba7d1627ae5`  |
| 1489   | No file  | `cba7d1627ae5`  |
| 1485   | No file  | `cba7d1627ae5`  |
| 1481   | No file  | `cba7d1627ae5`  |
| 1474   | No file  | `cba7d1627ae5`  |
| 1466   | No file  | `cba7d1627ae5`  |
| 1462   | No file  | `cba7d1627ae5`  |
| 1459   | No file  | `cba7d1627ae5`  |
| 1453   | No file  | `cba7d1627ae5`  |
| 1450   | No file  | `cba7d1627ae5`  |
| 1445   | No file  | `cba7d1627ae5`  |
| 1439   | No file  | `cba7d1627ae5`  |
| 1433   | No file  | `cba7d1627ae5`  |
| 1430   | No file  | `cba7d1627ae5`  |
| 1426   | No file  | `cba7d1627ae5`  |
| 1421   | No file  | `cba7d1627ae5`  |
| 1417   | No file  | `cba7d1627ae5`  |
| 1416   | No file  | `cba7d1627ae5`  |
| 1409   | No file  | `cba7d1627ae5`  |
| 1405   | No file  | `cba7d1627ae5`  |
| 1401   | No file  | `cba7d1627ae5`  |
| 1396   | No file  | `cba7d1627ae5`  |
| 1391   | No file  | `cba7d1627ae5`  |
| 1390   | No file  | `cba7d1627ae5`  |
| 1386   | No file  | `cba7d1627ae5`  |
| 1381   | No file  | `cba7d1627ae5`  |
| 1379   | No file  | `cba7d1627ae5`  |
| 1372   | No file  | `cba7d1627ae5`  |
| 1366   | No file  | `cba7d1627ae5`  |
| 1364   | No file  | `cba7d1627ae5`  |
| 1363   | No file  | `cba7d1627ae5`  |
| 1360   | No file  | `cba7d1627ae5`  |
| 1358   | No file  | `cba7d1627ae5`  |
| 1355   | No file  | `cba7d1627ae5`  |
| 1351   | No file  | `cba7d1627ae5`  |
| 1348   | No file  | `cba7d1627ae5`  |
| 1346   | No file  | `cba7d1627ae5`  |
| 1341   | No file  | `cba7d1627ae5`  |
| 1340   | No file  | `cba7d1627ae5`  |
| 1338   | No file  | `cba7d1627ae5`  |
| 1335   | No file  | `cba7d1627ae5`  |
| 1333   | No file  | `cba7d1627ae5`  |
| 1329   | No file  | `cba7d1627ae5`  |
| 1327   | No file  | `cba7d1627ae5`  |
| 1324   | No file  | `cba7d1627ae5`  |
| 1321   | No file  | `cba7d1627ae5`  |
| 1319   | No file  | `cba7d1627ae5`  |
| 1318   | No file  | `cba7d1627ae5`  |
| 1316   | No file  | `cba7d1627ae5`  |
| 1313   | No file  | `cba7d1627ae5`  |
| 1311   | No file  | `cba7d1627ae5`  |
| 1309   | No file  | `cba7d1627ae5`  |
| 1304   | No file  | `cba7d1627ae5`  |
| 1292   | No file  | `cba7d1627ae5`  |
| 1286   | No file  | `cba7d1627ae5`  |
| 1280   | No file  | `cba7d1627ae5`  |
| 1276   | No file  | `cba7d1627ae5`  |
| 1267   | No file  | `cba7d1627ae5`  |
| 1261   | No file  | `cba7d1627ae5`  |
| 1256   | No file  | `cba7d1627ae5`  |
| 1250   | No file  | `cba7d1627ae5`  |
| 1246   | No file  | `cba7d1627ae5`  |
| 1239   | No file  | `cba7d1627ae5`  |
| 1230   | No file  | `cba7d1627ae5`  |
| 1226   | No file  | `cba7d1627ae5`  |
| 1220   | No file  | `cba7d1627ae5`  |
| 1217   | No file  | `cba7d1627ae5`  |
| 1211   | No file  | `cba7d1627ae5`  |
| 1210   | No file  | `cba7d1627ae5`  |
| 1208   | No file  | `cba7d1627ae5`  |
| 1203   | No file  | `cba7d1627ae5`  |
| 1197   | No file  | `cba7d1627ae5`  |
| 1194   | No file  | `cba7d1627ae5`  |
| 1192   | No file  | `cba7d1627ae5`  |
| 1187   | No file  | `cba7d1627ae5`  |
| 1183   | No file  | `cba7d1627ae5`  |
| 1177   | No file  | `cba7d1627ae5`  |
| 1173   | No file  | `cba7d1627ae5`  |
| 1167   | No file  | `cba7d1627ae5`  |
| 1164   | No file  | `cba7d1627ae5`  |
| 1156   | No file  | `cba7d1627ae5`  |
| 1149   | No file  | `cba7d1627ae5`  |
| 1144   | No file  | `cba7d1627ae5`  |
| 1137   | No file  | `cba7d1627ae5`  |
| 1132   | No file  | `cba7d1627ae5`  |
| 1127   | No file  | `cba7d1627ae5`  |
| 1122   | No file  | `cba7d1627ae5`  |
| 1118   | No file  | `cba7d1627ae5`  |
| 1114   | No file  | `cba7d1627ae5`  |
| 1109   | No file  | `cba7d1627ae5`  |
| 1102   | No file  | `cba7d1627ae5`  |
| 1096   | No file  | `cba7d1627ae5`  |
| 1088   | No file  | `cba7d1627ae5`  |
| 1081   | No file  | `cba7d1627ae5`  |
| 1076   | No file  | `cba7d1627ae5`  |
| 1069   | No file  | `cba7d1627ae5`  |
| 1064   | No file  | `cba7d1627ae5`  |
| 1058   | No file  | `cba7d1627ae5`  |
| 1051   | No file  | `cba7d1627ae5`  |
| 1044   | No file  | `cba7d1627ae5`  |
| 1036   | No file  | `cba7d1627ae5`  |
| 1026   | No file  | `cba7d1627ae5`  |
| 1016   | No file  | `cba7d1627ae5`  |
| 1009   | No file  | `cba7d1627ae5`  |
| 1005   | No file  | `cba7d1627ae5`  |
| 1000   | No file  | `cba7d1627ae5`  |
| 998    | No file  | `cba7d1627ae5`  |
| 990    | No file  | `cba7d1627ae5`  |
| 979    | No file  | `cba7d1627ae5`  |
| 972    | No file  | `cba7d1627ae5`  |
| 963    | No file  | `cba7d1627ae5`  |
| 955    | No file  | `cba7d1627ae5`  |
| 946    | No file  | `cba7d1627ae5`  |
| 938    | No file  | `cba7d1627ae5`  |
| 927    | No file  | `cba7d1627ae5`  |
| 911    | No file  | `cba7d1627ae5`  |
| 904    | No file  | `cba7d1627ae5`  |
| 899    | No file  | `cba7d1627ae5`  |
| 894    | No file  | `cba7d1627ae5`  |
| 885    | No file  | `cba7d1627ae5`  |
| 879    | No file  | `cba7d1627ae5`  |
| 872    | No file  | `cba7d1627ae5`  |
| 864    | No file  | `cba7d1627ae5`  |
| 855    | No file  | `cba7d1627ae5`  |
| 853    | No file  | `cba7d1627ae5`  |
| 845    | No file  | `cba7d1627ae5`  |
| 837    | No file  | `cba7d1627ae5`  |
| 829    | No file  | `cba7d1627ae5`  |
| 822    | No file  | `cba7d1627ae5`  |
| 814    | No file  | `cba7d1627ae5`  |
| 805    | No file  | `cba7d1627ae5`  |
| 794    | No file  | `cba7d1627ae5`  |
| 787    | No file  | `cba7d1627ae5`  |
| 780    | No file  | `cba7d1627ae5`  |
| 771    | No file  | `cba7d1627ae5`  |
| 760    | No file  | `cba7d1627ae5`  |
| 748    | No file  | `cba7d1627ae5`  |
| 741    | No file  | `cba7d1627ae5`  |
| 736    | No file  | `cba7d1627ae5`  |
| 731    | No file  | `cba7d1627ae5`  |
| 723    | No file  | `cba7d1627ae5`  |
| 711    | No file  | `cba7d1627ae5`  |
| 707    | No file  | `cba7d1627ae5`  |
| 697    | No file  | `cba7d1627ae5`  |
| 689    | No file  | `cba7d1627ae5`  |
| 683    | No file  | `cba7d1627ae5`  |
| 678    | No file  | `cba7d1627ae5`  |
| 670    | No file  | `cba7d1627ae5`  |
| 661    | No file  | `cba7d1627ae5`  |
| 656    | No file  | `cba7d1627ae5`  |
| 652    | No file  | `cba7d1627ae5`  |
| 643    | No file  | `cba7d1627ae5`  |
| 637    | No file  | `cba7d1627ae5`  |
| 630    | No file  | `cba7d1627ae5`  |
| 627    | No file  | `cba7d1627ae5`  |
| 621    | No file  | `cba7d1627ae5`  |
| 617    | No file  | `cba7d1627ae5`  |
| 615    | No file  | `cba7d1627ae5`  |
| 606    | No file  | `cba7d1627ae5`  |
| 599    | No file  | `cba7d1627ae5`  |
| 592    | No file  | `cba7d1627ae5`  |
| 586    | No file  | `cba7d1627ae5`  |
| 577    | No file  | `cba7d1627ae5`  |
| 569    | No file  | `cba7d1627ae5`  |
| 561    | No file  | `cba7d1627ae5`  |
| 554    | No file  | `cba7d1627ae5`  |
| 542    | No file  | `cba7d1627ae5`  |
| 532    | No file  | `cba7d1627ae5`  |
| 531    | No file  | `cba7d1627ae5`  |
| 526    | No file  | `cba7d1627ae5`  |
| 521    | No file  | `cba7d1627ae5`  |
| 517    | No file  | `cba7d1627ae5`  |
| 510    | No file  | `cba7d1627ae5`  |
| 508    | No file  | `cba7d1627ae5`  |
| 504    | No file  | `cba7d1627ae5`  |
| 497    | No file  | `cba7d1627ae5`  |
| 491    | No file  | `cba7d1627ae5`  |
| 485    | No file  | `cba7d1627ae5`  |
| 478    | No file  | `cba7d1627ae5`  |
| 472    | No file  | `cba7d1627ae5`  |
| 466    | No file  | `cba7d1627ae5`  |
| 457    | No file  | `cba7d1627ae5`  |
| 452    | No file  | `cba7d1627ae5`  |
| 449    | No file  | `cba7d1627ae5`  |
| 435    | No file  | `cba7d1627ae5`  |

<!-- versions:end -->

## Companion Files

None. The handler names each preset from the GAME sheet of
`stringtable.bss` and `languagedata_*.loc` when they are loaded.

All multi-byte values are little-endian.

## Layout 2

### File Layout

| Offset                     | Type                       | Field                | Notes                                                    |
| -------------------------- | -------------------------- | -------------------- | -------------------------------------------------------- |
| `+0x00`                    | char[4]                    | magic                | ASCII `PABR`                                             |
| `+0x04`                    | u32                        | row_count            | Number of weather presets                                |
| `+0x08`                    | Row[row_count]             | rows                 | See Row; row `n` is `weatherPresetIndex` `n`             |
| `rows+0x00`                | u32                        | unknown_region_count | Number of region keys; `29` on client 3537               |
| `rows+0x04`                | u16[unknown_region_count]  | unknown_region_keys  | `regioninfo.bss` region keys; see Region Keys            |
| `unknown_region_keys+0x00` | String Table               | string_table         | See String Table                                         |
| `string_table+0x00`        | u32                        | table_start          | Offset of the string table, where `unknown_region_keys` ends |
| `string_table+0x04`        | u32                        | zero                 | Always `0`                                               |

### Row (8 bytes)

| Offset  | Type | Field            | Notes                                                    |
| ------- | ---- | ---------------- | -------------------------------------------------------- |
| `+0x00` | u32  | weather_index    | `0` to `31`, a different value on each row (client 3482) |
| `+0x04` | u32  | weather_name_ref | String table index of the preset's GAME sheet name key   |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                      |
| ------- | ------------------ | ------------ | ---------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; one per row on client 3482              |
| `+0x04` | pstr[string_count] | strings      | UTF-8 GAME sheet keys in row order; see Presets            |

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of weather presets                     |
| `+0x08`             | Row[row_count] | rows         | See Row; row `n` is `weatherPresetIndex` `n`  |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

There is no region key list: the string table follows the rows.

## Presets

Client 3482, with the English text of each key:

| Preset | `weather_index` | `weather_name_ref` string               | English                |
| ------ | --------------- | --------------------------------------- | ---------------------- |
| 0      | `0`             | `LUA_PHOTOMODE_WEATHER_DEFAULT`         | Town (Current)         |
| 1      | `1`             | `LUA_PHOTOMODE_WEATHER_CLOUDY`          | Town (Fog)             |
| 2      | `3`             | `LUA_PHOTOMODE_WEATHER_VALENCIA`        | Land of the Sun        |
| 3      | `4`             | `LUA_PHOTOMODE_WEATHER_VALENCIA_SAND`   | Great Desert           |
| 4      | `12`            | `LUA_PHOTOMODE_WEATHER_KAMASILVIA_POLY` | Ethereal Forest        |
| 5      | `13`            | `LUA_PHOTOMODE_WEATHER_KAMASILVIA_TREE` | Loopy Tree Forest      |
| 6      | `16`            | `LUA_PHOTOMODE_WEATHER_DRIGAN`          | Swamp Ruins            |
| 7      | `22`            | `LUA_PHOTOMODE_WEATHER_VEDIRTOWN`       | Ancient Kingdom        |
| 8      | `21`            | `LUA_PHOTOMODE_WEATHER_VEDIRFOREST`     | Thornwood Forest       |
| 9      | `23`            | `LUA_PHOTOMODE_WEATHER_SNOW`            | Everfrost              |
| 10     | `26`            | `LUA_PHOTOMODE_WEATHER_ATORAXION`       | Secret Fortress        |
| 11     | `17`            | `LUA_PHOTOMODE_WEATHER_DEEPSEA`         | Underwater Ruins       |
| 12     | `29`            | `LUA_PHOTOMODE_WEATHER_HADUM_SERENDIA`  | Foggy Sky              |
| 13     | `31`            | `LUA_PHOTOMODE_WEATHER_HADUM_CALPHEON`  | Crimson End            |
| 14     | `30`            | `LUA_PHOTOMODE_WEATHER_LOCALWAR`        | Battlefield of Shadows |

## Region Keys

Client 3537 lists 29 keys, each a region of
[`regioninfo.bss`](regioninfo_bss.md), with the English region names of
LOC:

| Region keys                          | Regions                                                                 |
| ------------------------------------ | ----------------------------------------------------------------------- |
| `433`                                | Arena of Arsha                                                          |
| `436`, `437`                         | Battle Arena                                                            |
| `949`                                | Sycraia Underwater Ruins                                                |
| `1077` to `1094`, `1097` to `1103`   | Atoraxxion, Vahmalkea, Sycrakea, Yolunakea, Orzekea, the rooms named after Vaha, Syca, Yolu and Orze, and Red Heart |

The run from `1077` to `1103` leaves out `1095` (Blue Maned Lion's Manor)
and `1096` (Slippery Scallywags Den), the two regions in it with other
names.

## Field Names

`weather_index` is `WeatherIndex` of the `Weather` sheet of a set of server
sheets from about client 2052. Its 15 rows equal client 2052 in order, and the
string of each is the sheet's `WeatherName`. The file is not in client 1784.
`weather_name_ref` follows the `weatherName` argument of
`FromClient_SetPhotoModeWeatherPresetIndex`, which the window passes to
`PAGetString(Defines.StringSheet_GAME, weatherName)`; every string of the file
is such a key. `unknown_region_keys` is named for what its values are, all 29
of them `regioninfo.bss` region keys on client 3537; what the client does with
the list is open.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/ui_tables.py`, under both
  file names: one row per preset with its position, the name key and its
  LOC text. It reads a file with the layout whose clients cover the loaded
  client first, then the other. `unknown_region_keys` gets
  no column.

## Open Questions

### What the Weather Index Picks

Every `weather_index` value of client 3482 has a weather colour table
`mapdata_common/baseweather_<n>.weathercolortablexml` (`0` the file
without a number), and the client has such tables for numbers the file
does not use (`2`, `5` to `11`, `14`, `15` and more, up to `39`). The value may pick the colour table of the
preset; neither the Lua nor the tables say so.

### What the Region Key List Does

Layout 2 adds a list of region keys after the presets: the arenas, the
Atoraxxion regions and Sycraia Underwater Ruins (see Region Keys). Presets
10 (`LUA_PHOTOMODE_WEATHER_ATORAXION`) and 11
(`LUA_PHOTOMODE_WEATHER_DEEPSEA`) are the weathers of the same places. The
client Lua of client 3537 (`panel_widget_photomode_main_all_1.luac`) reads
no region list, so whether the list blocks photo mode, its weather picker
or something else in those regions is open.
