# `itemenchantbackendtest.dbss` Format

## Purpose

The front part of every [`itemenchant.dbss`](itemenchant_dbss.md) block:
for each (item, enchant level) the block from its packed key to
`life_restrict_type`, `0x2A` bytes into the Message Tail. Everything after
that, from Message Tail `+0x2B` to the crystal group at the block end, is in
[`itemenchantbackend.dbss`](itemenchantbackend_dbss.md). On client 3483
each of the 169,345 `itemenchant.dbss` blocks is, byte for byte, the block
of this file followed by the `itemenchantbackend.dbss` block of the same
key, and the file sizes add up: 76,122,866 + 126,919,140 bytes is the
203,042,002 of `itemenchant.dbss` plus one 4-byte count.

Unlike its two siblings, this file has no offset index: the blocks follow
each other in the order of `itemenchantoffset.dbss`, and a reader finds the
end of a block by walking its lists and strings.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                          | Bytes      | Records                                                                                                                     | Row bytes |
| ------ | -------------- | ----------------------------- | ---------- | --------------------------------------------------------------------------------------------------------------------------- | --------- |
| 3      | 3561 and later | `itemenchantbackendtest.dbss` | 77,611,550 | 278,635 Class Entry, 171,429 Class Skill Block, 171,429 Icon Tail, 171,429 Message Tail, 171,429 Block, 2,944 Servant Entry | 5         |
| 2      | 3435 to 3537   | `itemenchantbackendtest.dbss` | 76,462,777 | 277,513 Class Entry, 170,053 Class Skill Block, 170,053 Icon Tail, 170,053 Message Tail, 170,053 Block, 2,852 Servant Entry | 5         |
| 1      | 3426           | `itemenchantbackendtest.dbss` | 76,474,847 | 293,909 Class Entry, 169,255 Class Skill Block, 169,255 Icon Tail, 169,255 Message Tail, 169,255 Block, 2,852 Servant Entry | 5         |

| Layout | File                          | Known                | Unknown              |
| ------ | ----------------------------- | -------------------- | -------------------- |
| 3      | `itemenchantbackendtest.dbss` | 62,557,312 B (80.6%) | 15,054,238 B (19.4%) |
| 2      | `itemenchantbackendtest.dbss` | 61,530,343 B (80.5%) | 14,932,434 B (19.5%) |
| 1      | `itemenchantbackendtest.dbss` | 61,103,364 B (79.9%) | 15,371,483 B (20.1%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 3             | `1b61a00ffcb6`  |
| 3537   | Layout 2             | `1b61a00ffcb6`  |
| 3483   | Layout 2             | `1b61a00ffcb6`  |
| 3482   | Layout 2             | `1b61a00ffcb6`  |
| 3474   | Layout 2             | `1b61a00ffcb6`  |
| 3473   | Layout 2             | `1b61a00ffcb6`  |
| 3464   | Layout 2             | `1b61a00ffcb6`  |
| 3458   | Layout 2             | `1b61a00ffcb6`  |
| 3454   | Layout 2             | `1b61a00ffcb6`  |
| 3444   | Layout 2             | `1b61a00ffcb6`  |
| 3435   | Layout 2             | `1b61a00ffcb6`  |
| 3426   | Layout 1             | `1b61a00ffcb6`  |
| 3418   | No documented layout | `1b61a00ffcb6`  |
| 3412   | No documented layout | `1b61a00ffcb6`  |
| 3402   | No documented layout | `1b61a00ffcb6`  |
| 3396   | No documented layout | `1b61a00ffcb6`  |
| 3387   | No documented layout | `1b61a00ffcb6`  |
| 3381   | No documented layout | `1b61a00ffcb6`  |
| 3373   | No documented layout | `1b61a00ffcb6`  |
| 3364   | No documented layout | `1b61a00ffcb6`  |
| 3356   | No documented layout | `1b61a00ffcb6`  |
| 3349   | No documented layout | `1b61a00ffcb6`  |
| 3342   | No documented layout | `1b61a00ffcb6`  |
| 3335   | No documented layout | `1b61a00ffcb6`  |
| 3326   | No documented layout | `1b61a00ffcb6`  |
| 3321   | No documented layout | `1b61a00ffcb6`  |
| 3314   | No documented layout | `1b61a00ffcb6`  |
| 3303   | No documented layout | `1b61a00ffcb6`  |
| 3302   | No documented layout | `1b61a00ffcb6`  |
| 3293   | No documented layout | `1b61a00ffcb6`  |
| 3283   | No documented layout | `1b61a00ffcb6`  |
| 3275   | No documented layout | `1b61a00ffcb6`  |
| 3267   | No documented layout | `1b61a00ffcb6`  |
| 3258   | No documented layout | `1b61a00ffcb6`  |
| 3251   | No documented layout | `1b61a00ffcb6`  |
| 3242   | No documented layout | `1b61a00ffcb6`  |
| 3235   | No documented layout | `1b61a00ffcb6`  |
| 3229   | No documented layout | `1b61a00ffcb6`  |
| 3212   | No documented layout | `1b61a00ffcb6`  |
| 3203   | No documented layout | `1b61a00ffcb6`  |
| 3193   | No documented layout | `1b61a00ffcb6`  |
| 3186   | No documented layout | `1b61a00ffcb6`  |
| 3177   | No documented layout | `1b61a00ffcb6`  |
| 3169   | No documented layout | `1b61a00ffcb6`  |
| 3158   | No documented layout | `1b61a00ffcb6`  |
| 3151   | No documented layout | `1b61a00ffcb6`  |
| 3144   | No documented layout | `1b61a00ffcb6`  |
| 3133   | No documented layout | `1b61a00ffcb6`  |
| 3125   | No documented layout | `1b61a00ffcb6`  |
| 3118   | No documented layout | `1b61a00ffcb6`  |
| 3111   | No documented layout | `1b61a00ffcb6`  |
| 3103   | No documented layout | `1b61a00ffcb6`  |
| 3095   | No documented layout | `1b61a00ffcb6`  |
| 3086   | No documented layout | `1b61a00ffcb6`  |
| 3072   | No documented layout | `1b61a00ffcb6`  |
| 3062   | No documented layout | `1b61a00ffcb6`  |
| 3052   | No documented layout | `1b61a00ffcb6`  |
| 3045   | No documented layout | `1b61a00ffcb6`  |
| 3037   | No documented layout | `1b61a00ffcb6`  |
| 3030   | No documented layout | `1b61a00ffcb6`  |
| 3021   | No documented layout | `1b61a00ffcb6`  |
| 3012   | No documented layout | `1b61a00ffcb6`  |
| 3002   | No documented layout | `1b61a00ffcb6`  |
| 2995   | No documented layout | `1b61a00ffcb6`  |
| 2987   | No documented layout | `1b61a00ffcb6`  |
| 2978   | No documented layout | `1b61a00ffcb6`  |
| 2970   | No documented layout | `1b61a00ffcb6`  |
| 2959   | No documented layout | `1b61a00ffcb6`  |
| 2951   | No documented layout | `1b61a00ffcb6`  |
| 2942   | No documented layout | `1b61a00ffcb6`  |
| 2935   | No documented layout | `1b61a00ffcb6`  |
| 2932   | No documented layout | `1b61a00ffcb6`  |
| 2923   | No documented layout | `1b61a00ffcb6`  |
| 2919   | No documented layout | `1b61a00ffcb6`  |
| 2907   | No documented layout | `1b61a00ffcb6`  |
| 2900   | No documented layout | `1b61a00ffcb6`  |
| 2891   | No documented layout | `1b61a00ffcb6`  |
| 2882   | No documented layout | `1b61a00ffcb6`  |
| 2872   | No documented layout | `1b61a00ffcb6`  |
| 2863   | No documented layout | `1b61a00ffcb6`  |
| 2855   | No documented layout | `1b61a00ffcb6`  |
| 2849   | No documented layout | `1b61a00ffcb6`  |
| 2844   | No documented layout | `1b61a00ffcb6`  |
| 2834   | No documented layout | `1b61a00ffcb6`  |
| 2825   | No documented layout | `1b61a00ffcb6`  |
| 2819   | No documented layout | `1b61a00ffcb6`  |
| 2811   | No documented layout | `1b61a00ffcb6`  |
| 2803   | No documented layout | `1b61a00ffcb6`  |
| 2794   | No documented layout | `1b61a00ffcb6`  |
| 2783   | No documented layout | `1b61a00ffcb6`  |
| 2774   | No documented layout | `1b61a00ffcb6`  |
| 2765   | No documented layout | `1b61a00ffcb6`  |
| 2756   | No documented layout | `1b61a00ffcb6`  |
| 2750   | No documented layout | `1b61a00ffcb6`  |
| 2743   | No documented layout | `1b61a00ffcb6`  |
| 2736   | No documented layout | `1b61a00ffcb6`  |
| 2726   | No documented layout | `1b61a00ffcb6`  |
| 2717   | No documented layout | `1b61a00ffcb6`  |
| 2709   | No documented layout | `1b61a00ffcb6`  |
| 2703   | No documented layout | `1b61a00ffcb6`  |
| 2695   | No documented layout | `1b61a00ffcb6`  |
| 2684   | No documented layout | `1b61a00ffcb6`  |
| 2672   | No documented layout | `1b61a00ffcb6`  |
| 2665   | No documented layout | `1b61a00ffcb6`  |
| 2657   | No documented layout | `1b61a00ffcb6`  |
| 2649   | No documented layout | `1b61a00ffcb6`  |
| 2644   | No documented layout | `1b61a00ffcb6`  |
| 2637   | No documented layout | `1b61a00ffcb6`  |
| 2629   | No documented layout | `1b61a00ffcb6`  |
| 2619   | No documented layout | `1b61a00ffcb6`  |
| 2612   | No documented layout | `1b61a00ffcb6`  |
| 2606   | No documented layout | `1b61a00ffcb6`  |
| 2602   | No documented layout | `1b61a00ffcb6`  |
| 2601   | No documented layout | `1b61a00ffcb6`  |
| 2592   | No documented layout | `1b61a00ffcb6`  |
| 2583   | No documented layout | `1b61a00ffcb6`  |
| 2575   | No documented layout | `1b61a00ffcb6`  |
| 2567   | No documented layout | `1b61a00ffcb6`  |
| 2560   | No documented layout | `1b61a00ffcb6`  |
| 2553   | No documented layout | `1b61a00ffcb6`  |
| 2545   | No documented layout | `1b61a00ffcb6`  |
| 2538   | No documented layout | `1b61a00ffcb6`  |
| 2529   | No documented layout | `1b61a00ffcb6`  |
| 2519   | No documented layout | `1b61a00ffcb6`  |
| 2513   | No documented layout | `1b61a00ffcb6`  |
| 2510   | No documented layout | `1b61a00ffcb6`  |
| 2507   | No documented layout | `1b61a00ffcb6`  |
| 2503   | No documented layout | `1b61a00ffcb6`  |
| 2498   | No documented layout | `1b61a00ffcb6`  |
| 2492   | No documented layout | `1b61a00ffcb6`  |
| 2487   | No documented layout | `1b61a00ffcb6`  |
| 2480   | No documented layout | `1b61a00ffcb6`  |
| 2474   | No documented layout | `1b61a00ffcb6`  |
| 2468   | No documented layout | `1b61a00ffcb6`  |
| 2460   | No documented layout | `1b61a00ffcb6`  |
| 2453   | No documented layout | `1b61a00ffcb6`  |
| 2444   | No documented layout | `1b61a00ffcb6`  |
| 2438   | No documented layout | `1b61a00ffcb6`  |
| 2434   | No documented layout | `1b61a00ffcb6`  |
| 2429   | No documented layout | `1b61a00ffcb6`  |
| 2421   | No documented layout | `1b61a00ffcb6`  |
| 2414   | No documented layout | `1b61a00ffcb6`  |
| 2407   | No documented layout | `1b61a00ffcb6`  |
| 2401   | No documented layout | `1b61a00ffcb6`  |
| 2397   | No documented layout | `1b61a00ffcb6`  |
| 2393   | No documented layout | `1b61a00ffcb6`  |
| 2384   | No documented layout | `1b61a00ffcb6`  |
| 2378   | No documented layout | `1b61a00ffcb6`  |
| 2372   | No documented layout | `1b61a00ffcb6`  |
| 2358   | No documented layout | `1b61a00ffcb6`  |
| 2352   | No documented layout | `1b61a00ffcb6`  |
| 2347   | No documented layout | `1b61a00ffcb6`  |
| 2343   | No documented layout | `1b61a00ffcb6`  |
| 2335   | No documented layout | `1b61a00ffcb6`  |
| 2327   | No documented layout | `1b61a00ffcb6`  |
| 2324   | No documented layout | `1b61a00ffcb6`  |
| 2319   | No documented layout | `1b61a00ffcb6`  |
| 2313   | No documented layout | `1b61a00ffcb6`  |
| 2308   | No documented layout | `1b61a00ffcb6`  |
| 2302   | No documented layout | `1b61a00ffcb6`  |
| 2295   | No documented layout | `1b61a00ffcb6`  |
| 2290   | No documented layout | `1b61a00ffcb6`  |
| 2284   | No documented layout | `1b61a00ffcb6`  |
| 2276   | No documented layout | `1b61a00ffcb6`  |
| 2269   | No documented layout | `1b61a00ffcb6`  |
| 2259   | No documented layout | `1b61a00ffcb6`  |
| 2250   | No documented layout | `1b61a00ffcb6`  |
| 2243   | No documented layout | `1b61a00ffcb6`  |
| 2235   | No documented layout | `1b61a00ffcb6`  |
| 2229   | No documented layout | `1b61a00ffcb6`  |
| 2224   | No documented layout | `1b61a00ffcb6`  |
| 2218   | No documented layout | `1b61a00ffcb6`  |
| 2215   | No documented layout | `1b61a00ffcb6`  |
| 2207   | No documented layout | `1b61a00ffcb6`  |
| 2203   | No documented layout | `1b61a00ffcb6`  |
| 2196   | No documented layout | `1b61a00ffcb6`  |
| 2192   | No documented layout | `1b61a00ffcb6`  |
| 2189   | No documented layout | `1b61a00ffcb6`  |
| 2183   | No documented layout | `1b61a00ffcb6`  |
| 2179   | No documented layout | `1b61a00ffcb6`  |
| 2171   | No documented layout | `1b61a00ffcb6`  |
| 2163   | No documented layout | `1b61a00ffcb6`  |
| 2156   | No documented layout | `1b61a00ffcb6`  |
| 2151   | No documented layout | `1b61a00ffcb6`  |
| 2147   | No documented layout | `1b61a00ffcb6`  |
| 2142   | No documented layout | `1b61a00ffcb6`  |
| 2138   | No documented layout | `1b61a00ffcb6`  |
| 2134   | No documented layout | `1b61a00ffcb6`  |
| 2130   | No documented layout | `1b61a00ffcb6`  |
| 2122   | No documented layout | `1b61a00ffcb6`  |
| 2107   | No documented layout | `1b61a00ffcb6`  |
| 2098   | No documented layout | `1b61a00ffcb6`  |
| 2089   | No documented layout | `1b61a00ffcb6`  |
| 2081   | No documented layout | `1b61a00ffcb6`  |
| 2073   | No documented layout | `1b61a00ffcb6`  |
| 2067   | No documented layout | `1b61a00ffcb6`  |
| 2063   | No documented layout | `1b61a00ffcb6`  |
| 2059   | No documented layout | `1b61a00ffcb6`  |
| 2052   | No documented layout | `1b61a00ffcb6`  |
| 2044   | No documented layout | `1b61a00ffcb6`  |
| 2039   | No documented layout | `1b61a00ffcb6`  |
| 2032   | No documented layout | `1b61a00ffcb6`  |
| 2025   | No documented layout | `1b61a00ffcb6`  |
| 2011   | No documented layout | `1b61a00ffcb6`  |
| 2005   | No documented layout | `1b61a00ffcb6`  |
| 2000   | No documented layout | `1b61a00ffcb6`  |
| 1996   | No documented layout | `1b61a00ffcb6`  |
| 1991   | No documented layout | `1b61a00ffcb6`  |
| 1985   | No documented layout | `1b61a00ffcb6`  |
| 1980   | No documented layout | `1b61a00ffcb6`  |
| 1969   | No file              | `1b61a00ffcb6`  |
| 1964   | No file              | `1b61a00ffcb6`  |
| 1958   | No file              | `1b61a00ffcb6`  |
| 1950   | No file              | `1b61a00ffcb6`  |
| 1945   | No file              | `1b61a00ffcb6`  |
| 1937   | No file              | `1b61a00ffcb6`  |
| 1933   | No file              | `1b61a00ffcb6`  |
| 1927   | No file              | `1b61a00ffcb6`  |
| 1921   | No file              | `1b61a00ffcb6`  |
| 1914   | No file              | `1b61a00ffcb6`  |
| 1908   | No file              | `1b61a00ffcb6`  |
| 1897   | No file              | `1b61a00ffcb6`  |
| 1892   | No file              | `1b61a00ffcb6`  |
| 1886   | No file              | `1b61a00ffcb6`  |
| 1881   | No file              | `1b61a00ffcb6`  |
| 1871   | No file              | `1b61a00ffcb6`  |
| 1866   | No file              | `1b61a00ffcb6`  |
| 1862   | No file              | `1b61a00ffcb6`  |
| 1854   | No file              | `1b61a00ffcb6`  |
| 1846   | No file              | `1b61a00ffcb6`  |
| 1838   | No file              | `1b61a00ffcb6`  |
| 1832   | No file              | `1b61a00ffcb6`  |
| 1826   | No file              | `1b61a00ffcb6`  |
| 1822   | No file              | `1b61a00ffcb6`  |
| 1818   | No file              | `1b61a00ffcb6`  |
| 1804   | No file              | `1b61a00ffcb6`  |
| 1794   | No file              | `1b61a00ffcb6`  |
| 1790   | No file              | `1b61a00ffcb6`  |
| 1784   | No file              | `1b61a00ffcb6`  |
| 1774   | No file              | `1b61a00ffcb6`  |
| 1771   | No file              | `1b61a00ffcb6`  |
| 1762   | No file              | `1b61a00ffcb6`  |
| 1759   | No file              | `1b61a00ffcb6`  |
| 1754   | No file              | `1b61a00ffcb6`  |
| 1749   | No file              | `1b61a00ffcb6`  |
| 1743   | No file              | `1b61a00ffcb6`  |
| 1737   | No file              | `1b61a00ffcb6`  |
| 1731   | No file              | `1b61a00ffcb6`  |
| 1725   | No file              | `1b61a00ffcb6`  |
| 1717   | No file              | `1b61a00ffcb6`  |
| 1710   | No file              | `1b61a00ffcb6`  |
| 1704   | No file              | `1b61a00ffcb6`  |
| 1698   | No file              | `1b61a00ffcb6`  |
| 1690   | No file              | `1b61a00ffcb6`  |
| 1685   | No file              | `1b61a00ffcb6`  |
| 1680   | No file              | `1b61a00ffcb6`  |
| 1674   | No file              | `1b61a00ffcb6`  |
| 1668   | No file              | `1b61a00ffcb6`  |
| 1659   | No file              | `1b61a00ffcb6`  |
| 1649   | No file              | `1b61a00ffcb6`  |
| 1642   | No file              | `1b61a00ffcb6`  |
| 1636   | No file              | `1b61a00ffcb6`  |
| 1628   | No file              | `1b61a00ffcb6`  |
| 1622   | No file              | `1b61a00ffcb6`  |
| 1614   | No file              | `1b61a00ffcb6`  |
| 1608   | No file              | `1b61a00ffcb6`  |
| 1602   | No file              | `1b61a00ffcb6`  |
| 1598   | No file              | `1b61a00ffcb6`  |
| 1594   | No file              | `1b61a00ffcb6`  |
| 1590   | No file              | `1b61a00ffcb6`  |
| 1587   | No file              | `1b61a00ffcb6`  |
| 1584   | No file              | `1b61a00ffcb6`  |
| 1579   | No file              | `1b61a00ffcb6`  |
| 1572   | No file              | `1b61a00ffcb6`  |
| 1565   | No file              | `1b61a00ffcb6`  |
| 1559   | No file              | `1b61a00ffcb6`  |
| 1554   | No file              | `1b61a00ffcb6`  |
| 1547   | No file              | `1b61a00ffcb6`  |
| 1537   | No file              | `1b61a00ffcb6`  |
| 1529   | No file              | `1b61a00ffcb6`  |
| 1524   | No file              | `1b61a00ffcb6`  |
| 1519   | No file              | `1b61a00ffcb6`  |
| 1509   | No file              | `1b61a00ffcb6`  |
| 1506   | No file              | `1b61a00ffcb6`  |
| 1504   | No file              | `1b61a00ffcb6`  |
| 1500   | No file              | `1b61a00ffcb6`  |
| 1493   | No file              | `1b61a00ffcb6`  |
| 1489   | No file              | `1b61a00ffcb6`  |
| 1485   | No file              | `1b61a00ffcb6`  |
| 1481   | No file              | `1b61a00ffcb6`  |
| 1474   | No file              | `1b61a00ffcb6`  |
| 1466   | No file              | `1b61a00ffcb6`  |
| 1462   | No file              | `1b61a00ffcb6`  |
| 1459   | No file              | `1b61a00ffcb6`  |
| 1453   | No file              | `1b61a00ffcb6`  |
| 1450   | No file              | `1b61a00ffcb6`  |
| 1445   | No file              | `1b61a00ffcb6`  |
| 1439   | No file              | `1b61a00ffcb6`  |
| 1433   | No file              | `1b61a00ffcb6`  |
| 1430   | No file              | `1b61a00ffcb6`  |
| 1426   | No file              | `1b61a00ffcb6`  |
| 1421   | No file              | `1b61a00ffcb6`  |
| 1417   | No file              | `1b61a00ffcb6`  |
| 1416   | No file              | `1b61a00ffcb6`  |
| 1409   | No file              | `1b61a00ffcb6`  |
| 1405   | No file              | `1b61a00ffcb6`  |
| 1401   | No file              | `1b61a00ffcb6`  |
| 1396   | No file              | `1b61a00ffcb6`  |
| 1391   | No file              | `1b61a00ffcb6`  |
| 1390   | No file              | `1b61a00ffcb6`  |
| 1386   | No file              | `1b61a00ffcb6`  |
| 1381   | No file              | `1b61a00ffcb6`  |
| 1379   | No file              | `1b61a00ffcb6`  |
| 1372   | No file              | `1b61a00ffcb6`  |
| 1366   | No file              | `1b61a00ffcb6`  |
| 1364   | No file              | `1b61a00ffcb6`  |
| 1363   | No file              | `1b61a00ffcb6`  |
| 1360   | No file              | `1b61a00ffcb6`  |
| 1358   | No file              | `1b61a00ffcb6`  |
| 1355   | No file              | `1b61a00ffcb6`  |
| 1351   | No file              | `1b61a00ffcb6`  |
| 1348   | No file              | `1b61a00ffcb6`  |
| 1346   | No file              | `1b61a00ffcb6`  |
| 1341   | No file              | `1b61a00ffcb6`  |
| 1340   | No file              | `1b61a00ffcb6`  |
| 1338   | No file              | `1b61a00ffcb6`  |
| 1335   | No file              | `1b61a00ffcb6`  |
| 1333   | No file              | `1b61a00ffcb6`  |
| 1329   | No file              | `1b61a00ffcb6`  |
| 1327   | No file              | `1b61a00ffcb6`  |
| 1324   | No file              | `1b61a00ffcb6`  |
| 1321   | No file              | `1b61a00ffcb6`  |
| 1319   | No file              | `1b61a00ffcb6`  |
| 1318   | No file              | `1b61a00ffcb6`  |
| 1316   | No file              | `1b61a00ffcb6`  |
| 1313   | No file              | `1b61a00ffcb6`  |
| 1311   | No file              | `1b61a00ffcb6`  |
| 1309   | No file              | `1b61a00ffcb6`  |
| 1304   | No file              | `1b61a00ffcb6`  |
| 1292   | No file              | `1b61a00ffcb6`  |
| 1286   | No file              | `1b61a00ffcb6`  |
| 1280   | No file              | `1b61a00ffcb6`  |
| 1276   | No file              | `1b61a00ffcb6`  |
| 1267   | No file              | `1b61a00ffcb6`  |
| 1261   | No file              | `1b61a00ffcb6`  |
| 1256   | No file              | `1b61a00ffcb6`  |
| 1250   | No file              | `1b61a00ffcb6`  |
| 1246   | No file              | `1b61a00ffcb6`  |
| 1239   | No file              | `1b61a00ffcb6`  |
| 1230   | No file              | `1b61a00ffcb6`  |
| 1226   | No file              | `1b61a00ffcb6`  |
| 1220   | No file              | `1b61a00ffcb6`  |
| 1217   | No file              | `1b61a00ffcb6`  |
| 1211   | No file              | `1b61a00ffcb6`  |
| 1210   | No file              | `1b61a00ffcb6`  |
| 1208   | No file              | `1b61a00ffcb6`  |
| 1203   | No file              | `1b61a00ffcb6`  |
| 1197   | No file              | `1b61a00ffcb6`  |
| 1194   | No file              | `1b61a00ffcb6`  |
| 1192   | No file              | `1b61a00ffcb6`  |
| 1187   | No file              | `1b61a00ffcb6`  |
| 1183   | No file              | `1b61a00ffcb6`  |
| 1177   | No file              | `1b61a00ffcb6`  |
| 1173   | No file              | `1b61a00ffcb6`  |
| 1167   | No file              | `1b61a00ffcb6`  |
| 1164   | No file              | `1b61a00ffcb6`  |
| 1156   | No file              | `1b61a00ffcb6`  |
| 1149   | No file              | `1b61a00ffcb6`  |
| 1144   | No file              | `1b61a00ffcb6`  |
| 1137   | No file              | `1b61a00ffcb6`  |
| 1132   | No file              | `1b61a00ffcb6`  |
| 1127   | No file              | `1b61a00ffcb6`  |
| 1122   | No file              | `1b61a00ffcb6`  |
| 1118   | No file              | `1b61a00ffcb6`  |
| 1114   | No file              | `1b61a00ffcb6`  |
| 1109   | No file              | `1b61a00ffcb6`  |
| 1102   | No file              | `1b61a00ffcb6`  |
| 1096   | No file              | `1b61a00ffcb6`  |
| 1088   | No file              | `1b61a00ffcb6`  |
| 1081   | No file              | `1b61a00ffcb6`  |
| 1076   | No file              | `1b61a00ffcb6`  |
| 1069   | No file              | `1b61a00ffcb6`  |
| 1064   | No file              | `1b61a00ffcb6`  |
| 1058   | No file              | `1b61a00ffcb6`  |
| 1051   | No file              | `1b61a00ffcb6`  |
| 1044   | No file              | `1b61a00ffcb6`  |
| 1036   | No file              | `1b61a00ffcb6`  |
| 1026   | No file              | `1b61a00ffcb6`  |
| 1016   | No file              | `1b61a00ffcb6`  |
| 1009   | No file              | `1b61a00ffcb6`  |
| 1005   | No file              | `1b61a00ffcb6`  |
| 1000   | No file              | `1b61a00ffcb6`  |
| 998    | No file              | `1b61a00ffcb6`  |
| 990    | No file              | `1b61a00ffcb6`  |
| 979    | No file              | `1b61a00ffcb6`  |
| 972    | No file              | `1b61a00ffcb6`  |
| 963    | No file              | `1b61a00ffcb6`  |
| 955    | No file              | `1b61a00ffcb6`  |
| 946    | No file              | `1b61a00ffcb6`  |
| 938    | No file              | `1b61a00ffcb6`  |
| 927    | No file              | `1b61a00ffcb6`  |
| 911    | No file              | `1b61a00ffcb6`  |
| 904    | No file              | `1b61a00ffcb6`  |
| 899    | No file              | `1b61a00ffcb6`  |
| 894    | No file              | `1b61a00ffcb6`  |
| 885    | No file              | `1b61a00ffcb6`  |
| 879    | No file              | `1b61a00ffcb6`  |
| 872    | No file              | `1b61a00ffcb6`  |
| 864    | No file              | `1b61a00ffcb6`  |
| 855    | No file              | `1b61a00ffcb6`  |
| 853    | No file              | `1b61a00ffcb6`  |
| 845    | No file              | `1b61a00ffcb6`  |
| 837    | No file              | `1b61a00ffcb6`  |
| 829    | No file              | `1b61a00ffcb6`  |
| 822    | No file              | `1b61a00ffcb6`  |
| 814    | No file              | `1b61a00ffcb6`  |
| 805    | No file              | `1b61a00ffcb6`  |
| 794    | No file              | `1b61a00ffcb6`  |
| 787    | No file              | `1b61a00ffcb6`  |
| 780    | No file              | `1b61a00ffcb6`  |
| 771    | No file              | `1b61a00ffcb6`  |
| 760    | No file              | `1b61a00ffcb6`  |
| 748    | No file              | `1b61a00ffcb6`  |
| 741    | No file              | `1b61a00ffcb6`  |
| 736    | No file              | `1b61a00ffcb6`  |
| 731    | No file              | `1b61a00ffcb6`  |
| 723    | No file              | `1b61a00ffcb6`  |
| 711    | No file              | `1b61a00ffcb6`  |
| 707    | No file              | `1b61a00ffcb6`  |
| 697    | No file              | `1b61a00ffcb6`  |
| 689    | No file              | `1b61a00ffcb6`  |
| 683    | No file              | `1b61a00ffcb6`  |
| 678    | No file              | `1b61a00ffcb6`  |
| 670    | No file              | `1b61a00ffcb6`  |
| 661    | No file              | `1b61a00ffcb6`  |
| 656    | No file              | `1b61a00ffcb6`  |
| 652    | No file              | `1b61a00ffcb6`  |
| 643    | No file              | `1b61a00ffcb6`  |
| 637    | No file              | `1b61a00ffcb6`  |
| 630    | No file              | `1b61a00ffcb6`  |
| 627    | No file              | `1b61a00ffcb6`  |
| 621    | No file              | `1b61a00ffcb6`  |
| 617    | No file              | `1b61a00ffcb6`  |
| 615    | No file              | `1b61a00ffcb6`  |
| 606    | No file              | `1b61a00ffcb6`  |
| 599    | No file              | `1b61a00ffcb6`  |
| 592    | No file              | `1b61a00ffcb6`  |
| 586    | No file              | `1b61a00ffcb6`  |
| 577    | No file              | `1b61a00ffcb6`  |
| 569    | No file              | `1b61a00ffcb6`  |
| 561    | No file              | `1b61a00ffcb6`  |
| 554    | No file              | `1b61a00ffcb6`  |
| 542    | No file              | `1b61a00ffcb6`  |
| 532    | No file              | `1b61a00ffcb6`  |
| 531    | No file              | `1b61a00ffcb6`  |
| 526    | No file              | `1b61a00ffcb6`  |
| 521    | No file              | `1b61a00ffcb6`  |
| 517    | No file              | `1b61a00ffcb6`  |
| 510    | No file              | `1b61a00ffcb6`  |
| 508    | No file              | `1b61a00ffcb6`  |
| 504    | No file              | `1b61a00ffcb6`  |
| 497    | No file              | `1b61a00ffcb6`  |
| 491    | No file              | `1b61a00ffcb6`  |
| 485    | No file              | `1b61a00ffcb6`  |
| 478    | No file              | `1b61a00ffcb6`  |
| 472    | No file              | `1b61a00ffcb6`  |
| 466    | No file              | `1b61a00ffcb6`  |
| 457    | No file              | `1b61a00ffcb6`  |
| 452    | No file              | `1b61a00ffcb6`  |
| 449    | No file              | `1b61a00ffcb6`  |
| 435    | No file              | `1b61a00ffcb6`  |

<!-- versions:end -->

## Companion Files

The blocks need no companion: the walk gives each block's size. The handler
reads the same optional data as the `itemenchant.dbss` one, minus the
crystal groups, which this file does not store.

| File                  | Required | Role                                                                                 |
| --------------------- | -------- | ------------------------------------------------------------------------------------ |
| `languagedata_en.loc` | Optional | Item name and description for the item ID (`str_type=0`, `str_id4` 0 and 1)         |
| `skill.dbss`          | Optional | The buffs of `skill_key_1` and `skill_key_2`, through the `SKILL_BUFFS` lookup index  |
| `lightstoneset.bss`   | Optional | The Lightstone sets an item counts toward, through the `LIGHTSTONE_SETS` lookup index |

All multi-byte values are little-endian.

## Layout 3

The front of a Layout 58 `itemenchant.dbss` block: `extended_slots` has a byte
more than in Layout 2 and `character_id` is a u32.

### File Layout

| Offset  | Type         | Field  | Notes |
| ------- | ------------ | ------ | ----- |
| `+0x00` | u32          | count  | Block count, the row count of `itemenchantoffset.dbss` |
| `+0x04` | Block[count] | blocks | Contiguous, in the order of `itemenchantoffset.dbss`; the last block ends at the end of the file |

### Block (variable: 296 bytes + lists and strings)

Every field has the offset, type and name it has in the Block of
[`itemenchant.dbss`](itemenchant_dbss.md), and the meanings, value counts
and evidence are there. As there, the header fields after `unknown_61` move
by its count `unknown_5d`, and the hex in their `unknown_<hex>` names is the
offset in a block whose count is `0`.

| Offset               | Type                           | Field                       | Notes |
| -------------------- | ------------------------------ | --------------------------- | ----- |
| `+0x00`              | u32                            | key                         | Packed item ID and enchant level, `enchant_level << 24 \| item_id` |
| `+0x04`              | u8                             | item_type                   |       |
| `+0x05`              | u8                             | category                    |       |
| `+0x06`              | u8                             | grade                       |       |
| `+0x07`              | u8                             | equip_type                  |       |
| `+0x08`              | u8                             | is_weapon                   | |
| `+0x09`              | u8                             | is_sub_weapon               | |
| `+0x0A`              | u8                             | is_extractable              | |
| `+0x0B`              | u8                             | is_use_avatar_mesh          | |
| `+0x0C`              | u8                             | range_type                  | |
| `+0x0D`              | u8                             | is_two_handed               | |
| `+0x0E`              | u8                             | equip_slot                  |       |
| `+0x0F`              | u8                             | enchant_fail_type           |       |
| `+0x10`              | u8[47]                         | extended_slots              |       |
| `+0x3F`              | u8                             | item_material               |       |
| `+0x40`              | i32                            | weight                      |       |
| `+0x44`              | u8                             | stackable                   |       |
| `+0x45`              | u8                             | do_apply_directly           |       |
| `+0x46`              | u32                            | expiration_minutes          |       |
| `+0x4A`              | u8                             | vested_type                 |       |
| `+0x4B`              | u8                             | family_bound                |       |
| `+0x4C`              | u8                             | for_trade                   |       |
| `+0x4D`              | u8                             | trade_type                  |       |
| `+0x4E`              | u64                            | class_mask                  |       |
| `+0x56`              | u32                            | servant_kinds               |       |
| `+0x5A`              | bytes[4]                       | unknown_59                  |       |
| `+0x5E`              | u32                            | unknown_5d                  | Count of `unknown_61`; `0` except on mount and ship gear |
| `+0x62`              | bytes[unknown_5d]              | unknown_61                  |       |
| `unknown_61+0x00`    | i32                            | required_level              |       |
| `unknown_61+0x04`    | i32                            | max_level                   |       |
| `unknown_61+0x08`    | u8                             | life_exp_type               |       |
| `unknown_61+0x09`    | i32                            | life_min_level              |       |
| `unknown_61+0x0D`    | i64                            | buy_price                   |       |
| `unknown_61+0x15`    | i64                            | sell_price                  |       |
| `unknown_61+0x1D`    | i64                            | repair_price                |       |
| `unknown_61+0x25`    | u16                            | contents_event_type         |       |
| `unknown_61+0x27`    | i64                            | contents_event_param1       |       |
| `unknown_61+0x2F`    | i64                            | contents_event_param2       |       |
| `unknown_61+0x37`    | bytes[8]                       | unknown_98                  |       |
| `unknown_61+0x3F`    | u8                             | commerce_type               |       |
| `unknown_61+0x40`    | u16                            | item_action_number          |       |
| `unknown_61+0x42`    | u8                             | hide_from_note              |       |
| `unknown_61+0x43`    | u8                             | is_cash                     |       |
| `unknown_61+0x44`    | u8                             | unknown_a5                  |       |
| `unknown_61+0x45`    | u8                             | is_term                     |       |
| `unknown_61+0x46`    | u8                             | guild_stock_level           |       |
| `unknown_61+0x47`    | u8                             | dyeable                     |       |
| `unknown_61+0x48`    | u8                             | is_target_alive             |       |
| `unknown_61+0x49`    | u32                            | character_id                |       |
| `unknown_61+0x4D`    | u8                             | repair_endurance_count      |       |
| `unknown_61+0x4E`    | u8                             | unknown_ad                  |       |
| `unknown_61+0x4F`    | bytes[22]                      | unknown_ae                  |       |
| `unknown_61+0x65`    | u8                             | personal_trade              |       |
| `unknown_61+0x66`    | u16                            | max_durability              |       |
| `unknown_61+0x68`    | u8                             | is_client_use               |       |
| `unknown_61+0x69`    | u8                             | market_category             |       |
| `unknown_61+0x6A`    | u8                             | market_sub_category         |       |
| `unknown_61+0x6B`    | u8                             | node_free_trade             |       |
| `unknown_61+0x6C`    | u8                             | has_class_skills            | `1` when `class_skills` follows |
| `unknown_61+0x6D`    | Class Skill Block if has_class_skills = 1 | class_skills                | |
| `class_skills+0x00`  | u16                            | special_event_type          | |
| `class_skills+0x02`  | bytes[2]                       | unknown_after_special_event_type | |
| `class_skills+0x04`  | u32                            | unknown_list3_count         |       |
| `class_skills+0x08`  | u32[unknown_list3_count]       | unknown_list3               |       |
| `unknown_list3+0x00` | u32                            | enchant_key                 |       |
| `unknown_list3+0x04` | str16                          | name_kr                     | Korean item name |
| `name_kr+0x00`       | str8                           | icon                        | Icon path, relative to `ui_texture/icon/` |
| `icon+0x00`          | Icon Tail                      | icon_tail                   | See Icon Tail |
| `icon+0x12`          | str16[3]                       | messages_kr                 |       |
| `messages_kr+0x00`   | Message Tail                   | message_tail                | See Message Tail; the block ends with it |

### Class Skill Block (variable: 16 bytes + lists)

| Offset               | Type                               | Field               | Notes |
| -------------------- | ---------------------------------- | ------------------- | ----- |
| `+0x00`              | u32                                | skill_key_1         |       |
| `+0x04`              | u32                                | skill_key_2         |       |
| `+0x08`              | u32                                | class_entry_count   |       |
| `+0x0C`              | Class Entry[class_entry_count]     | class_entries       |       |
| `class_entries+0x00` | u32                                | servant_entry_count |       |
| `class_entries+0x04` | Servant Entry[servant_entry_count] | servant_entries     |       |

### Class Entry (5 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u8   | class_type    |       |
| `+0x01` | u32  | item_mesh_key | The key of [`itemeffectchange.dbss`](itemeffectchange_dbss.md) |

### Servant Entry (5 bytes)

| Offset  | Type | Field         | Notes |
| ------- | ---- | ------------- | ----- |
| `+0x00` | u8   | servant_kind  |       |
| `+0x01` | u32  | item_mesh_key |       |

### Icon Tail (18 bytes)

| Offset  | Type      | Field            | Notes |
| ------- | --------- | ---------------- | ----- |
| `+0x00` | u8        | marketable       |       |
| `+0x01` | u8        | karma_type       |       |
| `+0x02` | bytes[11] | unknown_02       |       |
| `+0x0D` | u8        | family_inventory |       |
| `+0x0E` | u8        | unknown_0e       |       |
| `+0x0F` | u8        | season_item_type |       |
| `+0x10` | bytes[2]  | unknown_10       |       |

### Message Tail (43 bytes)

The first `0x2B` bytes of the `itemenchant.dbss` Message Tail, with the same
offsets and names; its `unknown_2b` and `item_access_level` are the first
fields of an `itemenchantbackend.dbss` block.

| Offset  | Type     | Field                  | Notes |
| ------- | -------- | ---------------------- | ----- |
| `+0x00` | i64      | unknown_limit          |       |
| `+0x08` | u8       | unknown_08             |       |
| `+0x09` | u32      | enhancement_group      |       |
| `+0x0D` | u32      | enhancement_type       |       |
| `+0x11` | u8       | is_removable           |       |
| `+0x12` | bytes[4] | unknown_12             |       |
| `+0x16` | u8       | cron_enchant_control   |       |
| `+0x17` | u8       | unknown_17             |       |
| `+0x18` | u8       | is_notice_world_market |       |
| `+0x19` | bytes[2] | unknown_19             |       |
| `+0x1B` | u8       | barter_type            |       |
| `+0x1C` | bytes[6] | unknown_1c             |       |
| `+0x22` | u8       | is_dropable            |       |
| `+0x23` | u8       | is_exchange_item       |       |
| `+0x24` | u8       | is_navigation          |       |
| `+0x25` | bytes[4] | unknown_25             |       |
| `+0x29` | u8       | life_equip_type        |       |
| `+0x2A` | u8       | life_restrict_type     |       |

## Layout 2

The front of a Layout 57 `itemenchant.dbss` block.

### Block (variable: 293 bytes + lists and strings)

| Offset               | Type                           | Field                       | Notes |
| -------------------- | ------------------------------ | --------------------------- | ----- |
| `+0x00`              | u32                            | key | |
| `+0x04`              | u8                             | item_type | |
| `+0x05`              | u8                             | category | |
| `+0x06`              | u8                             | grade | |
| `+0x07`              | u8                             | equip_type | |
| `+0x08`              | u8                             | is_weapon  | |
| `+0x09`              | u8                             | is_sub_weapon | |
| `+0x0A`              | u8                             | is_extractable | |
| `+0x0B`              | u8                             | is_use_avatar_mesh | |
| `+0x0C`              | u8                             | range_type | |
| `+0x0D`              | u8                             | is_two_handed | |
| `+0x0E`              | u8                             | equip_slot | |
| `+0x0F`              | u8                             | enchant_fail_type | |
| `+0x10`              | u8[46]                         | extended_slots | |
| `+0x3E`              | u8                             | item_material | |
| `+0x3F`              | i32                            | weight | |
| `+0x43`              | u8                             | stackable | |
| `+0x44`              | u8                             | do_apply_directly | |
| `+0x45`              | u32                            | expiration_minutes | |
| `+0x49`              | u8                             | vested_type | |
| `+0x4A`              | u8                             | family_bound | |
| `+0x4B`              | u8                             | for_trade | |
| `+0x4C`              | u8                             | trade_type | |
| `+0x4D`              | u64                            | class_mask | |
| `+0x55`              | u32                            | servant_kinds | |
| `+0x59`              | bytes[4]                       | unknown_59 | |
| `+0x5D`              | u32                            | unknown_5d | |
| `+0x61`              | bytes[unknown_5d]              | unknown_61 | |
| `unknown_61+0x00`    | i32                            | required_level | |
| `unknown_61+0x04`    | i32                            | max_level | |
| `unknown_61+0x08`    | u8                             | life_exp_type | |
| `unknown_61+0x09`    | i32                            | life_min_level | |
| `unknown_61+0x0D`    | i64                            | buy_price | |
| `unknown_61+0x15`    | i64                            | sell_price | |
| `unknown_61+0x1D`    | i64                            | repair_price | |
| `unknown_61+0x25`    | u16                            | contents_event_type | |
| `unknown_61+0x27`    | i64                            | contents_event_param1 | |
| `unknown_61+0x2F`    | i64                            | contents_event_param2 | |
| `unknown_61+0x37`    | bytes[8]                       | unknown_98 | |
| `unknown_61+0x3F`    | u8                             | commerce_type | |
| `unknown_61+0x40`    | u16                            | item_action_number | |
| `unknown_61+0x42`    | u8                             | hide_from_note | |
| `unknown_61+0x43`    | u8                             | is_cash | |
| `unknown_61+0x44`    | u8                             | unknown_a5 | |
| `unknown_61+0x45`    | u8                             | is_term | |
| `unknown_61+0x46`    | u8                             | guild_stock_level | |
| `unknown_61+0x47`    | u8                             | dyeable | |
| `unknown_61+0x48`    | u8                             | is_target_alive | |
| `unknown_61+0x49`    | u16                            | character_id | |
| `unknown_61+0x4B`    | u8                             | repair_endurance_count | |
| `unknown_61+0x4C`    | u8                             | unknown_ad | |
| `unknown_61+0x4D`    | bytes[22]                      | unknown_ae | |
| `unknown_61+0x63`    | u8                             | personal_trade | |
| `unknown_61+0x64`    | u16                            | max_durability | |
| `unknown_61+0x66`    | u8                             | is_client_use | |
| `unknown_61+0x67`    | u8                             | market_category | |
| `unknown_61+0x68`    | u8                             | market_sub_category | |
| `unknown_61+0x69`    | u8                             | node_free_trade | |
| `unknown_61+0x6A`    | u8                             | has_class_skills            | |
| `unknown_61+0x6B`    | Class Skill Block if has_class_skills = 1 | class_skills                | |
| `class_skills+0x00`  | u16                            | special_event_type          | |
| `class_skills+0x02`  | bytes[2]                       | unknown_after_special_event_type | |
| `class_skills+0x04`  | u32                            | unknown_list3_count | |
| `class_skills+0x08`  | u32[unknown_list3_count]       | unknown_list3 | |
| `unknown_list3+0x00` | u32                            | enchant_key | |
| `unknown_list3+0x04` | str16                          | name_kr | |
| `name_kr+0x00`       | str8                           | icon | |
| `icon+0x00`          | Icon Tail                      | icon_tail | |
| `icon+0x12`          | str16[3]                       | messages_kr | |
| `messages_kr+0x00`   | Message Tail                   | message_tail | |

## Layout 1

Older clients store `life_equip_type` with three more bytes after it, so
the Message Tail this file keeps is 46 bytes. On client 3426 no block has
`item_type` 20, and `life_equip_type` is `36` in all of them, where Layout 2
stores `37` on every item that is not Life Skill gear. On client 3426 each block here is
again the front of its `itemenchant.dbss` block, 3 bytes longer than on
client 3483, and the `itemenchantbackend.dbss` blocks are the same length.

### Message Tail (46 bytes)

| Offset  | Type     | Field                          | Notes |
| ------- | -------- | ------------------------------ | ----- |
| `+0x00` | i64      | unknown_limit                  |       |
| `+0x08` | u8       | unknown_08                     |       |
| `+0x09` | u32      | enhancement_group              |       |
| `+0x0D` | u32      | enhancement_type               |       |
| `+0x11` | u8       | is_removable                   |       |
| `+0x12` | bytes[4] | unknown_12                     |       |
| `+0x16` | u8       | cron_enchant_control           |       |
| `+0x17` | u8       | unknown_17                     |       |
| `+0x18` | u8       | is_notice_world_market         |       |
| `+0x19` | bytes[2] | unknown_19                     |       |
| `+0x1B` | u8       | barter_type                    |       |
| `+0x1C` | bytes[6] | unknown_1c                     |       |
| `+0x22` | u8       | is_dropable                    |       |
| `+0x23` | u8       | is_exchange_item               |       |
| `+0x24` | u8       | is_navigation                  |       |
| `+0x25` | bytes[4] | unknown_25                     |       |
| `+0x29` | u8       | life_equip_type                | `36` in every block of client 3426 |
| `+0x2A` | bytes[3] | unknown_after_life_equip_type  | `0` in every block of client 3426 |
| `+0x2D` | u8       | life_restrict_type             |       |

## Notes

- I checked the split on client 3483 by walking all three files: for all
  169,345 keys the first bytes of the `itemenchant.dbss` block equal the
  block of this file, the rest equals the `itemenchantbackend.dbss` block,
  and the blocks of this file tile it from byte `4` to the end. The parsed
  fields of the 70,826 base items match the `itemenchant.dbss` parse.
- The fields this file leaves out are the ones the `itemenchant.dbss` doc
  places after Message Tail `+0x2A`: `item_access_level`, `second_string`,
  the second `key` and `crystal_group`, and the fields between them.
- The file first appears on client 1980, two test clients after
  `itemenchantbackend.dbss` (1964). Versions gives the clients that fit
  Layout 1. Clients up to 3418 store another block, and Layouts 33 to 55 of
  `itemenchant.dbss` have it. I have not checked those layouts against this file.

## Open Questions

### Which File the Client Reads

The client data holds the whole blocks in `itemenchant.dbss` and the same
bytes again, split, in this file and `itemenchantbackend.dbss`. Whether the
client loads the split pair, the whole file or both, and what the `test` in
this file's name stands for, is open.
