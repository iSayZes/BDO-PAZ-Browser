# `midiinstrument.bss` Format

## Purpose

The instruments of the music composer and the instrument play: per
instrument its Wwise bank and event, the in-game name key, the
articulations it can play, the start, end and loop actions of the playing
character, the composer tab it sits on and whether every player owns it.
The composer Lua (`panel_window_selectinstruments_all_1.luac`,
`panel_window_myinstruments_all_1.luac`) reads it through
`Toclient_MidiInstrumentTrackCount()`, `Toclient_getInstrumentByIndex()`,
`ToClient_getAdvancedTypeByIndex()` and
`ToClient_getInstrumentIsOpenedByIndex()`.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                 | Bytes | Records | Row bytes               |
| ------ | -------------- | -------------------- | ----- | ------- | ----------------------- |
| 4      | 1846 and later | `midiinstrument.bss` | 5,242 | 38 Row  | 56 to 69, 63 on average |
| 3      | 1547 to 1838   | `midiinstrument.bss` | 1,833 | 15 Row  | 53 to 61, 55 on average |
| 2      | 1504 to 1537   | `midiinstrument.bss` | 974   | 8 Row   | 52 to 53, 52 on average |
| 1      | 1409 to 1500   | `midiinstrument.bss` | 887   | 8 Row   | 47 to 48, 47 on average |

| Layout | File                 | Known            | Unknown    |
| ------ | -------------------- | ---------------- | ---------- |
| 4      | `midiinstrument.bss` | 5,242 B (100.0%) | 0 B (0.0%) |
| 3      | `midiinstrument.bss` | 1,833 B (100.0%) | 0 B (0.0%) |
| 2      | `midiinstrument.bss` | 974 B (100.0%)   | 0 B (0.0%) |
| 1      | `midiinstrument.bss` | 887 B (100.0%)   | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 4             | `934d6f8e649f`  |
| 3561   | Layout 4             | `934d6f8e649f`  |
| 3537   | Layout 4             | `934d6f8e649f`  |
| 3483   | Layout 4             | `934d6f8e649f`  |
| 3482   | Layout 4             | `934d6f8e649f`  |
| 3474   | Layout 4             | `934d6f8e649f`  |
| 3473   | Layout 4             | `934d6f8e649f`  |
| 3464   | Layout 4             | `934d6f8e649f`  |
| 3458   | Layout 4             | `934d6f8e649f`  |
| 3454   | Layout 4             | `934d6f8e649f`  |
| 3444   | Layout 4             | `934d6f8e649f`  |
| 3435   | Layout 4             | `934d6f8e649f`  |
| 3426   | Layout 4             | `934d6f8e649f`  |
| 3418   | Layout 4             | `934d6f8e649f`  |
| 3412   | Layout 4             | `934d6f8e649f`  |
| 3402   | Layout 4             | `934d6f8e649f`  |
| 3396   | Layout 4             | `934d6f8e649f`  |
| 3387   | Layout 4             | `934d6f8e649f`  |
| 3381   | Layout 4             | `934d6f8e649f`  |
| 3373   | Layout 4             | `934d6f8e649f`  |
| 3364   | Layout 4             | `934d6f8e649f`  |
| 3356   | Layout 4             | `934d6f8e649f`  |
| 3349   | Layout 4             | `934d6f8e649f`  |
| 3342   | Layout 4             | `934d6f8e649f`  |
| 3335   | Layout 4             | `934d6f8e649f`  |
| 3326   | Layout 4             | `934d6f8e649f`  |
| 3321   | Layout 4             | `934d6f8e649f`  |
| 3314   | Layout 4             | `934d6f8e649f`  |
| 3303   | Layout 4             | `934d6f8e649f`  |
| 3302   | Layout 4             | `934d6f8e649f`  |
| 3293   | Layout 4             | `934d6f8e649f`  |
| 3283   | Layout 4             | `934d6f8e649f`  |
| 3275   | Layout 4             | `934d6f8e649f`  |
| 3267   | Layout 4             | `934d6f8e649f`  |
| 3258   | Layout 4             | `934d6f8e649f`  |
| 3251   | Layout 4             | `934d6f8e649f`  |
| 3242   | Layout 4             | `934d6f8e649f`  |
| 3235   | Layout 4             | `934d6f8e649f`  |
| 3229   | Layout 4             | `934d6f8e649f`  |
| 3212   | Layout 4             | `934d6f8e649f`  |
| 3203   | Layout 4             | `934d6f8e649f`  |
| 3193   | Layout 4             | `934d6f8e649f`  |
| 3186   | Layout 4             | `934d6f8e649f`  |
| 3177   | Layout 4             | `934d6f8e649f`  |
| 3169   | Layout 4             | `934d6f8e649f`  |
| 3158   | Layout 4             | `934d6f8e649f`  |
| 3151   | Layout 4             | `934d6f8e649f`  |
| 3144   | Layout 4             | `934d6f8e649f`  |
| 3133   | Layout 4             | `934d6f8e649f`  |
| 3125   | Layout 4             | `934d6f8e649f`  |
| 3118   | Layout 4             | `934d6f8e649f`  |
| 3111   | Layout 4             | `934d6f8e649f`  |
| 3103   | Layout 4             | `934d6f8e649f`  |
| 3095   | Layout 4             | `934d6f8e649f`  |
| 3086   | Layout 4             | `934d6f8e649f`  |
| 3072   | Layout 4             | `934d6f8e649f`  |
| 3062   | Layout 4             | `934d6f8e649f`  |
| 3052   | Layout 4             | `934d6f8e649f`  |
| 3045   | Layout 4             | `934d6f8e649f`  |
| 3037   | Layout 4             | `934d6f8e649f`  |
| 3030   | Layout 4             | `934d6f8e649f`  |
| 3021   | Layout 4             | `934d6f8e649f`  |
| 3012   | Layout 4             | `934d6f8e649f`  |
| 3002   | Layout 4             | `934d6f8e649f`  |
| 2995   | Layout 4             | `934d6f8e649f`  |
| 2987   | Layout 4             | `934d6f8e649f`  |
| 2978   | Layout 4             | `934d6f8e649f`  |
| 2970   | Layout 4             | `934d6f8e649f`  |
| 2959   | Layout 4             | `934d6f8e649f`  |
| 2951   | Layout 4             | `934d6f8e649f`  |
| 2942   | Layout 4             | `934d6f8e649f`  |
| 2935   | Layout 4             | `934d6f8e649f`  |
| 2932   | Layout 4             | `934d6f8e649f`  |
| 2923   | Layout 4             | `934d6f8e649f`  |
| 2919   | Layout 4             | `934d6f8e649f`  |
| 2907   | Layout 4             | `934d6f8e649f`  |
| 2900   | Layout 4             | `934d6f8e649f`  |
| 2891   | Layout 4             | `934d6f8e649f`  |
| 2882   | Layout 4             | `934d6f8e649f`  |
| 2872   | Layout 4             | `934d6f8e649f`  |
| 2863   | Layout 4             | `934d6f8e649f`  |
| 2855   | Layout 4             | `934d6f8e649f`  |
| 2849   | Layout 4             | `934d6f8e649f`  |
| 2844   | Layout 4             | `934d6f8e649f`  |
| 2834   | Layout 4             | `934d6f8e649f`  |
| 2825   | Layout 4             | `934d6f8e649f`  |
| 2819   | Layout 4             | `934d6f8e649f`  |
| 2811   | Layout 4             | `934d6f8e649f`  |
| 2803   | Layout 4             | `934d6f8e649f`  |
| 2794   | Layout 4             | `934d6f8e649f`  |
| 2783   | Layout 4             | `934d6f8e649f`  |
| 2774   | Layout 4             | `934d6f8e649f`  |
| 2765   | Layout 4             | `934d6f8e649f`  |
| 2756   | Layout 4             | `934d6f8e649f`  |
| 2750   | Layout 4             | `934d6f8e649f`  |
| 2743   | Layout 4             | `934d6f8e649f`  |
| 2736   | Layout 4             | `934d6f8e649f`  |
| 2726   | Layout 4             | `934d6f8e649f`  |
| 2717   | Layout 4             | `934d6f8e649f`  |
| 2709   | Layout 4             | `934d6f8e649f`  |
| 2703   | Layout 4             | `934d6f8e649f`  |
| 2695   | Layout 4             | `934d6f8e649f`  |
| 2684   | Layout 4             | `934d6f8e649f`  |
| 2672   | Layout 4             | `934d6f8e649f`  |
| 2665   | Layout 4             | `934d6f8e649f`  |
| 2657   | Layout 4             | `934d6f8e649f`  |
| 2649   | Layout 4             | `934d6f8e649f`  |
| 2644   | Layout 4             | `934d6f8e649f`  |
| 2637   | Layout 4             | `934d6f8e649f`  |
| 2629   | Layout 4             | `934d6f8e649f`  |
| 2619   | Layout 4             | `934d6f8e649f`  |
| 2612   | Layout 4             | `934d6f8e649f`  |
| 2606   | Layout 4             | `934d6f8e649f`  |
| 2602   | Layout 4             | `934d6f8e649f`  |
| 2601   | Layout 4             | `934d6f8e649f`  |
| 2592   | Layout 4             | `934d6f8e649f`  |
| 2583   | Layout 4             | `934d6f8e649f`  |
| 2575   | Layout 4             | `934d6f8e649f`  |
| 2567   | Layout 4             | `934d6f8e649f`  |
| 2560   | Layout 4             | `934d6f8e649f`  |
| 2553   | Layout 4             | `934d6f8e649f`  |
| 2545   | Layout 4             | `934d6f8e649f`  |
| 2538   | Layout 4             | `934d6f8e649f`  |
| 2529   | Layout 4             | `934d6f8e649f`  |
| 2519   | Layout 4             | `934d6f8e649f`  |
| 2513   | Layout 4             | `934d6f8e649f`  |
| 2510   | Layout 4             | `934d6f8e649f`  |
| 2507   | Layout 4             | `934d6f8e649f`  |
| 2503   | Layout 4             | `934d6f8e649f`  |
| 2498   | Layout 4             | `934d6f8e649f`  |
| 2492   | Layout 4             | `934d6f8e649f`  |
| 2487   | Layout 4             | `934d6f8e649f`  |
| 2480   | Layout 4             | `934d6f8e649f`  |
| 2474   | Layout 4             | `934d6f8e649f`  |
| 2468   | Layout 4             | `934d6f8e649f`  |
| 2460   | Layout 4             | `934d6f8e649f`  |
| 2453   | Layout 4             | `934d6f8e649f`  |
| 2444   | Layout 4             | `934d6f8e649f`  |
| 2438   | Layout 4             | `934d6f8e649f`  |
| 2434   | Layout 4             | `934d6f8e649f`  |
| 2429   | Layout 4             | `934d6f8e649f`  |
| 2421   | Layout 4             | `934d6f8e649f`  |
| 2414   | Layout 4             | `934d6f8e649f`  |
| 2407   | Layout 4             | `934d6f8e649f`  |
| 2401   | Layout 4             | `934d6f8e649f`  |
| 2397   | Layout 4             | `934d6f8e649f`  |
| 2393   | Layout 4             | `934d6f8e649f`  |
| 2384   | Layout 4             | `934d6f8e649f`  |
| 2378   | Layout 4             | `934d6f8e649f`  |
| 2372   | Layout 4             | `934d6f8e649f`  |
| 2358   | Layout 4             | `934d6f8e649f`  |
| 2352   | Layout 4             | `934d6f8e649f`  |
| 2347   | Layout 4             | `934d6f8e649f`  |
| 2343   | Layout 4             | `934d6f8e649f`  |
| 2335   | Layout 4             | `934d6f8e649f`  |
| 2327   | Layout 4             | `934d6f8e649f`  |
| 2324   | Layout 4             | `934d6f8e649f`  |
| 2319   | Layout 4             | `934d6f8e649f`  |
| 2313   | Layout 4             | `934d6f8e649f`  |
| 2308   | Layout 4             | `934d6f8e649f`  |
| 2302   | Layout 4             | `934d6f8e649f`  |
| 2295   | Layout 4             | `934d6f8e649f`  |
| 2290   | Layout 4             | `934d6f8e649f`  |
| 2284   | Layout 4             | `934d6f8e649f`  |
| 2276   | Layout 4             | `934d6f8e649f`  |
| 2269   | Layout 4             | `934d6f8e649f`  |
| 2259   | Layout 4             | `934d6f8e649f`  |
| 2250   | Layout 4             | `934d6f8e649f`  |
| 2243   | Layout 4             | `934d6f8e649f`  |
| 2235   | Layout 4             | `934d6f8e649f`  |
| 2229   | Layout 4             | `934d6f8e649f`  |
| 2224   | Layout 4             | `934d6f8e649f`  |
| 2218   | Layout 4             | `934d6f8e649f`  |
| 2215   | Layout 4             | `934d6f8e649f`  |
| 2207   | Layout 4             | `934d6f8e649f`  |
| 2203   | Layout 4             | `934d6f8e649f`  |
| 2196   | Layout 4             | `934d6f8e649f`  |
| 2192   | Layout 4             | `934d6f8e649f`  |
| 2189   | Layout 4             | `934d6f8e649f`  |
| 2183   | Layout 4             | `934d6f8e649f`  |
| 2179   | Layout 4             | `934d6f8e649f`  |
| 2171   | Layout 4             | `934d6f8e649f`  |
| 2163   | Layout 4             | `934d6f8e649f`  |
| 2156   | Layout 4             | `934d6f8e649f`  |
| 2151   | Layout 4             | `934d6f8e649f`  |
| 2147   | Layout 4             | `934d6f8e649f`  |
| 2142   | Layout 4             | `934d6f8e649f`  |
| 2138   | Layout 4             | `934d6f8e649f`  |
| 2134   | Layout 4             | `934d6f8e649f`  |
| 2130   | Layout 4             | `934d6f8e649f`  |
| 2122   | Layout 4             | `934d6f8e649f`  |
| 2107   | Layout 4             | `934d6f8e649f`  |
| 2098   | Layout 4             | `934d6f8e649f`  |
| 2089   | Layout 4             | `934d6f8e649f`  |
| 2081   | Layout 4             | `934d6f8e649f`  |
| 2073   | Layout 4             | `934d6f8e649f`  |
| 2067   | Layout 4             | `934d6f8e649f`  |
| 2063   | Layout 4             | `934d6f8e649f`  |
| 2059   | Layout 4             | `934d6f8e649f`  |
| 2052   | Layout 4             | `934d6f8e649f`  |
| 2044   | Layout 4             | `934d6f8e649f`  |
| 2039   | Layout 4             | `934d6f8e649f`  |
| 2032   | Layout 4             | `934d6f8e649f`  |
| 2025   | Layout 4             | `934d6f8e649f`  |
| 2011   | Layout 4             | `934d6f8e649f`  |
| 2005   | Layout 4             | `934d6f8e649f`  |
| 2000   | Layout 4             | `934d6f8e649f`  |
| 1996   | Layout 4             | `934d6f8e649f`  |
| 1991   | Layout 4             | `934d6f8e649f`  |
| 1985   | Layout 4             | `934d6f8e649f`  |
| 1980   | Layout 4             | `934d6f8e649f`  |
| 1969   | Layout 4             | `934d6f8e649f`  |
| 1964   | Layout 4             | `934d6f8e649f`  |
| 1958   | Layout 4             | `934d6f8e649f`  |
| 1950   | Layout 4             | `934d6f8e649f`  |
| 1945   | Layout 4             | `934d6f8e649f`  |
| 1937   | Layout 4             | `934d6f8e649f`  |
| 1933   | Layout 4             | `934d6f8e649f`  |
| 1927   | Layout 4             | `934d6f8e649f`  |
| 1921   | Layout 4             | `934d6f8e649f`  |
| 1914   | Layout 4             | `934d6f8e649f`  |
| 1908   | Layout 4             | `934d6f8e649f`  |
| 1897   | Layout 4             | `934d6f8e649f`  |
| 1892   | Layout 4             | `934d6f8e649f`  |
| 1886   | Layout 4             | `934d6f8e649f`  |
| 1881   | Layout 4             | `934d6f8e649f`  |
| 1871   | Layout 4             | `934d6f8e649f`  |
| 1866   | Layout 4             | `934d6f8e649f`  |
| 1862   | Layout 4             | `934d6f8e649f`  |
| 1854   | Layout 4             | `934d6f8e649f`  |
| 1846   | Layout 4             | `934d6f8e649f`  |
| 1838   | Layout 3             | `934d6f8e649f`  |
| 1832   | Layout 3             | `934d6f8e649f`  |
| 1826   | Layout 3             | `934d6f8e649f`  |
| 1822   | Layout 3             | `934d6f8e649f`  |
| 1818   | Layout 3             | `934d6f8e649f`  |
| 1804   | Layout 3             | `934d6f8e649f`  |
| 1794   | Layout 3             | `934d6f8e649f`  |
| 1790   | Layout 3             | `934d6f8e649f`  |
| 1784   | Layout 3             | `934d6f8e649f`  |
| 1774   | Layout 3             | `934d6f8e649f`  |
| 1771   | Layout 3             | `934d6f8e649f`  |
| 1762   | Layout 3             | `934d6f8e649f`  |
| 1759   | Layout 3             | `934d6f8e649f`  |
| 1754   | Layout 3             | `934d6f8e649f`  |
| 1749   | Layout 3             | `934d6f8e649f`  |
| 1743   | Layout 3             | `934d6f8e649f`  |
| 1737   | Layout 3             | `934d6f8e649f`  |
| 1731   | Layout 3             | `934d6f8e649f`  |
| 1725   | Layout 3             | `934d6f8e649f`  |
| 1717   | Layout 3             | `934d6f8e649f`  |
| 1710   | Layout 3             | `934d6f8e649f`  |
| 1704   | Layout 3             | `934d6f8e649f`  |
| 1698   | Layout 3             | `934d6f8e649f`  |
| 1690   | Layout 3             | `934d6f8e649f`  |
| 1685   | Layout 3             | `934d6f8e649f`  |
| 1680   | Layout 3             | `934d6f8e649f`  |
| 1674   | Layout 3             | `934d6f8e649f`  |
| 1668   | Layout 3             | `934d6f8e649f`  |
| 1659   | Layout 3             | `934d6f8e649f`  |
| 1649   | Layout 3             | `934d6f8e649f`  |
| 1642   | Layout 3             | `934d6f8e649f`  |
| 1636   | Layout 3             | `934d6f8e649f`  |
| 1628   | Layout 3             | `934d6f8e649f`  |
| 1622   | Layout 3             | `934d6f8e649f`  |
| 1614   | Layout 3             | `934d6f8e649f`  |
| 1608   | Layout 3             | `934d6f8e649f`  |
| 1602   | Layout 3             | `934d6f8e649f`  |
| 1598   | Layout 3             | `934d6f8e649f`  |
| 1594   | Layout 3             | `934d6f8e649f`  |
| 1590   | Layout 3             | `934d6f8e649f`  |
| 1587   | Layout 3             | `934d6f8e649f`  |
| 1584   | Layout 3             | `934d6f8e649f`  |
| 1579   | Layout 3             | `934d6f8e649f`  |
| 1572   | Layout 3             | `934d6f8e649f`  |
| 1565   | Layout 3             | `934d6f8e649f`  |
| 1559   | Layout 3             | `934d6f8e649f`  |
| 1554   | Layout 3             | `934d6f8e649f`  |
| 1547   | Layout 3             | `934d6f8e649f`  |
| 1537   | Layout 2             | `934d6f8e649f`  |
| 1529   | Layout 2             | `934d6f8e649f`  |
| 1524   | Layout 2             | `934d6f8e649f`  |
| 1519   | Layout 2             | `934d6f8e649f`  |
| 1509   | Layout 2             | `934d6f8e649f`  |
| 1506   | Layout 2             | `934d6f8e649f`  |
| 1504   | Layout 2             | `934d6f8e649f`  |
| 1500   | Layout 1             | `934d6f8e649f`  |
| 1493   | Layout 1             | `934d6f8e649f`  |
| 1489   | Layout 1             | `934d6f8e649f`  |
| 1485   | Layout 1             | `934d6f8e649f`  |
| 1481   | Layout 1             | `934d6f8e649f`  |
| 1474   | Layout 1             | `934d6f8e649f`  |
| 1466   | Layout 1             | `934d6f8e649f`  |
| 1462   | Layout 1             | `934d6f8e649f`  |
| 1459   | Layout 1             | `934d6f8e649f`  |
| 1453   | Layout 1             | `934d6f8e649f`  |
| 1450   | Layout 1             | `934d6f8e649f`  |
| 1445   | Layout 1             | `934d6f8e649f`  |
| 1439   | Layout 1             | `934d6f8e649f`  |
| 1433   | Layout 1             | `934d6f8e649f`  |
| 1430   | Layout 1             | `934d6f8e649f`  |
| 1426   | Layout 1             | `934d6f8e649f`  |
| 1421   | Layout 1             | `934d6f8e649f`  |
| 1417   | Layout 1             | `934d6f8e649f`  |
| 1416   | Layout 1             | `934d6f8e649f`  |
| 1409   | Layout 1             | `934d6f8e649f`  |
| 1405   | No documented layout | `934d6f8e649f`  |
| 1401   | No documented layout | `934d6f8e649f`  |
| 1396   | No documented layout | `934d6f8e649f`  |
| 1391   | No documented layout | `934d6f8e649f`  |
| 1390   | No documented layout | `934d6f8e649f`  |
| 1386   | No documented layout | `934d6f8e649f`  |
| 1381   | No documented layout | `934d6f8e649f`  |
| 1379   | No documented layout | `934d6f8e649f`  |
| 1372   | No documented layout | `934d6f8e649f`  |
| 1366   | No documented layout | `934d6f8e649f`  |
| 1364   | No documented layout | `934d6f8e649f`  |
| 1363   | No documented layout | `934d6f8e649f`  |
| 1360   | No documented layout | `934d6f8e649f`  |
| 1358   | No documented layout | `934d6f8e649f`  |
| 1355   | No documented layout | `934d6f8e649f`  |
| 1351   | No documented layout | `934d6f8e649f`  |
| 1348   | No documented layout | `934d6f8e649f`  |
| 1346   | No documented layout | `934d6f8e649f`  |
| 1341   | No documented layout | `934d6f8e649f`  |
| 1340   | No documented layout | `934d6f8e649f`  |
| 1338   | No documented layout | `934d6f8e649f`  |
| 1335   | No documented layout | `934d6f8e649f`  |
| 1333   | No documented layout | `934d6f8e649f`  |
| 1329   | No documented layout | `934d6f8e649f`  |
| 1327   | No documented layout | `934d6f8e649f`  |
| 1324   | No documented layout | `934d6f8e649f`  |
| 1321   | No documented layout | `934d6f8e649f`  |
| 1319   | No documented layout | `934d6f8e649f`  |
| 1318   | No documented layout | `934d6f8e649f`  |
| 1316   | No documented layout | `934d6f8e649f`  |
| 1313   | No documented layout | `934d6f8e649f`  |
| 1311   | No documented layout | `934d6f8e649f`  |
| 1309   | No documented layout | `934d6f8e649f`  |
| 1304   | No documented layout | `934d6f8e649f`  |
| 1292   | No documented layout | `934d6f8e649f`  |
| 1286   | No documented layout | `934d6f8e649f`  |
| 1280   | No documented layout | `934d6f8e649f`  |
| 1276   | No documented layout | `934d6f8e649f`  |
| 1267   | No documented layout | `934d6f8e649f`  |
| 1261   | No documented layout | `934d6f8e649f`  |
| 1256   | No documented layout | `934d6f8e649f`  |
| 1250   | No documented layout | `934d6f8e649f`  |
| 1246   | No file              | `934d6f8e649f`  |
| 1239   | No file              | `934d6f8e649f`  |
| 1230   | No file              | `934d6f8e649f`  |
| 1226   | No file              | `934d6f8e649f`  |
| 1220   | No file              | `934d6f8e649f`  |
| 1217   | No file              | `934d6f8e649f`  |
| 1211   | No file              | `934d6f8e649f`  |
| 1210   | No file              | `934d6f8e649f`  |
| 1208   | No file              | `934d6f8e649f`  |
| 1203   | No file              | `934d6f8e649f`  |
| 1197   | No file              | `934d6f8e649f`  |
| 1194   | No file              | `934d6f8e649f`  |
| 1192   | No file              | `934d6f8e649f`  |
| 1187   | No file              | `934d6f8e649f`  |
| 1183   | No file              | `934d6f8e649f`  |
| 1177   | No file              | `934d6f8e649f`  |
| 1173   | No file              | `934d6f8e649f`  |
| 1167   | No file              | `934d6f8e649f`  |
| 1164   | No file              | `934d6f8e649f`  |
| 1156   | No file              | `934d6f8e649f`  |
| 1149   | No file              | `934d6f8e649f`  |
| 1144   | No file              | `934d6f8e649f`  |
| 1137   | No file              | `934d6f8e649f`  |
| 1132   | No file              | `934d6f8e649f`  |
| 1127   | No file              | `934d6f8e649f`  |
| 1122   | No file              | `934d6f8e649f`  |
| 1118   | No file              | `934d6f8e649f`  |
| 1114   | No file              | `934d6f8e649f`  |
| 1109   | No file              | `934d6f8e649f`  |
| 1102   | No file              | `934d6f8e649f`  |
| 1096   | No file              | `934d6f8e649f`  |
| 1088   | No file              | `934d6f8e649f`  |
| 1081   | No file              | `934d6f8e649f`  |
| 1076   | No file              | `934d6f8e649f`  |
| 1069   | No file              | `934d6f8e649f`  |
| 1064   | No file              | `934d6f8e649f`  |
| 1058   | No file              | `934d6f8e649f`  |
| 1051   | No file              | `934d6f8e649f`  |
| 1044   | No file              | `934d6f8e649f`  |
| 1036   | No file              | `934d6f8e649f`  |
| 1026   | No file              | `934d6f8e649f`  |
| 1016   | No file              | `934d6f8e649f`  |
| 1009   | No file              | `934d6f8e649f`  |
| 1005   | No file              | `934d6f8e649f`  |
| 1000   | No file              | `934d6f8e649f`  |
| 998    | No file              | `934d6f8e649f`  |
| 990    | No file              | `934d6f8e649f`  |
| 979    | No file              | `934d6f8e649f`  |
| 972    | No file              | `934d6f8e649f`  |
| 963    | No file              | `934d6f8e649f`  |
| 955    | No file              | `934d6f8e649f`  |
| 946    | No file              | `934d6f8e649f`  |
| 938    | No file              | `934d6f8e649f`  |
| 927    | No file              | `934d6f8e649f`  |
| 911    | No file              | `934d6f8e649f`  |
| 904    | No file              | `934d6f8e649f`  |
| 899    | No file              | `934d6f8e649f`  |
| 894    | No file              | `934d6f8e649f`  |
| 885    | No file              | `934d6f8e649f`  |
| 879    | No file              | `934d6f8e649f`  |
| 872    | No file              | `934d6f8e649f`  |
| 864    | No file              | `934d6f8e649f`  |
| 855    | No file              | `934d6f8e649f`  |
| 853    | No file              | `934d6f8e649f`  |
| 845    | No file              | `934d6f8e649f`  |
| 837    | No file              | `934d6f8e649f`  |
| 829    | No file              | `934d6f8e649f`  |
| 822    | No file              | `934d6f8e649f`  |
| 814    | No file              | `934d6f8e649f`  |
| 805    | No file              | `934d6f8e649f`  |
| 794    | No file              | `934d6f8e649f`  |
| 787    | No file              | `934d6f8e649f`  |
| 780    | No file              | `934d6f8e649f`  |
| 771    | No file              | `934d6f8e649f`  |
| 760    | No file              | `934d6f8e649f`  |
| 748    | No file              | `934d6f8e649f`  |
| 741    | No file              | `934d6f8e649f`  |
| 736    | No file              | `934d6f8e649f`  |
| 731    | No file              | `934d6f8e649f`  |
| 723    | No file              | `934d6f8e649f`  |
| 711    | No file              | `934d6f8e649f`  |
| 707    | No file              | `934d6f8e649f`  |
| 697    | No file              | `934d6f8e649f`  |
| 689    | No file              | `934d6f8e649f`  |
| 683    | No file              | `934d6f8e649f`  |
| 678    | No file              | `934d6f8e649f`  |
| 670    | No file              | `934d6f8e649f`  |
| 661    | No file              | `934d6f8e649f`  |
| 656    | No file              | `934d6f8e649f`  |
| 652    | No file              | `934d6f8e649f`  |
| 643    | No file              | `934d6f8e649f`  |
| 637    | No file              | `934d6f8e649f`  |
| 630    | No file              | `934d6f8e649f`  |
| 627    | No file              | `934d6f8e649f`  |
| 621    | No file              | `934d6f8e649f`  |
| 617    | No file              | `934d6f8e649f`  |
| 615    | No file              | `934d6f8e649f`  |
| 606    | No file              | `934d6f8e649f`  |
| 599    | No file              | `934d6f8e649f`  |
| 592    | No file              | `934d6f8e649f`  |
| 586    | No file              | `934d6f8e649f`  |
| 577    | No file              | `934d6f8e649f`  |
| 569    | No file              | `934d6f8e649f`  |
| 561    | No file              | `934d6f8e649f`  |
| 554    | No file              | `934d6f8e649f`  |
| 542    | No file              | `934d6f8e649f`  |
| 532    | No file              | `934d6f8e649f`  |
| 531    | No file              | `934d6f8e649f`  |
| 526    | No file              | `934d6f8e649f`  |
| 521    | No file              | `934d6f8e649f`  |
| 517    | No file              | `934d6f8e649f`  |
| 510    | No file              | `934d6f8e649f`  |
| 508    | No file              | `934d6f8e649f`  |
| 504    | No file              | `934d6f8e649f`  |
| 497    | No file              | `934d6f8e649f`  |
| 491    | No file              | `934d6f8e649f`  |
| 485    | No file              | `934d6f8e649f`  |
| 478    | No file              | `934d6f8e649f`  |
| 472    | No file              | `934d6f8e649f`  |
| 466    | No file              | `934d6f8e649f`  |
| 457    | No file              | `934d6f8e649f`  |
| 452    | No file              | `934d6f8e649f`  |
| 449    | No file              | `934d6f8e649f`  |
| 435    | No file              | `934d6f8e649f`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 4

### File Layout

| Offset                       | Type                     | Field              | Notes                                         |
| ---------------------------- | ------------------------ | ------------------ | --------------------------------------------- |
| `+0x00`                      | char[4]                  | magic              | ASCII `PABR`                                  |
| `+0x04`                      | u32                      | row_count          | Number of instruments                         |
| `+0x08`                      | Row[row_count]           | rows               | See Row                                       |
| `rows+0x00`                  | u32                      | action_hash_count  | Number of `action_hashes`                     |
| `rows+0x04`                  | u32[action_hash_count]   | action_hashes      | Every distinct start and loop action hash of the rows, each once; see Notes |
| `action_hashes+0x00`         | String Table             | string_table       | See String Table                              |
| `string_table+0x00`          | u32                      | string_table_start | Offset of the string table, where `action_hashes` ends |
| `string_table+0x04`          | u32                      | zero               | `0`                                           |

### Row (variable: 43 bytes + articulations and loop actions)

| Offset                   | Type                   | Field                | Notes                                                        |
| ------------------------ | ---------------------- | -------------------- | ------------------------------------------------------------ |
| `+0x00`                  | u8                     | index                | Row key, `0` to `40` with gaps on client 3482; the number in `bank_name` for `0` to `19` |
| `+0x01`                  | u32                    | bank_name            | Index into `strings`: the Wwise bank (`MIDI_Instrument_00_AcousticGuitar`) |
| `+0x05`                  | u32                    | event_name           | Index into `strings`: the Wwise event; the same string as `bank_name` on every row |
| `+0x09`                  | u32                    | ingame_name          | Index into `strings`: the name key (`AcousticGuitar`, `Advanced_Piano`) |
| `+0x0D`                  | u64                    | articulation_count   | Number of `articulations`                                    |
| `+0x15`                  | u8[articulation_count] | articulations        | Articulation numbers; `99` alone for an instrument with one way to play |
| `articulations+0x00`     | u32                    | start_action_hash    | `ascii_key_hash` of the start action name (`SHY_MusicStart_Guitar` on client 1784) |
| `articulations+0x04`     | u32                    | end_action_hash      | `ascii_key_hash` of the end action name                      |
| `articulations+0x08`     | u8                     | advanced_type        | Composer tab; see Advanced Type                              |
| `articulations+0x09`     | u32                    | instrument_name_type | Index into `strings`: the tab name key (`AUDIO_MIDI_TAB_NOVICE`), UTF-16LE |
| `articulations+0x0D`     | u8                     | is_opened            | `1` on every row                                             |
| `articulations+0x0E`     | u32                    | ing_action_count     | Number of `ing_action_hashes`; `3` on every row              |
| `articulations+0x12`     | u32[ing_action_count]  | ing_action_hashes    | `ascii_key_hash` of the loop action names (`SHY_MusicIng_Guitar` to `SHY_MusicIng3_Guitar`) |
| `ing_action_hashes+0x00` | u8                     | is_provided          | `1` for the instruments every character owns (Acoustic Guitar, Flute, Hand Drum on client 1784) |
| `ing_action_hashes+0x01` | u8                     | instrument_category  | `InstrumentCategory`: `0` piano and synths, `1` winds, `2` strings, `3` percussion (client 3482) |
| `ing_action_hashes+0x02` | u8                     | instrument_main_type | The bank number in `bank_name` (`24` for `MIDI_Instrument_24_ProGuitarElectricClean`); `20` to `23` for the sine, triangle, square and saw synths |
| `ing_action_hashes+0x03` | u8                     | instrument_sub_type  | `0` to `3` for the synth variants Basic, Stereo, Super and SuperOct; `0` on every other row |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                                                  |
| ------- | ------------------ | ------------ | ---------------------------------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings                                                      |
| `+0x04` | pstr[string_count] | strings      | Bank, name and tab keys; a string several rows use is stored once; the tab keys are UTF-16LE (`is_wide` `1`), the rest UTF-8 |

## Layout 3

The row ends with `is_provided`: the three bytes after it do not exist yet.
Only the Row differs from Layout 4.

### Row (variable: 40 bytes + articulations and loop actions)

| Offset                     | Type                     | Field                | Notes                                                    |
| -------------------------- | ------------------------ | -------------------- | -------------------------------------------------------- |
| `+0x00`                    | u8                       | index                | Row key, `0` to `19` with gaps on client 1784            |
| `+0x01`                    | u32                      | bank_name            | Index into `strings`                                     |
| `+0x05`                    | u32                      | event_name           | Index into `strings`                                     |
| `+0x09`                    | u32                      | ingame_name          | Index into `strings`                                     |
| `+0x0D`                    | u64                      | articulation_count   | Number of `articulations`                                |
| `+0x15`                    | u8[articulation_count]   | articulations        | Articulation numbers                                     |
| `articulations+0x00`       | u32                      | start_action_hash    | `ascii_key_hash` of the start action name                |
| `articulations+0x04`       | u32                      | end_action_hash      | `ascii_key_hash` of the end action name                  |
| `articulations+0x08`       | u8                       | advanced_type        | Composer tab; see Advanced Type                          |
| `articulations+0x09`       | u32                      | instrument_name_type | Index into `strings`                                     |
| `articulations+0x0D`       | u8                       | is_opened            | `1` on every row                                         |
| `articulations+0x0E`       | u32                      | ing_action_count     | Number of `ing_action_hashes`                            |
| `articulations+0x12`       | u32[ing_action_count]    | ing_action_hashes    | `ascii_key_hash` of the loop action names                |
| `ing_action_hashes+0x00`   | u8                       | is_provided          | `1` for the instruments every character owns             |

## Layout 2

No `is_opened` byte after `instrument_name_type`, and the row ends with
`is_provided` as in Layout 3. Only the Row differs from Layout 3.

### Row (variable: 39 bytes + articulations and loop actions)

| Offset                     | Type                     | Field                | Notes                                                    |
| -------------------------- | ------------------------ | -------------------- | -------------------------------------------------------- |
| `+0x00`                    | u8                       | index                | Row key, `0` to `8` with gaps on client 1537             |
| `+0x01`                    | u32                      | bank_name            | Index into `strings`                                     |
| `+0x05`                    | u32                      | event_name           | Index into `strings`                                     |
| `+0x09`                    | u32                      | ingame_name          | Index into `strings`                                     |
| `+0x0D`                    | u64                      | articulation_count   | Number of `articulations`                                |
| `+0x15`                    | u8[articulation_count]   | articulations        | Articulation numbers                                     |
| `articulations+0x00`       | u32                      | start_action_hash    | `ascii_key_hash` of the start action name                |
| `articulations+0x04`       | u32                      | end_action_hash      | `ascii_key_hash` of the end action name                  |
| `articulations+0x08`       | u8                       | advanced_type        | Composer tab; see Advanced Type                          |
| `articulations+0x09`       | u32                      | instrument_name_type | Index into `strings`                                     |
| `articulations+0x0D`       | u32                      | ing_action_count     | Number of `ing_action_hashes`                            |
| `articulations+0x11`       | u32[ing_action_count]    | ing_action_hashes    | `ascii_key_hash` of the loop action names                |
| `ing_action_hashes+0x00`   | u8                       | is_provided          | `1` for the instruments every character owns             |

## Layout 1

No composer tab: the row has no `advanced_type`, `instrument_name_type` or
`is_opened`, and the loop actions follow the end action. Only the Row
differs from Layout 2.

### Row (variable: 34 bytes + articulations and loop actions)

| Offset                     | Type                     | Field              | Notes                                                    |
| -------------------------- | ------------------------ | ------------------ | -------------------------------------------------------- |
| `+0x00`                    | u8                       | index              | Row key, `0` to `8` with gaps on client 1485             |
| `+0x01`                    | u32                      | bank_name          | Index into `strings`                                     |
| `+0x05`                    | u32                      | event_name         | Index into `strings`                                     |
| `+0x09`                    | u32                      | ingame_name        | Index into `strings`                                     |
| `+0x0D`                    | u64                      | articulation_count | Number of `articulations`                                |
| `+0x15`                    | u8[articulation_count]   | articulations      | Articulation numbers                                     |
| `articulations+0x00`       | u32                      | start_action_hash  | `ascii_key_hash` of the start action name                |
| `articulations+0x04`       | u32                      | end_action_hash    | `ascii_key_hash` of the end action name                  |
| `articulations+0x08`       | u32                      | ing_action_count   | Number of `ing_action_hashes`                            |
| `articulations+0x0C`       | u32[ing_action_count]    | ing_action_hashes  | `ascii_key_hash` of the loop action names                |
| `ing_action_hashes+0x00`   | u8                       | is_provided        | `1` for the instruments every character owns             |

## Advanced Type

| Value | Tab key (`instrument_name_type`)        | Instruments on client 3482                                  |
| ----- | --------------------------------------- | ----------------------------------------------------------- |
| 0     | `AUDIO_MIDI_TAB_NOVICE`                 | Acoustic Guitar to Violin, the beginner instruments          |
| 1     | `AUDIO_MIDI_TAB_ADVANCED`               | The Marnian instruments (`Advanced_*`) without the electric ones |
| 2     | `AUDIO_MIDI_TAB_ADVANCED_ELECTRONIC`    | Electric bass and guitars, the 16 synths                     |

The composer Lua names `__eInstrumentAdvancedType_Novice`,
`__eInstrumentAdvancedType_Advanced`, `__eeInstrumentAdvancedType_Synth`
(sic) and `__eInstrumentAdvancedType_Count`.

## Field Names

The `MidiInstrument_Table` sheet of the version 1784 server datasheets has
the columns `Index`, `BankName`, `EventName`, `ArticulationList`,
`IngameName`, `IsOpened`, `ContentsGroupKey`, `StartAction`, `EndAction`,
`IsProvided`, `IngAction`, `SoundEffector`, `AdvancedType`,
`InstrumentNameType` and `InstrumentName`, 20 rows. The client file holds
the 15 rows with `IsOpened` `1`; the five with `0` are not compiled. On
those 15 rows every named field matches its column (15 of 15, client 1784);
the action hashes are `ascii_key_hash` of the `StartAction`, `EndAction` and
`IngAction` names. `SoundEffector` holds the same values as `AdvancedType`
on all 20 rows; the field is named after `AdvancedType`, which sits before
`InstrumentNameType` in the sheet as the field does in the row, and the
electronic tab rows of client 3482 hold `2` there. `ContentsGroupKey` and
`InstrumentName` (`AUDIO_MIDI_INSTRUMENT_0`) are not in the client file.

`instrument_category`, `instrument_main_type` and `instrument_sub_type` are the
columns `InstrumentCategory`, `InstrumentMainType` and `InstrumentSubType` of the
`MidiInstrumentTable` sheet of a set of server sheets from about client 2052,
equal on all 33 rows of that client. What the client uses the category for is
open.

## Notes

- On client 3482 the start, end and loop action hashes match none of the
  client 1784 action names: the actions were renamed. Rows that share an
  instrument model (Acoustic Guitar and Marnian Acoustic Guitar, the four
  variants of one synth) share their hashes.
- `action_hashes` lists every distinct `start_action_hash` and
  `ing_action_hash` of the rows, each once and in no sorted order; no
  `end_action_hash` is in it (clients 1784 and 3482).

## Open Questions

### Rows Before Client 1409

Clients 1256 to 1390 hold another row (client 1256: two instruments in
144 bytes) that breaks every layout at `articulation_count`. No layout
reads these files yet.
