# `*.pac` Character Mesh Format

## Purpose

Skinned meshes of player classes, NPCs, monsters, mounts and their gear under `character/model/`. A file holds submeshes, each with three levels of detail; a vertex names up to four bones through the file's bone palette. A submesh's texture is its name plus `.dds` (546 of 548 sampled submeshes find one, in `character/texture/` or `object/texture/`). The Model tab of the browser draws LOD 0 of every submesh (`PAZ-Parser/par_mesh.py`) and poses it on its `.pab` skeleton with the vertex bone indices and weights. Byte `0x04` of the `PAR ` header is `0x03`. On client 3483 there are 97,645 `.pac` files: 18,117 of version 1, 12,077 of version 2, 67,450 of version 3, and one that is not a `PAR ` file (see Notes).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                         | Bytes   | Records                                            | Row bytes |
| ------ | -------------- | -------------------------------------------- | ------- | -------------------------------------------------- | --------- |
| 1      | 911 and later  | `pem_00_gtb_0033_01.pac`                     | 51,931  | 8 Bone, 3 Lod, 1,304 Vertex                        | 32        |
| 1      | 627 and later  | `pew_ew_hel_0031_haircut.pac`                | 125     | 4 Group, 4 Entry                                   | 17        |
| 1      | 1614 and later | `pfw_00_customizing_lip_left_down_pick.pac`  | 2,002   | 3 Lod, 47 Vertex                                   | 32        |
| 1      | 748 and later  | `psw_00_cts_0033.pac`                        | 586,120 | 128 Bone, 3 Lod, 19 Constraint Axis, 13,939 Vertex | 32        |
| 1      | 748 and later  | `psw_00_customizing_eye_right_down_pick.pac` | 2,014   | 3 Lod, 47 Vertex                                   | 32        |
| 1      | 2243 and later | `psw_10_lb_0057.pac`                         | 73,812  | 3 Lod, 5 Entry, 1,784 Vertex                       | 32        |
| 1      | 435 and later  | `pvw_00_customizing_body_rfinger4_pick.pac`  | 2,002   | 3 Lod, 49 Vertex                                   | 32        |

| Layout | File                                         | Known             | Unknown           |
| ------ | -------------------------------------------- | ----------------- | ----------------- |
| 1      | `pem_00_gtb_0033_01.pac`                     | 41,478 B (79.9%)  | 10,453 B (20.1%)  |
| 1      | `pew_ew_hel_0031_haircut.pac`                | 42 B (33.6%)      | 83 B (66.4%)      |
| 1      | `pfw_00_customizing_lip_left_down_pick.pac`  | 1,605 B (80.2%)   | 397 B (19.8%)     |
| 1      | `psw_00_cts_0033.pac`                        | 474,571 B (81.0%) | 111,549 B (19.0%) |
| 1      | `psw_00_customizing_eye_right_down_pick.pac` | 1,617 B (80.3%)   | 397 B (19.7%)     |
| 1      | `psw_10_lb_0057.pac`                         | 59,430 B (80.5%)  | 14,382 B (19.5%)  |
| 1      | `pvw_00_customizing_body_rfinger4_pick.pac`  | 1,589 B (79.4%)   | 413 B (20.6%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `a46514ea19bf`  |
| 3561   | Layout 1 | `a46514ea19bf`  |
| 3537   | Layout 1 | `a46514ea19bf`  |
| 3483   | Layout 1 | `a46514ea19bf`  |
| 3482   | Layout 1 | `a46514ea19bf`  |
| 3474   | Layout 1 | `a46514ea19bf`  |
| 3473   | Layout 1 | `a46514ea19bf`  |
| 3464   | Layout 1 | `a46514ea19bf`  |
| 3458   | Layout 1 | `a46514ea19bf`  |
| 3454   | Layout 1 | `a46514ea19bf`  |
| 3444   | Layout 1 | `a46514ea19bf`  |
| 3435   | Layout 1 | `a46514ea19bf`  |
| 3426   | Layout 1 | `a46514ea19bf`  |
| 3418   | Layout 1 | `a46514ea19bf`  |
| 3412   | Layout 1 | `a46514ea19bf`  |
| 3402   | Layout 1 | `a46514ea19bf`  |
| 3396   | Layout 1 | `a46514ea19bf`  |
| 3387   | Layout 1 | `a46514ea19bf`  |
| 3381   | Layout 1 | `a46514ea19bf`  |
| 3373   | Layout 1 | `a46514ea19bf`  |
| 3364   | Layout 1 | `a46514ea19bf`  |
| 3356   | Layout 1 | `a46514ea19bf`  |
| 3349   | Layout 1 | `a46514ea19bf`  |
| 3342   | Layout 1 | `a46514ea19bf`  |
| 3335   | Layout 1 | `a46514ea19bf`  |
| 3326   | Layout 1 | `a46514ea19bf`  |
| 3321   | Layout 1 | `a46514ea19bf`  |
| 3314   | Layout 1 | `a46514ea19bf`  |
| 3303   | Layout 1 | `a46514ea19bf`  |
| 3302   | Layout 1 | `a46514ea19bf`  |
| 3293   | Layout 1 | `a46514ea19bf`  |
| 3283   | Layout 1 | `a46514ea19bf`  |
| 3275   | Layout 1 | `a46514ea19bf`  |
| 3267   | Layout 1 | `a46514ea19bf`  |
| 3258   | Layout 1 | `a46514ea19bf`  |
| 3251   | Layout 1 | `a46514ea19bf`  |
| 3242   | Layout 1 | `a46514ea19bf`  |
| 3235   | Layout 1 | `a46514ea19bf`  |
| 3229   | Layout 1 | `a46514ea19bf`  |
| 3212   | Layout 1 | `a46514ea19bf`  |
| 3203   | Layout 1 | `a46514ea19bf`  |
| 3193   | Layout 1 | `a46514ea19bf`  |
| 3186   | Layout 1 | `a46514ea19bf`  |
| 3177   | Layout 1 | `a46514ea19bf`  |
| 3169   | Layout 1 | `a46514ea19bf`  |
| 3158   | Layout 1 | `a46514ea19bf`  |
| 3151   | Layout 1 | `a46514ea19bf`  |
| 3144   | Layout 1 | `a46514ea19bf`  |
| 3133   | Layout 1 | `a46514ea19bf`  |
| 3125   | Layout 1 | `a46514ea19bf`  |
| 3118   | Layout 1 | `a46514ea19bf`  |
| 3111   | Layout 1 | `a46514ea19bf`  |
| 3103   | Layout 1 | `a46514ea19bf`  |
| 3095   | Layout 1 | `a46514ea19bf`  |
| 3086   | Layout 1 | `a46514ea19bf`  |
| 3072   | Layout 1 | `a46514ea19bf`  |
| 3062   | Layout 1 | `a46514ea19bf`  |
| 3052   | Layout 1 | `a46514ea19bf`  |
| 3045   | Layout 1 | `a46514ea19bf`  |
| 3037   | Layout 1 | `a46514ea19bf`  |
| 3030   | Layout 1 | `a46514ea19bf`  |
| 3021   | Layout 1 | `a46514ea19bf`  |
| 3012   | Layout 1 | `a46514ea19bf`  |
| 3002   | Layout 1 | `a46514ea19bf`  |
| 2995   | Layout 1 | `a46514ea19bf`  |
| 2987   | Layout 1 | `a46514ea19bf`  |
| 2978   | Layout 1 | `a46514ea19bf`  |
| 2970   | Layout 1 | `a46514ea19bf`  |
| 2959   | Layout 1 | `a46514ea19bf`  |
| 2951   | Layout 1 | `a46514ea19bf`  |
| 2942   | Layout 1 | `a46514ea19bf`  |
| 2935   | Layout 1 | `a46514ea19bf`  |
| 2932   | Layout 1 | `a46514ea19bf`  |
| 2923   | Layout 1 | `a46514ea19bf`  |
| 2919   | Layout 1 | `a46514ea19bf`  |
| 2907   | Layout 1 | `a46514ea19bf`  |
| 2900   | Layout 1 | `a46514ea19bf`  |
| 2891   | Layout 1 | `a46514ea19bf`  |
| 2882   | Layout 1 | `a46514ea19bf`  |
| 2872   | Layout 1 | `a46514ea19bf`  |
| 2863   | Layout 1 | `a46514ea19bf`  |
| 2855   | Layout 1 | `a46514ea19bf`  |
| 2849   | Layout 1 | `a46514ea19bf`  |
| 2844   | Layout 1 | `a46514ea19bf`  |
| 2834   | Layout 1 | `a46514ea19bf`  |
| 2825   | Layout 1 | `a46514ea19bf`  |
| 2819   | Layout 1 | `a46514ea19bf`  |
| 2811   | Layout 1 | `a46514ea19bf`  |
| 2803   | Layout 1 | `a46514ea19bf`  |
| 2794   | Layout 1 | `a46514ea19bf`  |
| 2783   | Layout 1 | `a46514ea19bf`  |
| 2774   | Layout 1 | `a46514ea19bf`  |
| 2765   | Layout 1 | `a46514ea19bf`  |
| 2756   | Layout 1 | `a46514ea19bf`  |
| 2750   | Layout 1 | `a46514ea19bf`  |
| 2743   | Layout 1 | `a46514ea19bf`  |
| 2736   | Layout 1 | `a46514ea19bf`  |
| 2726   | Layout 1 | `a46514ea19bf`  |
| 2717   | Layout 1 | `a46514ea19bf`  |
| 2709   | Layout 1 | `a46514ea19bf`  |
| 2703   | Layout 1 | `a46514ea19bf`  |
| 2695   | Layout 1 | `a46514ea19bf`  |
| 2684   | Layout 1 | `a46514ea19bf`  |
| 2672   | Layout 1 | `a46514ea19bf`  |
| 2665   | Layout 1 | `a46514ea19bf`  |
| 2657   | Layout 1 | `a46514ea19bf`  |
| 2649   | Layout 1 | `a46514ea19bf`  |
| 2644   | Layout 1 | `a46514ea19bf`  |
| 2637   | Layout 1 | `a46514ea19bf`  |
| 2629   | Layout 1 | `a46514ea19bf`  |
| 2619   | Layout 1 | `a46514ea19bf`  |
| 2612   | Layout 1 | `a46514ea19bf`  |
| 2606   | Layout 1 | `a46514ea19bf`  |
| 2602   | Layout 1 | `a46514ea19bf`  |
| 2601   | Layout 1 | `a46514ea19bf`  |
| 2592   | Layout 1 | `a46514ea19bf`  |
| 2583   | Layout 1 | `a46514ea19bf`  |
| 2575   | Layout 1 | `a46514ea19bf`  |
| 2567   | Layout 1 | `a46514ea19bf`  |
| 2560   | Layout 1 | `a46514ea19bf`  |
| 2553   | Layout 1 | `a46514ea19bf`  |
| 2545   | Layout 1 | `a46514ea19bf`  |
| 2538   | Layout 1 | `a46514ea19bf`  |
| 2529   | Layout 1 | `a46514ea19bf`  |
| 2519   | Layout 1 | `a46514ea19bf`  |
| 2513   | Layout 1 | `a46514ea19bf`  |
| 2510   | Layout 1 | `a46514ea19bf`  |
| 2507   | Layout 1 | `a46514ea19bf`  |
| 2503   | Layout 1 | `a46514ea19bf`  |
| 2498   | Layout 1 | `a46514ea19bf`  |
| 2492   | Layout 1 | `a46514ea19bf`  |
| 2487   | Layout 1 | `a46514ea19bf`  |
| 2480   | Layout 1 | `a46514ea19bf`  |
| 2474   | Layout 1 | `a46514ea19bf`  |
| 2468   | Layout 1 | `a46514ea19bf`  |
| 2460   | Layout 1 | `a46514ea19bf`  |
| 2453   | Layout 1 | `a46514ea19bf`  |
| 2444   | Layout 1 | `a46514ea19bf`  |
| 2438   | Layout 1 | `a46514ea19bf`  |
| 2434   | Layout 1 | `a46514ea19bf`  |
| 2429   | Layout 1 | `a46514ea19bf`  |
| 2421   | Layout 1 | `a46514ea19bf`  |
| 2414   | Layout 1 | `a46514ea19bf`  |
| 2407   | Layout 1 | `a46514ea19bf`  |
| 2401   | Layout 1 | `a46514ea19bf`  |
| 2397   | Layout 1 | `a46514ea19bf`  |
| 2393   | Layout 1 | `a46514ea19bf`  |
| 2384   | Layout 1 | `a46514ea19bf`  |
| 2378   | Layout 1 | `a46514ea19bf`  |
| 2372   | Layout 1 | `a46514ea19bf`  |
| 2358   | Layout 1 | `a46514ea19bf`  |
| 2352   | Layout 1 | `a46514ea19bf`  |
| 2347   | Layout 1 | `a46514ea19bf`  |
| 2343   | Layout 1 | `a46514ea19bf`  |
| 2335   | Layout 1 | `a46514ea19bf`  |
| 2327   | Layout 1 | `a46514ea19bf`  |
| 2324   | Layout 1 | `a46514ea19bf`  |
| 2319   | Layout 1 | `a46514ea19bf`  |
| 2313   | Layout 1 | `a46514ea19bf`  |
| 2308   | Layout 1 | `a46514ea19bf`  |
| 2302   | Layout 1 | `a46514ea19bf`  |
| 2295   | Layout 1 | `a46514ea19bf`  |
| 2290   | Layout 1 | `a46514ea19bf`  |
| 2284   | Layout 1 | `a46514ea19bf`  |
| 2276   | Layout 1 | `a46514ea19bf`  |
| 2269   | Layout 1 | `a46514ea19bf`  |
| 2259   | Layout 1 | `a46514ea19bf`  |
| 2250   | Layout 1 | `a46514ea19bf`  |
| 2243   | Layout 1 | `a46514ea19bf`  |
| 2235   | Layout 1 | `a46514ea19bf`  |
| 2229   | Layout 1 | `a46514ea19bf`  |
| 2224   | Layout 1 | `a46514ea19bf`  |
| 2218   | Layout 1 | `a46514ea19bf`  |
| 2215   | Layout 1 | `a46514ea19bf`  |
| 2207   | Layout 1 | `a46514ea19bf`  |
| 2203   | Layout 1 | `a46514ea19bf`  |
| 2196   | Layout 1 | `a46514ea19bf`  |
| 2192   | Layout 1 | `a46514ea19bf`  |
| 2189   | Layout 1 | `a46514ea19bf`  |
| 2183   | Layout 1 | `a46514ea19bf`  |
| 2179   | Layout 1 | `a46514ea19bf`  |
| 2171   | Layout 1 | `a46514ea19bf`  |
| 2163   | Layout 1 | `a46514ea19bf`  |
| 2156   | Layout 1 | `a46514ea19bf`  |
| 2151   | Layout 1 | `a46514ea19bf`  |
| 2147   | Layout 1 | `a46514ea19bf`  |
| 2142   | Layout 1 | `a46514ea19bf`  |
| 2138   | Layout 1 | `a46514ea19bf`  |
| 2134   | Layout 1 | `a46514ea19bf`  |
| 2130   | Layout 1 | `a46514ea19bf`  |
| 2122   | Layout 1 | `a46514ea19bf`  |
| 2107   | Layout 1 | `a46514ea19bf`  |
| 2098   | Layout 1 | `a46514ea19bf`  |
| 2089   | Layout 1 | `a46514ea19bf`  |
| 2081   | Layout 1 | `a46514ea19bf`  |
| 2073   | Layout 1 | `a46514ea19bf`  |
| 2067   | Layout 1 | `a46514ea19bf`  |
| 2063   | Layout 1 | `a46514ea19bf`  |
| 2059   | Layout 1 | `a46514ea19bf`  |
| 2052   | Layout 1 | `a46514ea19bf`  |
| 2044   | Layout 1 | `a46514ea19bf`  |
| 2039   | Layout 1 | `a46514ea19bf`  |
| 2032   | Layout 1 | `a46514ea19bf`  |
| 2025   | Layout 1 | `a46514ea19bf`  |
| 2011   | Layout 1 | `a46514ea19bf`  |
| 2005   | Layout 1 | `a46514ea19bf`  |
| 2000   | Layout 1 | `a46514ea19bf`  |
| 1996   | Layout 1 | `a46514ea19bf`  |
| 1991   | Layout 1 | `a46514ea19bf`  |
| 1985   | Layout 1 | `a46514ea19bf`  |
| 1980   | Layout 1 | `a46514ea19bf`  |
| 1969   | Layout 1 | `a46514ea19bf`  |
| 1964   | Layout 1 | `a46514ea19bf`  |
| 1958   | Layout 1 | `a46514ea19bf`  |
| 1950   | Layout 1 | `a46514ea19bf`  |
| 1945   | Layout 1 | `a46514ea19bf`  |
| 1937   | Layout 1 | `a46514ea19bf`  |
| 1933   | Layout 1 | `a46514ea19bf`  |
| 1927   | Layout 1 | `a46514ea19bf`  |
| 1921   | Layout 1 | `a46514ea19bf`  |
| 1914   | Layout 1 | `a46514ea19bf`  |
| 1908   | Layout 1 | `a46514ea19bf`  |
| 1897   | Layout 1 | `a46514ea19bf`  |
| 1892   | Layout 1 | `a46514ea19bf`  |
| 1886   | Layout 1 | `a46514ea19bf`  |
| 1881   | Layout 1 | `a46514ea19bf`  |
| 1871   | Layout 1 | `a46514ea19bf`  |
| 1866   | Layout 1 | `a46514ea19bf`  |
| 1862   | Layout 1 | `a46514ea19bf`  |
| 1854   | Layout 1 | `a46514ea19bf`  |
| 1846   | Layout 1 | `a46514ea19bf`  |
| 1838   | Layout 1 | `a46514ea19bf`  |
| 1832   | Layout 1 | `a46514ea19bf`  |
| 1826   | Layout 1 | `a46514ea19bf`  |
| 1822   | Layout 1 | `a46514ea19bf`  |
| 1818   | Layout 1 | `a46514ea19bf`  |
| 1804   | Layout 1 | `a46514ea19bf`  |
| 1794   | Layout 1 | `a46514ea19bf`  |
| 1790   | Layout 1 | `a46514ea19bf`  |
| 1784   | Layout 1 | `a46514ea19bf`  |
| 1774   | Layout 1 | `a46514ea19bf`  |
| 1771   | Layout 1 | `a46514ea19bf`  |
| 1762   | Layout 1 | `a46514ea19bf`  |
| 1759   | Layout 1 | `a46514ea19bf`  |
| 1754   | Layout 1 | `a46514ea19bf`  |
| 1749   | Layout 1 | `a46514ea19bf`  |
| 1743   | Layout 1 | `a46514ea19bf`  |
| 1737   | Layout 1 | `a46514ea19bf`  |
| 1731   | Layout 1 | `a46514ea19bf`  |
| 1725   | Layout 1 | `a46514ea19bf`  |
| 1717   | Layout 1 | `a46514ea19bf`  |
| 1710   | Layout 1 | `a46514ea19bf`  |
| 1704   | Layout 1 | `a46514ea19bf`  |
| 1698   | Layout 1 | `a46514ea19bf`  |
| 1690   | Layout 1 | `a46514ea19bf`  |
| 1685   | Layout 1 | `a46514ea19bf`  |
| 1680   | Layout 1 | `a46514ea19bf`  |
| 1674   | Layout 1 | `a46514ea19bf`  |
| 1668   | Layout 1 | `a46514ea19bf`  |
| 1659   | Layout 1 | `a46514ea19bf`  |
| 1649   | Layout 1 | `a46514ea19bf`  |
| 1642   | Layout 1 | `a46514ea19bf`  |
| 1636   | Layout 1 | `a46514ea19bf`  |
| 1628   | Layout 1 | `a46514ea19bf`  |
| 1622   | Layout 1 | `a46514ea19bf`  |
| 1614   | Layout 1 | `a46514ea19bf`  |
| 1608   | Layout 1 | `a46514ea19bf`  |
| 1602   | Layout 1 | `a46514ea19bf`  |
| 1598   | Layout 1 | `a46514ea19bf`  |
| 1594   | Layout 1 | `a46514ea19bf`  |
| 1590   | Layout 1 | `a46514ea19bf`  |
| 1587   | Layout 1 | `a46514ea19bf`  |
| 1584   | Layout 1 | `a46514ea19bf`  |
| 1579   | Layout 1 | `a46514ea19bf`  |
| 1572   | Layout 1 | `a46514ea19bf`  |
| 1565   | Layout 1 | `a46514ea19bf`  |
| 1559   | Layout 1 | `a46514ea19bf`  |
| 1554   | Layout 1 | `a46514ea19bf`  |
| 1547   | Layout 1 | `a46514ea19bf`  |
| 1537   | Layout 1 | `a46514ea19bf`  |
| 1529   | Layout 1 | `a46514ea19bf`  |
| 1524   | Layout 1 | `a46514ea19bf`  |
| 1519   | Layout 1 | `a46514ea19bf`  |
| 1509   | Layout 1 | `a46514ea19bf`  |
| 1506   | Layout 1 | `a46514ea19bf`  |
| 1504   | Layout 1 | `a46514ea19bf`  |
| 1500   | Layout 1 | `a46514ea19bf`  |
| 1493   | Layout 1 | `a46514ea19bf`  |
| 1489   | Layout 1 | `a46514ea19bf`  |
| 1485   | Layout 1 | `a46514ea19bf`  |
| 1481   | Layout 1 | `a46514ea19bf`  |
| 1474   | Layout 1 | `a46514ea19bf`  |
| 1466   | Layout 1 | `a46514ea19bf`  |
| 1462   | Layout 1 | `a46514ea19bf`  |
| 1459   | Layout 1 | `a46514ea19bf`  |
| 1453   | Layout 1 | `a46514ea19bf`  |
| 1450   | Layout 1 | `a46514ea19bf`  |
| 1445   | Layout 1 | `a46514ea19bf`  |
| 1439   | Layout 1 | `a46514ea19bf`  |
| 1433   | Layout 1 | `a46514ea19bf`  |
| 1430   | Layout 1 | `a46514ea19bf`  |
| 1426   | Layout 1 | `a46514ea19bf`  |
| 1421   | Layout 1 | `a46514ea19bf`  |
| 1417   | Layout 1 | `a46514ea19bf`  |
| 1416   | Layout 1 | `a46514ea19bf`  |
| 1409   | Layout 1 | `a46514ea19bf`  |
| 1405   | Layout 1 | `a46514ea19bf`  |
| 1401   | Layout 1 | `a46514ea19bf`  |
| 1396   | Layout 1 | `a46514ea19bf`  |
| 1391   | Layout 1 | `a46514ea19bf`  |
| 1390   | Layout 1 | `a46514ea19bf`  |
| 1386   | Layout 1 | `a46514ea19bf`  |
| 1381   | Layout 1 | `a46514ea19bf`  |
| 1379   | Layout 1 | `a46514ea19bf`  |
| 1372   | Layout 1 | `a46514ea19bf`  |
| 1366   | Layout 1 | `a46514ea19bf`  |
| 1364   | Layout 1 | `a46514ea19bf`  |
| 1363   | Layout 1 | `a46514ea19bf`  |
| 1360   | Layout 1 | `a46514ea19bf`  |
| 1358   | Layout 1 | `a46514ea19bf`  |
| 1355   | Layout 1 | `a46514ea19bf`  |
| 1351   | Layout 1 | `a46514ea19bf`  |
| 1348   | Layout 1 | `a46514ea19bf`  |
| 1346   | Layout 1 | `a46514ea19bf`  |
| 1341   | Layout 1 | `a46514ea19bf`  |
| 1340   | Layout 1 | `a46514ea19bf`  |
| 1338   | Layout 1 | `a46514ea19bf`  |
| 1335   | Layout 1 | `a46514ea19bf`  |
| 1333   | Layout 1 | `a46514ea19bf`  |
| 1329   | Layout 1 | `a46514ea19bf`  |
| 1327   | Layout 1 | `a46514ea19bf`  |
| 1324   | Layout 1 | `a46514ea19bf`  |
| 1321   | Layout 1 | `a46514ea19bf`  |
| 1319   | Layout 1 | `a46514ea19bf`  |
| 1318   | Layout 1 | `a46514ea19bf`  |
| 1316   | Layout 1 | `a46514ea19bf`  |
| 1313   | Layout 1 | `a46514ea19bf`  |
| 1311   | Layout 1 | `a46514ea19bf`  |
| 1309   | Layout 1 | `a46514ea19bf`  |
| 1304   | Layout 1 | `a46514ea19bf`  |
| 1292   | Layout 1 | `a46514ea19bf`  |
| 1286   | Layout 1 | `a46514ea19bf`  |
| 1280   | Layout 1 | `a46514ea19bf`  |
| 1276   | Layout 1 | `a46514ea19bf`  |
| 1267   | Layout 1 | `a46514ea19bf`  |
| 1261   | Layout 1 | `a46514ea19bf`  |
| 1256   | Layout 1 | `a46514ea19bf`  |
| 1250   | Layout 1 | `a46514ea19bf`  |
| 1246   | Layout 1 | `a46514ea19bf`  |
| 1239   | Layout 1 | `a46514ea19bf`  |
| 1230   | Layout 1 | `a46514ea19bf`  |
| 1226   | Layout 1 | `a46514ea19bf`  |
| 1220   | Layout 1 | `a46514ea19bf`  |
| 1217   | Layout 1 | `a46514ea19bf`  |
| 1211   | Layout 1 | `a46514ea19bf`  |
| 1210   | Layout 1 | `a46514ea19bf`  |
| 1208   | Layout 1 | `a46514ea19bf`  |
| 1203   | Layout 1 | `a46514ea19bf`  |
| 1197   | Layout 1 | `a46514ea19bf`  |
| 1194   | Layout 1 | `a46514ea19bf`  |
| 1192   | Layout 1 | `a46514ea19bf`  |
| 1187   | Layout 1 | `a46514ea19bf`  |
| 1183   | Layout 1 | `a46514ea19bf`  |
| 1177   | Layout 1 | `a46514ea19bf`  |
| 1173   | Layout 1 | `a46514ea19bf`  |
| 1167   | Layout 1 | `a46514ea19bf`  |
| 1164   | Layout 1 | `a46514ea19bf`  |
| 1156   | Layout 1 | `a46514ea19bf`  |
| 1149   | Layout 1 | `a46514ea19bf`  |
| 1144   | Layout 1 | `a46514ea19bf`  |
| 1137   | Layout 1 | `a46514ea19bf`  |
| 1132   | Layout 1 | `a46514ea19bf`  |
| 1127   | Layout 1 | `a46514ea19bf`  |
| 1122   | Layout 1 | `a46514ea19bf`  |
| 1118   | Layout 1 | `a46514ea19bf`  |
| 1114   | Layout 1 | `a46514ea19bf`  |
| 1109   | Layout 1 | `a46514ea19bf`  |
| 1102   | Layout 1 | `a46514ea19bf`  |
| 1096   | Layout 1 | `a46514ea19bf`  |
| 1088   | Layout 1 | `a46514ea19bf`  |
| 1081   | Layout 1 | `a46514ea19bf`  |
| 1076   | Layout 1 | `a46514ea19bf`  |
| 1069   | Layout 1 | `a46514ea19bf`  |
| 1064   | Layout 1 | `a46514ea19bf`  |
| 1058   | Layout 1 | `a46514ea19bf`  |
| 1051   | Layout 1 | `a46514ea19bf`  |
| 1044   | Layout 1 | `a46514ea19bf`  |
| 1036   | Layout 1 | `a46514ea19bf`  |
| 1026   | Layout 1 | `a46514ea19bf`  |
| 1016   | Layout 1 | `a46514ea19bf`  |
| 1009   | Layout 1 | `a46514ea19bf`  |
| 1005   | Layout 1 | `a46514ea19bf`  |
| 1000   | Layout 1 | `a46514ea19bf`  |
| 998    | Layout 1 | `a46514ea19bf`  |
| 990    | Layout 1 | `a46514ea19bf`  |
| 979    | Layout 1 | `a46514ea19bf`  |
| 972    | Layout 1 | `a46514ea19bf`  |
| 963    | Layout 1 | `a46514ea19bf`  |
| 955    | Layout 1 | `a46514ea19bf`  |
| 946    | Layout 1 | `a46514ea19bf`  |
| 938    | Layout 1 | `a46514ea19bf`  |
| 927    | Layout 1 | `a46514ea19bf`  |
| 911    | Layout 1 | `a46514ea19bf`  |
| 904    | Layout 1 | `a46514ea19bf`  |
| 899    | Layout 1 | `a46514ea19bf`  |
| 894    | Layout 1 | `a46514ea19bf`  |
| 885    | Layout 1 | `a46514ea19bf`  |
| 879    | Layout 1 | `a46514ea19bf`  |
| 872    | Layout 1 | `a46514ea19bf`  |
| 864    | Layout 1 | `a46514ea19bf`  |
| 855    | Layout 1 | `a46514ea19bf`  |
| 853    | Layout 1 | `a46514ea19bf`  |
| 845    | Layout 1 | `a46514ea19bf`  |
| 837    | Layout 1 | `a46514ea19bf`  |
| 829    | Layout 1 | `a46514ea19bf`  |
| 822    | Layout 1 | `a46514ea19bf`  |
| 814    | Layout 1 | `a46514ea19bf`  |
| 805    | Layout 1 | `a46514ea19bf`  |
| 794    | Layout 1 | `a46514ea19bf`  |
| 787    | Layout 1 | `a46514ea19bf`  |
| 780    | Layout 1 | `a46514ea19bf`  |
| 771    | Layout 1 | `a46514ea19bf`  |
| 760    | Layout 1 | `a46514ea19bf`  |
| 748    | Layout 1 | `a46514ea19bf`  |
| 741    | Layout 1 | `a46514ea19bf`  |
| 736    | Layout 1 | `a46514ea19bf`  |
| 731    | Layout 1 | `a46514ea19bf`  |
| 723    | Layout 1 | `a46514ea19bf`  |
| 711    | Layout 1 | `a46514ea19bf`  |
| 707    | Layout 1 | `a46514ea19bf`  |
| 697    | Layout 1 | `a46514ea19bf`  |
| 689    | Layout 1 | `a46514ea19bf`  |
| 683    | Layout 1 | `a46514ea19bf`  |
| 678    | Layout 1 | `a46514ea19bf`  |
| 670    | Layout 1 | `a46514ea19bf`  |
| 661    | Layout 1 | `a46514ea19bf`  |
| 656    | Layout 1 | `a46514ea19bf`  |
| 652    | Layout 1 | `a46514ea19bf`  |
| 643    | Layout 1 | `a46514ea19bf`  |
| 637    | Layout 1 | `a46514ea19bf`  |
| 630    | Layout 1 | `a46514ea19bf`  |
| 627    | Layout 1 | `a46514ea19bf`  |
| 621    | Layout 1 | `a46514ea19bf`  |
| 617    | Layout 1 | `a46514ea19bf`  |
| 615    | Layout 1 | `a46514ea19bf`  |
| 606    | Layout 1 | `a46514ea19bf`  |
| 599    | Layout 1 | `a46514ea19bf`  |
| 592    | Layout 1 | `a46514ea19bf`  |
| 586    | Layout 1 | `a46514ea19bf`  |
| 577    | Layout 1 | `a46514ea19bf`  |
| 569    | Layout 1 | `a46514ea19bf`  |
| 561    | Layout 1 | `a46514ea19bf`  |
| 554    | Layout 1 | `a46514ea19bf`  |
| 542    | Layout 1 | `a46514ea19bf`  |
| 532    | Layout 1 | `a46514ea19bf`  |
| 531    | Layout 1 | `a46514ea19bf`  |
| 526    | Layout 1 | `a46514ea19bf`  |
| 521    | Layout 1 | `a46514ea19bf`  |
| 517    | Layout 1 | `a46514ea19bf`  |
| 510    | Layout 1 | `a46514ea19bf`  |
| 508    | Layout 1 | `a46514ea19bf`  |
| 504    | Layout 1 | `a46514ea19bf`  |
| 497    | Layout 1 | `a46514ea19bf`  |
| 491    | Layout 1 | `a46514ea19bf`  |
| 485    | Layout 1 | `a46514ea19bf`  |
| 478    | Layout 1 | `a46514ea19bf`  |
| 472    | Layout 1 | `a46514ea19bf`  |
| 466    | Layout 1 | `a46514ea19bf`  |
| 457    | Layout 1 | `a46514ea19bf`  |
| 452    | Layout 1 | `a46514ea19bf`  |
| 449    | Layout 1 | `a46514ea19bf`  |
| 435    | Layout 1 | `a46514ea19bf`  |

<!-- versions:end -->

## Companion Files

None read. The skeleton the bone ids belong to is a separate [`.pab`](skeleton_pab.md) file; a mesh does not name it, and its Finding a Mesh's Skeleton section has the folder rule that finds it.

## Layout 1

### File Layout

| Offset                       | Type                          | Field                      | Notes |
| ---------------------------- | ----------------------------- | -------------------------- | ----- |
| `+0x00`                      | char[4]                       | magic                      | ASCII `PAR ` |
| `+0x04`                      | u8                            | kind                       | `0x03` on every `PAR` `.pac` |
| `+0x05`                      | u8                            | version                    | `1`, `2` or `3`; version 1 has no Own Bones |
| `+0x06`                      | bytes[10]                     | unknown_06                 | `00 01 02 03 04 05 06 07 08 09` on 2,497 of 2,500 sampled files (client 3483); `00 00 01 02 03 04 05 06 07 08` on 3 |
| `+0x10`                      | Own Bones if version != 1     | own_bones                  |  |
| `own_bones+0x00`             | u8                            | palette_count              |  |
| `own_bones+0x01`             | u32[palette_count]            | bone_palette               | Bone ids; a vertex's `bone_indices` index this list |
| `bone_palette+0x00`          | u8                            | unknown_list_count         | `0` on 1,508 of 2,500 sampled files |
| `bone_palette+0x01`          | u8[unknown_list_count]        | unknown_list               | `0, 1, 2, ...` counting up from 0 in the most frequent sampled values |
| `unknown_list+0x00`          | bytes[8]                      | unknown_after_unknown_list | Two equal u32 values in the most frequent sampled values (`06 00 00 00 06 00 00 00`) |
| `unknown_list+0x08`          | u16                           | submesh_count              | `0` on the 493 placeholder files |
| `unknown_list+0x0A`          | Submesh[submesh_count]        | submeshes                  |  |
| `submeshes+0x00`             | f32[3]                        | bounds_min                 | Equals the smallest LOD 0 vertex x, y, z on 79,514 of 97,151 meshes with vertices |
| `submeshes+0x0C`             | f32[3]                        | bounds_max                 | Equals the largest LOD 0 vertex x, y, z on the same meshes |
| `submeshes+0x18`             | u8                            | group_count                | `0` on 72,540 of 97,644 files (client 3483) |
| `submeshes+0x19`             | Group[group_count]            | groups                     |  |

### Own Bones (variable: 4 bytes + bones)

Versions 2 and 3.

| Offset             | Type                               | Field         | Notes |
| ------------------ | ---------------------------------- | ------------- | ----- |
| `+0x00`            | u32                                | has_own_bones | `1` on 144 files (client 3483), among them `_0033` weapons (`pem_00_gtb_0033_01.pac`); `0` on the rest |
| `+0x04`            | u32 if has_own_bones = 1           | bone_count    |  |
| `bone_count+0x00`  | Bone[bone_count] if has_own_bones = 1 | bones      |  |

### Bone (variable: 306 bytes + constraint axes)

The Bone of a [`.pab` skeleton](skeleton_pab.md) without the name. The 9,027 bones of the 144 files on client 3483 back each reading below.

| Offset   | Type                                   | Field                 | Notes |
| -------- | -------------------------------------- | --------------------- | ----- |
| `+0x00`  | u32                                    | bone_id               | Unique within the file; `bone_palette` holds only these ids in 141 of the 144 files |
| `+0x04`  | i32                                    | parent_index          | `-1` on the first bone; below the bone's own index on every other |
| `+0x08`  | f32[16]                                | world_matrix          | `local_matrix` times the parent's `world_matrix` on all 9,027 bones |
| `+0x48`  | f32[16]                                | inverse_world_matrix  | The inverse of `world_matrix` on all 9,027 bones |
| `+0x88`  | f32[16]                                | local_matrix          | Built from `scale`, `rotation` and `translation` on all 9,027 bones |
| `+0xC8`  | f32[16]                                | inverse_local_matrix  | The inverse of `local_matrix` on all 9,027 bones |
| `+0x108` | f32[3]                                 | scale                 |  |
| `+0x114` | f32[4]                                 | rotation              | Unit quaternion x, y, z, w on all 9,027 bones |
| `+0x124` | f32[3]                                 | translation           | The last row of `local_matrix` |
| `+0x130` | u8                                     | dynamic_shape_count   | `0` on all 9,027 bones; in a `.pab` the shapes follow it |
| `+0x131` | u8                                     | constraint_axis_count | `1` on 38 bones (`psw_00_cts_0033.pac`), `0` on the rest |
| `+0x132` | Constraint Axis[constraint_axis_count] | constraint_axes       |  |

### Constraint Axis (36 bytes)

As in [`skeleton_pab.md`](skeleton_pab.md).

| Offset  | Type   | Field               | Notes |
| ------- | ------ | ------------------- | ----- |
| `+0x00` | f32[3] | position_in_world   | Metres |
| `+0x0C` | f32[3] | twist_axis_in_world | A unit vector |
| `+0x18` | f32[3] | plane_axis_in_world | A unit vector at right angles to `twist_axis_in_world` |

### Submesh (variable: 3 bytes + name and LODs)

| Offset       | Type              | Field          | Notes |
| ------------ | ----------------- | -------------- | ----- |
| `+0x00`      | u8                | name_length    | `0` allowed: the submesh then has no texture |
| `+0x01`      | char[name_length] | name           | Also the texture name without `.dds` (`PHM_00_UW_LB_0017`) |
| `name+0x00`  | u16               | unknown_name_00 | `1` on all 4,690 sampled submeshes |
| `name+0x02`  | Lod[3]            | lods           | Most detailed first; LOD 1 is empty on 34 and LOD 2 on 450 of 4,690 sampled submeshes |

### Lod (variable: 6 bytes + vertices and indices)

| Offset          | Type                 | Field        | Notes |
| --------------- | -------------------- | ------------ | ----- |
| `+0x00`         | u16                  | vertex_count |  |
| `+0x02`         | Vertex[vertex_count] | vertices     |  |
| `vertices+0x00` | u32                  | index_count  | A multiple of 3 |
| `vertices+0x04` | u16[index_count]     | indices      | Three per triangle, each below `vertex_count` |

### Vertex (32 bytes)

| Offset  | Type     | Field        | Notes |
| ------- | -------- | ------------ | ----- |
| `+0x00` | f32[3]   | position     | x, y, z in centimetres, y up |
| `+0x0C` | bytes[4] | unknown_0c   | Not a normal as four u8 scaled to -1 to 1: no byte order matches the face normals |
| `+0x10` | f16[2]   | uv           | Texture u, v; the Model tab maps the texture with them |
| `+0x14` | bytes[4] | unknown_14   | Not a normal by the same test |
| `+0x18` | u8[4]    | bone_indices | Index into `bone_palette`; below `palette_count` wherever the weight is not `0`, on all 4,690 sampled LOD 0 lists |
| `+0x1C` | u8[4]    | bone_weights | Add up to 254 to 257; sorted largest first on 4,685 of 4,690 sampled lists |

### Group (variable: 1 byte + entries)

| Offset  | Type               | Field       | Notes |
| ------- | ------------------ | ----------- | ----- |
| `+0x00` | u8                 | entry_count | 1 to 6 on client 3483 |
| `+0x01` | Entry[entry_count] | entries     |  |

### Entry (16 bytes)

| Offset  | Type   | Field      | Notes |
| ------- | ------ | ---------- | ----- |
| `+0x00` | f32    | unknown_00 |  |
| `+0x04` | f32[3] | unknown_04 | A unit vector on 226,683 of 226,908 entries (client 3483) |

## Notes

- Every `PAR` `.pac` on client 3483 walks to its last byte by this layout (97,644 files, checked with a walk of the groups after the submeshes). `character/model/1_pc/5_pbw/armor/38_underwear/pbw_99_uw_0000.pac` is a 178-byte file with no `PAR ` magic that starts with a `Combination` name and holds a 3-vertex stub.
- 493 files have `submesh_count` `0`: the bounds and groups follow the palette directly (`pew_ew_hel_0031_haircut.pac`).
- The sampled counts come from 2,500 random `.pac` files of client 3483.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the header versions, the bone records, the palette and the vertex position, UV, bone indices and weights. It reads the bone matrices as local, inverse local, bind and inverse bind transforms; the matrix chain puts the world (bind) matrices first (see Bone).

## Open Questions

### What the Trailer Bounds Cover

`bounds_min` and `bounds_max` equal the LOD 0 vertex box on 79,514 of 97,151 meshes. On the other 17,637 they differ; a box over all LODs, the bind pose or a fixed margin are the first things to compare.

### The Groups of 16-Byte Entries

Each entry is a float and a unit vector, so a plane is the likely reading. `character/partcutdesc.xml` names the parts a worn piece hides, and comparing its entries with the files that have groups may show whether these planes cut a mesh where another piece covers it.

### `unknown_list` and the Eight Bytes After It

A u8-counted list that counts up from 0 on most files, then 8 bytes that hold two equal u32 values in the most frequent sampled values. Their link to `palette_count` or `submesh_count` is not checked yet.

### Palette Ids Outside the Own Bones

On 3 of the 144 files with their own bones, `bone_palette` holds an id that none of the file's bones has (`pcw_00_mgt_0033.pac`, `pcw_00_mgt_0033_in.pac` and `pkow_tail_01.pac`, 2 to 4 ids each). No `.pab` on client 3483 holds them either.

### Vertex Bytes `0x0C` and `0x14`

Four bytes each that change per vertex but are not a plain u8 normal. A decode that matches the face normals would name them.
