# `*.pam` Static Mesh Format

## Purpose

Static meshes: world objects, houses, furniture, decals and the sector LOD meshes of `mapdata_real/`. A file holds one triangle list split into materials, each with the file name of its texture (`wood_66.dds`), which sits in the mesh's own folder or in `object/texture/`. The Model tab of the browser draws them (`PAZ-Parser/par_mesh.py`). It is one of the `PAR ` files, with [`*.pcm`](mesh_pcm.md) and [`*.pac`](mesh_pac.md); byte `0x04` names the kind (`0x06` here). On client 3483 there are 61,175 files: 2,739 of version 4, 49,515 of version 5 and 8,921 of version 6.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                              | Bytes     | Records                        | Row bytes |
| ------ | -------------- | --------------------------------- | --------- | ------------------------------ | --------- |
| 1      | 435 and later  | `52_10_0_lod.pam`                 | 3,267,132 | 90,802 Vertex                  | 28        |
| 1      | 435 and later  | `barricade_metal_01_hh_nr.pam`    | 2,056     | 24 Vertex                      | 28        |
| 1      | 2987 and later | `devildom_lava_08a.pam`           | 2,008     | 18 Vertex V6                   | 32        |
| 1      | 2156 and later | `inhouse_camping_ori_camp_01.pam` | 5,927,188 | 26 Material, 145,769 Vertex V6 | 32        |
| 1      | 2215 and later | `ori_obj_bamboo_basket_01.pam`    | 1,040     | -                              | -         |
| 1      | 2059 and later | `sectorhlod_-19_-1_-6_2_9.pam`    | 2,004     | 22 Vertex                      | 28        |

| Layout | File                              | Known               | Unknown             |
| ------ | --------------------------------- | ------------------- | ------------------- |
| 1      | `52_10_0_lod.pam`                 | 2,176,499 B (66.6%) | 1,090,633 B (33.4%) |
| 1      | `barricade_metal_01_hh_nr.pam`    | 763 B (37.1%)       | 1,293 B (62.9%)     |
| 1      | `devildom_lava_08a.pam`           | 715 B (35.6%)       | 1,293 B (64.4%)     |
| 1      | `inhouse_camping_ori_camp_01.pam` | 3,593,879 B (60.6%) | 2,333,309 B (39.4%) |
| 1      | `ori_obj_bamboo_basket_01.pam`    | 35 B (3.4%)         | 1,005 B (96.6%)     |
| 1      | `sectorhlod_-19_-1_-6_2_9.pam`    | 731 B (36.5%)       | 1,273 B (63.5%)     |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `dec78e49bfee`  |
| 3561   | Layout 1 | `dec78e49bfee`  |
| 3537   | Layout 1 | `dec78e49bfee`  |
| 3483   | Layout 1 | `dec78e49bfee`  |
| 3482   | Layout 1 | `dec78e49bfee`  |
| 3474   | Layout 1 | `dec78e49bfee`  |
| 3473   | Layout 1 | `dec78e49bfee`  |
| 3464   | Layout 1 | `dec78e49bfee`  |
| 3458   | Layout 1 | `dec78e49bfee`  |
| 3454   | Layout 1 | `dec78e49bfee`  |
| 3444   | Layout 1 | `dec78e49bfee`  |
| 3435   | Layout 1 | `dec78e49bfee`  |
| 3426   | Layout 1 | `dec78e49bfee`  |
| 3418   | Layout 1 | `dec78e49bfee`  |
| 3412   | Layout 1 | `dec78e49bfee`  |
| 3402   | Layout 1 | `dec78e49bfee`  |
| 3396   | Layout 1 | `dec78e49bfee`  |
| 3387   | Layout 1 | `dec78e49bfee`  |
| 3381   | Layout 1 | `dec78e49bfee`  |
| 3373   | Layout 1 | `dec78e49bfee`  |
| 3364   | Layout 1 | `dec78e49bfee`  |
| 3356   | Layout 1 | `dec78e49bfee`  |
| 3349   | Layout 1 | `dec78e49bfee`  |
| 3342   | Layout 1 | `dec78e49bfee`  |
| 3335   | Layout 1 | `dec78e49bfee`  |
| 3326   | Layout 1 | `dec78e49bfee`  |
| 3321   | Layout 1 | `dec78e49bfee`  |
| 3314   | Layout 1 | `dec78e49bfee`  |
| 3303   | Layout 1 | `dec78e49bfee`  |
| 3302   | Layout 1 | `dec78e49bfee`  |
| 3293   | Layout 1 | `dec78e49bfee`  |
| 3283   | Layout 1 | `dec78e49bfee`  |
| 3275   | Layout 1 | `dec78e49bfee`  |
| 3267   | Layout 1 | `dec78e49bfee`  |
| 3258   | Layout 1 | `dec78e49bfee`  |
| 3251   | Layout 1 | `dec78e49bfee`  |
| 3242   | Layout 1 | `dec78e49bfee`  |
| 3235   | Layout 1 | `dec78e49bfee`  |
| 3229   | Layout 1 | `dec78e49bfee`  |
| 3212   | Layout 1 | `dec78e49bfee`  |
| 3203   | Layout 1 | `dec78e49bfee`  |
| 3193   | Layout 1 | `dec78e49bfee`  |
| 3186   | Layout 1 | `dec78e49bfee`  |
| 3177   | Layout 1 | `dec78e49bfee`  |
| 3169   | Layout 1 | `dec78e49bfee`  |
| 3158   | Layout 1 | `dec78e49bfee`  |
| 3151   | Layout 1 | `dec78e49bfee`  |
| 3144   | Layout 1 | `dec78e49bfee`  |
| 3133   | Layout 1 | `dec78e49bfee`  |
| 3125   | Layout 1 | `dec78e49bfee`  |
| 3118   | Layout 1 | `dec78e49bfee`  |
| 3111   | Layout 1 | `dec78e49bfee`  |
| 3103   | Layout 1 | `dec78e49bfee`  |
| 3095   | Layout 1 | `dec78e49bfee`  |
| 3086   | Layout 1 | `dec78e49bfee`  |
| 3072   | Layout 1 | `dec78e49bfee`  |
| 3062   | Layout 1 | `dec78e49bfee`  |
| 3052   | Layout 1 | `dec78e49bfee`  |
| 3045   | Layout 1 | `dec78e49bfee`  |
| 3037   | Layout 1 | `dec78e49bfee`  |
| 3030   | Layout 1 | `dec78e49bfee`  |
| 3021   | Layout 1 | `dec78e49bfee`  |
| 3012   | Layout 1 | `dec78e49bfee`  |
| 3002   | Layout 1 | `dec78e49bfee`  |
| 2995   | Layout 1 | `dec78e49bfee`  |
| 2987   | Layout 1 | `dec78e49bfee`  |
| 2978   | Layout 1 | `dec78e49bfee`  |
| 2970   | Layout 1 | `dec78e49bfee`  |
| 2959   | Layout 1 | `dec78e49bfee`  |
| 2951   | Layout 1 | `dec78e49bfee`  |
| 2942   | Layout 1 | `dec78e49bfee`  |
| 2935   | Layout 1 | `dec78e49bfee`  |
| 2932   | Layout 1 | `dec78e49bfee`  |
| 2923   | Layout 1 | `dec78e49bfee`  |
| 2919   | Layout 1 | `dec78e49bfee`  |
| 2907   | Layout 1 | `dec78e49bfee`  |
| 2900   | Layout 1 | `dec78e49bfee`  |
| 2891   | Layout 1 | `dec78e49bfee`  |
| 2882   | Layout 1 | `dec78e49bfee`  |
| 2872   | Layout 1 | `dec78e49bfee`  |
| 2863   | Layout 1 | `dec78e49bfee`  |
| 2855   | Layout 1 | `dec78e49bfee`  |
| 2849   | Layout 1 | `dec78e49bfee`  |
| 2844   | Layout 1 | `dec78e49bfee`  |
| 2834   | Layout 1 | `dec78e49bfee`  |
| 2825   | Layout 1 | `dec78e49bfee`  |
| 2819   | Layout 1 | `dec78e49bfee`  |
| 2811   | Layout 1 | `dec78e49bfee`  |
| 2803   | Layout 1 | `dec78e49bfee`  |
| 2794   | Layout 1 | `dec78e49bfee`  |
| 2783   | Layout 1 | `dec78e49bfee`  |
| 2774   | Layout 1 | `dec78e49bfee`  |
| 2765   | Layout 1 | `dec78e49bfee`  |
| 2756   | Layout 1 | `dec78e49bfee`  |
| 2750   | Layout 1 | `dec78e49bfee`  |
| 2743   | Layout 1 | `dec78e49bfee`  |
| 2736   | Layout 1 | `dec78e49bfee`  |
| 2726   | Layout 1 | `dec78e49bfee`  |
| 2717   | Layout 1 | `dec78e49bfee`  |
| 2709   | Layout 1 | `dec78e49bfee`  |
| 2703   | Layout 1 | `dec78e49bfee`  |
| 2695   | Layout 1 | `dec78e49bfee`  |
| 2684   | Layout 1 | `dec78e49bfee`  |
| 2672   | Layout 1 | `dec78e49bfee`  |
| 2665   | Layout 1 | `dec78e49bfee`  |
| 2657   | Layout 1 | `dec78e49bfee`  |
| 2649   | Layout 1 | `dec78e49bfee`  |
| 2644   | Layout 1 | `dec78e49bfee`  |
| 2637   | Layout 1 | `dec78e49bfee`  |
| 2629   | Layout 1 | `dec78e49bfee`  |
| 2619   | Layout 1 | `dec78e49bfee`  |
| 2612   | Layout 1 | `dec78e49bfee`  |
| 2606   | Layout 1 | `dec78e49bfee`  |
| 2602   | Layout 1 | `dec78e49bfee`  |
| 2601   | Layout 1 | `dec78e49bfee`  |
| 2592   | Layout 1 | `dec78e49bfee`  |
| 2583   | Layout 1 | `dec78e49bfee`  |
| 2575   | Layout 1 | `dec78e49bfee`  |
| 2567   | Layout 1 | `dec78e49bfee`  |
| 2560   | Layout 1 | `dec78e49bfee`  |
| 2553   | Layout 1 | `dec78e49bfee`  |
| 2545   | Layout 1 | `dec78e49bfee`  |
| 2538   | Layout 1 | `dec78e49bfee`  |
| 2529   | Layout 1 | `dec78e49bfee`  |
| 2519   | Layout 1 | `dec78e49bfee`  |
| 2513   | Layout 1 | `dec78e49bfee`  |
| 2510   | Layout 1 | `dec78e49bfee`  |
| 2507   | Layout 1 | `dec78e49bfee`  |
| 2503   | Layout 1 | `dec78e49bfee`  |
| 2498   | Layout 1 | `dec78e49bfee`  |
| 2492   | Layout 1 | `dec78e49bfee`  |
| 2487   | Layout 1 | `dec78e49bfee`  |
| 2480   | Layout 1 | `dec78e49bfee`  |
| 2474   | Layout 1 | `dec78e49bfee`  |
| 2468   | Layout 1 | `dec78e49bfee`  |
| 2460   | Layout 1 | `dec78e49bfee`  |
| 2453   | Layout 1 | `dec78e49bfee`  |
| 2444   | Layout 1 | `dec78e49bfee`  |
| 2438   | Layout 1 | `dec78e49bfee`  |
| 2434   | Layout 1 | `dec78e49bfee`  |
| 2429   | Layout 1 | `dec78e49bfee`  |
| 2421   | Layout 1 | `dec78e49bfee`  |
| 2414   | Layout 1 | `dec78e49bfee`  |
| 2407   | Layout 1 | `dec78e49bfee`  |
| 2401   | Layout 1 | `dec78e49bfee`  |
| 2397   | Layout 1 | `dec78e49bfee`  |
| 2393   | Layout 1 | `dec78e49bfee`  |
| 2384   | Layout 1 | `dec78e49bfee`  |
| 2378   | Layout 1 | `dec78e49bfee`  |
| 2372   | Layout 1 | `dec78e49bfee`  |
| 2358   | Layout 1 | `dec78e49bfee`  |
| 2352   | Layout 1 | `dec78e49bfee`  |
| 2347   | Layout 1 | `dec78e49bfee`  |
| 2343   | Layout 1 | `dec78e49bfee`  |
| 2335   | Layout 1 | `dec78e49bfee`  |
| 2327   | Layout 1 | `dec78e49bfee`  |
| 2324   | Layout 1 | `dec78e49bfee`  |
| 2319   | Layout 1 | `dec78e49bfee`  |
| 2313   | Layout 1 | `dec78e49bfee`  |
| 2308   | Layout 1 | `dec78e49bfee`  |
| 2302   | Layout 1 | `dec78e49bfee`  |
| 2295   | Layout 1 | `dec78e49bfee`  |
| 2290   | Layout 1 | `dec78e49bfee`  |
| 2284   | Layout 1 | `dec78e49bfee`  |
| 2276   | Layout 1 | `dec78e49bfee`  |
| 2269   | Layout 1 | `dec78e49bfee`  |
| 2259   | Layout 1 | `dec78e49bfee`  |
| 2250   | Layout 1 | `dec78e49bfee`  |
| 2243   | Layout 1 | `dec78e49bfee`  |
| 2235   | Layout 1 | `dec78e49bfee`  |
| 2229   | Layout 1 | `dec78e49bfee`  |
| 2224   | Layout 1 | `dec78e49bfee`  |
| 2218   | Layout 1 | `dec78e49bfee`  |
| 2215   | Layout 1 | `dec78e49bfee`  |
| 2207   | Layout 1 | `dec78e49bfee`  |
| 2203   | Layout 1 | `dec78e49bfee`  |
| 2196   | Layout 1 | `dec78e49bfee`  |
| 2192   | Layout 1 | `dec78e49bfee`  |
| 2189   | Layout 1 | `dec78e49bfee`  |
| 2183   | Layout 1 | `dec78e49bfee`  |
| 2179   | Layout 1 | `dec78e49bfee`  |
| 2171   | Layout 1 | `dec78e49bfee`  |
| 2163   | Layout 1 | `dec78e49bfee`  |
| 2156   | Layout 1 | `dec78e49bfee`  |
| 2151   | Layout 1 | `dec78e49bfee`  |
| 2147   | Layout 1 | `dec78e49bfee`  |
| 2142   | Layout 1 | `dec78e49bfee`  |
| 2138   | Layout 1 | `dec78e49bfee`  |
| 2134   | Layout 1 | `dec78e49bfee`  |
| 2130   | Layout 1 | `dec78e49bfee`  |
| 2122   | Layout 1 | `dec78e49bfee`  |
| 2107   | Layout 1 | `dec78e49bfee`  |
| 2098   | Layout 1 | `dec78e49bfee`  |
| 2089   | Layout 1 | `dec78e49bfee`  |
| 2081   | Layout 1 | `dec78e49bfee`  |
| 2073   | Layout 1 | `dec78e49bfee`  |
| 2067   | Layout 1 | `dec78e49bfee`  |
| 2063   | Layout 1 | `dec78e49bfee`  |
| 2059   | Layout 1 | `dec78e49bfee`  |
| 2052   | Layout 1 | `dec78e49bfee`  |
| 2044   | Layout 1 | `dec78e49bfee`  |
| 2039   | Layout 1 | `dec78e49bfee`  |
| 2032   | Layout 1 | `dec78e49bfee`  |
| 2025   | Layout 1 | `dec78e49bfee`  |
| 2011   | Layout 1 | `dec78e49bfee`  |
| 2005   | Layout 1 | `dec78e49bfee`  |
| 2000   | Layout 1 | `dec78e49bfee`  |
| 1996   | Layout 1 | `dec78e49bfee`  |
| 1991   | Layout 1 | `dec78e49bfee`  |
| 1985   | Layout 1 | `dec78e49bfee`  |
| 1980   | Layout 1 | `dec78e49bfee`  |
| 1969   | Layout 1 | `dec78e49bfee`  |
| 1964   | Layout 1 | `dec78e49bfee`  |
| 1958   | Layout 1 | `dec78e49bfee`  |
| 1950   | Layout 1 | `dec78e49bfee`  |
| 1945   | Layout 1 | `dec78e49bfee`  |
| 1937   | Layout 1 | `dec78e49bfee`  |
| 1933   | Layout 1 | `dec78e49bfee`  |
| 1927   | Layout 1 | `dec78e49bfee`  |
| 1921   | Layout 1 | `dec78e49bfee`  |
| 1914   | Layout 1 | `dec78e49bfee`  |
| 1908   | Layout 1 | `dec78e49bfee`  |
| 1897   | Layout 1 | `dec78e49bfee`  |
| 1892   | Layout 1 | `dec78e49bfee`  |
| 1886   | Layout 1 | `dec78e49bfee`  |
| 1881   | Layout 1 | `dec78e49bfee`  |
| 1871   | Layout 1 | `dec78e49bfee`  |
| 1866   | Layout 1 | `dec78e49bfee`  |
| 1862   | Layout 1 | `dec78e49bfee`  |
| 1854   | Layout 1 | `dec78e49bfee`  |
| 1846   | Layout 1 | `dec78e49bfee`  |
| 1838   | Layout 1 | `dec78e49bfee`  |
| 1832   | Layout 1 | `dec78e49bfee`  |
| 1826   | Layout 1 | `dec78e49bfee`  |
| 1822   | Layout 1 | `dec78e49bfee`  |
| 1818   | Layout 1 | `dec78e49bfee`  |
| 1804   | Layout 1 | `dec78e49bfee`  |
| 1794   | Layout 1 | `dec78e49bfee`  |
| 1790   | Layout 1 | `dec78e49bfee`  |
| 1784   | Layout 1 | `dec78e49bfee`  |
| 1774   | Layout 1 | `dec78e49bfee`  |
| 1771   | Layout 1 | `dec78e49bfee`  |
| 1762   | Layout 1 | `dec78e49bfee`  |
| 1759   | Layout 1 | `dec78e49bfee`  |
| 1754   | Layout 1 | `dec78e49bfee`  |
| 1749   | Layout 1 | `dec78e49bfee`  |
| 1743   | Layout 1 | `dec78e49bfee`  |
| 1737   | Layout 1 | `dec78e49bfee`  |
| 1731   | Layout 1 | `dec78e49bfee`  |
| 1725   | Layout 1 | `dec78e49bfee`  |
| 1717   | Layout 1 | `dec78e49bfee`  |
| 1710   | Layout 1 | `dec78e49bfee`  |
| 1704   | Layout 1 | `dec78e49bfee`  |
| 1698   | Layout 1 | `dec78e49bfee`  |
| 1690   | Layout 1 | `dec78e49bfee`  |
| 1685   | Layout 1 | `dec78e49bfee`  |
| 1680   | Layout 1 | `dec78e49bfee`  |
| 1674   | Layout 1 | `dec78e49bfee`  |
| 1668   | Layout 1 | `dec78e49bfee`  |
| 1659   | Layout 1 | `dec78e49bfee`  |
| 1649   | Layout 1 | `dec78e49bfee`  |
| 1642   | Layout 1 | `dec78e49bfee`  |
| 1636   | Layout 1 | `dec78e49bfee`  |
| 1628   | Layout 1 | `dec78e49bfee`  |
| 1622   | Layout 1 | `dec78e49bfee`  |
| 1614   | Layout 1 | `dec78e49bfee`  |
| 1608   | Layout 1 | `dec78e49bfee`  |
| 1602   | Layout 1 | `dec78e49bfee`  |
| 1598   | Layout 1 | `dec78e49bfee`  |
| 1594   | Layout 1 | `dec78e49bfee`  |
| 1590   | Layout 1 | `dec78e49bfee`  |
| 1587   | Layout 1 | `dec78e49bfee`  |
| 1584   | Layout 1 | `dec78e49bfee`  |
| 1579   | Layout 1 | `dec78e49bfee`  |
| 1572   | Layout 1 | `dec78e49bfee`  |
| 1565   | Layout 1 | `dec78e49bfee`  |
| 1559   | Layout 1 | `dec78e49bfee`  |
| 1554   | Layout 1 | `dec78e49bfee`  |
| 1547   | Layout 1 | `dec78e49bfee`  |
| 1537   | Layout 1 | `dec78e49bfee`  |
| 1529   | Layout 1 | `dec78e49bfee`  |
| 1524   | Layout 1 | `dec78e49bfee`  |
| 1519   | Layout 1 | `dec78e49bfee`  |
| 1509   | Layout 1 | `dec78e49bfee`  |
| 1506   | Layout 1 | `dec78e49bfee`  |
| 1504   | Layout 1 | `dec78e49bfee`  |
| 1500   | Layout 1 | `dec78e49bfee`  |
| 1493   | Layout 1 | `dec78e49bfee`  |
| 1489   | Layout 1 | `dec78e49bfee`  |
| 1485   | Layout 1 | `dec78e49bfee`  |
| 1481   | Layout 1 | `dec78e49bfee`  |
| 1474   | Layout 1 | `dec78e49bfee`  |
| 1466   | Layout 1 | `dec78e49bfee`  |
| 1462   | Layout 1 | `dec78e49bfee`  |
| 1459   | Layout 1 | `dec78e49bfee`  |
| 1453   | Layout 1 | `dec78e49bfee`  |
| 1450   | Layout 1 | `dec78e49bfee`  |
| 1445   | Layout 1 | `dec78e49bfee`  |
| 1439   | Layout 1 | `dec78e49bfee`  |
| 1433   | Layout 1 | `dec78e49bfee`  |
| 1430   | Layout 1 | `dec78e49bfee`  |
| 1426   | Layout 1 | `dec78e49bfee`  |
| 1421   | Layout 1 | `dec78e49bfee`  |
| 1417   | Layout 1 | `dec78e49bfee`  |
| 1416   | Layout 1 | `dec78e49bfee`  |
| 1409   | Layout 1 | `dec78e49bfee`  |
| 1405   | Layout 1 | `dec78e49bfee`  |
| 1401   | Layout 1 | `dec78e49bfee`  |
| 1396   | Layout 1 | `dec78e49bfee`  |
| 1391   | Layout 1 | `dec78e49bfee`  |
| 1390   | Layout 1 | `dec78e49bfee`  |
| 1386   | Layout 1 | `dec78e49bfee`  |
| 1381   | Layout 1 | `dec78e49bfee`  |
| 1379   | Layout 1 | `dec78e49bfee`  |
| 1372   | Layout 1 | `dec78e49bfee`  |
| 1366   | Layout 1 | `dec78e49bfee`  |
| 1364   | Layout 1 | `dec78e49bfee`  |
| 1363   | Layout 1 | `dec78e49bfee`  |
| 1360   | Layout 1 | `dec78e49bfee`  |
| 1358   | Layout 1 | `dec78e49bfee`  |
| 1355   | Layout 1 | `dec78e49bfee`  |
| 1351   | Layout 1 | `dec78e49bfee`  |
| 1348   | Layout 1 | `dec78e49bfee`  |
| 1346   | Layout 1 | `dec78e49bfee`  |
| 1341   | Layout 1 | `dec78e49bfee`  |
| 1340   | Layout 1 | `dec78e49bfee`  |
| 1338   | Layout 1 | `dec78e49bfee`  |
| 1335   | Layout 1 | `dec78e49bfee`  |
| 1333   | Layout 1 | `dec78e49bfee`  |
| 1329   | Layout 1 | `dec78e49bfee`  |
| 1327   | Layout 1 | `dec78e49bfee`  |
| 1324   | Layout 1 | `dec78e49bfee`  |
| 1321   | Layout 1 | `dec78e49bfee`  |
| 1319   | Layout 1 | `dec78e49bfee`  |
| 1318   | Layout 1 | `dec78e49bfee`  |
| 1316   | Layout 1 | `dec78e49bfee`  |
| 1313   | Layout 1 | `dec78e49bfee`  |
| 1311   | Layout 1 | `dec78e49bfee`  |
| 1309   | Layout 1 | `dec78e49bfee`  |
| 1304   | Layout 1 | `dec78e49bfee`  |
| 1292   | Layout 1 | `dec78e49bfee`  |
| 1286   | Layout 1 | `dec78e49bfee`  |
| 1280   | Layout 1 | `dec78e49bfee`  |
| 1276   | Layout 1 | `dec78e49bfee`  |
| 1267   | Layout 1 | `dec78e49bfee`  |
| 1261   | Layout 1 | `dec78e49bfee`  |
| 1256   | Layout 1 | `dec78e49bfee`  |
| 1250   | Layout 1 | `dec78e49bfee`  |
| 1246   | Layout 1 | `dec78e49bfee`  |
| 1239   | Layout 1 | `dec78e49bfee`  |
| 1230   | Layout 1 | `dec78e49bfee`  |
| 1226   | Layout 1 | `dec78e49bfee`  |
| 1220   | Layout 1 | `dec78e49bfee`  |
| 1217   | Layout 1 | `dec78e49bfee`  |
| 1211   | Layout 1 | `dec78e49bfee`  |
| 1210   | Layout 1 | `dec78e49bfee`  |
| 1208   | Layout 1 | `dec78e49bfee`  |
| 1203   | Layout 1 | `dec78e49bfee`  |
| 1197   | Layout 1 | `dec78e49bfee`  |
| 1194   | Layout 1 | `dec78e49bfee`  |
| 1192   | Layout 1 | `dec78e49bfee`  |
| 1187   | Layout 1 | `dec78e49bfee`  |
| 1183   | Layout 1 | `dec78e49bfee`  |
| 1177   | Layout 1 | `dec78e49bfee`  |
| 1173   | Layout 1 | `dec78e49bfee`  |
| 1167   | Layout 1 | `dec78e49bfee`  |
| 1164   | Layout 1 | `dec78e49bfee`  |
| 1156   | Layout 1 | `dec78e49bfee`  |
| 1149   | Layout 1 | `dec78e49bfee`  |
| 1144   | Layout 1 | `dec78e49bfee`  |
| 1137   | Layout 1 | `dec78e49bfee`  |
| 1132   | Layout 1 | `dec78e49bfee`  |
| 1127   | Layout 1 | `dec78e49bfee`  |
| 1122   | Layout 1 | `dec78e49bfee`  |
| 1118   | Layout 1 | `dec78e49bfee`  |
| 1114   | Layout 1 | `dec78e49bfee`  |
| 1109   | Layout 1 | `dec78e49bfee`  |
| 1102   | Layout 1 | `dec78e49bfee`  |
| 1096   | Layout 1 | `dec78e49bfee`  |
| 1088   | Layout 1 | `dec78e49bfee`  |
| 1081   | Layout 1 | `dec78e49bfee`  |
| 1076   | Layout 1 | `dec78e49bfee`  |
| 1069   | Layout 1 | `dec78e49bfee`  |
| 1064   | Layout 1 | `dec78e49bfee`  |
| 1058   | Layout 1 | `dec78e49bfee`  |
| 1051   | Layout 1 | `dec78e49bfee`  |
| 1044   | Layout 1 | `dec78e49bfee`  |
| 1036   | Layout 1 | `dec78e49bfee`  |
| 1026   | Layout 1 | `dec78e49bfee`  |
| 1016   | Layout 1 | `dec78e49bfee`  |
| 1009   | Layout 1 | `dec78e49bfee`  |
| 1005   | Layout 1 | `dec78e49bfee`  |
| 1000   | Layout 1 | `dec78e49bfee`  |
| 998    | Layout 1 | `dec78e49bfee`  |
| 990    | Layout 1 | `dec78e49bfee`  |
| 979    | Layout 1 | `dec78e49bfee`  |
| 972    | Layout 1 | `dec78e49bfee`  |
| 963    | Layout 1 | `dec78e49bfee`  |
| 955    | Layout 1 | `dec78e49bfee`  |
| 946    | Layout 1 | `dec78e49bfee`  |
| 938    | Layout 1 | `dec78e49bfee`  |
| 927    | Layout 1 | `dec78e49bfee`  |
| 911    | Layout 1 | `dec78e49bfee`  |
| 904    | Layout 1 | `dec78e49bfee`  |
| 899    | Layout 1 | `dec78e49bfee`  |
| 894    | Layout 1 | `dec78e49bfee`  |
| 885    | Layout 1 | `dec78e49bfee`  |
| 879    | Layout 1 | `dec78e49bfee`  |
| 872    | Layout 1 | `dec78e49bfee`  |
| 864    | Layout 1 | `dec78e49bfee`  |
| 855    | Layout 1 | `dec78e49bfee`  |
| 853    | Layout 1 | `dec78e49bfee`  |
| 845    | Layout 1 | `dec78e49bfee`  |
| 837    | Layout 1 | `dec78e49bfee`  |
| 829    | Layout 1 | `dec78e49bfee`  |
| 822    | Layout 1 | `dec78e49bfee`  |
| 814    | Layout 1 | `dec78e49bfee`  |
| 805    | Layout 1 | `dec78e49bfee`  |
| 794    | Layout 1 | `dec78e49bfee`  |
| 787    | Layout 1 | `dec78e49bfee`  |
| 780    | Layout 1 | `dec78e49bfee`  |
| 771    | Layout 1 | `dec78e49bfee`  |
| 760    | Layout 1 | `dec78e49bfee`  |
| 748    | Layout 1 | `dec78e49bfee`  |
| 741    | Layout 1 | `dec78e49bfee`  |
| 736    | Layout 1 | `dec78e49bfee`  |
| 731    | Layout 1 | `dec78e49bfee`  |
| 723    | Layout 1 | `dec78e49bfee`  |
| 711    | Layout 1 | `dec78e49bfee`  |
| 707    | Layout 1 | `dec78e49bfee`  |
| 697    | Layout 1 | `dec78e49bfee`  |
| 689    | Layout 1 | `dec78e49bfee`  |
| 683    | Layout 1 | `dec78e49bfee`  |
| 678    | Layout 1 | `dec78e49bfee`  |
| 670    | Layout 1 | `dec78e49bfee`  |
| 661    | Layout 1 | `dec78e49bfee`  |
| 656    | Layout 1 | `dec78e49bfee`  |
| 652    | Layout 1 | `dec78e49bfee`  |
| 643    | Layout 1 | `dec78e49bfee`  |
| 637    | Layout 1 | `dec78e49bfee`  |
| 630    | Layout 1 | `dec78e49bfee`  |
| 627    | Layout 1 | `dec78e49bfee`  |
| 621    | Layout 1 | `dec78e49bfee`  |
| 617    | Layout 1 | `dec78e49bfee`  |
| 615    | Layout 1 | `dec78e49bfee`  |
| 606    | Layout 1 | `dec78e49bfee`  |
| 599    | Layout 1 | `dec78e49bfee`  |
| 592    | Layout 1 | `dec78e49bfee`  |
| 586    | Layout 1 | `dec78e49bfee`  |
| 577    | Layout 1 | `dec78e49bfee`  |
| 569    | Layout 1 | `dec78e49bfee`  |
| 561    | Layout 1 | `dec78e49bfee`  |
| 554    | Layout 1 | `dec78e49bfee`  |
| 542    | Layout 1 | `dec78e49bfee`  |
| 532    | Layout 1 | `dec78e49bfee`  |
| 531    | Layout 1 | `dec78e49bfee`  |
| 526    | Layout 1 | `dec78e49bfee`  |
| 521    | Layout 1 | `dec78e49bfee`  |
| 517    | Layout 1 | `dec78e49bfee`  |
| 510    | Layout 1 | `dec78e49bfee`  |
| 508    | Layout 1 | `dec78e49bfee`  |
| 504    | Layout 1 | `dec78e49bfee`  |
| 497    | Layout 1 | `dec78e49bfee`  |
| 491    | Layout 1 | `dec78e49bfee`  |
| 485    | Layout 1 | `dec78e49bfee`  |
| 478    | Layout 1 | `dec78e49bfee`  |
| 472    | Layout 1 | `dec78e49bfee`  |
| 466    | Layout 1 | `dec78e49bfee`  |
| 457    | Layout 1 | `dec78e49bfee`  |
| 452    | Layout 1 | `dec78e49bfee`  |
| 449    | Layout 1 | `dec78e49bfee`  |
| 435    | Layout 1 | `dec78e49bfee`  |

<!-- versions:end -->

## Companion Files

None. The textures the materials name are separate `.dds` files the Model tab loads; a sector LOD mesh names a texture the client does not ship (`52_0_10_LOD.dds` in `52_10_0_lod.pam`) and has a `.dds` of its own name next to it (`52_10_0_lod.dds`).

## Layout 1

### File Layout

Materials come first, then the vertices of every material, then the indices of every material. A material's indices count from its own first vertex (`base_vertex`).

| Offset              | Type                                              | Field           | Notes |
| ------------------- | ------------------------------------------------- | --------------- | ----- |
| `+0x00`             | char[4]                                           | magic           | ASCII `PAR ` |
| `+0x04`             | u8                                                | kind            | `0x06` on every `.pam` |
| `+0x05`             | u8                                                | version         | `4`, `5` or `6`; picks the material and vertex records |
| `+0x06`             | bytes[10]                                         | unknown_06      | `00 01 02 03 04 05 06 07 08 09` on 2,457 of 2,500 sampled files (client 3483); `00 01 02 03 04 05 06 07 08 FF` on 40, `00 00 01 02 03 04 05 06 07 08` on 3 |
| `+0x10`             | u32                                               | material_count  | `0` on 1 file (`ori_obj_bamboo_basket_01.pam`) |
| `+0x14`             | f32[3]                                            | bounds_min      | Equals the smallest vertex x, y, z on 2,497 of 2,500 sampled files |
| `+0x20`             | f32[3]                                            | bounds_max      | Equals the largest vertex x, y, z on the same files |
| `+0x2C`             | u32                                               | unknown_2c      | `0` on 1,966 of 2,500 sampled files, `1` on 517, up to `6` |
| `+0x30`             | f32                                               | unknown_30      | `0.0` on 2,449 of 2,500 sampled files, else `1.0` or `1.5` |
| `+0x34`             | u8                                                | unknown_34      | `0` or `1` |
| `+0x35`             | u8                                                | unknown_35      | `1` on every sampled file |
| `+0x36`             | u8                                                | has_u32_indices | `1` on 5 of 61,175 files (client 3483), each with a material of more than 65,535 vertices; `0` on the rest |
| `+0x37`             | bytes[985]                                        | unknown_37      | All `0` on every sampled file |
| `+0x410`            | Material[material_count] if version != 5          | materials       |  |
| `materials+0x00`    | Material V5[material_count] if version = 5        | materials_v5    |  |
| `materials_v5+0x00` | Vertex[sum vertex_count] if version != 6          | vertices        |  |
| `vertices+0x00`     | Vertex V6[sum vertex_count] if version = 6        | vertices_v6     |  |
| `vertices_v6+0x00`  | u16[sum index_count] if has_u32_indices = 0       | indices         | Three per triangle |
| `indices+0x00`      | u32[sum index_count] if has_u32_indices = 1       | indices_u32     | Three per triangle |

### Material (272 bytes)

Versions 4 and 6.

| Offset  | Type      | Field        | Notes |
| ------- | --------- | ------------ | ----- |
| `+0x00` | u32       | vertex_count | Vertices of this material |
| `+0x04` | u32       | index_count  | Indices of this material, a multiple of 3 |
| `+0x08` | u32       | base_vertex  | The `vertex_count` of the materials before it, added up, on all 2,500 sampled files |
| `+0x0C` | u32       | base_index   | The `index_count` of the materials before it, added up, on the same files |
| `+0x10` | char[256] | texture_name | File name of the texture, `0`-padded (`Wood_66.dds`) |

### Material V5 (276 bytes)

Version 5: a u32 before the texture name.

| Offset  | Type      | Field        | Notes |
| ------- | --------- | ------------ | ----- |
| `+0x00` | u32       | vertex_count | As in Material |
| `+0x04` | u32       | index_count  | As in Material |
| `+0x08` | u32       | base_vertex  | As in Material |
| `+0x0C` | u32       | base_index   | As in Material |
| `+0x10` | u32       | unknown_10   | `0` on 6,100 sampled materials; `00 46 78 00` on 34, `00 50 82 00` on 30, `FF 00 00 00` on 28 |
| `+0x14` | char[256] | texture_name | As in Material |

### Vertex (28 bytes)

Versions 4 and 5.

| Offset  | Type      | Field      | Notes |
| ------- | --------- | ---------- | ----- |
| `+0x00` | f32[3]    | position   | x, y, z in centimetres, y up |
| `+0x0C` | f32       | unknown_0c | `1.0` on the first vertex of 2,125 of 2,147 sampled version 4 and 5 files |
| `+0x10` | f16[2]    | uv         | Texture u, v; the Model tab maps the texture with them |
| `+0x14` | bytes[4]  | unknown_14 | Not a normal as four u8 scaled to -1 to 1: no byte order matches the face normals |
| `+0x18` | bytes[4]  | unknown_18 | `FF FF FF FF` on every vertex of 1,991 of 2,500 sampled files |

### Vertex V6 (32 bytes)

Version 6: four more bytes.

| Offset  | Type      | Field      | Notes |
| ------- | --------- | ---------- | ----- |
| `+0x00` | f32[3]    | position   | As in Vertex |
| `+0x0C` | f32       | unknown_0c | `1.0` on the first vertex of 350 of 353 sampled version 6 files |
| `+0x10` | f16[2]    | uv         | As in Vertex |
| `+0x14` | bytes[4]  | unknown_14 | As in Vertex |
| `+0x18` | bytes[4]  | unknown_18 | As in Vertex |
| `+0x1C` | bytes[4]  | unknown_1c | All `0` on every vertex of 283 of 353 sampled version 6 files |

## Notes

- Every `.pam` on client 3483 walks to its last byte by this layout (61,175 files, checked with `par_mesh.py`). The sampled counts in the tables come from 2,500 random files of the same client.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the header, the material records and the vertex position and UV. It reads `unknown_14` as a packed normal and tangent and `unknown_18` as a vertex colour; neither is confirmed here.
- `has_u32_indices` is the only header byte that differs between the files with u32 and u16 indices. 255 files hold more than 65,535 vertices in all and still use u16 indices, because each of their materials stays under 65,536.
- The texture of a material is found by its file name: in the mesh's folder (the `mapdata_real/hloddata/` and `sectormapinfo_combine/` LOD meshes), then `object/texture/`, then `character/texture/`. `object/texture_thumbnail/` holds smaller copies of the same names.

## Open Questions

### Header Bytes `0x2C` to `0x35`

`unknown_2c` counts something from 0 to 6, `unknown_30` is a float of `0.0`, `1.0` or `1.5`, and `unknown_34` and `unknown_35` are `0` or `1`. None of them changes the layout. Comparing them against the folders the meshes come from (houses, decals, LOD meshes) is the next step.

### Vertex Bytes `0x0C`, `0x14` and `0x18`

`unknown_0c` is `1.0` on nearly every vertex, `unknown_14` holds four bytes that change per vertex but do not decode as a plain normal, and `unknown_18` is `FF FF FF FF` on most files. A decode of `unknown_14` that matches the face normals (another scale, octahedral, or a tangent frame) would settle it.

### `unknown_06`

Three byte patterns at `0x06` (`00 .. 09`, `00 .. 08 FF`, `00 00 01 .. 08`). The same bytes sit at `0x06` in [`*.pcm`](mesh_pcm.md) and [`*.pac`](mesh_pac.md).
