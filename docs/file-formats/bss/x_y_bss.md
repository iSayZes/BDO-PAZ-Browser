# `x_y.bss` Format

## Purpose

The spawn grid cells: the client copy of the NPC and monster spawn
placements of one field, cut into files by grid square. Each file sits at
`mapdata_<resource>/spawnplacementfieldgrid/<field_no>/7/<x>_<z>.bss` and is
named after its first grid square; the browser lists the family as
`x_y.bss`. `<field_no>` is the [fieldinfo.bss](fieldinfo_bss.md) field
number (its `resource_name` `_real` or `_instancedungeon/4001` gives the
`mapdata_` folder). A spawn holds its placement key, a world position and
direction, the character key, the spawn delays, the NPC's action and dialog
index, waypoint keys, a home position and optional spawn hours.

On client 3482 field `1` (the open world) has 1,430 cell files with 95,787
spawns, field `700` (`칼페온 크자카 인던`, the Calpheon Kzarka instance) one
file with 20 and field `701` (`아쳐 튜토리얼 인던`) two files with 16. The 66
`A1_` fields `4001` to `4066` have the folder with its two list files and
no cells.

The two list files of each folder have their own docs:
[fieldgridinfo.bss](fieldgridinfo_bss.md) lists the grid squares that hold
spawns, [fileinfo.bss](fileinfo_bss.md) the cell files.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                                   | Bytes  | Records                                               | Row bytes |
| ------ | -------------- | ------------------------------------------------------ | ------ | ----------------------------------------------------- | --------- |
| 3      | 3561 and later | `mapdata_real/spawnplacementfieldgrid/1/7/651_259.bss` | 29,104 | 780 Waypoint, 176 Spawn, 14 Square, 34 Index Position | 5         |
| 2      | 805 to 3537    | `mapdata_real/spawnplacementfieldgrid/1/7/651_259.bss` | 28,752 | 780 Waypoint, 176 Spawn, 14 Square, 34 Index Position | 5         |
| 1      | 771 to 794     | `mapdata_real/spawnplacementfieldgrid/1/7/651_259.bss` | 29,362 | 880 Waypoint, 176 Spawn, 14 Square, 41 Index Position | 5         |

| Layout | File                                                   | Known             | Unknown    |
| ------ | ------------------------------------------------------ | ----------------- | ---------- |
| 3      | `mapdata_real/spawnplacementfieldgrid/1/7/651_259.bss` | 29,104 B (100.0%) | 0 B (0.0%) |
| 2      | `mapdata_real/spawnplacementfieldgrid/1/7/651_259.bss` | 28,752 B (100.0%) | 0 B (0.0%) |
| 1      | `mapdata_real/spawnplacementfieldgrid/1/7/651_259.bss` | 29,362 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3561   | Layout 3 | `9295486b44c9`  |
| 3537   | Layout 2 | `9295486b44c9`  |
| 3483   | Layout 2 | `9295486b44c9`  |
| 3482   | Layout 2 | `9295486b44c9`  |
| 3474   | Layout 2 | `9295486b44c9`  |
| 3473   | Layout 2 | `9295486b44c9`  |
| 3464   | Layout 2 | `9295486b44c9`  |
| 3458   | Layout 2 | `9295486b44c9`  |
| 3454   | Layout 2 | `9295486b44c9`  |
| 3444   | Layout 2 | `9295486b44c9`  |
| 3435   | Layout 2 | `9295486b44c9`  |
| 3426   | Layout 2 | `9295486b44c9`  |
| 3418   | Layout 2 | `9295486b44c9`  |
| 3412   | Layout 2 | `9295486b44c9`  |
| 3402   | Layout 2 | `9295486b44c9`  |
| 3396   | Layout 2 | `9295486b44c9`  |
| 3387   | Layout 2 | `9295486b44c9`  |
| 3381   | Layout 2 | `9295486b44c9`  |
| 3373   | Layout 2 | `9295486b44c9`  |
| 3364   | Layout 2 | `9295486b44c9`  |
| 3356   | Layout 2 | `9295486b44c9`  |
| 3349   | Layout 2 | `9295486b44c9`  |
| 3342   | Layout 2 | `9295486b44c9`  |
| 3335   | Layout 2 | `9295486b44c9`  |
| 3326   | Layout 2 | `9295486b44c9`  |
| 3321   | Layout 2 | `9295486b44c9`  |
| 3314   | Layout 2 | `9295486b44c9`  |
| 3303   | Layout 2 | `9295486b44c9`  |
| 3302   | Layout 2 | `9295486b44c9`  |
| 3293   | Layout 2 | `9295486b44c9`  |
| 3283   | Layout 2 | `9295486b44c9`  |
| 3275   | Layout 2 | `9295486b44c9`  |
| 3267   | Layout 2 | `9295486b44c9`  |
| 3258   | Layout 2 | `9295486b44c9`  |
| 3251   | Layout 2 | `9295486b44c9`  |
| 3242   | Layout 2 | `9295486b44c9`  |
| 3235   | Layout 2 | `9295486b44c9`  |
| 3229   | Layout 2 | `9295486b44c9`  |
| 3212   | Layout 2 | `9295486b44c9`  |
| 3203   | Layout 2 | `9295486b44c9`  |
| 3193   | Layout 2 | `9295486b44c9`  |
| 3186   | Layout 2 | `9295486b44c9`  |
| 3177   | Layout 2 | `9295486b44c9`  |
| 3169   | Layout 2 | `9295486b44c9`  |
| 3158   | Layout 2 | `9295486b44c9`  |
| 3151   | Layout 2 | `9295486b44c9`  |
| 3144   | Layout 2 | `9295486b44c9`  |
| 3133   | Layout 2 | `9295486b44c9`  |
| 3125   | Layout 2 | `9295486b44c9`  |
| 3118   | Layout 2 | `9295486b44c9`  |
| 3111   | Layout 2 | `9295486b44c9`  |
| 3103   | Layout 2 | `9295486b44c9`  |
| 3095   | Layout 2 | `9295486b44c9`  |
| 3086   | Layout 2 | `9295486b44c9`  |
| 3072   | Layout 2 | `9295486b44c9`  |
| 3062   | Layout 2 | `9295486b44c9`  |
| 3052   | Layout 2 | `9295486b44c9`  |
| 3045   | Layout 2 | `9295486b44c9`  |
| 3037   | Layout 2 | `9295486b44c9`  |
| 3030   | Layout 2 | `9295486b44c9`  |
| 3021   | Layout 2 | `9295486b44c9`  |
| 3012   | Layout 2 | `9295486b44c9`  |
| 3002   | Layout 2 | `9295486b44c9`  |
| 2995   | Layout 2 | `9295486b44c9`  |
| 2987   | Layout 2 | `9295486b44c9`  |
| 2978   | Layout 2 | `9295486b44c9`  |
| 2970   | Layout 2 | `9295486b44c9`  |
| 2959   | Layout 2 | `9295486b44c9`  |
| 2951   | Layout 2 | `9295486b44c9`  |
| 2942   | Layout 2 | `9295486b44c9`  |
| 2935   | Layout 2 | `9295486b44c9`  |
| 2932   | Layout 2 | `9295486b44c9`  |
| 2923   | Layout 2 | `9295486b44c9`  |
| 2919   | Layout 2 | `9295486b44c9`  |
| 2907   | Layout 2 | `9295486b44c9`  |
| 2900   | Layout 2 | `9295486b44c9`  |
| 2891   | Layout 2 | `9295486b44c9`  |
| 2882   | Layout 2 | `9295486b44c9`  |
| 2872   | Layout 2 | `9295486b44c9`  |
| 2863   | Layout 2 | `9295486b44c9`  |
| 2855   | Layout 2 | `9295486b44c9`  |
| 2849   | Layout 2 | `9295486b44c9`  |
| 2844   | Layout 2 | `9295486b44c9`  |
| 2834   | Layout 2 | `9295486b44c9`  |
| 2825   | Layout 2 | `9295486b44c9`  |
| 2819   | Layout 2 | `9295486b44c9`  |
| 2811   | Layout 2 | `9295486b44c9`  |
| 2803   | Layout 2 | `9295486b44c9`  |
| 2794   | Layout 2 | `9295486b44c9`  |
| 2783   | Layout 2 | `9295486b44c9`  |
| 2774   | Layout 2 | `9295486b44c9`  |
| 2765   | Layout 2 | `9295486b44c9`  |
| 2756   | Layout 2 | `9295486b44c9`  |
| 2750   | Layout 2 | `9295486b44c9`  |
| 2743   | Layout 2 | `9295486b44c9`  |
| 2736   | Layout 2 | `9295486b44c9`  |
| 2726   | Layout 2 | `9295486b44c9`  |
| 2717   | Layout 2 | `9295486b44c9`  |
| 2709   | Layout 2 | `9295486b44c9`  |
| 2703   | Layout 2 | `9295486b44c9`  |
| 2695   | Layout 2 | `9295486b44c9`  |
| 2684   | Layout 2 | `9295486b44c9`  |
| 2672   | Layout 2 | `9295486b44c9`  |
| 2665   | Layout 2 | `9295486b44c9`  |
| 2657   | Layout 2 | `9295486b44c9`  |
| 2649   | Layout 2 | `9295486b44c9`  |
| 2644   | Layout 2 | `9295486b44c9`  |
| 2637   | Layout 2 | `9295486b44c9`  |
| 2629   | Layout 2 | `9295486b44c9`  |
| 2619   | Layout 2 | `9295486b44c9`  |
| 2612   | Layout 2 | `9295486b44c9`  |
| 2606   | Layout 2 | `9295486b44c9`  |
| 2602   | Layout 2 | `9295486b44c9`  |
| 2601   | Layout 2 | `9295486b44c9`  |
| 2592   | Layout 2 | `9295486b44c9`  |
| 2583   | Layout 2 | `9295486b44c9`  |
| 2575   | Layout 2 | `9295486b44c9`  |
| 2567   | Layout 2 | `9295486b44c9`  |
| 2560   | Layout 2 | `9295486b44c9`  |
| 2553   | Layout 2 | `9295486b44c9`  |
| 2545   | Layout 2 | `9295486b44c9`  |
| 2538   | Layout 2 | `9295486b44c9`  |
| 2529   | Layout 2 | `9295486b44c9`  |
| 2519   | Layout 2 | `9295486b44c9`  |
| 2513   | Layout 2 | `9295486b44c9`  |
| 2510   | Layout 2 | `9295486b44c9`  |
| 2507   | Layout 2 | `9295486b44c9`  |
| 2503   | Layout 2 | `9295486b44c9`  |
| 2498   | Layout 2 | `9295486b44c9`  |
| 2492   | Layout 2 | `9295486b44c9`  |
| 2487   | Layout 2 | `9295486b44c9`  |
| 2480   | Layout 2 | `9295486b44c9`  |
| 2474   | Layout 2 | `9295486b44c9`  |
| 2468   | Layout 2 | `9295486b44c9`  |
| 2460   | Layout 2 | `9295486b44c9`  |
| 2453   | Layout 2 | `9295486b44c9`  |
| 2444   | Layout 2 | `9295486b44c9`  |
| 2438   | Layout 2 | `9295486b44c9`  |
| 2434   | Layout 2 | `9295486b44c9`  |
| 2429   | Layout 2 | `9295486b44c9`  |
| 2421   | Layout 2 | `9295486b44c9`  |
| 2414   | Layout 2 | `9295486b44c9`  |
| 2407   | Layout 2 | `9295486b44c9`  |
| 2401   | Layout 2 | `9295486b44c9`  |
| 2397   | Layout 2 | `9295486b44c9`  |
| 2393   | Layout 2 | `9295486b44c9`  |
| 2384   | Layout 2 | `9295486b44c9`  |
| 2378   | Layout 2 | `9295486b44c9`  |
| 2372   | Layout 2 | `9295486b44c9`  |
| 2358   | Layout 2 | `9295486b44c9`  |
| 2352   | Layout 2 | `9295486b44c9`  |
| 2347   | Layout 2 | `9295486b44c9`  |
| 2343   | Layout 2 | `9295486b44c9`  |
| 2335   | Layout 2 | `9295486b44c9`  |
| 2327   | Layout 2 | `9295486b44c9`  |
| 2324   | Layout 2 | `9295486b44c9`  |
| 2319   | Layout 2 | `9295486b44c9`  |
| 2313   | Layout 2 | `9295486b44c9`  |
| 2308   | Layout 2 | `9295486b44c9`  |
| 2302   | Layout 2 | `9295486b44c9`  |
| 2295   | Layout 2 | `9295486b44c9`  |
| 2290   | Layout 2 | `9295486b44c9`  |
| 2284   | Layout 2 | `9295486b44c9`  |
| 2276   | Layout 2 | `9295486b44c9`  |
| 2269   | Layout 2 | `9295486b44c9`  |
| 2259   | Layout 2 | `9295486b44c9`  |
| 2250   | Layout 2 | `9295486b44c9`  |
| 2243   | Layout 2 | `9295486b44c9`  |
| 2235   | Layout 2 | `9295486b44c9`  |
| 2229   | Layout 2 | `9295486b44c9`  |
| 2224   | Layout 2 | `9295486b44c9`  |
| 2218   | Layout 2 | `9295486b44c9`  |
| 2215   | Layout 2 | `9295486b44c9`  |
| 2207   | Layout 2 | `9295486b44c9`  |
| 2203   | Layout 2 | `9295486b44c9`  |
| 2196   | Layout 2 | `9295486b44c9`  |
| 2192   | Layout 2 | `9295486b44c9`  |
| 2189   | Layout 2 | `9295486b44c9`  |
| 2183   | Layout 2 | `9295486b44c9`  |
| 2179   | Layout 2 | `9295486b44c9`  |
| 2171   | Layout 2 | `9295486b44c9`  |
| 2163   | Layout 2 | `9295486b44c9`  |
| 2156   | Layout 2 | `9295486b44c9`  |
| 2151   | Layout 2 | `9295486b44c9`  |
| 2147   | Layout 2 | `9295486b44c9`  |
| 2142   | Layout 2 | `9295486b44c9`  |
| 2138   | Layout 2 | `9295486b44c9`  |
| 2134   | Layout 2 | `9295486b44c9`  |
| 2130   | Layout 2 | `9295486b44c9`  |
| 2122   | Layout 2 | `9295486b44c9`  |
| 2107   | Layout 2 | `9295486b44c9`  |
| 2098   | Layout 2 | `9295486b44c9`  |
| 2089   | Layout 2 | `9295486b44c9`  |
| 2081   | Layout 2 | `9295486b44c9`  |
| 2073   | Layout 2 | `9295486b44c9`  |
| 2067   | Layout 2 | `9295486b44c9`  |
| 2063   | Layout 2 | `9295486b44c9`  |
| 2059   | Layout 2 | `9295486b44c9`  |
| 2052   | Layout 2 | `9295486b44c9`  |
| 2044   | Layout 2 | `9295486b44c9`  |
| 2039   | Layout 2 | `9295486b44c9`  |
| 2032   | Layout 2 | `9295486b44c9`  |
| 2025   | Layout 2 | `9295486b44c9`  |
| 2011   | Layout 2 | `9295486b44c9`  |
| 2005   | Layout 2 | `9295486b44c9`  |
| 2000   | Layout 2 | `9295486b44c9`  |
| 1996   | Layout 2 | `9295486b44c9`  |
| 1991   | Layout 2 | `9295486b44c9`  |
| 1985   | Layout 2 | `9295486b44c9`  |
| 1980   | Layout 2 | `9295486b44c9`  |
| 1969   | Layout 2 | `9295486b44c9`  |
| 1964   | Layout 2 | `9295486b44c9`  |
| 1958   | Layout 2 | `9295486b44c9`  |
| 1950   | Layout 2 | `9295486b44c9`  |
| 1945   | Layout 2 | `9295486b44c9`  |
| 1937   | Layout 2 | `9295486b44c9`  |
| 1933   | Layout 2 | `9295486b44c9`  |
| 1927   | Layout 2 | `9295486b44c9`  |
| 1921   | Layout 2 | `9295486b44c9`  |
| 1914   | Layout 2 | `9295486b44c9`  |
| 1908   | Layout 2 | `9295486b44c9`  |
| 1897   | Layout 2 | `9295486b44c9`  |
| 1892   | Layout 2 | `9295486b44c9`  |
| 1886   | Layout 2 | `9295486b44c9`  |
| 1881   | Layout 2 | `9295486b44c9`  |
| 1871   | Layout 2 | `9295486b44c9`  |
| 1866   | Layout 2 | `9295486b44c9`  |
| 1862   | Layout 2 | `9295486b44c9`  |
| 1854   | Layout 2 | `9295486b44c9`  |
| 1846   | Layout 2 | `9295486b44c9`  |
| 1838   | Layout 2 | `9295486b44c9`  |
| 1832   | Layout 2 | `9295486b44c9`  |
| 1826   | Layout 2 | `9295486b44c9`  |
| 1822   | Layout 2 | `9295486b44c9`  |
| 1818   | Layout 2 | `9295486b44c9`  |
| 1804   | Layout 2 | `9295486b44c9`  |
| 1794   | Layout 2 | `9295486b44c9`  |
| 1790   | Layout 2 | `9295486b44c9`  |
| 1784   | Layout 2 | `9295486b44c9`  |
| 1774   | Layout 2 | `9295486b44c9`  |
| 1771   | Layout 2 | `9295486b44c9`  |
| 1762   | Layout 2 | `9295486b44c9`  |
| 1759   | Layout 2 | `9295486b44c9`  |
| 1754   | Layout 2 | `9295486b44c9`  |
| 1749   | Layout 2 | `9295486b44c9`  |
| 1743   | Layout 2 | `9295486b44c9`  |
| 1737   | Layout 2 | `9295486b44c9`  |
| 1731   | Layout 2 | `9295486b44c9`  |
| 1725   | Layout 2 | `9295486b44c9`  |
| 1717   | Layout 2 | `9295486b44c9`  |
| 1710   | Layout 2 | `9295486b44c9`  |
| 1704   | Layout 2 | `9295486b44c9`  |
| 1698   | Layout 2 | `9295486b44c9`  |
| 1690   | Layout 2 | `9295486b44c9`  |
| 1685   | Layout 2 | `9295486b44c9`  |
| 1680   | Layout 2 | `9295486b44c9`  |
| 1674   | Layout 2 | `9295486b44c9`  |
| 1668   | Layout 2 | `9295486b44c9`  |
| 1659   | Layout 2 | `9295486b44c9`  |
| 1649   | Layout 2 | `9295486b44c9`  |
| 1642   | Layout 2 | `9295486b44c9`  |
| 1636   | Layout 2 | `9295486b44c9`  |
| 1628   | Layout 2 | `9295486b44c9`  |
| 1622   | Layout 2 | `9295486b44c9`  |
| 1614   | Layout 2 | `9295486b44c9`  |
| 1608   | Layout 2 | `9295486b44c9`  |
| 1602   | Layout 2 | `9295486b44c9`  |
| 1598   | Layout 2 | `9295486b44c9`  |
| 1594   | Layout 2 | `9295486b44c9`  |
| 1590   | Layout 2 | `9295486b44c9`  |
| 1587   | Layout 2 | `9295486b44c9`  |
| 1584   | Layout 2 | `9295486b44c9`  |
| 1579   | Layout 2 | `9295486b44c9`  |
| 1572   | Layout 2 | `9295486b44c9`  |
| 1565   | Layout 2 | `9295486b44c9`  |
| 1559   | Layout 2 | `9295486b44c9`  |
| 1554   | Layout 2 | `9295486b44c9`  |
| 1547   | Layout 2 | `9295486b44c9`  |
| 1537   | Layout 2 | `9295486b44c9`  |
| 1529   | Layout 2 | `9295486b44c9`  |
| 1524   | Layout 2 | `9295486b44c9`  |
| 1519   | Layout 2 | `9295486b44c9`  |
| 1509   | Layout 2 | `9295486b44c9`  |
| 1506   | Layout 2 | `9295486b44c9`  |
| 1504   | Layout 2 | `9295486b44c9`  |
| 1500   | Layout 2 | `9295486b44c9`  |
| 1493   | Layout 2 | `9295486b44c9`  |
| 1489   | Layout 2 | `9295486b44c9`  |
| 1485   | Layout 2 | `9295486b44c9`  |
| 1481   | Layout 2 | `9295486b44c9`  |
| 1474   | Layout 2 | `9295486b44c9`  |
| 1466   | Layout 2 | `9295486b44c9`  |
| 1462   | Layout 2 | `9295486b44c9`  |
| 1459   | Layout 2 | `9295486b44c9`  |
| 1453   | Layout 2 | `9295486b44c9`  |
| 1450   | Layout 2 | `9295486b44c9`  |
| 1445   | Layout 2 | `9295486b44c9`  |
| 1439   | Layout 2 | `9295486b44c9`  |
| 1433   | Layout 2 | `9295486b44c9`  |
| 1430   | Layout 2 | `9295486b44c9`  |
| 1426   | Layout 2 | `9295486b44c9`  |
| 1421   | Layout 2 | `9295486b44c9`  |
| 1417   | Layout 2 | `9295486b44c9`  |
| 1416   | Layout 2 | `9295486b44c9`  |
| 1409   | Layout 2 | `9295486b44c9`  |
| 1405   | Layout 2 | `9295486b44c9`  |
| 1401   | Layout 2 | `9295486b44c9`  |
| 1396   | Layout 2 | `9295486b44c9`  |
| 1391   | Layout 2 | `9295486b44c9`  |
| 1390   | Layout 2 | `9295486b44c9`  |
| 1386   | Layout 2 | `9295486b44c9`  |
| 1381   | Layout 2 | `9295486b44c9`  |
| 1379   | Layout 2 | `9295486b44c9`  |
| 1372   | Layout 2 | `9295486b44c9`  |
| 1366   | Layout 2 | `9295486b44c9`  |
| 1364   | Layout 2 | `9295486b44c9`  |
| 1363   | Layout 2 | `9295486b44c9`  |
| 1360   | Layout 2 | `9295486b44c9`  |
| 1358   | Layout 2 | `9295486b44c9`  |
| 1355   | Layout 2 | `9295486b44c9`  |
| 1351   | Layout 2 | `9295486b44c9`  |
| 1348   | Layout 2 | `9295486b44c9`  |
| 1346   | Layout 2 | `9295486b44c9`  |
| 1341   | Layout 2 | `9295486b44c9`  |
| 1340   | Layout 2 | `9295486b44c9`  |
| 1338   | Layout 2 | `9295486b44c9`  |
| 1335   | Layout 2 | `9295486b44c9`  |
| 1333   | Layout 2 | `9295486b44c9`  |
| 1329   | Layout 2 | `9295486b44c9`  |
| 1327   | Layout 2 | `9295486b44c9`  |
| 1324   | Layout 2 | `9295486b44c9`  |
| 1321   | Layout 2 | `9295486b44c9`  |
| 1319   | Layout 2 | `9295486b44c9`  |
| 1318   | Layout 2 | `9295486b44c9`  |
| 1316   | Layout 2 | `9295486b44c9`  |
| 1313   | Layout 2 | `9295486b44c9`  |
| 1311   | Layout 2 | `9295486b44c9`  |
| 1309   | Layout 2 | `9295486b44c9`  |
| 1304   | Layout 2 | `9295486b44c9`  |
| 1292   | Layout 2 | `9295486b44c9`  |
| 1286   | Layout 2 | `9295486b44c9`  |
| 1280   | Layout 2 | `9295486b44c9`  |
| 1276   | Layout 2 | `9295486b44c9`  |
| 1267   | Layout 2 | `9295486b44c9`  |
| 1261   | Layout 2 | `9295486b44c9`  |
| 1256   | Layout 2 | `9295486b44c9`  |
| 1250   | Layout 2 | `9295486b44c9`  |
| 1246   | Layout 2 | `9295486b44c9`  |
| 1239   | Layout 2 | `9295486b44c9`  |
| 1230   | Layout 2 | `9295486b44c9`  |
| 1226   | Layout 2 | `9295486b44c9`  |
| 1220   | Layout 2 | `9295486b44c9`  |
| 1217   | Layout 2 | `9295486b44c9`  |
| 1211   | Layout 2 | `9295486b44c9`  |
| 1210   | Layout 2 | `9295486b44c9`  |
| 1208   | Layout 2 | `9295486b44c9`  |
| 1203   | Layout 2 | `9295486b44c9`  |
| 1197   | Layout 2 | `9295486b44c9`  |
| 1194   | Layout 2 | `9295486b44c9`  |
| 1192   | Layout 2 | `9295486b44c9`  |
| 1187   | Layout 2 | `9295486b44c9`  |
| 1183   | Layout 2 | `9295486b44c9`  |
| 1177   | Layout 2 | `9295486b44c9`  |
| 1173   | Layout 2 | `9295486b44c9`  |
| 1167   | Layout 2 | `9295486b44c9`  |
| 1164   | Layout 2 | `9295486b44c9`  |
| 1156   | Layout 2 | `9295486b44c9`  |
| 1149   | Layout 2 | `9295486b44c9`  |
| 1144   | Layout 2 | `9295486b44c9`  |
| 1137   | Layout 2 | `9295486b44c9`  |
| 1132   | Layout 2 | `9295486b44c9`  |
| 1127   | Layout 2 | `9295486b44c9`  |
| 1122   | Layout 2 | `9295486b44c9`  |
| 1118   | Layout 2 | `9295486b44c9`  |
| 1114   | Layout 2 | `9295486b44c9`  |
| 1109   | Layout 2 | `9295486b44c9`  |
| 1102   | Layout 2 | `9295486b44c9`  |
| 1096   | Layout 2 | `9295486b44c9`  |
| 1088   | Layout 2 | `9295486b44c9`  |
| 1081   | Layout 2 | `9295486b44c9`  |
| 1076   | Layout 2 | `9295486b44c9`  |
| 1069   | Layout 2 | `9295486b44c9`  |
| 1064   | Layout 2 | `9295486b44c9`  |
| 1058   | Layout 2 | `9295486b44c9`  |
| 1051   | Layout 2 | `9295486b44c9`  |
| 1044   | Layout 2 | `9295486b44c9`  |
| 1036   | Layout 2 | `9295486b44c9`  |
| 1026   | Layout 2 | `9295486b44c9`  |
| 1016   | Layout 2 | `9295486b44c9`  |
| 1009   | Layout 2 | `9295486b44c9`  |
| 1005   | Layout 2 | `9295486b44c9`  |
| 1000   | Layout 2 | `9295486b44c9`  |
| 998    | Layout 2 | `9295486b44c9`  |
| 990    | Layout 2 | `9295486b44c9`  |
| 979    | Layout 2 | `9295486b44c9`  |
| 972    | Layout 2 | `9295486b44c9`  |
| 963    | Layout 2 | `9295486b44c9`  |
| 955    | Layout 2 | `9295486b44c9`  |
| 946    | Layout 2 | `9295486b44c9`  |
| 938    | Layout 2 | `9295486b44c9`  |
| 927    | Layout 2 | `9295486b44c9`  |
| 911    | Layout 2 | `9295486b44c9`  |
| 904    | Layout 2 | `9295486b44c9`  |
| 899    | Layout 2 | `9295486b44c9`  |
| 894    | Layout 2 | `9295486b44c9`  |
| 885    | Layout 2 | `9295486b44c9`  |
| 879    | Layout 2 | `9295486b44c9`  |
| 872    | Layout 2 | `9295486b44c9`  |
| 864    | Layout 2 | `9295486b44c9`  |
| 855    | Layout 2 | `9295486b44c9`  |
| 853    | Layout 2 | `9295486b44c9`  |
| 845    | Layout 2 | `9295486b44c9`  |
| 837    | Layout 2 | `9295486b44c9`  |
| 829    | Layout 2 | `9295486b44c9`  |
| 822    | Layout 2 | `9295486b44c9`  |
| 814    | Layout 2 | `9295486b44c9`  |
| 805    | Layout 2 | `9295486b44c9`  |
| 794    | Layout 1 | `9295486b44c9`  |
| 787    | Layout 1 | `9295486b44c9`  |
| 780    | Layout 1 | `9295486b44c9`  |
| 771    | Layout 1 | `9295486b44c9`  |
| 760    | No file  | `9295486b44c9`  |
| 748    | No file  | `9295486b44c9`  |
| 741    | No file  | `9295486b44c9`  |
| 736    | No file  | `9295486b44c9`  |
| 731    | No file  | `9295486b44c9`  |
| 723    | No file  | `9295486b44c9`  |
| 711    | No file  | `9295486b44c9`  |
| 707    | No file  | `9295486b44c9`  |
| 697    | No file  | `9295486b44c9`  |
| 689    | No file  | `9295486b44c9`  |
| 683    | No file  | `9295486b44c9`  |
| 678    | No file  | `9295486b44c9`  |
| 670    | No file  | `9295486b44c9`  |
| 661    | No file  | `9295486b44c9`  |
| 656    | No file  | `9295486b44c9`  |
| 652    | No file  | `9295486b44c9`  |
| 643    | No file  | `9295486b44c9`  |
| 637    | No file  | `9295486b44c9`  |
| 630    | No file  | `9295486b44c9`  |
| 627    | No file  | `9295486b44c9`  |
| 621    | No file  | `9295486b44c9`  |
| 617    | No file  | `9295486b44c9`  |
| 615    | No file  | `9295486b44c9`  |
| 606    | No file  | `9295486b44c9`  |
| 599    | No file  | `9295486b44c9`  |
| 592    | No file  | `9295486b44c9`  |
| 586    | No file  | `9295486b44c9`  |
| 577    | No file  | `9295486b44c9`  |
| 569    | No file  | `9295486b44c9`  |
| 561    | No file  | `9295486b44c9`  |
| 554    | No file  | `9295486b44c9`  |
| 542    | No file  | `9295486b44c9`  |
| 532    | No file  | `9295486b44c9`  |
| 531    | No file  | `9295486b44c9`  |
| 526    | No file  | `9295486b44c9`  |
| 521    | No file  | `9295486b44c9`  |
| 517    | No file  | `9295486b44c9`  |
| 510    | No file  | `9295486b44c9`  |
| 508    | No file  | `9295486b44c9`  |
| 504    | No file  | `9295486b44c9`  |
| 497    | No file  | `9295486b44c9`  |
| 491    | No file  | `9295486b44c9`  |
| 485    | No file  | `9295486b44c9`  |
| 478    | No file  | `9295486b44c9`  |
| 472    | No file  | `9295486b44c9`  |
| 466    | No file  | `9295486b44c9`  |
| 457    | No file  | `9295486b44c9`  |
| 452    | No file  | `9295486b44c9`  |
| 449    | No file  | `9295486b44c9`  |
| 435    | No file  | `9295486b44c9`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                                    |
| ---------------------------- | -------- | ----------------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | Every `characterstatic.dbss` key, so a character key without a row shows as plain text |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key` to a u32.

### File Layout

PABR with no row count: the squares run up to the string table, whose
offset the trailer holds.

| Offset         | Type                  | Field        | Notes                                                |
| -------------- | --------------------- | ------------ | ---------------------------------------------------- |
| `+0x00`        | char[4]               | magic        | ASCII `PABR`                                         |
| `+0x04`        | Square[..table_start] | squares      | Squares back to back until `table_start`; see Square |
| `squares+0x00` | String Table          | string_table | See String Table                                     |
| `EOF-0x08`     | u32                   | table_start  | Offset of the string table, where `squares` ends     |
| `EOF-0x04`     | u32                   | zero         | Always `0`                                           |

### Square (variable: 8 bytes + spawns)

| Offset  | Type               | Field       | Notes                                                       |
| ------- | ------------------ | ----------- | ----------------------------------------------------------- |
| `+0x00` | u16                | grid_x      | Field grid square column; see [Grid Squares](#grid-squares) |
| `+0x02` | u16                | grid_z      | Field grid square row                                       |
| `+0x04` | u32                | spawn_count | Number of `spawns`, at least `1`                            |
| `+0x08` | Spawn[spawn_count] | spawns      | See Spawn                                                   |

### Spawn (variable: 135 bytes + optional keys, lists and condition)

| Offset                 | Type                                 | Field                     | Notes                                                                                    |
| ---------------------- | ------------------------------------ | ------------------------- | ---------------------------------------------------------------------------------------- |
| `+0x00`                | u8                                   | is_spawnable              | `1` or `0`                                                                               |
| `+0x01`                | u16                                  | key_index                 | Spawn number within its sector and type; with the next four fields the XML `Key`         |
| `+0x03`                | i16                                  | key_sector_z              | Sector (12,800 units) row of the spawn's source file                                     |
| `+0x05`                | i16                                  | key_sector_x              | Sector column of the spawn's source file                                                 |
| `+0x07`                | u8                                   | key_type                  | Source file kind: `2` `_Monster.xml`, `3` `_Npc.xml`; `11` on 9 field 700 and 701 spawns |
| `+0x08`                | u8                                   | key_top_byte              | Top byte of the XML `Key`. `0` on every spawn                                            |
| `+0x09`                | f32                                  | position_x                | World position                                                                           |
| `+0x0D`                | f32                                  | position_y                | Height                                                                                   |
| `+0x11`                | f32                                  | position_z                |                                                                                          |
| `+0x15`                | u16                                  | spawn_range               | `0` on 95,587 spawns                                                                     |
| `+0x17`                | f32                                  | direction                 | Facing in radians                                                                        |
| `+0x1B`                | u8                                   | spawn_type                | `0` Normal, `1` Stable, `2` Hadum. `0` on every spawn                                    |
| `+0x1C`                | u8                                   | has_spawn_group           | `1` when `spawn_group_key` follows. `0` on every spawn                                   |
| `+0x1D`                | u16 if has_spawn_group = 1           | spawn_group_key           | XML `SpawnGroupKey`. No spawn has it                                                     |
| `spawn_group_key+0x00` | u8                                   | has_character             | `1` when `character_key` follows; see Notes                                              |
| `spawn_group_key+0x01` | u32 if has_character = 1             | character_key             | `characterstatic.dbss` key                                                               |
| `character_key+0x00`   | i32                                  | scene_sector_x            | Sector of a linked scene object; `0` with `scene_type` `0`                               |
| `character_key+0x04`   | i32                                  | scene_sector_y            |                                                                                          |
| `character_key+0x08`   | i32                                  | scene_sector_z            |                                                                                          |
| `character_key+0x0C`   | u16                                  | scene_type                | `2` on 720 spawns, else `0`                                                              |
| `character_key+0x0E`   | u16                                  | scene_index               | Object number in that sector                                                             |
| `character_key+0x10`   | u8                                   | spawn_quantity            | `1` on every spawn                                                                       |
| `character_key+0x11`   | u16                                  | stable_key                | `0` on every spawn                                                                       |
| `character_key+0x13`   | u16                                  | stable_out_key            | `0` on every spawn                                                                       |
| `character_key+0x15`   | u32                                  | boot_time                 | `0` on every spawn                                                                       |
| `character_key+0x19`   | u32                                  | boot_variable_time        | `0` on every spawn                                                                       |
| `character_key+0x1D`   | u32                                  | spawn_delay_time          | Milliseconds; `120000` or `60000`                                                        |
| `character_key+0x21`   | u32                                  | spawn_delay_variable_time | Milliseconds; a quarter of `spawn_delay_time` on every spawn                             |
| `character_key+0x25`   | u8                                   | is_spawn_on_boot          | `1` on every spawn                                                                       |
| `character_key+0x26`   | u8                                   | is_spawn_on_real_time     | `0` on every spawn                                                                       |
| `character_key+0x27`   | u8                                   | is_main_channel_sync      | `0` on every spawn                                                                       |
| `character_key+0x28`   | u8                                   | is_command_spawn          | `0` on every spawn                                                                       |
| `character_key+0x29`   | u8                                   | respawn_number            | `0` on all but 4 spawns                                                                  |
| `character_key+0x2A`   | u32                                  | spawn_squad_key           | `0` on every spawn                                                                       |
| `character_key+0x2E`   | u32                                  | event_object_key          | `157` on one spawn, else `0`                                                             |
| `character_key+0x32`   | u32                                  | interaction_event_key     | `0` on every spawn                                                                       |
| `character_key+0x36`   | u32                                  | live_world_event_key      | `4`, `7`, `98` and `207` on one spawn each, else `0`                                     |
| `character_key+0x3A`   | i16                                  | territory                 | `-1` for none; `0`, `1` or `2` on 758 spawns                                             |
| `character_key+0x3C`   | u32                                  | action_index              | NPC action                                                                               |
| `character_key+0x40`   | u16                                  | dialog_index              | NPC dialog                                                                               |
| `character_key+0x42`   | u64                                  | dialog_update_time        | Milliseconds; `0` on 94,727 spawns                                                       |
| `character_key+0x4A`   | i64                                  | team_no                   | `-1` on 3,135 spawns, `0` on most                                                        |
| `character_key+0x52`   | f32                                  | house_x                   | NPC home position; `0, 0, 0` on all but 1,035 spawns                                     |
| `character_key+0x56`   | f32                                  | house_y                   |                                                                                          |
| `character_key+0x5A`   | f32                                  | house_z                   |                                                                                          |
| `character_key+0x5E`   | u32                                  | waypoint_count            | Number of `waypoints`: `5` or `0`                                                        |
| `character_key+0x62`   | Waypoint[waypoint_count]             | waypoints                 | See Waypoint                                                                             |
| `waypoints+0x00`       | u16                                  | go_home_type              | `0`, `1` or `2`                                                                          |
| `waypoints+0x02`       | u32                                  | index_position_count      | Number of `index_positions`, `0` or `1`                                                  |
| `waypoints+0x06`       | Index Position[index_position_count] | index_positions           | See Index Position                                                                       |
| `index_positions+0x00` | u8                                   | has_condition             | `1` when `condition` follows, else `0`                                                   |
| `index_positions+0x01` | Spawn Condition if has_condition = 1 | condition                 | See Spawn Condition                                                                      |

### Waypoint (5 bytes)

| Offset  | Type | Field        | Notes                                                                                      |
| ------- | ---- | ------------ | ------------------------------------------------------------------------------------------ |
| `+0x00` | u8   | using_type   | `gc::SpawnWaypointUsingType`: `1` go home, `2` go back, `3` to `5` roaming 1 to 3; every list holds `1` to `5` in order |
| `+0x01` | i32  | waypoint_key | `0` for none; the go back key is the negated go home key on every spawn with both          |

### Index Position (18 bytes)

| Offset  | Type | Field      | Notes                 |
| ------- | ---- | ---------- | --------------------- |
| `+0x00` | u16  | page_index | `0` on all 34 entries |
| `+0x02` | f32  | x          | World position        |
| `+0x06` | f32  | y          |                       |
| `+0x0A` | f32  | z          |                       |
| `+0x0E` | f32  | direction  | Radians               |

### Spawn Condition (5 bytes)

| Offset  | Type | Field                | Notes                                    |
| ------- | ---- | -------------------- | ---------------------------------------- |
| `+0x00` | u8   | spawn_condition_type | `0` on all 64 entries                    |
| `+0x01` | i16  | spawn_start_hour     | `2` on 50 entries, `-1` on 13, `20` on 1 |
| `+0x03` | i16  | spawn_end_hour       | `22` on 50 entries, `-1` on 13, `2` on 1 |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                   |
| ------- | ------------------ | ------------ | ----------------------- |
| `+0x00` | u32                | string_count | `0` in every file       |
| `+0x04` | pstr[string_count] | strings      | No field reads a string |

Counts and values in the Notes cells are from the 1,433 cell files of
client 3482 (95,823 spawns).

## Layout 2

`character_key` is a u16.

### Spawn (variable: 135 bytes + optional keys, lists and condition)

| Offset                 | Type                                 | Field                     | Notes |
| ---------------------- | ------------------------------------ | ------------------------- | ----- |
| `+0x00`                | u8                                   | is_spawnable              |       |
| `+0x01`                | u16                                  | key_index                 |       |
| `+0x03`                | i16                                  | key_sector_z              |       |
| `+0x05`                | i16                                  | key_sector_x              |       |
| `+0x07`                | u8                                   | key_type                  |       |
| `+0x08`                | u8                                   | key_top_byte              |       |
| `+0x09`                | f32                                  | position_x                |       |
| `+0x0D`                | f32                                  | position_y                |       |
| `+0x11`                | f32                                  | position_z                |       |
| `+0x15`                | u16                                  | spawn_range               |       |
| `+0x17`                | f32                                  | direction                 |       |
| `+0x1B`                | u8                                   | spawn_type                |       |
| `+0x1C`                | u8                                   | has_spawn_group           |       |
| `+0x1D`                | u16 if has_spawn_group = 1           | spawn_group_key           |       |
| `spawn_group_key+0x00` | u8                                   | has_character             |       |
| `spawn_group_key+0x01` | u16 if has_character = 1             | character_key             |       |
| `character_key+0x00`   | i32                                  | scene_sector_x            |       |
| `character_key+0x04`   | i32                                  | scene_sector_y            |       |
| `character_key+0x08`   | i32                                  | scene_sector_z            |       |
| `character_key+0x0C`   | u16                                  | scene_type                |       |
| `character_key+0x0E`   | u16                                  | scene_index               |       |
| `character_key+0x10`   | u8                                   | spawn_quantity            |       |
| `character_key+0x11`   | u16                                  | stable_key                |       |
| `character_key+0x13`   | u16                                  | stable_out_key            |       |
| `character_key+0x15`   | u32                                  | boot_time                 |       |
| `character_key+0x19`   | u32                                  | boot_variable_time        |       |
| `character_key+0x1D`   | u32                                  | spawn_delay_time          |       |
| `character_key+0x21`   | u32                                  | spawn_delay_variable_time |       |
| `character_key+0x25`   | u8                                   | is_spawn_on_boot          |       |
| `character_key+0x26`   | u8                                   | is_spawn_on_real_time     |       |
| `character_key+0x27`   | u8                                   | is_main_channel_sync      |       |
| `character_key+0x28`   | u8                                   | is_command_spawn          |       |
| `character_key+0x29`   | u8                                   | respawn_number            |       |
| `character_key+0x2A`   | u32                                  | spawn_squad_key           |       |
| `character_key+0x2E`   | u32                                  | event_object_key          |       |
| `character_key+0x32`   | u32                                  | interaction_event_key     |       |
| `character_key+0x36`   | u32                                  | live_world_event_key      |       |
| `character_key+0x3A`   | i16                                  | territory                 |       |
| `character_key+0x3C`   | u32                                  | action_index              |       |
| `character_key+0x40`   | u16                                  | dialog_index              |       |
| `character_key+0x42`   | u64                                  | dialog_update_time        |       |
| `character_key+0x4A`   | i64                                  | team_no                   |       |
| `character_key+0x52`   | f32                                  | house_x                   |       |
| `character_key+0x56`   | f32                                  | house_y                   |       |
| `character_key+0x5A`   | f32                                  | house_z                   |       |
| `character_key+0x5E`   | u32                                  | waypoint_count            |       |
| `character_key+0x62`   | Waypoint[waypoint_count]             | waypoints                 |       |
| `waypoints+0x00`       | u16                                  | go_home_type              |       |
| `waypoints+0x02`       | u32                                  | index_position_count      |       |
| `waypoints+0x06`       | Index Position[index_position_count] | index_positions           |       |
| `index_positions+0x00` | u8                                   | has_condition             |       |
| `index_positions+0x01` | Spawn Condition if has_condition = 1 | condition                 |       |

## Layout 1

The file is only the squares: no `PABR` magic, string table or trailer. The
squares of `644_287.bss` are the same bytes on clients 794 and 805. Only the
File Layout differs from Layout 2.

### File Layout

| Offset  | Type          | Field   | Notes                                       |
| ------- | ------------- | ------- | ------------------------------------------- |
| `+0x00` | Square[..end] | squares | Squares back to back to the end of the file |

## Grid Squares

A field grid square is 3,700 world units on a side, counted from the
field's `world_start_x` and `world_start_z` in
[fieldinfo.bss](fieldinfo_bss.md): square (`grid_x`, `grid_z`) covers
`world_start_x + grid_x * 3700` up to the next square in x, and the same in
z. Field `1` starts at (-2,035,200, -1,113,600), the corner of sector
(-159, -87). On client 3482 every one of the 95,787 field `1` spawns lies
inside the square it is listed under, and 3,700 is the only square size
from 3,600.0 to 3,800.0 (in steps of 0.1) that places them all. The
[instancefield.dbss](../dbss/instancefield_dbss.md) loader of a private server on
client 1784 multiplies `field_grid_sector_count` by the same 3,700.

A cell file covers 7 x 7 squares, 25,900 units on a side: its name is its
first square, a multiple of 7 on both axes (the folder `7`), and every
square in `553_364.bss` has a `grid_x` of 553 to 559 and a `grid_z` of 364
to 370. This holds for all 1,433 files of client 3482.

The key's sector is the 12,800-unit sector of the spawn's source file
(`<sector_x>_0_<sector_z>_Npc.xml`); `position_x` and `position_z` fall
inside it on 95,785 of the 95,787 field `1` spawns.

## Field Names

The names follow the `SpawnPlacement` XML a private server on client 1784
compiles these files from (`Spawnplacement/MapData_real/1/<x>_0_<z>_<Kind>.xml`,
925,171 entries, most of them gathering points that the grid leaves out).
Its `Key` attribute is the spawn's eight key bytes read as a u64; 57,557 of
the 95,787 field `1` spawns of client 3482 have their key there. Matches
over those keys, by value:

| Field                                    | XML                                                         | Match (client 3482)                 |
| ---------------------------------------- | ----------------------------------------------------------- | ----------------------------------- |
| `is_spawnable`                           | `IsSpawnable`                                               | 57,301 of 57,557                    |
| `position_x`, `position_y`, `position_z` | `Position` `X`, `Y`, `Z`                                    | 57,346, 57,345 and 57,331 of 57,557 |
| `spawn_range`                            | `Position` `SpawnRange`                                     | 57,554 of 57,557                    |
| `direction`                              | `Direction`                                                 | 57,417 of 57,557                    |
| `character_key`                          | `UseSpawnGroup` `SpawnCharacterKey`                         | 57,434 of 57,557                    |
| `scene_sector_x` to `scene_index`        | `UseSpawnGroup` `SceneUID_X`, `_Y`, `_Z`, `_Type`, `_Index` | 214 of 217 each                     |
| `spawn_delay_time`                       | `SpawnDelay` `Time`                                         | 57,552 of 57,557                    |
| `spawn_delay_variable_time`              | `SpawnDelay` `VariableTime`                                 | 57,552 of 57,557                    |
| `respawn_number`                         | `ReSpawnNumber`                                             | 57,557 of 57,557, 3 of them not `0` |
| `event_object_key`                       | `EventObjectKey`                                            | 1 of 1                              |
| `live_world_event_key`                   | `LiveWorldEventKey`                                         | 1 of 1                              |
| `territory`                              | `Territory`                                                 | 745 of 745                          |
| `action_index`                           | `ActionIndex`                                               | 52,465 of 52,544                    |
| `dialog_index`                           | `DialogIndex`                                               | 30,303 of 30,309                    |
| `dialog_update_time`                     | `DialogUpdateTime`                                          | 1,041 of 1,041                      |
| `team_no`                                | `TeamNo`                                                    | 2,575 of 2,578                      |
| `house_x`, `house_y`, `house_z`          | `House` `X`, `Y`, `Z`                                       | 1,034 of 1,035                      |
| `waypoint_key` of `using_type` 1 and 2   | `gohome`, `goback`                                          | 764 of 766 each                     |
| `go_home_type`                           | `GoHomeType`                                                | 57,555 of 57,557                    |
| Index Position `x` to `direction`        | `SpawnIndexPosition` `X`, `Y`, `Z`, `Direction`             | 34 of 34                            |
| `spawn_start_hour`, `spawn_end_hour`     | `CustomSpawnCondition` `SpawnStartHour`, `SpawnEndHour`     | 64 of 64                            |

The misses are keys whose values differ between clients 1784 and 3482. `key_type`
follows the source file name: on the shared keys every `2` comes from a
`_Monster.xml` (715) and every `3` from a `_Npc.xml` (56,842).
`using_type` takes its names from the 2016 `gc::SpawnWaypointUsingType`
(`SWUT_GOHOME` 1, `SWUT_GOBACK` 2, `SWUT_ROAMING1` to `SWUT_ROAMING3` 3 to
5); slots 1 and 2 hold the XML `gohome` and `goback` keys. The grid
squares are the 2016 `gc::FieldGridSectorIndex` (u16 `_x`, u16 `_z`), and
the scene fields the 2016 `PASceneUID` (three i32 sector indexes and two
u16), whose u16 order (`m_nSceneIndex` then `m_nSceneType`) is the reverse
of what the XML values show.

The other fields hold one value on every spawn and in the XML, so the values
cannot place them. Their names were checked in the game code of client 1784,
which stores each field at the place the XML attribute has:

| Field                                       | XML                                               |
| ------------------------------------------- | ------------------------------------------------- |
| `spawn_type`, `spawn_group_key`             | `SpawnType`, `SpawnGroupKey`                      |
| `spawn_quantity`                            | `UseSpawnGroup` `SpawnQuantity`                   |
| `stable_key`, `stable_out_key`              | `StableKey`, `StableOutKey`                       |
| `boot_time`, `boot_variable_time`           | `SpawnDelay` `BootTime`, `BootVariableTime`       |
| `is_spawn_on_boot`, `is_spawn_on_real_time` | `SpawnDelay` `IsSpawnOnBoot`, `IsSpawnOnRealTime` |
| `is_main_channel_sync`, `is_command_spawn`  | `IsMainChannelSync`, `IsCommandSpawn`             |
| `spawn_squad_key`                           | `SpawnSquad` `SpawnSquadKey`                      |
| `interaction_event_key`                     | `interActionEventKey`                             |
| Index Position `page_index`                 | `SpawnIndexPosition` `PageIndex`                  |
| Spawn Condition `spawn_condition_type`      | `CustomSpawnCondition` `SpawnConditionType`       |

## Notes

- `has_character` is `0` on 47 spawns of client 3482 (38 in field `1`, the
  9 `key_type` `11` spawns of fields 700 and 701), and those spawns have no
  `character_key` bytes. In field `1` their XML entries name characters
  `986` (32 spawns), `759` (4) and `59622` (2), none of which has a
  `characterstatic.dbss` row on client 3482. The private server's copy on
  client 1784 also leaves out `23411` (296 spawns), which client 3482
  writes and has a row for. The key seems to be written only when the
  character exists when the file is built.
- The grid holds key types `2` and `3` only; the XML's gathering
  (`_Collect.xml`), vehicle and stable files have no spawns in it.
- On client 1784 field `1` has 1,015 cell files with 58,988 spawns.
- A cell whose spawns all have `has_character` `0` can fit Layouts 2 and 3 at
  once. The handler tries the layout of the open client first.
- [fieldgridinfo.bss](fieldgridinfo_bss.md) lists exactly the squares the
  cell files of its folder hold, and [fileinfo.bss](fileinfo_bss.md)
  exactly the cell files.

## Open Questions

### What `key_type` 11 Is

Fields 700 and 701 hold 9 spawns with `key_type` `11` and no character
(`3377553690460161` and up in `700/7/427_238.bss`). The 1784 XML of those
fields is not in the private server's files, so the source file kind of
type `11` is open.

### What `territory` Keys

`territory` matches the XML `Territory` on all 745 shared keys and is `0`,
`1` or `2` where set. Whether these are `territoryinfo.bss` keys (Balenos,
Serendia, Calpheon) is not checked against the positions yet.
