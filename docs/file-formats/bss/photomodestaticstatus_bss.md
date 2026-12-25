# `photomodestaticstatus.bss` Format

## Purpose

The weather presets of the photo mode window, in the order its weather
picker shows them: per preset a u32 and the GAME sheet key of the preset's
name (`LUA_PHOTOMODE_WEATHER_DEFAULT` to `LUA_PHOTOMODE_WEATHER_LOCALWAR`).
`panel_widget_photomode_main_all_1.luac` (client 3482) has 15 weather
images (`_weatherRecommend = 15`), and the client calls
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

| Layout | File                               | Known         | Unknown       |
| ------ | ---------------------------------- | ------------- | ------------- |
| 2      | `photomodestaticstatusmanager.bss` | 631 B (83.8%) | 122 B (16.2%) |
| 1      | `photomodestaticstatus.bss`        | 631 B (91.3%) | 60 B (8.7%)   |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 2 | `811b45ec5c98`  |
| 3537   | Layout 2 | `811b45ec5c98`  |
| 3483   | Layout 1 | `811b45ec5c98`  |
| 3482   | Layout 1 | `811b45ec5c98`  |
| 3474   | Layout 1 | `811b45ec5c98`  |
| 3473   | Layout 1 | `811b45ec5c98`  |
| 3464   | Layout 1 | `811b45ec5c98`  |
| 3458   | Layout 1 | `811b45ec5c98`  |
| 3454   | Layout 1 | `811b45ec5c98`  |
| 3444   | Layout 1 | `811b45ec5c98`  |
| 3435   | Layout 1 | `811b45ec5c98`  |
| 3426   | Layout 1 | `811b45ec5c98`  |
| 3418   | Layout 1 | `811b45ec5c98`  |
| 3412   | Layout 1 | `811b45ec5c98`  |
| 3402   | Layout 1 | `811b45ec5c98`  |
| 3396   | Layout 1 | `811b45ec5c98`  |
| 3387   | Layout 1 | `811b45ec5c98`  |
| 3381   | Layout 1 | `811b45ec5c98`  |
| 3373   | Layout 1 | `811b45ec5c98`  |
| 3364   | Layout 1 | `811b45ec5c98`  |
| 3356   | Layout 1 | `811b45ec5c98`  |
| 3349   | Layout 1 | `811b45ec5c98`  |
| 3342   | Layout 1 | `811b45ec5c98`  |
| 3335   | Layout 1 | `811b45ec5c98`  |
| 3326   | Layout 1 | `811b45ec5c98`  |
| 3321   | Layout 1 | `811b45ec5c98`  |
| 3314   | Layout 1 | `811b45ec5c98`  |
| 3303   | Layout 1 | `811b45ec5c98`  |
| 3302   | Layout 1 | `811b45ec5c98`  |
| 3293   | Layout 1 | `811b45ec5c98`  |
| 3283   | Layout 1 | `811b45ec5c98`  |
| 3275   | Layout 1 | `811b45ec5c98`  |
| 3267   | Layout 1 | `811b45ec5c98`  |
| 3258   | Layout 1 | `811b45ec5c98`  |
| 3251   | Layout 1 | `811b45ec5c98`  |
| 3242   | Layout 1 | `811b45ec5c98`  |
| 3235   | Layout 1 | `811b45ec5c98`  |
| 3229   | Layout 1 | `811b45ec5c98`  |
| 3212   | Layout 1 | `811b45ec5c98`  |
| 3203   | Layout 1 | `811b45ec5c98`  |
| 3193   | Layout 1 | `811b45ec5c98`  |
| 3186   | Layout 1 | `811b45ec5c98`  |
| 3177   | Layout 1 | `811b45ec5c98`  |
| 3169   | Layout 1 | `811b45ec5c98`  |
| 3158   | Layout 1 | `811b45ec5c98`  |
| 3151   | Layout 1 | `811b45ec5c98`  |
| 3144   | Layout 1 | `811b45ec5c98`  |
| 3133   | Layout 1 | `811b45ec5c98`  |
| 3125   | Layout 1 | `811b45ec5c98`  |
| 3118   | Layout 1 | `811b45ec5c98`  |
| 3111   | Layout 1 | `811b45ec5c98`  |
| 3103   | Layout 1 | `811b45ec5c98`  |
| 3095   | Layout 1 | `811b45ec5c98`  |
| 3086   | Layout 1 | `811b45ec5c98`  |
| 3072   | Layout 1 | `811b45ec5c98`  |
| 3062   | Layout 1 | `811b45ec5c98`  |
| 3052   | Layout 1 | `811b45ec5c98`  |
| 3045   | Layout 1 | `811b45ec5c98`  |
| 3037   | Layout 1 | `811b45ec5c98`  |
| 3030   | Layout 1 | `811b45ec5c98`  |
| 3021   | Layout 1 | `811b45ec5c98`  |
| 3012   | Layout 1 | `811b45ec5c98`  |
| 3002   | Layout 1 | `811b45ec5c98`  |
| 2995   | Layout 1 | `811b45ec5c98`  |
| 2987   | Layout 1 | `811b45ec5c98`  |
| 2978   | Layout 1 | `811b45ec5c98`  |
| 2970   | Layout 1 | `811b45ec5c98`  |
| 2959   | Layout 1 | `811b45ec5c98`  |
| 2951   | Layout 1 | `811b45ec5c98`  |
| 2942   | Layout 1 | `811b45ec5c98`  |
| 2935   | Layout 1 | `811b45ec5c98`  |
| 2932   | Layout 1 | `811b45ec5c98`  |
| 2923   | Layout 1 | `811b45ec5c98`  |
| 2919   | Layout 1 | `811b45ec5c98`  |
| 2907   | Layout 1 | `811b45ec5c98`  |
| 2900   | Layout 1 | `811b45ec5c98`  |
| 2891   | Layout 1 | `811b45ec5c98`  |
| 2882   | Layout 1 | `811b45ec5c98`  |
| 2872   | Layout 1 | `811b45ec5c98`  |
| 2863   | Layout 1 | `811b45ec5c98`  |
| 2855   | Layout 1 | `811b45ec5c98`  |
| 2849   | Layout 1 | `811b45ec5c98`  |
| 2844   | Layout 1 | `811b45ec5c98`  |
| 2834   | Layout 1 | `811b45ec5c98`  |
| 2825   | Layout 1 | `811b45ec5c98`  |
| 2819   | Layout 1 | `811b45ec5c98`  |
| 2811   | Layout 1 | `811b45ec5c98`  |
| 2803   | Layout 1 | `811b45ec5c98`  |
| 2794   | Layout 1 | `811b45ec5c98`  |
| 2783   | Layout 1 | `811b45ec5c98`  |
| 2774   | Layout 1 | `811b45ec5c98`  |
| 2765   | Layout 1 | `811b45ec5c98`  |
| 2756   | Layout 1 | `811b45ec5c98`  |
| 2750   | Layout 1 | `811b45ec5c98`  |
| 2743   | Layout 1 | `811b45ec5c98`  |
| 2736   | Layout 1 | `811b45ec5c98`  |
| 2726   | Layout 1 | `811b45ec5c98`  |
| 2717   | Layout 1 | `811b45ec5c98`  |
| 2709   | Layout 1 | `811b45ec5c98`  |
| 2703   | Layout 1 | `811b45ec5c98`  |
| 2695   | Layout 1 | `811b45ec5c98`  |
| 2684   | Layout 1 | `811b45ec5c98`  |
| 2672   | Layout 1 | `811b45ec5c98`  |
| 2665   | Layout 1 | `811b45ec5c98`  |
| 2657   | Layout 1 | `811b45ec5c98`  |
| 2649   | Layout 1 | `811b45ec5c98`  |
| 2644   | Layout 1 | `811b45ec5c98`  |
| 2637   | Layout 1 | `811b45ec5c98`  |
| 2629   | Layout 1 | `811b45ec5c98`  |
| 2619   | Layout 1 | `811b45ec5c98`  |
| 2612   | Layout 1 | `811b45ec5c98`  |
| 2606   | Layout 1 | `811b45ec5c98`  |
| 2602   | Layout 1 | `811b45ec5c98`  |
| 2601   | Layout 1 | `811b45ec5c98`  |
| 2592   | Layout 1 | `811b45ec5c98`  |
| 2583   | Layout 1 | `811b45ec5c98`  |
| 2575   | Layout 1 | `811b45ec5c98`  |
| 2567   | Layout 1 | `811b45ec5c98`  |
| 2560   | Layout 1 | `811b45ec5c98`  |
| 2553   | Layout 1 | `811b45ec5c98`  |
| 2545   | Layout 1 | `811b45ec5c98`  |
| 2538   | Layout 1 | `811b45ec5c98`  |
| 2529   | Layout 1 | `811b45ec5c98`  |
| 2519   | Layout 1 | `811b45ec5c98`  |
| 2513   | Layout 1 | `811b45ec5c98`  |
| 2510   | Layout 1 | `811b45ec5c98`  |
| 2507   | Layout 1 | `811b45ec5c98`  |
| 2503   | Layout 1 | `811b45ec5c98`  |
| 2498   | Layout 1 | `811b45ec5c98`  |
| 2492   | Layout 1 | `811b45ec5c98`  |
| 2487   | Layout 1 | `811b45ec5c98`  |
| 2480   | Layout 1 | `811b45ec5c98`  |
| 2474   | Layout 1 | `811b45ec5c98`  |
| 2468   | Layout 1 | `811b45ec5c98`  |
| 2460   | Layout 1 | `811b45ec5c98`  |
| 2453   | Layout 1 | `811b45ec5c98`  |
| 2444   | Layout 1 | `811b45ec5c98`  |
| 2438   | Layout 1 | `811b45ec5c98`  |
| 2434   | Layout 1 | `811b45ec5c98`  |
| 2429   | Layout 1 | `811b45ec5c98`  |
| 2421   | Layout 1 | `811b45ec5c98`  |
| 2414   | Layout 1 | `811b45ec5c98`  |
| 2407   | Layout 1 | `811b45ec5c98`  |
| 2401   | Layout 1 | `811b45ec5c98`  |
| 2397   | Layout 1 | `811b45ec5c98`  |
| 2393   | Layout 1 | `811b45ec5c98`  |
| 2384   | Layout 1 | `811b45ec5c98`  |
| 2378   | Layout 1 | `811b45ec5c98`  |
| 2372   | Layout 1 | `811b45ec5c98`  |
| 2358   | Layout 1 | `811b45ec5c98`  |
| 2352   | Layout 1 | `811b45ec5c98`  |
| 2347   | Layout 1 | `811b45ec5c98`  |
| 2343   | Layout 1 | `811b45ec5c98`  |
| 2335   | Layout 1 | `811b45ec5c98`  |
| 2327   | Layout 1 | `811b45ec5c98`  |
| 2324   | Layout 1 | `811b45ec5c98`  |
| 2319   | Layout 1 | `811b45ec5c98`  |
| 2313   | Layout 1 | `811b45ec5c98`  |
| 2308   | Layout 1 | `811b45ec5c98`  |
| 2302   | Layout 1 | `811b45ec5c98`  |
| 2295   | Layout 1 | `811b45ec5c98`  |
| 2290   | Layout 1 | `811b45ec5c98`  |
| 2284   | Layout 1 | `811b45ec5c98`  |
| 2276   | Layout 1 | `811b45ec5c98`  |
| 2269   | Layout 1 | `811b45ec5c98`  |
| 2259   | Layout 1 | `811b45ec5c98`  |
| 2250   | Layout 1 | `811b45ec5c98`  |
| 2243   | Layout 1 | `811b45ec5c98`  |
| 2235   | Layout 1 | `811b45ec5c98`  |
| 2229   | Layout 1 | `811b45ec5c98`  |
| 2224   | Layout 1 | `811b45ec5c98`  |
| 2218   | Layout 1 | `811b45ec5c98`  |
| 2215   | Layout 1 | `811b45ec5c98`  |
| 2207   | Layout 1 | `811b45ec5c98`  |
| 2203   | Layout 1 | `811b45ec5c98`  |
| 2196   | Layout 1 | `811b45ec5c98`  |
| 2192   | Layout 1 | `811b45ec5c98`  |
| 2189   | Layout 1 | `811b45ec5c98`  |
| 2183   | Layout 1 | `811b45ec5c98`  |
| 2179   | Layout 1 | `811b45ec5c98`  |
| 2171   | Layout 1 | `811b45ec5c98`  |
| 2163   | Layout 1 | `811b45ec5c98`  |
| 2156   | Layout 1 | `811b45ec5c98`  |
| 2151   | Layout 1 | `811b45ec5c98`  |
| 2147   | Layout 1 | `811b45ec5c98`  |
| 2142   | Layout 1 | `811b45ec5c98`  |
| 2138   | Layout 1 | `811b45ec5c98`  |
| 2134   | Layout 1 | `811b45ec5c98`  |
| 2130   | Layout 1 | `811b45ec5c98`  |
| 2122   | Layout 1 | `811b45ec5c98`  |
| 2107   | Layout 1 | `811b45ec5c98`  |
| 2098   | Layout 1 | `811b45ec5c98`  |
| 2089   | Layout 1 | `811b45ec5c98`  |
| 2081   | Layout 1 | `811b45ec5c98`  |
| 2073   | Layout 1 | `811b45ec5c98`  |
| 2067   | Layout 1 | `811b45ec5c98`  |
| 2063   | Layout 1 | `811b45ec5c98`  |
| 2059   | Layout 1 | `811b45ec5c98`  |
| 2052   | Layout 1 | `811b45ec5c98`  |
| 2044   | Layout 1 | `811b45ec5c98`  |
| 2039   | Layout 1 | `811b45ec5c98`  |
| 2032   | Layout 1 | `811b45ec5c98`  |
| 2025   | Layout 1 | `811b45ec5c98`  |
| 2011   | Layout 1 | `811b45ec5c98`  |
| 2005   | Layout 1 | `811b45ec5c98`  |
| 2000   | Layout 1 | `811b45ec5c98`  |
| 1996   | Layout 1 | `811b45ec5c98`  |
| 1991   | Layout 1 | `811b45ec5c98`  |
| 1985   | Layout 1 | `811b45ec5c98`  |
| 1980   | Layout 1 | `811b45ec5c98`  |
| 1969   | Layout 1 | `811b45ec5c98`  |
| 1964   | Layout 1 | `811b45ec5c98`  |
| 1958   | Layout 1 | `811b45ec5c98`  |
| 1950   | Layout 1 | `811b45ec5c98`  |
| 1945   | Layout 1 | `811b45ec5c98`  |
| 1937   | Layout 1 | `811b45ec5c98`  |
| 1933   | Layout 1 | `811b45ec5c98`  |
| 1927   | No file  | `811b45ec5c98`  |
| 1921   | No file  | `811b45ec5c98`  |
| 1914   | No file  | `811b45ec5c98`  |
| 1908   | No file  | `811b45ec5c98`  |
| 1897   | No file  | `811b45ec5c98`  |
| 1892   | No file  | `811b45ec5c98`  |
| 1886   | No file  | `811b45ec5c98`  |
| 1881   | No file  | `811b45ec5c98`  |
| 1871   | No file  | `811b45ec5c98`  |
| 1866   | No file  | `811b45ec5c98`  |
| 1862   | No file  | `811b45ec5c98`  |
| 1854   | No file  | `811b45ec5c98`  |
| 1846   | No file  | `811b45ec5c98`  |
| 1838   | No file  | `811b45ec5c98`  |
| 1832   | No file  | `811b45ec5c98`  |
| 1826   | No file  | `811b45ec5c98`  |
| 1822   | No file  | `811b45ec5c98`  |
| 1818   | No file  | `811b45ec5c98`  |
| 1804   | No file  | `811b45ec5c98`  |
| 1794   | No file  | `811b45ec5c98`  |
| 1790   | No file  | `811b45ec5c98`  |
| 1784   | No file  | `811b45ec5c98`  |
| 1774   | No file  | `811b45ec5c98`  |
| 1771   | No file  | `811b45ec5c98`  |
| 1762   | No file  | `811b45ec5c98`  |
| 1759   | No file  | `811b45ec5c98`  |
| 1754   | No file  | `811b45ec5c98`  |
| 1749   | No file  | `811b45ec5c98`  |
| 1743   | No file  | `811b45ec5c98`  |
| 1737   | No file  | `811b45ec5c98`  |
| 1731   | No file  | `811b45ec5c98`  |
| 1725   | No file  | `811b45ec5c98`  |
| 1717   | No file  | `811b45ec5c98`  |
| 1710   | No file  | `811b45ec5c98`  |
| 1704   | No file  | `811b45ec5c98`  |
| 1698   | No file  | `811b45ec5c98`  |
| 1690   | No file  | `811b45ec5c98`  |
| 1685   | No file  | `811b45ec5c98`  |
| 1680   | No file  | `811b45ec5c98`  |
| 1674   | No file  | `811b45ec5c98`  |
| 1668   | No file  | `811b45ec5c98`  |
| 1659   | No file  | `811b45ec5c98`  |
| 1649   | No file  | `811b45ec5c98`  |
| 1642   | No file  | `811b45ec5c98`  |
| 1636   | No file  | `811b45ec5c98`  |
| 1628   | No file  | `811b45ec5c98`  |
| 1622   | No file  | `811b45ec5c98`  |
| 1614   | No file  | `811b45ec5c98`  |
| 1608   | No file  | `811b45ec5c98`  |
| 1602   | No file  | `811b45ec5c98`  |
| 1598   | No file  | `811b45ec5c98`  |
| 1594   | No file  | `811b45ec5c98`  |
| 1590   | No file  | `811b45ec5c98`  |
| 1587   | No file  | `811b45ec5c98`  |
| 1584   | No file  | `811b45ec5c98`  |
| 1579   | No file  | `811b45ec5c98`  |
| 1572   | No file  | `811b45ec5c98`  |
| 1565   | No file  | `811b45ec5c98`  |
| 1559   | No file  | `811b45ec5c98`  |
| 1554   | No file  | `811b45ec5c98`  |
| 1547   | No file  | `811b45ec5c98`  |
| 1537   | No file  | `811b45ec5c98`  |
| 1529   | No file  | `811b45ec5c98`  |
| 1524   | No file  | `811b45ec5c98`  |
| 1519   | No file  | `811b45ec5c98`  |
| 1509   | No file  | `811b45ec5c98`  |
| 1506   | No file  | `811b45ec5c98`  |
| 1504   | No file  | `811b45ec5c98`  |
| 1500   | No file  | `811b45ec5c98`  |
| 1493   | No file  | `811b45ec5c98`  |
| 1489   | No file  | `811b45ec5c98`  |
| 1485   | No file  | `811b45ec5c98`  |
| 1481   | No file  | `811b45ec5c98`  |
| 1474   | No file  | `811b45ec5c98`  |
| 1466   | No file  | `811b45ec5c98`  |
| 1462   | No file  | `811b45ec5c98`  |
| 1459   | No file  | `811b45ec5c98`  |
| 1453   | No file  | `811b45ec5c98`  |
| 1450   | No file  | `811b45ec5c98`  |
| 1445   | No file  | `811b45ec5c98`  |
| 1439   | No file  | `811b45ec5c98`  |
| 1433   | No file  | `811b45ec5c98`  |
| 1430   | No file  | `811b45ec5c98`  |
| 1426   | No file  | `811b45ec5c98`  |
| 1421   | No file  | `811b45ec5c98`  |
| 1417   | No file  | `811b45ec5c98`  |
| 1416   | No file  | `811b45ec5c98`  |
| 1409   | No file  | `811b45ec5c98`  |
| 1405   | No file  | `811b45ec5c98`  |
| 1401   | No file  | `811b45ec5c98`  |
| 1396   | No file  | `811b45ec5c98`  |
| 1391   | No file  | `811b45ec5c98`  |
| 1390   | No file  | `811b45ec5c98`  |
| 1386   | No file  | `811b45ec5c98`  |
| 1381   | No file  | `811b45ec5c98`  |
| 1379   | No file  | `811b45ec5c98`  |
| 1372   | No file  | `811b45ec5c98`  |
| 1366   | No file  | `811b45ec5c98`  |
| 1364   | No file  | `811b45ec5c98`  |
| 1363   | No file  | `811b45ec5c98`  |
| 1360   | No file  | `811b45ec5c98`  |
| 1358   | No file  | `811b45ec5c98`  |
| 1355   | No file  | `811b45ec5c98`  |
| 1351   | No file  | `811b45ec5c98`  |
| 1348   | No file  | `811b45ec5c98`  |
| 1346   | No file  | `811b45ec5c98`  |
| 1341   | No file  | `811b45ec5c98`  |
| 1340   | No file  | `811b45ec5c98`  |
| 1338   | No file  | `811b45ec5c98`  |
| 1335   | No file  | `811b45ec5c98`  |
| 1333   | No file  | `811b45ec5c98`  |
| 1329   | No file  | `811b45ec5c98`  |
| 1327   | No file  | `811b45ec5c98`  |
| 1324   | No file  | `811b45ec5c98`  |
| 1321   | No file  | `811b45ec5c98`  |
| 1319   | No file  | `811b45ec5c98`  |
| 1318   | No file  | `811b45ec5c98`  |
| 1316   | No file  | `811b45ec5c98`  |
| 1313   | No file  | `811b45ec5c98`  |
| 1311   | No file  | `811b45ec5c98`  |
| 1309   | No file  | `811b45ec5c98`  |
| 1304   | No file  | `811b45ec5c98`  |
| 1292   | No file  | `811b45ec5c98`  |
| 1286   | No file  | `811b45ec5c98`  |
| 1280   | No file  | `811b45ec5c98`  |
| 1276   | No file  | `811b45ec5c98`  |
| 1267   | No file  | `811b45ec5c98`  |
| 1261   | No file  | `811b45ec5c98`  |
| 1256   | No file  | `811b45ec5c98`  |
| 1250   | No file  | `811b45ec5c98`  |
| 1246   | No file  | `811b45ec5c98`  |
| 1239   | No file  | `811b45ec5c98`  |
| 1230   | No file  | `811b45ec5c98`  |
| 1226   | No file  | `811b45ec5c98`  |
| 1220   | No file  | `811b45ec5c98`  |
| 1217   | No file  | `811b45ec5c98`  |
| 1211   | No file  | `811b45ec5c98`  |
| 1210   | No file  | `811b45ec5c98`  |
| 1208   | No file  | `811b45ec5c98`  |
| 1203   | No file  | `811b45ec5c98`  |
| 1197   | No file  | `811b45ec5c98`  |
| 1194   | No file  | `811b45ec5c98`  |
| 1192   | No file  | `811b45ec5c98`  |
| 1187   | No file  | `811b45ec5c98`  |
| 1183   | No file  | `811b45ec5c98`  |
| 1177   | No file  | `811b45ec5c98`  |
| 1173   | No file  | `811b45ec5c98`  |
| 1167   | No file  | `811b45ec5c98`  |
| 1164   | No file  | `811b45ec5c98`  |
| 1156   | No file  | `811b45ec5c98`  |
| 1149   | No file  | `811b45ec5c98`  |
| 1144   | No file  | `811b45ec5c98`  |
| 1137   | No file  | `811b45ec5c98`  |
| 1132   | No file  | `811b45ec5c98`  |
| 1127   | No file  | `811b45ec5c98`  |
| 1122   | No file  | `811b45ec5c98`  |
| 1118   | No file  | `811b45ec5c98`  |
| 1114   | No file  | `811b45ec5c98`  |
| 1109   | No file  | `811b45ec5c98`  |
| 1102   | No file  | `811b45ec5c98`  |
| 1096   | No file  | `811b45ec5c98`  |
| 1088   | No file  | `811b45ec5c98`  |
| 1081   | No file  | `811b45ec5c98`  |
| 1076   | No file  | `811b45ec5c98`  |
| 1069   | No file  | `811b45ec5c98`  |
| 1064   | No file  | `811b45ec5c98`  |
| 1058   | No file  | `811b45ec5c98`  |
| 1051   | No file  | `811b45ec5c98`  |
| 1044   | No file  | `811b45ec5c98`  |
| 1036   | No file  | `811b45ec5c98`  |
| 1026   | No file  | `811b45ec5c98`  |
| 1016   | No file  | `811b45ec5c98`  |
| 1009   | No file  | `811b45ec5c98`  |
| 1005   | No file  | `811b45ec5c98`  |
| 1000   | No file  | `811b45ec5c98`  |
| 998    | No file  | `811b45ec5c98`  |
| 990    | No file  | `811b45ec5c98`  |
| 979    | No file  | `811b45ec5c98`  |
| 972    | No file  | `811b45ec5c98`  |
| 963    | No file  | `811b45ec5c98`  |
| 955    | No file  | `811b45ec5c98`  |
| 946    | No file  | `811b45ec5c98`  |
| 938    | No file  | `811b45ec5c98`  |
| 927    | No file  | `811b45ec5c98`  |
| 911    | No file  | `811b45ec5c98`  |
| 904    | No file  | `811b45ec5c98`  |
| 899    | No file  | `811b45ec5c98`  |
| 894    | No file  | `811b45ec5c98`  |
| 885    | No file  | `811b45ec5c98`  |
| 879    | No file  | `811b45ec5c98`  |
| 872    | No file  | `811b45ec5c98`  |
| 864    | No file  | `811b45ec5c98`  |
| 855    | No file  | `811b45ec5c98`  |
| 853    | No file  | `811b45ec5c98`  |
| 845    | No file  | `811b45ec5c98`  |
| 837    | No file  | `811b45ec5c98`  |
| 829    | No file  | `811b45ec5c98`  |
| 822    | No file  | `811b45ec5c98`  |
| 814    | No file  | `811b45ec5c98`  |
| 805    | No file  | `811b45ec5c98`  |
| 794    | No file  | `811b45ec5c98`  |
| 787    | No file  | `811b45ec5c98`  |
| 780    | No file  | `811b45ec5c98`  |
| 771    | No file  | `811b45ec5c98`  |
| 760    | No file  | `811b45ec5c98`  |
| 748    | No file  | `811b45ec5c98`  |
| 741    | No file  | `811b45ec5c98`  |
| 736    | No file  | `811b45ec5c98`  |
| 731    | No file  | `811b45ec5c98`  |
| 723    | No file  | `811b45ec5c98`  |
| 711    | No file  | `811b45ec5c98`  |
| 707    | No file  | `811b45ec5c98`  |
| 697    | No file  | `811b45ec5c98`  |
| 689    | No file  | `811b45ec5c98`  |
| 683    | No file  | `811b45ec5c98`  |
| 678    | No file  | `811b45ec5c98`  |
| 670    | No file  | `811b45ec5c98`  |
| 661    | No file  | `811b45ec5c98`  |
| 656    | No file  | `811b45ec5c98`  |
| 652    | No file  | `811b45ec5c98`  |
| 643    | No file  | `811b45ec5c98`  |
| 637    | No file  | `811b45ec5c98`  |
| 630    | No file  | `811b45ec5c98`  |
| 627    | No file  | `811b45ec5c98`  |
| 621    | No file  | `811b45ec5c98`  |
| 617    | No file  | `811b45ec5c98`  |
| 615    | No file  | `811b45ec5c98`  |
| 606    | No file  | `811b45ec5c98`  |
| 599    | No file  | `811b45ec5c98`  |
| 592    | No file  | `811b45ec5c98`  |
| 586    | No file  | `811b45ec5c98`  |
| 577    | No file  | `811b45ec5c98`  |
| 569    | No file  | `811b45ec5c98`  |
| 561    | No file  | `811b45ec5c98`  |
| 554    | No file  | `811b45ec5c98`  |
| 542    | No file  | `811b45ec5c98`  |
| 532    | No file  | `811b45ec5c98`  |
| 531    | No file  | `811b45ec5c98`  |
| 526    | No file  | `811b45ec5c98`  |
| 521    | No file  | `811b45ec5c98`  |
| 517    | No file  | `811b45ec5c98`  |
| 510    | No file  | `811b45ec5c98`  |
| 508    | No file  | `811b45ec5c98`  |
| 504    | No file  | `811b45ec5c98`  |
| 497    | No file  | `811b45ec5c98`  |
| 491    | No file  | `811b45ec5c98`  |
| 485    | No file  | `811b45ec5c98`  |
| 478    | No file  | `811b45ec5c98`  |
| 472    | No file  | `811b45ec5c98`  |
| 466    | No file  | `811b45ec5c98`  |
| 457    | No file  | `811b45ec5c98`  |
| 452    | No file  | `811b45ec5c98`  |
| 449    | No file  | `811b45ec5c98`  |
| 435    | No file  | `811b45ec5c98`  |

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

| Offset  | Type | Field            | Notes                                                        |
| ------- | ---- | ---------------- | ------------------------------------------------------------ |
| `+0x00` | u32  | unknown_00       | `0` to `31`, a different value on each row (client 3482)     |
| `+0x04` | u32  | weather_name_ref | String table index of the preset's GAME sheet name key       |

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

| Preset | `unknown_00` | `weather_name_ref` string               | English                |
| ------ | ------------ | --------------------------------------- | ---------------------- |
| 0      | `0`          | `LUA_PHOTOMODE_WEATHER_DEFAULT`         | Town (Current)         |
| 1      | `1`          | `LUA_PHOTOMODE_WEATHER_CLOUDY`          | Town (Fog)             |
| 2      | `3`          | `LUA_PHOTOMODE_WEATHER_VALENCIA`        | Land of the Sun        |
| 3      | `4`          | `LUA_PHOTOMODE_WEATHER_VALENCIA_SAND`   | Great Desert           |
| 4      | `12`         | `LUA_PHOTOMODE_WEATHER_KAMASILVIA_POLY` | Ethereal Forest        |
| 5      | `13`         | `LUA_PHOTOMODE_WEATHER_KAMASILVIA_TREE` | Loopy Tree Forest      |
| 6      | `16`         | `LUA_PHOTOMODE_WEATHER_DRIGAN`          | Swamp Ruins            |
| 7      | `22`         | `LUA_PHOTOMODE_WEATHER_VEDIRTOWN`       | Ancient Kingdom        |
| 8      | `21`         | `LUA_PHOTOMODE_WEATHER_VEDIRFOREST`     | Thornwood Forest       |
| 9      | `23`         | `LUA_PHOTOMODE_WEATHER_SNOW`            | Everfrost              |
| 10     | `26`         | `LUA_PHOTOMODE_WEATHER_ATORAXION`       | Secret Fortress        |
| 11     | `17`         | `LUA_PHOTOMODE_WEATHER_DEEPSEA`         | Underwater Ruins       |
| 12     | `29`         | `LUA_PHOTOMODE_WEATHER_HADUM_SERENDIA`  | Foggy Sky              |
| 13     | `31`         | `LUA_PHOTOMODE_WEATHER_HADUM_CALPHEON`  | Crimson End            |
| 14     | `30`         | `LUA_PHOTOMODE_WEATHER_LOCALWAR`        | Battlefield of Shadows |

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

The file is not in client 1784, and a private server's
`DataSheets.bexcel` on client 1784 has no sheet with `Photo` in its name.
`weather_name_ref` follows the `weatherName` argument of
`FromClient_SetPhotoModeWeatherPresetIndex`, which the window passes to
`PAGetString(Defines.StringSheet_GAME, weatherName)`; every string of the
file is such a key. `unknown_region_keys` is named for what its values are,
all 29 of them `regioninfo.bss` region keys on client 3537; what the client
does with the list is open.

## Notes

- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/ui_tables.py`, under both
  file names: one row per preset with its position, the name key and its
  LOC text. It reads a file with the layout whose clients cover the loaded
  client first, then the other. `unknown_00` and `unknown_region_keys` get
  no column.

## Open Questions

### What unknown_00 Is

Every `unknown_00` value of client 3482 has a weather colour table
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
