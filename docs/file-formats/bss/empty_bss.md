# Empty BSS Tables Format

## Purpose

PABR `.bss` tables the client ships with no records. Each is 20 bytes: the
`PABR` magic, a record count of `0`, a string table with no strings and the
8-byte PABR trailer. Every file below is that on client 3474. On the two
older clients checked it is the same 20 bytes, not in the archive, or (three
files) a table with records that this doc does not cover:

| File                                  | Client 1784 | Client 1485 |
| ------------------------------------- | ----------- | ----------- |
| `audiorenewal.bss`                    | empty       | empty       |
| `beginnerroadmaplinkurldata.bss`      | absent      | absent      |
| `cashproduct_discountperiodcheck.bss` | empty       | empty       |
| `cashproductcachedata.bss`            | records     | records     |
| `charactertrigger.bss`                | records     | records     |
| `commonskill.bss`                     | empty       | empty       |
| `dropuiurlinfo.bss`                   | absent      | absent      |
| `enchantlightstone.bss`               | absent      | absent      |
| `fishinginfo.bss`                     | empty       | empty       |
| `instancefieldenteroption.bss`        | empty       | absent      |
| `instancefieldmanagement.bss`         | empty       | empty       |
| `itembundle.bss`                      | empty       | empty       |
| `lightstoneenchantgroup.bss`          | absent      | absent      |
| `naktype.bss`                         | empty       | records     |
| `normalgroupquest.bss`                | empty       | empty       |
| `openuiwhennak.bss`                   | absent      | absent      |
| `preloadpcactioncharacter.bss`        | empty       | empty       |
| `shadowarenalist.bss`                 | empty       | empty       |
| `skillselectuiinfo.bss`               | absent      | absent      |
| `spawngroup.bss`                      | empty       | empty       |
| `tempcashstaticstatus.bss`            | absent      | absent      |

The Lightstone names point at Lightstone enhancement and Lightstone
enhancement groups, but no record, Lua function or reference source shows
what a row would hold. `normalgroupquest.bss` is the quest list of the
quest widget's group quest line, a feature the live client keeps off; see
[Normal Group Quests](#normal-group-quests).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                  | Bytes | Records        | Row bytes |
| ------ | -------------- | ------------------------------------- | ----- | -------------- | --------- |
| 1      | 1208 and later | `audiorenewal.bss`                    | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `beginnerroadmaplinkurldata.bss`      | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `cashproduct_discountperiodcheck.bss` | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `cashproductcachedata.bss`            | 20    | 1 String Table | 4         |
| 1      | 822 and later  | `charactertrigger.bss`                | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `commonskill.bss`                     | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `dropuiurlinfo.bss`                   | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `enchantlightstone.bss`               | 20    | 1 String Table | 4         |
| 1      | 3144 and later | `equipitemchanage.bss`                | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `fishinginfo.bss`                     | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `instancefieldenteroption.bss`        | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `instancefieldmanagement.bss`         | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `itembundle.bss`                      | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `lightstoneenchantgroup.bss`          | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `naktype.bss`                         | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `normalgroupquest.bss`                | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `openuiwhennak.bss`                   | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `preloadpcactioncharacter.bss`        | 20    | 1 String Table | 4         |
| 1      | 1784 and later | `shadowarenalist.bss`                 | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `skillselectuiinfo.bss`               | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `spawngroup.bss`                      | 20    | 1 String Table | 4         |
| 1      | 2372 and later | `tempcashstaticstatus.bss`            | 20    | 1 String Table | 4         |

| Layout | File                                  | Known         | Unknown    |
| ------ | ------------------------------------- | ------------- | ---------- |
| 1      | `audiorenewal.bss`                    | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `beginnerroadmaplinkurldata.bss`      | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `cashproduct_discountperiodcheck.bss` | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `cashproductcachedata.bss`            | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `charactertrigger.bss`                | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `commonskill.bss`                     | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `dropuiurlinfo.bss`                   | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `enchantlightstone.bss`               | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `equipitemchanage.bss`                | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `fishinginfo.bss`                     | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `instancefieldenteroption.bss`        | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `instancefieldmanagement.bss`         | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `itembundle.bss`                      | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `lightstoneenchantgroup.bss`          | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `naktype.bss`                         | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `normalgroupquest.bss`                | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `openuiwhennak.bss`                   | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `preloadpcactioncharacter.bss`        | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenalist.bss`                 | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `skillselectuiinfo.bss`               | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `spawngroup.bss`                      | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `tempcashstaticstatus.bss`            | 20 B (100.0%) | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3537   | Layout 1             | `ad707c4e8dab`  |
| 3483   | Layout 1             | `0b6f6b5b003f`  |
| 3482   | Layout 1             | `ad707c4e8dab`  |
| 3474   | Layout 1             | `ad707c4e8dab`  |
| 3473   | Layout 1             | `ad707c4e8dab`  |
| 3464   | Layout 1             | `ad707c4e8dab`  |
| 3458   | Layout 1             | `ad707c4e8dab`  |
| 3454   | Layout 1             | `ad707c4e8dab`  |
| 3444   | Layout 1             | `ad707c4e8dab`  |
| 3435   | Layout 1             | `ad707c4e8dab`  |
| 3426   | Layout 1             | `ad707c4e8dab`  |
| 3418   | Layout 1             | `ad707c4e8dab`  |
| 3412   | Layout 1             | `ad707c4e8dab`  |
| 3402   | Layout 1             | `ad707c4e8dab`  |
| 3396   | Layout 1             | `ad707c4e8dab`  |
| 3387   | Layout 1             | `ad707c4e8dab`  |
| 3381   | Layout 1             | `ad707c4e8dab`  |
| 3373   | Layout 1             | `ad707c4e8dab`  |
| 3364   | Layout 1             | `ad707c4e8dab`  |
| 3356   | Layout 1             | `ad707c4e8dab`  |
| 3349   | Layout 1             | `ad707c4e8dab`  |
| 3342   | Layout 1             | `ad707c4e8dab`  |
| 3335   | Layout 1             | `ad707c4e8dab`  |
| 3326   | Layout 1             | `ad707c4e8dab`  |
| 3321   | Layout 1             | `ad707c4e8dab`  |
| 3314   | Layout 1             | `ad707c4e8dab`  |
| 3303   | Layout 1             | `ad707c4e8dab`  |
| 3302   | Layout 1             | `ad707c4e8dab`  |
| 3293   | Layout 1             | `ad707c4e8dab`  |
| 3283   | Layout 1             | `ad707c4e8dab`  |
| 3275   | Layout 1             | `ad707c4e8dab`  |
| 3267   | Layout 1             | `ad707c4e8dab`  |
| 3258   | Layout 1             | `ad707c4e8dab`  |
| 3251   | Layout 1             | `ad707c4e8dab`  |
| 3242   | Layout 1             | `ad707c4e8dab`  |
| 3235   | Layout 1             | `ad707c4e8dab`  |
| 3229   | Layout 1             | `ad707c4e8dab`  |
| 3212   | Layout 1             | `ad707c4e8dab`  |
| 3203   | Layout 1             | `ad707c4e8dab`  |
| 3193   | Layout 1             | `ad707c4e8dab`  |
| 3186   | Layout 1             | `ad707c4e8dab`  |
| 3177   | Layout 1             | `ad707c4e8dab`  |
| 3169   | Layout 1             | `ad707c4e8dab`  |
| 3158   | Layout 1             | `ad707c4e8dab`  |
| 3151   | Layout 1             | `ad707c4e8dab`  |
| 3144   | Layout 1             | `ad707c4e8dab`  |
| 3133   | Layout 1             | `ad707c4e8dab`  |
| 3125   | Layout 1             | `ad707c4e8dab`  |
| 3118   | Layout 1             | `ad707c4e8dab`  |
| 3111   | Layout 1             | `ad707c4e8dab`  |
| 3103   | Layout 1             | `ad707c4e8dab`  |
| 3095   | Layout 1             | `ad707c4e8dab`  |
| 3086   | Layout 1             | `ad707c4e8dab`  |
| 3072   | Layout 1             | `ad707c4e8dab`  |
| 3062   | Layout 1             | `ad707c4e8dab`  |
| 3052   | Layout 1             | `ad707c4e8dab`  |
| 3045   | Layout 1             | `ad707c4e8dab`  |
| 3037   | Layout 1             | `ad707c4e8dab`  |
| 3030   | Layout 1             | `ad707c4e8dab`  |
| 3021   | Layout 1             | `ad707c4e8dab`  |
| 3012   | Layout 1             | `ad707c4e8dab`  |
| 3002   | Layout 1             | `ad707c4e8dab`  |
| 2995   | Layout 1             | `ad707c4e8dab`  |
| 2987   | Layout 1             | `ad707c4e8dab`  |
| 2978   | Layout 1             | `ad707c4e8dab`  |
| 2970   | Layout 1             | `ad707c4e8dab`  |
| 2959   | Layout 1             | `ad707c4e8dab`  |
| 2951   | Layout 1             | `ad707c4e8dab`  |
| 2942   | Layout 1             | `ad707c4e8dab`  |
| 2935   | Layout 1             | `ad707c4e8dab`  |
| 2932   | Layout 1             | `ad707c4e8dab`  |
| 2923   | Layout 1             | `ad707c4e8dab`  |
| 2919   | Layout 1             | `ad707c4e8dab`  |
| 2907   | Layout 1             | `ad707c4e8dab`  |
| 2900   | Layout 1             | `ad707c4e8dab`  |
| 2891   | Layout 1             | `ad707c4e8dab`  |
| 2882   | Layout 1             | `ad707c4e8dab`  |
| 2872   | Layout 1             | `ad707c4e8dab`  |
| 2863   | Layout 1             | `ad707c4e8dab`  |
| 2855   | Layout 1             | `ad707c4e8dab`  |
| 2849   | Layout 1             | `ad707c4e8dab`  |
| 2844   | Layout 1             | `ad707c4e8dab`  |
| 2834   | Layout 1             | `ad707c4e8dab`  |
| 2825   | Layout 1             | `ad707c4e8dab`  |
| 2819   | Layout 1             | `ad707c4e8dab`  |
| 2811   | Layout 1             | `ad707c4e8dab`  |
| 2803   | Layout 1             | `ad707c4e8dab`  |
| 2794   | Layout 1             | `ad707c4e8dab`  |
| 2783   | Layout 1             | `ad707c4e8dab`  |
| 2774   | Layout 1             | `ad707c4e8dab`  |
| 2765   | Layout 1             | `ad707c4e8dab`  |
| 2756   | Layout 1             | `ad707c4e8dab`  |
| 2750   | Layout 1             | `ad707c4e8dab`  |
| 2743   | Layout 1             | `ad707c4e8dab`  |
| 2736   | Layout 1             | `ad707c4e8dab`  |
| 2726   | Layout 1             | `ad707c4e8dab`  |
| 2717   | Layout 1             | `ad707c4e8dab`  |
| 2709   | Layout 1             | `ad707c4e8dab`  |
| 2703   | Layout 1             | `ad707c4e8dab`  |
| 2695   | Layout 1             | `ad707c4e8dab`  |
| 2684   | Layout 1             | `ad707c4e8dab`  |
| 2672   | Layout 1             | `ad707c4e8dab`  |
| 2665   | Layout 1             | `ad707c4e8dab`  |
| 2657   | Layout 1             | `ad707c4e8dab`  |
| 2649   | Layout 1             | `ad707c4e8dab`  |
| 2644   | Layout 1             | `ad707c4e8dab`  |
| 2637   | Layout 1             | `ad707c4e8dab`  |
| 2629   | Layout 1             | `ad707c4e8dab`  |
| 2619   | Layout 1             | `ad707c4e8dab`  |
| 2612   | Layout 1             | `ad707c4e8dab`  |
| 2606   | Layout 1             | `ad707c4e8dab`  |
| 2602   | Layout 1             | `ad707c4e8dab`  |
| 2601   | Layout 1             | `ad707c4e8dab`  |
| 2592   | Layout 1             | `ad707c4e8dab`  |
| 2583   | Layout 1             | `ad707c4e8dab`  |
| 2575   | Layout 1             | `ad707c4e8dab`  |
| 2567   | Layout 1             | `ad707c4e8dab`  |
| 2560   | Layout 1             | `ad707c4e8dab`  |
| 2553   | Layout 1             | `ad707c4e8dab`  |
| 2545   | Layout 1             | `ad707c4e8dab`  |
| 2538   | Layout 1             | `ad707c4e8dab`  |
| 2529   | Layout 1             | `ad707c4e8dab`  |
| 2519   | Layout 1             | `ad707c4e8dab`  |
| 2513   | Layout 1             | `ad707c4e8dab`  |
| 2510   | Layout 1             | `ad707c4e8dab`  |
| 2507   | Layout 1             | `ad707c4e8dab`  |
| 2503   | Layout 1             | `ad707c4e8dab`  |
| 2498   | Layout 1             | `ad707c4e8dab`  |
| 2492   | Layout 1             | `ad707c4e8dab`  |
| 2487   | Layout 1             | `ad707c4e8dab`  |
| 2480   | Layout 1             | `ad707c4e8dab`  |
| 2474   | Layout 1             | `ad707c4e8dab`  |
| 2468   | Layout 1             | `ad707c4e8dab`  |
| 2460   | Layout 1             | `ad707c4e8dab`  |
| 2453   | Layout 1             | `ad707c4e8dab`  |
| 2444   | Layout 1             | `ad707c4e8dab`  |
| 2438   | Layout 1             | `ad707c4e8dab`  |
| 2434   | Layout 1             | `ad707c4e8dab`  |
| 2429   | Layout 1             | `ad707c4e8dab`  |
| 2421   | Layout 1             | `ad707c4e8dab`  |
| 2414   | Layout 1             | `ad707c4e8dab`  |
| 2407   | Layout 1             | `ad707c4e8dab`  |
| 2401   | Layout 1             | `ad707c4e8dab`  |
| 2397   | Layout 1             | `ad707c4e8dab`  |
| 2393   | Layout 1             | `ad707c4e8dab`  |
| 2384   | Layout 1             | `ad707c4e8dab`  |
| 2378   | Layout 1             | `ad707c4e8dab`  |
| 2372   | Layout 1             | `ad707c4e8dab`  |
| 2358   | No documented layout | `ad707c4e8dab`  |
| 2352   | No documented layout | `ad707c4e8dab`  |
| 2347   | No documented layout | `ad707c4e8dab`  |
| 2343   | No documented layout | `ad707c4e8dab`  |
| 2335   | No documented layout | `ad707c4e8dab`  |
| 2327   | No documented layout | `ad707c4e8dab`  |
| 2324   | No documented layout | `ad707c4e8dab`  |
| 2319   | No documented layout | `ad707c4e8dab`  |
| 2313   | No documented layout | `ad707c4e8dab`  |
| 2308   | No documented layout | `ad707c4e8dab`  |
| 2302   | No documented layout | `ad707c4e8dab`  |
| 2295   | No documented layout | `ad707c4e8dab`  |
| 2290   | No documented layout | `ad707c4e8dab`  |
| 2284   | No documented layout | `ad707c4e8dab`  |
| 2276   | No documented layout | `ad707c4e8dab`  |
| 2269   | No documented layout | `ad707c4e8dab`  |
| 2259   | No documented layout | `ad707c4e8dab`  |
| 2250   | No documented layout | `ad707c4e8dab`  |
| 2243   | No documented layout | `ad707c4e8dab`  |
| 2235   | No documented layout | `ad707c4e8dab`  |
| 2229   | No documented layout | `ad707c4e8dab`  |
| 2224   | No documented layout | `ad707c4e8dab`  |
| 2218   | No documented layout | `ad707c4e8dab`  |
| 2215   | No documented layout | `ad707c4e8dab`  |
| 2207   | No documented layout | `ad707c4e8dab`  |
| 2203   | No documented layout | `ad707c4e8dab`  |
| 2196   | No documented layout | `ad707c4e8dab`  |
| 2192   | No documented layout | `ad707c4e8dab`  |
| 2189   | No documented layout | `ad707c4e8dab`  |
| 2183   | No documented layout | `ad707c4e8dab`  |
| 2179   | No documented layout | `ad707c4e8dab`  |
| 2171   | No documented layout | `ad707c4e8dab`  |
| 2163   | No documented layout | `ad707c4e8dab`  |
| 2156   | No documented layout | `ad707c4e8dab`  |
| 2151   | No documented layout | `ad707c4e8dab`  |
| 2147   | No documented layout | `ad707c4e8dab`  |
| 2142   | No documented layout | `ad707c4e8dab`  |
| 2138   | No documented layout | `ad707c4e8dab`  |
| 2134   | No documented layout | `ad707c4e8dab`  |
| 2130   | No documented layout | `ad707c4e8dab`  |
| 2122   | No documented layout | `ad707c4e8dab`  |
| 2107   | No documented layout | `ad707c4e8dab`  |
| 2098   | No documented layout | `ad707c4e8dab`  |
| 2089   | No documented layout | `ad707c4e8dab`  |
| 2081   | No documented layout | `ad707c4e8dab`  |
| 2073   | No documented layout | `ad707c4e8dab`  |
| 2067   | No documented layout | `ad707c4e8dab`  |
| 2063   | No documented layout | `ad707c4e8dab`  |
| 2059   | No documented layout | `ad707c4e8dab`  |
| 2052   | No documented layout | `ad707c4e8dab`  |
| 2044   | No documented layout | `ad707c4e8dab`  |
| 2039   | No documented layout | `ad707c4e8dab`  |
| 2032   | No documented layout | `ad707c4e8dab`  |
| 2025   | No documented layout | `ad707c4e8dab`  |
| 2011   | No documented layout | `ad707c4e8dab`  |
| 2005   | No documented layout | `ad707c4e8dab`  |
| 2000   | No documented layout | `ad707c4e8dab`  |
| 1996   | No documented layout | `ad707c4e8dab`  |
| 1991   | No documented layout | `ad707c4e8dab`  |
| 1985   | No documented layout | `ad707c4e8dab`  |
| 1980   | No documented layout | `ad707c4e8dab`  |
| 1969   | No documented layout | `ad707c4e8dab`  |
| 1964   | No documented layout | `ad707c4e8dab`  |
| 1958   | No documented layout | `ad707c4e8dab`  |
| 1950   | No documented layout | `ad707c4e8dab`  |
| 1945   | No documented layout | `ad707c4e8dab`  |
| 1937   | No documented layout | `ad707c4e8dab`  |
| 1933   | No documented layout | `ad707c4e8dab`  |
| 1927   | No documented layout | `ad707c4e8dab`  |
| 1921   | No documented layout | `ad707c4e8dab`  |
| 1914   | No documented layout | `ad707c4e8dab`  |
| 1908   | No documented layout | `ad707c4e8dab`  |
| 1897   | No documented layout | `ad707c4e8dab`  |
| 1892   | No documented layout | `ad707c4e8dab`  |
| 1886   | No documented layout | `ad707c4e8dab`  |
| 1881   | No documented layout | `ad707c4e8dab`  |
| 1871   | No documented layout | `ad707c4e8dab`  |
| 1866   | No documented layout | `ad707c4e8dab`  |
| 1862   | No documented layout | `ad707c4e8dab`  |
| 1854   | No documented layout | `ad707c4e8dab`  |
| 1846   | No documented layout | `ad707c4e8dab`  |
| 1838   | No documented layout | `ad707c4e8dab`  |
| 1832   | No documented layout | `ad707c4e8dab`  |
| 1826   | No documented layout | `ad707c4e8dab`  |
| 1822   | No documented layout | `ad707c4e8dab`  |
| 1818   | No documented layout | `ad707c4e8dab`  |
| 1804   | No documented layout | `ad707c4e8dab`  |
| 1794   | No documented layout | `ad707c4e8dab`  |
| 1790   | No documented layout | `ad707c4e8dab`  |
| 1784   | No documented layout | `ad707c4e8dab`  |
| 1774   | No documented layout | `ad707c4e8dab`  |
| 1771   | No documented layout | `ad707c4e8dab`  |
| 1762   | No documented layout | `ad707c4e8dab`  |
| 1759   | No documented layout | `ad707c4e8dab`  |
| 1754   | No documented layout | `ad707c4e8dab`  |
| 1749   | No documented layout | `ad707c4e8dab`  |
| 1743   | No documented layout | `ad707c4e8dab`  |
| 1737   | No documented layout | `ad707c4e8dab`  |
| 1731   | No documented layout | `ad707c4e8dab`  |
| 1725   | No documented layout | `ad707c4e8dab`  |
| 1717   | No documented layout | `ad707c4e8dab`  |
| 1710   | No documented layout | `ad707c4e8dab`  |
| 1704   | No documented layout | `ad707c4e8dab`  |
| 1698   | No documented layout | `ad707c4e8dab`  |
| 1690   | No documented layout | `ad707c4e8dab`  |
| 1685   | No documented layout | `ad707c4e8dab`  |
| 1680   | No documented layout | `ad707c4e8dab`  |
| 1674   | No documented layout | `ad707c4e8dab`  |
| 1668   | No documented layout | `ad707c4e8dab`  |
| 1659   | No documented layout | `ad707c4e8dab`  |
| 1649   | No documented layout | `ad707c4e8dab`  |
| 1642   | No documented layout | `ad707c4e8dab`  |
| 1636   | No documented layout | `ad707c4e8dab`  |
| 1628   | No documented layout | `ad707c4e8dab`  |
| 1622   | No documented layout | `ad707c4e8dab`  |
| 1614   | No documented layout | `ad707c4e8dab`  |
| 1608   | No documented layout | `ad707c4e8dab`  |
| 1602   | No documented layout | `ad707c4e8dab`  |
| 1598   | No documented layout | `ad707c4e8dab`  |
| 1594   | No documented layout | `ad707c4e8dab`  |
| 1590   | No documented layout | `ad707c4e8dab`  |
| 1587   | No documented layout | `ad707c4e8dab`  |
| 1584   | No documented layout | `ad707c4e8dab`  |
| 1579   | No documented layout | `ad707c4e8dab`  |
| 1572   | No documented layout | `ad707c4e8dab`  |
| 1565   | No documented layout | `ad707c4e8dab`  |
| 1559   | No documented layout | `ad707c4e8dab`  |
| 1554   | No documented layout | `ad707c4e8dab`  |
| 1547   | No documented layout | `ad707c4e8dab`  |
| 1537   | No documented layout | `ad707c4e8dab`  |
| 1529   | No documented layout | `ad707c4e8dab`  |
| 1524   | No documented layout | `ad707c4e8dab`  |
| 1519   | No documented layout | `ad707c4e8dab`  |
| 1509   | No documented layout | `ad707c4e8dab`  |
| 1506   | No documented layout | `ad707c4e8dab`  |
| 1504   | No documented layout | `ad707c4e8dab`  |
| 1500   | No documented layout | `ad707c4e8dab`  |
| 1493   | No documented layout | `ad707c4e8dab`  |
| 1489   | No documented layout | `ad707c4e8dab`  |
| 1485   | No documented layout | `ad707c4e8dab`  |
| 1481   | No documented layout | `ad707c4e8dab`  |
| 1474   | No documented layout | `ad707c4e8dab`  |
| 1466   | No documented layout | `ad707c4e8dab`  |
| 1462   | No documented layout | `ad707c4e8dab`  |
| 1459   | No documented layout | `ad707c4e8dab`  |
| 1453   | No documented layout | `ad707c4e8dab`  |
| 1450   | No documented layout | `ad707c4e8dab`  |
| 1445   | No documented layout | `ad707c4e8dab`  |
| 1439   | No documented layout | `ad707c4e8dab`  |
| 1433   | No documented layout | `ad707c4e8dab`  |
| 1430   | No documented layout | `ad707c4e8dab`  |
| 1426   | No documented layout | `ad707c4e8dab`  |
| 1421   | No documented layout | `ad707c4e8dab`  |
| 1417   | No documented layout | `ad707c4e8dab`  |
| 1416   | No documented layout | `ad707c4e8dab`  |
| 1409   | No documented layout | `ad707c4e8dab`  |
| 1405   | No documented layout | `ad707c4e8dab`  |
| 1401   | No documented layout | `ad707c4e8dab`  |
| 1396   | No documented layout | `ad707c4e8dab`  |
| 1391   | No documented layout | `ad707c4e8dab`  |
| 1390   | No documented layout | `ad707c4e8dab`  |
| 1386   | No documented layout | `ad707c4e8dab`  |
| 1381   | No documented layout | `ad707c4e8dab`  |
| 1379   | No documented layout | `ad707c4e8dab`  |
| 1372   | No documented layout | `ad707c4e8dab`  |
| 1366   | No documented layout | `ad707c4e8dab`  |
| 1364   | No documented layout | `ad707c4e8dab`  |
| 1363   | No documented layout | `ad707c4e8dab`  |
| 1360   | No documented layout | `ad707c4e8dab`  |
| 1358   | No documented layout | `ad707c4e8dab`  |
| 1355   | No documented layout | `ad707c4e8dab`  |
| 1351   | No documented layout | `ad707c4e8dab`  |
| 1348   | No documented layout | `ad707c4e8dab`  |
| 1346   | No documented layout | `ad707c4e8dab`  |
| 1341   | No documented layout | `ad707c4e8dab`  |
| 1340   | No documented layout | `ad707c4e8dab`  |
| 1338   | No documented layout | `ad707c4e8dab`  |
| 1335   | No documented layout | `ad707c4e8dab`  |
| 1333   | No documented layout | `ad707c4e8dab`  |
| 1329   | No documented layout | `ad707c4e8dab`  |
| 1327   | No documented layout | `ad707c4e8dab`  |
| 1324   | No documented layout | `ad707c4e8dab`  |
| 1321   | No documented layout | `ad707c4e8dab`  |
| 1319   | No documented layout | `ad707c4e8dab`  |
| 1318   | No documented layout | `ad707c4e8dab`  |
| 1316   | No documented layout | `ad707c4e8dab`  |
| 1313   | No documented layout | `ad707c4e8dab`  |
| 1311   | No documented layout | `ad707c4e8dab`  |
| 1309   | No documented layout | `ad707c4e8dab`  |
| 1304   | No documented layout | `ad707c4e8dab`  |
| 1292   | No documented layout | `ad707c4e8dab`  |
| 1286   | No documented layout | `ad707c4e8dab`  |
| 1280   | No documented layout | `ad707c4e8dab`  |
| 1276   | No documented layout | `ad707c4e8dab`  |
| 1267   | No documented layout | `ad707c4e8dab`  |
| 1261   | No documented layout | `ad707c4e8dab`  |
| 1256   | No documented layout | `ad707c4e8dab`  |
| 1250   | No documented layout | `ad707c4e8dab`  |
| 1246   | No documented layout | `ad707c4e8dab`  |
| 1239   | No documented layout | `ad707c4e8dab`  |
| 1230   | No documented layout | `ad707c4e8dab`  |
| 1226   | No documented layout | `ad707c4e8dab`  |
| 1220   | No documented layout | `ad707c4e8dab`  |
| 1217   | No documented layout | `ad707c4e8dab`  |
| 1211   | No documented layout | `ad707c4e8dab`  |
| 1210   | No documented layout | `ad707c4e8dab`  |
| 1208   | No documented layout | `ad707c4e8dab`  |
| 1203   | No documented layout | `ad707c4e8dab`  |
| 1197   | No documented layout | `ad707c4e8dab`  |
| 1194   | No documented layout | `ad707c4e8dab`  |
| 1192   | No documented layout | `ad707c4e8dab`  |
| 1187   | No documented layout | `ad707c4e8dab`  |
| 1183   | No documented layout | `ad707c4e8dab`  |
| 1177   | No documented layout | `ad707c4e8dab`  |
| 1173   | No documented layout | `ad707c4e8dab`  |
| 1167   | No documented layout | `ad707c4e8dab`  |
| 1164   | No documented layout | `ad707c4e8dab`  |
| 1156   | No documented layout | `ad707c4e8dab`  |
| 1149   | No documented layout | `ad707c4e8dab`  |
| 1144   | No documented layout | `ad707c4e8dab`  |
| 1137   | No documented layout | `ad707c4e8dab`  |
| 1132   | No documented layout | `ad707c4e8dab`  |
| 1127   | No documented layout | `ad707c4e8dab`  |
| 1122   | No documented layout | `ad707c4e8dab`  |
| 1118   | No documented layout | `ad707c4e8dab`  |
| 1114   | No documented layout | `ad707c4e8dab`  |
| 1109   | No documented layout | `ad707c4e8dab`  |
| 1102   | No documented layout | `ad707c4e8dab`  |
| 1096   | No documented layout | `ad707c4e8dab`  |
| 1088   | No documented layout | `ad707c4e8dab`  |
| 1081   | No documented layout | `ad707c4e8dab`  |
| 1076   | No documented layout | `ad707c4e8dab`  |
| 1069   | No documented layout | `ad707c4e8dab`  |
| 1064   | No documented layout | `ad707c4e8dab`  |
| 1058   | No documented layout | `ad707c4e8dab`  |
| 1051   | No documented layout | `ad707c4e8dab`  |
| 1044   | No documented layout | `ad707c4e8dab`  |
| 1036   | No documented layout | `ad707c4e8dab`  |
| 1026   | No documented layout | `ad707c4e8dab`  |
| 1016   | No documented layout | `ad707c4e8dab`  |
| 1009   | No documented layout | `ad707c4e8dab`  |
| 1005   | No documented layout | `ad707c4e8dab`  |
| 1000   | No documented layout | `ad707c4e8dab`  |
| 998    | No documented layout | `ad707c4e8dab`  |
| 990    | No documented layout | `ad707c4e8dab`  |
| 979    | No documented layout | `ad707c4e8dab`  |
| 972    | No documented layout | `ad707c4e8dab`  |
| 963    | No documented layout | `ad707c4e8dab`  |
| 955    | No documented layout | `ad707c4e8dab`  |
| 946    | No documented layout | `ad707c4e8dab`  |
| 938    | No documented layout | `ad707c4e8dab`  |
| 927    | No documented layout | `ad707c4e8dab`  |
| 911    | Layout 1             | `ad707c4e8dab`  |
| 904    | Layout 1             | `ad707c4e8dab`  |
| 899    | Layout 1             | `ad707c4e8dab`  |
| 894    | Layout 1             | `ad707c4e8dab`  |
| 885    | Layout 1             | `ad707c4e8dab`  |
| 879    | Layout 1             | `ad707c4e8dab`  |
| 872    | Layout 1             | `ad707c4e8dab`  |
| 864    | Layout 1             | `ad707c4e8dab`  |
| 855    | Layout 1             | `ad707c4e8dab`  |
| 853    | Layout 1             | `ad707c4e8dab`  |
| 845    | Layout 1             | `ad707c4e8dab`  |
| 837    | Layout 1             | `ad707c4e8dab`  |
| 829    | Layout 1             | `ad707c4e8dab`  |
| 822    | Layout 1             | `ad707c4e8dab`  |
| 814    | No documented layout | `ad707c4e8dab`  |
| 805    | Layout 1             | `ad707c4e8dab`  |
| 794    | No documented layout | `ad707c4e8dab`  |
| 787    | No documented layout | `ad707c4e8dab`  |
| 780    | No documented layout | `ad707c4e8dab`  |
| 771    | No documented layout | `ad707c4e8dab`  |
| 760    | No documented layout | `ad707c4e8dab`  |
| 748    | No documented layout | `ad707c4e8dab`  |
| 741    | No documented layout | `ad707c4e8dab`  |
| 736    | No documented layout | `ad707c4e8dab`  |
| 731    | No documented layout | `ad707c4e8dab`  |
| 723    | No documented layout | `ad707c4e8dab`  |
| 711    | No documented layout | `ad707c4e8dab`  |
| 707    | No documented layout | `ad707c4e8dab`  |
| 697    | No documented layout | `ad707c4e8dab`  |
| 689    | No documented layout | `ad707c4e8dab`  |
| 683    | No documented layout | `ad707c4e8dab`  |
| 678    | No documented layout | `ad707c4e8dab`  |
| 670    | No documented layout | `ad707c4e8dab`  |
| 661    | No documented layout | `ad707c4e8dab`  |
| 656    | No documented layout | `ad707c4e8dab`  |
| 652    | No documented layout | `ad707c4e8dab`  |
| 643    | No documented layout | `ad707c4e8dab`  |
| 637    | No documented layout | `ad707c4e8dab`  |
| 630    | No documented layout | `ad707c4e8dab`  |
| 627    | No documented layout | `ad707c4e8dab`  |
| 621    | No documented layout | `ad707c4e8dab`  |
| 617    | No documented layout | `ad707c4e8dab`  |
| 615    | No documented layout | `ad707c4e8dab`  |
| 606    | No documented layout | `ad707c4e8dab`  |
| 599    | No documented layout | `ad707c4e8dab`  |
| 592    | No documented layout | `ad707c4e8dab`  |
| 586    | No documented layout | `ad707c4e8dab`  |
| 577    | No documented layout | `ad707c4e8dab`  |
| 569    | No documented layout | `ad707c4e8dab`  |
| 561    | No documented layout | `ad707c4e8dab`  |
| 554    | No documented layout | `ad707c4e8dab`  |
| 542    | No documented layout | `ad707c4e8dab`  |
| 532    | No documented layout | `ad707c4e8dab`  |
| 531    | No documented layout | `ad707c4e8dab`  |
| 526    | No documented layout | `ad707c4e8dab`  |
| 521    | No documented layout | `ad707c4e8dab`  |
| 517    | No documented layout | `ad707c4e8dab`  |
| 510    | No documented layout | `ad707c4e8dab`  |
| 508    | No documented layout | `ad707c4e8dab`  |
| 504    | No documented layout | `ad707c4e8dab`  |
| 497    | No documented layout | `ad707c4e8dab`  |
| 491    | No documented layout | `ad707c4e8dab`  |
| 485    | No documented layout | `ad707c4e8dab`  |
| 478    | No documented layout | `ad707c4e8dab`  |
| 472    | No documented layout | `ad707c4e8dab`  |
| 466    | No documented layout | `ad707c4e8dab`  |
| 457    | No documented layout | `ad707c4e8dab`  |
| 452    | No documented layout | `ad707c4e8dab`  |
| 449    | No documented layout | `ad707c4e8dab`  |
| 435    | No documented layout | `ad707c4e8dab`  |

<!-- versions:end -->

## Companion Files

None.

All multi-byte values are little-endian.

## Layout 1

### File Layout

The PABR string table layout of `buffsimply.bss` (`_common/pabr_strings.py`)
with no rows. No record structure can be inferred because the files hold no
records.

| Offset              | Type         | Field        | Notes                                              |
| ------------------- | ------------ | ------------ | -------------------------------------------------- |
| `+0x00`             | char[4]      | magic        | ASCII `PABR`                                       |
| `+0x04`             | u32          | count        | Number of records; `0` in every file               |
| `+0x08`             | String Table | string_table | See String Table                                   |
| `string_table+0x00` | u32          | table_start  | Offset of the string table; `0x08` in every file   |
| `string_table+0x04` | u32          | zero         | Always 0                                           |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes                |
| ------- | ------------------ | ------------ | -------------------- |
| `+0x00` | u32                | string_count | `0` in every file    |
| `+0x04` | pstr[string_count] | strings      | Empty                |

## Normal Group Quests

The client Lua on client 3474 reads `normalgroupquest.bss` through four
functions, all behind one switch: `global_contentsoptions.luac` sets
`_ContentsGroup_NormalGroupQuest = ToClient_IsContentsGroupOpen("1684")`,
and contents group `1684` is closed on client 3474
([`contentsgroupoptionstaticstatusmanager.bss`](contentsgroupoptionstaticstatusmanager_bss.md)).
The two quest widgets, `panel_widget_checkedquest.luac` and
`panel_widget_questlist_abyssone.luac`, use them the same way:

| Lua function                                 | Use in the quest widget                                                                                       |
| -------------------------------------------- | ------------------------------------------------------------------------------------------------------------- |
| `ToClient_GetNormalGroupQuestCount(group, quest)` | Quest count of the quest's group; the first recent quest with a count other than `0` becomes the group quest |
| `ToClient_GetNormalGroupQuestIndex(group, quest)` | The quest's position in its group, from `0`; shown as `index + 1` of the count                           |
| `ToClient_GetNormalGroupName(group, quest)`  | The group name in the `LUA_GROUPQUEST_WORDS_TITLE` line (`group_quest_name`, `group_quest_now`, `group_quest_total`) |
| `ToClient_GetGroupQuestInfo(group, quest)`   | On `FromClient_ClearNormalGroupQuestInformation`, the next quest of the group; `(0, 0)` ends the line         |

While a group quest is set, the widget shows the next quest under
`ToClient_GetGroupQuestTitle(group, quest)` as acceptable and hides it again
on `FromClient_AcceptNormalGroupQuestInformation` for that quest.

On client 1784 the source sheet and the struct name agree with that:

- The `New_Group_Quest` sheet of a private server's
  `DataSheet_QuestRecommendationTable.xlsm` on client 1784 has the columns
  `QuestGroupKey`, `GroupName`, `QuestGroup`, `QuestID` and
  `ContentsGroupKey`, the note columns `#~Title` and `#^E_Merge Index`, and
  no rows. The same sheet in its `DataSheets.bexcel` holds the five compiled
  columns and 0 rows, and its compiled `binary/normalgroupquest.bss` is the
  20 bytes above. The loader's file list names the workbook, which also
  holds the sheets `NewQuest_Table`, `MainQuest_Table`,
  `RecommendationQuest_Table` and `RepetitionQuest_Table`.
- The server dump of that build has four load errors for
  `NormalGroupQuestStaticStatus`: quest `(%#, %#)` has no group name, has a
  wrong key, has a wrong `QuestNo(%#, %#)`, and has no data. A row so holds a
  group name and a quest number `(group, quest)`.
- The same dump's list of string sheet names puts `NormalGroupQuestName`
  between `YachtDiceHandRank` and `SeasonPassQuickQuest`, then
  `SiegeBuildKit` and `YachtGameBoardString`. On client 3474 LOC type 105
  holds the Yar! hand names (`Straight Shot`, `Double Trouble`), 108 the
  Conquest War object descriptions and 109 the Yar! mode descriptions, which
  puts `NormalGroupQuestName` at type 106. The English LOC on client 3474 has
  no type 106 entry.

## Notes

- Raw bytes of every file on client 3474, and of every file marked empty on
  clients 1784 and 1485:
  `50 41 42 52 00 00 00 00 00 00 00 00 08 00 00 00 00 00 00 00`.
- The list comes from a scan of every `.bss` under `gamecommondata/binary/`
  on client 3474 for files of at most 40 bytes. The spawn grid files under
  `mapdata_*/spawnplacementfieldgrid/` are left out.
- Three files with these 20 bytes on client 3474 hold records on an older
  client: `cashproductcachedata.bss` (1,509,235 bytes on client 1784,
  1,097.1 KB on client 1485), `charactertrigger.bss` (307 bytes, count 9, on
  clients 1784 and 1485) and `naktype.bss` (empty on client 1784, 455
  bytes and count 4 on client 1485). The handler reads the live empty layout
  and rejects the older files. Their record layouts wait for multi-version
  support. `equipitemchanage.bss`, empty on client 3474 and with 37 rows on
  client 1784, has its own doc:
  [equipitemchanage](equipitemchanage_bss.md).
- Two 20-byte PABR files are not empty tables: `cashproduct_newbieproduct.bss`
  holds `0x18CAD` at `+0x04` and `petfeedcount.bss` holds `10` there, each
  with no row bytes before the string table, so the u32 is a single value.
  They have their own docs,
  [cashproduct_newbieproduct](cashproduct_newbieproduct_bss.md) and
  [petfeedcount](petfeedcount_bss.md).
- Neither Lightstone file is in the client 1784 archive. The 2016 PDB, a
  private server's `DataSheets.bexcel`, `.xlsm` sheets, compiled `binary/`
  folder and server dump on client 1784 hold no table, file, struct or
  loader with `LightStone` in its name. That `ContentsGroupOption` sheet has
  no key between `1795` and `2000`, so contents group `1801` (below) is newer
  than client 1784 too.
- The installed `BlackDesert64.exe` (client 3473) holds neither Lightstone
  file name as ASCII or UTF-16 text, so it does not show the loader or its
  struct.
- The client Lua on client 3473 (3,073 `.luac` files) names neither
  Lightstone file. `global_contentsoptions.luac` sets
  `_ContentsGroup_EnchantLightStone = ToClient_IsContentsGroupOpen("1801")`,
  and no other Lua file reads `_ContentsGroup_EnchantLightStone`. The
  Lightstone bag (`_ContentsGroup_LightStoneBag`, contents group `1815`) and
  the set lookups (`ToClient_getLightStoneSet`, read from
  [`lightstoneset.bss`](lightstoneset_bss.md)) are separate features.
- The 2016 PDB has no `NormalGroupQuest` type.
- calpheonlabs lists `normalgroupquest.bss` with a decoder but no field
  ledger, so it gives no layout to compare.
- One handler class (`EmptyTableHandler`, `_common/empty_table.py`) with the
  PABR reader in `_bss/empty_tables/parser.py` previews every file in
  `_bss/empty_tables/tables.py`. A file that declares a record or a string
  raises an error, so a client that fills one of these tables shows up as a
  parse error and in the tests.
- The zero-count `.dbss` tables have their own doc:
  [empty](../dbss/empty_dbss.md).

## Open Questions

### Record Layout

No client checked has a record in any of these files, so every row layout
is unknown. When a client ships `count > 0`, the file moves to its own doc
and handler, with rows starting at `+0x08` and ending at `table_start`. For
`normalgroupquest.bss` the five compiled `New_Group_Quest` columns are the
lead (`QuestGroupKey`, `GroupName`, `QuestGroup`, `QuestID`,
`ContentsGroupKey`); their types and order in the file are unknown. Whether
the group names come from LOC type 106 keyed by `QuestGroupKey`, as the
group names of the four quest lists of [`newquest.bss`](newquest_bss.md)
come from their own LOC types, is open too.

### Contents Group 1801

The Lua defines `_ContentsGroup_EnchantLightStone` for contents group `1801`
but never reads it. Whether that group gates whatever reads these two tables
is unknown.
