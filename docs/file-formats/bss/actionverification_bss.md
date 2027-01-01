# `actionverification.bss` Format

## Purpose

A list of actions per character: each character key holds action name
hashes, each with an `AbleCallTime` value. On client 3474 the file holds 14
characters and 150 actions. Five are the player classes Warrior (`1`),
Ranger (`2`), Sorcerer (`3`), Tamer (`5`) and Musa (`21`), with one action
each (`BT_WAIT`, `BT_skill_SkyFall`, `BT_skill_ThrustAndSmash_AttQ1`). The
other nine are the hero characters `65002` to `65037` (Jordine, Peony,
Ahon Kirus, Povios, Syaki, Nelydormin, Orwen, Striker, Tamer in LOC type 6),
with 12 to 23 `SHADOW_*` and `BT_ROLL_*` actions each. Each hero key is
`64950` plus one of the class types in
[`actionverificationindex.dbss`](../dbss/actionverificationindex_dbss.md) (see
Notes).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                     | Bytes | Records                  | Row bytes |
| ------ | -------------- | ------------------------ | ----- | ------------------------ | --------- |
| 3      | 3561 and later | `actionverification.bss` | 1,332 | 14 Character, 150 Action | 8         |
| 2      | 1280 to 3537   | `actionverification.bss` | 1,304 | 150 Action, 14 Character | 8         |
| 1      | 1220 to 1230   | `actionverification.bss` | 100   | 5 Row                    | 16        |

| Layout | File                     | Known            | Unknown      |
| ------ | ------------------------ | ---------------- | ------------ |
| 3      | `actionverification.bss` | 1,332 B (100.0%) | 0 B (0.0%)   |
| 2      | `actionverification.bss` | 1,304 B (100.0%) | 0 B (0.0%)   |
| 1      | `actionverification.bss` | 60 B (60.0%)     | 40 B (40.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 3             | `093c709f9935`  |
| 3561   | Layout 3             | `093c709f9935`  |
| 3537   | Layout 2             | `093c709f9935`  |
| 3483   | Layout 2             | `093c709f9935`  |
| 3482   | Layout 2             | `093c709f9935`  |
| 3474   | Layout 2             | `093c709f9935`  |
| 3473   | Layout 2             | `093c709f9935`  |
| 3464   | Layout 2             | `093c709f9935`  |
| 3458   | Layout 2             | `093c709f9935`  |
| 3454   | Layout 2             | `093c709f9935`  |
| 3444   | Layout 2             | `093c709f9935`  |
| 3435   | Layout 2             | `093c709f9935`  |
| 3426   | Layout 2             | `093c709f9935`  |
| 3418   | Layout 2             | `093c709f9935`  |
| 3412   | Layout 2             | `093c709f9935`  |
| 3402   | Layout 2             | `093c709f9935`  |
| 3396   | Layout 2             | `093c709f9935`  |
| 3387   | Layout 2             | `093c709f9935`  |
| 3381   | Layout 2             | `093c709f9935`  |
| 3373   | Layout 2             | `093c709f9935`  |
| 3364   | Layout 2             | `093c709f9935`  |
| 3356   | Layout 2             | `093c709f9935`  |
| 3349   | Layout 2             | `093c709f9935`  |
| 3342   | Layout 2             | `093c709f9935`  |
| 3335   | Layout 2             | `093c709f9935`  |
| 3326   | Layout 2             | `093c709f9935`  |
| 3321   | Layout 2             | `093c709f9935`  |
| 3314   | Layout 2             | `093c709f9935`  |
| 3303   | Layout 2             | `093c709f9935`  |
| 3302   | Layout 2             | `093c709f9935`  |
| 3293   | Layout 2             | `093c709f9935`  |
| 3283   | Layout 2             | `093c709f9935`  |
| 3275   | Layout 2             | `093c709f9935`  |
| 3267   | Layout 2             | `093c709f9935`  |
| 3258   | Layout 2             | `093c709f9935`  |
| 3251   | Layout 2             | `093c709f9935`  |
| 3242   | Layout 2             | `093c709f9935`  |
| 3235   | Layout 2             | `093c709f9935`  |
| 3229   | Layout 2             | `093c709f9935`  |
| 3212   | Layout 2             | `093c709f9935`  |
| 3203   | Layout 2             | `093c709f9935`  |
| 3193   | Layout 2             | `093c709f9935`  |
| 3186   | Layout 2             | `093c709f9935`  |
| 3177   | Layout 2             | `093c709f9935`  |
| 3169   | Layout 2             | `093c709f9935`  |
| 3158   | Layout 2             | `093c709f9935`  |
| 3151   | Layout 2             | `093c709f9935`  |
| 3144   | Layout 2             | `093c709f9935`  |
| 3133   | Layout 2             | `093c709f9935`  |
| 3125   | Layout 2             | `093c709f9935`  |
| 3118   | Layout 2             | `093c709f9935`  |
| 3111   | Layout 2             | `093c709f9935`  |
| 3103   | Layout 2             | `093c709f9935`  |
| 3095   | Layout 2             | `093c709f9935`  |
| 3086   | Layout 2             | `093c709f9935`  |
| 3072   | Layout 2             | `093c709f9935`  |
| 3062   | Layout 2             | `093c709f9935`  |
| 3052   | Layout 2             | `093c709f9935`  |
| 3045   | Layout 2             | `093c709f9935`  |
| 3037   | Layout 2             | `093c709f9935`  |
| 3030   | Layout 2             | `093c709f9935`  |
| 3021   | Layout 2             | `093c709f9935`  |
| 3012   | Layout 2             | `093c709f9935`  |
| 3002   | Layout 2             | `093c709f9935`  |
| 2995   | Layout 2             | `093c709f9935`  |
| 2987   | Layout 2             | `093c709f9935`  |
| 2978   | Layout 2             | `093c709f9935`  |
| 2970   | Layout 2             | `093c709f9935`  |
| 2959   | Layout 2             | `093c709f9935`  |
| 2951   | Layout 2             | `093c709f9935`  |
| 2942   | Layout 2             | `093c709f9935`  |
| 2935   | Layout 2             | `093c709f9935`  |
| 2932   | Layout 2             | `093c709f9935`  |
| 2923   | Layout 2             | `093c709f9935`  |
| 2919   | Layout 2             | `093c709f9935`  |
| 2907   | Layout 2             | `093c709f9935`  |
| 2900   | Layout 2             | `093c709f9935`  |
| 2891   | Layout 2             | `093c709f9935`  |
| 2882   | Layout 2             | `093c709f9935`  |
| 2872   | Layout 2             | `093c709f9935`  |
| 2863   | Layout 2             | `093c709f9935`  |
| 2855   | Layout 2             | `093c709f9935`  |
| 2849   | Layout 2             | `093c709f9935`  |
| 2844   | Layout 2             | `093c709f9935`  |
| 2834   | Layout 2             | `093c709f9935`  |
| 2825   | Layout 2             | `093c709f9935`  |
| 2819   | Layout 2             | `093c709f9935`  |
| 2811   | Layout 2             | `093c709f9935`  |
| 2803   | Layout 2             | `093c709f9935`  |
| 2794   | Layout 2             | `093c709f9935`  |
| 2783   | Layout 2             | `093c709f9935`  |
| 2774   | Layout 2             | `093c709f9935`  |
| 2765   | Layout 2             | `093c709f9935`  |
| 2756   | Layout 2             | `093c709f9935`  |
| 2750   | Layout 2             | `093c709f9935`  |
| 2743   | Layout 2             | `093c709f9935`  |
| 2736   | Layout 2             | `093c709f9935`  |
| 2726   | Layout 2             | `093c709f9935`  |
| 2717   | Layout 2             | `093c709f9935`  |
| 2709   | Layout 2             | `093c709f9935`  |
| 2703   | Layout 2             | `093c709f9935`  |
| 2695   | Layout 2             | `093c709f9935`  |
| 2684   | Layout 2             | `093c709f9935`  |
| 2672   | Layout 2             | `093c709f9935`  |
| 2665   | Layout 2             | `093c709f9935`  |
| 2657   | Layout 2             | `093c709f9935`  |
| 2649   | Layout 2             | `093c709f9935`  |
| 2644   | Layout 2             | `093c709f9935`  |
| 2637   | Layout 2             | `093c709f9935`  |
| 2629   | Layout 2             | `093c709f9935`  |
| 2619   | Layout 2             | `093c709f9935`  |
| 2612   | Layout 2             | `093c709f9935`  |
| 2606   | Layout 2             | `093c709f9935`  |
| 2602   | Layout 2             | `093c709f9935`  |
| 2601   | Layout 2             | `093c709f9935`  |
| 2592   | Layout 2             | `093c709f9935`  |
| 2583   | Layout 2             | `093c709f9935`  |
| 2575   | Layout 2             | `093c709f9935`  |
| 2567   | Layout 2             | `093c709f9935`  |
| 2560   | Layout 2             | `093c709f9935`  |
| 2553   | Layout 2             | `093c709f9935`  |
| 2545   | Layout 2             | `093c709f9935`  |
| 2538   | Layout 2             | `093c709f9935`  |
| 2529   | Layout 2             | `093c709f9935`  |
| 2519   | Layout 2             | `093c709f9935`  |
| 2513   | Layout 2             | `093c709f9935`  |
| 2510   | Layout 2             | `093c709f9935`  |
| 2507   | Layout 2             | `093c709f9935`  |
| 2503   | Layout 2             | `093c709f9935`  |
| 2498   | Layout 2             | `093c709f9935`  |
| 2492   | Layout 2             | `093c709f9935`  |
| 2487   | Layout 2             | `093c709f9935`  |
| 2480   | Layout 2             | `093c709f9935`  |
| 2474   | Layout 2             | `093c709f9935`  |
| 2468   | Layout 2             | `093c709f9935`  |
| 2460   | Layout 2             | `093c709f9935`  |
| 2453   | Layout 2             | `093c709f9935`  |
| 2444   | Layout 2             | `093c709f9935`  |
| 2438   | Layout 2             | `093c709f9935`  |
| 2434   | Layout 2             | `093c709f9935`  |
| 2429   | Layout 2             | `093c709f9935`  |
| 2421   | Layout 2             | `093c709f9935`  |
| 2414   | Layout 2             | `093c709f9935`  |
| 2407   | Layout 2             | `093c709f9935`  |
| 2401   | Layout 2             | `093c709f9935`  |
| 2397   | Layout 2             | `093c709f9935`  |
| 2393   | Layout 2             | `093c709f9935`  |
| 2384   | Layout 2             | `093c709f9935`  |
| 2378   | Layout 2             | `093c709f9935`  |
| 2372   | Layout 2             | `093c709f9935`  |
| 2358   | Layout 2             | `093c709f9935`  |
| 2352   | Layout 2             | `093c709f9935`  |
| 2347   | Layout 2             | `093c709f9935`  |
| 2343   | Layout 2             | `093c709f9935`  |
| 2335   | Layout 2             | `093c709f9935`  |
| 2327   | Layout 2             | `093c709f9935`  |
| 2324   | Layout 2             | `093c709f9935`  |
| 2319   | Layout 2             | `093c709f9935`  |
| 2313   | Layout 2             | `093c709f9935`  |
| 2308   | Layout 2             | `093c709f9935`  |
| 2302   | Layout 2             | `093c709f9935`  |
| 2295   | Layout 2             | `093c709f9935`  |
| 2290   | Layout 2             | `093c709f9935`  |
| 2284   | Layout 2             | `093c709f9935`  |
| 2276   | Layout 2             | `093c709f9935`  |
| 2269   | Layout 2             | `093c709f9935`  |
| 2259   | Layout 2             | `093c709f9935`  |
| 2250   | Layout 2             | `093c709f9935`  |
| 2243   | Layout 2             | `093c709f9935`  |
| 2235   | Layout 2             | `093c709f9935`  |
| 2229   | Layout 2             | `093c709f9935`  |
| 2224   | Layout 2             | `093c709f9935`  |
| 2218   | Layout 2             | `093c709f9935`  |
| 2215   | Layout 2             | `093c709f9935`  |
| 2207   | Layout 2             | `093c709f9935`  |
| 2203   | Layout 2             | `093c709f9935`  |
| 2196   | Layout 2             | `093c709f9935`  |
| 2192   | Layout 2             | `093c709f9935`  |
| 2189   | Layout 2             | `093c709f9935`  |
| 2183   | Layout 2             | `093c709f9935`  |
| 2179   | Layout 2             | `093c709f9935`  |
| 2171   | Layout 2             | `093c709f9935`  |
| 2163   | Layout 2             | `093c709f9935`  |
| 2156   | Layout 2             | `093c709f9935`  |
| 2151   | Layout 2             | `093c709f9935`  |
| 2147   | Layout 2             | `093c709f9935`  |
| 2142   | Layout 2             | `093c709f9935`  |
| 2138   | Layout 2             | `093c709f9935`  |
| 2134   | Layout 2             | `093c709f9935`  |
| 2130   | Layout 2             | `093c709f9935`  |
| 2122   | Layout 2             | `093c709f9935`  |
| 2107   | Layout 2             | `093c709f9935`  |
| 2098   | Layout 2             | `093c709f9935`  |
| 2089   | Layout 2             | `093c709f9935`  |
| 2081   | Layout 2             | `093c709f9935`  |
| 2073   | Layout 2             | `093c709f9935`  |
| 2067   | Layout 2             | `093c709f9935`  |
| 2063   | Layout 2             | `093c709f9935`  |
| 2059   | Layout 2             | `093c709f9935`  |
| 2052   | Layout 2             | `093c709f9935`  |
| 2044   | Layout 2             | `093c709f9935`  |
| 2039   | Layout 2             | `093c709f9935`  |
| 2032   | Layout 2             | `093c709f9935`  |
| 2025   | Layout 2             | `093c709f9935`  |
| 2011   | Layout 2             | `093c709f9935`  |
| 2005   | Layout 2             | `093c709f9935`  |
| 2000   | Layout 2             | `093c709f9935`  |
| 1996   | Layout 2             | `093c709f9935`  |
| 1991   | Layout 2             | `093c709f9935`  |
| 1985   | Layout 2             | `093c709f9935`  |
| 1980   | Layout 2             | `093c709f9935`  |
| 1969   | Layout 2             | `093c709f9935`  |
| 1964   | Layout 2             | `093c709f9935`  |
| 1958   | Layout 2             | `093c709f9935`  |
| 1950   | Layout 2             | `093c709f9935`  |
| 1945   | Layout 2             | `093c709f9935`  |
| 1937   | Layout 2             | `093c709f9935`  |
| 1933   | Layout 2             | `093c709f9935`  |
| 1927   | Layout 2             | `093c709f9935`  |
| 1921   | Layout 2             | `093c709f9935`  |
| 1914   | Layout 2             | `093c709f9935`  |
| 1908   | Layout 2             | `093c709f9935`  |
| 1897   | Layout 2             | `093c709f9935`  |
| 1892   | Layout 2             | `093c709f9935`  |
| 1886   | Layout 2             | `093c709f9935`  |
| 1881   | Layout 2             | `093c709f9935`  |
| 1871   | Layout 2             | `093c709f9935`  |
| 1866   | Layout 2             | `093c709f9935`  |
| 1862   | Layout 2             | `093c709f9935`  |
| 1854   | Layout 2             | `093c709f9935`  |
| 1846   | Layout 2             | `093c709f9935`  |
| 1838   | Layout 2             | `093c709f9935`  |
| 1832   | Layout 2             | `093c709f9935`  |
| 1826   | Layout 2             | `093c709f9935`  |
| 1822   | Layout 2             | `093c709f9935`  |
| 1818   | Layout 2             | `093c709f9935`  |
| 1804   | Layout 2             | `093c709f9935`  |
| 1794   | Layout 2             | `093c709f9935`  |
| 1790   | Layout 2             | `093c709f9935`  |
| 1784   | Layout 2             | `093c709f9935`  |
| 1774   | Layout 2             | `093c709f9935`  |
| 1771   | Layout 2             | `093c709f9935`  |
| 1762   | Layout 2             | `093c709f9935`  |
| 1759   | Layout 2             | `093c709f9935`  |
| 1754   | Layout 2             | `093c709f9935`  |
| 1749   | Layout 2             | `093c709f9935`  |
| 1743   | Layout 2             | `093c709f9935`  |
| 1737   | Layout 2             | `093c709f9935`  |
| 1731   | Layout 2             | `093c709f9935`  |
| 1725   | Layout 2             | `093c709f9935`  |
| 1717   | Layout 2             | `093c709f9935`  |
| 1710   | Layout 2             | `093c709f9935`  |
| 1704   | Layout 2             | `093c709f9935`  |
| 1698   | Layout 2             | `093c709f9935`  |
| 1690   | Layout 2             | `093c709f9935`  |
| 1685   | Layout 2             | `093c709f9935`  |
| 1680   | Layout 2             | `093c709f9935`  |
| 1674   | Layout 2             | `093c709f9935`  |
| 1668   | Layout 2             | `093c709f9935`  |
| 1659   | Layout 2             | `093c709f9935`  |
| 1649   | Layout 2             | `093c709f9935`  |
| 1642   | Layout 2             | `093c709f9935`  |
| 1636   | Layout 2             | `093c709f9935`  |
| 1628   | Layout 2             | `093c709f9935`  |
| 1622   | Layout 2             | `093c709f9935`  |
| 1614   | Layout 2             | `093c709f9935`  |
| 1608   | Layout 2             | `093c709f9935`  |
| 1602   | Layout 2             | `093c709f9935`  |
| 1598   | Layout 2             | `093c709f9935`  |
| 1594   | Layout 2             | `093c709f9935`  |
| 1590   | Layout 2             | `093c709f9935`  |
| 1587   | Layout 2             | `093c709f9935`  |
| 1584   | Layout 2             | `093c709f9935`  |
| 1579   | Layout 2             | `093c709f9935`  |
| 1572   | Layout 2             | `093c709f9935`  |
| 1565   | Layout 2             | `093c709f9935`  |
| 1559   | Layout 2             | `093c709f9935`  |
| 1554   | Layout 2             | `093c709f9935`  |
| 1547   | Layout 2             | `093c709f9935`  |
| 1537   | Layout 2             | `093c709f9935`  |
| 1529   | Layout 2             | `093c709f9935`  |
| 1524   | Layout 2             | `093c709f9935`  |
| 1519   | Layout 2             | `093c709f9935`  |
| 1509   | Layout 2             | `093c709f9935`  |
| 1506   | Layout 2             | `093c709f9935`  |
| 1504   | Layout 2             | `093c709f9935`  |
| 1500   | Layout 2             | `093c709f9935`  |
| 1493   | Layout 2             | `093c709f9935`  |
| 1489   | Layout 2             | `093c709f9935`  |
| 1485   | Layout 2             | `093c709f9935`  |
| 1481   | Layout 2             | `093c709f9935`  |
| 1474   | Layout 2             | `093c709f9935`  |
| 1466   | Layout 2             | `093c709f9935`  |
| 1462   | Layout 2             | `093c709f9935`  |
| 1459   | Layout 2             | `093c709f9935`  |
| 1453   | Layout 2             | `093c709f9935`  |
| 1450   | Layout 2             | `093c709f9935`  |
| 1445   | Layout 2             | `093c709f9935`  |
| 1439   | Layout 2             | `093c709f9935`  |
| 1433   | Layout 2             | `093c709f9935`  |
| 1430   | Layout 2             | `093c709f9935`  |
| 1426   | Layout 2             | `093c709f9935`  |
| 1421   | Layout 2             | `093c709f9935`  |
| 1417   | Layout 2             | `093c709f9935`  |
| 1416   | Layout 2             | `093c709f9935`  |
| 1409   | Layout 2             | `093c709f9935`  |
| 1405   | Layout 2             | `093c709f9935`  |
| 1401   | Layout 2             | `093c709f9935`  |
| 1396   | Layout 2             | `093c709f9935`  |
| 1391   | Layout 2             | `093c709f9935`  |
| 1390   | Layout 2             | `093c709f9935`  |
| 1386   | Layout 2             | `093c709f9935`  |
| 1381   | Layout 2             | `093c709f9935`  |
| 1379   | Layout 2             | `093c709f9935`  |
| 1372   | Layout 2             | `093c709f9935`  |
| 1366   | Layout 2             | `093c709f9935`  |
| 1364   | Layout 2             | `093c709f9935`  |
| 1363   | Layout 2             | `093c709f9935`  |
| 1360   | Layout 2             | `093c709f9935`  |
| 1358   | Layout 2             | `093c709f9935`  |
| 1355   | Layout 2             | `093c709f9935`  |
| 1351   | Layout 2             | `093c709f9935`  |
| 1348   | Layout 2             | `093c709f9935`  |
| 1346   | Layout 2             | `093c709f9935`  |
| 1341   | Layout 2             | `093c709f9935`  |
| 1340   | Layout 2             | `093c709f9935`  |
| 1338   | Layout 2             | `093c709f9935`  |
| 1335   | Layout 2             | `093c709f9935`  |
| 1333   | Layout 2             | `093c709f9935`  |
| 1329   | Layout 2             | `093c709f9935`  |
| 1327   | Layout 2             | `093c709f9935`  |
| 1324   | Layout 2             | `093c709f9935`  |
| 1321   | Layout 2             | `093c709f9935`  |
| 1319   | Layout 2             | `093c709f9935`  |
| 1318   | Layout 2             | `093c709f9935`  |
| 1316   | Layout 2             | `093c709f9935`  |
| 1313   | Layout 2             | `093c709f9935`  |
| 1311   | Layout 2             | `093c709f9935`  |
| 1309   | Layout 2             | `093c709f9935`  |
| 1304   | Layout 2             | `093c709f9935`  |
| 1292   | Layout 2             | `093c709f9935`  |
| 1286   | Layout 2             | `093c709f9935`  |
| 1280   | Layout 2             | `093c709f9935`  |
| 1276   | No documented layout | `093c709f9935`  |
| 1267   | No documented layout | `093c709f9935`  |
| 1261   | No documented layout | `093c709f9935`  |
| 1256   | No documented layout | `093c709f9935`  |
| 1250   | No documented layout | `093c709f9935`  |
| 1246   | No documented layout | `093c709f9935`  |
| 1239   | No documented layout | `093c709f9935`  |
| 1230   | Layout 1             | `093c709f9935`  |
| 1226   | Layout 1             | `093c709f9935`  |
| 1220   | Layout 1             | `093c709f9935`  |
| 1217   | No file              | `093c709f9935`  |
| 1211   | No file              | `093c709f9935`  |
| 1210   | No file              | `093c709f9935`  |
| 1208   | No file              | `093c709f9935`  |
| 1203   | No file              | `093c709f9935`  |
| 1197   | No file              | `093c709f9935`  |
| 1194   | No file              | `093c709f9935`  |
| 1192   | No file              | `093c709f9935`  |
| 1187   | No file              | `093c709f9935`  |
| 1183   | No file              | `093c709f9935`  |
| 1177   | No file              | `093c709f9935`  |
| 1173   | No file              | `093c709f9935`  |
| 1167   | No file              | `093c709f9935`  |
| 1164   | No file              | `093c709f9935`  |
| 1156   | No file              | `093c709f9935`  |
| 1149   | No file              | `093c709f9935`  |
| 1144   | No file              | `093c709f9935`  |
| 1137   | No file              | `093c709f9935`  |
| 1132   | No file              | `093c709f9935`  |
| 1127   | No file              | `093c709f9935`  |
| 1122   | No file              | `093c709f9935`  |
| 1118   | No file              | `093c709f9935`  |
| 1114   | No file              | `093c709f9935`  |
| 1109   | No file              | `093c709f9935`  |
| 1102   | No file              | `093c709f9935`  |
| 1096   | No file              | `093c709f9935`  |
| 1088   | No file              | `093c709f9935`  |
| 1081   | No file              | `093c709f9935`  |
| 1076   | No file              | `093c709f9935`  |
| 1069   | No file              | `093c709f9935`  |
| 1064   | No file              | `093c709f9935`  |
| 1058   | No file              | `093c709f9935`  |
| 1051   | No file              | `093c709f9935`  |
| 1044   | No file              | `093c709f9935`  |
| 1036   | No file              | `093c709f9935`  |
| 1026   | No file              | `093c709f9935`  |
| 1016   | No file              | `093c709f9935`  |
| 1009   | No file              | `093c709f9935`  |
| 1005   | No file              | `093c709f9935`  |
| 1000   | No file              | `093c709f9935`  |
| 998    | No file              | `093c709f9935`  |
| 990    | No file              | `093c709f9935`  |
| 979    | No file              | `093c709f9935`  |
| 972    | No file              | `093c709f9935`  |
| 963    | No file              | `093c709f9935`  |
| 955    | No file              | `093c709f9935`  |
| 946    | No file              | `093c709f9935`  |
| 938    | No file              | `093c709f9935`  |
| 927    | No file              | `093c709f9935`  |
| 911    | No file              | `093c709f9935`  |
| 904    | No file              | `093c709f9935`  |
| 899    | No file              | `093c709f9935`  |
| 894    | No file              | `093c709f9935`  |
| 885    | No file              | `093c709f9935`  |
| 879    | No file              | `093c709f9935`  |
| 872    | No file              | `093c709f9935`  |
| 864    | No file              | `093c709f9935`  |
| 855    | No file              | `093c709f9935`  |
| 853    | No file              | `093c709f9935`  |
| 845    | No file              | `093c709f9935`  |
| 837    | No file              | `093c709f9935`  |
| 829    | No file              | `093c709f9935`  |
| 822    | No file              | `093c709f9935`  |
| 814    | No file              | `093c709f9935`  |
| 805    | No file              | `093c709f9935`  |
| 794    | No file              | `093c709f9935`  |
| 787    | No file              | `093c709f9935`  |
| 780    | No file              | `093c709f9935`  |
| 771    | No file              | `093c709f9935`  |
| 760    | No file              | `093c709f9935`  |
| 748    | No file              | `093c709f9935`  |
| 741    | No file              | `093c709f9935`  |
| 736    | No file              | `093c709f9935`  |
| 731    | No file              | `093c709f9935`  |
| 723    | No file              | `093c709f9935`  |
| 711    | No file              | `093c709f9935`  |
| 707    | No file              | `093c709f9935`  |
| 697    | No file              | `093c709f9935`  |
| 689    | No file              | `093c709f9935`  |
| 683    | No file              | `093c709f9935`  |
| 678    | No file              | `093c709f9935`  |
| 670    | No file              | `093c709f9935`  |
| 661    | No file              | `093c709f9935`  |
| 656    | No file              | `093c709f9935`  |
| 652    | No file              | `093c709f9935`  |
| 643    | No file              | `093c709f9935`  |
| 637    | No file              | `093c709f9935`  |
| 630    | No file              | `093c709f9935`  |
| 627    | No file              | `093c709f9935`  |
| 621    | No file              | `093c709f9935`  |
| 617    | No file              | `093c709f9935`  |
| 615    | No file              | `093c709f9935`  |
| 606    | No file              | `093c709f9935`  |
| 599    | No file              | `093c709f9935`  |
| 592    | No file              | `093c709f9935`  |
| 586    | No file              | `093c709f9935`  |
| 577    | No file              | `093c709f9935`  |
| 569    | No file              | `093c709f9935`  |
| 561    | No file              | `093c709f9935`  |
| 554    | No file              | `093c709f9935`  |
| 542    | No file              | `093c709f9935`  |
| 532    | No file              | `093c709f9935`  |
| 531    | No file              | `093c709f9935`  |
| 526    | No file              | `093c709f9935`  |
| 521    | No file              | `093c709f9935`  |
| 517    | No file              | `093c709f9935`  |
| 510    | No file              | `093c709f9935`  |
| 508    | No file              | `093c709f9935`  |
| 504    | No file              | `093c709f9935`  |
| 497    | No file              | `093c709f9935`  |
| 491    | No file              | `093c709f9935`  |
| 485    | No file              | `093c709f9935`  |
| 478    | No file              | `093c709f9935`  |
| 472    | No file              | `093c709f9935`  |
| 466    | No file              | `093c709f9935`  |
| 457    | No file              | `093c709f9935`  |
| 452    | No file              | `093c709f9935`  |
| 449    | No file              | `093c709f9935`  |
| 435    | No file              | `093c709f9935`  |

<!-- versions:end -->

## Companion Files

| File                         | Required | Role                                                          |
| ---------------------------- | -------- | ------------------------------------------------------------- |
| `characterstaticoffset.dbss` | Optional | Character keys with a `characterstatic.dbss` row, for the link |
| `languagedata_en.loc`        | Optional | Character names (LOC type 6, `str_id1` = character key)       |

All multi-byte values are little-endian.

## Layout 3

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

A `PABR` table of variable-size character entries with an empty string
table.

| Offset                | Type             | Field              | Notes                                         |
| --------------------- | ---------------- | ------------------ | --------------------------------------------- |
| `+0x00`               | char[4]          | magic              | ASCII `PABR`                                  |
| `+0x04`               | u32              | count              | Number of characters; `14` on client 3474     |
| `+0x08`               | Character[count] | characters         | See Character                                 |
| `characters+0x00`     | String Table     | string_table       | Empty string table                            |
| `string_table+0x00`   | u32              | string_table_start | End of the characters, `1320` on client 3561  |
| `string_table+0x04`   | u32              | zero               | `0`                                           |

The characters are in neither key order nor sheet order (`1`, `65002`,
`2`, `65003`, `3`, `65005`, `21`, `5`, `65008` and up on client 3474).

### Character (variable: 8 bytes + actions)

| Offset  | Type                 | Field        | Notes                                              |
| ------- | -------------------- | ------------ | -------------------------------------------------- |
| `+0x00` | u32                  | character_key | Character key (LOC type 6 name); unique in the file; see Notes |
| `+0x04` | u32                  | action_count | Number of actions                                  |
| `+0x08` | Action[action_count] | actions      | See Action                                         |

### Action (8 bytes)

| Offset  | Type | Field          | Notes                                                                 |
| ------- | ---- | -------------- | --------------------------------------------------------------------- |
| `+0x00` | u32  | action_hash    | `ascii_key_hash` of the action name (`_common/string_hash.py`); unique within a character |
| `+0x04` | u32  | able_call_time | `AbleCallTime`, the sheet value cut to a whole number (`598.290598` is stored as `598`) |

The actions of a character are not in sheet order either.

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes |
| ------- | ------------------ | ------------ | ----- |
| `+0x00` | u32                | string_count | `0`   |
| `+0x04` | pstr[string_count] | strings      | Empty |

## Layout 2

`character_key` is a u16.

### Character (variable: 6 bytes + actions)

| Offset  | Type                 | Field        | Notes                                              |
| ------- | -------------------- | ------------ | -------------------------------------------------- |
| `+0x00` | u16                  | character_key | |
| `+0x02` | u32                  | action_count | |
| `+0x06` | Action[action_count] | actions | |

## Layout 1

Client 1230 has one action per character and no action hash: 5 rows for
the five player classes of the newer layouts, in the same order, each with the same
`able_call_time` as its one action there.

### File Layout

| Offset              | Type         | Field              | Notes                                   |
| ------------------- | ------------ | ------------------ | --------------------------------------- |
| `+0x00`             | char[4]      | magic              | ASCII `PABR`                            |
| `+0x04`             | u32          | count              | Number of rows; `5` on client 1230      |
| `+0x08`             | Row[count]   | rows               | See Row                                 |
| `rows+0x00`         | String Table | string_table       | Empty string table                      |
| `string_table+0x00` | u32          | string_table_start | End of the rows, `88` on client 1230    |
| `string_table+0x04` | u32          | zero               | `0`                                     |

### Row (16 bytes)

| Offset  | Type | Field          | Notes                                    |
| ------- | ---- | -------------- | ---------------------------------------- |
| `+0x00` | u32  | unknown_00     | `8` in every row; see Open Questions     |
| `+0x04` | u32  | unknown_04     | `0` in every row                         |
| `+0x08` | u32  | character_key  | Player class character key               |
| `+0x0C` | u32  | able_call_time | As in Layout 2                           |

## Action Names

The client stores the names only as `action_hash`. The handler names an
action from the 29 action names of the version 1784 server sheet (see Field
Names), each hashed with `ascii_key_hash`; an action whose hash is not one
of them shows as hex. On client 3474 all 150 action hashes are one of the
29.

| Character keys  | Action names                                                                 |
| --------------- | ---------------------------------------------------------------------------- |
| `1`, `2`, `5`   | `BT_WAIT`                                                                    |
| `3`             | `BT_skill_SkyFall`                                                           |
| `21`            | `BT_skill_ThrustAndSmash_AttQ1`                                              |
| `65002` to `65037` | `SHADOW_ATTACK_1` to `SHADOW_ATTACK_6`, `SHADOW_ATTACK_1_2`, `SHADOW_ATTACK_F_1` to `SHADOW_ATTACK_F_5`, `SHADOW_ATTACK_L_1` to `SHADOW_ATTACK_L_3`, `SHADOW_ATTACK_L_1_C`, `SHADOW_ATTACK_R_1` to `SHADOW_ATTACK_R_3`, `SHADOW_ATTACK_R_1_C`, `SHADOW_DASHATTACK_1`, `SHADOW_JUMP_ATTACK`, `SHADOW_DASHJUMP_ATTACK`, `BT_ROLL_L`, `BT_ROLL_R`, `BT_ROLL_B` |

## Field Names

The names follow the `ActionVerification_Table` sheet of the version 1784
server datasheets, columns `CharacterKey`, `ActionName` and `AbleCallTime`.
All 150 sheet rows are in the client 1784 and 3474 files: the
`ascii_key_hash` of each `ActionName` is an `action_hash` of the row's
`CharacterKey`, and its `AbleCallTime`, cut to a whole number, is the stored
`able_call_time` (150 of 150 rows, client 3474). The decompiled version 1784
server code reads this sheet.

The 2016 PDB has no action verification type and the version 519 server
emulator's tables have no such table.

## Notes

- The client 1784, 1485, 2107, 2519, 3002, 3251 and 3474 files are byte for
  byte the same. Client 794 has no `actionverification.bss`.
- Each hero character key is `64950` plus a class type of
  [`actionverificationindex.dbss`](../dbss/actionverificationindex_dbss.md):
  `65002` Jordine is class type `52` Jordine, and the LOC names of the two
  agree for Peony, Ahon Kirus, Povios, Syaki, Nelydormin and Orwen as well.
  `65031` (Striker) and `65037` (Tamer) give `81` and `87`, which LOC type
  21 names `[PH] 22` and `[PH] 28`. Class types `61`, `65` and `71` have no
  character in this file.
- On client 3474 the five player class keys have a `characterstatic.dbss`
  row and the nine hero keys have none; every key has a LOC type 6 name.
- `BT_ROLL_L`, `BT_ROLL_R` and `BT_ROLL_B` hold `230` for every hero on
  client 3474 (`230.769231` in the sheet).

## Open Questions

### Unit of `able_call_time`

The sheet values are fractions such as `230.769231` (`3000 / 13`) and
`598.290598`; the stored values are whole numbers from `230` to `6300` on
client 3474. No client Lua file names `ActionVerification` or
`AbleCallTime`, so the unit (milliseconds or another time base) is not
confirmed.

### What the Layout 1 `unknown_00` Holds

Each client 1230 row starts with a u32 `8` and a u32 `0`. The `8` could
be the size of the `character_key` and `able_call_time` pair that follows,
or an action count of another meaning; with five identical rows the
reading cannot be told apart.
