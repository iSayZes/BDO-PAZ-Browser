# Empty BSS Tables Format

## Purpose

PABR `.bss` tables the client ships with no records. Each is 20 bytes: the
`PABR` magic, a record count of `0`, a string table with no strings and the
8-byte PABR trailer. Every file below is that on client 3474. On the two
older clients checked it is the same 20 bytes, not in the archive, or (one
file) a table with records that this doc does not cover:

| File                                  | Client 1784 | Client 1485 |
| ------------------------------------- | ----------- | ----------- |
| `audiorenewal.bss`                    | empty       | empty       |
| `beginnerroadmaplinkurldata.bss`      | absent      | absent      |
| `cashproduct_discountperiodcheck.bss` | empty       | empty       |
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
| 1      | 1950 and later | `beginnerroadmaplinkurldata.bss`      | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `cashproduct_discountperiodcheck.bss` | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `commonskill.bss`                     | 20    | 1 String Table | 4         |
| 1      | 1914 and later | `dropuiurlinfo.bss`                   | 20    | 1 String Table | 4         |
| 1      | 1790 and later | `enchantlightstone.bss`               | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `fishinginfo.bss`                     | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `instancefieldenteroption.bss`        | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `instancefieldmanagement.bss`         | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `itembundle.bss`                      | 20    | 1 String Table | 4         |
| 1      | 1790 and later | `lightstoneenchantgroup.bss`          | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `naktype.bss`                         | 20    | 1 String Table | 4         |
| 1      | 1774 and later | `normalgroupquest.bss`                | 20    | 1 String Table | 4         |
| 1      | 1854 and later | `openuiwhennak.bss`                   | 20    | 1 String Table | 4         |
| 1      | 1327 and later | `preloadpcactioncharacter.bss`        | 20    | 1 String Table | 4         |
| 1      | 1340 and later | `shadowarenalist.bss`                 | 20    | 1 String Table | 4         |
| 1      | 1818 and later | `skillselectuiinfo.bss`               | 20    | 1 String Table | 4         |
| 1      | 805 and later  | `spawngroup.bss`                      | 20    | 1 String Table | 4         |
| 1      | 2151 and later | `tempcashstaticstatus.bss`            | 20    | 1 String Table | 4         |

| Layout | File                                  | Known         | Unknown    |
| ------ | ------------------------------------- | ------------- | ---------- |
| 1      | `audiorenewal.bss`                    | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `beginnerroadmaplinkurldata.bss`      | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `cashproduct_discountperiodcheck.bss` | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `commonskill.bss`                     | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `dropuiurlinfo.bss`                   | 20 B (100.0%) | 0 B (0.0%) |
| 1      | `enchantlightstone.bss`               | 20 B (100.0%) | 0 B (0.0%) |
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
| 3561   | Layout 1             | `5f2a7ee1ea35`  |
| 3537   | Layout 1             | `5f2a7ee1ea35`  |
| 3483   | Layout 1             | `5f2a7ee1ea35`  |
| 3482   | Layout 1             | `5f2a7ee1ea35`  |
| 3474   | Layout 1             | `5f2a7ee1ea35`  |
| 3473   | Layout 1             | `5f2a7ee1ea35`  |
| 3464   | Layout 1             | `5f2a7ee1ea35`  |
| 3458   | Layout 1             | `5f2a7ee1ea35`  |
| 3454   | Layout 1             | `5f2a7ee1ea35`  |
| 3444   | Layout 1             | `5f2a7ee1ea35`  |
| 3435   | Layout 1             | `5f2a7ee1ea35`  |
| 3426   | Layout 1             | `5f2a7ee1ea35`  |
| 3418   | Layout 1             | `5f2a7ee1ea35`  |
| 3412   | Layout 1             | `5f2a7ee1ea35`  |
| 3402   | Layout 1             | `5f2a7ee1ea35`  |
| 3396   | Layout 1             | `5f2a7ee1ea35`  |
| 3387   | Layout 1             | `5f2a7ee1ea35`  |
| 3381   | Layout 1             | `5f2a7ee1ea35`  |
| 3373   | Layout 1             | `5f2a7ee1ea35`  |
| 3364   | Layout 1             | `5f2a7ee1ea35`  |
| 3356   | Layout 1             | `5f2a7ee1ea35`  |
| 3349   | Layout 1             | `5f2a7ee1ea35`  |
| 3342   | Layout 1             | `5f2a7ee1ea35`  |
| 3335   | Layout 1             | `5f2a7ee1ea35`  |
| 3326   | Layout 1             | `5f2a7ee1ea35`  |
| 3321   | Layout 1             | `5f2a7ee1ea35`  |
| 3314   | Layout 1             | `5f2a7ee1ea35`  |
| 3303   | Layout 1             | `5f2a7ee1ea35`  |
| 3302   | Layout 1             | `5f2a7ee1ea35`  |
| 3293   | Layout 1             | `5f2a7ee1ea35`  |
| 3283   | Layout 1             | `5f2a7ee1ea35`  |
| 3275   | Layout 1             | `5f2a7ee1ea35`  |
| 3267   | Layout 1             | `5f2a7ee1ea35`  |
| 3258   | Layout 1             | `5f2a7ee1ea35`  |
| 3251   | Layout 1             | `5f2a7ee1ea35`  |
| 3242   | Layout 1             | `5f2a7ee1ea35`  |
| 3235   | Layout 1             | `5f2a7ee1ea35`  |
| 3229   | Layout 1             | `5f2a7ee1ea35`  |
| 3212   | Layout 1             | `5f2a7ee1ea35`  |
| 3203   | Layout 1             | `5f2a7ee1ea35`  |
| 3193   | Layout 1             | `5f2a7ee1ea35`  |
| 3186   | Layout 1             | `5f2a7ee1ea35`  |
| 3177   | Layout 1             | `5f2a7ee1ea35`  |
| 3169   | Layout 1             | `5f2a7ee1ea35`  |
| 3158   | Layout 1             | `5f2a7ee1ea35`  |
| 3151   | Layout 1             | `5f2a7ee1ea35`  |
| 3144   | Layout 1             | `5f2a7ee1ea35`  |
| 3133   | Layout 1             | `5f2a7ee1ea35`  |
| 3125   | Layout 1             | `5f2a7ee1ea35`  |
| 3118   | Layout 1             | `5f2a7ee1ea35`  |
| 3111   | Layout 1             | `5f2a7ee1ea35`  |
| 3103   | Layout 1             | `5f2a7ee1ea35`  |
| 3095   | Layout 1             | `5f2a7ee1ea35`  |
| 3086   | Layout 1             | `5f2a7ee1ea35`  |
| 3072   | Layout 1             | `5f2a7ee1ea35`  |
| 3062   | Layout 1             | `5f2a7ee1ea35`  |
| 3052   | Layout 1             | `5f2a7ee1ea35`  |
| 3045   | Layout 1             | `5f2a7ee1ea35`  |
| 3037   | Layout 1             | `5f2a7ee1ea35`  |
| 3030   | Layout 1             | `5f2a7ee1ea35`  |
| 3021   | Layout 1             | `5f2a7ee1ea35`  |
| 3012   | Layout 1             | `5f2a7ee1ea35`  |
| 3002   | Layout 1             | `5f2a7ee1ea35`  |
| 2995   | Layout 1             | `5f2a7ee1ea35`  |
| 2987   | Layout 1             | `5f2a7ee1ea35`  |
| 2978   | Layout 1             | `5f2a7ee1ea35`  |
| 2970   | Layout 1             | `5f2a7ee1ea35`  |
| 2959   | Layout 1             | `5f2a7ee1ea35`  |
| 2951   | Layout 1             | `5f2a7ee1ea35`  |
| 2942   | Layout 1             | `5f2a7ee1ea35`  |
| 2935   | Layout 1             | `5f2a7ee1ea35`  |
| 2932   | Layout 1             | `5f2a7ee1ea35`  |
| 2923   | Layout 1             | `5f2a7ee1ea35`  |
| 2919   | Layout 1             | `5f2a7ee1ea35`  |
| 2907   | Layout 1             | `5f2a7ee1ea35`  |
| 2900   | Layout 1             | `5f2a7ee1ea35`  |
| 2891   | Layout 1             | `5f2a7ee1ea35`  |
| 2882   | Layout 1             | `5f2a7ee1ea35`  |
| 2872   | Layout 1             | `5f2a7ee1ea35`  |
| 2863   | Layout 1             | `5f2a7ee1ea35`  |
| 2855   | Layout 1             | `5f2a7ee1ea35`  |
| 2849   | Layout 1             | `5f2a7ee1ea35`  |
| 2844   | Layout 1             | `5f2a7ee1ea35`  |
| 2834   | Layout 1             | `5f2a7ee1ea35`  |
| 2825   | Layout 1             | `5f2a7ee1ea35`  |
| 2819   | Layout 1             | `5f2a7ee1ea35`  |
| 2811   | Layout 1             | `5f2a7ee1ea35`  |
| 2803   | Layout 1             | `5f2a7ee1ea35`  |
| 2794   | Layout 1             | `5f2a7ee1ea35`  |
| 2783   | Layout 1             | `5f2a7ee1ea35`  |
| 2774   | Layout 1             | `5f2a7ee1ea35`  |
| 2765   | Layout 1             | `5f2a7ee1ea35`  |
| 2756   | Layout 1             | `5f2a7ee1ea35`  |
| 2750   | Layout 1             | `5f2a7ee1ea35`  |
| 2743   | Layout 1             | `5f2a7ee1ea35`  |
| 2736   | Layout 1             | `5f2a7ee1ea35`  |
| 2726   | Layout 1             | `5f2a7ee1ea35`  |
| 2717   | Layout 1             | `5f2a7ee1ea35`  |
| 2709   | Layout 1             | `5f2a7ee1ea35`  |
| 2703   | Layout 1             | `5f2a7ee1ea35`  |
| 2695   | Layout 1             | `5f2a7ee1ea35`  |
| 2684   | Layout 1             | `5f2a7ee1ea35`  |
| 2672   | Layout 1             | `5f2a7ee1ea35`  |
| 2665   | Layout 1             | `5f2a7ee1ea35`  |
| 2657   | Layout 1             | `5f2a7ee1ea35`  |
| 2649   | Layout 1             | `5f2a7ee1ea35`  |
| 2644   | Layout 1             | `5f2a7ee1ea35`  |
| 2637   | Layout 1             | `5f2a7ee1ea35`  |
| 2629   | Layout 1             | `5f2a7ee1ea35`  |
| 2619   | Layout 1             | `5f2a7ee1ea35`  |
| 2612   | Layout 1             | `5f2a7ee1ea35`  |
| 2606   | Layout 1             | `5f2a7ee1ea35`  |
| 2602   | Layout 1             | `5f2a7ee1ea35`  |
| 2601   | Layout 1             | `5f2a7ee1ea35`  |
| 2592   | Layout 1             | `5f2a7ee1ea35`  |
| 2583   | Layout 1             | `5f2a7ee1ea35`  |
| 2575   | Layout 1             | `5f2a7ee1ea35`  |
| 2567   | Layout 1             | `5f2a7ee1ea35`  |
| 2560   | Layout 1             | `5f2a7ee1ea35`  |
| 2553   | Layout 1             | `5f2a7ee1ea35`  |
| 2545   | Layout 1             | `5f2a7ee1ea35`  |
| 2538   | Layout 1             | `5f2a7ee1ea35`  |
| 2529   | Layout 1             | `5f2a7ee1ea35`  |
| 2519   | Layout 1             | `5f2a7ee1ea35`  |
| 2513   | Layout 1             | `5f2a7ee1ea35`  |
| 2510   | Layout 1             | `5f2a7ee1ea35`  |
| 2507   | Layout 1             | `5f2a7ee1ea35`  |
| 2503   | Layout 1             | `5f2a7ee1ea35`  |
| 2498   | Layout 1             | `5f2a7ee1ea35`  |
| 2492   | Layout 1             | `5f2a7ee1ea35`  |
| 2487   | Layout 1             | `5f2a7ee1ea35`  |
| 2480   | Layout 1             | `5f2a7ee1ea35`  |
| 2474   | Layout 1             | `5f2a7ee1ea35`  |
| 2468   | Layout 1             | `5f2a7ee1ea35`  |
| 2460   | Layout 1             | `5f2a7ee1ea35`  |
| 2453   | Layout 1             | `5f2a7ee1ea35`  |
| 2444   | Layout 1             | `5f2a7ee1ea35`  |
| 2438   | Layout 1             | `5f2a7ee1ea35`  |
| 2434   | Layout 1             | `5f2a7ee1ea35`  |
| 2429   | Layout 1             | `5f2a7ee1ea35`  |
| 2421   | Layout 1             | `5f2a7ee1ea35`  |
| 2414   | Layout 1             | `5f2a7ee1ea35`  |
| 2407   | Layout 1             | `5f2a7ee1ea35`  |
| 2401   | Layout 1             | `5f2a7ee1ea35`  |
| 2397   | Layout 1             | `5f2a7ee1ea35`  |
| 2393   | Layout 1             | `5f2a7ee1ea35`  |
| 2384   | Layout 1             | `5f2a7ee1ea35`  |
| 2378   | Layout 1             | `5f2a7ee1ea35`  |
| 2372   | Layout 1             | `5f2a7ee1ea35`  |
| 2358   | Layout 1             | `5f2a7ee1ea35`  |
| 2352   | Layout 1             | `5f2a7ee1ea35`  |
| 2347   | Layout 1             | `5f2a7ee1ea35`  |
| 2343   | Layout 1             | `5f2a7ee1ea35`  |
| 2335   | Layout 1             | `5f2a7ee1ea35`  |
| 2327   | Layout 1             | `5f2a7ee1ea35`  |
| 2324   | Layout 1             | `5f2a7ee1ea35`  |
| 2319   | Layout 1             | `5f2a7ee1ea35`  |
| 2313   | Layout 1             | `5f2a7ee1ea35`  |
| 2308   | Layout 1             | `5f2a7ee1ea35`  |
| 2302   | Layout 1             | `5f2a7ee1ea35`  |
| 2295   | Layout 1             | `5f2a7ee1ea35`  |
| 2290   | Layout 1             | `5f2a7ee1ea35`  |
| 2284   | Layout 1             | `5f2a7ee1ea35`  |
| 2276   | Layout 1             | `5f2a7ee1ea35`  |
| 2269   | Layout 1             | `5f2a7ee1ea35`  |
| 2259   | Layout 1             | `5f2a7ee1ea35`  |
| 2250   | Layout 1             | `5f2a7ee1ea35`  |
| 2243   | Layout 1             | `5f2a7ee1ea35`  |
| 2235   | Layout 1             | `5f2a7ee1ea35`  |
| 2229   | Layout 1             | `5f2a7ee1ea35`  |
| 2224   | Layout 1             | `5f2a7ee1ea35`  |
| 2218   | Layout 1             | `5f2a7ee1ea35`  |
| 2215   | Layout 1             | `5f2a7ee1ea35`  |
| 2207   | Layout 1             | `5f2a7ee1ea35`  |
| 2203   | Layout 1             | `5f2a7ee1ea35`  |
| 2196   | Layout 1             | `5f2a7ee1ea35`  |
| 2192   | Layout 1             | `5f2a7ee1ea35`  |
| 2189   | Layout 1             | `5f2a7ee1ea35`  |
| 2183   | Layout 1             | `5f2a7ee1ea35`  |
| 2179   | Layout 1             | `5f2a7ee1ea35`  |
| 2171   | Layout 1             | `5f2a7ee1ea35`  |
| 2163   | Layout 1             | `5f2a7ee1ea35`  |
| 2156   | Layout 1             | `5f2a7ee1ea35`  |
| 2151   | Layout 1             | `5f2a7ee1ea35`  |
| 2147   | Layout 1             | `5f2a7ee1ea35`  |
| 2142   | Layout 1             | `5f2a7ee1ea35`  |
| 2138   | Layout 1             | `5f2a7ee1ea35`  |
| 2134   | Layout 1             | `5f2a7ee1ea35`  |
| 2130   | Layout 1             | `5f2a7ee1ea35`  |
| 2122   | Layout 1             | `5f2a7ee1ea35`  |
| 2107   | Layout 1             | `5f2a7ee1ea35`  |
| 2098   | Layout 1             | `5f2a7ee1ea35`  |
| 2089   | Layout 1             | `5f2a7ee1ea35`  |
| 2081   | Layout 1             | `5f2a7ee1ea35`  |
| 2073   | Layout 1             | `5f2a7ee1ea35`  |
| 2067   | Layout 1             | `5f2a7ee1ea35`  |
| 2063   | Layout 1             | `5f2a7ee1ea35`  |
| 2059   | Layout 1             | `5f2a7ee1ea35`  |
| 2052   | Layout 1             | `5f2a7ee1ea35`  |
| 2044   | Layout 1             | `5f2a7ee1ea35`  |
| 2039   | Layout 1             | `5f2a7ee1ea35`  |
| 2032   | Layout 1             | `5f2a7ee1ea35`  |
| 2025   | Layout 1             | `5f2a7ee1ea35`  |
| 2011   | Layout 1             | `5f2a7ee1ea35`  |
| 2005   | Layout 1             | `5f2a7ee1ea35`  |
| 2000   | Layout 1             | `5f2a7ee1ea35`  |
| 1996   | Layout 1             | `5f2a7ee1ea35`  |
| 1991   | Layout 1             | `5f2a7ee1ea35`  |
| 1985   | Layout 1             | `5f2a7ee1ea35`  |
| 1980   | Layout 1             | `5f2a7ee1ea35`  |
| 1969   | Layout 1             | `5f2a7ee1ea35`  |
| 1964   | Layout 1             | `5f2a7ee1ea35`  |
| 1958   | Layout 1             | `5f2a7ee1ea35`  |
| 1950   | Layout 1             | `5f2a7ee1ea35`  |
| 1945   | Layout 1             | `5f2a7ee1ea35`  |
| 1937   | Layout 1             | `5f2a7ee1ea35`  |
| 1933   | Layout 1             | `5f2a7ee1ea35`  |
| 1927   | Layout 1             | `5f2a7ee1ea35`  |
| 1921   | Layout 1             | `5f2a7ee1ea35`  |
| 1914   | Layout 1             | `5f2a7ee1ea35`  |
| 1908   | Layout 1             | `5f2a7ee1ea35`  |
| 1897   | Layout 1             | `5f2a7ee1ea35`  |
| 1892   | Layout 1             | `5f2a7ee1ea35`  |
| 1886   | Layout 1             | `5f2a7ee1ea35`  |
| 1881   | Layout 1             | `5f2a7ee1ea35`  |
| 1871   | Layout 1             | `5f2a7ee1ea35`  |
| 1866   | Layout 1             | `5f2a7ee1ea35`  |
| 1862   | Layout 1             | `5f2a7ee1ea35`  |
| 1854   | Layout 1             | `5f2a7ee1ea35`  |
| 1846   | Layout 1             | `5f2a7ee1ea35`  |
| 1838   | Layout 1             | `5f2a7ee1ea35`  |
| 1832   | Layout 1             | `5f2a7ee1ea35`  |
| 1826   | Layout 1             | `5f2a7ee1ea35`  |
| 1822   | Layout 1             | `5f2a7ee1ea35`  |
| 1818   | Layout 1             | `5f2a7ee1ea35`  |
| 1804   | Layout 1             | `5f2a7ee1ea35`  |
| 1794   | Layout 1             | `5f2a7ee1ea35`  |
| 1790   | Layout 1             | `5f2a7ee1ea35`  |
| 1784   | Layout 1             | `5f2a7ee1ea35`  |
| 1774   | Layout 1             | `5f2a7ee1ea35`  |
| 1771   | No documented layout | `5f2a7ee1ea35`  |
| 1762   | No documented layout | `5f2a7ee1ea35`  |
| 1759   | No documented layout | `5f2a7ee1ea35`  |
| 1754   | No documented layout | `5f2a7ee1ea35`  |
| 1749   | No documented layout | `5f2a7ee1ea35`  |
| 1743   | No documented layout | `5f2a7ee1ea35`  |
| 1737   | No documented layout | `5f2a7ee1ea35`  |
| 1731   | No documented layout | `5f2a7ee1ea35`  |
| 1725   | No documented layout | `5f2a7ee1ea35`  |
| 1717   | No documented layout | `5f2a7ee1ea35`  |
| 1710   | No documented layout | `5f2a7ee1ea35`  |
| 1704   | No documented layout | `5f2a7ee1ea35`  |
| 1698   | No documented layout | `5f2a7ee1ea35`  |
| 1690   | No documented layout | `5f2a7ee1ea35`  |
| 1685   | No documented layout | `5f2a7ee1ea35`  |
| 1680   | No documented layout | `5f2a7ee1ea35`  |
| 1674   | No documented layout | `5f2a7ee1ea35`  |
| 1668   | No documented layout | `5f2a7ee1ea35`  |
| 1659   | No documented layout | `5f2a7ee1ea35`  |
| 1649   | No documented layout | `5f2a7ee1ea35`  |
| 1642   | No documented layout | `5f2a7ee1ea35`  |
| 1636   | No documented layout | `5f2a7ee1ea35`  |
| 1628   | No documented layout | `5f2a7ee1ea35`  |
| 1622   | No documented layout | `5f2a7ee1ea35`  |
| 1614   | No documented layout | `5f2a7ee1ea35`  |
| 1608   | No documented layout | `5f2a7ee1ea35`  |
| 1602   | No documented layout | `5f2a7ee1ea35`  |
| 1598   | No documented layout | `5f2a7ee1ea35`  |
| 1594   | No documented layout | `5f2a7ee1ea35`  |
| 1590   | No documented layout | `5f2a7ee1ea35`  |
| 1587   | No documented layout | `5f2a7ee1ea35`  |
| 1584   | No documented layout | `5f2a7ee1ea35`  |
| 1579   | No documented layout | `5f2a7ee1ea35`  |
| 1572   | No documented layout | `5f2a7ee1ea35`  |
| 1565   | No documented layout | `5f2a7ee1ea35`  |
| 1559   | No documented layout | `5f2a7ee1ea35`  |
| 1554   | No documented layout | `5f2a7ee1ea35`  |
| 1547   | No documented layout | `5f2a7ee1ea35`  |
| 1537   | No documented layout | `5f2a7ee1ea35`  |
| 1529   | No documented layout | `5f2a7ee1ea35`  |
| 1524   | No documented layout | `5f2a7ee1ea35`  |
| 1519   | No documented layout | `5f2a7ee1ea35`  |
| 1509   | No documented layout | `5f2a7ee1ea35`  |
| 1506   | No documented layout | `5f2a7ee1ea35`  |
| 1504   | No documented layout | `5f2a7ee1ea35`  |
| 1500   | No documented layout | `5f2a7ee1ea35`  |
| 1493   | No documented layout | `5f2a7ee1ea35`  |
| 1489   | No documented layout | `5f2a7ee1ea35`  |
| 1485   | No documented layout | `5f2a7ee1ea35`  |
| 1481   | No documented layout | `5f2a7ee1ea35`  |
| 1474   | No documented layout | `5f2a7ee1ea35`  |
| 1466   | No documented layout | `5f2a7ee1ea35`  |
| 1462   | No documented layout | `5f2a7ee1ea35`  |
| 1459   | No documented layout | `5f2a7ee1ea35`  |
| 1453   | No documented layout | `5f2a7ee1ea35`  |
| 1450   | Layout 1             | `5f2a7ee1ea35`  |
| 1445   | Layout 1             | `5f2a7ee1ea35`  |
| 1439   | Layout 1             | `5f2a7ee1ea35`  |
| 1433   | Layout 1             | `5f2a7ee1ea35`  |
| 1430   | Layout 1             | `5f2a7ee1ea35`  |
| 1426   | Layout 1             | `5f2a7ee1ea35`  |
| 1421   | Layout 1             | `5f2a7ee1ea35`  |
| 1417   | Layout 1             | `5f2a7ee1ea35`  |
| 1416   | Layout 1             | `5f2a7ee1ea35`  |
| 1409   | Layout 1             | `5f2a7ee1ea35`  |
| 1405   | Layout 1             | `5f2a7ee1ea35`  |
| 1401   | Layout 1             | `5f2a7ee1ea35`  |
| 1396   | Layout 1             | `5f2a7ee1ea35`  |
| 1391   | Layout 1             | `5f2a7ee1ea35`  |
| 1390   | Layout 1             | `5f2a7ee1ea35`  |
| 1386   | Layout 1             | `5f2a7ee1ea35`  |
| 1381   | Layout 1             | `5f2a7ee1ea35`  |
| 1379   | Layout 1             | `5f2a7ee1ea35`  |
| 1372   | Layout 1             | `5f2a7ee1ea35`  |
| 1366   | Layout 1             | `5f2a7ee1ea35`  |
| 1364   | Layout 1             | `5f2a7ee1ea35`  |
| 1363   | Layout 1             | `5f2a7ee1ea35`  |
| 1360   | Layout 1             | `5f2a7ee1ea35`  |
| 1358   | Layout 1             | `5f2a7ee1ea35`  |
| 1355   | Layout 1             | `5f2a7ee1ea35`  |
| 1351   | Layout 1             | `5f2a7ee1ea35`  |
| 1348   | Layout 1             | `5f2a7ee1ea35`  |
| 1346   | Layout 1             | `5f2a7ee1ea35`  |
| 1341   | Layout 1             | `5f2a7ee1ea35`  |
| 1340   | Layout 1             | `5f2a7ee1ea35`  |
| 1338   | Layout 1             | `5f2a7ee1ea35`  |
| 1335   | Layout 1             | `5f2a7ee1ea35`  |
| 1333   | Layout 1             | `5f2a7ee1ea35`  |
| 1329   | Layout 1             | `5f2a7ee1ea35`  |
| 1327   | Layout 1             | `5f2a7ee1ea35`  |
| 1324   | No documented layout | `5f2a7ee1ea35`  |
| 1321   | No documented layout | `5f2a7ee1ea35`  |
| 1319   | No documented layout | `5f2a7ee1ea35`  |
| 1318   | No documented layout | `5f2a7ee1ea35`  |
| 1316   | No documented layout | `5f2a7ee1ea35`  |
| 1313   | No documented layout | `5f2a7ee1ea35`  |
| 1311   | No documented layout | `5f2a7ee1ea35`  |
| 1309   | No documented layout | `5f2a7ee1ea35`  |
| 1304   | No documented layout | `5f2a7ee1ea35`  |
| 1292   | No documented layout | `5f2a7ee1ea35`  |
| 1286   | No documented layout | `5f2a7ee1ea35`  |
| 1280   | No documented layout | `5f2a7ee1ea35`  |
| 1276   | No documented layout | `5f2a7ee1ea35`  |
| 1267   | No documented layout | `5f2a7ee1ea35`  |
| 1261   | No documented layout | `5f2a7ee1ea35`  |
| 1256   | No documented layout | `5f2a7ee1ea35`  |
| 1250   | No documented layout | `5f2a7ee1ea35`  |
| 1246   | No documented layout | `5f2a7ee1ea35`  |
| 1239   | No documented layout | `5f2a7ee1ea35`  |
| 1230   | No documented layout | `5f2a7ee1ea35`  |
| 1226   | No documented layout | `5f2a7ee1ea35`  |
| 1220   | No documented layout | `5f2a7ee1ea35`  |
| 1217   | No documented layout | `5f2a7ee1ea35`  |
| 1211   | No documented layout | `5f2a7ee1ea35`  |
| 1210   | No documented layout | `5f2a7ee1ea35`  |
| 1208   | No documented layout | `5f2a7ee1ea35`  |
| 1203   | No documented layout | `5f2a7ee1ea35`  |
| 1197   | No documented layout | `5f2a7ee1ea35`  |
| 1194   | No documented layout | `5f2a7ee1ea35`  |
| 1192   | No documented layout | `5f2a7ee1ea35`  |
| 1187   | No documented layout | `5f2a7ee1ea35`  |
| 1183   | No documented layout | `5f2a7ee1ea35`  |
| 1177   | No documented layout | `5f2a7ee1ea35`  |
| 1173   | No documented layout | `5f2a7ee1ea35`  |
| 1167   | No documented layout | `5f2a7ee1ea35`  |
| 1164   | No documented layout | `5f2a7ee1ea35`  |
| 1156   | No documented layout | `5f2a7ee1ea35`  |
| 1149   | No documented layout | `5f2a7ee1ea35`  |
| 1144   | No documented layout | `5f2a7ee1ea35`  |
| 1137   | No documented layout | `5f2a7ee1ea35`  |
| 1132   | No documented layout | `5f2a7ee1ea35`  |
| 1127   | No documented layout | `5f2a7ee1ea35`  |
| 1122   | No documented layout | `5f2a7ee1ea35`  |
| 1118   | No documented layout | `5f2a7ee1ea35`  |
| 1114   | No documented layout | `5f2a7ee1ea35`  |
| 1109   | No documented layout | `5f2a7ee1ea35`  |
| 1102   | No documented layout | `5f2a7ee1ea35`  |
| 1096   | No documented layout | `5f2a7ee1ea35`  |
| 1088   | No documented layout | `5f2a7ee1ea35`  |
| 1081   | No documented layout | `5f2a7ee1ea35`  |
| 1076   | No documented layout | `5f2a7ee1ea35`  |
| 1069   | No documented layout | `5f2a7ee1ea35`  |
| 1064   | No documented layout | `5f2a7ee1ea35`  |
| 1058   | No documented layout | `5f2a7ee1ea35`  |
| 1051   | No documented layout | `5f2a7ee1ea35`  |
| 1044   | No documented layout | `5f2a7ee1ea35`  |
| 1036   | No documented layout | `5f2a7ee1ea35`  |
| 1026   | No documented layout | `5f2a7ee1ea35`  |
| 1016   | No documented layout | `5f2a7ee1ea35`  |
| 1009   | No documented layout | `5f2a7ee1ea35`  |
| 1005   | No documented layout | `5f2a7ee1ea35`  |
| 1000   | No documented layout | `5f2a7ee1ea35`  |
| 998    | No documented layout | `5f2a7ee1ea35`  |
| 990    | No documented layout | `5f2a7ee1ea35`  |
| 979    | No documented layout | `5f2a7ee1ea35`  |
| 972    | No documented layout | `5f2a7ee1ea35`  |
| 963    | No documented layout | `5f2a7ee1ea35`  |
| 955    | No documented layout | `5f2a7ee1ea35`  |
| 946    | No documented layout | `5f2a7ee1ea35`  |
| 938    | No documented layout | `5f2a7ee1ea35`  |
| 927    | No documented layout | `5f2a7ee1ea35`  |
| 911    | Layout 1             | `5f2a7ee1ea35`  |
| 904    | Layout 1             | `5f2a7ee1ea35`  |
| 899    | Layout 1             | `5f2a7ee1ea35`  |
| 894    | Layout 1             | `5f2a7ee1ea35`  |
| 885    | Layout 1             | `5f2a7ee1ea35`  |
| 879    | Layout 1             | `5f2a7ee1ea35`  |
| 872    | Layout 1             | `5f2a7ee1ea35`  |
| 864    | Layout 1             | `5f2a7ee1ea35`  |
| 855    | Layout 1             | `5f2a7ee1ea35`  |
| 853    | Layout 1             | `5f2a7ee1ea35`  |
| 845    | Layout 1             | `5f2a7ee1ea35`  |
| 837    | Layout 1             | `5f2a7ee1ea35`  |
| 829    | Layout 1             | `5f2a7ee1ea35`  |
| 822    | Layout 1             | `5f2a7ee1ea35`  |
| 814    | Layout 1             | `5f2a7ee1ea35`  |
| 805    | Layout 1             | `5f2a7ee1ea35`  |
| 794    | No documented layout | `5f2a7ee1ea35`  |
| 787    | No documented layout | `5f2a7ee1ea35`  |
| 780    | No documented layout | `5f2a7ee1ea35`  |
| 771    | No documented layout | `5f2a7ee1ea35`  |
| 760    | No documented layout | `5f2a7ee1ea35`  |
| 748    | No documented layout | `5f2a7ee1ea35`  |
| 741    | No documented layout | `5f2a7ee1ea35`  |
| 736    | No documented layout | `5f2a7ee1ea35`  |
| 731    | No documented layout | `5f2a7ee1ea35`  |
| 723    | No documented layout | `5f2a7ee1ea35`  |
| 711    | No documented layout | `5f2a7ee1ea35`  |
| 707    | No documented layout | `5f2a7ee1ea35`  |
| 697    | No documented layout | `5f2a7ee1ea35`  |
| 689    | No documented layout | `5f2a7ee1ea35`  |
| 683    | No documented layout | `5f2a7ee1ea35`  |
| 678    | No documented layout | `5f2a7ee1ea35`  |
| 670    | No documented layout | `5f2a7ee1ea35`  |
| 661    | No documented layout | `5f2a7ee1ea35`  |
| 656    | No documented layout | `5f2a7ee1ea35`  |
| 652    | No documented layout | `5f2a7ee1ea35`  |
| 643    | No documented layout | `5f2a7ee1ea35`  |
| 637    | No documented layout | `5f2a7ee1ea35`  |
| 630    | No documented layout | `5f2a7ee1ea35`  |
| 627    | No documented layout | `5f2a7ee1ea35`  |
| 621    | No documented layout | `5f2a7ee1ea35`  |
| 617    | No documented layout | `5f2a7ee1ea35`  |
| 615    | No documented layout | `5f2a7ee1ea35`  |
| 606    | No documented layout | `5f2a7ee1ea35`  |
| 599    | No documented layout | `5f2a7ee1ea35`  |
| 592    | No documented layout | `5f2a7ee1ea35`  |
| 586    | No documented layout | `5f2a7ee1ea35`  |
| 577    | No documented layout | `5f2a7ee1ea35`  |
| 569    | No documented layout | `5f2a7ee1ea35`  |
| 561    | No documented layout | `5f2a7ee1ea35`  |
| 554    | No documented layout | `5f2a7ee1ea35`  |
| 542    | No documented layout | `5f2a7ee1ea35`  |
| 532    | No documented layout | `5f2a7ee1ea35`  |
| 531    | No documented layout | `5f2a7ee1ea35`  |
| 526    | No documented layout | `5f2a7ee1ea35`  |
| 521    | No documented layout | `5f2a7ee1ea35`  |
| 517    | No documented layout | `5f2a7ee1ea35`  |
| 510    | No documented layout | `5f2a7ee1ea35`  |
| 508    | No documented layout | `5f2a7ee1ea35`  |
| 504    | No documented layout | `5f2a7ee1ea35`  |
| 497    | No documented layout | `5f2a7ee1ea35`  |
| 491    | No documented layout | `5f2a7ee1ea35`  |
| 485    | No documented layout | `5f2a7ee1ea35`  |
| 478    | No documented layout | `5f2a7ee1ea35`  |
| 472    | No documented layout | `5f2a7ee1ea35`  |
| 466    | No documented layout | `5f2a7ee1ea35`  |
| 457    | No documented layout | `5f2a7ee1ea35`  |
| 452    | No documented layout | `5f2a7ee1ea35`  |
| 449    | No documented layout | `5f2a7ee1ea35`  |
| 435    | No documented layout | `5f2a7ee1ea35`  |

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
- `naktype.bss` has these 20 bytes on client 3474 and holds records on an
  older client (empty on client 1784, 455 bytes and count 4 on client
  1485). The handler reads the live empty layout and rejects the older
  file. Its record layout waits for multi-version support. Three more,
  empty on client 3474 and with rows on client 1784, have their own docs:
  [cashproductcachedata](cashproductcachedata_bss.md) (11,517 rows),
  [equipitemchanage](equipitemchanage_bss.md) (37 rows) and
  [charactertrigger](charactertrigger_bss.md) (9 rows).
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
