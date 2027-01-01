# `*.paa` Animation Format

## Purpose

Animation clips under `character/motion/`: per bone a list of scale, rotation and translation keys with millisecond times. A clip names its bones by the `bone_id` name hashes of a [`.pab` skeleton](skeleton_pab.md); the keys are local transforms in that skeleton's frame. The Model tab of the browser plays a clip on its skeleton (`PAZ-Parser/par_animation.py`). Byte `0x04` of the `PAR ` header is `0x02`. On client 3483 there are 71,286 `.paa` files: 71,285 of version 2 and one of version 1, with 0 to 254 bones and 0.033 to 65.33 seconds each.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                                                                     | Bytes     | Records                                                               | Row bytes |
| ------ | -------------- | ---------------------------------------------------------------------------------------- | --------- | --------------------------------------------------------------------- | --------- |
| 1      | 435 and later  | `character/motion/6_object/t0093_the_outside_sink_0001/t0093_00_00_00_stand_idle_00.paa` | 88        | 2 Scale Key V1, 2 Rotation Key V1, 2 Translation Key V1               | 8         |
| 1      | 435 and later  | `character/motion/7_montower/m0130_redgoblinbuff_0003/m0130_00_00_00_stand_idle_00.paa`  | 26        | -                                                                     | -         |
| 1      | 435 and later  | `cs_calpheon_01_cob0003_effect_0138_004.paa`                                             | 662       | 76 Translation Key                                                    | 8         |
| 1      | 3412 and later | `cs_pedu2_4f_01_pdkl_00.paa`                                                             | 2,362,322 | 174 Node, 271 Scale Key, 189,998 Rotation Key, 57,301 Translation Key | 10        |
| 1      | 2073 and later | `pmyf_00_00_rh_riding_run_l_drift_dash_00.paa`                                           | 77,510    | 203 Node, 305 Scale Key, 6,067 Rotation Key, 1,543 Translation Key    | 10        |

| Layout | File                                                                                     | Known                | Unknown      |
| ------ | ---------------------------------------------------------------------------------------- | -------------------- | ------------ |
| 1      | `character/motion/6_object/t0093_the_outside_sink_0001/t0093_00_00_00_stand_idle_00.paa` | 78 B (88.6%)         | 10 B (11.4%) |
| 1      | `character/motion/7_montower/m0130_redgoblinbuff_0003/m0130_00_00_00_stand_idle_00.paa`  | 16 B (61.5%)         | 10 B (38.5%) |
| 1      | `cs_calpheon_01_cob0003_effect_0138_004.paa`                                             | 652 B (98.5%)        | 10 B (1.5%)  |
| 1      | `cs_pedu2_4f_01_pdkl_00.paa`                                                             | 2,362,312 B (100.0%) | 10 B (0.0%)  |
| 1      | `pmyf_00_00_rh_riding_run_l_drift_dash_00.paa`                                           | 77,500 B (100.0%)    | 10 B (0.0%)  |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 1 | `bfa09d643c7d`  |
| 3561   | Layout 1 | `bfa09d643c7d`  |
| 3537   | Layout 1 | `bfa09d643c7d`  |
| 3483   | Layout 1 | `bfa09d643c7d`  |
| 3482   | Layout 1 | `bfa09d643c7d`  |
| 3474   | Layout 1 | `bfa09d643c7d`  |
| 3473   | Layout 1 | `bfa09d643c7d`  |
| 3464   | Layout 1 | `bfa09d643c7d`  |
| 3458   | Layout 1 | `bfa09d643c7d`  |
| 3454   | Layout 1 | `bfa09d643c7d`  |
| 3444   | Layout 1 | `bfa09d643c7d`  |
| 3435   | Layout 1 | `bfa09d643c7d`  |
| 3426   | Layout 1 | `bfa09d643c7d`  |
| 3418   | Layout 1 | `bfa09d643c7d`  |
| 3412   | Layout 1 | `bfa09d643c7d`  |
| 3402   | Layout 1 | `bfa09d643c7d`  |
| 3396   | Layout 1 | `bfa09d643c7d`  |
| 3387   | Layout 1 | `bfa09d643c7d`  |
| 3381   | Layout 1 | `bfa09d643c7d`  |
| 3373   | Layout 1 | `bfa09d643c7d`  |
| 3364   | Layout 1 | `bfa09d643c7d`  |
| 3356   | Layout 1 | `bfa09d643c7d`  |
| 3349   | Layout 1 | `bfa09d643c7d`  |
| 3342   | Layout 1 | `bfa09d643c7d`  |
| 3335   | Layout 1 | `bfa09d643c7d`  |
| 3326   | Layout 1 | `bfa09d643c7d`  |
| 3321   | Layout 1 | `bfa09d643c7d`  |
| 3314   | Layout 1 | `bfa09d643c7d`  |
| 3303   | Layout 1 | `bfa09d643c7d`  |
| 3302   | Layout 1 | `bfa09d643c7d`  |
| 3293   | Layout 1 | `bfa09d643c7d`  |
| 3283   | Layout 1 | `bfa09d643c7d`  |
| 3275   | Layout 1 | `bfa09d643c7d`  |
| 3267   | Layout 1 | `bfa09d643c7d`  |
| 3258   | Layout 1 | `bfa09d643c7d`  |
| 3251   | Layout 1 | `bfa09d643c7d`  |
| 3242   | Layout 1 | `bfa09d643c7d`  |
| 3235   | Layout 1 | `bfa09d643c7d`  |
| 3229   | Layout 1 | `bfa09d643c7d`  |
| 3212   | Layout 1 | `bfa09d643c7d`  |
| 3203   | Layout 1 | `bfa09d643c7d`  |
| 3193   | Layout 1 | `bfa09d643c7d`  |
| 3186   | Layout 1 | `bfa09d643c7d`  |
| 3177   | Layout 1 | `bfa09d643c7d`  |
| 3169   | Layout 1 | `bfa09d643c7d`  |
| 3158   | Layout 1 | `bfa09d643c7d`  |
| 3151   | Layout 1 | `bfa09d643c7d`  |
| 3144   | Layout 1 | `bfa09d643c7d`  |
| 3133   | Layout 1 | `bfa09d643c7d`  |
| 3125   | Layout 1 | `bfa09d643c7d`  |
| 3118   | Layout 1 | `bfa09d643c7d`  |
| 3111   | Layout 1 | `bfa09d643c7d`  |
| 3103   | Layout 1 | `bfa09d643c7d`  |
| 3095   | Layout 1 | `bfa09d643c7d`  |
| 3086   | Layout 1 | `bfa09d643c7d`  |
| 3072   | Layout 1 | `bfa09d643c7d`  |
| 3062   | Layout 1 | `bfa09d643c7d`  |
| 3052   | Layout 1 | `bfa09d643c7d`  |
| 3045   | Layout 1 | `bfa09d643c7d`  |
| 3037   | Layout 1 | `bfa09d643c7d`  |
| 3030   | Layout 1 | `bfa09d643c7d`  |
| 3021   | Layout 1 | `bfa09d643c7d`  |
| 3012   | Layout 1 | `bfa09d643c7d`  |
| 3002   | Layout 1 | `bfa09d643c7d`  |
| 2995   | Layout 1 | `bfa09d643c7d`  |
| 2987   | Layout 1 | `bfa09d643c7d`  |
| 2978   | Layout 1 | `bfa09d643c7d`  |
| 2970   | Layout 1 | `bfa09d643c7d`  |
| 2959   | Layout 1 | `bfa09d643c7d`  |
| 2951   | Layout 1 | `bfa09d643c7d`  |
| 2942   | Layout 1 | `bfa09d643c7d`  |
| 2935   | Layout 1 | `bfa09d643c7d`  |
| 2932   | Layout 1 | `bfa09d643c7d`  |
| 2923   | Layout 1 | `bfa09d643c7d`  |
| 2919   | Layout 1 | `bfa09d643c7d`  |
| 2907   | Layout 1 | `bfa09d643c7d`  |
| 2900   | Layout 1 | `bfa09d643c7d`  |
| 2891   | Layout 1 | `bfa09d643c7d`  |
| 2882   | Layout 1 | `bfa09d643c7d`  |
| 2872   | Layout 1 | `bfa09d643c7d`  |
| 2863   | Layout 1 | `bfa09d643c7d`  |
| 2855   | Layout 1 | `bfa09d643c7d`  |
| 2849   | Layout 1 | `bfa09d643c7d`  |
| 2844   | Layout 1 | `bfa09d643c7d`  |
| 2834   | Layout 1 | `bfa09d643c7d`  |
| 2825   | Layout 1 | `bfa09d643c7d`  |
| 2819   | Layout 1 | `bfa09d643c7d`  |
| 2811   | Layout 1 | `bfa09d643c7d`  |
| 2803   | Layout 1 | `bfa09d643c7d`  |
| 2794   | Layout 1 | `bfa09d643c7d`  |
| 2783   | Layout 1 | `bfa09d643c7d`  |
| 2774   | Layout 1 | `bfa09d643c7d`  |
| 2765   | Layout 1 | `bfa09d643c7d`  |
| 2756   | Layout 1 | `bfa09d643c7d`  |
| 2750   | Layout 1 | `bfa09d643c7d`  |
| 2743   | Layout 1 | `bfa09d643c7d`  |
| 2736   | Layout 1 | `bfa09d643c7d`  |
| 2726   | Layout 1 | `bfa09d643c7d`  |
| 2717   | Layout 1 | `bfa09d643c7d`  |
| 2709   | Layout 1 | `bfa09d643c7d`  |
| 2703   | Layout 1 | `bfa09d643c7d`  |
| 2695   | Layout 1 | `bfa09d643c7d`  |
| 2684   | Layout 1 | `bfa09d643c7d`  |
| 2672   | Layout 1 | `bfa09d643c7d`  |
| 2665   | Layout 1 | `bfa09d643c7d`  |
| 2657   | Layout 1 | `bfa09d643c7d`  |
| 2649   | Layout 1 | `bfa09d643c7d`  |
| 2644   | Layout 1 | `bfa09d643c7d`  |
| 2637   | Layout 1 | `bfa09d643c7d`  |
| 2629   | Layout 1 | `bfa09d643c7d`  |
| 2619   | Layout 1 | `bfa09d643c7d`  |
| 2612   | Layout 1 | `bfa09d643c7d`  |
| 2606   | Layout 1 | `bfa09d643c7d`  |
| 2602   | Layout 1 | `bfa09d643c7d`  |
| 2601   | Layout 1 | `bfa09d643c7d`  |
| 2592   | Layout 1 | `bfa09d643c7d`  |
| 2583   | Layout 1 | `bfa09d643c7d`  |
| 2575   | Layout 1 | `bfa09d643c7d`  |
| 2567   | Layout 1 | `bfa09d643c7d`  |
| 2560   | Layout 1 | `bfa09d643c7d`  |
| 2553   | Layout 1 | `bfa09d643c7d`  |
| 2545   | Layout 1 | `bfa09d643c7d`  |
| 2538   | Layout 1 | `bfa09d643c7d`  |
| 2529   | Layout 1 | `bfa09d643c7d`  |
| 2519   | Layout 1 | `bfa09d643c7d`  |
| 2513   | Layout 1 | `bfa09d643c7d`  |
| 2510   | Layout 1 | `bfa09d643c7d`  |
| 2507   | Layout 1 | `bfa09d643c7d`  |
| 2503   | Layout 1 | `bfa09d643c7d`  |
| 2498   | Layout 1 | `bfa09d643c7d`  |
| 2492   | Layout 1 | `bfa09d643c7d`  |
| 2487   | Layout 1 | `bfa09d643c7d`  |
| 2480   | Layout 1 | `bfa09d643c7d`  |
| 2474   | Layout 1 | `bfa09d643c7d`  |
| 2468   | Layout 1 | `bfa09d643c7d`  |
| 2460   | Layout 1 | `bfa09d643c7d`  |
| 2453   | Layout 1 | `bfa09d643c7d`  |
| 2444   | Layout 1 | `bfa09d643c7d`  |
| 2438   | Layout 1 | `bfa09d643c7d`  |
| 2434   | Layout 1 | `bfa09d643c7d`  |
| 2429   | Layout 1 | `bfa09d643c7d`  |
| 2421   | Layout 1 | `bfa09d643c7d`  |
| 2414   | Layout 1 | `bfa09d643c7d`  |
| 2407   | Layout 1 | `bfa09d643c7d`  |
| 2401   | Layout 1 | `bfa09d643c7d`  |
| 2397   | Layout 1 | `bfa09d643c7d`  |
| 2393   | Layout 1 | `bfa09d643c7d`  |
| 2384   | Layout 1 | `bfa09d643c7d`  |
| 2378   | Layout 1 | `bfa09d643c7d`  |
| 2372   | Layout 1 | `bfa09d643c7d`  |
| 2358   | Layout 1 | `bfa09d643c7d`  |
| 2352   | Layout 1 | `bfa09d643c7d`  |
| 2347   | Layout 1 | `bfa09d643c7d`  |
| 2343   | Layout 1 | `bfa09d643c7d`  |
| 2335   | Layout 1 | `bfa09d643c7d`  |
| 2327   | Layout 1 | `bfa09d643c7d`  |
| 2324   | Layout 1 | `bfa09d643c7d`  |
| 2319   | Layout 1 | `bfa09d643c7d`  |
| 2313   | Layout 1 | `bfa09d643c7d`  |
| 2308   | Layout 1 | `bfa09d643c7d`  |
| 2302   | Layout 1 | `bfa09d643c7d`  |
| 2295   | Layout 1 | `bfa09d643c7d`  |
| 2290   | Layout 1 | `bfa09d643c7d`  |
| 2284   | Layout 1 | `bfa09d643c7d`  |
| 2276   | Layout 1 | `bfa09d643c7d`  |
| 2269   | Layout 1 | `bfa09d643c7d`  |
| 2259   | Layout 1 | `bfa09d643c7d`  |
| 2250   | Layout 1 | `bfa09d643c7d`  |
| 2243   | Layout 1 | `bfa09d643c7d`  |
| 2235   | Layout 1 | `bfa09d643c7d`  |
| 2229   | Layout 1 | `bfa09d643c7d`  |
| 2224   | Layout 1 | `bfa09d643c7d`  |
| 2218   | Layout 1 | `bfa09d643c7d`  |
| 2215   | Layout 1 | `bfa09d643c7d`  |
| 2207   | Layout 1 | `bfa09d643c7d`  |
| 2203   | Layout 1 | `bfa09d643c7d`  |
| 2196   | Layout 1 | `bfa09d643c7d`  |
| 2192   | Layout 1 | `bfa09d643c7d`  |
| 2189   | Layout 1 | `bfa09d643c7d`  |
| 2183   | Layout 1 | `bfa09d643c7d`  |
| 2179   | Layout 1 | `bfa09d643c7d`  |
| 2171   | Layout 1 | `bfa09d643c7d`  |
| 2163   | Layout 1 | `bfa09d643c7d`  |
| 2156   | Layout 1 | `bfa09d643c7d`  |
| 2151   | Layout 1 | `bfa09d643c7d`  |
| 2147   | Layout 1 | `bfa09d643c7d`  |
| 2142   | Layout 1 | `bfa09d643c7d`  |
| 2138   | Layout 1 | `bfa09d643c7d`  |
| 2134   | Layout 1 | `bfa09d643c7d`  |
| 2130   | Layout 1 | `bfa09d643c7d`  |
| 2122   | Layout 1 | `bfa09d643c7d`  |
| 2107   | Layout 1 | `bfa09d643c7d`  |
| 2098   | Layout 1 | `bfa09d643c7d`  |
| 2089   | Layout 1 | `bfa09d643c7d`  |
| 2081   | Layout 1 | `bfa09d643c7d`  |
| 2073   | Layout 1 | `bfa09d643c7d`  |
| 2067   | Layout 1 | `bfa09d643c7d`  |
| 2063   | Layout 1 | `bfa09d643c7d`  |
| 2059   | Layout 1 | `bfa09d643c7d`  |
| 2052   | Layout 1 | `bfa09d643c7d`  |
| 2044   | Layout 1 | `bfa09d643c7d`  |
| 2039   | Layout 1 | `bfa09d643c7d`  |
| 2032   | Layout 1 | `bfa09d643c7d`  |
| 2025   | Layout 1 | `bfa09d643c7d`  |
| 2011   | Layout 1 | `bfa09d643c7d`  |
| 2005   | Layout 1 | `bfa09d643c7d`  |
| 2000   | Layout 1 | `bfa09d643c7d`  |
| 1996   | Layout 1 | `bfa09d643c7d`  |
| 1991   | Layout 1 | `bfa09d643c7d`  |
| 1985   | Layout 1 | `bfa09d643c7d`  |
| 1980   | Layout 1 | `bfa09d643c7d`  |
| 1969   | Layout 1 | `bfa09d643c7d`  |
| 1964   | Layout 1 | `bfa09d643c7d`  |
| 1958   | Layout 1 | `bfa09d643c7d`  |
| 1950   | Layout 1 | `bfa09d643c7d`  |
| 1945   | Layout 1 | `bfa09d643c7d`  |
| 1937   | Layout 1 | `bfa09d643c7d`  |
| 1933   | Layout 1 | `bfa09d643c7d`  |
| 1927   | Layout 1 | `bfa09d643c7d`  |
| 1921   | Layout 1 | `bfa09d643c7d`  |
| 1914   | Layout 1 | `bfa09d643c7d`  |
| 1908   | Layout 1 | `bfa09d643c7d`  |
| 1897   | Layout 1 | `bfa09d643c7d`  |
| 1892   | Layout 1 | `bfa09d643c7d`  |
| 1886   | Layout 1 | `bfa09d643c7d`  |
| 1881   | Layout 1 | `bfa09d643c7d`  |
| 1871   | Layout 1 | `bfa09d643c7d`  |
| 1866   | Layout 1 | `bfa09d643c7d`  |
| 1862   | Layout 1 | `bfa09d643c7d`  |
| 1854   | Layout 1 | `bfa09d643c7d`  |
| 1846   | Layout 1 | `bfa09d643c7d`  |
| 1838   | Layout 1 | `bfa09d643c7d`  |
| 1832   | Layout 1 | `bfa09d643c7d`  |
| 1826   | Layout 1 | `bfa09d643c7d`  |
| 1822   | Layout 1 | `bfa09d643c7d`  |
| 1818   | Layout 1 | `bfa09d643c7d`  |
| 1804   | Layout 1 | `bfa09d643c7d`  |
| 1794   | Layout 1 | `bfa09d643c7d`  |
| 1790   | Layout 1 | `bfa09d643c7d`  |
| 1784   | Layout 1 | `bfa09d643c7d`  |
| 1774   | Layout 1 | `bfa09d643c7d`  |
| 1771   | Layout 1 | `bfa09d643c7d`  |
| 1762   | Layout 1 | `bfa09d643c7d`  |
| 1759   | Layout 1 | `bfa09d643c7d`  |
| 1754   | Layout 1 | `bfa09d643c7d`  |
| 1749   | Layout 1 | `bfa09d643c7d`  |
| 1743   | Layout 1 | `bfa09d643c7d`  |
| 1737   | Layout 1 | `bfa09d643c7d`  |
| 1731   | Layout 1 | `bfa09d643c7d`  |
| 1725   | Layout 1 | `bfa09d643c7d`  |
| 1717   | Layout 1 | `bfa09d643c7d`  |
| 1710   | Layout 1 | `bfa09d643c7d`  |
| 1704   | Layout 1 | `bfa09d643c7d`  |
| 1698   | Layout 1 | `bfa09d643c7d`  |
| 1690   | Layout 1 | `bfa09d643c7d`  |
| 1685   | Layout 1 | `bfa09d643c7d`  |
| 1680   | Layout 1 | `bfa09d643c7d`  |
| 1674   | Layout 1 | `bfa09d643c7d`  |
| 1668   | Layout 1 | `bfa09d643c7d`  |
| 1659   | Layout 1 | `bfa09d643c7d`  |
| 1649   | Layout 1 | `bfa09d643c7d`  |
| 1642   | Layout 1 | `bfa09d643c7d`  |
| 1636   | Layout 1 | `bfa09d643c7d`  |
| 1628   | Layout 1 | `bfa09d643c7d`  |
| 1622   | Layout 1 | `bfa09d643c7d`  |
| 1614   | Layout 1 | `bfa09d643c7d`  |
| 1608   | Layout 1 | `bfa09d643c7d`  |
| 1602   | Layout 1 | `bfa09d643c7d`  |
| 1598   | Layout 1 | `bfa09d643c7d`  |
| 1594   | Layout 1 | `bfa09d643c7d`  |
| 1590   | Layout 1 | `bfa09d643c7d`  |
| 1587   | Layout 1 | `bfa09d643c7d`  |
| 1584   | Layout 1 | `bfa09d643c7d`  |
| 1579   | Layout 1 | `bfa09d643c7d`  |
| 1572   | Layout 1 | `bfa09d643c7d`  |
| 1565   | Layout 1 | `bfa09d643c7d`  |
| 1559   | Layout 1 | `bfa09d643c7d`  |
| 1554   | Layout 1 | `bfa09d643c7d`  |
| 1547   | Layout 1 | `bfa09d643c7d`  |
| 1537   | Layout 1 | `bfa09d643c7d`  |
| 1529   | Layout 1 | `bfa09d643c7d`  |
| 1524   | Layout 1 | `bfa09d643c7d`  |
| 1519   | Layout 1 | `bfa09d643c7d`  |
| 1509   | Layout 1 | `bfa09d643c7d`  |
| 1506   | Layout 1 | `bfa09d643c7d`  |
| 1504   | Layout 1 | `bfa09d643c7d`  |
| 1500   | Layout 1 | `bfa09d643c7d`  |
| 1493   | Layout 1 | `bfa09d643c7d`  |
| 1489   | Layout 1 | `bfa09d643c7d`  |
| 1485   | Layout 1 | `bfa09d643c7d`  |
| 1481   | Layout 1 | `bfa09d643c7d`  |
| 1474   | Layout 1 | `bfa09d643c7d`  |
| 1466   | Layout 1 | `bfa09d643c7d`  |
| 1462   | Layout 1 | `bfa09d643c7d`  |
| 1459   | Layout 1 | `bfa09d643c7d`  |
| 1453   | Layout 1 | `bfa09d643c7d`  |
| 1450   | Layout 1 | `bfa09d643c7d`  |
| 1445   | Layout 1 | `bfa09d643c7d`  |
| 1439   | Layout 1 | `bfa09d643c7d`  |
| 1433   | Layout 1 | `bfa09d643c7d`  |
| 1430   | Layout 1 | `bfa09d643c7d`  |
| 1426   | Layout 1 | `bfa09d643c7d`  |
| 1421   | Layout 1 | `bfa09d643c7d`  |
| 1417   | Layout 1 | `bfa09d643c7d`  |
| 1416   | Layout 1 | `bfa09d643c7d`  |
| 1409   | Layout 1 | `bfa09d643c7d`  |
| 1405   | Layout 1 | `bfa09d643c7d`  |
| 1401   | Layout 1 | `bfa09d643c7d`  |
| 1396   | Layout 1 | `bfa09d643c7d`  |
| 1391   | Layout 1 | `bfa09d643c7d`  |
| 1390   | Layout 1 | `bfa09d643c7d`  |
| 1386   | Layout 1 | `bfa09d643c7d`  |
| 1381   | Layout 1 | `bfa09d643c7d`  |
| 1379   | Layout 1 | `bfa09d643c7d`  |
| 1372   | Layout 1 | `bfa09d643c7d`  |
| 1366   | Layout 1 | `bfa09d643c7d`  |
| 1364   | Layout 1 | `bfa09d643c7d`  |
| 1363   | Layout 1 | `bfa09d643c7d`  |
| 1360   | Layout 1 | `bfa09d643c7d`  |
| 1358   | Layout 1 | `bfa09d643c7d`  |
| 1355   | Layout 1 | `bfa09d643c7d`  |
| 1351   | Layout 1 | `bfa09d643c7d`  |
| 1348   | Layout 1 | `bfa09d643c7d`  |
| 1346   | Layout 1 | `bfa09d643c7d`  |
| 1341   | Layout 1 | `bfa09d643c7d`  |
| 1340   | Layout 1 | `bfa09d643c7d`  |
| 1338   | Layout 1 | `bfa09d643c7d`  |
| 1335   | Layout 1 | `bfa09d643c7d`  |
| 1333   | Layout 1 | `bfa09d643c7d`  |
| 1329   | Layout 1 | `bfa09d643c7d`  |
| 1327   | Layout 1 | `bfa09d643c7d`  |
| 1324   | Layout 1 | `bfa09d643c7d`  |
| 1321   | Layout 1 | `bfa09d643c7d`  |
| 1319   | Layout 1 | `bfa09d643c7d`  |
| 1318   | Layout 1 | `bfa09d643c7d`  |
| 1316   | Layout 1 | `bfa09d643c7d`  |
| 1313   | Layout 1 | `bfa09d643c7d`  |
| 1311   | Layout 1 | `bfa09d643c7d`  |
| 1309   | Layout 1 | `bfa09d643c7d`  |
| 1304   | Layout 1 | `bfa09d643c7d`  |
| 1292   | Layout 1 | `bfa09d643c7d`  |
| 1286   | Layout 1 | `bfa09d643c7d`  |
| 1280   | Layout 1 | `bfa09d643c7d`  |
| 1276   | Layout 1 | `bfa09d643c7d`  |
| 1267   | Layout 1 | `bfa09d643c7d`  |
| 1261   | Layout 1 | `bfa09d643c7d`  |
| 1256   | Layout 1 | `bfa09d643c7d`  |
| 1250   | Layout 1 | `bfa09d643c7d`  |
| 1246   | Layout 1 | `bfa09d643c7d`  |
| 1239   | Layout 1 | `bfa09d643c7d`  |
| 1230   | Layout 1 | `bfa09d643c7d`  |
| 1226   | Layout 1 | `bfa09d643c7d`  |
| 1220   | Layout 1 | `bfa09d643c7d`  |
| 1217   | Layout 1 | `bfa09d643c7d`  |
| 1211   | Layout 1 | `bfa09d643c7d`  |
| 1210   | Layout 1 | `bfa09d643c7d`  |
| 1208   | Layout 1 | `bfa09d643c7d`  |
| 1203   | Layout 1 | `bfa09d643c7d`  |
| 1197   | Layout 1 | `bfa09d643c7d`  |
| 1194   | Layout 1 | `bfa09d643c7d`  |
| 1192   | Layout 1 | `bfa09d643c7d`  |
| 1187   | Layout 1 | `bfa09d643c7d`  |
| 1183   | Layout 1 | `bfa09d643c7d`  |
| 1177   | Layout 1 | `bfa09d643c7d`  |
| 1173   | Layout 1 | `bfa09d643c7d`  |
| 1167   | Layout 1 | `bfa09d643c7d`  |
| 1164   | Layout 1 | `bfa09d643c7d`  |
| 1156   | Layout 1 | `bfa09d643c7d`  |
| 1149   | Layout 1 | `bfa09d643c7d`  |
| 1144   | Layout 1 | `bfa09d643c7d`  |
| 1137   | Layout 1 | `bfa09d643c7d`  |
| 1132   | Layout 1 | `bfa09d643c7d`  |
| 1127   | Layout 1 | `bfa09d643c7d`  |
| 1122   | Layout 1 | `bfa09d643c7d`  |
| 1118   | Layout 1 | `bfa09d643c7d`  |
| 1114   | Layout 1 | `bfa09d643c7d`  |
| 1109   | Layout 1 | `bfa09d643c7d`  |
| 1102   | Layout 1 | `bfa09d643c7d`  |
| 1096   | Layout 1 | `bfa09d643c7d`  |
| 1088   | Layout 1 | `bfa09d643c7d`  |
| 1081   | Layout 1 | `bfa09d643c7d`  |
| 1076   | Layout 1 | `bfa09d643c7d`  |
| 1069   | Layout 1 | `bfa09d643c7d`  |
| 1064   | Layout 1 | `bfa09d643c7d`  |
| 1058   | Layout 1 | `bfa09d643c7d`  |
| 1051   | Layout 1 | `bfa09d643c7d`  |
| 1044   | Layout 1 | `bfa09d643c7d`  |
| 1036   | Layout 1 | `bfa09d643c7d`  |
| 1026   | Layout 1 | `bfa09d643c7d`  |
| 1016   | Layout 1 | `bfa09d643c7d`  |
| 1009   | Layout 1 | `bfa09d643c7d`  |
| 1005   | Layout 1 | `bfa09d643c7d`  |
| 1000   | Layout 1 | `bfa09d643c7d`  |
| 998    | Layout 1 | `bfa09d643c7d`  |
| 990    | Layout 1 | `bfa09d643c7d`  |
| 979    | Layout 1 | `bfa09d643c7d`  |
| 972    | Layout 1 | `bfa09d643c7d`  |
| 963    | Layout 1 | `bfa09d643c7d`  |
| 955    | Layout 1 | `bfa09d643c7d`  |
| 946    | Layout 1 | `bfa09d643c7d`  |
| 938    | Layout 1 | `bfa09d643c7d`  |
| 927    | Layout 1 | `bfa09d643c7d`  |
| 911    | Layout 1 | `bfa09d643c7d`  |
| 904    | Layout 1 | `bfa09d643c7d`  |
| 899    | Layout 1 | `bfa09d643c7d`  |
| 894    | Layout 1 | `bfa09d643c7d`  |
| 885    | Layout 1 | `bfa09d643c7d`  |
| 879    | Layout 1 | `bfa09d643c7d`  |
| 872    | Layout 1 | `bfa09d643c7d`  |
| 864    | Layout 1 | `bfa09d643c7d`  |
| 855    | Layout 1 | `bfa09d643c7d`  |
| 853    | Layout 1 | `bfa09d643c7d`  |
| 845    | Layout 1 | `bfa09d643c7d`  |
| 837    | Layout 1 | `bfa09d643c7d`  |
| 829    | Layout 1 | `bfa09d643c7d`  |
| 822    | Layout 1 | `bfa09d643c7d`  |
| 814    | Layout 1 | `bfa09d643c7d`  |
| 805    | Layout 1 | `bfa09d643c7d`  |
| 794    | Layout 1 | `bfa09d643c7d`  |
| 787    | Layout 1 | `bfa09d643c7d`  |
| 780    | Layout 1 | `bfa09d643c7d`  |
| 771    | Layout 1 | `bfa09d643c7d`  |
| 760    | Layout 1 | `bfa09d643c7d`  |
| 748    | Layout 1 | `bfa09d643c7d`  |
| 741    | Layout 1 | `bfa09d643c7d`  |
| 736    | Layout 1 | `bfa09d643c7d`  |
| 731    | Layout 1 | `bfa09d643c7d`  |
| 723    | Layout 1 | `bfa09d643c7d`  |
| 711    | Layout 1 | `bfa09d643c7d`  |
| 707    | Layout 1 | `bfa09d643c7d`  |
| 697    | Layout 1 | `bfa09d643c7d`  |
| 689    | Layout 1 | `bfa09d643c7d`  |
| 683    | Layout 1 | `bfa09d643c7d`  |
| 678    | Layout 1 | `bfa09d643c7d`  |
| 670    | Layout 1 | `bfa09d643c7d`  |
| 661    | Layout 1 | `bfa09d643c7d`  |
| 656    | Layout 1 | `bfa09d643c7d`  |
| 652    | Layout 1 | `bfa09d643c7d`  |
| 643    | Layout 1 | `bfa09d643c7d`  |
| 637    | Layout 1 | `bfa09d643c7d`  |
| 630    | Layout 1 | `bfa09d643c7d`  |
| 627    | Layout 1 | `bfa09d643c7d`  |
| 621    | Layout 1 | `bfa09d643c7d`  |
| 617    | Layout 1 | `bfa09d643c7d`  |
| 615    | Layout 1 | `bfa09d643c7d`  |
| 606    | Layout 1 | `bfa09d643c7d`  |
| 599    | Layout 1 | `bfa09d643c7d`  |
| 592    | Layout 1 | `bfa09d643c7d`  |
| 586    | Layout 1 | `bfa09d643c7d`  |
| 577    | Layout 1 | `bfa09d643c7d`  |
| 569    | Layout 1 | `bfa09d643c7d`  |
| 561    | Layout 1 | `bfa09d643c7d`  |
| 554    | Layout 1 | `bfa09d643c7d`  |
| 542    | Layout 1 | `bfa09d643c7d`  |
| 532    | Layout 1 | `bfa09d643c7d`  |
| 531    | Layout 1 | `bfa09d643c7d`  |
| 526    | Layout 1 | `bfa09d643c7d`  |
| 521    | Layout 1 | `bfa09d643c7d`  |
| 517    | Layout 1 | `bfa09d643c7d`  |
| 510    | Layout 1 | `bfa09d643c7d`  |
| 508    | Layout 1 | `bfa09d643c7d`  |
| 504    | Layout 1 | `bfa09d643c7d`  |
| 497    | Layout 1 | `bfa09d643c7d`  |
| 491    | Layout 1 | `bfa09d643c7d`  |
| 485    | Layout 1 | `bfa09d643c7d`  |
| 478    | Layout 1 | `bfa09d643c7d`  |
| 472    | Layout 1 | `bfa09d643c7d`  |
| 466    | Layout 1 | `bfa09d643c7d`  |
| 457    | Layout 1 | `bfa09d643c7d`  |
| 452    | Layout 1 | `bfa09d643c7d`  |
| 449    | Layout 1 | `bfa09d643c7d`  |
| 435    | Layout 1 | `bfa09d643c7d`  |

<!-- versions:end -->

## Companion Files

None read. The skeleton the bone ids belong to is a `.pab` file that the clip does not name.

## Layout 1

### File Layout

| Offset          | Type                              | Field         | Notes |
| --------------- | --------------------------------- | ------------- | ----- |
| `+0x00`         | char[4]                           | magic         | ASCII `PAR ` |
| `+0x04`         | u8                                | kind          | `0x02` on every `.paa` |
| `+0x05`         | u8                                | version       | `2` on 71,285 of 71,286 files (client 3483), `1` on one; version 1 picks Node V1 |
| `+0x06`         | bytes[10]                         | unknown_06    | `00 01 02 03 04 05 06 07 08 09` on 71,078 files (client 3483); `00 00 01 02 03 04 05 06 07 08` on 208 |
| `+0x10`         | u16                               | node_count    | `0` on 913 files (client 3483), up to `254` |
| `+0x12`         | f32                               | duration      | `_animationTime`, seconds; the last key's `time` in seconds on 69,633 of the 70,373 clips with nodes (client 3483), later than it on the rest |
| `+0x16`         | u32                               | key_data_size | `_dataSizeInByte`: the bytes of every key in the file, ids and counts left out, on all 71,286 files |
| `+0x1A`         | Node[node_count] if version != 1  | nodes         |  |
| `nodes+0x00`    | Node V1[node_count] if version = 1 | nodes_v1     |  |

### Node (variable: 10 bytes + keys)

The 2016 `PACharacterAnimationNode`.

| Offset                | Type                                     | Field                 | Notes |
| --------------------- | ---------------------------------------- | --------------------- | ----- |
| `+0x00`               | u32                                      | bone_id               | `_hash`: a `.pab` `bone_id` on 262,385 of 263,395 nodes in 2,000 sampled clips (client 3483) |
| `+0x04`               | u16                                      | scale_key_count       | `_num_s_keys` |
| `+0x06`               | Scale Key[scale_key_count]               | scale_keys            |  |
| `scale_keys+0x00`     | u16                                      | rotation_key_count    | `_num_r_keys` |
| `scale_keys+0x02`     | Rotation Key[rotation_key_count]         | rotation_keys         |  |
| `rotation_keys+0x00`  | u16                                      | translation_key_count | `_num_t_keys` |
| `rotation_keys+0x02`  | Translation Key[translation_key_count]   | translation_keys      |  |

### Scale Key (8 bytes)

The 2016 `s_key`.

| Offset  | Type   | Field | Notes |
| ------- | ------ | ----- | ----- |
| `+0x00` | u16    | time  | `_t`, milliseconds; the first key of every list is `0` and the times rise in every list of the 2,000 sampled clips |
| `+0x02` | f16[3] | scale | `_v`; `1.0` on 97.6% of the sampled values |

### Rotation Key (10 bytes)

The 2016 `r_key`.

| Offset  | Type   | Field    | Notes |
| ------- | ------ | -------- | ----- |
| `+0x00` | u16    | time     | As in Scale Key |
| `+0x02` | f16[4] | rotation | `_v`, a unit quaternion x, y, z, w relative to the parent bone |

### Translation Key (8 bytes)

The 2016 `t_key`.

| Offset  | Type   | Field       | Notes |
| ------- | ------ | ----------- | ----- |
| `+0x00` | u16    | time        | As in Scale Key |
| `+0x02` | f16[3] | translation | `_v`, centimetres relative to the parent bone |

### Node V1 (variable: 10 bytes + keys)

Version 1: the same sizes with i16 values.

| Offset                | Type                                      | Field                 | Notes |
| --------------------- | ----------------------------------------- | --------------------- | ----- |
| `+0x00`               | u32                                       | bone_id               | As in Node |
| `+0x04`               | u16                                       | scale_key_count       | As in Node |
| `+0x06`               | Scale Key V1[scale_key_count]             | scale_keys            |  |
| `scale_keys+0x00`     | u16                                       | rotation_key_count    | As in Node |
| `scale_keys+0x02`     | Rotation Key V1[rotation_key_count]       | rotation_keys         |  |
| `rotation_keys+0x00`  | u16                                       | translation_key_count | As in Node |
| `rotation_keys+0x02`  | Translation Key V1[translation_key_count] | translation_keys      |  |

### Scale Key V1 (8 bytes)

| Offset  | Type   | Field | Notes |
| ------- | ------ | ----- | ----- |
| `+0x00` | u16    | time  | As in Scale Key |
| `+0x02` | i16[3] | scale | `1000` where version 2 holds `1.0` |

### Rotation Key V1 (10 bytes)

| Offset  | Type   | Field    | Notes |
| ------- | ------ | -------- | ----- |
| `+0x00` | u16    | time     | As in Scale Key |
| `+0x02` | i16[4] | rotation | `16384, -16384, 16384, -16384` in the one file: a unit quaternion over 32,768 |

### Translation Key V1 (8 bytes)

| Offset  | Type   | Field       | Notes |
| ------- | ------ | ----------- | ----- |
| `+0x00` | u16    | time        | As in Scale Key |
| `+0x02` | i16[3] | translation | `0` in the one file, so its scale does not show |

## Finding a Clip's Skeleton

A clip names no skeleton. The motion folders mirror the model folders by their first two levels: the clips under `character/motion/1_pc/17_psw/` belong with the skeletons under `character/model/1_pc/17_psw/`. In 2,000 sampled clips (client 3483), 1,845 have a `.pab` that holds every bone id they name, and for 1,650 of them such a skeleton sits under the mirrored model folder. A mirrored folder also holds clips of other skeletons (pets, mounts, gear), so the browser takes the `.pab` under it that holds the most of the clip's ids.

## Notes

- Every `.paa` on client 3483 walks to its last byte by this layout (71,286 files). The version 1 file is `character/motion/6_object/t0093_the_outside_sink_0001/t0093_00_00_00_stand_idle_00.paa`.
- The 2016 loader, `PACharacterAnimation::loadAnimationData`, accepts `kind` `2` with `version` `2` only. It reads `node_count`, `duration` into `_animationTime` (a negative value becomes `0`), `key_data_size` into `_dataSizeInByte` (the size of the key buffer it allocates), then per node `bone_id` and the three counted lists, each key copied as is.
- The keys are local transforms of the skeleton's bones: in 500 sampled clips, matched to the `.pab` holding most of their bone ids, the first rotation key equals the bone's `rotation` on 20,690 of 65,454 nodes (309 when read w first) and the first translation key its `translation` in centimetres on 39,501.
- sibercat/PAZ-Unpacker (MIT) gave the first reading of the node and key layout.

## Open Questions

### `unknown_06`

The same ten bytes as `unknown_06` of [`skeleton_pab.md`](skeleton_pab.md), where the 2016 loader fills its header buffer with `0` to `9` before it reads the file. 208 clips hold `00 00 01 02 03 04 05 06 07 08`.
