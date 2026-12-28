# `characterfunction.dbss` Format

## Purpose

The dialog functions of every NPC: one record per character, holding the buttons its dialog window offers (Shop, Repair, Stable, Conversation, Node Management and so on), each with its Korean button text and an optional condition script that hides it. The Node Management slot also lists the nodes the NPC manages and the town it represents, the shop, guild shop and trade slots point at the [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) item lists of their Buy and Sell tabs, and the stable slot lists the vehicle types it keeps.

## Versions

<!-- versions:begin - written by the doc check from the PAZ folder; edits between the markers are overwritten -->

Sizes and coverage from the newest client of each row. The newest layout is the current one.

| Layout | Clients        | File                           | Bytes     | Records                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    | Row bytes                |
| ------ | -------------- | ------------------------------ | --------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------ |
| 17     | 3561 and later | `characterfunction.dbss`       | 1,809,786 | 2,147 Shop Slot, 2,147 Shop Sell Slot, 2,147 Guild Shop Slot, 2,147 Guild Shop Sell Slot, 2,147 Trade Slot, 2,147 Auction Slot, 2,147 Mating Slot, 2,147 Inn Slot, 2,147 Text Slot, 27,911 Button Slot, 2,147 Stable Slot, 2,147 Conversation Slot, 2,147 Node Management Slot, 2,147 Minor Lord Menu Slot, 4,294 Territory Slot, 2,147 Unknown 1aa Slot, 2,147 Crafting Delivery Slot, 2,147 Skill Addon Slot, 6,441 Condition First Slot, 2,147 Maritime Trade Slot, 2,147 Hire Sailor Slot, 2,147 Season Gift Slot, 2,147 Yar Slot, 2,147 Pet Training Slot, 2,147 Lightstone Slot, 2,147 Function Record, 2,147 Record                                                 | 17 to 637, 17 on average |
| 17     | 3561 and later | `characterfunctionoffset.dbss` | 25,784    | 2,147 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 12                       |
| 16     | 2834 to 3537   | `characterfunction.dbss`       | 1,804,742 | 2,146 Shop Slot, 2,146 Shop Sell Slot, 2,146 Guild Shop Slot, 2,146 Guild Shop Sell Slot, 2,146 Trade Slot, 2,146 Auction Slot, 2,146 Mating Slot, 2,146 Inn Slot, 2,146 Text Slot, 27,898 Button Slot, 2,146 Stable Slot, 2,146 Conversation Slot, 2,146 Node Management Slot, 2,146 Minor Lord Menu Slot, 4,292 Territory Slot, 2,146 Unknown 1aa Slot, 2,146 Crafting Delivery Slot, 2,146 Skill Addon Slot, 6,438 Condition First Slot, 2,146 Maritime Trade Slot, 2,146 Hire Sailor Slot, 2,146 Season Gift Slot, 2,146 Yar Slot, 2,146 Pet Training Slot, 2,146 Lightstone Slot, 2,146 Function Record, 2,146 Record                                                 | 17 to 637, 17 on average |
| 16     | 2834 to 3537   | `characterfunctionoffset.dbss` | 21,480    | 2,146 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 15     | 2726 to 2825   | `characterfunction.dbss`       | 1,651,018 | 1,951 Shop Slot, 1,951 Shop Sell Slot, 1,951 Guild Shop Slot, 1,951 Guild Shop Sell Slot, 1,951 Trade Slot, 1,951 Auction Slot, 1,951 Mating Slot, 1,951 Inn Slot, 1,951 Text Slot, 25,363 Button Slot, 1,951 Stable Slot, 1,951 Conversation Slot, 1,951 Node Management Slot, 1,951 Minor Lord Menu Slot, 3,902 Territory Slot, 1,951 Unknown 1aa Slot, 1,951 Crafting Delivery Slot, 1,951 Skill Addon Slot, 5,853 Condition First Slot, 1,951 Maritime Trade Slot, 1,951 Hire Sailor Slot, 1,951 Season Gift Slot, 1,951 Yar Slot, 1,951 Pet Training Slot, 1,951 Lightstone Slot, 1,951 Function Record, 1,951 Record                                                 | 17 to 637, 17 on average |
| 15     | 2726 to 2825   | `characterfunctionoffset.dbss` | 19,530    | 1,951 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 14     | 2575 to 2717   | `characterfunction.dbss`       | 1,628,608 | 1,947 Shop Slot, 1,947 Shop Sell Slot, 1,947 Guild Shop Slot, 1,947 Guild Shop Sell Slot, 1,947 Trade Slot, 1,947 Auction Slot, 1,947 Mating Slot, 1,947 Inn Slot, 1,947 Text Slot, 25,311 Button Slot, 1,947 Stable Slot, 1,947 Conversation Slot, 1,947 Node Management Slot, 1,947 Minor Lord Menu Slot, 3,894 Territory Slot, 1,947 Unknown 1aa Slot, 1,947 Crafting Delivery Slot, 1,947 Skill Addon Slot, 5,841 Condition First Slot, 1,947 Maritime Trade Slot, 1,947 Hire Sailor Slot, 1,947 Season Gift Slot, 1,947 Yar Slot, 1,947 Pet Training Slot, 1,947 Lightstone Slot, 1,947 Function Record, 1,947 Record                                                 | 17 to 637, 17 on average |
| 14     | 2575 to 2717   | `characterfunctionoffset.dbss` | 19,490    | 1,947 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 13     | 2553 to 2567   | `characterfunction.dbss`       | 1,590,507 | 1,856 Shop Slot, 1,856 Shop Sell Slot, 1,856 Guild Shop Slot, 1,856 Guild Shop Sell Slot, 1,856 Trade Slot, 1,856 Auction Slot, 1,856 Mating Slot, 1,856 Inn Slot, 1,856 Text Slot, 24,128 Button Slot, 1,856 Stable Slot, 1,856 Conversation Slot, 1,856 Node Management Slot, 1,856 Minor Lord Menu Slot, 1,856 Unknown 18e Slot, 3,712 Territory Slot, 1,856 Unknown 1aa Slot, 1,856 Crafting Delivery Slot, 1,856 Skill Addon Slot, 5,568 Condition First Slot, 1,856 Maritime Trade Slot, 1,856 Hire Sailor Slot, 1,856 Season Gift Slot, 1,856 Yar Slot, 1,856 Pet Training Slot, 1,856 Lightstone Slot, 1,856 Function Record, 1,856 Record                         | 17 to 637, 17 on average |
| 13     | 2553 to 2567   | `characterfunctionoffset.dbss` | 18,580    | 1,856 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 12     | 2498 to 2545   | `characterfunction.dbss`       | 1,668,735 | 1,856 Shop Slot, 1,856 Shop Sell Slot, 1,856 Guild Shop Slot, 1,856 Guild Shop Sell Slot, 1,856 Trade Slot, 1,856 Auction Slot, 1,856 Mating Slot, 1,856 Inn Slot, 1,856 Text Slot, 24,128 Button Slot, 1,856 Stable Slot, 1,856 Conversation Slot, 1,856 Node Management Slot, 1,856 Minor Lord Menu Slot, 1,856 Unknown 18e Slot, 3,712 Territory Slot, 1,856 Unknown 1aa Slot, 1,856 Crafting Delivery Slot, 1,856 Skill Addon Slot, 5,568 Condition First Slot, 1,856 Maritime Trade Slot, 1,856 Hire Sailor Slot, 1,856 Unknown 287 Slot, 1,856 Season Gift Slot, 1,856 Yar Slot, 1,856 Pet Training Slot, 1,856 Lightstone Slot, 1,856 Function Record, 1,856 Record | 17 to 637, 17 on average |
| 12     | 2498 to 2545   | `characterfunctionoffset.dbss` | 18,580    | 1,856 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 11     | 2179 to 2492   | `characterfunction.dbss`       | 1,699,468 | 1,855 Shop Slot, 1,855 Shop Sell Slot, 1,855 Guild Shop Slot, 1,855 Guild Shop Sell Slot, 1,855 Trade Slot, 1,855 Auction Slot, 1,855 Mating Slot, 1,855 Inn Slot, 1,855 Text Slot, 25,970 Button Slot, 1,855 Stable Slot, 1,855 Conversation Slot, 1,855 Node Management Slot, 1,855 Minor Lord Menu Slot, 1,855 Unknown 18e Slot, 3,710 Territory Slot, 1,855 Unknown 1aa Slot, 1,855 Crafting Delivery Slot, 1,855 Skill Addon Slot, 5,565 Condition First Slot, 1,855 Maritime Trade Slot, 1,855 Hire Sailor Slot, 1,855 Unknown 287 Slot, 1,855 Season Gift Slot, 1,855 Yar Slot, 1,855 Pet Training Slot, 1,855 Lightstone Slot, 1,855 Function Record, 1,855 Record | 17 to 637, 17 on average |
| 11     | 2179 to 2492   | `characterfunctionoffset.dbss` | 18,570    | 1,855 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 10     | 2052 to 2171   | `characterfunction.dbss`       | 1,471,724 | 1,590 Shop Slot, 1,590 Shop Sell Slot, 1,590 Guild Shop Slot, 1,590 Guild Shop Sell Slot, 1,590 Trade Slot, 1,590 Auction Slot, 1,590 Mating Slot, 1,590 Inn Slot, 1,590 Text Slot, 22,260 Button Slot, 1,590 Stable Slot, 1,590 Conversation Slot, 1,590 Node Management Slot, 1,590 Minor Lord Menu Slot, 1,590 Unknown 18e Slot, 3,180 Territory Slot, 1,590 Unknown 1aa Slot, 1,590 Crafting Delivery Slot, 1,590 Skill Addon Slot, 4,770 Condition First Slot, 1,590 Maritime Trade Slot, 1,590 Hire Sailor Slot, 1,590 Unknown 287 Slot, 1,590 Season Gift Slot, 1,590 Yar Slot, 1,590 Pet Training Slot, 1,590 Lightstone Slot, 1,590 Function Record, 1,590 Record | 17 to 637, 17 on average |
| 10     | 2052 to 2171   | `characterfunctionoffset.dbss` | 15,920    | 1,590 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 9      | 1991 to 2044   | `characterfunction.dbss`       | 1,452,757 | 1,584 Shop Slot, 1,584 Shop Sell Slot, 1,584 Guild Shop Slot, 1,584 Guild Shop Sell Slot, 1,584 Trade Slot, 1,584 Auction Slot, 1,584 Mating Slot, 1,584 Inn Slot, 1,584 Text Slot, 22,176 Button Slot, 1,584 Stable Slot, 1,584 Conversation Slot, 1,584 Node Management Slot, 1,584 Minor Lord Menu Slot, 1,584 Unknown 18e Slot, 3,168 Territory Slot, 1,584 Unknown 1aa Slot, 1,584 Crafting Delivery Slot, 1,584 Skill Addon Slot, 4,752 Condition First Slot, 1,584 Maritime Trade Slot, 1,584 Hire Sailor Slot, 1,584 Unknown 287 Slot, 1,584 Season Gift Slot, 1,584 Yar Slot, 1,584 Pet Training Slot, 1,584 Function Record, 1,584 Record                        | 17 to 637, 17 on average |
| 9      | 1991 to 2044   | `characterfunctionoffset.dbss` | 15,860    | 1,584 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 8      | 1914 to 1985   | `characterfunction.dbss`       | 1,450,475 | 1,584 Shop Slot, 1,584 Shop Sell Slot, 1,584 Guild Shop Slot, 1,584 Guild Shop Sell Slot, 1,584 Trade Slot, 1,584 Auction Slot, 1,584 Mating Slot, 1,584 Inn Slot, 1,584 Text Slot, 22,176 Button Slot, 1,584 Stable Slot, 1,584 Conversation Slot, 1,584 Node Management Slot, 1,584 Minor Lord Menu Slot, 1,584 Unknown 18e Slot, 3,168 Territory Slot, 1,584 Unknown 1aa Slot, 1,584 Crafting Delivery Slot, 1,584 Skill Addon Slot, 4,752 Condition First Slot, 1,584 Maritime Trade Slot, 1,584 Hire Sailor Slot, 1,584 Unknown 287 Slot, 1,584 Season Gift Slot, 1,584 Yar Slot, 1,584 Pet Training Slot, 1,584 Function Record, 1,584 Record                        | 17 to 637, 17 on average |
| 8      | 1914 to 1985   | `characterfunctionoffset.dbss` | 15,860    | 1,584 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 7      | 1790 to 1908   | `characterfunction.dbss`       | 1,413,457 | 1,572 Shop Slot, 1,572 Shop Sell Slot, 1,572 Guild Shop Slot, 1,572 Guild Shop Sell Slot, 1,572 Trade Slot, 1,572 Auction Slot, 1,572 Mating Slot, 1,572 Inn Slot, 1,572 Text Slot, 22,008 Button Slot, 1,572 Stable Slot, 1,572 Conversation Slot, 1,572 Node Management Slot, 1,572 Minor Lord Menu Slot, 1,572 Unknown 18e Slot, 3,144 Territory Slot, 1,572 Unknown 1aa Slot, 1,572 Crafting Delivery Slot, 1,572 Skill Addon Slot, 4,716 Condition First Slot, 1,572 Maritime Trade Slot, 1,572 Hire Sailor Slot, 1,572 Unknown 287 Slot, 1,572 Season Gift Slot, 1,572 Yar Slot, 1,572 Function Record, 1,572 Record                                                 | 17 to 637, 17 on average |
| 7      | 1790 to 1908   | `characterfunctionoffset.dbss` | 15,740    | 1,572 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 6      | 1680 to 1784   | `characterfunction.dbss`       | 1,276,360 | 1,458 Shop Slot, 1,458 Shop Sell Slot, 1,458 Guild Shop Slot, 1,458 Guild Shop Sell Slot, 1,458 Trade Slot, 1,458 Auction Slot, 1,458 Mating Slot, 1,458 Inn Slot, 1,458 Text Slot, 18,954 Button Slot, 1,458 Stable Slot, 1,458 Conversation Slot, 1,458 Node Management Slot, 1,458 Minor Lord Menu Slot, 1,458 Unknown 18e Slot, 2,916 Territory Slot, 1,458 Unknown 1aa Slot, 1,458 Crafting Delivery Slot, 1,458 Skill Addon Slot, 4,374 Condition First Slot, 1,458 Maritime Trade Slot, 1,458 Hire Sailor Slot, 1,458 Unknown 287 Slot, 1,458 Season Gift Slot, 1,458 Yar Slot, 1,458 Function Record, 1,458 Record                                                 | 17 to 289, 17 on average |
| 6      | 1680 to 1784   | `characterfunctionoffset.dbss` | 14,600    | 1,458 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 5      | 1614 to 1674   | `characterfunction.dbss`       | 1,242,632 | 1,448 Shop Slot, 1,448 Shop Sell Slot, 1,448 Guild Shop Slot, 1,448 Guild Shop Sell Slot, 1,448 Trade Slot, 1,448 Auction Slot, 1,448 Mating Slot, 1,448 Inn Slot, 1,448 Text Slot, 18,824 Button Slot, 1,448 Stable Slot, 1,448 Conversation Slot, 1,448 Node Management Slot, 1,448 Minor Lord Menu Slot, 1,448 Unknown 18e Slot, 2,896 Territory Slot, 1,448 Unknown 1aa Slot, 1,448 Crafting Delivery Slot, 1,448 Skill Addon Slot, 4,344 Condition First Slot, 1,448 Maritime Trade Slot, 1,448 Hire Sailor Slot, 1,448 Unknown 287 Slot, 1,448 Season Gift Slot, 1,448 Function Record, 1,448 Record                                                                 | 17 to 289, 17 on average |
| 5      | 1614 to 1674   | `characterfunctionoffset.dbss` | 14,500    | 1,448 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 4      | 1594 to 1608   | `characterfunction.dbss`       | 1,205,124 | 1,441 Shop Slot, 1,441 Shop Sell Slot, 1,441 Guild Shop Slot, 1,441 Guild Shop Sell Slot, 1,441 Trade Slot, 1,441 Auction Slot, 1,441 Mating Slot, 1,441 Inn Slot, 1,441 Text Slot, 17,292 Button Slot, 1,441 Stable Slot, 1,441 Conversation Slot, 1,441 Node Management Slot, 1,441 Minor Lord Menu Slot, 1,441 Unknown 18e Slot, 2,882 Territory Slot, 1,441 Unknown 1aa Slot, 1,441 Crafting Delivery Slot, 1,441 Skill Addon Slot, 4,323 Condition First Slot, 1,441 Maritime Trade Slot, 1,441 Hire Sailor Slot, 1,441 Unknown 287 Slot, 1,441 Season Gift Slot, 1,441 Function Record, 1,441 Record                                                                 | 17 to 289, 17 on average |
| 4      | 1594 to 1608   | `characterfunctionoffset.dbss` | 14,430    | 1,441 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 3      | 1386 to 1590   | `characterfunction.dbss`       | 1,180,101 | 1,441 Shop Slot, 1,441 Shop Sell Slot, 1,441 Guild Shop Slot, 1,441 Guild Shop Sell Slot, 1,441 Trade Slot, 1,441 Auction Slot, 1,441 Mating Slot, 1,441 Inn Slot, 1,441 Text Slot, 15,851 Button Slot, 1,441 Stable Slot, 1,441 Conversation Slot, 1,441 Node Management Slot, 1,441 Minor Lord Menu Slot, 1,441 Unknown 18e Slot, 2,882 Territory Slot, 1,441 Unknown 1aa Slot, 1,441 Crafting Delivery Slot, 1,441 Skill Addon Slot, 4,323 Condition First Slot, 1,441 Maritime Trade Slot, 1,441 Hire Sailor Slot, 1,441 Unknown 287 Slot, 1,441 Season Gift Slot, 1,441 Function Record, 1,441 Record                                                                 | 17 to 289, 17 on average |
| 3      | 1386 to 1590   | `characterfunctionoffset.dbss` | 14,430    | 1,441 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 2      | 1351 to 1381   | `characterfunction.dbss`       | 1,039,674 | 1,311 Shop Slot, 1,311 Shop Sell Slot, 1,311 Guild Shop Slot, 1,311 Guild Shop Sell Slot, 1,311 Trade Slot, 1,311 Auction Slot, 1,311 Mating Slot, 1,311 Inn Slot, 1,311 Text Slot, 14,421 Button Slot, 1,311 Stable Slot, 1,311 Conversation Slot, 1,311 Node Management Slot, 1,311 Minor Lord Menu Slot, 1,311 Unknown 18e Slot, 2,622 Territory Slot, 1,311 Unknown 1aa Slot, 1,311 Crafting Delivery Slot, 1,311 Skill Addon Slot, 3,933 Condition First Slot, 1,311 Maritime Trade Slot, 1,311 Hire Sailor Slot, 1,311 Unknown 287 Slot, 1,311 Function Record, 1,311 Record                                                                                         | 17 to 81, 17 on average  |
| 2      | 1351 to 1381   | `characterfunctionoffset.dbss` | 13,130    | 1,311 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |
| 1      | 1346 to 1348   | `characterfunction.dbss`       | 938,669   | 1,253 Shop Slot, 1,253 Shop Sell Slot, 1,253 Guild Shop Slot, 1,253 Guild Shop Sell Slot, 1,253 Trade Slot, 1,253 Auction Slot, 1,253 Mating Slot, 1,253 Inn Slot, 1,253 Text Slot, 13,783 Button Slot, 1,253 Stable Slot, 1,253 Conversation Slot, 1,253 Node Management Slot, 1,253 Minor Lord Menu Slot, 1,253 Unknown 18e Slot, 2,506 Territory Slot, 1,253 Unknown 1aa Slot, 1,253 Crafting Delivery Slot, 1,253 Skill Addon Slot, 3,759 Condition First Slot, 1,253 Maritime Trade Slot, 1,253 Hire Sailor Slot, 1,253 Function Record, 1,253 Record                                                                                                                 | 17 to 81, 17 on average  |
| 1      | 1346 to 1348   | `characterfunctionoffset.dbss` | 12,550    | 1,253 Index Row                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            | 10                       |

| Layout | File                           | Known               | Unknown         |
| ------ | ------------------------------ | ------------------- | --------------- |
| 17     | `characterfunction.dbss`       | 1,794,757 B (99.2%) | 15,029 B (0.8%) |
| 17     | `characterfunctionoffset.dbss` | 25,784 B (100.0%)   | 0 B (0.0%)      |
| 16     | `characterfunction.dbss`       | 1,789,720 B (99.2%) | 15,022 B (0.8%) |
| 16     | `characterfunctionoffset.dbss` | 21,480 B (100.0%)   | 0 B (0.0%)      |
| 15     | `characterfunction.dbss`       | 1,639,312 B (99.3%) | 11,706 B (0.7%) |
| 15     | `characterfunctionoffset.dbss` | 19,530 B (100.0%)   | 0 B (0.0%)      |
| 14     | `characterfunction.dbss`       | 1,616,926 B (99.3%) | 11,682 B (0.7%) |
| 14     | `characterfunctionoffset.dbss` | 19,490 B (100.0%)   | 0 B (0.0%)      |
| 13     | `characterfunction.dbss`       | 1,575,659 B (99.1%) | 14,848 B (0.9%) |
| 13     | `characterfunctionoffset.dbss` | 18,580 B (100.0%)   | 0 B (0.0%)      |
| 12     | `characterfunction.dbss`       | 1,646,463 B (98.7%) | 22,272 B (1.3%) |
| 12     | `characterfunctionoffset.dbss` | 18,580 B (100.0%)   | 0 B (0.0%)      |
| 11     | `characterfunction.dbss`       | 1,677,208 B (98.7%) | 22,260 B (1.3%) |
| 11     | `characterfunctionoffset.dbss` | 18,570 B (100.0%)   | 0 B (0.0%)      |
| 10     | `characterfunction.dbss`       | 1,454,234 B (98.8%) | 17,490 B (1.2%) |
| 10     | `characterfunctionoffset.dbss` | 15,920 B (100.0%)   | 0 B (0.0%)      |
| 9      | `characterfunction.dbss`       | 1,436,917 B (98.9%) | 15,840 B (1.1%) |
| 9      | `characterfunctionoffset.dbss` | 15,860 B (100.0%)   | 0 B (0.0%)      |
| 8      | `characterfunction.dbss`       | 1,436,219 B (99.0%) | 14,256 B (1.0%) |
| 8      | `characterfunctionoffset.dbss` | 15,860 B (100.0%)   | 0 B (0.0%)      |
| 7      | `characterfunction.dbss`       | 1,399,309 B (99.0%) | 14,148 B (1.0%) |
| 7      | `characterfunctionoffset.dbss` | 15,740 B (100.0%)   | 0 B (0.0%)      |
| 6      | `characterfunction.dbss`       | 1,263,238 B (99.0%) | 13,122 B (1.0%) |
| 6      | `characterfunctionoffset.dbss` | 14,600 B (100.0%)   | 0 B (0.0%)      |
| 5      | `characterfunction.dbss`       | 1,229,600 B (99.0%) | 13,032 B (1.0%) |
| 5      | `characterfunctionoffset.dbss` | 14,500 B (100.0%)   | 0 B (0.0%)      |
| 4      | `characterfunction.dbss`       | 1,192,155 B (98.9%) | 12,969 B (1.1%) |
| 4      | `characterfunctionoffset.dbss` | 14,430 B (100.0%)   | 0 B (0.0%)      |
| 3      | `characterfunction.dbss`       | 1,167,132 B (98.9%) | 12,969 B (1.1%) |
| 3      | `characterfunctionoffset.dbss` | 14,430 B (100.0%)   | 0 B (0.0%)      |
| 2      | `characterfunction.dbss`       | 1,027,875 B (98.9%) | 11,799 B (1.1%) |
| 2      | `characterfunctionoffset.dbss` | 13,130 B (100.0%)   | 0 B (0.0%)      |
| 1      | `characterfunction.dbss`       | 932,404 B (99.3%)   | 6,265 B (0.7%)  |
| 1      | `characterfunctionoffset.dbss` | 12,550 B (100.0%)   | 0 B (0.0%)      |

Every client the doc check read, and the layout its files fit.

| Client | Result               | Checked against |
| ------ | -------------------- | --------------- |
| 3561   | Layout 17            | `c3b9edaaa30e`  |
| 3537   | Layout 16            | `c3b9edaaa30e`  |
| 3483   | Layout 16            | `c3b9edaaa30e`  |
| 3482   | Layout 16            | `c3b9edaaa30e`  |
| 3474   | Layout 16            | `c3b9edaaa30e`  |
| 3473   | Layout 16            | `c3b9edaaa30e`  |
| 3464   | Layout 16            | `c3b9edaaa30e`  |
| 3458   | Layout 16            | `c3b9edaaa30e`  |
| 3454   | Layout 16            | `c3b9edaaa30e`  |
| 3444   | Layout 16            | `c3b9edaaa30e`  |
| 3435   | Layout 16            | `c3b9edaaa30e`  |
| 3426   | Layout 16            | `c3b9edaaa30e`  |
| 3418   | Layout 16            | `c3b9edaaa30e`  |
| 3412   | Layout 16            | `c3b9edaaa30e`  |
| 3402   | Layout 16            | `c3b9edaaa30e`  |
| 3396   | Layout 16            | `c3b9edaaa30e`  |
| 3387   | Layout 16            | `c3b9edaaa30e`  |
| 3381   | Layout 16            | `c3b9edaaa30e`  |
| 3373   | Layout 16            | `c3b9edaaa30e`  |
| 3364   | Layout 16            | `c3b9edaaa30e`  |
| 3356   | Layout 16            | `c3b9edaaa30e`  |
| 3349   | Layout 16            | `c3b9edaaa30e`  |
| 3342   | Layout 16            | `c3b9edaaa30e`  |
| 3335   | Layout 16            | `c3b9edaaa30e`  |
| 3326   | Layout 16            | `c3b9edaaa30e`  |
| 3321   | Layout 16            | `c3b9edaaa30e`  |
| 3314   | Layout 16            | `c3b9edaaa30e`  |
| 3303   | Layout 16            | `c3b9edaaa30e`  |
| 3302   | Layout 16            | `c3b9edaaa30e`  |
| 3293   | Layout 16            | `c3b9edaaa30e`  |
| 3283   | Layout 16            | `c3b9edaaa30e`  |
| 3275   | Layout 16            | `c3b9edaaa30e`  |
| 3267   | Layout 16            | `c3b9edaaa30e`  |
| 3258   | Layout 16            | `c3b9edaaa30e`  |
| 3251   | Layout 16            | `c3b9edaaa30e`  |
| 3242   | Layout 16            | `c3b9edaaa30e`  |
| 3235   | Layout 16            | `c3b9edaaa30e`  |
| 3229   | Layout 16            | `c3b9edaaa30e`  |
| 3212   | Layout 16            | `c3b9edaaa30e`  |
| 3203   | Layout 16            | `c3b9edaaa30e`  |
| 3193   | Layout 16            | `c3b9edaaa30e`  |
| 3186   | Layout 16            | `c3b9edaaa30e`  |
| 3177   | Layout 16            | `c3b9edaaa30e`  |
| 3169   | Layout 16            | `c3b9edaaa30e`  |
| 3158   | Layout 16            | `c3b9edaaa30e`  |
| 3151   | Layout 16            | `c3b9edaaa30e`  |
| 3144   | Layout 16            | `c3b9edaaa30e`  |
| 3133   | Layout 16            | `c3b9edaaa30e`  |
| 3125   | Layout 16            | `c3b9edaaa30e`  |
| 3118   | Layout 16            | `c3b9edaaa30e`  |
| 3111   | Layout 16            | `c3b9edaaa30e`  |
| 3103   | Layout 16            | `c3b9edaaa30e`  |
| 3095   | Layout 16            | `c3b9edaaa30e`  |
| 3086   | Layout 16            | `c3b9edaaa30e`  |
| 3072   | Layout 16            | `c3b9edaaa30e`  |
| 3062   | Layout 16            | `c3b9edaaa30e`  |
| 3052   | Layout 16            | `c3b9edaaa30e`  |
| 3045   | Layout 16            | `c3b9edaaa30e`  |
| 3037   | Layout 16            | `c3b9edaaa30e`  |
| 3030   | Layout 16            | `c3b9edaaa30e`  |
| 3021   | Layout 16            | `c3b9edaaa30e`  |
| 3012   | Layout 16            | `c3b9edaaa30e`  |
| 3002   | Layout 16            | `c3b9edaaa30e`  |
| 2995   | Layout 16            | `c3b9edaaa30e`  |
| 2987   | Layout 16            | `c3b9edaaa30e`  |
| 2978   | Layout 16            | `c3b9edaaa30e`  |
| 2970   | Layout 16            | `c3b9edaaa30e`  |
| 2959   | Layout 16            | `c3b9edaaa30e`  |
| 2951   | Layout 16            | `c3b9edaaa30e`  |
| 2942   | Layout 16            | `c3b9edaaa30e`  |
| 2935   | Layout 16            | `c3b9edaaa30e`  |
| 2932   | Layout 16            | `c3b9edaaa30e`  |
| 2923   | Layout 16            | `c3b9edaaa30e`  |
| 2919   | Layout 16            | `c3b9edaaa30e`  |
| 2907   | Layout 16            | `c3b9edaaa30e`  |
| 2900   | Layout 16            | `c3b9edaaa30e`  |
| 2891   | Layout 16            | `c3b9edaaa30e`  |
| 2882   | Layout 16            | `c3b9edaaa30e`  |
| 2872   | Layout 16            | `c3b9edaaa30e`  |
| 2863   | Layout 16            | `c3b9edaaa30e`  |
| 2855   | Layout 16            | `c3b9edaaa30e`  |
| 2849   | Layout 16            | `c3b9edaaa30e`  |
| 2844   | Layout 16            | `c3b9edaaa30e`  |
| 2834   | Layout 16            | `c3b9edaaa30e`  |
| 2825   | Layout 15            | `c3b9edaaa30e`  |
| 2819   | Layout 15            | `c3b9edaaa30e`  |
| 2811   | Layout 15            | `c3b9edaaa30e`  |
| 2803   | Layout 15            | `c3b9edaaa30e`  |
| 2794   | Layout 15            | `c3b9edaaa30e`  |
| 2783   | Layout 15            | `c3b9edaaa30e`  |
| 2774   | Layout 15            | `c3b9edaaa30e`  |
| 2765   | Layout 15            | `c3b9edaaa30e`  |
| 2756   | Layout 15            | `c3b9edaaa30e`  |
| 2750   | Layout 15            | `c3b9edaaa30e`  |
| 2743   | Layout 15            | `c3b9edaaa30e`  |
| 2736   | Layout 15            | `c3b9edaaa30e`  |
| 2726   | Layout 15            | `c3b9edaaa30e`  |
| 2717   | Layout 14            | `c3b9edaaa30e`  |
| 2709   | Layout 14            | `c3b9edaaa30e`  |
| 2703   | Layout 14            | `c3b9edaaa30e`  |
| 2695   | Layout 14            | `c3b9edaaa30e`  |
| 2684   | Layout 14            | `c3b9edaaa30e`  |
| 2672   | Layout 14            | `c3b9edaaa30e`  |
| 2665   | Layout 14            | `c3b9edaaa30e`  |
| 2657   | Layout 14            | `c3b9edaaa30e`  |
| 2649   | Layout 14            | `c3b9edaaa30e`  |
| 2644   | Layout 14            | `c3b9edaaa30e`  |
| 2637   | Layout 14            | `c3b9edaaa30e`  |
| 2629   | Layout 14            | `c3b9edaaa30e`  |
| 2619   | Layout 14            | `c3b9edaaa30e`  |
| 2612   | Layout 14            | `c3b9edaaa30e`  |
| 2606   | Layout 14            | `c3b9edaaa30e`  |
| 2602   | Layout 14            | `c3b9edaaa30e`  |
| 2601   | Layout 14            | `c3b9edaaa30e`  |
| 2592   | Layout 14            | `c3b9edaaa30e`  |
| 2583   | Layout 14            | `c3b9edaaa30e`  |
| 2575   | Layout 14            | `c3b9edaaa30e`  |
| 2567   | Layout 13            | `c3b9edaaa30e`  |
| 2560   | Layout 13            | `c3b9edaaa30e`  |
| 2553   | Layout 13            | `c3b9edaaa30e`  |
| 2545   | Layout 12            | `c3b9edaaa30e`  |
| 2538   | Layout 12            | `c3b9edaaa30e`  |
| 2529   | Layout 12            | `c3b9edaaa30e`  |
| 2519   | Layout 12            | `c3b9edaaa30e`  |
| 2513   | Layout 12            | `c3b9edaaa30e`  |
| 2510   | Layout 12            | `c3b9edaaa30e`  |
| 2507   | Layout 12            | `c3b9edaaa30e`  |
| 2503   | Layout 12            | `c3b9edaaa30e`  |
| 2498   | Layout 12            | `c3b9edaaa30e`  |
| 2492   | Layout 11            | `c3b9edaaa30e`  |
| 2487   | Layout 11            | `c3b9edaaa30e`  |
| 2480   | Layout 11            | `c3b9edaaa30e`  |
| 2474   | Layout 11            | `c3b9edaaa30e`  |
| 2468   | Layout 11            | `c3b9edaaa30e`  |
| 2460   | Layout 11            | `c3b9edaaa30e`  |
| 2453   | Layout 11            | `c3b9edaaa30e`  |
| 2444   | Layout 11            | `c3b9edaaa30e`  |
| 2438   | Layout 11            | `c3b9edaaa30e`  |
| 2434   | Layout 11            | `c3b9edaaa30e`  |
| 2429   | Layout 11            | `c3b9edaaa30e`  |
| 2421   | Layout 11            | `c3b9edaaa30e`  |
| 2414   | Layout 11            | `c3b9edaaa30e`  |
| 2407   | Layout 11            | `c3b9edaaa30e`  |
| 2401   | Layout 11            | `c3b9edaaa30e`  |
| 2397   | Layout 11            | `c3b9edaaa30e`  |
| 2393   | Layout 11            | `c3b9edaaa30e`  |
| 2384   | Layout 11            | `c3b9edaaa30e`  |
| 2378   | Layout 11            | `c3b9edaaa30e`  |
| 2372   | Layout 11            | `c3b9edaaa30e`  |
| 2358   | Layout 11            | `c3b9edaaa30e`  |
| 2352   | Layout 11            | `c3b9edaaa30e`  |
| 2347   | Layout 11            | `c3b9edaaa30e`  |
| 2343   | Layout 11            | `c3b9edaaa30e`  |
| 2335   | Layout 11            | `c3b9edaaa30e`  |
| 2327   | Layout 11            | `c3b9edaaa30e`  |
| 2324   | Layout 11            | `c3b9edaaa30e`  |
| 2319   | Layout 11            | `c3b9edaaa30e`  |
| 2313   | Layout 11            | `c3b9edaaa30e`  |
| 2308   | Layout 11            | `c3b9edaaa30e`  |
| 2302   | Layout 11            | `c3b9edaaa30e`  |
| 2295   | Layout 11            | `c3b9edaaa30e`  |
| 2290   | Layout 11            | `c3b9edaaa30e`  |
| 2284   | Layout 11            | `c3b9edaaa30e`  |
| 2276   | Layout 11            | `c3b9edaaa30e`  |
| 2269   | Layout 11            | `c3b9edaaa30e`  |
| 2259   | Layout 11            | `c3b9edaaa30e`  |
| 2250   | Layout 11            | `c3b9edaaa30e`  |
| 2243   | Layout 11            | `c3b9edaaa30e`  |
| 2235   | Layout 11            | `c3b9edaaa30e`  |
| 2229   | Layout 11            | `c3b9edaaa30e`  |
| 2224   | Layout 11            | `c3b9edaaa30e`  |
| 2218   | Layout 11            | `c3b9edaaa30e`  |
| 2215   | Layout 11            | `c3b9edaaa30e`  |
| 2207   | Layout 11            | `c3b9edaaa30e`  |
| 2203   | Layout 11            | `c3b9edaaa30e`  |
| 2196   | Layout 11            | `c3b9edaaa30e`  |
| 2192   | Layout 11            | `c3b9edaaa30e`  |
| 2189   | Layout 11            | `c3b9edaaa30e`  |
| 2183   | Layout 11            | `c3b9edaaa30e`  |
| 2179   | Layout 11            | `c3b9edaaa30e`  |
| 2171   | Layout 10            | `c3b9edaaa30e`  |
| 2163   | Layout 10            | `c3b9edaaa30e`  |
| 2156   | Layout 10            | `c3b9edaaa30e`  |
| 2151   | Layout 10            | `c3b9edaaa30e`  |
| 2147   | Layout 10            | `c3b9edaaa30e`  |
| 2142   | Layout 10            | `c3b9edaaa30e`  |
| 2138   | Layout 10            | `c3b9edaaa30e`  |
| 2134   | Layout 10            | `c3b9edaaa30e`  |
| 2130   | Layout 10            | `c3b9edaaa30e`  |
| 2122   | Layout 10            | `c3b9edaaa30e`  |
| 2107   | Layout 10            | `c3b9edaaa30e`  |
| 2098   | Layout 10            | `c3b9edaaa30e`  |
| 2089   | Layout 10            | `c3b9edaaa30e`  |
| 2081   | Layout 10            | `c3b9edaaa30e`  |
| 2073   | Layout 10            | `c3b9edaaa30e`  |
| 2067   | Layout 10            | `c3b9edaaa30e`  |
| 2063   | Layout 10            | `c3b9edaaa30e`  |
| 2059   | Layout 10            | `c3b9edaaa30e`  |
| 2052   | Layout 10            | `c3b9edaaa30e`  |
| 2044   | Layout 9             | `c3b9edaaa30e`  |
| 2039   | Layout 9             | `c3b9edaaa30e`  |
| 2032   | Layout 9             | `c3b9edaaa30e`  |
| 2025   | Layout 9             | `c3b9edaaa30e`  |
| 2011   | Layout 9             | `c3b9edaaa30e`  |
| 2005   | Layout 9             | `c3b9edaaa30e`  |
| 2000   | Layout 9             | `c3b9edaaa30e`  |
| 1996   | Layout 9             | `c3b9edaaa30e`  |
| 1991   | Layout 9             | `c3b9edaaa30e`  |
| 1985   | Layout 8             | `c3b9edaaa30e`  |
| 1980   | Layout 8             | `c3b9edaaa30e`  |
| 1969   | Layout 8             | `c3b9edaaa30e`  |
| 1964   | Layout 8             | `c3b9edaaa30e`  |
| 1958   | Layout 8             | `c3b9edaaa30e`  |
| 1950   | Layout 8             | `c3b9edaaa30e`  |
| 1945   | Layout 8             | `c3b9edaaa30e`  |
| 1937   | Layout 8             | `c3b9edaaa30e`  |
| 1933   | Layout 8             | `c3b9edaaa30e`  |
| 1927   | Layout 8             | `c3b9edaaa30e`  |
| 1921   | Layout 8             | `c3b9edaaa30e`  |
| 1914   | Layout 8             | `c3b9edaaa30e`  |
| 1908   | Layout 7             | `c3b9edaaa30e`  |
| 1897   | Layout 7             | `c3b9edaaa30e`  |
| 1892   | Layout 7             | `c3b9edaaa30e`  |
| 1886   | Layout 7             | `c3b9edaaa30e`  |
| 1881   | Layout 7             | `c3b9edaaa30e`  |
| 1871   | Layout 7             | `c3b9edaaa30e`  |
| 1866   | Layout 7             | `c3b9edaaa30e`  |
| 1862   | Layout 7             | `c3b9edaaa30e`  |
| 1854   | Layout 7             | `c3b9edaaa30e`  |
| 1846   | Layout 7             | `c3b9edaaa30e`  |
| 1838   | Layout 7             | `c3b9edaaa30e`  |
| 1832   | Layout 7             | `c3b9edaaa30e`  |
| 1826   | Layout 7             | `c3b9edaaa30e`  |
| 1822   | Layout 7             | `c3b9edaaa30e`  |
| 1818   | Layout 7             | `c3b9edaaa30e`  |
| 1804   | Layout 7             | `c3b9edaaa30e`  |
| 1794   | Layout 7             | `c3b9edaaa30e`  |
| 1790   | Layout 7             | `c3b9edaaa30e`  |
| 1784   | Layout 6             | `c3b9edaaa30e`  |
| 1774   | Layout 6             | `c3b9edaaa30e`  |
| 1771   | Layout 6             | `c3b9edaaa30e`  |
| 1762   | Layout 6             | `c3b9edaaa30e`  |
| 1759   | Layout 6             | `c3b9edaaa30e`  |
| 1754   | Layout 6             | `c3b9edaaa30e`  |
| 1749   | Layout 6             | `c3b9edaaa30e`  |
| 1743   | Layout 6             | `c3b9edaaa30e`  |
| 1737   | Layout 6             | `c3b9edaaa30e`  |
| 1731   | Layout 6             | `c3b9edaaa30e`  |
| 1725   | Layout 6             | `c3b9edaaa30e`  |
| 1717   | Layout 6             | `c3b9edaaa30e`  |
| 1710   | Layout 6             | `c3b9edaaa30e`  |
| 1704   | Layout 6             | `c3b9edaaa30e`  |
| 1698   | Layout 6             | `c3b9edaaa30e`  |
| 1690   | Layout 6             | `c3b9edaaa30e`  |
| 1685   | Layout 6             | `c3b9edaaa30e`  |
| 1680   | Layout 6             | `c3b9edaaa30e`  |
| 1674   | Layout 5             | `c3b9edaaa30e`  |
| 1668   | Layout 5             | `c3b9edaaa30e`  |
| 1659   | Layout 5             | `c3b9edaaa30e`  |
| 1649   | Layout 5             | `c3b9edaaa30e`  |
| 1642   | Layout 5             | `c3b9edaaa30e`  |
| 1636   | Layout 5             | `c3b9edaaa30e`  |
| 1628   | Layout 5             | `c3b9edaaa30e`  |
| 1622   | Layout 5             | `c3b9edaaa30e`  |
| 1614   | Layout 5             | `c3b9edaaa30e`  |
| 1608   | Layout 4             | `c3b9edaaa30e`  |
| 1602   | Layout 4             | `c3b9edaaa30e`  |
| 1598   | Layout 4             | `c3b9edaaa30e`  |
| 1594   | Layout 4             | `c3b9edaaa30e`  |
| 1590   | Layout 3             | `c3b9edaaa30e`  |
| 1587   | Layout 3             | `c3b9edaaa30e`  |
| 1584   | Layout 3             | `c3b9edaaa30e`  |
| 1579   | Layout 3             | `c3b9edaaa30e`  |
| 1572   | Layout 3             | `c3b9edaaa30e`  |
| 1565   | Layout 3             | `c3b9edaaa30e`  |
| 1559   | Layout 3             | `c3b9edaaa30e`  |
| 1554   | Layout 3             | `c3b9edaaa30e`  |
| 1547   | Layout 3             | `c3b9edaaa30e`  |
| 1537   | Layout 3             | `c3b9edaaa30e`  |
| 1529   | Layout 3             | `c3b9edaaa30e`  |
| 1524   | Layout 3             | `c3b9edaaa30e`  |
| 1519   | Layout 3             | `c3b9edaaa30e`  |
| 1509   | Layout 3             | `c3b9edaaa30e`  |
| 1506   | Layout 3             | `c3b9edaaa30e`  |
| 1504   | Layout 3             | `c3b9edaaa30e`  |
| 1500   | Layout 3             | `c3b9edaaa30e`  |
| 1493   | Layout 3             | `c3b9edaaa30e`  |
| 1489   | Layout 3             | `c3b9edaaa30e`  |
| 1485   | Layout 3             | `c3b9edaaa30e`  |
| 1481   | Layout 3             | `c3b9edaaa30e`  |
| 1474   | Layout 3             | `c3b9edaaa30e`  |
| 1466   | Layout 3             | `c3b9edaaa30e`  |
| 1462   | Layout 3             | `c3b9edaaa30e`  |
| 1459   | Layout 3             | `c3b9edaaa30e`  |
| 1453   | Layout 3             | `c3b9edaaa30e`  |
| 1450   | Layout 3             | `c3b9edaaa30e`  |
| 1445   | Layout 3             | `c3b9edaaa30e`  |
| 1439   | Layout 3             | `c3b9edaaa30e`  |
| 1433   | Layout 3             | `c3b9edaaa30e`  |
| 1430   | Layout 3             | `c3b9edaaa30e`  |
| 1426   | Layout 3             | `c3b9edaaa30e`  |
| 1421   | Layout 3             | `c3b9edaaa30e`  |
| 1417   | Layout 3             | `c3b9edaaa30e`  |
| 1416   | Layout 3             | `c3b9edaaa30e`  |
| 1409   | Layout 3             | `c3b9edaaa30e`  |
| 1405   | Layout 3             | `c3b9edaaa30e`  |
| 1401   | Layout 3             | `c3b9edaaa30e`  |
| 1396   | Layout 3             | `c3b9edaaa30e`  |
| 1391   | Layout 3             | `c3b9edaaa30e`  |
| 1390   | Layout 3             | `c3b9edaaa30e`  |
| 1386   | Layout 3             | `c3b9edaaa30e`  |
| 1381   | Layout 2             | `c3b9edaaa30e`  |
| 1379   | Layout 2             | `c3b9edaaa30e`  |
| 1372   | Layout 2             | `c3b9edaaa30e`  |
| 1366   | Layout 2             | `c3b9edaaa30e`  |
| 1364   | Layout 2             | `c3b9edaaa30e`  |
| 1363   | Layout 2             | `c3b9edaaa30e`  |
| 1360   | Layout 2             | `c3b9edaaa30e`  |
| 1358   | Layout 2             | `c3b9edaaa30e`  |
| 1355   | Layout 2             | `c3b9edaaa30e`  |
| 1351   | Layout 2             | `c3b9edaaa30e`  |
| 1348   | Layout 1             | `c3b9edaaa30e`  |
| 1346   | Layout 1             | `c3b9edaaa30e`  |
| 1341   | No documented layout | `c3b9edaaa30e`  |
| 1340   | No documented layout | `c3b9edaaa30e`  |
| 1338   | No documented layout | `c3b9edaaa30e`  |
| 1335   | No documented layout | `c3b9edaaa30e`  |
| 1333   | No documented layout | `c3b9edaaa30e`  |
| 1329   | No documented layout | `c3b9edaaa30e`  |
| 1327   | No documented layout | `c3b9edaaa30e`  |
| 1324   | No documented layout | `c3b9edaaa30e`  |
| 1321   | No documented layout | `c3b9edaaa30e`  |
| 1319   | No documented layout | `c3b9edaaa30e`  |
| 1318   | No documented layout | `c3b9edaaa30e`  |
| 1316   | No documented layout | `c3b9edaaa30e`  |
| 1313   | No documented layout | `c3b9edaaa30e`  |
| 1311   | No documented layout | `c3b9edaaa30e`  |
| 1309   | No documented layout | `c3b9edaaa30e`  |
| 1304   | No documented layout | `c3b9edaaa30e`  |
| 1292   | No documented layout | `c3b9edaaa30e`  |
| 1286   | No documented layout | `c3b9edaaa30e`  |
| 1280   | No documented layout | `c3b9edaaa30e`  |
| 1276   | No documented layout | `c3b9edaaa30e`  |
| 1267   | No documented layout | `c3b9edaaa30e`  |
| 1261   | No documented layout | `c3b9edaaa30e`  |
| 1256   | No documented layout | `c3b9edaaa30e`  |
| 1250   | No documented layout | `c3b9edaaa30e`  |
| 1246   | No documented layout | `c3b9edaaa30e`  |
| 1239   | No documented layout | `c3b9edaaa30e`  |
| 1230   | No documented layout | `c3b9edaaa30e`  |
| 1226   | No documented layout | `c3b9edaaa30e`  |
| 1220   | No documented layout | `c3b9edaaa30e`  |
| 1217   | No documented layout | `c3b9edaaa30e`  |
| 1211   | No documented layout | `c3b9edaaa30e`  |
| 1210   | No documented layout | `c3b9edaaa30e`  |
| 1208   | No documented layout | `c3b9edaaa30e`  |
| 1203   | No file              | `c3b9edaaa30e`  |
| 1197   | No file              | `c3b9edaaa30e`  |
| 1194   | No file              | `c3b9edaaa30e`  |
| 1192   | No file              | `c3b9edaaa30e`  |
| 1187   | No file              | `c3b9edaaa30e`  |
| 1183   | No file              | `c3b9edaaa30e`  |
| 1177   | No file              | `c3b9edaaa30e`  |
| 1173   | No file              | `c3b9edaaa30e`  |
| 1167   | No file              | `c3b9edaaa30e`  |
| 1164   | No file              | `c3b9edaaa30e`  |
| 1156   | No file              | `c3b9edaaa30e`  |
| 1149   | No file              | `c3b9edaaa30e`  |
| 1144   | No file              | `c3b9edaaa30e`  |
| 1137   | No file              | `c3b9edaaa30e`  |
| 1132   | No file              | `c3b9edaaa30e`  |
| 1127   | No file              | `c3b9edaaa30e`  |
| 1122   | No file              | `c3b9edaaa30e`  |
| 1118   | No file              | `c3b9edaaa30e`  |
| 1114   | No file              | `c3b9edaaa30e`  |
| 1109   | No file              | `c3b9edaaa30e`  |
| 1102   | No file              | `c3b9edaaa30e`  |
| 1096   | No file              | `c3b9edaaa30e`  |
| 1088   | No file              | `c3b9edaaa30e`  |
| 1081   | No file              | `c3b9edaaa30e`  |
| 1076   | No file              | `c3b9edaaa30e`  |
| 1069   | No file              | `c3b9edaaa30e`  |
| 1064   | No file              | `c3b9edaaa30e`  |
| 1058   | No file              | `c3b9edaaa30e`  |
| 1051   | No file              | `c3b9edaaa30e`  |
| 1044   | No file              | `c3b9edaaa30e`  |
| 1036   | No file              | `c3b9edaaa30e`  |
| 1026   | No file              | `c3b9edaaa30e`  |
| 1016   | No file              | `c3b9edaaa30e`  |
| 1009   | No file              | `c3b9edaaa30e`  |
| 1005   | No file              | `c3b9edaaa30e`  |
| 1000   | No file              | `c3b9edaaa30e`  |
| 998    | No file              | `c3b9edaaa30e`  |
| 990    | No file              | `c3b9edaaa30e`  |
| 979    | No file              | `c3b9edaaa30e`  |
| 972    | No file              | `c3b9edaaa30e`  |
| 963    | No file              | `c3b9edaaa30e`  |
| 955    | No file              | `c3b9edaaa30e`  |
| 946    | No file              | `c3b9edaaa30e`  |
| 938    | No file              | `c3b9edaaa30e`  |
| 927    | No file              | `c3b9edaaa30e`  |
| 911    | No file              | `c3b9edaaa30e`  |
| 904    | No file              | `c3b9edaaa30e`  |
| 899    | No file              | `c3b9edaaa30e`  |
| 894    | No file              | `c3b9edaaa30e`  |
| 885    | No file              | `c3b9edaaa30e`  |
| 879    | No file              | `c3b9edaaa30e`  |
| 872    | No file              | `c3b9edaaa30e`  |
| 864    | No file              | `c3b9edaaa30e`  |
| 855    | No file              | `c3b9edaaa30e`  |
| 853    | No file              | `c3b9edaaa30e`  |
| 845    | No file              | `c3b9edaaa30e`  |
| 837    | No file              | `c3b9edaaa30e`  |
| 829    | No file              | `c3b9edaaa30e`  |
| 822    | No file              | `c3b9edaaa30e`  |
| 814    | No file              | `c3b9edaaa30e`  |
| 805    | No file              | `c3b9edaaa30e`  |
| 794    | No file              | `c3b9edaaa30e`  |
| 787    | No file              | `c3b9edaaa30e`  |
| 780    | No file              | `c3b9edaaa30e`  |
| 771    | No file              | `c3b9edaaa30e`  |
| 760    | No file              | `c3b9edaaa30e`  |
| 748    | No file              | `c3b9edaaa30e`  |
| 741    | No file              | `c3b9edaaa30e`  |
| 736    | No file              | `c3b9edaaa30e`  |
| 731    | No file              | `c3b9edaaa30e`  |
| 723    | No file              | `c3b9edaaa30e`  |
| 711    | No file              | `c3b9edaaa30e`  |
| 707    | No file              | `c3b9edaaa30e`  |
| 697    | No file              | `c3b9edaaa30e`  |
| 689    | No file              | `c3b9edaaa30e`  |
| 683    | No file              | `c3b9edaaa30e`  |
| 678    | No file              | `c3b9edaaa30e`  |
| 670    | No file              | `c3b9edaaa30e`  |
| 661    | No file              | `c3b9edaaa30e`  |
| 656    | No file              | `c3b9edaaa30e`  |
| 652    | No file              | `c3b9edaaa30e`  |
| 643    | No file              | `c3b9edaaa30e`  |
| 637    | No file              | `c3b9edaaa30e`  |
| 630    | No file              | `c3b9edaaa30e`  |
| 627    | No file              | `c3b9edaaa30e`  |
| 621    | No file              | `c3b9edaaa30e`  |
| 617    | No file              | `c3b9edaaa30e`  |
| 615    | No file              | `c3b9edaaa30e`  |
| 606    | No file              | `c3b9edaaa30e`  |
| 599    | No file              | `c3b9edaaa30e`  |
| 592    | No file              | `c3b9edaaa30e`  |
| 586    | No file              | `c3b9edaaa30e`  |
| 577    | No file              | `c3b9edaaa30e`  |
| 569    | No file              | `c3b9edaaa30e`  |
| 561    | No file              | `c3b9edaaa30e`  |
| 554    | No file              | `c3b9edaaa30e`  |
| 542    | No file              | `c3b9edaaa30e`  |
| 532    | No file              | `c3b9edaaa30e`  |
| 531    | No file              | `c3b9edaaa30e`  |
| 526    | No file              | `c3b9edaaa30e`  |
| 521    | No file              | `c3b9edaaa30e`  |
| 517    | No file              | `c3b9edaaa30e`  |
| 510    | No file              | `c3b9edaaa30e`  |
| 508    | No file              | `c3b9edaaa30e`  |
| 504    | No file              | `c3b9edaaa30e`  |
| 497    | No file              | `c3b9edaaa30e`  |
| 491    | No file              | `c3b9edaaa30e`  |
| 485    | No file              | `c3b9edaaa30e`  |
| 478    | No file              | `c3b9edaaa30e`  |
| 472    | No file              | `c3b9edaaa30e`  |
| 466    | No file              | `c3b9edaaa30e`  |
| 457    | No file              | `c3b9edaaa30e`  |
| 452    | No file              | `c3b9edaaa30e`  |
| 449    | No file              | `c3b9edaaa30e`  |
| 435    | No file              | `c3b9edaaa30e`  |

<!-- versions:end -->

## Companion Files

| File                           | Required | Role                                                              |
| ------------------------------ | -------- | ----------------------------------------------------------------- |
| `characterfunctionoffset.dbss` | Required | Maps `character_id` to the byte offset and size of its record     |
| `languagedata_en.loc`          | Optional | NPC names (type `6`), button text (type `32`), node names (type `29`) |

All multi-byte values are little-endian. A string is a u64 length in UTF-16 code units followed by UTF-16LE text with no terminator.

## Layout 17

Client 3561 widened `character_id`, a character key, to a u32. The Function
Record is the same as in Layout 16.

### File Layout

| Offset  | Type          | Field   | Notes                                                            |
| ------- | ------------- | ------- | ---------------------------------------------------------------- |
| `+0x00` | u32           | count   | Record count; `2,146` on client 3458, equal to the offset count  |
| `+0x04` | Record[count] | records | Back to back: a u32 `character_id`, then the record it keys      |

Each record is preceded by a u32 inline copy of its `character_id`; `data_offset` points just past it, as in `characterstatic.dbss`. The first record's ID sits at `+0x04` and its data at `+0x08`, every gap between records is exactly those 4 bytes, and the last record ends at end of file. Records are not stored in key order.

### Record (variable: 4 bytes + function record)

| Offset  | Type            | Field           | Notes                                                        |
| ------- | --------------- | --------------- | ------------------------------------------------------------ |
| `+0x00` | u32             | character_id    | Inline copy of the index row's `character_id`                |
| `+0x04` | Function Record | function_record | `data_size` bytes; the index row's `data_offset` points here |

### Function Record (variable: 11 bytes + slots)

A record is a 4-byte head, 40 function slots in a fixed order, then a 7-byte tail. Nothing is optional: a slot the NPC does not use still stores its two strings (empty) and its fields. With every string and list empty a record is 732 bytes; 1,434 of 2,146 records are exactly that plus their string text. The positions in such an all-empty record name the `unknown_<hex>` fields (see the Slots table); in a real record every string and list moves what follows it.

Walking head, slots and tail ends exactly at `data_size` in all 2,146 records.

| Offset                        | Type                       | Field                      | Notes |
| ----------------------------- | -------------------------- | -------------------------- | ----- |
| `+0x00`                       | u8                         | shop_type                  | `eShopType`, see Shop Types; `0` (1,521) to `16`, `14` (ItemMarket) exactly on the 22 Central Market NPCs |
| `+0x01`                       | u8                         | trade_group_type           | `ETradeGroupType`: `1` Normal, or `2` Desert on the desert traders 45011, 45012 and 45209 |
| `+0x02`                       | u8                         | is_smuggle_shop            | Always `0` |
| `+0x03`                       | u8                         | servant_type               | `eServantType`: `0` Vehicle (111, the stable, guild mount and siege stable NPCs), `1` Ship (60, the wharves), `6` on the 1,975 records without a stable |
| `+0x04`                       | Shop Slot                  | shop                       | See Shop Slot |
| `shop+0x00`                   | Shop Sell Slot             | shop_sell                  | See Shop Sell Slot |
| `shop_sell+0x00`              | Guild Shop Slot            | guild_shop                 | See Guild Shop Slot |
| `guild_shop+0x00`             | Guild Shop Sell Slot       | guild_shop_sell            | See Guild Shop Sell Slot |
| `guild_shop_sell+0x00`        | Trade Slot                 | trade                      | See Trade Slot |
| `trade+0x00`                  | Auction Slot               | auction                    | See Auction Slot |
| `auction+0x00`                | Mating Slot                | mating                     | See Mating Slot |
| `mating+0x00`                 | Inn Slot                   | inn                        | See Inn Slot |
| `inn+0x00`                    | Text Slot                  | reward_explore             | See Text Slot |
| `reward_explore+0x00`         | Button Slot                | learn_skill                | See Button Slot |
| `learn_skill+0x00`            | Button Slot                | repair                     | See Button Slot |
| `repair+0x00`                 | Button Slot                | traces_of_blood            | See Button Slot |
| `traces_of_blood+0x00`        | Button Slot                | storage                    | See Button Slot |
| `storage+0x00`                | Stable Slot                | stable                     | See Stable Slot |
| `stable+0x00`                 | Button Slot                | transport                  | See Button Slot |
| `transport+0x00`              | Button Slot                | transport_person           | See Button Slot |
| `transport_person+0x00`       | Conversation Slot          | conversation               | See Conversation Slot |
| `conversation+0x00`           | Button Slot                | create_guild               | See Button Slot |
| `create_guild+0x00`           | Node Management Slot       | node_management            | See Node Management Slot |
| `node_management+0x00`        | Button Slot                | lord_information           | See Button Slot |
| `lord_information+0x00`       | Minor Lord Menu Slot       | minor_lord_menu            | See Minor Lord Menu Slot |
| `minor_lord_menu+0x00`        | Button Slot                | extraction                 | See Button Slot |
| `extraction+0x00`             | Territory Slot             | imperial_delivery          | See Territory Slot |
| `imperial_delivery+0x00`      | Unknown 1aa Slot           | unknown_1aa                | See Unknown 1aa Slot |
| `unknown_1aa+0x00`            | Button Slot                | knowledge_management       | See Button Slot |
| `knowledge_management+0x00`   | Crafting Delivery Slot     | imperial_crafting_delivery | See Crafting Delivery Slot |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | See Button Slot |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | See Button Slot |
| `guild_supply_shop+0x00`      | Skill Addon Slot           | skill_addon                | See Skill Addon Slot |
| `skill_addon+0x00`            | Condition First Slot       | give_gift                  | See Condition First Slot |
| `give_gift+0x00`              | Condition First Slot       | cleanse_gear               | See Condition First Slot |
| `cleanse_gear+0x00`           | Condition First Slot       | black_spirit_adventure     | See Condition First Slot |
| `black_spirit_adventure+0x00` | Territory Slot             | central_market             | See Territory Slot |
| `central_market+0x00`         | Maritime Trade Slot        | maritime_trade             | See Maritime Trade Slot |
| `maritime_trade+0x00`         | Hire Sailor Slot           | hire_sailor                | See Hire Sailor Slot |
| `hire_sailor+0x00`            | Season Gift Slot           | season_special_gift        | See Season Gift Slot |
| `season_special_gift+0x00`    | Button Slot                | hall_of_honor              | See Button Slot |
| `hall_of_honor+0x00`          | Yar Slot                   | yar                        | See Yar Slot |
| `yar+0x00`                    | Pet Training Slot          | pet_training               | See Pet Training Slot |
| `pet_training+0x00`           | Lightstone Slot            | lightstone                 | See Lightstone Slot |
| `lightstone+0x00`             | u8                         | unknown_2d5                | `2`, or `1` on the 125 records with a Trade button |
| `lightstone+0x01`             | u8                         | unknown_2d6                | `0`, or `1` on character 62327 only |
| `lightstone+0x02`             | u32                        | text_no                    | Row of the button texts in the translated text (LOC type 32), `0` = no translation. Always `0` |
| `lightstone+0x06`             | u8                         | has_function               | `1` when the character has at least one function. Always `1` |

`LOC` is the `str_id4` of the slot's button in LOC type `32`, whose `str_id1` is the character ID. Its English text for each Korean `name` is listed alongside; slots with `-` have no LOC text. Counts are records with button text on client 3458. The second column is the slot's position in the all-empty record.

| #  | Position | Slot                         | LOC | Records | Korean names                                                       | LOC text                                                        | Slot fields |
| -- | -------- | ---------------------------- | --- | ------: | ------------------------------------------------------------------ | --------------------------------------------------------------- | ----------- |
| 1  | `+0x004` | `shop`                       | 0   | 893     | 상점, 환전소, 비밀 상점, 일꾼 계약, 그믐달 상점, ... (25 names)      | Shop, Currency Exchange, Secret Shop, Contract Workers, Old Moon Shop, War Shop (Tier 1) ... | u32 `shop_buy_group` |
| 2  | `+0x018` | `shop_sell`                  | -   | 0       | | | u32 `shop_sell_group` |
| 3  | `+0x02C` | `guild_shop`                 | 4   | 63      | 길드 상점, 길드 군수품, 길드 대장 상점                              | Guild Shop, Guild Military Supply, Guild Master Shop            | u32 `guild_shop_buy_group` |
| 4  | `+0x040` | `guild_shop_sell`            | -   | 0       | | | u32 `guild_shop_sell_group` |
| 5  | `+0x054` | `trade`                      | 2   | 125     | 무역                                                               | Trade, Trading                                                  | u32 `trade_group` |
| 6  | `+0x068` | `auction` | 6 | 48 | 일꾼거래소, 황실 경매, 길드 하우스 경매, 경매 : 천년의 걸작 | Worker Exchange, Imperial Auction, Guild House Auction, Auction: Thousand Years Masterpiece | u16 `auction_key` |
| 7  | `+0x07A` | `mating` | - | 0 | | | u16 `mating_key` |
| 8  | `+0x08C` | `inn` | - | 0 | | | u16 `inn_key` |
| 9  | `+0x09E` | `reward_explore` | - | 0 | | | |
| 10 | `+0x0AE` | `learn_skill` | 10 | 53 | 기술 배우기 | Learn Skills | u8 `has_button` |
| 11 | `+0x0BF` | `repair` | 11 | 260 | 수리 | Repair | u8 `has_button` |
| 12 | `+0x0D0` | `traces_of_blood` | - | 9 | 피의 흔적 | | u8 `has_button` |
| 13 | `+0x0E1` | `storage` | 12 | 34 | 창고 | Storage | u8 `has_button` |
| 14 | `+0x0F2` | `stable` | 13 | 171 | 마구간, 선착장, 길드 선착장, 길드 탑승물 관리 | Stable, Wharf, Guild Wharf, Manage Guild Mounts | u8 `servant_where_type`, u8 list `vehicle_types` |
| 15 | `+0x107` | `transport` | 14 | 32 | 수송 | Transport | u8 `has_button` |
| 16 | `+0x118` | `transport_person` | - | 0 | | | u8 `has_button` |
| 17 | `+0x129` | `conversation` | 16 | 1,133 | 이야기 교류 | Conversation | u8 `has_button`, u8 `is_greet` |
| 18 | `+0x13B` | `create_guild` | 17 | 17 | 길드 창설 | Create Guild | u8 `has_button` |
| 19 | `+0x14C` | `node_management` | 18 | 523 | 탐험 거점 관리 | Node Management | u32 list `managed_node_keys`, u32 list `town_node_keys` |
| 20 | `+0x164` | `lord_information` | 19 | 5 | 영주 정보 | Lord Information | u8 `has_button` |
| 21 | `+0x175` | `minor_lord_menu` | - | 0 | | | u16 `minor_lord_region_key` |
| 22 | `+0x187` | `extraction` | 21 | 53 | 추출 | Extract, Extraction | u8 `has_button` |
| 23 | `+0x198` | `imperial_delivery` | 23 | 7 | 황실 납품 | Imperial Delivery | u16 `territory_key` |
| 24 | `+0x1AA` | `unknown_1aa` | - | 0 | | | u16 `unknown_1ba` |
| 25 | `+0x1BC` | `knowledge_management` | 24 | 9 | 지식관리 | Knowledge Management | u8 `has_button` |
| 26 | `+0x1CD` | `imperial_crafting_delivery` | 25 | 13 | 황실제작 납품 | Imperial Crafting Delivery | u8 `has_button`, u8 `supply_shop_key` |
| 27 | `+0x1DF` | `imperial_fishing_delivery` | 26 | 13 | 황실낚시 납품 | Imperial Fishing Delivery | u8 `has_button` |
| 28 | `+0x1F0` | `guild_supply_shop` | - | 0 | | | u8 `has_button` |
| 29 | `+0x201` | `skill_addon` | 28 | 55 | 기술 특화 | Skill Add-on | u8 `has_button`, u8 `is_stallion_skill_training` |
| 30 | `+0x213` | `give_gift` | 29 | 24 | 선물하기 | Give Gift | u8 `has_button` |
| 31 | `+0x224` | `cleanse_gear` | 30 | 29 | 장비 정화 | Cleanse Gear | u8 `has_button` |
| 32 | `+0x235` | `black_spirit_adventure` | - | 1 | 흑정령의 모험 | | u8 `has_button` |
| 33 | `+0x246` | `central_market` | 31 | 22 | 통합 거래소 | Central Market | u16 `territory_key` |
| 34 | `+0x258` | `maritime_trade` | - | 91 | 해상 교역 | | u16 `barter_region_key` |
| 35 | `+0x26A` | `hire_sailor` | 32 | 23 | 선원 고용 | Hire Sailor | u8 `employee_job`, u8 `has_button`, u8 `unknown_27c`, u16 `employee_key` |
| 36 | `+0x27F` | `season_special_gift` | 34 | 1 | 시즌 특별 선물 | Season Special Gift | u8 `is_season_reward` |
| 37 | `+0x290` | `hall_of_honor` | 35 | 1 | 영광의 전장 | Hall of Honor | u8 `has_button` |
| 38 | `+0x2A1` | `yar` | 36 | 8 | 야르 | Yar, Yar! | u8 `is_yar` |
| 39 | `+0x2B2` | `pet_training` | 38 | 6 | 반려동물 5세대 훈련 | Tier 5 Pet Training | u8 `has_button`, u8 `unknown_2c3` |
| 40 | `+0x2C4` | `lightstone` | 39 | 1 | 광명석 교환/정화 | Lightstone | u8 `unknown_2d4` |

A list is a u32 count followed by that many items. The slot keys are the parser's names, after the button text; `shop_sell` and `guild_shop_sell` are named after their item group (see Item Groups). They and the slots `mating`, `inn`, `reward_explore`, `transport_person`, `minor_lord_menu`, `unknown_1aa` and `guild_supply_shop` never have button text.

Every slot opens with two strings: `name`, the Korean button text, empty when the NPC lacks the function, and `condition`, a script that must pass for the button to show, e.g. `isContentsGroupOpen(0,4004);`. The slot's own fields follow. `give_gift`, `cleanse_gear` and `black_spirit_adventure` store `condition` before `name`. Conditions use the client's script calls (`isContentsGroupOpen`, `checkexplore`, `clearquest`, `getlevel`, `getIntimacy`), joined with `;` and alternatives split by `<or>`.

On the slots with a `has_button` field, that u8 is `1` exactly when `name` is not empty, in every record.

The `unknown_<hex>` names of the slot fields are positions in the all-empty record, like the Slots table: a field sits `0x10` past its slot, after the two empty strings. A list counts as its 4-byte count.

### Text Slot (variable: 16 bytes + text)

The `reward_explore` slot.

| Offset      | Type  | Field     | Notes                                                                             |
| ----------- | ----- | --------- | --------------------------------------------------------------------------------- |
| `+0x00`     | str16 | name      | Korean button text, empty when the NPC lacks the function                         |
| `name+0x00` | str16 | condition | Script that must pass for the button to show, e.g. `isContentsGroupOpen(0,4004);` |

### Button Slot (variable: 17 bytes + text)

The `learn_skill`, `repair`, `traces_of_blood`, `storage`, `transport`, `transport_person`, `create_guild`, `lord_information`, `extraction`, `knowledge_management`, `imperial_fishing_delivery`, `guild_supply_shop` and `hall_of_honor` slots.

| Offset           | Type  | Field      | Notes                                         |
| ---------------- | ----- | ---------- | --------------------------------------------- |
| `+0x00`          | str16 | name       | Korean button text                            |
| `name+0x00`      | str16 | condition  | Script that must pass for the button to show  |
| `condition+0x00` | u8    | has_button | `1` exactly when `name` is not empty          |

### Condition First Slot (variable: 17 bytes + text)

The `give_gift`, `cleanse_gear` and `black_spirit_adventure` slots, which store `condition` before `name`.

| Offset           | Type  | Field      | Notes                                         |
| ---------------- | ----- | ---------- | --------------------------------------------- |
| `+0x00`          | str16 | condition  | Script that must pass for the button to show  |
| `condition+0x00` | str16 | name       | Korean button text                            |
| `name+0x00`      | u8    | has_button | `1` exactly when `name` is not empty          |

### Shop Slot (variable: 20 bytes + text)

| Offset           | Type  | Field          | Notes |
| ---------------- | ----- | -------------- | ----- |
| `+0x00`          | str16 | name           | Korean button text |
| `name+0x00`      | str16 | condition      | Script that must pass for the button to show |
| `condition+0x00` | u32   | shop_buy_group | `itemmaingroup.bss` group of the Shop window's Buy tab; non-zero on 884 of the 893 shop records and nowhere else; 491 values in `32,002` to `55,053` |

### Shop Sell Slot (variable: 20 bytes + text)

| Offset           | Type  | Field           | Notes |
| ---------------- | ----- | --------------- | ----- |
| `+0x00`          | str16 | name            | Never set |
| `name+0x00`      | str16 | condition       | Script that must pass for the button to show |
| `condition+0x00` | u32   | shop_sell_group | Group of the Sell tab: `52001` (683), `52002` (41), `32001` (16), `52004` (3), else `0`; the slot never has a button |

### Guild Shop Slot (variable: 20 bytes + text)

| Offset           | Type  | Field                | Notes |
| ---------------- | ----- | -------------------- | ----- |
| `+0x00`          | str16 | name                 | Korean button text |
| `name+0x00`      | str16 | condition            | Script that must pass for the button to show |
| `condition+0x00` | u32   | guild_shop_buy_group | Group of the guild shop's Buy tab; non-zero exactly on the 63 guild shop records; 11 values in `51,100` to `51,908` |

### Guild Shop Sell Slot (variable: 20 bytes + text)

| Offset           | Type  | Field                 | Notes |
| ---------------- | ----- | --------------------- | ----- |
| `+0x00`          | str16 | name                  | Never set |
| `name+0x00`      | str16 | condition             | Script that must pass for the button to show |
| `condition+0x00` | u32   | guild_shop_sell_group | Group of the guild shop's Sell tab: `52003` on 61 of the 63 guild shop records, else `0` |

### Trade Slot (variable: 20 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Korean button text |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u32   | trade_group | `itemmaingroup.bss` group; non-zero exactly on the 125 trade records; 62 values in `54,002` to `54,146` |

### Auction Slot (variable: 18 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Korean button text |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u16   | auction_key | `140` Worker Exchange, `1001` Imperial Auction, `101` to `143` Guild House Auction, `1002`/`1003` Thousand Years Masterpiece; also `105` on 46 records without an auction button, 44 of them shop NPCs |

### Mating Slot (variable: 18 bytes + text)

| Offset           | Type  | Field      | Notes |
| ---------------- | ----- | ---------- | ----- |
| `+0x00`          | str16 | name       | Never set |
| `name+0x00`      | str16 | condition  | Script that must pass for the button to show |
| `condition+0x00` | u16   | mating_key | `104` on 46 shop NPCs without an auction button, 44 of them with `auction_key` = `105` |

### Inn Slot (variable: 18 bytes + text)

| Offset           | Type  | Field     | Notes |
| ---------------- | ----- | --------- | ----- |
| `+0x00`          | str16 | name      | Never set |
| `name+0x00`      | str16 | condition | Script that must pass for the button to show |
| `condition+0x00` | u16   | inn_key   | Always `0` |

### Stable Slot (variable: 21 bytes + text and vehicle types)

| Offset                    | Type                     | Field              | Notes |
| ------------------------- | ------------------------ | ------------------ | ----- |
| `+0x00`                   | str16                    | name               | Korean button text |
| `name+0x00`               | str16                    | condition          | Script that must pass for the button to show |
| `condition+0x00`          | u8                       | servant_where_type | `CppEnums.ServantWhereType`, see Vehicle Types; `9` without a stable |
| `condition+0x01`          | u32                      | vehicle_type_count | Number of `vehicle_types` |
| `condition+0x05`          | u8[vehicle_type_count]   | vehicle_types      | `CppEnums.VehicleType` values, see Vehicle Types; empty without a stable |

### Conversation Slot (variable: 18 bytes + text)

| Offset           | Type  | Field      | Notes |
| ---------------- | ----- | ---------- | ----- |
| `+0x00`          | str16 | name       | Korean button text |
| `name+0x00`      | str16 | condition  | Script that must pass for the button to show |
| `condition+0x00` | u8    | has_button | `1` exactly when `name` is not empty |
| `condition+0x01` | u8    | is_greet   | `1` on 1,127 of the 1,133 Conversation records and on 16 others, else `0` |

### Node Management Slot (variable: 24 bytes + text and node lists)

| Offset                   | Type                         | Field                  | Notes |
| ------------------------ | ---------------------------- | ---------------------- | ----- |
| `+0x00`                  | str16                        | name                   | Korean button text |
| `name+0x00`              | str16                        | condition              | Script that must pass for the button to show |
| `condition+0x00`         | u32                          | managed_node_key_count | Number of `managed_node_keys` |
| `condition+0x04`         | u32[managed_node_key_count]  | managed_node_keys      | `exploration.bss` node keys whose `manager_id` is this character, in all 957 entries |
| `managed_node_keys+0x00` | u32                          | town_node_key_count    | Number of `town_node_keys` |
| `managed_node_keys+0x04` | u32[town_node_key_count]     | town_node_keys         | One node on 21 records, each a town whose `exploration.bss` `representative_id` is this character (Velia `1` -> 40017) |

### Minor Lord Menu Slot (variable: 18 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Never set |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u16   | minor_lord_region_key | [`regioninfo.bss`](../bss/regioninfo_bss.md) region key, always `0` on clients 3537 and 3561. Set on older clients, see Layout 6 |

### Territory Slot (variable: 18 bytes + text)

The `imperial_delivery` and `central_market` slots.

| Offset           | Type  | Field         | Notes |
| ---------------- | ----- | ------------- | ----- |
| `+0x00`          | str16 | name          | Korean button text |
| `name+0x00`      | str16 | condition     | Script that must pass for the button to show |
| `condition+0x00` | u16   | territory_key | Territory key: `0` to `7` on the seven Imperial Delivery NPCs (one value each), `0` to `6` on Central Market NPCs (`0` on 16), else `0xFFFF` (none) |

### Unknown 1aa Slot (variable: 18 bytes + text)

The `unknown_1aa` slot: its own `name` and `condition`; no record has button text in it.

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Never set |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u16   | unknown_1ba | Always `0xFFFF` |

### Crafting Delivery Slot (variable: 18 bytes + text)

The `imperial_crafting_delivery` slot.

| Offset           | Type  | Field           | Notes |
| ---------------- | ----- | --------------- | ----- |
| `+0x00`          | str16 | name            | Korean button text |
| `name+0x00`      | str16 | condition       | Script that must pass for the button to show |
| `condition+0x00` | u8    | has_button      | `1` exactly when `name` is not empty |
| `condition+0x01` | u8    | supply_shop_key | `1` exactly on the 13 Imperial Crafting Delivery records |

### Skill Addon Slot (variable: 18 bytes + text)

| Offset           | Type  | Field                      | Notes |
| ---------------- | ----- | -------------------------- | ----- |
| `+0x00`          | str16 | name                       | Korean button text |
| `name+0x00`      | str16 | condition                  | Script that must pass for the button to show |
| `condition+0x00` | u8    | has_button                 | `1` exactly when `name` is not empty |
| `condition+0x01` | u8    | is_stallion_skill_training | `1` on 3 records |

### Maritime Trade Slot (variable: 18 bytes + text)

| Offset           | Type  | Field             | Notes |
| ---------------- | ----- | ----------------- | ----- |
| `+0x00`          | str16 | name              | Korean button text |
| `name+0x00`      | str16 | condition         | Script that must pass for the button to show |
| `condition+0x00` | u16   | barter_region_key | `regioninfo.bss` region key of the island, port or ship where this NPC barters; a different one on each of the 91 records, else `0`. [`barter_npclist.bss`](../bss/barter_npclist_bss.md) lists the same 91 keys, each with this character's ID (all 91 match, client 3464) |

### Hire Sailor Slot (variable: 21 bytes + text)

| Offset           | Type  | Field        | Notes |
| ---------------- | ----- | ------------ | ----- |
| `+0x00`          | str16 | name         | Korean button text |
| `name+0x00`      | str16 | condition    | Script that must pass for the button to show |
| `condition+0x00` | u8    | employee_job | `employeestaticstatus.bss` `category`: `0` (Sailor) on the 23 Hire Sailor records, `2` on all others |
| `condition+0x01` | u8    | has_button   | `1` exactly when `name` is not empty |
| `condition+0x02` | u8    | unknown_27c  | Always `0` |
| `condition+0x03` | u16   | employee_key | `1` to `23`, a different one per Hire Sailor record. With `employee_job` and `has_button` (`1`, the level) it names the `employeestaticstatus.bss` row of the sailor for hire: all 23 records resolve (client 3464) |

### Season Gift Slot (variable: 17 bytes + text)

The `season_special_gift` slot.

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Korean button text; `<Null>` in 2,139 records |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u8    | is_season_reward | `1` only on the record with button text |

The `<Null>` text is a placeholder: `season_special_gift` stores it as `name` in 2,139 records, and LOC type `32` index `34` holds `<Null>` for 138 of them. It is not a button.

### Yar Slot (variable: 17 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Korean button text |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u8    | is_yar      | `1` on the 8 Yar records and two more |

### Pet Training Slot (variable: 18 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Korean button text |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u8    | has_button  | `1` exactly when `name` is not empty |
| `condition+0x01` | u8    | unknown_2c3 | `1` on 23 records, all with Shop, Repair and Stable buttons |

### Lightstone Slot (variable: 17 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Korean button text |
| `name+0x00`      | str16 | condition   | Script that must pass for the button to show |
| `condition+0x00` | u8    | unknown_2d4 | `1` on the Lightstone record and on 32 stable NPCs |

### `characterfunctionoffset.dbss`

PABR index with 12-byte rows.

| Offset              | Type             | Field        | Observed | Notes                       |
| ------------------- | ---------------- | ------------ | -------- | --------------------------- |
| `+0x00`             | char[4]          | magic        |          | `PABR` (ASCII)              |
| `+0x04`             | u32              | count        | `2,146`  | Number of rows              |
| `+0x08`             | Index Row[count] | rows         |          | See Index Row               |
| `rows+0x00`         | String Table     | string_table |          | The 12-byte trailer starts here; see String Table |
| `string_table+0x00` | u32              | end_of_rows  | `21,468` | `8 + count * 12`            |
| `string_table+0x04` | u32              | zero         | `0`      |                             |

Earlier versions of this doc called `string_count` the trailer's `unknown_00` and `zero` its `unknown_08`.

### Index Row (12 bytes)

| Offset  | Type | Field        | Notes                                                   |
| ------- | ---- | ------------ | ------------------------------------------------------- |
| `+0x00` | u32  | character_id | Unique; observed `9,999` to `64,780`, unsorted          |
| `+0x04` | u32  | data_offset  | Absolute offset of the record, just past its inline ID  |
| `+0x08` | u32  | data_size    | Record size; observed `740` to `3,102`                  |

### String Table (variable: 4 bytes + strings)

| Offset  | Type               | Field        | Notes      |
| ------- | ------------------ | ------------ | ---------- |
| `+0x00` | u32                | string_count | Always `0` |
| `+0x04` | pstr[string_count] | strings      | Empty      |

## Layout 16

`character_id` is a u16 in the record and in the index row.

### Record (variable: 2 bytes + function record)

| Offset  | Type            | Field           | Notes                                                        |
| ------- | --------------- | --------------- | ------------------------------------------------------------ |
| `+0x00` | u16             | character_id | |
| `+0x02` | Function Record | function_record | |

### Index Row (10 bytes)

| Offset  | Type | Field        | Notes                                                   |
| ------- | ---- | ------------ | ------------------------------------------------------- |
| `+0x00` | u16  | character_id | |
| `+0x02` | u32  | data_offset | |
| `+0x06` | u32  | data_size | |

## Layout 15

The tail has no `unknown_2d6`. An all-empty record is 731 bytes.

### Function Record (variable: 10 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | Lightstone Slot        | lightstone                 | |
| `lightstone+0x00`                 | u8                     | unknown_2d5                | |
| `lightstone+0x01`                 | u32                    | text_no                    | |
| `lightstone+0x05`                 | u8                     | has_function               | |

## Layout 14

The five item group fields are u16. An all-empty record is 721 bytes.

### Function Record (variable: 10 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | Lightstone Slot        | lightstone                 | |
| `lightstone+0x00`                 | u8                     | unknown_2d5                | |
| `lightstone+0x01`                 | u32                    | text_no                    | |
| `lightstone+0x05`                 | u8                     | has_function               | |

### Shop Slot (variable: 18 bytes + text)

| Offset           | Type  | Field          | Notes |
| ---------------- | ----- | -------------- | ----- |
| `+0x00`          | str16 | name           | |
| `name+0x00`      | str16 | condition      | |
| `condition+0x00` | u16   | shop_buy_group | |

### Shop Sell Slot (variable: 18 bytes + text)

| Offset           | Type  | Field           | Notes |
| ---------------- | ----- | --------------- | ----- |
| `+0x00`          | str16 | name            | |
| `name+0x00`      | str16 | condition       | |
| `condition+0x00` | u16   | shop_sell_group | |

### Guild Shop Slot (variable: 18 bytes + text)

| Offset           | Type  | Field                | Notes |
| ---------------- | ----- | -------------------- | ----- |
| `+0x00`          | str16 | name                 | |
| `name+0x00`      | str16 | condition            | |
| `condition+0x00` | u16   | guild_shop_buy_group | |

### Guild Shop Sell Slot (variable: 18 bytes + text)

| Offset           | Type  | Field                 | Notes |
| ---------------- | ----- | --------------------- | ----- |
| `+0x00`          | str16 | name                  | |
| `name+0x00`      | str16 | condition             | |
| `condition+0x00` | u16   | guild_shop_sell_group | |

### Trade Slot (variable: 18 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | |
| `name+0x00`      | str16 | condition   | |
| `condition+0x00` | u16   | trade_group | |

## Layout 13

A slot with a u16 `0xFFFF` sits before `imperial_delivery`. Its fields are named by their position in the all-empty record of Layout 6. An all-empty record is 739 bytes.

### Function Record (variable: 10 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | Lightstone Slot        | lightstone                 | |
| `lightstone+0x00`                 | u8                     | unknown_2d5                | |
| `lightstone+0x01`                 | u32                    | text_no                    | |
| `lightstone+0x05`                 | u8                     | has_function               | |

### Unknown 18e Slot (variable: 18 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | Never set on client 1784 |
| `name+0x00`      | str16 | condition   | Never set on client 1784 |
| `condition+0x00` | u16   | unknown_19e | `0xFFFF` in all 1,458 records of client 1784 |

## Layout 12

A slot with the `checkEdanPass()` condition sits after `hire_sailor`, named like the one of Layout 13. An all-empty record is 760 bytes.

### Function Record (variable: 10 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | Lightstone Slot        | lightstone                 | |
| `lightstone+0x00`                 | u8                     | unknown_2d5                | |
| `lightstone+0x01`                 | u32                    | text_no                    | |
| `lightstone+0x05`                 | u8                     | has_function               | |

### Unknown 287 Slot (variable: 21 bytes + text)

| Offset           | Type  | Field       | Notes |
| ---------------- | ----- | ----------- | ----- |
| `+0x00`          | str16 | name        | `임시` on 404 records of client 1784, empty on the rest |
| `name+0x00`      | str16 | condition   | `checkEdanPass();isContentsGroupOpen(0,643);` on the same 404 records |
| `condition+0x00` | u8    | has_button  | `1` exactly when `name` is not empty |
| `condition+0x01` | u32   | unknown_298 | `0`, or a different value from `1` to `1,691` on 21 records with button text (client 1784) |

## Layout 11

A slot sits between `yar` and `pet_training`. It never has button text, and it is named by its position in the all-empty record of this layout. An all-empty record is 777 bytes.

### Function Record (variable: 10 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Button Slot            | unknown_2cf                | |
| `unknown_2cf+0x00`                | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | Lightstone Slot        | lightstone                 | |
| `lightstone+0x00`                 | u8                     | unknown_2d5                | |
| `lightstone+0x01`                 | u32                    | text_no                    | |
| `lightstone+0x05`                 | u8                     | has_function               | |

## Layout 10

The tail is `text_no` and `has_function` only. An all-empty record is 776 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Button Slot            | unknown_2cf                | |
| `unknown_2cf+0x00`                | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | Lightstone Slot        | lightstone                 | |
| `lightstone+0x00`                 | u32                    | text_no                    | |
| `lightstone+0x04`                 | u8                     | has_function               | |

## Layout 9

The `lightstone` slot does not exist. An all-empty record is 759 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Button Slot            | unknown_2cf                | |
| `unknown_2cf+0x00`                | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | u32                    | text_no                    | |
| `pet_training+0x04`               | u8                     | has_function               | |

## Layout 8

The `pet_training` slot has no `unknown_2c3`. An all-empty record is 758 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Button Slot            | unknown_2cf                | |
| `unknown_2cf+0x00`                | Pet Training Slot      | pet_training               | |
| `pet_training+0x00`               | u32                    | text_no                    | |
| `pet_training+0x04`               | u8                     | has_function               | |

### Pet Training Slot (variable: 17 bytes + text)

| Offset           | Type  | Field      | Notes |
| ---------------- | ----- | ---------- | ----- |
| `+0x00`          | str16 | name       | |
| `name+0x00`      | str16 | condition  | |
| `condition+0x00` | u8    | has_button | |

## Layout 7

The `pet_training` slot does not exist. An all-empty record is 741 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | Button Slot            | unknown_2cf                | |
| `unknown_2cf+0x00`                | u32                    | text_no                    | |
| `unknown_2cf+0x04`                | u8                     | has_function               | |

## Layout 6

The `unknown_2cf` slot does not exist. Client 1784 has 1,458 records. An all-empty record is 724 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | Yar Slot               | yar                        | |
| `yar+0x00`                        | u32                    | text_no                    | |
| `yar+0x04`                        | u8                     | has_function               | `0` on character 59276 only (client 1784) |

On client 1784 `minor_lord_menu` has the name `거점 세금 정보`, the condition
`isContentsGroupOpen(0,21)` and a `minor_lord_region_key` on the same 108
records, each a different key of `regioninfo.bss`. On character 50810 the name is
`1590`. On client 2834 the field still holds 57 different values, some above
`255`, so it is one u16 there too.

Clients 1784 and 3537 share 1,456 characters. The u16 on client 1784 equals
the u32 on client 3537 in 1,415 of them for `shop_buy_group` and in 1,444 for
`trade_group`.

## Layout 5

The `yar` slot does not exist. An all-empty record is 707 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | Button Slot            | hall_of_honor              | |
| `hall_of_honor+0x00`              | u32                    | text_no                    | |
| `hall_of_honor+0x04`              | u8                     | has_function               | |

## Layout 4

The `hall_of_honor` slot does not exist. An all-empty record is 690 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | traces_of_blood            | |
| `traces_of_blood+0x00`            | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | u32                    | text_no                    | |
| `season_special_gift+0x04`        | u8                     | has_function               | |

## Layout 3

The `traces_of_blood` slot does not exist. An all-empty record is 673 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | Season Gift Slot       | season_special_gift        | |
| `season_special_gift+0x00`        | u32                    | text_no                    | |
| `season_special_gift+0x04`        | u8                     | has_function               | |

## Layout 2

The `season_special_gift` slot does not exist. An all-empty record is 656 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | Unknown 287 Slot       | unknown_287                | |
| `unknown_287+0x00`                | u32                    | text_no                    | |
| `unknown_287+0x04`                | u8                     | has_function               | |

## Layout 1

The `unknown_287` slot does not exist. An all-empty record is 635 bytes.

### Function Record (variable: 9 bytes + slots)

| Offset                            | Type                   | Field                      | Notes |
| --------------------------------- | ---------------------- | -------------------------- | ----- |
| `+0x00`                           | u8                     | shop_type                  | |
| `+0x01`                           | u8                     | trade_group_type           | |
| `+0x02`                           | u8                     | is_smuggle_shop            | |
| `+0x03`                           | u8                     | servant_type               | |
| `+0x04`                           | Shop Slot              | shop                       | |
| `shop+0x00`                       | Shop Sell Slot         | shop_sell                  | |
| `shop_sell+0x00`                  | Guild Shop Slot        | guild_shop                 | |
| `guild_shop+0x00`                 | Guild Shop Sell Slot   | guild_shop_sell            | |
| `guild_shop_sell+0x00`            | Trade Slot             | trade                      | |
| `trade+0x00`                      | Auction Slot           | auction                    | |
| `auction+0x00`                    | Mating Slot            | mating                     | |
| `mating+0x00`                     | Inn Slot               | inn                        | |
| `inn+0x00`                        | Text Slot              | reward_explore             | |
| `reward_explore+0x00`             | Button Slot            | learn_skill                | |
| `learn_skill+0x00`                | Button Slot            | repair                     | |
| `repair+0x00`                     | Button Slot            | storage                    | |
| `storage+0x00`                    | Stable Slot            | stable                     | |
| `stable+0x00`                     | Button Slot            | transport                  | |
| `transport+0x00`                  | Button Slot            | transport_person           | |
| `transport_person+0x00`           | Conversation Slot      | conversation               | |
| `conversation+0x00`               | Button Slot            | create_guild               | |
| `create_guild+0x00`               | Node Management Slot   | node_management            | |
| `node_management+0x00`            | Button Slot            | lord_information           | |
| `lord_information+0x00`           | Minor Lord Menu Slot   | minor_lord_menu            | |
| `minor_lord_menu+0x00`            | Button Slot            | extraction                 | |
| `extraction+0x00`                 | Unknown 18e Slot       | unknown_18e                | |
| `unknown_18e+0x00`                | Territory Slot         | imperial_delivery          | |
| `imperial_delivery+0x00`          | Unknown 1aa Slot       | unknown_1aa                | |
| `unknown_1aa+0x00`                | Button Slot            | knowledge_management       | |
| `knowledge_management+0x00`       | Crafting Delivery Slot | imperial_crafting_delivery | |
| `imperial_crafting_delivery+0x00` | Button Slot            | imperial_fishing_delivery  | |
| `imperial_fishing_delivery+0x00`  | Button Slot            | guild_supply_shop          | |
| `guild_supply_shop+0x00`          | Skill Addon Slot       | skill_addon                | |
| `skill_addon+0x00`                | Condition First Slot   | give_gift                  | |
| `give_gift+0x00`                  | Condition First Slot   | cleanse_gear               | |
| `cleanse_gear+0x00`               | Condition First Slot   | black_spirit_adventure     | |
| `black_spirit_adventure+0x00`     | Territory Slot         | central_market             | |
| `central_market+0x00`             | Maritime Trade Slot    | maritime_trade             | |
| `maritime_trade+0x00`             | Hire Sailor Slot       | hire_sailor                | |
| `hire_sailor+0x00`                | u32                    | text_no                    | |
| `hire_sailor+0x04`                | u8                     | has_function               | |

## Item Groups

The five `*_group` fields are [`itemmaingroup.bss`](../bss/itemmaingroup_bss.md) group IDs; all 884, 743, 63, 61 and 125 non-zero values are in its ID set (client 3464). The client's shop window (`panel_dialog_npcshop_all_1.luac`) has a Buy and a Sell tab, filled from `npcShop_getBuyCount()` / `npcShop_getItemBuy()` and `npcShop_getSellCount()` / `npcShop_getItemSell()`, and opens for `npcShop_isShopContents()` or `npcShop_isGuildShopContents()`. Each shop and guild shop NPC stores two groups, and their items tell them apart:

| Field                   | Example (client 3464)                                                                                       |
| ----------------------- | ----------------------------------------------------------------------------------------------------------- |
| `shop_buy_group`        | General store Benyamin (47459): group 50503, HP and MP potions; Currency Exchange Lafi Bedmountain (47745): 50022, Gold Bar 1G to 10,000G |
| `shop_sell_group`       | 52001, 11,556 items on 683 NPCs, holding Black Stone and Iron Ore but not Memory Fragment or Cron Stone; 52002 on 41 NPCs, 36 of them Currency Exchange, Gold Bars and Bartali Gold Bar; 52004 on the 3 Crow Shop NPCs, ocean materials such as Luminous Cobalt Ingot |
| `guild_shop_buy_group`  | Edan (47754): 51100, `[Guild]` potions, Parchment, Seal                                                      |
| `guild_shop_sell_group` | 52003, 390 items such as `[Guild] HP Potion (Small)`                                                                                   |
| `trade_group`           | Isobelle Encarotia (47747): 54146; every trade group lists subgroup 54001 (item 55151) under `checkexplore(103, 1)` |

`shop_sell_group` sits in its own slot right after `shop` and `guild_shop_sell_group` after `guild_shop`. 11 records set `shop_sell_group` without a shop button; all of them hold `52001`.

Checked in game (2026-10-14, client 3464): Benyamin's Shop Sell tab lists 14 items from a full inventory, Black Stone among them, and every one of them is in group `52001`, his `shop_sell_group`. The Memory Fragment in the same inventory, which `52001` does not hold, is not listed. His Purchase tab lists exactly the 18 items of his `shop_buy_group`, `50503` (HP and MP potions, Medical Kit, the two Alchemy Tools, Empty Crystal and the two Atanis Fireflies), in the order the subgroup stores them.

## Vehicle Types

`vehicle_types` is a u32 count and that many u8 `CppEnums.VehicleType` values (`global_define_cpp_enum.luac`). Every stored value is an enum member. The list is in stored order and can repeat a value: 8 stables store `53` twice.

| Button               | `servant_where_type` | `vehicle_types` (client 3464)                                                                                   |
| -------------------- | -------------------- | --------------------------------------------------------------------------------------------------------------- |
| Stable (91)          | `0` User             | `0` Horse, `2` Camel, `3` Donkey, `9` Carriage, `28` CowCarriage, `32` MountainGoat, `40` RidableBabyElephant, `48` RepairableCarriage, `53` RaceHorse; 88 stables take all nine |
| Wharf (40)           | `0` User             | `18` Boat, `29` Raft, `33` FishingBoat, `44` PersonalBattleShip, `46` PersonTradeShip, `52` PersonalBoat, `55` FastShip, `56` CashPersonalTradeShip, `57` CashPersonalBattleShip, `60` Carrack; 34 wharves take all ten, 5 only the first three, 1 all but FastShip |
| Guild Wharf (20)     | `1` Guild            | `34` SailingBoat                                                                                                |
| Manage Guild Mounts (18) | `1` Guild        | `4` Elephant, `35` Train, `63` GuildDragon                                                                      |
| Stable, Forward Supply Depot (37094) | `2` Siege | `0` Horse, `2` Camel                                                                                  |
| Stable, Miles (59279) | `5` RaceHorse       | `53` RaceHorse                                                                                                  |

`servant_where_type` follows `CppEnums.ServantWhereType` (`ServantWhereTypeUser` 0, `Guild` 1, `Siege` 2, `RaceHorse` 5); the enum gives `5` to both `Camping` and `RaceHorse`, and the one stable with `5` takes only race horses. The `9` on the 1,975 records without a stable is past `ServantWhereTypeCount` (8).

## Shop Types

`shop_type` follows the `_shopType` table of `panel_dialog_main_all.luac` (the `eShopType_` members of the 2016 client's `gc::ShopType` stop at `DayRandomShop`; `ItemMarket` and `Instrument` came later). Records per value on client 3464:

| Value | Name          | Records |
| ----- | ------------- | ------: |
| `0`   | None          | 1,521   |
| `1`   | Potion        | 144     |
| `2`   | Weapon        | 105     |
| `3`   | Jewel         | 16      |
| `4`   | Furniture     | 38      |
| `5`   | Collect       | 59      |
| `6`   | Fish          | 38      |
| `7`   | Worker        | 31      |
| `8`   | Alchemy       | 1       |
| `9`   | Cook          | 35      |
| `10`  | PC            | 0       |
| `11`  | Grocery       | 90      |
| `12`  | RandomShop    | 23      |
| `13`  | DayRandomShop | 10      |
| `14`  | ItemMarket    | 22      |
| `15`  | Instrument    | 4       |
| `16`  | (`_Count`)    | 9       |

The 9 records with `16` (47022, 46041, 50973, 49525 to 49529, 49548) store the enum's `_Count`.

## Field Names

Most names above come from two sources. The 2016 client (build of 2016-01-11) ships with debug symbols: its `gc::CharacterFunctionStaticStatus` starts with `_shopType`, `_tradeGroupType`, `_isSmuggleShop` and `_servantType`, then holds a name, a condition and the slot fields for each function in this order: BuyingFromNpc, SellingToNpc, BuyingFromGuildShopNpc, SellingToGuildShopNpc, Trading, Auction (`_auctionKey`), Mating (`_matingKey`), Inn (`_innKey`), RewardExplore, TrainSkill, Repair, Warehouse, Stable, Transfer, TransferPerson, IntimacyGame (`_isIntimacyGame`, `_isGreet`), Guild, Explore (`_exploreWaypoints`, `_guideWaypoints`), LordMenu, MinorLordMenu (`_minorLordRegionKey`), Extract, TerritoryTrade, TerritorySupply, ItemMarket, Knowledge, SupplyShop, FishSupplyShop and GuildSupplyShop. The server-side `CharacterFunction_Table` of the version 519 server emulator has a column for each, and I matched every column against every field over the 1,318 characters it shares with the client file.

The LOC index of a button is the function's place in that column order: `0` BuyingFromNpc, `2` Trading, `4` BuyingFromGuildShopNpc, `6` Auction, `10` TrainSkill ... `23` TerritorySupply, `27` GuildSupplyShop, `31` NewItemMarket, `32` Employee.

Matches on client 3464 (1,318 shared characters):

| Field                        | Slot                         | `CharacterFunction_Table` column | Matching |
| ---------------------------- | ---------------------------- | -------------------------------- | -------: |
| shop_type                    | head                         | `ShopType`                       | 1,302    |
| trade_group_type             | head                         | `TradeGroupType`                 | 1,318    |
| auction_key                  | `auction`                    | `AuctionKey`                     | 1,318    |
| mating_key                   | `mating`                     | `MatingKey`                      | 1,318    |
| servant_where_type           | `stable`                     | `StableType`                     | 1,316    |
| vehicle_types                | `stable`                     | `StableKey`                      | 1,305    |
| is_greet                     | `conversation`               | `isGreetNpc`                     | 1,303    |
| managed_node_keys            | `node_management`            | `ExploreWaypoint`                | 1,271    |
| town_node_keys               | `node_management`            | `GuideWaypoint`                  | 1,316    |
| name, territory_key          | `imperial_delivery`          | `TerritorySupplyName`, `TerritoryKeyForTerritorySupply` | 1,317 |
| supply_shop_key              | `imperial_crafting_delivery` | `SupplyShopKey`                  | 1,318    |
| is_stallion_skill_training   | `skill_addon`                | `isStallionSkillExpTraining`     | 1,318    |
| name                         | `black_spirit_adventure`     | `DiceGame`                       | 1,318    |
| name, territory_key          | `central_market`             | `NewItemMarketName`, `TerritoryKeyForNewItemMarket` | 1,317 |
| name, barter_region_key             | `maritime_trade`             | `BarterName`, `isBarter`         | 1,318    |
| employee_job, employee_key   | `hire_sailor`                | `EmployeeJob`, `EmployeeType`    | 1,318    |

The `territory_key` fields hold `0xFFFF` where the server column is empty, and `employee_job` holds `2`. `is_smuggle_shop`, `servant_type`, `inn_key` and the slots `reward_explore`, `transport_person`, `minor_lord_menu` and `guild_supply_shop` have no server column with values; they are named from their place in the 2016 member order between matched fields. `servant_type` follows `gc::ServantType` (`0` Vehicle, `1` Ship, `2` Pet), which the stable records bear out (see Function Record). The old `auction` slot fields (`unknown_078` u32, 14 skipped bytes, `unknown_08a` u32, 32 skipped bytes) were the auction key and the empty Mating, Inn and RewardExplore slots read across.

The `CharacterFunction_Table` sheet of the version 1784 server datasheets has
the 2016 functions plus Gift, WeakenEnchant, DiceGame, NewItemMarket, Barter,
Employee, Edan, SeasonReward, Wanted, IsCrew and Yarr. Its server reads them in
Layout 6's slot order, Wanted after Repair. The `unknown_*` fields below keep
their names: their columns match on all 1,458 records of client 1784 (or are
empty there), but have no values to match on the live client, or match it on
fewer than all shared records.

| Field                                    | Slot          | `CharacterFunction_Table` column (client 1784)                     | Client 3537 (1,557 shared characters) |
| ---------------------------------------- | ------------- | ------------------------------------------------------------------ | ------------------------------------- |
| minor_lord_region_key                    | `minor_lord_menu` | `isMinorLordMenu`, the 2016 client's u16 `_minorLordRegionKey` | Always `0` |
| name, condition, unknown_19e             | `unknown_18e` | `TerritoryTradeName`, `ConditionTerritoryTrade`, `TerritoryKeyForTerritoryTrade` | Slot does not exist |
| name, condition, unknown_1ba             | `unknown_1aa` | `ItemMarketName`, `ConditionForItemMarket`, `TerritoryKeyForItemMarket` | Columns empty, nothing to match |
| name, condition, has_button, unknown_298 | `unknown_287` | `EdanName`, `ConditionEdan`, `isEdanability`, `EdanWaypointkey`   | Slot does not exist |
| is_yar                                   | `yar`         | `IsYarr`                                                           | 1,555 |

The five item group keys match these columns on client 1784, counted over the
records where the file or the sheet has a value:

| Field                 | Column                                      | Matching   |
| --------------------- | ------------------------------------------- | ---------- |
| shop_buy_group        | `ItemMainGroupKeyForBuyingFromNpc`          | 559 of 561 |
| shop_sell_group       | `ItemMainGroupKeyForSellingToNpc`           | 437 of 442 |
| guild_shop_buy_group  | `ItemMainGroupKeyForBuyingFromGuildShopNpc` | 35 of 35   |
| guild_shop_sell_group | `ItemMainGroupKeyForSellingToGuildShopNpc`  | 33 of 33   |
| trade_group           | `ItemMainGroupKeyForTrading`                | 121 of 121 |

The `TerritoryTrade` and `ItemMarket` columns are empty on every row, so
`unknown_18e` and `unknown_1aa` rest on read order alone: the server reads
TerritoryTrade, TerritorySupply and ItemMarket in that order, the same order
as the 2016 client's members. `traces_of_blood` is the `Wanted` columns and
`hall_of_honor` the `IsCrew` columns (`IsCrewBattle` is its `has_button`).
`is_season_reward` matches `IsSeasonReward` on all 1,458 records of client
1784 and all 1,557 shared characters of client 3537. `text_no` and
`has_function` have no column. I checked both in the game code of client 1784:
`text_no` is the row of the button names in the language file, which replace the
Korean ones. The client sets `has_function` to `1` when it checks a record with
at least one function, and `ConditionForNewItemMarket` does not count. The one
button of character 59276 is `central_market`, so it holds `0` on client 1784. A
sell list (37142) or `is_greet` (41038) counts without a button. On clients 2492
and later I read, `has_function` is `1` on every record.

## Notes

- 97 records have no button text in any slot.
- LOC type `32` names buttons for 2,049 of the 2,146 characters. It also holds 69 characters this file has no record for, and an index `33` (`temp` or `[PH]`) on 436 records, 414 of them Node Management NPCs. It fits the `unknown_287` slot of Layouts 2 to 12, whose Korean name `임시` means "temporary".
- The slot order is close to, but not the same as, the client's `CppEnums.ContentsType` (`Contents_Shop`, `Contents_Skill`, `Contents_Repair`, `Contents_Auction`, `Contents_Warehouse`, `Contents_IntimacyGame`, `Contents_Stable`, ... in `global_define_cpp_enum.luac`), and the LOC indexes do not follow the slot order either (Trade is LOC `2` but the fifth slot): they follow the column order of `CharacterFunction_Table`, see Field Names.
- `itemtradegrouptonpc.dbss` is keyed by character ID too (47747 is a trade NPC), so `trade_group` is not its key.
- `barter_region_key` values are region keys, not `exploration.bss` node keys: the barter windows key their lists by region (`ToClient_barterWrapper(RegionKey(regionKey))` in `panel_window_barterinfosearch_2.luac`).

## Open Questions

### Auction and Mating Keys

`auction_key` (`140` Worker Exchange, `1001` Imperial Auction, `101` to `143` Guild House Auction) and `mating_key` (`104`) are keys of the auction and mating tables (`gc::AuctionStaticStatus` in the 2016 client), but none of their values is an `itemmaingroup.bss` group ID (0 of 94 and 0 of 46 records, client 3464), and the client file holding those tables has not been found.

### Tail Bytes

`unknown_2d5` is `1` exactly on the 125 trade NPCs and `2` elsewhere. Neither the 2016 member list nor the server table has a field for it.

### Slots Without Button Text

`unknown_1aa` (`unknown_1ba` always `0xFFFF`) has no column match. Layouts 1 to 13 have a slot on each side of `imperial_delivery`, where the 2016 client and the server on client 1784 have TerritoryTrade before TerritorySupply and ItemMarket after it (see Field Names). That makes `unknown_1aa` the ItemMarket slot and Layout 14 the first without TerritoryTrade, but both columns are empty, so the order is the only evidence.

`unknown_2cf` (Layouts 7 to 11) never has button text. LOC type 32 index `37` is the only index between `yar` and `pet_training`, and no other slot uses it, but it has no text either.

### Clients Before 1346

The offsets of clients 1208 to 1341 do not point past an inline character ID, so none of the layouts reads those files.
