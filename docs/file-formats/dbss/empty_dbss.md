# Empty DBSS Tables Format

## Purpose

DBSS tables the client ships with no records. Each file below is a u32 count
of `0` and nothing else on clients 1784 to 3473. `chinaspawnoption.dbss` and
its offset file hold records on clients 1355 to 1771:

| Main file               | Offset companion              |
| ----------------------- | ----------------------------- |
| `alchemystatus.dbss`    | `alchemystatusoffset.dbss`    |
| `buffcondition.dbss`    | `buffconditionoffset.dbss`    |
| `cashforui.dbss`        | `cashforuioffset.dbss`        |
| `chinaspawnoption.dbss` | `chinaspawnoptionoffset.dbss` |
| `grenadedata.dbss`      | `grenadedataoffset.dbss`      |
| `installation.dbss`     | `installationoffset.dbss`     |
| `petmarketsetting.dbss` | `petmarketsettingoffset.dbss` |
| `petset.dbss`           | `petsetoffset.dbss`           |
| `servantcategory.dbss`  | `servantcategoryoffset.dbss`  |
| `worldquest.dbss`       | `worldquestoffset.dbss`       |

`worldquestoffset.dbss` ships on clients 1598 to 2059. From client 2063 on
`worldquest.dbss` has no offset companion.

The files below are on older clients only, all with a count of `0`:

| Main file                             | Offset companion                            | Clients      |
| ------------------------------------- | ------------------------------------------- | ------------ |
| `growstep.dbss`                       | `growstepoffset.dbss`                       | 1276 to 2545 |
| `itemhiddengroup.dbss`                | `itemhiddengroupoffset.dbss`                | 1246 to 2545 |
| `itemrandomoption.dbss`               | `itemrandomoptionoffset.dbss`               | 1286 to 1991 |
| `itemrandomoptionmapping.dbss`        | `itemrandomoptionmappingoffset.dbss`        | 1286 to 1991 |
| `itemrandomoptiontype.dbss`           | `itemrandomoptiontypeoffset.dbss`           | 1286 to 1991 |
| `lottery.dbss`                        | `lotteryoffset.dbss`                        | 1280 to 2545 |
| `mission.dbss`                        | `missionoffset.dbss`                        | 1286 to 2513 |
| `shadowarenabot.dbss`                 | `shadowarenabotoffset.dbss`                 | 1338 to 2545 |
| `shadowarenabuffdisplay.dbss`         | `shadowarenabuffdisplayoffset.dbss`         | 1267 to 2538 |
| `shadowarenabufftooltip.dbss`         | `shadowarenabufftooltipoffset.dbss`         | 1519 to 2538 |
| `shadowarenacharacterspawntimer.dbss` | `shadowarenacharacterspawntimeroffset.dbss` | 1519 to 2538 |
| `shadowarenacustom.dbss`              | `shadowarenacustomoffset.dbss`              | 1366 to 2538 |
| `shadowarenaitemcombination.dbss`     | `shadowarenaitemcombinationoffset.dbss`     | 1261 to 2538 |
| `shadowarenaitemcompose.dbss`         | `shadowarenaitemcomposeoffset.dbss`         | 1594 to 2538 |
| `shadowarenaitemdecompose.dbss`       | `shadowarenaitemdecomposeoffset.dbss`       | 1594 to 2538 |
| `shadowarenakillbuffdisplay.dbss`     | `shadowarenakillbuffdisplayoffset.dbss`     | 1519 to 2538 |
| `shadowarenalootitemtooltip.dbss`     | `shadowarenalootitemtooltipoffset.dbss`     | 1519 to 2538 |
| `shadowarenamapcategory.dbss`         | `shadowarenamapcategoryoffset.dbss`         | 1519 to 2538 |
| `shadowarenamapcharactertype.dbss`    | `shadowarenamapcharactertypeoffset.dbss`    | 1519 to 2538 |
| `shadowarenamodeoption.dbss`          | `shadowarenamodeoptionoffset.dbss`          | 1379 to 2538 |
| `shadowarenaoccupy.dbss`              | `shadowarenaoccupyoffset.dbss`              | 1519 to 2923 |
| `shadowarenaoccupysuccesstype.dbss`   | `shadowarenaoccupysuccesstypeoffset.dbss`   | 1519 to 2923 |
| `shadowarenaonoffuilink.dbss`         | `shadowarenaonoffuilinkoffset.dbss`         | 1554 to 2538 |
| `shadowarenapartybuffcounting.dbss`   | `shadowarenapartybuffcountingoffset.dbss`   | 1453 to 2538 |
| `shadowarenarewardrate.dbss`          | `shadowarenarewardrateoffset.dbss`          | 1363 to 2538 |
| `shadowarenaselectskinlist.dbss`      | `shadowarenaselectskinlistoffset.dbss`      | 1462 to 2538 |
| `shadowarenashowguide.dbss`           | `shadowarenashowguideoffset.dbss`           | 1554 to 2538 |
| `shadowarenasimpleguide.dbss`         | `shadowarenasimpleguideoffset.dbss`         | 1466 to 2538 |
| `shadowarenasummoninfo.dbss`          | none                                        | 1784 to 2538 |
| `shadowarenatutorialflow.dbss`        | `shadowarenatutorialflowoffset.dbss`        | 1405 to 2538 |
| `shadowarenatutorialflowtype.dbss`    | `shadowarenatutorialflowtypeoffset.dbss`    | 1462 to 2538 |
| `vendor.dbss`                         | `vendoroffset.dbss`                         | 1280 to 2545 |

`shadowarenatutorialflow.dbss` has up to four counts, see its structure
below.

`itemcouponreward.dbss` has no rows either, but a row count per coupon type. See
[itemcouponreward](itemcouponreward_dbss.md).

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                                        | Bytes | Records      | Row bytes |
| ------ | -------------- | ------------------------------------------- | ----- | ------------ | --------- |
| 1      | 1256 and later | `alchemystatus.dbss`                        | 4     | -            | -         |
| 1      | 1256 and later | `alchemystatusoffset.dbss`                  | 4     | -            | -         |
| 1      | 1239 and later | `buffcondition.dbss`                        | 4     | -            | -         |
| 1      | 1239 and later | `buffconditionoffset.dbss`                  | 4     | -            | -         |
| 1      | 1286 and later | `cashforui.dbss`                            | 4     | -            | -         |
| 1      | 1286 and later | `cashforuioffset.dbss`                      | 4     | -            | -         |
| 1      | 1346 and later | `chinaspawnoption.dbss`                     | 4     | -            | -         |
| 1      | 1346 and later | `chinaspawnoptionoffset.dbss`               | 4     | -            | -         |
| 1      | 1267 and later | `grenadedata.dbss`                          | 4     | -            | -         |
| 1      | 1267 and later | `grenadedataoffset.dbss`                    | 4     | -            | -         |
| 1      | 1276 and later | `growstep.dbss`                             | 4     | -            | -         |
| 1      | 1276 and later | `growstepoffset.dbss`                       | 4     | -            | -         |
| 1      | 1267 and later | `installation.dbss`                         | 4     | -            | -         |
| 1      | 1267 and later | `installationoffset.dbss`                   | 4     | -            | -         |
| 1      | 1246 and later | `itemhiddengroup.dbss`                      | 4     | -            | -         |
| 1      | 1246 and later | `itemhiddengroupoffset.dbss`                | 4     | -            | -         |
| 1      | 1286 and later | `itemrandomoption.dbss`                     | 4     | -            | -         |
| 1      | 1286 and later | `itemrandomoptionmapping.dbss`              | 4     | -            | -         |
| 1      | 1286 and later | `itemrandomoptionmappingoffset.dbss`        | 4     | -            | -         |
| 1      | 1286 and later | `itemrandomoptionoffset.dbss`               | 4     | -            | -         |
| 1      | 1286 and later | `itemrandomoptiontype.dbss`                 | 4     | -            | -         |
| 1      | 1286 and later | `itemrandomoptiontypeoffset.dbss`           | 4     | -            | -         |
| 1      | 1280 and later | `lottery.dbss`                              | 4     | -            | -         |
| 1      | 1280 and later | `lotteryoffset.dbss`                        | 4     | -            | -         |
| 1      | 1286 and later | `mission.dbss`                              | 4     | -            | -         |
| 1      | 1286 and later | `missionoffset.dbss`                        | 4     | -            | -         |
| 1      | 1261 and later | `petmarketsetting.dbss`                     | 4     | -            | -         |
| 1      | 1261 and later | `petmarketsettingoffset.dbss`               | 4     | -            | -         |
| 1      | 1313 and later | `petset.dbss`                               | 4     | -            | -         |
| 1      | 1313 and later | `petsetoffset.dbss`                         | 4     | -            | -         |
| 1      | 1774 and later | `servantcategory.dbss`                      | 4     | -            | -         |
| 1      | 1774 and later | `servantcategoryoffset.dbss`                | 4     | -            | -         |
| 1      | 1338 and later | `shadowarenabot.dbss`                       | 4     | -            | -         |
| 1      | 1338 and later | `shadowarenabotoffset.dbss`                 | 4     | -            | -         |
| 1      | 1267 and later | `shadowarenabuffdisplay.dbss`               | 4     | -            | -         |
| 1      | 1267 and later | `shadowarenabuffdisplayoffset.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenabufftooltip.dbss`               | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenabufftooltipoffset.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenacharacterspawntimer.dbss`       | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenacharacterspawntimeroffset.dbss` | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenacustom.dbss`                    | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenacustomoffset.dbss`              | 4     | -            | -         |
| 1      | 1261 and later | `shadowarenaitemcombination.dbss`           | 4     | -            | -         |
| 1      | 1261 and later | `shadowarenaitemcombinationoffset.dbss`     | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaitemcompose.dbss`               | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaitemcomposeoffset.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaitemdecompose.dbss`             | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaitemdecomposeoffset.dbss`       | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenakillbuffdisplay.dbss`           | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenakillbuffdisplayoffset.dbss`     | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenalootitemtooltip.dbss`           | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenalootitemtooltipoffset.dbss`     | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenamapcategory.dbss`               | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenamapcategoryoffset.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenamapcharactertype.dbss`          | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenamapcharactertypeoffset.dbss`    | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenamodeoption.dbss`                | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenamodeoptionoffset.dbss`          | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaoccupy.dbss`                    | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaoccupyoffset.dbss`              | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaoccupysuccesstype.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaoccupysuccesstypeoffset.dbss`   | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaonoffuilink.dbss`               | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaonoffuilinkoffset.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenapartybuffcounting.dbss`         | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenapartybuffcountingoffset.dbss`   | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenarewardrate.dbss`                | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenarewardrateoffset.dbss`          | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaselectskinlist.dbss`            | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenaselectskinlistoffset.dbss`      | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenashowguide.dbss`                 | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenashowguideoffset.dbss`           | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenasimpleguide.dbss`               | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenasimpleguideoffset.dbss`         | 4     | -            | -         |
| 1      | 1784 and later | `shadowarenasummoninfo.dbss`                | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenatutorialflow.dbss`              | 16    | 4 List Count | 4         |
| 1      | 1774 and later | `shadowarenatutorialflowoffset.dbss`        | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenatutorialflowtype.dbss`          | 4     | -            | -         |
| 1      | 1774 and later | `shadowarenatutorialflowtypeoffset.dbss`    | 4     | -            | -         |
| 1      | 1280 and later | `vendor.dbss`                               | 4     | -            | -         |
| 1      | 1280 and later | `vendoroffset.dbss`                         | 4     | -            | -         |
| 1      | 1774 and later | `worldquest.dbss`                           | 4     | -            | -         |
| 1      | 1774 and later | `worldquestoffset.dbss`                     | 4     | -            | -         |

| Layout | File                                        | Known         | Unknown    |
| ------ | ------------------------------------------- | ------------- | ---------- |
| 1      | `alchemystatus.dbss`                        | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `alchemystatusoffset.dbss`                  | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `buffcondition.dbss`                        | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `buffconditionoffset.dbss`                  | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `cashforui.dbss`                            | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `cashforuioffset.dbss`                      | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `chinaspawnoption.dbss`                     | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `chinaspawnoptionoffset.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `grenadedata.dbss`                          | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `grenadedataoffset.dbss`                    | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `growstep.dbss`                             | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `growstepoffset.dbss`                       | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `installation.dbss`                         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `installationoffset.dbss`                   | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemhiddengroup.dbss`                      | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemhiddengroupoffset.dbss`                | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemrandomoption.dbss`                     | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemrandomoptionmapping.dbss`              | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemrandomoptionmappingoffset.dbss`        | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemrandomoptionoffset.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemrandomoptiontype.dbss`                 | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `itemrandomoptiontypeoffset.dbss`           | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `lottery.dbss`                              | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `lotteryoffset.dbss`                        | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `mission.dbss`                              | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `missionoffset.dbss`                        | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `petmarketsetting.dbss`                     | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `petmarketsettingoffset.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `petset.dbss`                               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `petsetoffset.dbss`                         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `servantcategory.dbss`                      | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `servantcategoryoffset.dbss`                | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenabot.dbss`                       | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenabotoffset.dbss`                 | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenabuffdisplay.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenabuffdisplayoffset.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenabufftooltip.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenabufftooltipoffset.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenacharacterspawntimer.dbss`       | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenacharacterspawntimeroffset.dbss` | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenacustom.dbss`                    | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenacustomoffset.dbss`              | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaitemcombination.dbss`           | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaitemcombinationoffset.dbss`     | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaitemcompose.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaitemcomposeoffset.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaitemdecompose.dbss`             | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaitemdecomposeoffset.dbss`       | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenakillbuffdisplay.dbss`           | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenakillbuffdisplayoffset.dbss`     | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenalootitemtooltip.dbss`           | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenalootitemtooltipoffset.dbss`     | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenamapcategory.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenamapcategoryoffset.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenamapcharactertype.dbss`          | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenamapcharactertypeoffset.dbss`    | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenamodeoption.dbss`                | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenamodeoptionoffset.dbss`          | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaoccupy.dbss`                    | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaoccupyoffset.dbss`              | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaoccupysuccesstype.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaoccupysuccesstypeoffset.dbss`   | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaonoffuilink.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaonoffuilinkoffset.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenapartybuffcounting.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenapartybuffcountingoffset.dbss`   | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenarewardrate.dbss`                | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenarewardrateoffset.dbss`          | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaselectskinlist.dbss`            | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenaselectskinlistoffset.dbss`      | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenashowguide.dbss`                 | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenashowguideoffset.dbss`           | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenasimpleguide.dbss`               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenasimpleguideoffset.dbss`         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenasummoninfo.dbss`                | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenatutorialflow.dbss`              | 16 B (100.0%) | 0 B (0.0%) |
| 1      | `shadowarenatutorialflowoffset.dbss`        | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenatutorialflowtype.dbss`          | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `shadowarenatutorialflowtypeoffset.dbss`    | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `vendor.dbss`                               | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `vendoroffset.dbss`                         | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `worldquest.dbss`                           | 4 B (100.0%)  | 0 B (0.0%) |
| 1      | `worldquestoffset.dbss`                     | 4 B (100.0%)  | 0 B (0.0%) |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3569   | Layout 1             | `61d784fd3426`  |
| 3561   | Layout 1             | `61d784fd3426`  |
| 3537   | Layout 1             | `61d784fd3426`  |
| 3483   | Layout 1             | `61d784fd3426`  |
| 3482   | Layout 1             | `61d784fd3426`  |
| 3474   | Layout 1             | `61d784fd3426`  |
| 3473   | Layout 1             | `61d784fd3426`  |
| 3464   | Layout 1             | `61d784fd3426`  |
| 3458   | Layout 1             | `61d784fd3426`  |
| 3454   | Layout 1             | `61d784fd3426`  |
| 3444   | Layout 1             | `61d784fd3426`  |
| 3435   | Layout 1             | `61d784fd3426`  |
| 3426   | Layout 1             | `61d784fd3426`  |
| 3418   | Layout 1             | `61d784fd3426`  |
| 3412   | Layout 1             | `61d784fd3426`  |
| 3402   | Layout 1             | `61d784fd3426`  |
| 3396   | Layout 1             | `61d784fd3426`  |
| 3387   | Layout 1             | `61d784fd3426`  |
| 3381   | Layout 1             | `61d784fd3426`  |
| 3373   | Layout 1             | `61d784fd3426`  |
| 3364   | Layout 1             | `61d784fd3426`  |
| 3356   | Layout 1             | `61d784fd3426`  |
| 3349   | Layout 1             | `61d784fd3426`  |
| 3342   | Layout 1             | `61d784fd3426`  |
| 3335   | Layout 1             | `61d784fd3426`  |
| 3326   | Layout 1             | `61d784fd3426`  |
| 3321   | Layout 1             | `61d784fd3426`  |
| 3314   | Layout 1             | `61d784fd3426`  |
| 3303   | Layout 1             | `61d784fd3426`  |
| 3302   | Layout 1             | `61d784fd3426`  |
| 3293   | Layout 1             | `61d784fd3426`  |
| 3283   | Layout 1             | `61d784fd3426`  |
| 3275   | Layout 1             | `61d784fd3426`  |
| 3267   | Layout 1             | `61d784fd3426`  |
| 3258   | Layout 1             | `61d784fd3426`  |
| 3251   | Layout 1             | `61d784fd3426`  |
| 3242   | Layout 1             | `61d784fd3426`  |
| 3235   | Layout 1             | `61d784fd3426`  |
| 3229   | Layout 1             | `61d784fd3426`  |
| 3212   | Layout 1             | `61d784fd3426`  |
| 3203   | Layout 1             | `61d784fd3426`  |
| 3193   | Layout 1             | `61d784fd3426`  |
| 3186   | Layout 1             | `61d784fd3426`  |
| 3177   | Layout 1             | `61d784fd3426`  |
| 3169   | Layout 1             | `61d784fd3426`  |
| 3158   | Layout 1             | `61d784fd3426`  |
| 3151   | Layout 1             | `61d784fd3426`  |
| 3144   | Layout 1             | `61d784fd3426`  |
| 3133   | Layout 1             | `61d784fd3426`  |
| 3125   | Layout 1             | `61d784fd3426`  |
| 3118   | Layout 1             | `61d784fd3426`  |
| 3111   | Layout 1             | `61d784fd3426`  |
| 3103   | Layout 1             | `61d784fd3426`  |
| 3095   | Layout 1             | `61d784fd3426`  |
| 3086   | Layout 1             | `61d784fd3426`  |
| 3072   | Layout 1             | `61d784fd3426`  |
| 3062   | Layout 1             | `61d784fd3426`  |
| 3052   | Layout 1             | `61d784fd3426`  |
| 3045   | Layout 1             | `61d784fd3426`  |
| 3037   | Layout 1             | `61d784fd3426`  |
| 3030   | Layout 1             | `61d784fd3426`  |
| 3021   | Layout 1             | `61d784fd3426`  |
| 3012   | Layout 1             | `61d784fd3426`  |
| 3002   | Layout 1             | `61d784fd3426`  |
| 2995   | Layout 1             | `61d784fd3426`  |
| 2987   | Layout 1             | `61d784fd3426`  |
| 2978   | Layout 1             | `61d784fd3426`  |
| 2970   | Layout 1             | `61d784fd3426`  |
| 2959   | Layout 1             | `61d784fd3426`  |
| 2951   | Layout 1             | `61d784fd3426`  |
| 2942   | Layout 1             | `61d784fd3426`  |
| 2935   | Layout 1             | `61d784fd3426`  |
| 2932   | Layout 1             | `61d784fd3426`  |
| 2923   | Layout 1             | `61d784fd3426`  |
| 2919   | Layout 1             | `61d784fd3426`  |
| 2907   | Layout 1             | `61d784fd3426`  |
| 2900   | Layout 1             | `61d784fd3426`  |
| 2891   | Layout 1             | `61d784fd3426`  |
| 2882   | Layout 1             | `61d784fd3426`  |
| 2872   | Layout 1             | `61d784fd3426`  |
| 2863   | Layout 1             | `61d784fd3426`  |
| 2855   | Layout 1             | `61d784fd3426`  |
| 2849   | Layout 1             | `61d784fd3426`  |
| 2844   | Layout 1             | `61d784fd3426`  |
| 2834   | Layout 1             | `61d784fd3426`  |
| 2825   | Layout 1             | `61d784fd3426`  |
| 2819   | Layout 1             | `61d784fd3426`  |
| 2811   | Layout 1             | `61d784fd3426`  |
| 2803   | Layout 1             | `61d784fd3426`  |
| 2794   | Layout 1             | `61d784fd3426`  |
| 2783   | Layout 1             | `61d784fd3426`  |
| 2774   | Layout 1             | `61d784fd3426`  |
| 2765   | Layout 1             | `61d784fd3426`  |
| 2756   | Layout 1             | `61d784fd3426`  |
| 2750   | Layout 1             | `61d784fd3426`  |
| 2743   | Layout 1             | `61d784fd3426`  |
| 2736   | Layout 1             | `61d784fd3426`  |
| 2726   | Layout 1             | `61d784fd3426`  |
| 2717   | Layout 1             | `61d784fd3426`  |
| 2709   | Layout 1             | `61d784fd3426`  |
| 2703   | Layout 1             | `61d784fd3426`  |
| 2695   | Layout 1             | `61d784fd3426`  |
| 2684   | Layout 1             | `61d784fd3426`  |
| 2672   | Layout 1             | `61d784fd3426`  |
| 2665   | Layout 1             | `61d784fd3426`  |
| 2657   | Layout 1             | `61d784fd3426`  |
| 2649   | Layout 1             | `61d784fd3426`  |
| 2644   | Layout 1             | `61d784fd3426`  |
| 2637   | Layout 1             | `61d784fd3426`  |
| 2629   | Layout 1             | `61d784fd3426`  |
| 2619   | Layout 1             | `61d784fd3426`  |
| 2612   | Layout 1             | `61d784fd3426`  |
| 2606   | Layout 1             | `61d784fd3426`  |
| 2602   | Layout 1             | `61d784fd3426`  |
| 2601   | Layout 1             | `61d784fd3426`  |
| 2592   | Layout 1             | `61d784fd3426`  |
| 2583   | Layout 1             | `61d784fd3426`  |
| 2575   | Layout 1             | `61d784fd3426`  |
| 2567   | Layout 1             | `61d784fd3426`  |
| 2560   | Layout 1             | `61d784fd3426`  |
| 2553   | Layout 1             | `61d784fd3426`  |
| 2545   | Layout 1             | `61d784fd3426`  |
| 2538   | Layout 1             | `61d784fd3426`  |
| 2529   | Layout 1             | `61d784fd3426`  |
| 2519   | Layout 1             | `61d784fd3426`  |
| 2513   | Layout 1             | `61d784fd3426`  |
| 2510   | Layout 1             | `61d784fd3426`  |
| 2507   | Layout 1             | `61d784fd3426`  |
| 2503   | Layout 1             | `61d784fd3426`  |
| 2498   | Layout 1             | `61d784fd3426`  |
| 2492   | Layout 1             | `61d784fd3426`  |
| 2487   | Layout 1             | `61d784fd3426`  |
| 2480   | Layout 1             | `61d784fd3426`  |
| 2474   | Layout 1             | `61d784fd3426`  |
| 2468   | Layout 1             | `61d784fd3426`  |
| 2460   | Layout 1             | `61d784fd3426`  |
| 2453   | Layout 1             | `61d784fd3426`  |
| 2444   | Layout 1             | `61d784fd3426`  |
| 2438   | Layout 1             | `61d784fd3426`  |
| 2434   | Layout 1             | `61d784fd3426`  |
| 2429   | Layout 1             | `61d784fd3426`  |
| 2421   | Layout 1             | `61d784fd3426`  |
| 2414   | Layout 1             | `61d784fd3426`  |
| 2407   | Layout 1             | `61d784fd3426`  |
| 2401   | Layout 1             | `61d784fd3426`  |
| 2397   | Layout 1             | `61d784fd3426`  |
| 2393   | Layout 1             | `61d784fd3426`  |
| 2384   | Layout 1             | `61d784fd3426`  |
| 2378   | Layout 1             | `61d784fd3426`  |
| 2372   | Layout 1             | `61d784fd3426`  |
| 2358   | Layout 1             | `61d784fd3426`  |
| 2352   | Layout 1             | `61d784fd3426`  |
| 2347   | Layout 1             | `61d784fd3426`  |
| 2343   | Layout 1             | `61d784fd3426`  |
| 2335   | Layout 1             | `61d784fd3426`  |
| 2327   | Layout 1             | `61d784fd3426`  |
| 2324   | Layout 1             | `61d784fd3426`  |
| 2319   | Layout 1             | `61d784fd3426`  |
| 2313   | Layout 1             | `61d784fd3426`  |
| 2308   | Layout 1             | `61d784fd3426`  |
| 2302   | Layout 1             | `61d784fd3426`  |
| 2295   | Layout 1             | `61d784fd3426`  |
| 2290   | Layout 1             | `61d784fd3426`  |
| 2284   | Layout 1             | `61d784fd3426`  |
| 2276   | Layout 1             | `61d784fd3426`  |
| 2269   | Layout 1             | `61d784fd3426`  |
| 2259   | Layout 1             | `61d784fd3426`  |
| 2250   | Layout 1             | `61d784fd3426`  |
| 2243   | Layout 1             | `61d784fd3426`  |
| 2235   | Layout 1             | `61d784fd3426`  |
| 2229   | Layout 1             | `61d784fd3426`  |
| 2224   | Layout 1             | `61d784fd3426`  |
| 2218   | Layout 1             | `61d784fd3426`  |
| 2215   | Layout 1             | `61d784fd3426`  |
| 2207   | Layout 1             | `61d784fd3426`  |
| 2203   | Layout 1             | `61d784fd3426`  |
| 2196   | Layout 1             | `61d784fd3426`  |
| 2192   | Layout 1             | `61d784fd3426`  |
| 2189   | Layout 1             | `61d784fd3426`  |
| 2183   | Layout 1             | `61d784fd3426`  |
| 2179   | Layout 1             | `61d784fd3426`  |
| 2171   | Layout 1             | `61d784fd3426`  |
| 2163   | Layout 1             | `61d784fd3426`  |
| 2156   | Layout 1             | `61d784fd3426`  |
| 2151   | Layout 1             | `61d784fd3426`  |
| 2147   | Layout 1             | `61d784fd3426`  |
| 2142   | Layout 1             | `61d784fd3426`  |
| 2138   | Layout 1             | `61d784fd3426`  |
| 2134   | Layout 1             | `61d784fd3426`  |
| 2130   | Layout 1             | `61d784fd3426`  |
| 2122   | Layout 1             | `61d784fd3426`  |
| 2107   | Layout 1             | `61d784fd3426`  |
| 2098   | Layout 1             | `61d784fd3426`  |
| 2089   | Layout 1             | `61d784fd3426`  |
| 2081   | Layout 1             | `61d784fd3426`  |
| 2073   | Layout 1             | `61d784fd3426`  |
| 2067   | Layout 1             | `61d784fd3426`  |
| 2063   | Layout 1             | `61d784fd3426`  |
| 2059   | Layout 1             | `61d784fd3426`  |
| 2052   | Layout 1             | `61d784fd3426`  |
| 2044   | Layout 1             | `61d784fd3426`  |
| 2039   | Layout 1             | `61d784fd3426`  |
| 2032   | Layout 1             | `61d784fd3426`  |
| 2025   | Layout 1             | `61d784fd3426`  |
| 2011   | Layout 1             | `61d784fd3426`  |
| 2005   | Layout 1             | `61d784fd3426`  |
| 2000   | Layout 1             | `61d784fd3426`  |
| 1996   | Layout 1             | `61d784fd3426`  |
| 1991   | Layout 1             | `61d784fd3426`  |
| 1985   | Layout 1             | `61d784fd3426`  |
| 1980   | Layout 1             | `61d784fd3426`  |
| 1969   | Layout 1             | `61d784fd3426`  |
| 1964   | Layout 1             | `61d784fd3426`  |
| 1958   | Layout 1             | `61d784fd3426`  |
| 1950   | Layout 1             | `61d784fd3426`  |
| 1945   | Layout 1             | `61d784fd3426`  |
| 1937   | Layout 1             | `61d784fd3426`  |
| 1933   | Layout 1             | `61d784fd3426`  |
| 1927   | Layout 1             | `61d784fd3426`  |
| 1921   | Layout 1             | `61d784fd3426`  |
| 1914   | Layout 1             | `61d784fd3426`  |
| 1908   | Layout 1             | `61d784fd3426`  |
| 1897   | Layout 1             | `61d784fd3426`  |
| 1892   | Layout 1             | `61d784fd3426`  |
| 1886   | Layout 1             | `61d784fd3426`  |
| 1881   | Layout 1             | `61d784fd3426`  |
| 1871   | Layout 1             | `61d784fd3426`  |
| 1866   | Layout 1             | `61d784fd3426`  |
| 1862   | Layout 1             | `61d784fd3426`  |
| 1854   | Layout 1             | `61d784fd3426`  |
| 1846   | Layout 1             | `61d784fd3426`  |
| 1838   | Layout 1             | `61d784fd3426`  |
| 1832   | Layout 1             | `61d784fd3426`  |
| 1826   | Layout 1             | `61d784fd3426`  |
| 1822   | Layout 1             | `61d784fd3426`  |
| 1818   | Layout 1             | `61d784fd3426`  |
| 1804   | Layout 1             | `61d784fd3426`  |
| 1794   | Layout 1             | `61d784fd3426`  |
| 1790   | Layout 1             | `61d784fd3426`  |
| 1784   | Layout 1             | `61d784fd3426`  |
| 1774   | Layout 1             | `61d784fd3426`  |
| 1771   | No documented layout | `61d784fd3426`  |
| 1762   | No documented layout | `61d784fd3426`  |
| 1759   | No documented layout | `61d784fd3426`  |
| 1754   | No documented layout | `61d784fd3426`  |
| 1749   | No documented layout | `61d784fd3426`  |
| 1743   | No documented layout | `61d784fd3426`  |
| 1737   | No documented layout | `61d784fd3426`  |
| 1731   | No documented layout | `61d784fd3426`  |
| 1725   | No documented layout | `61d784fd3426`  |
| 1717   | No documented layout | `61d784fd3426`  |
| 1710   | No documented layout | `61d784fd3426`  |
| 1704   | No documented layout | `61d784fd3426`  |
| 1698   | No documented layout | `61d784fd3426`  |
| 1690   | No documented layout | `61d784fd3426`  |
| 1685   | No documented layout | `61d784fd3426`  |
| 1680   | No documented layout | `61d784fd3426`  |
| 1674   | No documented layout | `61d784fd3426`  |
| 1668   | No documented layout | `61d784fd3426`  |
| 1659   | No documented layout | `61d784fd3426`  |
| 1649   | No documented layout | `61d784fd3426`  |
| 1642   | No documented layout | `61d784fd3426`  |
| 1636   | No documented layout | `61d784fd3426`  |
| 1628   | No documented layout | `61d784fd3426`  |
| 1622   | No documented layout | `61d784fd3426`  |
| 1614   | No documented layout | `61d784fd3426`  |
| 1608   | No documented layout | `61d784fd3426`  |
| 1602   | No documented layout | `61d784fd3426`  |
| 1598   | No documented layout | `61d784fd3426`  |
| 1594   | No documented layout | `61d784fd3426`  |
| 1590   | No documented layout | `61d784fd3426`  |
| 1587   | No documented layout | `61d784fd3426`  |
| 1584   | No documented layout | `61d784fd3426`  |
| 1579   | No documented layout | `61d784fd3426`  |
| 1572   | No documented layout | `61d784fd3426`  |
| 1565   | No documented layout | `61d784fd3426`  |
| 1559   | No documented layout | `61d784fd3426`  |
| 1554   | No documented layout | `61d784fd3426`  |
| 1547   | No documented layout | `61d784fd3426`  |
| 1537   | No documented layout | `61d784fd3426`  |
| 1529   | No documented layout | `61d784fd3426`  |
| 1524   | No documented layout | `61d784fd3426`  |
| 1519   | No documented layout | `61d784fd3426`  |
| 1509   | No documented layout | `61d784fd3426`  |
| 1506   | No documented layout | `61d784fd3426`  |
| 1504   | No documented layout | `61d784fd3426`  |
| 1500   | No documented layout | `61d784fd3426`  |
| 1493   | No documented layout | `61d784fd3426`  |
| 1489   | No documented layout | `61d784fd3426`  |
| 1485   | No documented layout | `61d784fd3426`  |
| 1481   | No documented layout | `61d784fd3426`  |
| 1474   | No documented layout | `61d784fd3426`  |
| 1466   | No documented layout | `61d784fd3426`  |
| 1462   | No documented layout | `61d784fd3426`  |
| 1459   | No documented layout | `61d784fd3426`  |
| 1453   | No documented layout | `61d784fd3426`  |
| 1450   | No documented layout | `61d784fd3426`  |
| 1445   | No documented layout | `61d784fd3426`  |
| 1439   | No documented layout | `61d784fd3426`  |
| 1433   | No documented layout | `61d784fd3426`  |
| 1430   | No documented layout | `61d784fd3426`  |
| 1426   | No documented layout | `61d784fd3426`  |
| 1421   | No documented layout | `61d784fd3426`  |
| 1417   | No documented layout | `61d784fd3426`  |
| 1416   | No documented layout | `61d784fd3426`  |
| 1409   | No documented layout | `61d784fd3426`  |
| 1405   | No documented layout | `61d784fd3426`  |
| 1401   | No documented layout | `61d784fd3426`  |
| 1396   | No documented layout | `61d784fd3426`  |
| 1391   | No documented layout | `61d784fd3426`  |
| 1390   | No documented layout | `61d784fd3426`  |
| 1386   | No documented layout | `61d784fd3426`  |
| 1381   | No documented layout | `61d784fd3426`  |
| 1379   | No documented layout | `61d784fd3426`  |
| 1372   | No documented layout | `61d784fd3426`  |
| 1366   | No documented layout | `61d784fd3426`  |
| 1364   | No documented layout | `61d784fd3426`  |
| 1363   | No documented layout | `61d784fd3426`  |
| 1360   | No documented layout | `61d784fd3426`  |
| 1358   | No documented layout | `61d784fd3426`  |
| 1355   | No documented layout | `61d784fd3426`  |
| 1351   | No documented layout | `61d784fd3426`  |
| 1348   | Layout 1             | `61d784fd3426`  |
| 1346   | Layout 1             | `61d784fd3426`  |
| 1341   | Layout 1             | `61d784fd3426`  |
| 1340   | Layout 1             | `61d784fd3426`  |
| 1338   | Layout 1             | `61d784fd3426`  |
| 1335   | Layout 1             | `61d784fd3426`  |
| 1333   | Layout 1             | `61d784fd3426`  |
| 1329   | Layout 1             | `61d784fd3426`  |
| 1327   | Layout 1             | `61d784fd3426`  |
| 1324   | Layout 1             | `61d784fd3426`  |
| 1321   | Layout 1             | `61d784fd3426`  |
| 1319   | Layout 1             | `61d784fd3426`  |
| 1318   | Layout 1             | `61d784fd3426`  |
| 1316   | Layout 1             | `61d784fd3426`  |
| 1313   | Layout 1             | `61d784fd3426`  |
| 1311   | Layout 1             | `61d784fd3426`  |
| 1309   | Layout 1             | `61d784fd3426`  |
| 1304   | Layout 1             | `61d784fd3426`  |
| 1292   | Layout 1             | `61d784fd3426`  |
| 1286   | Layout 1             | `61d784fd3426`  |
| 1280   | Layout 1             | `61d784fd3426`  |
| 1276   | Layout 1             | `61d784fd3426`  |
| 1267   | Layout 1             | `61d784fd3426`  |
| 1261   | Layout 1             | `61d784fd3426`  |
| 1256   | Layout 1             | `61d784fd3426`  |
| 1250   | Layout 1             | `61d784fd3426`  |
| 1246   | Layout 1             | `61d784fd3426`  |
| 1239   | Layout 1             | `61d784fd3426`  |
| 1230   | No file              | `61d784fd3426`  |
| 1226   | No file              | `61d784fd3426`  |
| 1220   | No file              | `61d784fd3426`  |
| 1217   | No file              | `61d784fd3426`  |
| 1211   | No file              | `61d784fd3426`  |
| 1210   | No file              | `61d784fd3426`  |
| 1208   | No file              | `61d784fd3426`  |
| 1203   | No file              | `61d784fd3426`  |
| 1197   | No file              | `61d784fd3426`  |
| 1194   | No file              | `61d784fd3426`  |
| 1192   | No file              | `61d784fd3426`  |
| 1187   | No file              | `61d784fd3426`  |
| 1183   | No file              | `61d784fd3426`  |
| 1177   | No file              | `61d784fd3426`  |
| 1173   | No file              | `61d784fd3426`  |
| 1167   | No file              | `61d784fd3426`  |
| 1164   | No file              | `61d784fd3426`  |
| 1156   | No file              | `61d784fd3426`  |
| 1149   | No file              | `61d784fd3426`  |
| 1144   | No file              | `61d784fd3426`  |
| 1137   | No file              | `61d784fd3426`  |
| 1132   | No file              | `61d784fd3426`  |
| 1127   | No file              | `61d784fd3426`  |
| 1122   | No file              | `61d784fd3426`  |
| 1118   | No file              | `61d784fd3426`  |
| 1114   | No file              | `61d784fd3426`  |
| 1109   | No file              | `61d784fd3426`  |
| 1102   | No file              | `61d784fd3426`  |
| 1096   | No file              | `61d784fd3426`  |
| 1088   | No file              | `61d784fd3426`  |
| 1081   | No file              | `61d784fd3426`  |
| 1076   | No file              | `61d784fd3426`  |
| 1069   | No file              | `61d784fd3426`  |
| 1064   | No file              | `61d784fd3426`  |
| 1058   | No file              | `61d784fd3426`  |
| 1051   | No file              | `61d784fd3426`  |
| 1044   | No file              | `61d784fd3426`  |
| 1036   | No file              | `61d784fd3426`  |
| 1026   | No file              | `61d784fd3426`  |
| 1016   | No file              | `61d784fd3426`  |
| 1009   | No file              | `61d784fd3426`  |
| 1005   | No file              | `61d784fd3426`  |
| 1000   | No file              | `61d784fd3426`  |
| 998    | No file              | `61d784fd3426`  |
| 990    | No file              | `61d784fd3426`  |
| 979    | No file              | `61d784fd3426`  |
| 972    | No file              | `61d784fd3426`  |
| 963    | No file              | `61d784fd3426`  |
| 955    | No file              | `61d784fd3426`  |
| 946    | No file              | `61d784fd3426`  |
| 938    | No file              | `61d784fd3426`  |
| 927    | No file              | `61d784fd3426`  |
| 911    | No file              | `61d784fd3426`  |
| 904    | No file              | `61d784fd3426`  |
| 899    | No file              | `61d784fd3426`  |
| 894    | No file              | `61d784fd3426`  |
| 885    | No file              | `61d784fd3426`  |
| 879    | No file              | `61d784fd3426`  |
| 872    | No file              | `61d784fd3426`  |
| 864    | No file              | `61d784fd3426`  |
| 855    | No file              | `61d784fd3426`  |
| 853    | No file              | `61d784fd3426`  |
| 845    | No file              | `61d784fd3426`  |
| 837    | No file              | `61d784fd3426`  |
| 829    | No file              | `61d784fd3426`  |
| 822    | No file              | `61d784fd3426`  |
| 814    | No file              | `61d784fd3426`  |
| 805    | No file              | `61d784fd3426`  |
| 794    | No file              | `61d784fd3426`  |
| 787    | No file              | `61d784fd3426`  |
| 780    | No file              | `61d784fd3426`  |
| 771    | No file              | `61d784fd3426`  |
| 760    | No file              | `61d784fd3426`  |
| 748    | No file              | `61d784fd3426`  |
| 741    | No file              | `61d784fd3426`  |
| 736    | No file              | `61d784fd3426`  |
| 731    | No file              | `61d784fd3426`  |
| 723    | No file              | `61d784fd3426`  |
| 711    | No file              | `61d784fd3426`  |
| 707    | No file              | `61d784fd3426`  |
| 697    | No file              | `61d784fd3426`  |
| 689    | No file              | `61d784fd3426`  |
| 683    | No file              | `61d784fd3426`  |
| 678    | No file              | `61d784fd3426`  |
| 670    | No file              | `61d784fd3426`  |
| 661    | No file              | `61d784fd3426`  |
| 656    | No file              | `61d784fd3426`  |
| 652    | No file              | `61d784fd3426`  |
| 643    | No file              | `61d784fd3426`  |
| 637    | No file              | `61d784fd3426`  |
| 630    | No file              | `61d784fd3426`  |
| 627    | No file              | `61d784fd3426`  |
| 621    | No file              | `61d784fd3426`  |
| 617    | No file              | `61d784fd3426`  |
| 615    | No file              | `61d784fd3426`  |
| 606    | No file              | `61d784fd3426`  |
| 599    | No file              | `61d784fd3426`  |
| 592    | No file              | `61d784fd3426`  |
| 586    | No file              | `61d784fd3426`  |
| 577    | No file              | `61d784fd3426`  |
| 569    | No file              | `61d784fd3426`  |
| 561    | No file              | `61d784fd3426`  |
| 554    | No file              | `61d784fd3426`  |
| 542    | No file              | `61d784fd3426`  |
| 532    | No file              | `61d784fd3426`  |
| 531    | No file              | `61d784fd3426`  |
| 526    | No file              | `61d784fd3426`  |
| 521    | No file              | `61d784fd3426`  |
| 517    | No file              | `61d784fd3426`  |
| 510    | No file              | `61d784fd3426`  |
| 508    | No file              | `61d784fd3426`  |
| 504    | No file              | `61d784fd3426`  |
| 497    | No file              | `61d784fd3426`  |
| 491    | No file              | `61d784fd3426`  |
| 485    | No file              | `61d784fd3426`  |
| 478    | No file              | `61d784fd3426`  |
| 472    | No file              | `61d784fd3426`  |
| 466    | No file              | `61d784fd3426`  |
| 457    | No file              | `61d784fd3426`  |
| 452    | No file              | `61d784fd3426`  |
| 449    | No file              | `61d784fd3426`  |
| 435    | No file              | `61d784fd3426`  |

<!-- versions:end -->

## Companion Files

None. Each offset companion in the tables above is a file of its own with
the same layout as its main file.

All multi-byte values are little-endian.

## Layout 1

### File Layout

Main files and offset companions share one layout. No record structure can
be inferred because the files hold no records.

| Offset  | Type | Field | Notes                                  |
| ------- | ---- | ----- | -------------------------------------- |
| `+0x00` | u32  | count | Number of records; `0` in every file   |

### `shadowarenatutorialflow.dbss`

One count on clients 1405 to 1459, two from client 1462, three from client
1554 and four from client 1587 to 2538. All are `0`.

| Offset  | Type              | Field       | Notes          |
| ------- | ----------------- | ----------- | -------------- |
| `+0x00` | List Count[..end] | list_counts | See List Count |

### List Count (4 bytes)

| Offset  | Type | Field | Notes             |
| ------- | ---- | ----- | ----------------- |
| `+0x00` | u32  | count | `0` in every file |

## Notes

- Raw bytes of every file but `shadowarenatutorialflow.dbss`: `00 00 00 00`.
- The list comes from a scan of every file under `gamecommondata/binary/` for
  files of at most 8 bytes that are all zero.
- One handler class (`EmptyTableHandler`, `_common/empty_table.py`) previews
  every file in `_dbss/empty_tables/tables.py`. A file whose count is not `0`,
  or that holds any other byte than `0` after it, raises an error, so a client
  that fills one of these tables shows up as a parse error and in the tests.
- `worldquest.dbss` had the same 4 bytes before the 2026-09-27 client update.
- `growthpasspointshop.dbss`, `instancedungeonskillstatic.dbss` and
  `itemtradegroupfromnpc.dbss` are a count of `0` on client 3473 but hold
  records on client 1784, so each has a doc and a handler of its own:
  [growthpasspointshop](growthpasspointshop_dbss.md),
  [instancedungeonskillstatic](instancedungeonskillstatic_dbss.md) and
  [itemtradegroupfromnpc](itemtradegroupfromnpc_dbss.md).

## Open Questions

### worldquest.dbss Record

No client from 1598 on has a record, so this reading comes from the game code
of client 1784 alone. After the count, a record is a u32 quest number, a u32,
an i64, a u64 count and that many 16-byte entries. `worldquestoffset.dbss`
holds (u32 quest number, u32 offset, u32 size) rows whose offset points past
the quest number. The names of the other fields are open, and so is
whether a filled file looks like this.

### Non-Empty Layout

Only `chinaspawnoption.dbss` has records on a client checked (13,156 bytes on
client 1771). Their layout and every other record layout is
unknown. When a client ships `count > 0` for one of these tables, it
moves to its own doc and handler, with records starting at `+0x04`.
