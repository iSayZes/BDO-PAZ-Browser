# `bdobatchsummonmonsterss.bss` Format

## Purpose

A PABR table of the party summon scrolls: the party leader (or a player
with no party) summons with `ToClient_RequestBatchSummonMonster(summonKey,
summonLevel)` in `panel_batchsummonmonster.luac`, which shows the level
with the Ancient Ruins raid party text `LUA_ANCIENT_RUINS_RAID_PARTY_LEVEL`.
Each row is one summon level of one scroll: the summoned monster and the
AP, damage reduction, evasion, accuracy and HP added to it. On client 3482
it holds 20 rows of six scrolls, among them the Ancient Relic Crystal
Summon Scroll (`41583`, levels 1 to 5), Cartian Spell (`41587`), Pila Fe
Scroll (`41595`), Manshaum Narc's Stone (`41619`), Ibedor's Scroll
(`65771`) and Rift's Echo (`721058`).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes | Records | Row bytes |
| ------ | -------------- | ----------------------------- | ----- | ------- | --------- |
| 4      | 3561 and later | `bdobatchsummonmonsterss.bss` | 740   | 20 Row  | 36        |
| 3      | 2935 to 3537   | `bdobatchsummonmonsterss.bss` | 700   | 20 Row  | 34        |
| 2      | 1762 to 2932   | `bdobatchsummonmonsterss.bss` | 780   | 20 Row  | 38        |
| 1      | 1743 to 1759   | `bdobatchsummonmonsterss.bss` | 214   | 5 Row   | 38        |

| Layout | File                          | Known          | Unknown      |
| ------ | ----------------------------- | -------------- | ------------ |
| 4      | `bdobatchsummonmonsterss.bss` | 740 B (100.0%) | 0 B (0.0%)   |
| 3      | `bdobatchsummonmonsterss.bss` | 700 B (100.0%) | 0 B (0.0%)   |
| 2      | `bdobatchsummonmonsterss.bss` | 700 B (89.7%)  | 80 B (10.3%) |
| 1      | `bdobatchsummonmonsterss.bss` | 190 B (88.8%)  | 24 B (11.2%) |

Every client the doc check read, and the layout its files fit.

| Client | Result   | Checked against |
| ------ | -------- | --------------- |
| 3569   | Layout 4 | `96e192e35c4f`  |
| 3561   | Layout 4 | `96e192e35c4f`  |
| 3537   | Layout 3 | `96e192e35c4f`  |
| 3483   | Layout 3 | `96e192e35c4f`  |
| 3482   | Layout 3 | `96e192e35c4f`  |
| 3474   | Layout 3 | `96e192e35c4f`  |
| 3473   | Layout 3 | `96e192e35c4f`  |
| 3464   | Layout 3 | `96e192e35c4f`  |
| 3458   | Layout 3 | `96e192e35c4f`  |
| 3454   | Layout 3 | `96e192e35c4f`  |
| 3444   | Layout 3 | `96e192e35c4f`  |
| 3435   | Layout 3 | `96e192e35c4f`  |
| 3426   | Layout 3 | `96e192e35c4f`  |
| 3418   | Layout 3 | `96e192e35c4f`  |
| 3412   | Layout 3 | `96e192e35c4f`  |
| 3402   | Layout 3 | `96e192e35c4f`  |
| 3396   | Layout 3 | `96e192e35c4f`  |
| 3387   | Layout 3 | `96e192e35c4f`  |
| 3381   | Layout 3 | `96e192e35c4f`  |
| 3373   | Layout 3 | `96e192e35c4f`  |
| 3364   | Layout 3 | `96e192e35c4f`  |
| 3356   | Layout 3 | `96e192e35c4f`  |
| 3349   | Layout 3 | `96e192e35c4f`  |
| 3342   | Layout 3 | `96e192e35c4f`  |
| 3335   | Layout 3 | `96e192e35c4f`  |
| 3326   | Layout 3 | `96e192e35c4f`  |
| 3321   | Layout 3 | `96e192e35c4f`  |
| 3314   | Layout 3 | `96e192e35c4f`  |
| 3303   | Layout 3 | `96e192e35c4f`  |
| 3302   | Layout 3 | `96e192e35c4f`  |
| 3293   | Layout 3 | `96e192e35c4f`  |
| 3283   | Layout 3 | `96e192e35c4f`  |
| 3275   | Layout 3 | `96e192e35c4f`  |
| 3267   | Layout 3 | `96e192e35c4f`  |
| 3258   | Layout 3 | `96e192e35c4f`  |
| 3251   | Layout 3 | `96e192e35c4f`  |
| 3242   | Layout 3 | `96e192e35c4f`  |
| 3235   | Layout 3 | `96e192e35c4f`  |
| 3229   | Layout 3 | `96e192e35c4f`  |
| 3212   | Layout 3 | `96e192e35c4f`  |
| 3203   | Layout 3 | `96e192e35c4f`  |
| 3193   | Layout 3 | `96e192e35c4f`  |
| 3186   | Layout 3 | `96e192e35c4f`  |
| 3177   | Layout 3 | `96e192e35c4f`  |
| 3169   | Layout 3 | `96e192e35c4f`  |
| 3158   | Layout 3 | `96e192e35c4f`  |
| 3151   | Layout 3 | `96e192e35c4f`  |
| 3144   | Layout 3 | `96e192e35c4f`  |
| 3133   | Layout 3 | `96e192e35c4f`  |
| 3125   | Layout 3 | `96e192e35c4f`  |
| 3118   | Layout 3 | `96e192e35c4f`  |
| 3111   | Layout 3 | `96e192e35c4f`  |
| 3103   | Layout 3 | `96e192e35c4f`  |
| 3095   | Layout 3 | `96e192e35c4f`  |
| 3086   | Layout 3 | `96e192e35c4f`  |
| 3072   | Layout 3 | `96e192e35c4f`  |
| 3062   | Layout 3 | `96e192e35c4f`  |
| 3052   | Layout 3 | `96e192e35c4f`  |
| 3045   | Layout 3 | `96e192e35c4f`  |
| 3037   | Layout 3 | `96e192e35c4f`  |
| 3030   | Layout 3 | `96e192e35c4f`  |
| 3021   | Layout 3 | `96e192e35c4f`  |
| 3012   | Layout 3 | `96e192e35c4f`  |
| 3002   | Layout 3 | `96e192e35c4f`  |
| 2995   | Layout 3 | `96e192e35c4f`  |
| 2987   | Layout 3 | `96e192e35c4f`  |
| 2978   | Layout 3 | `96e192e35c4f`  |
| 2970   | Layout 3 | `96e192e35c4f`  |
| 2959   | Layout 3 | `96e192e35c4f`  |
| 2951   | Layout 3 | `96e192e35c4f`  |
| 2942   | Layout 3 | `96e192e35c4f`  |
| 2935   | Layout 3 | `96e192e35c4f`  |
| 2932   | Layout 2 | `96e192e35c4f`  |
| 2923   | Layout 2 | `96e192e35c4f`  |
| 2919   | Layout 2 | `96e192e35c4f`  |
| 2907   | Layout 2 | `96e192e35c4f`  |
| 2900   | Layout 2 | `96e192e35c4f`  |
| 2891   | Layout 2 | `96e192e35c4f`  |
| 2882   | Layout 2 | `96e192e35c4f`  |
| 2872   | Layout 2 | `96e192e35c4f`  |
| 2863   | Layout 2 | `96e192e35c4f`  |
| 2855   | Layout 2 | `96e192e35c4f`  |
| 2849   | Layout 2 | `96e192e35c4f`  |
| 2844   | Layout 2 | `96e192e35c4f`  |
| 2834   | Layout 2 | `96e192e35c4f`  |
| 2825   | Layout 2 | `96e192e35c4f`  |
| 2819   | Layout 2 | `96e192e35c4f`  |
| 2811   | Layout 2 | `96e192e35c4f`  |
| 2803   | Layout 2 | `96e192e35c4f`  |
| 2794   | Layout 2 | `96e192e35c4f`  |
| 2783   | Layout 2 | `96e192e35c4f`  |
| 2774   | Layout 2 | `96e192e35c4f`  |
| 2765   | Layout 2 | `96e192e35c4f`  |
| 2756   | Layout 2 | `96e192e35c4f`  |
| 2750   | Layout 2 | `96e192e35c4f`  |
| 2743   | Layout 2 | `96e192e35c4f`  |
| 2736   | Layout 2 | `96e192e35c4f`  |
| 2726   | Layout 2 | `96e192e35c4f`  |
| 2717   | Layout 2 | `96e192e35c4f`  |
| 2709   | Layout 2 | `96e192e35c4f`  |
| 2703   | Layout 2 | `96e192e35c4f`  |
| 2695   | Layout 2 | `96e192e35c4f`  |
| 2684   | Layout 2 | `96e192e35c4f`  |
| 2672   | Layout 2 | `96e192e35c4f`  |
| 2665   | Layout 2 | `96e192e35c4f`  |
| 2657   | Layout 2 | `96e192e35c4f`  |
| 2649   | Layout 2 | `96e192e35c4f`  |
| 2644   | Layout 2 | `96e192e35c4f`  |
| 2637   | Layout 2 | `96e192e35c4f`  |
| 2629   | Layout 2 | `96e192e35c4f`  |
| 2619   | Layout 2 | `96e192e35c4f`  |
| 2612   | Layout 2 | `96e192e35c4f`  |
| 2606   | Layout 2 | `96e192e35c4f`  |
| 2602   | Layout 2 | `96e192e35c4f`  |
| 2601   | Layout 2 | `96e192e35c4f`  |
| 2592   | Layout 2 | `96e192e35c4f`  |
| 2583   | Layout 2 | `96e192e35c4f`  |
| 2575   | Layout 2 | `96e192e35c4f`  |
| 2567   | Layout 2 | `96e192e35c4f`  |
| 2560   | Layout 2 | `96e192e35c4f`  |
| 2553   | Layout 2 | `96e192e35c4f`  |
| 2545   | Layout 2 | `96e192e35c4f`  |
| 2538   | Layout 2 | `96e192e35c4f`  |
| 2529   | Layout 2 | `96e192e35c4f`  |
| 2519   | Layout 2 | `96e192e35c4f`  |
| 2513   | Layout 2 | `96e192e35c4f`  |
| 2510   | Layout 2 | `96e192e35c4f`  |
| 2507   | Layout 2 | `96e192e35c4f`  |
| 2503   | Layout 2 | `96e192e35c4f`  |
| 2498   | Layout 2 | `96e192e35c4f`  |
| 2492   | Layout 2 | `96e192e35c4f`  |
| 2487   | Layout 2 | `96e192e35c4f`  |
| 2480   | Layout 2 | `96e192e35c4f`  |
| 2474   | Layout 2 | `96e192e35c4f`  |
| 2468   | Layout 2 | `96e192e35c4f`  |
| 2460   | Layout 2 | `96e192e35c4f`  |
| 2453   | Layout 2 | `96e192e35c4f`  |
| 2444   | Layout 2 | `96e192e35c4f`  |
| 2438   | Layout 2 | `96e192e35c4f`  |
| 2434   | Layout 2 | `96e192e35c4f`  |
| 2429   | Layout 2 | `96e192e35c4f`  |
| 2421   | Layout 2 | `96e192e35c4f`  |
| 2414   | Layout 2 | `96e192e35c4f`  |
| 2407   | Layout 2 | `96e192e35c4f`  |
| 2401   | Layout 2 | `96e192e35c4f`  |
| 2397   | Layout 2 | `96e192e35c4f`  |
| 2393   | Layout 2 | `96e192e35c4f`  |
| 2384   | Layout 2 | `96e192e35c4f`  |
| 2378   | Layout 2 | `96e192e35c4f`  |
| 2372   | Layout 2 | `96e192e35c4f`  |
| 2358   | Layout 2 | `96e192e35c4f`  |
| 2352   | Layout 2 | `96e192e35c4f`  |
| 2347   | Layout 2 | `96e192e35c4f`  |
| 2343   | Layout 2 | `96e192e35c4f`  |
| 2335   | Layout 2 | `96e192e35c4f`  |
| 2327   | Layout 2 | `96e192e35c4f`  |
| 2324   | Layout 2 | `96e192e35c4f`  |
| 2319   | Layout 2 | `96e192e35c4f`  |
| 2313   | Layout 2 | `96e192e35c4f`  |
| 2308   | Layout 2 | `96e192e35c4f`  |
| 2302   | Layout 2 | `96e192e35c4f`  |
| 2295   | Layout 2 | `96e192e35c4f`  |
| 2290   | Layout 2 | `96e192e35c4f`  |
| 2284   | Layout 2 | `96e192e35c4f`  |
| 2276   | Layout 2 | `96e192e35c4f`  |
| 2269   | Layout 2 | `96e192e35c4f`  |
| 2259   | Layout 2 | `96e192e35c4f`  |
| 2250   | Layout 2 | `96e192e35c4f`  |
| 2243   | Layout 2 | `96e192e35c4f`  |
| 2235   | Layout 2 | `96e192e35c4f`  |
| 2229   | Layout 2 | `96e192e35c4f`  |
| 2224   | Layout 2 | `96e192e35c4f`  |
| 2218   | Layout 2 | `96e192e35c4f`  |
| 2215   | Layout 2 | `96e192e35c4f`  |
| 2207   | Layout 2 | `96e192e35c4f`  |
| 2203   | Layout 2 | `96e192e35c4f`  |
| 2196   | Layout 2 | `96e192e35c4f`  |
| 2192   | Layout 2 | `96e192e35c4f`  |
| 2189   | Layout 2 | `96e192e35c4f`  |
| 2183   | Layout 2 | `96e192e35c4f`  |
| 2179   | Layout 2 | `96e192e35c4f`  |
| 2171   | Layout 2 | `96e192e35c4f`  |
| 2163   | Layout 2 | `96e192e35c4f`  |
| 2156   | Layout 2 | `96e192e35c4f`  |
| 2151   | Layout 2 | `96e192e35c4f`  |
| 2147   | Layout 2 | `96e192e35c4f`  |
| 2142   | Layout 2 | `96e192e35c4f`  |
| 2138   | Layout 2 | `96e192e35c4f`  |
| 2134   | Layout 2 | `96e192e35c4f`  |
| 2130   | Layout 2 | `96e192e35c4f`  |
| 2122   | Layout 2 | `96e192e35c4f`  |
| 2107   | Layout 2 | `96e192e35c4f`  |
| 2098   | Layout 2 | `96e192e35c4f`  |
| 2089   | Layout 2 | `96e192e35c4f`  |
| 2081   | Layout 2 | `96e192e35c4f`  |
| 2073   | Layout 2 | `96e192e35c4f`  |
| 2067   | Layout 2 | `96e192e35c4f`  |
| 2063   | Layout 2 | `96e192e35c4f`  |
| 2059   | Layout 2 | `96e192e35c4f`  |
| 2052   | Layout 2 | `96e192e35c4f`  |
| 2044   | Layout 2 | `96e192e35c4f`  |
| 2039   | Layout 2 | `96e192e35c4f`  |
| 2032   | Layout 2 | `96e192e35c4f`  |
| 2025   | Layout 2 | `96e192e35c4f`  |
| 2011   | Layout 2 | `96e192e35c4f`  |
| 2005   | Layout 2 | `96e192e35c4f`  |
| 2000   | Layout 2 | `96e192e35c4f`  |
| 1996   | Layout 2 | `96e192e35c4f`  |
| 1991   | Layout 2 | `96e192e35c4f`  |
| 1985   | Layout 2 | `96e192e35c4f`  |
| 1980   | Layout 2 | `96e192e35c4f`  |
| 1969   | Layout 2 | `96e192e35c4f`  |
| 1964   | Layout 2 | `96e192e35c4f`  |
| 1958   | Layout 2 | `96e192e35c4f`  |
| 1950   | Layout 2 | `96e192e35c4f`  |
| 1945   | Layout 2 | `96e192e35c4f`  |
| 1937   | Layout 2 | `96e192e35c4f`  |
| 1933   | Layout 2 | `96e192e35c4f`  |
| 1927   | Layout 2 | `96e192e35c4f`  |
| 1921   | Layout 2 | `96e192e35c4f`  |
| 1914   | Layout 2 | `96e192e35c4f`  |
| 1908   | Layout 2 | `96e192e35c4f`  |
| 1897   | Layout 2 | `96e192e35c4f`  |
| 1892   | Layout 2 | `96e192e35c4f`  |
| 1886   | Layout 2 | `96e192e35c4f`  |
| 1881   | Layout 2 | `96e192e35c4f`  |
| 1871   | Layout 2 | `96e192e35c4f`  |
| 1866   | Layout 2 | `96e192e35c4f`  |
| 1862   | Layout 2 | `96e192e35c4f`  |
| 1854   | Layout 2 | `96e192e35c4f`  |
| 1846   | Layout 2 | `96e192e35c4f`  |
| 1838   | Layout 2 | `96e192e35c4f`  |
| 1832   | Layout 2 | `96e192e35c4f`  |
| 1826   | Layout 2 | `96e192e35c4f`  |
| 1822   | Layout 2 | `96e192e35c4f`  |
| 1818   | Layout 2 | `96e192e35c4f`  |
| 1804   | Layout 2 | `96e192e35c4f`  |
| 1794   | Layout 2 | `96e192e35c4f`  |
| 1790   | Layout 2 | `96e192e35c4f`  |
| 1784   | Layout 2 | `96e192e35c4f`  |
| 1774   | Layout 2 | `96e192e35c4f`  |
| 1771   | Layout 2 | `96e192e35c4f`  |
| 1762   | Layout 2 | `96e192e35c4f`  |
| 1759   | Layout 1 | `96e192e35c4f`  |
| 1754   | Layout 1 | `96e192e35c4f`  |
| 1749   | Layout 1 | `96e192e35c4f`  |
| 1743   | Layout 1 | `96e192e35c4f`  |
| 1737   | No file  | `96e192e35c4f`  |
| 1731   | No file  | `96e192e35c4f`  |
| 1725   | No file  | `96e192e35c4f`  |
| 1717   | No file  | `96e192e35c4f`  |
| 1710   | No file  | `96e192e35c4f`  |
| 1704   | No file  | `96e192e35c4f`  |
| 1698   | No file  | `96e192e35c4f`  |
| 1690   | No file  | `96e192e35c4f`  |
| 1685   | No file  | `96e192e35c4f`  |
| 1680   | No file  | `96e192e35c4f`  |
| 1674   | No file  | `96e192e35c4f`  |
| 1668   | No file  | `96e192e35c4f`  |
| 1659   | No file  | `96e192e35c4f`  |
| 1649   | No file  | `96e192e35c4f`  |
| 1642   | No file  | `96e192e35c4f`  |
| 1636   | No file  | `96e192e35c4f`  |
| 1628   | No file  | `96e192e35c4f`  |
| 1622   | No file  | `96e192e35c4f`  |
| 1614   | No file  | `96e192e35c4f`  |
| 1608   | No file  | `96e192e35c4f`  |
| 1602   | No file  | `96e192e35c4f`  |
| 1598   | No file  | `96e192e35c4f`  |
| 1594   | No file  | `96e192e35c4f`  |
| 1590   | No file  | `96e192e35c4f`  |
| 1587   | No file  | `96e192e35c4f`  |
| 1584   | No file  | `96e192e35c4f`  |
| 1579   | No file  | `96e192e35c4f`  |
| 1572   | No file  | `96e192e35c4f`  |
| 1565   | No file  | `96e192e35c4f`  |
| 1559   | No file  | `96e192e35c4f`  |
| 1554   | No file  | `96e192e35c4f`  |
| 1547   | No file  | `96e192e35c4f`  |
| 1537   | No file  | `96e192e35c4f`  |
| 1529   | No file  | `96e192e35c4f`  |
| 1524   | No file  | `96e192e35c4f`  |
| 1519   | No file  | `96e192e35c4f`  |
| 1509   | No file  | `96e192e35c4f`  |
| 1506   | No file  | `96e192e35c4f`  |
| 1504   | No file  | `96e192e35c4f`  |
| 1500   | No file  | `96e192e35c4f`  |
| 1493   | No file  | `96e192e35c4f`  |
| 1489   | No file  | `96e192e35c4f`  |
| 1485   | No file  | `96e192e35c4f`  |
| 1481   | No file  | `96e192e35c4f`  |
| 1474   | No file  | `96e192e35c4f`  |
| 1466   | No file  | `96e192e35c4f`  |
| 1462   | No file  | `96e192e35c4f`  |
| 1459   | No file  | `96e192e35c4f`  |
| 1453   | No file  | `96e192e35c4f`  |
| 1450   | No file  | `96e192e35c4f`  |
| 1445   | No file  | `96e192e35c4f`  |
| 1439   | No file  | `96e192e35c4f`  |
| 1433   | No file  | `96e192e35c4f`  |
| 1430   | No file  | `96e192e35c4f`  |
| 1426   | No file  | `96e192e35c4f`  |
| 1421   | No file  | `96e192e35c4f`  |
| 1417   | No file  | `96e192e35c4f`  |
| 1416   | No file  | `96e192e35c4f`  |
| 1409   | No file  | `96e192e35c4f`  |
| 1405   | No file  | `96e192e35c4f`  |
| 1401   | No file  | `96e192e35c4f`  |
| 1396   | No file  | `96e192e35c4f`  |
| 1391   | No file  | `96e192e35c4f`  |
| 1390   | No file  | `96e192e35c4f`  |
| 1386   | No file  | `96e192e35c4f`  |
| 1381   | No file  | `96e192e35c4f`  |
| 1379   | No file  | `96e192e35c4f`  |
| 1372   | No file  | `96e192e35c4f`  |
| 1366   | No file  | `96e192e35c4f`  |
| 1364   | No file  | `96e192e35c4f`  |
| 1363   | No file  | `96e192e35c4f`  |
| 1360   | No file  | `96e192e35c4f`  |
| 1358   | No file  | `96e192e35c4f`  |
| 1355   | No file  | `96e192e35c4f`  |
| 1351   | No file  | `96e192e35c4f`  |
| 1348   | No file  | `96e192e35c4f`  |
| 1346   | No file  | `96e192e35c4f`  |
| 1341   | No file  | `96e192e35c4f`  |
| 1340   | No file  | `96e192e35c4f`  |
| 1338   | No file  | `96e192e35c4f`  |
| 1335   | No file  | `96e192e35c4f`  |
| 1333   | No file  | `96e192e35c4f`  |
| 1329   | No file  | `96e192e35c4f`  |
| 1327   | No file  | `96e192e35c4f`  |
| 1324   | No file  | `96e192e35c4f`  |
| 1321   | No file  | `96e192e35c4f`  |
| 1319   | No file  | `96e192e35c4f`  |
| 1318   | No file  | `96e192e35c4f`  |
| 1316   | No file  | `96e192e35c4f`  |
| 1313   | No file  | `96e192e35c4f`  |
| 1311   | No file  | `96e192e35c4f`  |
| 1309   | No file  | `96e192e35c4f`  |
| 1304   | No file  | `96e192e35c4f`  |
| 1292   | No file  | `96e192e35c4f`  |
| 1286   | No file  | `96e192e35c4f`  |
| 1280   | No file  | `96e192e35c4f`  |
| 1276   | No file  | `96e192e35c4f`  |
| 1267   | No file  | `96e192e35c4f`  |
| 1261   | No file  | `96e192e35c4f`  |
| 1256   | No file  | `96e192e35c4f`  |
| 1250   | No file  | `96e192e35c4f`  |
| 1246   | No file  | `96e192e35c4f`  |
| 1239   | No file  | `96e192e35c4f`  |
| 1230   | No file  | `96e192e35c4f`  |
| 1226   | No file  | `96e192e35c4f`  |
| 1220   | No file  | `96e192e35c4f`  |
| 1217   | No file  | `96e192e35c4f`  |
| 1211   | No file  | `96e192e35c4f`  |
| 1210   | No file  | `96e192e35c4f`  |
| 1208   | No file  | `96e192e35c4f`  |
| 1203   | No file  | `96e192e35c4f`  |
| 1197   | No file  | `96e192e35c4f`  |
| 1194   | No file  | `96e192e35c4f`  |
| 1192   | No file  | `96e192e35c4f`  |
| 1187   | No file  | `96e192e35c4f`  |
| 1183   | No file  | `96e192e35c4f`  |
| 1177   | No file  | `96e192e35c4f`  |
| 1173   | No file  | `96e192e35c4f`  |
| 1167   | No file  | `96e192e35c4f`  |
| 1164   | No file  | `96e192e35c4f`  |
| 1156   | No file  | `96e192e35c4f`  |
| 1149   | No file  | `96e192e35c4f`  |
| 1144   | No file  | `96e192e35c4f`  |
| 1137   | No file  | `96e192e35c4f`  |
| 1132   | No file  | `96e192e35c4f`  |
| 1127   | No file  | `96e192e35c4f`  |
| 1122   | No file  | `96e192e35c4f`  |
| 1118   | No file  | `96e192e35c4f`  |
| 1114   | No file  | `96e192e35c4f`  |
| 1109   | No file  | `96e192e35c4f`  |
| 1102   | No file  | `96e192e35c4f`  |
| 1096   | No file  | `96e192e35c4f`  |
| 1088   | No file  | `96e192e35c4f`  |
| 1081   | No file  | `96e192e35c4f`  |
| 1076   | No file  | `96e192e35c4f`  |
| 1069   | No file  | `96e192e35c4f`  |
| 1064   | No file  | `96e192e35c4f`  |
| 1058   | No file  | `96e192e35c4f`  |
| 1051   | No file  | `96e192e35c4f`  |
| 1044   | No file  | `96e192e35c4f`  |
| 1036   | No file  | `96e192e35c4f`  |
| 1026   | No file  | `96e192e35c4f`  |
| 1016   | No file  | `96e192e35c4f`  |
| 1009   | No file  | `96e192e35c4f`  |
| 1005   | No file  | `96e192e35c4f`  |
| 1000   | No file  | `96e192e35c4f`  |
| 998    | No file  | `96e192e35c4f`  |
| 990    | No file  | `96e192e35c4f`  |
| 979    | No file  | `96e192e35c4f`  |
| 972    | No file  | `96e192e35c4f`  |
| 963    | No file  | `96e192e35c4f`  |
| 955    | No file  | `96e192e35c4f`  |
| 946    | No file  | `96e192e35c4f`  |
| 938    | No file  | `96e192e35c4f`  |
| 927    | No file  | `96e192e35c4f`  |
| 911    | No file  | `96e192e35c4f`  |
| 904    | No file  | `96e192e35c4f`  |
| 899    | No file  | `96e192e35c4f`  |
| 894    | No file  | `96e192e35c4f`  |
| 885    | No file  | `96e192e35c4f`  |
| 879    | No file  | `96e192e35c4f`  |
| 872    | No file  | `96e192e35c4f`  |
| 864    | No file  | `96e192e35c4f`  |
| 855    | No file  | `96e192e35c4f`  |
| 853    | No file  | `96e192e35c4f`  |
| 845    | No file  | `96e192e35c4f`  |
| 837    | No file  | `96e192e35c4f`  |
| 829    | No file  | `96e192e35c4f`  |
| 822    | No file  | `96e192e35c4f`  |
| 814    | No file  | `96e192e35c4f`  |
| 805    | No file  | `96e192e35c4f`  |
| 794    | No file  | `96e192e35c4f`  |
| 787    | No file  | `96e192e35c4f`  |
| 780    | No file  | `96e192e35c4f`  |
| 771    | No file  | `96e192e35c4f`  |
| 760    | No file  | `96e192e35c4f`  |
| 748    | No file  | `96e192e35c4f`  |
| 741    | No file  | `96e192e35c4f`  |
| 736    | No file  | `96e192e35c4f`  |
| 731    | No file  | `96e192e35c4f`  |
| 723    | No file  | `96e192e35c4f`  |
| 711    | No file  | `96e192e35c4f`  |
| 707    | No file  | `96e192e35c4f`  |
| 697    | No file  | `96e192e35c4f`  |
| 689    | No file  | `96e192e35c4f`  |
| 683    | No file  | `96e192e35c4f`  |
| 678    | No file  | `96e192e35c4f`  |
| 670    | No file  | `96e192e35c4f`  |
| 661    | No file  | `96e192e35c4f`  |
| 656    | No file  | `96e192e35c4f`  |
| 652    | No file  | `96e192e35c4f`  |
| 643    | No file  | `96e192e35c4f`  |
| 637    | No file  | `96e192e35c4f`  |
| 630    | No file  | `96e192e35c4f`  |
| 627    | No file  | `96e192e35c4f`  |
| 621    | No file  | `96e192e35c4f`  |
| 617    | No file  | `96e192e35c4f`  |
| 615    | No file  | `96e192e35c4f`  |
| 606    | No file  | `96e192e35c4f`  |
| 599    | No file  | `96e192e35c4f`  |
| 592    | No file  | `96e192e35c4f`  |
| 586    | No file  | `96e192e35c4f`  |
| 577    | No file  | `96e192e35c4f`  |
| 569    | No file  | `96e192e35c4f`  |
| 561    | No file  | `96e192e35c4f`  |
| 554    | No file  | `96e192e35c4f`  |
| 542    | No file  | `96e192e35c4f`  |
| 532    | No file  | `96e192e35c4f`  |
| 531    | No file  | `96e192e35c4f`  |
| 526    | No file  | `96e192e35c4f`  |
| 521    | No file  | `96e192e35c4f`  |
| 517    | No file  | `96e192e35c4f`  |
| 510    | No file  | `96e192e35c4f`  |
| 508    | No file  | `96e192e35c4f`  |
| 504    | No file  | `96e192e35c4f`  |
| 497    | No file  | `96e192e35c4f`  |
| 491    | No file  | `96e192e35c4f`  |
| 485    | No file  | `96e192e35c4f`  |
| 478    | No file  | `96e192e35c4f`  |
| 472    | No file  | `96e192e35c4f`  |
| 466    | No file  | `96e192e35c4f`  |
| 457    | No file  | `96e192e35c4f`  |
| 452    | No file  | `96e192e35c4f`  |
| 449    | No file  | `96e192e35c4f`  |
| 435    | No file  | `96e192e35c4f`  |

<!-- versions:end -->

## Companion Files

| File                  | Required | Role                                          |
| --------------------- | -------- | --------------------------------------------- |
| `languagedata_en.loc` | Optional | Item names (LOC type 0) and character names (LOC type 6) |

All multi-byte values are little-endian.

## Layout 4

Client 3561 widened `character_key`, a character key, to a u32.

### File Layout

| Offset              | Type           | Field        | Notes                                         |
| ------------------- | -------------- | ------------ | --------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                  |
| `+0x04`             | u32            | row_count    | Number of rows                                |
| `+0x08`             | Row[row_count] | rows         | See Row                                       |
| `rows+0x00`         | String Table   | string_table | See String Table                              |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends |
| `string_table+0x04` | u32            | zero         | Always `0`                                    |

### Row (36 bytes)

| Offset  | Type | Field         | Notes                                                                    |
| ------- | ---- | ------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32  | summon_key    | Row key, `summon_level << 24 \| item_key`                                 |
| `+0x04` | u32  | item_key      | The summon scroll, an `itemenchant.dbss` item ID                         |
| `+0x08` | u32  | summon_level  | `1` to `5`                                                               |
| `+0x0C` | f32  | added_dd      | AP added to the summoned monster                                         |
| `+0x10` | f32  | added_pv      | Damage reduction added                                                   |
| `+0x14` | f32  | added_dv      | Evasion added; equal to `added_pv` on every row of client 3482           |
| `+0x18` | f32  | added_hit     | Accuracy added                                                           |
| `+0x1C` | f32  | added_hp      | HP added                                                                 |
| `+0x20` | u32  | character_key | The summoned monster, a `characterstatic.dbss` key (LOC type 6 name)     |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                                          |
| ------- | ------------------ | ------------ | ---------------------------------------------- |
| `+0x00` | u32                | string_count | Number of strings; `0` on every client checked |
| `+0x04` | pstr[string_count] | strings      | No field reads a string                        |

## Layout 3

`character_key` is a u16.

### Row (34 bytes)

| Offset  | Type | Field         | Notes                                                                    |
| ------- | ---- | ------------- | ------------------------------------------------------------------------ |
| `+0x00` | u32  | summon_key | |
| `+0x04` | u32  | item_key | |
| `+0x08` | u32  | summon_level | |
| `+0x0C` | f32  | added_dd | |
| `+0x10` | f32  | added_pv | |
| `+0x14` | f32  | added_dv | |
| `+0x18` | f32  | added_hit | |
| `+0x1C` | f32  | added_hp | |
| `+0x20` | u16  | character_key | |

## Layout 2

### Row (38 bytes)

| Offset  | Type | Field                  | Notes                                                       |
| ------- | ---- | ---------------------- | ----------------------------------------------------------- |
| `+0x00` | u32  | summon_key             | Row key, `summon_level << 24 \| item_key`                    |
| `+0x04` | u32  | item_key               | The summon scroll                                           |
| `+0x08` | u32  | summon_level           | `1` to `5`                                                  |
| `+0x0C` | f32  | added_dd               | AP added                                                    |
| `+0x10` | f32  | added_pv               | Damage reduction added                                      |
| `+0x14` | f32  | added_dv               | Evasion added; `0` on every row of client 1784              |
| `+0x18` | f32  | added_hit              | Accuracy added                                              |
| `+0x1C` | f32  | added_hp               | HP added                                                    |
| `+0x20` | f32  | unknown_after_added_hp | `0` on every row of client 1784; Layout 3 drops it          |
| `+0x24` | u16  | character_key          | The summoned monster                                        |

## Layout 1

### File Layout

| Offset              | Type           | Field        | Notes                                                 |
| ------------------- | -------------- | ------------ | ----------------------------------------------------- |
| `+0x00`             | char[4]        | magic        | ASCII `PABR`                                          |
| `+0x04`             | u32            | unknown_04   | `5` on client 1749, equal to `row_count`              |
| `+0x08`             | u32            | row_count    | Number of rows                                        |
| `+0x0C`             | Row[row_count] | rows         | See Row                                               |
| `rows+0x00`         | String Table   | string_table | See String Table                                      |
| `string_table+0x00` | u32            | table_start  | Offset of the string table, where `rows` ends         |
| `string_table+0x04` | u32            | zero         | Always `0`                                            |

## Field Names

The names are the `BatchSummonMonsterStaticStatus` members that the decompiled
version 1784 server code names in its load checks (`_addedDD`, `_addedPV`,
`_addedDV`, `_addedHit`, `_addedHp`, `_itemKey`, `_characterKey`,
`_summonLevel`). The `BatchSpawnMonsterByItem` sheet of the version 1784 server
datasheets matches the client 1784 file by value on 6 of 6 rows: `TargetItemkey`
is `item_key`, `SummonLevel` is `summon_level`, `AddedDD`, `AddedPV`, `AddedHit`
and `AddedHP` are the fields of the same names, and `MonsterKey` is
`character_key`. The live file of client 3482 holds the same values for those 6
keys.

`AddedDV` and `AddedCri` are `0` on every sheet row, so the values do not
place them. `added_dv` is the f32 after `added_pv` by the member order of
the load checks (`_addedPV`, then `_addedDV`, then `_addedHit`), and
client 3482 sets it to the `added_pv` value. The f32 that Layout 2 holds
after `added_hp` is the one column left, `AddedCri`, but no client data
confirms it, so it stays `unknown_after_added_hp`. The sheet's
`MaxCount`, `DropGroupKey` and `GroupDrop0` to `GroupDrop4` columns are
not in the client file.

## Notes

- Layout 1 (client 1749, the first client with the file) stores a u32
  before `row_count` that equals it: 5 rows, levels 1 to 5 of `41583`.
- `summon_key` packs the level into the top byte of the item key, as
  [`elementalmonsterreward.bss`](elementalmonsterreward_bss.md) packs an
  enchant level: `0x0100A26F` is level 1 of item `41583`.
- The rows of one scroll can name different monsters per level: levels 1
  to 3 of `41583` summon Ancient Relic Crystal `22649`, levels 4 and 5 the
  Ancient Relic Crystal `22600`.
- The handler for the PABR option tables (`_bss/pabr_values/`) previews
  this file with the layouts in `_bss/pabr_values/world_tables.py`. It
  reads every layout, trying first the one whose Versions range holds the
  client.

## Open Questions

### The Dropped Field of Layout 2

Layout 2 holds an f32 after `added_hp` that is `0` on every row of client
1784; it would be the sheet's `AddedCri` column, the one sheet stat with no
load check in the decompiled version 1784 server code. Layout 3 no longer has
it.
